"""WatchLumo Short: A Man Fell From Space Faster Than Sound (Liam voice).
One continuous camera: every place change is a whip, tilt, zoom-through or slide. python3 baum.py sheet t1 t2 ... | board | render"""
import sys, os, math, json
os.environ.pop("WARP", None)
sys.path.insert(0, "/home/claude/kit")
import issjump as I
from issjump import (cairo, Art, OLC, H_, glow, arrow, iris, slide, ease, cl, lerp, back, rr, outline_text, POSE, CC, np, cv2, T,
                     P_, space_bg, earth_draw, AMBER, astro, burst, E)
from capk import karaoke

W, H = 1080, 1920
WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/baumgartner/words.json"))]
END = 35.5
TITLE_UNTIL = 2.75


def seg(t, a, b): return ease(cl((t - a) / max(1e-6, b - a)))
def cam(c, fn, t, cx, cy, z, rot=0.0):
    c.save(); c.translate(540, 960); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy); fn(c, t); c.restore()


def counter2(c, x, y, big, small, k, col=AMBER):
    if k <= 0: return
    c.select_font_face("Poppins", 0, 1); size = 96; c.set_font_size(size)
    while c.text_extents(big)[2] > 900 and size > 50: size -= 2; c.set_font_size(size)
    q = back(min(1, k / .4)); c.save(); c.translate(x, y); c.scale(q, q)
    bw = c.text_extents(big)[2]; ss = 68; c.set_font_size(ss); sw = c.text_extents(small)[2]
    while sw > 960 and ss > 50: ss -= 2; c.set_font_size(ss); sw = c.text_extents(small)[2]
    w = min(max(bw, sw, 560) / 2 + 50, 530)
    rr(c, -w, -size * .95, w, size * .2 + 140, 44); c.set_source_rgba(.04, .06, .15, .98); c.fill(); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(4); rr(c, -w, -size * .95, w, size * .2 + 140, 44); c.stroke()
    outline_text(c, big, 0, size * .2 - 10, size, col, 12); outline_text(c, small, 0, size * .2 + 84, ss, "#ffffff", 8); c.restore()


def tag(c, x, y, txt, k, size=56, col="#ffffff", border=False):
    if k <= 0: return
    E.tag(c, x, y, txt, k, size, col)
    if border:
        q = max(.01, I._back(min(1.0, k / .4), 1.6)) if hasattr(I, "_back") else min(1.0, k / .4)
        c.save(); c.translate(x, y); c.scale(q, q); c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt)
        w0, w1, h0, h1, rad = -e[2] / 2 - 26, e[2] / 2 + 26, -size * .8, size * .45, size * .6
        c.new_path(); c.arc(w1 - rad, h0 + rad, rad, -math.pi / 2, 0); c.arc(w1 - rad, h1 - rad, rad, 0, math.pi / 2); c.arc(w0 + rad, h1 - rad, rad, math.pi / 2, math.pi); c.arc(w0 + rad, h0 + rad, rad, math.pi, 1.5 * math.pi); c.close_path()
        c.set_source_rgba(*H_(col), .85); c.set_line_width(4); c.stroke(); c.restore(); c.new_path()


# ------------------------------------------------ pieces
def vista(c, t, limb=1500, er=9000, ecx=540, lon=10.0, stars=True):
    space_bg(c, t) if stars else None
    p = P_(); p.er = er; p.ecx = ecx; p.ecy = limb + er; p.lon = lon + t * .4; p.lat0 = I.lat_for(er)
    earth_draw(c, t, p)


def visor(c, k=1.0):                                                               # you're looking out of a helmet
    if k <= 0: return
    c.save(); c.new_path(); c.rectangle(-50, -50, W + 100, H + 100); c.new_sub_path(); c.save(); c.translate(540, 960); c.scale(1, 1.24); c.arc(0, 0, 740, 0, 2 * math.pi); c.restore()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(.05, .06, .09, .96 * k); c.fill(); c.restore()
    c.save(); c.translate(540, 960); c.scale(1, 1.24); c.set_source_rgba(.85, .88, .95, .9 * k); c.set_line_width(16); c.new_path(); c.arc(0, 0, 740, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .18 * k); c.set_line_width(26); c.new_path(); c.arc(0, 0, 690, 3.6, 4.4); c.stroke(); c.restore()


def capsule(c, t):
    A = Art(c, 7, OLC)
    A.shape(lambda q: rr(q, -320, 180, 250, 1200, 90), H_("#c9ccd4"))
    for y in (380, 620, 900): c.set_source_rgba(.55, .58, .64, .7); c.set_line_width(5); c.new_path(); c.move_to(-300, y); c.line_to(-10, y); c.stroke()
    A.shape(lambda q: rr(q, 4, 452, 266, 1074, 32), H_("#e3e6ec"))
    A.shape(lambda q: rr(q, 20, 470, 250, 1062, 26), H_("#1a1d26"))
    glow(c, 160, 760, 220, "#ffcf7a", .35)
    A.shape(lambda q: rr(q, 90, 1050, 640, 1102, 12), H_("#d8b23a"))
    for i in range(9): c.set_source_rgba(.15, .15, .2, .5); c.new_path(); c.move_to(120 + i * 58, 1056); c.line_to(150 + i * 58, 1056); c.line_to(126 + i * 58, 1096); c.line_to(96 + i * 58, 1096); c.close_path(); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(8); c.new_path(); c.move_to(250, 760); c.line_to(250, 1050); c.stroke()


SUIT_FALL = dict(L=(150, 168, False), R=(150, 168, False), legs="dive")
SUIT_DART = dict(L=(12, 8, False), R=(12, 8, False), legs="kick")
GLOVED = dict(I.ASTRO, gloves=H_("#8a8f9a"))
ORANGE = dict(I.ASTRO, top=H_("#ff9a3c"), top2=H_("#ff9a3c"), gloves=H_("#8a8f9a"))
def fig(c, x, y, sc, rot_deg, t, exp, pose, legs=None, st=None, look=None, fog=0.0):
    astro(c, x, y, sc, math.radians(rot_deg), t, exp, pose, legs=legs, collar=False, st=st or GLOVED, look=look, fog=fog)


def specks(c, t, n=40):                                                            # faint ice specks drifting in the thin air
    for i in range(n):
        ph = (t * (.12 + .05 * (i % 4)) + i / n) % 1; x = (i * 211 + 90 * math.sin(t * .7 + i)) % 1300 - 110; y = 2100 - ph * 2400
        c.set_source_rgba(1, 1, 1, .5 * math.sin(math.pi * ph)); c.new_path(); c.arc(x, y, 2 + (i % 3), 0, 6.3); c.fill()


def big_earth(c, t, limb=1090, er=3300, lon=-104.0):
    p = P_(); p.er = er; p.ecx = 600; p.ecy = limb + er; p.lon = lon + t * .5; p.lat0 = 30
    earth_draw(c, t, p)


TIP0 = 38.0
def figure_path(t):
    """The jumper, from the ledge (t<0 = the loop's run-up) to the dive."""
    if t < 0:
        tip = lerp(6, TIP0, ease(cl((t + .55) / .55)))
        return 470 + 6 * math.sin(t * 2.6), 826, .52, tip, dict(L=(80 + 12 * math.sin(t * 3), 30, False), R=(80 + 12 * math.sin(t * 2.7 + 1), 30, False), legs="kick")
    u = cl((t - .3) / 5.0)
    x = 470 + 270 * ease(cl((t - .1) / .9)) + 100 * u; y = 826 + 1450 * u ** 1.6
    rot = lerp(TIP0, 165, ease(cl(t / 1.3)))
    pose = dict(L=(80, 30, False), R=(80, 30, False), legs="kick") if t < .5 else SUIT_FALL
    return x, y, lerp(.52, .62, u), rot, pose


def jump_world(c, t):
    space_bg(c, t)
    big_earth(c, t)
    capsule(c, t)
    specks(c, t)
    x, y, sc, rot, pose = figure_path(t)
    if t >= 0 and t < 5.4: cone_fx(c, t, x, y, rot)
    fig(c, x, y, sc, rot, t, "scared" if t < .5 else "unsure", pose)


def shock(c, t, x, y, rot, sc, t0):
    k = cl((t - t0) / .2) * (1 - cl((t - t0 - 1.2) / .4))
    if k <= 0: return
    a = math.radians(rot); hx, hy = x + 330 * sc * math.sin(a), y - 330 * sc * math.cos(a)   # just ahead of the helmet
    bx, by = -math.sin(a), math.cos(a)                                                           # backwards, along his body
    for spread, al in ((.38, .22), (.55, .12)):
        px_, py_ = -by, bx
        c.set_source_rgba(1, 1, 1, al * k); c.new_path(); c.move_to(hx, hy)
        c.line_to(hx + 1400 * (bx * math.cos(spread) + px_ * math.sin(spread)), hy + 1400 * (by * math.cos(spread) + py_ * math.sin(spread)))
        c.line_to(hx + 1400 * (bx * math.cos(spread) - px_ * math.sin(spread)), hy + 1400 * (by * math.cos(spread) - py_ * math.sin(spread))); c.close_path(); c.fill()
    for i in range(4):
        ph = ((t - t0) * 1.3 + i * .25) % 1; r = 80 + 620 * ph
        c.set_source_rgba(1, 1, 1, .7 * (1 - ph) * k); c.set_line_width(9 * (1 - ph) + 2); c.new_path(); c.save(); c.translate(hx, hy); c.rotate(a); c.scale(1, .45); c.arc(0, 0, r, 0, 6.3); c.restore(); c.stroke()


def cone_fx(c, t, x, y, rot):
    cone = cl((t - 4.55) / .25)
    if cone <= 0: return
    a_ = math.radians(rot); fx_, fy_ = x - 300 * math.sin(a_) * 0, y                                     # behind him (his feet are up)
    bx, by = x - 260 * math.sin(a_), y + 260 * math.cos(a_)
    hx, hy = x + 330 * math.sin(a_), y - 330 * math.cos(a_)                                             # just past his helmet
    for k_, (spread, al) in enumerate(((.42, .55), (.62, .3))):
        c.set_source_rgba(1, 1, 1, al * cone); c.set_line_width(10 - 4 * k_); c.new_path()
        c.move_to(hx - 1000 * math.sin(spread), hy - 1000 * math.cos(spread)); c.line_to(hx, hy); c.line_to(hx + 1000 * math.sin(spread), hy - 1000 * math.cos(spread)); c.stroke()
    if t < 5.4: burst(c, bx, by - 60, t - 4.67, 1.5)


