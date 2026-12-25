"""There Are 7x More Trees on Earth Than Stars in Our Galaxy (Sat 2 Jan 2027 19:00). Gold-standard recipe from qtonight.py.
python3 trees.py beats | sheet t1 t2 ... | render   (ONLY=a,b to re-render a range)"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import qtonight as Q
from qtonight import (cairo, Art, OLC, H_, styles, acting, P, CC, SD, act, POSE, glow, punch, karaoke, tag, outline_text, text, guy, kf, cl,
                      ease, back, win, rr, poly, mix, _mute, star_icon, np, cv2, HERO, MATE, NEIGH, MUMK)
from wardrobe import dress_as, random_casual
Q.dawn_k = lambda t: 0.0                                                      # reuse its sky/stars/town without its dawn timeline

JOB = "/home/claude/watchlumo-studio/jobs/2027-01-02-1900-trees"
WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/trees/words.json"))]
END = 63.6
GY = 1800

BEATS = [(0.0, "HILL frame 1: you on the hilltop above a forest valley, Milky Way overhead; title 7x MORE TREES THAN STARS IN OUR GALAXY"),
         (3.7, "HILL: one star ringed, then 7 trees light up gold in the valley (7x)"),
         (6.5, "crane up to the globe, green with trees"),
         (8.4, "GLOBE: people pins pop up everywhere, tree dots fly to them"),
         (10.45, "HILL close-up: you, card MY SHARE: ?"),
         (11.35, "card: MY GUESS 10, padlock snaps shut"),
         (14.5, "TOWN POV: phone lowers, city sky"),
         (17.15, "TOWN sky: stars appear one by one, counter stalls at 11"),
         (19.45, "pan out of town to the dark hill, sky fills, counter 2,500; you looking up"),
         (22.9, "GALAXY: spiral, YOU ARE HERE, counter 400,000,000,000"),
         (25.9, "GLOBE: so how do trees beat that?"),
         (27.1, "LAB: two scientists, balance scale TREES vs STARS level: TIE (before 2015)"),
         (30.6, "LAB screen: satellite photographing forest; zoom through"),
         (32.5, "FOREST floor: researcher counting trees by hand, tally"),
         (34.4, "LAB: the tree pan slams down, 3,000,000,000,000; scientists shocked"),
         (36.85, "MEADOW: 300 trees sprout around you (300+ EACH)"),
         (39.3, "close-up: you smug, your locked guess 10 gets a red X"),
         (40.95, "MEADOW row: friend waving, ex arms crossed by a dead tree, teacher by a neat tree"),
         (45.3, "you proud (OWNER: YOU card), then your forest far off in the valley with a flag"),
         (48.2, "VALLEY: a worker cuts one of your trees down"),
         (49.9, "GLOBE: trees blink out, 15,000,000,000 A YEAR"),
         (53.1, "MEADOW: two of yours fall; the year flips; two more"),
         (55.9, "pan across the valley into farmland, 12,000 YEARS timeline: ALMOST HALF"),
         (59.4, "night: stars steady, the valley trees fade"),
         (61.6, "back to frame 1 (loop)")]

# ------------------------------------------------ cast
def _base(d, **k): d = dict(d); d.update(k); return d
EX = dict(MUMK, top=_mute("#7a4a8a"), top2=H_("#e9dccb"), woutfit="jacket", pants=H_("#2e2e3a"), whair="ponytail", hair=H_("#2a1a14"), skin=H_("#e6b894"), shoe=H_("#3a2f2a"), eye=.14, hsq=1.1)
SCI = dress_as(guy(44, skin=H_("#c68863"), hair=H_("#2a2422"), hstyle="short", beard="tache", glasses=True), "doctor", "man"); SCI.update(eye=.13, hsq=1.08)
SCI2 = dress_as(_base(random_casual("mom", 45, MUMK), skin=H_("#6b4430"), whair="ponytail", glasses=False), "doctor", "mom")
RES = guy(52, moutfit="jacket", top=_mute("#4f7a4a"), top2=H_("#e9dccb"), pants=H_("#4a4436"), hair=H_("#3a2e26"), hstyle="short", beard=None, glasses=True, skin=H_("#e0ac88"), shoe=H_("#4a3a2a"), eye=.13, hsq=1.1)
WORKER = dress_as(guy(61, skin=H_("#b07a58"), hair=H_("#2a2422"), hstyle="short", glasses=False), "builder", "man"); WORKER.update(eye=.13, hsq=1.1)
for _d in (EX, SCI, SCI2, RES, WORKER): _d.update(arm_u=145, arm_f=125)
POSE["POINT_UP"] = dict(L=(20, 10, False), R=(140, 172, False))
POSE["CROSS_LOW"] = dict(L=(5, -120, True), R=(5, -120, True))
POSE["POCKET"] = dict(L=(10, -80, True), R=(10, -80, True))
POSE["POINT_DR"] = dict(L=(20, 10, False), R=(50, 52, False))
POSE["SHRUG2"] = dict(L=(28, 105, False), R=(28, 105, False))
POSE["HIP_PALM"] = dict(L=POSE["HIPS"]["L"], R=(30, 100, False))
import hands2

# ------------------------------------------------ layout
HX = 4450                                                                     # you, on the hilltop
def ground_y(x):
    if x < 2300: return GY
    if x < 4500: u = (x - 2300) / 2200; return GY - 110 * math.sin(u * math.pi / 2)          # rises to the crest
    if x < 5000: u = (x - 4500) / 500; return GY - 110 + 620 * ease(u)                         # drops into the valley
    return GY + 510
HFY = ground_y(HX)
VF = GY + 510                                                                 # valley floor
F1 = (4610, 1215, 1.55)
GLOBE = (4700, -3400); GR = 560
GAL = (4700, -14000)
STX, STY = 5050, -49                                                           # field station: the old lab, moved onto the hill (x ~2950)
_th = 8.6; YAH = (GAL[0] + (40 + 95 * _th) * math.cos(_th), GAL[1] + (40 + 95 * _th) * math.sin(_th) * .62)
LAB0, LAB1 = -3100, -1100
SCR = (-2100, 1000)                                                           # lab screen centre (screen 700x420)
RX = 6250                                                                     # researcher in the valley
WX = 7550                                                                     # your patch of forest in the valley (flag), worker
MEAD = [(3270, 1.0), (3610, 1.0), (3950, 1.0)]                                # the row of three trees (friend / ex / teacher)

CAMK = [(0, *F1), (1.6, 4700, 1265, 1.3), (3.55, 4770, 1230, 1.14),
        (3.75, 4690, 900, 1.0), (4.6, 4710, 915, 1.05), (4.95, 5250, 2000, 1.0), (6.4, 5260, 2010, 1.06),
        (7.2, 4720, -2700, .8), (7.7, *GLOBE, .9), (10.75, GLOBE[0], GLOBE[1] - 120, 1.55),
        (11.25, HX, HFY - 700, 1.68), (12.6, HX + 10, HFY - 710, 1.85), (14.45, HX - 30, HFY - 680, 1.75),
        (15.25, 1300, 1150, 1.0), (19.4, 1320, 1100, 1.06),
        (19.95, 4560, 1180, 1.0), (22.35, 4590, 1120, 1.08),
        (23.25, *GAL, .42), (24.9, GAL[0] - 120, GAL[1] + 60, .5), (25.6, YAH[0], YAH[1], 1.7),
        (26.35, HX + 60, HFY - 560, 1.4), (27.05, HX + 70, HFY - 540, 1.5),
        (27.6, -2100 + STX, 1300 + STY, .8), (30.5, -2100 + STX, 1290 + STY, .83), (31.2, SCR[0] + STX - 50, SCR[1] + STY, 4.75), (32.45, SCR[0] + STX + 110, SCR[1] + STY, 5.0),
        (32.5, RX + 140, VF - 900, .7), (33.2, RX + 130, VF - 430, 1.35), (34.35, RX + 160, VF - 430, 1.45),
        (34.95, -2100 + STX, 1300 + STY, .8), (36.8, -2100 + STX, 1290 + STY, .83),
        (37.4, 4150, 1400, .85), (38.0, 4300, 1330, 1.05), (39.25, 4320, 1320, 1.12),
        (39.6, HX, HFY - 720, 1.9), (40.9, HX, HFY - 720, 2.0),
        (41.45, 3615, 1260, .8), (45.2, 3622, 1260, .83),
        (45.75, HX - 100, HFY - 520, 1.5), (46.9, HX - 90, HFY - 520, 1.55), (47.5, 7650, 1950, .8), (48.15, 7700, 1960, .85),
        (48.55, WX - 40, VF - 460, 1.15), (49.85, WX - 20, VF - 450, 1.22),
        (50.55, *GLOBE, .85), (53.05, *GLOBE, 1.0),
        (53.7, HX - 300, HFY - 200, 1.0), (55.85, HX - 290, HFY - 210, 1.04),
        (56.45, 6800, 2120, .78), (58.95, 9700, 2250, .8),
        (59.5, HX + 20, HFY - 700, 1.8), (60.8, HX + 20, HFY - 720, 1.9), (61.1, 4880, 1720, .8), (61.6, 4900, 1730, .83), (62.45, *F1), (END, *F1)]
JUMPS = (32.5,)                                                                 # the only cut: diving through the monitor into the forest
def shake(t):
    s = 0.0
    for T, a in ((36.1, 16), (49.35, 12), (11.95, 6), (53.6, 6), (54.0, 6)):
        if 0 <= t - T < .35: s += a * (1 - (t - T) / .35)
    return s
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        k = shake(t); return CC.View(x + 2 * math.sin(t * .9) + k * math.sin(t * 61), y + 2 * math.sin(t * 1.1) + k * math.cos(t * 53), max(.3, z), 0)
CAM = Cam()
def view_box(v, pad=1.1): return v.x - 540 / v.z * pad, v.x + 540 / v.z * pad, v.y - 960 / v.z * pad, v.y + 960 / v.z * pad

# ------------------------------------------------ night sky with the Milky Way
_R = np.random.default_rng(17)
MW = np.column_stack([_R.uniform(-1, 1, 2600), _R.normal(0, 1, 2600), _R.uniform(.8, 2.6, 2600), _R.uniform(0, 6.3, 2600)])
def milky_way(c, v, t, k=1.0):
    """A diagonal band of dense faint stars + glow over the hill and valley."""
    if k <= 0: return
    ax, ay, bx, by = 3000, 1100, 7200, -500; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    for i in range(10):
        g = cairo.LinearGradient(ax, ay, bx, by); a = .045 * k
        g.add_color_stop_rgba(0, .75, .8, 1, 0); g.add_color_stop_rgba(.3, .8, .82, 1, a); g.add_color_stop_rgba(.7, .9, .85, 1, a); g.add_color_stop_rgba(1, .75, .8, 1, 0)
        c.set_source(g); c.set_line_width(80 + i * 60); c.set_line_cap(0); c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
    x0, x1, y0, y1 = view_box(v)
    for u, w, r, ph in MW:
        px = ax + dx * (u + 1) / 2 + nx * w * 230; py = ay + dy * (u + 1) / 2 + ny * w * 230
        if x0 < px < x1 and y0 < py < y1:
            c.set_source_rgba(1, 1, .97, k * (.55 + .35 * math.sin(t * 2 + ph))); c.new_path(); c.arc(px, py, r * 1.2, 0, 6.3); c.fill()
def sky(c, v, t, dark=1.0):
    x0, x1, y0, y1 = view_box(v); yb = min(y1, VF + 100)
    if yb <= y0: return
    g = cairo.LinearGradient(x0, y0, x0, yb)
    for k in range(7): yy = y0 + (yb - y0) * k / 6; g.add_color_stop_rgb(k / 6, *Q.sky_col(yy, t))
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, yb - y0); c.fill()
    lp = 1 - ease((v.x - 2000) / 1500)                                                    # orange light pollution over town
    if lp > 0:
        g = cairo.LinearGradient(x0, GY - 1700, x0, GY); g.add_color_stop_rgba(0, .55, .4, .35, .25 * lp); g.add_color_stop_rgba(1, 1, .6, .3, .75 * lp); c.set_source(g); c.rectangle(x0, max(y0, GY - 1700) - 400, x1 - x0, 2200); c.fill()
        skyline(c, t, x0, x1)

# ------------------------------------------------ the hill, the forest valley, the meadow
def pine(c, x, y, s, col, lit=0.0, sway=0.0, fall=0.0, alpha=1.0, bare=False, ws=1.0):
    """A stylised pine: trunk + three stacked tiers. fall = 0..1 rotates it over to the right."""
    if alpha <= 0: return
    c.save(); c.translate(x, y)
    if fall > 0: c.rotate(ease(fall) * 1.45)
    if ws != 1.0: c.scale(ws, 1)
    c.push_group() if alpha < 1 else None
    tc = mix(col, "#2a1e18", .55)
    c.set_source_rgb(*tc); c.rectangle(-10 * s, -60 * s, 20 * s, 64 * s); c.fill()
    if bare:                                                                              # a dead tree: bare branches
        c.set_source_rgb(*mix("#6a5a50", col, .2)); c.set_line_cap(1)
        c.set_line_width(16 * s); c.move_to(0, 0); c.line_to(sway, -300 * s); c.stroke()
        c.set_line_width(8 * s)
        for yy, d, L in ((-110, 1, 110), (-150, -1, 120), (-195, 1, 95), (-235, -1, 85), (-265, 1, 60)):
            bx, by = sway * yy / -300, yy * s; ex, ey = bx + d * L * s, (yy - 55) * s
            c.move_to(bx, by); c.line_to(ex, ey); c.stroke(); c.move_to(bx + (ex - bx) * .6, by + (ey - by) * .6); c.line_to(ex + d * 10 * s, ey - 35 * s); c.stroke()
    else:
        for i, (w, y0, y1) in enumerate(((120, -40, -170), (95, -120, -240), (65, -195, -305))):
            sw = sway * (i + 1) / 3
            cc = mix(col, "#ffd27a", lit * .55) if lit else col
            c.set_source_rgb(*cc); c.move_to(-w * s + sw * .3, y0 * s); c.line_to(w * s + sw * .3, y0 * s); c.line_to(sw, y1 * s); c.close_path(); c.fill_preserve()
            c.set_source_rgba(.1, .08, .12, .55); c.set_line_width(3 * s); c.stroke()
            c.set_source_rgba(.75, .85, 1, .18); c.move_to(sw, y1 * s); c.line_to(w * s * .9 + sw * .3, y0 * s); c.line_to(w * s * .55 + sw * .3, y0 * s); c.close_path(); c.fill()
    if alpha < 1: c.pop_group_to_source(); c.paint_with_alpha(alpha)
    c.restore()
    if lit > 0: glow(c, x, y - 170 * s, 170 * s, "#ffd27a", .45 * lit)
_T = np.random.default_rng(23)
FAR = sorted([(x, _T.uniform(1440, 1540), _T.uniform(.32, .44)) for x in np.arange(2200, 9600, 34) + _T.uniform(-12, 12, len(np.arange(2200, 9600, 34)))], key=lambda p: p[1])
MID = sorted([(x, VF - _T.uniform(160, 260), _T.uniform(.55, .75)) for x in np.arange(4720, 9400, 46) + _T.uniform(-18, 18, len(np.arange(4720, 9400, 46)))], key=lambda p: p[1])
NEAR = sorted([(x, VF + _T.uniform(-40, 90), _T.uniform(.95, 1.35)) for x in np.arange(4850, 9400, 95) + _T.uniform(-30, 30, len(np.arange(4850, 9400, 95)))], key=lambda p: p[1])
DIST = sorted([(x, _T.uniform(1820, 2040), _T.uniform(.36, .5)) for x in np.arange(4700, 9600, 40) + _T.uniform(-14, 14, len(np.arange(4700, 9600, 40)))], key=lambda p: p[1])
FG = [(x, 2480 + _T.uniform(0, 60), _T.uniform(1.5, 1.9)) for x in np.arange(3900, 5600, 170)]
SEVEN = sorted([i for i in range(len(FAR)) if 4820 < FAR[i][0] < 5260], key=lambda i: abs(FAR[i][0] - 5040))[:7]   # the 7 that light up (far band, right of you)
SEVEN = sorted(SEVEN, key=lambda i: FAR[i][0])
BURSTS = [(-1.0, 4720, 1648, .86), (0.3, 5080, 1585, .5), (0.75, 4960, 1545, .46), (1.2, 5150, 1640, .5), (1.65, 5010, 1600, .48), (2.1, 5170, 1550, .46), (2.55, 4930, 1625, .5), (3.0, 5120, 1600, .5)]
SHOWER = [(.11 * i - .3, 4350 + (i * 337) % 900, 380 + (i * 211) % 600) for i in range(36)] + [(-.12, 4560, 520), (-.2, 4890, 700), (-.05, 4760, 420), (62.9 - END, 4600, 600), (63.2 - END, 4950, 480)]
def bursts(c, t, v):
    """Frame 1: a star streaks down and lands as a burst of 7 trees (for every star, seven trees)."""
    tt = t - END if t > 61.6 else t
    if not (-1 < tt < 3.75): return
    for i0, (t0, sx0, sy0) in enumerate(SHOWER):                                             # a meteor shower behind it all
        u = (tt - t0) / .32
        if 0 <= u < 1:
            sx, sy = sx0 + 220 * u, sy0 + 520 * u; c.set_line_cap(1)
            g = cairo.LinearGradient(sx, sy, sx - 70, sy - 170); g.add_color_stop_rgba(0, 1, 1, .95, .9 * (1 - u * .5)); g.add_color_stop_rgba(1, .7, .8, 1, 0)
            c.set_source(g); c.set_line_width(6); c.move_to(sx, sy); c.line_to(sx - 90, sy - 220); c.stroke(); glow(c, sx, sy, 22, "#ffffff", .8 * (1 - u))
    for t0, bx, by, bs in BURSTS:
        u = (tt - t0) / .38
        if 0 <= u < 1:                                                                        # the falling star
            sx, sy = bx + 260 * (1 - u), by - 650 * (1 - u); L = 180
            g = cairo.LinearGradient(sx, sy, sx + 120, sy - 300); g.add_color_stop_rgba(0, 1, 1, .95, 1); g.add_color_stop_rgba(1, .7, .8, 1, 0)
            c.set_source(g); c.set_line_width(9); c.set_line_cap(1); c.move_to(sx, sy); c.line_to(sx + 72, sy - 180); c.stroke(); glow(c, sx, sy, 50, "#ffffff", .9)
        if u >= 1:
            k = (tt - t0 - .38); big = bs > .7
            tl = .9 if big else .45
            if k < tl:                                                                        # the trail it left, fading
                c.set_source_rgba(1, .95, .8, (.8 if big else .55) * (1 - k / tl)); c.set_line_width(10 if big else 7); c.set_line_cap(1); c.move_to(bx + 20, by - 160); c.line_to(bx + 280, by - 810); c.stroke()
            if big:
                ga = .85 * (1 - ease((k - .3) / 1.2))
                if ga > 0: glow(c, bx, by - 120, 360, "#ffe2a0", ga); glow(c, bx, by - 90, 150, "#fffaf0", ga)
                if k < 1.3: c.set_source_rgba(1, .97, .85, .75 * (1 - k / 1.3)); c.set_line_width(10 * (1 - k / 1.3) + 2); c.save(); c.translate(bx, by - 60); c.scale(1, .42); c.arc(0, 0, 80 + 480 * k, 0, 6.3); c.restore(); c.stroke()
            elif k < .25: glow(c, bx, by - 40, 160 * (1 - k / .25) + 40, "#ffe2a0", .8 * (1 - k / .25))
            sp = 58 if big else 62
            for j in range(7):
                g = back(cl((k - j * .035) / .22))
                if g <= 0: continue
                ax = bx + (j - 3) * sp; ay = by + abs(j - 3) * 12
                if big: pine(c, ax, ay, bs * g * (1.2 - abs(j - 3) * .07), H_("#c9a243"), lit=max(.35, 1 - k / 2.2), ws=.5)
                else: pine(c, ax, ay, bs * g * (1.15 - abs(j - 3) * .06), H_("#2f5a42"), lit=max(0, 1 - k / .5) * .8)
def tree_alive(i, x, t, layer):
    """Trees fade at 'the trees are' (60.9-61.6) and come back for the loop (61.6-62.4); farm side is thinner."""
    a = 1.0
    if 60.9 < t < 62.6:
        dl = max(0, (x - 4500) / 3200) * .45 + (i % 5) * .04
        a = 1 - ease((t - 60.95 - dl) / .16) + ease((t - 61.75 - dl) / .3)
    if x > 9000: a *= max(0, 1 - (x - 9000) / 1600)
    return max(0, min(1, a))
def fg_pines(c, t):
    for i, (x, y, s) in enumerate(FG): pine(c, x, y, s, H_("#1a2622"), sway=5 * math.sin(t * 1.0 + i), alpha=tree_alive(i, x, t, 2))
def stump(c, x, y, s, a=1.0):
    c.set_source_rgba(*H_("#4a3528"), a); c.rectangle(x - 11 * s, y - 26 * s, 22 * s, 26 * s); c.fill()
    c.set_source_rgba(*H_("#c8a070"), a); c.save(); c.translate(x, y - 26 * s); c.scale(1, .35); c.arc(0, 0, 11 * s, 0, 6.3); c.restore(); c.fill()
STAR1 = (4900, 640)
SEVENROW = [(4930 + i * 105, 2330 + (i % 2) * 25) for i in range(7)]
def seven_row(c, t):
    if not 4.9 < t < 6.7: return
    for i, (x, y) in enumerate(SEVENROW):
        g = back(cl((t - 5.05 - i * .065) / .2))
        if g <= 0: continue
        pine(c, x, y, 1.0 * g, H_("#2f5a42"), lit=.8 * (1 - ease((t - 6.2) / .4)), ws=.62)
        c.save(); c.translate(x, y - 340); c.scale(g, g); text(c, str(i + 1), 0, 0, 44, (1, .9, .55)); c.restore()
def ring_star(c, t, v):
    x, y = STAR1 if t < 4.95 else (5300, 1200); k = back(cl((t - 3.85) / .2)) if t < 4.95 else 1.0
    glow(c, x, y, 60, "#ffffff", .8); c.set_source_rgba(1, 1, 1, 1); c.arc(x, y, 7, 0, 6.3); c.fill()
    c.set_source_rgba(1, .82, .35, .95); c.set_line_width(5 / v.z); c.arc(x, y, (46 + 6 * math.sin(t * 6)) * k, 0, 6.3); c.stroke()
    if t < 4.95 and k > 0: c.save(); c.translate(x, y - 115); c.scale(k / v.z, k / v.z); tag(c, 0, 0, "1 STAR", 1.0, 60, "#ffffff"); c.restore()
SKY = [(-200, 380, 820), (200, 300, 1020), (520, 260, 700), (800, 340, 1180), (1160, 300, 880), (1480, 360, 1260), (1860, 280, 940), (2160, 320, 1080), (2500, 260, 760)]
def skyline(c, t, x0, x1):
    for bx, w, h in SKY:
        if bx + w < x0 - 50 or bx > x1 + 50: continue
        top = GY - h; c.set_source_rgb(.2, .19, .26); c.rectangle(bx, top, w, h); c.fill()
        for r in range(int(h / 70)):
            for k in range(int(w / 60)):
                if (r * 7 + k * 3 + bx) % 5 < 2: c.set_source_rgba(1, .82, .5, .75); c.rectangle(bx + 16 + k * 60, top + 30 + r * 70, 24, 32); c.fill()
        if h > 1000: c.set_source_rgb(1, .3, .25); c.arc(bx + w / 2, top - 30, 9, 0, 6.3); c.fill(); c.set_source_rgb(.2, .19, .26); c.rectangle(bx + w / 2 - 4, top - 30, 8, 30); c.fill()
def far_forest(c, t, x0, x1):
    col = H_("#1b2a2e")
    c.set_source_rgb(*mix("#1a2433", "#1b2a2e", .5)); c.move_to(x0, 1560); c.line_to(x1, 1560); c.line_to(x1, 1800); c.line_to(x0, 1800); c.close_path(); c.fill()
    for i, (x, y, s) in enumerate(FAR):
        if not (x0 - 80 < x < x1 + 80): continue
        pine(c, x, y + 60, s, col, alpha=tree_alive(i, x, t, 0))
def hill(c, t, x0, x1):
    far_forest(c, t, x0, x1)
    near = mix("#22302c", "#2a3a34", .3)
    c.set_source_rgb(*near); c.move_to(2200, GY + 30)
    for xx in range(2200, 5101, 50): c.line_to(xx, ground_y(xx))
    c.line_to(5100, 4800); c.line_to(2200, 4800); c.close_path(); c.fill()
    c.set_source_rgba(.5, .6, .5, .22); c.set_line_width(3)
    for i in range(90):
        gx = 2350 + i * 30 + (i * 29) % 23; gy = ground_y(gx) + 40 + (i * 53) % 220
        for d in (-8, 0, 9): c.move_to(gx, gy); c.line_to(gx + d + 3 * math.sin(t * 1.3 + i), gy - 24); c.stroke()
    rock_x = HX - 60; poly(c, [(rock_x - 150, HFY + 10), (rock_x - 110, HFY - 40), (rock_x + 120, HFY - 50), (rock_x + 170, HFY + 10)], "#3c4148", 5)
def valley(c, t, x0, x1):
    col_mid, col_near = H_("#203430"), H_("#264038")
    c.set_source_rgb(*mix("#1a2433", "#1b2a2e", .6)); c.rectangle(max(x0, 4700), 1760, x1 - max(x0, 4700) + 200, VF - 1700); c.fill()   # distant forest floor fills the gap
    for i, (x, y, s_) in enumerate(DIST):
        if x0 - 60 < x < x1 + 60: pine(c, x, y, s_, H_("#1d2d2f"), alpha=tree_alive(i, x, t, 0))
    for i, (x, y, s) in enumerate(MID):
        if not (x0 - 120 < x < x1 + 120): continue
        al = tree_alive(i, x, t, 1); pine(c, x, y, s, col_mid, sway=4 * math.sin(t * 1.2 + i), alpha=al)
        if 60.9 < t < 62.6 and al < .7 and x < 9000: stump(c, x, y, s * 1.8, 1 - al)
    c.set_source_rgb(*H_("#1c2a26")); c.rectangle(max(x0, 4700), VF + 20, x1 - max(x0, 4700) + 200, 2600); c.fill()
    for i, (x, y, s) in enumerate(NEAR):
        if not (x0 - 200 < x < x1 + 200): continue
        if 32.4 < t < 34.9 and RX - 250 < x < RX + 520: continue
        lit = 0.0
        fall = 0.0
        if not (WX - 320 < x < WX + 330 and 47.4 < t < 50.0):
            al = tree_alive(i, x, t, 2); pine(c, x, y, s, col_near, lit=lit, sway=6 * math.sin(t * 1.1 + i * .7), fall=fall, alpha=al)
            if 60.9 < t < 62.6 and al < .7 and x < 9000: stump(c, x, y, s * 1.8, 1 - al)
    if 46.9 < t < 48.2:                                                                    # the flag on your patch
        fx, fy = WX + 260, VF - 20; c.set_source_rgb(.85, .82, .75); c.rectangle(fx - 6, fy - 420, 12, 420); c.fill()
        wv = 14 * math.sin(t * 6); poly(c, [(fx + 6, fy - 420), (fx + 230, fy - 390 + wv), (fx + 6, fy - 320)], "#e8473a", 5); text(c, "YOURS", fx + 92, fy - 360 + wv * .5, 42, (1, 1, 1))
        if t < 48.3: c.set_source_rgba(1, .82, .35, .9); c.set_line_width(6); c.set_dash([18, 12]); c.save(); c.translate(WX, VF - 150); c.scale(1, .55); c.arc(0, 0, 520, 0, 6.3); c.restore(); c.stroke(); c.set_dash([])
_SR = np.random.default_rng(9)
STUMPS = sorted([(x, y) for x, y in zip(_SR.uniform(8560, 9150, 22), VF + _SR.uniform(30, 560, 22))], key=lambda p: p[1])
def farmland(c, t, x0, x1):
    """Farmland where forest used to be: fields in perspective with furrows, a fence, a barn and a silo."""
    if x1 < 8700: return
    VPx, VPy, YB = 10600, VF - 900, VF + 1250
    cols = ("#7a7a40", "#5f7038", "#8a7444", "#56683a", "#94844c")
    ys = [VF - 70 + (YB - VF + 70) * (k / 6) ** 1.5 for k in range(7)]
    def xat(xb, y): return VPx + (xb - VPx) * (y - VPy) / (YB - VPy)
    c.save(); c.move_to(9250, VF - 120); c.line_to(13200, VF - 120); c.line_to(13200, VF + 1400); c.line_to(8650, VF + 1400); c.close_path(); c.clip()
    for k in range(6):
        ya, yb = ys[k], ys[k + 1]
        for i in range(16):
            xa0, xa1 = 6400 + i * 560, 6400 + (i + 1) * 560
            col = mix(cols[(i * 3 + k) % 5], "#1c2a26", .32 - k * .045)
            c.set_source_rgb(*col); c.move_to(xat(xa0, ya), ya); c.line_to(xat(xa1, ya), ya); c.line_to(xat(xa1, yb), yb); c.line_to(xat(xa0, yb), yb); c.close_path(); c.fill()
            c.set_source_rgba(.12, .1, .08, .28); c.set_line_width(1.5 + k * .7)
            for j in range(1, 6):                                                              # furrows run toward the horizon
                xb = xa0 + (xa1 - xa0) * j / 6; c.move_to(xat(xb, ya), ya); c.line_to(xat(xb, yb), yb); c.stroke()
        c.set_source_rgba(.9, .85, .65, .25); c.set_line_width(2 + k); c.move_to(8000, yb); c.line_to(13000, yb); c.stroke()
    c.restore()
    for k, (sx_, sy_) in enumerate(STUMPS):                                                 # stumps where the forest was
        w_ = 30 + (k % 3) * 6
        c.set_source_rgb(*H_("#5a4030")); c.rectangle(sx_ - w_ / 2, sy_ - 40, w_, 40); c.fill(); c.set_source_rgb(*H_("#c8a070")); c.save(); c.translate(sx_, sy_ - 40); c.scale(1, .35); c.arc(0, 0, w_ / 2, 0, 6.3); c.restore(); c.fill()
    bx_ = 10650; by_ = VF - 60                                                                # barn + silo on the far edge
    poly(c, [(bx_ + 230, by_), (bx_ + 300, by_), (bx_ + 300, by_ - 230), (bx_ + 230, by_ - 230)], "#b8b0a0", 4); c.set_source_rgb(.55, .5, .45); c.save(); c.translate(bx_ + 265, by_ - 230); c.scale(1, .45); c.arc(0, 0, 35, math.pi, 2 * math.pi); c.restore(); c.fill()
    poly(c, [(bx_ - 110, by_), (bx_ + 200, by_), (bx_ + 200, by_ - 140), (bx_ - 110, by_ - 140)], "#a8442e", 4)
    poly(c, [(bx_ - 130, by_ - 140), (bx_ + 45, by_ - 250), (bx_ + 220, by_ - 140)], "#5a2e22", 4)
    poly(c, [(bx_ + 10, by_), (bx_ + 80, by_), (bx_ + 80, by_ - 90), (bx_ + 10, by_ - 90)], "#e9e2d0", 3)
    fy_ = VF + 820; c.set_source_rgb(*H_("#8a6a4a")); c.set_line_width(7)                    # fence along the front
    c.move_to(9100, fy_ - 60); c.line_to(12600, fy_ - 60); c.move_to(9100, fy_ - 25); c.line_to(12600, fy_ - 25); c.stroke()
    for k in range(30): poly(c, [(9120 + k * 120, fy_ - 90), (9136 + k * 120, fy_ - 90), (9136 + k * 120, fy_), (9120 + k * 120, fy_)], "#7a5a3a", 3)

# ------------------------------------------------ meadow: your 300 trees, the row of three
_M = np.random.default_rng(41)
SPROUTS = sorted([(x, ground_y(x) + _M.uniform(20, 300), _M.uniform(.22, .42)) for x in _M.uniform(3420, 4720, 300)], key=lambda p: p[1])
def clearing(c, t):
    if not 36.9 < t < 56.0: return
    c.save(); c.translate(HX, HFY + 14); c.scale(1, .2); c.arc(0, 0, 330, 0, 6.3); c.restore(); c.set_source_rgb(*H_("#3a5440")); c.fill()
    c.set_source_rgba(.6, .75, .55, .5); c.set_line_width(3)
    for i in range(26):
        gx = HX - 300 + i * 24; gy = HFY + 14 + 40 * math.sin(i * 2.1) * .5
        for d in (-6, 0, 7): c.move_to(gx, gy); c.line_to(gx + d, gy - 20); c.stroke()
def sprouts(c, t, front=None):
    if not 36.9 < t < 56.0: return
    for i, (x, y, s) in enumerate(SPROUTS):
        if ((x - HX) / 360) ** 2 + ((y - HFY - 14) / 80) ** 2 < 1: continue
        if front is not None and (y > HFY + 40) != front: continue
        g = back(cl((t - 37.0 - (abs(x - HX) / 1900) * 1.2) / .3))
        if g <= 0: continue
        pine(c, x, y, s * g, H_("#2c4a3a"))
YOURS4 = [(HX - 210, 53.75), (HX - 390, 53.95), (HX - 570, 54.95), (HX - 740, 55.15)]
def yours_falling(c, t):
    if not 52.9 < t < 56.0: return
    for x, tf in YOURS4:
        f = cl((t - tf) / .4); gy = ground_y(x) + 30
        if t > tf: c.set_source_rgb(*H_("#5a4030")); c.rectangle(x - 9, gy - 26, 18, 26); c.fill(); c.set_source_rgb(*H_("#c8a070")); c.save(); c.translate(x, gy - 26); c.scale(1, .35); c.arc(0, 0, 9, 0, 6.3); c.restore(); c.fill()
        pine(c, x, gy - (26 if t > tf else 0), 1.05, H_("#3a6a4a"), fall=f, alpha=1 - ease((t - tf - .9) / .35), lit=.8)
        if tf + .35 < t < tf + .9:                                                              # needles and dust where it lands
            u = (t - tf - .35) / .55
            for j in range(10): c.set_source_rgba(.75, .85, .55, 1 - u); c.arc(x + 60 + j * 26, gy - 20 - 60 * u * (1 + (j % 3)) + 40 * u * u, 6, 0, 6.3); c.fill()
def meadow_row(c, t):
    """Your trees: one for a friend, one for an ex (dead), one for a teacher (apple). Trees stand behind each person."""
    if not 40.8 < t < 45.8: return
    (x1, s1), (x2, s2), (x3, s3) = MEAD
    lk = [max(0, min(1, (t - ta) / .25)) * (1 - ease((t - ta - 1.0) / .4)) for ta in (42.05, 43.05, 44.0)]
    pine(c, x1 + 175, ground_y(x1 + 175) + 30, 2.9, H_("#2f5a40"), sway=8 * math.sin(t * 1.3), ws=.42, lit=.8 * lk[0])
    if lk[1] > 0: glow(c, x2 + 175, ground_y(x2 + 175) - 450, 300, "#ffd27a", .35 * lk[1])
    dx_, dg = x2 + 175, ground_y(x2 + 175) + 30; c.set_line_cap(1)                           # the ex's tree: dead, branches only up high
    c.set_source_rgb(*H_("#5a4c44")); c.set_line_width(30); c.move_to(dx_, dg); c.line_to(dx_ + 10, dg - 1150); c.stroke(); c.set_line_width(14)
    for hh, d, L in ((790, 1, 120), (880, -1, 105), (975, 1, 95), (1060, -1, 80)):
        c.move_to(dx_ + 7 * hh / 1150 * 1.4, dg - hh); c.line_to(dx_ + d * L, dg - hh - 90); c.stroke()
    pine(c, x3 + 175, ground_y(x3 + 175) + 30, 2.9, H_("#2f5a40"), sway=8 * math.sin(t * 1.3 + 1), ws=.42, lit=.8 * lk[2])
    acting.LIGHT = dict(x=3700, shade=.28, rim=(.62, .76, 1), rim_a=.45, rim_w=4)
    act(c, "man", MATE, x1, ground_y(x1) + 40, .95, t, "happy", POSE["WAVE_L"] if t < 42.7 else POSE["POCKET"], 2, look_at=(x1, 900))
    act(c, "mom", EX, x2, ground_y(x2) + 40, .95, t, "unsure", POSE["CROSS_LOW"] if t < 43.0 else POSE["HIPS"], 7)
    act(c, "man", NEIGH, x3, ground_y(x3) + 40, .95, t, "smug" if t > 43.9 else "idle", POSE["POINT_UP"] if t > 43.9 else POSE["POCKET"], 40)
    acting.LIGHT = None
    for (x, s), lab, ta in zip(MEAD, ("FRIEND", "EX", "TEACHER"), (42.05, 43.05, 44.0)):
        k = back(cl((t - ta) / .22)) * (1 - ease((t - 45.15) / .15))
        if k > 0: c.save(); c.translate(x, ground_y(x) - 1000); c.scale(k, k); tag(c, 0, 0, lab, 1.0, 60, "#ffffff"); c.restore()

def hero_light(t): return dict(x=HX + 600, shade=.3, rim=(.62, .76, 1), rim_a=.5, rim_w=5)
def hero(c, t):
    acting.LIGHT = hero_light(t)
    if 62.3 < t < 63.05: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", dict(L=(20, 10, False), R=(134, 137, False)), 1, look_at=(5000, 1000))   # loop: watching the star come in
    elif t < 3.75 or t > 61.6:
        tt = 0 if t > 63.05 else t
        act(c, "man", HERO, HX, HFY, 1.0, tt, "shocked", POSE["POINT_DR"] if tt < 1.55 else POSE["CHEEKS"], 1, look_at=(4760, 1560) if tt < 1.55 else (5080, 1560))
    elif t < 4.95: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", dict(L=(20, 10, False), R=(134, 137, False)), 1, look_at=(4900, 640))
    elif t < 6.6: pass
    elif 10.4 < t < 14.5:
        ex = "unsure" if t < 11.3 else ("idle" if t < 12.7 else "unsure")
        po = POSE["SHRUG2"] if t < 11.3 else (POSE["FIST_PUMP"] if t < 12.7 else POSE["NERVOUS"])
        act(c, "man", HERO, HX, HFY, 1.0, t, ex, po, 1)
    elif 19.4 < t < 22.9: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", POSE["CHEEKS"] if t > 20.6 else POSE["HANDS_UP"], 1, look_at=(4800, 500))
    elif 36.8 < t < 39.3: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked" if t < 37.6 else "happy", POSE["HANDS_UP"] if t > 37.6 else POSE["CHEEKS"], 1, look_at=(3700, 1500))
    elif 25.95 < t < 27.6: act(c, "man", HERO, HX, HFY, 1.0, t, "unsure", POSE["HIP_PALM"], 1, look_at=(5200, 1900))
    elif 39.25 < t < 40.95: act(c, "man", HERO, HX, HFY, 1.0, t, "smug" if t < 40.05 else "shocked", POSE["SHRUG"] if t < 40.05 else POSE["CHEEKS"], 1)
    elif 45.25 < t < 48.2:
        if t < 46.95: act(c, "man", HERO, HX, HFY, 1.0, t, "happy", POSE["FIST_PUMP_L"], 1, look_at=(HX, HFY - 1000))
        else: act(c, "man", HERO, HX, HFY, 1.0, t, "unsure", POSE["POINT_R"], 1, face="right")
    elif 53.05 < t < 55.9: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked" if t < 54.4 else "unsure", POSE["CHEEKS"] if t < 54.4 else POSE["NERVOUS"], 1, look_at=(3600, 1800))
    elif 59.3 < t < 61.65: act(c, "man", HERO, HX, HFY, 1.0, t, "unsure" if t < 60.87 else "sad", POSE["IDLE"] if t < 60.87 else POSE["CHEEKS"], 1, look_at=(4700, 300) if t < 60.87 else (5100, 2100))
    else: act(c, "man", HERO, HX, HFY, 1.0, t, "idle", POSE["POCKET"], 1, look_at=(4900, 700))
    acting.LIGHT = None
def guess_card(c, t):
    """Above your head: MY SHARE: ? -> MY GUESS: 10 -> padlock -> (39.3) red X."""
    show = (11.2 < t < 14.5) or (39.5 < t < 40.95)
    if not show: return
    x, y = HX + 10, HFY - 990
    k = back(cl((t - (11.2 if t < 20 else 39.5)) / .25))
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, .3); rr(c, -150, -66, 166, 82, 22); c.fill()
    rr(c, -160, -78, 156, 70, 22); c.set_source_rgb(.97, .95, .9); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
    c.move_to(-18, 70); c.line_to(0, 104); c.line_to(20, 70); c.close_path(); c.set_source_rgb(.97, .95, .9); c.fill()
    if t < 11.35: text(c, "MY SHARE:", 0, -20, 36, (.25, .2, .25)); text(c, "?", 0, 50, 64, (.85, .2, .18))
    else:
        if t > 40.3:
            text(c, "REAL ANSWER:", 0, -20, 32, (.25, .2, .25)); kk = back(cl((t - 40.3) / .2)); c.save(); c.translate(0, 50); c.scale(kk, kk); text(c, "300+", 0, 0, 64, (.15, .55, .3)); c.restore(); c.restore(); return
        text(c, "MY GUESS:", 0, -20, 36, (.25, .2, .25)); text(c, "10", 0, 50, 64, (.15, .35, .6))
        lk = back(cl((t - 11.9) / .2)) if t < 20 else 1.0
        if lk > 0:                                                                           # padlock
            c.save(); c.translate(150, -70); c.scale(lk, lk); c.set_source_rgb(.95, .75, .25); rr(c, -34, -10, 34, 44, 8); c.fill()
            c.set_source_rgba(.4, .28, .08, 1); c.set_line_width(9); c.new_path(); c.arc(0, -10, 22, math.pi, 2 * math.pi); c.stroke(); c.arc(0, 16, 7, 0, 6.3); c.fill(); c.restore()
        if t > 39.9:
            xk = ease((t - 39.9) / .15); c.set_source_rgba(.9, .15, .12, xk); c.set_line_width(11); c.set_line_cap(1)
            c.move_to(-58, 4); c.line_to(58, 70); c.move_to(58, 4); c.line_to(-58, 70); c.stroke()
    c.restore()
def owner_card(c, t):
    if not 45.7 < t < 47.0: return
    x, y = HX - 10, HFY - 1020; k = back(cl((t - 45.75) / .25))
    c.save(); c.translate(x, y); c.scale(k, k)
    rr(c, -175, -80, 175, 78, 22); c.set_source_rgb(.97, .95, .9); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
    text(c, "1 FOREST", 0, -18, 44, (.2, .4, .25)); text(c, "OWNER: YOU", 0, 44, 34, (.25, .2, .25)); c.restore()

# ------------------------------------------------ globe, galaxy
_G = np.random.default_rng(5)
GDOTS = []
for (lx, ly, rx, ry) in ((-230, -200, 200, 150), (150, -260, 170, 110), (190, 90, 150, 220), (-250, 170, 130, 170), (20, -40, 90, 70)):
    for _ in range(170):
        a = _G.uniform(0, 6.3); r = math.sqrt(_G.uniform(0, 1))
        GDOTS.append((lx + rx * r * math.cos(a), ly + ry * r * math.sin(a), _G.uniform(0, 1)))
GDOTS = np.array(GDOTS)
PINS = [(_G.uniform(-380, 380), _G.uniform(-380, 380), _G.uniform(0, 1)) for _ in range(60)]
PINS = [(px, py, k) for px, py, k in PINS if px * px + py * py < 430 ** 2]
def globe(c, t):
    x, y = GLOBE; R = GR
    glow(c, x, y, R * 1.4, "#6fa8ff", .35)
    g = cairo.RadialGradient(x - 170, y - 170, 40, x, y, R); g.add_color_stop_rgb(0, .3, .52, .82); g.add_color_stop_rgb(1, .08, .22, .5); c.set_source(g); c.arc(x, y, R, 0, 6.3); c.fill()
    c.save(); c.arc(x, y, R, 0, 6.3); c.clip()
    for (lx, ly, rx, ry), sd in zip(((-230, -200, 230, 170), (150, -260, 190, 120), (190, 90, 170, 240), (-250, 170, 150, 190), (20, -40, 110, 85)), range(5)):
        rg = np.random.default_rng(sd + 3)
        pts = [(x + lx + rx * math.cos(a_) * (1 + .22 * rg.uniform(-1, 1)), y + ly + ry * math.sin(a_) * (1 + .22 * rg.uniform(-1, 1))) for a_ in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        A = Art(c, 3, OLC); A.poly(pts, H_("#8a8250"), smooth=True)
    farm = ease((t - 56.5) / 2.5) if 55.9 < t < 59.4 else 0.0
    gone = 0.0
    if 49.9 < t < 53.1: gone = ease((t - 50.4) / 2.4) * .25
    for gx, gy, r in GDOTS:
        if r < gone: continue
        c.set_source_rgba(.12, .38, .2, .95); c.new_path(); c.arc(x + gx, y + gy, 9, 0, 6.3); c.fill()
        if 49.9 < t < 53.1 and gone - .02 < r < gone + .01: glow(c, x + gx, y + gy, 26, "#ff8a50", .7)
    c.restore()
    c.set_source_rgba(.6, .8, 1, .55); c.set_line_width(10); c.arc(x, y, R + 6, 0, 6.3); c.stroke()
    if 8.35 < t < 10.5:                                                                      # everyone alive: people pins pop up, tree dots fly to them
        for i, (px, py, k) in enumerate(PINS):
            pk = back(cl((t - 8.4 - k * .6) / .2))
            if pk <= 0: continue
            c.save(); c.translate(x + px, y + py - 26 * pk); c.scale(pk, pk)
            c.set_source_rgb(.98, .9, .75); c.arc(0, -16, 10, 0, 6.3); c.fill(); c.move_to(-14, 10); c.curve_to(-14, -6, 14, -6, 14, 10); c.close_path(); c.fill(); c.restore()
            if t > 9.3:
                u = ((t - 9.3) * 1.6 + k) % 1; sx, sy = x + GDOTS[i * 7 % len(GDOTS)][0], y + GDOTS[i * 7 % len(GDOTS)][1]
                c.set_source_rgba(.4, .9, .5, .9 * (1 - u)); c.arc(sx + (px - (sx - x)) * u, sy + (py - 30 - (sy - y)) * u, 6, 0, 6.3); c.fill()
_S = np.random.default_rng(77)
GSTARS = []
for arm in range(2):
    for _ in range(1500):
        th = _S.uniform(0, 4.2 * math.pi); r = 40 + 95 * th
        a = th + arm * math.pi + _S.normal(0, .25); rr_ = r + _S.normal(0, 30 + r * .08)
        GSTARS.append((rr_ * math.cos(a), rr_ * math.sin(a) * .62, _S.uniform(1.2, 3.5), _S.uniform(0, 1)))
for _ in range(900):
    rr_ = abs(_S.normal(0, 160)); a = _S.uniform(0, 6.3); GSTARS.append((rr_ * math.cos(a), rr_ * math.sin(a) * .62, _S.uniform(1.5, 4), _S.uniform(0, 1)))
GSTARS = np.array(GSTARS)
_C = np.random.default_rng(31)
CLOUDS = [(x, y, w) for x, y, w in zip(_C.uniform(3400, 8800, 26), _C.uniform(-2500, -900, 26), _C.uniform(260, 620, 26))]
def clouds(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    if y0 > -700: return
    for x, y, w in CLOUDS:
        if x + w < x0 or x - w > x1 or y + w < y0 or y - w > y1: continue
        c.set_source_rgba(.55, .6, .78, .28)
        for k, (dx, dy, r) in enumerate(((-.45, .05, .42), (0, -.12, .55), (.42, .04, .45), (.15, .12, .4), (-.2, .14, .38))):
            c.save(); c.translate(x + dx * w, y + dy * w); c.scale(1, .55); c.arc(0, 0, r * w, 0, 6.3); c.restore(); c.fill()
def galaxy(c, t, v):
    x0, x1, y0, y1 = view_box(v)
    c.set_source_rgb(.01, .012, .03); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    for i in range(160): sx = GAL[0] - 2400 + (i * 397) % 4800; sy = GAL[1] - 3000 + (i * 733) % 6000; c.set_source_rgba(1, 1, 1, .5); c.arc(sx, sy, 2, 0, 6.3); c.fill()
    x, y = GAL; c.save(); c.translate(x, y)
    glow(c, 0, 0, 1100, "#7a88ff", .18)
    c.set_line_cap(1)
    for arm in range(2):                                                                     # arm glow along the spiral
        for w, a in ((150, .10), (80, .16), (30, .25)):
            c.set_source_rgba(.65, .72, 1, a); c.set_line_width(w); c.new_path()
            for th in np.linspace(.4, 4.2 * math.pi, 140):
                r = 40 + 95 * th; px, py = r * math.cos(th + arm * math.pi), r * math.sin(th + arm * math.pi) * .62
                (c.line_to if th > .41 else c.move_to)(px, py)
            c.stroke()
    for gx, gy, r, k in GSTARS[:3000]:
        c.set_source_rgba(.9, .93, 1, .5 + .4 * k); c.new_path(); c.arc(gx, gy, r * .9, 0, 6.3); c.fill()
    glow(c, 0, 0, 260, "#ffe2b0", .85); glow(c, 0, 0, 90, "#ffffff", .9)
    c.restore()
    hx, hy = YAH
    k = back(cl((t - 23.3) / .3))
    if k > 0:
        c.set_source_rgba(1, .82, .35, .95); c.set_line_width(5 / v.z); c.arc(hx, hy, (34 + 6 * math.sin(t * 6)) / v.z, 0, 6.3); c.stroke()
        c.save(); c.translate(hx, hy - 90 / v.z); c.scale(k / v.z, k / v.z); tag(c, 0, 0, "YOU ARE HERE", 1.0, 52, "#ffcf6a"); c.restore()

def scale_tilt(t):
    if t < 34.4: return 0.0                                                                # level: 'a tie'
    return .42 * back(cl((t - 35.65) / .5))                                               # trees slam down
def lab(c, t, v):
    x0, x1, y0, y1 = view_box(v)
    glow(c, -2100, 1350, 950, "#ffd9a0", .32); c.save(); c.translate(-2100, GY + 10); c.scale(1, .16); c.arc(0, 0, 820, 0, 6.3); c.restore(); c.set_source_rgba(1, .85, .6, .18); c.fill()   # lantern light pool
    sx, sy = SCR; c.set_source_rgb(.3, .32, .36); c.rectangle(sx - 16, sy + 240, 32, 280); c.fill()     # monitor stand
    sx, sy = SCR; rr(c, sx - 380, sy - 240, sx + 380, sy + 240, 18); c.set_source_rgb(.12, .14, .2); c.fill()
    c.save(); c.rectangle(sx - 350, sy - 210, 700, 420); c.clip(); screen(c, t); c.restore()
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(6); rr(c, sx - 380, sy - 240, sx + 380, sy + 240, 18); c.stroke()
    poly(c, [(LAB0 + 160, 1520), (LAB1 - 160, 1520), (LAB1 - 160, 1580), (LAB0 + 160, 1580)], "#e8ecef", 5)   # bench
    for lx in (LAB0 + 200, LAB1 - 240): poly(c, [(lx, 1580), (lx + 40, 1580), (lx + 40, GY), (lx, GY)], "#9aa2aa", 4)
    lx_ = -2700; poly(c, [(lx_ - 34, 1430), (lx_ + 34, 1430), (lx_ + 34, 1518), (lx_ - 34, 1518)], "#3a3a40", 4); glow(c, lx_, 1470, 120, "#ffd27a", .9); c.set_source_rgb(1, .9, .6); c.rectangle(lx_ - 22, 1442, 44, 64); c.fill()   # lantern
    c.set_source_rgb(.45, .35, .25); c.set_line_width(10); c.set_line_cap(1)
    for ex0 in (-1590, -2600): c.move_to(ex0 - 70, 960); c.line_to(ex0 - 120, GY); c.move_to(ex0 + 70, 960); c.line_to(ex0 + 120, GY); c.stroke()   # easels
    cal_x = -1590; poly(c, [(cal_x - 100, 720), (cal_x + 100, 720), (cal_x + 100, 910), (cal_x - 100, 910)], "#f4efe4", 4)
    poly(c, [(cal_x - 100, 720), (cal_x + 100, 720), (cal_x + 100, 775), (cal_x - 100, 775)], "#c0503a", 4)
    text(c, "2015" if t > 30.3 else "2014", cal_x, 872, 62, (.2, .18, .22))
    px_ = -2600; poly(c, [(px_ - 120, 700), (px_ + 120, 700), (px_ + 120, 1000), (px_ - 120, 1000)], "#eef2e6", 4)   # poster: tree vs star
    pine(c, px_ - 50, 930, .5, H_("#2f6a48")); star_icon(c, px_ + 55, 840, 34, 1.0); text(c, "VS", px_, 920, 30, (.6, .25, .2)); text(c, "COUNT", px_, 750, 30, (.25, .3, .35))
    bx, by = -2100, 1300; tl = scale_tilt(t)                                                 # balance scale on the bench
    poly(c, [(bx - 70, 1515), (bx + 70, 1515), (bx + 50, 1480), (bx - 50, 1480)], "#6a6f78", 4); c.set_source_rgb(.42, .45, .5); c.rectangle(bx - 10, by, 20, 190); c.fill()
    ex_, ey_ = 200 * math.cos(tl), 200 * math.sin(tl)
    c.set_source_rgb(.5, .54, .6); c.set_line_width(14); c.set_line_cap(1); c.move_to(bx - ex_, by + ey_); c.line_to(bx + ex_, by - ey_); c.stroke()
    for sgn, kind in ((-1, "tree"), (1, "star")):
        px, py = bx + sgn * ex_, by - sgn * ey_
        c.set_source_rgba(.4, .42, .46, 1); c.set_line_width(4); c.move_to(px, py); c.line_to(px - 70, py + 120); c.move_to(px, py); c.line_to(px + 70, py + 120); c.stroke()
        poly(c, [(px - 100, py + 120), (px + 100, py + 120), (px + 80, py + 140), (px - 80, py + 140)], "#9aa2aa", 4)
        if kind == "tree":
            for k in range(3 if t < 34.4 else 6): pine(c, px - 60 + k * (30 if t < 34.4 else 24), py + 120, .16 + .02 * (k % 2), H_("#2f6a48"))
        else:
            for k in range(3): star_icon(c, px - 45 + k * 45, py + 95 - 10 * (k % 2), 20, 1.0)
        lab_txt = ("400 BILLION?" if kind == "tree" else "400 BILLION") if t < 34.4 else (("3 TRILLION" if t > 36.1 else "???") if kind == "tree" else "400 BILLION")
        rr(c, px - 165, 1622, px + 165, 1700, 16); c.set_source_rgba(1, 1, 1, .92); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(4); c.stroke()
        c.set_source_rgba(.4, .42, .46, .8); c.set_line_width(3); c.move_to(px, py + 140); c.line_to(px, 1622); c.stroke()
        text(c, lab_txt, px, 1676, 46, (.85, .2, .18) if (kind == "tree" and t > 36.1) else (.2, .2, .25))
    acting.LIGHT = dict(x=-2100, shade=.22, rim=(1, .85, .6), rim_a=.4, rim_w=4)
    if t < 34.4:
        act(c, "mom", SCI2, -2560, GY, .95, t, "unsure", POSE["SHRUG2"] if t > 29.9 else POSE["NERVOUS"], 46, face="right")
        act(c, "man", SCI, -1640, GY, 1.0, t, "idle" if t < 29.9 else "unsure", POSE["POINT_L"] if t < 29.9 else POSE["SHRUG2"], 45, face="left")
    else:
        act(c, "mom", SCI2, -2560, GY, .95, t, "shocked", POSE["CHEEKS"] if t > 36.1 else POSE["NERVOUS"], 46, face="right")
        act(c, "man", SCI, -1640, GY, 1.0, t, "shocked", POSE["HANDS_UP"] if t > 36.1 else POSE["POINT_L"], 45, face="left")
    acting.LIGHT = None
def screen(c, t):
    """Lab screen: Earth's curve from orbit, a satellite passing over a forest, snapping photos."""
    sx, sy = SCR
    g = cairo.LinearGradient(sx, sy - 210, sx, sy + 210); g.add_color_stop_rgb(0, .02, .03, .08); g.add_color_stop_rgb(1, .05, .08, .18); c.set_source(g); c.rectangle(sx - 350, sy - 210, 700, 420); c.fill()
    c.set_source_rgb(.12, .3, .2); c.arc(sx, sy + 1600, 1500, 0, 6.3); c.fill()
    for i in range(40): fx = sx - 340 + (i * 53) % 690; fy = sy + 115 + (i * 37) % 80; c.set_source_rgb(.08, .24, .14); c.arc(fx, fy, 9, 0, 6.3); c.fill()
    c.set_source_rgba(.6, .85, 1, .7); c.set_line_width(4); c.arc(sx, sy + 1600, 1504, 0, 6.3); c.stroke()
    satx = sx - 170 + 300 * cl((t - 30.4) / 2.0); saty = sy - 60
    c.set_source_rgba(.5, 1, .7, .18 + .1 * math.sin(t * 9)); c.move_to(satx, saty + 10); c.line_to(satx - 70, sy + 160); c.line_to(satx + 70, sy + 160); c.close_path(); c.fill()   # scan beam
    for d in (-1, 1):                                                                          # solar panels with cells
        px0 = satx + (14 if d > 0 else -62); c.set_source_rgb(.18, .32, .7); c.rectangle(px0, saty - 10, 48, 20); c.fill()
        c.set_source_rgba(.7, .85, 1, .8); c.set_line_width(1.2)
        for k in range(1, 4): c.move_to(px0 + k * 12, saty - 10); c.line_to(px0 + k * 12, saty + 10); c.stroke()
        c.move_to(px0, saty); c.line_to(px0 + 48, saty); c.stroke()
    c.set_source_rgb(.85, .7, .3); c.rectangle(satx - 12, saty - 12, 24, 24); c.fill(); c.set_source_rgb(.9, .9, .95); c.arc(satx, saty - 16, 6, math.pi, 2 * math.pi); c.fill()
    for T in (31.0, 31.45, 31.9):
        k = 1 - abs(t - T) / .15
        if k > 0: c.set_source_rgba(1, 1, 1, .6 * k); c.arc(satx, saty + 4, 10 + 20 * (1 - k), 0, 6.3); c.fill()
    if t < 30.9: text(c, "SATELLITE SCAN", sx - 220, sy - 170, 22, (.6, .9, 1))

