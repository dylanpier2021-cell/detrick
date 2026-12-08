"""Page content. Each function adds one or more pages with lib.page()."""
import biz as S
from cities import CITIES, PRIMARY
from content import FAQ, STEPS
from lib import (ICON, PAGES, SERVICES, STARS, TEL, areas_section, city_label, concrete_path, cta_band, cta_row,
                 drive_text, esc, faq_section, full_src, garage_path, head, hero, included_section, kept,
                 main_path, mosaic, nearest, offers_section, page, photo, pills, proof, service_schema,
                 services_section, split, steps_section, why_holds_section)
from photos import HEROES, PHOTOS

D = S.DOMAIN

def hero_alt(name):
    return PHOTOS[HEROES[name][0]][2]

def svc_url(path):
    return D + path

def related(exclude):
    links = [(n, p) for p, n, _k, _d in SERVICES if p != exclude]
    return f'''<section class="section"><div class="wrap">{head("Related services", "Other floors we coat")}{pills(links)}
{cta_row()}</div></section>'''

def facts(rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{esc(k)}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"

def service_list(city=None):
    where = f" in {city}" if city else ""
    lis = "".join(f'<li><strong><a href="{p}">{n}</a></strong>{d}</li>' for p, n, _k, d in SERVICES)
    return lis, where

WHY_US = [
    ("Family owned and local", f"Based in Pecatonica and working concrete in this area since {S.FOUNDED}, with over 30 years of concrete experience."),
    ("We grind every floor", "No acid etching and no shortcuts on prep. It's the difference between a floor that lasts and one that peels."),
    ("Most floors done in a day", "One-, two- and three-car garages are usually a single day of work."),
    ("A written price", "Free in-home estimate. The price on it is the price you pay."),
    ("Discounts that matter", "15% off for seniors, veterans and first responders."),
    ("Insured, certified installers", "The people on your floor are our crew, trained on the systems we install."),
]

def why_us(bg="section--night", h2="Why homeowners pick Diedrich", img="g26"):
    lis = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in WHY_US)
    return f'''<section class="section {bg}"><div class="wrap split split--flip">
<div class="split__media" data-reveal="fade">{photo(img, "(min-width: 900px) 50vw, 100vw")}</div>
<div data-reveal>{head("Why Diedrich", h2)}<ul class="spec">{lis}</ul>{cta_row()}</div>
</div></section>'''

GARAGE_PHOTOS = ["g3", "g4", "g5", "g10", "g11", "g12", "g13", "g15", "g16", "g17", "g21", "g27", "g28", "g29",
                 "g32", "g33", "g35", "g39", "g43", "g18"]
CITY_HEROES = ["city1", "city2", "city3", "city4", "city5", "city6"]

# ================================================================== home
def home():
    path = "/"
    body = hero(kept(path, "h1"),
                "Flake epoxy floors for garages, basements and porches, ground, repaired and coated by a family crew from "
                "Pecatonica. Most floors are done in one day.",
                "home", hero_alt("home"), eyebrow="Pecatonica, IL &middot; Serving Rockford and the Stateline")
    body += proof()
    body += steps_section()
    body += mosaic(["g13", "g40", "g24", "g9", "g43"],
                   ["Garage in blue-gray flake, entry steps coated to match", "Front porch in a light flake",
                    "Basement stairs in blue flake", "Covered side porch in blue-gray flake", "High-gloss topcoat on a gray flake garage"],
                   h2="Real floors, put down by our crew",
                   lead="Every photo on this site is a floor we installed. No stock photos.")
    body += split("Family owned since " + S.FOUNDED, "Epoxy concrete flooring for Rockford-area homes",
                  f"<p>Diedrich Epoxy Flooring is a family-owned concrete company based in Pecatonica, about 25 minutes west of "
                  f"Rockford. We've been working concrete in Northern Illinois and Southern Wisconsin since {S.FOUNDED}, and "
                  f"today most of what we do is coatings: flake floors for garages, basements, porches and shops.</p>"
                  f"<p>That concrete background is the point. A coating is only as good as the slab under it, so we grind every "
                  f"floor, fix the cracks and pits, and only then put down a system thick enough to handle salt, hot tires and "
                  f"years of Illinois winters.</p>"
                  f"<p>We install flake, quartz, metallic and solid-color systems. Most homeowners pick flake, and most garages "
                  f"are done in a day.</p>",
                  "g26", bg="section--stone")
    body += why_holds_section()
    body += services_section(lead="Real photos from real jobs. Pick a floor to see how we do it.")
    body += offers_section()
    body += areas_section(bg="")
    fq, fs = faq_section(["time", "cure", "cost", "paint", "grind", "warranty"], bg="section--stone")
    body += fq + cta_band()
    page(path, kept(path, "title"),
         "Flake epoxy and concrete coating for garages, basements and porches in Rockford, IL. Family owned since 1997. Most floors done in a day.",
         kept(path, "h1"), body, page_id="home", hero="home", schema=[fs], priority="1.0",
         note="H1 kept word for word even though it uses “Transform”; the extra coupon amounts that were marked up as H1s are now plain text.")

# ================================================================== service pages
def garage():
    path = "/garage-floor-coating"
    crumbs = [("Home", "/"), ("Garage Floor Coating", None)]
    body = hero(kept(path, "h1"),
                "Full-flake garage floors that stand up to road salt, hot tires and oil. Ground, repaired and coated in about a "
                "day by a family crew from Pecatonica.", "garage", hero_alt("garage"), crumbs=crumbs)
    body += proof()
    body += split("Garage floors", "Epoxy garage floor coatings in Rockford, IL",
                  "<p>A bare garage floor in Rockford has a hard life. Every winter, salt brine drips off the car and soaks in. "
                  "It freezes, expands and pops off the surface, which is why so many garage floors are pitted by the door. Add "
                  "oil drips, tire marks and the dust that comes off untreated concrete, and the floor never looks clean.</p>"
                  "<p>We fix that in about a day. We diamond-grind the slab, fill the cracks and pits, put down a base coat, "
                  "broadcast flake wall to wall and seal it with a clear topcoat. You end up with a floor that's sealed against "
                  "salt and oil, has a little texture for grip, and cleans up with a hose and a squeegee.</p>"
                  "<p>We do one-car detached garages in older neighborhoods and three-car garages in new subdivisions, and we "
                  "price each one after we've seen it.</p>", "g21")
    body += included_section(img="g4", bg="section--stone")
    body += steps_section(bg="")
    body += why_holds_section()
    body += mosaic(["g13", "g27", "g10", "g43", "g29"],
                   ["Blue-gray flake with the steps coated to match", "Blue flake with a coated back step",
                    "Gray flake under a workbench wall", "High-gloss gray flake", "Tan flake with a coated step"],
                   h2="Garage floors we've done", lead="A few recent garages. Every one was ground, repaired and coated in about a day.")
    body += offers_section()
    fq, fs = faq_section(["time", "cure", "cost", "paint", "grind", "empty", "cracks", "warranty"])
    body += fq + areas_section() + related(path) + cta_band()
    page(path, kept(path, "title"),
         "Epoxy garage floor coatings in Rockford, IL. Diamond-ground, full-flake floors built for salt, hot tires and oil. Most done in one day.",
         kept(path, "h1"), body, page_id="garage", hero="garage", crumbs=crumbs, priority="0.9",
         schema=[service_schema("Garage Floor Coating", svc_url(path), "Diamond-ground, full-broadcast flake garage floor coatings with a clear topcoat."), fs],
         note="H1 kept word for word (it uses “Transform”). H2 tightened.")