def jump_cam(c, t):
    x, y, sc, rot, pose = figure_path(t)
    e = ease(cl((t - .25) / .9))
    cam(c, jump_world, t, lerp(450, x + 40, e), lerp(910, y - 120, e), lerp(1.42, 1.12, ease(cl((t - .2) / 2.0))))
    sl = cl((t - 1.0) / .6)
    if sl > 0: I.speedlines(c, t, sl * .8, -math.pi / 2, 26)
    alt(c, t)


def alt(c, t):                                                                     # altimeter: the real height, ticking down
    if t > 5.3 or t < .8: return
    k = cl((t - .8) / .2) * (1 - cl((t - 5.1) / .2))
    h = 38969 - 4.9 * max(0, t - .3) ** 2
    rr(c, 660, 610, 1045, 760, 30); c.set_source_rgba(.04, .06, .15, .85 * k); c.fill()
    outline_text(c, "ALTITUDE", 852, 660, 34, "#9fd0ff", 0); outline_text(c, f"{int(h):,} M", 852, 732, 62, "#ffffff", 0)


def leg(q, x, by, s, flip, lift=0.0):                                                 # your own leg, seen from above: shin, knee, thigh running off the frame
    A = Art(q, 7, OLC)
    A.poly([(x - 64 * s, by + 120 * s), (x + 64 * s, by + 120 * s), (x + 84 * s, by + 610 * s), (x - 84 * s, by + 610 * s)], H_("#e6e8ee"), smooth=False)       # shin
    q.set_source_rgba(.25, .3, .45, .16); q.new_path(); q.move_to(x + 18 * flip * s, by + 120 * s); q.line_to(x + 64 * flip * s, by + 120 * s); q.line_to(x + 84 * flip * s, by + 610 * s); q.line_to(x + 26 * flip * s, by + 610 * s); q.close_path(); q.fill()
    A.poly([(x - 96 * s, by + 640 * s), (x + 96 * s, by + 640 * s), (x + 160 * s, by + 1300 * s), (x - 160 * s, by + 1300 * s)], H_("#eef0f4"), smooth=False)      # thigh, closest to you
    q.set_source_rgba(.25, .3, .45, .16); q.new_path(); q.move_to(x + 30 * flip * s, by + 640 * s); q.line_to(x + 96 * flip * s, by + 640 * s); q.line_to(x + 160 * flip * s, by + 1300 * s); q.line_to(x + 52 * flip * s, by + 1300 * s); q.close_path(); q.fill()
    q.set_source_rgba(.6, .63, .7, 1); q.set_line_width(5)
    for f_ in (.82, 1.0): q.new_path(); q.move_to(x - 120 * s, by + 900 * f_ * s); q.curve_to(x - 40 * s, by + (930 * f_ + 22) * s, x + 40 * s, by + (930 * f_ + 22) * s, x + 120 * s, by + 900 * f_ * s); q.stroke()
    A.ell(x, by + 625 * s, 104 * s, 58 * s, H_("#c9ccd4"))                                                                                                  # knee pad over the joint
    q.set_source_rgba(.6, .63, .7, 1); q.set_line_width(6); q.new_path(); q.move_to(x - 66 * s, by + 420 * s); q.curve_to(x - 20 * s, by + 450 * s, x + 20 * s, by + 450 * s, x + 66 * s, by + 420 * s); q.stroke()
    boot(q, x, by, s, flip)


def cloud_bands(q, tt, y0, y1, n=9, sc=1.0):
    for i in range(n):
        cx_ = (i * 233 + tt * 50) % 1300 - 110; cy_ = y0 + (i * 137) % max(1, (y1 - y0))
        for j in range(3):
            rx = (22 + 16 * ((i + j) % 3)) * sc * (1 + (cy_ - y0) / 700); ry = rx * .32
            q.save(); q.translate(cx_ + (j - 1.5) * rx * .9, cy_ + 8 * math.sin(i + j)); q.rotate(-.12); q.scale(rx, ry)
            q.set_source_rgba(1, 1, 1, .82); q.new_path(); q.arc(0, 0, 1, 0, 6.3); q.restore(); q.fill()


def pov_world(q, tt, lean, step):                                                   # looking straight down past your boots: toes over the edge, the curved Earth right under them
    space_bg(q, tt)
    ze = 1 - .04 * tt                                                                # vertigo: the ground keeps sinking away while you lean in
    q.save(); q.translate(540, 1100); q.scale(ze, ze); q.translate(-540, -1100)
    ER_, LY = 1500, 700
    p = P_(); p.er = ER_; p.ecx = 540; p.ecy = LY + ER_; p.lon = -100 + tt * 2; p.lat0 = 30; earth_draw(q, tt, p)
    for w_, al in ((120, .1), (70, .18), (36, .35), (15, .7), (5, 1.0)): q.set_source_rgba(.45, .8, 1, al); q.set_line_width(w_); q.new_path(); q.arc(540, LY + ER_, ER_ + 10, math.pi * 1.05, math.pi * 1.95); q.stroke()
    q.save(); q.new_path(); q.arc(540, LY + ER_, ER_, 0, 6.3); q.clip()
    cloud_bands(q, tt * .6, 800, 1400, 10, .7)
    px_ = 200 + 60 * tt; py_ = 1180 - 8 * tt                                           # an airliner far, far below
    q.set_source_rgba(1, 1, 1, .7); q.set_line_width(3); q.new_path(); q.move_to(px_ - 260, py_ + 30); q.line_to(px_ - 8, py_ + 1); q.stroke()
    q.save(); q.translate(px_, py_); q.rotate(-.12); q.set_source_rgb(1, 1, 1); q.new_path(); q.move_to(10, 0); q.line_to(-10, -2); q.line_to(-10, 2); q.close_path(); q.fill()
    q.new_path(); q.move_to(0, 0); q.line_to(-5, -8); q.line_to(-3, 0); q.line_to(-5, 8); q.close_path(); q.fill(); q.restore()
    q.restore()
    q.restore()
    q.save(); q.translate(0, 1300 * lean)
    EDGE = 1400
    A0 = Art(q, 7, OLC); A0.shape(lambda r_: rr(r_, -80, 1590, W + 80, 2900, 60), H_("#4a505e"))                 # the capsule's hull below the step
    for k_ in range(9): q.set_source_rgba(.36, .39, .46, 1); q.new_path(); q.arc(60 + k_ * 120, 1650, 9, 0, 6.3); q.fill()
    A = Art(q, 7, OLC); A.shape(lambda r_: rr(r_, 90, EDGE, 990, 1600, 12), H_("#d8b23a"))
    for i in range(14): q.set_source_rgba(.15, .15, .2, .55); q.new_path(); q.move_to(108 + i * 63, EDGE + 4); q.line_to(142 + i * 63, EDGE + 4); q.line_to(114 + i * 63, EDGE + 50); q.line_to(80 + i * 63, EDGE + 50); q.close_path(); q.fill()
    q.set_source_rgba(1, .95, .7, .7); q.set_line_width(4); q.new_path(); q.move_to(100, EDGE + 3); q.line_to(980, EDGE + 3); q.stroke()
    leg(q, 405, 1440 + 6 * math.sin(tt * 3), .95, 1)                                  # toe caps over the striped edge
    leg(q, 680 + 30 * step, 1440 - 300 * step + 6 * math.sin(tt * 3 + 1), .95 * (1 + .14 * step), -1)              # this one already out over the drop
    q.restore()


def glints(c, t):                                                                  # ice glints drifting in the thin air (not rain)
    for i in range(60):
        ph = (t * (.25 + .12 * (i % 4)) + i / 60) % 1; x = (i * 211 + 120 * math.sin(t * .9 + i)) % 1250 - 85; y = 2000 - ph * 2200
        a_ = math.sin(math.pi * ph) * (.5 + .5 * math.sin(t * 6 + i)); r = 2.5 + (i % 3) * 1.5
        c.set_source_rgba(1, 1, 1, .8 * a_); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
        if i % 5 == 0: c.set_line_width(2); c.new_path(); c.move_to(x - 4 * r, y); c.line_to(x + 4 * r, y); c.move_to(x, y - 4 * r); c.line_to(x, y + 4 * r); c.stroke()


def wind_x(c, t):                                                                   # wind tearing across the visor
    c.set_line_cap(1)
    for i in range(26):
        ph = (t * (1.4 + .5 * (i % 3)) + i / 26) % 1; y = (i * 263) % 1500 + 300; x = 1250 - ph * 1500
        c.set_source_rgba(1, 1, 1, .38 * math.sin(math.pi * ph)); c.set_line_width(2 + (i % 3)); c.new_path(); c.move_to(x, y); c.line_to(x + 170 + 60 * (i % 2), y - 26); c.stroke()


def depth(c, k):                                                                    # where you'd land: a target on the ground, 39 km down
    if k <= 0: return
    tx, ty = 540, 1090
    c.set_source_rgba(1, .82, .3, .95 * k); c.set_line_width(7); c.set_dash([22, 14]); c.new_path(); c.move_to(540, 1395); c.line_to(tx, ty + 52); c.stroke(); c.set_dash([])
    for r_, w_ in ((46, 7), (24, 6)): c.new_path(); c.arc(tx, ty, r_, 0, 6.3); c.set_line_width(w_); c.stroke()
    c.new_path(); c.arc(tx, ty, 9, 0, 6.3); c.fill()


def wind(c, t, k=1.0):                                                              # wind tearing up past you, from frame 0
    c.set_line_cap(1)
    for i in range(40):
        ph = (t * (1.6 + .5 * (i % 3)) + i / 40) % 1; x = (i * 263) % 1180 - 50 + 30 * math.sin(i); y = 2050 - ph * 2300
        c.set_source_rgba(1, 1, 1, .42 * math.sin(math.pi * ph) * k); c.set_line_width(2 + (i % 3) * 1.5); c.new_path(); c.move_to(x, y); c.line_to(x - 12, y + 130 + 70 * (i % 2)); c.stroke()