# ------------------------------------------------ forest floor: counting by hand
RES_POSE = dict(L=(-20, -95, True), R=(64, 70, False)); RES_H = hands2.hw("man", RES, RX, VF + 40, 1.05, RES_POSE, "right")       # hands found once, at load
WORK_POSE = dict(L=(-25, -80, True), R=(38, 88, False)); WORK_H = hands2.hw("man", WORKER, WX - 180, VF + 40, 1.05, WORK_POSE, "right")
def counting(c, t):
    if not 32.45 < t < 34.85: return
    acting.LIGHT = dict(x=RX + 300, shade=.25, rim=(.7, .85, 1), rim_a=.4, rim_w=4)
    n = int(cl((t - 32.7) / 1.4) * 5)
    pulse = max([max(0, 1 - abs(t - (32.7 + k * .28)) / .14) for k in range(5)])
    RP = RES_POSE; H = RES_H
    tx = H["R"][0] + 22
    c.set_source_rgb(*H_("#4a3528")); c.rectangle(tx - 26, VF - 760, 52, 820); c.fill(); c.set_source_rgba(.1, .08, .12, .6); c.set_line_width(4); c.rectangle(tx - 26, VF - 760, 52, 820); c.stroke()
    pine(c, tx, VF - 640, 1.25, H_("#3a6a50"), lit=.7 * pulse, ws=.9)
    if pulse > 0: glow(c, H["R"][0], H["R"][1], 70, "#ffd27a", .6 * pulse)
    act(c, "man", RES, RX, VF + 40, 1.05, t, "idle", RP, 52, face="right")
    acting.LIGHT = None
    c.save(); c.translate(H["L"][0] + 10, H["L"][1] - 70); c.rotate(-.12); poly(c, [(-60, -80), (60, -80), (60, 80), (-60, 80)], "#d9c7a0", 4)
    c.set_source_rgb(.55, .55, .6); c.rectangle(-22, -92, 44, 20); c.fill()
    c.set_source_rgba(.2, .2, .25, 1); c.set_line_width(5)
    for k in range(n): c.move_to(-35 + k * 14, -30); c.line_to(-35 + k * 14, 30); c.stroke()
    if n >= 5: c.move_to(-45, 25); c.line_to(30, -25); c.stroke()
    c.restore()

