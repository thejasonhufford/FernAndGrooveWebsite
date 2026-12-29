"""Build the Fern & Groove static site from products.json into dist/.

Usage: python3 build.py
Set AMAZON_TAG in the environment to override the tag in products.json.
"""
import html, json, os, re, shutil
from urllib.parse import quote_plus

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
data = json.load(open(os.path.join(ROOT, "products.json")))
site, cats = data["site"], data["categories"]
guides = json.load(open(os.path.join(ROOT, "guides.json")))
TAG = os.environ.get("AMAZON_TAG", site["amazon_tag"])
# Pinterest site claim: paste the content="..." value from Pinterest into products.json -> site.pinterest_verify
PIN_META = f'\n<meta name="p:domain_verify" content="{html.escape(site["pinterest_verify"])}"/>' if site.get("pinterest_verify") else ""
# Per-channel Amazon tracking IDs. A visitor who arrives with ?src=pin or ?src=ig
# (set in pin links and the Instagram bio link) gets that channel's tag on every
# Amazon link for the rest of the visit. Everyone else keeps the default TAG.
CHANNEL_TAGS = site.get("channel_tags", {})
CHANNEL_JS = ("""<script>(function(){var m=%s,d=%s,s=null;
try{s=new URLSearchParams(location.search).get("src")}catch(e){}
if(s&&m[s]){try{sessionStorage.setItem("fg_src",s)}catch(e){}}
else{try{s=sessionStorage.getItem("fg_src")}catch(e){s=null}}
if(!s||!m[s])return;
document.querySelectorAll('a[href*="amazon.com"]').forEach(function(a){try{var u=new URL(a.href);
if(u.searchParams.get("tag")===d){u.searchParams.set("tag",m[s]);a.href=u.toString()}}catch(e){}});
})();</script>""" % (json.dumps(CHANNEL_TAGS), json.dumps(TAG))) if CHANNEL_TAGS else ""
e = html.escape

ICONS = {
 "cushion": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="12" width="36" height="26" rx="9" fill="#d9541e"/><path d="M6 21h36M6 29h36M15 12v26M24 12v26M33 12v26" stroke="#e6a822" stroke-width="2.5" opacity=".85"/></svg>',
 "leaf": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 44V20" stroke="#566b2b" stroke-width="3" fill="none"/><path d="M24 22C10 22 6 10 8 4c10 0 18 6 16 18z" fill="#7a9440"/><path d="M24 30c12 0 16-10 15-16-9 0-16 5-15 16z" fill="#566b2b"/></svg>',
 "lamp": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M18 4h12l6 30H12z" fill="#d9541e"/><circle cx="22" cy="16" r="4" fill="#e6a822"/><circle cx="27" cy="26" r="5" fill="#e6a822"/><path d="M12 34h24l-4 10H16z" fill="#6b2d4a"/></svg>',
 "smoke": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 42h36" stroke="#8a5530" stroke-width="5" stroke-linecap="round"/><path d="M14 40 32 18" stroke="#6a3d1f" stroke-width="3"/><circle cx="32" cy="18" r="3" fill="#d9541e"/><path d="M33 14c-4-3 4-5 0-8" stroke="#a08a70" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>',
 "candle": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4c5 6 5 11 0 14-5-3-5-8 0-14z" fill="#e6a822"/><path d="M24 9c2 3 2 6 0 8-2-2-2-5 0-8z" fill="#d9541e"/><path d="M24 18v4" stroke="#2b1a0f" stroke-width="2"/><rect x="15" y="22" width="18" height="20" rx="2" fill="#f4e4c1" stroke="#c9a873" stroke-width="2"/><rect x="11" y="41" width="26" height="4" rx="2" fill="#a86b3f"/></svg>',
 "vinyl":'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21" fill="#1a1210"/><circle cx="24" cy="24" r="15" fill="none" stroke="#3a2a22"/><circle cx="24" cy="24" r="7" fill="#d9541e"/><circle cx="24" cy="24" r="1.5" fill="#f4e4c1"/></svg>',
 "turntable": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="3" y="10" width="42" height="30" rx="4" fill="#8a5530"/><circle cx="20" cy="25" r="11" fill="#1a1210"/><circle cx="20" cy="25" r="4" fill="#d9541e"/><path d="M39 14v14l-9 6" stroke="#f4e4c1" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>',
}

