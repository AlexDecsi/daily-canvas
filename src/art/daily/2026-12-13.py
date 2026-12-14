"""Daily artwork, 2026-12-13: Democrats pick Philadelphia for their 2028 national convention, over Boston.

Visual idea: the spotlight lands on Philadelphia. A low, upward view of Independence Hall's brick south front and
white steeple at a coral dusk; a giant, plainly illustrative searchlight beam sweeps across the sky and comes to
rest on the steeple, while red, white and blue convention balloons drift up behind it. Across a diagonal split in
the lower left, a cool blue, dimmed Boston skyline (Custom House tower, Zakim Bridge) sits outside the beam: the
finalist that missed out.

Verified (brief): on Sunday, Dec. 13, the DNC announced by statement that Philadelphia will host the 2028
convention (Aug. 7-10, Xfinity Mobile Arena); Boston was among the finalists (NBC News, CBS News, WCVB).
Drawn: Independence Hall (named in the DNC chair's statement), a symbolic beam and balloons, a symbolic Boston
panel, generic passersby. Not drawn: officials, delegates, the arena, text, signs, flags.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-13"
R = rng(20261213)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: indigo-to-coral dusk, Philadelphia brick, Georgian white trim; Boston in cold navy;
# accent: the warm white searchlight
INDIGO, MAGENTA, CORAL, PEACH = "#1b2050", "#7d2a5c", "#ef7558", "#ffc58c"
BRICK, BRICK_D, BRICK_L = "#a8432f", "#74271d", "#c9604a"
TRIM, TRIM_D = "#f6ecd9", "#cdbfa8"
BEAM, BEAMCORE = "#fff1cc", "#fffaf0"
NAVY, NAVY2, NAVY3, STEEL = "#0b1830", "#14294a", "#22406a", "#7fa6cc"
GROUND, GROUND_D, TREE = "#3b1f2c", "#24131c", "#2a1422"
RED, CREAM, BLUE = "#d63a3a", "#fbf3e3", "#2f4f9a"

CX = 760            # centre line of the steeple
BASE = 690          # foot of the building

defs = [
    linear("sky", [(0, INDIGO), (0.38, MAGENTA), (0.72, CORAL), (1, PEACH)]),
    linear("beam", [(0, BEAM), (1, BEAMCORE)], x2=1, y2=0),
    radial("halo", [(0, BEAMCORE), (0.3, BEAM), (1, PEACH)], r=0.5),
    linear("bos", [(0, "#060e1e"), (0.6, NAVY2), (1, NAVY3)]),
    linear("walk", [(0, "#7a3a34"), (1, GROUND_D)]),
    blur("soft", 18),
    blur("soft2", 6),
    halftone("dots", MAGENTA, dot=1.5, spacing=9, angle=30),
    halftone("bdots", "#9a3a2a", dot=1.2, spacing=6, angle=0),
    el("clipPath", poly([(0, 360), (520, 900), (0, 900)]), id="bclip"),
    grain_filter(),
]
body = []

# ---------------- sky ----------------
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, 380, fill="url(#dots)", opacity=0.18))
for _ in range(30):
    body.append(circle(R.uniform(0, 1200), R.uniform(8, 170), R.uniform(0.8, 1.7), fill=CREAM,
                       opacity=R.uniform(0.3, 0.7)))

# ---------------- the searchlight beam, from the upper left, landing on the steeple ----------------
SX, SY = -60, 40     # off-canvas source
TOPY = 130           # where the beam lands (belfry)
body.append(poly([(SX, SY - 10), (SX, SY + 30), (CX + 140, TOPY + 210), (CX + 60, TOPY - 120)],
                 fill="url(#beam)", opacity=0.30))
body.append(poly([(SX, SY), (SX, SY + 18), (CX + 70, TOPY + 120), (CX + 30, TOPY - 50)],
                 fill=BEAMCORE, opacity=0.22))
body.append(poly([(1260, 120), (1260, 150), (CX + 40, TOPY + 140), (CX + 10, TOPY + 30)],
                 fill=BEAM, opacity=0.14))
for _ in range(14):   # small distant balloons, high up, for depth
    body.append(ellipse(R.uniform(420, 1180), R.uniform(30, 160), 4, 5, fill=R.choice([RED, CREAM, BLUE]),
                        opacity=0.7))
body.append(ellipse(CX, TOPY + 60, 190, 190, fill="url(#halo)", opacity=0.75, filter="url(#soft)"))


# ---------------- balloons rising behind the hall (symbolic) ----------------
def balloon(x, y, r, color, sway):
    sh = "#000000"
    return group([
        path(f"M{x} {y + r * 1.15} q{sway} {r * 1.2} {-sway * 0.4} {r * 2.6}", fill="none", stroke=TRIM_D,
             stroke_width=1.2, opacity=0.8),
        ellipse(x, y, r, r * 1.15, fill=color),
        ellipse(x + r * 0.28, y + r * 0.2, r * 0.7, r * 0.9, fill=sh, opacity=0.12),
        ellipse(x - r * 0.35, y - r * 0.45, r * 0.22, r * 0.32, fill="#ffffff", opacity=0.55),
        path(f"M{x - 3} {y + r * 1.15} L{x + 3} {y + r * 1.15} L{x} {y + r * 1.05} Z", fill=color),
    ])


balloons = []
for _ in range(15):
    side = R.choice([-1, 1])
    bx = CX + side * R.uniform(150, 420)
    by = R.uniform(150, 430) if side < 0 else R.uniform(90, 420)
    balloons.append((by, balloon(bx, by, R.uniform(10, 22), R.choice([RED, RED, CREAM, BLUE]), R.uniform(-8, 8))))
for _, b in sorted(balloons, key=lambda t: t[0]):
    body.append(b)

# ---------------- Independence Hall, south front ----------------
hall = []
L, Rr = 360, 1260
TOP = 470                       # cornice of the main block
# main block
hall.append(rect(L, TOP, Rr - L, BASE - TOP, fill=BRICK))
hall.append(rect(L, TOP, Rr - L, BASE - TOP, fill="url(#bdots)", opacity=0.35))
# warm light from the beam on the upper wall
hall.append(rect(L, TOP, Rr - L, 70, fill=BEAM, opacity=0.10))
# belt course and cornice
hall.append(rect(L, TOP + 98, Rr - L, 8, fill=TRIM))
hall.append(rect(L - 6, TOP - 10, Rr - L + 12, 14, fill=TRIM))
hall.append(rect(L - 6, TOP - 2, Rr - L + 12, 4, fill=TRIM_D))
# hipped roof with balustrade
hall.append(poly([(L - 6, TOP - 10), (L + 60, TOP - 62), (Rr - 60, TOP - 62), (Rr + 6, TOP - 10)], fill="#5a2a2e"))
hall.append(rect(L + 120, TOP - 78, 500, 8, fill=TRIM))
for bx in range(L + 124, L + 620, 14):
    hall.append(rect(bx, TOP - 70, 5, 10, fill=TRIM))
# chimneys
for chx in (L + 70, Rr - 110):
    hall.append(rect(chx, TOP - 96, 34, 44, fill=BRICK_D))
    hall.append(rect(chx - 3, TOP - 100, 40, 6, fill=TRIM_D))


def window(x, y, w, h, arched=False, glow=0.0):
    parts = [rect(x - 5, y - 5, w + 10, h + 10, fill=TRIM)]
    if arched:
        parts.append(path(f"M{x - 5} {y + 4} A{w / 2 + 5} {w / 2 + 5} 0 0 1 {x + w + 5} {y + 4} Z", fill=TRIM))
    parts.append(rect(x, y, w, h, fill="#2b1726"))
    if arched:
        parts.append(path(f"M{x} {y + 2} A{w / 2} {w / 2} 0 0 1 {x + w} {y + 2} Z", fill="#2b1726"))
    if glow:
        parts.append(rect(x, y + h * 0.35, w, h * 0.65, fill="#ffb35c", opacity=glow))
    # muntins
    for k in (1, 2):
        parts.append(rect(x + w * k / 3 - 1, y, 2, h, fill=TRIM_D))
    for k in (1, 2, 3):
        parts.append(rect(x, y + h * k / 4 - 1, w, 2, fill=TRIM_D))
    parts.append(rect(x - 8, y + h + 4, w + 16, 6, fill=TRIM))  # sill
    return group(parts)


# windows: two rows of bays either side of the tower
for wx in list(range(L + 30, CX - 100, 92)) + list(range(CX + 110, Rr - 40, 92)):
    hall.append(window(wx, TOP + 18, 42, 64, glow=R.choice([0, 0.25, 0.4])))
    hall.append(window(wx, TOP + 128, 42, 76, glow=R.choice([0.3, 0.5])))
body.append(group(hall))

# ---------------- the tower and steeple ----------------
tw = []
TW = 140
tw.append(rect(CX - TW / 2, 300, TW, BASE - 300, fill=BRICK_L))
tw.append(rect(CX - TW / 2, 300, TW, BASE - 300, fill="url(#bdots)", opacity=0.3))
tw.append(rect(CX + TW / 2 - 26, 300, 26, BASE - 300, fill=BRICK_D, opacity=0.55))   # shade side
# lit edge facing the beam
tw.append(rect(CX - TW / 2, 300, 10, BASE - 300, fill=BEAM, opacity=0.35))
# tower doorway with fanlight and steps
tw.append(rect(CX - 30, BASE - 110, 60, 110, fill=TRIM))
tw.append(path(f"M{CX - 30} {BASE - 108} A30 30 0 0 1 {CX + 30} {BASE - 108} Z", fill=TRIM))
tw.append(rect(CX - 22, BASE - 100, 44, 100, fill="#3a1a24"))
tw.append(path(f"M{CX - 22} {BASE - 100} A22 22 0 0 1 {CX + 22} {BASE - 100} Z", fill="#ffb35c", opacity=0.7))
# Palladian window above
PY = 420
tw.append(rect(CX - 52, PY - 4, 104, 86, fill=TRIM))
tw.append(path(f"M{CX - 18} {PY} A18 18 0 0 1 {CX + 18} {PY} Z", fill=TRIM))
tw.append(rect(CX - 16, PY, 32, 76, fill="#2b1726"))
tw.append(path(f"M{CX - 16} {PY} A16 16 0 0 1 {CX + 16} {PY} Z", fill="#2b1726"))
tw.append(rect(CX - 46, PY + 18, 22, 58, fill="#2b1726"))
tw.append(rect(CX + 24, PY + 18, 22, 58, fill="#2b1726"))
tw.append(rect(CX - 16, PY + 30, 32, 46, fill="#ffb35c", opacity=0.45))
# tower cornice
tw.append(rect(CX - TW / 2 - 8, 292, TW + 16, 14, fill=TRIM))
# --- wooden steeple: square belfry stage ---
BW = 112
tw.append(rect(CX - BW / 2, 200, BW, 92, fill=TRIM))
tw.append(rect(CX + BW / 2 - 20, 200, 20, 92, fill=TRIM_D))
for ax in (CX - 30, CX + 4):
    tw.append(rect(ax, 222, 26, 58, fill="#3a1a24"))
    tw.append(path(f"M{ax} 222 A13 13 0 0 1 {ax + 26} 222 Z", fill="#3a1a24"))
for px in (CX - BW / 2 + 4, CX + BW / 2 - 10):
    tw.append(rect(px, 204, 6, 86, fill=TRIM_D))
tw.append(rect(CX - BW / 2 - 8, 192, BW + 16, 12, fill=TRIM))
# corner urns
for ux in (CX - BW / 2, CX + BW / 2):
    tw.append(ellipse(ux, 182, 7, 10, fill=TRIM))
    tw.append(rect(ux - 2, 170, 4, 6, fill=TRIM))
# --- octagonal stage with arched openings ---
OW = 80
tw.append(rect(CX - OW / 2, 118, OW, 74, fill=TRIM))
tw.append(rect(CX + OW / 2 - 16, 118, 16, 74, fill=TRIM_D))
tw.append(rect(CX - 14, 132, 28, 50, fill="#3a1a24"))
tw.append(path(f"M{CX - 14} 132 A14 14 0 0 1 {CX + 14} 132 Z", fill="#3a1a24"))
tw.append(rect(CX - OW / 2 - 6, 110, OW + 12, 10, fill=TRIM))
# --- cupola dome, lantern and spire ---
tw.append(path(f"M{CX - 34} 110 Q{CX - 34} 70 {CX} 64 Q{CX + 34} 70 {CX + 34} 110 Z", fill=TRIM))
tw.append(path(f"M{CX + 8} 66 Q{CX + 34} 72 {CX + 34} 110 L{CX + 12} 110 Z", fill=TRIM_D))
tw.append(rect(CX - 9, 40, 18, 26, fill=TRIM))
tw.append(path(f"M{CX - 11} 42 Q{CX} 28 {CX + 11} 42 Z", fill=TRIM))
tw.append(path(f"M{CX - 2} 30 L{CX} -2 L{CX + 2} 30 Z", fill=TRIM_D))
tw.append(circle(CX, 14, 3.5, fill=TRIM_D))
# the light catching the steeple
tw.append(rect(CX - BW / 2, 200, 22, 92, fill=BEAMCORE, opacity=0.55))
tw.append(rect(CX - OW / 2, 118, 18, 74, fill=BEAMCORE, opacity=0.55))
body.append(group(tw))
body.append(ellipse(CX - 20, 170, 120, 150, fill=BEAMCORE, opacity=0.18, filter="url(#soft2)"))

# ---------------- ground: Independence Square ----------------
body.append(rect(0, BASE, 1200, 210, fill=GROUND))
body.append(poly([(CX - 70, BASE), (CX + 70, BASE), (CX + 260, 900), (CX - 260, 900)], fill="url(#walk)"))
# brick coursing on the walk
for i in range(1, 9):
    y = BASE + i * i * 2.8
    hw = 70 + (y - BASE) * 0.905
    body.append(path(f"M{CX - hw:.0f} {y:.0f} L{CX + hw:.0f} {y:.0f}", stroke=GROUND_D, stroke_width=1.5,
                     opacity=0.6))
body.append(ellipse(CX, BASE + 40, 210, 50, fill=BEAM, opacity=0.16, filter="url(#soft)"))


def lamp(x, y, h, lit=True):
    """Colonial-style post lantern of the kind along Independence Square's walks."""
    w = h * 0.09
    out = [rect(x - w * 0.18, y - h, w * 0.36, h, fill=TREE),
           rect(x - w * 0.5, y - h - w * 0.2, w, w * 0.2, fill=TREE),
           poly([(x - w * 0.55, y - h - w * 0.2), (x - w * 0.4, y - h - w * 1.4), (x + w * 0.4, y - h - w * 1.4),
                 (x + w * 0.55, y - h - w * 0.2)], fill="#ffd27a" if lit else TREE),
           poly([(x - w * 0.6, y - h - w * 1.4), (x, y - h - w * 1.9), (x + w * 0.6, y - h - w * 1.4)], fill=TREE),
           rect(x - w * 0.06, y - h - w * 1.4, w * 0.12, w * 1.2, fill=TREE)]
    if lit:
        out.insert(0, circle(x, y - h - w * 0.8, w * 2.2, fill="#ffd27a", opacity=0.25, filter="url(#soft2)"))
    return group(out)


