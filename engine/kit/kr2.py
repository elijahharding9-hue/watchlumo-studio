"""Krakatoa v2: a new composition for every phrase (hard cuts), characters big, every line shown literally.
python3 kr2.py sheet | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import krak as K
import sl
from sl import Shot, mv, keys, ez, stamp, x_mark, qmark, card, vignette, speedlines
from qtonight import (cairo, H_, acting, act, POSE, glow, tag, outline_text, text, cl, ease, back, rr, mix, star_icon, np, cv2, HERO, kf)
import qtonight as Q
import hands2

END = K.END; GY = K.GY; SEA = K.SEA; HX = K.HX; HOUSE = K.HOUSE
View = Q.CC.View
YOU, CHIEF, SAILOR = K.YOU, K.CHIEF, K.SAILOR
VIL_W = dict(HERO, top=H_("#c9483a"), top2=H_("#f0d9a8"), pants=H_("#7a3a2a"), skin=H_("#8a5a3c"), hair=H_("#1a1210"))
VIL_M = dict(HERO, top=H_("#3f6f8a"), top2=H_("#e9e2d2"), pants=H_("#3a3a3a"), skin=H_("#6a4430"), hair=H_("#121010"))
VIL_K = dict(HERO, top=H_("#e0b040"), top2=H_("#f4e9dc"), pants=H_("#4a4a5a"), skin=H_("#9a6a48"), hair=H_("#1a1210"))
POSE["COWER"] = dict(L=(130, 240, False), R=(130, 240, False))
WORKER = dict(HERO, top=H_("#f08a24"), top2=H_("#3a3a3a"), pants=H_("#2c3346"), skin=H_("#c99070"))
def C_(col): return H_(col) if isinstance(col, str) else col

def W_(cam, body):
    def f(c, lt, t): v = View(*cam(lt)); body(c, lt, t, v)
    return f
def island_bg(c, t, v, hook=0.0, house=True, rain=True, ring=True):
    K.HOOK_K = hook
    K.sky(c, v, t)
    if ring: K.ring_sky(c, v, t)
    K.sea(c, v, t); K.sea_left(c, v, t); K.shore(c, v, t)
    if house: K.house(c, v, t)
def rain_fg(c, t, v, hook=0.0):
    K.HOOK_K = hook; K.rain(c, t, v); K.leaves(c, t, v)
def cap(c, x, fy, sc, col="#1c2440"):
    cy = fy - 705 * sc; c.set_source_rgb(*H_(col)); rr(c, x - 72 * sc, cy - 128 * sc, x + 72 * sc, cy - 72 * sc, 18 * sc); c.fill()
    c.set_source_rgb(.1, .1, .14); c.move_to(x - 80 * sc, cy - 72 * sc); c.line_to(x + 66 * sc, cy - 72 * sc); c.line_to(x + 40 * sc, cy - 60 * sc); c.line_to(x - 80 * sc, cy - 62 * sc); c.close_path(); c.fill()
    c.set_source_rgb(*H_("#d9b25a")); c.arc(x, cy - 100 * sc, 11 * sc, 0, 6.3); c.fill()
def ear_arcs(c, x, fy, sc, lt, a=1.0):
    """Sound arriving at your ear: arcs sliding in from the right."""
    ex, ey = x + 105 * sc, fy - 690 * sc
    for k in range(3):
        d = (lt * 1.6 + k / 3) % 1; r = (60 + 170 * (1 - d)) * sc
        c.set_source_rgba(1, .9, .55, a * math.sin(math.pi * d)); c.set_line_width(12 * sc); c.set_line_cap(1); c.new_path(); c.arc(ex, ey, r, -.7, .7); c.stroke()
def you(c, t, x, fy, sc, exp, pose, look=None, rot=0.0, view="front", light=True):
    if light: acting.LIGHT = dict(x=HOUSE, shade=.3, rim=(.75, .85, 1), rim_a=.55, rim_w=5)
    c.save()
    if rot: c.translate(x, fy); c.rotate(rot); c.translate(-x, -fy)
    act(c, "man", YOU, x, fy, sc, t, exp, pose, 2, look_at=look, view=view)
    c.restore(); acting.LIGHT = None
def spyglass(c, x, fy, sc=1.0):
    ey = fy - (705 + 8) * sc; c.set_source_rgb(*H_("#b8862e")); c.set_line_width(34 * sc); c.set_line_cap(1)
    c.move_to(x + 30 * sc, ey); c.line_to(x + 520 * sc, ey - 50 * sc); c.stroke()
    c.set_source_rgb(*H_("#7a5a1e")); c.set_line_width(44 * sc); c.move_to(x + 440 * sc, ey - 42 * sc); c.line_to(x + 530 * sc, ey - 51 * sc); c.stroke()
def bolt(c, x, y0, y1, seed, a=1.0, w=16):
    r = np.random.default_rng(seed); pts = [(x, y0)]; yy = y0
    while yy < y1: yy += r.uniform(60, 140); pts.append((pts[-1][0] + r.uniform(-90, 90), yy))
    for lw, al in ((w * 4, .25), (w, 1.0)):
        c.set_source_rgba(.85, .92, 1, al * a); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke()
def volcano(c, x, y, s, t, erupt=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(16):                                                                            # ash column
        ph = (t * .7 + i * .0625) % 1; r = 70 + 300 * ph
        c.set_source_rgba(.3 + .2 * ph, .28 + .2 * ph, .28 + .2 * ph, .9 * erupt * (1 - ph * .5)); c.arc(-100 + (i * 37) % 200 + 80 * ph * math.sin(i), -280 - 1300 * ph, r, 0, 6.3); c.fill()
    glow(c, 0, -300, 420, "#ff8a3a", .7 * erupt)
    c.set_source_rgb(*H_("#4a3a30")); c.move_to(-420, 0); c.line_to(-90, -280); c.line_to(90, -280); c.line_to(420, 0); c.close_path(); c.fill()
    c.set_source_rgba(0, 0, 0, .25); c.move_to(20, -280); c.line_to(90, -280); c.line_to(420, 0); c.line_to(120, 0); c.close_path(); c.fill()
    c.set_source_rgba(1, .45, .1, .9 * erupt); c.set_line_width(14); c.set_line_cap(1)
    for dx in (-40, 30): c.move_to(dx, -280); c.curve_to(dx - 20, -200, dx + 40, -120, dx + 10, -40); c.stroke()   # lava runs
    for i in range(12):                                                                            # lava bombs
        ph = (t * 1.1 + i * .083) % 1; bx = (i - 5.5) * 70 * ph * 5; by = -300 - 800 * ph + 1000 * ph * ph
        c.set_source_rgba(1, .5 + .3 * (1 - ph), .1, erupt * (1 - ph)); c.arc(bx, by, 18, 0, 6.3); c.fill()
    c.restore()
def night_sea(c, yh, t, d=0.0, w=1500):
    g = cairo.LinearGradient(0, -400, 0, yh); g.add_color_stop_rgb(0, *mix("#0b1430", "#3a68a8", d)); g.add_color_stop_rgb(1, *mix("#2c4266", "#b9cddd", d)); c.set_source(g); c.rectangle(-w, -800, 3 * w, yh + 800); c.fill()
    g = cairo.LinearGradient(0, yh, 0, yh + 1400); g.add_color_stop_rgb(0, *mix("#2a4466", "#3c7fb0", d)); g.add_color_stop_rgb(1, *mix("#0c1626", "#1c4a72", d)); c.set_source(g); c.rectangle(-w, yh, 3 * w, 2400); c.fill()
    c.set_line_cap(1)
    for i in range(60):
        yy = yh + 20 + (i * 47) % 1300; xx = (i * 389) % 2400 - 600 - (t * 160 + i * 30) % 400; s = .4 + (yy - yh) / 900
        c.set_source_rgba(.8, .9, 1, .35 * min(1, s)); c.set_line_width(3 + 4 * s); c.move_to(xx, yy); c.curve_to(xx + 40 * s, yy - 12 * s, xx + 100 * s, yy - 12 * s, xx + 150 * s, yy); c.stroke()
def storm_clouds(c, t, y=200, a=.95, d=0.0):
    for i in range(6):
        cx = (i * 430 + t * 160) % 2000 - 500; cy = y + (i * 97) % 300; w = 600 + (i * 113) % 400; k = .12 + .5 * d
        for dx, dy, r in ((-.42, .1, .38), (0, -.06, .52), (.44, .08, .4)): c.set_source_rgba(k + .05, k + .07, k + .12, a); c.save(); c.translate(cx + dx * w, cy + dy * w * .4); c.scale(1, .3); c.arc(0, 0, r * w, 0, 6.3); c.restore(); c.fill()
def rain_screen(c, t, a=.25, slant=60, n=120):
    c.set_line_cap(1); c.set_source_rgba(.78, .85, .97, a); c.set_line_width(3.5)
    for i in range(n):
        ph = (t * 1.9 + i * .0617) % 1; xx = ((i * .618) % 1) * 1400 - 160 + 300 * ph; yy = -100 + ph * 2100
        c.move_to(xx, yy); c.line_to(xx - slant, yy + 160); c.stroke()

# ------------------------------------------------ K1 / K35: the hook (cowering as the wave rips past)
F1 = (HX + 110, GY - 600, 1.22)
def shock_ring(c, fx, a=1.0, cy=900, R=1700):
    """Screen space: the front of the pressure wave, a huge bright arc, at screen x = fx."""
    cx = fx + R
    for w, al, col in ((600, .12, (1, .8, .55)), (260, .25, (1, .85, .6)), (110, .55, (1, .93, .75)), (40, .98, (1, 1, .95))):
        c.set_source_rgba(*col, al * a); c.set_line_width(w); c.set_line_cap(1); c.new_path(); c.arc(cx, cy, R, math.pi * .62, math.pi * 1.38); c.stroke()
def debris(c, t, a=1.0):
    for i in range(30):
        ph = (t * 1.5 + i * .0333) % 1; x = 1250 - 1500 * ph; y = 200 + (i * 59) % 1500 + 160 * math.sin(ph * 6 + i)
        c.save(); c.translate(x, y); c.rotate(ph * 14 + i); c.set_source_rgba(.12, .3, .18, .95 * a)
        if i % 3: c.move_to(-50, 0); c.curve_to(-16, -22, 16, -22, 50, 0); c.curve_to(16, 22, -16, 22, -50, 0); c.fill()
        else: c.set_source_rgba(.25, .18, .12, .95 * a); c.rectangle(-40, -6, 80, 12); c.fill()
        c.restore()
def ring_x(t):
    tt = t if t < 10 else t - END                                                                   # the wave front: on screen the whole hook
    return 640 - 560 * tt / 1.69
def hook_body(c, lt, t, v):
    K.HOOK_K = 1.0
    island_bg(c, t, v, hook=1.0, house=False, ring=False)
    c.save(); c.identity_matrix()
    fx = ring_x(t)
    c.set_source_rgba(1, .85, .6, .18); c.rectangle(fx, 0, 1200, 1920); c.fill()                   # the air behind the front, lit up
    shock_ring(c, fx, 1.0, R=1500); shock_ring(c, fx + 420, .5, R=1500); debris(c, t); c.restore()
    c.save(); c.translate(HX, GY); c.scale(1, .86); c.translate(-HX, -GY)                           # crouched
    you(c, t, HX, GY, 1.0, "scared", POSE["COWER"], rot=-.1)
    c.restore()
    K.rain(c, t, v)
hook_cam = mv(F1, (HX + 110, GY - 610, 1.3), 1.69)

# ------------------------------------------------ K2a: people heard it
def k2a_body(c, lt, t, v):
    island_bg(c, t, v, house=False, ring=False)
    turn = lt > .02
    acting.LIGHT = dict(x=HOUSE, shade=.3, rim=(.75, .85, 1), rim_a=.55, rim_w=5)
    act(c, "mom", VIL_W, -260, GY + 60, .95, t, "shocked" if turn else "idle", POSE["CHEEKS"] if turn else POSE["IDLE"], 11, look_at=(6000, 2400) if turn else None)
    act(c, "man", VIL_M, 280, GY + 20, 1.0, t, "scared", POSE["COWER"], 12, look_at=(6000, 2400))
    act(c, "kid", VIL_K, 700, GY + 90, .95, t, "scared", POSE["COWER"], 13, look_at=(6000, 2400))
    acting.LIGHT = None
    rain_fg(c, t, v)
k2a_cam = mv((220, GY - 470, .86), (240, GY - 450, .92), 1.5)
def k2a_ui(c, lt, t):
    for k, (x, y) in enumerate(((250, 560), (560, 470), (840, 600))):
        a = cl((lt - .25 - k * .15) / .15)
        if a > 0:
            for r in (40, 70, 100): c.set_source_rgba(1, .9, .5, .8 * a); c.set_line_width(8); c.new_path(); c.arc(x, y, r, -.8, .8); c.stroke()

# ------------------------------------------------ K2b: 4,800 km (the line across the map)
MIDK = ((K.RODR[0] + K.KRAK[0]) / 2, (K.RODR[1] + K.KRAK[1]) / 2)
def k2b_body(c, lt, t, v):
    K.board(c, 0.0, v)
    k = ez(lt / 1.2); x = K.KRAK[0] + (K.RODR[0] - K.KRAK[0]) * k; y = K.KRAK[1] + (K.RODR[1] - K.KRAK[1]) * k
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(4.5 / v.z); c.set_dash([30 / v.z, 20 / v.z]); c.move_to(*K.KRAK); c.line_to(x, y); c.stroke(); c.set_dash([])
    for w, a in ((40, .2), (14, .9)): c.set_source_rgba(1, .9, .6, a); c.set_line_width(w / v.z); c.new_path(); c.arc(*K.KRAK, math.hypot(x - K.KRAK[0], y - K.KRAK[1]), 0, 6.3); c.stroke()
    K.pin(c, K.KRAK, "KRAKATOA", 9, v, 0); K.pin(c, K.RODR, "RODRIGUES", 9, v, 0)
k2b_cam = mv((MIDK[0] + 1500, MIDK[1] + 2000, .0145), (MIDK[0] + 500, MIDK[1] + 2500, .0158), 1.71)
def k2b_ui(c, lt, t):
    km = int(round(4800 * ez(lt / .45))); outline_text(c, f"{km:,} KM", 540, 330, 120, "#ffcf6a", 12)

# ------------------------------------------------ K3: and you're one of them
def k3_body(c, lt, t, v):
    island_bg(c, t, v, house=False, ring=False)
    you(c, t, HX, GY, 1.0, "shocked", POSE["IDLE"], look=(6000, 2300)); ear_arcs(c, HX, GY, 1.0, lt)
    rain_fg(c, t, v)
k3_cam = mv((HX + 40, GY - 640, 2.0), (HX + 40, GY - 660, 2.25), 1.07)
def k3_ui(c, lt, t):
    k = back(cl((lt - .3) / .25))
    if k > 0:
        c.save(); c.translate(200, 420); c.scale(k, k); tag(c, 0, 0, "YOU", 1.0, 80, "#ffcf6a")
        c.set_source_rgb(1, .82, .25); c.set_line_width(12); c.set_line_cap(1); c.move_to(90, 40); c.line_to(200, 150); c.stroke(); c.move_to(220, 170); c.line_to(170, 160); c.line_to(210, 120); c.close_path(); c.fill(); c.restore()

# ------------------------------------------------ K4: 1883 (the calendar rolls back)
def k4(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *H_("#3a2618")); g.add_color_stop_rgb(1, *H_("#24170e")); c.set_source(g); c.rectangle(-300, -300, 1700, 2600); c.fill()
    c.set_source_rgba(1, .9, .7, .05)
    for k in range(14): c.rectangle(-300, k * 150, 1700, 6); c.fill()                              # wood grain
    glow(c, 540, 900, 700, "#ffcf7a", .25)
    yr = int(round(2026 - 143 * ease(cl(lt / .2))))
    for i in range(6):                                                                             # pages flying off
        ph = (lt * 5 + i * .17) % 1
        if lt < .85: c.save(); c.translate(540 + 600 * ph, 900 - 700 * ph); c.rotate(ph * 2); c.set_source_rgba(.96, .93, .86, 1 - ph); rr(c, -250, -300, 250, 300, 12); c.fill(); c.restore()
    c.save(); c.translate(540, 920); c.rotate(-.03)
    c.set_source_rgba(0, 0, 0, .35); rr(c, -320, -380, 340, 420, 20); c.fill()
    c.set_source_rgb(*H_("#f4ecd8")); rr(c, -330, -400, 330, 400, 20); c.fill()
    c.set_source_rgb(*H_("#9a2a20")); rr(c, -330, -400, 330, -220, 20); c.fill(); c.rectangle(-330, -260, 660, 40); c.fill()
    for dx in (-200, 0, 200): c.set_source_rgb(.25, .2, .15); c.arc(dx, -400, 16, 0, 6.3); c.fill()
    text(c, "AUGUST", 0, -300, 64, (1, .95, .85))
    c.select_font_face("Gelasio", 0, 1); c.set_font_size(300); c.set_source_rgb(.2, .14, .1); e = c.text_extents("27"); c.move_to(-e[2] / 2 - e[0], 120); c.show_text("27")
    c.set_font_size(110); c.set_source_rgb(.6, .15, .1); e = c.text_extents(str(yr)); c.move_to(-e[2] / 2 - e[0], 320); c.show_text(str(yr))
    c.restore()
k4_cam = mv((540, 960, 1.0), (540, 940, 1.1), 1.35)

# ------------------------------------------------ K5 / K31: a tiny island in the middle of the ocean (from above)
def isle_top(c, lt, t, d=0.0, rings=()):
    g = cairo.RadialGradient(540, 960, 50, 540, 960, 1600); g.add_color_stop_rgb(0, *mix("#1d3c66", "#2f7fbf", d)); g.add_color_stop_rgb(1, *mix("#0a1830", "#1b5283", d)); c.set_source(g); c.rectangle(-3000, -3000, 7000, 8000); c.fill()
    c.set_line_cap(1)
    for i in range(160):
        x = (i * 397) % 4000 - 1500 - (t * 60) % 300; y = (i * 263) % 5000 - 1500
        c.set_source_rgba(.8, .9, 1, .16); c.set_line_width(5); c.move_to(x, y); c.curve_to(x + 30, y - 8, x + 70, y - 8, x + 100, y); c.stroke()
    for rad, rg in rings:                                                                          # the pressure wave sweeping across
        for w, a in ((60, .15), (18, .7)): c.set_source_rgba(.95, .98, 1, a * rg); c.set_line_width(w); c.new_path(); c.arc(*rad, 0, 6.3); c.stroke()
    c.set_source_rgba(.85, .95, 1, .5); c.set_line_width(10); c.save(); c.translate(540, 960); c.scale(1.9, 1); c.arc(0, 0, 44, 0, 6.3); c.restore(); c.stroke()   # surf
    c.set_source_rgb(*mix("#2c4a2a", "#5f9a4a", d)); c.save(); c.translate(540, 960); c.scale(1.9, 1); c.arc(0, 0, 38, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*mix("#1c3018", "#3f7a34", d))
    for dx, dy in ((-30, -8), (10, 6), (40, -6)): c.arc(540 + dx, 960 + dy, 9, 0, 6.3); c.fill()
def k5(c, lt, t):
    isle_top(c, lt, t)
    K.pin(c, (540, 930), "YOU ARE HERE", 9, View(540, 960, k5_cam(lt)[2], 0), 0)
    c.save(); c.translate(0, 0); storm_clouds(c, t * 1.5, 200, .55); storm_clouds(c, t * 1.2 + 3, 1400, .45); c.restore()
k5_cam = keys([(0, 540, 960, 2.6), (.5, 540, 960, 1.7), (2.48, 540, 960, .55)])
def k5_ui(c, lt, t):
    tag(c, 540, 330, "RODRIGUES: ABOUT 18 KM LONG", cl((lt - .1) / .2), 52, "#ffcf6a")
    if lt > 1.1: outline_text(c, "INDIAN OCEAN", 540, 1150, 70, "#9fd8ff", 9)


# ------------------------------------------------ K6: a stormy night (lightning over the station and the palms)
def k6_body(c, lt, t, v):
    island_bg(c, t, v, ring=False)
    rain_fg(c, t, v, hook=.4)
    c.save(); c.identity_matrix(); c.set_source_rgba(.01, .02, .08, .35); c.paint(); c.restore()
k6_cam = mv((HOUSE + 600, GY - 1150, .44), (HOUSE + 800, GY - 1100, .5), 1.16)
def k6_ui(c, lt, t):
    for T, x, sd in ((.25, 760, 3), (.7, 300, 8)):
        d = lt - T
        if 0 < d < .25: c.set_source_rgba(.85, .9, 1, .5 * (1 - d / .25)); c.paint(); bolt(c, x, -20, 760, sd, 1 - d / .25)

# ------------------------------------------------ K7: then you hear it (close-up, eyes snap sideways)
def k7_body(c, lt, t, v):
    island_bg(c, t, v, house=False, ring=False)
    you(c, t, HX, GY, 1.0, "unsure" if lt < .35 else "shocked", POSE["IDLE"], look=None if lt < .3 else (6000, 2300)); ear_arcs(c, HX, GY, 1.0, lt, cl((lt - .1) / .2))
    rain_fg(c, t, v)
k7_cam = mv((HX, GY - 660, 2.4), (HX + 20, GY - 680, 2.8), .92)

# ------------------------------------------------ K8: BOOM (a puddle jumps)
def k8(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *H_("#1e2230")); g.add_color_stop_rgb(1, *H_("#0e1018")); c.set_source(g); c.paint()
    for i in range(80): c.set_source_rgba(.3, .32, .38, .6); c.save(); c.translate((i * 137) % 1200 - 60, (i * 211) % 2000); c.scale(1, .5); c.arc(0, 0, 14 + i % 5 * 8, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*H_("#2c3e5e")); c.save(); c.translate(540, 1150); c.scale(1, .42); c.arc(0, 0, 470, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.6, .7, .9, .25); c.save(); c.translate(480, 1100); c.scale(1, .3); c.arc(0, 0, 200, 0, 6.3); c.restore(); c.fill()
    for k in range(4):
        r = 60 + 900 * cl((lt - k * .06) / .5); a = 1 - cl((lt - k * .06) / .5)
        c.set_source_rgba(.85, .92, 1, .8 * a); c.set_line_width(8); c.save(); c.translate(540, 1150); c.scale(1, .42); c.new_path(); c.arc(0, 0, r, 0, 6.3); c.restore(); c.stroke()
    for i in range(14):                                                                            # droplets thrown up
        ph = cl((lt - .02) / .45); x = 540 + (i - 6.5) * 50 * (1 + ph); y = 1150 - 500 * ph * (1 - ph) * (1 + (i % 3) * .4) * 2
        c.set_source_rgba(.75, .85, 1, 1 - ph); c.arc(x, y, 12, 0, 6.3); c.fill()
    rain_screen(c, t, .2)
def k8_ui(c, lt, t):
    k = back(cl(lt / .15)); c.save(); c.translate(540, 520); c.scale(k, k); outline_text(c, "BOOM", 0, 0, 200, "#ffcf6a", 18); c.restore()

# ------------------------------------------------ K9: BOOM (birds burst out of the palms)
def k9_body(c, lt, t, v):
    island_bg(c, t, v, house=False, ring=False)
    for i in range(16):
        u = (lt - (i % 4) * .05) / .55
        if 0 < u < 1:
            bx = -500 + (i * 211) % 1200 + 900 * u; by = GY - 1800 - 900 * u - 200 * math.sin(i)
            c.set_source_rgba(.05, .05, .08, 1); c.set_line_width(18); c.set_line_cap(1); f = 36 * math.sin(lt * 40 + i)
            c.move_to(bx - 60, by - f); c.line_to(bx, by); c.line_to(bx + 60, by - f); c.stroke()
    rain_fg(c, t, v, hook=.5)
k9_cam = mv((0, GY - 1500, .5), (40, GY - 1550, .56), .55)
def k9_ui(c, lt, t):
    k = back(cl(lt / .15)); c.save(); c.translate(540, 520); c.rotate(.08); c.scale(k, k); outline_text(c, "BOOM", 0, 0, 220, "#ffcf6a", 18); c.restore()

# ------------------------------------------------ K10: far out at sea (over your shoulder, at the empty horizon)
def k10(c, lt, t):
    night_sea(c, 720, t, w=1500); storm_clouds(c, t, 220, .8)
    for k in range(5):                                                                              # sound rolling in from the horizon
        d = (lt * .9 + k / 5) % 1; rx = 120 + 1500 * d; ry = 40 + 900 * d
        c.set_source_rgba(1, .92, .75, .9 * math.sin(math.pi * d)); c.set_line_width(10 + 30 * d); c.new_path(); c.save(); c.translate(760, 720); c.scale(rx / 100, ry / 100); c.arc(0, 0, 100, .05, math.pi - .05); c.restore(); c.stroke()
    c.set_source_rgb(.08, .08, .1); c.move_to(-200, 2000); c.line_to(-200, 1520); c.curve_to(100, 1460, 280, 1500, 420, 1600); c.curve_to(480, 1700, 500, 1850, 520, 2000); c.close_path(); c.fill()   # your rock, in silhouette
    acting.LIGHT = None; act(c, "man", dict(YOU, top=(.12, .12, .14), pants=(.1, .1, .12), skin=(.1, .1, .12), hair=(.05, .05, .06)), 200, 1505, .38, t, "idle", POSE["IDLE"], 2, view="back")
    rain_screen(c, t, .2)
k10_cam = mv((540, 960, 1.0), (560, 940, 1.08), 1.19)

# ------------------------------------------------ K11: and it's not finished with you (flinch, dutch)
def k11_body(c, lt, t, v):
    island_bg(c, t, v, house=False, ring=False)
    c.save(); c.identity_matrix()
    for k in range(3):
        d = (lt * 1.1 + k * .33) % 1; r = 1800 + 3000 * d
        c.set_source_rgba(1, .9, .75, .6 * (1 - d)); c.set_line_width(40 - 8 * k); c.new_path(); c.arc(1080 + 1800, 900, r, math.pi * .72, math.pi * 1.28); c.stroke()
    c.restore()
    you(c, t, HX, GY, 1.0, "scared", POSE["COWER"], look=(6000, 2300), rot=-.1)
    K.HOOK_K = .6; K.rain(c, t, v)
k11_cam = mv((HX - 20, GY - 600, 1.6, 7), (HX - 20, GY - 620, 1.8, 4), 1.37)
def k11_ui_old(c, lt, t):
    for k in range(3):
        d = (lt * 1.1 + k * .33) % 1; r = 1800 + 3000 * d
        c.set_source_rgba(1, .9, .75, .6 * (1 - d)); c.set_line_width(26 - 6 * k); c.new_path(); c.arc(1080 + 1800, 900, r, math.pi * .72, math.pi * 1.28); c.stroke()

# ------------------------------------------------ K12: the chief of police (at the station door, with a lantern)
def k12_body(c, lt, t, v):
    island_bg(c, t, v, ring=False)
    x, fy = HOUSE + 860, GY + 40
    acting.LIGHT = dict(x=x - 400, shade=.3, rim=(1, .8, .45), rim_a=.6, rim_w=5)
    act(c, "man", CHIEF, x, fy, 1.0, t, "unsure", POSE["WAVE"] if False else POSE["HIPS"], 7, look_at=(6000, 2300))
    acting.LIGHT = None; cap(c, x, fy, 1.0)
    H = hands2.hw("man", CHIEF, x, fy, 1.0, POSE["HIPS"])
    lx, ly = x - 330, fy - 520                                                                      # a lantern on the wall by the door
    glow(c, lx, ly, 380, "#ffcf7a", .6); c.set_source_rgb(*H_("#2a2018")); rr(c, lx - 40, ly - 70, lx + 40, ly + 60, 10); c.fill(); c.set_source_rgb(1, .85, .5); rr(c, lx - 28, ly - 54, lx + 28, ly + 46, 8); c.fill()
    rain_fg(c, t, v)
k12_cam = mv((HOUSE + 760, GY - 640, 1.25), (HOUSE + 800, GY - 600, 1.45), .84)

# ------------------------------------------------ K13: writes down what it sounds like (the logbook)
def k13(c, lt, t):
    c.set_source_rgb(*H_("#4a2e1a")); c.paint()
    c.set_source_rgba(1, .9, .7, .05)
    for k in range(14): c.rectangle(-300, k * 150 + 40, 1700, 5); c.fill()
    glow(c, 860, 300, 700, "#ffcf7a", .45)
    c.save(); c.translate(540, 1000); c.rotate(-.06)
    c.set_source_rgba(0, 0, 0, .35); rr(c, -470, -560, 490, 600, 16); c.fill()
    c.set_source_rgb(*H_("#efe5cc")); rr(c, -480, -580, 480, 580, 16); c.fill()
    c.set_source_rgba(.4, .3, .2, .5); c.set_line_width(4); c.move_to(0, -580); c.line_to(0, 580); c.stroke()
    c.set_source_rgba(.5, .55, .7, .35); c.set_line_width(2)
    for k in range(16): c.move_to(-440, -440 + k * 62); c.line_to(440, -440 + k * 62); c.stroke()
    c.select_font_face("Gelasio", 1, 0); c.set_font_size(46); c.set_source_rgb(.15, .12, .3); c.move_to(40, -470); c.show_text("27th August 1883")
    for k in range(9):                                                                             # older pages of handwriting
        c.set_line_width(4); c.set_source_rgba(.15, .12, .3, .7); c.move_to(-430, -420 + k * 62)
        for x in range(-430, -60, 18): c.line_to(x, -420 + k * 62 - 8 * abs(math.sin(x * .3 + k)))
        c.stroke()
    prog = ez(lt / 1.4); pts = []
    for k in range(5):                                                                             # new lines appearing as he writes
        kk = cl(prog * 5 - k)
        if kk <= 0: break
        x1 = 40 + 400 * kk; c.set_line_width(4); c.set_source_rgba(.15, .12, .3, .9); c.move_to(40, -380 + k * 62)
        for x in np.arange(40, x1, 14): c.line_to(x, -380 + k * 62 - 9 * abs(math.sin(x * .35 + k * 2)))
        c.stroke(); pts = (x1, -380 + k * 62)
    c.restore()
    if pts:                                                                                        # his hand and pen following the writing
        a = -.06; px = 540 + pts[0] * math.cos(a) - pts[1] * math.sin(a); py = 1000 + pts[0] * math.sin(a) + pts[1] * math.cos(a)
        c.save(); c.translate(px, py); c.set_source_rgb(.1, .1, .12); c.set_line_width(10); c.set_line_cap(1); c.move_to(0, 0); c.line_to(60, 150); c.stroke()
        c.set_source_rgb(*CHIEF["skin"]); c.save(); c.translate(80, 190); c.scale(1.2, 1); c.arc(0, 0, 70, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgb(*CHIEF["top"]); c.move_to(60, 230); c.line_to(150, 200); c.line_to(700, 900); c.line_to(400, 1100); c.close_path(); c.fill()
        c.set_source_rgb(*H_("#d9b25a")); c.set_line_width(14); c.move_to(70, 236); c.line_to(156, 206); c.stroke(); c.restore()
k13_cam = mv((540, 960, 1.05), (560, 900, 1.12), 1.49)

# ------------------------------------------------ K14: "the distant roar of heavy guns" (what he imagined)
def k14(c, lt, t):
    night_sea(c, 1050, t)
    storm_clouds(c, t, 300, .8)
    sx = 540 + 60 * lt
    c.save(); c.translate(sx, 1050); c.scale(.9, .9)                                               # a warship far out, firing
    c.set_source_rgb(.08, .09, .12); c.move_to(-420, -20); c.line_to(440, -20); c.line_to(380, 50); c.line_to(-380, 50); c.close_path(); c.fill()
    c.rectangle(-200, -110, 300, 90); c.fill(); c.rectangle(-60, -230, 50, 130); c.fill(); c.rectangle(40, -200, 40, 100); c.fill()
    for k, gx in enumerate((-300, -60, 220)):
        c.set_line_width(14); c.move_to(gx, -50); c.line_to(gx + 120, -80); c.stroke()
        d = (lt * 1.6 - k * .3) % 1
        if d < .3:
            glow(c, gx + 150, -85, 160, "#ffb060", 1 - d / .3); c.set_source_rgba(1, .8, .4, 1 - d / .3); c.arc(gx + 150, -85, 30, 0, 6.3); c.fill()
        c.set_source_rgba(.6, .6, .65, .6 * (1 - d)); c.arc(gx + 150 + 200 * d, -100 - 120 * d, 30 + 80 * d, 0, 6.3); c.fill()
    c.restore()
    rain_screen(c, t, .15)
def k14_ui(c, lt, t):
    c.set_source_rgba(.45, .32, .15, .3); c.paint()
    for i in range(24):                                                                            # thought-cloud edge: it's what it SOUNDED like
        a = i / 24 * 6.283; c.set_source_rgba(.95, .92, .85, .9); c.arc(540 + 620 * math.cos(a), 960 + 1060 * math.sin(a), 150, 0, 6.3); c.fill()
    a = cl(lt / .2); L1, L2 = "\u201clike the distant roar", "of heavy guns\u201d"
    rr(c, 50, 160, 1030, 540, 26); c.set_source_rgba(.97, .93, .82, .97 * a); c.fill()
    c.select_font_face("Gelasio", 1, 1); c.set_font_size(78); c.set_source_rgba(.15, .12, .3, a)
    c.move_to(95, 290); c.show_text(L1); c.move_to(95, 395); c.show_text(L2)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(38); c.set_source_rgba(.35, .3, .25, a); c.move_to(95, 485); c.show_text("James Wallis, chief of police, 1883")
k14_cam = mv((540, 960, 1.0), (540, 960, 1.06), 2.15)

# ------------------------------------------------ K15: you look out at the water (spyglass up)
def k15_body(c, lt, t, v):
    island_bg(c, t, v, house=False, ring=False)
    x, fy, sc = HX + 160, GY + 420, 1.3; po = POSE["SCOPE"]
    you(c, t, x, fy, sc, "idle", po, view="back")
    Hh = hands2.hw("man", YOU, x, fy, sc, po)
    if Hh:                                                                                          # the spyglass runs through both hands, out to sea
        (lx, ly), (rx, ry) = sorted([Hh["L"], Hh["R"]]); ex, ey = x + 40 * sc, fy - 735 * sc
        tx, ty = rx + 260 * sc, ey - 30 * sc
        c.set_source_rgb(*H_("#b8862e")); c.set_line_width(42 * sc); c.set_line_cap(1); c.move_to(ex, ey); c.line_to(tx, ty); c.stroke()
        c.set_source_rgb(*H_("#7a5a1e")); c.set_line_width(54 * sc); c.move_to(tx - 70 * sc, ty + 8 * sc); c.line_to(tx, ty); c.stroke()
        for hx_, hy_ in ((lx, ly), (rx, ry)): c.set_source_rgb(*YOU["skin"]); c.arc(ex + (tx - ex) * ((hx_ - ex) / max(1, tx - ex)), ey + (ty - ey) * ((hx_ - ex) / max(1, tx - ex)), 30 * sc, 0, 6.3); c.fill()
    rain_fg(c, t, v)
k15_cam = mv((HX + 480, GY - 300, 1.05), (HX + 520, GY - 330, 1.15), 1.15)

# ------------------------------------------------ K16: no ship, nothing out there at all (through the spyglass)
def k16(c, lt, t):
    c.save(); c.translate(-260 * lt, 0); night_sea(c, 820, t, w=2500); storm_clouds(c, t, 250, .7); c.restore()
    rain_screen(c, t, .18)
def k16_ui(c, lt, t):
    c.save(); c.rectangle(0, 0, 1080, 1920); c.arc_negative(540, 820, 430, 0, -6.283); c.set_source_rgba(.02, .03, .06, .9); c.fill(); c.restore()
    c.set_source_rgba(.75, .55, .2, 1); c.set_line_width(30); c.new_path(); c.arc(540, 820, 440, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .3); c.set_line_width(3); c.move_to(450, 820); c.line_to(630, 820); c.move_to(540, 730); c.line_to(540, 910); c.stroke()
    c.set_source_rgb(.55, .38, .12); c.move_to(300, 1920); c.line_to(420, 1300); c.line_to(660, 1300); c.line_to(780, 1920); c.close_path(); c.fill()
    for hx_, hy_ in ((380, 1560), (700, 1560)): c.set_source_rgb(*YOU["skin"]); c.save(); c.translate(hx_, hy_); c.scale(1, 1.3); c.arc(0, 0, 90, 0, 6.3); c.restore(); c.fill()
k16_cam = mv((540, 960, 1.0), (540, 960, 1.0), 1.78, drift=0)

# ------------------------------------------------ K17: because that sound left a volcano (rewind on the map)
def k17_body(c, lt, t, v):
    K.board(c, 0.0, v)
    D_ = math.hypot(K.RODR[0] - K.KRAK[0], K.RODR[1] - K.KRAK[1]); r = D_ * (1 - ez(lt / 1.5))
    if r > 100:
        for w, a in ((40, .2), (14, .9)): c.set_source_rgba(.9, .97, 1, a); c.set_line_width(w / v.z); c.new_path(); c.arc(*K.KRAK, r, 0, 6.3); c.stroke()
    K.pin(c, K.RODR, "YOU", 9, v, 0); K.pin(c, K.KRAK, "?", 9, v, 0)
k17_cam = mv((K.RODR[0] + 6000, K.RODR[1] - 3000, .02), (K.KRAK[0] - 3000, K.KRAK[1] + 1000, .03), 1.82)
def k17_ui(c, lt, t):
    a = .5 + .5 * math.sin(lt * 12)
    c.set_source_rgba(1, 1, 1, .9 * a)
    for dx in (0, 70): c.move_to(940 + dx - 60, 300); c.line_to(940 + dx, 260); c.line_to(940 + dx, 340); c.close_path(); c.fill()   # rewind icon

# ------------------------------------------------ K18: called Krakatoa (the eruption, close)
def k18(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, *H_("#1a1010")); g.add_color_stop_rgb(1, *H_("#6a2a14")); c.set_source(g); c.rectangle(-300, -300, 1700, 1700); c.fill()
    g = cairo.LinearGradient(0, 1350, 0, 1950); g.add_color_stop_rgb(0, *H_("#3a2418")); g.add_color_stop_rgb(1, *H_("#120c0a")); c.set_source(g); c.rectangle(-300, 1350, 1700, 700); c.fill()
    volcano(c, 540, 1500, 1.7, t * 1.6)
    for i in range(40): ph = (lt * .8 + i * .025) % 1; c.set_source_rgba(.25, .22, .22, .8); c.arc((i * 151) % 1200 - 60, -100 + 2100 * ph, 8, 0, 6.3); c.fill()   # falling ash
k18_cam = mv((540, 1060, 1.0), (540, 980, 1.25), 1.07)
def k18_ui(c, lt, t): tag(c, 540, 330, "KRAKATOA", cl(lt / .15), 80, "#ff9a6a")

# ------------------------------------------------ K19: four hours ago (the clock spins back)
def k19(c, lt, t):
    c.set_source_rgb(*H_("#14203a")); c.paint(); glow(c, 540, 960, 700, "#2a4a7a", .6)
    c.save(); c.translate(540, 960)
    c.set_source_rgb(*H_("#f4ecd8")); c.arc(0, 0, 400, 0, 6.3); c.fill(); c.set_source_rgb(*H_("#b8862e")); c.set_line_width(30); c.arc(0, 0, 410, 0, 6.3); c.stroke()
    for k in range(12): a = k * math.pi / 6; c.set_source_rgb(.2, .15, .1); c.set_line_width(12 if k % 3 == 0 else 6); c.move_to(340 * math.sin(a), -340 * math.cos(a)); c.line_to(380 * math.sin(a), -380 * math.cos(a)); c.stroke()
    h = 10 + 4 * (1 - ez(lt / .9))                                                                  # 2 p.m. back to 10 a.m.
    am = h / 12 * 2 * math.pi; mm = (h % 1) * 2 * math.pi + (4 - 4 * (1 - ez(lt / .9))) * 2 * math.pi
    c.set_line_cap(1); c.set_source_rgb(.15, .1, .08); c.set_line_width(26); c.move_to(0, 0); c.line_to(200 * math.sin(am), -200 * math.cos(am)); c.stroke()
    c.set_line_width(14); c.move_to(0, 0); c.line_to(320 * math.sin(mm), -320 * math.cos(mm)); c.stroke()
    c.set_source_rgb(.6, .15, .1); c.arc(0, 0, 24, 0, 6.3); c.fill()
    k = cl(lt / .9); c.set_source_rgba(1, .82, .25, .8); c.set_line_width(30); c.new_path(); c.arc_negative(0, 0, 470, -math.pi / 2 + 4 / 12 * 2 * math.pi, -math.pi / 2 + 4 / 12 * 2 * math.pi - k * 4 / 12 * 2 * math.pi); c.stroke()
    c.restore()
k19_cam = mv((540, 960, 1.0), (540, 960, 1.08), 1.16)
def k19_ui(c, lt, t): tag(c, 540, 330, "THE SOUND HAD BEEN TRAVELLING FOR 4 HOURS", cl(lt / .2), 42, "#ffcf6a")

# ------------------------------------------------ K20 / K22: the ship near the volcano
def ship_bg(c, v, t, volc=True):
    c.save(); c.identity_matrix()
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, *H_("#2a1a1a")); g.add_color_stop_rgb(1, *H_("#8a4a2a")); c.set_source(g); c.paint()
    yh = 960 + (K.SHIP[1] + 200 - v.y) * v.z
    if volc: volcano(c, 820, yh + 5, .55 * v.z / .3, t)
    g = cairo.LinearGradient(0, yh, 0, 1920); g.add_color_stop_rgb(0, *H_("#3a4a5e")); g.add_color_stop_rgb(1, *H_("#141c28")); c.set_source(g); c.rectangle(0, yh, 1080, 1920 - yh); c.fill()
    c.set_line_cap(1)
    for i in range(50):
        yy = yh + 20 + (i * 47) % 1000; xx = (i * 389) % 1400 - 200 - (t * 300 + i * 30) % 400; s = .4 + (yy - yh) / 600
        c.set_source_rgba(.8, .85, .95, .3); c.set_line_width(3 + 4 * s); c.move_to(xx, yy); c.curve_to(xx + 40 * s, yy - 14 * s, xx + 100 * s, yy - 14 * s, xx + 150 * s, yy); c.stroke()
    c.restore()
def k20_body(c, lt, t, v):
    ship_bg(c, v, t); K.ship(c, t, v)
    c.save(); c.identity_matrix()
    for i in range(30): ph = (lt * .6 + i * .033) % 1; c.set_source_rgba(.3, .3, .32, .8); c.arc((i * 77) % 1100, -50 + 2000 * ph, 6, 0, 6.3); c.fill()
    c.restore()
k20_cam = mv((K.SHIP[0] + 250, K.SHIP[1] - 950, .42), (K.SHIP[0] + 350, K.SHIP[1] - 900, .48), 1.26)
def k22(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgb(0, *H_("#2a1a1a")); g.add_color_stop_rgb(1, *H_("#8a4a2a")); c.set_source(g); c.rectangle(-300, -300, 1700, 2600); c.fill()
    volcano(c, 860, 1250, .5, t)
    c.set_source_rgb(*H_("#efe8d8")); c.move_to(80, -200); c.line_to(80, 1100); c.line_to(560, 1000); c.close_path(); c.fill()        # sail
    c.set_source_rgb(*H_("#2a2018")); c.rectangle(50, -300, 40, 1800); c.fill()
    c.set_source_rgb(*H_("#5a3a28")); c.rectangle(-300, 1650, 1700, 400); c.fill(); c.set_source_rgb(*H_("#e8dcc0")); c.rectangle(-300, 1640, 1700, 22); c.fill()   # deck rail
    for i in range(30): ph = (lt * .6 + i * .033) % 1; c.set_source_rgba(.3, .3, .32, .8); c.arc((i * 77) % 1100, -50 + 2000 * ph, 7, 0, 6.3); c.fill()
    burst = lt > (31.41 - 30.38)
    act(c, "man", SAILOR, 600, 2250, 1.75, t, "scared" if burst else "shocked", POSE["COWER"] if burst else POSE["CHEEKS"], 21, look_at=(2000, 600))
    hy_ = 2250 - 705 * 1.75; c.set_source_rgb(.96, .96, .96); c.save(); c.translate(600, hy_ - 178); c.scale(1, .45); c.arc(0, 0, 108, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*H_("#2a3a6a")); c.rectangle(600 - 91, hy_ - 168, 182, 20); c.fill()
    if burst:
        a = cl((lt - 1.03) / .1)
        for sd in (-1, 1):
            ex, ey = 600 + sd * 190, hy_ + 10; c.set_source_rgba(.95, .2, .15, a); c.set_line_width(12); c.set_line_cap(1)
            for an in (-.6, 0, .6): b = (0 if sd > 0 else math.pi) + an; c.move_to(ex + 60 * math.cos(b), ey + 60 * math.sin(b)); c.line_to(ex + 140 * math.cos(b), ey + 140 * math.sin(b)); c.stroke()
def k22_ui(c, lt, t):
    K.labels(c, max(t, 30.4))
    d = lt - (31.41 - 30.38)
    if 0 < d < .2: c.set_source_rgba(1, .95, .85, .6 * (1 - d / .2)); c.paint()
    return
    if lt > .9:
        for k, (x, y) in enumerate(((300, 1020), (560, 1000), (850, 1020))):
            a = cl((lt - .9 - k * .08) / .1)
            c.set_source_rgba(1, .3, .2, a); c.set_line_width(9); c.set_line_cap(1)
            for an in (-.6, 0, .6): c.move_to(x + 70 * math.cos(an - 1.57), y + 70 * math.sin(an - 1.57)); c.line_to(x + 120 * math.cos(an - 1.57), y + 120 * math.sin(an - 1.57)); c.stroke()

# ------------------------------------------------ K21 / K23 maps: 64 km, 160 km
def ruler(c, a, b, lab, k, v):
    x = a[0] + (b[0] - a[0]) * k; y = a[1] + (b[1] - a[1]) * k
    c.set_source_rgba(1, .82, .25, 1); c.set_line_width(14 / v.z); c.set_line_cap(1); c.move_to(*a); c.line_to(x, y); c.stroke()
    for p in (a, (x, y)): c.arc(*p, 18 / v.z, 0, 6.3); c.fill()
def k21_body(c, lt, t, v):
    K.board(c, 0.0, v); K.volcano(c, 25.5, v)
    sp = (K.SHIP[0], K.SHIP[1] - 300); ruler(c, K.KRAK, sp, "64 KM", ez(lt / .25), v)
    K.pin(c, sp, "SHIP", 9, v, 0)
    c.save(); c.translate(sp[0], sp[1] + 200); c.scale(.35, .35)
    c.set_source_rgb(*H_("#3a2a20")); c.move_to(-1100, -180); c.line_to(1150, -180); c.line_to(900, 160); c.line_to(-900, 160); c.close_path(); c.fill()
    for mxx in (-450, 450): c.set_source_rgb(*H_("#efe8d8")); c.move_to(mxx + 30, -1650); c.line_to(mxx + 30, -300); c.line_to(mxx + 650, -420); c.close_path(); c.fill()
    c.restore()
k21_cam = mv((K.KRAK[0] - 1500, K.KRAK[1] + 300, .085), (K.KRAK[0] - 1600, K.KRAK[1] + 500, .095), 2.11)
def k21_ui(c, lt, t): tag(c, 540, 330, f"{int(round(64 * ez(lt / .1)))} KM FROM THE VOLCANO", 1.0, 56, "#ffcf6a")

# ------------------------------------------------ K23: a city 160 km away (Batavia, its gasworks)
def k23_body(c, lt, t, v):
    c.save(); c.identity_matrix()
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, *H_("#3a2a3a")); g.add_color_stop_rgb(1, *H_("#d98a5a")); c.set_source(g); c.paint()
    yh = 960 + (K.BATAVIA[1] - v.y) * v.z
    volcano(c, 120, yh - 10, .25, t)
    c.set_source_rgb(*H_("#5a4a3a")); c.rectangle(0, yh, 1080, 1920); c.fill()
    c.restore()
    K.city(c, t, v)
k23_cam = mv((K.BATAVIA[0] - 700, K.BATAVIA[1] - 750, .42), (K.BATAVIA[0] + 900, K.BATAVIA[1] - 650, .5), 2.3)
def k23_ui(c, lt, t): tag(c, 540, 330, "BATAVIA · 160 KM AWAY", cl(lt / .2), 60, "#ffcf6a")

# ------------------------------------------------ K24: measured over 170 decibels (the gauge slams over)
def k24(c, lt, t):
    c.set_source_rgb(*H_("#4a4e56")); c.paint()
    c.set_source_rgb(*H_("#6a6e76")); rr(c, -100, 1300, 1200, 1500, 20); c.fill()                   # a pipe
    c.set_source_rgba(0, 0, 0, .2)
    for x in range(0, 1100, 180): c.rectangle(x, 1300, 18, 200); c.fill()
    c.save(); c.translate(540, 1030); c.scale(.85, .85)
    c.set_source_rgb(*H_("#b8862e")); c.arc(0, 0, 420, 0, 6.3); c.fill(); c.set_source_rgb(*H_("#f4ecd8")); c.arc(0, 0, 370, 0, 6.3); c.fill()
    for k in range(11):
        a = -math.pi * 1.2 + k * math.pi * 1.4 / 10; c.set_source_rgb(.2, .15, .1); c.set_line_width(10); c.move_to(300 * math.cos(a), 300 * math.sin(a)); c.line_to(345 * math.cos(a), 345 * math.sin(a)); c.stroke()
    c.set_source_rgba(.9, .2, .15, .85); c.set_line_width(40); c.new_path(); c.arc(0, 0, 322, math.pi * .2 - .55, math.pi * .2 + .02); c.stroke()
    text(c, "dB", 0, 160, 60, (.2, .15, .1))
    slam = ez(cl((lt - (35.02 - 34.42)) / .25)); jit = .05 * math.sin(lt * 70) * (slam > .9)
    a = -math.pi * 1.2 + (.12 + .88 * slam) * math.pi * 1.4 + jit
    c.set_source_rgb(.75, .1, .08); c.set_line_width(18); c.set_line_cap(1); c.move_to(-60 * math.cos(a), -60 * math.sin(a)); c.line_to(330 * math.cos(a), 330 * math.sin(a)); c.stroke()
    c.set_source_rgb(.2, .15, .1); c.arc(0, 0, 36, 0, 6.3); c.fill()
    c.restore()
k24_cam = mv((540, 960, 1.0), (540, 940, 1.1), 2.53)
def decibels(c, t):
    a = 1.0; card(c, 70, 190, 1010, 560, a)
    k1 = ease((t - 34.5) / .6); k2 = ease((t - 37.0) / .5)
    text(c, "BATAVIA GASWORKS, 160 KM AWAY", 120, 280, 40, (1, .85, .5), "l")
    rr(c, 120, 300, 120 + 830 * k1, 380, 18); c.set_source_rgba(.95, .35, .2, a); c.fill(); outline_text(c, "OVER 170 dB", 540, 455 if False else 365, 56, "#ffffff", 8)
    if k2 > 0:
        text(c, "JACKHAMMER", 120, 450, 40, (.8, .9, 1), "l"); rr(c, 120, 470, 120 + 400 * k2, 530, 16); c.set_source_rgba(.5, .7, .95, a); c.fill()
        outline_text(c, "100 dB", 320, 520, 46, "#ffffff", 7)
def k24_ui(c, lt, t):
    decibels(c, max(t, 34.6))
    stamp(c, 540, 1560, "OFF THE SCALE", cl((lt - .9) / .3), 70, (.85, .15, .12))

# ------------------------------------------------ K25: a jackhammer is about 100
def k25(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1200); g.add_color_stop_rgb(0, *H_("#7fb0e0")); g.add_color_stop_rgb(1, *H_("#dbe8f3")); c.set_source(g); c.paint()
    c.set_source_rgb(*H_("#5a5e66")); c.rectangle(-300, 1500, 1700, 600); c.fill()
    c.set_source_rgb(1, .9, .3)
    for x in range(-200, 1300, 260): c.rectangle(x, 1640, 140, 20); c.fill()
    for k, x in enumerate((140, 940)):                                                             # traffic cones
        c.set_source_rgb(1, .45, .1); c.move_to(x - 60, 1520); c.line_to(x, 1340); c.line_to(x + 60, 1520); c.close_path(); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(x - 34, 1420, 68, 26); c.fill()
    sh = 6 * math.sin(lt * 80); x, fy = 470, 1560
    acting.LIGHT = None
    JP = dict(L=(22, 40, True), R=(22, 40, True)); act(c, "man", WORKER, x + sh * .3, fy, .95, t, "unsure", JP, 31)
    cap(c, x + sh * .3, fy, .95, "#f5c518")
    H = hands2.hw("man", WORKER, x, fy, .95, JP)
    jx = x + sh; jy = (H["L"][1] + H["R"][1]) / 2 if H else fy - 380
    c.set_source_rgb(*H_("#d23a2e")); rr(c, jx - 60, jy + 10, jx + 60, jy + 230, 20); c.fill()
    c.set_source_rgb(.55, .56, .6); c.rectangle(jx - 12, jy + 230, 24, fy - jy - 230); c.fill()
    c.set_source_rgb(.15, .15, .18); c.set_line_width(20); c.set_line_cap(1); c.move_to(jx - 130, jy); c.line_to(jx + 130, jy); c.stroke(); c.set_line_width(14); c.move_to(jx, jy); c.line_to(jx, jy + 20); c.stroke()
    for i in range(14):                                                                            # dust and chips flying
        ph = (lt * 3 + i * .07) % 1; c.set_source_rgba(.55, .55, .58, .8 * (1 - ph)); c.arc(jx + (i - 7) * 30 * ph * 3, fy - 10 - 200 * ph + 300 * ph * ph, 10, 0, 6.3); c.fill()
k25_cam = mv((540, 1060, 1.05), (540, 1080, 1.12), 1.85)
def k25_ui(c, lt, t): decibels(c, max(t, 37.4))

# ------------------------------------------------ K26 / K27: more than fifty places heard it... but it kept going
def k26_body(c, lt, t, v): K.board(c, t, v)
k26_cam = mv((K.KRAK[0] - 21500, K.KRAK[1] + 3500, .0105), (K.KRAK[0] - 22500, K.KRAK[1] + 4000, .0115), 1.91)
def k26_ui(c, lt, t):
    k = back(cl((lt - .3) / .25))
    if k > 0: c.save(); c.translate(540, 330); c.scale(k, k); outline_text(c, "50+ PLACES", 0, 0, 100, "#ffcf6a", 12); c.restore()
def k27(c, lt, t):
    night_sea(c, 820, t, d=.15, w=1500)
    for k in range(3):                                                                              # the band of the wave racing away to the horizon
        d = cl(lt / 1.07 + k * .18); y = 1900 - 1080 * ease(d); w = 1600 * (1 - .8 * ease(d))
        c.set_source_rgba(1, .9, .7, .8 * (1 - d)); c.set_line_width(80 * (1 - .8 * d)); c.set_line_cap(1); c.move_to(540 - w, y); c.curve_to(540 - w / 2, y - 60 * (1 - d), 540 + w / 2, y - 60 * (1 - d), 540 + w, y); c.stroke()
    c.set_source_rgba(1, .82, .25, 1); c.set_line_width(14); c.move_to(540, 1150); c.line_to(540, 900); c.stroke(); c.move_to(500, 930); c.line_to(540, 870); c.line_to(580, 930); c.close_path(); c.fill()
k27_cam = mv((540, 1000, 1.05), (540, 900, .95), 1.07)
def k27_ui(c, lt, t): tag(c, 540, 330, "OUT ACROSS THE WORLD", cl(lt / .2), 60, "#ffcf6a")

# ------------------------------------------------ K28 / K29: around the entire planet, more than three times
CONT = {
 "africa": [(-17, 15), (-16, 24), (-10, 30), (-5, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11), (44, -2), (40, -5), (40, -15), (35, -24), (32, -29), (27, -34), (20, -35), (18, -30), (14, -23), (12, -17), (13, -8), (9, -1), (9, 4), (5, 5), (-8, 5), (-13, 9)],
 "arabia": [(35, 28), (39, 22), (43, 13), (52, 16), (57, 19), (59, 22), (56, 26), (50, 28), (48, 30), (36, 32)],
 "asia": [(36, 32), (48, 30), (56, 26), (62, 25), (67, 24), (72, 20), (74, 15), (77, 8), (80, 13), (80, 16), (87, 21), (92, 22), (94, 17), (98, 16), (100, 13), (99, 9), (101, 3), (104, 1), (104, 10), (106, 9), (109, 12), (109, 20), (115, 22), (120, 25), (122, 31), (120, 38), (125, 40), (130, 43), (140, 50), (145, 60), (120, 72), (80, 74), (60, 70), (40, 66), (30, 60), (28, 45), (36, 37)],
 "australia": [(113, -22), (114, -27), (115, -34), (118, -35), (123, -34), (130, -31), (135, -35), (138, -35), (140, -38), (146, -39), (150, -37), (153, -31), (153, -25), (146, -19), (142, -11), (136, -12), (132, -11), (129, -15), (125, -14), (122, -18), (117, -20)],
 "antarctica": [(lo, -69 + 3 * math.sin(lo / 30)) for lo in range(-180, 181, 15)] + [(180, -90), (-180, -90)],
}
for nm in ("sumatra", "java", "borneo", "madagascar", "srilanka"): CONT[nm] = K.LAND[nm]
def ortho(lon, lat, lon0, lat0, R):
    l, p, l0, p0 = map(math.radians, (lon, lat, lon0, lat0))
    cosc = math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l - l0)
    return R * math.cos(p) * math.sin(l - l0), -R * (math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l - l0)), cosc
def earth(c, t, cx, cy, R, lon0, lat0, wave_r=None):
    glow(c, cx, cy, R * 1.3, "#5aa0ff", .35)
    c.set_source_rgb(*H_("#2a6fb0")); c.arc(cx, cy, R, 0, 6.3); c.fill()
    c.save(); c.arc(cx, cy, R, 0, 6.3); c.clip()
    for nm, pts in CONT.items():
        P = [ortho(lo, la, lon0, lat0, R) for lo, la in pts]
        if all(q[2] < 0 for q in P): continue
        c.move_to(cx + P[0][0] * (1 if P[0][2] >= 0 else 1), cy + P[0][1])
        for x, y, cc in P[1:]:
            if cc < 0: k = R / max(1e-6, math.hypot(x, y)); x, y = x * k, y * k                     # clamp hidden points to the rim
            c.line_to(cx + x, cy + y)
        c.close_path(); c.set_source_rgb(*H_("#f2f6fa" if nm == "antarctica" else "#6fa25a")); c.fill()
    if wave_r is not None:                                                                          # the wave: a ring spreading from Krakatoa over the globe
        p0, l0 = math.radians(-6.1), math.radians(105.4); d = math.radians(wave_r); pts = []
        for i in range(181):
            b = i / 180 * 2 * math.pi
            p = math.asin(math.sin(p0) * math.cos(d) + math.cos(p0) * math.sin(d) * math.cos(b))
            l = l0 + math.atan2(math.sin(b) * math.sin(d) * math.cos(p0), math.cos(d) - math.sin(p0) * math.sin(p))
            pts.append(ortho(math.degrees(l), math.degrees(p), lon0, lat0, R))
        for w, a in ((60, .18), (22, .5), (8, 1.0)):
            c.set_source_rgba(1, .95, .8, a); c.set_line_width(w); c.set_line_cap(1); c.new_path(); pen = False
            for x, y, cc in pts:
                if cc > 0:
                    if pen: c.line_to(cx + x, cy + y)
                    else: c.move_to(cx + x, cy + y); pen = True
                else: pen = False
            c.stroke()
    for lo, la in ((105.4, -6.1),):                                                                 # Krakatoa marker
        x, y, cc = ortho(lo, la, lon0, lat0, R)
        if cc > .1: c.set_source_rgb(*H_("#e84a3a")); c.arc(cx + x, cy + y - 30, 22, 0, 6.3); c.fill(); c.move_to(cx + x - 16, cy + y - 20); c.line_to(cx + x, cy + y); c.line_to(cx + x + 16, cy + y - 20); c.close_path(); c.fill()
    g = cairo.RadialGradient(cx - R * .4, cy - R * .4, R * .1, cx, cy, R); g.add_color_stop_rgba(0, 1, 1, 1, .18); g.add_color_stop_rgba(1, 0, 0, .05, .45); c.set_source(g); c.paint()
    c.restore()
def space(c):
    c.set_source_rgb(*H_("#050814")); c.paint()
    for i in range(140): c.set_source_rgba(1, 1, 1, .6); c.arc((i * 137) % 1200 - 60, (i * 211) % 2100 - 90, 1.5 + i % 3, 0, 6.3); c.fill()
def wave_deg(t):
    p = (t - 41.9) / 1.15
    return 180 * math.sin(math.pi * (p % 1)) if p > 0 else 3.0
def k28(c, lt, t):
    space(c); earth(c, t, 540, 980, 430, 85 + (t - 41.8) * 8, -8, wave_deg(t))
def k29(c, lt, t):
    space(c); earth(c, t, 540, 1000, 520, 85 + (t - 41.8) * 8, -8, wave_deg(t))
    for k in range(3):                                                                              # laps streaking round
        a0 = (t * 2.2 + k * 2.1) % 6.283; c.set_source_rgba(1, .9, .6, .5); c.set_line_width(10); c.new_path(); c.arc(540, 1000, 600 + 30 * k, a0, a0 + 1.2); c.stroke()
k28_cam = mv((540, 960, .95), (540, 960, 1.05), 2.56)
k29_cam = mv((540, 980, 1.0, 6), (540, 980, 1.08, 2), 1.41)
def k28_ui(c, lt, t): K.labels(c, max(t, 42.05))

# ------------------------------------------------ K30 / K31 / K32: for days it keeps sweeping back over your island
def k30(c, lt, t):
    p = (lt * 2.6) % 1; day = math.sin(math.pi * p) ** .5
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, *mix("#081226", "#3f78b8", day)); g.add_color_stop_rgb(1, *mix("#1a2a48", "#b9d4ea", day)); c.set_source(g); c.rectangle(-300, -300, 1700, 2600); c.fill()
    for i in range(60): c.set_source_rgba(1, 1, 1, .8 * (1 - day)); c.arc((i * 211) % 1200 - 60, (i * 97) % 1100, 2, 0, 6.3); c.fill()
    for k in range(6):                                                                              # sun trails: days flying past
        q = (p - k * .03) % 1; sx, sy = -150 + 1400 * q, 1200 - 950 * math.sin(math.pi * q)
        c.set_source_rgba(1, .95, .7, (1 if k == 0 else .15) * day); c.arc(sx, sy, 70, 0, 6.3); c.fill()
    q = (p + .5) % 1; c.set_source_rgba(.95, .95, 1, 1 - day); c.arc(-150 + 1400 * q, 1200 - 950 * math.sin(math.pi * q), 50, 0, 6.3); c.fill()
    night_sea(c, 1300, t, d=day, w=1500) if False else None
    g = cairo.LinearGradient(0, 1300, 0, 1920); g.add_color_stop_rgb(0, *mix("#2a4466", "#3c7fb0", day)); g.add_color_stop_rgb(1, *mix("#101c30", "#1c4a72", day)); c.set_source(g); c.rectangle(-300, 1300, 1700, 900); c.fill()
    c.set_source_rgb(*mix("#141414", "#3f6a34", day)); c.move_to(160, 1320); c.curve_to(300, 1240, 760, 1240, 920, 1320); c.close_path(); c.fill()   # the island
    for px in (380, 640): c.set_source_rgb(*mix("#101010", "#4a3a2a", day)); c.set_line_width(14); c.move_to(px, 1290); c.curve_to(px + 10, 1220, px + 30, 1180, px + 40, 1150); c.stroke()
    for px in (420, 680):
        for k in range(5): an = -2.6 + k * .55; c.set_source_rgb(*mix("#0c1c10", "#2f6a3a", day)); c.set_line_width(10); c.move_to(px, 1150); c.line_to(px + 70 * math.cos(an), 1150 + 70 * math.sin(an) + 30); c.stroke()
k30_cam = mv((540, 960, 1.0), (540, 980, 1.06), .76)
def k30_ui(c, lt, t): K.labels(c, max(t, 45.96))
def k31(c, lt, t):
    rings = []
    for k in range(3):
        d = (lt * .9 + k * .33) % 1; ang = k * 2.1
        cx, cy = 540 + 2400 * math.cos(ang), 960 + 2400 * math.sin(ang)
        rings.append(((cx, cy, 1200 + 2600 * d), math.sin(math.pi * d)))
    isle_top(c, lt, t, d=.8, rings=rings)
k31_cam = mv((540, 960, 1.6), (540, 960, 1.9), 1.99)
def k31_ui(c, lt, t): K.labels(c, max(t, 46.52))
def k32_body(c, lt, t, v):
    island_bg(c, t, v, house=False)
    you(c, t, HX, GY, 1.0, "idle", POSE["SHRUG"], look=None)
k32_cam = mv((HX + 120, GY - 620, 1.3), (HX + 120, GY - 640, 1.45), 1.26)
def k32_ui(c, lt, t): K.labels(c, max(t, 48.52))

# ------------------------------------------------ K33 / K34: but instruments still twitch, every time it passes
def interior(c, dy=1300):
    c.set_source_rgb(*H_("#c9a46a")); c.paint()
    glow(c, 300, 500, 800, "#ffe0a0", .45)
    c.set_source_rgb(*H_("#5a3a22")); c.rectangle(-300, dy, 1700, 60); c.fill(); c.set_source_rgb(*H_("#4a2e1a")); c.rectangle(-300, dy + 60, 1700, 900); c.fill()
def k33(c, lt, t):
    interior(c)
    c.save(); c.translate(540, 1250); c.scale(2.4, 2.4); K.barograph(c, 0, 0, t); c.restore()
k33_cam = mv((560, 900, 1.0), (600, 880, 1.15), 1.36)
def k33_ui(c, lt, t): K.labels(c, max(t, 49.8))
def k34(c, lt, t):
    interior(c, 1700)
    acting.LIGHT = dict(x=300, shade=.3, rim=(1, .8, .45), rim_a=.6, rim_w=5)
    act(c, "man", CHIEF, 300, 2000, .95, t, "shocked" if lt > .4 else "unsure", POSE["POINT_R"], 7, look_at=(560, 1500))
    cap(c, 300, 2000, .95)
    you(c, t, 830, 2020, .95, "shocked" if lt > .45 else "unsure", POSE["CHEEKS"] if lt > .45 else POSE["HIPS"], look=(560, 1500), light=False)
    acting.LIGHT = None
    c.save(); c.translate(565, 1710); c.scale(1.05, 1.05); K.barograph(c, 0, 0, t); c.restore()
k34_cam = mv((560, 1560, 1.25), (570, 1540, 1.35), 1.29)
def k34_ui(c, lt, t): K.labels(c, max(t, 51.13))


# ------------------------------------------------ NEW HOOK (27 Dec): Krakatoa blowing apart, a white shockwave dome tearing out across the sea
SEA_Y = 1260; VX = 540
def blast_tt(t): return t if t < 10 else t - END                                                # loop: the tail before frame 1 runs on into it
def blast_radii(t):
    tt = blast_tt(t); out = [max(60, 520 + 640 * tt)]                                                  # a second blast follows (there were four)
    return [r for r in out if r < 2200]
def blast(c, lt, t):
    RS = blast_radii(t); R = max(RS); SY = 1180
    g = cairo.LinearGradient(0, -400, 0, SY); g.add_color_stop_rgb(0, *H_("#0b0709")); g.add_color_stop_rgb(.55, *H_("#5a1a10")); g.add_color_stop_rgb(1, *H_("#ff8a3a")); c.set_source(g); c.rectangle(-400, -600, 1900, SY + 600); c.fill()
    for i in range(10):                                                                             # clouds, blown back by the blast
        cx_ = (i * 197) % 1500 - 200; cy_ = 300 + (i * 83) % 560; w = 300 + (i * 61) % 220
        d = math.hypot(cx_ - VX, cy_ - SY); push = max(0, R - d + 300)
        if d < R * .95: continue
        ang = math.atan2(cy_ - SY, cx_ - VX); cx_ += math.cos(ang) * push * .25; cy_ += math.sin(ang) * push * .25
        for dx, dy, r in ((-.4, .1, .4), (0, -.05, .55), (.42, .08, .42)): c.set_source_rgba(.36, .24, .22, .95); c.save(); c.translate(cx_ + dx * w, cy_ + dy * w * .4); c.scale(1, .32); c.arc(0, 0, r * w, 0, 6.3); c.restore(); c.fill()
    g = cairo.LinearGradient(0, SY, 0, 1950); g.add_color_stop_rgb(0, *H_("#6a4034")); g.add_color_stop_rgb(1, *H_("#141820")); c.set_source(g); c.rectangle(-400, SY, 1900, 1200); c.fill()
    c.set_line_cap(1)
    for i in range(50):
        yy = SY + 15 + (i * 47) % 650; xx = (i * 389) % 1500 - 200; sw = .4 + (yy - SY) / 400
        if math.hypot(xx - VX, (yy - SY) / .16) < R: continue
        c.set_source_rgba(1, .75, .55, .3); c.set_line_width(3 + 3 * sw); c.move_to(xx, yy); c.curve_to(xx + 40 * sw, yy - 10 * sw, xx + 100 * sw, yy - 10 * sw, xx + 150 * sw, yy); c.stroke()
    for i in range(22):                                                                             # the ash column: solid, boiling, lit from below
        ph = (t * .45 + i * .0455) % 1; yy = SY - 260 - 1500 * ph; rr_ = 170 + 300 * ph; xx = VX + 140 * math.sin(i * 2.3) * ph
        c.set_source_rgb(.13 + .07 * ph, .1 + .06 * ph, .1 + .06 * ph); c.arc(xx, yy, rr_, 0, 6.3); c.fill()
        c.set_source_rgba(0, 0, 0, .35); c.set_line_width(6); c.arc(xx, yy, rr_ * .96, .3, 2.6); c.stroke()
        c.set_source_rgba(1, .42, .1, .4 * (1 - ph)); c.arc(xx, yy + rr_ * .5, rr_ * .6, 0, 6.3); c.fill()
    glow(c, VX, SY - 300, 420, "#ffd27a", 1.0); glow(c, VX, SY - 300, 180, "#ffffff", .9)          # white-hot core
    CONE = [(80, SY + 8), (VX - 150, SY - 310), (VX - 60, SY - 250), (VX + 40, SY - 330), (VX + 150, SY - 290), (1000, SY + 8)]
    c.move_to(*CONE[0])
    for q in CONE[1:]: c.line_to(*q)
    c.close_path(); c.set_source_rgb(*H_("#0e0909")); c.fill()                                      # Krakatoa, black, splitting apart
    c.set_source_rgba(1, .35, .1, .85); c.set_line_width(7); c.move_to(*CONE[0])
    for q in CONE[1:]: c.line_to(*q)
    c.stroke()                                                                                       # lit red from the fire
    c.set_source_rgba(1, .5, .12, .9); c.set_line_width(12)
    for dx, k in ((-60, 0), (70, 1)): c.move_to(VX + dx, SY - 280); c.curve_to(VX + dx - 50 + 30 * k, SY - 180, VX + dx + 30, SY - 100, VX + dx - 20 + 60 * k, SY); c.stroke()   # two lava flows
    c.set_line_cap(1)
    for i in range(36):                                                                             # lava fountains from the summit
        ph = (t * 1.4 + i * .0278) % 1; ang = -math.pi / 2 + (i % 9 - 4) * .13; v0 = 950 + 200 * (i % 3)
        bx = VX - 20 + v0 * ph * math.cos(ang); by = SY - 320 + v0 * ph * math.sin(ang) + 1100 * ph * ph
        bx2 = VX - 20 + v0 * (ph - .03) * math.cos(ang); by2 = SY - 320 + v0 * (ph - .03) * math.sin(ang) + 1100 * (ph - .03) ** 2
        c.set_source_rgba(1, .8 - .4 * ph, .3 - .2 * ph, 1 - ph * .7); c.set_line_width(14 - 6 * ph); c.move_to(bx2, by2); c.line_to(bx, by); c.stroke()
    for i in range(14):                                                                             # rocks hurled out, streaking
        ph = (t * .9 + i * .071) % 1; ang = -math.pi / 2 + (i - 6.5) * .2; d = 1300 * ph
        bx = VX + d * math.cos(ang); by = SY - 320 + d * math.sin(ang) + 1000 * ph * ph
        c.set_source_rgba(.08, .06, .05, .9); c.set_line_width(12); c.move_to(bx - 40 * math.cos(ang), by - 40 * math.sin(ang) + 30 * ph); c.line_to(bx, by); c.stroke()

    for R_ in RS:
        c.save(); c.translate(VX, SY); c.scale(1, .16)                                              # the sea flattened into a wall of spray
        for w, a in ((90, .3), (40, .6), (14, .95)): c.set_source_rgba(1, .95, .88, a); c.set_line_width(w / .16 * .25); c.new_path(); c.arc(0, 0, R_, 0, 6.3); c.stroke()
        c.restore()
        c.save(); c.translate(VX, SY - 30); c.scale(1, .2); c.set_source_rgba(1, .95, .9, .22); c.set_line_width(260); c.new_path(); c.arc(0, 0, R_, 0, 6.3); c.stroke(); c.restore()   # mist
        for i in range(26):                                                                         # ragged jets of spray thrown up
            an = math.pi * (i + .5 + .35 * math.sin(i * 3.7)) / 26; x = VX + R_ * math.cos(an); y = SY + R_ * .16 * math.sin(an)
            h = (50 + 150 * ((i * 37) % 11) / 10) * (.7 + .5 * math.sin(an)); w = 22 + 18 * ((i * 13) % 4); lean = 60 * math.cos(an)
            c.set_source_rgba(1, .96, .9, .5); c.move_to(x - w, y); c.curve_to(x - w * .6, y - h * .6, x + lean - w * .4, y - h, x + lean, y - h); c.curve_to(x + lean + w * .4, y - h, x + w * .6, y - h * .6, x + w, y); c.close_path(); c.fill()
            c.set_source_rgba(1, 1, 1, .45); c.arc(x + lean, y - h, w * .7, 0, 6.3); c.fill()
        c.save(); c.translate(VX, SY)                                                               # THE SHOCKWAVE: one sharp ring, dark air squeezed ahead of it
        c.set_source_rgba(0, 0, 0, .42); c.set_line_width(46); c.new_path(); c.arc(0, 0, R_ + 30, math.pi, 2 * math.pi); c.stroke()
        c.set_source_rgba(1, .97, .9, .35); c.set_line_width(40); c.new_path(); c.arc(0, 0, R_ - 12, math.pi, 2 * math.pi); c.stroke()
        c.set_source_rgba(1, 1, .97, 1); c.set_line_width(18); c.new_path(); c.arc(0, 0, R_, math.pi, 2 * math.pi); c.stroke()
        c.restore()
    hit = cl((R - 200) / 300); wob = .05 * math.sin(t * 7)                                          # a ship up front, knocked over by the wave
    c.save(); c.translate(820, 1420); c.rotate(.42 * hit + wob); c.scale(2.0, 2.0); c.set_source_rgb(.07, .05, .05)
    c.move_to(-90, 0); c.line_to(95, 0); c.line_to(72, 26); c.line_to(-70, 26); c.close_path(); c.fill()
    c.rectangle(-30, -160, 8, 160); c.fill(); c.rectangle(30, -130, 7, 130); c.fill()
    c.set_source_rgb(.85, .78, .66); c.move_to(-22, -150); c.line_to(-22, -20); c.line_to(25, -30); c.close_path(); c.fill(); c.move_to(37, -122); c.line_to(37, -20); c.line_to(80, -28); c.close_path(); c.fill()
    c.restore()
    for i in range(18): ph = (t * 1.6 + i * .0556) % 1; c.set_source_rgba(1, .96, .9, .55 * (1 - ph)); c.arc(820 - 230 + (i * 97) % 460 + 60 * ph, 1450 - 280 * ph - (i * 37) % 90, 14 + 46 * ph, 0, 6.3); c.fill()   # spray bursting over it
    c.set_source_rgb(.06, .05, .06); c.move_to(-100, 2000); c.line_to(-100, 1620); c.curve_to(150, 1580, 300, 1660, 420, 1760); c.curve_to(600, 1720, 800, 1760, 1180, 1700); c.line_to(1180, 2000); c.close_path(); c.fill()   # the near shore
    bend = cl((R - 700) / 300) * .9 + .1 * math.sin(t * 9)                                          # a palm bent flat as the wave reaches it
    c.save(); c.translate(70, 1660); c.rotate(.15 + .5 * bend); c.set_source_rgb(.06, .05, .06); c.set_line_width(26); c.move_to(0, 0); c.curve_to(30, -200, 50, -420, 40, -600); c.stroke()
    for k in range(6):                                                                              # fronds: proper leaves
        an = -1.3 + k * .45 + .6 * bend; ex, ey = 40 + 270 * math.cos(an), -600 + 180 * math.sin(an) + 130; mx, my = 40 + 150 * math.cos(an), -600 + 110 * math.sin(an) - 10
        nx, ny = -(my + 600), mx - 40; nl = max(1, math.hypot(nx, ny)); nx, ny = nx / nl * 62, ny / nl * 62
        c.move_to(40, -600); c.curve_to(mx + nx, my + ny, ex + nx * .3, ey + ny * .3, ex, ey); c.curve_to(ex - nx * .3, ey - ny * .3, mx - nx * .4, my - ny * .4, 40, -600); c.fill()
    c.restore()
def blast_ui(c, lt, t):
    if lt > 1.42: c.set_source_rgba(1, .97, .9, .85 * cl((lt - 1.42) / .27)); c.paint()                # white flash as it reaches you
blast_cam = keys([(0, 540, 1000, 1.18), (.3, 540, 1030, 1.28), (1.69, 540, 1060, 1.4)])

# ------------------------------------------------ the shot list
def S(t0, draw, cam, ui=None, name="", shake=None): return Shot(t0, draw, cam, ui, name, shake=shake)
def hit(T, a=18, w=.2): return lambda lt: a * max(0, 1 - abs(lt - T) / w)
SHOTS = [
    S(0.00, blast, blast_cam, blast_ui, name="hook", shake=lambda lt: 12 + 14 * cl((lt - 1.1) / .5)),
    S(1.69, W_(k2a_cam, k2a_body), k2a_cam, k2a_ui, "people"),
    S(3.19, W_(k2b_cam, k2b_body), k2b_cam, k2b_ui, "4800"),
    S(4.90, W_(k3_cam, k3_body), k3_cam, k3_ui, "you"),
    S(5.97, k4, k4_cam, None, "1883"),
    S(7.32, k5, k5_cam, k5_ui, "island"),
    S(9.80, W_(k6_cam, k6_body), k6_cam, k6_ui, "storm"),
    S(10.96, W_(k7_cam, k7_body), k7_cam, None, "hear"),
    S(11.88, k8, mv((540, 960, 1.0), (540, 960, 1.06), .56), k8_ui, "boom1", shake=hit(.05, 26)),
    S(12.44, W_(k9_cam, k9_body), k9_cam, k9_ui, "boom2", shake=hit(.05, 26)),
    S(12.99, k10, k10_cam, None, "sea"),
    S(14.18, W_(k11_cam, k11_body), k11_cam, None, "notfinished", shake=6),
    S(15.55, W_(k12_cam, k12_body), k12_cam, None, "chief"),
    S(16.39, k13, k13_cam, None, "writes"),
    S(17.88, k14, k14_cam, k14_ui, "guns"),
    S(20.03, W_(k15_cam, k15_body), k15_cam, None, "lookout"),
    S(21.18, k16, k16_cam, k16_ui, "noship"),
    S(22.96, W_(k17_cam, k17_body), k17_cam, k17_ui, "rewind"),
    S(24.78, k18, k18_cam, k18_ui, "krakatoa", shake=10),
    S(25.85, k19, k19_cam, k19_ui, "4hours"),
    S(27.01, W_(k20_cam, k20_body), k20_cam, None, "ship"),
    S(28.27, W_(k21_cam, k21_body), k21_cam, k21_ui, "64km"),
    S(30.38, k22, mv((540, 960, 1.0), (540, 980, 1.08), 1.74), k22_ui, "eardrums", shake=hit(1.03, 22, .35)),
    S(32.12, W_(k23_cam, k23_body), k23_cam, k23_ui, "city"),
    S(34.42, k24, k24_cam, k24_ui, "gauge", shake=hit(.75, 20, .25)),
    S(36.95, k25, k25_cam, k25_ui, "jackhammer", shake=4),
    S(38.80, W_(k26_cam, k26_body), k26_cam, k26_ui, "50places"),
    S(40.71, k27, k27_cam, k27_ui, "keptgoing"),
    S(41.78, k28, k28_cam, k28_ui, "planet"),
    S(44.34, k29, k29_cam, k28_ui, "3times"),
    S(45.75, k30, k30_cam, k30_ui, "days"),
    S(46.51, k31, k31_cam, k31_ui, "sweeping"),
    S(48.50, W_(k32_cam, k32_body), k32_cam, k32_ui, "quiet"),
    S(49.76, k33, k33_cam, k33_ui, "instruments"),
    S(51.12, k34, k34_cam, k34_ui, "passes"),
]
_bc = mv((540, 960, 1.0), (540, 1000, 1.18), .39)
SHOTS.append(S(52.41, blast, _bc, name="because", shake=lambda lt: 12))
PUNCH = (11.9, 12.46, 24.8, 31.41, 35.05)
frame = sl.make(SHOTS, END, K.title, K.caption, 1.69, PUNCH)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = [float(x) for x in a[2:]] or [round(s.t0 + .45, 2) for s in SHOTS]
        sl.sheet(frame, ts, os.environ.get("OUT", "/tmp/kr2.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        Q.CC.render(frame, END, "kr2", "/home/claude/kr2_v.mp4", only)