# ------------------------------------------------ the worker
def worker(c, t):
    if not 48.15 < t < 50.6: return
    acting.LIGHT = dict(x=WX + 400, shade=.25, rim=(1, .82, .5), rim_a=.4, rim_w=4)
    WP = WORK_POSE; WXX = WX - 180; H = WORK_H
    (lx, ly), (hx, hy) = H["L"], H["R"]; ang = math.atan2(hy - ly, hx - lx)
    jit = 3 * math.sin(t * 70) if t < 49.0 else 0
    bx_, by_ = hx + math.cos(ang) * 175, hy + math.sin(ang) * 175 + jit                       # blade tip
    TX = bx_ - 10; CUT = by_; f = cl((t - 48.95) / .5); a = ease(f) * 1.45
    c.set_source_rgb(*H_("#4a3528")); c.rectangle(TX - 22, CUT, 44, VF + 40 - CUT); c.fill(); c.set_source_rgba(.1, .08, .12, .6); c.set_line_width(4); c.rectangle(TX - 22, CUT, 44, VF + 40 - CUT); c.stroke()   # stump
    c.set_source_rgb(.9, .25, .2); c.rectangle(TX - 24, VF - 120, 48, 26); c.fill()                     # the red YOURS ribbon, like the flag
    poly(c, [(TX + 24, VF - 110), (TX + 70, VF - 85), (TX + 24, VF - 96)], "#e8473a", 3)
    drop = (VF + 18 - CUT) * ease((f - .55) / .45)
    c.save(); c.translate(TX + 22 * (1 if f > 0 else 0) + 30 * ease((f - .55) / .45), CUT + drop); c.rotate(a); c.translate(-22 if f > 0 else 0, 0)
    c.set_source_rgb(*H_("#4a3528")); c.rectangle(-22, -300, 44, 300); c.fill(); c.set_source_rgba(.1, .08, .12, .6); c.set_line_width(4); c.rectangle(-22, -300, 44, 300); c.stroke()
    pine(c, 0, -250, 2.1, H_("#3a6a4a"), ws=.75, lit=.45); c.restore()
    act(c, "man", WORKER, WXX, VF + 40, 1.05, t, "idle", WP, 61, face="right")
    acting.LIGHT = None
    c.save(); c.translate(hx, hy + jit); c.rotate(ang)                                       # the chainsaw, in both hands
    poly(c, [(-(hx - lx) * 1.0 / math.cos(ang) - 20, -30), (10, -30), (10, 30), (-(hx - lx) / math.cos(ang) - 20, 30)], "#e8732a", 4)
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(8); c.move_to(-(hx - lx) / math.cos(ang) + 10, -34); c.line_to(-20, -34); c.stroke()
    poly(c, [(10, -14), (180, -11), (180, 11), (10, 14)], "#9aa2aa", 3); c.restore()
    if 48.25 < t < 49.05:                                                                    # sawdust spraying from the cut
        for i in range(22):
            u = ((t * 4 + i * .045) % 1); d = 1 if i % 3 else -1
            c.set_source_rgba(.95, .8, .55, 1 - u); c.arc(TX + d * (30 + 150 * u), CUT + 70 * u * u - 50 * u * ((i % 5) / 4), 5 + 3 * (i % 2), 0, 6.3); c.fill()

