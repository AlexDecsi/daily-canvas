"""Daily artwork, 2026-12-07: NASA releases the first images from the Nancy Grace Roman Space Telescope.

Visual idea: the universe spills out of the screen. From behind the dark, rim-lit heads of a seated audience, a
towering projection screen glows with an illustrated Orion-Nebula-like cloud of gas and stars that overflows the
screen's edges into the dark hall; a tiny presenter at a lectern stands at its foot, and beside the screen the small
telescope drifts in the dark, its open end aimed at the cloud.

Verified (brief): on Dec. 7 NASA released Roman's first seven images (including the Orion Nebula and the Milky Way
core), unveiled at the American Geophysical Union annual meeting in San Francisco (NASA release, NBC News). Drawn:
a generic, unidentified presenter at a lectern; a generic audience seen from behind; an illustrative nebula
inspired by the released Orion image (not a reproduction); a generic telescope (tube, open aperture, flat panel),
since its exact appearance was not verified. Symbolic and clearly illustrative: the nebula spilling out of the
screen and the telescope floating in the hall. Not drawn: any text, logos, insignia, named people or quotes.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure  # noqa: E402

DATE = "2026-12-07"
R = rng(20261207)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: midnight indigo hall, magenta and teal nebula gas, apricot glow, starlight cream; teal is the accent
INK, NIGHT, INDIGO, VIOLET = "#07061a", "#0f0b2e", "#1e1752", "#3a2a7a"
MAG, MAG2, ROSE = "#d8357f", "#f06aa6", "#ff9cc4"
TEAL, TEAL2 = "#1fb5bd", "#7fe6e0"
APRI, APRI2 = "#ff9a62", "#ffd2a8"
STAR = "#fff6ea"

SX0, SY0, SW, SH = 250, 60, 700, 470   # projection screen
CX, CY = SX0 + SW * 0.56, SY0 + SH * 0.48   # nebula core
FLOOR = 610

defs = [
    grain_filter(strength=0.5),
    linear("hall", [(0, INK), (0.5, NIGHT), (1, INDIGO)]),
    radial("screenbg", [(0, VIOLET), (0.6, INDIGO), (1, NIGHT)]),
    radial("core", [(0, STAR, 1), (0.12, APRI2, 0.95), (0.35, APRI, 0.6), (0.7, MAG, 0.25), (1, MAG, 0)]),
    radial("gasM", [(0, MAG2, 0.85), (0.5, MAG, 0.5), (1, MAG, 0)]),
    radial("gasT", [(0, TEAL2, 0.7), (0.5, TEAL, 0.4), (1, TEAL, 0)]),
    radial("gasA", [(0, APRI2, 0.8), (0.5, APRI, 0.4), (1, APRI, 0)]),
    radial("starglow", [(0, STAR, 1), (0.3, STAR, 0.5), (1, STAR, 0)]),
    radial("halo", [(0, MAG, 0.35), (0.6, VIOLET, 0.15), (1, VIOLET, 0)]),
    linear("beam", [(0, MAG2, 0.22), (1, TEAL, 0)]),
    linear("stage", [(0, "#2a1f63"), (1, NIGHT)]),
    linear("fg", [(0, INK, 0), (1, INK, 0.85)]),
    halftone("dots", ROSE, dot=1.2, spacing=8, angle=30),
    halftone("tdots", TEAL2, dot=1.1, spacing=9, angle=60),
    blur("soft", 10),
    blur("softer", 22),
    el("clipPath", rect(SX0, SY0, SW, SH), id="screenclip"),
]
body = []

# ---------------- dark hall + the glow the screen throws around itself
body.append(rect(0, 0, 1200, 900, fill="url(#hall)"))
body.append(ellipse(CX, CY + 40, 760, 520, fill="url(#halo)"))

# ---------------- the screen
body.append(rect(SX0 - 6, SY0 - 6, SW + 12, SH + 12, fill="#000", opacity=0.6))
body.append(rect(SX0, SY0, SW, SH, fill="url(#screenbg)"))


def nebula(clip=True, scale=1.0, alpha=1.0):
    """Illustrated star-forming cloud: layered glowing gas lobes, dark dust lanes and a bright core."""
    g = []
    for (dx, dy, rx, ry, fid, op) in [
        (-180, -60, 260, 170, "gasT", 0.9), (150, 90, 280, 160, "gasT", 0.6),
        (-60, 20, 300, 210, "gasM", 1.0), (120, -80, 230, 150, "gasM", 0.85),
        (-230, 120, 200, 120, "gasM", 0.6), (40, 40, 190, 150, "gasA", 0.9),
        (230, -10, 160, 120, "gasA", 0.5),
    ]:
        g.append(ellipse(CX + dx * scale, CY + dy * scale, rx * scale, ry * scale, fill=f"url(#{fid})",
                         opacity=op * alpha))
    # billowing cloud edges (puffs) in rose and apricot
    g += cloud_puffs(R, CX - 40, CY - 10, 360 * scale, 200 * scale, 26, 20 * scale, 55 * scale, fill=ROSE,
                     opacity=0.16 * alpha, filter="url(#soft)")
    g += cloud_puffs(R, CX + 30, CY + 30, 220 * scale, 120 * scale, 16, 14 * scale, 40 * scale, fill=APRI2,
                     opacity=0.18 * alpha, filter="url(#soft)")
    # dark dust lanes cutting across the glow
    g.append(path(f"M{CX - 330},{CY + 70} C{CX - 200},{CY + 10} {CX - 120},{CY + 120} {CX - 10},{CY + 60} "
                  f"C{CX + 80},{CY + 20} {CX + 160},{CY + 130} {CX + 330},{CY + 90} L{CX + 330},{CY + 140} "
                  f"C{CX + 160},{CY + 180} {CX + 60},{CY + 90} {CX - 20},{CY + 120} C{CX - 140},{CY + 170} "
                  f"{CX - 220},{CY + 80} {CX - 330},{CY + 130} Z", fill=NIGHT, opacity=0.5 * alpha, filter="url(#soft)"))
    g.append(path(f"M{CX - 90},{CY - 200} C{CX - 40},{CY - 120} {CX - 120},{CY - 70} {CX - 60},{CY - 20} "
                  f"L{CX - 30},{CY - 30} C{CX - 80},{CY - 80} {CX + 10},{CY - 130} {CX - 50},{CY - 210} Z",
                  fill=NIGHT, opacity=0.4 * alpha, filter="url(#soft)"))
    # flat, poster-like ridges of lit gas (sharp edges, halftone texture)
    for (dy, amp, col, op) in [(-150, 40, MAG, 0.45), (-95, 30, ROSE, 0.35), (-40, 22, APRI, 0.45),
                               (10, 18, APRI2, 0.4)]:
        y0 = CY + dy
        d = (f"M{SX0},{y0 + 40} C{CX - 250},{y0 - amp} {CX - 120},{y0 + amp} {CX},{y0} "
             f"C{CX + 120},{y0 - amp} {CX + 250},{y0 + amp} {SX0 + SW},{y0 - 20} "
             f"L{SX0 + SW},{y0 + 30} C{CX + 240},{y0 + amp + 50} {CX + 100},{y0 + 30} {CX},{y0 + 55} "
             f"C{CX - 130},{y0 + 75} {CX - 260},{y0 + 20} {SX0},{y0 + 90} Z")
        g.append(path(d, fill=col, opacity=op * alpha))
        g.append(path(d, fill="url(#dots)", opacity=0.25 * alpha))
    # dark dust pillars rising from a ridge at the lower edge, lumpy and leaning, rimmed by the hot core's light
    base = SY0 + SH + 5
    ridge = [(SX0, base), (SX0, base - 60)]
    for k in range(1, 15):
        ridge.append((SX0 + k * SW / 14, base - 50 - 30 * math.sin(k * 1.3) - R.uniform(0, 25)))
    ridge += [(SX0 + SW, base - 70), (SX0 + SW, base)]
    g.append(poly(ridge, fill=NIGHT, opacity=0.9 * alpha))
    for (bx, bw, top, lean) in [(CX - 240, 120, CY + 10, 40), (CX - 120, 70, CY + 80, 18), (CX + 180, 140, CY + 30, -45),
                                (CX + 300, 80, CY + 110, -15)]:
        left, right = [], []
        n = 9
        for k in range(n + 1):
            t = k / n
            y = base - 40 - t * (base - 40 - top)
            half = bw / 2 * (1 - 0.75 * t) * (1 + 0.12 * math.sin(k * 2.1 + bx))
            cx_ = bx + lean * t * t
            left.append((cx_ - half - R.uniform(0, 6), y))
            right.append((cx_ + half + R.uniform(0, 6), y))
        tipx = bx + lean + lean * 0.15
        pts = left + [(tipx - 6, top - 14), (tipx + 4, top - 18)] + right[::-1]
        g.append(poly(pts, fill=NIGHT, opacity=0.95 * alpha))
        rim = [left[-3], left[-2], left[-1], (tipx - 6, top - 14), (tipx + 4, top - 18), right[-1]]
        side = rim if lean > 0 else [left[-1], (tipx - 6, top - 14), (tipx + 4, top - 18), right[-1], right[-2], right[-3]]
        g.append(path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in side), stroke=APRI2, stroke_width=3,
                      fill="none", stroke_linejoin="round", opacity=0.9 * alpha))
        g.append(circle(tipx, top - 16, 18, fill="url(#gasA)", opacity=0.7 * alpha))
    g.append(circle(CX, CY, 150 * scale, fill="url(#core)", opacity=alpha))
    # a tight knot of bright young stars at the heart
    for (dx, dy, r) in ((0, 0, 7), (-14, 8, 5), (12, 10, 5), (4, -12, 4.5)):
        g.append(circle(CX + dx, CY + dy, r * 4, fill="url(#starglow)", opacity=alpha))
        g.append(circle(CX + dx, CY + dy, r, fill=STAR, opacity=alpha))
    return group(g, clip_path="url(#screenclip)") if clip else group(g)


# inside the screen: the full cloud plus a dense starfield
body.append(nebula())
stars_in = []
for _ in range(260):
    x, y = SX0 + R.random() * SW, SY0 + R.random() * SH
    stars_in.append(circle(x, y, R.choice((0.7, 0.9, 1.2, 1.6)), fill=STAR, opacity=R.uniform(0.4, 1)))
body.append(group(stars_in))
for _ in range(9):  # a few brighter stars with diffraction spikes
    x, y = SX0 + 30 + R.random() * (SW - 60), SY0 + 30 + R.random() * (SH - 60)
    L = R.uniform(10, 22)
    body.append(circle(x, y, L * 0.9, fill="url(#starglow)", opacity=0.6))
    body.append(path(f"M{x - L},{y} L{x + L},{y} M{x},{y - L} L{x},{y + L}", stroke=STAR, stroke_width=1.1,
                     opacity=0.85))
body.append(rect(SX0, SY0, SW, SH, fill="url(#dots)", opacity=0.07))

# ---------------- the spill: gas and stars overflowing the screen into the hall (illustrative)
spill = []
for (x, y, rx, ry, fid, op) in [
    (SX0 + SW + 70, SY0 + 120, 230, 170, "gasM", 0.75), (SX0 + SW + 170, SY0 + 10, 190, 120, "gasT", 0.55),
    (SX0 + SW - 120, SY0 - 30, 260, 80, "gasA", 0.55), (SX0 + SW + 40, SY0 + 300, 150, 110, "gasM", 0.4),
    (SX0 - 70, SY0 + 120, 200, 160, "gasT", 0.55), (SX0 + 180, SY0 - 40, 260, 70, "gasM", 0.45),
    (SX0 - 60, SY0 + 340, 140, 100, "gasA", 0.3),
]:
    spill.append(ellipse(x, y, rx, ry, fill=f"url(#{fid})", opacity=op, filter="url(#softer)"))
# curling, tapering plumes of gas that pour over the screen frame (top-right corner, top edge and left edge)
def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def plume(segments, col, w0, op):
    pts = []
    for seg in segments:
        pts += [bez(*seg, k / 24) for k in range(24)]
    out_soft, out_core = [], []
    for i, (x, y) in enumerate(pts):
        t = i / (len(pts) - 1)
        r = w0 * (1 - 0.85 * t) * (1 + 0.15 * math.sin(i * 0.9))
        out_soft.append(circle(round(x, 1), round(y, 1), round(r * 1.9, 1), fill=col, opacity=op * 0.25))
        out_core.append(circle(round(x, 1), round(y, 1), round(r, 1), fill=col, opacity=op * 0.35))
        if i % 5 == 0:
            out_core.append(circle(round(x + R.uniform(-r, r), 1), round(y + R.uniform(-r, r), 1), 1.3, fill=STAR,
                                   opacity=0.9))
    return [group(out_soft, filter="url(#softer)"), group(out_core, filter="url(#soft)")]


E, T = SX0 + SW, SY0
spill += plume([((E - 160, T + 60), (E - 40, T - 60), (E + 120, T - 40), (E + 190, T + 70)),
                ((E + 190, T + 70), (E + 250, T + 170), (E + 170, T + 260), (E + 230, T + 360))], ROSE, 34, 1.0)
spill += plume([((E - 80, T + 140), (E + 20, T + 90), (E + 80, T + 160), (E + 60, T + 240))], APRI2, 22, 0.9)
spill += plume([((SX0 + 120, T + 120), (SX0 + 20, T + 60), (SX0 - 90, T + 90), (SX0 - 130, T + 190)),
                ((SX0 - 130, T + 190), (SX0 - 160, T + 270), (SX0 - 90, T + 330), (SX0 - 150, T + 420))], TEAL2, 30, 0.95)
spill += plume([((SX0 + 300, T + 30), (SX0 + 340, T - 40), (SX0 + 460, T - 50), (SX0 + 530, T - 10))], ROSE, 20, 0.8)
body.append(group(spill))
for _ in range(220):
    x, y = R.random() * 1200, R.random() * 560
    inside = SX0 < x < SX0 + SW and SY0 < y < SY0 + SH
    if inside:
        continue
    d = math.hypot(x - CX, y - CY)
    body.append(circle(x, y, R.choice((0.7, 1.0, 1.4)), fill=STAR, opacity=max(0.12, 1 - d / 700)))

# thin bright screen edge
body.append(rect(SX0, SY0, SW, SH, fill="none", stroke=STAR, stroke_width=1.5, opacity=0.35))

# ---------------- the telescope, small, drifting high in the hall's spilled starfield, aimed at the cloud
TX, TY = 1085, 330
ANG = math.degrees(math.atan2(CY - TY, CX - TX))


def wing(x0, y0, w, h):
    w_ = [rect(x0, y0, w, h, fill="#1a5f8f"), rect(x0, y0, w, h, fill="url(#tdots)", opacity=0.45)]
    for k in range(1, 4):
        w_.append(rect(x0 + k * w / 4 - 0.8, y0, 1.6, h, fill=TEAL2, opacity=0.6))
    w_.append(rect(x0, y0 + h / 2 - 0.8, w, 1.6, fill=TEAL2, opacity=0.6))
    w_.append(rect(x0, y0, w, h, fill="none", stroke=TEAL2, stroke_width=1.2, opacity=0.8))
    return w_


def telescope():
    """Generic space telescope: a barrel with an open aperture, a spacecraft body and two flat solar wings."""
    t = []
    t += wing(-40, -88, 46, 52) + wing(-40, 36, 46, 52)          # solar wings above and below
    t += [rect(-20, -38, 6, 76, fill="#9aa3c7"),                    # wing struts
          rect(-56, -24, 40, 48, rx=3, fill=APRI, opacity=0.95),    # gold-foil spacecraft body
          rect(-56, -24, 40, 14, rx=3, fill=APRI2, opacity=0.8),
          rect(-18, -30, 96, 60, rx=6, fill="#dfe2f2"),              # barrel
          rect(-18, -30, 96, 16, rx=6, fill=STAR, opacity=0.75),
          rect(-18, 16, 96, 14, rx=5, fill="#8f96bf"),
          poly([(78, -30), (96, -38), (96, 38), (78, 30)], fill="#c4c8e2"),
          ellipse(88, 0, 7, 32, fill=INK)]                            # open aperture facing the cloud
    return group(t, transform=f"translate({TX},{TY}) rotate({ANG + 180 if False else ANG}) scale(0.8)")


body.append(circle(TX, TY, 130, fill="url(#gasT)", opacity=0.3))
body.append(telescope())

# ---------------- stage + tiny presenter at the foot of the screen
body.append(rect(0, FLOOR, 1200, 290, fill="url(#stage)"))
body.append(rect(SX0 - 120, FLOOR - 4, SW + 240, 5, fill=ROSE, opacity=0.45))   # light catching the stage lip
# screen light spilling down onto the stage
body.append(poly([(SX0, SY0 + SH), (SX0 + SW, SY0 + SH), (SX0 + SW + 200, 900), (SX0 - 200, 900)], fill="url(#beam)"))

body.append(ellipse(CX, FLOOR + 30, 300, 26, fill="url(#gasA)", opacity=0.55))
body.append(ellipse(CX - 160, FLOOR + 24, 220, 18, fill="url(#gasM)", opacity=0.45))

PX, PY, PH = 880, FLOOR + 4, 120
lect = [poly([(PX + 18, PY - 56), (PX + 56, PY - 56), (PX + 52, PY), (PX + 22, PY)], fill="#2a1f63"),
        rect(PX + 14, PY - 60, 46, 6, fill=ROSE, opacity=0.7)]
presenter = figure(PX, PY, PH, facing=-1,
                   pose=Pose(back_arm=(-10, 15), front_arm=(135, 10), lean=-3, head_tilt=-18),
                   look=Look(skin="#a86f4c", top="#141033", bottom="#0d0a24", hair="#1a1210", hair_style="short"))
body.append(ellipse(PX - 20, PY - 60, 70, 70, fill="url(#gasM)", opacity=0.35))
body.append(presenter)
body += lect


# ---------------- audience: rows of heads from behind, rim-lit by the screen
def head(x, y, r, style, rim):
    g = [ellipse(x, y + r * 2.1, r * 2.3, r * 1.25, fill=INK),       # shoulders
         circle(x, y, r, fill=INK)]
    if style == "bun":
        g.append(circle(x + r * 0.1, y - r * 0.95, r * 0.42, fill=INK))
    elif style == "curly":
        g += [circle(x + dx * r, y + dy * r, r * 0.45, fill=INK) for dx, dy in
              ((-0.7, -0.6), (0.7, -0.6), (0, -0.95), (-0.95, 0), (0.95, 0))]
    elif style == "long":
        g.append(path(f"M{x - r},{y} Q{x - r * 1.1},{y + r * 1.6} {x - r * 0.4},{y + r * 1.8} L{x + r * 0.4},{y + r * 1.8} "
                      f"Q{x + r * 1.1},{y + r * 1.6} {x + r},{y} Z", fill=INK))
    g.append(path(f"M{x - r * 0.8},{y - r * 0.6} A{r} {r} 0 0 1 {x + r * 0.8},{y - r * 0.6}", stroke=rim,
                  stroke_width=max(1.5, r * 0.07), fill="none", opacity=0.85))
    g.append(path(f"M{x - r * 2.0},{y + r * 1.5} Q{x},{y + r * 0.75} {x + r * 2.0},{y + r * 1.5}", stroke=rim,
                  stroke_width=max(1.2, r * 0.05), fill="none", opacity=0.5))
    return group(g)


styles = ["short", "bun", "curly", "long", "short", "curly", "short", "long"]
rows = [(705, 24, 14, 0.5), (800, 52, 8, 1.0)]
for (y, r, n, op) in rows:
    xs = [i * (1200 / n) + R.uniform(-10, 10) + (1200 / n) / 2 for i in range(n)]
    for i, x in enumerate(xs):
        rim = TEAL2 if x < CX else ROSE
        body.append(group([head(x, y + R.uniform(-4, 4), r * R.uniform(0.9, 1.1), styles[(i + n) % len(styles)], rim)],
                          opacity=1))

body.append(rect(0, 780, 1200, 120, fill="url(#fg)", opacity=0.6))
body.append(grain_overlay(opacity=0.3))

title = "The universe spills out of the screen: Roman's first images"
desc = ("Graphic poster editorial illustration. Seen from behind the dark, rim-lit heads of a seated audience, a "
        "towering projection screen glows with an illustrated star-forming cloud: bands of magenta, rose and apricot "
        "gas around a bright knot of young stars, above dark, light-rimmed pillars of dust, inspired by the Orion "
        "Nebula. Plumes of teal and pink gas pour over the screen's edges into the dark hall, and to the right of the "
        "screen a small space telescope with two solar panels floats among the spilled stars, its open end aimed at "
        "the cloud. A small presenter beside a lectern gestures up at the screen. It represents NASA's release on "
        "Dec. 7, 2026, of the first images from the Nancy Grace Roman Space Telescope, unveiled at the American "
        "Geophysical Union meeting in San Francisco. The nebula is an illustration, not the actual image; the "
        "overflowing gas and the floating telescope are symbolic.")
save(document(defs, body, title, desc), OUT)
