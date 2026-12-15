"""Daily artwork, 2026-12-14: Supreme Court lets Texas and Louisiana Ten Commandments classroom laws stand.

Visual idea: the Court's decision reaches the classroom wall. An over-the-shoulder view from the back row of a
classroom: students' silhouettes in the foreground, a teacher at a green chalkboard, and on the side wall a large
framed display with two rounded stone-tablet shapes (no legible text) caught in a long, warm shaft of window
light. Through the tall window, the white columned facade of the U.S. Supreme Court stands in the distance,
plainly illustrative: where the decision came from.

Verified (brief): on Monday, Dec. 14, the Supreme Court turned away appeals challenging Texas and Louisiana laws
that require the Ten Commandments to be displayed in every public school classroom, leaving the laws in effect
(CBS News; AP via NBC Boston). Drawn: a generic classroom, generic students and teacher, a framed display without
legible text, the Supreme Court facade through the window (symbolic). Not drawn: justices, officials, plaintiffs,
any specific school, legible commandment text, signs, protests.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-14"
R = rng(20261214)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: schoolroom mustard and cream, chalkboard green, walnut wood, ink navy; accent: golden window light
WALL, WALL_D, WALL_L = "#e2a93b", "#b97f22", "#f3cf7a"
CREAM, CREAM_D = "#f8ecd0", "#dccaa2"
BOARD, BOARD_D, BOARD_L = "#1f4d3c", "#143428", "#3d7360"
WOOD, WOOD_D, WOOD_L = "#6b3a20", "#45230f", "#94583a"
INK, INK2 = "#16182a", "#262a42"
SKY_T, SKY_B = "#8fc9c3", "#f6e3a8"
MARBLE, MARBLE_D = "#fbf6ea", "#d6cdb8"
GOLD = "#ffd66b"
STONE, STONE_D = "#e9dcbc", "#bfae86"

defs = [
    grain_filter(),
    linear("sky", [(0, SKY_T), (1, SKY_B)]),
    linear("beam", [(0, GOLD, 0.55), (1, GOLD, 0.12)], x2=1, y2=0.3),
    radial("glow", [(0, "#fff1b8", 0.9), (1, "#fff1b8", 0)]),
    linear("floor", [(0, WOOD_L), (1, WOOD_D)]),
    halftone("dots", WALL_D, dot=1.8, spacing=9),
    halftone("bdots", "#ffe9a0", dot=1.6, spacing=8, angle=20),
    blur("soft", 6),
    radial("vig", [(0, INK, 0), (0.55, INK, 0.05), (1, INK, 0.6)], cx=0.62, cy=0.4, r=0.85),
    el("clipPath", rect(70, 110, 300, 430), id="win"),
]
body = []

# ---------- back wall and side wall ----------
body.append(rect(0, 0, 1200, 900, fill=WALL))
body.append(rect(0, 0, 1200, 900, fill="url(#dots)", opacity=0.35))
# ceiling band / crown moulding
body.append(rect(0, 0, 1200, 60, fill=WALL_D))
body.append(rect(0, 60, 1200, 8, fill=CREAM_D))
# wainscot rail
body.append(rect(0, 590, 1200, 70, fill=CREAM_D))
body.append(rect(0, 586, 1200, 8, fill=WOOD))

# ---------- tall window, left, with the Supreme Court in the distance ----------
WX, WY, WW, WH = 70, 110, 300, 430
win = [rect(WX, WY, WW, WH, fill="url(#sky)")]
# distant trees / city line
for i in range(14):
    cx = WX + i * 24 + R.uniform(-6, 6)
    win.append(circle(cx, 470 + R.uniform(-8, 8), R.uniform(18, 28), fill="#5f9a7c", opacity=0.75))
# Supreme Court west facade: plinth, steps, 8 columns, entablature, pediment
CX, BASE = 220, 470
win.append(rect(CX - 120, BASE - 8, 240, 24, fill=MARBLE_D))
for k in range(5):
    win.append(rect(CX - 92 + k * 4, BASE - 20 - k * 5, 184 - k * 8, 6, fill=MARBLE if k % 2 else MARBLE_D))
COL_TOP = BASE - 120
for k in range(8):
    x = CX - 80 + k * 22.5
    win.append(rect(x, COL_TOP, 11, 82, fill=MARBLE))
    win.append(rect(x + 7, COL_TOP, 4, 82, fill=MARBLE_D))
win.append(rect(CX - 90, COL_TOP - 16, 180, 16, fill=MARBLE))
win.append(rect(CX - 90, COL_TOP - 4, 180, 4, fill=MARBLE_D))
win.append(poly([(CX - 96, COL_TOP - 16), (CX, COL_TOP - 50), (CX + 96, COL_TOP - 16)], fill=MARBLE))
win.append(poly([(CX - 80, COL_TOP - 20), (CX, COL_TOP - 44), (CX + 80, COL_TOP - 20)], fill=MARBLE_D))
# low sun behind, top-left
win.append(circle(WX + 60, WY + 70, 60, fill="#fff4c8", opacity=0.9))
body.append(group(win, clip_path="url(#win)"))
# frame and mullions
body.append(rect(WX - 14, WY - 14, WW + 28, WH + 28, fill="none", stroke=CREAM, stroke_width=16))
body.append(rect(WX + WW / 2 - 5, WY, 10, WH, fill=CREAM))
body.append(rect(WX, WY + WH * 0.42 - 5, WW, 10, fill=CREAM))
body.append(rect(WX - 26, WY + WH + 10, WW + 52, 16, fill=CREAM_D))

# ---------- chalkboard, centre ----------
BX, BY, BW, BH = 450, 150, 330, 250
body.append(rect(BX - 12, BY - 12, BW + 24, BH + 24, fill=WOOD))
body.append(rect(BX, BY, BW, BH, fill=BOARD))
body.append(rect(BX, BY, BW, BH, fill=BOARD_L, opacity=0.18))
# faint erased chalk swirls (no text)
for i in range(5):
    y = BY + 40 + i * 40
    x0 = BX + 30 + R.uniform(0, 60)
    body.append(path(f"M{x0:.0f} {y} q40 -14 80 0 t80 0", stroke="#ffffff", stroke_width=3, fill="none", opacity=0.12))
body.append(rect(BX - 12, BY + BH + 10, BW + 24, 10, fill=WOOD_D))
# wall clock above board
body.append(circle(615, 100, 26, fill=CREAM, stroke=WOOD_D, stroke_width=5))
body.append(path("M615 100 L615 84 M615 100 L626 106", stroke=INK, stroke_width=3, stroke_linecap="round"))

# ---------- light shaft from the window onto the display ----------
body.append(poly([(WX + WW, WY + 20), (WX + WW, WY + WH - 40), (1100, 540), (1150, 90)], fill="url(#beam)"))
body.append(poly([(WX + WW, WY + 20), (WX + WW, WY + WH - 40), (1100, 540), (1150, 90)],
                 fill="url(#bdots)", opacity=0.25))
# window-light pane shape cast on the side wall around the display, crossed by mullion shadows
body.append(poly([(800, 92), (1150, 70), (1130, 560), (790, 520)], fill="#fff0b0", opacity=0.35))
body.append(poly([(958, 84), (978, 83), (968, 543), (948, 541)], fill=WALL_D, opacity=0.45))
body.append(poly([(796, 300), (1140, 290), (1140, 308), (796, 318)], fill=WALL_D, opacity=0.45))
# dust motes drifting in the shaft
for i in range(40):
    t = R.uniform(0.05, 0.95)
    x = WX + WW + t * (800 - WW - WX + 40)
    ytop = WY + 20 + t * (85 - WY - 20)
    ybot = WY + WH - 40 + t * (540 - WY - WH + 40)
    body.append(circle(x, R.uniform(ytop + 10, ybot - 10), R.uniform(1.2, 3.2), fill="#fff6d0", opacity=R.uniform(0.4, 0.9)))

# ---------- framed Ten Commandments display, right, lit ----------
PX, PY, PW, PH = 840, 120, 250, 330
body.append(ellipse(PX + PW / 2, PY + PH / 2, 230, 260, fill="url(#glow)"))
body.append(ellipse(PX + PW / 2, PY + PH / 2, 170, 210, fill="url(#glow)"))
body.append(rect(PX + 10, PY + 12, PW, PH, fill=INK, opacity=0.25))  # cast shadow
body.append(rect(PX - 14, PY - 14, PW + 28, PH + 28, fill=WOOD_D))
body.append(rect(PX - 6, PY - 6, PW + 12, PH + 12, fill="#c8963c"))
body.append(rect(PX, PY, PW, PH, fill=CREAM))
body.append(rect(PX - 14, PY - 14, 6, PH + 28, fill=GOLD))
body.append(rect(PX - 14, PY - 14, PW + 28, 6, fill=GOLD))


def tablet(x, y, w, h):
    r = w / 2
    d = f"M{x} {y + h} L{x} {y + r} A{r} {r} 0 0 1 {x + w} {y + r} L{x + w} {y + h} Z"
    out = [path(d, fill=STONE, stroke=STONE_D, stroke_width=4)]
    for k in range(5):
        ly = y + r + 10 + k * ((h - r - 24) / 4.6)
        lw = w * (0.62 if k % 2 else 0.74)
        out.append(rect(x + (w - lw) / 2, ly, lw, 5, rx=2.5, fill=STONE_D))
    return out


body += tablet(PX + 24, PY + 40, 96, 250)
body += tablet(PX + 130, PY + 40, 96, 250)

# ---------- floor ----------
body.append(poly([(0, 660), (1200, 660), (1200, 900), (0, 900)], fill="url(#floor)"))
for i in range(-10, 22):
    x = 600 + i * 70
    body.append(path(f"M{600 + i * 30} 660 L{x * 1.0 + (x - 600) * 1.6:.0f} 900", stroke=WOOD_D, stroke_width=2, opacity=0.5))
# light patch on the floor from the window
body.append(poly([(300, 660), (560, 660), (820, 900), (420, 900)], fill=GOLD, opacity=0.18))

# ---------- teacher at the board ----------
body.append(figure(580, 700, 280, facing=1,
                   pose=Pose(back_arm=(-10, 15), front_arm=(150, 20), back_leg=(-6, 0), front_leg=(6, 0), head_tilt=-5),
                   look=Look(skin="#a8704f", top="#7a2f44", bottom="#26283d", hair="#1c1414", hair_style="bun",
                             skirt=True, build=1.0)))

# ---------- middle row of students (backs) at desks ----------
def student_back(cx, base, s, skin, shirt, hair, style="short"):
    out = []
    out.append(path(f"M{cx - 34 * s} {base} Q{cx - 34 * s} {base - 52 * s} {cx} {base - 56 * s} "
                    f"Q{cx + 34 * s} {base - 52 * s} {cx + 34 * s} {base} Z", fill=shirt))
    out.append(rect(cx - 7 * s, base - 64 * s, 14 * s, 12 * s, fill=skin))
    out.append(circle(cx, base - 80 * s, 19 * s, fill=hair))
    if style == "long":
        out.append(path(f"M{cx - 19 * s} {base - 80 * s} L{cx - 20 * s} {base - 44 * s} L{cx + 20 * s} {base - 44 * s} "
                        f"L{cx + 19 * s} {base - 80 * s} Z", fill=hair))
    if style == "puff":
        out.append(circle(cx, base - 104 * s, 10 * s, fill=hair))
    return out


def desk(cx, top, w, s):
    return [rect(cx - w / 2, top, w, 14 * s, fill=WOOD_L),
            rect(cx - w / 2, top + 14 * s, w, 6 * s, fill=WOOD_D),
            rect(cx - w / 2 + 8 * s, top + 20 * s, 6 * s, 60 * s, fill=INK2),
            rect(cx + w / 2 - 14 * s, top + 20 * s, 6 * s, 60 * s, fill=INK2)]


KIDS = [("#c98e6b", "#2f6f8f", "#3a2418", "short"), ("#8a5a3c", "#c74a33", "#120d0c", "puff"),
        ("#f0c8a4", "#3f7a4e", "#c58a3a", "long"), ("#b37a55", "#5b4a8a", "#1b1210", "short"),
        ("#6e432c", "#d38b2c", "#0f0b0a", "long")]
mid = []
for i, x in enumerate((250, 450, 760, 970)):
    sk, sh, hr, st = KIDS[i]
    mid += desk(x, 735, 170, 1.0)
    mid += student_back(x, 835, 1.35, sk, sh, hr, st)
    mid.append(rect(x - 52, 800, 104, 22, rx=6, fill=WOOD))
    mid.append(rect(x - 52, 800, 104, 6, rx=3, fill=WOOD_L))
    mid.append(rect(x - 46, 822, 8, 80, fill=INK2))
    mid.append(rect(x + 38, 822, 8, 80, fill=INK2))
body.append(group(mid))

# dim the room so the window and the lit display carry the light
body.append(rect(0, 0, 1200, 900, fill="url(#vig)"))

# ---------- foreground: over-the-shoulder silhouettes, cropped ----------
fg = []
fg += student_back(130, 920, 2.6, INK2, INK, INK, "long")
fg += student_back(1090, 930, 2.4, INK2, INK, INK, "short")
body.append(group(fg))

body.append(grain_overlay(opacity=0.3))

title = "The Ten Commandments stay on the classroom wall: the Supreme Court lets Texas and Louisiana laws stand"
desc = ("Graphic poster illustration of a classroom seen from the back row. Dark silhouettes of two students frame "
        "the foreground; a middle row of students sits at wooden desks, seen from behind, and a teacher stands at a "
        "green chalkboard. On the right wall hangs a large wooden frame holding two rounded stone tablets with "
        "unreadable lines, lit by a long shaft of golden light from a tall window on the left. Through the window, "
        "the white columned facade of the U.S. Supreme Court stands in the distance, a symbolic touch. It represents "
        "Dec. 14, 2026, when the Supreme Court turned away challenges to Texas and Louisiana laws requiring the Ten "
        "Commandments to be displayed in public school classrooms, leaving the laws in effect.")
save(document(defs, body, title, desc), OUT)
