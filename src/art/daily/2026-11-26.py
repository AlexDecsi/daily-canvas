"""Daily artwork, 2026-11-26: Musk and SpaceX pledge two SpaceX shares for every US child's Trump Account.

Visual idea: shares falling like snow on Thanksgiving night. Low from a front lawn on an ordinary American street,
we look up past lit windows to a rocket climbing a violet night sky; its exhaust plume curls across the sky and
unspools into a long ribbon of blank, mint-green share certificates that drift down in pairs, two by two, toward
children on the lawns, who reach up to catch them while parents watch from a porch. Window light spills on the grass.

Verified (brief): Elon Musk pledged two SpaceX shares for every US child, one from SpaceX and one from him, into
the children's Trump Accounts, doubling his October one-share pledge; valued at about $18 billion; about 70 million
children eligible (Axios, CBS News). Drawn: a generic rocket as a symbol of SpaceX, blank certificates (no text,
numbers or logos) falling in pairs as a symbol of two shares per child, generic faceless children and parents.
Not drawn: Musk, any likeness, the White House, real logos, text, money amounts, or a real launch.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-26"
R = rng(20261126)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: violet-indigo night, mint certificates, amber window light, coral flame
NIGHT, NIGHT2, VIOL, DUSK = "#1b1640", "#2a2160", "#5b3f8f", "#c76b8e"
MINT, MINT2, MINT3 = "#bff2d8", "#7fdcb4", "#3fa98a"
AMB, AMB2 = "#ffcf6b", "#f29a3a"
CORAL, CORAL2 = "#ff6a4d", "#ffd2a6"
HOUSE, HOUSE2, ROOF = "#3a2f6e", "#2e2559", "#221b48"
LAWN, LAWN2 = "#203a3f", "#16292e"
INK = "#120e2c"

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, NIGHT), (0.45, NIGHT2), (0.78, VIOL), (1, DUSK)]),
    linear("lawn", [(0, LAWN), (1, LAWN2)]),
    radial("flame", [(0, "#fff6e0", 1), (0.25, CORAL2, 0.9), (0.6, CORAL, 0.45), (1, CORAL, 0)]),
    radial("winglow", [(0, AMB, 0.55), (1, AMB, 0)]),
    linear("plume", [(0, "#f3e9ff", 0.9), (1, "#c9b6ee", 0.35)]),
    linear("beam", [(0, AMB, 0.42), (1, AMB, 0)]),
    halftone("dots", "#ffffff", dot=1.2, spacing=7),
]

body = [rect(0, 0, 1200, 900, fill="url(#sky)")]
# stars
for _ in range(90):
    x, y = R.uniform(0, 1200), R.uniform(0, 430)
    body.append(circle(x, y, R.uniform(0.8, 2.2), fill="#ffffff", opacity=R.uniform(0.3, 0.9)))
body.append(rect(0, 0, 1200, 520, fill="url(#dots)", opacity=0.06))

# --- the rocket, high on the right, and its glow ---
RX, RY = 1000, 60          # rocket origin (local y=0 sits just below the nose cone)
TILT = 24                  # nose leans to the right: climbing up and to the right
TX, TY = RX - 105, RY + 236  # tail (engine) position after rotation
body.append(circle(TX, TY, 240, fill="url(#flame)", opacity=0.6))
# exhaust plume: from the tail it sweeps down-left and loops across the upper sky toward the oak branch
plume_d = (f"M{TX} {TY} C{TX - 60} {TY + 120} {TX - 230} {TY + 160} {TX - 360} {TY + 90} "
           f"C{TX - 470} {TY + 30} {TX - 520} {TY - 90} {TX - 620} {TY - 110} "
           f"C{TX - 700} {TY - 125} {TX - 760} {TY - 60} {TX - 780} {TY + 10}")
for w, op in [(170, 0.08), (120, 0.14), (78, 0.24), (40, 0.45), (14, 0.75)]:
    body.append(path(plume_d, fill="none", stroke="url(#plume)", stroke_width=w, stroke_linecap="round",
                     opacity=op))
for k in range(14):
    t = k / 13
    cx = TX - 360 * t
    cy = TY + 160 * math.sin(t * 2.2)
    body.append(circle(cx + R.uniform(-20, 20), cy + R.uniform(-14, 14), 34 + 36 * t, fill="#efe4ff",
                       opacity=0.18 - 0.008 * k))

rocket = group([
    circle(0, 380, 46, fill=CORAL, opacity=0.5),
    path("M-14 330 Q-34 400 -4 470 Q0 430 4 470 Q34 400 14 330 Z", fill=CORAL),
    path("M-8 330 Q-16 375 0 425 Q16 375 8 330 Z", fill="#fff6e0"),
    path("M-32 330 L-56 352 L-40 290 Z", fill="#b8b2cc"), path("M32 330 L56 352 L40 290 Z", fill="#b8b2cc"),
    rect(-32, 40, 64, 292, rx=4, fill="#e9e6f2"),
    rect(-32, 40, 18, 292, fill="#ffffff", opacity=0.7),
    rect(14, 40, 18, 292, fill="#a39dbd", opacity=0.55),
    path("M-32 42 Q-30 -20 0 -60 Q30 -20 32 42 Z", fill="#e9e6f2"),
    path("M-32 42 Q-30 -20 0 -60 L-14 42 Z", fill="#ffffff", opacity=0.7),
    rect(-32, 170, 64, 6, fill="#a39dbd"), rect(-32, 300, 64, 6, fill="#a39dbd"),
    path("M-32 70 L-50 64 L-50 98 L-32 104 Z", fill="#b8b2cc"), path("M32 70 L50 64 L50 98 L32 104 Z", fill="#b8b2cc"),
], transform=f"translate({RX} {RY}) rotate({TILT}) scale(0.6)")

body.append(rocket)


# --- share certificates unspooling from the plume and drifting down in pairs ---
def cert(x, y, ang, s=1.0, lit=1.0):
    """A blank share certificate: scalloped border, a seal, guilloche lines, no text."""
    w, h = 64 * s, 42 * s
    parts = [
        rect(-w / 2 + 3, -h / 2 + 4, w, h, rx=2, fill=INK, opacity=0.35),
        rect(-w / 2, -h / 2, w, h, rx=2, fill=MINT),
        rect(-w / 2 + 4 * s, -h / 2 + 4 * s, w - 8 * s, h - 8 * s, rx=1, fill="none", stroke=MINT3,
             stroke_width=1.6 * s, stroke_dasharray=f"{3 * s} {2 * s}"),
        path(f"M{-w / 2 + 9 * s} {-h / 2 + 12 * s} Q{-w / 4} {-h / 2 + 6 * s} 0 {-h / 2 + 12 * s} "
             f"Q{w / 4} {-h / 2 + 18 * s} {w / 2 - 9 * s} {-h / 2 + 12 * s}", fill="none", stroke=MINT3,
             stroke_width=1.1 * s),
        rect(-w / 2 + 9 * s, 2 * s, w * 0.42, 2.2 * s, fill=MINT3, opacity=0.6),
        rect(-w / 2 + 9 * s, 8 * s, w * 0.30, 2.2 * s, fill=MINT3, opacity=0.6),
        circle(w / 2 - 15 * s, 6 * s, 7.5 * s, fill=AMB2),
        circle(w / 2 - 15 * s, 6 * s, 4.5 * s, fill=AMB),
    ]
    if lit < 1:
        parts.append(rect(-w / 2, -h / 2, w, h, rx=2, fill=NIGHT, opacity=1 - lit))
    return group(parts, transform=f"translate({x:.1f} {y:.1f}) rotate({ang:.1f})")


certs_back, certs_front = [], []
# 1) the ribbon: small certificates peeling off along the far loop of the plume
for k in range(18):
    t = k / 17
    # sample along the last two curve segments roughly
    x = TX - 380 - 400 * t + R.uniform(-14, 14)
    y = TY + 70 - 190 * math.sin(t * 2.9) + R.uniform(-10, 10)
    certs_back.append(cert(x, y, R.uniform(-40, 40), 0.42 + 0.1 * R.random(), lit=0.75))
# 2) pairs drifting down over the street and lawn, growing toward the viewer
pairs = [(330, 420), (560, 360), (760, 300), (470, 520), (690, 470), (200, 560), (980, 520),
         (460, 640), (640, 660), (820, 620), (1060, 690), (1130, 590)]
for (x, y) in pairs:
    s = 0.5 + 0.45 * (y - 300) / 400
    a = R.uniform(-35, 35)
    dx = 22 * s
    pair = [cert(x - dx, y, a, s), cert(x + dx, y + R.uniform(-8, 12) * s, a + R.uniform(10, 24), s)]
    (certs_back if y < 560 else certs_front).extend(pair)
body += certs_back

# --- the street of houses (middle ground) ---
HZ = 600


def house(x, w, h, roof_h, color, wins, porch=False):
    out = [rect(x, HZ - h, w, h, fill=color),
           path(f"M{x - 14} {HZ - h} L{x + w / 2} {HZ - h - roof_h} L{x + w + 14} {HZ - h} Z", fill=ROOF),
           path(f"M{x - 14} {HZ - h} L{x + w / 2} {HZ - h - roof_h} L{x + w / 2} {HZ - h - roof_h + 8} "
                f"L{x - 6} {HZ - h + 4} Z", fill=MINT2, opacity=0.25),          # rocket rim light on roof edge
           rect(x + w * 0.7, HZ - h - roof_h * 0.7, 14, roof_h * 0.5, fill=ROOF)]  # chimney
    for (wx, wy, lit) in wins:
        X, Y = x + wx * w, HZ - h + wy * h
        if lit:
            out.append(circle(X + 16, Y + 18, 60, fill="url(#winglow)"))
            out += [rect(X, Y, 32, 38, fill=AMB), rect(X + 15, Y, 2.5, 38, fill=AMB2),
                    rect(X, Y + 18, 32, 2.5, fill=AMB2)]
        else:
            out.append(rect(X, Y, 32, 38, fill=HOUSE2))
    if porch:
        out += [rect(x + w * 0.38, HZ - 78, 40, 78, fill=AMB2), rect(x + w * 0.38 - 26, HZ - 92, 92, 10, fill=ROOF)]
    return group(out)


body.append(path(f"M0 {HZ - 40} Q300 {HZ - 70} 600 {HZ - 46} Q900 {HZ - 24} 1200 {HZ - 52} L1200 {HZ} L0 {HZ} Z",
                 fill="#2c2258"))                                              # distant tree line
body.append(house(40, 230, 170, 90, HOUSE, [(0.12, 0.2, True), (0.6, 0.2, True), (0.12, 0.62, False)], porch=True))
body.append(house(340, 200, 150, 80, "#463a80", [(0.15, 0.25, False), (0.62, 0.25, True)]))
body.append(house(600, 250, 190, 100, HOUSE, [(0.1, 0.18, True), (0.42, 0.18, True), (0.75, 0.18, True),
                                              (0.1, 0.6, True)], porch=True))
body.append(house(920, 220, 160, 86, "#463a80", [(0.15, 0.22, True), (0.62, 0.22, False), (0.62, 0.62, True)]))
# bare autumn trees between houses
for (tx, th) in [(300, 230), (565, 260), (885, 210), (1170, 250)]:
    body.append(path(f"M{tx} {HZ} L{tx} {HZ - th}", stroke=INK, stroke_width=7))
    for b in range(6):
        y = HZ - th * (0.45 + 0.09 * b)
        d = 1 if b % 2 else -1
        body.append(path(f"M{tx} {y} L{tx + d * (40 - b * 4)} {y - 34}", stroke=INK, stroke_width=3))

# lawn and sidewalk
body.append(rect(0, HZ, 1200, 300, fill="url(#lawn)"))
body.append(path(f"M0 {HZ + 18} L1200 {HZ + 10} L1200 {HZ + 34} L0 {HZ + 44} Z", fill="#3a3f5e"))
# window-light beams spilling on the lawn
for bx in [70, 640, 760]:
    body.append(path(f"M{bx} {HZ} L{bx + 40} {HZ} L{bx + 110} {HZ + 220} L{bx - 60} {HZ + 220} Z",
                     fill="url(#beam)", opacity=0.6))

# certificates in front of the houses are drawn after the people (see below)
# a few already landed on the lawn
for (lx, ly, la) in [(470, 800, 12), (505, 808, -20), (1010, 840, 70), (1044, 846, 44)]:
    body.append(cert(lx, ly, la, 0.9))

# --- people: parents on the porch, a family on the front lawn reaching up ---
body.append(figure(712, HZ, 74, facing=-1, pose=Pose(back_arm=(-6, 8), front_arm=(150, 20), head_tilt=-24),
                   look=Look(skin="#a86c48", top="#f29a3a", bottom="#2b2b40", hair="#121018", hair_style="short")))
body.append(figure(752, HZ, 70, facing=-1, pose=Pose(back_arm=(-6, 8), front_arm=(20, 90), head_tilt=-22),
                   look=Look(skin="#e0a982", top="#5b3f8f", bottom="#2b2b40", hair="#6b3a1f", hair_style="long",
                             skirt=True)))
people = [
    # (x, baseline, height, facing, pose, top, skin, hair, style)
    (250, 856, 250, 1, Pose(back_arm=(-8, 10), front_arm=(150, 30), head_tilt=-26), "#2a9d8f", "#8d5a3c",
     "#121018", "long"),                                                                  # parent, pointing up
    (390, 870, 150, 1, Pose(back_arm=(165, 5), front_arm=(175, -8), head_tilt=-34, front_leg=(16, -14)),
     CORAL, "#8d5a3c", "#121018", "bun"),
    (560, 880, 165, -1, Pose(back_arm=(150, 20), front_arm=(172, 0), head_tilt=-34, lean=-4), AMB, "#e0a982",
     "#d9a441", "short"),
    (720, 864, 135, -1, Pose(back_arm=(120, 30), front_arm=(160, 6), head_tilt=-28, back_leg=(-22, -34)),
     "#e86fae", "#c98e6b", "#2a1d18", "cap"),
    (880, 884, 185, -1, Pose(back_arm=(-10, 12), front_arm=(60, 70), head_tilt=-28), "#6fb3ff", "#f1c7a0",
     "#6b3a1f", "short"),                                                                 # older kid, holding a pair
]
for (x, y, h, f, pose, top, skin, hair, style) in people:
    body.append(ellipse(x + 8, y + 2, h * 0.24, h * 0.04, fill=INK, opacity=0.45))
    items = {}
    if x == 880:
        items = {"front": group([cert(-6, -8, -14, 0.55), cert(10, -2, 4, 0.55)])}
    body.append(figure(x, y, h, facing=f, pose=pose, hand_items=items,
                       look=Look(skin=skin, top=top, bottom="#2b2b40", hair=hair, hair_style=style,
                                 build=1.05, coat=(h > 200), face="smile")))
# rim light from the rocket on the right edge of the lawn figures is suggested by a soft glow wash
body.append(rect(600, 600, 600, 300, fill="url(#flame)", opacity=0.12))
body += certs_front
# glints: tiny four-point sparkles catching the rocket light on the falling pairs
for _ in range(26):
    gx, gy, gr = R.uniform(120, 1150), R.uniform(160, 760), R.uniform(4, 9)
    body.append(path(f"M{gx} {gy - gr} L{gx + gr * 0.25} {gy} L{gx} {gy + gr} L{gx - gr * 0.25} {gy} Z "
                     f"M{gx - gr} {gy} L{gx} {gy + gr * 0.25} L{gx + gr} {gy} L{gx} {gy - gr * 0.25} Z",
                     fill="#ffffff", opacity=R.uniform(0.5, 0.9)))

# --- foreground framing: dark oak branch with last autumn leaves (top left) and a picket fence (bottom) ---
body.append(path("M-20 40 Q160 70 300 30 Q360 14 420 -10", fill="none", stroke=INK, stroke_width=16,
                 stroke_linecap="round"))
body.append(path("M150 62 Q200 110 260 120", fill="none", stroke=INK, stroke_width=8, stroke_linecap="round"))
for _ in range(26):
    lx, ly = R.uniform(0, 400), R.uniform(10, 130)
    body.append(ellipse(lx, ly, 12, 6, fill=R.choice([AMB2, CORAL, "#b8432f", AMB]), opacity=0.9,
                        transform=f"rotate({R.uniform(0, 180):.0f} {lx:.0f} {ly:.0f})"))
for k in range(30):
    x = -10 + k * 42
    body.append(path(f"M{x} 900 L{x} 870 L{x + 13} 858 L{x + 26} 870 L{x + 26} 900 Z", fill=INK))
body.append(rect(0, 878, 1200, 8, fill=INK))

body.append(grain_overlay(opacity=0.3))

title = "Two shares per child: Musk and SpaceX double their stock pledge to children's Trump Accounts"
desc = ("Graphic poster illustration of a suburban street on Thanksgiving night. A rocket, a symbol of SpaceX, climbs "
        "a violet starry sky; its white exhaust plume curls across the sky and turns into a long ribbon of blank "
        "mint-green share certificates that drift down in pairs toward the houses. Children on the front lawns "
        "reach up to catch them, some certificates already lie on the grass, and two parents watch from a lit porch. "
        "It represents Nov. 26, 2026, when it was reported that Elon Musk pledged two SpaceX shares for every US "
        "child, one from the company and one from himself, into their Trump Accounts, doubling his October pledge.")
save(document(defs, body, title, desc), OUT)
