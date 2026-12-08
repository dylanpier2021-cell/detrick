"""Shared helpers for the static site build: layout, header/footer, quote form,
schema, images. Page content lives in pages.py; build.py runs everything.

No dependencies beyond Python 3 and Pillow (used only to read image sizes).
Every old URL is rebuilt at the same path with the same <title> and H1, read straight from
audit/old-site-inventory.json, so nothing can drift. The few deliberate fixes (wrong city
names copied between old pages) are listed in CORRECTIONS and reported in audit/url-parity.md.
"""
import datetime
import hashlib
import html
import json
import math
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import biz as S  # noqa: E402
from cities import CITIES, PRIMARY  # noqa: E402
from content import FAQ, INCLUDED, STEPS, WHY_HOLDS  # noqa: E402
from photos import PHOTOS  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site")
TODAY = datetime.date(2026, 12, 8).isoformat()
YEAR = TODAY[:4]

def esc(s):
    return html.escape(str(s), quote=True)

# ------------------------------------------------------------------ old site inventory
OLD = {}
for rec in json.load(open(os.path.join(ROOT, "audit", "old-site-inventory.json"))):
    p = rec["url"].replace(S.DOMAIN, "") or "/"
    OLD[p] = rec

def clean(s):
    return re.sub(r"\s+", " ", s.replace("﻿", "")).strip()

def old_title(path):
    return clean(OLD[path]["title"])

def old_h1(path):
    parts = [clean(h) for h in OLD[path]["h1"]]
    if path == "/":
        return parts[0]           # the rest were coupon amounts marked up as H1s
    return clean(" ".join(parts))

# Wrong town names that were copied between old pages. Fixing these only makes each page
# match its own URL; it can't hurt rankings for the town the page is actually about.
CORRECTIONS = {
    "/epoxy-concrete-floors/roscoe-il": {"title": ("Rockton", "Roscoe")},
    "/epoxy-concrete-floors/stillman-valley-il": {"title": ("Oregon", "Stillman Valley")},
    "/epoxy-concrete-floors/delevan-wi": {"title": ("Delevan", "Delavan"), "h1": ("Delevan", "Delavan")},
    "/epoxy-garage-floor-coating/galena-il": {"title": ("Cherry Valley", "Galena")},
    "/epoxy-garage-floor-coating/pecatonica-il": {"h1": ("Winnebago", "Pecatonica")},
    "/epoxy-garage-floor-coating/winnebago-il": {"h1": ("Pecatonica", "Winnebago")},
    "/epoxy-garage-floor-coating/sycamore-il": {"h1": ("South Beloit", "Sycamore")},
}

def kept(path, field):
    val = old_title(path) if field == "title" else old_h1(path)
    fix = CORRECTIONS.get(path, {}).get(field)
    if fix:
        val = val.replace(fix[0], fix[1])
    return val

# ------------------------------------------------------------------ images
_dims = {}

def variants(prefix):
    """[(w, h, filename)] for every generated width of an image, smallest first."""
    found = []
    for f in os.listdir(os.path.join(OUT, "img")):
        m = re.fullmatch(re.escape(prefix) + r"-(\d+)\.webp", f)
        if m:
            if f not in _dims:
                with Image.open(os.path.join(OUT, "img", f)) as im:
                    _dims[f] = im.size
            found.append((_dims[f][0], _dims[f][1], f))
    if not found:
        raise SystemExit(f"missing image variants for {prefix}")
    return sorted(found)

def photo(key, sizes="(min-width: 900px) 33vw, 100vw", cls="", eager=False):
    _num, slug, alt, _kind = PHOTOS[key]
    vs = variants(slug)
    w, h, _ = vs[-1]
    mid = vs[min(1, len(vs) - 1)][2]
    srcset = ", ".join(f"/img/{f} {vw}w" for vw, _vh, f in vs)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/{mid}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{esc(alt)}" {load} decoding="async">')

def full_src(key):
    return "/img/" + variants(PHOTOS[key][1])[-1][2]

def hero_sets(name):
    port = [(w, f) for w, _h, f in variants_any(f"hero-{name}-p")]
    land = [(w, f) for w, _h, f in variants_any(f"hero-{name}-l")]
    return port, land