def basement():
    path = "/basement-floor-coating"
    crumbs = [("Home", "/"), ("Basement Floor Coating", None)]
    body = hero(kept(path, "h1"),
                "A sealed basement floor that handles a little damp, wipes clean and doesn't trap smells. Ground, repaired and "
                "coated in about a day.", "basement", hero_alt("basement"), crumbs=crumbs)
    body += proof()
    body += split("Basement floors", "A basement floor you can actually use",
                  "<p>Most basements around here start out the same way: bare or painted concrete that's dusty, dull and peeling "
                  "in spots. Carpet goes musty after one wet spring. A coated floor is a better fit for how basements really "
                  "get used.</p>"
                  "<p>We grind the slab, fill the cracks and the low spots around floor drains, then coat it with flake and a "
                  "clear topcoat. It's sealed, so spills and a little water wipe up instead of soaking in. It brightens the room, "
                  "and it works for a rec room, a workout corner, a laundry area or storage.</p>"
                  "<p>We coat basement stairs too, and we can run the coating a few inches up the wall as a cove base so the "
                  "edge is easy to mop.</p>", "g6")
    items = [
        ("Diamond grinding", "The whole slab is ground so the coating bonds to clean, open concrete."),
        ("Old paint and glue removed", "Floor paint, carpet glue and tile mastic get ground off. Coatings don't stick to them for long."),
        ("Crack and low-spot repair", "Cracks, old patches and the dips around floor drains are filled before coating."),
        ("Flake system with a clear topcoat", "Full flake broadcast and a hard clear coat. Easy to clean and easy on the eyes."),
        ("Stairs and cove base", "Basement stairs and a cove base up the wall can be added. We note them on your estimate."),
        ("Cleanup and a written price", "We haul off our dust and materials. The price on your estimate is the price you pay."),
    ]
    body += included_section(h2="What's included in a basement floor", img="g44", items=items, bg="section--stone")
    body += mosaic(["g7", "g23", "g24", "g38", "g25"],
                   ["Brown and gray flake in an open basement room", "Blue-gray flake in a basement with blue walls",
                    "Basement stairs in blue flake", "Glossy flake in a basement bar area", "Stairs in tan and black flake"],
                   h2="Basements and stairs we've done")
    third = ("Back to using the room", f"Walk on it in {S.WALK_ON}. Move furniture back after {S.DRIVE_ON}. Spills wipe up and the floor doesn't hold smells.")
    body += steps_section(bg="section--stone", cta=None) .replace(f"<h3>{STEPS[2][0]}</h3><p>{STEPS[2][1]}</p>", f"<h3>{third[0]}</h3><p>{third[1]}</p>")
    fq, fs = faq_section(["basement_water", "time", "cure", "colors", "cracks", "warranty"],
                         extra=[("How is a basement floor priced?",
                                 "By square footage, plus any repairs, stairs or cove base. We measure at the free estimate and "
                                 "give you a written price. Doing the garage at the same time? Ask about bundling the two.")])
    body += fq + areas_section() + related(path) + cta_band()
    page(path, kept(path, "title"),
         "Basement floor coating in Pecatonica, Rockford and nearby. Sealed, easy-to-clean flake floors that handle damp. Free in-home estimates.",
         kept(path, "h1"), body, page_id="basement", hero="basement", crumbs=crumbs, priority="0.8",
         schema=[service_schema("Basement Floor Coating", svc_url(path), "Ground and sealed flake epoxy coatings for basement floors and stairs."), fs])

def epoxy():
    path = "/epoxy-floor-coating"
    crumbs = [("Home", "/"), ("Epoxy Floor Coating", None)]
    body = hero(kept(path, "h1"),
                "Garages, basements, stairs, laundry rooms, workshops and entries. If it's concrete, we can grind it, repair it "
                "and coat it.", "epoxy", hero_alt("epoxy"), crumbs=crumbs)
    body += proof()
    body += split("Epoxy floor coating", "Epoxy floor coating for any concrete floor",
                  "<p>Epoxy floor coating is a family of systems, not one product. What they share is the prep: we diamond-grind "
                  "the concrete, repair the cracks and pits, and bond the coating to clean, open concrete so it doesn't peel.</p>"
                  "<p>Then we pick the system for the room:</p><ul>"
                  "<li><strong>Flake.</strong> Our most popular. Colored flake broadcast into the base coat and sealed with a clear "
                  "topcoat. Hides dust and old imperfections and adds grip.</li>"
                  "<li><strong>Quartz.</strong> Colored quartz sand built up in layers. Very hard and very grippy, good for wet "
                  "areas and business floors.</li>"
                  "<li><strong>Solid color.</strong> A clean single-color finish for workshops and utility spaces.</li>"
                  "<li><strong>Metallic.</strong> A decorative, marbled finish for basements and showrooms.</li></ul>", "g18")
    rooms = [("Garages", "/garage-floor-coating"), ("Basements", "/basement-floor-coating"), ("Stairs and landings", None),
             ("Laundry and utility rooms", None), ("Mudrooms and entries", None), ("Workshops and pole buildings", None),
             ("Porches, stoops and patios", "/patio-and-porch-coating"), ("Shops and showrooms", "/commercial-epoxy-flooring")]
    lis = "".join(f'<li><a href="{p}">{n}</a></li>' if p else f"<li>{n}</li>" for n, p in rooms)
    body += f'''<section class="section section--stone"><div class="wrap">
{head("Rooms we coat", "Rooms we coat", "If the floor is concrete, it can be ground and coated. These are the ones we do most.")}
<ul class="areas" data-reveal>{lis}</ul>
</div><div class="mosaic mosaic--full" style="margin-top:36px">{"".join(f'<figure data-reveal="fade" style="--i:{i}">{photo(k, "(min-width: 900px) 25vw, 50vw" if i else "(min-width: 900px) 50vw, 100vw")}</figure>' for i, k in enumerate(["g14", "g12", "g17", "g25", "g22"]))}</div>
<div class="wrap">{cta_row()}</div></section>'''
    benefits = [
        ("Sealed against water, salt and oil", "Spills sit on top instead of soaking into the concrete."),
        ("Easy to clean", "A mop, a hose or a squeegee. No more concrete dust tracked into the house."),
        ("A brighter room", "A glossy floor reflects light, which you notice right away in a garage or basement."),
        ("Hides wear", "Flake hides small stains, old patches and dust between cleanings."),
        ("Better grip", "The flake texture is less slick than bare or painted concrete, and grit can be added where it's wet."),
        ("Doesn't peel like paint", "Bonded to ground concrete and sealed with a hard topcoat, it holds up for years."),
    ]
    body += included_section(h2="Benefits of an epoxy floor coating", lead="Why people stop painting their floors and coat them instead.", img="g43", items=benefits)
    fq, fs = faq_section(["colors", "grind", "slip", "paint", "cracks", "time", "warranty"], bg="section--stone")
    body += fq + areas_section(bg="") + cta_band()
    page(path, kept(path, "title"),
         "Epoxy floor coating for garages, basements, stairs, workshops and entries. Ground, repaired and coated by a family crew from Pecatonica, IL.",
         kept(path, "h1"), body, page_id="epoxy", hero="epoxy", crumbs=crumbs, priority="0.8",
         schema=[service_schema("Epoxy Floor Coating", svc_url(path), "Epoxy floor coating systems (flake, quartz, solid and metallic) for concrete floors."), fs])

