"""Daily artwork, 2026-11-25: Trump administration proposes new tariffs on China, the EU and 12 other trading partners.

Visual idea: a tariff wall still in pencil. A loaded container ship glides into a US container port at morning
under ship-to-shore cranes; between the ship and the quay a giant pencil is still sketching a towering barrier
across the harbor in loose construction lines and dashed outlines: a wall that is proposed, not yet built.
Longshoremen on the quay look up at it, one pointing. Low morning sun throws long shadows across the quay.

Verified (brief): the USTR proposed new Section 301 tariffs on 14 economies including China (an added 20%), the EU,
Japan, South Korea, India, Vietnam and Taiwan; they are proposals with a comment period first, not in effect for at
least a couple of months, after the Supreme Court blocked the earlier emergency tariffs (CBS News, ABC News).
Drawn: a generic container port, ship, cranes and dock workers; the pencil and sketched wall are symbolic.
Not drawn: flags, text, logos, named officials, protests, price tags or any specific port.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-25"
R = rng(20261125)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: butter-cream morning sky, cobalt harbour, crane vermilion, pencil yellow accent, container brights
CREAM, CREAM2, AQUA = "#fbefcf", "#f5dca6", "#a9d6df"
COB, COB2, COB3 = "#1d4f8f", "#143a6e", "#2f6fb5"
VERM, VERM2 = "#e2492f", "#b23421"
PEN, PEN2, PINK, LEAD = "#ffc21f", "#e09c12", "#f28c9c", "#3a3a48"
CONC, CONC2, CONC3 = "#d8cbb6", "#b8a88f", "#8f816c"
INK = "#14203a"
BOX = ["#e2492f", "#f39a2c", "#2a9d8f", "#3f6fb0", "#7bb661", "#f4d35e", "#b5577a", "#e8e2d4", "#5a5f8a",
       "#d9663a", "#1f7a6b", "#c9c2b0", "#8a3b5c", "#4d8fc4"]
SKETCH = "#fdf8ec"

HZ = 470   # far shoreline / horizon

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, AQUA), (0.6, CREAM), (1, CREAM2)]),
    linear("water", [(0, COB3), (0.4, COB), (1, COB2)]),
    linear("quay", [(0, CONC), (1, CONC2)]),
    radial("sun", [(0, "#fffbea", 1), (0.3, "#fff0c2", 0.8), (1, CREAM, 0)]),
    halftone("dots", COB2, dot=1.4, spacing=7),
    linear("wallfill", [(0, SKETCH, 0.0), (0.45, SKETCH, 0.12), (1, SKETCH, 0.38)]),
]

body = [rect(0, 0, 1200, 900, fill="url(#sky)")]
body.append(circle(170, 200, 260, fill="url(#sun)"))
body.append(circle(170, 200, 54, fill="#fffbea"))
import math
for a in range(-60, 61, 12):
    r_ = math.radians(a)
    x1, y1 = 170 + 1400 * math.cos(r_), 200 + 1400 * math.sin(r_)
    x2, y2 = 170 + 1400 * math.cos(r_ + 0.05), 200 + 1400 * math.sin(r_ + 0.05)
    body.append(path(f"M170 200 L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} Z", fill="#fffbea", opacity=0.08))
# a few gulls
for (gx, gy, gs) in [(420, 150, 1.0), (470, 190, 0.7), (360, 230, 0.55), (1010, 120, 0.8)]:
    body.append(path(f"M{gx - 14 * gs} {gy} Q{gx - 7 * gs} {gy - 8 * gs} {gx} {gy} Q{gx + 7 * gs} {gy - 8 * gs} "
                     f"{gx + 14 * gs} {gy}", fill="none", stroke=INK, stroke_width=2.4 * gs, stroke_linecap="round"))

# far shore: low hills and a distant terminal skyline, hazy
body.append(path(f"M0 {HZ} L0 {HZ - 30} Q150 {HZ - 60} 330 {HZ - 36} Q520 {HZ - 12} 700 {HZ - 40} "
                 f"Q900 {HZ - 66} 1200 {HZ - 34} L1200 {HZ} Z", fill="#8fb3bd"))
for i in range(9):
    x = 560 + i * 70
    h = R.uniform(30, 70)
    body.append(path(f"M{x} {HZ - 10} L{x} {HZ - 10 - h} L{x + 50} {HZ - 10 - h} L{x + 70} {HZ - 30} "
                     f"L{x + 70} {HZ - 10} Z" if i % 3 == 0 else
                     f"M{x} {HZ - 10} L{x} {HZ - 10 - h * 0.6} L{x + 46} {HZ - 10 - h * 0.6} L{x + 46} {HZ - 10} Z",
                     fill="#7aa1ad"))

# harbour water
body.append(rect(0, HZ, 1200, 430, fill="url(#water)"))
for k in range(36):
    y = HZ + 8 + k * k * 0.33
    x = R.uniform(-100, 1100)
    w = 40 + k * 6
    body.append(rect(x, y, w, 2 + k * 0.1, fill="#ffffff", opacity=0.12 + 0.004 * k, rx=1))
# sun glitter path
for k in range(18):
    y = HZ + 6 + k * 14
    body.append(rect(150 - k * 4 + R.uniform(-10, 10), y, 40 + k * 5, 3, fill="#fff3c8", opacity=0.55 - k * 0.025))

# --- the ship: moving left-to-right toward the quay, middle ground ---
SX0, SX1, SY = 90, 760, 610    # hull from SX0 to SX1, waterline SY
ship = []
ship.append(path(f"M{SX0} {SY - 70} L{SX1 - 40} {SY - 70} Q{SX1 + 30} {SY - 66} {SX1 + 40} {SY - 50} "
                 f"L{SX1 - 10} {SY} L{SX0 + 20} {SY} Z", fill=INK))
ship.append(path(f"M{SX0 + 8} {SY - 22} L{SX1 + 10} {SY - 22} L{SX1 - 10} {SY} L{SX0 + 20} {SY} Z", fill=VERM2))
ship.append(rect(SX0, SY - 74, SX1 - SX0 - 10, 6, fill="#e8e2d4"))
# bridge superstructure at the stern (left)
ship += [rect(SX0 + 20, SY - 190, 80, 116, fill="#f2efe6"), rect(SX0 + 10, SY - 200, 104, 14, fill="#f2efe6"),
         rect(SX0 + 26, SY - 194, 92, 6, fill=INK)]
for r_ in range(5):
    ship.append(rect(SX0 + 28, SY - 176 + r_ * 20, 64, 6, fill=COB2))
ship.append(rect(SX0 + 50, SY - 232, 20, 34, fill=VERM))
# container stacks
cw, ch = 34, 20
for col in range(16):
    hgt = 5 if col not in (0, 15) else 4
    for row in range(hgt):
        x = SX0 + 130 + col * (cw + 2)
        y = SY - 74 - (row + 1) * (ch + 1)
        c = BOX[(col * 3 + row * 5 + R.randint(0, 2)) % len(BOX)]
        ship.append(rect(x, y, cw, ch, fill=c))
        ship.append(path(f"M{x + 6} {y + 3} L{x + 6} {y + ch - 3} M{x + 14} {y + 3} L{x + 14} {y + ch - 3} "
                         f"M{x + 22} {y + 3} L{x + 22} {y + ch - 3}", stroke=INK, stroke_width=1, opacity=0.25))
# bow wave and wake
ship.append(path(f"M{SX1 + 6} {SY - 4} Q{SX1 + 50} {SY - 10} {SX1 + 70} {SY + 4} Q{SX1 + 30} {SY + 2} {SX1 - 10} {SY + 4} Z",
                 fill="#ffffff", opacity=0.8))
for k in range(5):
    ship.append(path(f"M{SX0 + 10} {SY + 4 + k * 7} L{SX0 - 120 - k * 50} {SY + 10 + k * 16}", stroke="#ffffff",
                     stroke_width=3, opacity=0.4 - k * 0.06))
ship.append(rect(SX0 + 10, SY + 2, SX1 - SX0, 10, fill=COB2, opacity=0.5))  # reflection shadow
body += ship

# --- a harbour tug in the foreground, nudging the ship in ---
def tug(x, y, s):
    return group([
        path(f"M{x - 160 * s} {y + 16 * s} Q{x - 260 * s} {y + 30 * s} {x - 380 * s} {y + 26 * s}", fill="none",
             stroke="#ffffff", stroke_width=5 * s, opacity=0.5),
        path(f"M{x - 150 * s} {y - 40 * s} L{x + 120 * s} {y - 40 * s} Q{x + 170 * s} {y - 36 * s} {x + 175 * s} "
             f"{y - 20 * s} L{x + 140 * s} {y + 14 * s} L{x - 130 * s} {y + 14 * s} Z", fill=INK),
        path(f"M{x - 146 * s} {y - 14 * s} L{x + 160 * s} {y - 14 * s} L{x + 140 * s} {y + 14 * s} L{x - 130 * s} "
             f"{y + 14 * s} Z", fill=VERM),
        rect(x - 150 * s, y - 50 * s, 290 * s, 12 * s, rx=6 * s, fill="#2b2b40"),          # rubber fender rail
        rect(x - 60 * s, y - 120 * s, 120 * s, 72 * s, fill="#f2efe6"),
        rect(x - 40 * s, y - 165 * s, 84 * s, 48 * s, fill="#f2efe6"),
        rect(x - 34 * s, y - 156 * s, 72 * s, 18 * s, fill=COB2),
        rect(x - 50 * s, y - 104 * s, 100 * s, 14 * s, fill=COB2),
        rect(x - 6 * s, y - 210 * s, 18 * s, 48 * s, fill=PEN),
        rect(x - 6 * s, y - 214 * s, 18 * s, 8 * s, fill=INK),
        path(f"M{x + 150 * s} {y - 30 * s} Q{x + 200 * s} {y - 34 * s} {x + 220 * s} {y - 14 * s}", fill="none",
             stroke="#ffffff", stroke_width=6 * s, opacity=0.7),
        rect(x - 130 * s, y + 14 * s, 270 * s, 12 * s, fill=COB2, opacity=0.5),
    ])


body.append(tug(330, 800, 0.95))
body.append(figure(390, 752, 70, facing=1, pose=Pose(back_arm=(-6, 8), front_arm=(40, 30), head_tilt=-10),
                   look=Look(skin="#c98e6b", top="#e8722a", bottom="#2b2b40", hair="#f2efe6", hair_style="firehat",
                             vest=True)))

# --- the quay on the right, with ship-to-shore cranes ---
QX = 880
body.append(path(f"M{QX} 560 L1200 560 L1200 900 L{QX - 160} 900 Z", fill="url(#quay)"))
body.append(path(f"M{QX} 560 L{QX - 160} 900 L{QX - 180} 900 L{QX - 12} 560 Z", fill=CONC3))  # quay edge face


def crane(x, base, s, col):
    """A ship-to-shore container crane: A-frame legs, a high girder and a boom reaching out over the water."""
    out = []
    lx0, lx1 = x, x + 110 * s
    top = base - 330 * s
    out += [rect(lx0 - 6 * s, top, 12 * s, base - top, fill=col), rect(lx1 - 6 * s, top, 12 * s, base - top, fill=col),
            rect(lx0 - 8 * s, base - 120 * s, lx1 - lx0 + 16 * s, 12 * s, fill=col),
            path(f"M{lx0} {base - 120 * s} L{lx1} {top + 30 * s} M{lx1} {base - 120 * s} L{lx0} {top + 30 * s}",
                 stroke=col, stroke_width=6 * s)]
    # boom out over the water (to the left) and backreach
    out += [rect(lx0 - 300 * s, top - 4 * s, lx1 - lx0 + 380 * s, 18 * s, fill=col),
            path(f"M{lx0 + 50 * s} {top - 110 * s} L{lx0 - 290 * s} {top} M{lx0 + 50 * s} {top - 110 * s} "
                 f"L{lx1 + 70 * s} {top}", stroke=col, stroke_width=4 * s),
            rect(lx0 + 40 * s, top - 116 * s, 20 * s, 116 * s, fill=col),
            rect(lx0 - 60 * s, top + 14 * s, 50 * s, 30 * s, fill="#f2efe6"),          # trolley cab
            path(f"M{lx0 - 40 * s} {top + 44 * s} L{lx0 - 40 * s} {top + 150 * s}", stroke=INK, stroke_width=2 * s),
            rect(lx0 - 60 * s, top + 150 * s, 40 * s, 22 * s, fill=BOX[1])]           # a container on the spreader
    return group(out)


body.append(crane(1040, 760, 1.05, VERM))
body.append(crane(930, 640, 0.72, VERM2))

# --- the symbolic tariff wall, still being sketched across the harbour ---
WX0, WX1, WTOP, WBASE = 590, 880, 150, 660
wall = []
wall.append(path(f"M{WX0} {WBASE} L{WX0} {WTOP + 80} L{WX1} {WTOP + 40} L{WX1} {WBASE + 30} Z", fill="url(#wallfill)"))
# block courses: solid sketch lines low down, fading to dashed construction lines higher up
rows = 14
for i in range(rows + 1):
    t = i / rows
    yL = WBASE - t * (WBASE - WTOP - 80)
    yR = WBASE + 30 - t * (WBASE + 30 - WTOP - 40)
    dash = "none" if t < 0.45 else ("16 8" if t < 0.75 else "6 10")
    wall.append(path(f"M{WX0 - 6} {yL:.1f} L{WX1 + 6} {yR:.1f}", stroke=SKETCH, stroke_width=2.6 - t,
                     stroke_dasharray=dash, opacity=0.95 - t * 0.4))
    if i < rows:
        off = 0 if i % 2 == 0 else 0.5
        for j in range(7):
            u = (j + off) / 6.5
            x = WX0 + u * (WX1 - WX0)
            ya = yL + (yR - yL) * u
            if x < WX1:
                wall.append(path(f"M{x:.1f} {ya:.1f} L{x:.1f} {ya - (WBASE - WTOP - 60) / rows:.1f}", stroke=SKETCH,
                                 stroke_width=1.8, stroke_dasharray=dash, opacity=0.9 - t * 0.4))
# outline edges and long construction overshoot lines
wall += [path(f"M{WX0} {WBASE + 10} L{WX0} {WTOP + 60}", stroke=SKETCH, stroke_width=3),
         path(f"M{WX1} {WBASE + 40} L{WX1} {WTOP + 20}", stroke=SKETCH, stroke_width=3, stroke_dasharray="18 8"),
         path(f"M{WX0 - 200} {WTOP + 118} L{WX1 + 220} {WTOP + 30}", stroke=SKETCH, stroke_width=1.2, opacity=0.6),
         path(f"M{WX0} {WTOP - 40} L{WX0} {WBASE + 60}", stroke=SKETCH, stroke_width=1, opacity=0.5),
         path(f"M{WX1} {WTOP - 60} L{WX1} {WBASE + 80}", stroke=SKETCH, stroke_width=1, opacity=0.5)]
# hatching on the lower, firmer part
for k in range(34):
    x = WX0 + 6 + k * 8
    wall.append(path(f"M{x} {WBASE - 4} L{x + 30} {WBASE - 60}", stroke=SKETCH, stroke_width=1, opacity=0.5))
# sketched reflection in the water
wall.append(rect(WX0, WBASE + 4, WX1 - WX0, 90, fill=SKETCH, opacity=0.1))
body.append(group(wall))

# the giant pencil, tip on the wall's unfinished top edge
PX, PY = WX0 + 0.62 * (WX1 - WX0), WTOP + 80 - 0.62 * 40
pencil = group([
    path("M0 0 L18 -34 L-6 -42 Z", fill="#f2d3a2"),                      # sharpened wood
    path("M0 0 L7 -14 L-2 -17 Z", fill=LEAD),                              # graphite tip
    path("M18 -34 L-6 -42 L70 -270 L94 -262 Z", fill=PEN),                 # body
    path("M6 -38 L82 -266", stroke=PEN2, stroke_width=6),                  # facet shade
    path("M70 -270 L94 -262 L104 -292 L80 -300 Z", fill="#c9c2b0"),         # ferrule
    path("M80 -300 L104 -292 L114 -320 Q102 -334 88 -326 Z", fill=PINK),   # eraser
], transform=f"translate({PX} {PY})")
body.append(path(f"M{PX} {PY} L{PX + 160} {PY + 330}", stroke=INK, stroke_width=0, opacity=0))
body.append(pencil)
# the freshly drawn top line, solid where the pencil has been
body.append(path(f"M{WX0} {WTOP + 80} L{PX} {PY}", stroke=LEAD, stroke_width=3.2, opacity=0.85))

# --- longshoremen on the quay, looking up at the wall ---
VEST = "#c8f03c"
workers = []
spec = [
    (1000, 860, 230, -1, Pose(back_arm=(-10, 10), front_arm=(150, 10), head_tilt=-22), "#3f6fb0", "pointing"),
    (1100, 878, 250, -1, Pose(back_arm=(30, 90), front_arm=(20, 100), head_tilt=-18), "#2b2b40", "arms"),
    (930, 800, 160, -1, Pose(back_arm=(-6, 8), front_arm=(10, 10), head_tilt=-20), "#5a3a2a", "stand"),
    (1160, 760, 120, -1, Pose(back_arm=(-4, 6), front_arm=(60, 60), head_tilt=-16), "#3a3456", "shade"),
]
for (x, y, h, f, pose, bottom, _) in spec:
    workers.append(path(f"M{x - h * 0.08} {y} L{x + h * 0.08} {y} L{x + h * 0.9} {y + h * 0.12} "
                        f"L{x + h * 0.7} {y + h * 0.14} Z", fill=INK, opacity=0.22))   # long shadow to the right
    workers.append(figure(x, y, h, facing=f, pose=pose,
                          look=Look(skin=R.choice(["#c98e6b", "#8d5a3c", "#e0a982", "#a86c48"]), top="#e8722a",
                                    bottom=bottom, hair="#f2efe6", hair_style="firehat", vest=True,
                                    build=1.1)))
body += workers

# foreground framing: a mooring bollard and heavy rope at the quay edge, bottom right
BXL = 870
body += [ellipse(BXL, 892, 60, 14, fill=INK, opacity=0.25),
         path(f"M{BXL - 34} 900 L{BXL - 34} 852 Q{BXL - 34} 838 {BXL - 18} 836 L{BXL + 18} 836 Q{BXL + 34} 838 "
              f"{BXL + 34} 852 L{BXL + 34} 900 Z", fill="#2b2b40"),
         ellipse(BXL, 836, 38, 10, fill="#3a3a55"),
         path(f"M{BXL - 20} 852 Q{BXL - 120} 860 {BXL - 260} 830", fill="none", stroke="#d9b98a", stroke_width=10,
              stroke_linecap="round"),
         path(f"M{BXL - 20} 852 Q{BXL - 120} 860 {BXL - 260} 830", fill="none", stroke="#a8875a", stroke_width=10,
              stroke_dasharray="6 10", stroke_linecap="round")]

body.append(rect(0, 0, 1200, 900, fill="url(#dots)", opacity=0.04))
body.append(grain_overlay(opacity=0.3))

title = "A tariff wall, still in pencil: new US tariffs proposed on 14 trading partners"
desc = ("Graphic poster illustration of a container port on a bright morning. A large container ship stacked with "
        "brightly coloured containers glides across a cobalt harbour toward a quay with red ship-to-shore cranes. "
        "Between the ship and the quay, a giant yellow pencil is sketching a towering wall across the water: its "
        "lower courses drawn in firm white lines, its upper part only dashed construction lines, a symbol of tariffs "
        "that are proposed but not yet built. Dock workers in orange shirts, safety vests and hard hats stand on the "
        "quay and look up at it, one pointing. It represents Nov. 25, 2026, when the US Trade Representative proposed "
        "new tariffs on China, the European Union and 12 other economies, subject to public comment.")
save(document(defs, body, title, desc), OUT)
