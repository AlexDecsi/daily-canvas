"""Daily artwork, 2026-12-02: Supreme Court hears arguments on state AR-15-style rifle bans.

Visual idea: a court weighing it, split down the middle. Low on the plaza we look up at the white west front of
the Supreme Court; above the pediment a colossal, obviously symbolic balance hangs from the sky, its beam dead
level (no ruling yet): one pan carries a dark semiautomatic-rifle silhouette, the other a tall stack of law papers
(the state bans). The sky itself is split behind the hanging chain, warm rose on one side and cold steel blue on
the other, for a closely divided bench. On the sidewalk demonstrators who support the bans hold up blank placards,
press cameras face the steps, and two small attorneys climb toward the bronze doors.

Verified (brief): Dec. 2, more than two hours of arguments over Connecticut's and Cook County/Illinois's bans on
AR-15s and similar rifles; lower courts had upheld them; the justices appeared divided (CBS; ABC said a
conservative majority appeared likely to strike them); demonstrators backing the bans rallied outside (ABC).
Drawn: the court's west front (wide steps, flanking seated statues on plinths, double-row portico, frieze band,
pediment), lamp standards; a generic rifle silhouette and blank paper stack on a symbolic scale; generic
demonstrators with blank placards; generic press. Not drawn: justices or likenesses, any text or slogans,
crowd size beyond a handful, any ruling or outcome (the beam is level).
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-02"
R = rng(20261202)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: rose/crimson (left sky), steel blue (right sky), warm marble, charcoal ink, brass accent
ROSE, ROSE2, CRIMSON = "#f2a28f", "#d9614f", "#8e2a35"
STEEL, STEEL2, STEEL3 = "#9fb8d0", "#4f7398", "#22395a"
MARBLE, MARBLE2, MARBLE3, MARBLE4 = "#fbf5ec", "#e6dccd", "#c4b6a4", "#8d7f73"
BRASS, BRASS2 = "#e8b54a", "#a8761f"
INK, INK2 = "#1a1620", "#2c2733"
PAPER = "#fffaf0"

CX = 600
SPLIT = CX  # sky split line

defs = [
    grain_filter(strength=0.5),
    linear("skyL", [(0, CRIMSON), (0.55, ROSE2), (1, ROSE)]),
    linear("skyR", [(0, STEEL3), (0.55, STEEL2), (1, STEEL)]),
    radial("halo", [(0, PAPER, 0.75), (0.45, PAPER, 0.25), (1, PAPER, 0)]),
    linear("column", [(0, MARBLE), (0.6, MARBLE2), (1, MARBLE3)], x2=1, y2=0),
    linear("portico", [(0, INK), (1, "#4a3f45")]),
    linear("beam", [(0, PAPER, 0.38), (1, PAPER, 0)]),
    linear("brass", [(0, "#ffd982"), (0.5, BRASS), (1, BRASS2)]),
    linear("plaza", [(0, MARBLE3), (1, "#6f6470")]),
    halftone("dotsL", PAPER, dot=1.6, spacing=10, angle=30),
    halftone("dotsR", PAPER, dot=1.6, spacing=10, angle=-30),
]
body = []

# ---------------- sky, split down the middle
body.append(rect(0, 0, SPLIT, 900, fill="url(#skyL)"))
body.append(rect(SPLIT, 0, 1200 - SPLIT, 900, fill="url(#skyR)"))
body.append(rect(0, 0, SPLIT, 520, fill="url(#dotsL)", opacity=0.10))
body.append(rect(SPLIT, 0, 1200 - SPLIT, 520, fill="url(#dotsR)", opacity=0.10))
# huge concentric halo behind the scale
body.append(circle(CX, 150, 420, fill="url(#halo)", opacity=0.8))
for r_, op in ((330, 0.10), (250, 0.12), (170, 0.14)):
    body.append(circle(CX, 150, r_, fill="none", stroke=PAPER, stroke_width=2, opacity=op))

# ---------------- the symbolic balance, hanging from above the frame
PIV = (CX, 92)
BEAM_Y = 110
LX, RX = 250, 950
PAN_Y = 268
body.append(rect(CX - 3, -10, 6, PIV[1] + 10, fill=INK2))                   # hanging rod
body.append(path(f"M{CX - 26},{BEAM_Y} L{CX},{PIV[1] - 22} L{CX + 26},{BEAM_Y} Z", fill="url(#brass)"))
body.append(circle(CX, PIV[1] - 6, 12, fill="url(#brass)", stroke=BRASS2, stroke_width=2))
# the level beam
body.append(rect(LX - 10, BEAM_Y - 7, RX - LX + 20, 14, rx=7, fill="url(#brass)"))
body.append(rect(LX - 10, BEAM_Y - 7, RX - LX + 20, 3, rx=2, fill="#fff0c2", opacity=0.7))
# pointer straight down = level
body.append(poly([(CX - 7, BEAM_Y + 5), (CX + 7, BEAM_Y + 5), (CX, BEAM_Y + 52)], fill=BRASS2))
for ex in (LX, RX):
    body.append(circle(ex, BEAM_Y, 12, fill="url(#brass)", stroke=BRASS2, stroke_width=2))
    # three chains to the pan
    for dx in (-78, 0, 78):
        body.append(path(f"M{ex},{BEAM_Y + 8} L{ex + dx},{PAN_Y}", stroke=INK2, stroke_width=2.2, fill="none",
                         stroke_dasharray="6 3"))


def pan(cx):
    return [
        path(f"M{cx - 92},{PAN_Y} Q{cx},{PAN_Y + 62} {cx + 92},{PAN_Y} Z", fill="url(#brass)", stroke=BRASS2,
             stroke_width=2),
        ellipse(cx, PAN_Y, 92, 10, fill=BRASS2),
        ellipse(cx, PAN_Y - 1, 86, 7, fill="#ffd982", opacity=0.6),
    ]


def rifle(x, y, k=1.0, color=INK):
    """Generic semiautomatic-rifle silhouette, muzzle to the right, (x, y) at the bottom of the stock."""
    pts = [(0, 0), (6, -20), (40, -26), (62, -30), (150, -32), (205, -32), (205, -26), (238, -26), (238, -22),
           (150, -20), (132, -20), (128, -2), (116, -2), (112, -18), (96, -18), (92, 4), (78, 4), (80, -18),
           (56, -18), (30, -8), (20, 0)]
    out = [poly([(x + px * k, y + py * k) for px, py in pts], fill=color)]
    out.append(rect(x + 92 * k, y - 42 * k, 46 * k, 10 * k, rx=2, fill=color))            # optic rail/carry
    out.append(rect(x + 150 * k, y - 38 * k, 4 * k, 8 * k, fill=color))                    # front sight
    return out


# left pan: rifle silhouette lying across it
body += rifle(LX - 112, PAN_Y - 6, k=0.95)
body += pan(LX)
# right pan: a tall stack of blank law papers
for i in range(14):
    off = R.uniform(-6, 6)
    w = 118 + R.uniform(-6, 6)
    y = PAN_Y - 8 - i * 7
    body.append(rect(RX - w / 2 + off, y, w, 7, fill=PAPER if i % 2 else "#efe6d6", stroke=MARBLE3,
                     stroke_width=0.8))
body.append(path(f"M{RX - 50},{PAN_Y - 112} q20,-10 44,-2 t48,0", fill="none", stroke=MARBLE3, stroke_width=1.2))
body += pan(RX)

# ---------------- distant city rooftops either side (Capitol Hill rowhouse tones)
for side, col in ((0, "#7b3a43"), (1, "#2f4b6c")):
    x0, x1 = (0, 300) if side == 0 else (900, 1200)
    x = x0
    while x < x1:
        w = R.uniform(40, 80)
        h = R.uniform(60, 120)
        body.append(rect(x, 640 - h, w, h + 120, fill=col, opacity=0.85))
        for wy in range(int(640 - h + 14), 640, 22):
            body.append(rect(x + 8, wy, 8, 10, fill=PAPER, opacity=0.18))
        x += w + R.uniform(2, 8)


# ---------------- the Supreme Court west front
L, Rr = 340, 860
PED_TOP, PED_BASE = 330, 420
COL_TOP, COL_BOT = 486, 650
court = []
# side wings
court.append(rect(250, 470, 100, 200, fill=MARBLE3))
court.append(rect(850, 470, 100, 200, fill=MARBLE4))
for k in range(3):
    court.append(rect(272, 500 + k * 52, 56, 30, fill=INK2, opacity=0.55))
    court.append(rect(872, 500 + k * 52, 56, 30, fill=INK2, opacity=0.65))
# pediment
court.append(poly([(L - 24, PED_BASE), (Rr + 24, PED_BASE), (CX, PED_TOP)], fill=MARBLE))
court.append(poly([(L + 22, PED_BASE - 8), (Rr - 22, PED_BASE - 8), (CX, PED_TOP + 18)], fill=MARBLE2))
for k in range(11):
    x = L + 50 + k * 42
    h = 58 - abs(x - CX) * 0.22
    if h > 8:
        court.append(ellipse(x, PED_BASE - 8 - h / 2, 11, h / 2, fill=MARBLE3, opacity=0.85))
court.append(rect(L - 30, PED_BASE, Rr - L + 60, 14, fill=MARBLE))
# frieze / architrave band (inscription not drawn)
court.append(rect(L - 18, PED_BASE + 14, Rr - L + 36, 42, fill=MARBLE2))
court.append(rect(L - 18, PED_BASE + 52, Rr - L + 36, 8, fill=MARBLE3))
court.append(rect(L - 18, PED_BASE + 60, Rr - L + 36, 6, fill=MARBLE))
# deep portico shadow and the bronze doors with a warm glow
court.append(rect(L, COL_TOP, Rr - L, COL_BOT - COL_TOP, fill="url(#portico)"))
court.append(rect(CX - 40, 540, 80, 110, fill="#3b2a2c"))
court.append(rect(CX - 34, 546, 68, 104, fill="#9a6a3a", opacity=0.85))
court.append(rect(CX - 1, 546, 2, 104, fill="#3b2a2c"))
court.append(poly([(CX - 34, 650), (CX + 34, 650), (CX + 120, 690), (CX - 120, 690)], fill=BRASS, opacity=0.18))
# back row of columns (darker), then the front row
n = 8
xs = [L + 26 + i * (Rr - L - 52) / (n - 1) for i in range(n)]
for x in xs:
    bx = x + 16
    court.append(rect(bx - 13, COL_TOP + 6, 26, COL_BOT - COL_TOP - 6, fill=MARBLE4, opacity=0.75))
for i, x in enumerate(xs):
    court.append(rect(x - 21, COL_TOP, 42, 10, fill=MARBLE))
    court.append(path(f"M{x - 25},{COL_TOP} Q{x},{COL_TOP - 12} {x + 25},{COL_TOP} Z", fill=MARBLE2))
    court.append(path(f"M{x - 16},{COL_TOP + 10} L{x + 16},{COL_TOP + 10} L{x + 18},{COL_BOT - 8} "
                      f"L{x - 18},{COL_BOT - 8} Z", fill="url(#column)"))
    for f in (-8, 0, 8):
        court.append(path(f"M{x + f},{COL_TOP + 14} L{x + f * 1.1},{COL_BOT - 12}", stroke=MARBLE3,
                          stroke_width=1.3, opacity=0.6))
    court.append(rect(x - 23, COL_BOT - 8, 46, 9, fill=MARBLE2))
    # cool rim light on the right edge of each column (steel side)
    court.append(rect(x + 13, COL_TOP + 12, 4, COL_BOT - COL_TOP - 22, fill=STEEL, opacity=0.35))
# stylobate and the wide steps
court.append(rect(L - 34, COL_BOT, Rr - L + 68, 12, fill=MARBLE))
for s in range(6):
    y = COL_BOT + 12 + s * 16
    w = Rr - L + 68 + s * 60
    court.append(rect(CX - w / 2, y, w, 16, fill=MARBLE2 if s % 2 else MARBLE))
    court.append(rect(CX - w / 2, y, w, 3, fill=MARBLE3, opacity=0.7))
STEP_BOT = COL_BOT + 12 + 6 * 16
# flanking plinths with seated statues (silhouettes)
for sx in (L - 120, Rr + 20):
    court.append(rect(sx, 640, 100, 104, fill=MARBLE2))
    court.append(rect(sx - 4, 632, 108, 10, fill=MARBLE))
    court.append(path(f"M{sx + 28},632 L{sx + 28},596 Q{sx + 50},560 {sx + 66},596 L{sx + 76},632 Z",
                      fill=MARBLE3))
    court.append(circle(sx + 50, 570, 12, fill=MARBLE3))
body += court

# light cone falling from the halo through the scale onto the bronze doors
body.append(poly([(CX - 30, 150), (CX + 30, 150), (CX + 150, 700), (CX - 150, 700)], fill="url(#beam)"))
# long cool shadows of the columns raking across the steps (light from the upper left)
for x in xs:
    body.append(poly([(x - 18, COL_BOT + 12), (x + 18, COL_BOT + 12), (x + 70, STEP_BOT), (x + 34, STEP_BOT)],
                     fill=STEEL3, opacity=0.16))

# lamp standards on the plaza
for lx in (215, 985):
    body.append(rect(lx - 4, 600, 8, 170, fill=INK2))
    body.append(rect(lx - 14, 764, 28, 10, fill=INK2))
    body.append(ellipse(lx, 596, 15, 19, fill=PAPER))
    body.append(circle(lx, 596, 34, fill="url(#halo)"))

# plaza
body.append(rect(0, STEP_BOT, 1200, 900 - STEP_BOT, fill="url(#plaza)"))
for k in range(6):
    y = STEP_BOT + 8 + k * k * 4
    body.append(rect(0, y, 1200, 1.5, fill=MARBLE, opacity=0.25))

# two small attorneys climbing the steps toward the doors
for ax, top, col in ((560, "#22222c", "#7a2230"), (628, "#2b3b55", BRASS)):
    stp = COL_BOT + 12 + 3 * 16
    body.append(figure(ax, stp, 58, facing=1 if ax < CX else -1,
                       pose=Pose(back_arm=(-18, 10), front_arm=(14, 20), back_leg=(-20, -10), front_leg=(28, -30)),
                       look=Look(top=top, bottom="#1d1d26", accent=col, skin=R.choice(["#c98e6b", "#8a5a3c"])),
                       hand_items={"back": group([rect(-6, 0, 12, 9, rx=1.5, fill=INK)])}))

# ---------------- foreground: demonstrators (left) and press (right), with long cast shadows
GROUND = 905


def placard(w=30, h=22):
    return group([rect(-1.2, -46, 2.4, 46, fill="#6b4b2b"),
                  rect(-w / 2, -46 - h, w, h, fill=PAPER, stroke=INK, stroke_width=1)])


demo = [
    (60, 210, "#c03a3a", "#2b2b38", "#e2b48f", "long", "#3a2519", True),
    (150, 236, "#3f5f8a", "#2a2a34", "#8a5a3c", "short", "#140d09", False),
    (250, 198, "#e0a43c", "#3b2f2a", "#c98e6b", "bun", "#5a3a22", True),
    (330, 172, "#6b2e5e", "#26262e", "#5e3b2a", "cap", "#1f2a3a", False),
]
shadows, people = [], []
for (x, h, top, bot, skin, hair, hc, skirt) in demo:
    shadows.append(poly([(x - 18, GROUND - 4), (x + 18, GROUND - 4), (x + 18 + h * 0.9, GROUND - 40),
                         (x - 4 + h * 0.9, GROUND - 46)], fill=INK, opacity=0.18))
    people.append(figure(x, GROUND, h, facing=1,
                         pose=Pose(back_arm=(-10, 10), front_arm=(168, 6), lean=-3, head_tilt=-12),
                         look=Look(top=top, bottom=bot, skin=skin, hair=hc, hair_style=hair, skirt=skirt,
                                   coat=not skirt, accent=PAPER if top == "#3f5f8a" else None),
                         hand_items={"front": placard()}))

# press: tripod TV camera and two photographers on the right
press = [
    (1020, 220, "#2d3140", "#22222a", "#c98e6b", "short", "#2a1d18"),
    (1130, 240, "#5a6b4a", "#2b2b38", "#8a5a3c", "cap", "#202020"),
]
cam = group([rect(4, -10, 22, 14, rx=2, fill=INK), circle(28, -3, 6, fill=INK2), circle(28, -3, 3, fill=STEEL)])
for (x, h, top, bot, skin, hair, hc) in press:
    shadows.append(poly([(x - 18, GROUND - 4), (x + 18, GROUND - 4), (x + 18 + h * 0.6, GROUND - 34),
                         (x - 4 + h * 0.6, GROUND - 40)], fill=INK, opacity=0.18))
    people.append(figure(x, GROUND, h, facing=-1,
                         pose=Pose(back_arm=(70, 60), front_arm=(85, 55), head_tilt=-6),
                         look=Look(top=top, bottom=bot, skin=skin, hair=hc, hair_style=hair, coat=True),
                         hand_items={"front": cam}))
# tripod TV camera between them
TX, TY = 905, 905
tripod = [path(f"M{TX},{TY - 150} L{TX - 46},{TY}", stroke=INK, stroke_width=5),
          path(f"M{TX},{TY - 150} L{TX + 40},{TY}", stroke=INK, stroke_width=5),
          path(f"M{TX},{TY - 150} L{TX + 4},{TY}", stroke=INK, stroke_width=4),
          rect(TX - 50, TY - 196, 86, 46, rx=6, fill=INK2),
          rect(TX - 78, TY - 186, 30, 26, rx=4, fill=INK),
          circle(TX - 80, TY - 173, 11, fill=STEEL3, stroke=INK, stroke_width=3),
          rect(TX - 30, TY - 206, 40, 10, rx=3, fill=INK)]
body += shadows + tripod + people

# soft warm/cool wash meeting at the split and final grain
body.append(rect(0, 0, SPLIT, 900, fill=ROSE, opacity=0.05))
body.append(rect(SPLIT, 0, 1200 - SPLIT, 900, fill=STEEL, opacity=0.05))
body.append(grain_overlay(opacity=0.3))

title = "Weighing the rifle bans: the Supreme Court hears AR-15 arguments"
desc = ("Graphic poster editorial illustration. From low on the plaza we look up at the white marble west front of "
        "the U.S. Supreme Court, with its wide steps, columned portico, pediment and seated statues on plinths. "
        "Above it hangs a giant symbolic balance with a perfectly level beam: one pan holds a dark silhouette of a "
        "semiautomatic rifle, the other a tall stack of blank papers standing for state laws. The sky behind is "
        "split, warm rose on the left and steel blue on the right, suggesting a divided court. In the foreground a "
        "few demonstrators hold up blank placards and press photographers and a TV camera face the steps, where "
        "two small attorneys climb toward the doors. It represents the Dec. 2, 2026 oral arguments over "
        "Connecticut's and Cook County, Illinois's bans on AR-15-style rifles; no ruling has been issued. "
        "No justices are depicted.")
save(document(defs, body, title, desc), OUT)
