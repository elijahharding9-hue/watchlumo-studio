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
    w = max(c.text_extents(big)[2], 560) / 2 + 60
    rr(c, -w, -size * .95, w, size * .2 + 120, 44); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, big, 0, size * .2 - 10, size, col, 12); outline_text(c, small, 0, size * .2 + 72, 54, "#ffffff", 8); c.restore()


def tag(c, x, y, txt, k, size=56, col="#ffffff"):
    if k > 0: E.tag(c, x, y, txt, k, size, col)


# ------------------------------------------------ pieces
def vista(c, t, limb=1500, er=9000, ecx=540, lon=10.0, stars=True):
    space_bg(c, t) if stars else None
    p = P_(); p.er = er; p.ecx = ecx; p.ecy = limb + er; p.lon = lon + t * .4; p.lat0 = I.lat_for(er)
    earth_draw(c, t, p)


def visor(c, k=1.0):                                                               # you're looking out of a helmet
    if k <= 0: return
    c.save(); c.new_path(); c.rectangle(-50, -50, W + 100, H + 100); c.save(); c.translate(540, 960); c.scale(1, 1.28); c.arc_negative(0, 0, 690, 6.29, 0); c.restore()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(.05, .06, .09, .96 * k); c.fill(); c.restore()
    c.save(); c.translate(540, 960); c.scale(1, 1.28); c.set_source_rgba(.85, .88, .95, .9 * k); c.set_line_width(16); c.new_path(); c.arc(0, 0, 690, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .18 * k); c.set_line_width(26); c.new_path(); c.arc(0, 0, 640, 3.6, 4.4); c.stroke(); c.restore()


def capsule(c, t):
    A = Art(c, 7, OLC)
    A.shape(lambda q: rr(q, -320, 180, 250, 1200, 90), H_("#c9ccd4"))
    for y in (380, 620, 900): c.set_source_rgba(.55, .58, .64, .7); c.set_line_width(5); c.new_path(); c.move_to(-300, y); c.line_to(-10, y); c.stroke()
    A.shape(lambda q: rr(q, 20, 470, 250, 1062, 26), H_("#1a1d26"))
    glow(c, 160, 760, 220, "#ffcf7a", .35)
    A.shape(lambda q: rr(q, 90, 1050, 640, 1102, 12), H_("#d8b23a"))
    for i in range(9): c.set_source_rgba(.15, .15, .2, .5); c.new_path(); c.move_to(120 + i * 58, 1056); c.line_to(150 + i * 58, 1056); c.line_to(126 + i * 58, 1096); c.line_to(96 + i * 58, 1096); c.close_path(); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(8); c.new_path(); c.move_to(250, 760); c.line_to(250, 1050); c.stroke()


SUIT_FALL = dict(L=(150, 168, False), R=(150, 168, False), legs="dive")
SUIT_DART = dict(L=(12, 8, False), R=(12, 8, False), legs="kick")
def fig(c, x, y, sc, rot_deg, t, exp, pose, legs=None):
    astro(c, x, y, sc, math.radians(rot_deg), t, exp, pose, legs=legs, collar=False)


def ledge_world(c, t, tl):
    """The capsule ledge 39 km up. tl = local time (negative = the loop's run-up to frame 1)."""
    vista(c, t, 1420, 9000, 540, 6)
    capsule(c, t)
    if tl < 2.89:                                                                   # standing on the edge, leaning out
        lean = 6 + 6 * cl(tl / 2.8) if tl >= 0 else 6
        fig(c, 470 + 6 * math.sin(t * 2.6), 826, .52, lean + 3.5 * math.sin(t * 2.3), t, "scared", dict(L=(60 + 10 * math.sin(t * 3.1), 30, False), R=(60 + 10 * math.sin(t * 2.7 + 1), 30, False), legs="leap"))
    for i in range(46):                                                             # ice crystals and thin air tearing past the ledge
        ph = (t * (1.1 + .5 * (i % 3)) + i / 46) % 1; x = (i * 211) % 1300 - 110 + 260 * ph; y = 2050 - ph * 2300
        al = .55 * math.sin(math.pi * ph); c.set_source_rgba(1, 1, 1, al); c.set_line_width(2 + (i % 3) * 2); c.set_line_cap(1)
        c.new_path(); c.move_to(x, y); c.line_to(x - 55, y + 70 + 30 * (i % 3)); c.stroke()


