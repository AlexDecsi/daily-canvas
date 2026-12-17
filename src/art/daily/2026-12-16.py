"""Daily artwork, 2026-12-16: Russia and Ukraine hold the war's biggest prisoner swap as US envoys watch.

Visual idea: a road home through the snow. A diagonal view down a long snowy border road at dusk: a convoy of
buses and an ambulance, headlights blazing, comes through a raised striped checkpoint barrier; in the
foreground, freed men wrapped in blue-and-yellow flags step into the light and are greeted by soldiers, one with
a phone to his ear; two small dark-coated envoys watch from beside the checkpoint hut.

Verified (brief): on Dec. 16, the second day of the exchange, Russia and Ukraine each released 502 prisoners at
the snowy Novaya Guta crossing on the Belarus-Ukraine border; prisoners came by bus and ambulance; Witkoff and
Kushner went to the crossing to witness it; freed Ukrainian soldiers were greeted by soldiers, many wrapped in
Ukrainian flags and calling loved ones (PBS/AP; CBS; ABC). Drawn: generic freed men, soldiers, buses, an
ambulance, a checkpoint, two generic envoys in overcoats (not likenesses). Not drawn: Russian flags, the
negotiators' meeting, weapons, injuries, legible text or markings.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-16"
R = rng(20261216)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: winter dusk indigo and violet, snow lavender-white, warm headlight amber;
# accent: the Ukrainian flag's blue and yellow
INDIGO, VIOLET, ROSE, PEACH = "#1d1f4a", "#4b3f7d", "#b77ba0", "#f3c6a5"
SNOW, SNOW_S, SNOW_D = "#eef0fb", "#c3c4e6", "#8e8fc4"
PINE, PINE_D = "#2a2d5a", "#1b1d40"
AMBER, AMBER_L = "#ffc85a", "#fff1c4"
UA_BLUE, UA_YEL = "#1f5fd1", "#ffd500"
OLIVE, OLIVE_D = "#55603a", "#3c4428"
INK = "#14142e"

HZ = 360                    # horizon
VP = (830, HZ)              # vanishing point of the road

defs = [
    linear("sky", [(0, INDIGO), (0.45, VIOLET), (0.8, ROSE), (1, PEACH)]),
    linear("snowfield", [(0, "#cfcdeb"), (0.4, SNOW_S), (1, SNOW)]),
    linear("road", [(0, "#a9a7d6"), (1, "#d9d9f2")]),
    radial("glow", [(0, AMBER_L), (0.25, "#ffd98acc"), (1, "#ffc85a00")]),
    radial("moonglow", [(0, "#fff6e8"), (0.3, "#ffe9d0aa"), (1, "#ffe9d000")]),
    linear("beam", [(0, "#fff1c4cc"), (1, "#fff1c400")], x2=0, y2=1),
    linear("busside", [(0, "#e9e4d8"), (1, "#b9b3c9")], x2=1, y2=0),
    halftone("dots", "#ffffff", dot=1.4, spacing=8),
    halftone("dotsdark", INDIGO, dot=1.3, spacing=7),
    grain_filter(),
]
body = []


def along(p, t):
    """Point a fraction t of the way from p toward the vanishing point."""
    return (p[0] + (VP[0] - p[0]) * t, p[1] + (VP[1] - p[1]) * t)


# ---------------- sky, low winter sun glow, snowfall
body.append(rect(0, 0, 1200, HZ + 5, fill="url(#sky)"))
body.append(rect(0, 0, 1200, HZ, fill="url(#dots)", opacity=0.10))
body.append(circle(VP[0] + 10, HZ - 20, 260, fill="url(#moonglow)", opacity=0.85))
body.append(circle(VP[0] + 10, HZ - 20, 60, fill="#ffe2c4", opacity=0.9))

for cy, x0, x1, col, op in ((120, -40, 700, "#2b2a5e", 0.7), (175, 420, 1260, "#5a4a88", 0.55),
                            (250, -40, 560, "#8a6a9c", 0.45), (290, 760, 1260, "#c18aa0", 0.4)):
    body.append(path(f"M{x0},{cy} Q{(x0 + x1) / 2},{cy - 26} {x1},{cy} Q{(x0 + x1) / 2},{cy + 14} {x0},{cy} Z",
                     fill=col, opacity=op))

# distant pine forest on both sides of the road (the border is wooded and flat)
def pines(x0, x1, base, hmin, hmax, color, step):
    parts = []
    x = x0
    while x < x1:
        h = R.uniform(hmin, hmax)
        w = h * 0.36
        parts.append(poly([(x, base - h), (x - w, base), (x + w, base)], fill=color))
        x += step * R.uniform(0.6, 1.2)
    return group(parts)

body.append(pines(-20, 780, HZ + 4, 24, 60, PINE, 16))
body.append(pines(880, 1220, HZ + 4, 24, 64, PINE, 16))
body.append(pines(-20, 700, HZ + 8, 40, 90, PINE_D, 26))
body.append(pines(960, 1220, HZ + 8, 40, 96, PINE_D, 26))

# ---------------- snowfield and road
body.append(rect(0, HZ, 1200, 900 - HZ, fill="url(#snowfield)"))
road = [(VP[0] - 14, HZ), (VP[0] + 14, HZ), (1010, 900), (-260, 900)]
body.append(poly(road, fill="url(#road)"))
# tyre tracks converging on the vanishing point
for bx in (-120, 60, 520, 760):
    body.append(path(f"M{bx},900 L{VP[0] + (bx - 375) * 0.012:.1f},{HZ}", stroke=SNOW_D, stroke_width=7, opacity=0.35,
                     fill="none"))
# snowbanks along the road edges
body.append(path(f"M{VP[0] + 16},{HZ} L1030,900 L1200,900 L1200,880 Q1080,760 {VP[0] + 40},{HZ} Z", fill=SNOW))
body.append(path(f"M{VP[0] - 16},{HZ} L-260,900 L-300,900 L0,640 Q400,450 {VP[0] - 40},{HZ} Z", fill=SNOW, opacity=0.6))

# ---------------- checkpoint: striped barrier (raised), hut, lamp post
BAR_Y = 492
# post on the right roadside
body.append(rect(905, BAR_Y - 60, 16, 62, fill=INK))
# raised barrier arm, pivoting at the post, angled up into the sky
arm_len = 300
ang = math.radians(-62)
ax, ay = 913, BAR_Y - 52
ex, ey = ax - arm_len * math.cos(ang) * -1 * -1, ay + arm_len * math.sin(ang)
ex = ax - arm_len * math.cos(ang)
segs = 10
for i in range(segs):
    t0, t1 = i / segs, (i + 1) / segs
    p0 = (ax + (ex - ax) * t0, ay + (ey - ay) * t0)
    p1 = (ax + (ex - ax) * t1, ay + (ey - ay) * t1)
    body.append(path(f"M{p0[0]:.1f},{p0[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f}",
                     stroke="#d8323a" if i % 2 == 0 else "#f6f2ea", stroke_width=11))
body.append(circle(ax, ay, 9, fill=INK))
# hut
HX, HY = 960, BAR_Y + 4
body.append(rect(HX, HY - 110, 120, 110, fill="#3b3a6e"))
body.append(poly([(HX - 12, HY - 110), (HX + 132, HY - 110), (HX + 120, HY - 128), (HX, HY - 128)], fill=SNOW))
body.append(rect(HX + 14, HY - 88, 92, 44, fill=AMBER, opacity=0.95))
body.append(rect(HX + 58, HY - 88, 4, 44, fill="#3b3a6e"))
body.append(circle(HX + 60, HY - 66, 80, fill="url(#glow)", opacity=0.6))
# window light falling on the snow
body.append(poly([(HX + 14, HY), (HX + 106, HY), (HX + 170, HY + 70), (HX - 30, HY + 70)], fill=AMBER, opacity=0.18))
# lamp post with a cone of light
LPX = 600
body.append(rect(LPX - 4, 230, 8, 230, fill=INK))
body.append(path(f"M{LPX},232 Q{LPX - 6},214 {LPX - 34},214", stroke=INK, stroke_width=6, fill="none"))
body.append(ellipse(LPX - 38, 218, 14, 6, fill=AMBER_L))
body.append(poly([(LPX - 48, 222), (LPX - 28, 222), (LPX + 30, 470), (LPX - 110, 470)], fill="url(#beam)", opacity=0.55))

# ---------------- convoy: buses and an ambulance coming toward the viewer, headlights on
def vehicle(fx, fy, w, h, length, body_col, side_col, stripe=None, windows=True):
    """A vehicle seen from front three-quarters. (fx, fy) = front-left bottom corner; the side recedes to VP."""
    out = []
    fl_b = (fx, fy)
    fr_b = (fx + w, fy)
    fr_t = (fx + w, fy - h)
    fl_t = (fx, fy - h)
    # side face recedes from the front-right edge toward the VP
    br_b = along(fr_b, length)
    br_t = along(fr_t, length)
    out.append(poly([fr_b, fr_t, br_t, br_b], fill=side_col))
    if windows:
        n = 6
        for i in range(n):
            t0 = 0.08 + i * (0.84 / n)
            t1 = t0 + 0.84 / n * 0.75
            a0, a1 = along((fx + w, fy - h * 0.92), length * t0), along((fx + w, fy - h * 0.92), length * t1)
            b0, b1 = along((fx + w, fy - h * 0.55), length * t0), along((fx + w, fy - h * 0.55), length * t1)
            out.append(poly([a0, a1, b1, b0], fill=AMBER, opacity=0.85))
    if stripe:
        s0, s1 = along((fx + w, fy - h * 0.42), 0), along((fx + w, fy - h * 0.42), length)
        s2, s3 = along((fx + w, fy - h * 0.34), length), along((fx + w, fy - h * 0.34), 0)
        out.append(poly([s0, s1, s2, s3], fill=stripe))
    # roof
    out.append(poly([fl_t, fr_t, br_t, along(fl_t, length)], fill=SNOW))
    # front face
    out.append(rect(fx, fy - h, w, h, rx=w * 0.06, fill=body_col))
    out.append(rect(fx + w * 0.08, fy - h * 0.9, w * 0.84, h * 0.42, rx=w * 0.04, fill="#2c2e5e"))
    out.append(rect(fx + w * 0.1, fy - h * 0.88, w * 0.3, h * 0.1, fill="#ffffff", opacity=0.25))
    if stripe:
        out.append(rect(fx, fy - h * 0.42, w, h * 0.08, fill=stripe))
    # headlights and their glow
    for hx in (fx + w * 0.16, fx + w * 0.84):
        out.append(circle(hx, fy - h * 0.2, w * 0.07, fill=AMBER_L))
        out.append(circle(hx, fy - h * 0.2, w * 0.45, fill="url(#glow)", opacity=0.8))
    # wheels
    out.append(rect(fx + w * 0.06, fy - 2, w * 0.18, h * 0.08, fill=INK))
    out.append(rect(fx + w * 0.76, fy - 2, w * 0.18, h * 0.08, fill=INK))
    return group(out)


# a long chain of vehicles receding to the horizon, headlights on (far to near)
def road_point(y, offset):
    k = (y - HZ) / (900 - HZ)
    return VP[0] + (375 - VP[0]) * k + offset * k, k

convoy = [  # (y of front bottom, lateral offset at full scale, kind)
    (368, 330, "bus"), (374, 330, "bus"), (386, 330, "amb"), (412, 330, "bus"), (455, 330, "amb"),
    (595, 330, "bus"),
]
for y, off, kind in convoy:
    cx, k = road_point(y, off)
    if kind == "bus":
        w, h = 290 * k, 250 * k
        body.append(poly([(cx - w * 0.3, y - h * 0.15), (cx + w * 0.3, y - h * 0.15), (cx + w * 2.2, y + h * 2.4),
                          (cx - w * 2.2, y + h * 2.4)], fill="url(#beam)", opacity=0.35))
        body.append(vehicle(cx - w / 2, y, w, h, 0.42, "#e2dccb", "url(#busside)"))
    else:
        w, h = 220 * k, 200 * k
        body.append(vehicle(cx - w / 2, y, w, h, 0.32, "#f4f4f8", "#d6d6ea", stripe="#d8323a", windows=False))

# ---------------- envoys: two dark overcoats by the hut, watching the road
for x, h, hair in ((1010, 118, "#cfc9c2"), (1046, 124, "#2a1d18")):
    body.append(figure(x, BAR_Y + 64, h, facing=-1,
                       pose=Pose(back_arm=(-4, 8), front_arm=(6, 10), head_tilt=2),
                       look=Look(skin="#eec6a8", top="#15163a", bottom="#101030", hair=hair, hair_style="short",
                                 coat=True, accent="#9aa0c8", build=1.12)))
# their long shadows
body.append(poly([(990, BAR_Y + 64), (1060, BAR_Y + 64), (950, BAR_Y + 100), (880, BAR_Y + 100)], fill=SNOW_D,
                 opacity=0.4))

# ---------------- foreground: freed men in flags greeted by soldiers
def flag_cape():
    """A Ukrainian flag wrapped over the shoulders, in the figure's local frame (facing +x)."""
    return [
        path("M-12,-81 Q-4,-86 3,-80 L3,-60 Q-6,-57 -17,-60 Z", fill=UA_BLUE),
        path("M-17,-60 Q-6,-57 3,-60 L2,-44 Q-8,-34 -21,-28 Z", fill=UA_YEL),
        path("M-12,-81 Q-18,-62 -21,-28 L-17,-60 Z", fill="#174aa6"),
    ]


