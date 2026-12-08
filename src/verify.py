"""Check the built site before it ships.

    python3 src/verify.py

Fails (exit 1) on anything that would hurt SEO or break the page; prints warnings
for things that are allowed but worth knowing (long titles kept from the old site).
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "src"))
import biz as S  # noqa: E402

from lib import OLD, kept  # noqa: E402


# Documented on purpose in audit/url-parity.md: the old /geo-pages title was a copy of
# the homepage title (two pages competing for the same search), and the page was empty.
TITLE_EXCEPTIONS = {"/geo-pages"}


def file_for(path):
    path = path.split("#")[0].split("?")[0]
    if path == "/":
        return os.path.join(SITE, "index.html")
    p = os.path.join(SITE, path.lstrip("/"))
    if os.path.isfile(p):
        return p
    return p + ".html"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.meta = {}
        self.links = {}
        self.heads = []
        self.imgs = []
        self.hrefs = []
        self.srcs = []
        self.ids = set()
        self.jsonld = []
        self._in = None
        self._buf = ""
        self._h = None
        self._htext = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "title":
            self._in, self._buf = "title", ""
        elif tag == "meta":
            k = a.get("name") or a.get("property")
            if k:
                self.meta[k] = a.get("content", "")
        elif tag == "link":
            self.links.setdefault(a.get("rel", ""), []).append(a)
            if a.get("rel") in ("stylesheet", "preload", "icon", "apple-touch-icon") and a.get("href"):
                self.srcs.append(a["href"])
        elif tag == "script":
            if a.get("type") == "application/ld+json":
                self._in, self._buf = "ld", ""
            if a.get("src"):
                self.srcs.append(a["src"])
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._h, self._htext = int(tag[1]), ""
        elif tag == "img":
            self.imgs.append(a)
            if a.get("src") and not a["src"].startswith("data:"):
                self.srcs.append(a["src"])
            for part in (a.get("srcset") or "").split(","):
                if part.strip():
                    self.srcs.append(part.split()[0])
        elif tag == "source":
            for part in (a.get("srcset") or "").split(","):
                if part.strip():
                    self.srcs.append(part.split()[0])
        elif tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
        for k in ("data-full",):
            if a.get(k):
                self.srcs.append(a[k])

    def handle_endtag(self, tag):
        if tag == "title" and self._in == "title":
            self.title, self._in = self._buf.strip(), None
        elif tag == "script" and self._in == "ld":
            self.jsonld.append(self._buf)
            self._in = None
        elif self._h and tag == f"h{self._h}":
            self.heads.append((self._h, " ".join(self._htext.split())))
            self._h = None

    def handle_data(self, data):
        if self._in:
            self._buf += data
        if self._h:
            self._htext += data


def main():
    errors, warns = [], []
    pages = {}
    for dp, _dn, fns in os.walk(SITE):
        for fn in fns:
            if fn.endswith(".html"):
                full = os.path.join(dp, fn)
                rel = os.path.relpath(full, SITE)[:-5]
                path = "/" if rel == "index" else "/" + rel
                p = Page()
                p.feed(open(full, encoding="utf-8").read())
                pages[path] = p

    sm = ET.parse(os.path.join(SITE, "sitemap.xml")).getroot()
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    in_sitemap = {u.text.replace(S.DOMAIN, "") or "/" for u in sm.findall("s:url/s:loc", ns)}

    titles, descs = Counter(), Counter()
    for path, p in sorted(pages.items()):
        e = lambda m: errors.append(f"{path}: {m}")  # noqa: E731
        robots = p.meta.get("robots", "")
        noindex = "noindex" in robots
        if robots not in ("index, follow", "noindex, follow"):
            e(f"robots meta is {robots!r}")
        h1s = [t for lvl, t in p.heads if lvl == 1]
        if len(h1s) != 1:
            e(f"{len(h1s)} H1s")
        prev = 1
        for lvl, t in p.heads[1:] if p.heads and p.heads[0][0] == 1 else p.heads:
            if lvl > prev + 1:
                e(f"heading jumps H{prev} -> H{lvl} at {t!r}")
            prev = lvl
        if not p.title:
            e("no <title>")
        desc = p.meta.get("description", "")
        if not noindex:
            titles[p.title] += 1
            descs[desc] += 1
        if not desc:
            e("no meta description")
        elif len(desc) > 155:
            e(f"description {len(desc)} chars")
        canon = (p.links.get("canonical") or [{}])[0].get("href")
        want = S.DOMAIN + ("/" if path == "/" else path)
        if path != "/404" and canon != want:
            e(f"canonical {canon!r} != {want!r}")
        old = OLD.get(path)
        if len(p.title) >= 60:
            if old and old["title"].strip():
                warns.append(f"{path}: title {len(p.title)} chars (kept from old site)")
            else:
                e(f"title {len(p.title)} chars")
        if noindex and path in in_sitemap:
            e("noindex page is in the sitemap")
        if not noindex and path != "/404" and path not in in_sitemap:
            e("indexable page missing from sitemap")
        for im in p.imgs:
            if im.get("src", "").startswith("data:"):
                continue
            if not (im.get("alt") or "").strip():
                e(f"img without alt: {im.get('src')}")
            if not im.get("width") or not im.get("height"):
                e(f"img without width/height: {im.get('src')}")
        for src in p.srcs:
            if src.startswith("http"):
                continue
            if not os.path.isfile(os.path.join(SITE, src.split("?")[0].lstrip("/"))):
                e(f"missing asset {src}")
        for h in p.hrefs:
            if h.startswith(("http", "tel:", "mailto:", "sms:")):
                continue
            if h.startswith("#"):
                if h != "#" and h[1:] not in p.ids:
                    e(f"anchor {h} has no target")
                continue
            if not os.path.isfile(file_for(h)):
                e(f"broken link {h}")
        types = set()
        for raw in p.jsonld:
            try:
                data = json.loads(raw)
            except ValueError as ex:
                e(f"JSON-LD does not parse: {ex}")
                continue
            for node in data.get("@graph", [data]):
                t = node.get("@type")
                types.update(t if isinstance(t, list) else [t])
        if "HomeAndConstructionBusiness" not in types and not any("HomeAndConstructionBusiness" in str(x) for x in types):
            e("no HomeAndConstructionBusiness schema")
        if path in ("/garage-floor-coating", "/basement-floor-coating", "/epoxy-floor-coating", "/flake-epoxy-flooring",
                    "/patio-and-porch-coating", "/commercial-epoxy-flooring", "/industrial-epoxy-flooring") or \
                path.startswith(("/concrete-coating-", "/epoxy-garage-floor-coating/", "/epoxy-concrete-floors/")):
            if "Service" not in types:
                e("service/location page without Service schema")
        if 'id="quote"' in "".join(p.ids) or "quote" in p.ids:
            pass
        if old:
            want_t = old["title"]

            if path not in TITLE_EXCEPTIONS and p.title != kept(path, "title"):
                e(f"title changed: {p.title!r} vs kept {kept(path, 'title')!r}")
            if path not in ("/geo-pages",) and h1s and old["h1"] and h1s[0] != kept(path, "h1"):
                e(f"H1 changed: {h1s[0]!r} vs kept {kept(path, 'h1')!r}")
            _ = want_t

    for t, n in titles.items():
        if n > 1:
            errors.append(f"duplicate title x{n}: {t!r}")
    for d, n in descs.items():
        if n > 1:
            errors.append(f"duplicate description x{n}: {d!r}")
    for path in in_sitemap:
        if path not in pages:
            errors.append(f"sitemap lists {path} but no file")
    for path in OLD:
        if path not in pages:
            errors.append(f"old URL not rebuilt: {path}")

    # new URL set from the brief
    cities = ["rockford", "loves-park", "machesney-park", "rockton", "roscoe", "belvidere", "cherry-valley", "pecatonica",
              "winnebago", "freeport", "byron", "durand", "poplar-grove"]
    for c in cities:
        path = f"/concrete-coating-{c}-il"
        if path not in pages:
            errors.append(f"missing location page {path}")
            continue
        p = pages[path]
        links = set(p.hrefs)
        for svc in ("/garage-floor-coating", "/basement-floor-coating", "/flake-epoxy-flooring", "/patio-and-porch-coating",
                    "/commercial-epoxy-flooring", "/epoxy-floor-coating", "/industrial-epoxy-flooring"):
            if svc not in links:
                errors.append(f"{path}: no link to {svc}")
        near = [h for h in links if h.startswith("/concrete-coating-") and h != path]
        if len(near) < 3:
            errors.append(f"{path}: only {len(near)} nearby city links")
        if "quote" not in p.ids:
            errors.append(f"{path}: no quote form")
    for svc in ("/garage-floor-coating", "/basement-floor-coating", "/flake-epoxy-flooring", "/patio-and-porch-coating",
                "/commercial-epoxy-flooring", "/epoxy-floor-coating", "/industrial-epoxy-flooring"):
        links = set(pages[svc].hrefs)
        miss = [c for c in cities if f"/concrete-coating-{c}-il" not in links]
        if miss:
            errors.append(f"{svc}: service-area block missing {miss}")

    # A2P 10DLC: no forms anywhere; every page links Privacy Policy + Terms and carries the SMS disclosure
    import glob
    for f in glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True):
        html_txt = open(f, encoding="utf-8").read()
        rel = os.path.relpath(f, SITE)
        if '<form class="quote"' in html_txt:
            for need in ('name="sms_consent"', 'name="marketing_consent"', "reply STOP to unsubscribe", "Text HELP to"):
                if need not in html_txt:
                    errors.append(f"{rel}: form missing {need!r}")
            if re.search(r'name="(sms|marketing)_consent"[^>]*checked', html_txt):
                errors.append(f"{rel}: consent box pre-checked")
        for need in ('href="/privacy-policy"', 'href="/terms-and-conditions"', "Reply STOP to opt out", "HELP for help",
                     "Message frequency varies", "Message and data rates may apply"):
            if need not in html_txt:
                errors.append(f"{rel}: missing {need!r}")
    for need_page in ("privacy-policy.html", "terms-and-conditions.html"):
        if not os.path.exists(os.path.join(SITE, need_page)):
            errors.append(f"missing {need_page}")
    if "will not be shared with any third parties" not in open(os.path.join(SITE, "privacy-policy.html")).read():
        errors.append("privacy policy missing the no-sharing clause")

    robots = open(os.path.join(SITE, "robots.txt")).read()
    if "Allow: /" not in robots or f"Sitemap: {S.DOMAIN}/sitemap.xml" not in robots:
        errors.append("robots.txt does not allow all / point to sitemap")

    for w in warns:
        print("warn ", w)
    for er in errors:
        print("ERROR", er)
    print(f"\n{len(pages)} pages, {len(in_sitemap)} in sitemap, {len(errors)} errors, {len(warns)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