def pov_open(c, t, tl, ox=0.0, oy=0.0, oz=1.0):
    """Frame 1 (tl >= 0) and the loop's run-up (tl < 0): looking down past your boots, already tipping off."""
    pre = ease(cl((tl + .5) / .5))                                                    # the run-up into frame 1's state
    step = lerp(.8, 1.0, ease(cl(tl / .2))) if tl >= 0 else .8 * pre
    lean = (.1 + .9 * ease(cl((tl - .2) / .4))) if tl >= 0 else .1 * pre
    dive = ease(cl((tl - .3) / .4)) if tl >= 0 else 0.0
    z = 1.04 + .16 * max(tl, -.6) + (.3 * ease(cl((tl - .3) / 1.0)) if tl >= 0 else 0.0)
    tumble = (-.28 * ease(cl((tl - .25) / 1.2)) + .1 * math.sin(tl * 2.2) * dive) if tl >= 0 else 0.0
    sh = (10 + 22 * dive)
    shx, shy = sh * math.sin(tl * 23) + 3 * math.sin(tl * 51), sh * math.cos(tl * 19 + 1) + 3 * math.sin(tl * 47)
    dk = (1 - cl((tl - 1.2) / .22)) if tl >= 0 else 1.0
    def fn(q, tt): pov_world(q, tl, lean, step); depth(q, dk)
    cam(c, fn, t, 540 + shx + ox, lerp(960, 840, dive) + shy + oy, z * oz, -.07 + .02 * math.sin(tl * 1.3) + tumble)
    sk = (.4 + .6 * dive) if tl >= 0 else .4 * pre                                    # the world rushing up at you, from frame 1
    c.set_line_cap(1)
    for i in range(70):
        a_ = i * 2.39996; ph = (tl * 2.2 + i / 70) % 1; r0 = 120 + 1000 * ph ** 2; r1 = r0 + 80 + 320 * ph
        c.set_source_rgba(1, 1, 1, .75 * ph * sk); c.set_line_width(3 + 6 * ph); c.new_path(); c.move_to(540 + r0 * math.cos(a_), 960 + r0 * math.sin(a_)); c.line_to(540 + r1 * math.cos(a_), 960 + r1 * math.sin(a_)); c.stroke()
    glints(c, tl)
    E.tag(c, 540, 955, "39 KM DOWN", dk, 84, "#ffcf5a")
    visor(c, 1.0)


def wide_drop(c, t):                                                               # 1.45-2.75: off the capsule, the camera crashing in after you
    jump_scene(c, t, t - .05, 380, 1180, .75, z1=1.4, limb=1200, er=2000, yoff=60, xb=-200)


def mach(c, t):                                                                    # 3.85-5.25: you outrun your own sound (camera rides with you)
    u = cl((t - 3.85) / 1.45)
    S = 520.0; V = 1.25 * S                                                          # Mach 1.25: you move faster than the rings you make
    sc = .8; th = math.radians(124 + 4 * math.sin(t * 3))
    dx, dy = math.sin(th), -math.cos(th)                                              # the way you're moving, head first
    cx_, cy_ = 450 + 10 * math.sin(t * 9), 860 - 40 * u
    ax, ay = cx_ + 434 * sc * dx, cy_ + 434 * sc * dy                                  # tip of the cone, just ahead of your helmet
    space_bg(c, t, drift=V * t * .4)
    p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 2250 + 9000 - 300 * u; p.lon = -96; p.lat0 = I.lat_for(9000); earth_draw(c, t, p)
    for i in range(16):
        te = 3.25 + i * .14
        a_ = t - te
        if a_ <= .04: continue
        r = S * a_; al = .9 * (1 - cl(a_ / 2.4))
        c.set_source_rgba(.62, .86, 1, al); c.set_line_width(9); c.new_path(); c.arc(ax - V * a_ * dx, ay - V * a_ * dy, r, 0, 6.3); c.stroke()
    ca = math.asin(S / V); L_ = 1900; b0 = math.atan2(-dy, -dx)
    c.set_source_rgba(1, .82, .3, .9); c.set_line_width(7); c.set_dash([20, 13])
    for sd in (-1, 1): c.new_path(); c.move_to(ax, ay); c.line_to(ax + L_ * math.cos(b0 + sd * ca), ay + L_ * math.sin(b0 + sd * ca)); c.stroke()
    c.set_dash([])
    I.speedlines(c, t, .5, b0, 18)
    fig(c, cx_, cy_, sc, math.degrees(th), t, "scared", SUIT_FALL)
    counter2(c, 540, 300, "YOU OUTRUN", "YOUR OWN SOUND", cl((t - 3.95) / .2))


def fall3(c, t):                                                                    # 2.85-5.3: pull out - there you are, falling
    u = cl((t - 2.85) / 2.45)
    space_bg(c, t)
    cam(c, lambda q, tt: big_earth(q, tt), t, 600, lerp(1500, 1300, u), lerp(1.0, 1.7, u ** 1.2))
    zi = lerp(1.4, 1.0, ease(cl((t - 2.75) / .4)))
    x, y = 540 + 14 * math.sin(t * 11), 900 + 10 * math.cos(t * 9); rot = 96 + 8 * math.sin(t * 1.7); sc = .82 * zi
    fig(c, x, y, sc, rot, t, "scared", dict(L=(150, 120, False), R=(150, 120, False), legs="kick"))
    I.speedlines(c, t, 1.0, -math.pi / 2, 36)
    k = 0
    if k > 0:
        v = 9.8 * (t - .3) * 3.6
        rr(c, 660, 500, 1045, 650, 30); c.set_source_rgba(.04, .06, .15, .85 * k); c.fill()
        outline_text(c, "SPEED", 852, 550, 34, "#ff9a7a" if v > 1100 else "#9fd0ff", 0); outline_text(c, f"{int(v):,} KM/H", 852, 622, 58, "#ffffff", 0)


def jump_scene(c, t, tl, cx0=450, cy0=910, z0=1.42, zin=None, limb=1090, er=3300, yoff=-120, z1=1.12, xb=0.0):
    space_bg(c, t)
    def fn(q, tt):
        big_earth(q, tt, limb, er); capsule(q, tt); specks(q, tt)
        x, y, sc, rot, pose = figure_path(tl)
        fig(q, x, y, sc, rot, tt, "scared" if tl < .5 else "unsure", pose)
    x, y, sc, rot, pose = figure_path(tl)
    e = ease(cl((tl - .2) / .9))
    zi = 1.0 if zin is None else lerp(3.0, 1.0, ease(cl((t - zin) / .35)))
    cam(c, fn, t, lerp(cx0, x + 40 + xb, e), lerp(cy0, y + yoff, e), lerp(z0, z1, ease(cl((tl - .2) / 2.0))) * zi)
    sl = cl((tl - .9) / .5)
    if sl > 0: I.speedlines(c, t, sl * .8, -math.pi / 2, 26)


def ledge_end(c, t):                                                               # 33.64 -> END: back on the ledge, tipping off again
    tl = t - END
    u = ease(cl((t - 33.7) / (END - 33.7 - .1)))
    pov_open(c, t, tl, 40 * (1 - u), 120 * (1 - u), lerp(1.3, 1.0, u))


# ---- No plane. No rocket.
def no_sign(c, x, y, k, sz=1.0):
    if k <= 0: return
    s = back(min(1, k)) * sz; c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(.92, .16, .16, .92); c.set_line_width(46); c.new_path(); c.arc(0, 0, 360, 0, 6.3); c.stroke()
    c.new_path(); c.move_to(-255, -255); c.line_to(255, 255); c.stroke(); c.restore()


def plane(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-300, -40), (-240, -40), (-290, -190), (-345, -190)], H_("#dfe3ea"), smooth=False)
    A.shape(lambda q: rr(q, -330, -52, 300, 52, 52), H_("#f4f6fa"))
    A.poly([(-20, 10), (100, 10), (-90, 170), (-160, 170)], H_("#c9ced8"), smooth=False)
    for i in range(10): c.set_source_rgb(.25, .45, .75); c.new_path(); c.arc(-200 + i * 42, -14, 10, 0, 6.3); c.fill()
    c.restore()


def rocket(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-70, 140), (-170, 290), (-70, 250)], H_("#e2523f"), smooth=False); A.poly([(70, 140), (170, 290), (70, 250)], H_("#e2523f"), smooth=False)
    A.shape(lambda q: rr(q, -75, -230, 75, 270, 70), H_("#f4f6fa"))
    A.poly([(-75, -200), (0, -360), (75, -200)], H_("#e2523f"), smooth=True)
    c.set_source_rgb(.25, .45, .75); c.new_path(); c.arc(0, -90, 40, 0, 6.3); c.fill(); c.restore()


def no_plane(c, t):                                                                 # you falling, and the plane you DON'T have, crossed out beside you
    def fn(q, tt):
        vista(q, tt, 1500, 9000, 540, -96)
        plane(q, 730 + 40 * (tt - 5.4), 720, .58)
        no_sign(q, 730, 720, cl((tt - 5.5) / .22), .66)
        fig(q, 330 + 10 * math.sin(tt * 7), 860 + 30 * (tt - 5.3), .62, 120 + 150 * (tt - 5.3), tt, "scared", POSE["FLOAT"], legs="kick")
    cam(c, fn, t, 540, 960, 1.0 + .08 * seg(t, 5.3, 6.4), .03 * math.sin(t * 1.5))


def no_rocket(c, t):
    def fn(q, tt):
        vista(q, tt, 1500, 9000, 540, -92)
        rocket(q, 340, 760 - 40 * (tt - 6.4), .8)
        no_sign(q, 340, 740, cl((tt - 6.5) / .22), .72)
        fig(q, 740 + 10 * math.sin(tt * 7), 880 + 30 * (tt - 6.3), .62, 270 + 150 * (tt - 6.3), tt, "scared", POSE["FLOAT"], legs="kick")
    cam(c, fn, t, 540, 960, 1.0 + .08 * seg(t, 6.3, 7.3), -.03 * math.sin(t * 1.5))


