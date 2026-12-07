"""Daily artwork, 2026-12-06: Chuck Schumer says he will not seek reelection in 2028.

Visual idea: a long shadow at sundown. From low among the press pack, Schumer speaks at a lectern bristling with
microphones, set against a giant marigold sun sinking behind a cobalt Manhattan skyline (Empire State and Chrysler
silhouettes), his head haloed by the low light; the sun throws his shadow across the stage toward the reporters.

Verified (brief): Dec. 6, at a news conference in New York City, Schumer (76) announced he will not seek reelection
in 2028; in public office since 1974; term runs through Jan. 3, 2029; re-elected Democratic leader last week
(NPR, AP via PBS). Drawn: Schumer from documented traits (thinning grey hair, glasses low on the nose, dark suit),
speaking at a lectern with microphones; generic reporters and photographers. Symbolic and clearly illustrative:
the sunset and skyline backdrop (the real venue is not depicted). Not drawn: any text, signs, seals, logos, flags,
other politicians.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-06"
R = rng(20261206)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: cobalt dusk, marigold sun, amber glow, cream light, one vermilion accent (his tie)
DEEP, COBALT, COBALT2, COBALT3 = "#10173f", "#1d2b74", "#2d43a0", "#4a62c4"
MARI, MARI2, SUN, AMBER = "#ffb21e", "#ffc94d", "#ffe9a8", "#f0861f"
CREAM = "#fff6dc"
VERM = "#e0402a"
INK = "#0b0f2a"
WOOD, WOOD2, WOOD3 = "#7a3f1d", "#5a2c14", "#a35a2a"

SUNX, SUNY, SUNR = 470, 520, 265
FLOOR = 640

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, DEEP), (0.32, COBALT), (0.62, "#8a4f8c"), (0.85, AMBER), (1, MARI)]),
    radial("sunglow", [(0, SUN, 0.9), (0.35, MARI2, 0.55), (0.7, AMBER, 0.2), (1, AMBER, 0)]),
    radial("sundisc", [(0, CREAM), (0.55, SUN), (0.9, MARI2), (1, MARI)]),
    linear("floor", [(0, "#d98a5a"), (0.35, "#9a5a6e"), (1, "#2a2152")]),
    linear("lectern", [(0, WOOD3), (0.5, WOOD), (1, WOOD2)], x2=1, y2=0),
    linear("shadow", [(0, COBALT, 0.9), (1, DEEP, 0.75)], x2=1, y2=1),
    linear("reflect", [(0, MARI2, 0.55), (1, MARI2, 0)]),
    radial("flash", [(0, "#ffffff", 1), (0.25, "#ffffff", 0.75), (1, "#ffffff", 0)]),
    halftone("skydots", COBALT3, dot=1.3, spacing=9, angle=30),
    halftone("sundots", AMBER, dot=1.6, spacing=8, angle=45),
    halftone("floordots", COBALT3, dot=1.2, spacing=8, angle=60),
    linear("fg", [(0, INK, 0), (1, INK, 0.9)]),
    blur("soft", 14),
]
body = []

# ---------------- sky
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, 640, fill="url(#skydots)", opacity=0.18))
body.append(circle(SUNX, SUNY, 620, fill="url(#sunglow)"))
# sun rays (thin wedges), clearly illustrative
for k in range(18):
    a = math.radians(-180 + k * 10 + 5)
    a2 = a + math.radians(3.2)
    r0, r1 = SUNR + 20, 900
    body.append(poly([(SUNX + r0 * math.cos(a), SUNY + r0 * math.sin(a)),
                      (SUNX + r1 * math.cos(a), SUNY + r1 * math.sin(a)),
                      (SUNX + r1 * math.cos(a2), SUNY + r1 * math.sin(a2)),
                      (SUNX + r0 * math.cos(a2), SUNY + r0 * math.sin(a2))], fill=SUN, opacity=0.08))
body.append(circle(SUNX, SUNY, SUNR, fill="url(#sundisc)"))
body.append(circle(SUNX, SUNY, SUNR, fill="url(#sundots)", opacity=0.25))
body.append(circle(SUNX, SUNY, SUNR + 18, fill="none", stroke=SUN, stroke_width=5, opacity=0.35))

# ---------------- Manhattan skyline (cobalt silhouettes), two depths
SKY_BASE = FLOOR - 6


def tower(x, w, h, color, windows=True, win_op=0.55):
    out = [rect(x, SKY_BASE - h, w, h, fill=color)]
    if windows:
        for yy in range(int(SKY_BASE - h + 14), int(SKY_BASE - 10), 16):
            for xx in range(int(x + 6), int(x + w - 8), 12):
                if R.random() < 0.38:
                    out.append(rect(xx, yy, 4, 6, fill=MARI2, opacity=win_op))
    return out


# far row
x = 0
while x < 1200:
    w = R.randint(40, 90)
    h = R.randint(90, 210)
    body += tower(x, w, h, COBALT3, windows=False)
    x += w - 4
body.append(rect(0, SKY_BASE - 220, 1200, 220, fill=AMBER, opacity=0.12))


def empire_state(cx, base, s, color):
    """Stepped Art Deco setbacks, mast and spire."""
    parts = [
        rect(cx - 70 * s, base - 120 * s, 140 * s, 120 * s, fill=color),
        rect(cx - 52 * s, base - 330 * s, 104 * s, 215 * s, fill=color),
        rect(cx - 40 * s, base - 365 * s, 80 * s, 40 * s, fill=color),
        rect(cx - 28 * s, base - 392 * s, 56 * s, 30 * s, fill=color),
        rect(cx - 16 * s, base - 418 * s, 32 * s, 28 * s, fill=color),
        rect(cx - 9 * s, base - 455 * s, 18 * s, 40 * s, fill=color),
        poly([(cx - 4 * s, base - 455 * s), (cx + 4 * s, base - 455 * s), (cx + 1 * s, base - 540 * s),
              (cx - 1 * s, base - 540 * s)], fill=color),
    ]
    # vertical piers of light on the shaft
    for k in range(-3, 4):
        parts.append(rect(cx + k * 13 * s - 1.5 * s, base - 325 * s, 3 * s, 205 * s, fill=MARI2, opacity=0.35))
    parts.append(rect(cx - 16 * s, base - 418 * s, 32 * s, 4 * s, fill=SUN, opacity=0.8))
    return parts


def chrysler(cx, base, s, color):
    """Shaft topped by stacked arches and a needle spire."""
    parts = [rect(cx - 40 * s, base - 300 * s, 80 * s, 300 * s, fill=color)]
    for k in range(6):
        w = 36 - k * 5.5
        yb = base - 300 * s - k * 18 * s
        parts.append(path(f"M{cx - w * s},{yb} L{cx - w * s},{yb - 8 * s} A{w * s} {w * 1.1 * s} 0 0 1 {cx + w * s},{yb - 8 * s} "
                          f"L{cx + w * s},{yb} Z", fill=color))
        # triangular windows in each arch, lit
        for j in (-1, 0, 1):
            tx = cx + j * w * 0.55 * s
            parts.append(poly([(tx - 2.5 * s, yb - 6 * s), (tx + 2.5 * s, yb - 6 * s), (tx, yb - 13 * s)],
                              fill=SUN, opacity=0.75))
    parts.append(poly([(cx - 3 * s, base - 400 * s), (cx + 3 * s, base - 400 * s), (cx, base - 470 * s)], fill=color))
    return parts


# near row with landmarks
body += chrysler(150, SKY_BASE, 0.78, COBALT)
x = -10
for w, h in ((70, 170), (60, 230), (85, 150)):
    body += tower(x, w, h, COBALT2)
    x += w + 2
body += tower(225, 90, 250, COBALT2)
body += tower(560, 80, 180, COBALT)
body += empire_state(800, SKY_BASE, 0.86, COBALT)
body += tower(880, 70, 260, COBALT2)
body += tower(950, 110, 200, COBALT)
body += tower(1060, 60, 290, COBALT2)
body += tower(1118, 90, 170, COBALT)
body += tower(320, 70, 140, COBALT)
body += tower(660, 66, 120, COBALT2)

# ---------------- stage floor
body.append(rect(0, FLOOR, 1200, 260, fill="url(#floor)"))
body.append(rect(0, FLOOR, 1200, 260, fill="url(#floordots)", opacity=0.18))
body.append(rect(0, FLOOR - 4, 1200, 6, fill=MARI2, opacity=0.6))  # light catching the stage edge
# the sun's reflection streak on the polished floor
body.append(poly([(SUNX - 150, FLOOR), (SUNX + 150, FLOOR), (SUNX + 60, 900), (SUNX - 60, 900)], fill="url(#reflect)"))
for k in range(6):
    yy = FLOOR + 18 + k * k * 7
    body.append(rect(SUNX - 120 + k * 8, yy, 240 - k * 16, 3, fill=SUN, opacity=0.25))

# ---------------- Schumer at the lectern (sun behind him, throwing a long shadow toward the press)
SH = 410
SX, SY = 430, 830
LECT_X = SX - 30  # lectern stands in front of him, toward the reporters on the right

# long shadow: from his feet toward the lower right
body.append(poly([(SX - 50, SY + 4), (SX + 150, SY + 4), (SX + 330, 900), (SX + 40, 900)], fill="url(#shadow)"))

hx, hy = 1.5, -86
extra = [
    # grey fringe at the back and side of a thinning crown
    path(f"M{hx - 8.2},{hy - 1} Q{hx - 9.6},{hy + 4} {hx - 7},{hy + 6.5} Q{hx - 4.5},{hy + 4} {hx - 4},{hy + 0.5} Z",
         fill="#b9b4ac"),
    path(f"M{hx - 7.5},{hy - 4} Q{hx - 6},{hy - 8.2} {hx - 1},{hy - 8.6} Q{hx - 5},{hy - 6} {hx - 6},{hy - 2} Z",
         fill="#cdc8bf"),
    # glasses worn low on the nose
    path(f"M{hx + 4.2},{hy + 0.6} L{hx + 9},{hy + 0.6} L{hx + 8.6},{hy + 3.2} L{hx + 4.6},{hy + 3.2} Z", fill="none",
         stroke="#1b1b26", stroke_width=0.8),
    path(f"M{hx + 4.2},{hy + 0.8} L{hx - 4},{hy - 1.2}", stroke="#1b1b26", stroke_width=0.6),
    # rim light on the back edge of head and shoulders (sun behind)
    path(f"M{hx - 7.6},{hy - 3} A7.5 8.5 0 0 1 {hx + 2},{hy - 8.5}", stroke=CREAM, stroke_width=1.3, fill="none",
         opacity=0.9),
    path("M-10.5,-72 Q-11,-62 -9.5,-55", stroke=SUN, stroke_width=1.5, fill="none", opacity=0.8),
]
schumer = figure(SX, SY, SH, facing=1,
                 pose=Pose(back_arm=(35, 55), front_arm=(62, -18), back_leg=(-4, 0), front_leg=(6, 0), lean=4,
                           head_tilt=-4),
                 look=Look(skin="#f0c2a0", top="#1a2148", bottom="#161b3a", hair="#b9b4ac", hair_style="bald",
                           accent=VERM, long_tie=True, build=1.15, face="speak", extra=extra))
body.append(ellipse(SX + 8, SY - 0.80 * SH, 0.20 * SH, 0.17 * SH, fill=SUN, opacity=0.5, filter="url(#soft)"))
body.append(schumer)

# lectern: front face angled toward the reporters, microphones fanning out from the top
LT = SY - 0.47 * SH   # lectern top y, about at his waist
LW = 175
lect = [
    poly([(LECT_X, LT + 6), (LECT_X + LW, LT + 6), (LECT_X + LW - 14, SY + 10), (LECT_X + 14, SY + 10)], fill="url(#lectern)"),
    poly([(LECT_X - 16, LT - 10), (LECT_X + LW + 16, LT - 10), (LECT_X + LW + 8, LT + 10), (LECT_X - 8, LT + 10)], fill=WOOD3),
    rect(LECT_X - 16, LT - 12, LW + 32, 4, fill=SUN, opacity=0.8),
    rect(LECT_X + 30, LT + 50, LW - 60, 110, fill="none", stroke=MARI2, stroke_width=3, opacity=0.35),
    path(f"M{LECT_X + LW - 4},{LT + 10} L{LECT_X + LW - 16},{SY + 10}", stroke=INK, stroke_width=6, opacity=0.35),
]
body += lect
# microphones: short goosenecks from the lectern top, heads clustered just in front of his mouth (no logos)
MOUTH = (SX + 0.10 * SH, SY - 0.81 * SH)
mic_cols = [INK, "#2a2a33", VERM, "#3f6fd8", INK, "#f2f2f2", "#3a3a46"]
for i, mc in enumerate(mic_cols):
    bx = LECT_X + 60 + i * 12
    by = LT - 10
    tx = MOUTH[0] + 52 + (i % 3) * 10 + R.uniform(-3, 3)
    ty = MOUTH[1] + 40 + (i - 3) * 7 + R.uniform(-2, 2)
    body.append(path(f"M{bx},{by} Q{bx + 4},{(by + ty) / 2} {tx},{ty}", stroke="#14141c", stroke_width=3.5,
                     fill="none"))
for i, mc in enumerate(mic_cols):
    tx = MOUTH[0] + 52 + (i % 3) * 10
    ty = MOUTH[1] + 40 + (i - 3) * 7
    body.append(ellipse(tx, ty, 10, 7, fill=mc, transform=f"rotate({-160 + i * 8} {tx} {ty})"))
    if i % 3 == 1:
        body.append(rect(tx - 4, ty + 4, 12, 12, fill=mc, rx=1.5, opacity=0.95))

# ---------------- press pack: dark foreground silhouettes on the right, seen from behind, cameras raised


def reporter(x, y, h, item=None, arm=(85, -60), look_kw=None):
    look_kw = look_kw or {}
    look = Look(top=look_kw.get("top", "#141a3d"), bottom="#0d112b", skin=look_kw.get("skin", "#5a3825"),
                hair=look_kw.get("hair", "#0f0f18"), hair_style=look_kw.get("hs", "short"),
                build=look_kw.get("build", 1.1))
    return figure(x, y, h, facing=-1, pose=Pose(back_arm=(70, -40), front_arm=arm, lean=6, head_tilt=-6),
                  look=look, hand_items={"front": item} if item else None)


def camera():
    return group([rect(-4, -12, 24, 16, rx=2, fill="#07091c"), circle(22, -4, 7, fill="#20264a"),
                  circle(22, -4, 3.5, fill=COBALT3), rect(2, -17, 8, 5, fill="#07091c")])


def handmic():
    return group([rect(-2, -3, 18, 5, rx=2, fill="#07091c"), ellipse(19, -0.5, 6, 5, fill="#07091c")])


press = [
    (1010, 870, 300, camera(), (90, -70), {"top": "#151b40", "skin": "#c98e6b", "hair": "#2a1d18"}),
    (760, 900, 330, handmic(), (95, -15), {"top": "#22193a", "skin": "#7d4f35", "hair": "#1e1512", "hs": "bun"}),
    (1140, 900, 360, None, (40, 30), {"top": "#0f1433", "skin": "#e0a982", "hair": "#6b4a2e", "hs": "cap"}),
    (880, 920, 360, camera(), (88, -75), {"top": "#1a1438", "skin": "#a86f4c", "hair": "#111", "build": 1.25}),
]
for (px, py, h, item, a, kw) in press:
    body.append(reporter(px, py, h, item, a, kw))
    # rim light on the shoulders facing the sun
    body.append(path(f"M{px - 0.12 * h},{py - 0.75 * h} Q{px - 0.03 * h},{py - 0.79 * h} {px + 0.05 * h},{py - 0.78 * h}",
                     stroke=MARI2, stroke_width=2.2, fill="none", opacity=0.6))

# a boom microphone reaching in from the top right toward him
body.append(path(f"M1200,250 L{MOUTH[0] + 120},{MOUTH[1] - 70}", stroke="#0b0e26", stroke_width=6))
body.append(ellipse(MOUTH[0] + 105, MOUTH[1] - 62, 26, 11, fill="#2a2f55",
                    transform=f"rotate(-14 {MOUTH[0] + 105} {MOUTH[1] - 62})"))

# camera flashes
for (fx, fy, fr) in ((1048, 600, 60), (925, 600, 50)):
    body.append(circle(fx, fy, fr, fill="url(#flash)"))
    body.append(path(f"M{fx},{fy - fr * 0.7} L{fx + 4},{fy - 4} L{fx + fr * 0.7},{fy} L{fx + 4},{fy + 4} L{fx},{fy + fr * 0.7} "
                     f"L{fx - 4},{fy + 4} L{fx - fr * 0.7},{fy} L{fx - 4},{fy - 4} Z", fill="#ffffff", opacity=0.9))

# foreground framing: dark shoulders and heads cropped at bottom-left
for (cx, cy, r) in ((70, 880, 110), (215, 905, 95)):
    body.append(ellipse(cx, cy + 40, r * 1.5, r * 0.8, fill=INK))
    body.append(circle(cx + 10, cy - r * 0.55, r * 0.45, fill=INK))
    body.append(path(f"M{cx + 10 + r * 0.45 * 0.2},{cy - r * 0.55 - r * 0.44} A{r * 0.45} {r * 0.45} 0 0 1 {cx + 10 + r * 0.45},{cy - r * 0.55}",
                     stroke=MARI2, stroke_width=2.5, fill="none", opacity=0.55))

body.append(rect(0, 780, 1200, 120, fill="url(#fg)", opacity=0.5))
body.append(grain_overlay(opacity=0.3))

title = "A long shadow at sundown: Chuck Schumer won't seek reelection"
desc = ("Graphic poster editorial illustration. Senate Democratic leader Chuck Schumer, drawn from documented traits "
        "(thinning grey hair, glasses low on his nose, dark suit with a red tie), speaks at a wooden lectern "
        "crowded with microphones. Behind him a giant marigold sun sinks behind a cobalt-blue Manhattan skyline with "
        "the silhouettes of the Empire State and Chrysler buildings, and the low light throws his long shadow across "
        "the stage toward reporters. In the dark foreground, reporters and photographers seen from behind raise "
        "cameras and a microphone, with a TV camera on a tripod, a boom mic and camera flashes. It represents "
        "Schumer's announcement at a news conference in New York City on Dec. 6, 2026, that he will not seek "
        "reelection in 2028. The sunset and skyline are a symbolic backdrop, not a depiction of the real venue.")
save(document(defs, body, title, desc), OUT)