def flake():
    path = "/flake-epoxy-flooring"
    crumbs = [("Home", "/"), ("Flake Epoxy Flooring", None)]
    h1 = "Flake Epoxy Flooring"
    body = hero(h1, "Our most popular floor: a ground slab, a base coat, flake broadcast wall to wall and a clear topcoat. "
                    "Built for garages that see salt every winter.", "flake", hero_alt("flake"), crumbs=crumbs)
    body += proof()
    body += split("How it's built", "What a flake floor is",
                  "<p>A flake floor is built in layers, usually in a single day:</p><ol>"
                  "<li><strong>Ground concrete.</strong> We diamond-grind the slab to take off the weak top layer and open it up.</li>"
                  "<li><strong>Repairs.</strong> Cracks, pits and spalls are filled and ground flush.</li>"
                  "<li><strong>Base coat.</strong> A pigmented base coat goes down over the whole floor.</li>"
                  "<li><strong>Full flake broadcast.</strong> While the base coat is wet, we throw flake until no base coat shows "
                  "through. That's called broadcasting to refusal.</li>"
                  "<li><strong>Scrape and vacuum.</strong> Once it sets, we scrape off the loose flake and vacuum.</li>"
                  "<li><strong>Clear topcoat.</strong> A hard clear coat locks the flake in and gives the floor its finish.</li></ol>",
                  "g42")
    body += split("Full broadcast", "Full broadcast vs. a sprinkle of flake",
                  "<p>Garage floor kits from the hardware store come with a small bag of flake to sprinkle over a thin coat of "
                  "paint. What you get is a painted floor with a few chips in it. It looks fine for a while, then it starts "
                  "lifting under the tires.</p>"
                  "<p>A full broadcast is a different floor. Flake covers the entire surface, layers deep, so the finished floor "
                  "is thicker, has an even texture, and hides dust, small stains and the flaws in old concrete.</p>",
                  "g46", flip=True, bg="section--stone")
    body += why_holds_section()
    body += split("Color", "Picking a flake color",
                  "<p>Flake comes in blends of two to five colors. A few things worth knowing:</p><ul>"
                  "<li><strong>Mid-tone grays hide the most.</strong> They don't show dust, salt film or tire marks as fast as "
                  "very light or very dark blends.</li>"
                  "<li><strong>Lighter blends brighten a dark garage or basement,</strong> which helps if you work in there.</li>"
                  "<li><strong>Darker blends look sharp</strong> but show dust and salt residue sooner.</li></ul>"
                  f'<p>We bring real samples to your estimate so you can see them on your own floor, in your own light. You can '
                  f'also <a href="{S.COLOR_CHART}" rel="noopener">browse color options online</a>.</p>', "g19")
    body += mosaic(["g21", "g34", "g22", "g42", "g29"],
                   ["Blue and gray blend in a garage", "Finished edge at an asphalt driveway", "Clean edge where flake meets a wood floor",
                    "Beige, white and black blend on a porch", "Tan blend in a garage"], h2="Flake floors up close", bg="section--stone")
    fq, fs = faq_section(["paint", "grind", "colors", "slip", "time", "cure", "cost", "warranty"])
    body += fq + areas_section() + related(path) + cta_band()
    page(path, "Flake Epoxy Flooring | Rockford, IL | Diedrich Epoxy",
         "Flake epoxy floors around Rockford, IL: ground concrete, full flake broadcast and a clear topcoat. Built for salt and hot tires. Free estimates.",
         h1, body, page_id="flake", hero="flake", crumbs=crumbs, kind="new", priority="0.8",
         schema=[service_schema("Flake Epoxy Flooring", svc_url(path), "Full-broadcast flake epoxy floor system: diamond grind, base coat, flake to refusal and clear topcoat."), fs],
         note="New service page.")

def porch():
    path = "/patio-and-porch-coating"
    crumbs = [("Home", "/"), ("Patio & Porch Coating", None)]
    h1 = "Patio and Porch Coating"
    body = hero(h1, "Front porches, stoops, steps and back patios, coated with flake for grip and sealed against ice melt and sun.",
                "porch", hero_alt("porch"), crumbs=crumbs)
    body += proof()
    body += split("Porches and stoops", "Porches and stoops take the worst of winter",
                  "<p>Front steps get shoveled, salted and walked on more than any concrete you own. Ice melt soaks in, freezes and "
                  "flakes off the surface. Corners crumble. Porch paint peels by spring.</p>"
                  "<p>We grind the surface, rebuild chipped edges and spalled spots, then coat it with flake and a clear topcoat "
                  "made for outdoor use. Outdoor jobs get extra grit in the topcoat for footing, and the coating keeps water and "
                  "salt from soaking into the concrete.</p>"
                  "<p>It works on covered porches, open stoops, steps, walkways along the house and back patios, as long as the "
                  "slab itself is solid.</p>", "g1")
    outside = [("Front porches", "Covered or open, including the steps down to the walk."),
               ("Stoops and steps", "Treads, risers and the edges that chip first."),
               ("Back patios", "Slab patios off the back door or beside a deck."),
               ("Walkways along the house", "The narrow runs under the eaves that stay damp."),
               ("Screened and three-season porches", "Concrete floors that get some weather but not all of it."),
               ("Small repairs first", "Chipped edges and spalled spots are rebuilt before coating.")]
    body += included_section(h2="What we coat outside", lead="Outdoor concrete we coat most often.", img="g20", items=outside, bg="section--stone")
    body += mosaic(["g40", "g2", "g9", "g30", "g45"],
                   ["Front porch in a light flake", "Covered porch with white railings", "Side porch in blue-gray flake",
                    "Long side porch along a brick wall", "Back patio next to a deck"], h2="Porches and patios we've done")
    third = ("Back on your porch", f"Walk on it in {S.WALK_ON}. After that it's a broom and a hose, and no repainting every spring.")
    body += steps_section(bg="section--stone").replace(f"<h3>{STEPS[2][0]}</h3><p>{STEPS[2][1]}</p>", f"<h3>{third[0]}</h3><p>{third[1]}</p>")
    fq, fs = faq_section(["outdoor", "slip", "season", "cracks", "cure", "colors", "warranty"])
    body += fq + areas_section() + related(path) + cta_band(img="g41")
    page(path, "Patio & Porch Coating | Rockford, IL | Diedrich Epoxy",
         "Porch, stoop, step and patio coatings around Rockford, IL. Flake with a gritty, UV-stable topcoat that resists ice melt. Free estimates.",
         h1, body, page_id="porch", hero="porch", crumbs=crumbs, kind="new", priority="0.8",
         schema=[service_schema("Patio and Porch Coating", svc_url(path), "Flake coatings for porches, stoops, steps and patios with an outdoor-rated, slip-resistant topcoat."), fs],
         note="New service page.")