def variants_any(prefix):
    found = []
    for f in os.listdir(os.path.join(OUT, "img")):
        m = re.fullmatch(re.escape(prefix) + r"(\d+)\.webp", f)
        if m:
            if f not in _dims:
                with Image.open(os.path.join(OUT, "img", f)) as im:
                    _dims[f] = im.size
            found.append((_dims[f][0], _dims[f][1], f))
    return sorted(found)

def hero_picture(name, alt):
    port, land = hero_sets(name)
    ps = ", ".join(f"/img/{f} {w}w" for w, f in port)
    ls = ", ".join(f"/img/{f} {w}w" for w, f in land)
    w, f = port[-1]
    return (f'<picture class="hero__bg"><source media="(min-width: 960px)" srcset="{ls}" sizes="100vw">'
            f'<img src="/img/{port[0][1]}" srcset="{ps}" sizes="100vw" width="{w}" height="{round(w * 4 / 3)}" '
            f'alt="{esc(alt)}" fetchpriority="high" decoding="async"></picture>')

def hero_preload(name):
    port, land = hero_sets(name)
    ps = ", ".join(f"/img/{f} {w}w" for w, f in port)
    ls = ", ".join(f"/img/{f} {w}w" for w, f in land)
    return (f'<link rel="preload" as="image" type="image/webp" imagesrcset="{ps}" imagesizes="100vw" media="(max-width: 959px)" fetchpriority="high">\n'
            f'<link rel="preload" as="image" type="image/webp" imagesrcset="{ls}" imagesizes="100vw" media="(min-width: 960px)" fetchpriority="high">')

# ------------------------------------------------------------------ icons (inline SVG, no icon font)
ICON = {
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
    "star": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.5 1.3 6.6L12 17.2l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></svg>',
    "home": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>',
    "clip": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 4h6v3H9zM7 5H5v16h14V5h-2"/><path d="M9 13l2 2 4-4"/></svg>',
    "tag": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/></svg>',
}
STARS = '<span class="stars" aria-hidden="true">' + ICON["star"] * 5 + "</span>"
TEL = f"tel:{S.PHONE_E164}"

# ------------------------------------------------------------------ site structure
SERVICES = [
    ("/garage-floor-coating", "Garage Floor Coating", "g16",
     "Ground, repaired and full-flaked 1-, 2- and 3-car garages. Built for salt, hot tires and oil. Most are done in a day."),
    ("/basement-floor-coating", "Basement Floor Coating", "g6",
     "A sealed floor that handles a little damp, wipes clean and doesn't hold smells the way carpet does."),
    ("/flake-epoxy-flooring", "Flake Epoxy Flooring", "g19",
     "Our main system: base coat, flake broadcast wall to wall and a hard clear topcoat, in dozens of color blends."),
    ("/patio-and-porch-coating", "Patio & Porch Coating", "g40",
     "Front porches, stoops, steps and patios, coated for grip and sealed against ice melt and sun."),
    ("/epoxy-floor-coating", "Epoxy Floor Coating", "g14",
     "Stairs, entries, laundry rooms and workshops. If it's concrete inside your home, we can coat it."),
    ("/commercial-epoxy-flooring", "Commercial Epoxy Flooring", "g35",
     "Shops, showrooms and back rooms, scheduled around your hours."),
    ("/industrial-epoxy-flooring", "Industrial Epoxy Flooring", "g10",
     "Thicker, chemical-resistant builds for workshops, warehouses and equipment floors."),
]
SERVICE_NAME = {p: n for p, n, _k, _d in SERVICES}

def city_label(c):
    return f"{c['name']}, {c['st']}"

def main_path(slug):
    return f"/concrete-coating-{slug}"

def garage_path(c):
    return f"/epoxy-garage-floor-coating/{c['garage']}" if c.get("garage") else None

def concrete_path(c):
    return f"/epoxy-concrete-floors/{c['concrete']}" if c.get("concrete") else None

