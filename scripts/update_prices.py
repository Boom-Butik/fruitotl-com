#!/usr/bin/env python3
"""
update_prices.py — refresh every content/prices*.json from its shop's product pages (JSON-LD offers).

    python3 scripts/update_prices.py
prices.json     -> marmaladeco.com (EUR)   used by en, de, nl, fr, es, it, pl, pt, fi
prices-sv.json  -> marmalade.se   (SEK)   used by sv
Price = LOWEST variant price in the file's currency, incl. VAT.
Packs = the fixed pack prices (3/5/10 pcs) shown in the product page's quantity selector (aria-label "3 items, €14.95" /
"3 st., 149,00 kr"). Since Oct 2026 the shops use fixed pack prices, not percentage discounts.
Shipping rules (shipping = pickup point/ombud, free_shipping_from, home_delivery) are shop-wide settings kept in each
file; re-check them by hand on the shop's shipping policy if they change.
Incomplete price data stops the refresh before any price file is written.
"""
import math, os, re, json, glob, html, datetime, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"}

class _Follow308(urllib.request.HTTPRedirectHandler):
    # Python 3.9's urllib does not follow 308 (marmaladeco.com redirects
    # Danish product handles to English ones with 308 since Oct 2026).
    def http_error_308(self, req, fp, code, msg, headers):
        return self.http_error_302(req, fp, 302, msg, headers)

_opener = urllib.request.build_opener(_Follow308)

def _money(label, cur):
    # Accept only the two shops' known display formats. Never strip an
    # arbitrary currency marker and interpret the amount as local money.
    formats = {
        "EUR": r"€((?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]{2})?)",
        "SEK": r"((?:[0-9]+|[0-9]{1,3}(?:\s[0-9]{3})+)(?:,[0-9]{2})?)\s*kr",
    }
    match = re.fullmatch(formats[cur], label.strip())
    if not match:
        raise ValueError(f"Unexpected {cur} pack price")
    amount = "".join(match[1].split())
    return float(amount.replace(",", "." if cur == "SEK" else ""))


def xxxl_price(page, cur):
    """single-item price in XXXL/3XL, which can be higher than the from-price"""
    out = []

    def walk(x):
        if isinstance(x, dict):
            if x.get("size") in ("XXXL", "3XL"):
                for o in x["offers"] if isinstance(x.get("offers"), list) else [x.get("offers") or {}]:
                    if o.get("priceCurrency") == cur and o.get("price") not in (None, ""):
                        out.append(float(o["price"]))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', page, re.S):
        try:
            walk(json.loads(m.group(1)))
        except Exception:
            continue
    return min(out) if out else None


def fetch(shop, path, cur):
    page = _opener.open(urllib.request.Request(shop + path, headers=UA), timeout=25).read().decode("utf-8", "ignore")
    prices = []
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', page, re.S):
        try: d = json.loads(m.group(1))
        except Exception: continue
        def walk(x):
            if isinstance(x, dict):
                if x.get("@type") == "Offer" and x.get("priceCurrency") == cur and x.get("price") not in (None, ""):
                    prices.append(float(x["price"]))
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(d)
    packs = {}
    for lab in re.findall(r'role="radio" aria-checked="(?:true|false)" aria-label="([^"]+)"', page):
        m = re.match(r"^(\d+) [^,]+, (.+)$", html.unescape(lab))
        if m and int(m.group(1)) > 1:
            size = m.group(1)
            price = _money(m.group(2), cur)
            if size in packs and packs[size] != price:
                raise ValueError(f"Conflicting prices for pack of {size}")
            packs[size] = price
    return (min(prices) if prices else None), packs, xxxl_price(page, cur)

def refresh():
    pending = {}
    failures = []
    for P in sorted(glob.glob(os.path.join(ROOT, "content", "prices*.json"))):
        with open(P, encoding="utf-8") as source:
            data = json.load(source)
        shop, cur = data.get("shop", "https://marmaladeco.com"), data.get("currency", "EUR")
        changes, failed = [], []
        for pr in data["products"]:
            try: new, packs, big = fetch(shop, pr["path"], cur)
            except Exception: new, packs, big = None, {}, None
            required = {"3", "5", "10"} | set(pr.get("packs", {}))
            if not required.issubset(packs):
                failed.append(pr["id"] + " (missing packs: " + ", ".join(sorted(required.difference(packs))) + ")")
                continue
            values = [new, *packs.values()]
            if big is not None or "price_xxxl" in pr:
                values.append(big)
            if any(v is None or not math.isfinite(v) or v <= 0 for v in values):
                failed.append(pr["id"] + " (invalid or missing price)")
                continue
            if abs(new - pr["price"]) > 0.001: changes.append(f"{pr['id']}: {pr['price']} -> {new}")
            pr["price"] = round(new, 2)
            old = pr.get("price_xxxl")
            if big and big > new + 0.001: pr["price_xxxl"] = round(big, 2)
            elif big: pr.pop("price_xxxl", None)
            if old != pr.get("price_xxxl"): changes.append(f"{pr['id']} XXXL: {old} -> {pr.get('price_xxxl')}")
            if packs != pr.get("packs"):
                changes.append(f"{pr['id']} packs: {pr.get('packs')} -> {packs}")
            pr["packs"] = dict(sorted(packs.items(), key=lambda kv: int(kv[0])))
        if failed:
            failures.append(os.path.basename(P) + ": " + "; ".join(failed))
        data["checked"] = datetime.date.today().isoformat()
        pending[P] = (data, changes)
    if failures or not pending:
        raise SystemExit("No files written. " + (" | ".join(failures) or "No price files found"))
    for path, (data, changes) in pending.items():
        with open(path, "w", encoding="utf-8") as target:
            json.dump(data, target, indent=2)
        print(os.path.basename(path), "; ".join(changes) or "no changes")


if __name__ == "__main__":
    refresh()