def commercial():
    path = "/commercial-epoxy-flooring"
    crumbs = [("Home", "/"), ("Commercial Epoxy Flooring", None)]
    body = hero(kept(path, "h1"), "Coated floors for shops, showrooms, service bays and back rooms, scheduled around your hours.",
                "commercial", hero_alt("commercial"), crumbs=crumbs)
    body += proof()
    uses = ("<ul><li>Auto repair and detail shops</li><li>Showrooms and retail floors</li><li>Warehouses and storage rooms</li>"
            "<li>Contractor shops and pole buildings</li><li>Back rooms and break rooms</li><li>Equipment and fleet garages</li></ul>")
    body += split("Business floors", "Commercial and industrial applications",
                  "<p>A business floor gets tested harder than a home garage: more traffic, more chemicals and less time to shut "
                  "down for the work. We plan commercial jobs around your schedule and pick the system for how the floor is "
                  f"used.</p>{uses}<p>Heavy production or warehouse floors? See <a href=\"/industrial-epoxy-flooring\">industrial "
                  "epoxy flooring</a>.</p>", "g43")
    reasons = [("Resists oil, fuel, antifreeze and salt", "Spills sit on the surface and clean up instead of staining the slab."),
               ("Fast to clean", "A squeegee, a mop or a floor scrubber. No more concrete dust on the shelves."),
               ("A brighter space", "A coated floor reflects light, so the same fixtures light the room better."),
               ("No more dusting concrete", "Sealed concrete stops shedding the fine dust that bare slabs do."),
               ("Grip where you need it", "Quartz or flake with added grit for areas that get wet or oily."),
               ("Looks the part", "A clean, finished floor tells customers you take care of the place.")]
    body += included_section(h2="Reasons to choose an epoxy coating", lead="What a coated floor does for a business.", img="g35", items=reasons, bg="section--stone")
    body += steps_section(bg="", intro="Same process as a home floor, planned around your hours.")
    fq, fs = faq_section(["commercial_hours", "grind", "slip", "cracks", "warranty"], bg="section--stone",
                         extra=[("How do you price commercial floors?",
                                 "By square footage, the condition of the slab and the system. We walk the space with you and "
                                 "give you a written quote.")])
    body += fq + areas_section(bg="") + related(path) + cta_band(h2="Get a quote for your floor", p="We'll walk the space, talk through the system and give you a written quote.")
    page(path, kept(path, "title"),
         "Commercial epoxy flooring for shops, showrooms, warehouses and service bays near Rockford, IL. Scheduled around your hours. Free quotes.",
         kept(path, "h1"), body, page_id="commercial", hero="commercial", crumbs=crumbs, priority="0.7",
         schema=[service_schema("Commercial Epoxy Flooring", svc_url(path), "Epoxy, flake and quartz floor coatings for shops, showrooms, warehouses and service bays."), fs])

def industrial():
    path = "/industrial-epoxy-flooring"
    crumbs = [("Home", "/"), ("Industrial Epoxy Flooring", None)]
    body = hero(kept(path, "h1"), "Thicker, chemical-resistant coatings for workshops, warehouses, equipment bays and production floors.",
                "industrial", hero_alt("industrial"), crumbs=crumbs)
    body += proof()
    body += split("Industrial floors", "High-quality industrial epoxy flooring systems",
                  "<p>Industrial floors fail for the same reasons garage floors do, only faster: poor prep, coatings that are too "
                  "thin, and chemicals the topcoat wasn't made for. We start with a full diamond grind and real repairs, then "
                  "build the coating to match the traffic and chemicals on your floor.</p>"
                  "<p>For heavy use that means a thicker build, a topcoat chosen for the fluids you use, and added grit in wet or "
                  "oily areas. If you need the space back fast, we'll plan the work in sections or around your shifts.</p>", "g5")
    look = [("Slab condition", "Cracks, joints, old coatings and oil-soaked areas, and what each needs before coating."),
            ("Traffic", "Foot traffic, carts, forklifts or equipment, which decides how thick the system needs to be."),
            ("Chemicals", "Oil, fuel, coolant, cleaners and salt, which decide the topcoat."),
            ("Safety", "Where the floor gets wet or oily, and how much grit it needs."),
            ("Downtime", "Whether we work in sections, on weekends or around shifts.")]
    body += included_section(h2="What we look at on an industrial floor", lead="Every industrial quote starts with a walk-through.", img="g28", items=look, bg="section--stone")
    fq, fs = faq_section(["commercial_hours", "grind", "cracks", "slip", "warranty"],
                         extra=[("Can you coat a floor that's had oil on it for years?",
                                 "Usually. Oil-soaked spots are degreased and ground out. Areas that are saturated deep can need "
                                 "to be cut out and patched. We'll look at it on the walk-through and tell you which is which.")])
    body += fq + areas_section() + related(path) + cta_band(h2="Set up a walk-through", p="We'll look at the floor, talk through traffic and chemicals, and give you a written quote.")
    page(path, kept(path, "title"),
         "Industrial epoxy flooring for workshops, warehouses and equipment bays in Northern Illinois. Thick, chemical-resistant builds. Free walk-through.",
         kept(path, "h1"), body, page_id="industrial", hero="industrial", crumbs=crumbs, priority="0.6",
         schema=[service_schema("Industrial Epoxy Flooring", svc_url(path), "Heavy-duty, chemical-resistant epoxy floor systems for industrial and warehouse floors."), fs])

# ================================================================== company pages
def about():
    path = "/about"
    crumbs = [("Home", "/"), ("About", None)]
    body = hero(kept(path, "h1"), f"A family-owned concrete company from Pecatonica, coating garages, basements and porches across "
                f"Northern Illinois and Southern Wisconsin since {S.FOUNDED}.", "about", hero_alt("about"), crumbs=crumbs)
    body += proof()
    body += split("Our story", "Diedrich Epoxy Flooring",
                  f"<p>Diedrich Epoxy Flooring is the coatings side of a family concrete business based in Pecatonica. We've been "
                  f"working concrete across Northern Illinois and Southern Wisconsin since {S.FOUNDED}, with over 30 years of "
                  f"concrete experience behind every job.</p>"
                  f"<p>That background matters, because a coating is only as good as the slab under it. We know how concrete is "
                  f"poured, how it cracks and why it fails, and we prep every floor with that in mind. It's why we grind every "
                  f"floor instead of etching it, and why we'll tell you at the estimate if a slab isn't a good candidate.</p>"
                  f"<p>Most of our work is garages, basements and porches for homeowners, plus shop and business floors. "
                  f"Hundreds of floors later, most of our calls still come from neighbors who saw a friend's garage.</p>", "g26")
    body += why_us(h2="How we work")
    body += services_section(h2="What we install", eyebrow="Services",
                             lead="Flake, quartz, metallic and solid-color systems for garages, basements, porches, patios, stoops and business floors.")
    body += f'''<section class="section section--stone"><div class="wrap split">
<div data-reveal>{head("Good to know", "Good to know")}
{facts([("Established", S.FOUNDED), ("Hours", S.HOURS_TEXT), ("Phone", f'<a href="{TEL}">{S.PHONE}</a>'),
        ("Email", f'<a href="mailto:{S.EMAIL}">{S.EMAIL}</a>'), ("Payment", "Cash or check"),
        ("Languages", "English and Spanish"), ("Discounts", "15% off for seniors, veterans and first responders"),
        ("Service area", 'About an hour around Rockford. <a href="/geo-pages">See every town</a>.')])}
{cta_row()}</div>
<div class="split__media" data-reveal="fade">{photo("g8", "(min-width: 900px) 50vw, 100vw")}</div>
</div></section>'''
    body += cta_band()
    page(path, kept(path, "title"),
         "Diedrich Epoxy Flooring is a family-owned concrete coating company in Pecatonica, IL, working concrete since 1997. Free estimates.",
         kept(path, "h1"), body, page_id="about", hero="about", crumbs=crumbs, priority="0.5")