def drive_text(c):
    if c["drive"] <= 5:
        return "We're based right here in Pecatonica"
    if c["drive"] >= 60:
        h, m = divmod(c["drive"], 60)
        return f"About {'an hour' if h == 1 else f'{h} hours'}{f' and {m} minutes' if m else ''} from Pecatonica"
    return f"About {c['drive']} minutes from Pecatonica"

def nearest(slug, pool, n=4):
    a = CITIES[slug]
    def dist(b):
        return math.hypot(a["lat"] - b["lat"], (a["lng"] - b["lng"]) * math.cos(math.radians(a["lat"])))
    return sorted((s for s in pool if s != slug), key=lambda s: dist(CITIES[s]))[:n]

# ------------------------------------------------------------------ shared blocks
def cta_row(href="#quote", label="Get My Free Estimate", extra=None):
    tail = extra if extra is not None else f'<span>or call <a class="tel" href="{TEL}">{S.PHONE}</a></span>'
    return f'<div class="section__cta"><a class="btn btn--primary" href="{href}">{label}</a>{tail}</div>'

def head(eyebrow, h2, lead=None, h2_id=None):
    hid = f' id="{h2_id}"' if h2_id else ""
    out = f'<div class="section__head" data-reveal><span class="eyebrow">{eyebrow}</span><h2{hid}>{h2}</h2>'
    if lead:
        out += f"<p>{lead}</p>"
    return out + "</div>"

def sms_links():
    return '<a href="/privacy-policy">Privacy Policy</a> and <a href="/terms-and-conditions">Terms &amp; Conditions</a>'

def quote_form(city=""):
    """Estimate form laid out to the A2P 10DLC template: phone optional, email required, two
    separate optional unchecked consent boxes (SMS notifications, marketing), policy links."""
    endpoint = S.FORM_ENDPOINT
    action = endpoint if endpoint and not endpoint.startswith("REPLACE_") else "/request-quote"
    return f'''<form class="quote" id="quote" action="{esc(action)}" method="post" data-endpoint="{esc(endpoint)}" data-encoding="{S.FORM_ENCODING}" data-phone="{S.PHONE}" data-city="{esc(city)}" novalidate>
<h2 class="quote__title">Get your free estimate</h2>
<p class="quote__sub">We'll reach out to set up a time to look at your floor. Free, no obligation.</p>
<p class="form-error" role="alert"></p>
<div class="field"><label for="q-first">First Name</label><input id="q-first" name="first_name" type="text" autocomplete="given-name" placeholder="First Name"></div>
<div class="field"><label for="q-last">Last Name</label><input id="q-last" name="last_name" type="text" autocomplete="family-name" placeholder="Last Name"></div>
<div class="field"><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="Phone"></div>
<div class="field"><label for="q-email">Email <span aria-hidden="true">*</span></label><input id="q-email" name="email" type="email" inputmode="email" autocomplete="email" placeholder="Email" required></div>
<div class="hp" aria-hidden="true"><label>Company <input name="company" type="text" tabindex="-1" autocomplete="off"></label></div>
<label class="consent"><input type="checkbox" name="sms_consent" value="yes"><span>I Consent to Receive SMS Notifications, Alerts from <strong>{S.NAME}</strong>. Message frequency varies. Message &amp; data rates may apply. Text HELP to {S.PHONE} for assistance. You can reply STOP to unsubscribe at any time.</span></label>
<label class="consent"><input type="checkbox" name="marketing_consent" value="yes"><span>By checking this box I agree to receive occasional marketing messages from {S.NAME}.</span></label>
<button class="btn btn--primary btn--block" type="submit">Get My Free Estimate</button>
<p class="quote__links"><a href="/privacy-policy">Privacy Policy</a> | <a href="/terms-and-conditions">Terms of Service</a></p>
</form>'''

