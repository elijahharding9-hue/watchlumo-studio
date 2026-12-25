"""There's a moon where you could fly (Titan). ONE PLACE (a beach on a sea of liquid gas) + REAL SCALE + EVERY LINE SHOWN.
python3 titan.py sheet t1 t2 ... | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import qtonight as Q
from qtonight import (cairo, H_, acting, CC, act, POSE, glow, punch, karaoke, tag, outline_text, text, guy, kf, cl,
                      ease, back, rr, poly, mix, _mute, star_icon, np, cv2, HERO)
import hands2
Q.dawn_k = lambda t: 0.0

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/titan/words.json"))]
END = 55.95
GY = 3000; SEA = 3080; HX = 1250; SHORE = 1900
YOU = dict(HERO, top=H_("#2f8f9a"), top2=H_("#e8f4f0"), pants=H_("#2c3346"), shoe=H_("#22242c"))        # heated suit (teal, pops against orange)
SH = (84, -616)                                                                                   # shoulder offset (rig, sc 1)
POSE["PALM"] = dict(L=(20, 10, False), R=(55, 75, False))
POSE["LOOKDOWN"] = dict(L=(25, 60, True), R=(25, 60, True))
POSE["AIM_UP"] = dict(L=(20, 10, False), R=(134, 140, False))
POSE["REACH_DL"] = dict(L=(38, 30, False), R=(20, 10, False))
def spread(f): return dict(L=(90 + 22 * f, 90 + 30 * f, False), R=(90 + 22 * f, 90 + 30 * f, False))
RNG = np.random.default_rng(11)

# ------------------------------------------------ the world: one beach on Titan
def view_box(v, pad=1.1): return v.x - 540 / v.z * pad, v.x + 540 / v.z * pad, v.y - 960 / v.z * pad, v.y + 960 / v.z * pad
def ground_y(x):
    if x < 700: return GY
    if x < SHORE: return GY + (SEA - GY) * ((x - 700) / (SHORE - 700))
    return SEA
SKY = [(-6000, "#7a3a16"), (-2200, "#a44e1e"), (300, "#c0662a"), (1700, "#d8843c"), (2700, "#eaa860"), (SEA, "#f2c488")]
def sky_col(y):
    if y <= SKY[0][0]: return H_(SKY[0][1])
    for (ya, ca), (yb, cb) in zip(SKY, SKY[1:]):
        if y < yb: return mix(ca, cb, (y - ya) / (yb - ya))
    return H_(SKY[-1][1])
SUN = (2500, -2300)
CLIFFS = [(-4200, -1800, 4800), (-2400, -200, 3200)]
FARM = [(x, RNG.uniform(350, 1250)) for x in np.arange(2600, 16000, 420)]
PEBB = sorted([(x, GY + d, 14 + d * .09 + RNG.uniform(0, 14)) for x, d in zip(RNG.uniform(-3000, 2600, 900), RNG.uniform(0, 520, 900) ** 1.0)], key=lambda p: p[1])
BOULD = [(-900, 720), (-1500, 420), (1150, 230), (-260, 260)]
def sky(c, v, t):
    x0, x1, y0, y1 = view_box(v); yb = min(y1, SEA + 40)
    if yb > y0:
        g = cairo.LinearGradient(x0, y0, x0, yb)
        for k in range(9): yy = y0 + (yb - y0) * k / 8; g.add_color_stop_rgb(k / 8, *sky_col(yy))
        c.set_source(g); c.rectangle(x0, y0, x1 - x0, yb - y0); c.fill()
    for i, (hy, a) in enumerate(((-2600, .08), (-1400, .1), (-300, .1), (900, .12), (2100, .14))):      # haze bands
        if y0 - 600 < hy < y1 + 600:
            g = cairo.LinearGradient(0, hy - 380, 0, hy + 380); g.add_color_stop_rgba(0, 1, .85, .6, 0); g.add_color_stop_rgba(.5, 1, .85, .6, a); g.add_color_stop_rgba(1, 1, .85, .6, 0)
            c.set_source(g); c.rectangle(x0, hy - 380, x1 - x0, 760); c.fill()
    if y0 < 0:                                                                                     # high haze drifting across (Titan's thick orange smog)
        for i in range(9):
            hx = (i * 1270 + t * 70) % 6000 - 1000; hy = -2700 + i * 260; w = 900 + (i * 331) % 900
            if x0 - w < hx < x1 + w:
                c.set_source_rgba(1, .86, .62, .12 + .05 * (i % 3)); c.save(); c.translate(hx, hy); c.scale(1, .1); c.arc(0, 0, w, 0, 6.3); c.restore(); c.fill()
    sx, sy = SUN                                                                                   # a small, dim sun you can look straight at
    if x0 - 600 < sx < x1 + 600 and y0 - 600 < sy < y1 + 600:
        glow(c, sx, sy, 700, "#ffc080", .22); glow(c, sx, sy, 220, "#ffe8c0", .3)
        c.set_source_rgba(1, .93, .8, .42); c.arc(sx, sy, 80, 0, 6.3); c.fill()
    for i, (cx, cy, w) in enumerate(((800, -900, 1500), (3400, -400, 1900), (-1500, -1300, 1300), (5600, -1100, 1700), (8400, -300, 1600))):   # methane cloud wisps
        cx2 = cx + 30 * t
        if x0 - w < cx2 < x1 + w and y0 - 400 < cy < y1 + 400:
            c.set_source_rgba(1, .9, .72, .16)
            for dx, dy, r in ((-.4, .1, .36), (0, -.05, .5), (.42, .08, .38)): c.save(); c.translate(cx2 + dx * w, cy + dy * w * .3); c.scale(1, .22); c.arc(0, 0, r * w, 0, 6.3); c.restore(); c.fill()
def far_shore(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    if y1 < SEA - 1500: return
    c.set_source_rgba(*mix("#8a5a44", "#e8b47a", .35), 1); c.move_to(2400, SEA)
    for x, h in FARM:
        if x0 - 900 < x < x1 + 900: c.line_to(x, SEA - h * .55); c.line_to(x + 210, SEA - h)
    c.line_to(min(x1 + 900, 16000), SEA); c.close_path(); c.fill()
    for sx_, sh_ in ((5200, 2300), (6900, 1700), (9800, 2600)):
        if x0 - 800 < sx_ < x1 + 800:
            c.set_source_rgb(*mix("#8a6a5e", "#e8b47a", .4)); c.move_to(sx_ - 500, SEA); c.line_to(sx_ - 120, SEA - sh_ * .8); c.line_to(sx_, SEA - sh_); c.line_to(sx_ + 160, SEA - sh_ * .7); c.line_to(sx_ + 600, SEA); c.close_path(); c.fill()
    for (xa, xb, h) in CLIFFS:                                                                     # ice cliffs behind the beach
        if xb < x0 - 200 or xa > x1 + 200: continue
        col = mix("#8fa2b8", "#d08a50", .42 + .1 * CLIFFS.index((xa, xb, h)))
        c.set_source_rgb(*col); c.move_to(xa - 400, GY - 150); c.line_to(xa, GY - h * .7); c.line_to(xa + (xb - xa) * .3, GY - h); c.line_to(xa + (xb - xa) * .62, GY - h * .86); c.line_to(xb, GY - h * .55); c.line_to(xb + 500, GY - 150); c.close_path(); c.fill()
        c.set_source_rgba(1, .9, .75, .18); c.move_to(xa + (xb - xa) * .3, GY - h); c.line_to(xa + (xb - xa) * .62, GY - h * .86); c.line_to(xa + (xb - xa) * .5, GY - h * .3); c.close_path(); c.fill()
        c.set_source_rgba(.3, .25, .3, .18); c.move_to(xa + (xb - xa) * .62, GY - h * .86); c.line_to(xb, GY - h * .55); c.line_to(xb + 500, GY - 150); c.line_to(xa + (xb - xa) * .55, GY - 150); c.close_path(); c.fill()   # shaded facet
def sea(c, v, t, flier=None):
    """A sea of liquid natural gas: dark, glassy, lit orange by the sky."""
    x0, x1, y0, y1 = view_box(v)
    if y1 < SEA - 50 or x1 < 1500: return
    g = cairo.LinearGradient(0, SEA, 0, SEA + 2600); g.add_color_stop_rgb(0, .9, .65, .4); g.add_color_stop_rgb(.06, .7, .44, .26); g.add_color_stop_rgb(.3, .47, .28, .16); g.add_color_stop_rgb(1, .3, .16, .09)
    yb = max(SEA + 100, y1 + 200)
    def shx(y): return SHORE - 60 + (y - SEA) * .8 + 25 * math.sin(y / 140 + t * 1.2)
    c.set_source(g); c.move_to(shx(SEA), SEA); c.line_to(x1 + 400, SEA); c.line_to(x1 + 400, yb)
    for yy in np.arange(yb, SEA, -60): c.line_to(shx(yy), yy)
    c.close_path(); c.fill()
    for k, (off, a, w) in enumerate(((0, .55, 9), (40, .3, 6), (85, .15, 5))):              # foam lapping the pebbles
        c.set_source_rgba(1, .92, .8, a); c.set_line_width(w); c.move_to(shx(SEA) + off, SEA)
        for yy in np.arange(SEA, yb, 50): c.line_to(shx(yy) + off + 12 * math.sin(yy / 70 + t * 2 + k), yy)
        c.stroke()
    g2 = cairo.LinearGradient(0, SEA - 260, 0, SEA + 60); g2.add_color_stop_rgba(0, 1, .88, .7, 0); g2.add_color_stop_rgba(.7, 1, .88, .7, .22); g2.add_color_stop_rgba(1, 1, .88, .7, 0)   # low mist over the gas
    c.set_source(g2); c.rectangle(shx(SEA), SEA - 260, x1 + 400 - shx(SEA), 320); c.fill()
    c.set_line_cap(1)
    for i in range(60):                                                                            # slow shimmer lines
        yy = SEA + 20 + (i * 47) % 1800; xx = ((i * 913) % 9000) + 1600 + 40 * math.sin(t * .6 + i)
        if x0 - 400 < xx < x1 + 400 and yy < y1:
            c.set_source_rgba(1, .82, .55, .35 * (1 - (yy - SEA) / 2000)); c.set_line_width(5 + (yy - SEA) / 260); c.move_to(xx, yy); c.line_to(xx + 220 + (yy - SEA) * .15, yy); c.stroke()
    sx, _ = SUN                                                                                    # the sun's glitter path on the surface
    for k in range(14): yy = SEA + 18 + k * 34; w = 40 + 30 * math.sin(t * 2 + k); c.set_source_rgba(1, .9, .7, .28 * (1 - k / 14)); c.set_line_width(5); c.move_to(sx - w, yy); c.line_to(sx + w, yy); c.stroke()
    for i in range(34):                                                                            # slow rings spreading on the surface
        ph = (t * .35 + i * .173) % 1; rx_ = 60 + 260 * ph; xx = 1700 + (i * 1373) % 4200; yy = SEA + 40 + (i * 211) % 1500
        if x0 - 400 < xx < x1 + 400 and yy < y1 and xx > shx(yy) + rx_:
            c.set_source_rgba(1, .9, .7, .3 * (1 - ph)); c.set_line_width(4); c.save(); c.translate(xx, yy); c.scale(1, .14 + (yy - SEA) / 9000); c.arc(0, 0, rx_, 0, 6.3); c.restore(); c.stroke()
    if flier:
        fx, fy, rot, k = flier
        if fy > SEA - 1800:
            c.save(); c.translate(fx, 2 * SEA - fy); c.scale(1, -.6); c.rotate(rot); c.set_source_rgba(.05, .03, .02, .35 * k * (1 - (SEA - fy) / 1800))
            c.move_to(-560, -300); c.line_to(0, -380); c.line_to(560, -300); c.line_to(0, -100); c.close_path(); c.fill(); c.restore()

def beach(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    if y1 < GY - 200 or (x0 > 1950 and y1 < SEA): return
    c.set_source_rgb(*mix("#7a7480", "#d09060", .34)); c.move_to(x0 - 200, GY)
    for xx in range(int(x0) - 200, min(int(x1) + 200, 1950), 40): c.line_to(xx, ground_y(xx))
    c.line_to(max(x1, 1950) + 400, SEA); c.line_to(max(x1, 1950) + 400, y1 + 400); c.line_to(x0 - 200, y1 + 400); c.close_path(); c.fill()   # (the sea is drawn over the part right of the shoreline)

    g = cairo.LinearGradient(0, GY, 0, GY + 1400); g.add_color_stop_rgba(0, 1, .85, .6, .12); g.add_color_stop_rgba(.4, 0, 0, 0, 0); g.add_color_stop_rgba(1, .1, .05, .05, .45); c.set_source(g); c.rectangle(x0 - 200, GY, x1 - x0 + 400, max(1500, y1 + 400 - GY)); c.fill()
    c.set_source_rgba(.25, .17, .14, .3); c.move_to(SHORE - 260, GY + 60); c.line_to(SHORE - 40, SEA)
    for yy in np.arange(SEA, y1 + 300, 80): c.line_to(SHORE - 60 + (yy - SEA) * .8, yy)
    c.line_to(SHORE - 260 + (y1 + 300 - SEA) * .8 - 260, y1 + 300); c.close_path(); c.fill()                 # wet, darker pebbles by the water
    for bx, h in BOULD:                                                                            # ice boulders
        if x0 - h < bx < x1 + h:
            col = mix("#a8b8c8", "#e0a060", .3); c.set_source_rgb(*col); c.save(); c.translate(bx, GY + 10); c.scale(1.3, 1); c.arc(0, -h * .45, h * .55, math.pi, 2 * math.pi); c.restore(); c.fill()
            c.set_source_rgba(1, .9, .75, .25); c.save(); c.translate(bx + h * .2, GY - h * .55); c.scale(1.2, .7); c.arc(0, 0, h * .22, 0, 6.3); c.restore(); c.fill()
    for x, y, r in PEBB:                                                                           # rounded ice pebbles
        if x0 - 60 < x < x1 + 60 and x < SHORE - 70 + (y - SEA) * .8 and y > ground_y(x):
            c.set_source_rgb(*mix("#8a96a6", "#d89a68", .25 + (r % 7) / 30)); c.save(); c.translate(x, y); c.scale(1, .55); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
            c.set_source_rgba(1, .92, .8, .3); c.save(); c.translate(x - r * .3, y - r * .2); c.scale(1, .5); c.arc(0, 0, r * .35, 0, 6.3); c.restore(); c.fill()

# ------------------------------------------------ you: heated suit, oxygen mask, wings
WINGS_ON = 33.85
MASK_PULSE = 0.0
WB = 0.0                                                                                           # wing billow (gusts of thick air)
def mask(c, x, fy, sc=1.0):
    """A clear full-face oxygen mask: you can still see the face."""
    cx, cy = x, fy - 705 * sc; my = cy + 14 * sc
    c.set_source_rgba(.2, .22, .28, .9); c.set_line_width(7 * sc)
    for sd in (-1, 1): c.move_to(cx + sd * 50 * sc, my - 12 * sc); c.line_to(cx + sd * 94 * sc, cy - 22 * sc); c.stroke()      # strap to the back of the head
    if MASK_PULSE > 0: glow(c, cx, my, 120 * sc, "#9fe8ff", .5 * MASK_PULSE)
    c.set_source_rgba(.85, .95, 1, .18); c.save(); c.translate(cx, my); c.scale(1, .85); c.arc(0, 0, 54 * sc, 0, 6.3); c.restore(); c.fill_preserve()
    c.set_source_rgba(.92, .98, 1, .85); c.set_line_width(6 * sc); c.stroke()
    c.set_source_rgba(1, 1, 1, .6); c.set_line_width(4 * sc); c.new_path(); c.arc(cx - 14 * sc, my - 8 * sc, 36 * sc, 3.5, 4.5); c.stroke()
    c.set_source_rgb(.3, .32, .38); c.arc(cx, my + 50 * sc, 16 * sc, 0, 6.3); c.fill()
    c.set_source_rgb(.25, .27, .32); c.set_line_width(12 * sc); c.move_to(cx + 14 * sc, cy + 120 * sc); c.curve_to(cx + 90 * sc, cy + 160 * sc, cx + 120 * sc, cy + 170 * sc, cx + 110 * sc, cy + 230 * sc); c.stroke()
def heat_lines(c, x, fy, t, sc=1.0, k=1.0):
    p = .6 + .4 * math.sin(t * 5)
    for dx in (-60, -22, 22, 60):
        if k < .5: continue
        c.set_source_rgba(1, .7, .25, (.35 + .6 * k) * p); c.set_line_width((7 + 5 * k) * sc); c.move_to(x + dx * sc, fy - 595 * sc); c.line_to(x + dx * .8 * sc, fy - 385 * sc); c.stroke()
    if k > .5: glow(c, x, fy - 500 * sc, 220 * sc, "#ffb060", .3 * k * p)
def wing(c, x, fy, sc, pose, side, flap=0.0, e=1.0):
    """One wing along the arm: shoulder -> hand -> tip, trailing edge back to the hip, with ribs."""
    H = hands2.hw("man", YOU, x, fy, sc, pose)
    hx, hy = H["L"] if side < 0 else H["R"]
    sx, sy = x + side * SH[0] * sc, fy + SH[1] * sc
    dx, dy = hx - sx, hy - sy; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L
    tx, ty = hx + ux * 420 * sc * e, hy + uy * 420 * sc * e
    px, py = -uy * side, ux * side                                                               # toward the trailing edge
    if py < 0: px, py = -px, -py
    hipx, hipy = x + side * 40 * sc, fy - 330 * sc
    pts = [(sx, sy), (hx, hy), (tx, ty)]
    hipx, hipy = x + side * 40 * sc + (sx - x - side * 40 * sc) * (1 - e), hipy + (sy - hipy) * (1 - e)
    N = 7; edge = []
    for k in range(N + 1):                                                                       # scalloped trailing edge, like feathers
        u = k / N; bx, by = tx + (hipx - tx) * u, ty + (hipy - ty) * u; bul = (math.sin(u * math.pi) * 120 * (1 + WB) + (18 if k % 2 else -10)) * sc * e
        edge.append((bx + px * bul, by + py * bul))
    c.move_to(sx, sy); c.line_to(hx, hy); c.line_to(tx, ty)
    for p in edge[1:]: c.line_to(*p)
    c.close_path()
    g = cairo.LinearGradient(sx, sy, sx + px * 300 * sc, sy + py * 300 * sc); g.add_color_stop_rgba(0, 1, .97, .9, .96); g.add_color_stop_rgba(1, .88, .8, .7, .9)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5 * sc); c.stroke()
    c.set_source_rgba(.6, .5, .44, .55); c.set_line_width(4 * sc)
    for k in range(1, N):                                                                        # battens run straight back from the spar
        u = k / N; ax_, ay_ = sx + (tx - sx) * (1 - u), sy + (ty - sy) * (1 - u); bx_, by_ = edge[k]
        c.move_to(ax_, ay_); c.line_to(ax_ + (bx_ - ax_) * .92, ay_ + (by_ - ay_) * .92); c.stroke()
    c.set_source_rgba(.18, .56, .6, .9); c.set_line_width(14 * sc); c.move_to(sx, sy); c.line_to(tx, ty); c.stroke()   # teal spar along the arm
    c.set_source_rgba(.12, .12, .16, .95); c.set_line_width(12 * sc)                                # straps at the wrist and upper arm
    for f in (.45, .93): mx, my = sx + (hx - sx) * f, sy + (hy - sy) * f; c.move_to(mx - px * 30 * sc, my - py * 30 * sc); c.line_to(mx + px * 30 * sc, my + py * 30 * sc); c.stroke()
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(3 * sc); c.move_to(sx, sy); c.line_to(tx, ty); c.stroke()
def you(c, t, x, fy, sc, exp, pose, rot=0.0, wings=False, flap=0.0, look=None, heat=1.0, fog=0.0):
    acting.LIGHT = dict(x=x + 500, shade=.28, rim=(1, .72, .42), rim_a=.5, rim_w=5)
    c.save()
    if rot: c.translate(x, fy - 480 * sc); c.rotate(rot); c.translate(-x, -(fy - 480 * sc))
    if wings:
        e = 1.0 if wings is True else float(wings)
        for side in (-1, 1): wing(c, x, fy, sc, pose, side, flap, e)
    act(c, "man", YOU, x, fy, sc, t, exp, pose, 1, look_at=look, shadow_w=not rot)
    heat_lines(c, x, fy, t, sc, heat)
    if fog > 0: c.set_source_rgba(1, 1, 1, .45 * fog); c.save(); c.translate(x, fy - 650 * sc); c.scale(1, .5); c.arc(0, 0, 80 * sc, 0, 6.3); c.restore(); c.fill()
    mask(c, x, fy, sc)
    c.restore(); acting.LIGHT = None
def wing_bundle(c, x, y, sc=1.0):
    """The folded wings standing on end, leaning on a rock right beside you."""
    c.save(); c.translate(x, y); c.rotate(-.12)
    c.set_source_rgb(*mix("#8a96a6", "#d09060", .3)); c.move_to(-330, 0); c.curve_to(-340, -260, -200, -380, -90, -360); c.curve_to(10, -340, 40, -200, 30, 0); c.close_path(); c.fill_preserve()
    c.set_source_rgba(.17, .14, .19, .8); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, .9, .75, .22); c.move_to(-280, -60); c.curve_to(-280, -240, -190, -320, -110, -320); c.set_line_width(26); c.stroke()
    for k, dx in enumerate((-34, 10)):
        c.move_to(dx - 38, 0); c.curve_to(dx - 70, -200, dx - 40, -430, dx, -560)
        for j in range(6): yy = -470 + j * 85; c.line_to(dx + 52, yy + 30); c.line_to(dx + 36, yy + 70)    # feather scallops
        c.line_to(dx + 38, 0); c.close_path()
        c.set_source_rgba(.95 - .06 * k, .9 - .06 * k, .82 - .06 * k, 1); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
        c.set_source_rgba(.18, .56, .6, .95); c.set_line_width(12); c.move_to(dx - 30, -10); c.line_to(dx - 4, -540); c.stroke()
        c.set_source_rgba(.6, .5, .44, .55); c.set_line_width(3)
        for j in range(1, 6): c.move_to(dx - 30 + j * 2, -j * 90); c.line_to(dx + 30, -j * 90 + 20); c.stroke()
    c.restore()
def folded_wings(c, x, y, sc=1.0):
    for k, dy in enumerate((0, -26)):
        c.set_source_rgba(.4, .38, .36, 1); c.set_line_width(10 * sc); c.move_to(x - 360 * sc, y + dy - 4); c.line_to(x + 380 * sc, y - 14 * sc + dy); c.stroke()
        c.move_to(x - 360 * sc, y + dy); c.curve_to(x - 120 * sc, y - 70 * sc + dy, x + 160 * sc, y - 60 * sc + dy, x + 380 * sc, y - 10 * sc + dy); c.line_to(x + 340 * sc, y + 14 + dy); c.curve_to(x + 100 * sc, y - 10 * sc + dy, x - 160 * sc, y + dy, x - 360 * sc, y + 20 + dy); c.close_path()
        c.set_source_rgba(.95, .9, .82, 1); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(4); c.stroke()
        c.set_source_rgba(.55, .45, .4, .6); c.set_line_width(3)
        for j in range(1, 7): c.move_to(x - 360 * sc + j * 105 * sc, y - 30 * sc + dy); c.line_to(x - 340 * sc + j * 105 * sc, y + 10 + dy); c.stroke()

# ------------------------------------------------ where you are, time by time
def flight_xy(t):
    """Body centre while flying. Lift off at the waterline at 41.7, reach the hook spot exactly at END, carry on through the opening."""
    if t < 3.5: return 4200 + 179 * t, 2200 + 40 * math.sin(t * 1.7)
    if t >= 41.7:
        u = (t - 41.7) / (END - 41.7); x = SHORE + (4200 - SHORE) * u
        lift = ease(cl((t - 41.7) / 1.4)); y0 = SEA - 480
        return x, y0 + (2200 - y0) * lift + 40 * math.sin((t - END) * 1.7) * lift
    return None
def speed_lines(c, t, v):
    """Wind streaking past while you fly."""
    if not (t < 3.5 or t > 42.3): return
    x0, x1, y0, y1 = view_box(v); c.set_line_cap(1)
    for i in range(26):
        ph = (t * 1.9 + i * .137) % 1; yy = y0 + ((i * 0.618) % 1) * (y1 - y0); xx = x1 - ph * (x1 - x0) * 1.3
        c.set_source_rgba(1, .96, .88, .55 * math.sin(ph * math.pi)); c.set_line_width((4 + 4 * (i % 3)) / v.z); c.move_to(xx, yy); c.line_to(xx + (500 + 200 * (i % 2)) / v.z, yy); c.stroke()
def low_g(c, t):
    """'Gravity's so weak': a pebble you kick floats up and drifts down like a feather. 'The air's so thick': gusts. 'Wings': a glint."""
    gy = ground_y(HX)
    if 34.35 < t < 36.6:
        u = (t - 34.35) / 2.25; px = HX + 120 + 380 * u; py = gy - 30 - 900 * math.sin(math.pi * min(1, u * 1.6)) ** .8 if u < .62 else gy - 30 - 900 * (1 - ease((u - .62) / .38))
        c.save(); c.translate(px, py); c.rotate(t * 2.2); c.set_source_rgb(*mix("#8a96a6", "#d89a68", .3)); c.save(); c.scale(1, .7); c.arc(0, 0, 70, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(6); c.stroke()
        c.set_source_rgba(1, .92, .8, .4); c.arc(-20, -16, 20, 0, 6.3); c.fill(); c.restore()
    if 36.3 < t < 37.4:                                                                            # thick air: gusts you can see
        a = math.sin(math.pi * (t - 36.3) / 1.1); c.set_line_cap(1)
        for i in range(14):
            ph = ((t - 36.3) * 1.6 + i * .21) % 1; yy = gy - 1300 + (i * 97) % 1100; xx = HX + 1100 - 2400 * ph
            c.set_source_rgba(1, .95, .85, .5 * a * math.sin(math.pi * ph)); c.set_line_width(8); c.move_to(xx, yy)
            c.curve_to(xx - 150, yy - 30, xx - 300, yy + 30, xx - 450, yy); c.stroke()
    if 37.1 < t < 37.7:                                                                            # a glint runs out along the wing
        u = (t - 37.1) / .6
        for sd in (-1, 1):
            H = hands2.hw("man", YOU, HX, gy, 1.0, spread(0.0)); hx, hy = H["L"] if sd < 0 else H["R"]; sx, sy = HX + sd * SH[0], gy + SH[1]
            dx, dy = hx - sx, hy - sy; L = math.hypot(dx, dy); gx, gy2 = sx + dx / L * (L + 420) * u, sy + dy / L * (L + 420) * u
            glow(c, gx, gy2, 200, "#ffffff", .9 * math.sin(math.pi * u)); star_icon(c, gx, gy2, 60 * math.sin(math.pi * u) + .1, 1.0)
def hero(c, t, v):
    if t < 3.5 or t >= 41.7:                                                                        # flying
        x, y = flight_xy(t); tt = t if t < 20 else t - END
        fl = math.sin(tt * 5.2) if not (43.0 < t < 47.0 or 51 < t < 54.3) else .35 * math.sin(tt * 2.2)
        q = round(fl * 3) / 3
        you(c, t, x, y + 480, .95, "happy" if 44 < t < 50 else "shocked", spread(q), rot=.55, wings=True, flap=q, look=None)
        return
    if t < 6.85: return                                                                             # (overhead shot)
    if t < 39.3:
        if t < 8.25: ex, po, lk = "unsure", POSE["NERVOUS"], ((2700, 2900) if math.sin((t - 6.85) * 4) > -.3 else (-900, 2700))
        elif t < 9.8: ex, po, lk = "shocked", POSE["POINT_R"], (2900, 3000)
        elif t < 11.1: ex, po, lk = "shocked", POSE["CHEEKS"], None
        elif t < 13.4: ex, po, lk = "shocked", POSE["NERVOUS"], None
        elif t < 16.0: ex, po, lk = "unsure", POSE["CROSS_LOW"], None
        elif t < 17.3: ex, po, lk = "unsure", POSE["LOOKDOWN"], (HX, GY + 400)
        elif t < 19.1: ex, po, lk = "happy", POSE["SHRUG"], None
        elif t < 20.0: ex, po, lk = "smug", POSE["LOOKDOWN"], (HX, GY - 300)
        elif t < 21.2: ex, po, lk = "idle", POSE["HIPS"], None
        elif t < 26.1: ex, po, lk = "shocked", POSE["IDLE"], (HX + 150, -3000)
        elif t < 27.0: ex, po, lk = "unsure", POSE["IDLE"], (HX + 100, 600)
        elif t < 29.0: ex, po, lk = "shocked", POSE["PALM"], (HX + 200, 900)
        elif t < 31.3 and False: pass
        elif t < 32.8: ex, po, lk = "unsure", POSE["PALM"], (HX + 250, 2300)
        elif t < 34.25: ex, po, lk = ("happy" if t < 33.5 else "idle"), (POSE["REACH_DL"] if t < WINGS_ON else spread(-.55)), (HX - 300, GY - 400)
        elif t < 35.5: ex, po, lk = "happy", spread(-.3), None
        elif t < 36.9: ex, po, lk = "idle", spread(round(.45 * math.sin((t - 35.5) * 5) * 3) / 3), None
        elif t < 38.25: ex, po, lk = "idle", spread(round(.7 * math.sin((t - 37.1) * 8) * 3) / 3 if 37.1 < t < 37.95 else 0.0), None
        else: ex, po, lk = "shocked", spread(round(math.sin((t - 38.25) * 7) * 3) / 3), None
        hop = 0.0; lean = -.16 * ease((t - 21.25) / .4) * (1 - ease((t - 22.5) / .3)) if 21.2 < t < 22.9 else 0.0
        global WB, MASK_PULSE
        WB = .45 * math.sin((t - 36.3) * 9) ** 2 * (1 - (t - 36.3) / 1.0) if 36.3 < t < 37.3 else 0.0
        MASK_PULSE = math.sin(math.pi * (t - 20.0) / .9) if 20.0 < t < 20.9 else 0.0
        if 34.3 < t < 35.95: u = (t - 34.3) / 1.65; hop = 300 * math.sin(math.pi * min(1, u)) ** .7            # weak gravity: you float up and drift down
        if 38.3 < t < 39.25: u = (t - 38.3) / .95; hop = 140 * math.sin(math.pi * u)
        wing_e = 0 if t < WINGS_ON else ease(cl((t - WINGS_ON) / .55))
        fog = cl((t - 11.9) / .6) * (1 - ease((t - 17.5) / .6)) if 11.8 < t < 18.2 else 0.0
        you(c, t, HX, ground_y(HX) - hop, 1.0, ex, po, rot=lean, wings=wing_e if t > WINGS_ON else False, look=lk, heat=1.0 if t > 18.6 else .35, fog=fog)
        WB = 0.0; MASK_PULSE = 0.0
        low_g(c, t)
        if 34.3 < t < 35.95 or 38.3 < t < 39.25: c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(HX, ground_y(HX) + 8); c.scale(1, .18); c.arc(0, 0, 150 * (1 - hop / 600), 0, 6.3); c.restore(); c.fill()
        return
    # 39.3-41.7: a run down the beach with wings spread, a few big flaps
    u = (t - 39.3) / 2.4; x = HX + (SHORE - HX) * ease(u * .9 + .1 * u)
    bob = abs(math.sin((t - 39.3) * 9)) * 40; fl = math.sin((t - 40.4) * 7) if t > 40.4 else 0
    ph = ((t - 39.3) * 3.4) % 1
    po = dict(spread(round(fl * 3) / 3), legs="kick") if ph < .5 else dict(spread(round(fl * 3) / 3), legs="walk", walkph=math.pi / 2)
    bob = abs(math.sin((t - 39.3) * math.pi * 3.4)) * 70
    you(c, t, x, ground_y(x) - bob, 1.0, "shocked", po, rot=.24 + .05 * math.sin((t - 39.3) * 9), wings=True)
    for j in range(6):                                                                             # pebbles and dust kicked up behind you
        ph = ((t - 39.3) * 2.2 + j / 6) % 1; dx_ = x - 120 - 420 * ph; dy_ = ground_y(x) - 220 * math.sin(math.pi * ph) * (.6 + .4 * (j % 2))
        c.set_source_rgba(.55, .45, .42, .6 * (1 - ph)); c.arc(dx_, dy_, 30 + 60 * ph, 0, 6.3); c.fill()
        c.set_source_rgb(*mix("#8a96a6", "#d89a68", .3)); c.arc(dx_ + 30, dy_ - 40 * (1 - ph), 16, 0, 6.3); c.fill()
    c.set_line_cap(1)
    for j in range(7):
        ph = ((t - 39.3) * 2.5 + j / 7) % 1; yy = ground_y(x) - 250 - j * 110; xx = x - 500 - 700 * ph
        c.set_source_rgba(1, .95, .85, .5 * math.sin(math.pi * ph)); c.set_line_width(7); c.move_to(xx, yy); c.line_to(xx - 380, yy); c.stroke()

# ------------------------------------------------ beats
RAIN = np.column_stack([RNG.uniform(-1500, 4600, 420), RNG.uniform(0, 1, 420), RNG.uniform(0, 6.3, 420)])
def rain(c, t, v):
    """'Then it starts to rain... methane': drops bigger than any on Earth, falling slowly, like snow."""
    if not 25.9 < t < 33.2: return
    x0, x1, y0, y1 = view_box(v); k = cl((t - 25.95) / .4) * (1 - ease((t - 32.8) / .4)); c.set_line_cap(1)
    r = 9 / v.z + 10
    for sx, ph, wob in RAIN:
        y = -3000 + ((t - 26.3) * 720 + ph * 6400) % 6400; x = sx + 90 * math.sin(t * .8 + wob)
        if not (x0 < x < x1 and y0 < y < y1) or y > ground_y(x): continue
        c.set_source_rgba(1, .93, .8, .75 * k); c.save(); c.translate(x, y); c.scale(1, 1.35); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(1, 1, 1, .55 * k); c.arc(x - r * .3, y - r * .45, r * .3, 0, 6.3); c.fill()
    for i in range(30):                                                                             # rings where they land on the sea
        ph = (t * 1.3 + i * .37) % 1; rx = 1800 + (i * 431) % 5000
        if x0 < rx < x1: c.set_source_rgba(1, .85, .6, .5 * k * (1 - ph)); c.set_line_width(4); c.save(); c.translate(rx, SEA + 10 + (i % 5) * 30); c.scale(1, .25); c.arc(0, 0, 20 + 120 * ph, 0, 6.3); c.restore(); c.stroke()
def frost(c, t):
    if not 11.2 < t < 17.6: return
    k = cl((t - 11.3) / .6) * (1 - ease((t - 17.2) / .4)); gy = ground_y(HX); c.set_line_cap(1)
    for i in range(46):                                                                            # icy flecks drifting in the air
        a = i * 2.39; r = 260 + (i * 37) % 260; x = HX + r * math.cos(a) * .8; y = gy - 520 + r * math.sin(a) * .9 + 40 * math.sin(t * 1.5 + i)
        c.set_source_rgba(.75, .9, 1, .7 * k); c.set_line_width(3)
        for d in range(3): an = d * 1.05 + i; c.move_to(x - 9 * math.cos(an), y - 9 * math.sin(an)); c.line_to(x + 9 * math.cos(an), y + 9 * math.sin(an)); c.stroke()
    spread_ = 120 + 700 * ease((t - 11.5) / 2.5)                                                   # frost creeping over the pebbles
    for i in range(60):
        fx = HX - spread_ + (i * 0.618 % 1) * 2 * spread_; fy = ground_y(fx) + (i * 37) % 60
        c.set_source_rgba(.85, .95, 1, .55 * k); c.set_line_width(4)
        for d in (0, 1.05, 2.1): c.move_to(fx - 14 * math.cos(d), fy - 7 * math.sin(d)); c.line_to(fx + 14 * math.cos(d), fy + 7 * math.sin(d)); c.stroke()
    for j in range(4):                                                                             # your breath puffing out of the mask
        ph = (t * .8 + j * .25) % 1; bx, by = HX + 70 + 80 * ph, gy - 600 - 160 * ph
        c.set_source_rgba(1, 1, 1, .4 * k * (1 - ph)); c.arc(bx, by, 26 + 40 * ph, 0, 6.3); c.fill()
def ghost_suit(c, t):
    if not 16.1 < t < 17.45: return
    k = back(cl((t - 16.15) / .25)) * .85; a = .9 * (1 - ease((t - 17.15) / .3)); x, fy = HX + 400, ground_y(HX + 400)
    if k < .01: return
    c.save(); c.translate(x, fy); c.scale(k, k)
    c.set_source_rgba(.95, .97, 1, a); rr(c, -150, -620, 150, -200, 90); c.fill(); c.arc(0, -720, 135, 0, 6.3); c.fill()
    rr(c, -130, -230, -30, 0, 40); c.fill(); rr(c, 30, -230, 130, 0, 40); c.fill(); rr(c, -230, -600, -140, -300, 45); c.fill(); rr(c, 140, -600, 230, -300, 45); c.fill()
    c.set_source_rgba(.25, .3, .45, a); c.save(); c.translate(0, -720); c.scale(1, .7); c.arc(0, 0, 90, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.6, .65, .75, a); rr(c, -80, -560, 80, -420, 20); c.fill()
    c.set_source_rgba(.95, .2, .15, min(1, a * 1.4)); c.set_line_width(34); c.set_line_cap(1); c.move_to(-190, -870); c.line_to(190, -90); c.move_to(190, -870); c.line_to(-190, -90); c.stroke()
    c.restore()
def air_dots(c, t, v):
    if not 17.3 < t < 19.1: return
    x0, x1, y0, y1 = view_box(v); k = cl((t - 17.35) / .3) * (1 - ease((t - 18.8) / .3))
    for i in range(160):
        x = x0 + ((i * 263) % 1000) / 1000 * (x1 - x0) + 40 * math.sin(t + i); y = y0 + ((i * 541) % 1000) / 1000 * (y1 - y0) + 30 * math.cos(t * 1.3 + i)
        c.set_source_rgba(1, .9, .75, .35 * k); c.arc(x, y, 5, 0, 6.3); c.fill()
def sun_ring(c, t, v):
    if not 23.5 < t < 26.2: return
    zr = 1 / v.z; k = back(cl((t - 23.6) / .2))
    if k > .01:
        c.set_source_rgba(1, .82, .35, .95); c.set_line_width(5 * zr); c.arc(SUN[0], SUN[1], (90 + 8 * math.sin(t * 6)) * k * zr, 0, 6.3); c.stroke()
def life(c, t, v):
    """'...where some scientists think something might even live': something faint glows under the surface."""
    if not 45.5 < t < 47.4: return
    k = cl((t - 45.6) / .4) * (1 - ease((t - 47.0) / .35))
    for i in range(6):
        x = 2700 + i * 260 + 60 * math.sin(t * 1.5 + i); y = SEA + 220 + (i % 3) * 120
        glow(c, x, y, 220, "#7af0d0", .3 * k); c.set_source_rgba(.6, 1, .85, .3 * k); c.save(); c.translate(x, y); c.rotate(.3 * math.sin(t + i)); c.scale(2.2, .6); c.arc(0, 0, 40, 0, 6.3); c.restore(); c.fill()
    if k > .05: c.save(); c.translate(3250, SEA - 320); c.scale(1 / v.z, 1 / v.z); tag(c, 0, 0, "LIFE?", k, 64, "#7af0d0"); c.restore()
def dragonfly(c, t, v):
    """NASA's Dragonfly: a car-sized eight-rotor drone, landing on Titan in 2034."""
    if not 47.2 < t < 51.6: return
    u = ease(cl((t - 47.25) / .8)); x, _ = flight_xy(t); x += 1050 - 520 * u + (900 * ease((t - 50.9) / .7) if t > 50.9 else 0)
    y = 900 + 650 * u - (700 * ease((t - 50.9) / .7) if t > 50.9 else 0)
    if 49.9 < t < 51.2:                                                                            # scanning the sea below
        sa = ease((t - 49.95) / .3) * (1 - ease((t - 50.9) / .3)); sw = 220 * math.sin(t * 3)
        c.move_to(x - 30, y + 80); c.line_to(x + 30, y + 80); c.line_to(x + sw + 420, SEA + 200); c.line_to(x + sw - 420, SEA + 200); c.close_path()
        c.set_source_rgba(.6, 1, .9, .22 * sa); c.fill(); c.set_source_rgba(.6, 1, .9, .5 * sa); c.save(); c.translate(x + sw, SEA + 200); c.scale(1, .16); c.arc(0, 0, 420, 0, 6.3); c.restore(); c.fill()
    c.push_group(); c.save(); c.translate(x, y); c.rotate(-.06 + .03 * math.sin(t * 2)); c.scale(.55, .55)
    for sx in (-560, 560):                                                                          # far rotor pair (behind the body)
        c.set_source_rgb(.45, .46, .5); c.move_to(0, -250); c.line_to(sx, -300); c.set_line_width(20); c.stroke()
        for dy in (-370, -260): c.set_source_rgba(.85, .88, .92, .35); c.save(); c.translate(sx, dy); c.scale(1, .12); c.arc(0, 0, 250, 0, 6.3); c.restore(); c.fill()
    glow(c, 0, 0, 900, "#fff0d8", .12)
    for sx in (-820, 820):                                                                          # rotor arms + spinning rotors (top and bottom)
        c.set_source_rgb(.35, .36, .4); c.rectangle(sx * .5 - 20, -200, sx * .5 + 40 if sx > 0 else 40, 26); c.fill()
        c.set_source_rgb(.35, .36, .4); c.move_to(0, -190); c.line_to(sx, -190); c.set_line_width(28); c.stroke()
        for dy in (-260, -130):
            c.set_source_rgba(.85, .88, .92, .45); c.save(); c.translate(sx, dy); c.scale(1, .12); c.arc(0, 0, 330, 0, 6.3); c.restore(); c.fill()
            c.set_source_rgba(.2, .2, .24, .8); c.set_line_width(10); c.move_to(sx - 330 * math.cos(t * 40), dy); c.line_to(sx + 330 * math.cos(t * 40), dy); c.stroke()
        c.set_source_rgb(.3, .3, .34); c.rectangle(sx - 14, -270, 28, 150); c.fill()
    poly(c, [(-620, -170), (620, -170), (680, -40), (640, 110), (-640, 110), (-680, -40)], "#e8e2d4", 8)
    poly(c, [(-620, -170), (620, -170), (600, -110), (-600, -110)], "#c9a243", 6)
    poly(c, [(-680, -40), (-900, -10), (-900, 70), (-640, 110)], "#9aa2aa", 6)                     # power unit at the back
    for lx in (-420, 420): c.set_source_rgb(.3, .3, .34); c.set_line_width(18); c.move_to(lx, 110); c.line_to(lx + (40 if lx > 0 else -40), 300); c.stroke(); c.move_to(lx - 120, 300); c.line_to(lx + 160, 300); c.stroke()
    c.set_source_rgb(.15, .2, .3); c.arc(380, -20, 46, 0, 6.3); c.fill(); c.set_source_rgba(.6, .85, 1, .6); c.arc(392, -32, 16, 0, 6.3); c.fill()
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(.62)
    zr = 1 / v.z; k = back(cl((t - 47.75) / .25)) * (1 - ease((t - 51.2) / .25))
    if k > .01: c.save(); c.translate(x - 60, y - 330); c.scale(k * zr, k * zr); tag(c, 0, 0, "CAR-SIZED · NUCLEAR-POWERED", 1.0, 50, "#ffffff"); c.restore()
