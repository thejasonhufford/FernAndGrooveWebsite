# Fern & Groove: overview

Static 1970s-style Amazon Associates site: "Plants, vinyl, incense and slow living for a mellow home."

## Status (updated 2026-12-16)

| Item | Status |
|---|---|
| Domain | fernandgroove.com |
| Site | Live |
| Hosting | Cloudflare Workers (static assets), auto-deploys from GitHub repo thejasonhufford/FernAndGrooveWebsite on every push to main. Free plan, $0. |
| Domain registrar and renewal date/cost | Cloudflare Registrar, bought 2026-12-14, renews **2027-12-14**, $11.17/year |
| Amazon Associates tag | fernandgroove-20 |
| Associates 180-day window | Started 2026-12-14. Deadline about **2027-06-12** (180 days). Need **3 qualifying sales** by then or the account closes. Confirm the exact date in Associates Central. |
| Qualifying sales so far | **0 (ask Jason for updates)** |

Note: purchases by you, family or anyone in your household through your own links don't count and break the Associates rules. Sales have to come from real visitors.

## Earnings and costs

Affiliate income is surplus, never budgeted income. Budget decisions happen in the Finance project. At each payout, set aside money for taxes (likely self-employment income with no withholding; confirm with a tax pro).

| Date | Clicks | Orders | Earnings | Payout | Notes |
|---|---|---|---|---|---|
| (none yet) | | | | | |

| Cost | Amount | Frequency | Notes |
|---|---|---|---|
| Domain (fernandgroove.com) | $11.17 | yearly | |
| Hosting (Cloudflare Workers) | $0 | free plan | |

Net position to date: -$11.17 (one year of domain; no earnings yet).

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

- Attach fernandgroove.com (and www) to the Worker under Settings > Domains & Routes. Future content changes go to the GitHub repo.
- Seasonal guides should come down or be refreshed after the holidays; gift guides can be reworked for Valentine's Day and Mother's Day before the June deadline.
- Traffic: share the new gift guides (Pinterest, Reddit communities where allowed, friends) since the first 3 sales need real visitors.
- Optional: add Google Search Console and a simple analytics tool.

## Changelog

- 2026-12-14: Added 3 guides (cozy winter evening, record lover gifts, plant people gifts) and 6 products (watering can, moisture meter, knit throw, flameless LED candles, record crate, outer sleeves). Created overview.md.
- 2026-12-16: Recorded hosting (Cloudflare Workers, free) and domain (Cloudflare Registrar, $11.17/year, renews 2027-12-14).
