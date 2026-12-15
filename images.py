"""Crop and resize source photos into static/img/. Run once when photos change."""
from PIL import Image, ImageOps
U = "/mnt/user-data/uploads/"
OUT = "static/img/"

def crop(src, out, aspect, fx=.5, fy=.5, width=900, box=None):
    im = ImageOps.exif_transpose(Image.open(U + src)).convert("RGB")
    W, H = im.size
    if box is None:
        w = min(W, H * aspect); h = w / aspect
        x = min(max(fx * W - w / 2, 0), W - w); y = min(max(fy * H - h / 2, 0), H - h)
        box = (x, y, x + w, y + h)
    else:
        box = tuple(b * (W if i % 2 == 0 else H) for i, b in enumerate(box))
    im = im.crop(tuple(int(b) for b in box))
    im = im.resize((width, round(width * im.height / im.width)), Image.LANCZOS)
    im.save(OUT + out, "JPEG", quality=78, progressive=True)

# home hero and banners
crop("27cd5bef-image.jpg", "hero-listening-corner.jpg", .75, .5, .44, width=900)
crop("a4dc1b6b-image.jpg", "banner-record-players.jpg", 0, box=(.03, .27, .585, 1), width=900)
crop("4d92d642-image.jpg", "banner-plants.jpg", 1, .5, .5)
crop("766f819c-image.jpg", "banner-decor.jpg", 1, .5, .55)
crop("afa4fb50-image.jpg", "banner-incense.jpg", 1, .53, .5)
crop("7cb5af82-image.jpg", "banner-candles.jpg", 1, .5, .55)
crop("3a519d41-image.jpg", "banner-records.jpg", 1, .5, .45)
crop("a4dc1b6b-image.jpg", "banner-guides.jpg", 0, box=(0, .2, .58, .965), width=900)
# guide headers
crop("ed110ee1-image.jpg", "guide-turntable.jpg", 1, .5, .6)
crop("c6342103-image.jpg", "guide-low-light.jpg", 1, .72, .38)
crop("9b884127-image.jpg", "guide-incense-candles.jpg", 1, .55, .62)
# products
for src, out, fx, fy, *bx in [
    ("09d064df-image.jpg", "pothos.jpg", .6, .6), ("73fcd175-image.jpg", "snake-plant.jpg", .45, .62),
    ("b64b2c61-image.jpg", "spider-plant.jpg", .5, .5), ("1be8cf19-image.jpg", "macrame-hanger.jpg", 0, 0, (.49, .37, .81, .73)),
    ("af1a5758-image.jpg", "lava-lamp.jpg", .5, .5), ("1f6b6581-image.jpg", "salt-lamp.jpg", .5, .55),
    ("7cb5af82-image.jpg", "taper-candles.jpg", .5, .5)]:
    crop(src, out, 4 / 3, fx, fy, width=720, box=bx[0] if bx else None)
