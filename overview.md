# Fern & Groove: overview

Static 1970s-style Amazon Associates site: "Plants, vinyl, incense and slow living for a mellow home."

## Status (updated 2026-12-17)

| Item | Status |
|---|---|
| Domain | fernandgroove.com |
| Site | Live |
| Hosting | Cloudflare. Every push to `main` builds and deploys automatically. Don't upload files by hand: a manual upload replaces the GitHub build. |
| Domain registrar and renewal date | **TBD: ask Jason** |
| Amazon Associates tag | fernandgroove-20 |
| Associates 180-day window | Started 2026-12-14. Deadline about **2027-06-12** (180 days). Need **3 qualifying sales** by then or the account closes. Confirm the exact date in Associates Central. |

Note: purchases by you, family or anyone in your household through your own links don't count and break the Associates rules. Sales have to come from real visitors.

## Earnings, costs and sales

This repo is public, so earnings, costs and sales counts are not kept here. They live in the private Finance project.

## Source

- `python3 build.py` builds the site into `dist/`. `AMAZON_TAG` env var overrides the tag.
- `products.json`: 41 products in 6 categories (plants, decor, incense, candles, records, record players).
- `guides.json`: 6 guides. `[[Display name|amazon search]]` becomes an affiliate link; `[text](page.html)` is an internal link; `**bold**`.
- `images.py`: crops source photos into `static/img/` (18 JPGs, Pexels lifestyle photos, not Amazon images).
- `static/style.css`: mustard, orange, plum, olive; Shrikhand headings, Nunito body.

## Guides

1. A cozy winter night in, 70s style (`cozy-winter-evening`), added 2026-12-14
2. Gifts for the record lover in your life (`gifts-for-record-lovers`), added 2026-12-14
3. Gifts for plant people, with pet-safe picks (`gifts-for-plant-lovers`), added 2026-12-14
4. Your first turntable setup, start to finish (`first-turntable-setup`)
5. Low-light houseplants that are hard to kill (`low-light-plants`)
6. Incense and candles: how to burn them well and safely (`incense-and-candles`)

The three new guides reuse category banner photos. A unique photo for each would look better.

## Compliance checklist (every change)

- Footer disclosure on every page linking to `disclosure.html`.
- Affiliate notice at the top of each guide.
- Amazon Services LLC Associates statement on `disclosure.html`.
- No prices and no Amazon product images unless pulled through approved Amazon tools.
- Pet-toxicity notes on plants (and salt lamps); fire-safety notes on candles, incense and lava lamps.

## Open items

- Note the domain registrar and renewal date.
- Seasonal guides should come down or be refreshed after the holidays; gift guides can be reworked for Valentine's Day and Mother's Day before the June deadline.
- Traffic: share the new gift guides (Pinterest, Reddit communities where allowed, friends) since the first 3 sales need real visitors.
- Optional: add Google Search Console and a simple analytics tool.

## Changelog

- 2026-12-17: Removed a stray source zip from the repo. Moved earnings and costs out of this public file into the Finance project. Optional Pinterest verification setting proposed in PR #3.
- 2026-12-14: Added 3 guides (cozy winter evening, record lover gifts, plant people gifts) and 6 products (watering can, moisture meter, knit throw, flameless LED candles, record crate, outer sleeves). Created overview.md.