# ---- Just you in a pressure suit, above almost all of the air
def ledge_world(c, t):
    big_earth(c, t, 1320, 2600)
    k = cl((t - 9.25) / .3) * (1 - cl((t - 10.9) / .3))                             # the thin layer of air, all below you
    if k > 0:
        c.save(); c.translate(600, 1320 + 2600)
        for w_, al in ((110, .25), (44, .5), (16, .95)): c.set_source_rgba(.5, .8, 1, al * k); c.set_line_width(w_); c.new_path(); c.arc(0, 0, 2600, math.pi * 1.25, math.pi * 1.75); c.stroke()
        c.restore()
    sk = seg(t, 10.85, 11.3)                                                         # a hard white Sun in a black sky
    if sk > 0:
        c.set_source_rgba(1, 1, 1, sk); c.new_path(); c.arc(840, 420, 52, 0, 6.3); c.fill()
        for k_ in range(8): a_ = k_ * .785 + t * .2; c.set_source_rgba(1, 1, 1, .5 * sk); c.set_line_width(5); c.new_path(); c.move_to(840 + 70 * math.cos(a_), 420 + 70 * math.sin(a_)); c.line_to(840 + 112 * math.cos(a_), 420 + 112 * math.sin(a_)); c.stroke()
    capsule(c, t)
    A = Art(c, 7, OLC); A.shape(lambda q: rr(q, 628, 760, 648, 1052, 8), H_("#b8bcc6")); A.ell(638, 756, 16, 16, H_("#d8b23a"))    # the outer handrail
    specks(c, t)
    up = seg(t, 10.9, 11.3)
    gl = 7.95 < t < 8.7 or t > 9.4
    fig(c, 470 + 3 * math.sin(t * 1.3), 826, .52, 2 * math.sin(t * 1.1) + (3 if gl else 0), t, "scared" if gl else "unsure",
        dict(L=(84 + 5 * math.sin(t * 2.3), 26, False), R=(86 + 5 * math.sin(t * 2.1 + 1), 24, False), legs="kick"), look=(560, 2400) if gl else (900, 700), fog=.35 * (.5 + .5 * math.sin(t * 3.4)))


def ledge_cam(c, t):
    space_bg(c, t)
    a = seg(t, 8.86, 9.3); b = seg(t, 10.85, 11.3)
    zA = lerp(1.5, 1.62, seg(t, 7.2, 8.86)); zB = lerp(1.0, 1.1, seg(t, 9.3, 10.85)); zC = lerp(1.6, 1.7, seg(t, 11.3, 12.3))
    cx = lerp(lerp(lerp(420, 500, seg(t, 7.2, 8.86)), lerp(600, 520, seg(t, 9.3, 10.85)), a), 560, b); cy = lerp(lerp(880, 950, a), 840, b)
    cam(c, ledge_world, t, cx, cy, lerp(lerp(zA, zB, a), zC, b), lerp(lerp(-.02, .015, a), .06, b))
    counter2(c, 540, 330, "REWIND: 39 KM UP", "BEFORE THE JUMP", cl((t - 7.12) / .15) * (1 - cl((t - 8.75) / .12)))
    k = cl((t - 9.25) / .3) * (1 - cl((t - 10.6) / .15))
    if k > 0:
        counter2(c, 540, 330, "99% OF THE AIR", "IS BELOW YOU", k)
        arrow(c, 900, 600, 900, lerp(860, 1230, seg(t, 9.3, 10.4)), "#ffffff", k, 26)


def pov_up(c, t):                                                                   # 10.9-12.25: you look straight up - a black sky at midday, a hard white Sun
    u = seg(t, 10.85, 12.3)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .0, .0, .02); g.add_color_stop_rgb(1, .02, .03, .08); c.set_source(g); c.paint()
    for x, y, r, ph in I.STARS:
        yy = (y + 360 * u) % 2000 - 40; c.set_source_rgba(1, 1, 1, .45 + .4 * math.sin(t * 2.3 + ph)); c.new_path(); c.arc(x, yy, r * 1.2, 0, 6.3); c.fill()
    sx, sy = 640 - 40 * u, lerp(760, 600, u)
    gl = cairo.RadialGradient(sx, sy, 40, sx, sy, 520); gl.add_color_stop_rgba(0, 1, 1, 1, .5); gl.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(gl); c.paint()
    c.set_source_rgb(1, 1, 1); c.new_path(); c.arc(sx, sy, 78, 0, 6.3); c.fill()
    for k_ in range(12): a_ = k_ * .5236 + t * .15; L_ = 170 + 60 * (k_ % 2); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(6 - 2 * (k_ % 2)); c.new_path(); c.move_to(sx + 105 * math.cos(a_), sy + 105 * math.sin(a_)); c.line_to(sx + L_ * math.cos(a_), sy + L_ * math.sin(a_)); c.stroke()
    for k_ in range(4):                                                               # lens glints toward you
        f_ = .35 + .2 * k_; gx, gy = lerp(sx, 540, f_ * 1.6), lerp(sy, 1300, f_ * 1.6); c.set_source_rgba(.6, .8, 1, .18); c.new_path(); c.arc(gx, gy, 26 + 14 * k_, 0, 6.3); c.fill()
    for xb in (-340, -110, 110, 340):                                                 # the balloon's lines, running up out of sight
        c.set_source_rgba(.75, .78, .85, .9); c.set_line_width(7); c.new_path(); c.move_to(540 + xb * 2.4, 2100 + 300 * u); c.line_to(540 + xb * .15, -300); c.stroke()
    A = Art(c, 7, OLC); A.shape(lambda q: rr(q, -200, 1560 + 420 * u, W + 200, 2600, 260), H_("#c9ccd4"))   # the capsule's roof edge, dropping away as you look up
    visor(c, 1.0)


def suit_world(c, t):                                                              # you, small and floating, high above a curved Earth
    vista(c, t, 1450, 2600, 540, -100)
    cx, cy, sc = 540 + 16 * math.sin(t * .8), 820 + 14 * math.sin(t * 1.3), .5
    fig(c, cx, cy, sc, 10 + 7 * math.sin(t * 1.1), t, "unsure", dict(L=(85 + 10 * math.sin(t * 2), 135, False), R=(85 + 10 * math.sin(t * 2 + 1), 135, False), legs="float"), look=(cx + 200, 2400))
    k = cl((t - 9.25) / .3)                                                          # how much air is below you
    if k > 0:
        c.save(); c.translate(540, 1450 + 2600)
        for w_, al in ((110, .25), (44, .5), (16, .95)): c.set_source_rgba(.5, .8, 1, al * k); c.set_line_width(w_); c.new_path(); c.arc(0, 0, 2600, math.pi * 1.3, math.pi * 1.7); c.stroke()
        c.restore()


def suit_cam(c, t):
    zin = 3.5 + .35 * seg(t, 7.2, 8.8); zout = .98 + .14 * seg(t, 9.2, 10.9)
    u = seg(t, 8.86, 9.2)
    cam(c, suit_world, t, 540, lerp(735, 960, u) + 80 * seg(t, 9.3, 10.85), lerp(zin, zout, u))
    k = cl((t - 9.25) / .3)
    if k > 0:
        counter2(c, 540, 330, "99% OF THE AIR", "IS BELOW YOU", k)
        arrow(c, 820, 640, 820, lerp(900, 1300, seg(t, 9.3, 10.4)), "#ffffff", k, 26)


# ---- The sky is black (looking up out of your visor)
def sky_black(c, t):
    u = seg(t, 10.95, 12.3)
    space_bg(c, t)
    def fn(q, tt):
        p = P_(); p.er = 2600; p.ecx = 540; p.ecy = 1500 + 2600; p.lon = -96; p.lat0 = 30; earth_draw(q, tt, p)
        for w_, al in ((60, .25), (24, .5), (8, .95)): q.set_source_rgba(.55, .82, 1, al); q.set_line_width(w_); q.new_path(); q.arc(540, 1500 + 2600, 2606, math.pi * 1.3, math.pi * 1.7); q.stroke()
        q.set_source_rgb(1, 1, 1); q.new_path(); q.arc(760, 260, 70, 0, 6.3); q.fill()                # a hard white Sun in a black sky
        for k_ in range(8): a_ = k_ * .785; q.set_source_rgba(1, 1, 1, .5); q.set_line_width(5); q.new_path(); q.move_to(760 + 95 * math.cos(a_), 260 + 95 * math.sin(a_)); q.line_to(760 + 150 * math.cos(a_), 260 + 150 * math.sin(a_)); q.stroke()
    cam(c, fn, t, 540, lerp(1350, 620, u), 1.0, .03 * math.sin(t * .9))
    fig(c, 540 + 20 * math.sin(t * .8), 1000, .55, -4 + 3 * math.sin(t * 1.1), t, "shocked", dict(L=(85 + 10 * math.sin(t * 2), 135, False), R=(85 + 10 * math.sin(t * 2 + 1), 135, False), legs="float"), look=(760, -400))   # you, small under a black sky, looking up


# ---- The Earth curves under your boots (POV looking down)
def boot(c, x, y, s, flip=1):
    c.save(); c.translate(x, y); c.rotate(.12 * flip); c.scale(s * flip, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rr(q, -98, -184, 98, 186, 88), H_("#4a4e58"))                     # chunky suit sole
    A.shape(lambda q: rr(q, -80, -162, 80, 172, 74), H_("#7a7e88"))                     # suit boot
    A.ell(0, -108, 68, 54, H_("#8e939e"))                                               # toe cap
    for k_ in range(2): A.shape(lambda q, k_=k_: rr(q, -84, -6 + k_ * 62, 84, 22 + k_ * 62, 10), H_("#5d626e"))   # straps
    A.shape(lambda q: rr(q, -82, 130, 82, 236, 30), H_("#e6e8ee"))                      # white suit leg
    c.restore()


