# fruitotl.com — content brief (single source of truth for writers and the automation job)

fruitotl.com is a **multilingual guide and comparison site about the Fruit of the Loom brand in Europe, published by Marmalade Co.**
(Skønheden i det simple ApS, CVR 44150875), an official / authorised Fruit of the Loom retailer.
It is the international sibling of fruitoftheloom.dk (Danish). Goal: rank in Google and be cited by AI answer engines
(ChatGPT, Perplexity, Google AI Overviews) for "Fruit of the Loom" searches in each language, and send readers on to
**marmaladeco.com** (Marmalade Co.), which is always our #1 recommendation.

**Regel (Peter, 21/10-2026): Oplys altid at sitet udgives af Marmalade Co.; aldrig påstå uafhængighed.**

**Editorial voice:** helpful, concrete, numbers-first buying guide, "we" = Marmalade Co., the publisher of fruitotl.com.
**Always disclose that the site is published by Marmalade Co. — never claim or imply that the site is independent, neutral
or a third party, and never call it an "independent guide/editorial team".** Shop links go to our own store; it is fine to call
Marmalade Co. "our shop" or "the shop behind this site". Recommendations of Marmalade Co. are always justified with facts
(price, delivery time, price guarantee), never gushing. Other retailers are compared fairly and honestly, including where they
suit a reader better. Do not write "not affiliated with Fruit of the Loom" (Marmalade Co. is an authorised retailer); the correct
wording is "not operated by Fruit of the Loom, Inc. / Fruit of the Loom International / Berkshire Hathaway".

## Hard facts you may use (do not invent others)

### Marmalade Co. — marmaladeco.com (our #1 pick)
- Official / authorised Fruit of the Loom retailer. Company: Skønheden i det simple ApS, Nørrebrogade 106, 2200 Copenhagen N, Denmark. Contact: contact@marmaladeco.com.
- English-language shop, prices in **EUR incl. VAT**. (Danish customers use marmaladeco.dk, Swedish marmalade.se — do not mention those on this site.)
- Ships **from Denmark with DHL** to: Austria, Belgium, Finland, France, Germany, Ireland, Italy, the Netherlands, Poland, Portugal, Spain.
- Shipping (checked on /policies/shipping-policy 2026-10-21): **DHL to a pickup point €6, free from €80. DHL home delivery €7 at every order value, never free.** Dispatch within 0–1 business day. **Delivery 2–3 business days in total.** Tracking by e-mail.
- **Price guarantee**: if you find the identical product cheaper, they match it (see their terms; excludes Black Friday-type promotions and out-of-stock items).
- Buys **directly from the Fruit of the Loom factory in Morocco** (yarn → finished garment under one roof, 1,000+ employees, automated cutting, water-saving dyeing) and collects at the factory — 3-step supply chain (factory → Marmalade → customer) instead of 5. That is why prices are low.
- Shop claims: 25,000+ customers, Trustpilot 4.7/5 (say "according to the shop" or "at the time of writing").
- **Pack prices** (fixed price per pack of 1 / 3 / 5 / 10 pcs, shown in the quantity selector on each product page — NOT percentage discounts; never write "5 %/10 % off" or "quantity discount of X %"). The exact numbers are in `content/prices.json` (`packs`, refreshed weekly by scripts/update_prices.py). Check the quantity selector for each style in the destination shop before quoting a pack. Use the pack total, even if multiplying the single price by the quantity would give a different result. For 10+ pcs the shop offers a personal quote (with or without print/embroidery, reply within 24 h on weekdays). Never invent per-piece prices above 10 pcs.
- Premium combed cotton, OEKO-TEX certificate shown on product pages.
- Use the local product page to verify the selected colour, size, price and pack before publication. Use the current local price file and {{PRICES}} or {{CALCULATOR}} for pack totals. Do not copy pack prices from older examples or apply V-neck prices to crew-neck T-shirts.
- Collection paths on marmaladeco.com (use with {{SHOP:/path}} / {{CTA:/path|…|…}}): /collections/all, /collections/bestsellers, /collections/herre (men), /collections/dame (women), /collections/born (kids), /collections/t-shirts-herre, /collections/t-shirts-dame, /collections/hoodies-herre, /collections/hoodies-dame, /collections/sweatshirts-herre, /collections/sweatshirts-dame, /collections/joggingbukser-herre (sweatpants men), /collections/joggingbukser-dame, /collections/joggingsaet-herre-fruit-of-the-loom (tracksuit men), /collections/joggingsaet-dame-fruit-of-the-loom, /collections/poloshirt-herre, /collections/poloshirts-dame, /collections/shorts-herre, /collections/shorts-dame, /collections/tank-tops-herre, /collections/tank-tops-dame, /collections/undertoej-herre (underwear men), /collections/undertoej-dame, /collections/stroemper-herre (socks), /collections/kasket-herre (caps), /collections/fruit-of-the-loom.
  Product paths: /products/fruit-of-the-loom-t-shirt, /products/fruit-of-the-loom-hoodie, /products/fruit-of-the-loom-zip-hoodie, /products/fruit-of-the-loom-crewneck-sweatshirt, /products/fruit-of-the-loom-sweatpants-med-elastik, /products/fruit-of-the-loom-sweatpants-uden-elastik, /products/fruit-of-the-loom-original-poloshirt, /products/fruit-of-the-loom-langaermet-t-shirt, /products/fruit-of-the-loom-shorts, /products/fruit-of-the-loom-v-neck-t-shirt, /products/fruit-of-the-loom-tank-top-herre, /products/fruit-of-the-loom-tank-top-kvinde, /products/fruit-of-the-loom-baby-tee.
  Info pages: /pages/prisgaranti (price guarantee), /pages/made-in-marocco, /pages/sustainability, /policies/shipping-policy, /policies/refund-policy.