def freed(x, y, h, facing, pose, skin, hair, phone=False, face=None):
    extra = flag_cape()
    items = {"front": rect(-2.5, -6, 5, 9, rx=1, fill="#111")} if phone else None
    return figure(x, y, h, facing=facing, pose=pose,
                  look=Look(skin=skin, top="#6b6a58", bottom="#4a4a40", shoes="#1d1b22", hair=hair,
                            hair_style="short", face=face, extra=extra), hand_items=items)


def soldier(x, y, h, facing, pose, skin, face=None):
    return figure(x, y, h, facing=facing, pose=pose,
                  look=Look(skin=skin, top=OLIVE, bottom=OLIVE_D, shoes="#1b1a14", hair=OLIVE_D,
                            hair_style="cap", face=face))


GY = 880
body.append(ellipse(790, 600, 330, 120, fill="url(#glow)", opacity=0.45))
# long shadows thrown toward the viewer by the convoy's headlights behind the people
for fx, fy, w, L in ((250, GY - 6, 34, 160), (355, GY, 34, 160), (520, GY - 40, 30, 200), (655, GY - 150, 22, 230),
                     (700, GY - 150, 22, 230), (742, GY - 150, 20, 220)):
    dx = (fx - VP[0]) * 0.5
    body.append(poly([(fx - w, fy), (fx + w, fy), (fx + dx + w * 1.8, fy + L), (fx + dx - w * 1.8, fy + L)],
                     fill=SNOW_D, opacity=0.38))