def pov_down(c, t, zx=1.0):
    def fn(q, tt):
        space_bg(q, tt)
        p = P_(); p.er = 3000; p.ecx = 540; p.ecy = 560 + 3000; p.lon = -100 + tt * 2; p.lat0 = 30; earth_draw(q, tt, p)
        for i in range(9):                                                           # clouds drifting far below
            cx_ = (i * 190 + tt * 60) % 1400 - 160; cy_ = 800 + (i * 137) % 600
            for dx_, r_ in ((-40, 34), (0, 46), (42, 32)): q.set_source_rgba(1, 1, 1, .55); q.new_path(); q.arc(cx_ + dx_, cy_, r_, 0, 6.3); q.fill()
        lean = ease(cl((tt - 14.2) / .22))
        q.save(); q.translate(0, 900 * lean)
        A = Art(q, 7, OLC); A.shape(lambda r_: rr(r_, 150, 1500, 930, 2200, 20), H_("#d8b23a"))
        for i in range(12): q.set_source_rgba(.15, .15, .2, .45); q.new_path(); q.move_to(170 + i * 66, 1506); q.line_to(205 + i * 66, 1506); q.line_to(175 + i * 66, 1560); q.line_to(140 + i * 66, 1560); q.close_path(); q.fill()
        boot(q, 420, 1640 + 8 * math.sin(tt * 3), 1.05, 1); boot(q, 660, 1640 + 8 * math.sin(tt * 3 + 1), 1.05, -1)
        q.restore()
    sw = .025 * math.sin(t * 1.3)
    cam(c, fn, t, lerp(520, 560, seg(t, 12.4, 14.3)), lerp(960, 1000, seg(t, 12.4, 14.3)) if zx == 1 else lerp(1000, 900, cl((zx - 1) / 3)), 1.0 * zx, sw)
    visor(c, 1.0 if zx == 1 else 1 - cl((zx - 1) / 1.5))


# ---- You fall (from above, dropping away toward Earth)
def overhead(c, t):
    space_bg(c, t)
    zi = 1.0
    def fn(q, tt):
        p = P_(); p.er = 1700; p.ecx = 540; p.ecy = 1100; p.lon = -106 + tt * 2; p.lat0 = 33; earth_draw(q, tt, p)
        u = cl((tt - 14.45) / .9)
        fig(q, 540, 900, lerp(1.0, .62, ease(u)), 180 + 25 * math.sin(tt * 3), tt, "scared", POSE["FLOAT"], legs="kick")
    cam(c, fn, t, 540, 960, zi)


# ---- 34 seconds later / you break the sound barrier (side view, plummeting)
def plummet_world(c, t):
    space_bg(c, t)
    p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 1760 + 9000 - 80 * (t - 15.3); p.lon = 70; p.lat0 = I.lat_for(9000); earth_draw(c, t, p)
    for i in range(22):                                                             # air rushing up past you
        ph = (t * 2.2 + i / 22) % 1; x = (i * 233) % 1080; y = 2000 - ph * 2300
        c.set_source_rgba(1, 1, 1, .35); c.set_line_width(4 + (i % 3) * 2); c.new_path(); c.move_to(x, y); c.line_to(x, y - 260); c.stroke()
    boom = cl((t - 17.55) / .3)
    x, y = 540 + 12 * math.sin(t * 13) * (1 - boom), 900
    if False:                                                                       # (old vapour cone)
        for k_ in range(3):
            g = cairo.RadialGradient(x, y - 200, 20, x, y - 400, 700 + 120 * k_); g.add_color_stop_rgba(0, 1, 1, 1, .55 * boom / (1 + k_)); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.new_path(); c.move_to(x, y + 380); c.line_to(x - (420 + 140 * k_), y - 900); c.line_to(x + (420 + 140 * k_), y - 900); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, .8 * boom); c.set_line_width(8)
        for sd in (-1, 1): c.new_path(); c.move_to(x, y + 400); c.line_to(x + sd * 520, y - 950); c.stroke()
    rot = 172 + 10 * math.sin(t * 2.4)
    shock(c, t, x, y, rot, .78, 17.55)
    fig(c, x, y, .78, rot, t, "unsure", SUIT_FALL)


def helmet_close(c, t):
    def fn(q, tt):
        space_bg(q, tt, drift=420 * tt)
        p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 2300 + 9000 - 140 * (tt - 15.3); p.lon = -96; p.lat0 = I.lat_for(9000); earth_draw(q, tt, p)
        for i in range(30):                                                         # air screaming past (behind you)
            ph = (tt * 3.2 + i / 30) % 1; x_ = (i * 233) % 1080; y_ = 2050 - ph * 2400
            q.set_source_rgba(1, 1, 1, .4); q.set_line_width(3 + (i % 3) * 2); q.new_path(); q.move_to(x_, y_); q.line_to(x_, y_ - 300); q.stroke()
        fig(q, 540 + 14 * math.sin(tt * 19), 1560 + 12 * math.cos(tt * 23), 1.75, 14 + 6 * math.sin(tt * 7), tt, "scared", dict(L=(-30, 150, True), R=(-30, 150, True), legs="kick"))
    cam(c, fn, t, 540, 960, lerp(1.0, 1.12, seg(t, 15.4, 16.9)))
    s_ = 34 - int(round(34 * ease(cl((t - 15.4) / 1.3))))
    counter2(c, 540, 330, f"0:{s_:02d}", "UNTIL MACH 1", cl((t - 15.38) / .12))


def vapour_cone(c, t, x, y, rot, sc, t0, dur=1.0):                                   # an opaque white shock cone, behind him
    k = cl((t - t0) / .15) * (1 - cl((t - t0 - dur) / .3))
    if k <= 0: return
    a = math.radians(rot); hx, hy = x + 360 * sc * math.sin(a), y - 360 * sc * math.cos(a)
    L = 760 * sc
    for j, (al, sh) in enumerate(((.45, 1.18), (.92, 1.0))):                         # a bell of vapour wrapping his body, ending in a soft rim
        c.save(); c.translate(hx, hy); c.rotate(a)
        w = L * .48 * sh
        g = cairo.LinearGradient(0, 0, 0, L * sh); g.add_color_stop_rgba(0, .97, .98, 1, al * k); g.add_color_stop_rgba(.8, .93, .96, 1, al * .8 * k); g.add_color_stop_rgba(1, .9, .95, 1, 0)
        c.new_path(); c.move_to(0, -30 * sc); c.curve_to(w * .5, 0, w * .9, L * sh * .55, w, L * sh); c.curve_to(w * .4, L * sh * 1.08, -w * .4, L * sh * 1.08, -w, L * sh); c.curve_to(-w * .9, L * sh * .55, -w * .5, 0, 0, -30 * sc); c.close_path()
        c.set_source(g); c.fill(); c.restore()


def mach_fx(c, t, x, y, rot_deg, sc, t0, S=520.0):                                  # your sound left behind: rings + the Mach cone
    k = cl((t - t0) / .15)
    if k <= 0: return
    th = math.radians(rot_deg); dx, dy = math.sin(th), -math.cos(th); V = 1.25 * S
    ax, ay = x + 434 * sc * dx, y + 434 * sc * dy
    for i in range(14):
        a_ = t - (t0 - .7 + i * .13)
        if a_ <= .04: continue
        c.set_source_rgba(.75, .9, 1, .85 * k * (1 - cl(a_ / 2.4))); c.set_line_width(8); c.new_path(); c.arc(ax - V * a_ * dx, ay - V * a_ * dy, S * a_, 0, 6.3); c.stroke()
    ca = math.asin(S / V); b0 = math.atan2(-dy, -dx)
    for w_, al in ((26, .18), (8, .95)):
        c.set_source_rgba(1, 1, 1, al * k); c.set_line_width(w_)
        for sd in (-1, 1): c.new_path(); c.move_to(ax, ay); c.line_to(ax + 1900 * math.cos(b0 + sd * ca), ay + 1900 * math.sin(b0 + sd * ca)); c.stroke()


def boom_world(c, t):
    space_bg(c, t)
    p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 1700 + 9000; p.lon = -96; p.lat0 = I.lat_for(9000); earth_draw(c, t, p)
    for i in range(22):
        ph = (t * 2.2 + i / 22) % 1; x = (i * 233) % 1300 - 100 + 500 * ph; y = 2000 - ph * 2300
        c.set_source_rgba(1, 1, 1, .35); c.set_line_width(4 + (i % 3) * 2); c.new_path(); c.move_to(x, y); c.line_to(x - 110, y - 260); c.stroke()
    x, y, rot = 600, 960, 140 + 5 * math.sin(t * 3)
    mach_fx(c, t, x, y, rot, .72, 17.5)
    sr = cl((t - 17.55) / .5)                                                        # the shock ring of the boom
    if 0 < sr < 1: c.set_source_rgba(1, 1, 1, .9 * (1 - sr)); c.set_line_width(30 * (1 - sr) + 4); c.new_path(); c.arc(x, y, 80 + 1300 * sr, 0, 6.3); c.stroke()
    fl = cl((t - 17.52) / .04) * (1 - cl((t - 17.6) / .08))
    if fl > 0: c.set_source_rgba(1, 1, 1, .8 * fl); c.paint()
    fig(c, x, y, .72, rot, t, "shocked" if t > 17.55 else "unsure", SUIT_FALL)


def plummet(c, t):
    if t < 16.75: return helmet_close(c, t)
    if t < 16.95: return slide(c, t, helmet_close, plummet, cl((t - 16.75) / .2), W, 0) if False else _plummet(c, t)
    return _plummet(c, t)


def _plummet(c, t):
    shk = 16 * math.exp(-max(0, t - 17.6) * 6) * (t > 17.6)
    cam(c, boom_world, t, 540 + shk * math.sin(t * 71), 960 + shk * math.cos(t * 53), lerp(1.15, 1.0, seg(t, 16.8, 17.5)))
    bk = cl((t - 17.58) / .12) * (1 - cl((t - 18.25) / .15))
    if bk > 0:
        c.save(); c.translate(560, 520); c.rotate(-.1); q_ = back(min(1, bk * 1.3)); c.scale(q_, q_); outline_text(c, "BOOM!", 0, 40, 170, "#ffcf5a", 18); c.restore()