HERO = """<svg viewBox="0 0 600 460" role="img" aria-label="A vinyl record spinning out of its sleeve beside a trailing pothos in a terracotta pot and a stick of incense on a wooden shelf">
<circle cx="300" cy="340" r="300" fill="#d9541e"/><circle cx="300" cy="340" r="235" fill="#ef8a2e"/><circle cx="300" cy="340" r="170" fill="#f4c766"/>
<rect x="60" y="112" width="220" height="220" rx="4" fill="#6b2d4a"/><rect x="60" y="112" width="220" height="10" fill="#87405f"/>
<circle cx="150" cy="222" r="62" fill="none" stroke="#e6a822" stroke-width="10"/><circle cx="150" cy="222" r="38" fill="none" stroke="#d9541e" stroke-width="10"/><circle cx="150" cy="222" r="14" fill="#f4e4c1"/>
<g class="spin" style="transform-box:fill-box;transform-origin:center"><circle cx="310" cy="222" r="108" fill="#1a1210"/>
<circle cx="310" cy="222" r="96" fill="none" stroke="#33241c" stroke-width="2"/><circle cx="310" cy="222" r="82" fill="none" stroke="#33241c" stroke-width="2"/><circle cx="310" cy="222" r="68" fill="none" stroke="#33241c" stroke-width="2"/><circle cx="310" cy="222" r="54" fill="none" stroke="#33241c" stroke-width="2"/>
<path d="M310 122a100 100 0 0 1 86 50" stroke="#fff" stroke-opacity=".22" stroke-width="10" fill="none" stroke-linecap="round"/>
<circle cx="310" cy="222" r="34" fill="#d9541e"/><path d="M290 210h40" stroke="#f4e4c1" stroke-width="4" stroke-linecap="round"/><circle cx="310" cy="222" r="4" fill="#f4e4c1"/></g>
<rect x="20" y="330" width="560" height="22" rx="3" fill="#8a5530"/><rect x="20" y="330" width="560" height="5" fill="#a86b3f"/><rect x="20" y="352" width="560" height="108" fill="#4e2c16"/>
<ellipse cx="300" cy="352" rx="260" ry="5" fill="#2b1a0f" opacity=".35"/>
<path d="M458 252c-30-40-10-90 4-110M470 252c10-50 40-80 70-90M462 252c-40-20-70-10-90 6" stroke="#3f5420" stroke-width="4" fill="none"/>
<g fill="#7a9440"><ellipse cx="462" cy="150" rx="14" ry="22" transform="rotate(-10 462 150)"/><ellipse cx="530" cy="168" rx="14" ry="22" transform="rotate(60 530 168)"/><ellipse cx="378" cy="250" rx="13" ry="20" transform="rotate(-70 378 250)"/><ellipse cx="448" cy="200" rx="12" ry="19" transform="rotate(-30 448 200)"/></g>
<g fill="#566b2b"><ellipse cx="500" cy="200" rx="13" ry="21" transform="rotate(40 500 200)"/><ellipse cx="420" cy="232" rx="12" ry="19" transform="rotate(-55 420 232)"/></g>
<path d="M505 262c30 20 30 70 20 110 0 30 10 50 0 70" stroke="#3f5420" stroke-width="3.5" fill="none"/>
<g fill="#7a9440"><ellipse cx="531" cy="300" rx="10" ry="15" transform="rotate(30 531 300)"/><ellipse cx="520" cy="370" rx="10" ry="15" transform="rotate(-30 520 370)"/><ellipse cx="533" cy="420" rx="10" ry="15" transform="rotate(25 533 420)"/></g>
<path d="M415 262h90l-10 68h-70z" fill="#c8642e"/><path d="M460 262h45l-10 68h-35z" fill="#a84f22"/><rect x="406" y="250" width="108" height="16" rx="3" fill="#dd7e44"/>
<ellipse cx="170" cy="326" rx="70" ry="7" fill="#e9d2a6"/><path d="M110 324 192 246" stroke="#6a3d1f" stroke-width="3.5"/><circle cx="192" cy="246" r="4" fill="#ff7a2e"/>
<path class="smoke" d="M194 240c-14-16 14-26 0-44s14-28 2-46" stroke="#fff" stroke-opacity=".75" stroke-width="3.5" fill="none" stroke-linecap="round"/>
</svg>"""

def link(q):
    return f"https://www.amazon.com/s?k={quote_plus(q)}&tag={quote_plus(TAG)}"

