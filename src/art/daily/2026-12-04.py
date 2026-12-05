"""Daily artwork, 2026-12-04: John Bolton sentenced to six months in prison for retaining classified information.

Visual idea: six bars of shadow. From low on a federal courthouse plaza in a low coral winter sun, the building's
six tall piers throw six long dark shadow bars across the paving, and Bolton, small against the towering facade,
walks in through them; above the roof a ribbon of typed pages spirals up into the sky (the "diary-like" pages at
the heart of the case). Press photographers' flashes pop at the edge.

Verified (brief): Dec. 4, sentenced to six months in federal court in Greenbelt, Md.; pleaded guilty in June to
retaining national defense information; prosecutors sought five years, defence asked for probation; free until he
self-surrenders on Feb. 8, 2027 (NPR, CBS). NPR photo caption: he arrived at the courthouse on Friday.
Drawn: a GENERIC modern courthouse (Greenbelt's real details unverified), Bolton from documented traits (white
hair, full white moustache, glasses, dark suit) walking in, one companion, press photographers. Symbolic: six
shadow bars = six months; flying blank typed pages (no readable text). Not drawn: handcuffs, custody, cell, the
judge, any text, names, signs or flags.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-04"
R = rng(20261204)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: coral winter sun, plum shadow, pale limestone, deep teal accent
CORAL, CORAL2, PEACH, SUN = "#ff7a5c", "#ff9d72", "#ffd6a8", "#fff1d6"
PLUM, PLUM2, PLUM3 = "#2a1631", "#4b2852", "#6e3f6e"
STONE, STONE2, STONE3 = "#f3e6d6", "#d9c3b4", "#b59a98"
GLASS, GLASS2 = "#341c3d", "#5a3360"
TEAL, TEAL2 = "#1c9a94", "#0f5f63"
INK = "#160b1a"
PAPER = "#fffaf0"

HORIZON = 560          # plaza meets the building base
SUNX, SUNY = 580, 118   # low winter sun sitting just behind the roof line, centre

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, PLUM2), (0.35, CORAL), (0.75, CORAL2), (1, PEACH)]),
    radial("sunglow", [(0, SUN, 1), (0.18, SUN, 0.9), (0.4, PEACH, 0.45), (1, CORAL2, 0)]),
    linear("plaza", [(0, "#e9b79a"), (0.5, "#d99a86"), (1, "#a8687a")]),
    linear("glass", [(0, GLASS2), (1, GLASS)]),
    linear("pierlit", [(0, STONE), (1, STONE2)], x2=1, y2=0),
    linear("shadowbar", [(0, PLUM, 0.55), (0.3, PLUM, 0.7), (1, PLUM, 0.85)]),
    radial("flash", [(0, "#ffffff", 1), (0.25, "#ffffff", 0.7), (1, "#ffffff", 0)]),
    halftone("dots", PLUM2, dot=1.4, spacing=9, angle=30),
    halftone("skydots", SUN, dot=1.2, spacing=8, angle=45),
    linear("fg", [(0, INK, 0), (1, INK, 0.85)]),
]
body = []

# ---------------- sky + low sun
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, 560, fill="url(#skydots)", opacity=0.10))
body.append(circle(SUNX, SUNY, 520, fill="url(#sunglow)"))
body.append(circle(SUNX, SUNY, 150, fill=SUN))
body.append(circle(SUNX, SUNY, 175, fill="none", stroke=SUN, stroke_width=6, opacity=0.35))

# ---------------- spiral of typed pages rising from behind the roof (symbolic)
def page(x, y, w, ang, op=1.0):
    h = w * 1.3
    kids = [rect(-w / 2, -h / 2, w, h, fill=PAPER, rx=1.5),
            path(f"M{w / 2 - w * 0.22},{-h / 2} L{w / 2},{-h / 2 + w * 0.22} L{w / 2 - w * 0.22},{-h / 2 + w * 0.22} Z",
                 fill=STONE2)]
    n = 6 if w > 30 else 4
    for i in range(n):
        yy = -h / 2 + h * 0.16 + i * h * 0.13
        ln = w * (0.7 if i < n - 1 else 0.4)
        kids.append(rect(-w * 0.36, yy, ln, max(1.2, w * 0.035), fill="#8b7f86", opacity=0.75))
    return group(kids, transform=f"translate({x:.1f} {y:.1f}) rotate({ang:.0f})", opacity=op)


pages = []
for i in range(46):
    t = i / 45
    ang = 5.2 * math.pi * t
    rad = 60 + 330 * t
    cx = 560 - 260 * t + math.cos(ang) * rad * 0.9
    cy = 190 - 120 * t + math.sin(ang) * rad * 0.32
    w = 12 + 44 * t + R.uniform(-3, 3)
    pages.append((w, page(cx, cy, w, R.uniform(-70, 70), op=0.55 + 0.45 * t)))
pages.sort(key=lambda p: p[0])
SPIRAL = [p for _, p in pages]

# ---------------- courthouse (generic modern federal building, seen from low)
BX0, BX1, TOP = 150, 1010, 120
body.append(path(f"M{BX0 + 10},{TOP + 40} L{BX1 - 10},{TOP + 40}", stroke=INK, stroke_width=1, opacity=0))
body += SPIRAL[:20]   # far pages behind the roof
# main block
body.append(rect(BX0, TOP + 40, BX1 - BX0, HORIZON - TOP - 40, fill=STONE3))
body.append(rect(BX0, TOP + 40, BX1 - BX0, HORIZON - TOP - 40, fill="url(#dots)", opacity=0.25))
# recessed glass curtain wall between piers
body.append(rect(BX0 + 40, TOP + 90, BX1 - BX0 - 80, HORIZON - TOP - 100, fill="url(#glass)"))
for k in range(1, 9):   # mullions / floor lines
    y = TOP + 90 + k * (HORIZON - TOP - 100) / 9
    body.append(rect(BX0 + 40, y, BX1 - BX0 - 80, 2.5, fill=GLASS2, opacity=0.8))
# warm reflections in glass from the sun
for k in range(12):
    gx = BX0 + 60 + k * 66
    body.append(poly([(gx, TOP + 100), (gx + 18, TOP + 100), (gx - 30, HORIZON - 20), (gx - 48, HORIZON - 20)],
                     fill=CORAL2, opacity=0.10))
# cantilevered roof slab
body.append(rect(BX0 - 50, TOP, BX1 - BX0 + 100, 44, fill=STONE))
body.append(rect(BX0 - 50, TOP + 36, BX1 - BX0 + 100, 8, fill=STONE3))
body.append(rect(BX0 - 50, TOP + 44, BX1 - BX0 + 100, 10, fill=PLUM, opacity=0.35))
body.append(rect(BX0 - 50, TOP - 3, BX1 - BX0 + 100, 4, fill=SUN, opacity=0.9))  # rim of sun on roof edge
# six tall piers
PIERS = [BX0 + 70 + i * (BX1 - BX0 - 140) / 5 for i in range(6)]
PW = 54
for px in PIERS:
    body.append(rect(px - PW / 2, TOP + 54, PW, HORIZON - TOP - 54, fill="url(#pierlit)"))
    body.append(rect(px + PW / 2 - 14, TOP + 54, 14, HORIZON - TOP - 54, fill=STONE3, opacity=0.8))  # shade side
    body.append(rect(px - PW / 2, TOP + 54, 4, HORIZON - TOP - 54, fill=SUN, opacity=0.0))
# entrance: lit doors at the centre
DX = (PIERS[2] + PIERS[3]) / 2
body.append(rect(DX - 60, HORIZON - 120, 120, 120, fill=PEACH, opacity=0.85))
body.append(rect(DX - 2, HORIZON - 120, 4, 120, fill=GLASS))
body.append(rect(DX - 60, HORIZON - 124, 120, 6, fill=GLASS))
# steps
for k in range(4):
    body.append(rect(BX0 - 40 - k * 25, HORIZON + k * 9, BX1 - BX0 + 80 + k * 50, 9,
                     fill=[STONE, STONE2, STONE, STONE2][k]))
STEPS_Y = HORIZON + 36

# side wing on left, receding
body.append(poly([(0, 230), (BX0 - 50, 260), (BX0 - 50, HORIZON + 36), (0, HORIZON + 60)], fill=STONE2))
for k in range(6):
    y = 270 + k * 48
    body.append(poly([(0, y - 30 + k * 2), (BX0 - 60, y), (BX0 - 60, y + 22), (0, y - 4 + k * 3)], fill=GLASS, opacity=0.8))

# distant generic trees at the plaza edge (right), backlit
for k, (tx, th) in enumerate(((1040, 120), (1095, 160), (1150, 105), (1190, 140))):
    body.append(rect(tx - 3, HORIZON - th * 0.35, 6, th * 0.35 + 30, fill=PLUM2))
    body.append(ellipse(tx, HORIZON - th * 0.62, th * 0.26, th * 0.42, fill=PLUM3, opacity=0.9))
    body.append(ellipse(tx - th * 0.08, HORIZON - th * 0.7, th * 0.12, th * 0.25, fill=CORAL2, opacity=0.18))
body.append(rect(1010, HORIZON + 8, 190, 28, fill=PLUM2, opacity=0.9))

# ---------------- plaza
body.append(rect(0, STEPS_Y, 1200, 900 - STEPS_Y, fill="url(#plaza)"))
# paving lines in perspective toward a vanishing point at the door
VPX, VPY = DX, HORIZON - 40
for k in range(-12, 13):
    x_bot = DX + k * 140
    t = (STEPS_Y - VPY) / (900 - VPY)
    x_top = VPX + (x_bot - VPX) * t
    body.append(path(f"M{x_top:.0f},{STEPS_Y} L{x_bot:.0f},900", stroke=PLUM3, stroke_width=1.5, opacity=0.25))
for k in range(1, 8):
    y = STEPS_Y + (900 - STEPS_Y) * (k / 8) ** 1.6
    body.append(rect(0, y, 1200, 1.5, fill=PLUM3, opacity=0.25))

# six long shadow bars from the piers, thrown toward the viewer by the sun behind the building (symbolic: six months)
VSX, VSY = SUNX, 300
for i, px in enumerate(PIERS):
    pts = []
    for ex in (px - PW / 2, px + PW / 2):
        k = (900 - VSY) / (STEPS_Y - VSY)
        pts.append(VSX + (ex - VSX) * k)
    body.append(poly([(px - PW / 2, STEPS_Y), (px + PW / 2, STEPS_Y), (pts[1], 900), (pts[0], 900)],
                     fill="url(#shadowbar)"))
# warm light streaks between the bars
for a, b in zip(PIERS, PIERS[1:]):
    l0, l1 = a + PW / 2, b - PW / 2
    k = (900 - VSY) / (STEPS_Y - VSY)
    body.append(poly([(l0, STEPS_Y), (l1, STEPS_Y), (VSX + (l1 - VSX) * k, 900), (VSX + (l0 - VSX) * k, 900)],
                     fill=PEACH, opacity=0.18))
# shadows also fall over the steps
for px in PIERS:
    body.append(rect(px - PW / 2 - 6, HORIZON, PW + 6, 36, fill=PLUM, opacity=0.35))

# ---------------- people
SKINS = ["#f1c7a5", "#e0a982", "#c98e6b", "#a86f4c", "#7d4f35"]

# Bolton: big, walking right toward the door across the shadow bars
BOLTON_H = 250
by_feet = 800
bx = 470
s = BOLTON_H / 100
hx, hy = 1.5, -86
# moustache, glasses, white hair tufts at the sides (local frame of the figure)
extra = [
    # full white moustache
    path(f"M{hx + 2},{hy + 3.2} Q{hx + 6},{hy + 1.6} {hx + 9.6},{hy + 3.4} Q{hx + 10.4},{hy + 6.4} {hx + 8},{hy + 6.6} "
         f"Q{hx + 5.5},{hy + 5.2} {hx + 2.6},{hy + 6.8} Q{hx + 1},{hy + 5.4} {hx + 2},{hy + 3.2} Z", fill="#f4f1ea"),
    # glasses
    ellipse(hx + 4.4, hy - 1.4, 2.6, 2.2, fill="none", stroke="#2a2430", stroke_width=0.8),
    path(f"M{hx + 1.8},{hy - 1.6} L{hx - 4.5},{hy - 0.8}", stroke="#2a2430", stroke_width=0.7),
    # white hair at back and side
    path(f"M{hx - 8},{hy + 1} Q{hx - 9.5},{hy + 5} {hx - 6.5},{hy + 6} L{hx - 5},{hy} Z", fill="#ece8e0"),
    # rim light from the sun behind-right on the back edge
    path(f"M-10.5,-72 Q-11,-60 -9,-46", stroke=PEACH, stroke_width=1.6, fill="none", opacity=0.7),
]
bolton = figure(bx, by_feet, BOLTON_H, facing=1,
                pose=Pose(back_arm=(-22, 14), front_arm=(20, 18), back_leg=(-19, -14), front_leg=(21, -4),
                          lean=3, head_tilt=-3),
                look=Look(skin="#efc3a3", top="#1d2340", bottom="#1a1f38", hair="#efece6", hair_style="short",
                          accent=TEAL, long_tie=True, build=1.12, face="stern", extra=extra))
# Bolton's long cast shadow on the plaza (toward the lower left)
body.append(ellipse(bx, by_feet + 3, 46, 7, fill=PLUM, opacity=0.55))
body.append(poly([(bx - 16, by_feet), (bx + 16, by_feet), (bx - 10, 900), (bx - 70, 900)], fill=PLUM, opacity=0.4))

# companion (lawyer) one step behind, carrying a folder
folder = rect(-2, -4, 16, 12, fill="#c8b48a", rx=1)
comp = figure(bx - 110, by_feet - 14, 228, facing=1,
              pose=Pose(back_arm=(-24, 16), front_arm=(10, 40), back_leg=(-17, -12), front_leg=(18, -4), lean=3),
              look=Look(skin="#d9a27c", top="#3a3448", bottom="#2a2636", hair="#5c5552", hair_style="short",
                        accent="#9a8fa3", build=1.05),
              hand_items={"front": folder})
body.append(ellipse(bx - 110, by_feet - 11, 40, 6, fill=PLUM, opacity=0.5))


def photographer(x, y, facing, h, crouch=False):
    cam = group([rect(-2, -9, 16, 12, rx=2, fill=INK), circle(15, -3, 5, fill="#2b2230"), rect(2, -13, 6, 4, fill=INK)])
    pose = Pose(lean=8, back_leg=(-8 if crouch else -10, -60 if crouch else 0), front_leg=(30 if crouch else 10, -70 if crouch else 0),
                front_arm=(85, -70), back_arm=(75, -80), head_tilt=-4)
    return figure(x, y, h, facing=facing, pose=pose,
                  look=Look(top=R.choice(["#2d2a3a", "#3b2c3c", "#24323a"]), bottom="#1f1b26",
                            hair=R.choice(["#1e1512", "#3b2a20", "#8e8a86"]), skin=R.choice(SKINS),
                            hair_style=R.choice(["short", "cap", "short"])),
                  hand_items={"front": cam})


press = [(830, 770, -1, 190, False), (930, 790, -1, 215, False), (1050, 815, -1, 240, False)]
body += [comp, bolton]
for (px, py, f, h, cr) in press:
    body.append(ellipse(px - 30, py + 3, 50, 7, fill=PLUM, opacity=0.4))
    body.append(photographer(px, py, f, h, cr))
    fx = px + f * h * 0.42
    fy = py - h * 0.78
    body.append(circle(fx, fy, 46, fill="url(#flash)"))
    body.append(path(f"M{fx},{fy - 34} L{fx + 4},{fy - 4} L{fx + 34},{fy} L{fx + 4},{fy + 4} L{fx},{fy + 34} "
                     f"L{fx - 4},{fy + 4} L{fx - 34},{fy} L{fx - 4},{fy - 4} Z", fill="#ffffff", opacity=0.9))

# rim light halos: thin peach arcs on the backs of the walkers' heads (sun behind them)
for (hx_, hy_, r_) in ((bx - 1, by_feet - BOLTON_H * 0.86, BOLTON_H * 0.09), (bx - 110 - 1, by_feet - 14 - 228 * 0.86, 228 * 0.09)):
    body.append(path(f"M{hx_ - r_ * 0.9},{hy_ + r_ * 0.4} A{r_} {r_} 0 0 1 {hx_ + r_ * 0.2},{hy_ - r_ * 0.98}",
                     fill="none", stroke=SUN, stroke_width=2.4, opacity=0.8))

# foreground framing: dark stone bollards in the lower left, cropped, with long shadows toward the viewer
for (fx, fy, fw, fh) in ((40, 690, 76, 240), (215, 760, 62, 160)):
    body.append(poly([(fx - fw / 2, fy + fh), (fx + fw / 2, fy + fh), (fx + fw / 2 - 30, 900), (fx - fw / 2 - 70, 900)],
                     fill=PLUM, opacity=0.4))
    body.append(rect(fx - fw / 2, fy, fw, fh, fill=PLUM, rx=fw / 2.5))
    body.append(rect(fx - fw / 2, fy, fw, 10, fill=PLUM3, rx=4))
    body.append(path(f"M{fx + fw / 2 - 3},{fy + 8} L{fx + fw / 2 - 3},{fy + fh}", stroke=PEACH, stroke_width=3,
                     opacity=0.55))

# near pages drift over the scene, in front
body += SPIRAL[20:]

# foreground framing: dark vignette at the bottom
body.append(rect(0, 760, 1200, 140, fill="url(#fg)", opacity=0.55))
body.append(grain_overlay(opacity=0.3))

title = "Six bars of shadow: John Bolton is sentenced"
desc = ("Graphic poster editorial illustration. From low on a courthouse plaza in a low coral winter sun, a towering "
        "generic modern federal courthouse, with a huge pale sun setting behind its roof, throws six long plum-coloured "
        "shadow bars from its six tall stone piers across the paving toward the viewer. Former national security adviser John Bolton, drawn from documented traits (white hair, full "
        "white moustache, glasses, dark suit with a teal tie), walks toward the lit entrance through the shadows, "
        "with a companion carrying a folder a step behind. Press photographers on the right raise cameras with "
        "bright flashes. Above the roof a spiral of blank typed paper pages swirls up into the sky. The six shadow "
        "bars and the flying pages are symbolic: they represent Bolton's six-month prison sentence, handed down in "
        "federal court in Greenbelt, Maryland, on Dec. 4, 2026, for retaining classified information that "
        "prosecutors said he shared in diary-like notes. The building is not a portrait of the real courthouse.")
save(document(defs, body, title, desc), OUT)
