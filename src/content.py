"""Shared copy blocks. Plain, specific, local. Facts that need the owner's sign-off
(cure times, price range, warranty) come from site.py so they're set in one place."""
import biz as S

# ---------------------------------------------------------------- how it works
STEPS = [
    ("Free estimate",
     "We come to your place, measure, look at the slab and give you a written price. You pick a flake color from real "
     "samples. No pressure and no obligation."),
    ("Install in about a day",
     "We diamond-grind the concrete, fill cracks and pits, put down the base coat, broadcast flake wall to wall and seal it "
     "with a clear topcoat. Most garages are one day."),
    ("Back in your garage",
     f"Walk on it in {S.WALK_ON}. Park on it in {S.DRIVE_ON}. After that it's a hose and a squeegee, and salt stains are "
     "a thing of the past."),
]

# ---------------------------------------------------------------- what's included
INCLUDED = [
    ("Diamond grinding, not acid etching",
     "We grind the whole slab so the coating bonds to clean, open concrete. It's the biggest reason a floor lasts or peels."),
    ("Crack and pit repair",
     "Cracks, spalls and salt pitting get filled and ground flush before any coating goes down."),
    ("Base coat with full flake broadcast",
     "Flake goes down wall to wall until the base coat can't take any more. That's what gives the floor its thickness and texture."),
    ("Clear topcoat",
     "A hard clear coat locks in the flake and gives you gloss, grip and resistance to salt, oil and gas."),
    ("Steps and edges finished to match",
     "Garage steps, stoop faces and the edge at the door can be coated too. We note them on your estimate."),
    ("Cleanup and a written price",
     "We haul off our dust and materials. The price on your estimate is the price you pay."),
]

# ---------------------------------------------------------------- why it holds up
WHY_HOLDS = [
    ("Ground concrete grips",
     "DIY kits and cheap jobs etch the slab with acid or just wash it. That leaves a weak, dusty top layer, and the coating "
     "only sticks to that. Grinding takes the weak layer off and opens the pores so the base coat soaks in."),
    ("Hot tires can't lift it",
     "Hot tire pickup is when a warm tire softens a thin coating, grips it, and pulls it up as it cools. It happens to thin "
     "paint and roll-on kits. A thick, fully cured system that's bonded to ground concrete doesn't let go."),
    ("Salt stays on top",
     "Road salt doesn't hurt concrete by itself. Salty water soaks in, freezes, expands and pops the surface off. A sealed "
     "floor doesn't let it soak in, so the brine sits on top until you squeegee it out."),
    ("Grip when it's wet",
     "The flake gives the surface a slight texture, so it's less slick than bare or painted concrete when snow melts off "
     "the car. Porches and steps can get extra grit in the topcoat."),
]

# ---------------------------------------------------------------- FAQs
FAQ = {
    "time": ("How long does a floor take?",
             "Most one-, two- and three-car garages are done in a single day. A slab with a lot of cracks, an old coating to "
             "remove or moisture problems can take a second day. We'll tell you the schedule at the estimate."),
    "cure": ("How soon can I walk and drive on it?",
             f"You can walk on it in {S.WALK_ON} and park on it in {S.DRIVE_ON}. Cold weather slows curing, so late in the "
             "fall we may ask you to give it a little longer."),
    "warranty": ("Is there a warranty?", S.WARRANTY),
    "cost": ("What does a garage floor coating cost?",
             f"It depends on the size and condition of the slab. As a rough guide, most two-car garages in our area land "
             f"between {S.PRICE_2CAR}. Cracks, old coatings and steps add to it. You get an exact written price at the free "
             "estimate, and we offer 15% off for seniors, veterans and first responders."),
    "paint": ("What's the difference between a flake floor and garage floor paint?",
              "Paint and roll-on epoxy kits are thin and go on concrete that's only been washed or acid etched. Hot tires "
              "and road salt usually lift them within a couple of years. A flake system goes onto ground concrete, is many "
              "times thicker and is sealed with a hard clear topcoat. It's a different product, not a better paint."),
    "grind": ("Do you have to grind the concrete?",
              "Yes, every time. Grinding removes the weak top layer, old sealers and stains, and opens the pores so the base "
              "coat soaks in and grips. It's the single biggest reason a coating lasts or peels. We run the grinder with a "
              "vacuum attached to keep the dust down."),
    "slip": ("Will it be slippery?",
             "Less than you'd think. The flake gives the floor a slight texture, so it's less slick than bare or painted "
             "concrete when it's wet. For porches, steps and ramps we can add extra grit to the topcoat."),
    "cracks": ("Can you coat over cracks?",
               "We fill cracks and pits before coating, and fine cracks disappear under the flake. Larger cracks that are "
               "still moving can telegraph through over time, and we'll point those out at the estimate."),
    "season": ("What time of year can you install?",
               "Garages and basements can be done most of the year as long as the slab is warm enough to cure. Outdoor "
               "porches and patios are done in the warmer months."),
    "empty": ("Do I need to empty the garage?",
              "Yes, the floor needs to be clear. Move cars, shelving and anything sitting on the floor before we arrive. "
              "Things hanging on the walls can stay."),
    "basement_water": ("Can you coat a basement that gets damp?",
                       "Often, yes. A little dampness is normal in basements around here. If the slab is pushing a lot of "
                       "moisture or water comes in when it rains, that needs fixing first, and we'll tell you honestly at "
                       "the estimate."),
    "colors": ("What colors can I pick?",
               "Flake comes in a lot of blends, from light grays and tans to darker charcoal and blue mixes. We bring "
               "samples to the estimate so you can see them on your own floor and in your own light."),
    "outdoor": ("Will a coating hold up outside on a porch or patio?",
                "Yes, as long as the right topcoat goes on. Outdoor coatings need a UV-stable clear coat so they don't "
                "yellow in the sun, and porches get extra grit for footing. The slab also has to be sound, with no "
                "heaving or crumbling edges."),
    "commercial_hours": ("Can you work around our business hours?",
                         "Yes. We plan commercial jobs around your schedule, including evenings and weekends when that's "
                         "what it takes, so you're closed as little as possible."),
}