def contact():
    path = "/contact"
    crumbs = [("Home", "/"), ("Contact", None)]
    body = hero(kept(path, "h1"), "Call, email or send the form. We'll set up a free estimate at your place.",
                "city3", hero_alt("city3"), crumbs=crumbs)
    body += f'''<section class="section"><div class="wrap split">
<div data-reveal>{head("Get in touch", "Diedrich Epoxy Flooring")}
{facts([("Phone", f'<a href="{TEL}"><strong>{S.PHONE}</strong></a>'),
        ("Email", f'<a href="mailto:{S.EMAIL}">{S.EMAIL}</a>'), ("Based in", f"{S.CITY}, {S.REGION} {S.ZIP}"), ("Hours", S.HOURS_TEXT),
        ("Facebook", f'<a href="{S.FACEBOOK}" rel="noopener">Diedrich Epoxy Flooring</a>')])}
<p>The fastest way to reach us is a phone call. Estimates are free and done at your home or business.</p>
{cta_row()}</div>
<div class="split__media" data-reveal="fade">{photo("g16", "(min-width: 900px) 50vw, 100vw")}</div>
</div></section>'''
    body += areas_section() + cta_band()
    page(path, kept(path, "title"),
         f"Contact Diedrich Epoxy Flooring in Pecatonica, IL. Call {S.PHONE} or send the form for a free in-home estimate. Open 7 days.",
         kept(path, "h1"), body, page_id="contact", hero="city3", crumbs=crumbs, priority="0.5")

def request_quote():
    path = "/request-quote"
    crumbs = [("Home", "/"), ("Request a Quote", None)]
    body = hero(kept(path, "h1"), "Tell us about your floor. We'll call to set up a free in-home estimate and give you a written price.",
                "city4", hero_alt("city4"), crumbs=crumbs)
    next_steps = [("We call you back", "Usually the same day, to ask a couple of questions and set a time."),
                  ("We look at the floor", "We measure, check the slab and bring flake samples. Takes about 30 minutes."),
                  ("You get a written price", "No pressure. If you book, most floors are done in a day.")]
    lis = "".join(f'<li data-reveal style="--i:{i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(next_steps))
    body += f'''<section class="section section--stone"><div class="wrap">
{head("Diedrich Epoxy Flooring", "What happens after you send it")}
<ol class="steps">{lis}</ol>
{cta_row()}</div></section>'''
    body += offers_section(bg="")
    fq, fs = faq_section(["cost", "time", "cure", "warranty"], bg="section--stone")
    body += fq + cta_band()
    page(path, kept(path, "title"),
         "Request a free quote from Diedrich Epoxy Flooring. Garage, basement, porch and shop floors. 15% off for seniors, veterans and first responders.",
         kept(path, "h1"), body, page_id="request-quote", hero="city4", crumbs=crumbs, schema=[fs], priority="0.6")

def reviews():
    path = "/reviews"
    crumbs = [("Home", "/"), ("Reviews", None)]
    body = hero(kept(path, "h1"), f"Rated {S.RATING} by homeowners around Rockford. Here's what they say, and where to read more.",
                "city5", hero_alt("city5"), crumbs=crumbs)
    body += proof()
    if S.REVIEWS:
        intro = "Word for word from our customers."
    else:
        intro = "Our reviews live on Google and HomeAdvisor. Read them there, and if we've done your floor, we'd be grateful for a review."
    body += f'''<section class="section"><div class="wrap">
{head("Customer reviews", "Diedrich Epoxy Flooring", intro)}
<p class="proof__item" style="font-size:1.1rem">{STARS}<span><strong>{S.RATING}</strong> from {S.REVIEW_COUNT} reviews on {S.REVIEW_SOURCE}</span></p>
<div class="section__cta"><a class="btn btn--line" href="{S.GOOGLE_PROFILE}" rel="noopener">Read our Google reviews</a>
<a class="btn btn--line" href="https://www.homeadvisor.com/rated.DiedrichEpoxyFloors.128021135.html" rel="noopener">See us on HomeAdvisor</a>
<a class="btn btn--primary" href="{S.GOOGLE_REVIEW}" rel="noopener">Leave us a review</a></div>
</div></section>'''
    body += mosaic(["g16", "g20", "g6", "g39", "g2"], ["Garage with a coated two-step entry", "Front porch along a brick wall",
                   "Basement in charcoal flake", "Garage in light gray flake", "Covered porch with white railings"],
                   h2="The floors behind the reviews", bg="section--stone")
    body += cta_band()
    page(path, kept(path, "title"),
         f"Reviews of Diedrich Epoxy Flooring: rated {S.RATING} by homeowners around Rockford, IL. Read our reviews or leave one on Google.",
         kept(path, "h1"), body, page_id="reviews", hero="city5", crumbs=crumbs, priority="0.5")

def gallery():
    path = "/gallery"
    crumbs = [("Home", "/"), ("Gallery", None)]
    body = hero(kept(path, "h1"), "Garages, basements, stairs, porches and patios. Every photo is a floor our crew put down.",
                "home", hero_alt("home"), crumbs=crumbs, form=False, short=True)
    groups = [("Garages", "garage"), ("Basements and stairs", ("basement", "stairs", "room")), ("Porches and patios", ("porch", "patio")), ("Up close", "closeup")]
    secs = ""
    for title, kinds in groups:
        kinds = (kinds,) if isinstance(kinds, str) else kinds
        keys = [k for k, v in PHOTOS.items() if v[3] in kinds]
        items = "".join(f'<li data-reveal="fade" style="--i:{i % 4}"><button type="button" data-full="{full_src(k)}" aria-label="Enlarge: {esc(PHOTOS[k][2])}">{photo(k, "(min-width: 1080px) 25vw, (min-width: 760px) 33vw, 50vw")}</button></li>' for i, k in enumerate(keys))
        secs += f'<h3 style="margin:40px 0 16px">{title}</h3><ul class="gallery">{items}</ul>'
    body += f'''<section class="section"><div class="wrap">
{head("Our work", "Take a Look at Some of Our Epoxy Floor Coating Projects", "Tap any photo to see it larger.")}
{secs}
{cta_row(href="/request-quote")}
</div></section>
<dialog class="lightbox" id="lightbox" aria-label="Photo"><button class="lightbox__close" type="button" aria-label="Close">&times;</button><img src="data:," alt=""><p></p></dialog>'''
    body += cta_band(href="/request-quote")
    page(path, kept(path, "title"),
         "Photos of real Diedrich Epoxy Flooring jobs: flake garage floors, basements, stairs, porches and patios around Rockford and Pecatonica, IL.",
         kept(path, "h1"), body, page_id="gallery", hero="home", crumbs=crumbs, has_form=False, priority="0.6")

def geo_hub():
    path = "/geo-pages"
    crumbs = [("Home", "/"), ("Service Areas", None)]
    h1 = "Service Areas"
    body = hero(h1, "Based in Pecatonica. We coat floors within about an hour of Rockford, from Freeport to Belvidere and up into Southern Wisconsin.",
                "city6", hero_alt("city6"), crumbs=crumbs)
    main = "".join(f'<li><a href="{main_path(s)}"><strong>{esc(CITIES[s]["name"])}</strong></a><br><small>{drive_text(CITIES[s])}</small></li>'
                   for s in sorted(PRIMARY, key=lambda s: CITIES[s]["drive"]))
    body += f'''<section class="section"><div class="wrap">
{head("Main service towns", "Concrete coating near Rockford", "Our main towns, closest first.")}
<ul class="areas" data-reveal>{main}</ul>{cta_row()}</div></section>'''
    rows = ""
    for s, c in sorted(CITIES.items(), key=lambda kv: (kv[1]["st"] != "IL", kv[1]["name"])):
        links = []
        if c.get("main"):
            links.append(f'<a href="{main_path(s)}">Concrete coating</a>')
        if garage_path(c):
            links.append(f'<a href="{garage_path(c)}">Garage floors</a>')
        if concrete_path(c):
            links.append(f'<a href="{concrete_path(c)}">Concrete floors</a>')
        dt = "home base" if c["drive"] <= 5 else f'{c["drive"]} min'
        rows += f'<div><dt>{esc(city_label(c))}</dt><dd>{" &middot; ".join(links)} <small class="muted">({dt})</small></dd></div>'
    body += f'''<section class="section section--stone"><div class="wrap">
{head("Every town", "Every town we serve", "Illinois first, then Wisconsin. Drive times are from Pecatonica and approximate.")}
<dl class="facts" data-reveal>{rows}</dl>{cta_row()}</div></section>'''
    body += cta_band()
    page(path, "Service Areas | Diedrich Epoxy Flooring",
         "Towns Diedrich Epoxy Flooring serves: Rockford, Loves Park, Roscoe, Belvidere, Freeport and more within about an hour of Pecatonica, IL.",
         h1, body, page_id="areas", hero="city6", crumbs=crumbs, priority="0.6",
         note="Was an empty Duda page with no H1 and a copy of the homepage title. Same URL, now the service-area hub that links every town page.")

# ================================================================== city pages
def city_main(slug, idx):
    c = CITIES[slug]
    name, label = c["name"], city_label(c)
    path = main_path(slug)
    crumbs = [("Home", "/"), ("Service Areas", "/geo-pages"), (name, None)]
    h1 = f"Concrete Coating in {name}, IL"
    body = hero(h1, c["lede"], c["hero"], hero_alt(c["hero"]), eyebrow=f'{c["county"]} &middot; {drive_text(c)}',
                crumbs=crumbs, city=label)
    body += proof()
    more = []
    if garage_path(c):
        more.append(f'<a href="{garage_path(c)}">Garage floor coating in {esc(name)}</a>')
    if concrete_path(c):
        more.append(f'<a href="{concrete_path(c)}">Epoxy concrete floors in {esc(name)}</a>')
    more_html = f"<p>More on {esc(name)}: {' &middot; '.join(more)}.</p>" if more else ""
    fx = facts([("Drive time", drive_text(c)), ("County", c["county"]),
                ("We coat", "Garages, basements, porches, patios and shop floors"),
                ("Estimates", "Free, at your place, with a written price"), ("Typical install", "About one day")])
    body += split(f"Concrete coating in {esc(name)}", f"Concrete coating for {esc(name)} homes",
                  f"<p>{esc(c['local'])}</p><p>{esc(c['jobs'])}</p>{fx}{more_html}", GARAGE_PHOTOS[(idx * 3) % len(GARAGE_PHOTOS)])
    holds = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in __import__("content").WHY_HOLDS)
    body += f'''<section class="section section--night"><div class="wrap split split--flip">
<div class="split__media" data-reveal="fade">{photo(["g11", "g15", "g28", "g34", "g5", "g33"][idx % 6], "(min-width: 900px) 50vw, 100vw")}</div>
<div data-reveal>{head("Freeze, thaw, salt, repeat", f"What {esc(name)} winters do to bare concrete", esc(c["winter"]))}
<ul class="spec">{holds}</ul>{cta_row()}</div></div></section>'''
    lis = "".join(f'<li><strong><a href="{p}">{n}</a></strong>{d}</li>' for p, n, _k, d in SERVICES)
    body += f'''<section class="section"><div class="wrap">
{head("Services", f"What we coat in {esc(name)}", f"Every service we offer is available in {esc(name)}.")}
<ul class="spec" data-reveal style="max-width:820px">{lis}</ul>{cta_row()}</div></section>'''
    body += steps_section()
    fq, fs = faq_section(["time", "cure", "cost", "paint", "grind", "warranty"], extra=[c["faq"]], h2=f"Questions from {esc(name)} homeowners")
    body += fq
    near = [(f"Concrete coating in {CITIES[s]['name']}", main_path(s)) for s in c["near"]]
    near.append(("All service areas", "/geo-pages"))
    body += f'''<section class="section section--stone"><div class="wrap">
{head("Nearby", "Nearby towns we serve", f"We're in these towns around {esc(name)} every week.")}
{pills(near)}{cta_row()}</div></section>'''
    body += cta_band(h2=f"Get a price on your {esc(name)} floor")
    dshort = "Based in Pecatonica" if c["drive"] <= 5 else f"About {c['drive']} min from Pecatonica"
    page(path, f"Concrete Coating in {name}, IL | Diedrich Epoxy",
         f"Concrete coating in {name}, IL for garages, basements and porches. {dshort}. Family owned since 1997. Free in-home estimates.",
         h1, body, page_id="city", hero=c["hero"], crumbs=crumbs, kind="new", priority="0.8",
         schema=[service_schema("Concrete Coating", D + path, f"Flake epoxy concrete coatings for garages, basements, porches and shop floors in {label}.", [label]), fs],
         note="New location page.")

