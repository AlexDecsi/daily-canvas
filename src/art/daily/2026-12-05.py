"""Daily artwork, 2026-12-05: Army executes Fort Hood gunman Nidal Hasan by firing squad.

Visual idea: thirteen lights over a closed door. An over-the-shoulder view from behind the survivors and victims'
families: their large dark silhouettes frame the foreground, a quiet row of witnesses stands at a rail, and all of
them face a long, low, sand-coloured vehicle shed on the Texas base with its roll-up door shut, small beneath a vast
pale winter sky, where thirteen soft discs of light arc overhead, one for each person killed in 2009 (symbolic).

Verified (brief): Dec. 5, Hasan executed by firing squad at Fort Hood, Texas; pronounced dead 1:17 p.m. CT; first
U.S. military execution since 1961; about 55 witnesses incl. survivors and victims' families watched from a viewing
area; execution in an enclosed area used for storing vehicles, a garage door opened before witnesses; solemn, near
silence (NBC News, AP via PBS).
Drawn: generic vehicle shed (real building unverified) with doors CLOSED; generic, unrecognizable witnesses seen
from behind; two small unarmed soldiers in dress uniform at attention. Symbolic: 13 discs of light = the 13 killed.
Not drawn: Hasan, rifles, firing, the chair, blood, any text, signs or flags.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-05"
R = rng(20261205)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: slate blue sky, bone light, khaki sand, dusty olive, charcoal-navy ink, pale gold accent
SLATE, SLATE2, SLATE3 = "#2c3a4f", "#4a5d75", "#7d8fa3"
BONE, BONE2 = "#efe7d4", "#d8cdb4"
SAND, SAND2, SAND3 = "#c8b082", "#a68d62", "#7d6a4a"
OLIVE, OLIVE2 = "#6f7552", "#4b5138"
INK, INK2 = "#141a24", "#222b38"
GOLD, GOLD2 = "#f6dc9c", "#fff4d6"
ARMY = "#1d2a47"

HORIZON = 540

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, "#55708f"), (0.4, "#7e95ad"), (0.78, "#b9c3c8"), (1, BONE)]),
    radial("disc", [(0, "#ffffff", 1), (0.35, GOLD2, 0.9), (0.65, GOLD, 0.3), (1, GOLD, 0)]),
    radial("halo", [(0, "#fffaf0", 0.6), (0.5, BONE, 0.2), (1, BONE, 0)]),
    linear("ground", [(0, "#b9a988"), (0.5, "#8f8466"), (1, "#4e4a3d")]),
    linear("apron", [(0, BONE2), (1, "#b8ad94")]),
    linear("shedwall", [(0, SAND), (1, SAND2)]),
    linear("door", [(0, "#b49c70"), (1, "#8e774f")]),
    linear("fg", [(0, INK, 0), (1, INK, 0.8)]),
    halftone("skydots", BONE, dot=1.2, spacing=8, angle=45),
    halftone("dots", SAND3, dot=1.3, spacing=8, angle=30),
]
body = []

# ---------------- sky
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, HORIZON, fill="url(#skydots)", opacity=0.08))
body.append(ellipse(600, HORIZON - 40, 760, 300, fill="url(#halo)"))
# long thin cloud bands
for (y, x0, w, op) in ((300, -40, 620, 0.16), (338, 560, 700, 0.12), (410, 120, 520, 0.14), (452, 700, 560, 0.1)):
    body.append(rect(x0, y, w, 7, rx=3.5, fill=BONE, opacity=op))

# ---------------- thirteen discs of light in an arc (symbolic: the 13 people killed in 2009)
N = 13
for i in range(N):   # faint shafts of light falling from each disc toward the witnesses
    t = i / (N - 1)
    ang = math.pi * (1.0 - t)
    cx = 600 + math.cos(ang) * 470
    cy = 330 - math.sin(ang) * 215
    bx = 600 + (cx - 600) * 0.55
    body.append(poly([(cx - 9, cy), (cx + 9, cy), (bx + 34, 600), (bx - 34, 600)], fill="#fffaf0", opacity=0.04))
for i in range(N):
    t = i / (N - 1)
    ang = math.pi * (1.0 - t)
    cx = 600 + math.cos(ang) * 470
    cy = 330 - math.sin(ang) * 215
    r = 22
    body.append(circle(cx, cy, r * 3.0, fill="url(#disc)", opacity=0.55))
    body.append(circle(cx, cy, r, fill=GOLD))
    body.append(circle(cx, cy, r * 0.62, fill=GOLD2))

# ---------------- distant land
body.append(path(f"M0,{HORIZON - 18} Q180,{HORIZON - 34} 360,{HORIZON - 20} T760,{HORIZON - 24} T1200,{HORIZON - 16} "
                 f"L1200,{HORIZON + 10} L0,{HORIZON + 10} Z", fill=SLATE3, opacity=0.7))
# low tree line (live oaks / scrub), olive blobs
for k in range(60):
    x = k * 21 + R.uniform(-6, 6)
    if 250 < x < 1010:
        continue
    h = R.uniform(14, 30)
    body.append(ellipse(x, HORIZON - h * 0.4, h * 0.9, h * 0.55, fill=OLIVE2 if k % 3 else OLIVE))
body.append(rect(0, HORIZON - 4, 1200, 900 - HORIZON + 4, fill="url(#ground)"))

# ---------------- the vehicle shed (generic, doors closed)
SX0, SX1, ROOF, BASE = 250, 1010, 360, HORIZON + 18
# side face receding on the right
body.append(poly([(SX1, ROOF), (SX1 + 70, ROOF + 26), (SX1 + 70, BASE - 6), (SX1, BASE)], fill=SAND3))
# front wall
body.append(rect(SX0, ROOF, SX1 - SX0, BASE - ROOF, fill="url(#shedwall)"))
body.append(rect(SX0, ROOF, SX1 - SX0, BASE - ROOF, fill="url(#dots)", opacity=0.22))
# corrugated wall ribs
for x in range(SX0 + 8, SX1, 16):
    body.append(rect(x, ROOF + 14, 2, BASE - ROOF - 14, fill=SAND3, opacity=0.18))
# roof edge / fascia, lit from above
body.append(rect(SX0 - 14, ROOF - 16, SX1 - SX0 + 28, 18, fill=BONE2))
body.append(rect(SX0 - 14, ROOF - 18, SX1 - SX0 + 28, 3, fill=GOLD2, opacity=0.9))
body.append(rect(SX0 - 14, ROOF + 2, SX1 - SX0 + 28, 8, fill=SAND3, opacity=0.55))
body.append(poly([(SX1 + 14, ROOF - 16), (SX1 + 84, ROOF + 12), (SX1 + 84, ROOF + 26), (SX1 + 14, ROOF + 2)], fill=SAND2))

# three roll-up doors, all shut; the centre one larger
DOORS = [(330, 150, 118), (530, 230, 150), (840, 150, 118)]  # x, width, height
for (dx, dw, dh) in DOORS:
    top = BASE - dh
    body.append(rect(dx - 8, top - 10, dw + 16, dh + 10, fill=SAND3))           # frame
    body.append(rect(dx, top, dw, dh, fill="url(#door)"))
    for k in range(1, int(dh / 9)):
        body.append(rect(dx, top + k * 9, dw, 1.6, fill=SAND3, opacity=0.55))   # slats
    body.append(rect(dx, top, dw, 6, fill=GOLD2, opacity=0.25))
    body.append(rect(dx, top, dw, dh, fill="url(#dots)", opacity=0.15))
# a small wall lamp above each door, unlit
for (dx, dw, dh) in DOORS:
    body.append(rect(dx + dw / 2 - 6, BASE - dh - 26, 12, 7, rx=2, fill=INK2))
# concrete apron in front
body.append(poly([(SX0 - 60, BASE), (SX1 + 90, BASE - 4), (SX1 + 240, 640), (SX0 - 220, 640)], fill="url(#apron)"))
body.append(rect(SX0 - 30, BASE - 2, SX1 - SX0 + 120, 5, fill=SAND3, opacity=0.5))   # wall shadow line
for k in range(1, 4):
    y = BASE + k * 24
    body.append(rect(SX0 - 60 - k * 50, y, SX1 - SX0 + 150 + k * 90, 1.4, fill=SAND3, opacity=0.25))

# two soldiers in dress uniform at attention, unarmed, beside the centre door
for sx in (790, 812):
    body.append(ellipse(sx, BASE + 26, 10, 2.5, fill=INK, opacity=0.35))
    body.append(figure(sx, BASE + 26, 70, facing=-1,
                       pose=Pose(back_arm=(-2, 2), front_arm=(2, 2), back_leg=(-2, 0), front_leg=(2, 0)),
                       look=Look(skin=R.choice(["#c98e6b", "#a86f4c", "#e0a982"]), top=ARMY, bottom=ARMY,
                                 hair=INK, hair_style="cap", accent=GOLD)))

# ---------------- witnesses, seen from behind (custom back-view silhouettes)
SKINS = ["#f1c7a5", "#e0a982", "#c98e6b", "#a86f4c", "#7d4f35"]
COATS = [INK2, "#2f3a33", "#3a3340", "#2a3446", "#45403a", "#313b4a", "#3d3530"]
HAIRS = ["#1e1512", "#3b2a20", "#8e8a86", "#d8d2c8", "#5a4030", "#2a201a"]


def back_view(x, feet_y, h, coat, hair, style="short", skin=None, rim=0.0, wide=1.0, legs=True, tilt=0):
    """A standing person seen from behind: rounded shoulders, coat, back of the head; rim light on the left."""
    s = h / 100.0
    hw = 15 * wide
    skin = skin or SKINS[2]
    kids = []
    if legs:
        kids += [rect(-8.5, -40, 7, 40, fill=INK, rx=2), rect(1.5, -40, 7, 40, fill=INK, rx=2)]
    # coat: rounded shoulders tapering to the hem
    kids.append(path(f"M{-hw + 1},-34 L{-hw - 1.5},-66 Q{-hw - 1},-79 {-hw + 7},-81 Q-3,-83.5 0,-83.5 "
                     f"Q3,-83.5 {hw - 7},-81 Q{hw + 1},-79 {hw + 1.5},-66 L{hw - 1},-34 Z", fill=coat))
    # arm creases
    kids.append(path(f"M{-hw + 4},-72 L{-hw + 3},-42", stroke=INK, stroke_width=1.1, opacity=0.35))
    kids.append(path(f"M{hw - 4},-72 L{hw - 3},-42", stroke=INK, stroke_width=1.1, opacity=0.35))
    # collar and neck
    kids.append(path("M-6,-83 Q0,-79 6,-83 L4.5,-88 L-4.5,-88 Z", fill=skin))
    kids.append(path("M-8,-82.5 Q0,-77 8,-82.5", stroke=INK, stroke_width=1.4, fill="none", opacity=0.45))
    # ears + head
    kids.append(ellipse(-8.2, -94, 1.8, 2.8, fill=skin))
    kids.append(ellipse(8.2, -94, 1.8, 2.8, fill=skin))
    kids.append(ellipse(0, -95.5, 8.2, 9.8, fill=hair))
    if style == "long":
        kids.append(path("M-8.2,-97 Q-9.5,-84 -7,-77 Q0,-74.5 7,-77 Q9.5,-84 8.2,-97 Z", fill=hair))
    elif style == "cap":
        kids.append(path("M-8.6,-96.5 Q-8.6,-107.5 0,-107.5 Q8.6,-107.5 8.6,-96.5 Z", fill=OLIVE2))
        kids.append(rect(-8.8, -97.5, 17.6, 2.4, fill=OLIVE, rx=1))
    elif style == "bun":
        kids.append(circle(0, -105, 4.2, fill=hair))
    elif style == "bald":
        kids.append(ellipse(0, -99, 7.6, 7, fill=skin))
        kids.append(path("M-8.2,-95 Q0,-88 8.2,-95 L8,-91 Q0,-84 -8,-91 Z", fill=hair))
    if rim:
        kids.append(path(f"M{-hw - 1},-68 Q{-hw - 1.4},-76 {-hw + 6},-80.5", stroke=GOLD2, stroke_width=1.5,
                         fill="none", opacity=rim))
        kids.append(path("M-7.6,-99 A8.2 9.8 0 0 1 1,-105.2", stroke=GOLD2, stroke_width=1.3, fill="none",
                         opacity=rim))
    return group(kids, transform=f"translate({x:.1f} {feet_y:.1f}) rotate({tilt}) scale({s:.3f})")


# chain-link fence enclosing the apron (an "enclosed outside area")
FENCE_Y = HORIZON + 6
for k in range(0, 23):
    fx = 40 + k * 52
    if SX0 - 30 < fx < SX1 + 90:
        continue
    body.append(rect(fx, FENCE_Y - 70, 3, 74, fill=SLATE2))
body.append(rect(0, FENCE_Y - 70, SX0 - 30, 2, fill=SLATE2))
body.append(rect(SX1 + 90, FENCE_Y - 64, 1200, 2, fill=SLATE2))
for (a, b) in ((0, SX0 - 30), (SX1 + 90, 1200)):
    for x0 in range(a, b, 9):
        body.append(path(f"M{x0},{FENCE_Y - 68} L{x0 + 9},{FENCE_Y}", stroke=SLATE2, stroke_width=0.6, opacity=0.45))
        body.append(path(f"M{x0 + 9},{FENCE_Y - 68} L{x0},{FENCE_Y}", stroke=SLATE2, stroke_width=0.6, opacity=0.45))

# a band of pale daylight across the apron, and the rail's shadow
body.append(poly([(SX0 - 120, 585), (SX1 + 170, 580), (SX1 + 230, 615), (SX0 - 200, 620)], fill="#fffaf0", opacity=0.22))

RAIL_Y = 680
# second (rear) row: partly hidden heads and shoulders, slightly smaller
x = 150
while x < 1080:
    h = R.uniform(100, 112)
    body.append(back_view(x, RAIL_Y - 4, h, R.choice(COATS[1:]), R.choice(HAIRS),
                          style=R.choice(["short", "long", "cap", "bun", "bald"]), skin=R.choice(SKINS),
                          rim=0.35, wide=R.uniform(0.9, 1.1), legs=True))
    x += R.uniform(70, 120)
# front row, in loose small groups (families standing close), not a lineup
groups = [(95, 2), (255, 3), (470, 2), (640, 4), (905, 3), (1110, 2)]
for (gx, n) in groups:
    for j in range(n):
        x = gx + j * R.uniform(34, 42)
        h = R.uniform(112, 130)
        body.append(ellipse(x, RAIL_Y + 8, 20, 4, fill=INK, opacity=0.35))
        body.append(back_view(x, RAIL_Y + 8, h, R.choice(COATS), R.choice(HAIRS),
                              style=R.choice(["short", "short", "long", "cap", "bun", "bald"]),
                              skin=R.choice(SKINS), rim=0.6, wide=R.uniform(0.95, 1.15),
                              tilt=R.uniform(-2.5, 2.5)))
# the rail itself, in front of the rows
body.append(rect(0, RAIL_Y - 56, 1200, 6, fill=INK2))
body.append(rect(0, RAIL_Y - 57, 1200, 1.6, fill=GOLD2, opacity=0.6))
body.append(rect(0, RAIL_Y - 24, 1200, 4, fill=INK2))
for px in range(30, 1200, 150):
    body.append(rect(px, RAIL_Y - 56, 6, 68, fill=INK2))
body.append(rect(0, RAIL_Y + 12, 1200, 900 - RAIL_Y - 12, fill=INK2, opacity=0.5))
body.append(rect(0, RAIL_Y + 12, 1200, 900 - RAIL_Y - 12, fill="url(#dots)", opacity=0.12))
body.append(poly([(260, RAIL_Y + 12), (940, RAIL_Y + 12), (1040, 900), (160, 900)], fill="#fffaf0", opacity=0.03))

# ---------------- foreground: three large cropped silhouettes (over-the-shoulder framing)
FG = [(120, 1230, 600, "#161c26", HAIRS[1], "long", 1.12, -3),
      (1095, 1210, 560, "#1b2230", "#2a201a", "cap", 1.2, 2),
      (880, 1285, 520, "#1d222b", "#4a3a2e", "bun", 1.05, -1)]
for (fx, fy, fh, coat, hair, style, wide, tilt) in FG:
    body.append(back_view(fx, fy, fh, coat, hair, style=style, skin="#5d4436", rim=0.85, wide=wide,
                          legs=False, tilt=tilt))

body.append(rect(0, 780, 1200, 120, fill="url(#fg)", opacity=0.6))
body.append(grain_overlay(opacity=0.3))

title = "Thirteen lights: the Army executes the Fort Hood gunman"
desc = ("Graphic poster editorial illustration. Seen from behind, over the shoulders of large dark foreground "
        "silhouettes, a quiet row of witnesses, survivors and victims' families drawn as generic figures, stands "
        "at a dark rail facing a long, low, sand-coloured vehicle shed on a Texas army base, its three roll-up "
        "garage doors closed. Two small soldiers in dark dress uniform stand at attention beside the centre door. "
        "Above, under a vast slate-blue sky fading to pale bone at the horizon, thirteen soft gold discs of light "
        "arc across the sky. The discs are symbolic, one for each of the 13 people killed in the 2009 Fort Hood "
        "shooting. The scene represents the U.S. Army's execution of former Army Maj. Nidal Hasan by firing squad "
        "at Fort Hood on Dec. 5, 2026, the first U.S. military execution since 1961, watched by about 55 witnesses. "
        "Hasan and the execution itself are not shown; the building is not a portrait of the real one.")
save(document(defs, body, title, desc), OUT)