# ---- 1,357 km/h
def dial(c, t):
    space_bg(c, t, drift=-80 * t)
    for i in range(22):
        ph = (t * 2.6 + i / 22) % 1; x = (i * 233) % 1080; y = 2000 - ph * 2300
        c.set_source_rgba(1, 1, 1, .2); c.set_line_width(4); c.new_path(); c.move_to(x, y); c.line_to(x, y - 260); c.stroke()
    cx, cy, R = 540, 850, 450
    zi = lerp(1.3, 1.0, ease(cl((t - 18.4) / .4)))
    c.save(); c.translate(cx, cy); c.scale(zi, zi); c.translate(-cx, -cy)
    A = Art(c, 8, OLC); A.ell(cx, cy, R + 40, R + 40, H_("#121a33"))
    def ang(v): return math.radians(150 + 240 * (v - 400) / 1200)
    for v in range(400, 1601, 100):
        a_ = ang(v); big = v % 500 == 0
        if big: outline_text(c, str(v), cx + (R - 95) * math.cos(a_), cy + (R - 95) * math.sin(a_) + 20, 62, "#ffffff", 6); continue
        c.set_source_rgb(1, 1, 1); c.set_line_width(8 if big else 4); c.new_path(); c.move_to(cx + (R - 10) * math.cos(a_), cy + (R - 10) * math.sin(a_)); c.line_to(cx + (R - (60 if big else 38)) * math.cos(a_), cy + (R - (60 if big else 38)) * math.sin(a_)); c.stroke()
    for v, lab, col in ((900, "JET", "#9fd0ff"), (1100, "SOUND", "#ff6a5a")):
        a_ = ang(v); c.set_source_rgba(*H_(col), 1); c.set_line_width(16); c.new_path(); c.arc(cx, cy, R + 8, a_ - .035, a_ + .035); c.stroke()
        tag(c, cx + (R + 100) * math.cos(a_), cy + (R + 95) * math.sin(a_), lab, cl((t - 18.6) / .2), 58, col)
    v = 1150 + 207 * ease(cl((t - 18.5) / 1.2))
    a_ = ang(v); c.set_source_rgb(1, .82, .3); c.set_line_width(16); c.set_line_cap(1); c.new_path(); c.move_to(cx, cy); c.line_to(cx + (R - 170) * math.cos(a_), cy + (R - 170) * math.sin(a_)); c.stroke()
    c.new_path(); c.arc(cx, cy, 30, 0, 6.3); c.fill()
    outline_text(c, f"{int(v):,}", cx, cy + 200, 130, AMBER, 12); outline_text(c, "KM/H", cx, cy + 275, 52, "#ffffff", 6)
    c.restore()




# ---- with nothing but your body
SWEPT = dict(L=(28, 12, False), R=(28, 12, False), legs="kick")
def body_close(c, t):                                                               # 20.0-21.7: 1,357 km/h - passing an airliner
    def fn(q, tt):
        space_bg(q, tt, drift=300 * tt)
        p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 1950 + 9000; p.lon = -92; p.lat0 = I.lat_for(9000); earth_draw(q, tt, p)
        px_ = 930; py_ = lerp(1250, -250, cl((tt - 19.95) / 1.65) ** 1.3)                   # the airliner drops behind him, up and out of frame
        q.set_source_rgba(1, 1, 1, .6); q.set_line_width(10); q.new_path(); q.move_to(px_ + 150, py_ - 4); q.line_to(px_ + 900, py_ + 30); q.stroke()
        q.save(); q.translate(px_, py_); q.rotate(-.05); q.scale(-.45, .45); plane(q, 0, 0, 1.0); q.restore()
        x, y, rot = 470 + 9 * math.sin(tt * 23), 900 + 9 * math.cos(tt * 19), 172
        mach_fx(q, tt, x, y, rot, .66, 19.95)
        fig(q, x, y, .78, rot, tt, "scared", SWEPT)
    cam(c, fn, t, 540, 960, lerp(1.06, 1.0, seg(t, 20.0, 21.6)))
    k = cl((t - 20.05) / .15) * (1 - cl((t - 21.6) / .12))
    if k > 0: counter2(c, 540, 330, "1,357 KM/H", "JETS FLY AT ~900", k)


def pov_arms(c, t):                                                                  # 21.7-23.2: ...with nothing but your body (your own arms)
    def fn(q, tt):
        space_bg(q, tt)
        p = P_(); p.er = 2600; p.ecx = 540; p.ecy = 520 + 2600; p.lon = -100 + tt * 3; p.lat0 = 30; earth_draw(q, tt, p)
        for w_, al in ((40, .2), (16, .45), (5, .95)): q.set_source_rgba(.55, .82, 1, al); q.set_line_width(w_); q.new_path(); q.arc(540, 520 + 2600, 2606, math.pi * 1.25, math.pi * 1.75); q.stroke()
        for sd in (-1, 1):                                                              # your arms, spread, shaking in the wind
            sh_ = 8 * math.sin(tt * 31 + sd); bx_ = 540 + sd * 560; by_ = 2000
            hx_, hy_ = 540 + sd * 330 + sh_, 1150 + sh_
            A = Art(q, 7, OLC)
            q.save(); a_ = math.atan2(hy_ - by_, hx_ - bx_); L_ = math.hypot(hx_ - bx_, hy_ - by_)
            q.translate(bx_, by_); q.rotate(a_)
            A.shape(lambda r_: rr(r_, 0, -80, L_, 80, 70), H_("#e6e8ee"))
            for k_ in range(3): q.set_source_rgba(.62, .65, .72, 1); q.set_line_width(5); q.new_path(); q.move_to(L_ * (.35 + .18 * k_), -76); q.line_to(L_ * (.35 + .18 * k_) + 14, 76); q.stroke()
            A.shape(lambda r_: rr(r_, L_ - 40, -92, L_ + 10, 92, 30), H_("#b8bcc6"))          # cuff
            for f_ in range(4):                                                         # splayed fingers
                fa = (-.55 + .37 * f_) + .08 * math.sin(tt * 20 + f_); q.save(); q.translate(L_ + 95, 0); q.rotate(fa); A.shape(lambda r_: rr(r_, 0, -20, 120, 20, 20), H_("#7a7e88")); q.restore()
            q.save(); q.translate(L_ + 40, -60 * sd); q.rotate(-.9 * sd); A.shape(lambda r_: rr(r_, 0, -20, 90, 20, 20), H_("#7a7e88")); q.restore()   # thumb
            A.ell(L_ + 70, 0, 85, 70, H_("#7a7e88"))                                    # palm
            q.restore()
    cam(c, fn, t, 540, 960, lerp(1.0, 1.15, seg(t, 21.7, 23.2)), .05 * math.sin(t * 2.2))
    c.set_line_cap(1)
    for i in range(36):                                                             # the air rushing up past you
        a_ = i * 2.39996; ph = (t * 1.7 + i / 36) % 1; r0 = 80 + 1000 * ph ** 2; r1 = r0 + 60 + 240 * ph
        c.set_source_rgba(1, 1, 1, .45 * ph); c.set_line_width(2 + 5 * ph); c.new_path(); c.move_to(540 + r0 * math.cos(a_), 960 + r0 * math.sin(a_)); c.line_to(540 + r1 * math.cos(a_), 960 + r1 * math.sin(a_)); c.stroke()
    visor(c, 1.0)


# ---- And this really happened: the balloon, 2012
def balloon(c, x, y, s, t, full=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    w = lerp(260, 420, full); h = lerp(700, 520, full)                               # tall on the ground, round up high
    c.set_source_rgba(.35, .37, .45, .95); c.set_line_width(6)
    for sd in (-1, -.4, .4, 1): c.new_path(); c.move_to(sd * w * .3, h * .45); c.line_to(0, h * .9); c.stroke()
    g = cairo.LinearGradient(-w, 0, w, 0); g.add_color_stop_rgba(0, .8, .85, .95, .75); g.add_color_stop_rgba(.4, 1, 1, 1, .9); g.add_color_stop_rgba(1, .7, .75, .88, .75)
    c.new_path(); c.move_to(0, -h * .55); c.curve_to(w * 1.1, -h * .5, w * .7, h * .35, 0, h * .5); c.curve_to(-w * .7, h * .35, -w * 1.1, -h * .5, 0, -h * .55); c.close_path()
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*OLC, .8); c.set_line_width(5); c.stroke()
    for k_ in (-.45, 0, .45): c.set_source_rgba(.6, .65, .78, .5); c.set_line_width(3); c.new_path(); c.move_to(0, -h * .55); c.curve_to(w * k_ * 1.2, -h * .2, w * k_, h * .2, 0, h * .5); c.stroke()
    A = Art(c, 6, OLC)
    A.shape(lambda q: rr(q, -85, h * .9 - 20, 85, h * .9 + 140, 70), H_("#c9ccd4"))                                     # the pod
    A.shape(lambda q: rr(q, -36, h * .9 + 20, 36, h * .9 + 124, 14), H_("#141824"))                                      # its open door
    A.shape(lambda q: rr(q, -70, h * .9 + 124, 70, h * .9 + 142, 6), H_("#d8b23a"))                                      # the step
    c.restore()


BZ = [1.0]
def balloon_scene(c, t):                                                            # 23.45-29.2: launch, climb to 39 km, the jump
    up = seg(t, 24.6, 26.4)                                                          # the sky turns from dawn to black
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, lerp(.35, .02, up), lerp(.55, .025, up), lerp(.85, .07, up)); g.add_color_stop_rgb(1, lerp(.98, .05, up), lerp(.7, .08, up), lerp(.55, .18, up))
    c.set_source(g); c.paint()
    if up > 0:
        for x, y, r, ph in I.STARS: c.set_source_rgba(1, 1, 1, (.3 + .5 * (.5 + .5 * math.sin(t * 2.3 + ph))) * up); c.new_path(); c.arc(x, y, r / BZ[0], 0, 6.3); c.fill()
    gy = lerp(1350, 3200, up)                                                        # the desert drops away
    if gy < H + 40:
        c.set_source_rgb(.85, .55, .32); c.rectangle(-2000, gy, W + 4000, H - gy + 3000); c.fill()
        for mx, mw, mh in ((-420, 300, 70), (140, 260, 90), (520, 340, 130), (900, 300, 80), (1450, 320, 100)): c.set_source_rgb(.68, .38, .24); c.new_path(); c.move_to(mx - mw / 2, gy); c.line_to(mx - mw / 3, gy - mh); c.line_to(mx + mw / 3, gy - mh); c.line_to(mx + mw / 2, gy); c.close_path(); c.fill()
    if up > .3:
        p = P_(); p.er = 9000; p.ecx = 540; p.ecy = lerp(2600, 1600, seg(t, 25.4, 26.6)) + 9000; p.lon = 95; p.lat0 = I.lat_for(9000)
        c.push_group(); earth_draw(c, t, p); c.pop_group_to_source(); c.paint_with_alpha(cl((up - .3) / .4))
    wide = seg(t, 27.4, 28.0)
    bx, by = 540, lerp(lerp(560, 470, seg(t, 23.4, 24.6)), 520, up) + 10 * math.sin(t * 1.2)
    bs = .9
    balloon(c, bx, by, bs, t, up)
    cap_y = by + bs * (lerp(820, 520, up) * .9 + 60)
    if 25.4 < t:                                                                     # him on the step... and the drop
        fx, fy, rot = jumper_at(t, bx, cap_y, bs)
        fig(c, fx, fy, .1, rot, t, "scared", dict(L=(80, 30, False), R=(80, 30, False)) if t < 27.75 else SUIT_FALL, legs="kick" if t < 27.75 else None)