for lx, ly, lh in ((470, BASE + 50, 110),):
    body.append(lamp(lx, ly, lh))

# the steeple's long shadow thrown by the beam, across the square
body.append(poly([(CX + 40, BASE), (CX + 80, BASE), (1200, 820), (1200, 900), (1120, 900)], fill=GROUND_D,
                 opacity=0.5))


# bare December trees of the square, framing
def branch(x, y, ang, length, width, depth, color):
    import math
    if depth == 0 or length < 7:
        return []
    ex = x + math.cos(math.radians(ang)) * length
    ey = y + math.sin(math.radians(ang)) * length
    out = [path(f"M{x:.0f} {y:.0f} L{ex:.0f} {ey:.0f}", stroke=color, stroke_width=width, stroke_linecap="round")]
    for d in (-26, 24):
        out += branch(ex, ey, ang + d + R.uniform(-10, 10), length * R.uniform(0.62, 0.78), width * 0.65, depth - 1,
                      color)
    return out


for tx, top, h in ((1110, 560, 140), (1180, 470, 130)):
    body.append(path(f"M{tx - 12} {BASE + 40} L{tx - 6} {top} L{tx + 6} {top} L{tx + 12} {BASE + 40} Z", fill=TREE))
    body += branch(tx, top, -110, h * 0.6, 9, 6, TREE)
    body += branch(tx, top + 30, -60, h * 0.5, 7, 5, TREE)