def page(title, body, current=None, desc=""):
    links = "".join(
        f'<a href="{c["slug"]}.html"{" aria-current=page" if c["slug"]==current else ""}>{e(c["name"])}</a>'
        for c in cats) + f'<a href="shop-the-look.html"{" aria-current=page" if current=="looks" else ""}>Shop the look</a>' + f'<a href="guides.html"{" aria-current=page" if current=="guides" else ""}>Guides</a>'
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="A groovy, 1970s-styled affiliate shop guide for houseplants, boho home decor, incense, candles, vinyl records and record players. Visitors browse curated picks by category and follow links to buy on Amazon. Warm mustard, orange, plum and olive colours with warm lifestyle photos.">
<meta name="description" content="{e(desc or site['tagline'])}">{PIN_META}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&family=Shrikhand&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
</head><body>
<nav><div class="wrap"><a class="logo" href="index.html">{e(site['name'])}</a><div class="links">{links}</div></div></nav>
{body}
<footer class="band"><div class="wrap">
<p><b>{e(site['name'])}</b>: {e(site['tagline'])}</p>
<p>As an Amazon Associate I earn from qualifying purchases. <a href="disclosure.html">How this site makes money</a></p>
</div></footer>
{CHANNEL_JS}
</body></html>"""

def md(t):
    t = e(t)
    t = re.sub(r"\[\[(.+?)\|(.+?)\]\]", lambda m: f'<a href="{e(link(html.unescape(m[2])))}" rel="sponsored nofollow noopener" target="_blank">{m[1]}</a>', t)
    t = re.sub(r"\[(.+?)\]\(([\w.-]+\.html)\)", r'<a href="\2">\1</a>', t)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)

def guide_card(g):
    return f"""<a class="gcard" href="{g['slug']}.html"><img src="img/{g['img']}" alt="" loading="lazy" width="900" height="900"><b>{e(g['title'])}</b><span>{e(g['summary'])}</span></a>"""

def card(p, icon):
    pic = f'<img src="img/{p["img"]}" alt="{e(p["name"])}" loading="lazy" width="720" height="540">' if p.get("img") else ICONS[icon]
    badge = f'<span class="badge">{e(p["badge"])}</span>' if p.get("badge") else ""
    return f"""<article class="item"><div class="pic">{pic}</div>{badge}
<h3>{e(p['name'])}</h3><p>{e(p['blurb'])}</p>
<a class="btn" href="{e(link(p['query']))}" rel="sponsored nofollow noopener" target="_blank">See it on Amazon</a></article>"""

def build():
    shutil.rmtree(DIST, ignore_errors=True)
    os.makedirs(DIST)
    shutil.copy(os.path.join(ROOT, "static", "style.css"), DIST)
    shutil.copytree(os.path.join(ROOT, "static", "img"), os.path.join(DIST, "img"))
    # favicon, apple-touch-icon and other files served from the site root
    for f in os.listdir(os.path.join(ROOT, "static", "root")):
        shutil.copy(os.path.join(ROOT, "static", "root", f), DIST)

    tiles = "".join(
        f'<a href="{c["slug"]}.html">{ICONS[c["icon"]]}{e(c["name"])}<span>{len(c["products"])} picks</span></a>'
        for c in cats)
    sections = "".join(f"""<section class="band"><div class="wrap">
<div class="head"><h2>{e(c['name'])}</h2><a class="btn ghost" href="{c['slug']}.html">All {e(c['name'].lower())}</a></div>
<div class="grid">{''.join(card(p, c['icon']) for p in c['products'][:3])}</div></div></section>""" for c in cats)
    steps = [
        ("Pick a corner", "Somewhere near an outlet and a window, with a low shelf or crate for the turntable."),
        ("Start the music", "An automatic turntable and a pair of powered speakers. Two or three albums you already love."),
        ("Add something living", "A pothos on the shelf or a snake plant on the floor. Hang a second plant in macramé for height."),
        ("Set the light", "Turn off the overhead light. Use a salt lamp, a lava lamp or a rattan shade instead."),
        ("Light one stick", "Nag champa in a long ash catcher, window cracked, then drop the needle."),
    ]
    allp={p['name']:(p,c['icon']) for c in cats for p in c['products']}
    favs="".join(card(*allp[n]) for n in site.get('favorites',[]) if n in allp)
    home = f"""<header class="band hero"><div class="wrap">