def jumper_at(t, bx, cap_y, bs):
    jt = cl((t - 27.75) / 1.4)
    return bx + 54 * bs + 120 * jt, cap_y + 64 * bs + 900 * jt ** 1.8 - 45, lerp(6, 160, ease(cl((t - 27.75) / .6)))


def balloon_cam(c, t):
    up = seg(t, 24.6, 26.4); by = lerp(lerp(560, 470, seg(t, 23.4, 24.6)), 520, up) + 10 * math.sin(t * 1.2); bs = .9
    cap_y = by + bs * (lerp(700, 520, up) * .9 + 60)
    push = ease(cl((t - 25.55) / .8))
    fx, fy, rot = jumper_at(t, 540, cap_y, bs)
    zt = ease(cl((t - 26.92) / .18))
    near = seg(t, 24.85, 26.4)
    bx0, by0, z0 = 540 + 40 * math.sin(t * 1.3) * (1 - near), lerp(by + 600 - 160 * seg(t, 23.45, 24.95), cap_y - 20, near), lerp(lerp(.8, 1.6, seg(t, 23.45, 24.85)), 2.6, near)
    cx, cy = lerp(bx0, fx, push), lerp(by0, fy + 20, push)
    BZ[0] = max(1.0, lerp(z0, 6.8, push) * (1 + .12 * seg(t, 26.7, 27.5)))
    cam(c, balloon_scene, t, cx, cy, BZ[0])
    st = cl((t - 23.5) / .2) * (1 - cl((t - 24.8) / .2))                           # TRUE STORY stamp
    if st > 0:
        c.save(); c.translate(540, 420); c.rotate(-.12); c.scale(back(min(1, st * 1.2)), back(min(1, st * 1.2)))
        c.set_source_rgba(.85, .12, .12, .9 * st); c.set_line_width(12); rr(c, -300, -80, 300, 80, 20); c.stroke()
        outline_text(c, "TRUE STORY", 0, 30, 96, "#e8302a", 0); c.restore()
    counter2(c, 540, 290, "14 OCT 2012", "NEW MEXICO, USA", cl((t - 24.9) / .2) * (1 - cl((t - 26.3) / .12)))
    counter2(c, 540, 255, "39 KM UP", "ABOUT TO STEP OFF", cl((t - 26.45) / .2) * (1 - cl((t - 27.05) / .1)))


# ---- ...and landed safely in the desert
def chute(c, x, y, s, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s)
    c.set_source_rgba(.4, .4, .45, .9); c.set_line_width(3)
    for sd in (-1, -.5, 0, .5, 1): c.new_path(); c.move_to(sd * 300, -300); c.line_to(60 if sd > 0 else -60, 60); c.stroke()
    for i in range(6):
        a0, a1 = math.pi + i * math.pi / 6, math.pi + (i + 1) * math.pi / 6
        c.set_source_rgb(*((.9, .25, .2) if i % 2 == 0 else (.97, .97, .97))); c.new_path(); c.move_to(0, -300); c.arc(0, -300, 320, a0, a1); c.close_path(); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(6); c.new_path(); c.arc(0, -300, 320, math.pi, 2 * math.pi); c.stroke(); c.restore()


def landing(c, t):
    def fn(q, tt):
        g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, .32, .58, .9); g.add_color_stop_rgb(1, .95, .78, .6); q.set_source(g); q.rectangle(-200, -200, W + 400, 1500); q.fill()
        q.set_source_rgb(.85, .55, .32); q.rectangle(-200, 1300, W + 400, 900); q.fill()
        for mx, mw, mh in ((160, 300, 110), (620, 380, 150), (980, 260, 90)): q.set_source_rgb(.7, .4, .26); q.new_path(); q.move_to(mx - mw / 2, 1300); q.line_to(mx - mw / 3, 1300 - mh); q.line_to(mx + mw / 3, 1300 - mh); q.line_to(mx + mw / 2, 1300); q.close_path(); q.fill()
        land = 30.3; u = cl((tt - 29.2) / (land - 29.2)); fy = lerp(1000, 1560, ease(u) if u < 1 else 1)
        x = 560 + 30 * math.sin(tt * 1.5) * (1 - u)
        chute(q, x, fy - 470, .9, 1 - cl((tt - land - .25) / .35))
        if tt < land: fig(q, x, fy - 450 * .55, .55, 3 * math.sin(tt * 2), tt, "unsure", dict(L=(158, 175, False), R=(158, 175, False)), legs="kick")
        else:
            dk = cl((tt - land) / .5)
            for i in range(10): q.set_source_rgba(.85, .7, .5, .55 * (1 - dk)); q.new_path(); q.arc(x - 250 + i * 55, 1560 - 20 * dk - (i % 3) * 25 * dk, 40 + 80 * dk, 0, 6.3); q.fill()
            fig(q, x, 1560 - 450 * .55 + 30 * (1 - dk), .55, 0, tt, "happy", POSE["LAUNCH"] if tt > land + .3 else POSE["FLOAT"], legs="kick")
    cam(c, fn, t, 560, lerp(820, 1250, seg(t, 29.3, 30.4)), lerp(.95, 1.02, seg(t, 29.3, 30.7)))


# ---- Two years later, someone jumped from even higher
def ky_(km): return 2100 - km * 52


def pboot(c, x, y, s, rot=0.0, dark=0.0):                                          # a suit boot in profile, toes to the right, leg rising out of frame
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-78, -140), (44, -140), (52, -1000), (-86, -1000)], H_("#e6e8ee"), smooth=False)                                          # suit leg
    c.set_source_rgba(.25, .3, .45, .16); c.new_path(); c.move_to(10, -140); c.line_to(44, -140); c.line_to(52, -1000); c.line_to(14, -1000); c.close_path(); c.fill()
    c.set_source_rgba(.6, .63, .7, 1); c.set_line_width(5)
    for yy in (-420, -470): c.new_path(); c.move_to(-82, yy); c.curve_to(-30, yy + 18, 10, yy + 18, 48, yy); c.stroke()
    A.poly([(-112, -14), (-106, -170), (34, -170), (74, -112), (152, -66), (164, -14)], H_("#7a7e88"), smooth=False)                   # boot
    A.shape(lambda q: rr(q, -124, -20, 176, 18, 14), H_("#3a3e48"))                                                                    # sole
    A.ell(124, -48, 46, 30, H_("#8e939e"))                                                                                             # toe cap
    for xx in (-60, 0): A.poly([(xx - 10, -170), (xx + 26, -170), (xx + 34, -16), (xx - 2, -16)], H_("#5d626e"), smooth=False)          # straps
    if dark > 0: c.set_source_rgba(0, .02, .08, dark); c.rectangle(-140, -1010, 330, 1030); c.fill()
    c.restore()


def boots_side(c, t):                                                               # 12.31-14.42: low side view - your boots on the edge, the Earth curving away below
    def fn(q, tt):
        space_bg(q, tt)
        p = P_(); p.er = 1050; p.ecx = 620; p.ecy = 1270 + 1050; p.lon = -100 + tt * 1.5; p.lat0 = 30; earth_draw(q, tt, p)
        for w_, al in ((54, .2), (22, .45), (7, .95)): q.set_source_rgba(.55, .82, 1, al); q.set_line_width(w_); q.new_path(); q.arc(620, 1270 + 1050, 1056, math.pi * 1.04, math.pi * 1.96); q.stroke()
        A = Art(q, 7, OLC); A.shape(lambda r_: rr(r_, -500, 150, 40, 2400, 40), H_("#c9ccd4"))                                             # the capsule wall
        for yy in range(260, 2300, 170): q.set_source_rgba(.5, .53, .6, 1); q.new_path(); q.arc(-10, yy, 8, 0, 6.3); q.fill()
        A.shape(lambda r_: rr(r_, -120, 1000, 545, 1082, 10), H_("#d8b23a"))                                                             # the step, sticking out of the door
        for i in range(10): q.set_source_rgba(.15, .15, .2, .5); q.new_path(); q.move_to(-90 + i * 62, 1012); q.line_to(-60 + i * 62, 1012); q.line_to(-82 + i * 62, 1072); q.line_to(-112 + i * 62, 1072); q.close_path(); q.fill()
        q.set_source_rgba(1, .95, .7, .5); q.set_line_width(4); q.new_path(); q.move_to(-110, 1003); q.line_to(541, 1003); q.stroke()
        b = 4 * math.sin(tt * 3)
        s1 = ease(cl((tt - 13.95) / .22)); d1 = cl((tt - 14.17) / .25) ** 2                # near foot steps out over the void...
        s2 = ease(cl((tt - 14.05) / .22)); d2 = cl((tt - 14.25) / .25) ** 2                # ...and the other follows
        pboot(q, 250 + 230 * s2 + 60 * d2, 998 + b - 50 * math.sin(math.pi * s2) + 1300 * d2, .95, .12 * s2 + .3 * d2, .3)
        pboot(q, 415 + 190 * s1 + 60 * d1, 1000 - b - 60 * math.sin(math.pi * s1) + 1300 * d1, 1.02, .12 * s1 + .3 * d1)
    u = seg(t, 12.3, 14.3)
    cam(c, fn, t, lerp(430, 470, u), lerp(1080, 1010, u) + 260 * ease(cl((t - 14.15) / .3)), lerp(.92, 1.04, u), lerp(.06, -.03, u))


def did_this(c, t):                                                                  # 27.45-29.2: exactly this
    jump_scene(c, t, t - 27.85, 300, 880, .95, yoff=180, z1=1.05, xb=-160)


def hy_(km): return 1520 - (km - 36) * 150


