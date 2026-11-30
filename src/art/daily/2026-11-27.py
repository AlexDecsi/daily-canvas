"""Daily artwork, 2026-11-27: Crews restore power after the Thanksgiving nor'easter.

Visual idea: reconnecting the street, seen from the snow. A worm's-eye view from a slushy, flooded street up a
tall utility pole: a lineworker in a bucket at the top of a bucket truck's boom reaches for the wires against a
storm sky that is just breaking open, a shaft of pale light falling through the gap; a snow-laden tree toppled by
the storm leans across sagging lines nearby, and a ground crew member in hi-vis steadies the scene beside cones.
The flood puddle in the foreground mirrors the pole and the light. Houses along the street are dark.

Verified (brief): a day after the Thanksgiving storm, crews worked Friday, Nov. 27, to restore power to hundreds
of thousands of customers (more than 440,000 Friday afternoon, peak above 800,000 Thursday night); heavy wet snow
and high winds toppled trees; streets and coastal towns flooded (CBS News/AP, PBS NewsHour).
Drawn: a generic street, a generic bucket truck and crew, a toppled snowy tree, floodwater.
Not drawn: utility logos, any text, named people, injuries, or a specific town.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-27"
R = rng(20261127)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: cold slate storm sky, snow white, steel blue, hi-vis orange accent, safety yellow
SLATE, SLATE2, STEEL, PALE = "#3d4a5c", "#56657a", "#8ea3b8", "#e7eef4"
SNOW, SNOW2 = "#f6f8fb", "#cdd8e3"
HIVIS, HIVIS2, YEL = "#ff7a1a", "#d95a08", "#ffd23f"
POLE, POLE2 = "#5a4231", "#3e2c20"
TRUCK, TRUCK2 = "#f2f2ee", "#c8ccd0"
INK = "#1a2230"

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, SLATE), (0.5, SLATE2), (1, STEEL)]),
    linear("shaft", [(0, "#fffbe8", 0.55), (1, "#fffbe8", 0)]),
    radial("gap", [(0, "#fffbe8", 1), (0.4, PALE, 0.8), (1, STEEL, 0)]),
    linear("water", [(0, "#6f8297"), (1, "#3d4a5c")]),
    linear("street", [(0, "#7b8797"), (1, "#4e5a69")]),
    halftone("dots", INK, dot=1.3, spacing=7),
]

body = [rect(0, 0, 1200, 900, fill="url(#sky)")]
# the break in the clouds, upper left, with a long light shaft falling right
# heavy cloud banks around the gap: smooth layered bands with lit undersides
for (y0, amp, col, lit, op) in [(40, 50, "#2a3443", "#55657a", 1), (150, 60, "#323e50", "#6c7d92", 0.95),
                                (260, 40, "#3a4759", "#7d8fa4", 0.85)]:
    pts = []
    for i in range(13):
        x = -40 + i * 105
        y = y0 + amp * math.sin(i * 1.3 + y0) + R.uniform(-12, 12)
        pts.append((x, y))
    d = f"M-40 -400 L1260 -400 L1260 {pts[-1][1]:.0f} "
    for (x, y) in reversed(pts):
        d += f"Q{x + 52} {y + 34:.0f} {x:.0f} {y:.0f} "
    d += "Z"
    # carve the gap on the left: mask by drawing bands only right of the gap for the top two, full for the last
    body.append(path(d, fill=col, opacity=op, transform="translate(0 0)"))
    body.append(path(d, fill="none", stroke=lit, stroke_width=3, opacity=0.6,
                     transform="translate(0 0)"))
for (x, y, w, h) in [(-60, -40, 300, 90)]:
    body.append(ellipse(x + w / 2, y + h / 2, w / 2, h / 2, fill="#2e3949", opacity=0.9))
body.append(circle(330, 150, 330, fill="url(#gap)"))
body.append(circle(330, 150, 150, fill="url(#gap)"))
body.append(path("M250 80 L420 60 L900 900 L520 900 Z", fill="url(#shaft)", opacity=0.75))
# falling last snowflakes
for _ in range(70):
    body.append(circle(R.uniform(0, 1200), R.uniform(0, 640), R.uniform(1.2, 3.2), fill=SNOW,
                       opacity=R.uniform(0.4, 0.9)))
body.append(rect(0, 0, 1200, 640, fill="url(#dots)", opacity=0.05))

# --- dark houses along the street (low, because the camera is low) ---
HZ = 650
for (x, w, h, roof) in [(-20, 220, 120, 70), (230, 180, 100, 60), (1000, 230, 130, 74)]:
    body.append(rect(x, HZ - h, w, h, fill="#4a5568"))
    body.append(path(f"M{x - 12} {HZ - h} L{x + w / 2} {HZ - h - roof} L{x + w + 12} {HZ - h} Z", fill="#2f3846"))
    body.append(path(f"M{x - 12} {HZ - h} L{x + w / 2} {HZ - h - roof} L{x + w + 12} {HZ - h} "
                     f"L{x + w + 4} {HZ - h + 6} L{x + w / 2} {HZ - h - roof + 14} L{x - 4} {HZ - h + 6} Z", fill=SNOW))
    for k in range(int(w // 70)):
        body.append(rect(x + 24 + k * 70, HZ - h + 30, 30, 36, fill="#2a3340"))   # dark windows: no power

# a second crew far down the street: a small utility truck with amber beacons, between the houses
DX = 600
body += [rect(DX - 200, HZ - 52, 110, 40, fill=TRUCK2), rect(DX - 200, HZ - 30, 110, 6, fill=HIVIS),
         path(f"M{DX - 150} {HZ - 52} L{DX - 100} {HZ - 120}", stroke=TRUCK2, stroke_width=8),
         rect(DX - 112, HZ - 136, 24, 18, fill=YEL),
         circle(DX - 180, HZ - 10, 10, fill=INK), circle(DX - 110, HZ - 10, 10, fill=INK)]
for (bx, by) in [(DX - 190, HZ - 58), (DX - 100, HZ - 58)]:
    body += [circle(bx, by, 22, fill=YEL, opacity=0.3), circle(bx, by, 5, fill=YEL)]

# --- the toppled tree, leaning across sagging lines (left middle ground) ---
tree = [path("M140 660 Q200 560 330 470 Q420 410 520 392", fill="none", stroke=INK, stroke_width=30,
             stroke_linecap="round")]
for (bx, by, ex, ey, w) in [(240, 540, 200, 450, 12), (300, 490, 330, 390, 10), (380, 440, 360, 350, 9),
                            (430, 420, 500, 330, 8), (470, 404, 560, 360, 7), (330, 470, 420, 520, 8),
                            (220, 560, 140, 520, 9)]:
    tree.append(path(f"M{bx} {by} L{ex} {ey}", stroke=INK, stroke_width=w, stroke_linecap="round"))
    tree.append(path(f"M{bx} {by - w * 0.4} L{ex} {ey - w * 0.4}", stroke=SNOW, stroke_width=w * 0.45,
                     stroke_linecap="round"))
tree.append(path("M150 640 Q205 552 330 462 Q420 402 520 384", fill="none", stroke=SNOW, stroke_width=10,
                 stroke_linecap="round"))
# root plate torn up at the base
tree.append(path("M95 690 Q110 620 170 610 Q220 640 205 700 Z", fill="#5b4636"))
tree.append(path("M110 660 L80 690 M150 625 L130 700 M190 640 L215 700", stroke=INK, stroke_width=4))
body.append(group(tree))

# --- the utility pole: towering, seen from below (converging edges) ---
PX = 720
body.append(path(f"M{PX - 22} 900 L{PX - 9} 70 L{PX + 9} 70 L{PX + 22} 900 Z", fill=POLE))
body.append(path(f"M{PX + 4} 900 L{PX + 5} 70 L{PX + 9} 70 L{PX + 22} 900 Z", fill=POLE2))
body.append(path(f"M{PX - 22} 900 L{PX - 9} 70 L{PX - 6} 70 L{PX - 14} 900 Z", fill="#fffbe8", opacity=0.35))  # rim light
# crossarm and insulators
body += [rect(PX - 150, 120, 300, 14, fill=POLE2), rect(PX - 150, 118, 300, 4, fill=SNOW)]
for ix in (-130, -60, 60, 130):
    body += [rect(PX + ix - 5, 102, 10, 18, fill="#9fb4c4"), circle(PX + ix, 102, 6, fill="#c7d6e2")]
# transformer can
body += [rect(PX + 14, 190, 46, 74, rx=8, fill="#8b97a3"), rect(PX + 14, 186, 46, 8, rx=3, fill=SNOW)]
# wires: three good spans to the right; on the left, sagging toward the fallen tree, one dangling end
for (iy, sag) in [(102, 30), (102, 40)]:
    body.append(path(f"M{PX + 130} {iy} Q{PX + 330} {iy + sag} 1220 {iy + 10}", fill="none", stroke=INK,
                     stroke_width=3))
    body.append(path(f"M{PX + 60} {iy} Q{PX + 300} {iy + sag + 30} 1220 {iy + 50}", fill="none", stroke=INK,
                     stroke_width=3))
body.append(path(f"M{PX - 130} 102 Q{PX - 330} 330 470 404 Q380 440 -20 360", fill="none", stroke=INK,
                 stroke_width=3.2))
body.append(path(f"M{PX - 60} 102 Q{PX - 200} 300 520 392", fill="none", stroke=INK, stroke_width=3.2))
body.append(path(f"M{PX - 60} 102 Q{PX - 110} 130 {PX - 108} 160", fill="none",
                 stroke=INK, stroke_width=3.2))   # the broken, dangling end the crew is replacing

# --- the street: slush, a flood puddle reflecting the pole, cones and the ground crew ---
body.append(path(f"M0 {HZ} L1200 {HZ - 10} L1200 900 L0 900 Z", fill="url(#street)"))
body.append(path(f"M0 {HZ} L1200 {HZ - 10} L1200 {HZ + 14} L0 {HZ + 26} Z", fill=SNOW))     # snowbank curb
# puddle
body.append(path("M180 760 Q420 700 760 730 Q960 750 900 840 Q700 900 330 880 Q120 860 180 760 Z", fill="url(#water)"))
body.append(path(f"M{PX - 20} 735 L{PX + 20} 735 L{PX + 10} 880 L{PX - 12} 880 Z", fill=POLE2, opacity=0.55))
body.append(path("M520 730 L640 732 L560 880 L420 870 Z", fill="#fffbe8", opacity=0.22))   # light shaft in water
for k in range(9):
    y = 750 + k * 14
    body.append(rect(260 + R.uniform(-30, 60), y, 120 + k * 22, 2.4, fill=SNOW, opacity=0.35))
# cones
for (cx, cy, s) in [(860, 720, 1.0), (930, 760, 1.15), (560, 690, 0.75)]:
    body += [path(f"M{cx - 14 * s} {cy} L{cx} {cy - 52 * s} L{cx + 14 * s} {cy} Z", fill=HIVIS),
             rect(cx - 9 * s, cy - 30 * s, 18 * s, 8 * s, fill=SNOW),
             rect(cx - 20 * s, cy, 40 * s, 6 * s, fill=HIVIS2)]
# --- the bucket truck: boom from a truck on the right up to the bucket beside the pole top ---
TKX, TKY = 1000, 790
BKX, BKY = PX - 130, 300          # bucket position (left of the pole, near the broken line)
body.append(path(f"M{TKX - 40} {TKY - 120} L{BKX + 60} {BKY + 90}", stroke=TRUCK2, stroke_width=30,
                 stroke_linecap="round"))
body.append(path(f"M{TKX - 40} {TKY - 120} L{BKX + 60} {BKY + 90}", stroke=TRUCK, stroke_width=20,
                 stroke_linecap="round"))
body.append(path(f"M{TKX - 40} {TKY - 120} L{BKX + 60} {BKY + 90}", stroke=YEL, stroke_width=4,
                 stroke_dasharray="18 14"))
body.append(path(f"M{BKX + 60} {BKY + 90} L{BKX + 30} {BKY + 50}", stroke=TRUCK, stroke_width=16,
                 stroke_linecap="round"))
# truck body (cropped by the right edge, low angle)
body += [path(f"M{TKX - 140} {TKY + 30} L{TKX - 140} {TKY - 110} L1220 {TKY - 130} L1220 {TKY + 40} Z", fill=TRUCK),
         path(f"M{TKX - 140} {TKY - 110} L1220 {TKY - 130} L1220 {TKY - 118} L{TKX - 140} {TKY - 98} Z", fill=SNOW),
         rect(TKX - 140, TKY - 40, 380, 16, fill=HIVIS),
         rect(TKX - 140, TKY - 20, 380, 10, fill=TRUCK2),
         circle(TKX - 60, TKY + 40, 42, fill=INK), circle(TKX - 60, TKY + 40, 18, fill="#8b97a3"),
         circle(TKX + 120, TKY + 36, 42, fill=INK), circle(TKX + 120, TKY + 36, 18, fill="#8b97a3"),
         circle(TKX - 70, TKY - 150, 12, fill=HIVIS), circle(TKX - 70, TKY - 150, 26, fill=HIVIS, opacity=0.25)]
# the bucket and the lineworker in it, reaching up to the broken line
body.append(figure(BKX + 14, BKY + 70, 170, facing=1,
                   pose=Pose(back_arm=(150, 20), front_arm=(170, -10), head_tilt=-30),
                   look=Look(skin="#c98e6b", top=HIVIS, bottom="#2b3140", hair=YEL, hair_style="firehat",
                             vest=True, build=1.15)))
body += [path(f"M{BKX - 34} {BKY - 6} L{BKX + 62} {BKY - 6} L{BKX + 54} {BKY + 74} L{BKX - 26} {BKY + 74} Z",
              fill=YEL),
         rect(BKX - 36, BKY - 12, 100, 10, rx=3, fill="#e0b21c"),
         path(f"M{BKX - 34} {BKY + 20} L{BKX + 58} {BKY + 20}", stroke="#e0b21c", stroke_width=4)]
# a spark-free glint where the gloved hands meet the line
body.append(circle(BKX + 30, BKY - 140, 18, fill="#fffbe8", opacity=0.45))

# ground crew: one steadying, looking up; one carrying a coil of line
body.append(ellipse(810, 758, 70, 10, fill=INK, opacity=0.3))
body.append(figure(800, 758, 190, facing=-1, pose=Pose(back_arm=(-10, 10), front_arm=(150, 20), head_tilt=-34),
                   look=Look(skin="#8d5a3c", top=HIVIS, bottom="#2b3140", hair=YEL, hair_style="firehat",
                             vest=True, build=1.2, coat=True)))
body.append(ellipse(1080, 880, 80, 12, fill=INK, opacity=0.3))
coil = group([circle(0, 0, 22, fill="none", stroke=INK, stroke_width=5),
              circle(0, 0, 14, fill="none", stroke="#3a4352", stroke_width=4)])
body.append(figure(1070, 880, 240, facing=-1, pose=Pose(back_arm=(-14, 20), front_arm=(30, 70), head_tilt=-20),
                   hand_items={"front": coil},
                   look=Look(skin="#e0a982", top=YEL, bottom="#2b3140", hair=HIVIS, hair_style="firehat",
                             vest=True, build=1.25, coat=True)))

# --- foreground framing: a plowed snowbank, lower left, catching the light ---
body.append(path("M-20 900 L-20 770 Q60 730 150 760 Q210 740 260 790 Q300 830 290 900 Z", fill=SNOW2))
body.append(path("M-20 790 Q60 748 150 776 Q210 758 255 800", fill="none", stroke=SNOW, stroke_width=12,
                 stroke_linecap="round"))
for _ in range(14):
    body.append(circle(R.uniform(0, 260), R.uniform(800, 890), R.uniform(2, 5), fill="#aab8c6", opacity=0.6))
body.append(grain_overlay(opacity=0.3))

title = "Back up the pole: crews restore power after the Thanksgiving nor'easter"
desc = ("Graphic poster illustration seen from a slushy street looking up. A lineworker in hi-vis orange, in the "
        "yellow bucket of a white bucket truck's boom, reaches up to a broken power line beside a tall wooden utility "
        "pole, against a slate storm sky breaking open with a shaft of pale light. A tree toppled by heavy snow "
        "leans across sagging lines; the houses along the street are dark. Below, a ground crew member in hi-vis "
        "looks up beside orange cones, another carries a coil of line, and a flood puddle reflects the pole. It "
        "represents Nov. 27, 2026, when crews worked to restore power to hundreds of thousands of customers in the "
        "Midwest and Northeast after the Thanksgiving Day storm.")
save(document(defs, body, title, desc), OUT)
