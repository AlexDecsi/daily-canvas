"""Daily artwork, 2026-11-23: Nvidia's board reinstates Jensen Huang as CEO.

Visual idea: a forest of raised hands leads the eye to the empty chair. Seen from the foot of a long boardroom
table, every director's hand is up (the vote was unanimous). At the head of the table a spotlight falls on an
empty high-backed chair with a black leather jacket draped over it, a clearly symbolic stand-in for Huang's return.
Behind it, through a towering dusk window, a glowing green line climbs steeply off the top of the frame (the shares
rose sharply).

Verified (brief): on Nov. 23 Nvidia's board unanimously reinstated Huang as president, CEO and director, effective
immediately, less than two weeks after he resigned; the board cited input from senior US government levels; Huang
said he was honored to return (Nvidia release, CBS News). Shares rose sharply (CBS only, so no number is drawn).
Drawn: a generic unbranded boardroom (location not reported), generic faceless directors, the jacket as a symbol.
Not drawn: Huang himself, Trump, any logo, text or number, anything about the espionage allegations.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-23"
R = rng(20261123)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: near-black charcoal room, deep teal dusk, electric green accent (the line), warm walnut table, ivory light
INK, CHAR, CHAR2, CHAR3 = "#0d1014", "#1a1f26", "#252c35", "#323b46"
DUSK1, DUSK2, DUSK3 = "#0f2a33", "#1f5560", "#e8a86a"
GREEN, GREEN2, GREEN3 = "#7ddc1f", "#4c9a10", "#d6ff9a"
WOOD, WOOD2, WOOD3 = "#6b3a22", "#4a2616", "#94573a"
IVORY = "#fff4dc"
LEATHER, LEATHER2 = "#121212", "#3a3a3e"

CX, CY, F, EYE = 600, 430, 600, 1.3


def P(X, Y, Z):
    return (CX + F * X / Z, CY - F * (Y - EYE) / Z)


defs = [
    grain_filter(strength=0.5),
    linear("dusk", [(0, DUSK1), (0.62, DUSK2), (1, DUSK3)]),
    linear("cone", [(0, IVORY, 0.42), (1, IVORY, 0.0)]),
    linear("tabletop", [(0, WOOD), (1, WOOD3)]),
    linear("floor", [(0, CHAR2), (1, INK)]),
    radial("greenglow", [(0, GREEN, 0.55), (1, GREEN, 0)]),
    radial("pool", [(0, IVORY, 0.5), (1, IVORY, 0)]),
    halftone("dots", "#000000", dot=1.5, spacing=8),
    halftone("gdots", GREEN2, dot=1.2, spacing=7, angle=20),
]
body = []

ZW = 7.6                     # window wall depth
WL, WR, WT, WB = P(-3.3, 5.6, ZW)[0], P(3.3, 5.6, ZW)[0], P(0, 5.6, ZW)[1], P(0, 0.15, ZW)[1]

# ================= room shell =================
body.append(rect(0, 0, 1200, 900, fill=CHAR))
# side walls (perspective) and ceiling
body.append(poly([(0, 0), P(-3.3, 6.2, ZW), P(-3.3, 0, ZW), (0, 900)], fill=CHAR2))
body.append(poly([(1200, 0), P(3.3, 6.2, ZW), P(3.3, 0, ZW), (1200, 900)], fill=CHAR2))
body.append(poly([(0, 0), (1200, 0), P(3.3, 6.2, ZW), P(-3.3, 6.2, ZW)], fill=INK))
body.append(poly([(0, 900), (1200, 900), P(3.3, 0, ZW), P(-3.3, 0, ZW)], fill="url(#floor)"))
# wall panel lines
for z in (2.0, 3.2, 4.4, 5.6, 6.8):
    for side in (-1, 1):
        a, b = P(side * 3.3, 0, z), P(side * 3.3, 6.2, z)
        body.append(path(f"M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}", stroke=CHAR3, stroke_width=2, opacity=0.3))
body.append(rect(0, 0, 1200, 900, fill="url(#dots)", opacity=0.18))

# ================= the window: dusk city and the rising green line =================
win = [rect(WL, WT, WR - WL, WB - WT, fill="url(#dusk)")]
# sun just set: warm band on the horizon
win.append(ellipse((WL + WR) / 2 - 80, WB - 10, 300, 70, fill=DUSK3, opacity=0.6))
# low skyline silhouettes
x = WL - 10
while x < WR:
    w = R.uniform(24, 60)
    h = R.uniform(30, 110)
    win.append(rect(x, WB - h, w, h, fill="#0b1c22"))
    for wy in range(int(WB - h + 8), int(WB - 6), 12):
        for wx in range(int(x + 5), int(x + w - 6), 10):
            if R.random() < 0.3:
                win.append(rect(wx, wy, 4, 5, fill="#f6d28a", opacity=0.8))
    x += w + R.uniform(2, 10)
# the line: jagged but climbing steeply, ending in a jump that leaves the frame
pts = [(WL - 20, WB - 120), (WL + 60, WB - 140), (WL + 110, WB - 115), (WL + 160, WB - 150), (WL + 205, WB - 135),
       (WL + 240, WB - 160), (WL + 275, WB - 150), (WL + 300, WB - 175)]
pts += [(WL + 330, WB - 290), (WL + 365, WB - 270), (WL + 410, WB - 400), (WL + 440, WB - 380), (WR + 30, WT - 40)]
d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
win.append(ellipse(WL + 400, WB - 340, 260, 220, fill="url(#greenglow)"))
win.append(path(d, fill="none", stroke=GREEN, stroke_width=26, opacity=0.25, stroke_linejoin="round"))
win.append(path(d, fill="none", stroke=GREEN, stroke_width=11, stroke_linejoin="round", stroke_linecap="round"))
win.append(path(d, fill="none", stroke=GREEN3, stroke_width=3, stroke_linejoin="round"))
# area under the line, faint
area = d + f" L{WR + 30:.0f} {WB:.0f} L{WL - 20:.0f} {WB:.0f} Z"
win.append(path(area, fill="url(#gdots)", opacity=0.35))
defs.append(el("clipPath", rect(WL, WT, WR - WL, WB - WT), id="winclip"))
body.append(group(win, clip_path="url(#winclip)"))
# mullions
for i in range(1, 6):
    xm = WL + (WR - WL) * i / 6
    body.append(rect(xm - 3, WT, 6, WB - WT, fill=INK))
body.append(rect(WL, WT + (WB - WT) * 0.55, WR - WL, 5, fill=INK))
body.append(rect(WL - 8, WT - 8, WR - WL + 16, WB - WT + 16, fill="none", stroke=INK, stroke_width=14))

# ================= spotlight onto the head chair =================
HZ = 6.6
cx_, cy_ = P(0, 0.75, HZ)
body.append(poly([(cx_ - 22, 0), (cx_ + 22, 0), (cx_ + 150, cy_ + 20), (cx_ - 150, cy_ + 20)], fill="url(#cone)"))
body.append(circle(cx_, 6, 26, fill=IVORY, opacity=0.9))

# ================= the empty chair with the jacket =================
def chair_head():
    out = []
    bl, br = P(-0.56, 0.55, HZ), P(0.56, 0.55, HZ)
    tl, tr = P(-0.5, 2.75, HZ), P(0.5, 2.75, HZ)
    top = P(0, 2.92, HZ)
    out.append(path(f"M{bl[0]:.0f} {bl[1]:.0f} L{tl[0]:.0f} {tl[1]:.0f} Q{top[0]:.0f} {top[1] - 14:.0f} {tr[0]:.0f} "
                    f"{tr[1]:.0f} L{br[0]:.0f} {br[1]:.0f} Z", fill="#2b1e18"))
    out.append(path(f"M{bl[0] + 8:.0f} {bl[1]:.0f} L{tl[0] + 8:.0f} {tl[1] + 10:.0f} Q{top[0]:.0f} {top[1]:.0f} "
                    f"{tr[0] - 8:.0f} {tr[1] + 10:.0f} L{br[0] - 8:.0f} {br[1]:.0f} Z", fill="#4a3226"))
    # tufting buttons
    for row in range(6):
        for col in range(3):
            bx = tl[0] + 22 + col * (tr[0] - tl[0] - 44) / 2
            by = tl[1] + 26 + row * 24
            out.append(circle(bx, by, 2.2, fill="#2b1e18"))
    # the black leather jacket draped over the back
    jx, jy = top[0], tl[1] + 34
    w = (tr[0] - tl[0]) * 0.72
    jacket = [
        # body hanging down the front of the backrest
        path(f"M{jx - w * 0.5:.0f} {jy:.0f} Q{jx:.0f} {jy - 16:.0f} {jx + w * 0.5:.0f} {jy:.0f} L{jx + w * 0.47:.0f} "
             f"{jy + 120:.0f} Q{jx:.0f} {jy + 128:.0f} {jx - w * 0.47:.0f} {jy + 120:.0f} Z", fill=LEATHER),
        # open front and lapels
        path(f"M{jx - 6:.0f} {jy - 4:.0f} L{jx - 22:.0f} {jy + 44:.0f} L{jx - 4:.0f} {jy + 122:.0f}", fill="none",
             stroke=LEATHER2, stroke_width=3),
        path(f"M{jx + 6:.0f} {jy - 4:.0f} L{jx + 24:.0f} {jy + 40:.0f} L{jx + 10:.0f} {jy + 122:.0f}", fill="none",
             stroke=LEATHER2, stroke_width=3),
        poly([(jx - 8, jy - 4), (jx - 34, jy + 10), (jx - 22, jy + 44)], fill="#1f1f22"),
        poly([(jx + 8, jy - 4), (jx + 36, jy + 10), (jx + 24, jy + 40)], fill="#1f1f22"),
        path(f"M{jx - 26:.0f} {jy - 6:.0f} Q{jx:.0f} {jy - 22:.0f} {jx + 26:.0f} {jy - 6:.0f} L{jx + 20:.0f} {jy + 4:.0f} "
             f"Q{jx:.0f} {jy - 8:.0f} {jx - 20:.0f} {jy + 4:.0f} Z", fill="#262629"),
        # zip line and pocket
        path(f"M{jx + 18:.0f} {jy + 60:.0f} L{jx + 34:.0f} {jy + 70:.0f}", stroke="#8a8a90", stroke_width=2),
        # sleeves hanging over the sides
        path(f"M{jx - w * 0.5:.0f} {jy + 2:.0f} Q{jx - w * 0.66:.0f} {jy + 40:.0f} {jx - w * 0.6:.0f} {jy + 112:.0f} "
             f"L{jx - w * 0.46:.0f} {jy + 108:.0f} Q{jx - w * 0.5:.0f} {jy + 50:.0f} {jx - w * 0.4:.0f} {jy + 10:.0f} Z",
             fill="#1a1a1c"),
        path(f"M{jx + w * 0.5:.0f} {jy + 2:.0f} Q{jx + w * 0.66:.0f} {jy + 40:.0f} {jx + w * 0.6:.0f} {jy + 112:.0f} "
             f"L{jx + w * 0.46:.0f} {jy + 108:.0f} Q{jx + w * 0.5:.0f} {jy + 50:.0f} {jx + w * 0.4:.0f} {jy + 10:.0f} Z",
             fill="#1a1a1c"),
        # leather sheen from the spotlight, and a green rim from the window
        path(f"M{jx - w * 0.3:.0f} {jy + 6:.0f} Q{jx - w * 0.36:.0f} {jy + 50:.0f} {jx - w * 0.3:.0f} {jy + 100:.0f}",
             fill="none", stroke="#d9d9de", stroke_width=4, opacity=0.55, stroke_linecap="round"),
        path(f"M{jx + w * 0.22:.0f} {jy + 10:.0f} Q{jx + w * 0.3:.0f} {jy + 40:.0f} {jx + w * 0.26:.0f} {jy + 80:.0f}",
             fill="none", stroke="#ffffff", stroke_width=2.5, opacity=0.45, stroke_linecap="round"),
        path(f"M{jx - w * 0.5:.0f} {jy:.0f} Q{jx:.0f} {jy - 16:.0f} {jx + w * 0.5:.0f} {jy:.0f}", fill="none",
             stroke=GREEN, stroke_width=3, opacity=0.8),
    ]
    out += jacket
    return out


body += chair_head()

# ================= directors, far to near, all with a hand raised =================
dirs = []
skins = ["#c98e6b", "#8d5a3b", "#e3b48f", "#6b4129", "#d9a37c", "#f0c8a5", "#a86f4c", "#b5835e"]
suits = ["#1f2a3a", "#2a2a30", "#3a2f2a", "#24303a", "#30283a", "#2b3330"]
hairs = ["#2a1d18", "#5a3a22", "#141010", "#9a9a9a", "#d8d4cc", "#6b4a2a"]
for i, Z in enumerate([5.6, 4.5, 3.4, 2.3]):
    for side in (-1, 1):
        X = side * 1.65
        fx, fy = P(X, -0.34, Z)
        h = F * 1.75 / Z
        raise_a = R.uniform(150, 172)
        look = Look(skin=R.choice(skins), top=R.choice(suits), bottom="#1a1a22", hair=R.choice(hairs),
                    hair_style=R.choice(["short", "short", "bun", "long", "bald", "swept"]),
                    accent=R.choice(["#ffffff", "#b8c4d0", GREEN2, "#8a2b2b"]), long_tie=R.random() < 0.5,
                    build=R.uniform(1.0, 1.25))
        pose = Pose(back_arm=(70, -40), front_arm=(raise_a, R.uniform(-8, 8)), back_leg=(88, -88),
                    front_leg=(84, -86), head_tilt=-6)
        # chair back behind each director
        cb = [P(X + side * 0.22, 0.45, Z + 0.25), P(X + side * 0.22, 1.25, Z + 0.25)]
        dirs.append(rect(cb[1][0] - h * 0.13, cb[1][1], h * 0.26, cb[0][1] - cb[1][1], rx=h * 0.04, fill="#2b1e18"))
        dirs.append(figure(fx, fy, h, facing=-side, pose=pose, look=look))
body += dirs

# ================= the table (drawn over the directors' laps) =================
tl_far, tr_far = P(-1.2, 0.75, 6.1), P(1.2, 0.75, 6.1)
tl_near, tr_near = P(-1.2, 0.75, 1.15), P(1.2, 0.75, 1.15)
body.append(poly([tl_near, tl_far, tr_far, tr_near], fill="url(#tabletop)"))
# reflections of the window and the spotlight in the polished top
rx0, rx1 = P(-0.5, 0.75, 6.0), P(0.5, 0.75, 6.0)
body.append(poly([rx0, rx1, P(0.9, 0.75, 2.0), P(-0.9, 0.75, 2.0)], fill=IVORY, opacity=0.12))
g0, g1 = P(-0.15, 0.75, 6.0), P(0.25, 0.75, 6.0)
body.append(poly([g0, g1, P(0.65, 0.75, 1.2), P(0.05, 0.75, 1.2)], fill=GREEN, opacity=0.1))
# the line's zigzag mirrored faintly in the polish
zz = [P(0.12 + 0.18 * math.sin(k * 1.7), 0.75, 6.0 - k * 0.45) for k in range(11)]
body.append(path("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in zz), fill="none", stroke=GREEN3, stroke_width=3,
                 opacity=0.35, stroke_linejoin="round"))
# warm pool of the spotlight on the far end of the table
pc = P(0, 0.75, 5.9)
body.append(ellipse(pc[0], pc[1] + 6, 120, 18, fill="url(#pool)"))
# front edge (thickness)
fe = [tl_near, tr_near, (tr_near[0], tr_near[1] + 40), (tl_near[0], tl_near[1] + 40)]
body.append(poly(fe, fill=WOOD2))
# deep shadow under the table hides chair bases and legs
body.append(poly([(tl_near[0], tl_near[1] + 40), (tr_near[0], tr_near[1] + 40), (1400, 900), (-200, 900)], fill=INK,
                 opacity=0.92))
# papers and water glasses at each place (no text)
for Z in [5.6, 4.5, 3.4, 2.3]:
    for side in (-1, 1):
        a = P(side * 0.95, 0.75, Z - 0.15)
        b = P(side * 0.55, 0.75, Z - 0.15)
        c = P(side * 0.55, 0.75, Z + 0.25)
        e = P(side * 0.95, 0.75, Z + 0.25)
        body.append(poly([a, b, c, e], fill="#eee6d4", opacity=0.9))
        gx, gy = P(side * 0.45, 0.75, Z - 0.3)
        gh = F * 0.14 / Z
        body.append(rect(gx - gh * 0.3, gy - gh, gh * 0.6, gh, fill="#bfe3ea", opacity=0.5, rx=1))

body.append(grain_overlay(opacity=0.3))

title = "Back in the chair: Nvidia's board reinstates Jensen Huang"
desc = ("Graphic poster illustration of a dim, generic boardroom seen from the foot of a long polished table. "
        "Directors in suits on both sides all raise a hand. At the head of the table a spotlight falls on an empty "
        "high-backed chair with a black leather jacket draped over it, a symbolic stand-in for Jensen Huang. Behind "
        "it, through a tall window at dusk, a glowing green line climbs steeply off the top of the frame. It "
        "represents Nvidia's board unanimously reinstating Huang as CEO on Nov. 23, 2026, and the sharp rise in "
        "its shares.")
save(document(defs, body, title, desc), OUT)
