"""Service-area towns.

main=True  -> has a new /concrete-coating-{slug} page (the 13 primary towns).
garage     -> old /epoxy-garage-floor-coating/{slug} page exists (kept as-is).
concrete   -> old /epoxy-concrete-floors/{slug} page exists (kept as-is; the old site
              spelled one slug "delevan-wi", so the slug is stored explicitly).
drive      -> rough drive time in minutes from Pecatonica (estimates, not promises).

Copy is written per town. Nothing here is a find-and-replace template.
"""

CITIES = {
    # ------------------------------------------------------------------ primary 13
    "rockford-il": dict(
        name="Rockford", st="IL", county="Winnebago County", drive=25, lat=42.2711, lng=-89.0940,
        main=True, garage=None, concrete=None, hero="city1",
        lede="Flake floors for Rockford garages, basements and porches, ground, repaired and coated by a family crew from Pecatonica, usually in one day.",
        local=("Rockford has every kind of slab we work on. The older neighborhoods on the west and south sides are full of "
               "detached one-car garages and basements poured 60 to 90 years ago, many with cracks, old paint and patched spots. "
               "The newer subdivisions on the east side, out toward Perryville Road and I-90, have attached two- and three-car "
               "garages with smoother slabs that are just starting to pit. Both kinds get the same prep: a full diamond grind and "
               "crack repair before anything goes down."),
        winter=("From November into March, State Street, Alpine Road and I-90 are wet with salt brine, and it rides home on your "
                "tires. When that brine soaks into bare concrete and freezes, the surface pops off a little at a time. That's the "
                "pitting and flaking you see by the garage door. A coated floor keeps the brine on top, where a squeegee pushes it "
                "back out the door."),
        jobs=("Most of our Rockford work is garage floors, followed by basements in the older homes and front porches and "
              "stoops. We're about 25 minutes away in Pecatonica, so getting out for an estimate is easy."),
        faq=("Can you coat an older Rockford garage floor with cracks and old paint?",
             "Usually, yes. We grind off old paint and sealers, fill the cracks and spalled spots, then coat. The exception is "
             "a slab that's heaved or crumbling. If the concrete itself is failing, we'll tell you at the estimate instead of "
             "coating over it."),
        near=["loves-park-il", "machesney-park-il", "cherry-valley-il", "winnebago-il"],
    ),
    "loves-park-il": dict(
        name="Loves Park", st="IL", county="Winnebago County", drive=30, lat=42.3200, lng=-89.0584,
        main=True, garage="loves-park-il", concrete="loves-park-il", hero="city2",
        lede="Garage, basement and porch coatings for Loves Park homes, from the ranches off North Second Street to the newer streets near Rock Cut.",
        local=("A lot of Loves Park was built out between the 1950s and the '70s: ranch homes, split-levels and attached one- and "
               "two-car garages. There are plenty of newer homes on the east side toward Rock Cut State Park too. Slabs that age "
               "tend to have the same problems: hairline cracks, a dusty surface that never looks clean, and pitting near the "
               "door where winter slush sits."),
        winter=("The salt trucks run North Second Street, Riverside and Alpine all winter, and whatever doesn't get rinsed off your "
                "car melts on the garage floor. A full-flake coating seals the concrete so that slush stays on the surface. Push it "
                "out with a squeegee and the floor looks the way it did the day we left."),
        jobs=("We do a lot of garages in Loves Park, plus basements and front stoops. It's about 30 minutes from us in Pecatonica."),
        faq=("Do you coat smaller one-car garages in Loves Park?",
             "Yes. One-car garages are some of our quickest jobs. The process is the same as a big garage: grind, repair, base "
             "coat, full flake and a clear topcoat. It's done in a day."),
        near=["rockford-il", "machesney-park-il", "roscoe-il", "rockton-il"],
    ),
    "machesney-park-il": dict(
        name="Machesney Park", st="IL", county="Winnebago County", drive=30, lat=42.3475, lng=-89.0390,
        main=True, garage="machesney-park-il", concrete="machesney-park-il", hero="city3",
        lede="Concrete coatings for Machesney Park garages, basements and patios, ground, repaired and flaked in about a day.",
        local=("Machesney Park only became a village in 1981, but most of its homes are older than that. The neighborhoods along "
               "the river and off Route 173 are full of 1950s to '70s ranches and bi-levels, many with attached garages and "
               "basements that have never been sealed. Newer homes up toward Roscoe add bigger garages with smoother slabs."),
        winter=("Living close to the Rock River means damp air and slabs that sweat in spring and fall. Add road salt from Route 173 "
                "and I-90 and you get garage floors with white haze, pitting and flaking. We grind the slab down to clean concrete "
                "before coating, so the coating grips sound material instead of the weak top layer."),
        jobs=("Garages make up most of our Machesney Park work, along with basement floors and back patios. We're about 30 "
              "minutes away."),
        faq=("My Machesney Park garage floor has white powder on it. Can it still be coated?",
             "That white powder is usually efflorescence: minerals carried up by moisture moving through the slab. We grind it "
             "off before we coat. If a slab is pushing a lot of moisture through, we'll point it out at the estimate and talk "
             "through your options."),
        near=["loves-park-il", "roscoe-il", "rockton-il", "rockford-il"],
    ),
    "rockton-il": dict(
        name="Rockton", st="IL", county="Winnebago County", drive=35, lat=42.4525, lng=-89.0723,
        main=True, garage="rockton-il", concrete="rockton-il", hero="city4",
        lede="Flake floors for Rockton garages, basements, porches and shop buildings, from the old village streets to the newer subdivisions.",
        local=("Rockton has two kinds of housing. Near the river and downtown there are older homes with detached garages and "
               "basements that have seen a lot of water over the years. Out toward Hononegah Road and the newer subdivisions it's "
               "attached two- and three-car garages and finished lower levels. Both get the same prep: a full diamond grind and "
               "crack repair before anything goes down."),
        winter=("Winters this close to the state line are long, and the freeze-thaw swings in late fall and early spring do most of "
                "the damage. Water gets into the pores of bare concrete, freezes, expands and breaks off the surface a little at a "
                "time. A sealed, coated floor doesn't let it in."),
        jobs=("We coat a lot of garages in Rockton, plus porches, stoops and shop floors on the bigger lots outside the village. "
              "It's about 35 minutes from Pecatonica."),
        faq=("Can you coat a detached garage or shop building in Rockton?",
             "Yes. Detached garages and shops get the same system as an attached garage. If the building isn't heated, we plan "
             "the install around the temperature so the coating cures right, which usually means booking it between spring "
             "and late fall."),
        near=["roscoe-il", "machesney-park-il", "loves-park-il", "poplar-grove-il"],
    ),
    "roscoe-il": dict(
        name="Roscoe", st="IL", county="Winnebago County", drive=35, lat=42.4134, lng=-89.0090,
        main=True, garage="roscoe-il", concrete="roscoe-il", hero="city5",
        lede="Concrete coating for Roscoe homes: big attached garages, basements and patios, done in about a day.",
        local=("Roscoe grew fast in the late 1990s and 2000s, so a lot of homes here have attached two- and three-car garages "
               "and poured basements that are 15 to 25 years old. That's about when a bare garage slab starts to show it: tire "
               "marks that won't wash out, oil stains, and pitting by the door from salty slush."),
        winter=("Plenty of Roscoe drivers commute on I-90 or Route 251, and both get salted heavily all winter. That brine is the "
                "main reason garage floors here pit early. A coated floor won't absorb it, and the flake texture keeps the surface "
                "from getting slick when it's wet."),
        jobs=("Three-car garages are common in Roscoe, and we can usually still finish one in a day. We also do basements and "
              "back patios. Roscoe is about 35 minutes from our home base in Pecatonica."),
        faq=("How long does a three-car garage take in Roscoe?",
             "Most three-car garages are one long day, start to finish. A slab with a lot of cracks or an old coating to remove "
             "can push it into a second day. Either way, we'll tell you the schedule at the estimate."),
        near=["rockton-il", "machesney-park-il", "loves-park-il", "poplar-grove-il"],
    ),
    "belvidere-il": dict(
        name="Belvidere", st="IL", county="Boone County", drive=40, lat=42.2639, lng=-88.8443,
        main=True, garage="belvidere-il", concrete="belvidere-il", hero="city6",
        lede="Garage, basement and patio coatings in Belvidere and around Boone County, installed by a local family crew.",
        local=("Belvidere's older neighborhoods around downtown and along the Kishwaukee River have homes with original "
               "basements and one-car garages, many with patched floors and old paint. The newer subdivisions on the north and "
               "east sides have bigger attached garages. We see every kind of slab in Belvidere, and we price each one after we've "
               "looked at it."),
        winter=("Boone County roads get a lot of salt, from Route 20 and Business 20 to I-90. When salty meltwater sits on bare "
                "concrete through a freeze-thaw cycle, the surface starts to scale. A full-flake coating seals the slab so the salt "
                "water stays on top."),
        jobs=("Garages and basements are most of our Belvidere work. We also coat patios and front steps. Belvidere is about 40 "
              "minutes from Pecatonica."),
        faq=("Do you come to Belvidere for estimates?",
             "Yes. Estimates in Belvidere are free and done at your home. We measure, look at the condition of the slab and give "
             "you a written price."),
        near=["cherry-valley-il", "poplar-grove-il", "rockford-il", "loves-park-il"],
    ),
    "cherry-valley-il": dict(
        name="Cherry Valley", st="IL", county="Winnebago County", drive=30, lat=42.2347, lng=-88.9495,
        main=True, garage="cherry-valley-il", concrete="cherry-valley-il", hero="city1",
        lede="Concrete coatings for Cherry Valley homes and businesses: garages, basements, porches and shop floors.",
        local=("Cherry Valley sits between Rockford and Belvidere along the Kishwaukee River, with older village homes, newer "
               "subdivisions and commercial buildings near the I-90 and I-39 interchange. That mix means we see a little of "
               "everything here: 60-year-old basements, newer garages and shop floors that take real traffic."),
        winter=("Between I-90, I-39 and Route 20, Cherry Valley drivers bring home a lot of road salt. It soaks into bare concrete "
                "and expands when it freezes. A coated floor keeps the salt out of the slab and wipes clean."),
        jobs=("Garage floors, basements and small commercial spaces are the bulk of our Cherry Valley work. It's about 30 minutes "
              "from us."),
        faq=("Do you coat floors for businesses in Cherry Valley?",
             "Yes. We coat shop floors, showrooms and back rooms. For a business we plan the work around your hours so you're "
             "not shut down any longer than you need to be."),
        near=["rockford-il", "belvidere-il", "loves-park-il", "winnebago-il"],
    ),
    "pecatonica-il": dict(
        name="Pecatonica", st="IL", county="Winnebago County", drive=5, lat=42.3139, lng=-89.3590,
        main=True, garage="pecatonica-il", concrete="pecatonica-il", hero="city2",
        lede="Our home town. Garage, basement, porch and shop floor coatings for Pecatonica and the farms around it.",
        local=("We're based here in Pecatonica, the town that hosts the Winnebago County Fair every summer. Homes in the village "
               "range from older houses near the river and downtown to newer builds on the edges of town. Out in the country we "
               "coat a lot of shop and machine shed floors along with attached garages."),
        winter=("Route 20 and the county roads get salted all winter. Slush off the truck or tractor melts onto the garage or shop "
                "floor and works its way into the concrete. A full-flake coating keeps that water on top and turns cleanup into a "
                "squeegee job."),
        jobs=("Pecatonica jobs cover everything we do: garages, basements, front stoops, porches and shop floors. You're a few "
              "minutes from us."),
        faq=("Can you coat a shop or machine shed floor outside Pecatonica?",
             "Yes. Shop floors get the same grind, repair and flake system as a garage. If heavy equipment sits on it, we'll "
             "talk through the right build for that kind of traffic at the estimate."),
        near=["winnebago-il", "freeport-il", "durand-il", "rockford-il"],
    ),
    "winnebago-il": dict(
        name="Winnebago", st="IL", county="Winnebago County", drive=10, lat=42.2661, lng=-89.2412,
        main=True, garage="winnebago-il", concrete="winnebago-il", hero="city3",
        lede="Garage and basement coatings in Winnebago, about ten minutes from our home base in Pecatonica.",
        local=("Winnebago is our next-door neighbor. The village has older homes near the center of town and newer subdivisions on "
               "the edges, plus acreages with outbuildings in the countryside around it. Many garage slabs here are 20 to 50 years "
               "old and starting to show pitting, cracks and stains."),
        winter=("Route 20 and the county roads get a lot of salt, and it comes home on your tires. Bare concrete soaks up that "
                "brine, and every freeze-thaw cycle breaks the surface down a little more. A sealed, coated floor stops that."),
        jobs=("Most of our Winnebago work is garages and basements. We also do porches and shop floors. We're about 10 minutes "
              "away, so it's easy to get out for an estimate."),
        faq=("How soon can you get to Winnebago for an estimate?",
             "Winnebago is about ten minutes from us, so it's one of the easiest places for us to fit in. Call or send the form "
             "and we'll set up a time that works for you."),
        near=["pecatonica-il", "rockford-il", "byron-il", "freeport-il"],
    ),
    "freeport-il": dict(
        name="Freeport", st="IL", county="Stephenson County", drive=20, lat=42.2967, lng=-89.6212,
        main=True, garage="freeport-il", concrete="freeport-il", hero="city4",
        lede="Concrete coatings for Freeport garages, basements and porches, twenty minutes west of us on Route 20.",
        local=("Freeport has some of the oldest housing in our area. Plenty of homes here date to the early 1900s, with detached "
               "garages, original basements and front porches that have been patched more than once. Older concrete like that "
               "needs real prep: grinding off paint and sealer, filling cracks and rebuilding spalled spots before any coating "
               "goes down."),
        winter=("Stephenson County winters are long, and old concrete takes freeze-thaw damage harder than new. Water gets into "
                "the cracks and pores, freezes and pushes the surface apart. A coating seals the slab so the water stays out."),
        jobs=("Freeport work is a mix of garages, basements, and porches and steps on older homes. It's about 20 minutes west of "
              "Pecatonica."),
        faq=("Can you coat the porch and steps on an older Freeport home?",
             "Yes. We grind, fill and level the bad spots, then coat the whole surface with flake and a clear topcoat. It gives "
             "you better footing than bare or painted concrete, and it doesn't peel like porch paint."),
        near=["pecatonica-il", "winnebago-il", "durand-il", "byron-il"],
    ),
    "byron-il": dict(
        name="Byron", st="IL", county="Ogle County", drive=30, lat=42.1269, lng=-89.2557,
        main=True, garage="byron-il", concrete="byron-il", hero="city5",
        lede="Garage, basement and patio coatings for Byron homes on both sides of the Rock River.",
        local=("Byron has established homes in town and newer houses on bigger lots outside it, many with large attached garages "
               "and finished basements. With the Rock River running through and open country all around, we also see a lot of "
               "shop and outbuilding floors here."),
        winter=("Route 2 and Route 72 get salted hard, and so do the country roads. That salt ends up on your garage floor. A coated "
                "slab won't soak it up, and the textured flake gives you grip when the floor is wet."),
        jobs=("Garages, basements and patios are most of our Byron work. Byron is about 30 minutes southeast of us."),
        faq=("Do you coat basement floors in Byron?",
             "Yes. Basement floors get the same grind and flake system with a clear topcoat. It's easy to clean, and it's far "
             "more forgiving than carpet if water ever gets in."),
        near=["winnebago-il", "rockford-il", "pecatonica-il", "freeport-il"],
    ),
    "durand-il": dict(
        name="Durand", st="IL", county="Winnebago County", drive=20, lat=42.4336, lng=-89.3318,
        main=True, garage=None, concrete=None, hero="city6",
        lede="Concrete coatings for Durand homes, farms and shop buildings in northwest Winnebago County.",
        local=("Durand is a small village near the Wisconsin line, and a lot of the work out here isn't in town. We coat garages "
               "in the village, but also shop floors, machine sheds and outbuildings on farms and rural lots, where the concrete "
               "takes a beating from equipment, mud and salt."),
        winter=("The rural roads around Durand get salted and sanded all winter. Mud and brine get tracked onto shop and garage "
                "floors and sit there, and bare concrete drinks it in. A full-flake coating seals the slab so you can hose it off "
                "or squeegee it out."),
        jobs=("In Durand we do garages, basements, porches and shop floors. It's about 20 minutes north of Pecatonica."),
        faq=("Will you come out to Durand for a small job like a front stoop?",
             "Yes. Durand is close to us, and small jobs like stoops and steps are worth the trip. Tell us what you have in mind "
             "and we'll set up a time."),
        near=["pecatonica-il", "winnebago-il", "freeport-il", "rockton-il"],
    ),
    "poplar-grove-il": dict(
        name="Poplar Grove", st="IL", county="Boone County", drive=40, lat=42.3683, lng=-88.8220,
        main=True, garage="poplar-grove-il", concrete="poplar-grove-il", hero="city1",
        lede="Garage and basement coatings for Poplar Grove and Candlewick Lake homes, done in about a day.",
        local=("Poplar Grove has grown a lot over the last 25 years. Many homes, in town and around Candlewick Lake, have attached "
               "two- and three-car garages and full basements. Those slabs are reaching the age where pitting, cracks and stains "
               "start to show."),
        winter=("Boone County's country roads and Route 76 get plenty of salt. That brine on a bare garage floor is what causes the "
                "pitting by the door. Sealing the floor with a coating stops it."),
        jobs=("We do garages, basements and back patios in Poplar Grove. It's about 40 minutes from Pecatonica."),
        faq=("Do you work in Candlewick Lake?",
             "Yes. We coat garages, basements and patios in Candlewick Lake. If your association has rules about work hours or "
             "contractor access, let us know and we'll plan around them."),
        near=["belvidere-il", "roscoe-il", "rockton-il", "cherry-valley-il"],
    ),

    # ------------------------------------------------------------------ other towns with old pages
    "south-beloit-il": dict(name="South Beloit", st="IL", county="Winnebago County", drive=35, lat=42.4931, lng=-89.0368,
        garage="south-beloit-il", concrete="south-beloit-il",
        g=("South Beloit sits right on the state line, between I-90 and the Rock River. We coat garages all over town, from older "
           "homes near downtown to newer ones on the edges."),
        c=("In South Beloit we coat garages, basements, porches and small business floors. It's about 35 minutes from Pecatonica.")),
    "stillman-valley-il": dict(name="Stillman Valley", st="IL", county="Ogle County", drive=35, lat=42.1072, lng=-89.1793,
        garage="stillman-valley-il", concrete="stillman-valley-il",
        g=("Stillman Valley is a quick trip from Pecatonica. We coat garages in town and on the farms around it, where floors deal "
           "with mud as well as salt."),
        c=("In Stillman Valley we coat garages, basements, porches and shop floors, in the village and out in the country.")),
    "oregon-il": dict(name="Oregon", st="IL", county="Ogle County", drive=40, lat=42.0147, lng=-89.3323,
        garage="oregon-il", concrete="oregon-il",
        g=("Oregon sits on the bluffs above the Rock River, and its hilly streets get salted hard. We coat garages in town and on "
           "the country properties around it."),
        c=("In Oregon, the Ogle County seat, we coat garages, basements, porches and patios, plus shop floors on rural lots.")),
    "rochelle-il": dict(name="Rochelle", st="IL", county="Ogle County", drive=45, lat=41.9239, lng=-89.0687,
        garage="rochelle-il", concrete="rochelle-il",
        g=("Rochelle sits where I-39 and I-88 cross, and that's a lot of salted highway. It shows up on garage floors as pitting "
           "and white haze, and a coating stops it."),
        c=("In Rochelle we coat garages, basements, porches and shop floors. It's about 45 minutes south of Pecatonica.")),
    "dekalb-il": dict(name="DeKalb", st="IL", county="DeKalb County", drive=55, lat=41.9295, lng=-88.7504,
        garage="dekalb-il", concrete="dekalb-il",
        g=("DeKalb has older homes near NIU with detached garages and newer subdivisions with attached ones. Both take a beating "
           "from road salt every winter."),
        c=("In DeKalb we coat garages, basements and porches, including rental properties, where a coated floor holds up to "
           "tenant turnover far better than bare concrete.")),
    "sycamore-il": dict(name="Sycamore", st="IL", county="DeKalb County", drive=55, lat=41.9889, lng=-88.6868,
        garage="sycamore-il", concrete="sycamore-il",
        g=("Sycamore has historic homes near downtown and plenty of newer subdivisions. Whatever its age, a garage slab soaks up "
           "winter salt until it's sealed."),
        c=("In Sycamore, the DeKalb County seat, we coat garages, basements, porches and patios.")),
    "st-charles-il": dict(name="St Charles", st="IL", county="Kane County", drive=75, lat=41.9142, lng=-88.3087,
        garage="st-charles-il", concrete="st-charles-il",
        g=("St Charles is at the far southeast edge of our area. We make the drive for full garage floors, and we quote them the "
           "same way we do close to home."),
        c=("In St Charles we coat garages, basements and patios on both sides of the Fox River. It's a longer drive for us, so "
           "call first and we'll confirm we can fit your project in.")),
    "geneva-il": dict(name="Geneva", st="IL", county="Kane County", drive=75, lat=41.8875, lng=-88.3054,
        garage="geneva-il", concrete="geneva-il",
        g=("Geneva has historic homes near Third Street and the Fox River and newer subdivisions to the west. Older or newer, the "
           "garage slab takes the same winter salt, and a flake floor keeps it out."),
        c=("Geneva is on the far edge of our area, about an hour and fifteen minutes away, so we focus on full projects here: "
           "garages, basements and patios.")),
    "crystal-lake-il": dict(name="Crystal Lake", st="IL", county="McHenry County", drive=70, lat=42.2411, lng=-88.3162,
        garage="crystal-lake-il", concrete="crystal-lake-il",
        g=("Crystal Lake is at the east edge of our service area, a little over an hour from Pecatonica. We make the trip for "
           "garage floors and give you the same free, in-home estimate we do close to home."),
        c=("In Crystal Lake we coat garage floors, basements and patios. It's on the far edge of our area, so call and we'll "
           "confirm we can fit your project in.")),
    "marengo-il": dict(name="Marengo", st="IL", county="McHenry County", drive=50, lat=42.2495, lng=-88.6084,
        garage="marengo-il", concrete="marengo-il",
        g=("Marengo is on Route 20, the same highway that runs through Pecatonica, so it's an easy drive for us. We coat garages "
           "in town and out on the farms."),
        c=("Around Marengo we coat garages, basements, porches and shop floors.")),
    "harvard-il": dict(name="Harvard", st="IL", county="McHenry County", drive=55, lat=42.4222, lng=-88.6137,
        garage="harvard-il", concrete="harvard-il",
        g=("Harvard garages and farm buildings deal with mud, manure and road salt. A full-flake floor with a clear topcoat cleans "
           "up with a hose and a squeegee."),
        c=("Around Harvard we coat garages, basements, porches and shop floors on rural properties. It's about 55 minutes from "
           "Pecatonica.")),
    "galena-il": dict(name="Galena", st="IL", county="Jo Daviess County", drive=55, lat=42.4167, lng=-90.4290,
        garage="galena-il", concrete="galena-il",
        g=("Galena's steep roads get salted and sanded hard, and all of it comes home on your tires. A coated garage floor keeps "
           "that brine out of the concrete."),
        c=("In and around Galena, including the Galena Territory, we coat garages, basements, porches and patios on full-time "
           "and vacation homes.")),
    "elizabeth-il": dict(name="Elizabeth", st="IL", county="Jo Daviess County", drive=45, lat=42.3189, lng=-90.2190,
        garage="elizabeth-il", concrete="elizabeth-il",
        g=("Elizabeth is hill country, and the roads in and out get salted and sanded all winter. That grit and brine end up on "
           "your garage floor, and a flake coating keeps them from wearing the concrete down."),
        c=("Around Elizabeth we coat garages, basements, porches and outbuilding floors. It's about 45 minutes west of us on "
           "Route 20.")),
    "beloit-wi": dict(name="Beloit", st="WI", county="Rock County", drive=40, lat=42.5083, lng=-89.0318,
        garage="beloit-wi", concrete="beloit-wi",
        g=("Beloit garages range from old detached ones near Beloit College and downtown to newer attached garages on the east "
           "side. Wisconsin road salt is just as hard on them as ours is."),
        c=("Beloit is just across the state line, and we coat garages, basements, porches and business floors on both sides of "
           "the Rock River.")),
    "janesville-wi": dict(name="Janesville", st="WI", county="Rock County", drive=50, lat=42.6828, lng=-89.0187,
        garage="janesville-wi", concrete="janesville-wi",
        g=("Janesville has plenty of mid-century homes with attached garages, and decades of Wisconsin salt have pitted a lot of "
           "them. We grind out the damage and coat."),
        c=("In Janesville we coat garages, basements, porches and commercial floors. It's about 50 minutes north of Pecatonica.")),
    "milton-wi": dict(name="Milton", st="WI", county="Rock County", drive=55, lat=42.7756, lng=-88.9440,
        garage="milton-wi", concrete="milton-wi",
        g=("Milton garages deal with the same long winters and road salt as everyone else up here. A full-flake coating seals the "
           "slab and keeps it from pitting."),
        c=("In Milton we coat garages, basements, porches and patios. It's just under an hour from Pecatonica.")),
    "darien-wi": dict(name="Darien", st="WI", county="Walworth County", drive=60, lat=42.6017, lng=-88.7076,
        garage="darien-wi", concrete="darien-wi",
        g=("Darien garages work hard: farm trucks, salt off Highway 14 and I-43, and long Wisconsin winters. A flake floor stands "
           "up to all of it."),
        c=("Around Darien we coat garages, shop floors, basements and porches. It's about an hour from Pecatonica.")),
    "delavan-wi": dict(name="Delavan", st="WI", county="Walworth County", drive=60, lat=42.6331, lng=-88.6437,
        garage="delavan-wi", concrete="delevan-wi",
        g=("Delavan garages, especially around Delavan Lake, often hold boats and lake gear as well as cars. A flake floor handles "
           "water, sand and salt without staining."),
        c=("Around Delavan and Delavan Lake we coat garages, basements, porches and patios. It's about an hour from "
           "Pecatonica.")),
    "elkhorn-wi": dict(name="Elkhorn", st="WI", county="Walworth County", drive=65, lat=42.6728, lng=-88.5443,
        garage="elkhorn-wi", concrete="elkhorn-wi",
        g=("Elkhorn garages see real Wisconsin winters. We grind off the damaged surface, fill cracks and pits, then lay down a "
           "full flake coating that salt can't soak into."),
        c=("In Elkhorn, the Walworth County seat, we coat garages, basements, porches and small commercial floors.")),
    "walworth-wi": dict(name="Walworth", st="WI", county="Walworth County", drive=65, lat=42.5311, lng=-88.5996,
        garage="walworth-wi", concrete="walworth-wi",
        g=("Walworth garages take a beating from winter salt and from lake traffic in the summer. A full-flake floor handles "
           "both."),
        c=("Around Walworth and the west end of Geneva Lake we coat garages, basements, porches and patios.")),
    "fontana-wi": dict(name="Fontana", st="WI", county="Walworth County", drive=65, lat=42.5511, lng=-88.5759,
        garage="fontana-wi", concrete="fontana-wi",
        g=("Fontana sits at the west end of Geneva Lake, and a lot of garages here store boats, golf carts and lake gear. A flake "
           "floor cleans up easily and won't stain from sand, water or salt."),
        c=("Around Fontana we coat garages, basements, screened porches and patios, including seasonal lake homes we can "
           "schedule around.")),
    "lake-geneva-wi": dict(name="Lake Geneva", st="WI", county="Walworth County", drive=70, lat=42.5917, lng=-88.4334,
        garage="lake-geneva-wi", concrete="lake-geneva-wi",
        g=("Lake Geneva garages often hold more than cars: boats, golf carts and lake toys. A flake floor stands up to all of it, "
           "and sand and water sweep right off."),
        c=("Around Lake Geneva we coat garages, basements, screened porches and patios on year-round and seasonal homes. We can "
           "schedule around when you're up at the lake.")),
}

