# Shelf & Spoon

Holistic apothecary app, book, and product line — rooted remedies, daily rhythms.

Shelf & Spoon is a standalone project (separate from House of Hands): a subscription app with **150 remedies, 150 protocols, and a 600-item Healing Kitchen glossary**, plus a planner and favorites. The content is written originally in our own words, drawing on African, Chinese, and Indian herbal traditions and Dr. Sebi's alkaline framework. Educational only — not medical advice, and nothing is presented as a cure.

This repository holds the project's content, business documents, and app data. The app itself is built and run separately; this repo is the source of truth for the library and the business side.

## What's in here

### `content/` — the library
- `remedies.md` — 150 original remedies, by shelf (respiratory, digestive, immune, nervous, skin, and more, including topicals, balms, and mixtures)
- `protocols.md` — 150 holistic protocols, each with an impact pyramid and a weekly plan
- `kitchen-glossary.md` — the Healing Kitchen glossary master file (572 entries; with the benefits guide below, 600 items total)
- `sebi-benefits-guide.md` — herbs, foods, and practices in the Sebi framework: pros, what they help with, watch-outs
- `apothecary-plan.md` — the original plan: shelves, pantry, book structure, safety rules
- `checklist-picks-remedies.md`, `checklist-picks-protocols.md` — the original topic picks the library was built from
- `glossary-batches/` — the per-tradition glossary drafting files (African, Chinese/Asian, Indian, minerals/foods, topicals), merged into the master glossary

### `business/` — the product line and the company
- `sourcing-and-starter-products.md` — priced sourcing list by supplier and the 8-product starter line (180 units, $1,078.03 first run, $3,360 retail)
- `tincture-day-1-start-pack.md` — the tincture-only first order (~$277), for the two glycerite tinctures that need 4–6 weeks to steep
- `supliful-first-test.md` — the print-on-demand test: two capsule products with draft labels and prices
- `llc-filing-walkthrough.md` — Nevada LLC filing, step by step (name verified available; not yet filed)

### `app-data/`
- `app-data.json` — the parsed library the app serves (150 remedies + 150 protocols)
- `parse_app_data.py` — regenerates `app-data.json` from the content files

### `brand/`
- `shelf-and-spoon-logo-cleaned.png` — the current logo (app header, sign-up, splash)
- `shelf-and-spoon-logo-green.png`, `shelf-and-spoon-logo-cream.png` — outline variants
- `shelf-and-spoon-logo-bold-green.png`, `shelf-and-spoon-logo-bold-cream.png` — bold filled-arch variants
- `shelf-and-spoon-wordmark-green.png`, `shelf-and-spoon-wordmark-cream.png` — wordmarks (Noto Serif Display SemiBold)

## Status

- **App:** built — splash, sign-up/login, subscription page, profile with favorites, planner, personalized home, remedy/protocol of the day, seasonal collections. Accounts and payments are still in the mock stage; wiring to real accounts and Apple/Google payments comes before store submission.
- **Brand:** name cleared (no exact-match business, app, or USPTO filing found; Nevada LLC name verified available Nov 28, 2026). Colors: forest green `#1d4030`, cream `#F7F2E7`, daytime beige `#ede4cc`. Logo and wordmark files are in `brand/` — `shelf-and-spoon-logo-cleaned.png` is the current logo (app header, sign-up, splash); the green/cream and bold variants are alternates.
- **Products:** 8-product handmade starter line priced and ready to order; sea moss gel and elderberry syrup stay handmade (no print-on-demand option exists for them). Nothing ordered yet.
- **Company:** "Shelf & Spoon LLC" not yet formed. Do not print "LLC" on a label or use it as the seller name until it exists.
- **Book:** working title *The Holistic Blueprint* — structure planned, shaping not started.

## Content boundary

Everything here is written originally. Reference books informed the structure and topic list only — no verbatim or reworded copying. Every remedy and protocol carries safety cautions and "traditionally used to support…" language; there are no cure claims.

## License

All rights reserved. This is a commercial project's working files, not open source.