def fall_world(c, t):                                                               # 2.89-5.3: off the ledge and down
    ledge_world(c, t, 3.0)
    u = ease(cl((t - 2.89) / 2.2))
    x, y = lerp(470, 600, u), lerp(826, 1720, u ** 1.3); rot = lerp(12, 160, ease(cl((t - 2.95) / .9)))
    cone = cl((t - 4.55) / .25)
    if cone > 0:                                                                    # the shock cone trailing up behind you
        a_ = math.radians(rot); hx, hy = x - 300 * .6 * math.sin(a_) * -1, y + 300 * .6 * math.cos(a_) * -1
        hx, hy = x + 170 * math.sin(math.radians(rot)), y - 170 * math.cos(math.radians(rot))
        for k_, (spread, al) in enumerate(((.42, .55), (.62, .3))):
            c.set_source_rgba(1, 1, 1, al * cone); c.set_line_width(10 - 4 * k_); c.new_path()
            c.move_to(hx - 900 * math.sin(spread), hy - 900 * math.cos(spread)); c.line_to(hx, hy); c.line_to(hx + 900 * math.sin(spread), hy - 900 * math.cos(spread)); c.stroke()
        g = cairo.RadialGradient(hx, hy - 120, 10, hx, hy - 120, 360); g.add_color_stop_rgba(0, 1, 1, 1, .5 * cone); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.new_path(); c.move_to(hx, hy); c.line_to(hx - 330, hy - 520); c.line_to(hx + 330, hy - 520); c.close_path(); c.fill()
    fig(c, x, y, lerp(.52, .62, u), rot, t, "scared", SUIT_FALL if t > 3.1 else dict(L=(90, 60, False), R=(90, 60, False), legs="leap"))
    if 4.6 < t < 5.4: burst(c, hx if cone > 0 else x, (hy if cone > 0 else y) - 40, t - 4.67, 1.6)


def fall_cam(c, t):
    u = ease(cl((t - 2.89) / 2.2))
    cam(c, fall_world, t, lerp(450, 600, u), lerp(910, 1620, u ** 1.3), lerp(1.30, 1.22, u))
    sl = cl((t - 3.3) / .4)
    if sl > 0: I.speedlines(c, t, sl, -math.pi / 2, 30)


def ledge_cam(c, t, tl, cx=540, cy=960, z=1.0):
    bx, by = 7 * math.sin(t * 9.1) + 4 * math.sin(t * 23), 6 * math.sin(t * 7.3 + 1) + 3 * math.sin(t * 19)      # buffeted by the wind
    cam(c, lambda q, tt: ledge_world(q, tt, tl), t, cx + bx, cy + by, z)


# ---- No plane. No rocket.
def no_sign(c, x, y, k):
    if k <= 0: return
    s = back(min(1, k)); c.save(); c.translate(x, y); c.scale(s, s)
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


def no_plane(c, t):
    def fn(q, tt):
        vista(q, tt, 1500, 9000, 540, 14)
        plane(q, 540 + 60 * (tt - 5.4), 880, 1.25)
        no_sign(q, 540, 880, cl((tt - 5.5) / .22))
    cam(c, fn, t, 540, 960, 1.0 + .08 * seg(t, 5.3, 6.4), .03 * math.sin(t * 1.5))


def no_rocket(c, t):
    def fn(q, tt):
        vista(q, tt, 1500, 9000, 540, 18)
        rocket(q, 540, 900 - 50 * (tt - 6.4), 1.3)
        no_sign(q, 540, 880, cl((tt - 6.5) / .22))
    cam(c, fn, t, 540, 960, 1.0 + .08 * seg(t, 6.3, 7.3), -.03 * math.sin(t * 1.5))