def city_old_garage(slug, idx):
    c = CITIES[slug]
    name, label = c["name"], city_label(c)
    path = garage_path(c)
    crumbs = [("Home", "/"), ("Garage Floor Coating", "/garage-floor-coating"), (name, None)]
    hero_key = CITY_HEROES[idx % len(CITY_HEROES)]
    h1 = kept(path, "h1")
    body = hero(h1, f"Garage floor coatings in {esc(label)}, ground, repaired and flaked in about a day by a family crew from Pecatonica.",
                hero_key, hero_alt(hero_key), crumbs=crumbs, city=label)
    body += proof()
    link = f'<p><a class="link-arrow" href="{main_path(slug)}">Concrete coating in {esc(name)}</a></p>' if c.get("main") else ""
    fx = facts([("Drive time", drive_text(c)), ("County", c["county"]), ("Typical install", "About one day"),
                ("Park on it", f"After {S.DRIVE_ON}"), ("Estimates", "Free, with a written price")])
    body += split("Garage floors", f"Epoxy Garage Floor Coatings in {esc(label)}",
                  f"<p>{esc(c['g'])}</p><p>Every floor gets the same treatment: a full diamond grind, crack and pit repair, a base "
                  f"coat with flake broadcast wall to wall, and a clear topcoat. Most one-, two- and three-car garages are done in "
                  f"one day.</p>{fx}{link}", GARAGE_PHOTOS[(idx * 5 + 2) % len(GARAGE_PHOTOS)])
    body += included_section(img=GARAGE_PHOTOS[(idx * 5 + 7) % len(GARAGE_PHOTOS)], bg="section--stone")
    body += why_holds_section()
    body += steps_section(bg="")
    fq, fs = faq_section(["time", "cure", "cost", "paint", "grind", "empty"], bg="section--stone", h2="Garage floor questions")
    body += fq
    pool = [s for s, x in CITIES.items() if x.get("garage")]
    near = [(f"Garage floors in {CITIES[s]['name']}", garage_path(CITIES[s])) for s in nearest(slug, pool)]
    if concrete_path(c):
        near.append((f"Concrete floors in {name}", concrete_path(c)))
    near.append(("Garage floor coating", "/garage-floor-coating"))
    body += f'''<section class="section"><div class="wrap">
{head("Nearby", "Nearby towns we serve")}{pills(near)}{cta_row()}</div></section>'''
    body += cta_band(h2=f"Get a price on your {esc(name)} garage")
    page(path, kept(path, "title"),
         f"Epoxy garage floor coating in {label} ({c['county']}). Ground, full-flake floors built for salt and hot tires. Most done in a day.",
         h1, body, page_id="city-garage", hero=hero_key, crumbs=crumbs, priority="0.5",
         schema=[service_schema("Garage Floor Coating", D + path, f"Epoxy flake garage floor coatings in {label}.", [label]), fs],
         note=_fix_note(path))

