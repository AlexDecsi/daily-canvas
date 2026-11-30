"""Daily artwork, 2026-11-29: Beach Boys co-founder Mike Love dies at 85.

Visual idea: the last song at sundown. From deep inside a silhouetted beach crowd, hands raised, we look up at
a small beachfront stage dwarfed by a colossal setting sun; the frontman, a pure backlit silhouette with one
arm flung up to the crowd, stands at the mic in a single spotlight cone while the sun sinks into a striped sea
and two palms lean in like curtains. A tribute, not a news scene.

Verified (brief): Mike Love, co-founder and longtime frontman / on-stage master of ceremonies of the Beach Boys,
lead singer on upbeat songs, died Nov. 28 at 85 (AP, NBC). Drawn: a generic, faceless frontman silhouette, generic
unidentifiable bandmate silhouettes, a generic crowd. Not drawn: any likeness, face, text, band name, song titles,
a specific venue or date, or a cause of death.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-29"
R = rng(20261129)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: dusk violet, magenta, coral, sun gold, sea teal, plum silhouettes
VIOLET, MAGENTA, CORAL, GOLD, PALE = "#2b1748", "#b8306c", "#ff7b4f", "#ffc85c", "#fff1c9"
TEAL, TEAL2, TEAL3 = "#1f8a8c", "#16606a", "#2fb3a8"
PLUM, PLUM2 = "#1d0e2b", "#2c1640"
RIM = "#ff9a62"
HORIZON = 560

defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, VIOLET), (0.38, "#6b2160"), (0.66, MAGENTA), (0.85, CORAL), (1, GOLD)]),
    radial("sunglow", [(0, PALE, 0.9), (0.45, GOLD, 0.55), (1, CORAL, 0)]),
    linear("sun", [(0, PALE), (0.55, GOLD), (1, "#ff9a3c")]),
    linear("sea", [(0, TEAL3), (0.4, TEAL), (1, TEAL2)]),
    linear("cone", [(0, PALE, 0.75), (1, PALE, 0.0)]),
    linear("beamup", [(0, PALE, 0.0), (1, PALE, 0.8)]),
    linear("sand", [(0, "#5a2a4a"), (1, PLUM2)]),
    halftone("dots", PALE, dot=1.6, spacing=9, angle=30),
]
body = []

# --- background: sky, glow, giant sun
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(rect(0, 0, 1200, HORIZON, fill="url(#dots)", opacity=0.12))
body.append(circle(600, 500, 520, fill="url(#sunglow)"))
body.append(circle(600, 520, 330, fill="url(#sun)"))
# sun cut by thin dusk stripes near its base (retro sunset)
for i, (y, h) in enumerate([(430, 6), (462, 9), (494, 12), (526, 16)]):
    body.append(rect(250, y, 700, h, fill=CORAL, opacity=0.85))
# a few long thin clouds across the sun
for (x, y, w) in [(120, 250, 380), (720, 210, 340), (380, 330, 260), (860, 360, 300)]:
    body.append(rect(x, y, w, 7, rx=3.5, fill=VIOLET, opacity=0.45))
    body.append(rect(x + 40, y + 13, w * 0.6, 5, rx=2.5, fill=VIOLET, opacity=0.3))

# --- sea with a column of sun glitter
body.append(rect(0, HORIZON, 1200, 180, fill="url(#sea)"))
for i in range(16):
    y = HORIZON + 6 + i * 11
    w = 300 - i * 9 + R.uniform(-20, 20)
    body.append(rect(600 - w / 2, y, w, 3 + i * 0.25, rx=2, fill=GOLD, opacity=0.75 - i * 0.03))
for i in range(40):
    x, y = R.uniform(0, 1200), R.uniform(HORIZON + 10, HORIZON + 170)
    if abs(x - 600) > 160:
        body.append(rect(x, y, R.uniform(20, 70), 2.5, rx=1, fill=PALE, opacity=0.35))
# a curling wave left and right
for side in (-1, 1):
    x0 = 600 + side * 560
    body.append(path(f"M{x0 - side * 260} 735 Q{x0 - side * 120} 640 {x0 + side * 20} 660 "
                     f"Q{x0 - side * 60} 690 {x0 - side * 40} 735 Z", fill=TEAL3, opacity=0.9))
    body.append(path(f"M{x0 - side * 200} 735 Q{x0 - side * 100} 672 {x0 + side * 10} 664",
                     fill="none", stroke=PALE, stroke_width=4, opacity=0.7))

# --- beach sand band
body.append(path("M0 730 Q600 705 1200 730 L1200 900 L0 900 Z", fill="url(#sand)"))


# --- palms framing the scene
def palm(x, y, height, lean, flip):
    out = []
    tx, ty = x + lean, y - height
    out.append(path(f"M{x - 14} {y} Q{x + lean * 0.2} {y - height * 0.55} {tx - 5} {ty} "
                    f"L{tx + 7} {ty + 4} Q{x + lean * 0.25 + 16} {y - height * 0.5} {x + 14} {y} Z", fill=PLUM))
    for k in range(7):
        a = math.radians(-170 + k * 30 + flip * 8)
        L = 150 + (k % 3) * 25
        ex, ey = tx + math.cos(a) * L, ty + math.sin(a) * L * 0.55 + 40
        mx, my = tx + math.cos(a) * L * 0.5, ty + math.sin(a) * L * 0.4 - 25
        out.append(path(f"M{tx} {ty} Q{mx} {my - 18} {ex} {ey} Q{mx} {my + 8} {tx} {ty + 6} Z", fill=PLUM))
    return group(out)


body.append(palm(70, 900, 640, 120, 1))
body.append(palm(1150, 900, 600, -130, -1))
body.append(palm(-20, 900, 470, 90, 1))

# fanned beams from the truss lamps sweeping up into the dusk (behind the stage)
for lx, ang in ((420, -32), (520, -14), (680, 14), (780, 32)):
    a = math.radians(ang)
    L = 520
    ex, ey = lx + math.sin(a) * L, 345 - math.cos(a) * L
    w = 70
    body.append(path(f"M{lx - 6} 345 L{lx + 6} 345 L{ex + w} {ey} L{ex - w} {ey} Z", fill="url(#beamup)",
                     opacity=0.55))

# --- stage: deck, truss towers, lamps
SY = 655
body.append(rect(330, SY, 540, 70, fill=PLUM2))
body.append(rect(330, SY, 540, 6, fill=RIM, opacity=0.9))
for i in range(9):
    body.append(rect(345 + i * 60, SY + 18, 3, 50, fill=PLUM, opacity=0.8))
for tx in (345, 835):
    body.append(rect(tx, 330, 20, SY - 330, fill="none", stroke=PLUM, stroke_width=4))
    for yy in range(330, SY, 26):
        body.append(path(f"M{tx} {yy} L{tx + 20} {yy + 26} M{tx + 20} {yy} L{tx} {yy + 26}",
                         stroke=PLUM, stroke_width=2))
body.append(rect(345, 322, 510, 16, fill=PLUM))
# spotlight cone onto the frontman
body.append(path("M585 338 L615 338 L700 SY L500 SY Z".replace("SY", str(SY)), fill="url(#cone)"))
body.append(ellipse(600, SY + 2, 110, 10, fill=PALE, opacity=0.55))
for lx in (420, 520, 600, 680, 780):
    body.append(rect(lx - 12, 338, 24, 18, rx=4, fill=PLUM))
    body.append(circle(lx, 360, 7, fill=PALE if lx == 600 else GOLD, opacity=0.95))

SIL = Look(skin=PLUM, top=PLUM, top_shade=PLUM, bottom=PLUM, shoes=PLUM, hair=PLUM)


def rimmed(fig_fn):
    """Draw a silhouette with a thin coral rim light on its sunward (upper-left) edge."""
    return group([group([fig_fn(RIM_LOOK)], transform="translate(-2.5,-2)"), fig_fn(SIL)])


RIM_LOOK = Look(skin=RIM, top=RIM, top_shade=RIM, bottom=RIM, shoes=RIM, hair=RIM)

# drum kit (back riser)
drum = group([rect(690, SY - 50, 90, 50, fill=PLUM),
              circle(712, SY - 28, 24, fill=PLUM), circle(760, SY - 30, 20, fill=PLUM),
              ellipse(790, SY - 70, 26, 4, fill=PLUM), rect(788, SY - 70, 3, 70, fill=PLUM),
              ellipse(684, SY - 62, 22, 4, fill=PLUM), rect(683, SY - 62, 3, 62, fill=PLUM)])
body.append(drum)
body.append(rimmed(lambda lk: figure(740, SY - 30, 120, facing=-1,
                                     pose=Pose(back_arm=(60, 50), front_arm=(75, 40), back_leg=(80, -80),
                                               front_leg=(85, -85)), look=lk)))


def guitar(lk_color):
    return group([ellipse(-4, 4, 22, 16, fill=lk_color), ellipse(12, -4, 15, 11, fill=lk_color),
                  rect(18, -4, 70, 6, fill=lk_color, transform="rotate(-24)")])


# guitarist left, bassist right (generic)
for gx, face in ((450, 1), (790, -1)):
    body.append(rimmed(lambda lk, gx=gx, face=face: group([
        figure(gx, SY, 165, facing=face, pose=Pose(back_arm=(30, 60), front_arm=(20, 70), lean=4,
                                                    back_leg=(-10, 0), front_leg=(12, 0)), look=lk),
        group([guitar(lk.top)], transform=f"translate({gx + face * 4},{SY - 80}) scale({face},1)")])))

# frontman: centre, arm flung up to the crowd, other hand at the mic
FX = 600
body.append(rect(FX + 26, SY - 168, 4, 168, fill=PLUM))
body.append(rect(FX + 10, SY - 4, 28, 4, fill=PLUM))
body.append(rimmed(lambda lk: figure(FX, SY, 240, facing=1,
                                     pose=Pose(back_arm=(-140, 0), front_arm=(55, 75), lean=-3,
                                               back_leg=(-12, 0), front_leg=(10, 0), head_tilt=-12),
                                     look=lk)))
body.append(circle(FX + 28, SY - 172, 8, fill=PLUM))

# --- foreground crowd silhouettes, hands up, very large (low view from inside the crowd)
crowd = []
spots = [(-10, 1040, 520, 1, "up2"), (150, 1000, 430, 1, "up1"), (300, 1060, 470, 1, "none"),
         (430, 990, 360, 1, "up1"), (780, 990, 360, -1, "up2"), (910, 1060, 480, -1, "none"),
         (1050, 1000, 440, -1, "up1"), (1210, 1040, 520, -1, "up2"), (560, 960, 290, 1, "none"),
         (660, 965, 300, -1, "up1")]
for x, y, h, face, arms in sorted(spots, key=lambda s: s[2]):
    if arms == "up2":
        pose = Pose(back_arm=(160, -15), front_arm=(170, -10), head_tilt=-15)
    elif arms == "up1":
        pose = Pose(back_arm=(10, 10), front_arm=(165, -12), head_tilt=-15)
    else:
        pose = Pose(back_arm=(8, 10), front_arm=(-8, 10), head_tilt=-15)
    style = ["short", "long", "bun", "cap", "short"][int(R.uniform(0, 5))]
    sl = Look(skin=PLUM, top=PLUM, top_shade=PLUM, bottom=PLUM, shoes=PLUM, hair=PLUM, hair_style=style,
              build=R.uniform(0.95, 1.25))
    rl = Look(skin=RIM, top=RIM, top_shade=RIM, bottom=RIM, shoes=RIM, hair=RIM, hair_style=style,
              build=sl.build)
    crowd.append(group([figure(x, y, h, facing=face, pose=pose, look=rl)], transform="translate(-3,-3)"))
    crowd.append(figure(x, y, h, facing=face, pose=pose, look=sl))
body += crowd

body.append(rect(0, 0, 1200, 900, fill=GOLD, opacity=0.04))
body.append(grain_overlay(opacity=0.3))

title = "Last song at sundown: Mike Love, 85"
desc = ("Graphic poster tribute illustration seen from inside a silhouetted beach crowd with hands raised. A small "
        "beachfront stage stands beneath a huge setting sun striped with coral bands, over a teal sea with a column "
        "of golden glitter and curling waves; two palm silhouettes frame the scene. On stage a faceless, backlit "
        "frontman silhouette stands at a microphone in a spotlight cone, one arm raised to the crowd, with generic "
        "silhouetted guitarists and a drummer behind him. It honors Beach Boys co-founder and longtime frontman "
        "Mike Love, whose death at 85 was announced Nov. 29, 2026. No likeness is drawn.")
save(document(defs, body, title, desc), OUT)