# ---- Just you in a pressure suit, above almost all of the air
def suit_world(c, t):
    vista(c, t, 1380, 9000, 540, 24)
    cx, cy, sc = 540, 820 + 10 * math.sin(t * 1.4), 1.0
    fig(c, cx, cy, sc, 3 * math.sin(t * 1.1), t, "unsure", dict(L=(70 + 6 * math.sin(t * 2), 50, False), R=(70 + 6 * math.sin(t * 2 + 1), 50, False), legs="kick"))
    hx, hy, r = cx, cy - 284 * sc, 150 * sc                                          # the Earth reflected in the visor
    c.save(); c.new_path(); c.arc(hx, hy, r - 10, 0, 6.3); c.clip()
    c.set_source_rgba(.35, .65, 1, .32); c.new_path(); c.arc(hx + 20, hy + r * 2.4, r * 2.1, 0, 6.3); c.fill(); c.restore()
    k = cl((t - 9.25) / .3)                                                          # how much air is below you
    if k > 0:
        x0, y0, y1 = 920, 420, 1560
        rr(c, x0 - 70, y0 - 40, x0 + 70, y1 + 40, 56); c.set_source_rgba(.04, .06, .15, .88 * k); c.fill(); c.set_source_rgba(1, 1, 1, .8 * k); c.set_line_width(5); rr(c, x0 - 70, y0 - 40, x0 + 70, y1 + 40, 56); c.stroke()
        g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, .55, .8, 1, 0); g.add_color_stop_rgba(.75, .55, .8, 1, .25 * k); g.add_color_stop_rgba(1, .6, .85, 1, .95 * k)
        fill = lerp(y1, y0, seg(t, 9.3, 9.9)); c.save(); c.rectangle(x0 - 50, fill, 100, y1 - fill); c.clip(); c.set_source(g); c.rectangle(x0 - 50, y0, 100, y1 - y0); c.fill(); c.restore()
        outline_text(c, "AIR", x0, y1 - 20, 44, "#0b1530", 0)
        c.set_source_rgba(1, .82, .3, k); c.set_line_width(6); c.new_path(); c.move_to(x0 - 70, y0); c.line_to(x0 + 50, y0); c.stroke()
        tag(c, x0 - 160, y0 - 120, "YOU: 39 KM", k, 52, "#ffcf5a")


def suit_cam(c, t):
    zin = 2.4 + .25 * seg(t, 7.3, 8.8); zout = .98
    u = seg(t, 8.85, 9.6)
    cam(c, suit_world, t, 540, lerp(536, 960, u), lerp(zin, zout, u))
    tag(c, 470, 1600, "99% OF ALL AIR IS BELOW YOU", cl((t - 9.7) / .25), 56, "#ffffff")


# ---- The sky is black (looking up out of your visor)
def sky_black(c, t):
    def fn(q, tt):
        space_bg(q, tt, drift=-30 * tt)
        sx, sy = 780, 620
        glow(q, sx, sy, 520, "#fff3d0", .75); q.set_source_rgb(1, .98, .9); q.new_path(); q.arc(sx, sy, 80, 0, 6.3); q.fill()
        for i in range(10): a_ = i * .628 + tt * .2; q.set_source_rgba(1, .97, .85, .22); q.set_line_width(10); q.new_path(); q.move_to(sx + 110 * math.cos(a_), sy + 110 * math.sin(a_)); q.line_to(sx + 300 * math.cos(a_), sy + 300 * math.sin(a_)); q.stroke()
        p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 2380 + 9000; p.lon = 30; p.lat0 = I.lat_for(9000); earth_draw(q, tt, p)
    cam(c, fn, t, 540, lerp(1100, 900, seg(t, 11.0, 12.3)), 1.05, .04 * math.sin(t))
    visor(c, 1.0)


# ---- The Earth curves under your boots (POV looking down)
def boot(c, x, y, s, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rr(q, -70, -40, 70, 260, 60), H_("#dcdfe6")); A.shape(lambda q: rr(q, -82, -120, 82, 30, 70), H_("#8a8f9a"))
    c.restore()


def pov_down(c, t, zx=1.0):
    def fn(q, tt):
        space_bg(q, tt)
        p = P_(); p.er = 3000; p.ecx = 540; p.ecy = 560 + 3000; p.lon = 40 + tt * 2; p.lat0 = 20; earth_draw(q, tt, p)
        lean = ease(cl((tt - 14.2) / .22))
        q.save(); q.translate(0, 900 * lean)
        A = Art(q, 7, OLC); A.shape(lambda r_: rr(r_, 150, 1380, 930, 2100, 20), H_("#d8b23a"))
        for i in range(12): q.set_source_rgba(.15, .15, .2, .45); q.new_path(); q.move_to(170 + i * 66, 1386); q.line_to(205 + i * 66, 1386); q.line_to(175 + i * 66, 1440); q.line_to(140 + i * 66, 1440); q.close_path(); q.fill()
        boot(q, 430, 1440 + 8 * math.sin(tt * 3), 1.15, 1); boot(q, 650, 1440 + 8 * math.sin(tt * 3 + 1), 1.15, -1)
        q.restore()
    sw = .025 * math.sin(t * 1.3)
    cam(c, fn, t, 540, lerp(960, 1000, seg(t, 12.4, 14.3)) if zx == 1 else lerp(1000, 900, cl((zx - 1) / 3)), 1.0 * zx, sw)
    visor(c, 1.0 if zx == 1 else 1 - cl((zx - 1) / 1.5))