def city_old_concrete(slug, idx):
    c = CITIES[slug]
    name, label = c["name"], city_label(c)
    path = concrete_path(c)
    crumbs = [("Home", "/"), ("Service Areas", "/geo-pages"), (name, None)]
    hero_key = CITY_HEROES[(idx + 3) % len(CITY_HEROES)]
    h1 = kept(path, "h1")
    body = hero(h1, f"Epoxy concrete floors in {esc(label)}: garages, basements, porches, patios and shop floors, coated by a family crew from Pecatonica.",
                hero_key, hero_alt(hero_key), crumbs=crumbs, city=label)
    body += proof()
    link = f'<p><a class="link-arrow" href="{main_path(slug)}">Concrete coating in {esc(name)}</a></p>' if c.get("main") else ""
    fx = facts([("Drive time", drive_text(c)), ("County", c["county"]), ("We coat", "Garages, basements, porches, patios and shops"),
                ("Estimates", "Free, at your place, with a written price")])
    body += split("Concrete floors", f"Epoxy Concrete Flooring in {esc(label)}",
                  f"<p>{esc(c['c'])}</p><p>Whatever the floor, the prep is the same: we diamond-grind the concrete, repair the "
                  f"cracks and pits, and bond the coating to clean, open concrete so it doesn't peel. Most homeowners pick a flake "
                  f"floor with a clear topcoat.</p>{fx}{link}", GARAGE_PHOTOS[(idx * 7 + 4) % len(GARAGE_PHOTOS)])
    lis = "".join(f'<li><strong><a href="{p}">{n}</a></strong>{d}</li>' for p, n, _k, d in SERVICES)
    body += f'''<section class="section section--stone"><div class="wrap">
{head("Services", f"What we coat in {esc(name)}")}
<ul class="spec" data-reveal style="max-width:820px">{lis}</ul>{cta_row()}</div></section>'''
    body += why_us(img=["g26", "g8", "g45"][idx % 3])
    body += steps_section(bg="")
    fq, fs = faq_section(["time", "cure", "warranty", "grind", "slip", "season"], bg="section--stone")
    body += fq
    pool = [s for s, x in CITIES.items() if x.get("concrete")]
    near = [(f"Concrete floors in {CITIES[s]['name']}", concrete_path(CITIES[s])) for s in nearest(slug, pool)]
    if garage_path(c):
        near.append((f"Garage floors in {name}", garage_path(c)))
    near.append(("All service areas", "/geo-pages"))
    body += f'''<section class="section"><div class="wrap">
{head("Nearby", "Nearby towns we serve")}{pills(near)}{cta_row()}</div></section>'''
    body += cta_band(h2=f"Get a price on your {esc(name)} floor")
    page(path, kept(path, "title"),
         f"Epoxy concrete floors in {label} for garages, basements, porches and shops. Family owned since 1997. Free in-home estimates.",
         h1, body, page_id="city-concrete", hero=hero_key, crumbs=crumbs, priority="0.5",
         schema=[service_schema("Epoxy Concrete Flooring", D + path, f"Epoxy and flake concrete floor coatings in {label}.", [label]), fs],
         note=_fix_note(path))

def _fix_note(path):
    from lib import CORRECTIONS
    fx = CORRECTIONS.get(path)
    if not fx:
        return "H1 kept word for word (it uses “Transform”)."
    parts = [f"{field.upper() if field == 'h1' else field}: “{a}” → “{b}”" for field, (a, b) in fx.items()]
    return "Wrong town name copied from another page fixed (" + "; ".join(parts) + ")."

# ================================================================== utility pages
def stub(path, why):
    body = f'''<section class="hero hero--short hero--text">{__import__("lib").hero_picture("city2", hero_alt("city2"))}<div class="wrap hero__inner"><div class="hero__copy">
<h1>This page has moved</h1><p class="hero__lead">You're looking for Diedrich Epoxy Flooring. Everything is on our main pages now.</p>
<div class="hero__actions"><a class="btn btn--primary" href="/">Go to the home page</a><a class="btn btn--ghost" href="{TEL}">{ICON["phone"]}Call {S.PHONE}</a></div></div></div></section>
<section class="section"><div class="wrap">{head("Popular pages", "Where to next")}{pills([(n, p) for p, n, _k, _d in SERVICES] + [("Gallery", "/gallery"), ("Request a Quote", "/request-quote")])}</div></section>'''
    page(path, kept(path, "title"), "Diedrich Epoxy Flooring, Pecatonica, IL. This page has moved. See our garage, basement and porch floor coating pages.",
         "This page has moved", body, page_id="moved", hero="city2", has_form=False, robots="noindex, follow", sitemap=False, kind="stub", note=why)

def thank_you():
    body = f'''<section class="hero hero--short hero--text">{__import__("lib").hero_picture("home", hero_alt("home"))}<div class="wrap hero__inner"><div class="hero__copy">
<span class="eyebrow">Request received</span><h1>Thanks. We got your request.</h1>
<p class="hero__lead">We'll call you from {S.PHONE} to set up a time for your free estimate. Rather not wait? Call us now.</p>
<div class="hero__actions"><a class="btn btn--primary" href="{TEL}">{ICON["phone"]}Call {S.PHONE}</a><a class="btn btn--ghost" href="/gallery">Browse the gallery</a></div></div></div></section>
<section class="section"><div class="wrap">{head("What happens next", "Here's what to expect")}
<ol class="steps"><li><h3>We call you back</h3><p>Usually the same day, to ask a couple of questions and set a time.</p></li>
<li><h3>We look at the floor</h3><p>We measure, check the slab and bring flake samples so you can pick a color.</p></li>
<li><h3>You get a written price</h3><p>No pressure. If you book, most floors are done in a day.</p></li></ol></div></section>'''
    page("/thank-you", "Thank You | Diedrich Epoxy Flooring", "Thanks for contacting Diedrich Epoxy Flooring. We'll call you to set up your free estimate.",
         "Thanks. We got your request.", body, page_id="thank-you", hero="home", has_form=False, robots="noindex, follow",
         sitemap=False, kind="new", note="Shown after the form is sent. Fires the Lead conversion once per submission.")

def _legal_hero(img, h1, lead):
    return (f'<section class="hero hero--short hero--text">{__import__("lib").hero_picture(img, hero_alt(img))}<div class="wrap hero__inner"><div class="hero__copy">'
            f'<h1>{h1}</h1><p class="hero__lead">{lead}</p></div></div></section>')