def sea_label(c, t, v):
    zr = 1 / v.z
    k = back(cl((t - 9.45) / .25)) * (1 - ease((t - 10.95) / .2))
    if k > .01:
        c.save(); c.translate(2450, SEA - 700); c.scale(k * zr, k * zr); tag(c, 0, 0, "METHANE + ETHANE", 1.0, 64, "#ffcf6a"); c.restore()
        c.set_source_rgba(1, .82, .35, .9 * k); c.set_line_width(6 * zr); c.move_to(2850, SEA - 620); c.line_to(2850, SEA - 120); c.stroke()

# ------------------------------------------------ overhead: you lying on the pebbles, waking up
OV = (-20000, 3000); OVR = -.3
_O = np.random.default_rng(5)
OPEB = np.column_stack([_O.uniform(-21200, -18600, 900), _O.uniform(1700, 4300, 900), _O.uniform(14, 44, 900), _O.uniform(0, 1, 900)])
def ov_world(c, t, v):
    x0, x1, y0, y1 = view_box(v)
    c.set_source_rgb(*mix("#4a4650", "#a86a40", .3)); c.rectangle(x0 - 50, y0 - 50, x1 - x0 + 100, y1 - y0 + 100); c.fill()
    for x, y, r, s in OPEB[(OPEB[:, 0] > x0 - 50) & (OPEB[:, 0] < x1 + 50) & (OPEB[:, 1] > y0 - 50) & (OPEB[:, 1] < y1 + 50)]:
        c.set_source_rgba(.12, .08, .08, .35); c.save(); c.translate(x + r * .15, y + r * .2); c.scale(1, .75); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgb(*mix("#7a8494", "#c8885a", .2 + .3 * s)); c.save(); c.translate(x, y); c.scale(1, .75); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(1, .92, .8, .14); c.arc(x - r * .3, y - r * .3, r * .28, 0, 6.3); c.fill()
    ex = -19600 + 30 * math.sin(t * 1.1)                                                             # the gas sea's edge, lapping, just past your feet
    g = cairo.LinearGradient(ex, 0, ex + 500, 0); g.add_color_stop_rgb(0, .4, .25, .14); g.add_color_stop_rgb(.2, .16, .1, .07); g.add_color_stop_rgb(1, .08, .05, .04)
    c.set_source(g); c.move_to(ex, y0 - 100)
    for yy in range(int(y0) - 100, int(y1) + 120, 60): c.line_to(ex + 25 * math.sin(yy / 90 + t * 1.4), yy)
    c.line_to(x1 + 100, y1 + 120); c.line_to(x1 + 100, y0 - 100); c.close_path(); c.fill()
    c.set_source_rgba(1, .85, .6, .35); c.set_line_width(6); c.move_to(ex, y0 - 100)
    for yy in range(int(y0) - 100, int(y1) + 120, 60): c.line_to(ex + 25 * math.sin(yy / 90 + t * 1.4), yy)
    c.stroke()
    c.save(); c.translate(*OV); c.rotate(OVR); c.translate(-OV[0], -OV[1])
    folded_wings(c, -20260, 3110, .8)
    c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(OV[0] + 14, OV[1] - 400); c.scale(1, 3.2); c.arc(0, 0, 135, 0, 6.3); c.restore(); c.fill()
    ex_ = "sleep" if t < 4.25 else ("shocked" if t < 5.6 else "unsure")
    po = dict(L=(25, 20, False), R=(25, 20, False)) if t < 4.4 else (POSE["CHEEKS"] if t < 5.6 else POSE["IDLE"])
    acting.LIGHT = dict(x=OV[0] + 400, shade=.25, rim=(1, .72, .42), rim_a=.45, rim_w=4)
    act(c, "man", YOU, OV[0], OV[1], 1.0, t, ex_, po, 1, shadow_w=False); heat_lines(c, OV[0], OV[1], t, 1.0, .35); mask(c, OV[0], OV[1], 1.0)
    acting.LIGHT = None
    c.restore()