# ---- You fall (from above, dropping away toward Earth)
def overhead(c, t):
    space_bg(c, t)
    zi = lerp(2.6, 1.0, ease(cl((t - 14.6) / .3)))
    def fn(q, tt):
        p = P_(); p.er = 1500; p.ecx = 540; p.ecy = 1150; p.lon = 60 + tt * 4; p.lat0 = 15; earth_draw(q, tt, p)
        u = cl((tt - 14.5) / .9)
        fig(q, 540, 960, lerp(.9, .32, ease(u)), tt * 50, tt, "scared", POSE["LAUNCH"], legs="kick")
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
    if boom > 0:                                                                    # the vapour cone as you go supersonic
        for k_ in range(3):
            g = cairo.RadialGradient(x, y + 200, 20, x, y - 300, 700 + 120 * k_); g.add_color_stop_rgba(0, 1, 1, 1, .55 * boom / (1 + k_)); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.new_path(); c.move_to(x, y + 240); c.line_to(x - (420 + 140 * k_), y - 900); c.line_to(x + (420 + 140 * k_), y - 900); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, .8 * boom); c.set_line_width(8)
        for sd in (-1, 1): c.new_path(); c.move_to(x, y + 250); c.line_to(x + sd * 520, y - 950); c.stroke()
    fig(c, x, y, .78, 178, t, "shocked", SUIT_FALL)
    if 17.5 < t < 18.5: burst(c, x, y + 230, t - 17.6, 2.4)


def plummet(c, t):
    shk = 16 * math.exp(-max(0, t - 17.6) * 6) * (t > 17.6)
    cam(c, plummet_world, t, 540 + shk * math.sin(t * 71), 960 + shk * math.cos(t * 53), 1.0 + .1 * seg(t, 15.4, 18.4))
    if 15.34 <= t < 16.8:
        s = int(34 * ease(cl((t - 15.4) / 1.25)))
        counter2(c, 540, 330, f"0:{s:02d}", "SECONDS OF FREE FALL", cl((t - 15.38) / .12) * (1 - cl((t - 16.7) / .1)))
    fl = cl((t - 17.52) / .1) * (1 - cl((t - 17.7) / .3))
    if fl > 0: c.set_source_rgba(1, 1, 1, .7 * fl); c.paint()