<div><img class="brandlogo" src="img/logo-main.webp" alt="Fern &amp; Groove" width="720" height="565">
<h1>Good plants, warm light, records on repeat</h1>
<p>Hand-picked houseplants, boho decor, incense, candles and vinyl gear for a slower, groovier home. Everything here is something we'd put in our own listening corner.</p>
<div class="row"><a class="btn" href="plants.html">Start with a plant</a><a class="btn ghost" href="record-players.html">Find a turntable</a></div></div>
<img class="heroimg" src="img/hero-sunroom.jpg" alt="A plant-filled 70s sunroom with a rattan peacock chair, a big monstera and paper lanterns, and a record spinning while rain falls outside" width="900" height="1200"></div></header>
<section class="band"><div class="wrap"><div class="head"><h2>Fan favorites</h2><a class="btn ghost" href="shop-the-look.html">Shop the look</a></div>
<p>The picks people click most, from a first turntable to an easy plant.</p>
<div class="grid">{favs}</div></div></section>
<section class="band"><div class="wrap"><h2>A fresh start for the new year</h2>
<p>Short grey days are the best time to bring something green inside. Start with one easy, low-light plant, give your listening corner a reset, and keep the evenings slow until spring.</p>
<div class="row"><a class="btn" href="low-light-plants.html">Low-light plants</a><a class="btn ghost" href="cozy-winter-evening.html">A cozy winter night in</a></div></div></section>
<section class="band"><div class="wrap"><h2>Wander by vibe</h2><div class="cats">{tiles}</div>
<p class="sample">Picks are chosen for the vibe. Check current prices on Amazon.</p></div></section>
<section class="band guide"><div class="wrap"><h2>Build a listening corner in an afternoon</h2>
<ol class="steps">{''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in steps)}</ol></div></section>
<section class="band"><div class="wrap"><div class="head"><h2>Guides</h2><a class="btn ghost" href="guides.html">All guides</a></div>
<div class="guides">{''.join(guide_card(g) for g in guides)}</div></div></section>
{sections}"""
    open(os.path.join(DIST, "index.html"), "w").write(page(site["name"], home))

    for c in cats:
        note = f'<p class="note">{e(c["note"])}</p>' if c.get("note") else ""
        body = f"""<header class="band hero"><div class="wrap">
<div><h1>{e(c['name'])}</h1><p>{e(c['intro'])}</p></div><img class="heroimg sq" src="img/{c['img']}" alt="{e(c['alt'])}" width="900" height="900"></div></header>
<section class="band"><div class="wrap">{note}<div class="grid">{''.join(card(p, c['icon']) for p in c['products'])}</div></div></section>"""
        open(os.path.join(DIST, f"{c['slug']}.html"), "w").write(
            page(f"{c['name']} | {site['name']}", body, c["slug"], c["intro"]))


    looks = data.get("looks", [])
    jump = "".join(f'<a class="btn ghost" href="#{l['slug']}">{e(l['title'].replace('The ','',1).capitalize())}</a>' for l in looks)
    lsec = "".join(f"""<section class="band" id="{l['slug']}"><div class="wrap">
<div class="look"><img class="heroimg sq" src="img/{l['img']}" alt="{e(l['alt'])}" loading="lazy" width="900" height="900">
<div><p class="sample">{e(l['video'])}</p><h2>{e(l['title'])}</h2><p>{e(l['intro'])}</p></div></div>
<div class="grid">{''.join(card(p, p.get('icon','lamp')) for p in l['items'])}</div></div></section>""" for l in looks)
    sl = f"""<header class="band hero"><div class="wrap"><div><h1>Shop the look</h1>
<p>Loved one of our cozy scenes? Here are the pieces that bring each room home: the turntables, throws, lamps and plants that make it feel that way.</p>
<div class="row">{jump}</div></div><img class="heroimg sq" src="img/look-mountain-cabin.jpg" alt="A cozy 80s mountain cabin living room with a curved cream couch, a knit blanket and snow falling outside" width="900" height="900"></div></header>
{lsec}
<section class="band"><div class="wrap"><p class="sample">The room scenes are AI-generated stills from our ambience videos. Products are similar picks, not the exact items shown. Check current prices on Amazon.</p></div></section>"""
    open(os.path.join(DIST, "shop-the-look.html"), "w").write(page(f"Shop the look | {site['name']}", sl, "looks", "Shop the cozy rooms from our ambience videos: turntables, throws, lamps and plants for a foggy cabin, a snowy lodge and a plant-filled sunroom."))

    gi = f"""<header class="band hero"><div class="wrap"><div><h1>Guides</h1>
