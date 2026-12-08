# Diedrich Epoxy Flooring: website

Plain static site: HTML, one stylesheet (`site/styles.css`), one small script
(`site/main.js`), self-hosted fonts and WebP photos. No framework, no page builder.

```
site/      the website. Upload this folder; nothing else is needed to serve it.
src/       the Python generator that writes site/*.html, sitemap.xml and robots.txt
audit/     the crawl of the old site and the old-vs-new URL / H1 / title table
```

## Edit, build, check

Copy and business facts live in `src/`:

| File | What's in it |
|---|---|
| `src/biz.py` | Phone, hours, address, form endpoint, GA4 / pixel IDs, price range, cure times, warranty, offers, reviews |
| `src/cities.py` | Copy for every town (the 13 main towns and the older city pages) |
| `src/content.py` | Shared blocks: how it works, what's included, FAQs |
| `src/pages.py` | Every page and its sections |
| `src/photos.py` | Photo list, alt text, which photo leads each page |

```bash
python3 src/build.py
```

```bash
python3 src/verify.py
```

`build.py` rewrites every page, `sitemap.xml`, `robots.txt` and `audit/url-parity.md`, and stops
if any old URL is missing. `verify.py` checks every page: one H1, title and description length,
self-canonical, robots meta, alt text, image sizes, broken links and anchors, JSON-LD,
sitemap contents, and that each old page kept its title and H1.

Photos only need re-exporting if the originals change (needs Pillow):

```bash
python3 src/images.py /path/to/original/photos
```

Preview with clean URLs (the way the host serves them):

```bash
python3 src/serve.py
```

## Deploy

URLs have no trailing slash and no `.html` (`/garage-floor-coating`, matching the old site). Pages are
stored as `garage-floor-coating.html`, so the host has to serve clean URLs:

- **Netlify:** works as is. `netlify.toml` publishes `site/` and sends the bare domain to `www`.
- **Cloudflare Pages:** build command empty, output directory `site`. Clean URLs and `_headers` work out of the box.
- **Vercel:** set the root directory to `site` and add `{"cleanUrls": true, "trailingSlash": false}` as `vercel.json`.

`site/_headers` sets long cache lifetimes for CSS, JS, fonts and photos (Netlify and Cloudflare read it).
Turn on Brotli/gzip if the host doesn't by default.

## Before launch

1. **Form endpoint.** Set `FORM_ENDPOINT` in `src/biz.py` and rebuild. Until then the form tells people to
   call. Any webhook works (a GoHighLevel inbound webhook, Zapier, Make). The form sends `name, phone, city,
   project, size, sms_consent, page, submitted_at` plus `utm_*`, `gclid`, `fbclid`, `msclkid`, `landing`,
   `referrer`. If the webhook doesn't send CORS headers, set `FORM_ENCODING = "no-cors"`. Send a real test
   lead after launch either way.
2. **Phone number.** `(815) 200-1290` is the main number on the old Hibu site. If it's a Hibu call-tracking
   line it will stop working when Hibu is cancelled. Swap in the owner's number in `biz.py` before cutting over.
3. **Tracking.** Add the GA4 ID. Confirm the Meta Pixel ID belongs to the client's own ad account.
   The thank-you page fires `lead` (dataLayer), `generate_lead` (GA4) and `Lead` (Meta) once per submission.
4. **Facts to confirm with the owner:** price range, walk-on / drive-on times, warranty wording, the four offers,
   review count and rating, hours. All in `biz.py`.
5. **Reviews.** Paste 2-3 real reviews (word for word, with first name and town) into `REVIEWS` in `biz.py`.
   The review cards stay hidden until there are real ones.
6. **Domain.** Keep `https://www.diedrichepoxy.com` as the main address. Redirect the bare domain to it.
7. **Search Console.** After DNS moves, submit `https://www.diedrichepoxy.com/sitemap.xml` and inspect the home
   page and two or three city pages.
8. **Optional 301s.** `/blog-settings`, `/add-and-edit-blog-posts`, `/manage-post-settings` and `/hibu-video-splash`
   are leftover Duda/Hibu pages. They're kept live and noindex so nothing 404s. Once the new site is indexed,
   301 them to `/`.
