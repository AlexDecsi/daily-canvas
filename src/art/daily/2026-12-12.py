"""Daily artwork, 2026-12-12: blasts level the Prva Iskra explosives factory in Baric, Serbia.

Visual idea: the night the sky turned orange. A low view down a Baric street before dawn: houses with blown-out
windows and stripped roofs frame the street, residents walk toward us as the town is evacuated, long shadows
thrown at our feet by the glow; firefighters in the middle distance aim hoses at the leveled plant, where a
towering column of fire and smoke rises over the Sava. Faint concentric rings in the sky are a plainly
illustrative sign of the blast wave that registered as a tremor.

Verified (brief): early Saturday, Dec. 12, explosions leveled the state-owned Prva Iskra explosives factory in
Baric, on the Sava southwest of Belgrade; at least 11 dead and more than 1,700 treated; windows blown out and roofs
ripped off houses; the settlement evacuated; firefighters fought the blaze (AP, ABC News, CNBC).
Drawn: generic residents and firefighters, generic houses and plant ruins. Not drawn: casualties, injuries,
officials, text, flags, any cause.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-12"
R = rng(20261212)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: teal-black night, ember orange and red, fire yellow-white; smoke umber; accent: white-hot core
NIGHT, NIGHT2, TEAL, TEAL2 = "#071419", "#0d2229", "#16363d", "#24525a"
EMBER, ORANGE, AMBER, GOLD, WHITE = "#c7361b", "#ff6a1f", "#ff9a2e", "#ffc94a", "#fff3cf"
SMOKE, SMOKE2, SMOKE3 = "#1b1416", "#33221f", "#5a3427"
WALL, WALL_LIT, ROOF = "#2a3236", "#b9673a", "#3a1d18"

BX, BY = 760, 560        # heart of the blast, on the horizon
HORIZON = 568

defs = [
    linear("sky", [(0, NIGHT), (0.45, NIGHT2), (0.72, "#4a1e16"), (1, EMBER)]),
    radial("glow", [(0, WHITE), (0.12, GOLD), (0.35, ORANGE), (0.7, "#7a2414"), (1, "#7a2414")], r=0.5),
    linear("river", [(0, "#ff8a2a"), (0.4, "#7a2a18"), (1, NIGHT2)]),
    linear("road", [(0, "#7a3a22"), (0.35, "#3a2420"), (1, "#0d1215")]),
    linear("plume", [(0, SMOKE), (0.6, SMOKE2), (0.88, SMOKE3), (1, EMBER)]),
    blur("soft", 14),
    blur("soft2", 5),
    halftone("dots", "#ff8a2a", dot=1.6, spacing=9, angle=30),
    grain_filter(),
]
body = []

# --- sky ---
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, 560, fill="url(#dots)", opacity=0.10))
# blast-wave rings (illustrative)
for i, rr in enumerate((230, 330, 450, 590)):
    body.append(circle(BX, BY, rr, fill="none", stroke=GOLD, stroke_width=3 - i * 0.5, opacity=0.22 - i * 0.04))
# a few cold stars high up, fading into the glow
for _ in range(40):
    x, y = R.uniform(0, 1200), R.uniform(10, 230)
    body.append(circle(x, y, R.uniform(0.8, 1.8), fill="#d8eef0", opacity=R.uniform(0.3, 0.7)))

# --- background glow and plume ---
body.append(ellipse(BX, BY - 40, 420, 300, fill="url(#glow)", opacity=0.75, filter="url(#soft)"))


def billow(cx, cy, w, h, n, rmin, rmax, fill, opacity=1.0):
    parts = []
    for _ in range(n):
        parts.append(circle(cx + R.uniform(-w / 2, w / 2), cy + R.uniform(-h / 2, h / 2), R.uniform(rmin, rmax),
                            fill=fill))
    return group(parts, opacity=opacity)


# the column: not a tidy mushroom but a ragged, wind-bent pillar drifting east, lit from beneath
body.append(path(f"M{BX - 80} {BY} Q{BX - 70} {BY - 150} {BX - 40} {BY - 260} Q{BX - 10} {BY - 360} {BX + 60} {BY - 430} "
                 f"L{BX + 230} {BY - 400} Q{BX + 140} {BY - 330} {BX + 110} {BY - 230} Q{BX + 80} {BY - 120} {BX + 90} {BY} Z",
                 fill="url(#plume)"))
body.append(billow(BX + 150, BY - 440, 300, 120, 22, 34, 70, SMOKE))
body.append(billow(BX + 300, BY - 470, 260, 70, 12, 24, 50, SMOKE, opacity=0.85))
body.append(billow(BX + 430, BY - 490, 220, 40, 8, 16, 34, SMOKE2, opacity=0.6))
body.append(billow(BX + 60, BY - 330, 170, 120, 14, 26, 50, SMOKE2))
body.append(billow(BX + 20, BY - 200, 150, 110, 12, 22, 44, SMOKE3, opacity=0.85))
body.append(billow(BX, BY - 100, 140, 80, 10, 18, 36, "#8a3a1f", opacity=0.8))
# smaller secondary fires along the ruined plant
for fx in (BX - 200, BX - 150, BX + 160, BX + 215):
    body.append(billow(fx, BY - 8, 40, 14, 5, 7, 14, ORANGE))
    body.append(billow(fx, BY - 4, 24, 8, 3, 5, 9, GOLD))
# embers lifting into the dark
for _ in range(60):
    ex, ey = BX + R.uniform(-160, 380), BY - R.uniform(60, 420)
    body.append(circle(ex, ey, R.uniform(1, 2.6), fill=R.choice([GOLD, AMBER, WHITE]), opacity=R.uniform(0.5, 0.95)))
# fire at the base
body.append(billow(BX, BY - 40, 220, 70, 16, 18, 42, ORANGE))
body.append(billow(BX, BY - 30, 150, 40, 12, 14, 30, GOLD))
body.append(ellipse(BX, BY - 22, 70, 26, fill=WHITE, opacity=0.9, filter="url(#soft2)"))

# --- leveled plant: broken walls and twisted beams on the horizon ---
ruins = []
x = BX - 260
while x < BX + 270:
    w = R.uniform(18, 46)
    h = R.uniform(8, 46) if abs(x - BX) > 60 else R.uniform(4, 18)
    top = HORIZON - h
    ruins.append(path(f"M{x:.0f} {HORIZON} L{x:.0f} {top:.0f} L{x + w * 0.4:.0f} {top + R.uniform(-8, 8):.0f} "
                      f"L{x + w * 0.7:.0f} {top + R.uniform(0, 14):.0f} L{x + w:.0f} {top + R.uniform(-4, 10):.0f} "
                      f"L{x + w:.0f} {HORIZON} Z", fill=SMOKE))
    x += w + R.uniform(-4, 10)
for bx in (BX - 190, BX - 120, BX + 130, BX + 205):
    ruins.append(path(f"M{bx} {HORIZON - 4} L{bx + R.uniform(-6, 6):.0f} {HORIZON - 70} "
                      f"L{bx + R.uniform(10, 30):.0f} {HORIZON - 88}", fill="none", stroke=SMOKE, stroke_width=5,
                      stroke_linecap="round"))
# a broken stack
ruins.append(path(f"M{BX + 236} {HORIZON} L{BX + 240} {HORIZON - 120} L{BX + 252} {HORIZON - 112} "
                  f"L{BX + 258} {HORIZON - 126} L{BX + 262} {HORIZON} Z", fill=SMOKE))
body += ruins

# --- the Sava: a band to the left, mirroring the fire ---
body.append(path(f"M0 {HORIZON + 2} L{BX - 260} {HORIZON + 2} L{BX - 330} 640 L0 650 Z", fill="url(#river)"))
for i in range(9):
    y = HORIZON + 10 + i * 8
    x0 = R.uniform(40, 300)
    body.append(path(f"M{x0:.0f} {y} L{x0 + R.uniform(60, 180):.0f} {y}", stroke=GOLD, stroke_width=2,
                     opacity=0.5 - i * 0.04))
# far bank trees
body.append(path(f"M0 {HORIZON + 2} " + " ".join(f"L{x} {HORIZON - 10 - (x * 7 % 13)}" for x in range(0, 440, 20))
                 + f" L440 {HORIZON + 2} Z", fill=NIGHT2))

# --- ground and street ---
body.append(path(f"M0 640 L{BX - 330} 640 L{BX + 400} 610 L1200 600 L1200 900 L0 900 Z", fill=TEAL))
body.append(path(f"M0 640 L{BX - 330} 640 L{BX + 400} 610 L1200 600 L1200 680 L0 700 Z", fill=AMBER, opacity=0.12))
VPX, VPY = 740, 600
body.append(path(f"M{VPX - 40} {VPY} L{VPX + 40} {VPY} L1060 900 L260 900 Z", fill="url(#road)"))
# kerbs
body.append(path(f"M{VPX - 40} {VPY} L260 900", stroke="#8a4a2a", stroke_width=5, opacity=0.7))
body.append(path(f"M{VPX + 40} {VPY} L1060 900", stroke="#8a4a2a", stroke_width=5, opacity=0.7))
# glow pooling on the wet road
body.append(path(f"M{VPX - 14} {VPY} L{VPX + 14} {VPY} L780 900 L640 900 Z", fill=AMBER, opacity=0.25))

# --- middle ground: fire engine and firefighters aiming hoses at the ruins ---
FX, FY = 930, 628
mg = [
    rect(FX, FY - 44, 150, 38, rx=4, fill="#7a1410"),
    rect(FX + 104, FY - 62, 46, 22, rx=3, fill="#7a1410"),
    rect(FX + 112, FY - 58, 30, 12, fill=GOLD, opacity=0.5),
    rect(FX + 6, FY - 52, 96, 6, fill="#b9b9b0"),
    circle(FX + 30, FY - 4, 10, fill=NIGHT), circle(FX + 120, FY - 4, 10, fill=NIGHT),
    circle(FX + 140, FY - 64, 5, fill="#4fb3ff"), circle(FX + 140, FY - 64, 14, fill="#4fb3ff", opacity=0.25),
]
body += mg
FF = Look(skin="#b98a6b", top="#1f2a2e", bottom="#1a2226", hair="#151a1c", hair_style="firehat", vest=True,
          build=1.15)
hose_arm = Pose(back_arm=(60, 20), front_arm=(75, -10), lean=6, front_leg=(18, -10), back_leg=(-14, 0))
for i, (hx, hy, hh) in enumerate(((880, 640, 74), (848, 644, 70), (1010, 636, 66))):
    body.append(figure(hx, hy, hh, facing=-1, pose=hose_arm, look=FF))
# water arcs toward the fire
for (sx, sy), (ex, ey), lift in (((858, 590), (BX + 50, BY - 36), 70), ((826, 596), (BX - 20, BY - 16), 40),
                                 ((982, 588), (BX + 140, BY - 40), 110)):
    mx, my = (sx + ex) / 2, min(sy, ey) - lift
    body.append(path(f"M{sx} {sy} Q{mx} {my} {ex} {ey}", fill="none", stroke="#cfe9ff", stroke_width=3.5,
                     opacity=0.75))
    body.append(path(f"M{sx} {sy} Q{mx} {my} {ex} {ey}", fill="none", stroke="#cfe9ff", stroke_width=9,
                     opacity=0.15))


# --- houses framing the street (damaged: blown-out windows, stripped roofs) ---
def house(x, base, w, h, roof_h, lit_side, scale_shards=1.0):
    parts = []
    parts.append(rect(x, base - h, w, h, fill=WALL))
    # glow on the face that looks toward the fire
    lx = x + w - w * 0.18 if lit_side == "right" else x
    parts.append(rect(lx, base - h, w * 0.18, h, fill=WALL_LIT, opacity=0.8))
    parts.append(rect(x, base - h, w, h, fill="url(#dots)", opacity=0.35))
    # roof: tiles with a gap torn open to the rafters
    peak = x + w / 2
    parts.append(path(f"M{x - 14} {base - h} L{peak} {base - h - roof_h} L{x + w + 14} {base - h} Z", fill=ROOF))
    gx = peak + (w * 0.08 if lit_side == "right" else -w * 0.32)
    gw = w * 0.26
    parts.append(path(f"M{gx} {base - h - 6} L{gx + gw * 0.2} {base - h - roof_h * 0.6} L{gx + gw * 0.6} "
                      f"{base - h - roof_h * 0.7} L{gx + gw} {base - h - roof_h * 0.35} L{gx + gw * 0.9} {base - h - 4} Z",
                      fill=GOLD, opacity=0.55))
    for k in range(5):
        rx_ = gx + gw * (0.12 + k * 0.18)
        parts.append(path(f"M{rx_:.0f} {base - h - 4} L{rx_ + 4:.0f} {base - h - roof_h * 0.62:.0f}", stroke=SMOKE,
                          stroke_width=3))
    # windows: dark, glassless, with jagged shards left in the frames
    ww, wh = w * 0.2, h * 0.32
    for wx in (x + w * 0.16, x + w * 0.62):
        wy = base - h * 0.72
        parts.append(rect(wx - 4, wy - 4, ww + 8, wh + 8, fill="#d8c9b4"))
        parts.append(rect(wx, wy, ww, wh, fill=NIGHT))
        parts.append(path(f"M{wx} {wy} L{wx + ww * 0.35:.0f} {wy} L{wx + ww * 0.12:.0f} {wy + wh * 0.4:.0f} Z",
                          fill="#9fd6e0", opacity=0.6))
        parts.append(path(f"M{wx + ww} {wy + wh} L{wx + ww * 0.7:.0f} {wy + wh} L{wx + ww:.0f} {wy + wh * 0.55:.0f} Z",
                          fill="#9fd6e0", opacity=0.6))
        parts.append(rect(wx + ww * 0.47, wy, ww * 0.06, wh, fill="#d8c9b4"))
    # door
    parts.append(rect(x + w * 0.42, base - h * 0.42, w * 0.16, h * 0.42, fill="#3b2a22"))
    # broken glass glinting on the pavement below
    for _ in range(int(10 * scale_shards)):
        sx = x + R.uniform(0, w)
        sy = base + R.uniform(4, 30 * scale_shards)
        s = R.uniform(2, 5) * scale_shards
        parts.append(path(f"M{sx:.0f} {sy:.0f} l{s:.1f} {-s * 0.6:.1f} l{s * 0.5:.1f} {s:.1f} Z", fill=GOLD,
                          opacity=0.8))
    return group(parts)


# left side, receding
body.append(house(500, 612, 90, 52, 34, "right", 0.4))
body.append(house(340, 640, 150, 90, 56, "right", 0.6))
body.append(house(-40, 720, 330, 210, 120, "right", 1.0))
# right side
body.append(house(1110, 720, 260, 180, 100, "left", 1.0))
# fence and a lamp post with its light knocked out, near right
body.append(path("M1060 900 L1080 610", stroke=NIGHT, stroke_width=8))
body.append(path("M1080 612 L1040 606", stroke=NIGHT, stroke_width=6))

# --- foreground: residents walking out of town, toward us, backlit with long shadows ---
people = [
    # (x, y, height, look, pose, item)
    (560, 800, 230, Look(skin="#d9a77f", top="#3d5f6a", bottom="#20292d", hair="#3a2618", hair_style="long",
                         coat=True), Pose(back_arm=(-20, 10), front_arm=(20, 30), back_leg=(-16, -6),
                                          front_leg=(14, -4), head_tilt=8), "bag"),
    (468, 810, 130, Look(skin="#d9a77f", top="#c75b2a", bottom="#2b3438", hair="#4a2f1c", hair_style="short"),
     Pose(back_arm=(-14, 10), front_arm=(40, 20), back_leg=(-18, -8), front_leg=(16, -2)), None),
    (790, 760, 200, Look(skin="#a8724f", top="#2f3f46", bottom="#1c2326", hair="#1b1616", hair_style="cap",
                         coat=True, build=1.2), Pose(back_arm=(-18, 10), front_arm=(10, 50), back_leg=(14, -6),
                                                    front_leg=(-16, -4), head_tilt=-4), "case"),
    (700, 700, 140, Look(skin="#e3b392", top="#6a4a5e", bottom="#20292d", hair="#c9c3b8", hair_style="bun",
                         coat=True), Pose(back_arm=(-10, 10), front_arm=(30, 30), back_leg=(-12, -4),
                                          front_leg=(10, -2), head_tilt=10), None),
    (640, 680, 110, Look(skin="#c98e6b", top="#2a4a3a", bottom="#1c2326", hair="#2a1d18", hair_style="hood"),
     Pose(back_arm=(-6, 10), front_arm=(12, 20), back_leg=(-4, 0), front_leg=(4, 0), head_tilt=-14), "look"),
]
bag = group([rect(-10, 0, 20, 26, rx=4, fill="#6b3a24"), path("M-6 0 Q0 -10 6 0", fill="none", stroke="#6b3a24",
                                                                stroke_width=3)])
case = group([rect(-14, 2, 28, 34, rx=4, fill="#24343a"), rect(-4, -4, 8, 6, fill="#24343a")])
for x, y, h, look, pose, item in people:
    # long shadow cast toward the viewer, away from the fire
    dx = (x - BX) * 0.9
    body.append(path(f"M{x - h * 0.08:.0f} {y} L{x + h * 0.08:.0f} {y} L{x + dx * 0.4 + h * 0.18:.0f} "
                     f"{y + h * 0.55:.0f} L{x + dx * 0.4 - h * 0.18:.0f} {y + h * 0.55:.0f} Z",
                     fill=NIGHT, opacity=0.45))
    items = {"front": bag if item == "bag" else case} if item else None
    if item == "look":   # stops and turns back to look at the fire
        body.append(figure(x, y, h, facing=1, pose=pose, look=look))
        continue
    body.append(figure(x, y, h, facing=-1 if x > BX else 1, pose=pose, look=look, hand_items=items))

# roof tiles torn off by the blast, scattered on the pavement
for _ in range(22):
    tx, ty = R.choice([R.uniform(10, 300), R.uniform(1080, 1190)]), R.uniform(730, 890)
    a = R.uniform(-40, 40)
    body.append(rect(tx, ty, 18, 9, rx=2, fill="#8a3a22", transform=f"rotate({a:.0f} {tx:.0f} {ty:.0f})"))
    body.append(rect(tx, ty, 18, 3, fill="#b85a30", transform=f"rotate({a:.0f} {tx:.0f} {ty:.0f})"))

# glass shards in the near foreground
for _ in range(26):
    sx, sy = R.uniform(240, 1100), R.uniform(820, 895)
    s = R.uniform(3, 8)
    body.append(path(f"M{sx:.0f} {sy:.0f} l{s:.1f} {-s * 0.5:.1f} l{s * 0.4:.1f} {s:.1f} Z", fill=GOLD, opacity=0.7))



def branch(x, y, ang, length, width, depth):
    if depth == 0 or length < 8:
        return []
    ex = x + math.cos(math.radians(ang)) * length
    ey = y + math.sin(math.radians(ang)) * length
    out = [path(f"M{x:.0f} {y:.0f} L{ex:.0f} {ey:.0f}", stroke="#05090b", stroke_width=width,
                stroke_linecap="round")]
    for d in (-28, 22):
        out += branch(ex, ey, ang + d + R.uniform(-10, 10), length * R.uniform(0.62, 0.78), width * 0.66, depth - 1)
    return out


tree = path("M-30 900 L-30 0 L30 0 Q18 300 26 560 L40 900 Z", fill="#05090b")
body.append(tree)
body += branch(20, 330, -40, 150, 16, 6)
body += branch(24, 160, -20, 170, 12, 6)
body += branch(10, 40, 10, 150, 10, 5)

body.append(grain_overlay(opacity=0.3))

title = "Before dawn in Baric: blasts level a Serbian explosives factory"
desc = ("Graphic poster illustration at night, looking down a street in the Serbian town of Baric. In the distance, "
        "on the horizon by the Sava River, the leveled ruins of an explosives factory burn under a towering, "
        "orange-lit column of fire and smoke, with faint illustrative rings in the sky for the blast wave. "
        "Firefighters beside a fire engine aim arcs of water at the ruins. In the foreground, houses with "
        "blown-out windows and torn-open roofs line the street, broken glass glints on the pavement, and residents "
        "carrying bags walk toward the viewer as the town is evacuated. It represents Dec. 12, 2026, when explosions "
        "at the Prva Iskra factory killed at least 11 people and more than 1,700 sought treatment.")
save(document(defs, body, title, desc), OUT)