# ---- 1,357 km/h
def dial(c, t):
    space_bg(c, t, drift=-80 * t)
    for i in range(22):
        ph = (t * 2.6 + i / 22) % 1; x = (i * 233) % 1080; y = 2000 - ph * 2300
        c.set_source_rgba(1, 1, 1, .2); c.set_line_width(4); c.new_path(); c.move_to(x, y); c.line_to(x, y - 260); c.stroke()
    cx, cy, R = 540, 1050, 440
    zi = lerp(1.6, 1.0, ease(cl((t - 18.45) / .35)))
    c.save(); c.translate(cx, cy); c.scale(zi, zi); c.translate(-cx, -cy)
    A = Art(c, 8, OLC); A.ell(cx, cy, R + 40, R + 40, H_("#121a33"))
    def ang(v): return math.radians(150 + 240 * v / 1500)
    for v in range(0, 1501, 100):
        a_ = ang(v); big = v % 500 == 0
        c.set_source_rgb(1, 1, 1); c.set_line_width(8 if big else 4); c.new_path(); c.move_to(cx + (R - 10) * math.cos(a_), cy + (R - 10) * math.sin(a_)); c.line_to(cx + (R - (60 if big else 38)) * math.cos(a_), cy + (R - (60 if big else 38)) * math.sin(a_)); c.stroke()
        if big: outline_text(c, str(v), cx + (R - 110) * math.cos(a_), cy + (R - 110) * math.sin(a_) + 14, 40, "#ffffff", 5)
    for v, lab, col in ((900, "AIRLINER", "#9fd0ff"), (1100, "SOUND", "#ff6a5a")):
        a_ = ang(v); c.set_source_rgba(*H_(col), 1); c.set_line_width(14); c.new_path(); c.arc(cx, cy, R + 8, a_ - .03, a_ + .03); c.stroke()
        tag(c, min(max(cx + (R + 70) * math.cos(a_), 240), 840), cy + (R + 100) * math.sin(a_), lab, 1, 46, col)
    v = 1357 * ease(cl((t - 18.6) / 2.6)) ** 1.4
    a_ = ang(v); c.set_source_rgb(1, .82, .3); c.set_line_width(16); c.set_line_cap(1); c.new_path(); c.move_to(cx, cy); c.line_to(cx + (R - 70) * math.cos(a_), cy + (R - 70) * math.sin(a_)); c.stroke()
    c.new_path(); c.arc(cx, cy, 30, 0, 6.3); c.fill()
    outline_text(c, f"{int(v):,}", cx, cy + 190, 120, AMBER, 12); outline_text(c, "KM/H", cx, cy + 260, 48, "#ffffff", 6)
    c.restore()
    if t > 21.1: tag(c, 540, 420, "1.25 × THE SPEED OF SOUND", back(cl((t - 21.15) / .3)), 60, "#ffcf5a")


# ---- with nothing but your body
def body_close(c, t):
    def fn(q, tt):
        space_bg(q, tt)
        p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 1900 + 9000; p.lon = 80; p.lat0 = I.lat_for(9000); earth_draw(q, tt, p)
        fig(q, 540 + 8 * math.sin(tt * 17), 760 + 8 * math.cos(tt * 13), 1.25, 176, tt, "shocked", SUIT_DART)
    shk = 7
    cam(c, fn, t, 540 + shk * math.sin(t * 41), 900 + shk * math.cos(t * 37), lerp(1.05, 1.25, seg(t, 21.7, 23.2)))
    I.speedlines(c, t, 1.0, -math.pi / 2, 34)


# ---- And this really happened: the balloon, 2012
def balloon(c, x, y, s, t, full=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    w = lerp(150, 420, full); h = lerp(820, 520, full)                               # thin and tall on the ground, round up high
    c.set_source_rgba(.6, .62, .7, .8); c.set_line_width(3)
    for sd in (-1, -.4, .4, 1): c.new_path(); c.move_to(sd * w * .3, h * .45); c.line_to(0, h * .9); c.stroke()
    g = cairo.LinearGradient(-w, 0, w, 0); g.add_color_stop_rgba(0, .8, .85, .95, .75); g.add_color_stop_rgba(.4, 1, 1, 1, .9); g.add_color_stop_rgba(1, .7, .75, .88, .75)
    c.new_path(); c.move_to(0, -h * .55); c.curve_to(w * 1.1, -h * .5, w * .7, h * .35, 0, h * .5); c.curve_to(-w * .7, h * .35, -w * 1.1, -h * .5, 0, -h * .55); c.close_path()
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*OLC, .8); c.set_line_width(5); c.stroke()
    for k_ in (-.45, 0, .45): c.set_source_rgba(.6, .65, .78, .5); c.set_line_width(3); c.new_path(); c.move_to(0, -h * .55); c.curve_to(w * k_ * 1.2, -h * .2, w * k_, h * .2, 0, h * .5); c.stroke()
    A = Art(c, 6, OLC); A.shape(lambda q: rr(q, -60, h * .9, 60, h * .9 + 120, 30), H_("#c9ccd4")); A.shape(lambda q: rr(q, -26, h * .9 + 30, 26, h * .9 + 100, 10), H_("#ffcf7a"))
    c.restore()


