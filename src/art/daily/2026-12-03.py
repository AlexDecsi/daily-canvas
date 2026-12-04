"""Daily artwork, 2026-12-03: Nvidia CEO Jensen Huang testifies before the Senate Banking Committee.

Visual idea: a wall of questioners. From low in the public seats we look past dark rows of heads at the lone
witness seen from behind, small under a cone of light at the green witness table, while a towering curved
mahogany dais of senators wraps around and leans down over him; on the wall above them a huge, obviously
symbolic glowing circuit pattern converges on a chip, the subject of the questions. Camera flashes pop from
photographers crouched in the well.

Verified (brief): Dec. 3, roughly/more than three hours of public testimony before the Senate Banking Committee;
senators of both parties questioned him sharply about AI chips reaching China and his judgement; he acknowledged
for the first time that Nvidia chips were smuggled into China (NPR, NBC).
Drawn: a generic Senate hearing room (curved dais, witness table, microphones, press in the well, public seats),
generic faceless senators (no likenesses), Huang from behind with documented swept grey-and-black hair and a dark
jacket, a symbolic chip/circuit motif. Not drawn: any names, nameplates, text, logos, quotes, Alice Huang, or
any outcome.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-03"
R = rng(20261203)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: oxblood mahogany, midnight navy, chip green accent, cream light, brass trim
NAVY, NAVY2, NAVY3 = "#0f1630", "#1b2547", "#2d3a66"
WOOD, WOOD2, WOOD3, WOOD4 = "#5a1f1c", "#7a2c23", "#9b4630", "#3a1412"
GREEN, GREEN2, GREEN3 = "#7dff6a", "#3fd14a", "#1c7a32"
CREAM, CREAM2 = "#fff4dc", "#f3dcb0"
BRASS = "#d9a441"
INK = "#0b0a12"
CARPET, CARPET2 = "#2a3d6b", "#1a2648"
BAIZE, BAIZE2 = "#2f6b4a", "#1d4a32"

CX = 600


def dais_top(x):
    return 340 + 0.00016 * (x - CX) ** 2


def dais_bot(x):
    return 500 + 0.0001 * (x - CX) ** 2


defs = [
    grain_filter(strength=0.5),
    linear("wall", [(0, INK), (0.5, NAVY), (1, NAVY2)]),
    radial("chipglow", [(0, GREEN, 0.55), (0.4, GREEN2, 0.18), (1, GREEN2, 0)]),
    linear("cone", [(0, CREAM, 0.0), (0.35, CREAM, 0.18), (1, CREAM, 0.42)]),
    linear("daisface", [(0, WOOD3), (0.25, WOOD2), (1, WOOD4)]),
    linear("carpet", [(0, CARPET), (1, CARPET2)]),
    radial("pool", [(0, CREAM, 0.55), (0.6, CREAM, 0.15), (1, CREAM, 0)]),
    radial("flash", [(0, "#ffffff", 1), (0.25, "#ffffff", 0.7), (1, "#ffffff", 0)]),
    halftone("dots", GREEN, dot=1.3, spacing=9, angle=30),
    halftone("conedots", CREAM, dot=1.6, spacing=8, angle=45),
    linear("crowd", [(0, INK, 0.0), (1, INK, 0.9)]),
]
body = []

# ---------------- back wall: dark panels + symbolic circuit
body.append(rect(0, 0, 1200, 900, fill="url(#wall)"))
for x in range(0, 1200, 120):
    body.append(rect(x + 6, 20, 108, 330, fill=NAVY3, opacity=0.18, rx=3))
body.append(rect(0, 0, 1200, 360, fill="url(#dots)", opacity=0.08))
for px_ in (40, 1110):
    body.append(rect(px_, 0, 50, 420, fill="#d9cdb8", opacity=0.22))
    body.append(rect(px_ - 8, 0, 66, 16, fill="#d9cdb8", opacity=0.3))
    for fl in range(4):
        body.append(rect(px_ + 8 + fl * 10, 20, 3, 390, fill=INK, opacity=0.25))
CHX, CHY = CX, 150
body.append(circle(CHX, CHY, 340, fill="url(#chipglow)"))
# circuit traces radiating from the chip (right-angle runs ending in pads)
for i in range(28):
    ang = -math.pi + i * (math.pi * 2 / 28) + R.uniform(-0.05, 0.05)
    side = (math.cos(ang), math.sin(ang))
    sx, sy = CHX + side[0] * 62, CHY + side[1] * 62
    l1 = R.uniform(60, 160)
    mx, my = sx + side[0] * l1, sy + side[1] * l1
    # bend to horizontal or vertical
    if abs(side[0]) > abs(side[1]):
        ex, ey = mx + math.copysign(R.uniform(80, 260), side[0]), my
    else:
        ex, ey = mx, my + math.copysign(R.uniform(40, 120), side[1])
    w = R.choice([2, 2.5, 3.5])
    body.append(path(f"M{sx:.0f},{sy:.0f} L{mx:.0f},{my:.0f} L{ex:.0f},{ey:.0f}", fill="none", stroke=GREEN2,
                     stroke_width=w, opacity=0.7, stroke_linejoin="round"))
    body.append(circle(ex, ey, w + 2.5, fill="none", stroke=GREEN, stroke_width=1.8, opacity=0.85))
# the chip
body.append(rect(CHX - 62, CHY - 62, 124, 124, rx=8, fill="#14321f", stroke=GREEN, stroke_width=3))
body.append(rect(CHX - 40, CHY - 40, 80, 80, rx=4, fill=GREEN3, stroke=GREEN, stroke_width=2))
body.append(rect(CHX - 22, CHY - 22, 44, 44, rx=2, fill=GREEN2, opacity=0.9))
for k in range(-4, 5):
    for (dx, dy, w_, h_) in ((k * 12 - 2, -76, 4, 14), (k * 12 - 2, 62, 4, 14), (-76, k * 12 - 2, 14, 4),
                             (62, k * 12 - 2, 14, 4)):
        body.append(rect(CHX + dx, CHY + dy, w_, h_, fill=GREEN, opacity=0.9))

# ---------------- senators behind the dais
sen_looks = ["#26324f", "#3b2a40", "#2f3f3a", "#4a2b2b", "#1f2b44", "#3f3a52", "#273a4f", "#45322a"]
skins = ["#e2b593", "#c98e6b", "#a86f4c", "#f0c8a8", "#8a5a3b", "#d9a27c"]
hairs = ["#2a1d18", "#8c8c8c", "#d8d2c4", "#5a3a22", "#1a1414", "#b9a37a"]
styles = ["short", "bald", "short", "long", "bun", "short"]
seats = [95, 225, 350, 470, 730, 850, 975, 1105]
for i, sx in enumerate(seats):
    facing = 1 if sx < CX else -1
    ty = dais_top(sx)
    speaking = sx in (470, 850)
    pose = Pose(lean=18 if speaking else 8, head_tilt=14,
                front_arm=(62, -50) if speaking else (40, -60), back_arm=(30, -40))
    look = Look(skin=skins[i % 6], top=sen_looks[i], hair=hairs[(i * 2) % 6], hair_style=styles[i % 6],
                accent=[BRASS, "#c0392b", "#e7e2d6", "#5b7bd6"][i % 4], build=1.15,
                face="speak" if speaking else None)
    body.append(figure(sx, ty + 118, 250, facing=facing, pose=pose, look=look))

# dais body
pts_top = [(x, dais_top(x)) for x in range(-20, 1221, 20)]
pts_bot = [(x, dais_bot(x)) for x in range(1220, -21, -20)]
body.append(poly(pts_top + pts_bot, fill="url(#daisface)"))
body.append(path("M" + " L".join(f"{x},{y:.1f}" for x, y in pts_top), fill="none", stroke=BRASS, stroke_width=5))
body.append(path("M" + " L".join(f"{x},{y + 14:.1f}" for x, y in pts_top), fill="none", stroke=WOOD4,
                 stroke_width=3, opacity=0.6))
for x in range(30, 1200, 95):
    body.append(path(f"M{x},{dais_top(x) + 26:.0f} L{x},{dais_bot(x) - 14:.0f}", stroke=WOOD4, stroke_width=3,
                     opacity=0.55))
# microphones on the dais
for sx in seats:
    facing = 1 if sx < CX else -1
    mx = sx + facing * 46
    my = dais_top(mx)
    body.append(path(f"M{mx},{my} q{facing * 6},-30 {facing * 24},-42", fill="none", stroke=INK, stroke_width=4))
    body.append(ellipse(mx + facing * 25, my - 43, 7, 5, fill=INK))

# ---------------- well: carpet, light pool
body.append(poly([(-20, dais_bot(-20)), (1220, dais_bot(1220))] + [(1220, 900), (-20, 900)], fill="url(#carpet)"))
pts_bot2 = [(x, dais_bot(x)) for x in range(-20, 1221, 20)]
body.append(poly(pts_bot2 + [(1220, 900), (-20, 900)], fill="url(#carpet)"))
body.append(path("M" + " L".join(f"{x},{y + 2:.1f}" for x, y in pts_bot2), fill="none", stroke=INK, stroke_width=16,
                 opacity=0.35))
body.append(ellipse(CX, 720, 330, 90, fill="url(#pool)"))

# light cone from above onto the witness
body.append(poly([(CX - 60, 0), (CX + 60, 0), (CX + 290, 760), (CX - 290, 760)], fill="url(#cone)",
                 style="mix-blend-mode:screen"))
body.append(poly([(CX - 60, 0), (CX + 60, 0), (CX + 290, 760), (CX - 290, 760)], fill="url(#conedots)", opacity=0.10))

# photographers crouched in the well, facing the witness
def photographer(x, y, facing, h=120):
    cam = group([rect(-2, -9, 16, 12, rx=2, fill=INK), circle(15, -3, 5, fill="#222"),
                 rect(2, -13, 6, 4, fill=INK)])
    return figure(x, y, h, facing=facing,
                  pose=Pose(lean=7, back_leg=(-8, 0), front_leg=(12, -10), front_arm=(85, -70),
                            back_arm=(75, -80), head_tilt=-4),
                  look=Look(top="#3c3c46", bottom="#22222c", hair="#1a1414", skin=R.choice(skins)),
                  hand_items={"front": cam})


for (px, py, f) in ((250, 700, 1), (345, 690, 1), (880, 692, -1), (965, 702, -1)):
    body.append(photographer(px, py, f, h=150))
    fx = px + f * 32
    sx_, sy_ = fx + f * 26, py - 92
    body.append(circle(sx_, sy_, 40, fill="url(#flash)"))
    body.append(path(f"M{sx_},{sy_ - 30} L{sx_ + 4},{sy_ - 4} L{sx_ + 30},{sy_} L{sx_ + 4},{sy_ + 4} L{sx_},{sy_ + 30} "
                     f"L{sx_ - 4},{sy_ + 4} L{sx_ - 30},{sy_} L{sx_ - 4},{sy_ - 4} Z", fill="#ffffff", opacity=0.85))

# ---------------- witness table + Huang from behind
TY = 720
body.append(rect(CX - 300, TY, 600, 22, fill=BAIZE, rx=3))
body.append(rect(CX - 300, TY + 22, 600, 70, fill=BAIZE2))
body.append(rect(CX - 300, TY - 3, 600, 6, fill=GREEN3, opacity=0.6))
# microphone in front of him
MIC = []
MIC.append(rect(CX + 92, TY - 10, 34, 10, rx=3, fill=INK))
MIC.append(path(f"M{CX + 109},{TY - 8} q6,-50 -30,-92", fill="none", stroke=INK, stroke_width=5))
MIC.append(ellipse(CX + 76, TY - 102, 11, 8, fill=INK))
MIC.append(ellipse(CX + 79, TY - 104, 4, 3, fill=GREEN, opacity=0.7))
# papers on the table
body.append(rect(CX - 170, TY - 6, 70, 8, fill=CREAM, transform=f"rotate(-4 {CX - 135} {TY})"))

HX, HY = CX - 10, 590   # head centre
huang = []
# jacket shoulders (back view)
huang.append(path(f"M{HX - 120},{TY + 60} Q{HX - 118},{HY + 70} {HX - 60},{HY + 52} Q{HX},{HY + 42} "
                  f"{HX + 60},{HY + 52} Q{HX + 118},{HY + 70} {HX + 120},{TY + 60} Z", fill="#14141b"))
huang.append(path(f"M{HX - 118},{TY + 30} Q{HX - 112},{HY + 76} {HX - 60},{HY + 56}", fill="none",
                  stroke=CREAM, stroke_width=3, opacity=0.35))  # rim light
huang.append(path(f"M{HX + 118},{TY + 30} Q{HX + 112},{HY + 76} {HX + 60},{HY + 56}", fill="none",
                  stroke=CREAM, stroke_width=3, opacity=0.35))
huang.append(path(f"M{HX},{HY + 46} L{HX},{TY + 40}", stroke="#24242e", stroke_width=2))  # centre seam
huang.append(path(f"M{HX - 120},{TY + 10} Q{HX - 150},{TY - 10} {HX - 128},{TY - 30} L{HX - 100},{TY - 20} Z", fill="#14141b"))
huang.append(path(f"M{HX + 120},{TY + 10} Q{HX + 150},{TY - 10} {HX + 128},{TY - 30} L{HX + 100},{TY - 20} Z", fill="#14141b"))
# collar and neck
huang.append(path(f"M{HX - 22},{HY + 50} Q{HX},{HY + 40} {HX + 22},{HY + 50} L{HX + 18},{HY + 30} L{HX - 18},{HY + 30} Z",
                  fill="#e8b994"))
huang.append(path(f"M{HX - 26},{HY + 52} Q{HX},{HY + 44} {HX + 26},{HY + 52}", fill="none", stroke="#14141b",
                  stroke_width=6))
# ears
huang.append(ellipse(HX - 34, HY + 4, 7, 12, fill="#dba882"))
huang.append(ellipse(HX + 34, HY + 4, 7, 12, fill="#dba882"))
# head of swept grey-black hair
huang.append(path(f"M{HX - 36},{HY + 14} Q{HX - 42},{HY - 30} {HX - 10},{HY - 46} Q{HX + 20},{HY - 52} {HX + 36},{HY - 26} "
                  f"Q{HX + 42},{HY - 2} {HX + 34},{HY + 18} Q{HX + 20},{HY + 30} {HX},{HY + 30} Q{HX - 22},{HY + 30} "
                  f"{HX - 36},{HY + 14} Z", fill="#2e2e35"))
for k, col in ((-22, "#8d8d96"), (-10, "#b8b8c0"), (4, "#9a9aa3"), (17, "#c4c4cb"), (28, "#7d7d86")):
    huang.append(path(f"M{HX + k * 0.6},{HY - 46} Q{HX + k * 1.15},{HY - 14} {HX + k * 0.9},{HY + 24}", fill="none",
                      stroke=col, stroke_width=2.4, opacity=0.35, stroke_linecap="round"))
huang.append(path(f"M{HX - 30},{HY - 22} Q{HX},{HY - 52} {HX + 30},{HY - 22}", fill="none", stroke=CREAM,
                  stroke_width=3, opacity=0.5))  # top light on hair
body += huang + MIC

# ---------------- aides seated in the row behind the witness (backs, rim-lit)
for (ax, ay, hair_) in ((340, 800, "#1a1414"), (440, 812, "#5a3a22"), (770, 812, "#8c8c8c"), (870, 800, "#1a1414")):
    body.append(path(f"M{ax - 52},{ay + 100} Q{ax - 50},{ay + 18} {ax},{ay + 14} Q{ax + 50},{ay + 18} {ax + 52},{ay + 100} Z",
                     fill="#1c1f2e"))
    body.append(ellipse(ax, ay - 12, 21, 25, fill=hair_))
    body.append(path(f"M{ax - 48},{ay + 60} Q{ax - 46},{ay + 22} {ax},{ay + 18}", fill="none", stroke=CREAM,
                     stroke_width=2.5, opacity=0.4))
    body.append(path(f"M{ax - 18},{ay - 30} Q{ax},{ay - 40} {ax + 18},{ay - 30}", fill="none", stroke=CREAM,
                     stroke_width=2.5, opacity=0.45))

# ---------------- foreground: public seats, dark heads (framing)
for (fx, fy, r) in ((60, 860, 70), (190, 880, 62), (1010, 880, 64), (1140, 856, 72), (330, 905, 55),
                    (880, 905, 55)):
    body.append(ellipse(fx, fy + 70, r * 1.9, r * 1.1, fill=INK))
    body.append(ellipse(fx, fy - 10, r * 0.62, r * 0.72, fill=INK))
body.append(rect(0, 780, 1200, 120, fill="url(#crowd)", opacity=0.6))

body.append(grain_overlay(opacity=0.3))

title = "Under the dais: Jensen Huang testifies to the Senate"
desc = ("Graphic poster editorial illustration. From low in the public seats of a Senate hearing room we look past "
        "dark silhouetted heads at Nvidia CEO Jensen Huang, seen from behind with swept grey-and-black hair and a "
        "dark jacket, seated alone at a green witness table with a microphone under a cone of light. A towering "
        "curved mahogany dais of faceless senators leans over him, two of them speaking into microphones. Press "
        "photographers crouch in the well with camera flashes. On the dark wall above the senators a huge glowing "
        "green circuit pattern converges on a microchip, a symbol for the AI chips at the centre of the questioning. "
        "It represents Huang's Dec. 3, 2026 testimony before the Senate Banking Committee. No senators are "
        "individually identified.")
save(document(defs, body, title, desc), OUT)
