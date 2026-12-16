"""Daily artwork, 2026-12-15: Trump closes the G20 summit at his Doral resort.

Visual idea: the host at the hub of his own summit. Trump speaks at a lectern at the exact centre of a huge
sunburst fan of member-country flags, with a blazing Florida sun at the hub and royal palms at the edges;
Cabinet members flank him on the stage; in the foreground the press pack raises cameras and hands, flashes
popping, and a big TV camera on a tripod crops in from the left.

Verified (brief): on Tuesday, Dec. 15, Trump held the closing news conference of the G20 summit he hosted at
his Miami Doral resort, flanked by Cabinet members and advisers (CBS News; NPR). Drawn: Trump (documented
traits: swept blond hair, dark suit, long red tie) speaking at a lectern; generic suited Cabinet members;
generic reporters and camera operators. Symbolic and clearly illustrative: the flag fan, the sun, the palms.
Not drawn: Putin, Xi, Zelenskyy or other leaders, legible text, logos, merchandise, signs.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-15"
R = rng(20261215)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: Miami turquoise and aqua, flamingo pink, sun yellow, ink navy; accent: hot coral flashes
SKY_T, SKY_B = "#119da4", "#9ff0df"
AQUA = "#4fd1c5"
PINK, PINK_D, PINK_L = "#f05d8c", "#c23a68", "#ff9fbd"
SUN, SUN_L = "#ffd23f", "#fff3b0"
NAVY, NAVY_D = "#1b2a49", "#111a30"
PALM, PALM_D = "#0b5d5e", "#08403f"
WHITE = "#fdf8ee"
CORAL = "#ff6b4a"

HUB = (600, 610)           # centre of the fan, behind Trump's head
STAGE_Y = 655              # stage floor line

defs = [
    linear("sky", [(0, SKY_T), (0.75, SKY_B), (1, "#d8fff3")]),
    radial("sunglow", [(0, SUN_L), (0.35, SUN), (1, "#ffd23f00")], r=0.5),
    linear("stage", [(0, PINK), (1, PINK_D)]),
    linear("lectern", [(0, "#f7f0e2"), (1, "#d9cbb0")], x2=1, y2=0),
    linear("floor", [(0, "#173a52"), (1, NAVY_D)]),
    radial("flash", [(0, "#ffffff"), (0.3, "#fffbe0cc"), (1, "#ffffff00")]),
    halftone("dots", "#ffffff", dot=1.6, spacing=9),
    halftone("dotsdark", NAVY, dot=1.4, spacing=7),
    grain_filter(),
]
body = []

# ---------------- background: sky, sun rays, sun disc
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, 660, fill="url(#dots)", opacity=0.18))
for i in range(24):
    a0 = math.radians(i * 15)
    a1 = math.radians(i * 15 + 7)
    body.append(poly([HUB, (HUB[0] + 1400 * math.cos(a0), HUB[1] + 1400 * math.sin(a0)),
                      (HUB[0] + 1400 * math.cos(a1), HUB[1] + 1400 * math.sin(a1))],
                     fill=WHITE, opacity=0.13))
body.append(circle(HUB[0], HUB[1] - 40, 330, fill="url(#sunglow)", opacity=0.9))
body.append(circle(HUB[0], HUB[1] - 40, 150, fill=SUN))
body.append(circle(HUB[0], HUB[1] - 40, 118, fill=SUN_L, opacity=0.55))


# ---------------- royal palms at the edges (illustrative Florida setting)
def palm(x, base, h, lean, scale=1.0):
    top = (x + lean, base - h)
    parts = [path(f"M{x - 16 * scale},{base} Q{x + lean * 0.3},{base - h * 0.5} {top[0] - 6 * scale},{top[1]} "
                  f"L{top[0] + 6 * scale},{top[1]} Q{x + lean * 0.3 + 14 * scale},{base - h * 0.5} {x + 16 * scale},{base} Z",
                  fill=PALM_D)]
    for k in range(9):
        ang = math.radians(-170 + k * 20 + R.uniform(-6, 6))
        L = (120 + R.uniform(-15, 20)) * scale
        ex, ey = top[0] + L * math.cos(ang), top[1] + L * math.sin(ang) + 40 * scale
        cx, cy = top[0] + L * 0.5 * math.cos(ang), top[1] + L * 0.5 * math.sin(ang) - 20 * scale
        parts.append(path(f"M{top[0]},{top[1]} Q{cx},{cy} {ex},{ey} Q{cx},{cy + 22 * scale} {top[0]},{top[1] + 10 * scale} Z",
                          fill=PALM))
    return group(parts)


body.append(palm(70, 700, 560, 30, 1.1))
body.append(palm(165, 700, 430, -20, 0.85))
body.append(palm(1130, 700, 580, -34, 1.15))
body.append(palm(1040, 700, 420, 18, 0.8))


# ---------------- the fan of flags (G20 members, simplified; symbolic)
def flag(kind, w=86, h=56):
    """Return flag shapes drawn with the hoist at (0,0), fly to +x, centred vertically."""
    y0 = -h / 2
    r = []
    def band_h(colors):
        n = len(colors)
        return [rect(0, y0 + i * h / n, w, h / n + 0.5, fill=c) for i, c in enumerate(colors)]
    def band_v(colors):
        n = len(colors)
        return [rect(i * w / n, y0, w / n + 0.5, h, fill=c) for i, c in enumerate(colors)]
    if kind == "us":
        r += [rect(0, y0, w, h, fill=WHITE)]
        r += [rect(0, y0 + i * h / 13, w, h / 13 + 0.3, fill="#c8102e") for i in range(0, 13, 2)]
        r += [rect(0, y0, w * 0.42, h * 7 / 13, fill="#1f3a7a")]
        r += [circle(4 + (i % 6) * 5.6, y0 + 4 + (i // 6) * 6, 1.1, fill=WHITE) for i in range(30)]
    elif kind == "canada":
        r += band_v(["#d52b1e", WHITE, WHITE, "#d52b1e"])
        leaf = [(0, -17), (4, -9), (8, -11), (6, 0), (13, -6), (14, -2), (18, -2), (14, 5), (16, 7), (3, 9),
                (2, 16), (-2, 16), (-3, 9), (-16, 7), (-14, 5), (-18, -2), (-14, -2), (-13, -6), (-6, 0),
                (-8, -11), (-4, -9)]
        r += [poly([(w / 2 + lx, ly) for lx, ly in leaf], fill="#d52b1e")]
    elif kind == "japan":
        r += [rect(0, y0, w, h, fill=WHITE), circle(w / 2, 0, h * 0.3, fill="#bc002d")]
    elif kind == "uk":
        r += [rect(0, y0, w, h, fill="#012169"),
              path(f"M0,{y0} L{w},{-y0} M{w},{y0} L0,{-y0}", stroke=WHITE, stroke_width=10),
              path(f"M0,{y0} L{w},{-y0} M{w},{y0} L0,{-y0}", stroke="#c8102e", stroke_width=3.5),
              rect(w / 2 - 8, y0, 16, h, fill=WHITE), rect(0, -8, w, 16, fill=WHITE),
              rect(w / 2 - 5, y0, 10, h, fill="#c8102e"), rect(0, -5, w, 10, fill="#c8102e")]
    elif kind == "france":
        r += band_v(["#002395", WHITE, "#ed2939"])
    elif kind == "germany":
        r += band_h(["#111111", "#dd0000", "#ffce00"])
    elif kind == "italy":
        r += band_v(["#009246", WHITE, "#ce2b37"])
    elif kind == "india":
        r += band_h(["#ff9933", WHITE, "#138808"]) + [circle(w / 2, 0, 7, fill="none", stroke="#000080", stroke_width=1.8)]
    elif kind == "brazil":
        r += [rect(0, y0, w, h, fill="#009c3b"),
              poly([(6, 0), (w / 2, y0 + 5), (w - 6, 0), (w / 2, -y0 - 5)], fill="#ffdf00"),
              circle(w / 2, 0, 13, fill="#002776")]
    elif kind == "mexico":
        r += band_v(["#006847", WHITE, "#ce1126"]) + [circle(w / 2, 0, 6, fill="#8a5a2b")]
    elif kind == "argentina":
        r += band_h(["#74acdf", WHITE, "#74acdf"]) + [circle(w / 2, 0, 5.5, fill="#f6b40e")]
    elif kind == "china":
        r += [rect(0, y0, w, h, fill="#de2910"),
              poly([(14 + 9 * math.cos(math.radians(-90 + k * 36)) * (1 if k % 2 == 0 else 0.42),
                     y0 + 14 + 9 * math.sin(math.radians(-90 + k * 36)) * (1 if k % 2 == 0 else 0.42)) for k in range(10)],
                   fill="#ffde00")]
        r += [circle(28 + 4 * math.cos(math.radians(a)), y0 + 13 + 6 * math.sin(math.radians(a)), 1.8, fill="#ffde00")
              for a in (-80, -30, 20, 70)]
    elif kind == "korea":
        r += [rect(0, y0, w, h, fill=WHITE), circle(w / 2, 0, 12, fill="#003478"),
              path(f"M{w / 2 - 12},0 A12,12 0 0 1 {w / 2 + 12},0 A6,6 0 0 1 {w / 2},0 A6,6 0 0 0 {w / 2 - 12},0 Z",
                   fill="#cd2e3a")]
    elif kind == "indonesia":
        r += band_h(["#ce1126", WHITE])
    elif kind == "turkey":
        r += [rect(0, y0, w, h, fill="#e30a17"), circle(w * 0.38, 0, 13, fill=WHITE), circle(w * 0.42, 0, 10.5, fill="#e30a17"),
              circle(w * 0.58, 0, 4, fill=WHITE)]
    elif kind == "saudi":
        r += [rect(0, y0, w, h, fill="#006c35"), rect(w * 0.2, 6, w * 0.6, 3, fill=WHITE)]
    elif kind == "australia":
        r += [rect(0, y0, w, h, fill="#012169"), rect(0, y0, w / 2, h / 2, fill="#012169"),
              path(f"M0,{y0} L{w / 2},0 M{w / 2},{y0} L0,0", stroke=WHITE, stroke_width=4),
              rect(w / 4 - 3, y0, 6, h / 2, fill=WHITE), rect(0, y0 + h / 4 - 3, w / 2, 6, fill=WHITE),
              rect(w / 4 - 1.5, y0, 3, h / 2, fill="#c8102e"), rect(0, y0 + h / 4 - 1.5, w / 2, 3, fill="#c8102e"),
              circle(w / 4, h / 4, 4, fill=WHITE)] + [circle(w * x, h * y, 2.2, fill=WHITE)
                                                     for x, y in ((0.72, -0.28), (0.82, -0.05), (0.66, 0.08), (0.76, 0.3))]
    elif kind == "eu":
        r += [rect(0, y0, w, h, fill="#003399")] + [circle(w / 2 + 15 * math.cos(math.radians(k * 30)),
                                                           15 * math.sin(math.radians(k * 30)), 2.3, fill="#ffcc00")
                                                    for k in range(12)]
    elif kind == "russia":
        r += band_h([WHITE, "#0039a6", "#d52b1e"])
    # slight wave: a darker fold and a shine
    r += [path(f"M{w * 0.55},{y0} Q{w * 0.62},0 {w * 0.55},{-y0} L{w * 0.7},{-y0} Q{w * 0.77},0 {w * 0.7},{y0} Z",
               fill="#000000", opacity=0.08),
          rect(0, y0, w, h, fill="none", stroke=NAVY, stroke_width=1.2, opacity=0.35)]
    return r


KINDS = ["argentina", "australia", "brazil", "canada", "china", "france", "germany", "india", "indonesia", "us",
         "italy", "japan", "korea", "mexico", "russia", "saudi", "turkey", "uk", "eu"]
N = len(KINDS)
POLE_L = 470
for i, kind in enumerate(KINDS):
    # angles fan from left-horizontal-ish to right-horizontal-ish over the top (US at the very top)
    ang = math.radians(-170 + i * (160 / (N - 1)))
    tipx, tipy = HUB[0] + POLE_L * math.cos(ang), HUB[1] + POLE_L * math.sin(ang)
    sx, sy = HUB[0] + 180 * math.cos(ang), HUB[1] + 180 * math.sin(ang)
    body.append(path(f"M{sx:.1f},{sy:.1f} L{tipx:.1f},{tipy:.1f}", stroke=NAVY, stroke_width=4, stroke_linecap="round"))
    body.append(circle(tipx, tipy, 5, fill=SUN))
    # flag hangs from the pole near its tip, rotated so the fly points outward along the radius
    fx, fy = HUB[0] + (POLE_L - 6) * math.cos(ang), HUB[1] + (POLE_L - 6) * math.sin(ang)
    deg = math.degrees(ang)
    # hoist along the pole, top edge at the tip, fly swinging clockwise (a pinwheel of flags)
    body.append(group(flag(kind), transform=f"translate({fx:.1f} {fy:.1f}) rotate({deg + 90:.1f}) translate(0 28)"))

# ---------------- back wall line / stage
body.append(rect(0, STAGE_Y - 4, 1200, 8, fill=WHITE, opacity=0.9))
body.append(rect(0, STAGE_Y + 4, 1200, 70, fill="url(#stage)"))
body.append(rect(0, STAGE_Y + 4, 1200, 70, fill="url(#dotsdark)", opacity=0.12))
body.append(rect(0, STAGE_Y + 70, 1200, 6, fill=PINK_L))
body.append(rect(0, STAGE_Y + 76, 1200, 900, fill="url(#floor)"))

# ---------------- cast shadows on the stage (backlit by the sun, falling toward the viewer)
for sx_, w_ in ((330, 34), (600, 70), (860, 34), (965, 34)):
    body.append(poly([(sx_ - w_ / 2, STAGE_Y + 3), (sx_ + w_ / 2, STAGE_Y + 3), (sx_ + w_ * 1.6 + 30, STAGE_Y + 70),
                      (sx_ - w_ * 1.6 + 30, STAGE_Y + 70)], fill=PINK_D, opacity=0.65))

# ---------------- Cabinet members flanking (generic suited figures, not likenesses)
def official(x, h, facing, skin, hair, style, tie, arms=((-8, 12), (10, 18))):
    return figure(x, STAGE_Y + 2, h, facing=facing,
                  pose=Pose(back_arm=arms[0], front_arm=arms[1], head_tilt=-2),
                  look=Look(skin=skin, top=NAVY, bottom=NAVY_D, shoes="#0b0f1c", hair=hair, hair_style=style,
                            accent=tie, long_tie=True, face="neutral", build=1.05))

body.append(official(330, 250, 1, "#d9a07c", "#2a1d18", "short", "#3a6fb0", ((4, 70), (14, 60))))
body.append(official(860, 245, -1, "#efc3a4", "#e9e4dc", "short", "#7a2e3a", ((-6, 14), (8, 20))))
body.append(official(965, 240, -1, "#f0c7a8", "#3a302c", "bald", "#2f6b5a", ((10, 70), (16, 66))))

# ---------------- rim light behind Trump
body.append(circle(HUB[0], HUB[1] - 130, 120, fill="#ffffff", opacity=0.22))

# ---------------- Trump at the lectern, speaking, facing right toward the press
TX = 590
body.append(figure(TX, STAGE_Y + 2, 300, facing=1,
                   pose=Pose(back_arm=(40, 50), front_arm=(78, 20), back_leg=(-4, 0), front_leg=(4, 0), lean=2,
                             head_tilt=-4),
                   look=Look(skin="#f2b07f", top=NAVY, bottom=NAVY_D, shoes="#0b0f1c", hair="#f2d27a",
                             hair_style="swept", accent="#d7263d", long_tie=True, face="speak", build=1.32)))

# lectern in front of him: cream with a navy panel and a microphone (no seal, no text)
LX, LT = TX + 10, STAGE_Y - 150
body.append(poly([(LX - 70, LT), (LX + 70, LT), (LX + 58, STAGE_Y + 4), (LX - 58, STAGE_Y + 4)], fill="url(#lectern)"))
body.append(rect(LX - 76, LT - 10, 152, 14, rx=3, fill=WHITE))
body.append(poly([(LX - 42, LT + 30), (LX + 42, LT + 30), (LX + 36, STAGE_Y - 20), (LX - 36, STAGE_Y - 20)], fill=NAVY))
body.append(circle(LX, LT + 75, 22, fill="none", stroke=SUN, stroke_width=3))
body.append(path(f"M{LX + 20},{LT - 8} Q{LX + 30},{LT - 50} {LX + 46},{LT - 64}", stroke="#2a2a2a", stroke_width=3,
                 fill="none"))
body.append(ellipse(LX + 49, LT - 66, 6, 4.5, fill="#2a2a2a"))

# ---------------- foreground: press pack seen from behind, cameras and hands raised
press = []
cam = lambda: group([rect(-11, -9, 22, 16, rx=3, fill="#1a1a1f"), circle(0, -1, 5.5, fill="#3a3f4a"),
                     circle(0, -1, 3, fill="#7fb7d6")])
specs = [  # x, height, top colour, skin, hair, style, raised (camera/hand/none)
    (380, 560, "#e9a23b", "#8d5a3b", "#1b1410", "bun", "camera"),
    (500, 610, "#2f7f8a", "#f0c8a6", "#7a4a2a", "short", "hand"),
    (640, 540, "#f4ede0", "#5a3a26", "#141010", "short", "none"),
    (770, 600, CORAL, "#e8b48f", "#2a1d18", "long", "camera"),
    (905, 570, "#5a4fa0", "#c98e6b", "#3a2a20", "short", "none"),
    (1030, 620, "#1f6b55", "#f2cfb2", "#c9a46a", "long", "hand"),
    (1160, 580, "#e2c14a", "#7a4b2f", "#141010", "cap", "camera"),
]
for x, h, top, skin, hair, style, raised in specs:
    if raised == "camera":
        pose = Pose(back_arm=(150, 30), front_arm=(160, 20), head_tilt=-10)
        items = {"front": cam()}
    elif raised == "hand":
        pose = Pose(back_arm=(-6, 10), front_arm=(172, 4), head_tilt=-8)
        items = None
    else:
        pose = Pose(back_arm=(-8, 10), front_arm=(8, 10), head_tilt=-6)
        items = None
    press.append(figure(x, 900 + h * 0.62, h, facing=-1, pose=pose,
                        look=Look(skin=skin, top=top, bottom="#222", hair=hair, hair_style=style), hand_items=items))
body += press
defs.append(linear("fgshade", [(0, "#0d1a30" + "00"), (1, "#0d1a30" + "b0")]))
body.append(rect(0, 700, 1200, 200, fill="url(#fgshade)"))

# camera flashes
for fx, fy, r in ((800, 600, 75), (1185, 600, 60), (405, 630, 60)):
    body.append(circle(fx, fy, r, fill="url(#flash)"))
    body.append(path(f"M{fx - r * 0.7},{fy} L{fx + r * 0.7},{fy} M{fx},{fy - r * 0.7} L{fx},{fy + r * 0.7}",
                     stroke="#ffffff", stroke_width=2.2, opacity=0.9))

# ---------------- big TV camera on a tripod, cropped at the left edge (foreground framing)
tv = [
    path("M120,900 L200,690 L215,690 L160,900 Z", fill=NAVY_D),
    path("M250,900 L205,690 L220,690 L280,900 Z", fill=NAVY_D),
    rect(150, 650, 110, 46, rx=6, fill=NAVY_D),
    rect(-40, 520, 300, 140, rx=18, fill=NAVY),
    rect(-40, 520, 300, 30, rx=14, fill="#2a3d63"),
    rect(250, 545, 70, 90, rx=8, fill=NAVY_D),
    ellipse(322, 590, 16, 46, fill="#0a0f1d"),
    ellipse(324, 590, 9, 30, fill="#2f6f8f"),
    ellipse(327, 582, 3, 9, fill="#bfe8ff", opacity=0.8),
    rect(30, 490, 120, 34, rx=6, fill="#24365a"),
    circle(230, 538, 6, fill=CORAL),
    path("M0,610 L-40,640", stroke=NAVY_D, stroke_width=14),
]
body.append(group(tv))
body.append(rect(180, 540, 6, 110, fill=SUN, opacity=0.5))   # rim light on the camera body

body.append(grain_overlay(opacity=0.32))

TITLE = "Trump closes the G20 summit at his Doral resort"
DESC = ("Editorial illustration. President Trump, with swept blond hair, a dark suit and a long red tie, speaks at a "
        "cream lectern on a flamingo-pink stage at the close of the G20 summit he hosted at his Doral resort in "
        "Florida. Behind him a huge fan of member-country flags radiates like a sunburst from a blazing yellow sun, "
        "framed by royal palms; suited Cabinet members stand on either side. In the foreground, reporters seen from "
        "behind raise cameras and hands as flashes pop, and a TV camera on a tripod points at the stage. The flag fan, "
        "sun and palms are symbolic; no other world leaders are shown.")

save(document(defs, body, TITLE, DESC), OUT)
