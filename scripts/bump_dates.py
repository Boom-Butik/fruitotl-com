#!/usr/bin/env python3
"""List candidates for editorial review without changing publication dates.

Existing weekly commands still accept keys, --set A/B/C, --oldest N and --index.
Update date_modified only in the language versions actually revised.
"""
import argparse, json, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
SETS = {
    "A": ["cheapest", "cheap-tshirts", "cheap-hoodies", "printing", "t-shirts"],
    "B": ["hoodies", "team-hoodies", "workwear", "tracksuit", "size-guide"],
    "C": ["sweatshirts", "sweatpants", "quality", "vs-gildan", "where-to-buy"],
}

def all_articles():
    out = {}
    for f in glob.glob(os.path.join(CONTENT, "*", "articles", "*.json")):
        d = json.load(open(f, encoding="utf-8"))
        out.setdefault(d["key"], []).append((f, d))
    return out

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("keys", nargs="*")
    parser.add_argument("--index", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--set", choices=SETS)
    group.add_argument("--oldest", type=int)
    args = parser.parse_args()
    arts = all_articles()
    keys = args.keys
    if args.set:
        keys = SETS[args.set]
    elif args.oldest is not None:
        if args.oldest < 1:
            parser.error("--oldest requires a positive count")
        oldest = sorted(arts, key=lambda key: min(d["date_modified"] for _, d in arts[key]))
        keys = oldest[:args.oldest]
    if not keys and not args.index:
        parser.error("Choose article keys, --set, --oldest or --index")
    print("Review candidates only. No dates changed.")
    for key in keys:
        if key not in arts:
            print(f"warn: key {key} not found")
            continue
        print(f"{key}: {len(arts[key])} language versions")
    if args.index:
        print("Review index pages separately.")

if __name__ == "__main__":
    main()
