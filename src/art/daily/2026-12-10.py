"""Daily artwork, 2026-12-10: the Knesset votes in Gadi Eisenkot as Israel's prime minister, ousting Netanyahu.

Visual idea: the light changes sides. An over-the-shoulder view from behind a seated, shadowed Netanyahu (large, cool
blue, right foreground) across the curved Knesset plenum to Eisenkot, standing in a warm shaft of light at the
government table while lawmakers around him applaud; behind them, a carved Jerusalem-stone relief wall like the
plenum's.

Verified (brief): on Dec. 10 the Knesset approved Eisenkot's government 58-50; he was sworn in and took the prime
minister's seat while supporters cheered (CBS News, ABC News); Netanyahu was in the chamber and watched Eisenkot's
remarks (PBS NewsHour, ABC News photo caption). Drawn from documented traits only: Eisenkot bald with short gray sides,
dark suit; Netanyahu with swept-back silver hair, heavy build, dark suit. Symbolic and clearly illustrative: the light
shaft. Not drawn: any text, flags, signs, vote numbers, crowds outside, Trump.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svg import *  # noqa: E402,F403
from people import Look, Pose, figure, SKIN, HAIR  # noqa: E402

DATE = "2026-12-10"
R = rng(20261210)
OUT = Path(__file__).resolve().parents[3] / "public" / "artwork" / f"{DATE}.svg"

# palette: deep cobalt shadow, Jerusalem-stone gold, warm morning-gold light; accent: a clear sunrise gold-white
NIGHT, COBALT, COBALT2, SLATE = "#0b1630", "#16295a", "#244284", "#4a6aa8"
STONE, STONE2, STONE3, STONE4 = "#f1dcae", "#dcbd85", "#b8925c", "#7d6040"
GOLD, GOLD2, WHITE = "#ffc857", "#ffe7a8", "#fff6e0"
TEAL = "#2f7f86"

defs = [
    grain_filter(strength=0.5),
    linear("wall", [(0, STONE), (1, STONE2)]),
    linear("shade", [(0, NIGHT, 0), (0.45, NIGHT, 0.1), (1, NIGHT, 0.85)], x2=1, y2=0),
    linear("shaft", [(0, WHITE, 0.75), (0.7, GOLD2, 0.35), (1, GOLD, 0)]),
    linear("desk", [(0, "#3b5c8f"), (1, "#1c3264")]),
    linear("gov", [(0, "#6a4a2c"), (1, "#3a2816")]),
    linear("floor", [(0, COBALT2), (1, NIGHT)]),
    linear("suit", [(0, "#1a2546"), (1, "#0a1024")]),
    radial("halo", [(0, WHITE, 0.9), (0.35, GOLD2, 0.45), (1, GOLD, 0)]),
    halftone("dots", STONE4, dot=1.5, spacing=9, angle=30),
    halftone("ndots", SLATE, dot=1.6, spacing=8, angle=60),
    blur("soft", 14),
    blur("softer", 30),
]
body = []

# ---------------- background: the carved stone relief wall (abstract blocks, deep reliefs)
body.append(rect(0, 0, 1200, 520, fill="url(#wall)"))
blocks = []
y = 0
while y < 520:
    h = R.choice([46, 58, 70, 84])
    x = -R.uniform(0, 60)
    while x < 1200:
        w = R.choice([60, 90, 120, 150, 190])
        tone = R.choice([STONE, STONE2, STONE2, STONE3])
        body.append(rect(x + 3, y + 3, w - 6, h - 6, fill=tone, opacity=0.55))
        body.append(rect(x + 3, y + h - 8, w - 6, 5, fill=STONE4, opacity=0.35))   # cast shadow under each block
        body.append(rect(x + 3, y + 3, 4, h - 6, fill=WHITE, opacity=0.25))       # lit left edge
        if R.random() < 0.22:   # carved recess
            body.append(rect(x + w * 0.25, y + h * 0.25, w * 0.5, h * 0.5, fill=STONE4, opacity=0.35))
            body.append(rect(x + w * 0.25, y + h * 0.25, w * 0.5, 3, fill=NIGHT, opacity=0.25))
        x += w
    y += h
body.append(rect(0, 0, 1200, 520, fill="url(#dots)", opacity=0.3))
# the right side of the hall falls into cool shadow (the split)
body.append(rect(0, 0, 1200, 900, fill="url(#shade)"))

# ---------------- the warm shaft of light onto Eisenkot
EX, EY = 455, 800          # Eisenkot's feet (hidden by the government table)
body.append(poly([(250, -10), (470, -10), (EX + 170, 700), (EX - 140, 700)], fill="url(#shaft)", filter="url(#soft)"))
body.append(ellipse(EX, 520, 210, 240, fill="url(#halo)", opacity=0.7))

# ---------------- floor of the well of the chamber
body.append(rect(0, 520, 1200, 380, fill="url(#floor)"))


def clapper(x, base, h, lit, k):
    """A lawmaker from the waist up behind a desk, applauding (hands together in front of the chest)."""
    pose = Pose(back_arm=(78, 68), front_arm=(84, 62), head_tilt=-6 + R.uniform(-4, 4))
    look = Look(skin=SKIN[k % len(SKIN)], hair=HAIR[(k * 2) % len(HAIR)],
                hair_style=["short", "bald", "long", "short", "bun", "cap" if False else "short"][k % 6],
                top=["#2b3a5c", "#3d3d46", "#5a3a4a", "#22314f", "#40525e", "#6b5a43"][k % 6],
                bottom="#1d2236", accent=None)
    f = figure(x, base, h, facing=-1 if x > EX else 1, pose=pose, look=look)
    return group([f], opacity=1 if lit else 0.85)


def seated(x, base, h, k):
    """A lawmaker seated, not applauding (on the opposition side, in shadow)."""
    look = Look(skin=SKIN[(k + 2) % len(SKIN)], hair=HAIR[(k + 1) % len(HAIR)], top="#1f2a44", bottom="#141a2c",
                hair_style=["short", "bald", "long"][k % 3])
    return figure(x, base, h, facing=-1, pose=Pose(back_arm=(35, 50), front_arm=(40, 55), head_tilt=6), look=look)


# three curved rows of desks; figures sit/stand behind each, desks cover them below the waist
rows = [(540, 70, 0.62), (600, 84, 0.78), (668, 100, 0.92)]   # (desk top y at centre, figure height factor, scale)
for r_i, (dy, fh, sc) in enumerate(rows):
    curve = 34 + r_i * 10
    xs = list(range(40 + r_i * 30, 1200, int(78 * sc)))
    people = []
    for k, x in enumerate(xs):
        t = (x - 600) / 600
        top = dy - curve * (1 - t * t)
        if abs(x - EX) < 90 and r_i == 2:
            continue   # leave room around Eisenkot
        lit = x < 760
        hh = fh * 1.6 * sc + 60
        if lit:
            people.append(clapper(x + R.uniform(-8, 8), top + hh * 0.50, hh, lit, k + r_i * 3))
        elif R.random() < 0.8:
            people.append(seated(x + R.uniform(-8, 8), top + hh * 0.50, hh * 0.92, k + r_i))
    body += people
    # the desk band (a shallow arc)
    d = f"M0,{dy - curve * 0:.0f} Q600,{dy - 2 * curve:.0f} 1200,{dy:.0f} L1200,{dy + 26 + r_i * 6} " \
        f"Q600,{dy + 26 + r_i * 6 - 2 * curve:.0f} 0,{dy + 26 + r_i * 6} Z"
    body.append(path(d, fill="url(#desk)"))
    body.append(path(f"M0,{dy} Q600,{dy - 2 * curve:.0f} 1200,{dy}", stroke=GOLD2, stroke_width=2, fill="none",
                     opacity=0.45))
    # the tier step below the desks
    body.append(path(f"M0,{dy + 26 + r_i * 6} Q600,{dy + 26 + r_i * 6 - 2 * curve:.0f} 1200,{dy + 26 + r_i * 6} "
                     f"L1200,{dy + 130} Q600,{dy + 130 - 2 * curve:.0f} 0,{dy + 130} Z",
                     fill=COBALT))

# a cool haze settles over the tiers so the standing figure carries the picture
defs.append(linear("haze", [(0, NIGHT, 0), (0.35, NIGHT, 0.3), (1, NIGHT, 0.4)]))
body.append(rect(0, 420, 1200, 320, fill="url(#haze)"))
body.append(poly([(300, 380), (560, 380), (EX + 190, 720), (EX - 170, 720)], fill=GOLD2, opacity=0.18,
                 filter="url(#soft)"))
body.append(ellipse(EX + 10, 440, 120, 120, fill="url(#halo)", opacity=0.95))
# ---------------- Eisenkot standing at the government table, in the light
eis = figure(EX, EY, 400, facing=1,
             pose=Pose(back_arm=(4, 6), front_arm=(6, 8), head_tilt=-4),
             look=Look(skin="#d6a27d", top="#1d2436", bottom="#1d2436", shoes="#0c0d12", hair="#9c9690",
                       hair_style="bald", face="smile", build=1.05, accent="#3a4f7a", long_tie=True,
                       extra=[path("M-6.5 -91 Q-8.5 -86 -6 -80 L-3 -80 Q-4.5 -86 -3 -91 Z", fill="#a8a29b")]))
body.append(eis)
# rim light on him from the shaft

body.append(ellipse(EX, 612, 95, 140, fill=GOLD2, opacity=0.12, filter="url(#soft)"))

# the government table: a long curved wooden table in front of him, crossing the frame's lower middle
GT = 700
body.append(path(f"M60,{GT + 30} Q480,{GT - 30} 860,{GT + 20} L860,{GT + 70} Q480,{GT + 20} 60,{GT + 80} Z",
                 fill="url(#gov)"))
body.append(path(f"M60,{GT + 30} Q480,{GT - 30} 860,{GT + 20}", stroke=GOLD2, stroke_width=3, fill="none",
                 opacity=0.8))
# applauding ministers seated at the table either side of him (backs of heads, cool-to-warm)
for k, (mx, my) in enumerate([(240, GT + 26), (330, GT + 12), (640, GT + 10), (740, GT + 16)]):
    body.append(clapper(mx, my + 70, 170, True, k + 7))
body.append(path(f"M60,{GT + 36} Q480,{GT - 24} 860,{GT + 26} L860,{GT + 70} Q480,{GT + 20} 60,{GT + 80} Z",
                 fill="url(#gov)"))
body.append(path(f"M60,{GT + 36} Q480,{GT - 24} 860,{GT + 26}", stroke=GOLD2, stroke_width=2.5, fill="none",
                 opacity=0.75))
body.append(path(f"M60,{GT + 80} Q480,{GT + 20} 860,{GT + 70} L860,900 L60,900 Z", fill=NIGHT))
body.append(ellipse(EX, GT + 8, 150, 16, fill=GOLD2, opacity=0.45, filter="url(#soft)"))   # light pooling on the table
body.append(poly([(EX - 120, GT + 60), (EX + 150, GT + 52), (EX + 260, 900), (EX - 260, 900)], fill=GOLD, opacity=0.07,
                 filter="url(#softer)"))

# ---------------- foreground: Netanyahu seated, seen from behind his right shoulder, in profile, watching
NX, NY = 960, 640   # centre of his head
fg = []
# chair back (dark, high)
fg.append(path(f"M{NX - 250},900 L{NX - 230},{NY + 150} Q{NX - 210},{NY + 70} {NX - 120},{NY + 70} "
               f"L{NX + 180},{NY + 70} Q{NX + 260},{NY + 80} {NX + 280},{NY + 160} L{NX + 300},900 Z",
               fill="#060c1c"))
# shoulders and suit jacket (heavy build), back three-quarter
fg.append(path(f"M{NX - 220},900 Q{NX - 230},{NY + 170} {NX - 140},{NY + 130} Q{NX - 70},{NY + 96} {NX - 40},{NY + 92} "
               f"L{NX + 70},{NY + 92} Q{NX + 130},{NY + 100} {NX + 190},{NY + 150} Q{NX + 260},{NY + 210} "
               f"{NX + 270},900 Z", fill="url(#suit)"))
fg.append(path(f"M{NX - 220},900 Q{NX - 230},{NY + 170} {NX - 140},{NY + 130} Q{NX - 70},{NY + 96} {NX - 40},{NY + 92}",
               stroke=GOLD, stroke_width=4, fill="none", opacity=0.75))   # warm rim from the far side
fg.append(path(f"M{NX - 40},{NY + 92} Q{NX - 10},{NY + 130} {NX + 30},{NY + 96}", fill="#e9edf5"))   # collar
# neck
fg.append(path(f"M{NX - 50},{NY + 96} L{NX - 46},{NY + 40} L{NX + 50},{NY + 40} L{NX + 56},{NY + 96} Z",
               fill="#9c7b6c"))
# head: back of skull, profile looking left
fg.append(path(f"M{NX + 70},{NY - 10} Q{NX + 80},{NY - 100} {NX - 5},{NY - 112} Q{NX - 80},{NY - 112} {NX - 96},{NY - 50} "
               f"L{NX - 104},{NY - 20} L{NX - 120},{NY + 2} L{NX - 102},{NY + 10} L{NX - 106},{NY + 24} "
               f"L{NX - 100},{NY + 34} L{NX - 104},{NY + 46} Q{NX - 90},{NY + 70} {NX - 50},{NY + 66} "
               f"Q{NX + 30},{NY + 80} {NX + 62},{NY + 40} Z", fill="#b08d7c"))
fg.append(path(f"M{NX - 104},{NY - 20} L{NX - 120},{NY + 2} L{NX - 102},{NY + 10}", stroke=GOLD2, stroke_width=3,
               fill="none", opacity=0.8))   # warm light catching the profile
# eye, brow (stern), mouth line
fg.append(ellipse(NX - 80, NY - 22, 4, 5, fill="#1a1414"))
fg.append(path(f"M{NX - 96},{NY - 40} L{NX - 66},{NY - 34}", stroke="#4a3f3a", stroke_width=5, stroke_linecap="round"))
fg.append(path(f"M{NX - 100},{NY + 32} L{NX - 80},{NY + 32}", stroke="#5a2e24", stroke_width=3, stroke_linecap="round"))
# ear
fg.append(ellipse(NX - 8, NY - 8, 14, 22, fill="#9c7b6c"))
fg.append(path(f"M{NX - 12},{NY - 20} Q{NX - 2},{NY - 8} {NX - 10},{NY + 6}", stroke="#8a5f48", stroke_width=3,
               fill="none"))
# swept-back silver hair: starts above a high forehead, combed straight back over the crown, short at the nape
fg.append(path(f"M{NX - 74},{NY - 92} Q{NX - 70},{NY - 132} {NX - 10},{NY - 138} Q{NX + 70},{NY - 140} {NX + 90},{NY - 70} "
               f"Q{NX + 96},{NY - 10} {NX + 66},{NY + 36} Q{NX + 54},{NY + 2} {NX + 26},{NY - 22} "
               f"Q{NX + 6},{NY - 36} {NX - 18},{NY - 38} Q{NX - 40},{NY - 70} {NX - 74},{NY - 92} Z", fill="#d3d9e2"))
for k in range(6):
    fg.append(path(f"M{NX - 66 + k * 5},{NY - 100 + k * 4} Q{NX + 10},{NY - 132 + k * 8} {NX + 82 - k * 5},{NY - 56 + k * 14}",
                   stroke="#9aa5b8", stroke_width=2.2, fill="none", opacity=0.85))
fg.append(path(f"M{NX - 74},{NY - 92} Q{NX - 70},{NY - 132} {NX - 10},{NY - 138}", stroke=GOLD2, stroke_width=3,
               fill="none", opacity=0.7))
# a little gray at the temple, in front of the ear
fg.append(path(f"M{NX - 30},{NY - 40} Q{NX - 36},{NY - 20} {NX - 26},{NY + 2} L{NX - 18},{NY - 2} Q{NX - 24},{NY - 22} {NX - 18},{NY - 38} Z",
               fill="#c3cad6"))
body.append(group(fg))

body.append(grain_overlay(opacity=0.3))

TITLE = "Eisenkot replaces Netanyahu as Israel's prime minister"
DESC = ("Editorial illustration. In the curved Knesset chamber, in front of a carved sandstone wall, Gadi Eisenkot "
        "stands in a dark suit at the government table in a shaft of warm light while lawmakers around him applaud, "
        "after the Knesset voted 58 to 50 on Dec. 10, 2026 to approve his government. In the shadowed right "
        "foreground, Benjamin Netanyahu, silver-haired and in a dark suit, sits seen from behind in profile, "
        "watching. The light shaft is symbolic.")

save(document(defs, body, TITLE, DESC), OUT)