# ---------------- passersby on the walk (generic) ----------------
coat_looks = [
    Look(skin="#d9a77f", top="#2f4f9a", bottom="#20202c", hair="#3a2618", hair_style="long", coat=True),
    Look(skin="#8a5a3c", top="#c84a3a", bottom="#22222e", hair="#1a1414", hair_style="cap", coat=True),
    Look(skin="#e3b392", top="#5b6b4a", bottom="#20202c", hair="#c9c3b8", hair_style="bun", coat=True),
    Look(skin="#b98a6b", top="#3c2c4a", bottom="#1c1c26", hair="#2a1d18", hair_style="short", coat=True,
         accent="#e8c34a"),
]
walk = Pose(back_arm=(-18, 10), front_arm=(16, 20), back_leg=(-16, -6), front_leg=(14, -4))
look_up = Pose(back_arm=(-8, 10), front_arm=(10, 40), back_leg=(-6, 0), front_leg=(6, 0), head_tilt=-24)
for (x, y, h, f, pose), lk in zip(((640, 800, 150, 1, walk), (930, 830, 170, -1, look_up),
                                    (1010, 780, 120, -1, walk), (560, 760, 100, 1, look_up)), coat_looks):
    body.append(ellipse(x + 30 * (1 if x > CX else -1), y + 2, h * 0.28, h * 0.04, fill=GROUND_D, opacity=0.6))
    body.append(figure(x, y, h, facing=f, pose=pose, look=lk))