def heights(c, t):
    def fn(q, tt):
        g = cairo.LinearGradient(0, -600, 0, H); g.add_color_stop_rgb(0, .01, .015, .05); g.add_color_stop_rgb(1, .05, .1, .25); q.set_source(g); q.rectangle(-300, -900, W + 600, H + 1200); q.fill()
        for x, y, r, ph in I.STARS: q.set_source_rgba(1, 1, 1, .5); q.new_path(); q.arc(x, y, r, 0, 6.3); q.fill(); q.new_path(); q.arc(x, y - 1900, r, 0, 6.3); q.fill()
        p = P_(); p.er = 2600; p.ecx = 540; p.ecy = 1700 + 2600; p.lon = -100; p.lat0 = 30; earth_draw(q, tt, p)
        for w_, al in ((50, .25), (20, .5), (7, .95)): q.set_source_rgba(.55, .82, 1, al); q.set_line_width(w_); q.new_path(); q.arc(540, 1700 + 2600, 2606, math.pi * 1.3, math.pi * 1.7); q.stroke()
        sc = .78; y1, y2 = 1290, 1290 - 2.4 * 160
        for (x0, x1, y, col, t0) in ((60, 420, y1, "#ffffff", 30.9), (560, 980, y2, "#ffb347", 31.2)):
            k = cl((tt - t0) / .3)
            if k > 0: q.set_source_rgba(*H_(col), .9 * k); q.set_line_width(8); q.set_dash([20, 14]); q.new_path(); q.move_to(x0, y); q.line_to(x0 + (x1 - x0) * k, y); q.stroke(); q.set_dash([])
        k1 = back(cl((tt - 30.95) / .35))
        if k1 > 0: fig(q, 210, y1 - 450 * sc * k1, sc * k1, 0, tt, "shocked" if tt > 31.4 else "unsure", POSE["ONE_UP"] if tt > 31.4 else POSE["HIPS"], look=(720, y2 - 400) if tt > 31.4 else None, legs="kick")
        if tt > 31.2:
            u2 = ease(cl((tt - 31.2) / .6)); jt = cl((tt - 32.95) / .6)
            yy = lerp(y1 + 600, y2, u2) - 80 * math.sin(math.pi * min(1, jt * 1.4)) * (jt < .72) + 700 * max(0, jt - .5) ** 2
            if u2 < 1: q.save(); q.rectangle(-300, -900, W + 600, y2 + 900); q.clip()
            fig(q, 720 + 30 * jt, yy - 450 * sc, sc, 50 * ease(cl((jt - .3) / .7)), tt, "happy" if jt < .3 else "scared", POSE["LAUNCH"], legs="kick", st=ORANGE)
            if u2 < 1: q.restore()
        tag(q, 275, y1 - 884 * sc - 120, "2012: 39 KM", cl((tt - 31.0) / .25), 70, "#ffffff", True)
        tag(q, 760, y2 + 95, "2014: 41.4 KM", cl((tt - 32.45) / .2), 70, "#ffb347", True)
        ka = cl((tt - 32.3) / .3)
        if ka > 0: arrow(q, 460, y1 - 30, 460, y2 + 30, "#ffcf5a", ka, 16); tag(q, 460, (y1 + y2) / 2 + 20, "+2.4 KM", back(ka), 76, "#ffcf5a", True)
    cam(c, fn, t, lerp(560, 540, seg(t, 30.9, 33.5)), lerp(1010, 900, seg(t, 31.9, 33.4)), lerp(1.0, 1.06, seg(t, 30.9, 33.5)))


# ---- timeline
def world(c, t):
    if t < 1.45: pov_open(c, t, t)
    elif t < 1.65: slide(c, t, lambda q, tt: pov_open(q, tt, tt), wide_drop, cl((t - 1.45) / .2), 0, H)
    elif t < 2.75: wide_drop(c, t)
    elif t < 2.95: slide(c, t, wide_drop, fall3, cl((t - 2.75) / .2), W, 0)
    elif t < 3.85: fall3(c, t)
    elif t < 4.05: slide(c, t, fall3, mach, cl((t - 3.85) / .2), W, 0)
    elif t < 5.25: mach(c, t)
    elif t < 5.45: slide(c, t, mach, no_plane, cl((t - 5.25) / .2), W, 0)
    elif t < 6.25: no_plane(c, t)
    elif t < 6.45: slide(c, t, no_plane, no_rocket, cl((t - 6.25) / .2), W, 0)
    elif t < 7.0: no_rocket(c, t)
    elif t < 7.2: slide(c, t, no_rocket, ledge_cam, cl((t - 7.0) / .2), 0, -H)
    elif t < 10.85: ledge_cam(c, t)
    elif t < 11.05: slide(c, t, ledge_cam, pov_up, cl((t - 10.85) / .2), 0, -H)
    elif t < 12.25: pov_up(c, t)
    elif t < 12.45: slide(c, t, pov_up, boots_side, cl((t - 12.25) / .2), -W, 0)
    elif t < 14.42: boots_side(c, t)
    elif t < 14.62: slide(c, t, boots_side, overhead, cl((t - 14.42) / .2), 0, H)
    elif t < 15.3: overhead(c, t)
    elif t < 15.5: slide(c, t, overhead, helmet_close, cl((t - 15.3) / .2), W, 0)
    elif t < 16.75: helmet_close(c, t)
    elif t < 16.95: slide(c, t, helmet_close, _plummet, cl((t - 16.75) / .2), W, 0)
    elif t < 18.4: _plummet(c, t)
    elif t < 18.6: I.mixs(c, t, _plummet, dial, cl((t - 18.4) / .2))
    elif t < 19.9: dial(c, t)
    elif t < 20.1: slide(c, t, dial, body_close, cl((t - 19.9) / .2), W, 0)
    elif t < 21.6: body_close(c, t)
    elif t < 21.8: slide(c, t, body_close, pov_arms, cl((t - 21.6) / .2), W, 0)
    elif t < 23.2: pov_arms(c, t)
    elif t < 23.45: slide(c, t, pov_arms, balloon_cam, cl((t - 23.2) / .25), 0, H)
    elif t < 27.3: balloon_cam(c, t)
    elif t < 27.5: slide(c, t, balloon_cam, did_this, cl((t - 27.3) / .2), W, 0)
    elif t < 29.15: did_this(c, t)
    elif t < 29.35: slide(c, t, did_this, landing, cl((t - 29.15) / .2), 0, H)
    elif t < 30.85: landing(c, t)
    elif t < 31.05: slide(c, t, landing, heights, cl((t - 30.85) / .2), W, 0)
    elif t < 33.55: heights(c, t)
    elif t < 33.75: slide(c, t, heights, ledge_end, cl((t - 33.55) / .2), W, 0)
    else: ledge_end(c, t)


def title(c):
    rr(c, 60, 180, 1020, 420, 40); c.set_source_rgba(.04, .06, .15, .97); c.fill()
    outline_text(c, "YOU FALL FASTER", 540, 285, 88, "#ffffff", 12)
    outline_text(c, "THAN SOUND", 540, 395, 104, AMBER, 14)


CAP = [(0, 4), (5, 8), (9, 10), (11, 12), (13, 16), (17, 18), (19, 20), (21, 22), (23, 26), (27, 29), (30, 32), (33, 36), (37, 39), (40, 42), (43, 44), (45, 48), (49, 53),
       (54, 55), (56, 58), (59, 61), (62, 66), (67, 70), (71, 73), (74, 76), (77, 78), (79, 81), (82, 84), (85, 87), (88, 90), (91, 93), (94, 95), (96, 99), (100, 100)]
NOCAP = [(2.7, 2.88)]
def caption(c, t):
    if any(a <= t < b for a, b in NOCAP) or t > 35.25: return
    return karaoke(c, t, WORDS, CAP, END, y=780 if t > 33.6 else 1390, maxw=820, keys=True, edge=(1, 1, 1, .28))


BLUR_Z = [(18.37, 18.63)]
BLUR_H = [(2.75, 2.95), (27.3, 27.5), (12.25, 12.45), (3.85, 4.05), (16.75, 16.95), (5.25, 5.45), (6.25, 6.45), (15.3, 15.5), (19.9, 20.1), (21.6, 21.8), (30.85, 31.05), (33.55, 33.75)]
BLUR_V = [(14.42, 14.62), (1.45, 1.65), (7.0, 7.2), (10.85, 11.05), (23.2, 23.45), (29.15, 29.35)]
def frame(i):
    t = i / CC.FPS
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1)
    world(c, t)
    tk = (1 - cl((t - 2.55) / .22)) if t < TITLE_UNTIL else cl((t - 35.15) / .2)
    if tk > 0: c.save(); c.translate(0, -60 * (1 - tk) if t < TITLE_UNTIL else 0); c.push_group(); title(c); c.pop_group_to_source(); c.paint_with_alpha(tk); c.restore()
    s.flush(); img = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    for a, b in BLUR_H:
        if a < t < b: k = math.sin(math.pi * (t - a) / (b - a)); img = cv2.blur(img, (int(1 + 70 * k) | 1, 1))
    for a, b in BLUR_V:
        if a < t < b: k = math.sin(math.pi * (t - a) / (b - a)); img = cv2.blur(img, (1, int(1 + 34 * k) | 1))
    for a, b in BLUR_Z:
        if a < t < b: k = int(1 + 18 * math.sin(math.pi * (t - a) / (b - a))) | 1; img = cv2.GaussianBlur(img, (k, k), 0)
    img = np.ascontiguousarray(T.cinematic(np.ascontiguousarray(img), .18))
    if TITLE_UNTIL <= t:
        s2 = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2); caption(c2, t); s2.flush()
    return img


BOARD = [(0.6, "You step off a ledge 39 km up..."), (3.6, "...and fall faster than sound."), (5.8, "No plane."), (6.8, "No rocket."), (8.0, "Just you in a pressure suit,"),
         (9.9, "above almost all of the air."), (11.6, "The sky is black."), (13.3, "The Earth curves under your boots."), (14.9, "You fall."), (16.2, "34 seconds later,"),
         (17.9, "you break the sound barrier."), (20.5, "1,357 km/h..."), (22.3, "with nothing but your body."), (24.0, "And this really happened."), (26.0, "In 2012, a skydiver named Felix Baumgartner"),
         (28.4, "did exactly this..."), (30.5, "and landed safely in the desert."), (32.3, "Two years later, someone jumped from even higher."), (34.3, "Would you step off?"), (35.47, "(loop = frame 1)")]

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(round(float(x) * CC.FPS)))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/bm.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "board":
        import bodyswap as B; B.make_board(BOARD, frame, os.environ.get("OUT", "/tmp/bmboard.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "baum", "/home/claude/baum_v.mp4", only)
