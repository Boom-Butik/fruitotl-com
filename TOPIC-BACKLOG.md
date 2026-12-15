# Topic backlog — new articles for the automation

The scheduled job considers the FIRST unchecked line and publishes it only when it solves a concrete need that none of
our existing pages in the same language covers. Search `content/<lang>/articles/` and `page_query` in `data/gsc.json` first.
If a page already answers it, extend that page and mark the line `[~]` with its key. Page count is not a goal: skip the week
when nothing qualifies. Publish in at most two languages first, chosen by documented local demand, and add a language only
with its own documented demand. Do not translate into all languages by default. `[~]` = belongs on the named page.
After publishing, change `[ ]` to `[x]` with the date. Keys must be new, lowercase, hyphens only.
Each new article gets `order` = highest existing order + 1. Research facts with WebFetch; follow CONTENT-BRIEF.md.

**Priority: commercial search intent** — people who want to BUY Fruit of the Loom cheaply, in bulk, or for printing.
Every article must answer "what does it cost for N pieces" with concrete numbers: the {{PRICES}} table (1 / 3 / 5 / 10 pcs,
Marmalade Co.'s fixed pack prices from content/prices.json incl. pickup-point shipping €6, free from €80) and {{CALCULATOR}}.
For 10+ pcs the shop makes a personal quote — never invent per-piece prices for 50 / 100 / 250 pcs.
When Search Console data exists (see scripts/gsc_report.py), topics with real impressions go to the TOP of this list.

## Bulk & wholesale (highest priority)
- [x] (2026-09-15) `wholesale` — Fruit of the Loom wholesale in Europe: who can buy wholesale, minimums, VAT, cheapest route for small businesses
- [x] (2026-09-22) `bulk-hoodies` — Buying hoodies in bulk (10–500 pcs): price per piece, colours, sizes mix, delivery time
- [x] (2026-09-29) `price-per-100` — What do 100 Fruit of the Loom t-shirts cost? Full price breakdown blank vs printed
- [x] (2026-10-06) `blank-t-shirts` — Blank t-shirts for printing: best Fruit of the Loom blanks and where to buy them cheap
- [x] (2026-10-16) `event-t-shirts` — T-shirts for events and festivals: quantities, colours, lead times, cost per guest

## Print & custom
- [x] (2026-10-21) `custom-hoodies-cheap` — Cheap custom printed hoodies: blank + print cost, minimum orders, DIY vs print shop
- [~] `screen-print-vs-dtg` — Screen printing vs DTG vs vinyl vs embroidery: price per piece at 10, 50, 250 pcs → `printing`
- [ ] `print-on-demand` — Print on demand with Fruit of the Loom blanks: margins, when bulk buying beats POD
- [~] `diy-printing` — DIY printing at home (iron-on, vinyl, screen kit) on Fruit of the Loom tees → `printing`
- [~] `sports-club-kit` — Sports club and training kit with logo: tees, hoodies, joggers — cost per player → `team-hoodies`
- [~] `staff-uniform-restaurant` — Staff t-shirts and polos for cafés, restaurants and shops → `workwear`
- [~] `hen-party-shirts` — Hen / stag party t-shirts: ordering printed tees cheaply for groups → `event-t-shirts`
- [~] `festival-merch` — Band & festival merch on a budget: blanks, print methods, minimum quantities → `event-t-shirts`
- [~] `charity-run-shirts` — Charity-run t-shirts: cheapest way to kit out participants → `event-t-shirts`

## Cheap / comparison
- [ ] `vs-b-and-c` — Fruit of the Loom vs B&C: quality, fit, price and print results
- [ ] `vs-stanley-stella` — Fruit of the Loom vs Stanley/Stella: conventional vs organic, price per piece
- [ ] `vs-russell` — Fruit of the Loom vs Russell: sweats and polos compared
- [~] `white-t-shirt` — Best plain white t-shirt 2026: see-through test, weight, price per piece → `t-shirts`
- [~] `black-hoodie` — Best black hoodie under €25: colour fastness, weight, price → `hoodies`
- [~] `hoodie-vs-sweatshirt` — Hoodie vs crewneck: which to buy, weights and prices compared → `sweatshirts`
- [~] `cotton-weights-explained` — g/m² explained: 145, 165, 195 and 280 g/m² for tees and sweats → `quality`

## Fit & care
- [~] `plus-size` — Fruit of the Loom in 3XL–5XL: models, measurements, where to buy → `size-guide`
- [~] `womens-fit` — Lady-Fit vs unisex: sizing and prices → `size-guide`
- [~] `oversized-hoodie` — How to get an oversized fit (size up, which models, measurements) → `hoodies`
- [ ] `care-guide` — Washing Fruit of the Loom so it doesn't shrink or pill (incl. printed items)
- [~] `school-uniform-basics` — PE kit and uniform basics: which items and sizes → `kids`

## Seasonal (only publish in season)
- [ ] `christmas-jumper-diy` — DIY Christmas sweatshirt with print (publish Oct–Nov)
- [ ] `back-to-school` — Back-to-school basics on a budget (publish Jul–Aug)
- [~] `summer-event-tees` — Lightweight event tees for summer heat (publish Apr–Jun) → `event-t-shirts`