<p>Plain-spoken how-tos for records, plants and a cozy, slow-living home.</p></div><img class="heroimg sq" src="img/banner-guides-lake.jpg" alt="A record player, a portable CD player and a steaming mug by a big window looking out on a foggy lake and a wooden dock" width="900" height="900"></div></header>
<section class="band"><div class="wrap"><div class="guides">{''.join(guide_card(g) for g in guides)}</div></div></section>"""
    open(os.path.join(DIST, "guides.html"), "w").write(page(f"Guides | {site['name']}", gi, "guides"))
    for g in guides:
        secs = "".join(f"<h2>{e(x['h'])}</h2>" + "".join(f"<p>{md(t)}</p>" for t in x["p"]) for x in g["sections"])
        more = "".join(guide_card(o) for o in guides if o is not g)
        body = f"""<header class="band hero"><div class="wrap"><div><h1>{e(g['title'])}</h1><p>{e(g['summary'])}</p></div><img class="heroimg sq" src="img/{g['img']}" alt="{e(g['alt'])}" width="900" height="900"></div></header>
<article class="band"><div class="wrap prose article"><p class="sample">This guide contains affiliate links. If you buy through them, Fern &amp; Groove may earn a commission at no extra cost to you.</p>{secs}</div></article>
<section class="band"><div class="wrap"><h2>More guides</h2><div class="guides">{more}</div></div></section>"""
        open(os.path.join(DIST, f"{g['slug']}.html"), "w").write(page(f"{g['title']} | {site['name']}", body, "guides", g["summary"]))

    disc = f"""<section class="band"><div class="wrap prose"><h1>How this site makes money</h1>
<p>{e(site['name'])} is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program that lets sites earn fees by linking to Amazon.com.</p>
<p>As an Amazon Associate I earn from qualifying purchases. When you buy through a link here, the price you pay is the same, and a small commission helps keep the site running.</p>
<p>Prices and availability change often, so this site doesn't list prices. Check the current price on Amazon before you buy.</p>
<p>Lifestyle and plant photos are from Pexels and show the general type of item, not the exact product sold on Amazon. The cozy room scenes are AI-generated stills from our ambience videos.</p></div></section>"""
    open(os.path.join(DIST, "disclosure.html"), "w").write(page(f"Disclosure | {site['name']}", disc))

    nf = """<section class="band"><div class="wrap prose"><h1>Page not found</h1>
<p>That page has wandered off, like a stylus skipping a groove. Try the home page or the guides.</p>
<div class="row"><a class="btn" href="/">Home</a><a class="btn ghost" href="/guides">Guides</a></div></div></section>"""
    open(os.path.join(DIST, "404.html"), "w").write(page(f"Page not found | {site['name']}", nf))

    # Clean URLs and canonical tags. Cloudflare serves /plants for plants.html and redirects the
    # .html form, so internal links point straight at the clean URL (no redirect hop), and every
    # page names its one official address so ?src= tracking links and .html variants aren't
    # treated as duplicates by search engines. Assets become root-relative so the 404 page works
    # at any depth.
    base_url = site["url"].rstrip("/")
    def clean(m):
        slug, frag = m.group(1), m.group(2) or ""
        return f'href="/{"" if slug == "index" else slug}{frag}"'
    for f in os.listdir(DIST):
        if not f.endswith(".html"): continue
        p = os.path.join(DIST, f); h = open(p).read()
        h = re.sub(r'href="([\w-]+)\.html(#[^"]*)?"', clean, h)
        h = h.replace('href="style.css"', 'href="/style.css"').replace('src="img/', 'src="/img/')
        if f != "404.html":
            slug = f[:-5]
            h = h.replace("</head>", f'<link rel="canonical" href="{base_url}/{"" if slug == "index" else slug}">\n</head>', 1)
        else:
            h = h.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
        open(p, "w").write(h)

    # sitemap.xml and robots.txt. Cloudflare serves pages without .html
    # (html_handling: auto-trailing-slash), so the sitemap lists those clean URLs.
    base = site["url"].rstrip("/")
    pages = sorted(f[:-5] for f in os.listdir(DIST) if f.endswith(".html") and f != "404.html")
    urls = "".join(f"<url><loc>{base}/{'' if p == 'index' else p}</loc></url>\n" for p in pages)
    open(os.path.join(DIST, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n")
    print("Built", len(os.listdir(DIST)), "files in", DIST)

if __name__ == "__main__":
    build()
