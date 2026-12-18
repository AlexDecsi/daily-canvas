"""Daily artwork, 2026-12-17: Congress overrides Trump's veto of the Epstein files bill.

Visual idea: the veto broken, seen from above. A bird's-eye view from the gallery down into the curved House chamber:
hundreds of tiny seated members fill the arcs of desks; behind the rostrum and the large US flag, two plainly abstract
vote panels glow with 415 green lights and 5 red; in the centre aisle lies a giant, obviously symbolic blank red wax
seal cracked in two, lit by a cone of light from the skylight.

Verified (brief): on Thursday, Dec. 17, the House voted 415-5 and the Senate 98-1 to override the veto of the Epstein
Files Transparency Act II (CBS News, WCVB). Members and the presiding officer are generic and unidentified.
Symbolic and clearly illustrative: the cracked seal, the abstract light panels (no names, numbers or text).
Not drawn: Trump, named lawmakers, Epstein, gallery visitors or survivors, released documents, any text.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-17"
R = rng(20261217)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: deep navy carpet, walnut, ivory marble, gold light; accents: vermilion seal, emerald lights
NAVY, NAVY2, NAVY3 = "#0f1a33", "#18284a", "#24396a"
WAL, WAL2, WAL3 = "#5a3420", "#3b2014", "#7c4a2c"
IVORY, IVORY2, IVORY3 = "#f4ead6", "#dccaa6", "#b49a72"
GOLD, GOLD2 = "#f2c35b", "#ffe7a6"
VERM, VERM2, VERM3 = "#d8362a", "#a82218", "#ff6a4f"
EMER, EMER2 = "#2fd38a", "#a8ffd5"
FLAG_R, FLAG_W, FLAG_B = "#b8323a", "#f3ece0", "#22336b"

SKINS = ["#f1c9a5", "#e0a982", "#c98e6b", "#a86f4c", "#7d4b32", "#5a3524"]
HAIRS = ["#2a1d18", "#4a3020", "#8a6a4a", "#c9c2b8", "#e9e4dc", "#1b1614", "#6b4a2e"]
SUITS = [NAVY3, "#2b2f3a", "#3a3f4c", "#1e2433", "#5b2333", "#3d4f6e", "#6a6f7c", "#2d3a2f", "#8a2f3c", "#3a5a8a"]

CX, CY = 600, 285      # centre of the hemicycle (the well, in front of the rostrum)
SQ = 0.52               # vertical squash of the bird's-eye ellipse

defs = [
    grain_filter(strength=0.5),
    linear("wall", [(0, IVORY), (1, IVORY2)]),
    linear("carpet", [(0, NAVY2), (1, NAVY)]),
    linear("wood", [(0, WAL3), (1, WAL2)]),
    linear("beam", [(0, GOLD2, 0.55), (0.7, GOLD, 0.18), (1, GOLD, 0)]),
    radial("pool", [(0, GOLD2, 0.55), (0.6, GOLD, 0.2), (1, GOLD, 0)]),
    radial("wax", [(0, VERM3), (0.55, VERM), (1, VERM2)]),
    radial("panelglow", [(0, EMER, 0.35), (1, EMER, 0)]),
    halftone("dots", NAVY3, dot=1.5, spacing=8, angle=30),
    halftone("wdots", IVORY3, dot=1.3, spacing=9, angle=20),
    blur("soft", 10),
    blur("softer", 28),
]
body = []

# ---------------- back wall (the rostrum wall) ----------------
body.append(rect(0, 0, 1200, 300, fill="url(#wall)"))
body.append(rect(0, 0, 1200, 300, fill="url(#wdots)", opacity=0.5))
# pilasters
for x in (60, 440, 740, 1110):
    body.append(rect(x, 0, 30, 250, fill=IVORY2))
    body.append(rect(x + 22, 0, 8, 250, fill=IVORY3, opacity=0.6))
# walnut wainscot
body.append(rect(0, 220, 1200, 80, fill="url(#wood)"))
for x in range(0, 1200, 60):
    body.append(rect(x + 6, 230, 48, 60, fill="none", stroke=WAL3, stroke_width=2, opacity=0.6))

# the large US flag behind the rostrum (13 stripes, blue canton with stars)
FX, FY, FW, FH = 485, 30, 230, 150
for i in range(13):
    body.append(rect(FX, FY + i * FH / 13, FW, FH / 13 + 0.5, fill=FLAG_R if i % 2 == 0 else FLAG_W))
body.append(rect(FX, FY, FW * 0.4, FH * 7 / 13, fill=FLAG_B))
for r_ in range(9):
    for c_ in range(6 if r_ % 2 == 0 else 5):
        sx = FX + 9 + c_ * 15 + (7 if r_ % 2 else 0)
        sy = FY + 7 + r_ * 8.6
        body.append(circle(sx, sy, 1.8, fill=FLAG_W))
body.append(rect(FX - 4, FY - 4, FW + 8, FH + 8, fill="none", stroke=GOLD, stroke_width=3))


# two abstract vote panels: 420 lights in all, 415 green ("yea") and 5 red ("nay"); no names or numbers
def panel(x0, y0, reds):
    out = [rect(x0 - 18, y0 - 18, 300 + 36, 168 + 36, fill="url(#panelglow)"),
           rect(x0 - 8, y0 - 8, 300 + 16, 168 + 16, rx=4, fill=NAVY, stroke=WAL2, stroke_width=4)]
    k = 0
    for row in range(14):
        for col in range(15):
            cx = x0 + 10 + col * 20
            cy = y0 + 6 + row * 12
            if k in reds:
                out.append(circle(cx, cy, 4.2, fill=VERM3))
                out.append(circle(cx, cy, 7, fill=VERM, opacity=0.35))
            else:
                out.append(circle(cx, cy, 3.6, fill=EMER))
            k += 1
    return out


body += panel(115, 50, {37, 131})
body += panel(785, 50, {18, 96, 177})

# ---------------- chamber floor ----------------
body.append(rect(0, 300, 1200, 600, fill="url(#carpet)"))
body.append(rect(0, 300, 1200, 600, fill="url(#dots)", opacity=0.45))

# the rostrum: three tiers of walnut, curved toward the chamber
for i, (w, y, h) in enumerate(((330, 238, 34), (270, 270, 30), (210, 298, 26))):
    body.append(path(f"M{600 - w / 2} {y} L{600 + w / 2} {y} L{600 + w / 2 - 8} {y + h} "
                     f"Q600 {y + h + 14} {600 - w / 2 + 8} {y + h} Z", fill=[WAL3, WAL, WAL2][i]))
    body.append(path(f"M{600 - w / 2} {y} L{600 + w / 2} {y}", stroke=GOLD, stroke_width=2, opacity=0.6))
# presiding officer standing at the top tier, gavel arm raised; clerks seated below
body.append(figure(600, 248, 56, facing=1,
                   pose=Pose(front_arm=(150, 30), back_arm=(20, 60)),
                   look=Look(skin=SKINS[2], top="#2b2f3a", hair=HAIRS[3], accent=GOLD, face=None)))
for x in (540, 575, 625, 660):
    body.append(ellipse(x, 282, 11, 7, fill=R.choice(SUITS)))
    body.append(circle(x, 276, 5.5, fill=R.choice(SKINS)))

# green spill light from the vote panels onto the far rows
for x in (265, 935):
    body.append(ellipse(x, 330, 260, 70, fill=EMER, opacity=0.12, filter="url(#softer)"))

# light cone from the skylight onto the centre aisle
body.append(path("M520 0 L680 0 L860 900 L340 900 Z", fill="url(#beam)", opacity=0.5))
body.append(ellipse(600, 600, 300, 120, fill="url(#pool)"))


def ept(r, t):
    return CX + r * math.cos(t), CY + r * SQ * math.sin(t)


AISLES = [math.radians(a) for a in (52, 128, 24, 156)]
CENTER_HALF = 70        # half-width of the straight centre aisle, in pixels


def in_aisle(t, r, pad=0.0):
    x, _ = ept(r, t)
    if abs(x - CX) < CENTER_HALF + pad:
        return True
    return any(abs(t - a) < 0.03 + pad / r for a in AISLES)


rows = [215 + i * 62 for i in range(14)]
for r in rows:
    # draw rows from back (small r) to front so nearer rows overlap
    scale = 0.55 + r / 900
    desk = 9 * scale
    # desk bands, broken at every aisle
    seg = []
    segments = []
    for a10 in range(40, 1761, 10):
        t = math.radians(a10 / 10)
        if in_aisle(t, r, pad=4):
            if len(seg) > 1:
                segments.append(seg)
            seg = []
        else:
            seg.append(t)
    if len(seg) > 1:
        segments.append(seg)
    for seg in segments:
        pts_in = [ept(r, t) for t in seg]
        pts_out = [ept(r + desk, t) for t in reversed(seg)]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts_in + pts_out) + " Z"
        body.append(path(d, fill=WAL))
        d2 = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts_in)
        body.append(path(d2, fill="none", stroke=WAL3, stroke_width=1.6 * scale))
    # seated members behind the desk (viewer side = larger r)
    step = (26 * scale) / r
    t = math.radians(5)
    while t < math.radians(175):
        if not in_aisle(t, r + desk + 9 * scale, pad=12 * scale) and R.random() < 0.93:
            x, y = ept(r + desk + 9 * scale, t)
            if -20 < x < 1220 and y < 830:
                sw = 10 * scale
                body.append(ellipse(x, y + 3 * scale, sw, sw * 0.62, fill=R.choice(SUITS)))
                body.append(circle(x, y - 1 * scale, 5.2 * scale, fill=R.choice(SKINS)))
                body.append(path(f"M{x - 5.2 * scale:.1f} {y - 1 * scale:.1f} a{5.2 * scale:.1f} {5.2 * scale:.1f} 0 0 1 "
                                 f"{10.4 * scale:.1f} 0 Q{x:.1f} {y - 3.5 * scale:.1f} {x - 5.2 * scale:.1f} {y - 1 * scale:.1f} Z",
                                 fill=R.choice(HAIRS)))
        t += step

# a runner of lighter carpet down the centre aisle, catching the light
body.append(path(f"M{CX - 52} 330 L{CX + 52} 330 L{CX + 62} 830 L{CX - 62} 830 Z", fill=NAVY3, opacity=0.55))
body.append(path(f"M{CX - 52} 330 L{CX + 52} 330 L{CX + 62} 830 L{CX - 62} 830 Z", fill="url(#pool)", opacity=0.6))

# ---------------- the cracked seal in the centre aisle ----------------
SX, SY, SR = 600, 600, 118


def wax_half(side, dx, dy, rot):
    # scalloped blob edge
    pts = []
    n = 40
    for i in range(n + 1):
        a = math.radians(-90 + 180 * i / n) if side > 0 else math.radians(90 + 180 * i / n)
        rr = SR * (1 + 0.035 * math.sin(i * 2.3) + 0.02 * math.sin(i * 5.1))
        pts.append((SX + rr * math.cos(a), SY + rr * SQ * 1.25 * math.sin(a)))
    # jagged crack from bottom back to top
    crack = [(SX + 8, SY + SR * 0.65), (SX - 10, SY + SR * 0.3), (SX + 12, SY + SR * 0.02),
             (SX - 6, SY - SR * 0.25), (SX + 9, SY - SR * 0.48), (SX - 2, SY - SR * 0.66)]
    if side > 0:
        pts += crack
    else:
        pts += list(reversed(crack))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    inner = [ellipse(SX, SY, SR * 0.68, SR * 0.68 * SQ * 1.25, fill="none", stroke=VERM2, stroke_width=6),
             ellipse(SX, SY, SR * 0.5, SR * 0.5 * SQ * 1.25, fill="none", stroke=VERM3, stroke_width=2.5,
                     opacity=0.8),
             poly([(SX + (30 if k % 2 == 0 else 12) * math.cos(math.radians(-90 + 36 * k)),
                    SY + (30 if k % 2 == 0 else 12) * SQ * 1.25 * math.sin(math.radians(-90 + 36 * k)))
                   for k in range(10)], fill=VERM2, opacity=0.85)]
    clip_id = f"half{side}"
    return group([
        el("clipPath", path(d), id=clip_id),
        path(d, fill="url(#wax)"),
        group(inner, clip_path=f"url(#{clip_id})"),
    ], transform=f"translate({dx} {dy}) rotate({rot} {SX} {SY})")


# two cut ribbon tails under the seal (a sealed document, its ribbon severed)
for side in (-1, 1):
    x0 = SX + side * 30
    body.append(path(f"M{x0} {SY + 20} L{x0 + side * 70} {SY + 150} L{x0 + side * 48} {SY + 140} "
                     f"L{x0 + side * 40} {SY + 168} L{x0 + side * 4} {SY + 40} Z", fill=GOLD))
    body.append(path(f"M{x0 + side * 6} {SY + 34} L{x0 + side * 52} {SY + 142}", stroke=GOLD2, stroke_width=3, opacity=0.8))
body.append(ellipse(SX, SY + 26, SR * 1.25, SR * 0.42, fill=NAVY, opacity=0.6, filter="url(#soft)"))
body.append(wax_half(-1, -13, 3, -5))
body.append(wax_half(1, 13, -2, 6))
# ---------------- foreground: gallery balustrade framing ----------------
body.append(rect(0, 828, 1200, 72, fill=WAL2))
body.append(rect(0, 828, 1200, 10, fill=WAL3))
for bx in range(10, 1200, 34):
    body.append(path(f"M{bx} 800 Q{bx - 7} 816 {bx} 832 L{bx + 14} 832 Q{bx + 21} 816 {bx + 14} 800 Z", fill=WAL2))
body.append(rect(0, 790, 1200, 14, rx=6, fill=WAL3))
body.append(rect(0, 790, 1200, 4, fill=GOLD, opacity=0.4))

body.append(grain_overlay(opacity=0.32))

TITLE = "Congress overrides Trump's veto of the Epstein files bill"
DESC = ("Graphic poster illustration seen from above, looking down from the gallery into the curved House chamber. "
        "Hundreds of small, unidentified members sit at walnut desks arranged in arcs on a navy carpet. Behind the "
        "rostrum, where a generic presiding officer stands, hangs a large US flag, flanked by two abstract light "
        "panels with 415 green lights and 5 red. In the centre aisle, lit by a cone of gold light, lies a giant blank "
        "red wax seal cracked in two, a symbol of the veto being overridden. Represents the House's 415-5 and the "
        "Senate's 98-1 votes on Dec. 17, 2026 to override the veto of the Epstein Files Transparency Act II.")

save(document(defs, body, TITLE, DESC), OUT)