def hero(h1, lead, hero_img, hero_alt, eyebrow=None, crumbs=None, form=True, city="", short=False, note=True):
    cr = ""
    if crumbs:
        items = "".join(f'<li><a href="{p}">{esc(n)}</a></li>' if p else f'<li aria-current="page">{esc(n)}</li>' for n, p in crumbs)
        cr = f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>'
    eb = f'<span class="eyebrow">{eyebrow}</span>' if eyebrow else ""
    btn_href = "#quote" if form else "/request-quote"
    nt = (f'<p class="hero__note">{STARS}<span>{S.RATING} rating &middot; Free in-home estimates</span></p>') if note else ""
    right = quote_form(city) if form else ""
    cls = "hero" + (" hero--short" if short else "") + ("" if form else " hero--text")
    return f'''<section class="{cls}">
{hero_picture(hero_img, hero_alt)}
<div class="wrap hero__inner">
<div class="hero__copy">{cr}{eb}<h1>{esc(h1)}</h1><p class="hero__lead">{lead}</p>
<div class="hero__actions"><a class="btn btn--primary" href="{btn_href}">Get My Free Estimate</a><a class="btn btn--ghost" href="{TEL}">{ICON["phone"]}Call {S.PHONE}</a></div>{nt}</div>
{right}
</div>
</section>'''

def proof():
    items = [
        f'<p class="proof__item proof__rating">{STARS}<span><strong>{S.RATING}</strong> from {S.REVIEW_COUNT} reviews on {S.REVIEW_SOURCE}</span></p>',
        f'<p class="proof__item">{ICON["home"]}<span>Family owned, working concrete here since {S.FOUNDED}</span></p>',
        f'<p class="proof__item">{ICON["clip"]}<span>Free in-home estimates, written price</span></p>',
        f'<p class="proof__item">{ICON["tag"]}<span>15% off for seniors, veterans &amp; first responders</span></p>',
    ]
    revs = ""
    if S.REVIEWS:
        cards = "".join(
            f'<figure class="review" data-reveal style="--i:{i}"><blockquote>&ldquo;{esc(r["quote"])}&rdquo;</blockquote>'
            f'<figcaption>{STARS} {esc(r["name"])}{", " + esc(r["place"]) if r.get("place") else ""} &middot; {esc(r.get("source", "Google"))}</figcaption></figure>'
            for i, r in enumerate(S.REVIEWS[:3]))
        revs = f'<div class="wrap reviews">{cards}</div>'
    return f'<section class="proof" aria-label="Why people hire us"><div class="wrap proof__row">{"".join(items)}</div>{revs}</section>'

def steps_section(bg="section--stone", intro="No showroom, no upsell, no week-long project. Here's the whole thing.", cta=None):
    lis = "".join(f'<li data-reveal style="--i:{i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS))
    return f'''<section class="section {bg}"><div class="wrap">
{head("How it works", "Free estimate, one day of work, back in your garage", intro)}
<ol class="steps">{lis}</ol>
{cta or cta_row()}
</div></section>'''

def included_section(h2="What's included", lead="Every floor gets the same prep and the same system. Nothing here is an upcharge.", img="g16", items=None, bg=""):
    items = items or INCLUDED
    lis = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in items)
    return f'''<section class="section {bg}"><div class="wrap split">
<div class="split__media" data-reveal="fade">{photo(img, "(min-width: 900px) 50vw, 100vw")}</div>
<div data-reveal>{head("What you get", h2, lead)}<ul class="spec">{lis}</ul>{cta_row()}</div>
</div></section>'''

def why_holds_section(h2="Why our floors hold up to salt and hot tires", img="g34"):
    lis = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in WHY_HOLDS)
    return f'''<section class="section section--night"><div class="wrap split split--flip">
<div class="split__media" data-reveal="fade">{photo(img, "(min-width: 900px) 50vw, 100vw")}</div>
<div data-reveal>{head("Built for Illinois winters", h2, "Most coatings that fail around here fail for the same few reasons. This is how we avoid them.")}
<ul class="spec">{lis}</ul>{cta_row()}</div>
</div></section>'''