# ------------------------------------------------ world
def world(c, t, v):
    x0, x1, y0, y1 = view_box(v)
    if v.y < -9500: galaxy(c, t, v); return
    sky(c, v, t)
    adapt = 1.0
    if 14.5 <= t < 19.45: adapt = 0.0                                                       # city: only the counted stars
    elif 19.45 <= t < 22.9: adapt = .25 + .75 * ease((t - 19.6) / 1.6)
    if adapt > 0: Q.stars(c, v, t, adapt); milky_way(c, v, t, adapt * (0 if v.x < 2500 else (ease((t - 20.2) / 1.4) if 19.45 <= t < 22.9 else 1)))
    clouds(c, v, t)
    if v.y < -2000:
        globe(c, t); return
    city_stars(c, t)
    if x1 > 2200 and x0 < 5100: hill(c, t, x0, x1)
    if x1 > 4600: valley(c, t, x0, x1); farmland(c, t, x0, x1)
    if x0 < 2700: Q.town(c, t, x0, min(x1, 2700))
    if 26.9 < t < 37.4 and x1 > 2200 and x0 < 3800: c.save(); c.translate(STX, STY); lab(c, t, v); c.restore()
    if x1 > 3800 and x0 < 5700 and y1 > 2100 and not (4.9 < t < 6.7): fg_pines(c, t)
    seven_row(c, t); bursts(c, t, v)
    sprouts(c, t, front=False); clearing(c, t); meadow_row(c, t)
    if 3.8 < t < 6.6: ring_star(c, t, v)
    if x0 < HX + 500 and x1 > HX - 500: hero(c, t); guess_card(c, t); owner_card(c, t)
    sprouts(c, t, front=True); yours_falling(c, t)
    counting(c, t); worker(c, t)
    if 15.8 < t < 19.95:                                                                   # you, on the pavement, squinting up at the city sky
        acting.LIGHT = dict(x=1180, shade=.25, rim=(1, .82, .5), rim_a=.45, rim_w=5)
        act(c, "man", HERO, 1030, 1915, 1.0, t, "unsure", POSE["POINT_UP"], 1, look_at=(1300, 500))
        acting.LIGHT = None
