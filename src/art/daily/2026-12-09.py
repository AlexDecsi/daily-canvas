"""Daily artwork, 2026-12-09: the Federal Reserve raises interest rates and signals more hikes in 2027.

Visual idea: one more step up. From low behind the silhouetted press, Fed chair Kevin Warsh speaks at a lectern at
the foot of a monumental marble staircase that climbs up and to the right; the newest solid step glows vermilion
(the quarter-point hike) and faint dashed outline steps continue above it (the projected 2027 hikes).

Verified (brief): on Dec. 9 the Fed raised its rate a quarter point to 4%-4.25% in a unanimous vote, its second hike
this year; Warsh explained it at a press conference; projections show most officials expect two or three more hikes
by the end of 2027 (CBS News, The Guardian, BBC News). Drawn: Warsh as a restrained caricature from documented traits
(tall, lean, graying dark hair, dark suit and tie) speaking at a lectern; generic press in silhouette. Symbolic and
clearly illustrative: the staircase, the glowing step and the dashed future steps. Not drawn: Trump, any text,
numbers, logos, seals, flags or quotes.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-09"
R = rng(20261209)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: plum-charcoal hall, ivory marble, warm stone, brass light; vermilion is the accent (the new step)
INK, PLUM, PLUM2, MAUVE = "#140d1c", "#2b1a35", "#432848", "#6b3f5e"
IVORY, STONE, STONE2, STONE3 = "#f3e9d6", "#dccbb0", "#b9a487", "#8e7a63"
BRASS, BRASS2 = "#d9a54a", "#f3cf86"
VERM, VERM2 = "#ff4a2b", "#ff9a6a"

FLOOR = 700
SX0, SY0, SW, SH = 420, FLOOR - 66, 92, 66   # first step: left x, top y; step width and rise
DX, DY = 34, -24                               # depth of each tread (oblique, going back-right)
SOLID, GHOST = 6, 2

defs = [
    grain_filter(strength=0.5),
    linear("wall", [(0, INK), (0.45, PLUM), (1, PLUM2)]),
    linear("floor", [(0, MAUVE), (0.25, PLUM2), (1, INK)]),
    linear("riser", [(0, STONE), (1, STONE2)]),
    linear("side", [(0, STONE3), (1, "#5e4c44")]),
    linear("hot", [(0, VERM2), (1, VERM)]),
    linear("cone", [(0, IVORY, 0.55), (1, IVORY, 0)]),
    radial("glow", [(0, VERM2, 0.75), (0.4, VERM, 0.3), (1, VERM, 0)]),
    radial("pool", [(0, IVORY, 0.45), (1, IVORY, 0)]),
    linear("lectern", [(0, "#4a2d45"), (1, "#24152a")]),
    halftone("dots", MAUVE, dot=1.4, spacing=9, angle=30),
    halftone("bdots", BRASS, dot=1.1, spacing=8, angle=60),
    blur("soft", 12),
    blur("softer", 28),
]
body = [rect(0, 0, 1200, 900, fill="url(#wall)"), rect(0, 0, 1200, FLOOR, fill="url(#dots)", opacity=0.35)]

# stripped-classical marble pilasters along the back wall, fading into the dark
for i, px in enumerate([40, 170, 300]):
    body.append(rect(px, 60, 70, FLOOR - 60, fill=STONE3, opacity=0.18 + 0.05 * i))
    body.append(rect(px - 8, 52, 86, 14, fill=STONE3, opacity=0.22 + 0.05 * i))
    body.append(rect(px + 10, 66, 6, FLOOR - 66, fill=IVORY, opacity=0.06))

# floor
body.append(rect(0, FLOOR, 1200, 200, fill="url(#floor)"))
for k in range(1, 7):
    y = FLOOR + k * k * 5.5
    body.append(path(f"M0,{y:.0f} L1200,{y:.0f}", stroke=INK, stroke_width=1.2, opacity=0.35))

# ---------------- the staircase (each step a block down to the floor; tread top, riser front, side face)
def step_block(i, ghost=False):
    x = SX0 + i * SW
    top = SY0 - i * SH
    parts = []
    if ghost:
        dash = dict(fill="none", stroke=VERM2, stroke_width=3, stroke_dasharray="10 8", opacity=0.75 - 0.2 * (i - SOLID))
        parts.append(path(f"M{x},{top} L{x + SW},{top} L{x + SW},{top + SH} L{x},{top + SH} Z", **dash))
        parts.append(path(f"M{x},{top} L{x + DX},{top + DY} L{x + SW + DX},{top + DY} L{x + SW},{top}", **dash))
        parts.append(path(f"M{x + SW + DX},{top + DY} L{x + SW + DX},{top + SH + DY} L{x + SW},{top + SH}", **dash))
        return parts
    hot = i == SOLID - 1
    # side face (right) running down to the floor
    parts.append(poly([(x + SW, top), (x + SW + DX, top + DY), (x + SW + DX, FLOOR + DY), (x + SW, FLOOR)],
                      fill="url(#side)"))
    # riser (front) down to the floor
    parts.append(rect(x, top, SW, FLOOR - top, fill="url(#hot)" if hot else "url(#riser)"))
    # tread (top face)
    parts.append(poly([(x, top), (x + DX, top + DY), (x + SW + DX, top + DY), (x + SW, top)],
                      fill=VERM2 if hot else IVORY))
    # lip shadow and marble veins
    parts.append(rect(x, top, SW, 7, fill=INK, opacity=0.18))
    if not hot:
        for _ in range(2):
            vy = R.uniform(top + 20, min(FLOOR - 10, top + 220))
            parts.append(path(f"M{x + 6},{vy:.0f} q{R.uniform(20, 40):.0f},{R.uniform(-12, 12):.0f} "
                              f"{SW - 12},{R.uniform(-8, 8):.0f}", stroke=STONE3, stroke_width=1.2, fill="none",
                              opacity=0.5))
    return parts


# shadow the staircase throws onto the floor, long, toward the lower left (light from upper right)
body.append(poly([(SX0, FLOOR), (SX0 + SOLID * SW + DX, FLOOR + DY), (SX0 + SOLID * SW - 520, 900), (SX0 - 420, 900)],
                 fill=INK, opacity=0.35))
# glow behind the hot step
hx, hy = SX0 + (SOLID - 1) * SW + SW / 2, SY0 - (SOLID - 1) * SH
body.append(ellipse(hx, hy, 260, 230, fill="url(#glow)"))
for i in range(SOLID + GHOST):   # left to right: each higher step hides the side of the one below, like real stairs
    body += step_block(i, ghost=i >= SOLID)
# rim of light on the hot step's tread
body.append(path(f"M{hx - SW / 2},{hy} L{hx + SW / 2},{hy}", stroke=IVORY, stroke_width=3, opacity=0.9))
# warm light the hot step throws onto the step below it and onto the floor (a red reflection)
body.append(rect(hx - SW / 2 - SW, SY0 - (SOLID - 2) * SH, SW, FLOOR - (SY0 - (SOLID - 2) * SH), fill=VERM,
                 opacity=0.13))
body.append(poly([(hx - SW / 2, FLOOR), (hx + SW / 2, FLOOR), (hx + SW / 2 + 40, 900), (hx - SW / 2 - 60, 900)],
                 fill=VERM, opacity=0.28, filter="url(#soft)"))
body.append(ellipse(hx, FLOOR + 14, 150, 22, fill="url(#glow)", opacity=0.8))

# ---------------- spotlight cone onto the lectern
LX = 250
body.append(poly([(LX - 40, 0), (LX + 40, 0), (LX + 210, FLOOR + 30), (LX - 200, FLOOR + 30)], fill="url(#cone)",
                 opacity=0.55))
body.append(ellipse(LX, FLOOR + 22, 230, 34, fill="url(#pool)"))

# ---------------- Warsh at the lectern, facing right toward the steps, speaking with an open hand
warsh = figure(LX - 6, FLOOR, 350, facing=1,
               pose=Pose(back_arm=(48, 55), front_arm=(72, 38), back_leg=(-3, 0), front_leg=(3, 0), head_tilt=-4),
               look=Look(skin="#e2b597", top="#1b2233", bottom="#1b2233", shoes="#0c0d12", hair="#45403e",
                         hair_style="short", accent="#7a2b3a", long_tie=True, face="speak", build=0.92))
body.append(warsh)
# lectern in front of him (dark plum with a brass edge), with a slim microphone
LT = FLOOR - 178   # lectern top
body.append(path(f"M{LX - 60},{LT} L{LX + 84},{LT} L{LX + 70},{FLOOR} L{LX - 46},{FLOOR} Z", fill="url(#lectern)"))
body.append(path(f"M{LX + 84},{LT} L{LX + 70},{FLOOR}", stroke=VERM2, stroke_width=3, opacity=0.6))  # warm rim from the step
body.append(rect(LX - 62, FLOOR - 10, 148, 30, rx=2, fill="#24152a"))
body.append(rect(LX - 62, FLOOR - 10, 148, 2, fill=BRASS, opacity=0.6))
body.append(rect(LX - 70, LT - 12, 164, 15, rx=3, fill="#3a2238"))
body.append(rect(LX - 70, LT - 12, 164, 3, fill=BRASS2, opacity=0.9))
body.append(rect(LX - 30, LT + 36, 76, 106, fill="url(#bdots)", opacity=0.45))
body.append(path(f"M{LX + 62},{LT - 10} Q{LX + 66},{LT - 44} {LX + 88},{LT - 58}", stroke="#111",
                 stroke_width=3, fill="none"))
body.append(ellipse(LX + 91, LT - 60, 7, 4.5, fill="#222"))

# ---------------- press in the foreground: silhouettes from behind, rim-lit, some cameras raised
def press(x, y, s, camera=False, flash=False, lean=0):
    p = []
    # shoulders and head
    p.append(path(f"M{-70},{120} Q{-66},{20} {-28},{8} L{28},{8} Q{66},{20} {70},{120} Z", fill=INK))
    p.append(ellipse(0, -22, 26, 31, fill=INK))
    p.append(path(f"M-22,-40 Q0,-60 24,-38", stroke=BRASS, stroke_width=2.5, fill="none", opacity=0.8))  # rim light
    p.append(path(f"M30,12 Q60,24 66,70", stroke=BRASS, stroke_width=2, fill="none", opacity=0.55))
    if camera:
        p.append(path("M40,70 L60,-30", stroke=INK, stroke_width=20, stroke_linecap="round"))  # raised arm
        p.append(rect(34, -78, 64, 42, rx=6, fill="#1d1622"))
        p.append(circle(58, -57, 15, fill="#0b0810", stroke=BRASS, stroke_width=2))
        p.append(circle(58, -57, 6, fill=MAUVE, opacity=0.8))
        if flash:
            p.append(rect(80, -88, 14, 10, rx=2, fill=IVORY))
            p.append(circle(87, -83, 70, fill=IVORY, opacity=0.35, filter="url(#softer)"))
            p.append(path("M87,-120 L87,-46 M50,-83 L124,-83", stroke=IVORY, stroke_width=2, opacity=0.6))
    return group(p, transform=f"translate({x} {y}) scale({s}) rotate({lean})")


# a farther row of seated press, smaller and lit faintly by the stage
for k, mx in enumerate(range(330, 1200, 96)):
    my = 772 + (k % 2) * 6
    body.append(ellipse(mx, my, 17, 20, fill="#2a1b2c"))
    body.append(path(f"M{mx - 44},{my + 64} Q{mx - 40},{my + 20} {mx - 14},{my + 14} L{mx + 14},{my + 14} "
                     f"Q{mx + 40},{my + 20} {mx + 44},{my + 64} Z", fill="#2a1b2c"))
    body.append(path(f"M{mx - 13},{my - 12} Q{mx},{my - 24} {mx + 14},{my - 12}", stroke=MAUVE, stroke_width=2,
                     fill="none", opacity=0.9))
    if k in (2, 6):   # a notebook or recorder held up
        body.append(rect(mx + 14, my - 30, 16, 22, rx=2, fill="#3d2840"))
body.append(press(1000, 830, 1.05, camera=True, lean=-6))
body.append(press(760, 850, 1.25, camera=False, lean=3))
body.append(press(540, 820, 1.0, camera=True, flash=True, lean=-10))
body.append(press(120, 860, 1.35, camera=False, lean=-4))
body.append(press(1180, 880, 1.4, camera=False, lean=8))
# a dark vignette across the bottom keeps the press as framing
body.append(rect(0, 780, 1200, 120, fill=INK, opacity=0.25))

body.append(grain_overlay(opacity=0.32))

TITLE = "The Fed raises rates and signals more to come"
DESC = ("Editorial illustration. Federal Reserve chair Kevin Warsh, in a dark suit, speaks at a lectern under a "
        "spotlight, at the foot of a giant marble staircase that climbs up to the right. The newest step glows "
        "red-orange, standing for the quarter-point rate hike on Dec. 9, 2026, and two dashed outline steps above it "
        "stand for the further hikes officials project for 2027. Silhouetted reporters and photographers with "
        "raised cameras fill the foreground. The staircase is symbolic.")

save(document(defs, body, TITLE, DESC), OUT)
