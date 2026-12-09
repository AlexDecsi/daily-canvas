"""Daily artwork, 2026-12-08: Alexandria Ocasio-Cortez says she will run for Senate in 2028.

Visual idea: the announcement arrives on a phone. Low, over-the-shoulder close-up of a hand raising a big phone into a
teal-to-coral dusk; on the glowing vertical screen Ocasio-Cortez speaks to camera, and the screen's light throws a long
beam across the sky toward a small, distant U.S. Capitol dome on the horizon (symbolic of the Senate seat).

Verified (brief): on Dec. 8 she announced in a video posted on social media that she will run for Schumer's Senate
seat in 2028, forgoing a presidential run (CBS News; AP via NBC Boston). Drawn: her, as an editorial caricature from
documented traits (long dark hair, red lipstick, gold hoops), speaking in the video; a generic viewer's hand and
shoulder. The video's real setting is not verified, so the in-video background is plain. Symbolic and clearly
illustrative: the beam and the distant Capitol. Not drawn: any text, captions, logos, platform UI branding, flags,
other politicians, crowds.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403

DATE = "2026-12-08"
R = rng(20261208)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: deep teal night, emerald, hot coral dusk, peach, cream light, gold accent
NIGHT, TEAL, TEAL2, TEAL3 = "#06232b", "#0b3d47", "#11616a", "#2a8c8a"
CORAL, CORAL2, PEACH = "#ff5a4e", "#ff8a5c", "#ffc08a"
CREAM, GOLD = "#fff3dc", "#f2b33d"
INK = "#03161b"
SKIN_V = "#b77a55"  # viewer's hand

HORIZON = 712

# phone geometry (local frame, then rotated/placed)
PW, PH = 300, 590
PX, PY, PROT = 430, 120, -7
SCR = (16, 22, PW - 32, PH - 44)  # screen rect inside phone

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, NIGHT), (0.3, TEAL), (0.55, TEAL2), (0.74, "#c4605a"), (0.88, CORAL2), (1, PEACH)]),
    linear("ground", [(0, "#123c45"), (1, INK)]),
    linear("beam", [(0, CREAM, 0.55), (0.6, PEACH, 0.22), (1, PEACH, 0.05)], x2=1, y2=0),
    radial("phoneglow", [(0, CREAM, 0.55), (0.45, PEACH, 0.22), (1, PEACH, 0)]),
    linear("video", [(0, "#f6d7a8"), (0.55, "#eeb27a"), (1, "#d6815c")]),
    radial("bokeh", [(0, CREAM, 0.7), (1, CREAM, 0)]),
    linear("jacket", [(0, "#2b2340"), (1, "#151127")]),
    linear("hair", [(0, "#3a231a"), (1, "#1c110d")]),
    radial("facelight", [(0, "#f6c9a3"), (0.7, "#e3a67c"), (1, "#c98a62")], cx=0.42, cy=0.38, r=0.65),
    halftone("skydots", TEAL3, dot=1.3, spacing=9, angle=30),
    halftone("grounddots", TEAL3, dot=1.1, spacing=8, angle=60),
    blur("soft", 16),
    blur("soft2", 4),
    el("clipPath", [rect(*SCR, rx=26)], id="screenclip"),
]
body = []

# ---------------- sky and stars
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, HORIZON, fill="url(#skydots)", opacity=0.15))
for _ in range(70):
    x, y = R.uniform(0, 1200), R.uniform(0, 330)
    body.append(circle(x, y, R.uniform(0.8, 2.2), fill=CREAM, opacity=R.uniform(0.35, 0.9)))

# ---------------- distant Washington horizon with the Capitol (right)
CAPX = 985


def capitol(cx, base, s, color, light):
    """Long low wings, a central block, a drum with columns, the cast-iron dome and the statue on top."""
    p = [
        rect(cx - 210 * s, base - 34 * s, 420 * s, 34 * s, fill=color),           # wings
        rect(cx - 225 * s, base - 40 * s, 40 * s, 40 * s, fill=color),
        rect(cx + 185 * s, base - 40 * s, 40 * s, 40 * s, fill=color),
        rect(cx - 70 * s, base - 52 * s, 140 * s, 52 * s, fill=color),           # central block
        poly([(cx - 40 * s, base - 52 * s), (cx + 40 * s, base - 52 * s), (cx, base - 66 * s)], fill=color),
        rect(cx - 48 * s, base - 92 * s, 96 * s, 40 * s, fill=color),             # lower drum
        rect(cx - 40 * s, base - 118 * s, 80 * s, 28 * s, fill=color),            # upper drum
        path(f"M{cx - 40 * s},{base - 118 * s} Q{cx - 38 * s},{base - 178 * s} {cx},{base - 182 * s} "
             f"Q{cx + 38 * s},{base - 178 * s} {cx + 40 * s},{base - 118 * s} Z", fill=color),  # dome
        rect(cx - 7 * s, base - 200 * s, 14 * s, 20 * s, fill=color),              # lantern
        rect(cx - 2 * s, base - 214 * s, 4 * s, 14 * s, fill=color),               # statue
    ]
    for k in range(-5, 6):  # lit colonnade on the drum
        p.append(rect(cx + k * 8 * s - 1.4 * s, base - 89 * s, 2.8 * s, 34 * s, fill=light, opacity=0.75))
    for k in range(-14, 15):  # windows along the wings
        if abs(k) > 4:
            p.append(rect(cx + k * 14 * s - 2 * s, base - 26 * s, 4 * s, 10 * s, fill=light, opacity=0.55))
    p.append(path(f"M{cx - 30 * s},{base - 150 * s} Q{cx - 10 * s},{base - 176 * s} {cx + 8 * s},{base - 178 * s}",
                  stroke=light, stroke_width=3 * s, fill="none", opacity=0.8))  # rim light on the dome
    return p


# beam from the phone screen to the Capitol (behind the phone, in front of the sky)
beam_src = [(PX + PW - 60, PY + 60), (PX + PW - 40, PY + 520)]
body.append(poly([beam_src[0], (CAPX - 40, HORIZON - 215), (CAPX + 60, HORIZON - 40), beam_src[1]],
                 fill="url(#beam)", opacity=0.75))
body.append(poly([(PX + PW - 50, PY + 200), (CAPX - 10, HORIZON - 190), (CAPX + 20, HORIZON - 120), (PX + PW - 45, PY + 380)],
                 fill="url(#beam)", opacity=0.6))
# soft halo around the dome where the beam lands
body.append(circle(CAPX, HORIZON - 120, 120, fill="url(#bokeh)", opacity=0.6))

# warm dusk glow behind the dome
body.append(ellipse(CAPX, HORIZON - 40, 300, 120, fill=CORAL2, opacity=0.35, filter="url(#soft)"))
# light motes travelling along the beam toward the Capitol (illustrative)
for k in range(26):
    t = R.uniform(0.05, 0.95)
    x0, y0 = PX + PW - 50, PY + 290
    x1, y1 = CAPX, HORIZON - 150
    x = x0 + (x1 - x0) * t + R.uniform(-14, 14)
    y = y0 + (y1 - y0) * t + R.uniform(-60, 60) * (1 - t)
    body.append(circle(x, y, R.uniform(1.2, 3.6) * (1.2 - t * 0.6), fill=CREAM, opacity=R.uniform(0.4, 0.9)))

# far tree line and the Capitol silhouette
for k in range(40):
    x = k * 32 + R.uniform(-6, 6)
    body.append(ellipse(x, HORIZON - 6, R.uniform(22, 34), R.uniform(10, 20), fill="#1a4b52"))
body += capitol(CAPX, HORIZON, 1.0, "#0e3a43", CREAM)

# ground
body.append(rect(0, HORIZON, 1200, 900 - HORIZON, fill="url(#ground)"))
body.append(rect(0, HORIZON, 1200, 900 - HORIZON, fill="url(#grounddots)", opacity=0.18))
body.append(rect(0, HORIZON - 2, 1200, 3, fill=PEACH, opacity=0.5))
# reflecting pool in front of the Capitol: mirrored dome glow and a long streak of the beam's light
body.append(poly([(CAPX - 260, HORIZON + 26), (CAPX + 260, HORIZON + 26), (CAPX + 330, HORIZON + 90), (CAPX - 330, HORIZON + 90)],
                 fill="#1d5560"))
body.append(poly([(CAPX - 260, HORIZON + 26), (CAPX + 260, HORIZON + 26), (CAPX + 266, HORIZON + 30), (CAPX - 266, HORIZON + 30)],
                 fill=PEACH, opacity=0.5))
body.append(poly([(CAPX - 260, HORIZON + 26), (CAPX + 260, HORIZON + 26), (CAPX + 330, HORIZON + 90), (CAPX - 330, HORIZON + 90)],
                 fill="#0d3a44", opacity=0.6))
# mirrored, squashed Capitol in the water
body.append(group(capitol(CAPX, 0, 1.0, "#0a2f37", PEACH),
                  transform=f"translate(0 {HORIZON + 30}) scale(1 -0.3)", opacity=0.8))
for k in range(7):
    yy = HORIZON + 36 + k * 8
    w = 60 - k * 6
    body.append(rect(CAPX - w, yy, 2 * w, 3, fill=CREAM, opacity=0.55 - k * 0.06))
    body.append(rect(CAPX - 200 + k * 14, yy + 2, 70, 2, fill=CORAL2, opacity=0.35))

# ---------------- the viewer: dark shoulder and head at bottom-left, seen from behind
body.append(path("M-40,900 L-40,800 Q40,760 150,770 Q250,775 320,830 L360,900 Z", fill=INK))   # shoulders
body.append(path("M95,790 Q80,720 100,660 Q130,600 190,598 Q250,600 272,660 Q290,720 262,790 Z", fill=INK))  # head (hair)
body.append(path("M108,650 Q140,602 190,600 Q240,602 266,650", stroke=CORAL2, stroke_width=4, fill="none", opacity=0.6))
body.append(path("M262,795 Q300,790 330,830", stroke=CORAL2, stroke_width=3, fill="none", opacity=0.45))
# raised forearm from the shoulder up to the wrist behind the phone
body.append(path("M300,880 Q380,800 470,735", stroke=INK, stroke_width=86, stroke_linecap="round", fill="none"))
body.append(path("M330,815 Q395,770 452,735", stroke=CORAL2, stroke_width=3, fill="none", opacity=0.35))

# ---------------- the phone
body.append(circle(PX + PW / 2, PY + PH / 2, 430, fill="url(#phoneglow)"))
# hand behind the phone: wrist rising from the arm, palm cupping the lower back of the phone
body.append(group([
    path("M10,500 Q-4,580 20,620 Q60,660 130,650 Q230,628 290,560 L280,500 Z", fill="#7a4a33"),
    path("M20,620 Q60,660 130,650", stroke=INK, stroke_width=4, fill="none", opacity=0.3),
], transform=f"translate({PX} {PY}) rotate({PROT} {PW / 2} {PH / 2})"))

# AOC portrait in the video, in screen-local coordinates
sx, sy, sw, sh = SCR
cx = sx + sw / 2
hy = sy + 215  # head centre


def portrait():
    p = [rect(*SCR, fill="url(#video)")]
    # plain, softly lit background (real setting not verified): out-of-focus light discs only
    for (bx, by, br, op) in ((sx + 40, sy + 70, 46, 0.5), (sx + 225, sy + 120, 60, 0.45), (sx + 200, sy + 330, 38, 0.3)):
        p.append(circle(bx, by, br, fill="url(#bokeh)", opacity=op))
    # long hair behind the shoulders
    p.append(path(f"M{cx - 72},{hy - 50} C{cx - 110},{hy + 20} {cx - 80},{hy + 90} {cx - 112},{hy + 150} "
                  f"C{cx - 125},{hy + 185} {cx - 100},{hy + 205} {cx - 84},{hy + 196} L{cx - 40},{hy + 120} "
                  f"L{cx + 40},{hy + 120} L{cx + 86},{hy + 198} C{cx + 104},{hy + 206} {cx + 124},{hy + 180} {cx + 110},{hy + 146} "
                  f"C{cx + 84},{hy + 88} {cx + 112},{hy + 20} {cx + 72},{hy - 50} Z", fill="url(#hair)"))
    for side in (-1, 1):  # wave highlights
        p.append(path(f"M{cx + side * 76},{hy + 10} C{cx + side * 96},{hy + 60} {cx + side * 80},{hy + 100} {cx + side * 100},{hy + 150}",
                      stroke="#6a4230", stroke_width=3, fill="none", opacity=0.55))
    # shoulders: dark jacket, open collar
    p.append(path(f"M{sx - 10},{sy + sh} L{sx - 10},{hy + 215} Q{cx - 110},{hy + 140} {cx - 30},{hy + 120} "
                  f"L{cx + 30},{hy + 120} Q{cx + 110},{hy + 140} {sx + sw + 10},{hy + 215} L{sx + sw + 10},{sy + sh} Z",
                  fill="url(#jacket)"))
    p.append(poly([(cx - 34, hy + 118), (cx + 34, hy + 118), (cx, hy + 200)], fill="#f3e6d6"))  # light top
    p.append(path(f"M{cx - 34},{hy + 118} L{cx - 6},{hy + 230} L{cx - 60},{hy + 150} Z", fill="#3a3057"))  # lapel
    p.append(path(f"M{cx + 34},{hy + 118} L{cx + 6},{hy + 230} L{cx + 60},{hy + 150} Z", fill="#3a3057"))
    # neck
    p.append(path(f"M{cx - 24},{hy + 55} L{cx - 26},{hy + 122} Q{cx},{hy + 140} {cx + 26},{hy + 122} L{cx + 24},{hy + 55} Z",
                  fill="#c98a62"))
    # face
    p.append(ellipse(cx, hy, 60, 76, fill="url(#facelight)"))
    # hair on top: side part, swept over the forehead, long strands framing the face
    p.append(path(f"M{cx - 66},{hy + 40} Q{cx - 74},{hy - 70} {cx - 10},{hy - 84} Q{cx + 60},{hy - 92} {cx + 70},{hy - 20} "
                  f"Q{cx + 72},{hy + 30} {cx + 64},{hy + 70} Q{cx + 54},{hy + 10} {cx + 46},{hy - 30} "
                  f"Q{cx + 10},{hy - 52} {cx - 22},{hy - 58} Q{cx - 50},{hy - 30} {cx - 52},{hy + 30} Z",
                  fill="url(#hair)"))
    p.append(path(f"M{cx - 20},{hy - 80} Q{cx + 30},{hy - 86} {cx + 56},{hy - 50}", stroke="#6a4230", stroke_width=3,
                  fill="none", opacity=0.8))  # hair highlight
    # brows, eyes
    for side in (-1, 1):
        ex = cx + side * 23
        p.append(path(f"M{ex - 15},{hy - 22} Q{ex},{hy - 31} {ex + 15},{hy - 22}", stroke="#24150f", stroke_width=5,
                      stroke_linecap="round", fill="none"))
        p.append(path(f"M{ex - 12},{hy - 6} Q{ex},{hy - 14} {ex + 12},{hy - 6} Q{ex},{hy + 1} {ex - 12},{hy - 6} Z",
                      fill="#fbf4ea"))
        p.append(circle(ex + 1, hy - 6.5, 5.2, fill="#2a1a12"))
        p.append(circle(ex + 2.5, hy - 8, 1.5, fill="#ffffff"))
        p.append(path(f"M{ex - 13},{hy - 7} Q{ex},{hy - 16} {ex + 13},{hy - 7}", stroke="#1a100c", stroke_width=2.2,
                      fill="none"))
    # nose
    p.append(path(f"M{cx + 2},{hy - 2} Q{cx + 8},{hy + 18} {cx + 1},{hy + 22} Q{cx - 5},{hy + 23} {cx - 8},{hy + 20}",
                  stroke="#a8694a", stroke_width=2.4, fill="none", stroke_linecap="round"))
    # red lips, open mid-sentence
    p.append(path(f"M{cx - 22},{hy + 40} Q{cx - 8},{hy + 32} {cx},{hy + 35} Q{cx + 8},{hy + 32} {cx + 22},{hy + 40} "
                  f"Q{cx},{hy + 60} {cx - 22},{hy + 40} Z", fill="#d0182d"))
    p.append(path(f"M{cx - 15},{hy + 41} Q{cx},{hy + 38} {cx + 15},{hy + 41} Q{cx},{hy + 51} {cx - 15},{hy + 41} Z",
                  fill="#4a0a12"))
    p.append(path(f"M{cx - 12},{hy + 41.5} Q{cx},{hy + 39.5} {cx + 12},{hy + 41.5}", stroke="#ffffff",
                  stroke_width=2.4, fill="none"))  # teeth
    # cheeks
    for side in (-1, 1):
        p.append(ellipse(cx + side * 36, hy + 20, 13, 8, fill=CORAL, opacity=0.18))
    # gold hoop earrings
    for side in (-1, 1):
        p.append(circle(cx + side * 60, hy + 34, 15, fill="none", stroke=GOLD, stroke_width=4))
        p.append(path(f"M{cx + side * 60 - 10},{hy + 24} A15 15 0 0 1 {cx + side * 60 + 6},{hy + 20}",
                      stroke="#fff0b0", stroke_width=2, fill="none"))
    # generic video controls (no text, no branding): progress bar and a pause glyph
    p.append(rect(sx + 22, sy + sh - 34, sw - 44, 5, rx=2.5, fill="#ffffff", opacity=0.45))
    p.append(rect(sx + 22, sy + sh - 34, (sw - 44) * 0.36, 5, rx=2.5, fill=CORAL))
    p.append(circle(sx + 22 + (sw - 44) * 0.36, sy + sh - 31.5, 7, fill="#ffffff"))
    return group(p, clip_path="url(#screenclip)")


phone = [
    rect(6, 10, PW, PH, rx=44, fill=INK, opacity=0.5, filter="url(#soft2)"),   # drop shadow
    rect(0, 0, PW, PH, rx=44, fill="#11161c"),
    rect(3, 3, PW - 6, PH - 6, rx=41, fill="none", stroke="#3c4752", stroke_width=2),
    portrait(),
    rect(PW / 2 - 40, 30, 80, 16, rx=8, fill="#05080b"),                           # camera island
    path(f"M{PW - 2},{90} L{PW - 2},{PH - 90}", stroke=PEACH, stroke_width=3, opacity=0.6),  # rim light
    rect(*SCR, rx=26, fill="none", stroke=CREAM, stroke_width=1.5, opacity=0.3),
    # glare
    poly([(SCR[0], SCR[1] + 40), (SCR[0] + 90, SCR[1]), (SCR[0] + 140, SCR[1]), (SCR[0], SCR[1] + 120)],
         fill="#ffffff", opacity=0.07),
]
body.append(group(phone, transform=f"translate({PX} {PY}) rotate({PROT} {PW / 2} {PH / 2})"))

# hand: palm behind the lower phone, thumb on the left edge, fingertips on the right edge
hand = [
    path("M-2,470 Q-22,500 -14,540 Q2,560 22,548 L24,486 Q14,462 -2,470 Z", fill="#c58a63"),  # thumb on the left edge
    path("M-14,500 Q-12,478 2,472", stroke=PEACH, stroke_width=3, fill="none", opacity=0.7),
]
for k, (fy, fl) in enumerate(((430, 34), (470, 38), (510, 36), (548, 30))):
    hand.append(rect(PW - 14, fy, fl, 26, rx=13, fill=SKIN_V))
    hand.append(path(f"M{PW - 10},{fy + 3} Q{PW + fl - 14},{fy - 2} {PW + fl - 3},{fy + 10}", stroke=PEACH,
                     stroke_width=2, fill="none", opacity=0.6))
body.append(group(hand, transform=f"translate({PX} {PY}) rotate({PROT} {PW / 2} {PH / 2})"))

body.append(grain_overlay(opacity=0.3))

title = "One video, one seat: Ocasio-Cortez announces a 2028 Senate run"
desc = ("Graphic poster editorial illustration. Seen over the dark shoulder of a viewer, a hand raises a large phone "
        "into a teal and coral dusk sky. On the glowing screen Rep. Alexandria Ocasio-Cortez, drawn as a caricature "
        "with long dark hair, red lipstick and gold hoop earrings, speaks to camera in a video, with a progress bar "
        "below. The screen's light throws a long beam across the sky to a small, distant U.S. Capitol dome on the "
        "horizon. It represents her Dec. 8, 2026, announcement, in a video posted on social media, that she will run "
        "for Chuck Schumer's Senate seat in 2028 instead of for president. The beam and Capitol are symbolic, not a "
        "real location.")
save(document(defs, body, title, desc), OUT)