def privacy():
    body = _legal_hero("city3", "Privacy Policy", "What we collect when you contact us, and what we do with it.") + f"""
<section class="section"><div class="wrap prose">
<p>Last updated {__import__("lib").TODAY}. This policy covers the {S.NAME} website at {S.DOMAIN} and our text messaging program. {S.NAME} is the brand name used by {S.LEGAL_NAME}.</p>
<h2>What we collect</h2>
<p>When you send our estimate form we collect your first and last name, email, phone number (optional), and whether you checked either consent box. We also note the page you sent it from and, if you came from an ad or link, the tracking tags in that link (for example utm_source or gclid). If you use the chat box, we collect what you type there. Forms and chats are delivered to us through LeadConnector (GoHighLevel), the software we use to answer chats, calls and texts.</p>
<p>If you call or email us, we keep your phone number or email and what you tell us about the job.</p>
<p>Like most websites, we may use Google Analytics and the Meta Pixel to understand how people use the site and to measure our advertising. These tools use cookies. You can block them in your browser settings.</p>
<h2>How we use it</h2>
<p>We use your information to answer your questions, set up and give your free estimate, schedule and do the work, and follow up afterward.</p>
<h2>Text messaging (SMS)</h2>
<p>If you check the SMS consent box on our estimate form, {S.NAME} may text you about your estimate, appointment and project, including appointment reminders and follow-ups. Message frequency varies. Message and data rates may apply. Reply STOP to opt out at any time, or HELP for help. Consent to receive texts is not a condition of purchase. Marketing messages are sent only if you check the separate marketing box. Full program terms are in our <a href="/terms-and-conditions">Terms &amp; Conditions</a>.</p>
<h2>We don't share your mobile information</h2>
<p><strong>No mobile information will be shared with third parties or affiliates for marketing or promotional purposes.</strong> We do not sell, rent or share your phone number or text-messaging opt-in data and consent with anyone for their marketing or promotional purposes. All of the sharing described in this policy excludes text-messaging originator opt-in data and consent; this information will not be shared with any third parties.</p>
<p>We share information only with service providers that help us run the business (such as our messaging and phone provider), and only so they can provide that service to us. We may also disclose information if the law requires it.</p>
<h2>Your choices</h2>
<p>Reply STOP to any text to stop texts. To ask what we have on file, or to have it corrected or deleted, call {S.PHONE} or email <a href="mailto:{S.EMAIL}">{S.EMAIL}</a>.</p>
<h2>Questions</h2>
<p>{S.NAME}, {S.CITY}, {S.REGION} {S.ZIP}. Phone {S.PHONE}. Email <a href="mailto:{S.EMAIL}">{S.EMAIL}</a>.</p>
</div></section>"""
    page("/privacy-policy", "Privacy Policy | Diedrich Epoxy Flooring",
         "How Diedrich Epoxy Flooring handles information sent through our website chat, calls and texts. We never share mobile numbers for marketing.",
         "Privacy Policy", body, page_id="privacy", hero="city3", has_form=False, kind="new", priority="0.2",
         note="New. Required for A2P 10DLC: states mobile numbers and opt-in data are never shared for marketing.")

def terms():
    body = _legal_hero("city2", "Terms &amp; Conditions", "The terms for using this website and our text messaging program.") + f"""
<section class="section"><div class="wrap prose">
<p>Last updated {__import__("lib").TODAY}. These terms cover the {S.NAME} website at {S.DOMAIN} and the {S.NAME} text messaging program. {S.NAME} is the brand name used by {S.LEGAL_NAME}.</p>
<h2 id="sms">SMS program terms</h2>
<p><strong>Program name:</strong> {S.NAME} Customer Texts.</p>
<p><strong>What you'll get:</strong> texts about your estimate request, appointment scheduling, appointment reminders, "on our way" notices, quotes and follow-ups on your project.</p>
<p><strong>How you opt in:</strong> by checking the box \u201cI Consent to Receive SMS Notifications, Alerts from {S.NAME}\u201d on our estimate form. Marketing messages are a separate, optional box. Both boxes start unchecked, and consent is not a condition of purchase.</p>
<p><strong>Message frequency varies.</strong> It depends on your project, and is usually a few messages around an estimate or appointment.</p>
<p><strong>Message and data rates may apply.</strong> Check your mobile plan for details.</p>
<p><strong>Opt out:</strong> reply STOP to any message to stop receiving texts. You'll get one message confirming you've been unsubscribed, and then no more texts unless you opt in again.</p>
<p><strong>Help:</strong> reply HELP to any message, call {S.PHONE}, or email <a href="mailto:{S.EMAIL}">{S.EMAIL}</a>.</p>
<p><strong>Carriers:</strong> mobile carriers are not liable for delayed or undelivered messages.</p>
<p><strong>Privacy:</strong> we never share or sell your mobile number or opt-in data for marketing. See our <a href="/privacy-policy">Privacy Policy</a>.</p>
<h2>Estimates and prices</h2>
<p>Prices, ranges and offers on this site are general guides. Your price is the written estimate we give you after looking at your floor. Offers can't be combined and may change.</p>
<h2>Using this site</h2>
<p>The photos on this site are floors we installed and may not be copied without permission. We try to keep the information here accurate, but it is provided as is and may change without notice.</p>
<h2>Contact</h2>
<p>{S.NAME}, {S.CITY}, {S.REGION} {S.ZIP}. Phone {S.PHONE}. Email <a href="mailto:{S.EMAIL}">{S.EMAIL}</a>.</p>
</div></section>"""
    page("/terms-and-conditions", "Terms & Conditions | Diedrich Epoxy Flooring",
         "Terms for the Diedrich Epoxy Flooring website and text messaging program: message frequency, rates, STOP to opt out, HELP for help.",
         "Terms & Conditions", body, page_id="terms", hero="city2", has_form=False, kind="new", priority="0.2",
         note="New. Required for A2P 10DLC: SMS program terms linked from the chat opt-in and footer.")

def not_found():
    body = f'''<section class="hero hero--short hero--text">{__import__("lib").hero_picture("city2", hero_alt("city2"))}<div class="wrap hero__inner"><div class="hero__copy">
<h1>Page not found</h1><p class="hero__lead">That page isn't here. Try one of these, or give us a call.</p>
<div class="hero__actions"><a class="btn btn--primary" href="/">Home page</a><a class="btn btn--ghost" href="{TEL}">{ICON["phone"]}Call {S.PHONE}</a></div></div></div></section>
<section class="section"><div class="wrap">{head("Popular pages", "Where to next")}{pills([(n, p) for p, n, _k, _d in SERVICES] + [("Service Areas", "/geo-pages"), ("Request a Quote", "/request-quote")])}</div></section>'''
    page("/404", "Page Not Found | Diedrich Epoxy Flooring", "This page isn't here. See Diedrich Epoxy Flooring's garage, basement and porch coating pages.",
         "Page not found", body, page_id="404", hero="city2", has_form=False, robots="noindex, follow", sitemap=False, kind="new",
         note="Static hosts serve 404.html for unknown URLs.")

# ================================================================== run
def build_pages():
    PAGES.clear()
    home(); garage(); basement(); flake(); porch(); epoxy(); commercial(); industrial()
    about(); contact(); request_quote(); reviews(); gallery(); geo_hub()
    for i, s in enumerate(sorted(PRIMARY, key=lambda s: CITIES[s]["drive"])):
        city_main(s, i)
    old = sorted(CITIES)
    for i, s in enumerate(old):
        if CITIES[s].get("garage"):
            city_old_garage(s, i)
        if CITIES[s].get("concrete"):
            city_old_concrete(s, i)
    stub("/blog-settings", "Duda site-builder help page left over from the old template (no H1, Duda's own help text). Kept live so the URL doesn't 404, but noindex. Recommend a 301 to the home page.")
    stub("/add-and-edit-blog-posts", "Duda site-builder help page left over from the old template. Kept live, noindex. Recommend a 301 to the home page.")
    stub("/manage-post-settings", "Duda site-builder help page left over from the old template. Kept live, noindex. Recommend a 301 to the home page.")
    stub("/hibu-video-splash", "Hibu's video pop-up page. It was already noindex and not in the old sitemap. The video is produced and hosted by Hibu, so it isn't carried over.")
    thank_you(); privacy(); terms(); not_found()
