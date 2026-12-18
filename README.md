# Fern & Groove

Plants, vinyl, incense and slow living for a mellow home. A static 1970s-style Amazon Associates site for fernandgroove.com.

## Build the site

You need Python 3. From this folder run:

```
python3 build.py
```

The finished website appears in `dist/`. Upload the contents of `dist/` to your web host. `dist/` is not stored in this repo because it is rebuilt from the source every time.

To use a different Amazon Associates tag (the default is `fernandgroove-20`):

```
AMAZON_TAG=yourtag-20 python3 build.py
```

## Pinterest

To claim the site on Pinterest, paste the code from Pinterest's HTML tag (the part inside `content="..."`) into `pinterest_verify` in the `site` section of `products.json`. Every page then carries the tag. Leave it empty to leave it out.

## Hosting

The site is hosted on Cloudflare. `wrangler.jsonc` tells Cloudflare to run `python3 build.py` and serve the `dist/` folder. Every change pushed to `main` redeploys the site automatically.

## What's in here

- `products.json`: the product picks and categories
- `guides.json`: the guides. `[[Display name|amazon search]]` becomes an affiliate link
- `build.py`: turns the JSON into HTML pages in `dist/`
- `images.py`: image helper
- `static/style.css` and `static/img/`: styles and photos
- `overview.md`: project status, hosting, Associates status and open items

## Compliance

Every page must keep the footer disclosure linking to `disclosure.html`, each guide keeps its affiliate notice at the top, and `disclosure.html` keeps the Amazon Services LLC statement. Don't add prices or Amazon product images unless they come through approved Amazon tools.