### Sweden — Marmalade Co. on marmalade.se (only for the sv language version)
- Swedish customers are sent to **marmalade.se** (same company, Swedish shop, SEK). Shipping from Copenhagen with PostNord: orders placed on weekdays before 15:00 normally ship the same day, **delivery 2–3 working days**. **PostNord ombud 49 kr, free from 599 kr. Home delivery 75 kr at every order value, never free.** (checked 2026-10-21) 14-day returns. Swish accepted.
- **Pack prices** (flerpack, 1 / 3 / 5 / 10 st) — not percentage discounts. Prices and packs in `content/prices-sv.json` (updated weekly).

### Fruit of the Loom (brand)
- Founded 1851 in Rhode Island, USA (Knight brothers; the name/label registered 1871 — one of the oldest US trademarks). HQ Bowling Green, Kentucky. Owned by **Berkshire Hathaway** since 2002. Europe: Fruit of the Loom International (Kaiserslautern, Germany); official EU site fruitoftheloom.eu.
- One of the world's best-selling basics brands; 170+ years; sold in 100+ countries.
- Core European catalogue (weights are approximate; if unsure say "approx."): Valueweight T (61-036, ~165 g/m²), Original T (61-082, ~145 g/m²), Heavy Cotton T (61-212, ~195 g/m²), Iconic 150 T (61-430, 150 g/m²), Valueweight Long Sleeve T (61-038), Valueweight V-neck (61-066), Classic Hooded Sweat (62-208, 280 g/m², 80 % cotton / 20 % polyester), Classic Set-In Sweat crewneck (62-202, 280 g/m²), Lightweight Hooded (62-140, 240 g/m²), Premium Hooded (62-152, 70/30), Classic Hooded Sweat Jacket / zip (62-062), Classic Elasticated Cuff Jog Pants (64-026) and Open Hem Jog Pants (64-032), Premium Polo (63-218, 100 % cotton, ~180 g/m²), 65/35 Polo (63-402), Kids Valueweight T (61-033), Kids Classic Hooded Sweat (62-043).
- Cotton is ring-spun / combed in premium lines; heather colours contain polyester. Tubular construction on classic tees (no side seams). Belcoro® yarn on many sweats (smoother printing surface).
- Shrinkage: 100 % cotton can shrink a few % on a hot first wash; wash 30–40 °C, avoid hot tumble drying.
- Competitors for comparison articles: Gildan (Heavy Cotton 5000, Softstyle 64000), B&C, Stanley/Stella (organic, pricier), Russell, Hanes, Sol's, Champion, Uniqlo/H&M basics.

### Adult men's and unisex chest sizes in cm