def mosaic(keys, captions=None, h2=None, eyebrow="Recent work", lead=None, cta=None, bg=""):
    figs = []
    for i, k in enumerate(keys):
        sizes = "(min-width: 900px) 50vw, 100vw" if i == 0 else "(min-width: 900px) 25vw, 50vw"
        cap = f"<figcaption>{esc(captions[i])}</figcaption>" if captions and i < len(captions) and captions[i] else ""
        figs.append(f'<figure data-reveal="fade" style="--i:{i % 4}">{photo(k, sizes)}{cap}</figure>')
    hd = f'<div class="wrap">{head(eyebrow, h2, lead)}</div>' if h2 else ""
    c = cta or cta_row(extra='<a class="link-arrow" href="/gallery">See the full gallery</a>')
    return f'<section class="section {bg}">{hd}<div class="mosaic mosaic--full">{"".join(figs)}</div><div class="wrap">{c}</div></section>'

def services_section(exclude=None, h2="What we coat", eyebrow="Services", lead=None, bg="", limit=6):
    cards = []
    shown = [s for s in SERVICES if s[0] != exclude]
    if exclude is None:
        shown = [s for s in SERVICES if s[0] != "/industrial-epoxy-flooring"]
    for i, (p, n, k, d) in enumerate(shown[:limit]):
        extra = ' <a href="/industrial-epoxy-flooring">Industrial floors too.</a>' if p == "/commercial-epoxy-flooring" and exclude is None else ""
        cards.append(f'<div class="service" data-reveal style="--i:{i % 3}"><a href="{p}" tabindex="-1" aria-hidden="true">{photo(k, "(min-width: 1080px) 33vw, (min-width: 760px) 50vw, 100vw")}</a>'
                     f'<div><h3><a href="{p}">{n}</a></h3><p>{d}{extra}</p><a class="link-arrow" href="{p}">{n}</a></div></div>')
    return f'''<section class="section {bg}"><div class="wrap">
{head(eyebrow, h2, lead)}
<div class="services">{"".join(cards)}</div>
{cta_row()}
</div></section>'''

def offers_section(bg="section--stone"):
    cards = "".join(f'<div class="offer" data-reveal style="--i:{i}"><span class="offer__amt">{a}</span><p>{esc(d)}</p></div>' for i, (a, d) in enumerate(S.OFFERS))
    return f'''<section class="section {bg}"><div class="wrap">
{head("Current offers", "Save on your floor", "Mention the offer when you book your estimate.")}
<div class="offers">{cards}</div>
<p class="fineprint muted">{esc(S.OFFER_TERMS)}</p>
{cta_row()}
</div></section>'''

def areas_section(h2="Service areas", lead=None, bg="section--stone", eyebrow="Where we work"):
    lead = lead or ("We're based in Pecatonica and cover about an hour around Rockford, into Southern Wisconsin. "
                    "Pick your town for local details.")
    items = "".join(f'<li><a href="{main_path(s)}">Concrete coating in {esc(CITIES[s]["name"])}</a></li>'
                    for s in sorted(PRIMARY, key=lambda s: CITIES[s]["name"]))
    return f'''<section class="section {bg}"><div class="wrap">
{head(eyebrow, h2, lead)}
<ul class="areas" data-reveal>{items}</ul>
{cta_row(extra='<a class="link-arrow" href="/geo-pages">Every town we serve</a>')}
</div></section>'''

def faq_section(keys, extra=None, h2="Common questions", bg="", eyebrow="FAQ"):
    pairs = list(extra or []) + [FAQ[k] for k in keys]
    det = "".join(f'<details><summary>{esc(q)}</summary><div class="answer"><p>{esc(a)}</p></div></details>' for q, a in pairs)
    html_ = f'''<section class="section {bg}"><div class="wrap">
{head(eyebrow, h2)}
<div class="faq" data-reveal>{det}</div>
{cta_row(extra=f'<span>Something else? Call <a class="tel" href="{TEL}">{S.PHONE}</a></span>')}
</div></section>'''
    schema = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
    return html_, schema

def cta_band(h2="Get a price on your floor", p=None, img="g13", href="#quote"):
    p = p or "Free in-home estimate and a written price. Most floors are done in one day."
    return f'''<section class="cta-band"><div class="cta-band__bg">{photo(img, "100vw")}</div><div class="wrap" data-reveal>
<span class="eyebrow">Free estimate</span><h2>{h2}</h2><p>{p}</p>
<div class="hero__actions"><a class="btn btn--primary" href="{href}">Get My Free Estimate</a><a class="btn btn--ghost" href="{TEL}">{ICON["phone"]}Call {S.PHONE}</a></div>
</div></section>'''