# ------------------------------------------------ camera: one beach, no cuts (a blink when you wake, one angle change)
F1 = (4230, 2290, .8)
CAMK = [(0, *F1), (3.4, 4830, 2240, .96), (3.55, OV[0] + 40, OV[1] - 300, 1.15), (6.75, OV[0] + 60, OV[1] - 330, 1.3),
        (6.85, 900, 2250, .3), (8.2, 1000, 2260, .31), (9.3, 2250, 2350, .34), (10.9, 2350, 2360, .36),
        (11.7, HX + 80, 2560, .95), (12.45, HX + 60, 2345, 2.1), (13.3, HX + 70, 2360, 2.0), (13.9, HX + 120, 2560, .95), (16.0, HX + 140, 2620, .9),
        (17.3, HX, 2380, 1.4), (18.9, HX - 20, 2450, 1.05), (19.9, HX + 10, 2340, 1.5), (21.2, HX + 10, 2330, 1.62),
        (21.9, HX + 20, 2520, 1.3), (22.7, 2300, -1500, .5), (25.6, 2420, -1560, .55), (26.55, 1800, 2150, .4), (28.9, HX + 300, 2440, .58),
        (29.6, HX + 120, 2420, 1.25), (30.15, HX + 1000, 2380, 1.1), (32.35, HX + 1080, 2360, 1.15), (32.8, HX + 120, 2430, 1.2), (33.5, HX - 200, 2620, .85), (33.8, HX - 180, 2580, .95), (34.15, HX - 120, 2470, 1.25), (34.45, HX - 40, 2520, .85),
        (35.0, HX + 120, 2300, .55), (36.2, HX + 160, 2250, .56), (36.8, HX + 260, 2520, .62), (37.5, HX + 40, 2380, .64), (38.2, HX, 2420, .6), (38.6, HX - 40, 2300, .58),
        (39.4, HX + 300, 2550, .62), (41.6, SHORE + 100, 2400, .55), (43.0, 2280, 2250, .56), (45.0, 2560, 2250, .57), (47.0, 3050, 2250, .58),
        (48.6, 3450, 1750, .43), (50.8, 3650, 1800, .44), (52.3, 3800, 2100, .3), (54.4, 3950, 2150, .32), (55.5, *F1), (END, *F1)]