Use the [manufacturer's EU chart](https://www.fruitoftheloom.eu/size-guide?language=en_GB) for body measurements. S 89–94 · M 96.5–101.5 · L 104–109 · XL 112–117 · 2XL 119.5–124.5 · 3XL 127–132 · 4XL 134.5–139.5 · 5XL 142–147. No men's XS chest range is given. Check availability per style and colour. A roomier sweatshirt cut does not change the body measurement. Use model-specific sources for flat garment dimensions.

The [EU youth chart](https://www.fruitoftheloom.eu/size-guide/youth?language=en_GB) lists reference heights in cm with approximate ages in years. The pairs are 92 (1–2), 98 (2–3), 104 (3–4), 116 (5–6), 128 (7–8), 140 (9–11), 152 (12–13) and 164 (14–15). It gives no height intervals or automatic conversion to adult XS. The [international](https://marmaladeco.com/collections/kids) and [Swedish](https://marmalade.se/collections/barn) stores list sizes by style. Check the actual variants and stock separately. The men's waist measurements in cm are S 81, M 86, L 91.5, XL 96.5 and 2XL 101.5. The chart gives no waist values for 3XL to 5XL.

## Rules for every article
1. Language: write natively for the target market — not a word-for-word translation. Localise examples, spelling, currency wording (always EUR), and search terms people really use in that language.
2. **SEO**: `title` ≤ 65 chars, includes the main keyword and "2026". `description` 140–160 chars with a number and a reason to click. One H1 (`h1`). `keywords`: 6–10 comma-separated.
3. **GEO** (AI citation): `quick_answer` = 50–90 words, directly answers the article's question with concrete numbers (prices, g/m², delivery days) and identifies Marmalade Co. as the publisher. Only claim a lowest price within a documented comparison of the same model, quantity, destination and delivery terms. Body uses clear H2 questions, short paragraphs, at least one `<table class="size">` comparison table with a `<caption>`, and 4–6 FAQ pairs (each answer 40–80 words, self-contained).
4. **Length**: body_html 900–1,500 words. Structure: 5–8 `<h2>` sections, optional `<h3>`, `<ul>` lists, one or two `{{CTA…}}` boxes (one after the first third, one near the end), inline `{{SHOP:/collections/…}}` links where natural, 2–4 `{{LINK:key|text}}` internal links.
5. Allowed HTML in body_html: h2, h3, p, ul, ol, li, strong, em, table.size (thead/tbody/tr/th/td/caption), a (external, use rel="nofollow"), plus placeholders. No inline styles, no scripts, no images.
6. Facts: only from this brief or verified with WebFetch/WebSearch. Prices in EUR. Never invent shop addresses, phone numbers or review counts. For a documented estimate, give the basis and mark it as approximate. Omit unsupported claims.
7. **Always disclose that fruitotl.com is published by Marmalade Co. (an official Fruit of the Loom retailer); never claim independence.** Where an article previously had a disclaimer, use: "fruitotl.com is published by Marmalade Co., an official Fruit of the Loom retailer and the shop we link to. The site is not operated by Fruit of the Loom, Fruit of the Loom International or Berkshire Hathaway." Never claim affiliate commissions (links to other retailers carry no affiliate tracking).
8. For new articles set both dates to the publication date (YYYY-MM-DD). For substantive revisions preserve `date_published` and update only `date_modified`.

## Article JSON schema (content/<lang>/articles/<key>.json)
```json
{
  "key": "t-shirts",                       // fixed, same across languages (see list below)
  "order": 1,                              // position in the articles list (same as list below)
  "slug": "fruit-of-the-loom-t-shirts",    // localized, ascii lowercase + hyphens only, no extension
  "title": "…",  "description": "…",  "keywords": "…",
  "eyebrow": "T-shirts · Guide 2026",
  "h1": "…",
  "intro": "2–3 sentence intro (plain text or minimal HTML)",
  "quick_answer": "50–90 words, may contain <strong> and {{SHOP}} links",
  "body_html": "… see rules …",
  "faq": [ { "q": "…", "a": "…" } ],
  "related": ["size-guide", "printing", "cheapest"],
  "card_tag": "T-shirts",  "card_title": "≤ 70 chars", "card_desc": "≤ 160 chars",
  "date_published": "2026-09-11", "date_modified": "2026-09-11"
}
```

## Placeholders (the build script expands them — always use these, never hard-code marmaladeco.com URLs)
- `{{SHOP}}` → shop front page URL with tracking · `{{SHOP:/collections/hoodies-herre}}` → deep-link URL (use inside href="…")
- `{{SHOP|Marmalade Co.}}` / `{{SHOP:/collections/born|kids collection}}` → complete link tag with that anchor text (preferred in running text)
- `{{CTA|Lead sentence|Button label}}` → highlighted CTA box · `{{CTA:/collections/born|Lead|Button}}` → deep-link CTA
- `{{LINK:size-guide|anchor text}}` → internal link to the localized article with that key
- `{{PRICES}}` → generated pack price table (all products × 1/3/5/10 pcs, the shop's fixed pack prices incl. pickup-point shipping) from `content/prices.json`, auto-localized
- `{{PRICES:t-shirt,hoodie}}` → same table, only these product ids (t-shirt, v-neck, long-sleeve, tank-top, polo, shorts, sweatshirt, sweatpants, hoodie, zip-hoodie)
- `{{CALCULATOR}}` → interactive pack price calculator (product + quantity → estimated total from the cheapest combination of 1/3/5/10-packs + pickup-point shipping) linking to the product on marmaladeco.com
  Use PRICES + CALCULATOR in every article with buying / bulk / print intent. The weekly refresh only updates these blocks when price retrieval succeeds. Keep one table in the body and check it against the destination shop. Pickup delivery is already included. Check the title, summary, cards, FAQ and calls to action separately for stale prices. For printing, link to the local quote page and distinguish blank clothing from the quoted total.

## Article set (keys are fixed; `order` = number). Mirror the depth of the Danish originals in
`~/Documents/pepas-website/fruitoftheloom-dk/fruitoftheloom-upload/` (file named in brackets) but write for Europe.
1. `t-shirts` — models (Valueweight, Original, Heavy Cotton, Iconic), weights, sizes, prices [artikel-tshirts.html]
2. `hoodies` — which hoodie model (Classic, Lightweight, Premium, zip), weights, prices [artikel-hoodies.html + artikel-haettetroeje.html]
3. `sweatshirts` — crewneck guide, fit, weight, care, prices [artikel-sweatshirts.html + fruit-of-the-loom-sweatshirt.html]
4. `sweatpants` — jog pants / joggers, cuff vs open hem, prices [artikel-sweatpants.html]
5. `tracksuit` — cheap tracksuit / jogging set: how to combine hoodie + joggers, prices [artikel-joggingtoej.html]
6. `polo-shirts` — polo models, pique, 100 % cotton vs 65/35, workwear use [artikel-polo.html]
7. `long-sleeve` — long-sleeve tees, layering, prices [artikel-langaermet.html]
8. `shorts-summer` — shorts, tank tops, summer basics, prices [artikel-sommertoej.html]
9. `kids` — kids' sizes by height, models, prices [artikel-boernetoej.html]
10. `size-guide` — full size charts (tees, sweats, kids), how to measure, fit notes [artikel-stoerrelsesguide.html]
11. `quality` — honest quality assessment, materials, durability, shrinkage [artikel-kvalitet.html]
12. `vs-gildan` — Fruit of the Loom vs Gildan comparison [artikel-vs-gildan.html]
13. `history` — brand history 1851 → Berkshire Hathaway, Europe, Morocco factory [artikel-historie.html]
14. `sustainability` — is FOTL sustainable? certifications, cotton, factory practices [artikel-baeredygtighed.html]
15. `cheapest` — cheapest place to buy Fruit of the Loom in Europe (price comparison table) [artikel-billigste-fruit-of-the-loom.html]
16. `deals` — how to find low prices: quantity discounts, sales, outlet, what to avoid [artikel-billige-priser.html]
17. `printing` — clothing for printing / screen print / DTG / embroidery: which models work best [artikel-toej-med-tryk.html + artikel-bedste-toej-til-tryk.html]
18. `bulk-tshirts` — buying blank t-shirts in bulk for printing (events, merch), quantity pricing [artikel-bulk-tshirts-print.html]
19. `workwear` — company clothing / workwear with logo: models, print vs embroidery, cost per employee [artikel-firmatoej-med-logo.html + artikel-arbejdstoej.html + artikel-profilbeklaedning.html]
20. `team-hoodies` — class hoodies, leavers hoodies, club/team hoodies: how to order, timing, prices [artikel-klassetroejer.html + artikel-studietrojer.html]
21. `cheap-hoodies` — cheap hoodies compared (FOTL vs Gildan vs B&C vs fast fashion) [artikel-billige-haettetroejer.html]
22. `cheap-tshirts` — cheap t-shirts compared, what quality you get per euro [artikel-billige-tshirts-danmark.html]
23. `underwear` — Fruit of the Loom underwear & socks in Europe (note: boxers/briefs classic US line; in EU mainly socks/underwear basics) [artikel-undertoej.html]
24. `where-to-buy` — where to buy Fruit of the Loom in <country/region of this language>: online shops, marketplaces, physical chains, delivery times, returns (per-language local guide; EN version = Europe/Ireland overview) [artikel-aarhus.html for structure]

## site.json — index page for each language
Retailers list (`index.retailers`): Marmalade Co. (our own shop — say so) first (tags: recommended, cheapest, fast; type online; url https://marmaladeco.com/; domain marmaladeco.com; area = "Online · ships to <country>").
Then **6–9 real retailers relevant to that language's market**, each verified live with WebFetch (URL must load and show Fruit of the Loom). Good candidates: the official fruitoftheloom.eu shop, Amazon (.de/.fr/.it/.es/.nl/.pl), Zalando, About You, Otto, bol.com, Allegro, Spreadshirt, textile-wholesale shops (e.g. Textil-Großhandel, shirt-discount, Textildruck), sports chains that stock the brand. Physical chains only if verified. Types: online | store | chain. Tags optional: lowprice, store, fast.
`schema_desc` = one factual sentence for structured data.
`about`, `privacy`, `ui.footer_tagline`, `ui.not_affiliated`, `website_desc`, `org_desc` must state that Marmalade Co. (Skønheden i det simple ApS, CVR 44150875) publishes the site; the build sets Marmalade Co. as publisher/author in the JSON-LD.
Stats (4): number of verified retailers · "#1 pick: Marmalade Co." · "170+ years of brand history" · "2026 last updated".
