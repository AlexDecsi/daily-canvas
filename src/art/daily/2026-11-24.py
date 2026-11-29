"""Daily artwork, 2026-11-24: Army confirms Iowa lead azide detonation will go ahead; Middletown told to evacuate.

Visual idea: the calm before, under a target-shaped sky. At dusk on flat, harvested Iowa farmland, a grass-covered
ammunition bunker sits quiet behind the plant fence while huge pale caution rings ripple outward from it across
the whole sky, an obviously symbolic danger zone. In the foreground the road out of town carries a line of tail
lights away; a family loads a hatchback, and an Iowa National Guard soldier waves traffic along. Backlit by the
setting sun, everyone throws long shadows toward the viewer.

Verified (brief): the Army confirmed it would destroy 68 barrels (about five tons) of degraded lead azide in place
at the Iowa Army Ammunition Plant near Middletown on Wednesday morning, after the 8th Circuit lifted its pause and
despite Trump's Monday post ordering a hold (ABC News, Fox News); on Nov. 24 the Army advised Middletown residents
in a roughly 5-mile zone to start evacuating, with up to 100 Iowa National Guard soldiers helping (ABC News).
Drawn: generic earth-covered storage igloos, a perimeter fence, generic residents and a generic soldier, cars leaving.
The rings are illustrative only. Not drawn: any explosion, plume, damage, injuries, text, signs or named people.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-24"
R = rng(20261124)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: dusk indigo -> violet -> tangerine sky, olive bunker earth, ochre stubble, caution amber accent
IND, IND2, VIO = "#1d1f4a", "#33295e", "#6a3f7a"
TAN, TAN2, AMBER, PALE = "#f07a4f", "#f6a25a", "#ffc65c", "#ffe7a8"
OLIVE, OLIVE2, OLIVE3 = "#4d5a34", "#38432a", "#6f7c44"
OCHRE, OCHRE2, OCHRE3 = "#b8823e", "#8f5f2c", "#d9a45a"
CONC, CONC2 = "#b9a99a", "#8c7d74"
ROAD, ROAD2 = "#3a3447", "#2a2536"
INK = "#15142a"
CAMO, CAMO2 = "#8c8466", "#6d6750"
RED = "#ff3b3b"
TEAL, TEAL2 = "#2f7f86", "#215c62"

HZ = 560            # horizon
BX, BY = 760, 560   # the focal bunker (also the centre of the caution rings)

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, IND), (0.38, IND2), (0.62, VIO), (0.85, TAN), (1, AMBER)]),
    linear("field", [(0, OCHRE3), (0.35, OCHRE), (1, OCHRE2)]),
    linear("road", [(0, "#5c5068"), (1, ROAD2)]),
    radial("sunglow", [(0, PALE, 1), (0.25, AMBER, 0.85), (1, TAN, 0)]),
    linear("mound", [(0, OLIVE3), (1, OLIVE2)]),
    linear("wall", [(0, "#d8c6b2"), (1, CONC2)]),
    halftone("dots", "#ffffff", dot=1.3, spacing=7),
    halftone("link", "#2a2238", dot=0.9, spacing=6, angle=45),
    el("clipPath", rect(0, 0, 1200, HZ + 2), id="skyclip"),
    radial("vignette", [(0, INK, 0), (0.62, INK, 0), (1, INK, 0.55)], cx=0.62, cy=0.6, r=0.85),
    linear("trail", [(0, RED, 0), (1, RED, 0.55)], x2=1, y2=0),
]

body = [rect(0, 0, 1200, 900, fill="url(#sky)")]
# a few stars in the high indigo
for _ in range(40):
    x, y = R.uniform(0, 1200), R.uniform(10, 230)
    body.append(circle(x, y, R.uniform(0.8, 1.8), fill=PALE, opacity=R.uniform(0.3, 0.8)))

# the low sun, just behind the bunker
body.append(circle(BX + 40, HZ - 10, 260, fill="url(#sunglow)", opacity=0.9))
body.append(circle(BX + 40, HZ - 6, 62, fill=PALE))

# symbolic caution rings rippling out from the bunker across the sky
rings = []
for i, r in enumerate([110, 185, 270, 365, 470, 590, 720]):
    op = 0.55 - i * 0.065
    rings.append(circle(BX, BY, r, fill="none", stroke=AMBER if i % 2 == 0 else PALE,
                        stroke_width=7 - i * 0.6, opacity=max(op, 0.12),
                        stroke_dasharray="none" if i % 2 == 0 else "18 12"))
body.append(group(rings, clip_path="url(#skyclip)"))

# distant shelterbelt tree line on the horizon
trees = []
x = 0
while x < 1200:
    w = R.uniform(18, 46)
    h = R.uniform(8, 26)
    if 560 < x < 980:
        h *= 0.5
    trees.append(ellipse(x, HZ, w, h, fill="#2a2147"))
    x += w * 0.9
body += trees
# a far water tower and grain bins (generic small-town Iowa skyline), left
body += [rect(118, HZ - 70, 4, 60, fill="#2a2147"), rect(150, HZ - 70, 4, 60, fill="#2a2147"),
         ellipse(136, HZ - 78, 30, 16, fill="#2a2147"),
         rect(220, HZ - 40, 26, 40, fill="#2a2147"), path(f"M218 {HZ - 40} L233 {HZ - 54} L248 {HZ - 40} Z", fill="#2a2147"),
         rect(252, HZ - 32, 20, 32, fill="#2a2147"), path(f"M250 {HZ - 32} L262 {HZ - 43} L274 {HZ - 32} Z", fill="#2a2147")]

# fields: ochre stubble with furrows converging on the bunker
body.append(rect(0, HZ, 1200, 340, fill="url(#field)"))
furrows = []
for k in range(-30, 31):
    xb = BX + k * 70
    furrows.append(path(f"M{BX + k * 3} {HZ + 4} L{xb} 900", stroke=OCHRE2, stroke_width=1.4 + abs(k) * 0.03,
                        opacity=0.45))
body.append(group(furrows))
# long backlit glow band on the ground near the horizon
body.append(rect(0, HZ, 1200, 18, fill=AMBER, opacity=0.35))


def igloo(x, base, w, h, shade=1.0):
    """An earth-covered storage igloo seen front-on: a grassy mound with a concrete headwall and steel door."""
    mound = path(f"M{x - w * 0.62} {base} Q{x - w * 0.55} {base - h * 1.15} {x} {base - h * 1.12} "
                 f"Q{x + w * 0.55} {base - h * 1.15} {x + w * 0.62} {base} Z", fill="url(#mound)")
    wall = path(f"M{x - w * 0.34} {base} L{x - w * 0.30} {base - h * 0.72} L{x + w * 0.30} {base - h * 0.72} "
                f"L{x + w * 0.34} {base} Z", fill="url(#wall)")
    cap = rect(x - w * 0.33, base - h * 0.78, w * 0.66, h * 0.07, fill=CONC)
    door = rect(x - w * 0.12, base - h * 0.48, w * 0.24, h * 0.48, fill="#3c3a46")
    seam = path(f"M{x} {base - h * 0.48} L{x} {base}", stroke="#24222c", stroke_width=max(1, w * 0.008))
    rim = path(f"M{x - w * 0.55} {base - h * 0.75} Q{x - w * 0.3} {base - h * 1.12} {x} {base - h * 1.12}",
               fill="none", stroke=AMBER, stroke_width=max(1.2, w * 0.012), opacity=0.8 * shade)
    return group([mound, rim, wall, cap, door, seam])


# a row of smaller igloos receding to either side, then the focal one
for bx, w in [(420, 70), (520, 84), (1010, 90), (1120, 74), (330, 56)]:
    body.append(igloo(bx, HZ + 6, w, w * 0.36, shade=0.6))
body.append(igloo(BX, HZ + 22, 300, 96))
# gravel apron in front of the focal bunker
body.append(path(f"M{BX - 110} {HZ + 22} L{BX + 110} {HZ + 22} L{BX + 160} {HZ + 44} L{BX - 160} {HZ + 44} Z",
                 fill=CONC2, opacity=0.7))

# perimeter fence: chain-link panel, posts, barbed strands
FY0, FY1 = 600, 650
body.append(rect(300, FY0, 900, FY1 - FY0, fill="url(#link)", opacity=0.55))
for px in range(300, 1201, 60):
    body += [rect(px - 2, FY0 - 14, 4, FY1 - FY0 + 14, fill="#2a2238"),
             path(f"M{px} {FY0 - 14} L{px + 10} {FY0 - 22}", stroke="#2a2238", stroke_width=2)]
for dy in (-14, -18, 0):
    body.append(path(f"M300 {FY0 + dy} L1200 {FY0 + dy}", stroke="#2a2238", stroke_width=1.6))
body.append(path(f"M300 {FY1} L1200 {FY1}", stroke="#2a2238", stroke_width=2))

# the road out of town: from the right foreground, sweeping away to the left horizon
road = path("M640 900 L1140 900 C 820 760 420 640 150 586 L 110 586 C 360 650 560 760 640 900 Z",
            fill="url(#road)")
body.append(road)
# centre line dashes along the road
for t in [i / 22 for i in range(22)]:
    # cubic along the road's middle
    p0, p1, p2, p3 = (890, 900), (690, 760), (390, 645), (130, 586)
    def bez(t):
        a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
        return (a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1])
    (x0, y0), (x1, y1) = bez(t), bez(t + 0.022)
    wdt = 1 + 6 * (1 - t)
    body.append(path(f"M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}", stroke=AMBER, stroke_width=wdt, opacity=0.9))


def car_back(x, y, s, col):
    """A small car seen from behind, driving away: body, rear window, glowing tail lights."""
    w, h = 60 * s, 30 * s
    return group([
        ellipse(x, y + 2 * s, w * 0.6, 4 * s, fill=INK, opacity=0.5),
        path(f"M{x - w / 2} {y} L{x - w / 2} {y - h * 0.6} L{x - w * 0.36} {y - h} L{x + w * 0.36} {y - h} "
             f"L{x + w / 2} {y - h * 0.6} L{x + w / 2} {y} Z", fill=col),
        rect(x - w * 0.3, y - h * 0.92, w * 0.6, h * 0.3, fill="#1b1a2a"),
        rect(x - w * 0.48, y - h * 0.5, w * 0.16, h * 0.16, fill=RED),
        rect(x + w * 0.32, y - h * 0.5, w * 0.16, h * 0.16, fill=RED),
        circle(x - w * 0.4, y - h * 0.42, w * 0.22, fill=RED, opacity=0.25),
        circle(x + w * 0.4, y - h * 0.42, w * 0.22, fill=RED, opacity=0.25),
    ])


for (x, y, k) in [(212, 600, 0.32), (300, 618, 0.45), (430, 648, 0.62), (590, 700, 0.9)]:
    body.append(path(f"M{x - 18 * k} {y - 10 * k} L{x + 120 * k} {y + 40 * k} L{x + 130 * k} {y + 30 * k} "
                     f"L{x + 18 * k} {y - 12 * k} Z", fill=RED, opacity=0.18))
for (x, y, s, col) in [(212, 600, 0.32, TEAL2), (300, 618, 0.45, "#7a4b6a"), (430, 648, 0.62, CONC2),
                       (590, 700, 0.9, TEAL)]:
    body.append(car_back(x, y, s, col))

# --- foreground left: a family loading a hatchback on the gravel shoulder ---
fg = []
fg.append(path("M0 760 L560 760 L520 900 L0 900 Z", fill=OCHRE2, opacity=0.55))  # gravel drive
cx, cy = 150, 850   # car (side view, nose to the left = toward the road out)
car = [
    ellipse(cx + 150, cy + 6, 190, 14, fill=INK, opacity=0.4),
    path(f"M{cx} {cy} L{cx} {cy - 58} Q{cx + 12} {cy - 108} {cx + 80} {cy - 114} L{cx + 220} {cy - 114} "
         f"Q{cx + 268} {cy - 108} {cx + 290} {cy - 58} L{cx + 300} {cy - 50} L{cx + 300} {cy} Z", fill=TEAL),
    path(f"M{cx + 18} {cy - 64} L{cx + 290} {cy - 64}", stroke=TEAL2, stroke_width=4),
    rect(cx + 70, cy - 104, 70, 38, fill="#1e2a3c"), rect(cx + 150, cy - 104, 66, 38, fill="#1e2a3c"),
    path(f"M{cx + 72} {cy - 100} L{cx + 96} {cy - 100} L{cx + 80} {cy - 70} L{cx + 72} {cy - 70} Z",
         fill=PALE, opacity=0.35),
    circle(cx + 60, cy, 32, fill=INK), circle(cx + 240, cy, 32, fill=INK),
    circle(cx + 60, cy, 13, fill="#8a8a8a"), circle(cx + 240, cy, 13, fill="#8a8a8a"),
    rect(cx - 4, cy - 46, 14, 10, fill=PALE),             # headlight on, pointing to the road
    path(f"M{cx - 4} {cy - 44} L{cx - 160} {cy - 70} L{cx - 160} {cy - 6} Z", fill=PALE, opacity=0.18),
    # open hatch at the back (right), boxes and a duffel inside
    path(f"M{cx + 300} {cy - 58} L{cx + 350} {cy - 128} L{cx + 340} {cy - 136} L{cx + 290} {cy - 66} Z",
         fill="#2a6a70"),
    rect(cx + 250, cy - 66, 40, 30, fill="#c99a5e", stroke="#8f6a3a", stroke_width=2),
    ellipse(cx + 228, cy - 56, 26, 12, fill="#7a4b6a"),
    rect(cx + 288, cy - 46, 12, 10, fill=RED),
]
fg += car
# long backlit shadows from the people, falling toward the viewer
for (sx, sw) in [(530, 40), (688, 36), (628, 22)]:
    fg.append(path(f"M{sx - sw / 2} 896 L{sx + sw / 2} 896 L{sx - 40} 900 L{sx - 90} 900 Z", fill=INK, opacity=0.3))
box = rect(-18, -15, 36, 28, fill="#c99a5e", stroke="#8f6a3a", stroke_width=2)
bag = group([rect(-12, -2, 24, 26, rx=4, fill="#d64a5a"), path("M-6 -2 Q0 -12 6 -2", fill="none",
                                                                stroke="#7a2230", stroke_width=2)])
CARRY = Pose(back_arm=(40, 70), front_arm=(55, 70), back_leg=(-14, -6), front_leg=(16, -4), lean=6)
fg.append(figure(530, 892, 215, facing=-1, pose=CARRY,
                 look=Look(skin="#e0a982", top="#c7503b", bottom="#2b2b40", hair_style="cap", hair="#5a3a22",
                           coat=True), hand_items={"front": box}))
# a parent leading a child by the hand toward the car, a bag in the free hand
fg.append(figure(688, 898, 205, facing=-1,
                 pose=Pose(back_arm=(-8, 10), front_arm=(28, 20), back_leg=(-15, -5), front_leg=(17, -4), lean=4),
                 look=Look(skin="#8d5a3c", top="#3b5d8a", bottom="#26263a", hair_style="long", hair="#1d1410",
                           coat=True), hand_items={"back": bag}))
fg.append(figure(628, 900, 122, facing=-1,
                 pose=Pose(back_arm=(-40, 10), front_arm=(20, 30), back_leg=(-16, -4), front_leg=(18, -6), lean=4,
                           head_tilt=-8),
                 look=Look(skin="#b97b54", top="#ffc65c", bottom="#3a3456", hair_style="hood", hair="#2a1d18")))
body += fg

# --- foreground right: an Iowa National Guard soldier waving traffic on along the road ---
glow = group([rect(-3, -26, 6, 30, rx=3, fill="#ff8a3a"), rect(-7, -30, 14, 38, rx=6, fill="#ff8a3a", opacity=0.3)])
soldier = figure(985, 900, 345, facing=-1,
                 pose=Pose(back_arm=(-10, 10), front_arm=(95, 5), back_leg=(-8, 0), front_leg=(9, 0), head_tilt=-2),
                 look=Look(skin="#c98e6b", top=CAMO, top_shade=CAMO2, bottom=CAMO2, shoes="#3a2f22",
                           hair="#3a2a1e", hair_style="short", build=1.15, vest=True,
                           extra=[path("M-11 -84 Q-12 -101 1.5 -100.5 Q15 -100 13.5 -84 L15 -83 L-12.5 -83 Z",
                                       fill=CAMO2, stroke="#4e4a38", stroke_width=0.8),
                                  path("M-4 -96 L2 -98 M5 -92 L10 -93 M-8 -89 L-3 -91", stroke="#4e4a38",
                                       stroke_width=1.4),
                                  path("M10 -83 Q9 -74 4 -72", fill="none", stroke="#3a3528", stroke_width=1)]),
                 hand_items={"front": glow})
# long backlit shadows, falling toward the viewer
body += [path("M955 896 L1020 896 L900 900 L820 900 Z", fill=INK, opacity=0.3)]
body.append(soldier)

# foreground corn stubble along the bottom edge, catching the low light
stub = []
for _ in range(140):
    x = R.uniform(0, 1200)
    if 640 < x < 1140:
        continue  # keep the road clear
    y = R.uniform(860, 905)
    h = R.uniform(10, 26)
    lean = R.uniform(-5, 5)
    stub.append(path(f"M{x:.1f} {y:.1f} L{x + lean:.1f} {y - h:.1f}", stroke=OCHRE3 if R.random() < 0.5 else "#5e3d1d",
                     stroke_width=R.uniform(2, 3.5), stroke_linecap="round"))
body.insert(body.index(fg[0]) if fg[0] in body else len(body), group(stub))
body.append(rect(0, 0, 1200, 900, fill="url(#vignette)"))

# warm dusk wash and grain
body.append(rect(0, 0, 1200, 900, fill=TAN, opacity=0.05))
body.append(grain_overlay(opacity=0.32))

title = "The day before the blast: Middletown packs up as the Army readies Iowa detonation"
desc = ("Graphic poster illustration at dusk on flat, harvested Iowa farmland. A grass-covered ammunition storage "
        "bunker with a concrete front wall sits quiet behind a chain-link perimeter fence, with smaller bunkers "
        "beside it; the setting sun glows behind it and large pale caution rings ripple out from it across the sky "
        "as a symbol of the danger zone. A road leads away from it toward a small-town skyline, carrying a line of "
        "cars with red tail lights. In the foreground a family loads boxes and a bag into a teal hatchback, and an "
        "Iowa National Guard soldier in a helmet and safety vest waves traffic along with a glowing light wand. "
        "It represents Nov. 24, 2026, when the Army confirmed it would destroy about five tons of degraded lead "
        "azide in place at the Iowa Army Ammunition Plant near Middletown the next morning, and residents were "
        "advised to evacuate. Nothing has exploded in the picture.")
save(document(defs, body, title, desc), OUT)
