"""Daily artwork, 2026-11-30: federal judge halts the firing-squad execution of Fort Hood gunman Nidal Hasan.

Visual idea: time stopped in a guarded room. From low behind the dark courtroom rail we look up at a towering
bench under a huge wall clock (an illustrative 'paused time' motif); tall windows throw long cold beams across
the floor, a ring of military police stands guard along the walls, and the only warm light in the cold teal room
is the single sheet of paper (the stay order) the judge holds up, toward a small figure in a wheelchair at the
defense table with his attorneys.

Verified (brief): on Nov. 30 U.S. District Judge Anthony Mattivi granted Hasan's request to pause his execution
after a hearing in federal court in Kansas (CBS, Reuters); Hasan was wheeled in in a wheelchair, wearing a gray
knit cap and a protective vest, seated with ACLU attorneys, while about 10 military police stood guard around the
courtroom (CBS); government lawyers argued against the stay (CBS, Reuters).
Drawn: a generic courtroom (actual architecture unverified); a faceless robed judge holding a blank sheet; a
small faceless figure in a wheelchair with a gray cap and dark vest; generic faceless attorneys; ten generic
military police. Not drawn: any text, flags, seals, weapons, the firing squad, Fort Hood, victims, likenesses.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-30"
R = rng(20261130)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: cold teal room, walnut wood, olive guards, pale daylight, one warm gold accent
TEAL, TEAL_D, TEAL_L, TEAL_LL = "#1d4e57", "#123740", "#2b6873", "#3f8790"
WOOD, WOOD_D, WOOD_L = "#6e3a24", "#4a2416", "#8c5232"
FLOOR, FLOOR_D = "#0f2a30", "#0a1d22"
DAY = "#e3f4ee"
OLIVE, OLIVE_D = "#5d6a3c", "#3c4527"
GOLD, GOLD_L = "#f4c24f", "#fff1bf"
INK = "#0b1417"
WALL_BOTTOM = 600

defs = [
    grain_filter(strength=0.5),
    linear("wall", [(0, TEAL_D), (0.55, TEAL), (1, "#1a454d")]),
    linear("floor", [(0, "#163a41"), (1, FLOOR_D)]),
    linear("beam", [(0, DAY, 0.42), (1, DAY, 0.0)]),
    linear("win", [(0, "#f4fbf8"), (1, "#b9ddd8")]),
    radial("orderglow", [(0, GOLD_L, 0.95), (0.35, GOLD, 0.55), (1, GOLD, 0)]),
    radial("clockglow", [(0, DAY, 0.25), (1, DAY, 0)]),
    linear("bench", [(0, WOOD_L), (1, WOOD_D)]),
    radial("vignette", [(0, INK, 0), (0.62, INK, 0), (1, INK, 0.55)], cx=0.55, cy=0.45, r=0.75),
    halftone("dots", DAY, dot=1.5, spacing=9, angle=30),
    halftone("dots_d", INK, dot=1.6, spacing=8, angle=60),
]
body = []

# --- back wall with vertical panelling
body.append(rect(0, 0, 1200, WALL_BOTTOM, fill="url(#wall)"))
for x in range(0, 1200, 60):
    body.append(rect(x, 0, 2, WALL_BOTTOM, fill=TEAL_D, opacity=0.6))
body.append(rect(0, 0, 1200, WALL_BOTTOM, fill="url(#dots)", opacity=0.08))
body.append(rect(0, 500, 1200, 100, fill=WOOD_D))           # wainscot
body.append(rect(0, 500, 1200, 6, fill=WOOD_L))
for x in range(20, 1200, 110):
    body.append(rect(x, 518, 86, 66, fill="none", stroke=WOOD, stroke_width=3))
body.append(rect(0, 28, 1200, 10, fill=TEAL_L, opacity=0.6))  # crown moulding

# --- tall windows (left)
WINDOWS = [(60, 70, 120, 400), (250, 70, 120, 400)]
for (wx, wy, ww, wh) in WINDOWS:
    body.append(rect(wx - 10, wy - 10, ww + 20, wh + 20, fill=TEAL_D))
    body.append(rect(wx, wy, ww, wh, fill="url(#win)"))
    body.append(rect(wx + ww / 2 - 3, wy, 6, wh, fill=TEAL_D))
    for k in range(1, 4):
        body.append(rect(wx, wy + k * wh / 4 - 3, ww, 6, fill=TEAL_D))

# --- recessed walnut panel behind the bench, with a huge clock
body.append(rect(660, 50, 480, 470, fill=WOOD_D))
body.append(rect(676, 66, 448, 454, fill=WOOD, opacity=0.9))
for x in (700, 820, 940, 1060):
    body.append(rect(x, 300, 80, 200, fill="none", stroke=WOOD_D, stroke_width=4))
CX, CY, CR = 900, 175, 98
body.append(circle(CX, CY, CR + 60, fill="url(#clockglow)"))
body.append(circle(CX, CY, CR + 10, fill=INK))
body.append(circle(CX, CY, CR + 4, fill=GOLD, opacity=0.85))
body.append(circle(CX, CY, CR, fill="#f3efe2"))
for i in range(60):
    a = math.radians(i * 6)
    long_tick = i % 5 == 0
    r0 = CR - (16 if long_tick else 7)
    body.append(path(f"M{CX + r0 * math.sin(a):.1f} {CY - r0 * math.cos(a):.1f} "
                     f"L{CX + (CR - 4) * math.sin(a):.1f} {CY - (CR - 4) * math.cos(a):.1f}",
                     stroke=INK, stroke_width=4 if long_tick else 1.5))


def hand(angle_deg, length, width):
    a = math.radians(angle_deg)
    return path(f"M{CX - 12 * math.sin(a):.1f} {CY + 12 * math.cos(a):.1f} "
                f"L{CX + length * math.sin(a):.1f} {CY - length * math.cos(a):.1f}",
                stroke=INK, stroke_width=width, stroke_linecap="round")


body.append(hand(305, 55, 8))   # hour hand
body.append(hand(0, 80, 5))     # minute hand
body.append(path(f"M{CX} {CY + 18} L{CX - 52} {CY + 62}", stroke=GOLD, stroke_width=2.5, stroke_linecap="round"))
body.append(circle(CX, CY, 7, fill=INK))
body.append(circle(CX, CY, 3, fill=GOLD))

# --- floor
body.append(rect(0, WALL_BOTTOM, 1200, 300, fill="url(#floor)"))
for i in range(-8, 16):  # perspective boards converging on the bench
    x0 = 900 + i * 40
    x1 = 900 + i * 190
    body.append(path(f"M{x0} {WALL_BOTTOM} L{x1} 900", stroke=FLOOR_D, stroke_width=2, opacity=0.6))

# --- long cold window beams falling down-right across the floor
for (wx, wy, ww, wh) in WINDOWS:
    body.append(poly([(wx, wy + 40), (wx + ww, wy + 40), (wx + ww + 520, 900), (wx + 250, 900)],
                     fill="url(#beam)"))

# --- military police: about ten, standing guard around the room (generic, faceless)
def mp(x, y, h, facing=1):
    look = Look(skin=R.choice(["#e0a982", "#c98e6b", "#a86f4c", "#7d4f35", "#f1c7a5"]),
                top=OLIVE, top_shade=OLIVE_D, bottom=OLIVE_D, shoes=INK, hair=OLIVE_D, hair_style="cap",
                accent=None, build=1.15)
    return figure(x, y, h, facing=facing, pose=Pose(back_arm=(-3, 2), front_arm=(3, 2), back_leg=(-5, 0),
                                                    front_leg=(5, 0)), look=look)

guards_back = [(150, 596, 175, 1), (440, 596, 178, 1), (540, 596, 178, -1), (635, 600, 180, 1),
               (1165, 600, 182, -1), (215, 640, 205, 1), (335, 596, 172, -1)]
for g in guards_back:
    # soft cast shadow toward the right
    body.append(poly([(g[0] - 10, g[1]), (g[0] + 10, g[1]), (g[0] + 10 + g[2] * 0.9, g[1] + g[2] * 0.42),
                      (g[0] - 6 + g[2] * 0.9, g[1] + g[2] * 0.46)], fill=INK, opacity=0.28))
    body.append(mp(*g))

# --- the bench (raised, towering) and the judge holding up the order
judge = Look(skin="#e8b896", top="#15171c", top_shade="#0c0d10", bottom="#15171c", hair="#8e8a86",
             hair_style="short", build=1.3)
body.append(ellipse(985, 372, 70, 60, fill=WOOD_D, opacity=0.55))  # judge's soft shadow on the panel
body.append(circle(838, 352, 120, fill="url(#orderglow)"))
paper = group([rect(-10, -30, 21, 27, fill=GOLD_L, stroke=GOLD, stroke_width=1.2, transform="rotate(-8)")])
body.append(figure(920, 650, 330, facing=-1,
                   pose=Pose(back_arm=(30, 50), front_arm=(100, 35), head_tilt=6),
                   look=judge, hand_items={"front": paper}))
body.append(rect(640, 600, 520, 70, fill=WOOD_D))  # dais (covers the judge's legs)
body.append(rect(660, 420, 480, 190, fill="url(#bench)"))
body.append(rect(648, 408, 504, 18, fill=WOOD_L))
for x in range(690, 1140, 112):
    body.append(rect(x, 448, 84, 132, fill="none", stroke=WOOD_D, stroke_width=4))
body.append(rect(660, 420, 480, 190, fill="url(#dots_d)", opacity=0.18))
# beam light catching the bench's left edge
body.append(rect(660, 420, 10, 190, fill=DAY, opacity=0.25))

# --- prosecution table (centre-back): one lawyer standing to argue, one seated
gov_a = Look(skin="#f1c7a5", top="#3b4a5c", bottom="#2a3340", hair="#3b2a20", accent="#a7b3bf", long_tie=True)
gov_b = Look(skin="#a86f4c", top="#4d4a52", bottom="#2c2a30", hair="#1e1512", hair_style="bun")
body.append(figure(560, 668, 205, facing=1, pose=Pose(back_arm=(10, 20), front_arm=(55, -25), lean=3, head_tilt=-6),
                   look=gov_a))
body.append(figure(610, 690, 195, facing=1, pose=Pose(back_arm=(40, 50), front_arm=(45, 50), head_tilt=4),
                   look=gov_b))
body.append(rect(505, 640, 150, 14, fill=WOOD_L))
body.append(rect(512, 654, 136, 56, fill=WOOD))

# --- defense table (left, nearer): ACLU attorneys seated, Hasan in a wheelchair at the end
def_looks = [Look(skin="#c98e6b", top="#26303f", bottom="#1d2430", hair="#1e1512", accent="#7c8a9a", long_tie=True),
             Look(skin="#f1c7a5", top="#5a4f63", bottom="#2c2a30", hair="#a3753f", hair_style="long"),
             Look(skin="#7d4f35", top="#2f3a33", bottom="#1d2430", hair="#1e1512")]
for x, look in zip((150, 250, 345), def_looks):
    body.append(figure(x, 812, 225, facing=1, pose=Pose(back_arm=(20, 75), front_arm=(28, 70), head_tilt=6),
                       look=look))
body.append(rect(90, 690, 340, 18, fill=WOOD_L))
body.append(rect(98, 708, 324, 122, fill=WOOD))
body.append(rect(98, 708, 324, 122, fill="url(#dots_d)", opacity=0.15))

# wheelchair + seated figure (gray knit cap, dark protective vest)
WX, WY = 500, 790          # point under the seated figure
S = 2.1
hip_y = WY - 46 * S
body.append(ellipse(WX + 10, WY + 12, 80, 9, fill=INK, opacity=0.45))
body.append(circle(WX - 6, hip_y + 34, 44, fill="none", stroke="#9aa4a6", stroke_width=6))     # big wheel
body.append(circle(WX - 6, hip_y + 34, 37, fill="none", stroke="#6b7577", stroke_width=2))
for k in range(8):
    a = math.radians(k * 22.5)
    body.append(path(f"M{WX - 6 - 37 * math.cos(a):.1f} {hip_y + 34 - 37 * math.sin(a):.1f} "
                     f"L{WX - 6 + 37 * math.cos(a):.1f} {hip_y + 34 + 37 * math.sin(a):.1f}",
                     stroke="#6b7577", stroke_width=1))
body.append(path(f"M{WX - 30} {hip_y - 50} L{WX - 24} {hip_y + 2} L{WX + 40} {hip_y + 2}",
                 fill="none", stroke="#2b3133", stroke_width=7, stroke_linejoin="round"))   # back + seat frame
body.append(path(f"M{WX - 36} {hip_y - 52} L{WX - 22} {hip_y - 52}", stroke="#2b3133", stroke_width=6,
                 stroke_linecap="round"))                                                   # push handle
body.append(path(f"M{WX + 40} {hip_y + 2} L{WX + 46} {WY + 2}", stroke="#2b3133", stroke_width=5))  # footrest post
body.append(circle(WX + 46, WY + 4, 8, fill="#2b3133"))                                     # caster
hasan = Look(skin="#c98e6b", top="#2a2e2b", bottom="#3a3f45", shoes=INK, hair="#8a8f94", hair_style="cap",
             build=1.15)
body.append(figure(WX, WY, 100 * S, facing=1,
                   pose=Pose(back_arm=(45, 50), front_arm=(50, 45), back_leg=(80, -85), front_leg=(85, -85),
                             head_tilt=4),
                   look=hasan))

# --- foreground guards, large, at the edges of the frame
for g in [(55, 905, 330, 1), (1120, 905, 340, -1), (960, 880, 290, -1)]:
    body.append(mp(*g))

# --- foreground rail (viewer stands behind it, low)
body.append(rect(0, 828, 1200, 20, fill=INK))
for x in range(14, 1200, 46):
    body.append(rect(x, 848, 16, 60, fill=INK))
body.append(rect(0, 826, 1200, 4, fill=WOOD_L, opacity=0.5))

body.append(rect(0, 0, 1200, 900, fill="url(#vignette)"))
body.append(grain_overlay(opacity=0.32))

title = "A pause, ordered: Judge halts Fort Hood gunman's execution"
desc = ("Editorial illustration. In a cold teal federal courtroom seen from low behind the rail, a robed judge at a "
        "towering wooden bench beneath a huge wall clock holds up a single glowing sheet of paper. At the defense "
        "table, attorneys sit beside a small figure in a wheelchair wearing a gray cap and dark vest; a government "
        "lawyer stands at another table; about ten military police stand guard around the room, and tall windows "
        "cast long beams across the floor. Represents a federal judge in Kansas pausing Nidal Hasan's scheduled "
        "firing-squad execution on Nov. 30, 2026.")

save(document(defs, body, title, desc), OUT)
print("wrote", OUT)
