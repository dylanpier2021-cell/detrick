# What changed and why

Notes for Diedrich Epoxy Flooring on the rebuilt website.

## What stayed the same, on purpose

- **Every page address.** All 82 pages on the old site are at the exact same URL, spelled the same, no
  trailing slash. Google's existing rankings and every link people have shared keep working.
- **Every page title and main heading (H1).** These are what Google has been ranking you on, so they're
  word for word the same on 70 of the 82 pages. The other 12 are below: 7 had another town's name pasted in
  by mistake, 4 are leftover builder pages, and 1 is the service-area page.
- **Your fonts, colors and layout.** Same typefaces, same dark header, same blue for the buttons, same
  page order. It should feel like your site, just faster and cleaner.

## What changed

**Real job photos lead every page.** The top of each page is a big photo of a floor your crew put
down. No stock photos anywhere. Every photo has a plain description for Google Images and screen readers.

**The estimate form is right there.** On a phone, the headline, one line about what you do and the
"Get My Free Estimate" button all show before anyone scrolls. The form is five quick taps: name, phone,
town, garage/basement/other, size. A Call / Free Estimate bar stays at the bottom of the screen on
phones, and the phone number is in the header on every page.

**It's fast.** In Google's Lighthouse test on mobile, the new pages score 98-99 for speed and 100 for SEO.
The old home page scored 81 for speed and 85 for SEO in the same test, and its main photo took 4.9 seconds to
show versus about 2.2 now. Photos are compressed and only load as you scroll. Speed is a ranking factor,
and slow sites lose people before the page even shows. (Run PageSpeed Insights again after launch; the live
host will add compression and caching on top.)

**13 new town pages.** Rockford, Loves Park, Machesney Park, Rockton, Roscoe, Belvidere, Cherry Valley,
Pecatonica, Winnebago, Freeport, Byron, Durand and Poplar Grove each get a page at
`/concrete-coating-{town}-il` with the heading "Concrete Coating in {Town}, IL". Each one is written for
that town (its housing, drive time from Pecatonica, what winter does to its concrete) rather than one page
with the name swapped. They link to every service and to nearby towns.

**2 new service pages.** Flake Epoxy Flooring (`/flake-epoxy-flooring`) and Patio & Porch Coating
(`/patio-and-porch-coating`). The brief also listed `/commercial-floor-coating`, but you already rank with
`/commercial-epoxy-flooring`, so I kept that one rather than make a second page competing with it.

**Plain, specific copy.** No "elevate your space" filler. Pages say what you do: grind the slab, fix the
cracks, flake it wall to wall, clear coat, done in about a day, walk on it in a day, park on it in three.

**Answers to the questions people ask.** Every service and town page has short FAQs (cost, cure time,
warranty, flake vs. paint, why you grind) marked up so Google can show them in search results.

**Behind the scenes for Google.** Business details (name, phone, address, hours, towns served) are
built into every page in the format Google reads, plus service and FAQ details on the pages that need
them. There's a fresh sitemap, a robots file that lets everything be crawled, and a self-referencing
canonical tag on every page.

**Leads are tracked.** After someone sends the form they land on a thank-you page that records the lead
in Google Analytics and Meta (once, so it's never double counted). The form also saves which ad or
search brought them in.

**Live chat.** Your GoHighLevel chat bubble is on every page, so chats land in the same inbox as your texts.
It loads a moment after the page so it doesn't slow anything down, and on phones it sits above the Call / Free
Estimate bar instead of covering it.

**Scroll animations are calmer.** Sections still ease in as you scroll, but faster and subtler, with no
bouncing. Anyone who has "reduce motion" turned on in their phone settings sees no animation at all.

**A privacy policy.** Needed now that the form has a text-message consent box. Phone carriers require it.

## Fixes to the old pages

| Page | What was wrong | Fixed to |
|---|---|---|
| `/epoxy-garage-floor-coating/galena-il` | Title said Cherry Valley | Galena |
| `/epoxy-garage-floor-coating/pecatonica-il` | H1 said Winnebago | Pecatonica |
| `/epoxy-garage-floor-coating/winnebago-il` | H1 said Pecatonica | Winnebago |
| `/epoxy-garage-floor-coating/sycamore-il` | H1 said South Beloit | Sycamore |
| `/epoxy-concrete-floors/roscoe-il` | Title said Rockton | Roscoe |
| `/epoxy-concrete-floors/stillman-valley-il` | Title said Oregon | Stillman Valley |
| `/epoxy-concrete-floors/delevan-wi` | "Delevan" (misspelled) in title and H1 | Delavan |
| `/geo-pages` | Empty page with no heading, same title as the home page | "Service Areas" hub linking every town |

## Addresses I'd change if we weren't protecting rankings (kept as is)

- `/epoxy-concrete-floors/delevan-wi`: the town is Delavan. The garage page spells it right
  (`/epoxy-garage-floor-coating/delavan-wi`). Fixing the address would mean a redirect, so it stays.
- `/geo-pages`: builder jargon. `/service-areas` would be better, but it stays.
- `/blog-settings`, `/add-and-edit-blog-posts`, `/manage-post-settings`: help pages from the old site
  builder that got published by accident. `/hibu-video-splash`: Hibu's video pop-up. All four now show a short
  "this page has moved" page, hidden from Google. Once the new site is settled in, redirect them to the home page.
- **Two pages per town.** Most towns have both `/epoxy-garage-floor-coating/{town}` and
  `/epoxy-concrete-floors/{town}`, and now the new `/concrete-coating-{town}-il` too. The concrete-floors pages
  are titled "Concrete Coating | {Town}", which is the same search as the new town pages. I kept all of them so
  nothing that ranks today disappears. Each old page links to the new town page, so Google can see which one is
  the main one. Watch Search Console for 2-3 months. If an old concrete-floors page and a new town page split
  the same search, redirect the old one to the new one.
- 41 old titles run longer than 60 characters, so Google cuts them off with "…". They were kept word for word
  because they rank. Shortening them is an easy later win, a few at a time.

## Please confirm before launch

1. **Phone number.** The site now uses (815) 988-2389, your number in our system and the "alternate" on the
   old site. The old main line, (815) 200-1290, looks like a Hibu tracking number that stops working when Hibu is
   cancelled. Is 988-2389 the number you want customers calling? It should match your Google listing.
2. **Price guide.** The FAQ says most 2-car garages run $2,000-$4,000. Is that right for your area?
3. **Cure times.** Walk on in about 24 hours, park in about 72. Right for your system?
4. **Warranty.** The site says the warranty is written on the estimate. If you have a standard warranty
   (years, what it covers), it should be on the site.
5. **Offers.** $150 off a 2-car, $200 off a 3-car, 15% off for seniors/veterans/first responders, $50
   referral. Still current?
6. **Reviews.** The site shows 5.0 from 7 reviews on HomeAdvisor. Send 2-3 favorite Google reviews to
   feature (word for word, first name and town).
7. **Before/after photos.** None exist yet. A before shot from the same spot as the after, on the next few
   jobs, is the single best thing you could add.
8. **Form.** Where should leads go (GoHighLevel, email, text)? The form needs that address to work.
