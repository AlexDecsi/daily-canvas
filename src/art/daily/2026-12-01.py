"""Daily artwork, 2026-12-01: Warren Buffett, Berkshire Hathaway investor and philanthropist, dies at 96.

Visual idea: the small house and the giant gift. From a low angle on a dusk lawn, a modest two-storey house
with one warm lamp-lit window (a tiny anonymous reader inside) is dwarfed by a colossal, obviously symbolic
tower of gold coins rising behind it; at the top the coins lift away and pour out across the darkening sky
as rivers of golden light. A tribute, not a news scene.

Verified (brief): Buffett died Dec. 1 at 96 (AP, NBC); lived in the same Omaha house he bought in 1958 (AP, NBC);
gave away tens of billions, mostly to the Gates Foundation, and co-created the Giving Pledge (AP, NBC).
Drawn: a generic modest house (the real house's features are not verified), a faceless reading silhouette,
a symbolic coin tower and light streams. Not drawn: any likeness, face, text, logos, dollar signs, numbers,
address, snow or other unverified weather, mourners or crowds.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403

DATE = "2026-12-01"
R = rng(20261201)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: midnight navy, dusk teal, ember amber horizon, coin gold, warm window cream, ink-green ground
NAVY, NAVY2, TEAL, AMBER = "#0f1a3a", "#1c2d5c", "#2f6f7a", "#e9a24a"
GOLD, GOLD2, GOLD3, CREAM = "#f2c14e", "#c98d2a", "#8a5a17", "#fff0c4"
INK, INK2, BRICK = "#0c1424", "#16233a", "#3b2a3a"

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, NAVY), (0.45, NAVY2), (0.78, TEAL), (1, AMBER)]),
    radial("glow", [(0, CREAM, 0.85), (0.4, GOLD, 0.45), (1, GOLD, 0)]),
    radial("winglow", [(0, CREAM, 0.9), (0.5, GOLD, 0.35), (1, GOLD, 0)]),
    linear("coin", [(0, GOLD2), (0.35, GOLD), (0.65, "#ffd977"), (1, GOLD2)], x2=1, y2=0),
    linear("stream", [(0, CREAM, 0.95), (1, GOLD, 0.0)], x2=1, y2=0),
    linear("lawn", [(0, "#1b2b33"), (1, INK)]),
    linear("lampcone", [(0, CREAM, 0.55), (1, CREAM, 0.0)]),
    halftone("dots", CREAM, dot=1.4, spacing=9, angle=20),
    el("pattern", rect(0, 0, 3, 40, fill=GOLD3), id="reed", width=8, height=40, patternUnits="userSpaceOnUse"),
]
body = []

# --- background: dusk sky, stars, halftone
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, 560, fill="url(#dots)", opacity=0.08))
for _ in range(60):
    x, y = R.uniform(0, 1200), R.uniform(0, 330)
    body.append(circle(x, y, R.uniform(0.8, 2.0), fill=CREAM, opacity=R.uniform(0.35, 0.85)))

# --- distant neighbourhood rooftops on the horizon
HZ = 600
roofs = []
x = -20
while x < 1220:
    w = R.uniform(70, 140)
    h = R.uniform(30, 60)
    roofs.append(f"L{x:.0f},{HZ - h * 0.6:.0f} L{x + w / 2:.0f},{HZ - h:.0f} L{x + w:.0f},{HZ - h * 0.6:.0f}")
    x += w + R.uniform(5, 30)
body.append(path(f"M-20,{HZ} " + " ".join(roofs) + f" L1220,{HZ} Z", fill="#223a4f", opacity=0.9))

# small warm lit windows across the distant neighbourhood, brightest where the light streams come down
for _ in range(38):
    wx = R.choice([R.uniform(0, 260), R.uniform(980, 1200), R.uniform(0, 1200)])
    wy = R.uniform(HZ - 22, HZ - 6)
    body.append(circle(wx, wy, 7, fill=GOLD, opacity=0.14))
    body.append(rect(wx - 2, wy - 2, 4, 4, fill=CREAM, opacity=0.75))

# --- glow behind the tower
TX = 760  # tower centre x
body.append(circle(TX, 300, 360, fill="url(#glow)", opacity=0.7))


# --- light streams pouring out of the top of the tower across the sky (giving)
def stream(x0, y0, x1, y1, cx, cy, width, op):
    return path(f"M{x0},{y0} Q{cx},{cy} {x1},{y1}", fill="none", stroke=CREAM, stroke_width=width,
                stroke_linecap="round", opacity=op)


streams = [
    (TX, 120, -40, 260, 380, -40),
    (TX, 120, 1240, 200, 1030, -30),
    (TX, 130, -40, 420, 260, 60),
    (TX, 130, 1240, 380, 1100, 80),
    (TX, 120, 120, -20, 420, -60),
]
for (x0, y0, x1, y1, cx, cy) in streams:
    body.append(stream(x0, y0, x1, y1, cx, cy, 34, 0.10))
    body.append(stream(x0, y0, x1, y1, cx, cy, 14, 0.22))
    body.append(stream(x0, y0, x1, y1, cx, cy, 3, 0.75))


def bez(t, p0, p1, p2):
    return ((1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2)


def coin(cx, cy, rx, tilt=0.35, op=1.0, rot=0):
    ry = rx * tilt
    th = max(2.0, rx * 0.18)
    return group([
        ellipse(cx, cy + th, rx, ry, fill=GOLD3),
        rect(cx - rx, cy, rx * 2, th, fill=GOLD2),
        ellipse(cx, cy, rx, ry, fill="url(#coin)"),
        ellipse(cx, cy, rx * 0.72, ry * 0.72, fill="none", stroke=GOLD2, stroke_width=max(1, rx * 0.06)),
    ], opacity=op, transform=f"rotate({rot},{cx},{cy})")


# coins flying out along the streams, shrinking and fading as they go
for (x0, y0, x1, y1, cx, cy) in streams:
    n = 9
    for i in range(1, n + 1):
        t = i / (n + 1) + R.uniform(-0.03, 0.03)
        px, py = bez(t, x0, cx, x1), bez(t, y0, cy, y1)
        r = 18 * (1 - t) + 4
        body.append(coin(px, py, r, tilt=R.uniform(0.2, 0.9), op=1 - t * 0.6, rot=R.uniform(-40, 40)))
        # sparkle
        body.append(circle(px + R.uniform(-20, 20), py + R.uniform(-20, 20), R.uniform(1.5, 3), fill=CREAM,
                           opacity=0.8))

# --- the colossal coin tower (symbolic), rising from behind the house
TOP, BASE = 170, 640
CW = 150
SEG = 24
RY = CW * 0.2
y = BASE
i = 0
segs = []
while y > TOP:
    jx = R.uniform(-6, 6) + math.sin(i * 0.6) * 4
    x0, x1 = TX - CW + jx, TX + CW + jx
    d = (f"M{x0:.1f},{y - SEG:.1f} L{x0:.1f},{y:.1f} A{CW},{RY} 0 0 0 {x1:.1f},{y:.1f} "
         f"L{x1:.1f},{y - SEG:.1f} A{CW},{RY} 0 0 1 {x0:.1f},{y - SEG:.1f} Z")
    segs.append(path(d, fill="url(#coin)", stroke=GOLD3, stroke_width=2))
    segs.append(path(d, fill="url(#reed)", opacity=0.35))
    y -= SEG
    i += 1
body += segs
# top face of the stack
body.append(ellipse(TX + jx, y, CW, RY, fill="#ffd977", stroke=GOLD2, stroke_width=3))
body.append(ellipse(TX + jx, y, CW * 0.74, RY * 0.74, fill="none", stroke=GOLD2, stroke_width=4))
TOP = y
# rim light down the right side and shade on the left
body.append(rect(TX + CW - 26, TOP, 16, BASE - TOP + 10, fill=CREAM, opacity=0.22))
body.append(rect(TX - CW - 6, TOP, 60, BASE - TOP + 20, fill=NAVY, opacity=0.28))
# a few coins lifting off the top
for k, (dx, dy, r, rot) in enumerate([(-40, -40, 70, -15), (60, -75, 52, 20), (-20, -110, 38, 35),
                                      (30, -140, 26, -30)]):
    body.append(coin(TX + dx, TOP + dy, r, tilt=0.4, rot=rot))

# --- bare trees on the horizon, either side
def tree(x, y, h, color, op=1.0, seed=0):
    rr = rng(seed)
    parts = [path(f"M{x - 6},{y} L{x - 3},{y - h * 0.55} L{x + 3},{y - h * 0.55} L{x + 6},{y} Z", fill=color)]

    def branch(bx, by, ang, length, w, depth):
        ex = bx + math.sin(math.radians(ang)) * length
        ey = by - math.cos(math.radians(ang)) * length
        parts.append(path(f"M{bx:.1f},{by:.1f} L{ex:.1f},{ey:.1f}", stroke=color, stroke_width=w,
                          stroke_linecap="round", fill="none"))
        if depth > 0:
            for da in (-28, 22):
                branch(ex, ey, ang + da + rr.uniform(-10, 10), length * rr.uniform(0.62, 0.78), w * 0.62, depth - 1)

    branch(x, y - h * 0.5, -6, h * 0.32, 7, 4)
    return group(parts, opacity=op)


body.append(tree(180, HZ + 5, 330, "#18283c", op=0.95, seed=3))
body.append(tree(1080, HZ + 5, 300, "#18283c", op=0.95, seed=8))

# --- ground: one lawn block from the horizon down, drawn before the house
body.append(rect(0, HZ, 1200, 300, fill="url(#lawn)"))
body.append(rect(0, HZ, 1200, 8, fill="#2a4048", opacity=0.8))

# --- the modest house (generic), low angle, left of centre
HX, HY = 300, 470   # left wall top
HW, HH = 380, 250
WALL, WALL2, ROOF, TRIM = "#3a4a6a", "#2c3a58", "#1a2238", "#5d6f94"
# side wing / porch roof
body.append(rect(HX - 10, HY + 120, HW + 20, 12, fill=TRIM))
# main wall
body.append(rect(HX, HY, HW, HH, fill=WALL))
# siding lines
for yy in range(HY + 14, HY + HH, 14):
    body.append(rect(HX, yy, HW, 2, fill=WALL2, opacity=0.8))
# gable roof
body.append(poly([(HX - 30, HY + 6), (HX + HW / 2, HY - 150), (HX + HW + 30, HY + 6)], fill=ROOF))
body.append(poly([(HX - 30, HY + 6), (HX + HW / 2, HY - 150), (HX + HW / 2, HY - 136), (HX - 12, HY + 6)],
                 fill="#2a3556"))
# warm rim light from the coin tower along the right roof slope
body.append(path(f"M{HX + HW / 2},{HY - 150} L{HX + HW + 30},{HY + 6}", stroke=GOLD, stroke_width=5, opacity=0.85,
                 fill="none", stroke_linecap="round"))
body.append(rect(HX + HW - 2, HY + 6, 4, HH - 6, fill=GOLD, opacity=0.45))
# chimney
body.append(rect(HX + HW - 90, HY - 120, 34, 80, fill=BRICK))
body.append(rect(HX + HW - 96, HY - 126, 46, 10, fill="#2a1e2c"))
body.append(rect(HX + HW - 60, HY - 120, 4, 80, fill=GOLD, opacity=0.6))
# gable attic vent (dark, generic)
body.append(poly([(HX + HW / 2 - 26, HY - 40), (HX + HW / 2, HY - 70), (HX + HW / 2 + 26, HY - 40)], fill=WALL2))
# porch posts and steps
DX = HX + HW / 2 + 12
for px in (HX + 20, HX + HW - 30):
    body.append(rect(px, HY + 132, 10, HH - 132, fill=TRIM))
body.append(rect(DX - 36, HY + HH, 120, 10, fill="#4a5776"))
body.append(rect(DX - 51, HY + HH + 10, 150, 10, fill="#3f4b68"))
# front door
body.append(rect(DX, HY + 150, 48, 100, fill="#1e2740"))
body.append(circle(DX + 40, HY + 205, 3, fill=GOLD))

# dark windows (upstairs + one downstairs)
def window(x, y, w, h, lit=False):
    parts = [rect(x - 5, y - 5, w + 10, h + 10, fill=TRIM)]
    parts.append(rect(x, y, w, h, fill=CREAM if lit else "#141c30"))
    return parts


body += window(HX + 50, HY + 30, 70, 70)
body += window(HX + HW - 120, HY + 30, 70, 70)
body += window(HX + HW - 108, HY + 152, 74, 76)

# the single lit window: warm glow + reading silhouette
LX, LY, LW, LH = HX + 24, HY + 140, 150, 104
body.append(circle(LX + LW / 2, LY + LH / 2, 170, fill="url(#winglow)", opacity=0.8))
body += window(LX, LY, LW, LH, lit=True)
body.append(rect(LX, LY, LW, LH, fill=GOLD, opacity=0.35))
# room interior drawn in a 110x84 frame, scaled to the window
K = LW / 110
inner = []
inner.append(circle(22, 26, 26, fill=CREAM, opacity=0.9))
inner.append(poly([(12, 18), (32, 18), (38, 34), (6, 34)], fill=GOLD2))
inner.append(rect(21, 34, 3, 50, fill=INK2))
SIL = "#2a1c22"
# armchair back + seated reader silhouette holding an open newspaper (anonymous, faceless)
inner.append(path("M48,84 L48,34 Q48,24 60,24 L100,24 Q110,24 110,36 L110,84 Z", fill=SIL, opacity=0.5))
inner.append(circle(79, 36, 9.5, fill=SIL))
inner.append(path("M65,84 L67,52 Q79,45 91,52 L94,84 Z", fill=SIL))
inner.append(poly([(55, 49), (79, 54), (79, 76), (53, 71)], fill="#f6e6c0"))
inner.append(poly([(79, 54), (103, 48), (105, 70), (79, 76)], fill="#e8d4a6"))
for k in range(4):
    inner.append(rect(58, 56 + k * 4, 17, 1.4, fill="#b9a27a"))
    inner.append(rect(83, 55 + k * 4, 18, 1.4, fill="#b9a27a"))
# chair arm in front
inner.append(rect(46, 70, 66, 14, rx=5, fill=SIL, opacity=0.8))
body.append(group(inner, transform=f"translate({LX},{LY}) scale({K})"))
# slim transom bar only, so the reader stays clear
body.append(rect(LX, LY + LH * 0.18, LW, 3, fill=TRIM))
# warm light spilling onto the lawn below the window
body.append(poly([(LX, HY + HH), (LX + LW, HY + HH), (LX + LW + 80, 900), (LX - 120, 900)], fill=GOLD, opacity=0.08))

# --- front walk and sidewalk
body.append(poly([(DX + 24 - 70, HY + HH + 20), (DX + 24 + 70, HY + HH + 20), (DX + 24 + 190, 900),
                  (DX + 24 - 190, 900)], fill="#4a5776", opacity=0.75))
body.append(poly([(0, 800), (1200, 770), (1200, 812), (0, 846)], fill="#3c4864", opacity=0.9))

# --- street lamp on the right with a cone of light
SLX = 1010
body.append(poly([(SLX - 8, 560), (SLX + 8, 560), (SLX + 150, 800), (SLX - 150, 800)], fill="url(#lampcone)"))
body.append(rect(SLX - 5, 560, 10, 260, fill=INK2))
body.append(rect(SLX - 22, 540, 44, 22, rx=4, fill=INK2))
body.append(circle(SLX, 562, 12, fill=CREAM))
body.append(circle(SLX, 562, 40, fill="url(#glow)", opacity=0.9))

# --- foreground framing: dark grass tufts and a low hedge edge
for _ in range(120):
    gx = R.uniform(-10, 1210)
    gy = R.uniform(840, 905)
    gh = R.uniform(14, 34)
    body.append(path(f"M{gx:.0f},{gy:.0f} L{gx + R.uniform(-6, 6):.0f},{gy - gh:.0f} L{gx + 4:.0f},{gy:.0f} Z",
                     fill=INK))

body.append(rect(0, 0, 1200, 900, fill=GOLD, opacity=0.03))
body.append(grain_overlay(opacity=0.3))

title = "The small house and the giant gift: Warren Buffett, 96"
desc = ("Graphic poster tribute illustration at dusk, seen from a low angle on a front lawn. A modest two-storey "
        "house with a gabled roof and porch has one warm, lamp-lit window, where a small, faceless silhouette sits "
        "reading a newspaper in an armchair. Behind the house rises a colossal, symbolic tower of gold coins; at its "
        "top coins lift away and stream out across the darkening sky in rivers of golden light. Bare trees, distant "
        "rooftops and a glowing street lamp complete the scene. It honors investor and philanthropist Warren "
        "Buffett, who died Dec. 1, 2026, at 96, lived for decades in the Omaha house he bought in 1958 and gave "
        "away tens of billions of dollars. The house is generic and no likeness is drawn.")
save(document(defs, body, title, desc), OUT)
