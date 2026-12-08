#!/usr/bin/env python3
"""Builds every page of the Pressure Wash of Palm Beach demo.

Run from the repo root:  python3 tools/build.py
Layout, components and CSS classes are the original demo's; the content,
palette and logo text are for pressurewashofpalmbeach.com.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHONE = "(561) 603-3499"
TEL = "+15616033499"
EMAIL = "info@pressurewashofpalmbeach.com"
FB = "https://www.facebook.com/pressurewashofpalmbeach"
LIVE = "https://pressurewashofpalmbeach.com/"
BIZ = "Pressure Wash of Palm Beach"
V = "5"

def esc(s): return html.escape(s, quote=True)

# ---------- icons ----------
def svg(path, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'
P = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
 "pin": '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 2.8 2.8L16 9.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
 "x": '<path d="M6 6l12 12M18 6 6 18"/>',
 "left": '<path d="m15 6-6 6 6 6"/>',
 "right": '<path d="m9 6 6 6-6 6"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "users": '<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2.5 20a5.5 5.5 0 0 1 11 0"/><path d="M14 20a4 4 0 0 1 7.5-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "star": '<path d="m12 2.8 2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.3l-5.6 2.9 1.1-6.3-4.6-4.4 6.3-.9z"/>',
 "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v7h4v-7h3l1-4h-4V8Z"/>',
 "roof": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
 "drive": '<path d="M8 3 4 21"/><path d="m16 3 4 18"/><path d="M12 5v2M12 11v2M12 17v2"/>',
 "pavers": '<rect x="3" y="3" width="8" height="8" rx="1"/><rect x="13" y="3" width="8" height="8" rx="1"/><rect x="3" y="13" width="8" height="8" rx="1"/><rect x="13" y="13" width="8" height="8" rx="1"/>',
 "house": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
 "window": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',
 "biz": '<path d="M3 21h18"/><path d="M5 21V7l7-4 7 4v14"/><path d="M9 21v-5h6v5"/>',
 "dock": '<path d="M2 16c2 0 2-1.5 4-1.5S8 16 10 16s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/><path d="M2 20c2 0 2-1.5 4-1.5S8 20 10 20s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/><path d="M8 13V5a2 2 0 0 1 4 0M16 13V5a2 2 0 0 0-4 0"/>',
}
def ic(name, cls=""): return svg(P[name], cls)
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2.8 2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.3l-5.6 2.9 1.1-6.3-4.6-4.4 6.3-.9z" fill="currentColor"/></svg>'

# ---------- logo (the demo's palm medallion, recoloured and re-lettered) ----------
def logo(dark=False, w=250, h=54):
    ring_fill = "#0f1e35" if dark else "#0b1628"
    word = "#ffffff" if dark else "#0b1628"
    sub = "#00d4ff" if dark else "#00678d"
    cyan = "#00d4ff"
    frond = "#f0f4f8"
    return (f'<svg class="logo-svg" viewBox="0 0 330 72" width="{w}" height="{h}" role="img" aria-label="{BIZ}">'
        f'<circle cx="36" cy="36" r="33" fill="{ring_fill}"/><circle cx="36" cy="36" r="28" fill="none" stroke="{cyan}" stroke-width="1.5"/>'
        f'<path d="M36 60 C36 46 35 38 32 28" fill="none" stroke="{frond}" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="M32 28 c-8 -6 -18 -5 -22 2 c7 -2 14 -2 22 -2z M32 28 c4 -9 14 -12 22 -8 c-8 1 -15 4 -22 8z M32 28 c-3 -8 -10 -12 -17 -11 c6 3 12 7 17 11z M32 28 c8 -2 16 2 19 9 c-6 -4 -13 -7 -19 -9z" fill="{frond}"/>'
        f'<g fill="none" stroke="{cyan}" stroke-width="2" stroke-linecap="round"><path d="M44 52 q8 -4 14 -12"/><path d="M42 57 q11 -4 19 -14" opacity=".6"/></g>'
        f'<text x="82" y="38" font-family="DM Serif Display, Georgia, serif" font-size="30" fill="{word}">Pressure Wash</text>'
        f'<text x="83" y="60" font-family="DM Sans, system-ui, sans-serif" font-style="italic" font-weight="500" font-size="15" fill="{sub}">of Palm Beach &#183; West Palm Beach</text></svg>')

# ---------- data ----------
SERVICES = [  # slug, nav name, card title, blurb, icon, card image, label
 ("pressure-washing", "Pressure washing", "Pressure washing", "Driveways, patios, sidewalks and pool decks cleaned at the right PSI, without etching the surface.", "drive", "IMG_6793", "Driveway before and after"),
 ("roof-cleaning", "Roof cleaning", "Roof cleaning", "Safe soft wash that removes black streaks, algae and mold from tile, shingle, metal and flat roofs.", "roof", "IMG_1742", "Tile roof soft wash"),
 ("paver-sealing", "Paver sealing", "Paver sealing", "We clean, re-sand the joints and seal with a premium coat to bring the color back and keep it.", "pavers", "IMG_1744", "Paver driveway"),
 ("soft-washing", "House washing", "Soft washing", "Low pressure exterior washing that safely lifts mold, mildew and dirt from stucco, siding and painted walls.", "house", "IMG_1745", "Stucco home exterior"),
 ("window-cleaning", "Window cleaning", "Window cleaning", "Hand-washed, streak-free windows inside and out, with screens, tracks and sills done on every visit.", "window", None, "Window cleaning"),
 ("boat-dock-cleaning", "Boat and dock cleaning", "Boat and dock cleaning", "Algae, barnacles and salt buildup removed from docks, seawalls and hulls across the county.", "dock", None, "Boat and dock cleaning"),
]
COMMERCIAL = ("commercial-pressure-washing", "Commercial pressure washing", "Storefronts, restaurants, HOAs and warehouses on a schedule that fits your hours.")

TOWNS = ["Jupiter", "Juno Beach", "Palm Beach Gardens", "North Palm Beach", "West Palm Beach", "Royal Palm Beach", "Wellington", "Loxahatchee", "Lake Worth", "Boynton Beach", "Highland Beach", "Delray Beach", "Boca Raton"]
REGIONS = [
  ("N", "North county", ["Jupiter", "Juno Beach", "Palm Beach Gardens", "North Palm Beach"]),
  ("C", "Central and western", ["West Palm Beach", "Royal Palm Beach", "Wellington", "Loxahatchee"]),
  ("S", "South county", ["Lake Worth", "Boynton Beach", "Highland Beach", "Delray Beach", "Boca Raton"]),
]

REVIEWS = [  # verbatim from the live site's Google reviews
 ("Anil Pandya", "Pressure cleaning", "An extremely detailed and professional job. I am so impressed. Perfect communication, on time arrival, courteous and dependable. Excellent and fair pricing. This is my second time hiring, and I have now decided to set up a recurring service. Truly a gem."),
 ("Manny Brown", "Pressure cleaning", "Pressure Wash Of Palm Beach did a fantastic job pressure cleaning my residence. They took their time and were very thorough. Had a lot of tough stains and they took their time to address my needs. Would definitely recommend and will be using them for future needs."),
 ("Mikie S.", "Driveway, pool surround and house", "Did a great job cleaning my driveway, pool surround and the side of my house! The driveway had a stain I couldn't get out and they made it look brand new! Looks absolutely fantastic!"),
 ("Corinthian Young", "Pressure cleaning", "Sebastian is very professional, nice, and does a great job! I will call again for future service."),
 ("John Jonethis", "Roof, driveway and patio", "Pressure Wash Of Palm Beach did an excellent job on my roof, driveway and patio. Fairly priced and good follow up. Highly recommended."),
 ("Cindy Stanko", "Patio, fence and walkway", "Amazing service. He came very promptly and on time, cleaned my whole back patio, fence, house as well as walkway. We definitely recommend, I will be using him in the future!"),
 ("Charley Brown", "Pressure cleaning", "Super responsive, on time and great job. Overall really positive experience. Highly recommend Sebastian for any pressure cleaning job."),
 ("James Chmelik", "Pressure cleaning", "Sebastian was great, extremely responsive, and was able to get out within 2 days of my first initial request. Did a great quality job for a great price. Highly recommend."),
 ("Richard Vargas Designs", "Pressure cleaning", "Professional, fast, and priced right. Would highly recommend!"),
]

IMG = lambda n: f"img/pwpb/{n}.webp"

def rv_deck(reviews=REVIEWS, pick=None):
    rs = [reviews[i] for i in pick] if pick else reviews
    n = len(rs)
    cards = []
    for i, (name, svc, text) in enumerate(rs):
        cards.append(
            f'<figure class="rv-card" data-i="{i}" aria-roledescription="slide" aria-label="Review {i+1} of {n}">'
            f'<div class="rv-stars" aria-label="5 out of 5 stars">{STAR*5}</div>'
            f'<blockquote>&ldquo;{esc(text)}&rdquo;</blockquote>'
            f'<figcaption><span class="rv-avatar" aria-hidden="true">{esc(name[0])}</span><span><b>{esc(name)}</b><small>{esc(svc)}</small></span></figcaption></figure>')
    return ('<div class="rv" aria-roledescription="carousel" aria-label="Customer reviews"><div class="rv-deck" tabindex="0" aria-live="polite">' + "".join(cards) + '</div>'
            f'<div class="rv-controls"><button type="button" class="rv-btn rv-prev" aria-label="Previous review">{svg(P["left"])}</button>'
            f'<p class="rv-count"><b data-rv-num>1</b> / {n}</p>'
            f'<button type="button" class="rv-btn rv-next" aria-label="Next review">{svg(P["right"])}</button></div></div>'
            '<p class="rv-hint">Tap the card to flip to the next review.</p>')

# ---------- shared chrome ----------
def head(title, desc, page, image="img/pwpb/IMG_1745.webp", extra_ld=None):
    ld = {
      "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
      "name": "Pressure Wash of Palm Beach LLC", "telephone": "+1-561-603-3499", "email": EMAIL,
      "url": LIVE, "image": LIVE + "wp-content/uploads/2026/04/pwpb-site-icon-300x300.webp",
      "address": {"@type": "PostalAddress", "addressLocality": "West Palm Beach", "addressRegion": "FL", "addressCountry": "US"},
      "areaServed": TOWNS, "sameAs": [FB], "openingHours": "Mo-Su 09:00-17:00",
      "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[2]}} for s in SERVICES] + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Commercial pressure washing"}}],
    }
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex,nofollow">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta name="theme-color" content="#0b1628">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:ital,wght@0,400;0,500;0,700;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v={V}">
<script type="application/ld+json">
{json.dumps(ld, indent=1)}
</script>
</head>
<body>
<div class="demo-bar" style="background:#060e1a;color:#fff;text-align:center;font:600 14px/1.4 'DM Sans',Arial,sans-serif;padding:.5rem 1rem">Demo redesign by tsKaizen. This is not the official Pressure Wash of Palm Beach site and the forms do not send. Visit <a href="{LIVE}" style="color:#00d4ff">pressurewashofpalmbeach.com</a> or call <a href="tel:{TEL}" style="color:#00d4ff">{PHONE}</a>.</div>
<a class="skip" href="#main">Skip to content</a>
<div class="promo"><div class="container"><p><strong>Free same-day estimates</strong> across Palm Beach County &middot; call <a href="tel:{TEL}">{PHONE}</a></p><p class="lic">Licensed, insured and Google Guaranteed</p></div></div>
'''

def header(active=""):
    dd = "".join(f'<li><a href="{s[0]}.html">{s[1]}</a></li>' for s in SERVICES) + f'<li><a href="{COMMERCIAL[0]}.html">{COMMERCIAL[1]}</a></li>'
    def cur(p): return ' aria-current="page"' if active == p else ""
    return f'''<header class="site-header">
<div class="container">
<a class="brand" href="index.html" aria-label="{BIZ} home">{logo()}</a>
<nav id="primary-nav" class="primary-nav" aria-label="Main">
<ul class="nav-links">
<li><button class="dd-btn" type="button" aria-expanded="false" aria-controls="svc-menu">Services {ic("chev")}</button>
<ul class="dropdown" id="svc-menu">{dd}</ul></li>
<li><a href="gallery.html"{cur("gallery")}>Our work</a></li>
<li><a href="reviews.html"{cur("reviews")}>Reviews</a></li>
<li><a href="about.html"{cur("about")}>About</a></li>
<li><a href="service-areas.html"{cur("areas")}>Service areas</a></li>
<li class="nav-cta"><a href="contact.html">Free estimate</a></li>
</ul>
</nav>
<div class="header-actions">
<a class="btn btn-ghost btn-sm header-phone" href="tel:{TEL}">{ic("phone")} {PHONE}</a>
<a class="btn btn-primary btn-sm header-phone" href="contact.html">Free estimate</a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu">{ic("menu")}</button>
</div>
</div>
</header>
<main id="main">
'''

def footer():
    svcs = "".join(f'<li><a href="{s[0]}.html">{s[1]}</a></li>' for s in SERVICES) + f'<li><a href="{COMMERCIAL[0]}.html">{COMMERCIAL[1]}</a></li>'
    return f'''</main>
<footer class="site-footer">
<div class="container">
<div class="footer-grid">
<div>
<span class="footer-logo">{logo(True, 260, 56)}</span>
<p>Locally owned pressure washing, roof cleaning, paver sealing and exterior cleaning for Palm Beach County. Licensed, insured and Google Guaranteed.</p>
<div class="socials"><a href="{FB}" aria-label="Facebook">{ic("fb")}</a><a href="mailto:{EMAIL}" aria-label="Email">{ic("mail")}</a></div>
</div>
<div><h2>Services</h2><ul>{svcs}</ul></div>
<div><h2>Company</h2><ul><li><a href="about.html">About us</a></li><li><a href="reviews.html">Reviews</a></li><li><a href="gallery.html">Our work</a></li><li><a href="service-areas.html">Service areas</a></li><li><a href="contact.html">Free estimate</a></li></ul></div>
<div><h2>Contact</h2><ul><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Open daily, 9am to 5pm</li><li>Serving all of Palm Beach County, FL</li></ul></div>
</div>
<div class="legal"><p>&copy; <span data-year>2026</span> Pressure Wash of Palm Beach LLC</p><p>Licensed and insured in Florida &middot; Google Guaranteed</p></div>
</div>
</footer>
<div class="action-bar"><a class="btn btn-blue" href="tel:{TEL}">{ic("phone")} Call now</a><a class="btn btn-primary" href="{{CTA}}">Free estimate</a></div>
<script src="script.js?v={V}" defer></script>
</body>
</html>
'''

def cta(h, p, svc=None):
    q = f"contact.html?service={svc.replace(' ', '+')}" if svc else "contact.html"
    return (f'<section class="cta section" aria-labelledby="cta-h"><div class="container reveal">\n<div><h2 id="cta-h">{h}</h2><p>{p}</p></div>\n'
            f'<div class="cta-actions"><a class="btn btn-primary" href="{q}">Request an estimate</a><a class="btn btn-ghost-inverse" href="tel:{TEL}">{ic("phone")} {PHONE}</a></div>\n</div></section>\n')

def page_hero(crumbs, eyebrow, h1, lede, img, svc=None, pos="50% 50%", actions=True):
    cr = '<li><a href="index.html">Home</a></li>' + "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in crumbs[:-1]) + f'<li aria-current="page">{crumbs[-1][0]}</li>'
    q = f"contact.html?service={svc.replace(' ', '+')}" if svc else "contact.html"
    act = f'<div class="hero-actions"><a class="btn btn-primary" href="{q}">Get a free estimate</a><a class="btn btn-ghost-inverse" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a></div>' if actions else ""
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    media = f'<img src="{img}" alt="" fetchpriority="high" style="object-position:{pos}">'
    return f'''<section class="hero page-hero">
<div class="hero-media">{media}</div>
<div class="container"><div class="hero-inner">
<nav class="crumbs" aria-label="Breadcrumb"><ol>{cr}</ol></nav>
{eb}<h1>{h1}</h1>
<p class="lede">{lede}</p>
{act}
</div></div>
</section>
'''

def checks(items): return '<ul class="checks">' + "".join(f'<li>{ic("check")}<span>{i}</span></li>' for i in items) + '</ul>'
def steps(items): return '<ol class="steps">' + "".join(f'<li class="reveal"><h3>{h}</h3><p>{p}</p></li>' for h, p in items) + '</ol>'
def faq(items): return '<div class="faq">' + "".join(f'<details><summary>{q}{ic("chev")}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def media(img, alt, label, w=800, h=600, extra=""):
    return f'<img src="{img}" alt="{esc(alt)}" loading="lazy" width="{w}" height="{h}" {extra}><span class="img-label"><b>{esc(label)}</b></span>'

def svc_card(s, tag="Free estimate"):
    slug, nav, title, blurb, icon, img, label = s
    if img:
        m = f'<img src="{IMG(img)}" alt="{esc(label)} by {BIZ}" loading="lazy" width="600" height="450" style="object-position:50% 30%"><span class="img-label"><b>{esc(label)}</b><span>{ic("pin")}Palm Beach County</span></span>'
    else:
        m = f'<img src="img/{slug}.svg" alt="{esc(label)} illustration" loading="lazy" width="600" height="450"><span class="img-label"><b>{esc(label)}</b><span>{ic("pin")}Palm Beach County</span></span>'
    return (f'<article class="card reveal"><div class="card-media">{m}</div>\n<div class="card-body"><p class="tag">{tag}</p><h3>{title}</h3><p>{blurb}</p>'
            f'<a class="link" href="{slug}.html">See {nav.lower()} {ic("arrow")}<span class="sr-only"> details</span></a></div></article>')

def other_cards(exclude):
    pool = [s for s in SERVICES if s[0] != exclude][:3]
    out = ""
    for s in pool:
        slug, nav, title, blurb, icon, img, label = s
        src = IMG(img) if img else f"img/{slug}.svg"
        out += (f'<article class="card reveal"><div class="card-media"><img src="{src}" alt="{esc(label)} by {BIZ}" loading="lazy" width="600" height="450" style="object-position:50% 30%"><span class="img-label"><b>{esc(label)}</b><span>{ic("pin")}Palm Beach County</span></span></div>\n'
                f'<div class="card-body"><p class="tag">Free estimate</p><h3>{title}</h3><a class="link" href="{slug}.html">See {nav.lower()} {ic("arrow")}<span class="sr-only"> details</span></a></div></article>')
    return out

LIGHTBOX = (f'<div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true">\n'
  f'<button class="lb-btn lb-close" type="button" aria-label="Close">{svg(P["x"])}</button>\n'
  f'<button class="lb-btn lb-prev" type="button" aria-label="Previous photo">{svg(P["left"])}</button>\n'
  '<figure><div class="lb-frame"><span class="lb-spinner" aria-hidden="true"></span><img alt=""><p class="lb-error" hidden>This photo didn\'t load. Check your connection and try again.</p></div><figcaption></figcaption></figure>\n'
  f'<button class="lb-btn lb-next" type="button" aria-label="Next photo">{svg(P["right"])}</button>\n</div>\n')

def write(name, body):
    body = body.replace("{CTA}", "contact.html")
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f: f.write(body)


# ---------- before and after slider ----------
BA = {  # id: (caption, detail, object-position)
 "IMG_6112": ("Tile roof soft wash", "Algae and streaks gone, no high pressure"),
 "IMG_6793": ("Concrete driveway", "Mold and tire marks washed away"),
 "IMG_6795": ("Pool deck", "Black mildew lifted from the stone"),
 "IMG_1744": ("Paver driveway", "Color restored across the circle"),
 "IMG_5308": ("Lanai pavers", "Moss and grime cleaned out of the joints"),
 "IMG_1742": ("Terracotta tile roof", "Soft wash brings the color back"),
 "IMG_1745": ("Stucco home exterior", "Roof, walls and driveway refreshed"),
 "IMG_1559": ("Commercial building wall", "Streaked metal siding made clean"),
 "window": ("Window cleaning", "Illustration: hard water spots and streaks, then clear glass"),
 "dock": ("Dock and hull cleaning", "Illustration: algae and barnacles, then a clean dock and hull"),
}
BA_SVG = {"window", "dock"}
def slider(i, solo=False):
    cap, det = BA[i]
    pa, pb = (f"img/ba/{i}-after.svg", f"img/ba/{i}-before.svg") if i in BA_SVG else (f"img/pwpb/ba/{i}-after.webp", f"img/pwpb/ba/{i}-before.webp")
    box = (f'<div class="ba" data-ba role="group" aria-label="Before and after: {esc(cap)}">'
           f'<img src="{pa}" alt="{esc(cap)} after cleaning" loading="lazy" width="900" height="560">'
           f'<div class="ba-before"><img src="{pb}" alt="{esc(cap)} before cleaning" loading="lazy" width="900" height="560"></div>'
           '<span class="ba-chip b">Before</span><span class="ba-chip a">After</span>'
           f'<span class="ba-line"></span><span class="ba-knob">{svg('<path d="m10 7-5 5 5 5"/><path d="m14 7 5 5-5 5"/>')}</span><span class="ba-hint">Drag to compare</span>'
           '<input class="ba-range" type="range" min="0" max="100" value="50" step="0.5" aria-label="Drag to compare before and after">'
           '</div>')
    return f'<figure class="ba-wrap{" ba-solo" if solo else ""}">{box}<figcaption>{esc(cap)}<small>{esc(det)}</small></figcaption></figure>'

def ba_section(ids, h, p, alt=False, hid="ba-h"):
    cls = "section section-alt" if alt else "section"
    if len(ids) == 1:
        body = slider(ids[0], True)
    else:
        body = '<div class="ba-grid">' + "".join(slider(i) for i in ids) + '</div>'
    return f'<section class="{cls}" aria-labelledby="{hid}"><div class="container"><div class="section-head center"><h2 id="{hid}">{h}</h2><p>{p}</p></div>{body}</div></section>\n'

# ---------- service pages ----------
SP = {}
SP["pressure-washing"] = dict(
  title="Pressure Washing in Palm Beach County, FL | Pressure Wash of Palm Beach",
  desc="Professional pressure washing for driveways, patios, sidewalks and pool decks across Palm Beach County. Free estimates, licensed and insured.",
  svcname="Pressure washing", eyebrow="Driveways &middot; patios &middot; sidewalks &middot; pool decks",
  h1="Professional pressure washing in Palm Beach County",
  lede="Driveways, patios, sidewalks, pool decks and more, cleaned right every time. Commercial-grade equipment and the right technique for every surface, with results you can see from the street.",
  hero=("IMG_6793", "50% 30%"),
  inc_h="What we pressure wash",
  inc_p="Every job starts with a free estimate and an upfront price. We pre-treat to kill mold and algae at the root, then wash at the right PSI for the surface.",
  inc=["Concrete driveways", "Brick and paver driveways", "Patios and lanais", "Pool decks and pool cages", "Sidewalks and walkways", "Garage floors", "Retaining walls", "Fences (wood, vinyl, aluminum)", "Outdoor furniture and structures", "Commercial parking lots and storefronts"],
  side=("IMG_6794", "Concrete driveway before and after pressure washing", "Driveway before and after", "50% 30%"),
  steps=[("Assess and quote", "We look at the surface type, condition and square footage. You get an upfront price before we start, with no surprises."),
         ("Pre-treat", "A sodium hypochlorite solution goes on to kill mold, mildew and algae at the root. It sits 5 to 10 minutes before washing."),
         ("Pressure wash", "Commercial-grade equipment at the right PSI (2,500 to 3,500 for concrete), including edges, expansion joints and corners."),
         ("Rinse and walk it", "A final rinse and a walk-through so you see the finished surface before we leave. Before and after photos on every job.")],
  why_h="Why South Florida surfaces turn green so fast",
  why=["Intense humidity, heavy rain and warm temperatures are the perfect setup for mold, mildew and algae. That green or black film on your driveway is organic growth breaking down the concrete or paver surface, and it turns slippery when wet.",
       "We recommend a deep clean at least twice a year: early spring before the rainy season, and late fall after hurricane season. Shaded and waterfront properties often do better with quarterly cleanings. A clean driveway is also the first thing an HOA notices."],
  why_img=("IMG_6795", "Pool deck before and after cleaning", "Pool deck before and after", "50% 40%"),
  price=("$150 &ndash; $350", "Typical range for a residential driveway. Exact pricing depends on size, surface type and condition. Estimates are free with no obligation."),
  faqs=[("How much does pressure washing cost in Palm Beach County?", "Driveway pressure washing typically costs $150 to $350 depending on size, surface type and condition. We give a free on-site estimate so you know the exact cost before any work begins."),
        ("How often should I pressure wash my driveway in Florida?", "Every 6 to 12 months. South Florida's humidity grows mold, mildew and algae much faster than drier regions, and regular washing also helps you avoid HOA violations."),
        ("Can pressure washing damage my pavers or concrete?", "Done wrong, yes. Too much pressure or the wrong tip can etch concrete or push the joint sand out of pavers. We adjust PSI, tip angle and distance for every surface, and we can re-sand and seal pavers after cleaning."),
        ("What is the difference between pressure washing and soft washing?", "Pressure washing uses high pressure water (roughly 2,500 to 4,000 PSI) on hard surfaces like driveways and sidewalks. Soft washing uses low pressure and cleaning solution for roofs, stucco and painted surfaces. We offer both.")],
  rv=[2, 0, 1, 7],
)
SP["roof-cleaning"] = dict(
  title="Roof Cleaning in Palm Beach County, FL | Pressure Wash of Palm Beach",
  desc="Safe soft wash roof cleaning for tile, shingle, metal and flat roofs in Palm Beach County. No high pressure. Free estimates, licensed and insured.",
  svcname="Roof cleaning", eyebrow="Soft wash &middot; never high pressure",
  h1="Soft wash roof cleaning for tile, shingle and metal roofs",
  lede="We remove algae, mold and black streaks across South Florida with the safe, manufacturer-recommended soft wash method. Your roof gets clean and protected, and your warranty stays valid.",
  hero=("IMG_1743", "50% 25%"),
  inc_h="What we clean",
  inc_p="Quotes include gutter cleaning and before and after photos. Every roof gets a custom solution matched to the roof type.",
  inc=["Concrete and barrel tile roofs", "Asphalt shingle roofs", "Metal roofs (standing seam and corrugated)", "Flat roofs and TPO or modified bitumen", "Slate and clay tile roofs", "Roof gutters and fascia"],
  side=("IMG_1742", "Tile roof before and after soft wash cleaning", "Tile roof before and after", "50% 20%"),
  steps=[("Look at the roof", "We check the roof type, pitch and the growth on it, then give you a free estimate."),
         ("Protect the property", "Landscaping and the area around the house are pre-wet and protected before we start."),
         ("Soft wash", "A sodium hypochlorite solution goes on at under 500 PSI and kills algae, mold and lichen at the root. It keeps working for 48 to 72 hours."),
         ("Rinse and walk it", "Gutters and fascia are cleared, debris comes off, and you see the finished roof before we leave.")],
  why_h="Why soft wash instead of a pressure washer",
  why=["Those black streaks are Gloeocapsa magma, an algae that feeds on the limestone filler in shingles and tile. Left alone it causes granule loss and a shorter roof life. Some manufacturers estimate an uncleaned roof can lose 10 or more years.",
       "High pressure drives water under tile and shingles, damages sealant and strips granules. Major manufacturers including Eagle, Boral, GAF and IKO recommend against it. Soft wash is the approved method, and many Florida insurers and HOAs now expect a clean roof."],
  why_img=("IMG_6113", "White tile roof before and after cleaning", "Tile roof before and after", "50% 25%"),
  price=("$350 &ndash; $800", "Typical 1-story tile roof runs $400 to $600. Cost depends on roof size, pitch, complexity and condition. Quotes include gutter cleaning and before and after photos."),
  faqs=[("Will cleaning damage my tile or shingle roof?", "No. We use a soft wash under 500 PSI, the method manufacturers recommend. High pressure is what cracks tile and strips granules, and we never use it on a roof."),
        ("How do I know my roof needs cleaning?", "Black streaks, green moss, dark staining on north-facing slopes, stained gutters, an HOA notice, or an insurance inspection or renewal coming up."),
        ("Can you help with an HOA violation letter?", "Yes. Clearing HOA roof violations is a regular part of our work across Palm Beach County."),
        ("Do you clean commercial roofs?", "Yes. We clean tile, shingle, metal and flat roofs on homes and commercial properties.")],
  rv=[4, 2, 6, 0],
)
SP["paver-sealing"] = dict(
  title="Paver Sealing in Palm Beach County, FL | Pressure Wash of Palm Beach",
  desc="Paver cleaning, re-sanding and sealing in Palm Beach County. Restore color and protect pavers from Florida sun and rain. Free estimates.",
  svcname="Paver sealing", eyebrow="Clean &middot; re-sand &middot; seal",
  h1="Paver cleaning and sealing in Palm Beach County",
  lede="Restore the rich color and protect your pavers from Florida's sun, rain and humidity. We clean, re-sand the joints and seal with a premium sealant, for results that last years, not months.",
  hero=("IMG_1744", "50% 30%"),
  inc_h="What we seal",
  inc_p="Choose a wet look or matte finish, and we can put down a test patch of each so you can compare before we seal the full area.",
  inc=["Paver driveways (brick, travertine, concrete)", "Patio and lanai pavers", "Pool deck pavers", "Walkways and garden paths", "Paver borders and accent bands", "Commercial paver areas", "Retaining walls (paver or block)"],
  side=("IMG_5308", "Patio pavers before and after cleaning", "Patio pavers before and after", "50% 30%"),
  steps=[("Deep clean", "Every paver is washed at 1,500 to 2,500 PSI to remove dirt, mold, algae and stains. Heavy stains get a pre-treatment first."),
         ("Re-sand the joints", "Polymeric sand is swept into every joint and activated with water. It locks pavers in place and stops weeds, ants and joint erosion."),
         ("Seal", "A premium sealant goes on with professional spray equipment for even coverage, in wet look (gloss) or matte (natural)."),
         ("Cure and walk it", "We walk the finished job with you and leave care instructions. Before and after photos on every project.")],
  why_h="Why Florida pavers need sealing",
  why=["Intense UV, daily afternoon storms and year-round humidity are brutal on pavers. Unsealed pavers typically show visible deterioration within 12 to 18 months: joint sand washes out, weeds and ants move in, and the surface soaks up stains that washing alone cannot remove.",
       "Sealing reverses the damage and prevents it from coming back. Wet look deepens and enriches color, and is the favorite for driveways and front walkways. Matte protects without changing the look, and suits pool decks and patios. Protection lasts 2 to 3 years."],
  why_img=("IMG_0394", "Paver walkway before and after cleaning", "Paver walkway before and after", "50% 30%"),
  price=("$1.50 &ndash; $3.00 / sq ft", "Includes cleaning, re-sanding and sealing. Typical driveway $500 to $1,500, typical patio $400 to $1,200."),
  faqs=[("How long does paver sealing last?", "Two to three years, even in South Florida's harsh conditions."),
        ("Wet look or matte?", "Wet look gives a rich, just-rained sheen and is popular for driveways and walkways. Matte keeps a natural look with the same protection, and suits pool decks and patios."),
        ("Why re-sand the joints?", "Polymeric sand hardens and locks pavers in place, blocking weeds, ants and joint erosion. It is critical and often skipped by less experienced companies."),
        ("Can you just clean my pavers?", "Yes. Cleaning on its own is available, and sealing can be added any time.")],
  rv=[2, 5, 0, 4],
)
SP["soft-washing"] = dict(
  title="House Washing and Soft Washing in Palm Beach County, FL | Pressure Wash of Palm Beach",
  desc="Safe soft wash house washing for stucco, siding and painted surfaces in Palm Beach County. Mold and mildew killed at the root. Free estimates.",
  svcname="Soft washing", eyebrow="Stucco &middot; siding &middot; screens &middot; fences",
  h1="House washing with the safe soft wash method",
  lede="We safely remove mold, mildew and dirt from stucco, siding, painted walls and screens, without the damage that high pressure causes. Serving West Palm Beach, Wellington, Jupiter and all of Palm Beach County.",
  hero=("IMG_1745", "50% 12%"),
  inc_h="What we soft wash",
  inc_p="If the surface is hard enough to walk on, it can take pressure. If it's a wall, roof, screen or painted surface, it needs soft washing. We pick the right method for each.",
  inc=["Stucco home exteriors", "Vinyl and aluminum siding", "Painted wood surfaces", "Soffits and fascia", "Gutters and downspouts", "Screen enclosures and pool cages", "Fences (vinyl, wood, aluminum)", "Outdoor structures (pergolas, gazebos)", "Concrete block walls", "Awnings and shutters"],
  side=("IMG_1745", "Stucco home with tile roof before and after cleaning", "Home exterior before and after", "50% 10%"),
  steps=[("Protect", "We pre-wet landscaping, cover sensitive plants and close up windows and doors."),
         ("Apply", "Cleaning solution goes on from the bottom up at under 500 PSI, with full coverage."),
         ("Dwell", "It sits 10 to 15 minutes and kills mold, mildew and algae on contact. You can watch the discoloration dissolve."),
         ("Rinse", "A low pressure rinse top to bottom, then a re-rinse of the landscaping to dilute any runoff.")],
  why_h="Why high pressure is wrong for your walls",
  why=["A house in Palm Beach County that hasn't been washed in a year shows green and black streaks on the stucco and mildew around windows and under eaves. That's living organic growth breaking down the exterior. Stucco is especially vulnerable because its texture traps moisture.",
       "Soft washing kills the organisms at the root instead of just rinsing them off, so most homeowners get 12 to 18 months of protection from a single treatment. Never let anyone pressure wash your stucco, siding or screens. The damage is expensive to repair."],
  why_img=("IMG_6181", "Stone planter before and after cleaning", "Hardscape before and after", "50% 30%"),
  price=("$300 &ndash; $600", "Single story. Two-story homes run $500 to $900. Includes the full exterior, and many jobs pair it with a driveway wash in the same visit."),
  faqs=[("What is the difference between soft washing and pressure washing?", "Pressure washing uses high pressure on hard surfaces like concrete. Soft washing uses low pressure plus a cleaning solution on delicate surfaces like stucco, roofs, siding and screens."),
        ("How often should my house be washed?", "About once a year for most homes. Waterfront homes collect salt and mildew faster, and inland homes pick up more pollen and landscape debris, so we adjust the schedule."),
        ("Is the cleaning solution safe for my plants?", "We pre-wet and protect landscaping before we start, and re-rinse it afterward to dilute runoff."),
        ("Can you do the driveway in the same visit?", "Yes. Many jobs combine both: pressure wash the driveway and sidewalks, then soft wash the house.")],
  rv=[2, 1, 5, 0],
)
SP["window-cleaning"] = dict(
  title="Window Cleaning in Palm Beach County, FL | Pressure Wash of Palm Beach",
  desc="Hand-washed, streak-free residential window cleaning in Palm Beach County, with screens, tracks and sills included. Free quotes.",
  svcname="Window cleaning", eyebrow="Hand-washed &middot; screens, tracks and sills included",
  h1="Streak-free window cleaning in Palm Beach County",
  lede="Crystal-clear windows inside and out, hand-washed with professional squeegee technique. Screens, tracks and sills are cleaned on every visit.",
  hero=("IMG_1745", "50% 20%"),
  inc_h="What we clean",
  inc_p="Every service includes screens, tracks and sills, not a quick spray and wipe.",
  inc=["Single-hung and double-hung windows", "Sliding glass doors and patio enclosures", "French doors and multi-pane windows", "Hurricane impact windows and storm panels", "Skylights (accessible from inside)", "Transom and decorative windows", "Lanai and pool cage glass panels"],
  side=(None, "Window cleaning illustration", "Hand-washed windows", None),
  steps=[("Walk the windows", "We count windows, check stories and access, and give you a free quote."),
         ("Wash", "Hand-washed with professional squeegees and lint-free detailing."),
         ("Treat hard water", "If minerals have bonded to the glass, a professional mineral remover and careful hand polishing restore clarity without scratching."),
         ("Finish", "Screens, tracks and sills are cleaned, then we check every pane for streaks before we go.")],
  why_h="Why South Florida windows get cloudy",
  why=["Humidity, salt air, pollen, construction dust and sprinkler overspray leave a film that rain won't wash off. Hard water minerals from sprinklers or well water can etch into glass if they're left too long.",
       "Dirty windows also dim your home and draw HOA attention. After a hard water clean we suggest adjusting sprinkler heads so the spots don't come back, a quick fix that saves money long-term."],
  why_img=(None, "Hard water stain removal illustration", "Hard water stain removal", None),
  price=("Quote on request", "Pricing depends on window count, stories, access, and whether you need interior, exterior or both. Hard water stain removal is an add-on priced per window."),
  faqs=[("Do you clean screens and tracks?", "Yes. Screens, tracks and sills are included on every visit."),
        ("Can you remove hard water spots?", "Usually, yes. We use a professional mineral deposit remover and careful hand polishing, and for severe buildup a fine cerium oxide compound."),
        ("Do you clean impact windows and lanai glass?", "Yes. Hurricane impact windows, sliders, French doors and pool cage panels are all part of the service."),
        ("How often should windows be cleaned?", "Every 6 months or so for most homes. Sprinkler overspray or salt air can mean more often.")],
  rv=[0, 1, 6, 4],
)
SP["boat-dock-cleaning"] = dict(
  title="Boat and Dock Cleaning in Palm Beach County, FL | Pressure Wash of Palm Beach",
  desc="Dock pressure washing, seawall cleaning and hull cleaning for waterfront properties in Palm Beach County. Free estimates.",
  svcname="Boat and dock cleaning", eyebrow="Docks &middot; seawalls &middot; hulls",
  h1="Boat, dock and seawall cleaning in Palm Beach County",
  lede="Hull cleaning, dock pressure washing and seawall restoration for waterfront properties. We remove barnacles, algae and marine growth so your boat performs better and your dock looks new.",
  hero=("IMG_6795", "50% 50%"),
  inc_h="What we clean",
  inc_p="For waterfront homeowners and marinas along the Intracoastal and across the county.",
  inc=["Wood docks, with a lower PSI wash to prevent splintering", "Composite decking (Trex, TimberTech) color restoration", "Concrete docks and boat ramps", "Concrete, cap rock and vinyl sheet pile seawalls", "Boat hulls cleaned in the water, no haul-out", "Waterline scum, barnacles and slime"],
  side=(None, "Dock and waves illustration", "Docks and seawalls", None),
  steps=[("Look it over", "We check dock material, seawall condition and hull growth, then give you a free estimate."),
         ("Match the method", "Wood gets a lower-PSI wash with a surface cleaner. Composite gets a careful clean. Concrete gets full-power treatment."),
         ("Clean", "Algae, mildew, fish stains and barnacles come off. Hulls are cleaned in the water with soft brushes."),
         ("Inspect and report", "We inspect running gear, zincs and through-hulls and tell you about anything we find.")],
  why_h="Why waterfront surfaces need regular cleaning",
  why=["Palm Beach County's warm, brackish water grows barnacles and algae on a hull within weeks. That growth adds drag and can cut fuel efficiency by 10 to 30 percent, and it can damage gel coat and bottom paint.",
       "Algae-covered docks are slippery and unsafe, and seawalls collect a tide line of barnacles and mineral deposits that traps moisture against the concrete. Regular cleaning also lets you spot cracks or structural concerns early."],
  why_img=(None, "Seawall cleaning illustration", "Seawall cleaning", None),
  price=("Free estimate", "Pricing depends on the length of the dock or seawall, the material, and the size of the boat. Call for a quote."),
  faqs=[("Do you haul the boat out?", "No. Hulls are cleaned in the water."),
        ("Will you damage my bottom paint?", "No. We use soft brushes and pressure matched to your bottom paint, so anti-fouling coating isn't stripped."),
        ("Can you clean composite docks?", "Yes. Composite docks like Trex and TimberTech get a careful clean that restores the color without damaging the cap layer."),
        ("Do you work with marinas?", "Yes, for homeowners and marinas across the county.")],
  rv=[2, 0, 7, 3],
)

SVC_BA = {"pressure-washing": "IMG_6793", "roof-cleaning": "IMG_6112", "paver-sealing": "IMG_5308", "soft-washing": "IMG_1745", "window-cleaning": "window", "boat-dock-cleaning": "dock"}

def service_page(slug, c):
    s = [x for x in SERVICES if x[0] == slug][0]
    svc = c["svcname"]
    hero_img, hero_pos = c["hero"]
    out = head(c["title"], c["desc"], slug)
    out += header()
    out += page_hero([("Services", "index.html#svc-h"), (s[1], "")], c["eyebrow"], c["h1"], c["lede"], IMG(hero_img), svc, hero_pos)
    side_img, side_alt, side_label, side_pos = c["side"]
    side_src = IMG(side_img) if side_img else f"img/{slug}.svg"
    pos = f'style="object-position:{side_pos}"' if side_pos else ""
    out += (f'<section class="section" aria-labelledby="inc-h"><div class="container split">\n<div class="split-copy reveal"><h2 id="inc-h">{c["inc_h"]}</h2><p>{c["inc_p"]}</p>{checks(c["inc"])}'
            f'<a class="btn btn-blue" href="contact.html?service={svc.replace(" ", "+")}">Get a quote for this</a></div>\n'
            f'<div class="split-media reveal">{media(side_src, side_alt, side_label, extra=pos)}</div>\n</div></section>\n')
    out += f'<section class="section section-dark" aria-labelledby="steps-h"><div class="container">\n<div class="section-head"><h2 id="steps-h">How we do it</h2></div>{steps(c["steps"])}</div></section>\n'
    if slug in SVC_BA:
        out += ba_section([SVC_BA[slug]], "See the difference", "Drag the handle to compare before and after." if slug in ("window-cleaning", "boat-dock-cleaning") else "Drag the handle to compare a real job before and after.", hid="ba-h")
    why_img, why_alt, why_label, why_pos = c["why_img"]
    why_src = IMG(why_img) if why_img else f"img/{slug}.svg"
    wpos = f'style="object-position:{why_pos}"' if why_pos else ""
    out += (f'<section class="section" aria-labelledby="why-h"><div class="container split flip">\n<div class="split-copy reveal"><h2 id="why-h">{c["why_h"]}</h2>' + "".join(f"<p>{p}</p>" for p in c["why"]) + '</div>\n'
            f'<div class="split-media reveal">{media(why_src, why_alt, why_label, extra=wpos)}</div>\n</div></section>\n')
    out += (f'<section class="section section-alt" aria-labelledby="price-h"><div class="container">\n'
            f'<div class="offer reveal"><div><p class="eyebrow" style="color:var(--deep-900)">Typical cost</p><h2 id="price-h">{c["price"][0]}</h2><p>{c["price"][1]}</p></div>'
            f'<a class="btn btn-blue" href="contact.html?service={svc.replace(" ", "+")}">Get your free quote</a></div>\n</div></section>\n')
    out += f'<section class="section" aria-labelledby="rq-h"><div class="container">\n<div class="section-head"><h2 id="rq-h">From our customers</h2></div>{rv_deck(pick=c["rv"])}</div></section>\n'
    out += f'<section class="section section-alt" aria-labelledby="faq-h"><div class="container">\n<div class="section-head"><h2 id="faq-h">Questions we get</h2></div>{faq(c["faqs"])}</div></section>\n'
    out += (f'<section class="section" aria-labelledby="more-h"><div class="container">\n<div class="section-head more-head"><h2 id="more-h">Other services</h2></div>\n'
            f'<div class="grid grid-3">{other_cards(slug)}</div><p class="swipe-hint" aria-hidden="true">Swipe for more {ic("arrow")}</p>\n</div></section>\n')
    out += cta("Get your free estimate", f"Call {PHONE} or send a few details. Estimates are free, with an upfront price and no hidden fees.", svc)
    out += footer()
    write(f"{slug}.html", out)

for slug, c in SP.items(): service_page(slug, c)

# ---------- commercial ----------
def commercial():
    slug = COMMERCIAL[0]
    out = head("Commercial Pressure Washing in West Palm Beach, FL | Pressure Wash of Palm Beach",
               "Commercial pressure washing for storefronts, restaurants, HOAs, warehouses and dumpster pads across Palm Beach County. Licensed, $2M insured.", slug)
    out += header()
    out += page_hero([("Services", "index.html#svc-h"), ("Commercial pressure washing", "")], "Licensed &middot; $2M insured &middot; recurring contracts",
        "Commercial pressure washing in West Palm Beach",
        "Storefronts, restaurants, HOAs, warehouses, dumpster pads, parking garages and fleets, cleaned on your schedule by a licensed, locally owned crew. After-hours service and net-30 invoicing available across Palm Beach County.",
        IMG("IMG_1559"), "Commercial pressure washing", "50% 30%")
    out += ('<section class="section" aria-labelledby="inc-h"><div class="container split">\n<div class="split-copy reveal"><h2 id="inc-h">Commercial services we provide</h2><p>Your property is your first impression. In South Florida, heat, humidity and salt air grow algae and mildew on commercial buildings faster than almost anywhere.</p>'
            + checks(["Storefront and retail building washing", "Restaurant exteriors, sidewalks and grease removal", "HOA, condo and multi-family community cleaning", "Office building soft washing and walkways", "Warehouses, distribution centers and loading docks", "Dumpster pads and enclosure degreasing and deodorizing", "Parking garages and parking lots", "Gas stations, fuel canopies and convenience stores", "Fleet washing for trucks, vans and trailers", "Pool decks, pavers and shared amenity areas", "Monument signs, awnings and entry features", "Construction post-build cleanup"])
            + '<a class="btn btn-blue" href="contact.html?service=Commercial+pressure+washing">Get a commercial quote</a></div>\n'
            f'<div class="split-media reveal">{media(IMG("IMG_1559"), "Commercial building wall before and after washing", "Building wall before and after", extra="style=\"object-position:50% 30%\"")}</div>\n</div></section>\n')
    out += ba_section(["IMG_1559"], "See the difference", "Drag the handle to compare a real commercial job before and after.", hid="ba-h")
    out += '<section class="section section-dark" aria-labelledby="steps-h"><div class="container">\n<div class="section-head"><h2 id="steps-h">How commercial accounts work</h2><p>Set up for it, not a residential company taking commercial work on the side.</p></div>' + steps([
        ("Written scope", "A dedicated point of contact and a written scope of work before the first visit."),
        ("Certificate of insurance", "COI on file before we start. We carry $2M general liability plus workers' comp on every employee."),
        ("Your schedule", "After-hours and recurring service that fits around your operating hours, with net-30 invoicing."),
        ("Photo proof", "Before and after photos after every visit. If something is missed, we come back at no charge.")]) + '</div></section>\n'
    out += ('<section class="section" aria-labelledby="why-h"><div class="container split flip">\n<div class="split-copy reveal"><h2 id="why-h">Why businesses in Palm Beach County hire us</h2>'
            '<p>Hot-water pressure washers handle grease and oil. Soft wash systems clean building exteriors. Water reclamation helps with stormwater compliance. We clean everything from a single storefront to entire HOA communities west of I-95.</p>'
            '<p>Signs it is time: black streaks or a green tint on the building, grease stains near entrances or dumpsters, tire marks and gum in the lot, mildew odor at dumpster enclosures, a notice from the HOA, code enforcement or your landlord, or more than 6 months since the last full clean.</p></div>\n'
            f'<div class="split-media reveal">{media(IMG("IMG_0395"), "Commercial paver area before and after cleaning", "Paver area before and after")}</div>\n</div></section>\n')
    out += ('<section class="section section-alt" aria-labelledby="price-h"><div class="container">\n<div class="offer reveal"><div><p class="eyebrow" style="color:var(--deep-900)">Pricing</p><h2 id="price-h">Custom quote</h2>'
            '<p>Per project or recurring contract. Storefronts and small restaurants typically run $200 to $600 per visit. HOAs, warehouses and large properties are quoted by scope. Recurring schedules get the best rate.</p></div>'
            '<a class="btn btn-blue" href="contact.html?service=Commercial+pressure+washing">Get your free quote</a></div>\n</div></section>\n')
    out += '<section class="section" aria-labelledby="faq-h"><div class="container">\n<div class="section-head"><h2 id="faq-h">Questions we get</h2></div>' + faq([
        ("Are you licensed and insured for commercial work?", "Yes. We are fully licensed, Google Guaranteed, and carry $2M general liability plus workers' comp on every employee. You get our certificate before we start."),
        ("Can you work after hours?", "Yes. Scheduling fits around your operating hours, including after-hours and early-morning visits."),
        ("Do you offer recurring contracts?", "Yes. Recurring schedules get the best rate, with a dedicated point of contact and net-30 invoicing."),
        ("What if something is missed?", "We come back at no charge. Every visit is documented with before and after photos.")]) + '</div></section>\n'
    out += (f'<section class="section section-alt" aria-labelledby="more-h"><div class="container">\n<div class="section-head more-head"><h2 id="more-h">Other services</h2></div>\n<div class="grid grid-3">{other_cards("")}</div><p class="swipe-hint" aria-hidden="true">Swipe for more {ic("arrow")}</p>\n</div></section>\n')
    out += cta("Get your free commercial estimate", f"Call {PHONE} or send a few details about your property.", "Commercial pressure washing")
    out += footer()
    write(slug + ".html", out)
commercial()

# ---------- home ----------
def home():
    out = head("Pressure Washing and Roof Cleaning in West Palm Beach, FL | Pressure Wash of Palm Beach",
               "Locally owned pressure washing, roof cleaning, paver sealing and exterior cleaning across Palm Beach County. Google Guaranteed, licensed and insured. Free estimates.", "index")
    out += header()
    qopts = [("Roof cleaning", "roof", "Roof"), ("Pressure washing", "drive", "Driveway"), ("Paver sealing", "pavers", "Pavers"), ("House washing", "house", "House"), ("Window cleaning", "window", "Windows"), ("Commercial pressure washing", "biz", "Commercial")]
    qgrid = "".join(f'<label class="q-opt"><input type="checkbox" name="services" value="{v}"><span>{ic(i)}{l}</span></label>\n' for v, i, l in qopts)
    towns_opts = "".join(f"<option>{t}</option>" for t in TOWNS)
    out += f'''<section class="hero-home" style="position:relative;overflow:hidden">
<div class="hero-home-bg" aria-hidden="true" style="position:absolute;inset:0;overflow:hidden"><img style="width:100%;height:100%;object-fit:cover;object-position:50% 50%" src="{IMG("hero-home")}" alt="" fetchpriority="high" width="1100" height="560"></div>
<div class="container hero-split"><div class="hero-inner">
<p class="eyebrow">Locally owned &middot; West Palm Beach &middot; Since 2016</p>
<h1>Palm Beach County's <em>most trusted</em> pressure washing.</h1>
<p class="lede">Professional pressure cleaning and soft washing for driveways, roofs, pavers and home exteriors across Palm Beach County, with results you can see from the street. Rated 5.0 on Google.</p>
<div class="hero-actions"><a class="btn btn-primary" href="#consult">Get a free estimate</a><a class="btn btn-gold" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a></div>
<ul class="hero-facts"><li>{ic("shield")} Licensed and insured</li><li>{ic("check")} Google Guaranteed</li><li>{ic("pin")} 13 towns served</li></ul>
</div>
<aside class="consult" id="consult" aria-labelledby="consult-h">
<div class="consult-head"><p class="consult-kicker">Free consultation &middot; 60 seconds</p><h2 id="consult-h">Book your free estimate</h2>
<div class="consult-progress" aria-hidden="true"><span class="consult-bar"></span></div>
<p class="consult-step-label" aria-live="polite">Step <b data-step-num>1</b> of 3</p></div>
<form id="consult-form" class="consult-form" novalidate>
<fieldset class="q-step is-active" data-step="1"><legend>What needs cleaning?</legend><p class="q-hint">Pick all that apply.</p>
<div class="q-options q-grid">
{qgrid}</div><p class="q-error" aria-live="polite"></p></fieldset>
<fieldset class="q-step" data-step="2" hidden><legend>Tell us about the property</legend>
<p class="q-sub">Property type</p>
<div class="q-options q-row">
<label class="q-pill"><input type="radio" name="property" value="Home" required><span>Home</span></label>
<label class="q-pill"><input type="radio" name="property" value="HOA or community"><span>HOA</span></label>
<label class="q-pill"><input type="radio" name="property" value="Business"><span>Business</span></label>
</div>
<p class="q-sub">When do you need it?</p>
<div class="q-options q-row">
<label class="q-pill"><input type="radio" name="timing" value="As soon as possible" required><span>ASAP</span></label>
<label class="q-pill"><input type="radio" name="timing" value="This month"><span>This month</span></label>
<label class="q-pill"><input type="radio" name="timing" value="Just pricing"><span>Just pricing</span></label>
</div><p class="q-error" aria-live="polite"></p></fieldset>
<fieldset class="q-step" data-step="3" hidden><legend>Where should we call you?</legend>
<div class="q-fields">
<label class="q-field"><span>Name</span><input name="name" autocomplete="name" required></label>
<label class="q-field"><span>Phone</span><input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label>
<label class="q-field q-full"><span>Town</span><select name="town" required><option value="">Choose your town</option>{towns_opts}<option>Other</option></select></label>
</div><p class="q-error" aria-live="polite"></p></fieldset>
<div class="q-done" hidden tabindex="-1">{ic("check")}<h3>You're almost booked</h3><p class="q-summary"></p><p class="q-demo">This is a demo site, so the request was not sent. Call <a href="tel:{TEL}">{PHONE}</a> to book your free estimate.</p></div>
<div class="q-nav"><button type="button" class="btn btn-ghost btn-sm q-back" hidden>Back</button><button type="button" class="btn btn-primary q-next">Next {ic("arrow")}</button><button type="submit" class="btn btn-primary q-submit" hidden>Book my free estimate</button></div>
</form>
<p class="consult-foot">{ic("shield")} No obligation. Upfront price before any work starts.</p>
</aside>
</div>
</section>
<section class="trust" aria-label="Why homeowners call us"><div class="container"><ul>
<li>{ic("star")}<span><strong>5.0 on Google</strong>90+ five-star reviews</span></li>
<li>{ic("shield")}<span><strong>Licensed</strong>and insured</span></li>
<li>{ic("check")}<span><strong>Google Guaranteed</strong>verified by Google</span></li>
<li>{ic("clock")}<span><strong>Since 2016</strong>locally owned</span></li>
</ul></div></section>

<section class="section" aria-labelledby="svc-h"><div class="container">
<div class="section-head center"><h2 id="svc-h">From algae-covered driveways to mold-stained roofs</h2><p>Six residential services and one crew. Every one starts with a free estimate and an upfront price.</p></div>
<div class="grid grid-3 svc-grid">{"".join(svc_card(s) for s in SERVICES)}</div>
<p class="swipe-hint" aria-hidden="true">Swipe for more {ic("arrow")}</p>
<div class="offer reveal" style="margin-top:2.5rem"><div><p class="eyebrow" style="color:var(--deep-900)">Business or HOA?</p><h2>Commercial pressure washing</h2><p>{COMMERCIAL[2]} Licensed, $2M insured, net-30 invoicing.</p></div><a class="btn btn-blue" href="{COMMERCIAL[0]}.html">See commercial services</a></div>
</div></section>

<section class="section section-dark how" aria-labelledby="how-h">
<div class="how-bg" aria-hidden="true"><img src="img/hero-backdrop.svg" alt=""></div>
<div class="container how-grid">
<div class="how-copy"><div class="section-head"><h2 id="how-h">How a job goes</h2><p>The right equipment, the right technique and the right chemicals for the surface.</p></div>
<ol class="steps"><li class="reveal"><h3>Call or send the form</h3><p>Tell us what needs cleaning and where. Most estimates come back same-day.</p></li><li class="reveal"><h3>Free estimate</h3><p>We assess the property, explain our process and chemicals, and give an upfront price with no hidden fees.</p></li><li class="reveal"><h3>We clean it right</h3><p>Soft wash for roofs and walls, pressure for concrete and pavers, matched to every surface.</p></li><li class="reveal"><h3>You see the difference</h3><p>Before and after photos on every job, and a walk-through so you check the work.</p></li></ol>
</div>
{{ISO}}
</div></section>

<section class="section" aria-labelledby="why-h"><div class="container split">
<div class="split-media reveal"><img src="{IMG("IMG_1744")}" alt="Paver driveway before and after cleaning" loading="lazy" width="800" height="600" style="object-position:50% 30%"><span class="img-label"><b>Paver driveway before and after</b></span></div>
<div class="split-copy reveal">
<p class="eyebrow">Not your average pressure washer</p>
<h2 id="why-h">We don't just show up and hope for the best</h2>
<p>Pressure Wash of Palm Beach is locally owned and based in Palm Beach County. Customers keep naming the same things in their reviews: fast replies, on-time arrival and a job done thoroughly.</p>
{checks(["Commercial-grade machines up to 4,000 PSI, hot and cold water", "The right cleaning solution at the right dilution for each surface", "Every edge, corner and expansion joint cleaned", "Upfront pricing, same-day quotes, no surprises"])}
<a class="btn btn-ghost" href="about.html">About the company</a>
</div>
</div></section>

<section class="section section-alt" aria-labelledby="stats-h"><div class="container">
<div class="section-head center"><h2 id="stats-h">What it costs</h2><p>Typical Palm Beach County price ranges. Every job gets a free on-site estimate so you know the exact number first.</p></div>
<div class="grid grid-3">
<article class="card reveal"><div class="card-body"><p class="tag">Pressure washing</p><h3>$150 &ndash; $350</h3><p>Residential driveway, depending on size, surface and condition.</p></div></article>
<article class="card reveal"><div class="card-body"><p class="tag">Soft washing</p><h3>$300 &ndash; $600</h3><p>Single-story house exterior. Two stories run $500 to $900.</p></div></article>
<article class="card reveal"><div class="card-body"><p class="tag">Roof cleaning</p><h3>$350 &ndash; $800</h3><p>A typical 1-story tile roof is $400 to $600, gutter cleaning included.</p></div></article>
<article class="card reveal"><div class="card-body"><p class="tag">Paver sealing</p><h3>$1.50 &ndash; $3.00 / sq ft</h3><p>Includes cleaning, re-sanding and sealing. Typical driveway $500 to $1,500.</p></div></article>
<article class="card reveal"><div class="card-body"><p class="tag">Commercial</p><h3>Custom quote</h3><p>Storefronts and small restaurants run $200 to $600 per visit. Recurring is best value.</p></div></article>
<article class="card reveal"><div class="card-body"><p class="tag">Window cleaning</p><h3>Quote on request</h3><p>Based on window count, stories and access. Hard water removal is an add-on.</p></div></article>
</div></div></section>

<section class="section" aria-labelledby="rev-h"><div class="container">
<div class="section-head center"><h2 id="rev-h">What our customers say</h2><p>Every review is from a real customer on Google. Perfect five-star rating, and we work to keep it that way.</p></div>
{rv_deck()}
<p class="more center"><a class="btn btn-ghost" href="reviews.html">Read all reviews</a></p>
</div></section>

{{BA_HOME}}
<section class="section section-alt" aria-labelledby="work-h"><div class="container">
<div class="section-head center"><h2 id="work-h">Before and after, every job</h2><p>We photograph every project so you know exactly what to expect. Each tile cycles through jobs from that line of work.</p></div>
<div class="work-grid">{{WORK}}</div>
<p class="more center"><a class="btn btn-ghost" href="gallery.html">See all our work</a></p>
</div></section>

<section class="section section-dark" aria-labelledby="area-h"><div class="container">
<div class="section-head center"><h2 id="area-h">Serving all of Palm Beach County</h2><p>From Jupiter to Boca Raton, Wellington to the coast.</p></div>
<div class="marquees">{{MARQUEE}}</div>
<p class="more center"><a class="btn btn-ghost-inverse" href="service-areas.html">See service areas</a></p>
</div></section>

<section class="section" aria-labelledby="faq-h"><div class="container">
<div class="section-head center"><h2 id="faq-h">Common questions</h2></div>
{faq([("Do you offer free estimates?", "Yes, for all services. We assess your property, explain our process and what chemicals we'll use, and give an upfront price with no hidden fees. Most estimates are same-day."),
      ("Are you licensed and insured?", "Yes. We carry general liability insurance to protect your property and our team on every job, and we are Google Guaranteed through Google Local Services Ads."),
      ("What is the difference between pressure washing and soft washing?", "Pressure washing (roughly 2,500 to 4,000 PSI) cleans hard surfaces like driveways and patios. Soft washing uses low pressure and cleaning solution for roofs, stucco, siding and screens. We offer both and pick the right one for each surface."),
      ("How often should I pressure wash my driveway in Florida?", "Every 6 to 12 months. South Florida's humidity grows mold, mildew and algae quickly, and regular cleaning helps you avoid HOA violations."),
      ("Can pressure washing damage my pavers or concrete?", "Done incorrectly, yes. Too much pressure or the wrong tip can etch concrete or push out joint sand. We adjust PSI, tip angle and distance for each surface, and we offer re-sanding and sealing after cleaning.")])}
</div></section>
'''.replace("{BA_HOME}", ba_section(["IMG_6112", "IMG_6793", "IMG_6795"], "See the difference yourself", "Drag the handle on each photo. These are real Palm Beach County jobs, before and after.", hid="ba-h")).replace("{ISO}", ISO_SVG).replace("{WORK}", WORK_HTML).replace("{MARQUEE}", MARQUEE_HTML)
    out += cta("Get your free estimate", f"Call {PHONE} or send a few details. We respond to every inquiry within a few hours and offer same-day estimates.")
    out += footer().replace('href="contact.html">Free estimate</a></div>\n<script', 'href="#consult">Free estimate</a></div>\n<script')
    write("index.html", out)

# pieces used by home()
def _iso():
    src = open(os.path.join(ROOT, "tools", "iso.svg.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "tools", "iso.svg.txt")) else ""
    return src
ISO_SVG = _iso()

def _work():
    tiles = [
      ("roof-cleaning", "Roof cleaning", ["IMG_1742", "IMG_6112", "IMG_4689", "IMG_5318"], 4),
      ("pressure-washing", "Driveways, walkways and pool decks", ["IMG_6793", "IMG_6794", "IMG_5311", "IMG_6795"], 4),
      ("paver-sealing", "Pavers and patios", ["IMG_1744", "IMG_0394", "IMG_5308", "IMG_0395"], 4),
    ]
    out = ""
    for i, (href, label, imgs, n) in enumerate(tiles):
        im = "".join(f'<img class="{"is-on" if j == 0 else ""}" src="{IMG(x)}" alt="{label} before and after" data-town="Palm Beach County" loading="lazy" width="600" height="450" style="object-position:50% 30%">' for j, x in enumerate(imgs))
        out += (f'<a class="work-tile reveal" href="{href}.html" style="--d:{i}"><div class="wt-media">{im}<span class="wt-shine" aria-hidden="true"></span></div>'
                f'<span class="img-label"><b>{label}</b><span>{ic("pin")}<span data-wt-town>Palm Beach County</span></span></span><span class="wt-count" aria-hidden="true">{n} jobs</span></a>')
    return out
WORK_HTML = _work()

def _marquee():
    def row(ts, rev=""):
        lis = "".join(f"<li>{t}</li>" for t in ts) + "".join(f'<li aria-hidden="true">{t}</li>' for t in ts)
        return f'<div class="marquee {rev}"><ul class="marquee-track">{lis}</ul></div>'
    return row(TOWNS[:7]) + row(TOWNS[7:], "rev")
MARQUEE_HTML = _marquee()

# ---------- about ----------
def about():
    out = head("About Pressure Wash of Palm Beach | Locally Owned Pressure Washing", "Locally owned pressure washing and exterior cleaning company serving Palm Beach County since 2016. Licensed, insured and Google Guaranteed.", "about")
    out += header("about")
    out += page_hero([("About", "")], "", "Locally owned in Palm Beach County since 2016",
        "More than nine years of roofs, driveways and pavers across the county, one property at a time.", IMG("IMG_1744"), None, "50% 30%")
    out += f'''<section class="section" aria-labelledby="a-h"><div class="container split">
<div class="split-copy reveal">
<p class="eyebrow">Who we are</p>
<h2 id="a-h">A local crew that answers for every job</h2>
<p>Pressure Wash of Palm Beach is a locally owned exterior cleaning company serving homes and businesses from Jupiter to Boca Raton. Customers regularly name Sebastian in their reviews for fast replies, on-time arrival and a thorough job.</p>
<p>We don't show up with a pressure washer and hope for the best. Every job gets the right equipment, the right technique and the right chemicals for the surface, because your property deserves better than guesswork.</p>
{checks(["Licensed and fully insured, Google Guaranteed", "Upfront pricing and same-day quotes", "Before and after photos on every job", "Clear communication, we show up when we say we will", "Recurring service for homes, HOAs and businesses"])}
</div>
<div class="split-media reveal"><img src="{IMG("IMG_0394")}" alt="Paver walkway before and after cleaning" loading="lazy" width="800" height="600" style="object-position:50% 30%"><span class="img-label"><b>Walkway before and after</b></span></div>
</div></section>
<section class="trust" aria-label="Why homeowners call us"><div class="container"><ul>
<li>{ic("clock")}<span><strong>Since 2016</strong>in Palm Beach County</span></li>
<li>{ic("shield")}<span><strong>Licensed</strong>and insured</span></li>
<li>{ic("star")}<span><strong>5.0 on Google</strong>90+ five-star reviews</span></li>
<li>{ic("check")}<span><strong>500+</strong>properties cleaned</span></li>
</ul></div></section>

<section class="section section-alt" aria-labelledby="a2-h"><div class="container">
<div class="section-head"><h2 id="a2-h">What sets the work apart</h2><p>Four things we do on every property.</p></div>
<div class="grid grid-3">
<article class="card reveal"><div class="card-body"><h3>Professional equipment</h3><p>Commercial-grade machines up to 4,000 PSI with hot and cold water capability, and adjustable pressure for every surface.</p></div></article>
<article class="card reveal"><div class="card-body"><h3>Proper chemical application</h3><p>The right solution at the right dilution. Soft wash treatments for delicate surfaces, heavy-duty for tough stains.</p></div></article>
<article class="card reveal"><div class="card-body"><h3>Detail-oriented results</h3><p>We don't leave until every edge, corner and expansion joint is clean, and we photograph the difference.</p></div></article>
<article class="card reveal"><div class="card-body"><h3>Clear communication</h3><p>Upfront pricing, same-day quotes and no surprises, no hidden fees and no runaround.</p></div></article>
<article class="card reveal"><div class="card-body"><h3>Protect the roof</h3><p>Algae and mold hold moisture against a roof. Removing them can extend roof life and cut repairs.</p></div></article>
<article class="card reveal"><div class="card-body"><h3>Stay HOA compliant</h3><p>We help homeowners clear HOA cleaning violations on roofs, driveways and walkways.</p></div></article>
</div></div></section>
<section class="section" aria-labelledby="a3-h"><div class="container">
<div class="section-head"><h2 id="a3-h">In our customers' words</h2></div>{rv_deck(pick=[0, 3, 6, 7, 1])}</div></section>
'''
    out += cta("Get your free estimate", f"Call {PHONE} or send a few details. Same-day estimates across Palm Beach County.")
    out += footer()
    write("about.html", out)

# ---------- reviews ----------
def reviews():
    out = head("Customer Reviews | Pressure Wash of Palm Beach", "Five-star Google reviews for Pressure Wash of Palm Beach: on time, professional and priced right.", "reviews")
    out += header("reviews")
    out += page_hero([("Reviews", "")], "", "What our customers say",
        "Perfect communication, on-time arrival and a driveway stain that came out like new. Here it is in their words.", IMG("IMG_6794"), None, "50% 40%", actions=False)
    quotes = "".join(f'<figure class="quote reveal"><blockquote>&ldquo;{esc(t)}&rdquo;</blockquote><figcaption>{ic("check")} {esc(n)}</figcaption></figure>' for n, s, t in REVIEWS)
    out += f'''<section class="section" aria-labelledby="r-h"><div class="container">
<div class="section-head"><h2 id="r-h">Nine of our 90+ five-star Google reviews</h2><p>Every one is from a real customer, verified on Google. Find us on <a href="{FB}">Facebook</a> too.</p></div>
{rv_deck()}
</div></section>
<section class="section section-alt" aria-labelledby="r2-h"><div class="container">
<div class="section-head"><h2 id="r2-h">Read them all</h2></div>
<div class="quotes">{quotes}</div>
</div></section>
'''
    out += cta("Be our next five-star job", f"Call {PHONE} or send a few details. We offer same-day estimates.")
    out += footer()
    write("reviews.html", out)

# ---------- gallery ----------
GALLERY = [  # img, cat, alt, label
 ("IMG_1742", "roof", "Terracotta tile roof before and after soft wash", "Tile roof soft wash"),
 ("IMG_1743", "roof", "Shingle roof before and after cleaning", "Shingle roof cleaning"),
 ("IMG_4689", "roof", "Tile roof before and after cleaning", "Tile roof cleaning"),
 ("IMG_5318", "roof", "Barrel tile roof before and after cleaning", "Barrel tile roof"),
 ("IMG_6112", "roof", "White tile roof before and after cleaning", "White tile roof"),
 ("IMG_6113", "roof", "Tile roof valley before and after cleaning", "Tile roof valley"),
 ("IMG_6114", "roof", "Tile roof ridge before and after cleaning", "Tile roof ridge"),
 ("IMG_6793", "pressure", "Concrete driveway before and after pressure washing", "Concrete driveway"),
 ("IMG_6794", "pressure", "Curved concrete driveway before and after", "Curved driveway"),
 ("IMG_5311", "pressure", "Stamped concrete walkway before and after cleaning", "Stamped concrete walkway"),
 ("IMG_5314", "pressure", "Side walkway before and after pressure washing", "Side walkway"),
 ("IMG_1744", "pavers", "Circular paver driveway before and after cleaning", "Paver driveway"),
 ("IMG_0394", "pavers", "Paver walkway before and after cleaning", "Paver walkway"),
 ("IMG_0395", "pavers", "Paver patio before and after cleaning", "Paver patio"),
 ("IMG_5306", "pavers", "Lanai pavers before and after cleaning", "Lanai pavers"),
 ("IMG_5308", "pavers", "Patio pavers before and after cleaning", "Patio pavers"),
 ("IMG_5309", "pavers", "Curved paver patio before and after cleaning", "Curved paver patio"),
 ("IMG_6181", "pavers", "Stone planter before and after cleaning", "Stone planter"),
 ("IMG_6795", "pool", "Pool deck before and after pressure washing", "Pool deck"),
 ("IMG_1745", "exterior", "Stucco home with tile roof before and after cleaning", "Home exterior"),
 ("IMG_1559", "exterior", "Commercial building wall before and after washing", "Commercial building wall"),
]
def gallery():
    out = head("Our Work | Before and After Photos | Pressure Wash of Palm Beach", "Before and after photos of roofs, driveways, pavers and pool decks cleaned across Palm Beach County.", "gallery")
    out += header("gallery")
    out += page_hero([("Our work", "")], "", "Before and after around Palm Beach County",
        f"{len(GALLERY)} jobs documented with before and after photos. Tap any photo to see it larger.", IMG("IMG_1742"), None, "50% 25%", actions=False)
    out += ba_section(["IMG_6112", "IMG_6793", "IMG_6795", "IMG_1744", "IMG_5308", "IMG_1742"], "Drag to compare", "Slide the handle on any job to see the before and after.", hid="ba-h")
    filt = [("all", "All"), ("roof", "Roofs"), ("pressure", "Driveways and walkways"), ("pavers", "Pavers and patios"), ("pool", "Pool decks"), ("exterior", "Home and commercial")]
    fb = "".join(f'<button class="filter" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{l}</button>' for k, l in filt)
    items = "".join(f'<button type="button" data-cat="{c}" data-full="{IMG(i)}"><img src="{IMG(i)}" alt="{esc(a)}" loading="lazy" width="400" height="400" style="object-position:50% 50%"><span class="img-label"><b>{esc(l)}</b></span></button>' for i, c, a, l in GALLERY)
    out += f'<section class="section section-alt" aria-labelledby="g-h"><div class="container"><div class="section-head center"><h2 id="g-h">All our photos</h2><p>Tap any photo to see the full before and after collage.</p></div><div class="filters" role="group" aria-label="Filter photos">{fb}</div><div class="gallery">{items}</div></div></section>\n'
    out += ('<section class="section section-alt" aria-labelledby="g2-h"><div class="container split">\n<div class="split-copy reveal"><h2 id="g2-h">Why we photograph every job</h2>'
            '<p>Most pressure washing companies won\'t show you their work. We do. Every roof, driveway and house wash is photographed before and after, so there is no guessing about results. It\'s proof of what you paid for for you, and accountability that keeps our standards high for us.</p>'
            f'{checks(["Inspect: walk the property and spot stains, algae and fragile surfaces", "Protect: cover landscaping and set up safe soft wash zones", "Treat: soft wash for roofs and siding, pressure for hardscapes", "Rinse: final rinse, photos, and the site left cleaner than we found it"])}</div>\n'
            f'<div class="split-media reveal">{media(IMG("IMG_6795"), "Pool deck before and after pressure washing", "Pool deck before and after", extra="style=\"object-position:50% 40%\"")}</div>\n</div></section>\n')
    out += cta("Get your free estimate", "Want your roof, driveway or pavers in the next batch of photos? Get a free estimate.")
    out += footer().replace('<script src', LIGHTBOX + '<script src', 1)
    write("gallery.html", out)

# ---------- service areas ----------
def areas():
    out = head("Service Areas | Palm Beach County | Pressure Wash of Palm Beach", "Pressure washing and exterior cleaning from Jupiter to Boca Raton, including West Palm Beach, Wellington, Boynton Beach and Delray Beach.", "areas")
    out += header("areas")
    out += page_hero([("Service areas", "")], "", "Serving all of Palm Beach County",
        f"From Jupiter to Boca Raton, Wellington to the coast, we cover {len(TOWNS)} communities across the county.", IMG("IMG_6795"), None, "50% 40%")
    cards = "".join(f'<div class="card area-card reveal"><div class="card-body"><div class="area-head"><span class="area-badge" aria-hidden="true">{b}</span><h3>{t}</h3><p class="area-count">{len(ts)} towns</p></div><ul class="area-list">{"".join(f"<li>{x}</li>" for x in ts)}</ul></div></div>' for b, t, ts in REGIONS)
    out += f'''<section class="section" aria-labelledby="sa-h"><div class="container">
<div class="section-head"><h2 id="sa-h">Towns we work in</h2><p>Don't see yours? Call {PHONE} and ask. If it's in Palm Beach County, we can likely get there.</p></div>
<div class="grid grid-3">{cards}</div></div></section>
<section class="section section-alt" aria-labelledby="sa2-h"><div class="container split">
<div class="split-copy reveal"><h2 id="sa2-h">Neighborhoods we know</h2><p>Salt air along the Intracoastal, shaded lots and lakefront homes all clean differently, so we adjust the method and the schedule. Customers range from the gated communities of Ibis, Breakers West and Andros Isle to waterfront homes on SoSo and the family neighborhoods of Northwood and El Cid, plus Abacoa, BallenIsles, Jupiter Inlet Colony and Wellington's equestrian communities.</p>
<p>Waterfront and shaded properties often do better with quarterly cleanings. Inland homes collect more pollen and landscape debris. Tell us where you are and we'll recommend a schedule.</p>
<a class="btn btn-ghost" href="gallery.html">See the photos</a></div>
<div class="split-media reveal">{media(IMG("IMG_5308"), "Patio pavers before and after cleaning", "Patio pavers before and after", extra="style=\"object-position:50% 30%\"")}</div>
</div></section>
'''
    out += cta("Get your free estimate", f"If you're between Jupiter and Boca Raton, call {PHONE}. Free, same-day estimates.")
    out += footer()
    write("service-areas.html", out)

# ---------- contact ----------
def contact():
    out = head("Free Estimate | Pressure Wash of Palm Beach", f"Request a free pressure washing estimate in Palm Beach County. Call {PHONE} or send a few details. Same-day callbacks.", "contact")
    out += header()
    out += page_hero([("Free estimate", "")], "", "Get your free estimate",
        f"Send a few details and we'll get back to you with pricing, usually within a few hours. Want it faster? Call {PHONE}.", IMG("IMG_6794"), None, "50% 40%", actions=False)
    town_opts = "".join(f"<option>{t}</option>" for t in TOWNS)
    svc_opts = "".join(f'<option value="{v}">{v}</option>' for v in ["Pressure washing", "Roof cleaning", "Paver sealing", "Soft washing", "Window cleaning", "Boat and dock cleaning", "Commercial pressure washing", "Not sure"])
    svc_opts = svc_opts.replace('<option value="Not sure">Not sure</option>', '<option value="Not sure">Not sure, recommend something</option>')
    out += f'''<section class="section" aria-labelledby="f-h"><div class="container contact-grid">
<form class="form" id="estimate-form" method="POST" action="#" novalidate>
<h2 id="f-h">Tell us about the job</h2>
<div class="form-row">
<div class="field"><label for="name">Name</label><input id="name" name="name" autocomplete="name" required aria-describedby="name-error"><span class="error" id="name-error" aria-live="polite"></span></div>
<div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" pattern="[\\d\\s()+.\\-]{{10,}}" required aria-describedby="phone-error"><span class="error" id="phone-error" aria-live="polite"></span></div>
</div>
<div class="form-row">
<div class="field"><label for="email">Email <span class="hint">(optional)</span></label><input id="email" name="email" type="email" autocomplete="email" aria-describedby="email-error"><span class="error" id="email-error" aria-live="polite"></span></div>
<div class="field"><label for="town">Town</label><select id="town" name="town" required aria-describedby="town-error"><option value="">Choose your town</option>{town_opts}<option>Other</option></select><span class="error" id="town-error" aria-live="polite"></span></div>
</div>
<div class="form-row">
<div class="field"><label for="service">Service</label><select id="service" name="service" required aria-describedby="service-error"><option value="">Choose a service</option>{svc_opts}</select><span class="error" id="service-error" aria-live="polite"></span></div>
<div class="field"><label for="timing">When do you need it?</label><select id="timing" name="timing"><option value="">Choose timing</option><option>ASAP / this week</option><option>Next week</option><option>Within 2 weeks</option><option>Within a month</option><option>Flexible</option></select></div>
</div>
<div class="field"><label for="details">What needs cleaning?</label><textarea id="details" name="details" aria-describedby="details-hint"></textarea><span class="hint" id="details-hint">Property type, rough size, HOA deadline, anything that helps us price it. Photos and an address are plenty for most homes.</span></div>
<input type="hidden" name="_subject" value="New estimate request from the website">
<button class="btn btn-primary" type="submit">Send my estimate request</button>
<p class="form-status" id="form-status" role="status" tabindex="-1" hidden></p>
</form>
<div class="split-copy">
<h2>Talk to us directly</h2>
<ul class="info-list">
<li>{ic("phone")}<span><strong>Call or text</strong><a href="tel:{TEL}">{PHONE}</a></span></li>
<li>{ic("mail")}<span><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
<li>{ic("clock")}<span><strong>Hours</strong>Open daily, 9am to 5pm</span></li>
<li>{ic("shield")}<span><strong>Licensed and insured</strong>Google Guaranteed, homes and commercial</span></li>
<li>{ic("check")}<span><strong>Estimates</strong>Free and no obligation, usually same-day</span></li>
</ul>
<h3>Towns we serve</h3>
<ul class="chips">{"".join(f"<li>{t}</li>" for t in TOWNS)}</ul>
</div>
</div></section>
'''
    out += footer()
    write("contact.html", out)

home_pending = True

if __name__ == "__main__":
    home(); about(); reviews(); gallery(); areas(); contact()
    print("built")