def balloon_scene(c, t):                                                            # 23.45-29.2: launch, climb to 39 km, the jump
    up = seg(t, 24.6, 26.4)                                                          # the sky turns from dawn to black
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, lerp(.35, .02, up), lerp(.55, .025, up), lerp(.85, .07, up)); g.add_color_stop_rgb(1, lerp(.98, .05, up), lerp(.7, .08, up), lerp(.55, .18, up))
    c.set_source(g); c.paint()
    if up > 0:
        for x, y, r, ph in I.STARS: c.set_source_rgba(1, 1, 1, (.3 + .5 * (.5 + .5 * math.sin(t * 2.3 + ph))) * up); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
    gy = lerp(1350, 3200, up)                                                        # the desert drops away
    if gy < H + 40:
        c.set_source_rgb(.85, .55, .32); c.rectangle(0, gy, W, H - gy + 50); c.fill()
        for mx, mw, mh in ((140, 260, 90), (520, 340, 130), (900, 300, 80)): c.set_source_rgb(.68, .38, .24); c.new_path(); c.move_to(mx - mw / 2, gy); c.line_to(mx - mw / 3, gy - mh); c.line_to(mx + mw / 3, gy - mh); c.line_to(mx + mw / 2, gy); c.close_path(); c.fill()
    if up > .3:
        p = P_(); p.er = 9000; p.ecx = 540; p.ecy = lerp(2600, 1600, seg(t, 25.4, 26.6)) + 9000; p.lon = 95; p.lat0 = I.lat_for(9000)
        c.push_group(); earth_draw(c, t, p); c.pop_group_to_source(); c.paint_with_alpha(cl((up - .3) / .4))
    wide = seg(t, 27.4, 28.0)
    bx, by = lerp(540, 330, wide), lerp(lerp(900, 640, seg(t, 23.4, 24.6)), 520, up) + 10 * math.sin(t * 1.2)
    bs = lerp(1.0, .62, wide)
    balloon(c, bx, by, bs, t, up)
    cap_y = by + bs * (lerp(820, 520, up) * .9 + 60)
    if 26.6 < t < 27.75:                                                             # the tiny figure on the step
        fig(c, bx + 40 * bs, cap_y + 40 * bs, .14 * bs, 8, t, "scared", POSE["FLOAT"], legs="kick")
    jt = cl((t - 27.75) / 1.4)
    if t >= 27.75:                                                                   # ...and the drop
        fx, fy = bx + 60 * bs + 200 * jt, cap_y + 40 * bs + 1400 * jt ** 1.8
        c.set_source_rgba(1, 1, 1, .5); c.set_line_width(4); c.set_dash([14, 12]); c.new_path(); c.move_to(bx + 50 * bs, cap_y + 60 * bs); c.line_to(fx, fy); c.stroke(); c.set_dash([])
        fig(c, fx, fy, .14, 170, t, "scared", SUIT_FALL)
    tag(c, 540, 300, "14 OCTOBER 2012", cl((t - 24.9) / .3) * (1 - cl((t - 27.3) / .2)), 60, "#ffcf5a")
    tag(c, 760, 1250, "39 KM UP", cl((t - 26.2) / .3) * (1 - cl((t - 27.6) / .2)), 56, "#ffffff")


def balloon_cam(c, t):
    cam(c, balloon_scene, t, 540, 960, lerp(1.06, 1.0, seg(t, 23.45, 24.6)) * (1 + .12 * seg(t, 26.4, 27.4)) * (1 - .05 * seg(t, 27.4, 28.0)))


# ---- ...and landed safely in the desert
def chute(c, x, y, s, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s)
    c.set_source_rgba(.4, .4, .45, .9); c.set_line_width(3)
    for sd in (-1, -.5, 0, .5, 1): c.new_path(); c.move_to(sd * 300, -300); c.line_to(0, 0); c.stroke()
    for i in range(6):
        a0, a1 = math.pi + i * math.pi / 6, math.pi + (i + 1) * math.pi / 6
        c.set_source_rgb(*((.9, .25, .2) if i % 2 == 0 else (.97, .97, .97))); c.new_path(); c.move_to(0, -300); c.arc(0, -300, 320, a0, a1); c.close_path(); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(6); c.new_path(); c.arc(0, -300, 320, math.pi, 2 * math.pi); c.stroke(); c.restore()