JUMPS = (6.85,)
def blink(t):
    """Waking up: a blink to black at 3.4-3.75 and the eyes opening onto the overhead shot."""
    if 3.38 < t < 3.55: return ease((t - 3.38) / .17)
    if 3.55 <= t < 4.4: return 1 - ease((t - 3.6) / .7)
    return 0.0
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        if 3.4 < t < 3.55: x, y, z = OV[0] + 40, OV[1] - 300, 1.15
        if 6.75 < t < 6.85: x, y, z = 900, 2250, .3
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.25, z), 0)
CAM = Cam()

def world(c, t, v):
    if v.x < -10000: ov_world(c, t, v); return
    sky(c, v, t); sun_ring(c, t, v)
    far_shore(c, v, t)
    beach(c, v, t)
    fxy = flight_xy(t) if (t < 3.5 or t >= 41.7) else None
    sea(c, v, t, (fxy[0], fxy[1], .55, 1.0) if fxy else None); life(c, t, v)
    if t < WINGS_ON: wing_bundle(c, HX - 300, ground_y(HX - 300) + 4)
    rain(c, t, v); air_dots(c, t, v); frost(c, t); ghost_suit(c, t); speed_lines(c, t, v)
    hero(c, t, v)
    dragonfly(c, t, v); sea_label(c, t, v)
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI
def card(c, x0, y0, x1, y1, a=1.0): rr(c, x0, y0, x1, y1, 32); c.set_source_rgba(.08, .04, .03, .82 * a); c.fill()
def thermometer(c, t):
    if not 11.3 < t < 16.0: return
    a = ease((t - 11.35) / .25) * (1 - ease((t - 15.8) / .2)); x = 800; y0, y1 = 420, 1120
    card(c, 690, 360, 910, 1210, a)
    rr(c, x - 22, y0, x + 22, y1, 22); c.set_source_rgba(1, 1, 1, .9 * a); c.fill()
    lev = 1 - .95 * ease((t - 11.45) / .7); c.set_source_rgba(.45, .75, 1, a); rr(c, x - 14, y0 + (y1 - y0) * (1 - lev), x + 14, y1 - 6, 14); c.fill(); c.arc(x, y1 + 30, 40, 0, 6.3); c.fill()
    outline_text(c, "TITAN", x, 1185, 34, "#9fd0ff", 5); outline_text(c, f"{int(-180 * ease((t - 11.45) / .7))}°C", x, y0 + (y1 - y0) * (1 - lev) - 30, 46, "#9fd0ff", 7)
    if t > 13.5:
        k = back(cl((t - 13.5) / .25)); ey = y0 + (y1 - y0) * .5
        if k > .01: c.set_source_rgba(1, .82, .35, a); c.set_line_width(8); c.move_to(x - 50, ey); c.line_to(x + 50, ey); c.stroke(); c.save(); c.translate(520, 290); c.scale(k, k); tag(c, 0, 0, "EARTH'S COLDEST: -89°C", 1.0, 46, "#ffcf6a"); c.restore()
