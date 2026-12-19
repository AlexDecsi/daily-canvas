"""Daily artwork, 2026-12-18: Luigi Mangione sentenced to 35 years in federal prison.

Visual idea: the weight of the sentence, seen from behind the defendant. A low over-the-shoulder view from behind a
small dark figure standing at the defense table, looking up at a towering oak federal bench where a tiny robed judge
sits under a large blank gold roundel; tall courtroom windows throw long bars of light across the floor, so the
window shadows fall over the defendant like prison bars (plainly illustrative); lawyers flank him, and the gallery
benches at the side hold seated, unidentifiable figures.

Verified (brief): on Dec. 18, Judge Margaret Garnett in Manhattan federal court sentenced Mangione to 35 years and
four months; Mangione spoke and apologized; Thompson's family spoke (NPR; PBS/AP).
Generic and unidentifiable: the defendant (seen only from behind), the judge, lawyers, gallery.
Not drawn: Thompson, the shooting, any weapon, faces or likenesses, handcuffs, protesters, any text or numbers.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-18"
R = rng(20261218)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: deep teal-green walls, honey oak, cream light; accent: oxblood
TEAL, TEAL2, TEAL3, TEAL4 = "#0f3b3a", "#0a2a2a", "#1c5753", "#2d7a70"
OAK, OAK2, OAK3, OAK4 = "#c98a43", "#9a6029", "#6e3f19", "#e2ae68"
CREAM, CREAM2 = "#fbefd2", "#f2d9a0"
OX, OX2, OX3 = "#7d1e2a", "#5a121c", "#a83442"
GOLD, GOLD2 = "#e7b64e", "#fbe2a0"
INK = "#081818"

SKINS = ["#f1c9a5", "#e0a982", "#c98e6b", "#a86f4c", "#7d4b32", "#5a3524"]
HAIRS = ["#2a1d18", "#4a3020", "#8a6a4a", "#c9c2b8", "#1b1614", "#6b4a2e"]
COATS = ["#1e2a33", "#2b2f3a", "#3a3f4c", "#4c3a33", OX2, "#33403d", "#5b5560"]

VX, VY = 600, 330   # vanishing point (behind the bench)

defs = [
    grain_filter(strength=0.5),
    linear("wall", [(0, TEAL2), (1, TEAL)]),
    linear("floor", [(0, OX2), (1, OX)]),
    linear("oak", [(0, OAK4), (1, OAK2)]),
    linear("oakdk", [(0, OAK2), (1, OAK3)]),
    linear("win", [(0, "#ffffff"), (1, CREAM2)]),
    linear("shaft", [(0, CREAM, 0.0), (0.25, CREAM, 0.30), (1, CREAM, 0.06)], x2=1, y2=1),
    radial("halo", [(0, GOLD2, 0.55), (0.5, GOLD, 0.18), (1, GOLD, 0)]),
    radial("roundel", [(0, GOLD2), (0.7, GOLD), (1, "#b8862c")]),
    halftone("dots", TEAL3, dot=1.4, spacing=8, angle=30),
    halftone("odots", OX3, dot=1.4, spacing=7, angle=60),
    blur("soft", 8),
    blur("softer", 26),
]
body = []

# ---------------- room shell in one-point perspective ----------------
# back wall
body.append(rect(0, 0, 1200, 900, fill="url(#wall)"))
body.append(rect(0, 0, 1200, 900, fill="url(#dots)", opacity=0.35))
# coffered ceiling band
body.append(poly([(0, 0), (1200, 0), (1010, 60), (190, 60)], fill=TEAL2))
for i in range(9):
    x0 = 190 + i * 820 / 8
    body.append(path(f"M{x0:.0f} 60 L{(x0 - 600) * 1.6 + 600:.0f} 0", stroke=TEAL, stroke_width=3))
body.append(rect(190, 56, 820, 6, fill=OAK3))

# back wall oak panelling behind the bench: tall pilasters
for x in range(205, 1000, 82):
    body.append(rect(x, 70, 60, 340, fill=TEAL3, opacity=0.55))
    body.append(rect(x + 50, 70, 10, 340, fill=TEAL2, opacity=0.6))

# left side wall with three tall windows (the light source)
body.append(poly([(0, 0), (190, 60), (190, 560), (0, 900)], fill=TEAL))
WINS = [(14, 120, 50, 700), (82, 135, 46, 610), (140, 148, 34, 540)]
for i, (x, top, w, bot) in enumerate([(18, 90, 52, 640), (88, 108, 44, 585), (146, 122, 30, 540)]):
    # window as a perspective quad on the side wall
    x2 = x + w
    t1 = top + (x2 - x) * 0.32
    b1 = bot - (x2 - x) * 0.9
    body.append(poly([(x, top), (x2, t1), (x2, b1), (x, bot)], fill="url(#win)"))
    # mullions
    for k in (1, 2, 3):
        yy, yy2 = top + (bot - top) * k / 4, t1 + (b1 - t1) * k / 4
        body.append(path(f"M{x} {yy:.0f} L{x2} {yy2:.0f}", stroke=TEAL2, stroke_width=4))
    body.append(path(f"M{(x + x2) / 2:.0f} {(top + t1) / 2:.0f} L{(x + x2) / 2:.0f} {(bot + b1) / 2:.0f}",
                     stroke=TEAL2, stroke_width=4))
    body.append(poly([(x, top), (x2, t1), (x2, b1), (x, bot)], fill="none", stroke=OAK3, stroke_width=5))

# right side wall (darker, gallery side)
body.append(poly([(1200, 0), (1010, 60), (1010, 560), (1200, 900)], fill=TEAL2))
for x in (1030, 1080, 1140):
    k = (x - 1010) / 190
    body.append(poly([(x, 60 - 60 * k + 40), (x + 18, 60 - 60 * (k + 0.09) + 40),
                      (x + 18, 560 + 340 * (k + 0.09) - 90), (x, 560 + 340 * k - 90)], fill=TEAL, opacity=0.8))

# floor
body.append(poly([(190, 560), (1010, 560), (1200, 900), (0, 900)], fill="url(#floor)"))
body.append(poly([(190, 560), (1010, 560), (1200, 900), (0, 900)], fill="url(#odots)", opacity=0.3))

# ---------------- the bench ----------------
# blank gold roundel high on the wall, with a halo
body.append(circle(600, 165, 170, fill="url(#halo)"))
body.append(circle(600, 165, 84, fill=OAK3))
body.append(circle(600, 165, 76, fill="url(#roundel)"))
body.append(circle(600, 165, 58, fill="none", stroke="#b8862c", stroke_width=3))
body.append(circle(600, 165, 50, fill="none", stroke=GOLD2, stroke_width=1.5, opacity=0.8))
for k in range(24):
    import math
    a = math.radians(k * 15)
    body.append(path(f"M{600 + 62 * math.cos(a):.1f} {165 + 62 * math.sin(a):.1f} "
                     f"L{600 + 72 * math.cos(a):.1f} {165 + 72 * math.sin(a):.1f}", stroke="#b8862c", stroke_width=2))
# tall judge's chair back
body.append(path("M566 300 L566 248 Q600 230 634 248 L634 300 Z", fill=OX))
body.append(path("M572 300 L572 254 Q600 240 628 254 L628 300 Z", fill=OX3, opacity=0.5))
# the judge: small, generic, robed, seated high (visible from the chest up)
body.append(path("M582 318 Q584 288 600 286 Q616 288 618 318 Z", fill=INK))
body.append(path("M596 289 L600 300 L604 289 Z", fill=CREAM))
body.append(ellipse(600, 276, 9, 10.5, fill=SKINS[1]))
body.append(path("M590 280 Q588 262 600 263 Q613 263 611 281 Q612 290 608 291 Q608 272 600 270 Q592 272 593 291 "
                 "Q588 290 590 280 Z", fill=HAIRS[1]))
# lamps on the bench
for x in (500, 700):
    body.append(rect(x - 2, 284, 4, 30, fill=GOLD))
    body.append(path(f"M{x - 14} 290 L{x + 14} 290 L{x + 8} 278 L{x - 8} 278 Z", fill=TEAL4))
    body.append(ellipse(x, 300, 34, 12, fill=CREAM, opacity=0.25, filter="url(#soft)"))
# the bench itself: a tall, wide oak wall rising above the well
body.append(rect(350, 310, 500, 16, fill=OAK4))
body.append(rect(360, 326, 480, 250, fill="url(#oak)"))
for x in range(372, 840, 78):
    body.append(rect(x, 342, 62, 214, fill="none", stroke=OAK2, stroke_width=3))
    body.append(rect(x + 6, 348, 50, 202, fill=OAK, opacity=0.35))
body.append(rect(360, 326, 480, 8, fill=OAK3, opacity=0.6))
# lower clerk's desk in front of the bench
body.append(rect(450, 520, 300, 70, fill="url(#oakdk)"))
body.append(rect(440, 512, 320, 10, fill=OAK4))
for x in (520, 680):
    body.append(ellipse(x, 515, 13, 8, fill=R.choice(COATS)))
    body.append(circle(x, 503, 7, fill=R.choice(SKINS)))
    body.append(path(f"M{x - 7} 503 a7 7 0 0 1 14 0 Q{x} 498 {x - 7} 503 Z", fill=R.choice(HAIRS)))
# a US flag on a pole beside the bench (the usual federal courtroom flag)
body.append(rect(872, 170, 4, 400, fill=GOLD))
body.append(circle(874, 166, 6, fill=GOLD))
DRAPE = "M876 180 Q904 196 900 250 Q896 310 906 362 Q890 366 882 350 Q878 300 876 260 Z"
defs.append(el("clipPath", path(DRAPE), id="flagclip"))
stripes = [rect(870, 176 + k * 15, 40, 15, fill="#b8323a" if k % 2 == 0 else "#f3ece0") for k in range(13)]
stripes.append(rect(870, 176, 40, 70, fill="#22336b"))
stripes.append(path("M890 176 L890 370", stroke=INK, stroke_width=8, opacity=0.18))
body.append(group(stripes, clip_path="url(#flagclip)"))

# ---------------- gallery benches on the right (unidentifiable seated figures) ----------------
for row in range(5):
    k = row / 4
    y = 600 + row * 62
    x0 = 860 + row * 24
    x1 = 1200
    # people seated behind the pew back
    n = int((x1 - x0) / (30 + 6 * k))
    for i in range(n + 1):
        px = x0 + 18 + i * (30 + 6 * k) + R.uniform(-4, 4)
        s = 0.9 + 0.5 * k
        if R.random() < 0.85:
            body.append(ellipse(px, y - 18 * s, 12 * s, 14 * s, fill=R.choice(COATS)))
            body.append(circle(px, y - 40 * s, 8 * s, fill=R.choice(SKINS)))
            body.append(path(f"M{px - 8 * s:.1f} {y - 40 * s:.1f} a{8 * s:.1f} {8 * s:.1f} 0 0 1 {16 * s:.1f} 0 "
                             f"Q{px:.1f} {y - 44 * s:.1f} {px - 8 * s:.1f} {y - 40 * s:.1f} Z", fill=R.choice(HAIRS)))
    body.append(rect(x0, y - 10, x1 - x0, 22 + 6 * k, fill="url(#oak)"))
    body.append(rect(x0, y - 12, x1 - x0, 5, fill=OAK4))
# the bar rail between well and gallery
body.append(poly([(845, 585), (1200, 770), (1200, 790), (845, 600)], fill=OAK3))

# ---------------- prosecution table (right, mid-ground) ----------------
body.append(poly([(620, 640), (800, 640), (812, 662), (610, 662)], fill=OAK4))
body.append(rect(615, 662, 192, 50, fill="url(#oakdk)"))
for x, sk in ((650, 2), (700, 4), (750, 0)):
    body.append(figure(x, 700, 96, facing=-1,
                       pose=Pose(front_arm=(40, 60), back_arm=(30, 70), front_leg=(70, -80), back_leg=(70, -80)),
                       look=Look(skin=SKINS[sk], top=R.choice(COATS[:4]), hair=R.choice(HAIRS), accent=OX3)))
body.append(rect(615, 662, 192, 50, fill="url(#oakdk)"))

# ---------------- window light falling across the floor as bars ----------------
# each shaft runs from a window down and to the right across the floor and over the defense table
shafts = []
for i, (x0, x1) in enumerate(((60, 150), (210, 290), (350, 420), (480, 540))):
    dx = 330
    shafts.append(poly([(x0, 560), (x1, 560), (x1 + dx + 260, 900), (x0 + dx + 170, 900)], fill=CREAM))
defs.append(el("clipPath", poly([(190, 560), (1010, 560), (1200, 900), (0, 900)]), id="floorclip"))
light = group(shafts, opacity=0.3, clip_path="url(#floorclip)")
body.append(light)
# brighter crisp edges of the same bars on the floor
for (x0, x1) in ((60, 150), (210, 290), (350, 420), (480, 540)):
    body.append(path(f"M{x0} 560 L{x0 + 500} 900", stroke=CREAM, stroke_width=2, opacity=0.3,
                     clip_path="url(#floorclip)"))

# ---------------- foreground: defense table and the three figures seen from behind ----------------


def back_figure(cx, top, w, h, coat, hair, skin, hair_style="short", shoulder_light=None):
    """A person seen from behind, cropped at the waist: head, neck, shoulders, back."""
    out = []
    hr = w * 0.2
    hy = top + hr
    # torso / jacket
    out.append(path(f"M{cx - w / 2} {top + h} L{cx - w / 2 + 4} {hy + hr * 2.2} Q{cx - w * 0.48} {hy + hr * 1.35} "
                    f"{cx - w * 0.25} {hy + hr * 1.25} L{cx + w * 0.25} {hy + hr * 1.25} Q{cx + w * 0.48} {hy + hr * 1.35} "
                    f"{cx + w / 2 - 4} {hy + hr * 2.2} L{cx + w / 2} {top + h} Z", fill=coat))
    # centre back seam and collar
    out.append(path(f"M{cx} {hy + hr * 1.7} L{cx} {top + h}", stroke=_dk(coat), stroke_width=3))
    out.append(path(f"M{cx - w * 0.17} {hy + hr * 1.2} Q{cx} {hy + hr * 1.6} {cx + w * 0.17} {hy + hr * 1.2} "
                    f"L{cx + w * 0.2} {hy + hr * 1.33} Q{cx} {hy + hr * 1.8} {cx - w * 0.2} {hy + hr * 1.33} Z",
                    fill=_dk(coat)))
    # neck
    out.append(rect(cx - hr * 0.42, hy + hr * 0.6, hr * 0.84, hr * 0.7, fill=skin))
    # ears
    out.append(ellipse(cx - hr * 0.98, hy + hr * 0.1, hr * 0.16, hr * 0.28, fill=skin))
    out.append(ellipse(cx + hr * 0.98, hy + hr * 0.1, hr * 0.16, hr * 0.28, fill=skin))
    # head (back of the head: mostly hair)
    out.append(ellipse(cx, hy, hr, hr * 1.12, fill=hair))
    if hair_style == "bun":
        out.append(circle(cx, hy - hr * 0.2, hr * 0.48, fill=_dk(hair)))
    elif hair_style == "long":
        out.append(path(f"M{cx - hr} {hy} Q{cx - hr * 1.1} {hy + hr * 1.9} {cx - hr * 0.3} {hy + hr * 1.9} "
                        f"L{cx + hr * 0.3} {hy + hr * 1.9} Q{cx + hr * 1.1} {hy + hr * 1.9} {cx + hr} {hy} Z", fill=hair))
    else:
        out.append(path(f"M{cx - hr * 0.55} {hy - hr * 0.5} Q{cx} {hy - hr * 0.75} {cx + hr * 0.4} {hy - hr * 0.3}",
                        stroke=_dk(hair), stroke_width=2, fill="none", opacity=0.7))
    if shoulder_light:
        out.append(path(f"M{cx - w * 0.47} {hy + hr * 1.9} Q{cx - w * 0.4} {hy + hr * 1.35} {cx - w * 0.22} {hy + hr * 1.3}",
                        stroke=shoulder_light, stroke_width=4, fill="none", opacity=0.8))
        out.append(path(f"M{cx - hr * 0.95} {hy - hr * 0.6} Q{cx - hr * 0.6} {hy - hr * 1.05} {cx} {hy - hr * 1.1}",
                        stroke=shoulder_light, stroke_width=3, fill="none", opacity=0.7))
    return out


def _dk(c):
    h = c.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#{:02x}{:02x}{:02x}".format(int(r * 0.7), int(g * 0.7), int(b * 0.7))


# defense table top in steep perspective
body.append(poly([(120, 760), (900, 760), (980, 900), (40, 900)], fill="url(#oak)"))
body.append(poly([(120, 760), (900, 760), (906, 770), (114, 770)], fill=OAK4))
# papers and a microphone on the table (no legible text)
body.append(poly([(300, 790), (372, 784), (380, 828), (306, 834)], fill=CREAM))
body.append(poly([(318, 800), (360, 797), (362, 802), (320, 805)], fill=TEAL3, opacity=0.4))
body.append(poly([(318, 812), (362, 809), (364, 814), (320, 817)], fill=TEAL3, opacity=0.4))
body.append(poly([(690, 800), (760, 806), (752, 846), (682, 840)], fill=CREAM2))
body.append(rect(520, 770, 8, 40, fill=INK))
body.append(path("M524 772 Q528 730 560 712", stroke=INK, stroke_width=4, fill="none"))
body.append(ellipse(563, 710, 7, 5, fill=INK))
body.append(ellipse(524, 812, 26, 7, fill=INK))

# defence lawyer (left), defendant (centre, standing), defence lawyer (right)
body += back_figure(215, 590, 180, 310, "#2e2a33", HAIRS[1], SKINS[1], hair_style="long", shoulder_light=CREAM2)
body += back_figure(850, 600, 175, 300, "#283338", HAIRS[3], SKINS[2], shoulder_light=CREAM2)
DEF = back_figure(480, 500, 220, 400, "#1c2226", HAIRS[0], SKINS[1], shoulder_light=CREAM)
defs.append(el("clipPath", DEF, id="defclip"))
body += DEF

# the bars of window light continue over the people and the table (illustrative "bars")
bars = []
for k in range(-4, 8):
    x0 = 250 + k * 70
    bars.append(poly([(x0, 400), (x0 + 34, 400), (x0 + 34 + 300, 900), (x0 + 300, 900)], fill=CREAM))
body.append(group(bars, opacity=0.13, clip_path="url(#defclip)"))

# ---------------- foreground framing: the dark bar rail at the bottom ----------------
body.append(rect(0, 868, 1200, 32, fill=OAK3))
body.append(rect(0, 864, 1200, 6, fill=OAK4))

defs.append(radial("vig", [(0, INK, 0), (0.62, INK, 0), (1, INK, 0.55)], cx=0.5, cy=0.45, r=0.75))
body.append(rect(0, 0, 1200, 900, fill="url(#vig)"))
# a soft beam of light from the windows catching the defendant's shoulders
body.append(ellipse(470, 600, 150, 40, fill=CREAM, opacity=0.12, filter="url(#softer)"))
body.append(grain_overlay(opacity=0.32))

TITLE = "Luigi Mangione sentenced to 35 years in federal prison"
DESC = ("Graphic poster illustration of a federal courtroom seen from behind the defense table. In the foreground, a "
        "dark-haired man in a dark jacket stands with his back to the viewer between two lawyers, facing a towering oak "
        "judge's bench where a small, generic robed judge sits beneath a large blank gold roundel, beside a US flag. "
        "Long bars of light from tall windows on the left fall across the oxblood floor and the figures. Unidentifiable "
        "people sit in the gallery pews on the right; prosecutors sit at a table in the middle. Represents Luigi "
        "Mangione's sentencing to 35 years and four months in Manhattan federal court on Dec. 18, 2026.")

save(document(defs, body, TITLE, DESC), OUT)