def landing(c, t):
    def fn(q, tt):
        g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, .32, .58, .9); g.add_color_stop_rgb(1, .95, .78, .6); q.set_source(g); q.rectangle(-200, -200, W + 400, 1500); q.fill()
        q.set_source_rgb(.85, .55, .32); q.rectangle(-200, 1300, W + 400, 900); q.fill()
        for mx, mw, mh in ((160, 300, 110), (620, 380, 150), (980, 260, 90)): q.set_source_rgb(.7, .4, .26); q.new_path(); q.move_to(mx - mw / 2, 1300); q.line_to(mx - mw / 3, 1300 - mh); q.line_to(mx + mw / 3, 1300 - mh); q.line_to(mx + mw / 2, 1300); q.close_path(); q.fill()
        land = 30.3; u = cl((tt - 29.2) / (land - 29.2)); fy = lerp(500, 1560, ease(u) if u < 1 else 1)
        x = 560 + 30 * math.sin(tt * 1.5) * (1 - u)
        chute(q, x, fy - 420, .9, 1 - cl((tt - land - .25) / .35))
        if tt < land: fig(q, x, fy - 450 * .55, .55, 3 * math.sin(tt * 2), tt, "unsure", POSE["FLOAT"], legs="kick")
        else:
            dk = cl((tt - land) / .5)
            for i in range(10): q.set_source_rgba(.85, .7, .5, .55 * (1 - dk)); q.new_path(); q.arc(x - 250 + i * 55, 1560 - 20 * dk - (i % 3) * 25 * dk, 40 + 80 * dk, 0, 6.3); q.fill()
            fig(q, x, 1560 - 450 * .55 + 30 * (1 - dk), .55, 0, tt, "happy", POSE["LAUNCH"] if tt > land + .3 else POSE["FLOAT"], legs="kick")
    cam(c, fn, t, 560, lerp(900, 1180, seg(t, 29.3, 30.4)), lerp(1.0, 1.25, seg(t, 29.3, 30.7)))


# ---- Two years later, someone jumped from even higher
def heights(c, t):
    def fn(q, tt):
        g = cairo.LinearGradient(0, -900, 0, 2400); g.add_color_stop_rgb(0, .01, .015, .05); g.add_color_stop_rgb(1, .05, .1, .25); q.set_source(g); q.rectangle(-300, -1200, W + 600, 3800); q.fill()
        for x, y, r, ph in I.STARS: q.set_source_rgba(1, 1, 1, .5); q.new_path(); q.arc(x, y - 600, r, 0, 6.3); q.fill()
        p = P_(); p.er = 9000; p.ecx = 540; p.ecy = 2100 + 9000; p.lon = 100; p.lat0 = I.lat_for(9000); earth_draw(q, tt, p)
        def ky(km): return 2100 - km * 52
        q.set_source_rgba(1, 1, 1, .9); q.set_line_width(6); q.new_path(); q.move_to(170, ky(0)); q.line_to(170, ky(45)); q.stroke()
        for km in range(0, 46, 5):
            q.set_line_width(5 if km % 10 == 0 else 3); q.new_path(); q.move_to(150, ky(km)); q.line_to(195, ky(km)); q.stroke()
            if km % 10 == 0: outline_text(q, f"{km} KM", 105, ky(km) + 12, 30, "#ffffff", 4)
        for km, yr, col, t0, fx_ in ((39.0, "2012: 39 KM", "#ffffff", 30.9, 590), (41.4, "2014: 41.4 KM", "#ffcf5a", 31.8, 790)):
            k = back(cl((tt - t0) / .35))
            if k <= 0: continue
            y = ky(km); q.set_source_rgba(*H_(col), .85); q.set_line_width(5); q.set_dash([16, 12]); q.new_path(); q.move_to(200, y); q.line_to(980, y); q.stroke(); q.set_dash([])
            fig(q, fx_, y - 450 * .24 + 8 * math.sin(tt * 2 + km), .24 * k, 0, tt, "happy" if km > 40 else "unsure", POSE["LAUNCH"] if km > 40 else POSE["FLOAT"], legs="kick")
            tag(q, 400, y - 40, yr, k, 46, col)
    cam(c, fn, t, 540, lerp(ky_(37.5), ky_(40.5), seg(t, 31.4, 33.3)), lerp(1.25, 1.45, seg(t, 30.9, 33.5)))


def ky_(km): return 2100 - km * 52


