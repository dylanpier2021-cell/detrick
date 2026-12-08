"""Photo catalog: every image on the site is a real Diedrich job photo pulled from
the old site's gallery. Alt text describes what is actually in the frame. We don't
know which town each job was in, so alt text never claims a city for a photo.

key: (source number on old site, file slug, alt text, kind)
kind: garage | basement | porch | patio | stairs | closeup | room
"""

PHOTOS = {
    "g1":  (1,  "front-stoop-gray-flake", "Front stoop and two steps coated in gray and white flake, taped off while the topcoat cures", "porch"),
    "g2":  (2,  "covered-porch-gray-flake", "Covered front porch with white railings and a gray flake floor that runs down over the step", "porch"),
    "g3":  (3,  "garage-floor-light-gray-flake", "Wide view of a garage floor finished in light gray flake", "garage"),
    "g4":  (4,  "garage-floor-gray-flake-storage", "Gray flake garage floor with a refrigerator and storage shelves along the back wall", "garage"),
    "g5":  (5,  "garage-floor-control-joints", "Gray flake garage floor with the control joints left as clean straight lines", "garage"),
    "g6":  (6,  "basement-charcoal-flake", "Finished basement room with a dark charcoal flake floor and family photos on the wall", "basement"),
    "g7":  (7,  "basement-room-brown-flake", "Empty basement room with a brown and gray flake floor under recessed lights", "basement"),
    "g8":  (8,  "ranch-house-porch-curing", "Front of a ranch house with the new porch coating coned off while it cures", "porch"),
    "g9":  (9,  "side-porch-blue-gray-flake", "Covered side porch in blue-gray flake running along the house", "porch"),
    "g10": (10, "garage-workbench-gray-flake", "Garage with plywood walls and a workbench over a new gray flake floor", "garage"),
    "g11": (11, "garage-floor-apron-edge", "Gray flake garage floor ending in a clean line at the driveway apron", "garage"),
    "g12": (12, "entry-door-flake-step", "Flake floor at the house entry door with the step coated to match", "garage"),
    "g13": (13, "large-garage-blue-gray-flake", "Large garage finished in blue-gray flake with the entry steps coated to match", "garage"),
    "g14": (14, "stairway-gray-flake", "Stairway with every tread and riser coated in gray flake", "stairs"),
    "g15": (15, "garage-dark-gray-flake-curing", "Dark gray flake garage floor taped off at the door while it cures", "garage"),
    "g16": (16, "garage-gray-flake-two-step", "Gray flake garage floor with a coated two-step entry into the house", "garage"),
    "g17": (17, "garage-step-landing", "Coated step and landing at the door from the garage into the house", "garage"),
    "g18": (18, "light-gray-flake-oak-trim", "Light gray flake floor running up to oak trim", "room"),
    "g19": (19, "flake-chips-closeup", "Close-up of black, white and tan flake chips in a finished floor", "closeup"),
    "g20": (20, "front-porch-brick-tan-flake", "Front porch along a brick wall coated in tan and gray flake", "porch"),
    "g21": (21, "garage-blue-gray-flake-sunlight", "Blue and gray flake garage floor with afternoon sun across it", "garage"),
    "g22": (22, "flake-to-wood-floor-transition", "Flake coating meeting a wood-look floor at a clean edge", "closeup"),
    "g23": (23, "basement-blue-walls-flake", "Basement room with blue walls and a blue-gray flake floor", "basement"),
    "g24": (24, "basement-stairs-blue-flake", "Basement stairs coated in blue flake from top to bottom", "stairs"),
    "g25": (25, "basement-stairs-tan-flake", "Looking down basement stairs finished in tan and black flake", "stairs"),
    "g26": (26, "garage-floor-crew-packing-up", "Finished garage floor with the crew packing up their gear on the driveway", "garage"),
    "g27": (27, "garage-blue-flake-back-step", "Blue flake garage floor with a coated step at the back door", "garage"),
    "g28": (28, "garage-gray-flake-crisp-edge", "Gray flake garage floor with a crisp edge where the coating stops", "garage"),
    "g29": (29, "garage-tan-flake-coated-step", "Tan flake garage floor with the step to the house door coated to match", "garage"),
    "g30": (30, "side-porch-brick-flake", "Long side porch along a brick wall finished in flake", "porch"),
    "g32": (32, "garage-blue-gray-flake-green-wall", "Blue-gray flake garage floor below a green-trimmed wall with vintage signs", "garage"),
    "g33": (33, "garage-gray-flake-wall-edge", "Gray flake garage floor running tight along the base of the wall", "garage"),
    "g34": (34, "flake-edge-asphalt-driveway", "Edge of a flake garage floor where it meets the asphalt driveway", "closeup"),
    "g35": (35, "garage-glossy-gray-flake", "Glossy gray flake floor in an empty garage", "garage"),
    "g36": (36, "basement-remodel-gray-flake", "Gray flake floor down first in a basement remodel, before the wall panels go up", "basement"),
    "g37": (37, "basement-remodel-flake-tile-panels", "Basement being finished with the flake floor already in and tile panels waiting to go up", "basement"),
    "g38": (38, "basement-bar-glossy-flake", "Glossy gray flake floor in a basement bar area", "basement"),
    "g39": (39, "garage-light-flake-shelving", "Garage in light gray flake with a workbench and shelving along the back", "garage"),
    "g40": (40, "front-porch-posts-light-flake", "Front porch with dark posts and a light flake floor next to the garden bed", "porch"),
    "g41": (41, "long-porch-light-flake", "Long covered porch finished in light flake, edges still taped", "porch"),
    "g42": (42, "porch-beige-flake-closeup", "Close-up of a beige, white and black flake porch floor", "closeup"),
    "g43": (43, "garage-glossy-flake-cabinets", "Bright, glossy gray flake garage floor with cabinets and a workbench", "garage"),
    "g44": (44, "basement-cove-base-flake", "Flake floor turned up the block wall as a cove base in a basement corner", "basement"),
    "g45": (45, "back-patio-flake-deck", "Back patio beside a raised deck, freshly coated in flake", "patio"),
    "g46": (46, "gray-flake-closeup", "Close-up of gray, white and black flake chips", "closeup"),
}

# Hero crops (art-directed): portrait for phones, landscape for desktop.
# Only photos with 1536px+ originals are used as heroes so desktop crops stay sharp.
# (photo key, vertical focus 0..1 for landscape crop)
HEROES = {
    # (photo, vertical focus for the 16:9 desktop crop; phones get the whole portrait photo)
    "home": ("g13", 0.16),
    "garage": ("g16", 0.04),
    "basement": ("g6", 0.28),
    "epoxy": ("g7", 0.1),
    "flake": ("g19", 0.3),
    "porch": ("g20", 0.3),
    "commercial": ("g5", 0.0),
    "industrial": ("g10", 0.06),
    "about": ("g8", 0.45),
    "city1": ("g21", 0.12),
    "city2": ("g15", 0.14),
    "city3": ("g3", 0.0),
    "city4": ("g4", 0.0),
    "city5": ("g11", 1.0),
    "city6": ("g17", 0.12),
}

PORTRAIT_WIDTHS = (400, 720, 960)
HERO_PORTRAIT_WIDTHS = (480, 800)
HERO_LANDSCAPE_WIDTHS = (1024, 1440)
