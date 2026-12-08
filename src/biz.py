"""Business facts used across every page. Change a value here, run `python3 src/build.py`,
and every page, schema block and the sitemap update together.

Anything marked CONFIRM came from the old site or a public listing and should be
checked with the owner before launch.
"""

DOMAIN = "https://www.diedrichepoxy.com"
NAME = "Diedrich Epoxy Flooring"
SHORT = "Diedrich Epoxy"

# CONFIRM: (815) 200-1290 is the "Main Phone" on the old Hibu site and in its schema.
# Hibu sites usually show a Hibu call-tracking number as the main line. If the client is
# leaving Hibu, switch this to a number they own (and match it on Google Business Profile).
PHONE = "(815) 200-1290"
PHONE_E164 = "+18152001290"
ALT_PHONE = "(815) 988-2389"          # "Alternate Phone" on the old site
EMAIL = "diedrichconcreteinc@outlook.com"

STREET = "1111 Taylor St"             # from the old site's schema; not shown on the page
CITY = "Pecatonica"
REGION = "IL"
ZIP = "61063"
LAT, LNG = 42.30577, -89.35681

# Old site: Mon-Sun 7:00 am - 7:00 pm
HOURS_TEXT = "Open 7 days, 7am to 7pm"
HOURS_SCHEMA = [{"days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                 "opens": "07:00", "closes": "19:00"}]
FOUNDED = "1997"                      # old site: "serving Northern Illinois and Southern Wisconsin since 1997"
PAYMENT = "Cash, Check"
LANGUAGES = ["English", "Spanish"]

FACEBOOK = "https://facebook.com/Diedrich-Epoxy-Flooring-114149761679662"
GOOGLE_PROFILE = "https://g.page/r/CbDG9VexleEnEB0"
GOOGLE_REVIEW = "https://g.page/r/CbDG9VexleEnEB0/review"
# "View Design Options" on the old site. CONFIRM it stays live after leaving Hibu.
COLOR_CHART = "https://online.flippingbook.com/view/1048544607/"

# Kept from the old site so Search Console ownership isn't lost.
GOOGLE_SITE_VERIFICATION = "xPK74KfH6YliM_my8PReeYVJhKJNwIdpliSQERp-RVU"

# ---- Lead form -------------------------------------------------------------------------
# GoHighLevel inbound webhook in the Diedrich Epoxy Flooring sub-account
# (workflow "0. Website Form - Inbound Webhook"). Accepts JSON with CORS, tested Dec 2026.
# Previously: set this to where leads should go (GoHighLevel inbound webhook,
# Formspree, Zapier hook, etc.). Until it's set the form tells visitors to call instead.
FORM_ENDPOINT = "https://services.leadconnectorhq.com/hooks/cIEdwL4mQ9XSr26tGI6A/webhook-trigger/jArgroLBbc7jlD0MBBlN"
FORM_ENCODING = "json"                # "json", "form" (urlencoded) or "no-cors" (webhooks without CORS headers)

# ---- Analytics -------------------------------------------------------------------------
GA4_ID = ""                           # e.g. "G-XXXXXXXXXX"; empty = not loaded
# CONFIRM: this Meta Pixel ID is on the old site. Make sure it belongs to the client's own
# ad account (not Hibu's) before keeping it. Empty string = pixel not loaded.
META_PIXEL_ID = "1433268207427924"

# ---- Reviews ---------------------------------------------------------------------------
# CONFIRM: 5.0 from 7 reviews is what HomeAdvisor/Angi show. Swap in the Google numbers
# once you have them (usually the bigger, more trusted count).
RATING = "5.0"
REVIEW_COUNT = 7
REVIEW_SOURCE = "HomeAdvisor"
# Paste 2-3 short, real reviews here (copy them word for word from Google).
# The review cards stay hidden until this list has entries.
REVIEWS = [
    # {"quote": "...", "name": "First name + last initial", "place": "Roscoe, IL", "source": "Google"},
]

# ---- Facts used in copy and FAQs -------------------------------------------------------
# CONFIRM all four with the owner. These are conservative, typical values for a
# ground-and-flake system, written so they're true for most products.
WALK_ON = "about 24 hours"
DRIVE_ON = "about 72 hours"
PRICE_2CAR = "$2,000 and $4,000"      # typical Northern Illinois range for a 2-car flake floor
WARRANTY = ("Warranty coverage depends on the system and the shape of your slab, so we put it in "
            "writing on your estimate before you sign anything. Ask us about it at the estimate.")

# Offers. The old site's Oct 31 offers have expired; these four had no end date.
OFFERS = [
    ("$150 off", "a 2-car garage floor"),
    ("$200 off", "a 3-car garage floor"),
    ("15% off", "for seniors, veterans and first responders"),
    ("$50 off", "your next project for every friend you refer"),
]
OFFER_TERMS = "Offers can't be combined. Ask about current offers at your estimate."