# group 1: embrace (freed man and soldier facing each other, arms around)
body.append(soldier(250, GY - 6, 322, 1, Pose(back_arm=(-14, 10), front_arm=(78, 34), back_leg=(-12, -6), front_leg=(14, -4), lean=4, head_tilt=4), "#d9a07c", face="smile"))
body.append(freed(355, GY, 336, 1, Pose(back_arm=(-16, 14), front_arm=(20, 30), back_leg=(-14, -6), front_leg=(16, -4), head_tilt=-6), "#efc3a4", "#3a2a20",
                  face="smile"))
# group 2: a freed man on the phone, walking toward us
body.append(freed(520, GY - 40, 290, -1, Pose(back_arm=(-20, 10), front_arm=(130, 113), back_leg=(-14, -6),
                                             front_leg=(16, -4), head_tilt=6), "#e8b48f", "#5a3a26", phone=True,
                  face="smile"))
# group 3: freed men stepping down from the convoy, further back
for x, h, skin in ((700, 210, "#f0c8a6"), (742, 196, "#c98e6b")):
    body.append(freed(x, GY - 150, h, -1, Pose(back_arm=(-10, 10), front_arm=(14, 10), back_leg=(-12, -4),
                                               front_leg=(12, -2)), skin, "#2a1d18"))
body.append(soldier(655, GY - 150, 220, 1, Pose(back_arm=(-6, 10), front_arm=(60, 30)), "#8d5a3b"))

# ---------------- falling snow
flakes = []
for _ in range(170):
    x, y = R.uniform(0, 1200), R.uniform(0, 900)
    r = R.uniform(1.2, 3.4)
    flakes.append(circle(x, y, r, fill="#ffffff", opacity=R.uniform(0.5, 0.95)))
body.append(group(flakes))

body.append(grain_overlay(opacity=0.3))

TITLE = "The war's biggest prisoner swap, in the snow at the border"
DESC = ("Editorial illustration. At dusk on a snowy border road lined with pines, a long convoy of buses with glowing "
        "headlights passes a raised red-and-white checkpoint barrier. In the foreground, freed "
        "Ukrainian prisoners wrapped in blue-and-yellow flags are greeted and embraced by soldiers; one walks "
        "toward the viewer smiling with a phone to his ear. Beside the lit checkpoint hut, two small men in dark "
        "overcoats watch, representing the US envoys who witnessed the exchange between Russia and Ukraine at the "
        "Belarus-Ukraine border. Figures are generic, not portraits.")

save(document(defs, body, TITLE, DESC), OUT)