# ---- timeline
def hook_world(c, t):                                                               # frame 1 / the loop's landing
    tl = t if t < 5 else t - END
    if t >= 5:                                                                      # 33.65 -> END: from your toes back out to frame 1
        u = ease(cl((t - 33.7) / (END - 33.7 - .12)))
        ledge_cam(c, t, tl, lerp(520, 450, u), lerp(1060, 910, u), lerp(2.4, 1.42, u))
    else:
        ledge_cam(c, t, tl, 450, 910, 1.42 - .12 * ease(cl(t / 2.89)))


def world(c, t):
    if t < 2.89: hook_world(c, t)
    elif t < 5.25: fall_cam(c, t)
    elif t < 5.45: slide(c, t, fall_cam, no_plane, cl((t - 5.25) / .2), W, 0)
    elif t < 6.25: no_plane(c, t)
    elif t < 6.45: slide(c, t, no_plane, no_rocket, cl((t - 6.25) / .2), W, 0)
    elif t < 7.1: no_rocket(c, t)
    elif t < 7.3: slide(c, t, no_rocket, suit_cam, cl((t - 7.1) / .2), 0, H)
    elif t < 10.85: suit_cam(c, t)
    elif t < 11.05: slide(c, t, suit_cam, sky_black, cl((t - 10.85) / .2), 0, -H)
    elif t < 12.25: sky_black(c, t)
    elif t < 12.45: slide(c, t, sky_black, pov_down, cl((t - 12.25) / .2), 0, H)
    elif t < 14.35: pov_down(c, t)
    elif t < 14.6: pov_down(c, t, 1 + 5 * ease(cl((t - 14.35) / .25)) ** 2)
    elif t < 15.3: overhead(c, t)
    elif t < 15.5: slide(c, t, overhead, plummet, cl((t - 15.3) / .2), W, 0)
    elif t < 18.4: plummet(c, t)
    elif t < 18.6: slide(c, t, plummet, dial, cl((t - 18.4) / .2), 0, -H)
    elif t < 21.6: dial(c, t)
    elif t < 21.8: slide(c, t, dial, body_close, cl((t - 21.6) / .2), W, 0)
    elif t < 23.2: body_close(c, t)
    elif t < 23.45: slide(c, t, body_close, balloon_cam, cl((t - 23.2) / .25), 0, H)
    elif t < 29.15: balloon_cam(c, t)
    elif t < 29.35: slide(c, t, balloon_cam, landing, cl((t - 29.15) / .2), 0, H)
    elif t < 30.85: landing(c, t)
    elif t < 31.05: slide(c, t, landing, heights, cl((t - 30.85) / .2), W, 0)
    elif t < 33.55: heights(c, t)
    elif t < 33.75: slide(c, t, heights, hook_world, cl((t - 33.55) / .2), W, 0)
    else: hook_world(c, t)


def title(c):
    rr(c, 30, 190, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .97); c.fill()
    outline_text(c, "YOU JUMP FROM 39 KM", 540, 290, 80, "#ffffff", 12)
    outline_text(c, "FASTER THAN SOUND", 540, 405, 90, AMBER, 14)


CAP = [(0, 4), (5, 8), (9, 10), (11, 12), (13, 16), (17, 18), (19, 20), (21, 22), (23, 26), (27, 29), (30, 32), (33, 36), (37, 39), (40, 42), (43, 44), (45, 48), (49, 53),
       (54, 58), (59, 61), (62, 66), (67, 70), (71, 73), (74, 76), (77, 78), (79, 81), (82, 84), (85, 87), (88, 90), (91, 93), (94, 95), (96, 99), (100, 100)]
NOCAP = [(15.34, 16.75), (18.45, 21.65)]
def caption(c, t):
    if any(a <= t < b for a, b in NOCAP) or t > 35.25: return
    return karaoke(c, t, WORDS, CAP, END, y=1390, maxw=820, keys=True, edge=(1, 1, 1, .28))


BLUR_Z = [(14.35, 14.75)]
BLUR_H = [(5.25, 5.45), (6.25, 6.45), (15.3, 15.5), (21.6, 21.8), (30.85, 31.05), (33.55, 33.75)]
BLUR_V = [(7.1, 7.3), (10.85, 11.05), (12.25, 12.45), (18.4, 18.6), (23.2, 23.45), (29.15, 29.35)]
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
        if a < t < b: k = math.sin(math.pi * (t - a) / (b - a)); img = cv2.blur(img, (1, int(1 + 50 * k) | 1))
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