def nosuit(c, t):
    if not 16.1 < t < 17.4: return
    k = back(cl((t - 16.15) / .2)); a = 1 - ease((t - 17.2) / .2)
    c.save(); c.translate(540, 360); c.scale(k, k); card(c, -200, -130, 200, 130, a)
    c.set_source_rgba(.85, .88, .95, a); c.arc(0, -10, 70, 0, 6.3); c.fill(); c.set_source_rgba(.2, .25, .35, a); c.save(); c.scale(1, .7); c.arc(0, -20, 46, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.95, .2, .15, a); c.set_line_width(16); c.set_line_cap(1); c.move_to(-90, -100); c.line_to(90, 80); c.stroke()
    text(c, "NO SPACESUIT", 0, 105, 34, (1, 1, 1)); c.restore()
def gauge(c, t):
    if not 17.45 < t < 21.1: return
    a = ease((t - 17.5) / .25) * (1 - ease((t - 20.9) / .2)); cx, cy = 540, 380
    card(c, 200, 230, 880, 700 if t > 19.0 else 580, a)
    c.set_source_rgba(1, 1, 1, .9 * a); c.set_line_width(10); c.new_path(); c.arc(cx, cy + 60, 130, math.pi, 2 * math.pi); c.stroke()
    ang = math.pi + math.pi * (.3 + .35 * ease((t - 17.6) / .7))
    c.set_source_rgba(1, .45, .3, a); c.set_line_width(10); c.set_line_cap(1); c.move_to(cx, cy + 60); c.line_to(cx + 120 * math.cos(ang), cy + 60 + 120 * math.sin(ang)); c.stroke()
    text(c, "PRESSURE: 1.5× EARTH", cx, cy + 140, 54, (1, .85, .45))
    if t > 18.8:
        for lab, ta, yy in (("+ HEATED SUIT", 19.15, 600), ("+ OXYGEN MASK", 20.0, 664)):
            k = cl((t - ta) / .2)
            if k > 0: text(c, lab, cx, yy, 50, (.7 + .3 * k, 1, .7 + .3 * k))