body.append(lamp(1150, 900, 520))

# ---------------- the split: Boston, cold and outside the beam (lower left) ----------------
SPLIT = [(0, 360), (520, 900), (0, 900)]
bos = [poly(SPLIT, fill="url(#bos)")]
HB = 760   # Boston horizon / waterline inside the panel
# Zakim Bridge: two inverted-Y towers with fanned cables
for tx, th in ((215, 150),):
    bos.append(poly([(tx - 18, HB), (tx - 3, HB - th), (tx + 3, HB - th), (tx + 18, HB), (tx + 10, HB),
                     (tx, HB - th * 0.5), (tx - 10, HB)], fill=NAVY3))
    for k in range(7):
        off = 14 + k * 14
        bos.append(path(f"M{tx} {HB - th + 10} L{tx - off} {HB - 28}", stroke=STEEL, stroke_width=1, opacity=0.5))
        bos.append(path(f"M{tx} {HB - th + 10} L{tx + off} {HB - 28}", stroke=STEEL, stroke_width=1, opacity=0.5))
bos.append(rect(0, HB - 30, 380, 8, fill=NAVY3))
# skyline: Custom House tower (pyramid cap, clock stage) among blocks
for bx, bw, bh in ((260, 34, 70), (300, 28, 46), (20, 44, 90), (138, 30, 120), (330, 30, 30)):
    bos.append(rect(bx, HB - bh, bw, bh, fill=NAVY2))
    for wy in range(int(HB - bh + 10), HB - 6, 14):
        for wx in range(int(bx + 5), int(bx + bw - 5), 10):
            if R.random() < 0.25:
                bos.append(rect(wx, wy, 4, 6, fill=STEEL, opacity=0.5))
