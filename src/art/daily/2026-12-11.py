"""Daily artwork, 2026-12-11: the Senate passes the stopgap funding bill, averting a government shutdown.

Visual idea: beating the clock. A low-angle view from the floor of the Senate well: senators raise their hands to
vote toward the marble dais, and the wall behind the dais becomes a giant, plainly symbolic clock face whose hands
sit in the evening, well short of the midnight deadline.

Verified (brief): on Friday night, Dec. 11, the Senate gave final passage to the House-passed stopgap bill 82-14,
hours before funding ran out at midnight (NBC News, CBS News, ABC News). Senators are generic and unidentified.
Symbolic and clearly illustrative: the giant clock. Not drawn: any text, numbers, named senators, Trump, a signing.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure, SKIN, HAIR  # noqa: E402

DATE = "2026-12-11"
R = rng(20261211)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: plum night, mauve, Capitol cream marble, mahogany; accent: jade light
PLUM, PLUM2, MAUVE, MAUVE2 = "#1c0d24", "#2e1638", "#5a2f5e", "#8a4f82"
CREAM, CREAM2, CREAM3 = "#f6ead0", "#e3cfa6", "#b89c74"
MAHOG, MAHOG2 = "#6b2c1c", "#3e170f"
JADE, JADE2, MINT = "#25b98a", "#6fe3b9", "#d6fff0"

CX, CY, CR = 600, 300, 250   # the clock

defs = [
    grain_filter(strength=0.5),
    linear("wall", [(0, PLUM2), (1, MAUVE)]),
    radial("glow", [(0, MINT, 0.85), (0.45, JADE2, 0.35), (1, JADE, 0)]),
    radial("face", [(0, "#fffaf0"), (0.8, CREAM), (1, CREAM2)]),
    linear("beam", [(0, MINT, 0.55), (0.6, JADE2, 0.18), (1, JADE, 0)]),
    linear("carpet", [(0, "#3a1d4a"), (1, PLUM)]),
    linear("marble", [(0, CREAM), (1, CREAM3)]),
    linear("wood", [(0, MAHOG), (1, MAHOG2)]),
    halftone("dots", MAUVE2, dot=1.6, spacing=9, angle=30),
    blur("soft", 14),
    blur("softer", 34),
]
body = []

# ---------------- background wall with pilasters and a halftone texture
body.append(rect(0, 0, 1200, 900, fill="url(#wall)"))
body.append(rect(0, 0, 1200, 900, fill="url(#dots)", opacity=0.35))
for x in (40, 200, 960, 1120):
    body.append(rect(x, 0, 56, 560, fill=MAUVE, opacity=0.8))
    body.append(rect(x, 0, 8, 560, fill=MAUVE2, opacity=0.6))
    body.append(rect(x - 8, 0, 72, 24, fill=MAUVE2, opacity=0.7))

# the visitors' gallery: a balustrade ring at mid-height (left and right of the clock)
for x0, x1 in ((0, 360), (840, 1200)):
    body.append(rect(x0, 380, x1 - x0, 22, fill=MAUVE2))
    body.append(rect(x0, 452, x1 - x0, 16, fill=MAUVE2))
    for bx in range(x0 + 8, x1, 22):
        body.append(path(f"M{bx} 402 Q{bx - 6} 427 {bx} 452 L{bx + 10} 452 Q{bx + 16} 427 {bx + 10} 402 Z",
                         fill=MAUVE, opacity=0.95))
    body.append(rect(x0, 468, x1 - x0, 170, fill=PLUM2, opacity=0.9))

# ---------------- the giant symbolic clock
body.append(circle(CX, CY, CR + 170, fill="url(#glow)", filter="url(#softer)"))
body.append(circle(CX, CY, CR + 30, fill="none", stroke=JADE2, stroke_width=6, opacity=0.5, filter="url(#soft)"))
body.append(circle(CX, CY, CR + 18, fill=CREAM3))
body.append(circle(CX, CY, CR + 6, fill=MAHOG2))
body.append(circle(CX, CY, CR, fill="url(#face)"))
for k in range(60):
    a = math.radians(k * 6)
    r1 = CR - (34 if k % 5 == 0 else 14)
    w = 9 if k % 5 == 0 else 3
    body.append(path(f"M{CX + math.sin(a) * r1:.1f} {CY - math.cos(a) * r1:.1f} "
                     f"L{CX + math.sin(a) * (CR - 8):.1f} {CY - math.cos(a) * (CR - 8):.1f}",
                     stroke=PLUM2, stroke_width=w, stroke_linecap="round"))
# the twelve o'clock mark in jade: the deadline
body.append(path(f"M{CX} {CY - CR + 8} L{CX} {CY - CR + 52}", stroke=JADE, stroke_width=16, stroke_linecap="round"))


def hand(angle_deg, length, width, color):
    a = math.radians(angle_deg)
    return path(f"M{CX - math.sin(a) * 30:.1f} {CY + math.cos(a) * 30:.1f} "
                f"L{CX + math.sin(a) * length:.1f} {CY - math.cos(a) * length:.1f}",
                stroke=color, stroke_width=width, stroke_linecap="round")


# about a quarter to nine: hour hand between 8 and 9, minute hand at 9
body.append(hand(8.75 * 30, 140, 18, PLUM))
body.append(hand(45 * 6, 205, 11, PLUM))
body.append(circle(CX, CY, 16, fill=JADE))

# ---------------- the marble dais (presiding officer's tier and the clerks' tier)
# presiding officer seated behind the top tier (generic)
body.append(figure(600, 548, 120, facing=1, pose=Pose(back_arm=(60, 40), front_arm=(65, 40)),
                   look=Look(skin=SKIN[2], hair=HAIR[4], top="#2a2033", bottom="#2a2033")))
# top tier
body.append(rect(380, 470, 440, 70, fill="url(#marble)"))
body.append(rect(380, 462, 440, 12, fill=MAHOG))
for x in range(400, 820, 60):
    body.append(rect(x, 486, 40, 42, fill=CREAM3, opacity=0.5))
# clerks' tier, wider
body.append(rect(300, 540, 600, 90, fill="url(#marble)"))
body.append(rect(300, 532, 600, 12, fill=MAHOG))
for x in range(320, 860, 70):
    body.append(rect(x, 556, 50, 56, fill=CREAM3, opacity=0.45))
# the floor of the well
body.append(rect(0, 630, 1200, 270, fill="url(#carpet)"))
# light beam from the clock pooling in the well
body.append(poly([(520, 560), (680, 560), (980, 900), (220, 900)], fill="url(#beam)", filter="url(#soft)"))
body.append(ellipse(600, 790, 330, 60, fill=JADE2, opacity=0.18, filter="url(#soft)"))

def seated_row(xs, base, h, facing, k0):
    out = []
    for k, x in enumerate(xs):
        look = Look(skin=SKIN[(k + k0) % len(SKIN)], hair=HAIR[(k * 3 + k0) % len(HAIR)],
                    top=["#2b2436", "#3b2a3a", "#232a3d", "#40303a"][k % 4], bottom="#15121c",
                    hair_style=["short", "bald", "long", "short", "bun"][(k + k0) % 5])
        out.append(figure(x, base, h, facing=facing, pose=Pose(back_arm=(40, 50), front_arm=(55, 50),
                                                               head_tilt=-6), look=look))
    return out


for i, (y0, h) in enumerate(((610, 120), (660, 150))):
    xs_l = [40 + i * 20 + j * (70 + i * 10) for j in range(4 - i)]
    xs_r = [1160 - i * 20 - j * (70 + i * 10) for j in range(4 - i)]
    body += seated_row(xs_l, y0 + h * 0.46, h, 1, i * 2)
    body += seated_row(xs_r, y0 + h * 0.46, h, -1, i * 2 + 1)
    body.append(path(f"M-20 {y0} Q{150 - i * 10} {y0 - 30} {300 - i * 40} {y0 + 10} L{300 - i * 40} {y0 + 34} "
                     f"Q{150 - i * 10} {y0 - 6} -20 {y0 + 30} Z", fill="url(#wood)"))
    body.append(path(f"M1220 {y0} Q{1050 + i * 10} {y0 - 30} {900 + i * 40} {y0 + 10} L{900 + i * 40} {y0 + 34} "
                     f"Q{1050 + i * 10} {y0 - 6} 1220 {y0 + 30} Z", fill="url(#wood)"))

# ---------------- foreground desks framing left and right (curved mahogany rows)
body.append(path("M-20 700 Q160 660 330 720 L330 760 Q160 700 -20 745 Z", fill="url(#wood)"))
body.append(path("M1220 700 Q1040 660 870 720 L870 760 Q1040 700 1220 745 Z", fill="url(#wood)"))

# ---------------- senators in the well, voting
VOTE = Pose(back_arm=(10, 15), front_arm=(118, 40), back_leg=(-6, 0), front_leg=(8, 0), lean=-2, head_tilt=-8)
VOTE2 = Pose(back_arm=(-8, 12), front_arm=(140, 20), back_leg=(-10, -4), front_leg=(10, 0), lean=-2, head_tilt=-8)
WALKIN = Pose(back_arm=(-20, 15), front_arm=(22, 25), back_leg=(-18, -12), front_leg=(18, -4), head_tilt=-4)
WATCH = Pose(back_arm=(10, 30), front_arm=(20, 40), head_tilt=-6)
suits = ["#232a3d", "#3a2f45", "#1e1b26", "#4a3a2e", "#2c3a4a", "#6a2f3a", "#30303a"]
people = [
    # (x, y_feet, height, facing, pose)
    (470, 760, 230, 1, VOTE), (560, 772, 240, 1, WATCH), (680, 770, 236, -1, VOTE2), (760, 764, 226, -1, WALKIN),
    (360, 800, 290, 1, WALKIN), (850, 806, 296, -1, VOTE),
    (200, 900, 420, 1, VOTE2), (1010, 910, 440, -1, WATCH),
]
for (x, y, h, f, pose) in people:
    dx = (x - 600) * 0.6
    body.append(poly([(x - h * 0.06, y), (x + h * 0.06, y), (x + dx + h * 0.12, 900 + 40), (x + dx - h * 0.12, 900 + 40)],
                     fill=PLUM, opacity=0.45))
for k, (x, y, h, f, pose) in enumerate(people):
    look = Look(skin=SKIN[(k * 2 + 1) % len(SKIN)], hair=HAIR[k % len(HAIR)], top=suits[k % len(suits)],
                bottom="#15121c", hair_style=["short", "bun", "short", "bald", "long", "short", "swept", "short"][k],
                skirt=(k in (1, 4)), accent=[JADE, None, "#c9a24a", None, "#7a2e3c", "#d6c7a8", None, "#3e6fa1"][k],
                long_tie=k not in (1, 4))
    body.append(figure(x, y, h, facing=f, pose=pose, look=look))

body.append(grain_overlay(opacity=0.3))

TITLE = "The Senate passes a stopgap bill, averting a shutdown"
DESC = ("Editorial illustration. In the Senate chamber, senators in the well raise their hands to vote toward the "
        "marble dais, on Friday night, Dec. 11, 2026, when the Senate passed a short-term funding bill 82 to 14 "
        "hours before a midnight shutdown deadline. Behind the dais, a giant symbolic clock glows, its hands in the "
        "evening, short of midnight.")

save(document(defs, body, TITLE, DESC), OUT)