def sun_tag(c, t):
    if 23.6 < t < 24.15: tag(c, 540, 1160, "THE SUN", cl((t - 23.65) / .2), 56, "#ffffff")
def pov_palm(c, t):
    """First person: rain drifting down like snow, one drop (about a centimetre) lands in your open palm."""
    if not 30.2 < t < 32.6: return
    u = ease((t - 30.22) / .35) * (1 - ease((t - 32.3) / .3)); bx, by = 540, 1190 + 700 * (1 - u)
    for i in range(14):                                                                            # near drops falling slowly past your eyes
        ph = (t * .32 + i * .137) % 1; xx = 120 + (i * 613) % 860; yy = -60 + ph * 2000; r = 7 + (i % 4) * 3
        c.set_source_rgba(.96, .9, .8, .9); c.save(); c.translate(xx, yy); c.scale(1, 1.25); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(.45, .25, .15, .5); c.set_line_width(2.5); c.stroke()
        c.set_source_rgba(1, 1, 1, .9); c.arc(xx - r * .3, yy - r * .4, r * .3, 0, 6.3); c.fill()
    top = YOU["top"]; sk = YOU["skin"]
    c.save(); c.translate(bx, by)
    OL = (.17, .14, .19)
    c.set_source_rgb(*top); rr(c, -140, 150, 140, 1100, 70); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(7); c.stroke()
    c.set_source_rgb(*(q * .75 for q in top)); rr(c, -146, 140, 146, 205, 30); c.fill_preserve(); c.set_source_rgb(*OL); c.stroke()
    c.set_line_cap(1)
    def hand_shape(w):
        c.set_line_width(w)
        for fx, fl in ((-78, 44), (-27, 58), (27, 56), (78, 42)): c.move_to(fx, -30); c.line_to(fx * 1.1, -30 - fl); c.stroke()     # fingers, foreshortened (palm up)
        c.move_to(-110, 50); c.line_to(-200, 0); c.stroke()                                        # thumb
    c.set_source_rgb(*OL); hand_shape(60); c.save(); c.translate(0, 40); c.scale(1, .6); c.arc(0, 0, 137, 0, 6.3); c.restore(); c.fill()   # outline pass
    c.set_source_rgb(*sk); hand_shape(46)
    c.save(); c.translate(0, 40); c.scale(1, .6); c.arc(0, 0, 130, 0, 6.3); c.restore(); c.fill()   # palm
    c.set_source_rgba(1, .85, .7, .35); c.save(); c.scale(1, .7); c.arc(-10, 40, 80, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.55, .32, .22, .35); c.set_line_width(4); c.new_path(); c.arc(-20, 70, 70, 3.6, 5.3); c.stroke()  # palm crease
    c.restore()
    k = cl((t - 30.45) / .95)                                                                      # the one drop you watch land
    if t < 31.4:
        dx_, dy_ = 560 - 40 * k, 330 + (by + 10 - 330) * ease(k * .9 + .1 * k)
        glow(c, dx_, dy_, 50, "#fff4e0", .5); c.set_source_rgba(.96, .92, .84, 1); c.save(); c.translate(dx_, dy_); c.scale(1, 1.25); c.arc(0, 0, 14, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(.45, .25, .15, .7); c.set_line_width(3); c.stroke()
        c.set_source_rgba(1, 1, 1, .95); c.arc(dx_ - 4, dy_ - 6, 4, 0, 6.3); c.fill()
    else:
        w = cl((t - 31.4) / .5)
        if w < 1:
            c.set_source_rgba(1, .96, .88, .8 * (1 - w)); c.set_line_width(4); c.save(); c.translate(520, by + 20); c.scale(1, .45); c.arc(0, 0, 20 + 60 * w, 0, 6.3); c.restore(); c.stroke()
            for d in range(7): an = math.pi + d * math.pi / 6; c.set_source_rgba(1, .96, .88, .9 * (1 - w)); c.arc(520 + math.cos(an) * 55 * w, by + 10 + math.sin(an) * 70 * w + 40 * w * w, 5, 0, 6.3); c.fill()
        c.set_source_rgba(1, .97, .9, .55); c.save(); c.translate(520, by + 22); c.scale(1, .45); c.arc(0, 0, 22, 0, 6.3); c.restore(); c.fill()   # a little bead of methane in your palm
def pov_glove(c, t):
    """First person: your own hand reaching up at a sun dim enough to look straight at."""
    if not 22.7 < t < 24.25: return
    u = ease((t - 22.72) / .5) * (1 - ease((t - 24.0) / .25)); bx, by = 1180 - 440 * u, 2150 - 1130 * u
    ang = math.atan2(bx - 1260, 2250 - by)
    c.save(); c.translate(bx, by); c.rotate(ang)
    top = YOU["top"]; c.set_source_rgb(*top); rr(c, -95, 120, 95, 1200, 60); c.fill()               # sleeve
    c.set_source_rgb(*(q * .75 for q in top)); rr(c, -100, 110, 100, 170, 30); c.fill()              # cuff
    sk = YOU["skin"]; c.set_source_rgb(*sk); rr(c, -78, -60, 78, 130, 50); c.fill()             # palm
    c.set_line_cap(1); c.set_line_width(38)
    for fx, fl in ((-56, 120), (-19, 150), (19, 145), (56, 115)): c.move_to(fx, -40); c.line_to(fx * 1.15, -40 - fl); c.stroke()   # fingers
    c.move_to(-70, 70); c.line_to(-150, -10); c.stroke()                                           # thumb
    c.set_source_rgba(1, .8, .55, .25); rr(c, -60, -40, 0, 100, 30); c.fill()                       # warm light on the palm
    c.restore()
def sun_inset(c, t):
    """'...hundreds of times dimmer than at home': the Sun from Earth vs the Sun from Titan."""
    if not 24.15 < t < 26.1: return
    a = ease((t - 24.2) / .25) * (1 - ease((t - 25.9) / .2)); card(c, 180, 1000, 900, 1320, a)
    glow(c, 360, 1130, 150, "#fffbe8", .9 * a); c.set_source_rgba(1, 1, .95, a); c.arc(360, 1130, 62, 0, 6.3); c.fill()
    glow(c, 720, 1130, 70, "#ffd9a0", .25 * a); c.set_source_rgba(1, .9, .75, .35 * a); c.arc(720, 1130, 34, 0, 6.3); c.fill()
    text(c, "FROM EARTH", 360, 1275, 46, (1, 1, 1)); text(c, "FROM TITAN", 720, 1275, 46, (1, .85, .6))
def rain_tags(c, t):
    if 27.6 < t < 29.05:                                                                          # "Not water." -> "Methane."
        k = back(cl((t - 27.62) / .2)); meth = t > 28.35; c.save(); c.translate(540, 360); c.scale(k, k)
        if k > .01:
            card(c, -130, -150, 130, 140, 1.0)
            c.set_source_rgba(*((1, .7, .35) if meth else (.45, .75, 1)), 1); c.move_to(0, -110); c.curve_to(60, -30, 80, 10, 80, 40); c.arc(0, 40, 80, 0, math.pi); c.curve_to(-80, 10, -60, -30, 0, -110); c.fill()
            if meth: outline_text(c, "CH4", 0, 52, 52, "#ffffff", 7)
            else: c.set_source_rgb(.95, .2, .15); c.set_line_width(20); c.set_line_cap(1); c.move_to(-95, -95); c.line_to(95, 120); c.stroke()
        c.restore()
    if not 29.6 < t < 32.8: return
    a = ease((t - 29.65) / .25) * (1 - ease((t - 32.6) / .2))
    card(c, 200, 180, 880, 530, a)
    for x, r, lab in ((380, 18, "EARTH"), (700, 34, "TITAN")):
        c.set_source_rgba(.75, .9, 1, a); c.save(); c.translate(x, 300); c.scale(1, 1.3); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        text(c, lab, x, 395, 48, (1, 1, 1))
    if t > 31.2: k = cl((t - 31.2) / .2); text(c, "FALLS 5× SLOWER", 540, 480, 50, (1, .82 * k + .18, .45))
def fly_cards(c, t):
    if 34.6 < t < 38.3:
        a = ease((t - 34.65) / .25) * (1 - ease((t - 38.1) / .2)); card(c, 160, 210, 920, 420, a)
        if t > 34.7: text(c, "GRAVITY: 1/7 OF EARTH'S", 540, 290, 50, (1, 1, 1))
        if t > 35.7: text(c, "AIR: 4× DENSER", 540, 370, 50, (1, .82, .45))
def km_counter(c, t):
    if not 52.6 < t < 55.0: return
    a = ease((t - 52.65) / .2) * (1 - ease((t - 54.8) / .2)); n = int(1e9 * ease((t - 52.7) / .9))
    card(c, 110, 190, 970, 470 if t > 53.7 else 400, a); text(c, "FROM HOME", 540, 250, 44, (1, 1, 1))
    if t > 53.7: text(c, "LIGHT TAKES OVER AN HOUR", 540, 430, 46, (.75, .9, 1))
    outline_text(c, f"{n:,}" + ("+" if n >= 1e9 else "") + " KM", 540, 345, 76, "#ffcf6a", 10)
def titan_tag(c, t):
    if 6.25 < t < 8.15: tag(c, 540, 330, "BIGGER THAN THE PLANET MERCURY", cl((t - 6.3) / .2), 50, "#ffcf6a")
def U_world(c, t):
    titan_tag(c, t); thermometer(c, t); gauge(c, t); pov_glove(c, t); pov_palm(c, t); sun_inset(c, t); sun_tag(c, t); rain_tags(c, t); fly_cards(c, t); km_counter(c, t)
    b = blink(t)
    if b > 0: c.set_source_rgba(0, 0, 0, b); c.paint()
def title(c):
    rr(c, 60, 60, 1020, 300, 36); c.set_source_rgba(.04, .06, .15, .82); c.fill()
    outline_text(c, "YOU COULD FLY HERE", 540, 172, 86, "#ffcf6a", 12)
    outline_text(c, "ON TITAN · NO ENGINE, JUST ARMS", 540, 258, 46, "#ffffff", 8)

# ------------------------------------------------ captions
PHRASES = ["There's a moon", "where you could fly", "just by flapping", "your arms.", "And you just", "woke up on it.", "You're lying on a beach", "on Titan,", "Saturn's biggest moon,",
           "and the sea", "in front of you", "is liquid natural gas.", "It's minus", "one hundred and eighty", "degrees.", "Colder than anywhere", "on Earth", "has ever been.",
           "But you don't need", "a spacesuit.", "The air's thicker", "than Earth's,", "so a heated suit", "and an oxygen mask", "will do.", "You look up.", "The sky is orange,",
           "and the sun", "is hundreds of times", "dimmer than at home.", "Then it starts", "to rain.", "Not water.", "Methane.", "The drops are bigger", "than any on Earth,",
           "and they fall slowly,", "like snow.", "Now the part", "you came for.", "Gravity's so weak", "and the air's so thick", "that with wings", "on your arms...", "you can fly.",
           "A run down the beach,", "a few big flaps,", "and your feet", "leave the ground.", "You glide over", "a sea of gas", "where some scientists think", "something might even live.",
           "In twenty thirty-four,", "NASA's Dragonfly drone", "will arrive", "to start looking.", "But right now,", "it's just you,", "a billion kilometres", "from home,", "flying...", "because..."]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    c.save(); r = karaoke(c, t, WORDS, CAP, END, y=1420, maxw=760); c.restore(); return r

TITLE_UNTIL = 2.2
SHOTS = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
_base = CC.make_frame(SHOTS, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
        if sp > 40 and not (3.3 < t < 3.7 or 6.7 < t < 6.95): img = cv2.blur(img, (int(min(16, sp * .15)) | 1, 1))
        if sv > 40 and not (3.3 < t < 3.7 or 6.7 < t < 6.95): img = cv2.blur(img, (1, int(min(9, sv * .08)) | 1))
        for T in JUMPS:
            d = t - T
            if 0 <= d < .14: img = cv2.blur(img, (9, 9))
    img = Q.grade(np.ascontiguousarray(img), 0.0)
    if t < END - .35:
        for T in (11.77, 27.06, 38.38, 42.08): img = punch(img, t, T)
    img = np.ascontiguousarray(img)
    if t < END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        U_world(c, t)
        if t >= TITLE_UNTIL: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/ti.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "titan", "/home/claude/titan_v.mp4", only)