def pills(links):
    return '<ul class="pills">' + "".join(f'<li><a href="{p}">{esc(n)}</a></li>' for n, p in links) + "</ul>"

def split(eyebrow, h2, body_html, img, flip=False, bg="", cta=None, h2_id=None):
    return f'''<section class="section {bg}"><div class="wrap split{' split--flip' if flip else ''}">
<div class="split__media" data-reveal="fade">{photo(img, "(min-width: 900px) 50vw, 100vw")}</div>
<div data-reveal>{head(eyebrow, h2, h2_id=h2_id)}<div class="prose">{body_html}</div>{cta if cta is not None else cta_row()}</div>
</div></section>'''

# ------------------------------------------------------------------ schema
BIZ_ID = f"{S.DOMAIN}/#business"

def business_schema():
    return {
        "@type": "HomeAndConstructionBusiness",
        "@id": BIZ_ID,
        "name": S.NAME,
        "url": S.DOMAIN + "/",
        "logo": f"{S.DOMAIN}/img/diedrich-epoxy-flooring-logo.png",
        "image": f"{S.DOMAIN}/img/og-diedrich-epoxy-flooring.jpg",
        "telephone": S.PHONE_E164,
        "email": S.EMAIL,
        "foundingDate": S.FOUNDED,
        "paymentAccepted": S.PAYMENT,
        "knowsLanguage": S.LANGUAGES,
        "address": {"@type": "PostalAddress", "streetAddress": S.STREET, "addressLocality": S.CITY,
                    "addressRegion": S.REGION, "postalCode": S.ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": S.LAT, "longitude": S.LNG},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": h["days"],
                                       "opens": h["opens"], "closes": h["closes"]} for h in S.HOURS_SCHEMA],
        "areaServed": [{"@type": "City", "name": city_label(c)} for c in sorted(CITIES.values(), key=lambda c: (c["st"], c["name"]))],
        "sameAs": [S.FACEBOOK, S.GOOGLE_PROFILE],
        "description": ("Family-owned concrete coating company in Pecatonica, IL. Flake epoxy floors for garages, basements, "
                        "porches, patios and commercial floors within about an hour of Rockford."),
    }

def service_schema(name, url, desc, areas=None):
    return {"@type": "Service", "name": name, "serviceType": name, "url": url, "description": desc,
            "provider": {"@id": BIZ_ID},
            "areaServed": [{"@type": "City", "name": a} for a in (areas or [city_label(c) for c in CITIES.values()])]}

def breadcrumb_schema(crumbs, url):
    items = []
    for i, (n, p) in enumerate(crumbs, 1):
        items.append({"@type": "ListItem", "position": i, "name": n, "item": (S.DOMAIN + p) if p else url})
    return {"@type": "BreadcrumbList", "itemListElement": items}

# ------------------------------------------------------------------ layout
def asset_v(name):
    return hashlib.md5(open(os.path.join(OUT, name), "rb").read()).hexdigest()[:8]

def nav_html(current):
    sub = "".join(f'<li><a href="{p}"{" aria-current=\"page\"" if p == current else ""}>{n}</a></li>' for p, n, _k, _d in SERVICES)
    links = [("/gallery", "Gallery"), ("/reviews", "Reviews"), ("/geo-pages", "Service Areas"), ("/about", "About"), ("/contact", "Contact")]
    rest = "".join(f'<li><a href="{p}"{" aria-current=\"page\"" if p == current else ""}>{n}</a></li>' for p, n in links)
    return (f'<nav class="nav" id="site-nav" aria-label="Main"><ul>'
            f'<li class="nav__item"><button class="nav__toggle" type="button" aria-expanded="false" aria-controls="nav-services">Services</button>'
            f'<ul class="nav__sub" id="nav-services">{sub}</ul></li>{rest}</ul></nav>')

def header(current, has_form):
    href = "#quote" if has_form else "/request-quote"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="wrap header__bar">