# Old garage/concrete blurbs for the primary towns that also have old pages.
OLD_BLURBS = {
    "loves-park-il": (
        "Loves Park garages see slush off North Second Street and Alpine all winter. We grind away the pitted surface and lay "
        "down flake that won't absorb salt.",
        "In Loves Park we coat garages, basements, front stoops and back patios, for everything from 1950s ranches to newer "
        "homes near Rock Cut."),
    "machesney-park-il": (
        "Many Machesney Park garages were poured in the '60s and '70s and have never been sealed. Those slabs are often pitted, "
        "stained and dusty, and they're good candidates for a full grind and flake coat.",
        "In Machesney Park we coat garages, basements and patios. Homes near the Rock River often have damp basements, and a "
        "coated floor is much easier to live with than carpet."),
    "rockton-il": (
        "Rockton has old detached garages near the river and big attached ones in the newer subdivisions. We coat both with the "
        "same grind-and-flake system.",
        "In Rockton we coat garages, basements, porches and shop buildings on the larger lots outside the village."),
    "roscoe-il": (
        "Most Roscoe homes were built in the last 25 years, and their garage slabs are now old enough to show salt damage. A "
        "flake coating seals them before the pitting spreads.",
        "In Roscoe we coat garages, basements and back patios. Three-car garages are common here and usually take one day."),
    "belvidere-il": (
        "From one-car garages in Belvidere's older neighborhoods to three-car garages in the newer subdivisions, we grind, "
        "repair and flake them all. Most are done in a day.",
        "In Belvidere we coat more than garages: basements, front stoops, back patios and shop floors all get the same ground "
        "and sealed flake system."),
    "cherry-valley-il": (
        "Cherry Valley sits right at the I-90 and I-39 interchange, so a lot of salt gets carried into local garages. We grind "
        "the slab, fix the damage and seal it with flake.",
        "Cherry Valley has homes and businesses side by side, and we coat both: garages, basements, porches, shops and back "
        "rooms."),
    "pecatonica-il": (
        "Pecatonica is home for us, so your garage is a short drive. We coat garages in the village and on farms and acreages "
        "around town.",
        "Being local, we do a lot of smaller Pecatonica jobs too: stoops, steps, porches and basement floors, along with garages "
        "and shop floors."),
    "winnebago-il": (
        "Winnebago is about ten minutes from us, so we're out here a lot. We coat attached garages in town and detached garages "
        "and outbuildings in the country.",
        "In Winnebago we coat garages, basements, porches and shop floors."),
    "freeport-il": (
        "A lot of Freeport garages are detached and old, with patched or painted floors. We grind all of that off and start "
        "with clean concrete before the flake goes down.",
        "Beyond garages, Freeport jobs are often basements and porches on older homes, where years of patches need to be ground "
        "flat and filled before coating."),
    "byron-il": (
        "Byron homes on bigger lots tend to have big garages, and big garages collect a lot of winter salt off Route 2 and Route "
        "72. A coated floor keeps it out of the concrete.",
        "Around Byron we coat garages, basements and patios, plus shop floors on rural properties along the Rock River."),
    "poplar-grove-il": (
        "Poplar Grove and Candlewick Lake have a lot of homes from the last 25 years with three-car garages. We grind, repair "
        "and flake them, usually in a day.",
        "In Poplar Grove we coat garages, basements and patios, in town and at Candlewick Lake."),
}
for _slug, (_g, _c) in OLD_BLURBS.items():
    CITIES[_slug]["g"] = _g
    CITIES[_slug]["c"] = _c

PRIMARY = [s for s, c in CITIES.items() if c.get("main")]
