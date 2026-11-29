"""Daily artwork, 2026-11-28: Macy's 100th Thanksgiving Day Parade held on Saturday after first-ever postponement.

Visual idea: the storm moves out, the giants move in. A worm's-eye view from the curb up a Manhattan avenue
canyon: the last slate-grey storm bank slides out of the sky on the left while pale autumn light breaks through
on the right and rakes the warm brick facades. A huge, invented star-shaped balloon fills the gap between the
buildings, tethered by long ropes to handlers leaning back in the street; a second invented balloon floats
further up the avenue above a marching band. Spectators in the foreground frame the view behind blue barricades.

Verified (brief): a Thursday storm forced the first postponement in the parade's history; the 100th parade
stepped off Saturday, Nov. 28, 8:30 a.m., on the usual route to Herald Square, with the giant balloons, floats,
clowns and marching bands; Saturday was dry with light wind and the balloons flew without problems (CBS News, AP).
Drawn: generic prewar avenue facades; invented, uncopyrighted balloon characters; generic faceless handlers,
clowns, band members and spectators. The storm bank leaving is an illustrative cue that the storm had passed.
Not drawn: any text, logos, store signage, real characters or celebrities, crowd counts, incidents.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-11-28"
R = rng(20261128)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: storm slate, pale gold break, warm brick lit facades, indigo shade, star-yellow accent, handler red
SLATE, SLATE2, SLATE3 = "#3b4458", "#5a6479", "#8a93a6"
GOLD, GOLD2 = "#ffe6a6", "#fff6dc"
BRICK, BRICK2, BRICK3 = "#c4673f", "#a85233", "#e08a5a"
STONE, STONE2 = "#e7cfa8", "#cdb08a"
SHADE, SHADE2, SHADE3 = "#2c2d4f", "#3a3b63", "#4b4c78"
STAR, STAR2, STAR3 = "#ffc928", "#f2a516", "#fff0a8"
RED, RED2 = "#d8333a", "#a8232b"
TEAL, TEAL2 = "#2bb3a5", "#1e8077"
INK = "#14142a"
ASPHALT, ASPHALT2 = "#5b5568", "#3e3a4c"

CX, CY, F, EYE = 600, 600, 520, 1.3   # vanishing point, focal length (px), camera height (m)


def P(X, Y, Z):
    return (CX + F * X / Z, CY - F * (Y - EYE) / Z)


def quad(X0, X1, Y0, Y1, Z0, Z1, wall=True):
    """Rectangle on a wall plane (X const, varies in Z) or a front plane (Z const)."""
    if wall:
        return [P(X0, Y0, Z0), P(X0, Y0, Z1), P(X0, Y1, Z1), P(X0, Y1, Z0)]
    return [P(X0, Y0, Z0), P(X1, Y0, Z0), P(X1, Y1, Z0), P(X0, Y1, Z0)]


defs = [
    grain_filter(strength=0.5),
    linear("sky", [(0, "#7f8ea6"), (0.5, "#c9cfd6"), (1, GOLD2)], x2=1, y2=0.6),
    linear("street", [(0, ASPHALT), (1, ASPHALT2)]),
    linear("beam", [(0, GOLD2, 0.55), (1, GOLD2, 0)], x2=-0.6, y2=1),
    radial("breakglow", [(0, GOLD2, 1), (0.35, GOLD, 0.7), (1, GOLD, 0)]),
    radial("starshine", [(0, STAR3, 0.9), (1, STAR, 0)], cx=0.62, cy=0.32, r=0.6),
    radial("planet", [(0, "#7fe0d4"), (0.7, TEAL), (1, TEAL2)], cx=0.38, cy=0.35, r=0.7),
    halftone("dots", SLATE, dot=1.6, spacing=9),
    halftone("sdots", "#232444", dot=1.5, spacing=8, angle=30),
    halftone("bdots", BRICK2, dot=1.3, spacing=7, angle=15),
]

body = []

# ================= sky: storm bank leaving left, light breaking right =================
body.append(rect(0, 0, 1200, 900, fill="url(#sky)"))
body.append(ellipse(860, 120, 520, 360, fill="url(#breakglow)"))
# sun beams fanning down-left from the break
for ang, w in [(200, 30), (214, 44), (228, 26), (243, 38)]:
    a1, a2 = math.radians(ang - w / 10), math.radians(ang + w / 10)
    sx, sy = 880, 40
    body.append(poly([(sx, sy), (sx + math.cos(a1) * 1300, sy - math.sin(a1) * 1300),
                      (sx + math.cos(a2) * 1300, sy - math.sin(a2) * 1300)], fill="url(#beam)", opacity=0.55))
# storm bank (heavy, layered) exiting top-left
body += cloud_puffs(R, 330, 90, 760, 250, 80, 50, 120, fill=SLATE)
body += cloud_puffs(R, 260, 40, 620, 160, 46, 50, 110, fill="#2f3647")
body.append(rect(0, 0, 700, 170, fill="url(#dots)", opacity=0.35))
body += cloud_puffs(R, 560, 205, 300, 70, 16, 26, 52, fill=SLATE2)
body += cloud_puffs(R, 660, 245, 200, 46, 10, 18, 34, fill=SLATE3, opacity=0.9)
# rain streaks trailing from the departing bank (illustrative: the storm moving off)
for i in range(46):
    x = R.uniform(180, 640)
    y = R.uniform(120, 230)
    body.append(path(f"M{x:.0f} {y:.0f} l-18 70", stroke="#9aa5b8", stroke_width=1.4, opacity=0.45,
                     stroke_linecap="round"))
# soft pale clouds on the bright side
body += cloud_puffs(R, 1020, 260, 260, 60, 14, 22, 40, fill="#fff3d6", opacity=0.85)

# ================= second balloon, far up the avenue (invented ringed planet) =================
bx, by = P(-1.0, 26, 95)
body.append(group([
    path(f"M{bx - 3:.0f} {by + 36:.0f} L{bx - 30:.0f} {CY + 4}", stroke="#e9e3d6", stroke_width=1),
    path(f"M{bx + 3:.0f} {by + 36:.0f} L{bx + 26:.0f} {CY + 4}", stroke="#e9e3d6", stroke_width=1),
    path(f"M{bx:.0f} {by + 36:.0f} L{bx:.0f} {CY + 4}", stroke="#e9e3d6", stroke_width=1),
    circle(bx, by, 40, fill="url(#planet)"),
    ellipse(bx, by + 4, 66, 13, fill="none", stroke=STAR, stroke_width=7, transform=f"rotate(-14 {bx:.0f} {by:.0f})"),
    path(f"M{bx - 40:.0f} {by:.0f} A40 40 0 0 0 {bx + 40:.0f} {by:.0f}", fill="none", stroke=TEAL2, stroke_width=2,
         opacity=0.5),
    circle(bx - 12, by - 6, 4, fill=INK), circle(bx + 10, by - 6, 4, fill=INK),
    path(f"M{bx - 10:.0f} {by + 8:.0f} Q{bx:.0f} {by + 16:.0f} {bx + 10:.0f} {by + 8:.0f}", fill="none",
         stroke=INK, stroke_width=2.4, stroke_linecap="round"),
]))

# ================= buildings: left wall (sunlit), right wall (shade) =================
def facade(side, segs):
    X = -11.0 if side < 0 else 11.0
    lit = side < 0
    out = []
    for z0, z1, H, kind in segs:
        base = {"brick": BRICK, "stone": STONE, "dark": BRICK2}[kind] if lit else \
               {"brick": SHADE2, "stone": SHADE3, "dark": SHADE}[kind]
        win = "#5d3a3a" if lit else "#1b1b36"
        glint = GOLD if lit else "#6d6fa3"
        out.append(poly(quad(X, X, 0, H, z0, z1), fill=base))
        if lit and kind == "brick":
            out.append(poly(quad(X, X, 0, H, z0, z1), fill="url(#bdots)", opacity=0.35))
        if not lit:
            out.append(poly(quad(X, X, 0, H, z0, z1), fill="url(#sdots)", opacity=0.4))
        # floors and bays
        floor_h = 3.4
        bay = 2.6
        nz = max(1, int((z1 - z0) / bay))
        bw = (z1 - z0) / nz
        y = 4.2
        while y + 2.0 < H - 1.6:
            for k in range(nz):
                za, zb = z0 + k * bw + bw * 0.28, z0 + k * bw + bw * 0.72
                pts = quad(X, X, y, y + 2.0, za, zb)
                if abs(pts[0][0] - pts[1][0]) < 1.2:
                    continue
                out.append(poly(pts, fill=win))
                if lit and R.random() < 0.35:
                    out.append(poly(quad(X, X, y + 1.2, y + 2.0, za, zb), fill=glint, opacity=0.55))
            y += floor_h
        # storefront band and cornice
        out.append(poly(quad(X, X, 0, 3.6, z0, z1), fill=STONE2 if lit else SHADE))
        out.append(poly(quad(X, X, H - 1.4, H, z0, z1), fill=STONE if lit else SHADE3))
        out.append(poly(quad(X - 0.6 * side, X - 0.6 * side, H - 0.4, H, z0, z1), fill=STONE2 if lit else INK,
                        opacity=0.9))
        # near edge pilaster line
        a, b = P(X, 0, z0), P(X, H, z0)
        out.append(path(f"M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}", stroke=INK, stroke_width=1.5,
                        opacity=0.35))
    return out


left = [(140, 260, 34, "brick"), (95, 140, 40, "stone"), (68, 95, 30, "brick"), (46, 68, 44, "dark"),
        (30, 46, 30, "stone"), (17, 30, 22, "brick"), (6.5, 17, 40, "stone")]
right = [(150, 260, 30, "stone"), (100, 150, 42, "brick"), (72, 100, 34, "stone"), (50, 72, 40, "brick"),
         (33, 50, 26, "dark"), (20, 33, 20, "stone"), (6.5, 20, 46, "brick")]
# draw far to near so nearer buildings overlap
for seg in left:
    body += facade(-1, [seg])
for seg in right:
    body += facade(1, [seg])

# ================= the street =================
street = [P(-11, 0, 4.0), P(11, 0, 4.0), P(11, 0, 400), P(-11, 0, 400)]
body.append(poly([(-400, 900), (1600, 900), P(11, 0, 400), P(-11, 0, 400)], fill="url(#street)"))
# sidewalks
body.append(poly([P(-11, 0, 3), P(-8, 0, 3), P(-8, 0, 400), P(-11, 0, 400)], fill="#8a8094"))
body.append(poly([P(8, 0, 3), P(11, 0, 3), P(11, 0, 400), P(8, 0, 400)], fill="#4c4860"))
# lane lines
for z in range(5, 160, 6):
    a, b = P(0, 0, z), P(0, 0, z + 2.6)
    body.append(path(f"M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}", stroke="#efe6d0", stroke_width=max(1, 22 / z * 3),
                     opacity=0.7))
# long shadow of the left wall falls short; sunlit stripe across the street from a cross street gap
body.append(poly([P(-8, 0, 30), P(8, 0, 30), P(8, 0, 46), P(-8, 0, 46)], fill=GOLD, opacity=0.18))

# street lamps along curbs
for side in (-1, 1):
    for z in (12, 24, 42, 70):
        b0, t0 = P(side * 7.6, 0, z), P(side * 7.6, 7.5, z)
        arm = P(side * 6.2, 7.6, z)
        body.append(path(f"M{b0[0]:.1f} {b0[1]:.1f} L{t0[0]:.1f} {t0[1]:.1f} L{arm[0]:.1f} {arm[1]:.1f}",
                         fill="none", stroke=INK, stroke_width=max(1.2, 30 / z), stroke_linecap="round"))

# the star balloon's shadow thrown onto the sunlit left facades (light from the break at upper right)
shadow_pts = [(x * 0.78 - 140, y * 0.78 + 160) for x, y in [
    (600 + math.cos(math.radians(-90 + i * 36 + 4)) * (210 if i % 2 == 0 else 105),
     300 + math.sin(math.radians(-90 + i * 36 + 4)) * (210 if i % 2 == 0 else 105) * 0.92) for i in range(10)]]
shadow_pts = [(x, y + (x - 330) * 0.35) for x, y in shadow_pts]  # skew along the receding wall
body.append(poly(shadow_pts, fill="#3a1f2a", opacity=0.28))

# ================= marching band far up the avenue =================
band = []
for row in range(4):
    z = 52 + row * 4
    for col in range(7):
        X = -3.9 + col * 1.3
        fx, fy = P(X, 0, z)
        h = F * 1.75 / z
        look = Look(top="#f4f1ea", bottom=RED2, skin="#b88262", hair="#f4f1ea", hair_style="cap", accent=STAR)
        pose = Pose(back_arm=(20, 60), front_arm=(55, 70), back_leg=(-8 + (col % 2) * 14, 0),
                    front_leg=(8 - (col % 2) * 14, 0))
        band.append(figure(fx, fy, h, facing=-1, pose=pose, look=look))
        # tall plume
        band.append(rect(fx - h * 0.02, fy - h * 1.05, h * 0.05, h * 0.14, fill=RED))
body += band

# ================= the main balloon: an invented star character =================
SXc, SYc, SR = 600, 300, 210  # centre and outer radius on screen
star_pts = []
for i in range(10):
    a = math.radians(-90 + i * 36 + 4)
    r = SR if i % 2 == 0 else SR * 0.5
    star_pts.append((SXc + math.cos(a) * r, SYc + math.sin(a) * r * 0.92))


def rounded_star(pts, k=0.22):
    d = []
    n = len(pts)
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        a = (p1[0] + (p0[0] - p1[0]) * k, p1[1] + (p0[1] - p1[1]) * k)
        b = (p1[0] + (p2[0] - p1[0]) * k, p1[1] + (p2[1] - p1[1]) * k)
        d.append(("M" if i == 0 else "L") + f"{a[0]:.1f} {a[1]:.1f} Q{p1[0]:.1f} {p1[1]:.1f} {b[0]:.1f} {b[1]:.1f}")
    return " ".join(d) + " Z"


# handlers on the street (positions chosen first so ropes can meet their hands)
handlers = [(-5.6, 9.0, 1), (-4.0, 11.5, 1), (-2.6, 14.5, 1), (2.4, 14.0, -1), (3.9, 11.2, -1), (5.4, 8.6, -1),
            (-1.0, 18.5, 1), (1.2, 19.0, -1)]
anchors = [star_pts[i] for i in (5, 6, 7, 3, 4, 5, 6, 4)]
ropes, figs = [], []
for (X, Z, facing), (ax, ay) in zip(handlers, anchors):
    fx, fy = P(X, 0, Z)
    h = F * 1.75 / Z
    hx, hy = fx - facing * h * 0.02 + facing * h * 0.16, fy - h * 0.66
    ropes.append(path(f"M{ax:.1f} {ay:.1f} Q{(ax + hx) / 2:.1f} {(ay + hy) / 2 + 30:.1f} {hx:.1f} {hy:.1f}",
                      fill="none", stroke="#f4ead2", stroke_width=max(1.3, h / 55)))
    look = Look(top=RED, bottom=INK, skin=R.choice(["#c98e6b", "#8d5a3b", "#e3b48f", "#6b4129", "#d9a37c"]),
                hair=R.choice(["#2a1d18", "#5a3a22", "#141010"]), hair_style="cap", accent=STAR)
    pose = Pose(back_arm=(-150, -10), front_arm=(-140, -10), back_leg=(14, -10), front_leg=(-18, 0), lean=12,
                head_tilt=-18)
    # handlers face away from the balloon side and lean back, arms raised gripping the rope above them
    pose = Pose(back_arm=(150, 10), front_arm=(160, 6), back_leg=(-14, -12), front_leg=(18, 0), lean=-12,
                head_tilt=-20)
    figs.append((Z, figure(fx, fy, h, facing=-facing, pose=pose, look=look)))

# star shadow-glow, ropes behind the balloon, then the balloon
body += ropes
star_d = rounded_star(star_pts)
body.append(path(star_d, fill=STAR))
# shading: lower-left half darker (light from upper right)
body.append(path(star_d, fill=STAR2, opacity=0.55, transform=f"translate(-14 16) scale(1)",
                 clip_path="url(#starclip)"))
defs.append(el("clipPath", path(star_d), id="starclip"))
# seams from centre to each point
for i in range(0, 10, 2):
    px, py = star_pts[i]
    body.append(path(f"M{SXc:.0f} {SYc:.0f} L{px:.1f} {py:.1f}", stroke=STAR2, stroke_width=3, opacity=0.6))
# highlight on upper-right arms
body.append(path(f"M{SXc + 40} {SYc - 120} Q{SXc + 90} {SYc - 80} {SXc + 150} {SYc - 62}", fill="none",
                 stroke=STAR3, stroke_width=14, stroke_linecap="round", opacity=0.85))
body.append(path(f"M{SXc - 18} {SYc - 160} Q{SXc - 6} {SYc - 120} {SXc + 8} {SYc - 104}", fill="none",
                 stroke=STAR3, stroke_width=9, stroke_linecap="round", opacity=0.7))
# face: big friendly eyes looking down at the street, rosy cheeks, smile
for ex in (-42, 38):
    body.append(ellipse(SXc + ex, SYc - 8, 19, 25, fill="#ffffff"))
    body.append(ellipse(SXc + ex + 2, SYc + 2, 11, 14, fill=INK))
    body.append(circle(SXc + ex + 6, SYc - 4, 4, fill="#ffffff"))
body.append(ellipse(SXc - 78, SYc + 34, 18, 10, fill="#f07a5a", opacity=0.6))
body.append(ellipse(SXc + 76, SYc + 34, 18, 10, fill="#f07a5a", opacity=0.6))
body.append(path(f"M{SXc - 34} {SYc + 40} Q{SXc} {SYc + 72} {SXc + 34} {SYc + 40}", fill="none", stroke=INK,
                 stroke_width=6, stroke_linecap="round"))
# stubby balloon arms waving? (keep the star simple) - small red scarf knot at the bottom
body.append(path(rounded_star(star_pts), fill="none", stroke=STAR2, stroke_width=4, opacity=0.8))

# handlers drawn far to near
for _, f in sorted(figs, key=lambda t: -t[0]):
    body.append(f)

# clowns walking up the street ahead of the handlers (bright patterned costumes, ruffs)
for X, Z, top, bottom in [(-6.2, 24, TEAL, STAR), (5.6, 26, STAR, TEAL), (-4.5, 30, "#e86fb0", TEAL),
                          (4.2, 32, TEAL, "#e86fb0")]:
    fx, fy = P(X, 0, Z)
    h = F * 1.75 / Z
    ruff = [ellipse(1, -76, 12, 4, fill="#ffffff"), circle(9.5, -86, 2.4, fill=RED)]
    look = Look(top=top, bottom=bottom, skin="#f6e9dc", hair=RED, hair_style="bun", extra=ruff, build=1.25)
    pose = Pose(back_arm=(-60, 30), front_arm=(130, 20), back_leg=(-16, -8), front_leg=(16, 0))
    body.append(figure(fx, fy, h, facing=1 if X < 0 else -1, pose=pose, look=look))

# ================= foreground: spectators behind blue barricades =================
def barricade(x0, x1, y):
    out = [rect(x0, y, x1 - x0, 26, fill="#2f5fc4"), rect(x0, y + 9, x1 - x0, 6, fill="#e8eefb", opacity=0.9)]
    for lx in (x0 + 20, x1 - 30):
        out.append(poly([(lx, y + 26), (lx + 10, y + 26), (lx + 24, y + 110), (lx - 14, y + 110)], fill="#24489a"))
    return out


body += barricade(-10, 330, 700)
body += barricade(880, 1210, 704)

spect = []
spec_cols = ["#2b3a67", "#6b2d3c", "#355e4c", "#4a3a5e", "#7a4b2a", "#253049"]
for x, h, facing, pose_kind in [(40, 340, 1, "point"), (180, 380, 1, "child"), (300, 300, 1, "watch"),
                                (930, 330, -1, "watch"), (1080, 390, -1, "point"), (1180, 320, -1, "watch")]:
    look = Look(top=R.choice(spec_cols), bottom="#1d1d2e", hair=R.choice(["#2a1d18", "#4a2e1c", "#111"]),
                skin=R.choice(["#c98e6b", "#8d5a3b", "#e3b48f", "#6b4129"]),
                hair_style=R.choice(["short", "hood", "long", "short"]), coat=True,
                accent=R.choice([STAR, RED, TEAL]))
    if pose_kind == "point":
        pose = Pose(back_arm=(10, 10), front_arm=(150, 4), head_tilt=-24)
    else:
        pose = Pose(back_arm=(8, 12), front_arm=(14, 14), head_tilt=-22)
    adult = figure(x, 960, h, facing=facing, pose=pose, look=look)
    if pose_kind != "child":
        spect.append(adult)
    if pose_kind == "child":
        # a child on the adult's shoulders, both arms up
        cl = Look(top=STAR, bottom=TEAL2, hair="#3a2414", hair_style="hood", skin="#d9a37c")
        ch = h * 0.5
        hip_y = 960 - h * 0.93   # child sits just behind the adult's head, legs over the shoulders
        spect.append(figure(x - 2, hip_y + 0.46 * ch, ch, facing=1,
                            pose=Pose(back_arm=(155, 0), front_arm=(170, -5), back_leg=(80, -40),
                                      front_leg=(95, -50), head_tilt=-20), look=cl))
        spect.append(adult)
body += spect

# a light rim on everything: warm wash from the upper right
body.append(rect(0, 0, 1200, 900, fill=GOLD, opacity=0.06))
body.append(grain_overlay(opacity=0.32))

title = "The giants fly again: Macy's 100th parade, two days late"
desc = ("Graphic poster illustration from the curb looking up a Manhattan avenue lined with prewar facades. A grey "
        "storm cloud bank slides away at the upper left as pale light breaks through on the right. A huge invented "
        "yellow star balloon with a smiling face floats between the buildings, held by handlers in matching red "
        "outfits leaning back on long ropes. Clowns in bright costumes walk ahead, a marching band in white plumed "
        "caps follows far up the avenue under a second invented balloon, and spectators behind blue barricades "
        "watch and point, one child on an adult's shoulders. It represents the Macy's Thanksgiving Day Parade, "
        "held Saturday, Nov. 28, 2026, after a storm forced its first postponement.")
save(document(defs, body, title, desc), OUT)