<a class="header__logo" href="/"><img src="/img/diedrich-epoxy-flooring-logo.webp" alt="Diedrich Epoxy Flooring logo" width="134" height="60"></a>
{nav_html(current)}
<a class="header__phone" href="{TEL}" aria-label="Call {S.PHONE}">{ICON["phone"]}<span>{S.PHONE}</span></a>
<a class="btn btn--primary header__cta" href="{href}">Free Estimate</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menu"><span></span><span></span><span></span></button>
</div></header>'''

def footer(has_form):
    svc = "".join(f'<li><a href="{p}">{n}</a></li>' for p, n, _k, _d in SERVICES)
    areas = "".join(f'<li><a href="{main_path(s)}">{esc(CITIES[s]["name"])}</a></li>' for s in sorted(PRIMARY, key=lambda s: CITIES[s]["name"]))
    href = "#quote" if has_form else "/request-quote"
    return f'''<footer class="footer"><div class="wrap">
<div class="footer__grid">
<div><img src="/img/diedrich-epoxy-flooring-logo.webp" alt="Diedrich Epoxy Flooring logo" width="134" height="60" loading="lazy">
<p style="margin-top:16px">Family-owned concrete coatings from Pecatonica, IL. Garages, basements, porches and shop floors within about an hour of Rockford.</p>
<address class="footer__nap"><a class="big" href="{TEL}">{S.PHONE}</a><br><a href="mailto:{S.EMAIL}">{S.EMAIL}</a><br>{S.CITY}, {S.REGION} {S.ZIP}<br>{S.HOURS_TEXT}</address></div>
<div><h2>Services</h2><ul>{svc}</ul></div>
<div><h2>Service areas</h2><ul class="footer__areas">{areas}</ul><p style="margin-top:10px"><a href="/geo-pages">Every town we serve &rarr;</a></p></div>
<div><h2>Company</h2><ul><li><a href="/about">About</a></li><li><a href="/gallery">Gallery</a></li><li><a href="/reviews">Reviews</a></li><li><a href="/contact">Contact</a></li><li><a href="/request-quote">Request a Quote</a></li><li><a href="/privacy-policy">Privacy Policy</a></li><li><a href="/terms-and-conditions">Terms &amp; Conditions</a></li><li><a href="{S.FACEBOOK}" rel="noopener">Facebook</a></li></ul></div>
</div>
<p class="footer__sms">Text messages: if you check the SMS consent box on our estimate form, you agree to receive text messages from {S.NAME} about your estimate, appointment and project. Message frequency varies. Message and data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of purchase. See our {sms_links()}.</p>
<div class="footer__bottom"><span>&copy; {YEAR} {S.NAME}. {S.CITY}, {S.REGION}.</span><span>Free estimates &middot; Insured &middot; 15% senior, veteran &amp; first responder discount</span></div>
</div></footer>
<div class="actionbar"><a class="btn btn--ghost" href="{TEL}">{ICON["phone"]}Call</a><a class="btn btn--primary" href="{href}">Free Estimate</a></div>'''

PAGES = []

def page(path, title, desc, h1, body, *, page_id, hero=None, has_form=True, robots="index, follow", schema=None,
         crumbs=None, sitemap=True, kind="existing", priority="0.6", note=""):
    PAGES.append(dict(path=path, title=title, desc=desc, h1=h1, body=body, page_id=page_id, hero=hero, has_form=has_form,
                      robots=robots, schema=schema or [], crumbs=crumbs, sitemap=sitemap, kind=kind, priority=priority, note=note))

def render(pg):
    url = S.DOMAIN + ("/" if pg["path"] == "/" else pg["path"])
    graph = [business_schema()]
    if pg["path"] == "/":
        graph.append({"@type": "WebSite", "@id": f"{S.DOMAIN}/#website", "name": S.NAME, "url": S.DOMAIN + "/", "publisher": {"@id": BIZ_ID}})
    graph.append({"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": pg["title"], "description": pg["desc"],
                  "isPartOf": {"@id": f"{S.DOMAIN}/#website"}, "about": {"@id": BIZ_ID}, "inLanguage": "en-US"})
    if pg["crumbs"]:
        graph.append(breadcrumb_schema(pg["crumbs"], url))
    graph += pg["schema"]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    pre = hero_preload(pg["hero"]) if pg["hero"] else ""
    verify = f'<meta name="google-site-verification" content="{S.GOOGLE_SITE_VERIFICATION}">\n' if pg["path"] == "/" else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(pg["title"])}</title>
<meta name="description" content="{esc(pg["desc"])}">
<meta name="robots" content="{pg["robots"]}">
<link rel="canonical" href="{url}">
{verify}<link rel="preload" href="/fonts/poppins-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="/styles.css?v={asset_v("styles.css")}">
<script>document.documentElement.className+=" js"</script>
<script src="/main.js?v={asset_v("main.js")}" defer></script>
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#121418">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{S.NAME}">
<meta property="og:title" content="{esc(pg["title"])}">
<meta property="og:description" content="{esc(pg["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{S.DOMAIN}/img/og-diedrich-epoxy-flooring.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
</head>
<body data-page="{pg["page_id"]}" data-ga4="{S.GA4_ID}" data-pixel="{S.META_PIXEL_ID}" data-chat="{S.CHAT_WIDGET_ID}">
{header(pg["path"], pg["has_form"])}
<main id="main">
{pg["body"]}
</main>
{footer(pg["has_form"])}
</body>
</html>
'''