CH = 92
bos.append(rect(CH - 22, HB - 200, 44, 200, fill=NAVY3))
bos.append(rect(CH - 26, HB - 224, 52, 24, fill=NAVY3))
bos.append(circle(CH, HB - 212, 8, fill=STEEL, opacity=0.45))
bos.append(poly([(CH - 24, HB - 224), (CH, HB - 262), (CH + 24, HB - 224)], fill=NAVY3))
bos.append(rect(CH - 1, HB - 280, 2, 20, fill=NAVY3))
# harbour water with faint reflections
bos.append(poly([(0, HB), (300, HB), (440, 900 - 0), (0, 900)], fill="#071226"))
for i in range(8):
    y = HB + 12 + i * 15
    x0 = R.uniform(10, 200)
    bos.append(path(f"M{x0:.0f} {y} L{x0 + R.uniform(30, 90):.0f} {y}", stroke=STEEL, stroke_width=2, opacity=0.3))
body.append(group(bos, clip_path="url(#bclip)"))
# the divider
body.append(path("M0 360 L520 900", stroke=CREAM, stroke_width=6))

body.append(grain_overlay(opacity=0.3))

title = "The spotlight lands on Philadelphia: Democrats choose the city for their 2028 convention"
desc = ("Graphic poster illustration at dusk. A low view looks up at the red-brick south front of Independence "
        "Hall in Philadelphia and its white, tiered steeple, which is lit by a giant searchlight beam sweeping across "
        "a coral and indigo sky; red, white and blue balloons drift up behind the building. Generic passersby in "
        "winter coats walk on the brick path in front, and two look up at the light. Cut off by a diagonal line in "
        "the lower left, a separate cold blue panel shows the Boston skyline, with the Custom House tower and the "
        "Zakim Bridge, in shadow outside the beam. The beam, balloons and Boston panel are symbolic. It represents "
        "Dec. 13, 2026, when the Democratic National Committee picked Philadelphia over finalists including Boston "
        "to host its 2028 national convention.")
save(document(defs, body, title, desc), OUT)