CITY = [(1090, 560), (1420, 470), (1250, 720), (1530, 640), (960, 820), (1180, 420), (1610, 860), (1360, 900), (1030, 640), (1480, 760), (1300, 560)]
def city_stars(c, t):
    if not 14.4 < t < 19.95: return
    n = city_n(t)
    for i, (sx, sy) in enumerate(CITY[:n]):
        k = back(cl((t - (17.3 + i * .14)) / .15)) if i < n else 0
        glow(c, sx, sy, 28, "#ffffff", .5 * k); c.set_source_rgba(1, 1, .95, k); c.arc(sx, sy, 5, 0, 6.3); c.fill()
def city_n(t): return 0 if t < 17.3 else min(11, 1 + int((t - 17.3) / .14))
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI (drawn after the blur)
def phone_pov(c, t):
    if not 14.5 <= t < 15.9: return
    k = ease((t - 15.0) / .7); oy = 1100 * k
    OL_ = (.17, .14, .19); sk = H_("#d9a07c")
    c.save(); c.translate(0, oy)
    rr(c, 300, 900, 780, 1820, 50); c.set_source_rgb(.1, .1, .12); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(6); c.stroke()
    rr(c, 325, 940, 755, 1780, 34); c.set_source_rgb(.95, .95, .97); c.fill()
    for i in range(5): rr(c, 350, 980 + i * 158, 730, 1110 + i * 158, 18); c.set_source_rgb(*((.85, .88, .95) if i % 2 else (.9, .86, .9))); c.fill()
    for hx, d in ((300, -1), (780, 1)):
        poly(c, [(hx - 95 + d * 40, 1560), (hx + 95 + d * 40, 1560), (hx + 150 * d + 95, 2100), (hx + 150 * d - 95, 2100)], "#3f7a7a", 6)    # hoodie sleeve
        poly(c, [(hx - 100 + d * 40, 1555), (hx + 100 + d * 40, 1555), (hx + 104 + d * 44, 1625), (hx - 104 + d * 44, 1625)], "#356868", 6)  # cuff
        c.set_source_rgb(*sk); c.save(); c.translate(hx, 1480); c.scale(.8, 1.15); c.arc(0, 0, 90, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(6); c.stroke()
        c.set_source_rgb(*sk); c.save(); c.translate(hx - d * 50, 1390); c.rotate(-d * .5); c.scale(.42, 1); c.arc(0, 0, 44, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()   # thumb over the edge
    c.restore()
def counter(c, t):
    s = None
    if 16.2 < t < 19.45: s = f"{city_n(t)}"
    elif 19.45 <= t < 22.9: n = int(11 + 2489 * ease((t - 19.7) / 1.6)); s = f"{n:,}"
    elif 23.9 < t < 25.85: n = int(400e9 * ease((t - 23.95) / .9)); s = f"{n:,}"
    elif 35.6 < t < 36.85: n = int(3e12 * ease((t - 35.65) / .45)); s = f"{n:,}"
    elif 50.6 < t < 53.1: n = int(15e9 * ease((t - 50.65) / 1.0)); s = f"{n:,}"
    if s is None: return
    sub = {True: ""}
    lab = "STARS YOU CAN SEE" if t < 22.9 else ("STARS IN OUR GALAXY" if t < 26 else ("TREES ON EARTH" if t < 37 else "TREES CUT EVERY YEAR"))
    y = 300; rr(c, 110, y - 120, 970, y + 90, 36); c.set_source_rgba(.04, .06, .15, .88); c.fill()
    text(c, lab, 540, y - 58, 46, (1, 1, 1)); outline_text(c, s, 540, y + 50, 104 if len(s) < 8 else (84 if len(s) < 14 else 64), "#ffcf6a", 11)
def labels(c, t):
    if 5.05 < t < 6.6: tag(c, 540, 330, "7 TREES FOR EVERY STAR", cl((t - 5.1) / .2), 72, "#ffcf6a")
    if 29.9 < t < 30.6: tag(c, 540, 260, "A TIE?", cl((t - 29.95) / .15), 66, "#ffffff")
    if 37.75 < t < 39.25: tag(c, 540, 300, "300+ EACH", cl((t - 37.8) / .2), 72, "#ffcf6a")
    if 53.75 < t < 55.9: tag(c, 330, 330, "2 OF YOURS" if t < 54.5 else "EVERY YEAR", 1.0, 62, "#ffcf6a")
    if 57.9 < t < 59.0: tag(c, 540, 660, "ALMOST HALF GONE", cl((t - 57.95) / .2), 62, "#ffcf6a")
def tree_bar(c, t):
    if not 56.0 < t < 59.0: return
    k = ease((t - 56.0) / .25); u = 1 - .46 * ease((t - 56.3) / 2.6)
    rr(c, 110, 400, 970, 560, 36); c.set_source_rgba(.04, .06, .15, .88 * k); c.fill()
    text(c, "TREES ON EARTH", 540, 455, 46, (1, 1, 1))
    rr(c, 150, 480, 930, 530, 25); c.set_source_rgba(.2, .22, .3, k); c.fill()
    rr(c, 150, 480, 150 + 780 * u, 530, 25); c.set_source_rgba(.35, .75, .45, k); c.fill()
    text(c, f"{int(round(u * 100))}%", 150 + 780 * u - 60, 520, 40, (1, 1, 1))
def timeline(c, t):
    if not 56.0 < t < 59.4: return
    k = ease((t - 56.0) / .25); u = ease((t - 56.1) / 3.0)
    rr(c, 120, 420, 960, 500, 40); c.set_source_rgba(.04, .06, .15, .85 * k); c.fill()
    rr(c, 150, 445, 150 + 780 * u, 475, 15); c.set_source_rgba(1, .82, .35, k); c.fill()
    text(c, "12,000 YEARS AGO", 260, 540, 26, (1, 1, 1)); text(c, "TODAY", 880, 540, 26, (1, 1, 1))
def year_flip(c, t):
    if not 54.45 < t < 55.9: return
    k = ease((t - 54.45) / .15); yr = "2027" if t < 54.85 else "2028"
    rr(c, 70, 470, 260, 610, 20); c.set_source_rgba(.97, .95, .9, k); c.fill(); text(c, yr, 165, 565, 56, (.2, .18, .22))
_W = np.random.default_rng(12)
WARP = np.column_stack([_W.uniform(20, 1060, 26), _W.uniform(0, 1, 26), _W.uniform(.5, 1.0, 26)])
def warp(c, t):
    a, b = CAM(max(0, t - 1 / 30)), CAM(t); sv = (b.y - a.y) * b.z
    k = cl((abs(sv) - 60) / 200)
    if k <= 0: return
    L = min(900, abs(sv) * 3.2); dirn = 1 if sv < 0 else -1                                   # flying up: streaks rush down
    c.set_line_cap(1)
    for x, ph, br in WARP:
        y = ((ph + t * 3.1 * dirn) % 1) * (1920 + L) - L
        g = cairo.LinearGradient(x, y, x, y + L); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, .85, .9, 1, .38 * k * br); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.set_line_width(2 + 1.5 * br); c.move_to(x, y); c.line_to(x, y + L); c.stroke()
def U_world(c, t):
    warp(c, t); phone_pov(c, t); counter(c, t); labels(c, t); tree_bar(c, t)
def title(c):
    rr(c, 60, 60, 1020, 300, 36); c.set_source_rgba(.04, .06, .15, .6); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(98); w1 = c.text_extents("7x ")[4]; w2 = c.text_extents("MORE TREES")[4]; x0 = 540 - (w1 + w2) / 2
    outline_text(c, "7x", x0 + c.text_extents("7x")[4] / 2, 172, 98, "#ff5a4a", 12); outline_text(c, "MORE TREES", x0 + w1 + w2 / 2, 172, 98, "#ffcf6a", 12)
    outline_text(c, "ON EARTH THAN STARS IN OUR GALAXY", 540, 258, 44, "#ffffff", 8)

# ------------------------------------------------ captions
PHRASES = ["There are more trees", "on Earth than stars", "in our entire galaxy.", "Not a few more.", "At least", "seven times more.", "Now, if every tree", "on Earth", "was shared out",
           "between everyone alive...", "how many", "would you get?", "Guess.", "Lock it in,", "because you're probably", "way off.", "Now look up", "from your phone tonight",
           "and count the stars.", "In a city,", "you'll struggle", "to reach twelve.", "With no streetlights", "at all,", "it's about", "twenty-five hundred.", "Our whole galaxy",
           "has up to", "four hundred billion.", "So how do trees", "beat that?", "Until twenty fifteen,", "scientists thought", "it was", "basically a tie.", "Then they matched",
           "satellite photos", "with people counting", "trees by hand.", "The real number", "was about", "three trillion.", "Shared out,", "that's over", "three hundred each.",
           "Be honest,", "what did you guess?", "That's a tree", "for every friend,", "every ex", "and every teacher", "you've ever had.", "You basically", "own a forest.",
           "You've just", "never seen it.", "And someone's", "chopping it down.", "We cut down", "about fifteen billion", "trees every year.", "That's about", "two of yours.",
           "Every single year.", "Since farming began,", "Earth has lost", "almost half its trees.", "The stars", "aren't going anywhere.", "The trees are.", "But for now,", "it's still true..."]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def cap_y(t):
    if 14.5 <= t < 15.95: return 700
    if 10.45 <= t < 14.5 or 39.3 <= t < 40.95: return 1500
    return 1420
def caption(c, t):
    c.save(); r = karaoke(c, t, WORDS, CAP, END, y=cap_y(t), maxw=740); c.restore(); return r

TITLE_UNTIL = 2.0
SH = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        near = min(abs(t - j) for j in JUMPS)
        if near < .1: img = Q.zoom_blur(img, 1 - near / .1)
        else:
            a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
            if sp > 30: img = cv2.blur(img, (int(min(40, sp * .35)) | 1, 1))
            if sv > 30: img = cv2.blur(img, (1, int(min(28, sv * .25)) | 1))
    img = Q.grade(np.ascontiguousarray(img), 0.0)
    if t < END - .35:
        for T in (5.1, 11.95, 36.1, 49.35): img = punch(img, t, T)
    img = np.ascontiguousarray(img)
    if t < END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        U_world(c, t)
        if t >= TITLE_UNTIL: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "beats":
        for (t0, d), (t1, _) in zip(BEATS, BEATS[1:] + [(END, "")]): print(f"{t0:5.2f}-{t1:5.2f} ({t1 - t0:3.1f}s) {d}")
    elif a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/tr.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "trees", "/home/claude/trees_v.mp4", only)