def write_all():
    seen = set()
    for pg in PAGES:
        assert pg["path"] not in seen, pg["path"]
        seen.add(pg["path"])
        rel = "index.html" if pg["path"] == "/" else pg["path"].lstrip("/") + ".html"
        dest = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(render(pg))
    # sitemap + robots
    urls = [pg for pg in PAGES if pg["sitemap"]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for pg in urls:
        loc = S.DOMAIN + ("/" if pg["path"] == "/" else pg["path"])
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{pg['priority']}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {S.DOMAIN}/sitemap.xml\n")
    write_parity()
    print(f"built {len(PAGES)} pages, {len(urls)} in sitemap")

def write_parity():
    rows = []
    old_paths = set(OLD)
    for pg in PAGES:
        p = pg["path"]
        if p in old_paths:
            t_old, h_old = old_title(p), old_h1(p)
            status = "same" if (pg["title"] == t_old and pg["h1"] == h_old) else "changed"
            rows.append((S.DOMAIN + ("/" if p == "/" else p), S.DOMAIN + ("/" if p == "/" else p), pg["h1"], pg["title"], status, t_old, h_old, pg["note"], pg["robots"]))
        else:
            rows.append(("(new)", S.DOMAIN + p, pg["h1"], pg["title"], "new", "", "", pg["note"], pg["robots"]))
    missing = old_paths - {pg["path"] for pg in PAGES}
    assert not missing, f"old URLs not rebuilt: {missing}"
    with open(os.path.join(ROOT, "audit", "url-parity.md"), "w") as f:
        f.write("# Old vs new: URL, H1, title\n\n")
        f.write(f"Every one of the {len(old_paths)} URLs on the old site (81 in its sitemap + the noindexed /hibu-video-splash) "
                "is rebuilt at the exact same path. Same spelling, no trailing slash, as before. Paths are relative to "
                f"{S.DOMAIN}.\n\n")
        f.write("Status: **same** = H1 and title identical to the old page (whitespace tidied); **changed** = see note; **new** = page didn't exist before.\n\n")
        f.write("| Old URL | New URL | H1 | Title | Status | Note |\n|---|---|---|---|---|---|\n")
        for r in rows:
            note = r[7]
            if r[4] == "changed":
                note = (note + " " if note else "") + f"Old title: “{r[5]}”. Old H1: “{r[6] or '(none)'}”."
            if "noindex" in r[8]:
                note = (note + " " if note else "") + "noindex (not in sitemap)."
            cells = [c.replace(S.DOMAIN, "") or "/" if c.startswith(S.DOMAIN) else c for c in (r[0], r[1])]
            cells += [r[2], r[3], r[4], note]
            f.write("| " + " | ".join(str(c).replace("|", "\\|") for c in cells) + " |\n")

