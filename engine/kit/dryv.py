"""This valley may not have seen rain in 2 million years (McMurdo Dry Valleys). ONE PLACE + REAL SCALE + EVERY LINE SHOWN.
python3 dryv.py sheet t1 t2 ... | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import qtonight as Q
from qtonight import (cairo, H_, acting, CC, act, POSE, glow, punch, karaoke, tag, outline_text, text, guy, kf, cl,
                      ease, back, rr, poly, mix, _mute, star_icon, np, cv2, HERO)
import hands2
Q.dawn_k = lambda t: 0.0

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/dryv/words.json"))]
END = 57.95
GY = 3000; HX = 0; SNOWX = 600; SX = 2400; SCX = 7400
YOU = dict(HERO, top=H_("#d23a2e"), top2=H_("#f4e9dc"), pants=H_("#2c3346"), shoe=H_("#3b302a"))        # red expedition parka
SCI1 = dict(HERO, top=H_("#f2b630"), top2=H_("#3a3a3a"), pants=H_("#30384a"), hair=H_("#6b4a2e"))
SCI2 = dict(HERO, top=H_("#2f7fbf"), top2=H_("#f4e9dc"), pants=H_("#262c3a"), skin=H_("#8d5a3c"), hair=H_("#1c1410"))
POSE["UMB"] = dict(L=(20, 10, False), R=(28, 160, False))
POSE["UMB_FEEL"] = dict(L=(55, 75, False), R=(28, 160, False))
POSE["PALM"] = dict(L=(20, 10, False), R=(55, 75, False))
POSE["BRACE"] = dict(L=(35, 95, True), R=(35, 95, True))
RNG = np.random.default_rng(23)

def view_box(v, pad=1.1): return v.x - 540 / v.z * pad, v.x + 540 / v.z * pad, v.y - 960 / v.z * pad, v.y + 960 / v.z * pad
SKY = [(-7000, "#24548f"), (-2500, "#3f78b8"), (600, "#80aedb"), (2300, "#c4dcf0"), (GY, "#e6eef5")]
def sky_col(y):
    if y <= SKY[0][0]: return H_(SKY[0][1])
    for (ya, ca), (yb, cb) in zip(SKY, SKY[1:]):
        if y < yb: return mix(ca, cb, (y - ya) / (yb - ya))
    return H_(SKY[-1][1])
VC = (HX + 140, 1330)                                                                              # the cloud whose rain never reaches the ground

# ------------------------------------------------ sky + the far ice sheet and mountains (parallax, so the valley feels kilometres wide)
def sky(c, v, t):
    x0, x1, y0, y1 = view_box(v); yb = min(y1, GY + 40)
    if yb > y0:
        g = cairo.LinearGradient(x0, y0, x0, yb)
        for k in range(9): yy = y0 + (yb - y0) * k / 8; g.add_color_stop_rgb(k / 8, *sky_col(yy))
        c.set_source(g); c.rectangle(x0, y0, x1 - x0, yb - y0); c.fill()
    sx, sy = -2600, 1500                                                                           # low polar sun
    if x0 - 900 < sx < x1 + 900 and y0 - 900 < sy < y1 + 900:
        glow(c, sx, sy, 900, "#fff3d8", .35); glow(c, sx, sy, 260, "#ffffff", .7); c.set_source_rgb(1, 1, .96); c.arc(sx, sy, 95, 0, 6.3); c.fill()
    for i, (cx, cy, w) in enumerate(((-3400, -600, 1500), (2600, -1500, 1900), (7200, -300, 1600), (11000, -1100, 1800))):   # thin high cloud
        cx2 = cx + 25 * t
        if x0 - w < cx2 < x1 + w and y0 - 500 < cy < y1 + 500:
            c.set_source_rgba(1, 1, 1, .28)
            for dx, dy, r in ((-.4, .1, .36), (0, -.05, .5), (.42, .08, .38)): c.save(); c.translate(cx2 + dx * w, cy + dy * w * .3); c.scale(1, .2); c.arc(0, 0, r * w, 0, 6.3); c.restore(); c.fill()

def grit(c, t, v):
    """Fast dry grit blowing across the foreground (hook + loop), so the first second is never still."""
    if not (t < 4.4 or t > 55.4): return
    x0, x1, y0, y1 = view_box(v); tt = t % END
    for i in range(36):
        ph = (tt * 1.1 + i * .0731) % 1; xx = x0 - 300 + ph * (x1 - x0 + 600); yy = GY + 120 + (i * 113) % 1300
        c.set_source_rgba(.38, .28, .2, .75); c.save(); c.translate(xx, yy); c.scale(2.6, 1); c.arc(0, 0, 9 + (i % 4) * 5, 0, 6.3); c.restore(); c.fill()
def virga(c, t, v):
    """A grey cloud right over you. Its rain streaks fade out in the dry air long before they reach the ground."""
    x0, x1, y0, y1 = view_box(v); cx, cy = VC
    if not (x0 - 1600 < cx < x1 + 1600 and y0 - 900 < cy < y1 + 1800): return
    tt = t % END; c.set_line_cap(1)
    for i in range(60):
        ph = (tt * 1.6 + i * .217) % 1; xx = cx - 700 + (i * 26.3) % 1400 - 40 * ph; ya = cy + 160 + ph * 340
        if ph < .78:
            a = .9 * (1 - ph / .78) ** .7
            c.set_source_rgba(.62, .72, .88, a); c.save(); c.translate(xx, ya); c.scale(1, 1.5); c.arc(0, 0, 14, 0, 6.3); c.restore(); c.fill()     # fat drops...
            c.set_source_rgba(.6, .7, .86, .5 * a); c.set_line_width(6); c.move_to(xx, ya - 20); c.line_to(xx + 6, ya - 80); c.stroke()
        else:
            w = (ph - .78) / .22; c.set_source_rgba(1, 1, 1, .8 * (1 - w)); c.arc(xx, ya + 10, 30 + 80 * w, 0, 6.3); c.fill()          # ...puff into steam above the umbrella
    g = cairo.LinearGradient(0, cy + 150, 0, cy + 560); g.add_color_stop_rgba(0, .45, .5, .62, .35); g.add_color_stop_rgba(1, .55, .6, .7, 0)   # the grey veil of rain that never arrives
    c.set_source(g); c.move_to(cx - 760, cy + 150); c.line_to(cx + 760, cy + 150); c.line_to(cx + 620, cy + 560); c.line_to(cx - 640, cy + 560); c.close_path(); c.fill()
    for dx, dy, r, k in ((-560, 40, 300, .5), (-220, -60, 380, .56), (180, -30, 360, .52), (520, 50, 280, .48), (0, 90, 420, .42)):
        c.set_source_rgb(k, k + .03, k + .08); c.save(); c.translate(cx + dx, cy + dy); c.scale(1, .55); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
    for dx, dy, r in ((-300, -120, 200), (160, -110, 220)):
        c.set_source_rgba(1, 1, 1, .45); c.save(); c.translate(cx + dx, cy + dy); c.scale(1, .45); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()

_R = np.random.default_rng(31)
RIDGE = []                                                                                         # far ridge: peaks, and saddles where the ice sheet spills through
for i in range(110):
    lx = -14000 + i * 300 + _R.uniform(-80, 80)
    if i % 9 in (3, 4): h = _R.uniform(1050, 1250)                                               # a saddle (glacier gap)
    elif i % 3 == 0: h = _R.uniform(2100, 2900)
    else: h = _R.uniform(1300, 1900)
    RIDGE.append((lx, h))
GAPS = [i for i in range(len(RIDGE) - 1) if i % 9 == 3]
MID = [(-9000 + i * 520 + RNG.uniform(-150, 150), RNG.uniform(150, 330)) for i in range(60)]
def far_layers(c, v, t):
    """Screen-space parallax: the ice sheet + mountains far away (glaciers spill through the gaps and stop), then the nearer valley wall."""
    yh = 960 + (GY - v.y) * v.z
    if yh < -50: return
    c.save(); c.identity_matrix()
    z1 = .5 * v.z ** .3; p1 = .16
    def X(lx, z, p): return 540 + (lx - v.x * p) * z
    pl = yh - 1250 * z1
    g = cairo.LinearGradient(0, pl - 500 * z1, 0, yh); g.add_color_stop_rgb(0, *H_("#f4f8fc")); g.add_color_stop_rgb(1, *H_("#d8e6f3"))
    c.set_source(g); c.rectangle(-10, pl - 520 * z1, 1100, yh - pl + 520 * z1); c.fill()                   # the ice sheet behind everything
    c.set_source_rgba(.6, .72, .86, .5); c.set_line_width(max(1, 5 * z1)); c.move_to(-10, pl - 480 * z1); c.line_to(1100, pl - 480 * z1); c.stroke()
    pts = [(X(lx, z1, p1), h) for lx, h in RIDGE]
    c.set_source_rgb(*H_("#6c574a")); c.move_to(-20, yh)
    for sx, h in pts:
        if -800 < sx < 1900: c.line_to(sx, yh - h * z1)
    c.line_to(1100, yh); c.close_path(); c.fill()
    for (sx, h), (sx2, h2) in zip(pts, pts[1:]):                                                   # shaded faces + snow on the high peaks
        if not (-600 < sx < 1700): continue
        if h > h2: c.set_source_rgba(.2, .15, .15, .28); c.move_to(sx, yh - h * z1); c.line_to(sx2, yh - h2 * z1); c.line_to(sx2 - 40 * z1, yh); c.line_to(sx + 60 * z1, yh); c.close_path(); c.fill()
        if h > 2000:
            c.set_source_rgb(*H_("#f6f9fc")); c.move_to(sx - 130 * z1, yh - (h - 320) * z1); c.line_to(sx, yh - h * z1); c.line_to(sx + 120 * z1, yh - (h - 300) * z1)
            c.line_to(sx + 40 * z1, yh - (h - 210) * z1); c.line_to(sx - 30 * z1, yh - (h - 280) * z1); c.close_path(); c.fill()
    c.set_source_rgba(.18, .13, .12, .35); c.set_line_width(max(1, 18 * z1))
    for k in (0, 1):
        yy = yh - (420 + 230 * k) * z1; c.move_to(-10, yy)
        for xx in range(-10, 1110, 60): c.line_to(xx, yy + 14 * z1 * math.sin(xx / 90 + k + v.x * p1 * z1 / 90))
        c.stroke()
    for gi in GAPS:                                                                                # glaciers: the ice sheet spills over a pass... and stops dead
        (la, ha), (lb, hb) = RIDGE[gi], RIDGE[gi + 1]; xa, xb = X(la, z1, p1) - 190 * z1, X(lb, z1, p1) + 190 * z1
        if xb < -400 or xa > 1500: continue
        ys = yh - min(ha, hb) * z1 + 10 * z1; end_ = yh - 430 * z1; mx = (xa + xb) / 2 + 30 * z1; hw = (xb - xa) / 2
        L = [(xa, ys)]
        for k in range(1, 9):
            u = k / 9; w = hw * (1 - .38 * u); L.append((mx - w + 14 * z1 * math.sin(k * 2.1 + gi), ys + (end_ - ys) * u))
        R_ = [(mx + hw * (1 - .38 * (k / 9)) + 14 * z1 * math.sin(k * 1.7 + gi), ys + (end_ - ys) * k / 9) for k in range(8, 0, -1)]
        c.move_to(*L[0])
        for p_ in L[1:]: c.line_to(*p_)
        c.line_to(mx - hw * .62, end_); c.line_to(mx + hw * .62, end_)
        for p_ in R_: c.line_to(*p_)
        c.line_to(xb, ys); c.close_path()
        g = cairo.LinearGradient(0, ys, 0, end_); g.add_color_stop_rgb(0, *H_("#f2f7fc")); g.add_color_stop_rgb(1, *H_("#d6e4f0")); c.set_source(g); c.fill()
        c.set_source_rgb(*H_("#cfe0f0")); c.move_to(mx - hw * .62, end_); c.line_to(mx + hw * .62, end_); c.line_to(mx + hw * .58, end_ + 90 * z1); c.line_to(mx - hw * .6, end_ + 90 * z1); c.close_path(); c.fill()   # the blunt ice cliff where it stops
        c.set_source_rgb(*H_("#5c4a3e")); c.move_to(mx - hw * .8, end_ + 90 * z1); c.line_to(mx + hw * .8, end_ + 90 * z1); c.line_to(mx + hw * .7, end_ + 150 * z1); c.line_to(mx - hw * .75, end_ + 150 * z1); c.close_path(); c.fill()   # the rock ledge holding it back
        c.set_source_rgba(.35, .5, .7, .55); c.set_line_width(max(1, 3 * z1))
        for k in range(4): yy = ys + (end_ - ys) * (k + 1) / 5; c.move_to(mx - hw * .45, yy); c.line_to(mx - hw * .1, yy + 18 * z1); c.move_to(mx + hw * .05, yy + 6 * z1); c.line_to(mx + hw * .4, yy - 8 * z1); c.stroke()   # crevasses
        if GL_HI > 0:                                                                              # arrows sliding down the ice... and stopping dead
            for k in range(2):
                ph = min(1, ((GL_T - 20.5) * .9 + k * .45)); ay = ys + (end_ - ys) * (.2 + .7 * max(0, ph))
                c.set_source_rgba(1, .82, .25, GL_HI); c.move_to(mx + (k - .5) * hw * .5 - 40 * z1, ay - 60 * z1); c.line_to(mx + (k - .5) * hw * .5 + 40 * z1, ay - 60 * z1); c.line_to(mx + (k - .5) * hw * .5, ay); c.close_path(); c.fill()
            c.set_source_rgba(.95, .25, .2, GL_HI); c.set_line_width(8); c.move_to(mx - hw * .75, end_ + 125 * z1); c.line_to(mx + hw * .75, end_ + 125 * z1); c.stroke()
        c.set_source_rgba(.45, .42, .42, 0); c.set_line_width(max(1, 7 * z1))
        for f in (-.35, .3):
            c.move_to(mx + hw * f, ys + 10 * z1)
            for k in range(1, 10): u = k / 9; c.line_to(mx + hw * f * (1 - .38 * u) + 6 * z1 * math.sin(k + f * 9), ys + (end_ - ys) * u)
            c.stroke()
    z2 = .78 * v.z ** .55; p2 = .42                                                                 # nearer valley wall: low brown slopes with dolerite bands
    c.set_source_rgb(*H_("#8d6c53")); c.move_to(-20, yh)
    for lx, h in MID:
        sx = X(lx, z2, p2)
        if -600 < sx < 1700: c.line_to(sx, yh - h * z2)
    c.line_to(1100, yh); c.close_path(); c.fill()
    c.set_source_rgba(.22, .16, .14, .3); c.set_line_width(max(1, 16 * z2)); c.move_to(-10, yh - 190 * z2)
    for xx in range(-10, 1110, 60): c.line_to(xx, yh - 190 * z2 + 10 * z2 * math.sin(xx / 70 + v.x * p2 * z2 / 70))
    c.stroke()
    g = cairo.LinearGradient(0, yh - 260 * z2, 0, yh); g.add_color_stop_rgba(0, .95, .9, .85, 0); g.add_color_stop_rgba(1, .95, .9, .85, .3); c.set_source(g); c.rectangle(-10, yh - 260 * z2, 1100, 260 * z2); c.fill()
    c.restore()
GL_HI = 0.0; GL_T = 0.0

# ------------------------------------------------ the valley floor: brown gravel, frost-cracked polygons, wind-carved boulders
PEBB = sorted([(x, GY + d, 10 + d * .08 + RNG.uniform(0, 12)) for x, d in zip(RNG.uniform(-6000, 12000, 1500), RNG.uniform(0, 1400, 1500) ** 1.0)], key=lambda p: p[1])
BOULD = [(-700, 120, 260), (1500, 60, 340), (-1700, 300, 420), (3700, 90, 300), (4700, 260, 380), (8600, 120, 320), (-3300, 180, 360), (9300, 200, 420)]
POLY_ROWS = [GY + d for d in (25, 70, 135, 225, 345, 505, 715, 985, 1330)]
def ground(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    if y1 < GY - 100: return
    g = cairo.LinearGradient(0, GY, 0, GY + 1600); g.add_color_stop_rgb(0, *H_("#b99878")); g.add_color_stop_rgb(.35, *H_("#9a7658")); g.add_color_stop_rgb(1, *H_("#6e523e"))
    c.set_source(g); c.rectangle(x0 - 200, GY, x1 - x0 + 400, max(1600, y1 + 400 - GY)); c.fill()
    c.set_source_rgba(.32, .22, .16, .4)                                                           # patterned ground: frost cracks, bigger as they come closer
    for k, ya in enumerate(POLY_ROWS):
        if ya > y1 + 200: break
        w = 2 + k * 1.1; c.set_line_width(w); sp = 260 + k * 220
        c.move_to(x0 - 300, ya)
        for xx in np.arange(x0 - 300, x1 + 300, 120): c.line_to(xx, ya + 8 * math.sin(xx / 170 + k))
        c.stroke()
        yb = POLY_ROWS[k + 1] if k + 1 < len(POLY_ROWS) else ya + 500
        off = (k * 137) % sp
        for xx in np.arange(math.floor((x0 - off) / sp) * sp + off, x1 + sp, sp):
            c.move_to(xx, ya); c.line_to(xx + 40 * math.sin(xx), yb); c.stroke()
    for bx, d, h in BOULD:                                                                         # ventifacts: faceted, wind-polished boulders
        by = GY + d
        if x0 - h * 1.5 < bx < x1 + h * 1.5 and by < y1 + h:
            c.set_source_rgb(*H_("#5e4a3e")); c.move_to(bx - h * .9, by); c.line_to(bx - h * .7, by - h * .55); c.line_to(bx - h * .1, by - h * .82); c.line_to(bx + h * .6, by - h * .6); c.line_to(bx + h * .95, by); c.close_path(); c.fill()
            c.set_source_rgba(1, .92, .8, .22); c.move_to(bx - h * .7, by - h * .55); c.line_to(bx - h * .1, by - h * .82); c.line_to(bx - h * .15, by - h * .2); c.close_path(); c.fill()
            c.set_source_rgba(0, 0, 0, .18); c.save(); c.translate(bx, by + 6); c.scale(1, .16); c.arc(0, 0, h, 0, 6.3); c.restore(); c.fill()
    for x, y, r in PEBB:
        if x0 - 60 < x < x1 + 60 and y < y1 + 60:
            c.set_source_rgb(*mix("#4e3e34", "#a88a6e", .3 + (r % 7) / 14)); c.save(); c.translate(x, y); c.scale(1, .55); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()

def snow_patch(c, t):
    """The little snow that ever lands... gone straight to vapour before it can melt."""
    if t < 6.4: return
    s = 1.0 if t < 27.4 else max(0.0, 1 - ease((t - 27.4) / 3.6))
    if s > .01:
        c.save(); c.translate(SNOWX, GY + 95); c.scale(s, s)
        c.set_source_rgb(*H_("#f4f8fc"))
        for dx, dy, r in ((-150, 0, 150), (20, -10, 180), (190, 5, 130), (-40, 20, 120)): c.save(); c.translate(dx, dy); c.scale(1, .28); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(.55, .7, .88, .45); c.save(); c.translate(60, 22); c.scale(1, .18); c.arc(0, 0, 200, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(.6, .8, 1, .7); c.save(); c.translate(380, 40); c.scale(1, .2); c.arc(0, 0, 120, 0, 6.3); c.restore(); c.fill()     # a frozen puddle
        c.restore()
    if 27.5 < t < 31.6:                                                                            # vapour wisps rising off it
        k = math.sin(math.pi * (t - 27.5) / 4.1)
        for i in range(10):
            ph = ((t - 27.5) * .7 + i * .1) % 1; xx = SNOWX - 200 + i * 48 + 60 * math.sin(t * 2 + i) + 220 * ph; yy = GY + 60 - 520 * ph
            c.set_source_rgba(1, 1, 1, .35 * k * (1 - ph)); c.save(); c.translate(xx, yy); c.rotate(-.5); c.scale(1, .35); c.arc(0, 0, 40 + 110 * ph, 0, 6.3); c.restore(); c.fill()

# ------------------------------------------------ the katabatic wind
def wind(c, t, v):
    if not 22.2 < t < 31.8: return
    a = ease((t - 22.3) / .6) * (1 - ease((t - 31.2) / .6)); warm = ease((t - 27.1) / 1.4)
    col = mix("#e8f4ff", "#ffc27a", warm); c.set_line_cap(1)
    x0, x1, y0, y1 = view_box(v)
    for i in range(22):                                                                            # ribbons pouring down off the ice and racing across the floor
        ph = (t * .55 + i * .137) % 1; yy = GY - 120 - (i * 53) % 900
        xa = x0 - 600 + ph * (x1 - x0 + 1600); L = 700 + (i % 4) * 260
        c.set_source_rgba(*col, .5 * a * math.sin(math.pi * ph)); c.set_line_width(10 + (i % 3) * 6)
        c.move_to(xa - L, yy - 260 * (1 - ph)); c.curve_to(xa - L * .6, yy - 120 * (1 - ph), xa - L * .3, yy, xa, yy + 10 * math.sin(t * 6 + i)); c.stroke()
    for i in range(40):                                                                            # grit skittering along the ground
        ph = (t * 1.3 + i * .071) % 1; xx = x0 - 200 + ph * (x1 - x0 + 400); yy = GY - 10 - (i * 17) % 160 + 40 * math.sin(ph * 9 + i)
        c.set_source_rgba(.45, .35, .28, .7 * a); c.arc(xx, yy, 6 + (i % 3) * 3, 0, 6.3); c.fill()

# ------------------------------------------------ you
def goggles(c, x, fy, sc=1.0):
    cy = fy - 705 * sc
    c.set_source_rgb(.15, .15, .2); c.set_line_width(12 * sc); c.move_to(x - 92 * sc, cy - 52 * sc); c.line_to(x + 92 * sc, cy - 52 * sc); c.stroke()
    for sd in (-1, 1):
        rr(c, x + sd * 46 * sc - 34 * sc, cy - 82 * sc, x + sd * 46 * sc + 34 * sc, cy - 30 * sc, 18 * sc); c.set_source_rgb(.95, .55, .2); c.fill_preserve()
        c.set_source_rgb(.15, .15, .2); c.set_line_width(6 * sc); c.stroke()
        c.set_source_rgba(1, 1, 1, .55); c.arc(x + sd * 46 * sc - 12 * sc, cy - 66 * sc, 8 * sc, 0, 6.3); c.fill()
def umbrella(c, x, fy, sc, pose, k=1.0):
    H = hands2.hw("man", YOU, x, fy, sc, pose)
    if not H: return
    hx, hy = H["R"]; top = hy - 600 * sc
    c.set_source_rgb(.2, .2, .25); c.set_line_width(11 * sc); c.move_to(hx, hy + 70 * sc); c.line_to(hx, top); c.stroke()
    c.new_path(); c.arc(hx - 26 * sc, hy + 70 * sc, 26 * sc, 0, math.pi); c.stroke()                 # the hooked handle
    R = 340 * sc * k
    c.move_to(hx - R, top + 60 * sc)
    for i in range(6): xa = hx - R + (i + .5) * R / 3; c.curve_to(xa - R / 8, top + 20 * sc, xa + R / 8, top + 20 * sc, hx - R + (i + 1) * R / 3, top + 60 * sc)
    c.curve_to(hx + R * .9, top - 150 * sc, hx + R * .3, top - 230 * sc, hx, top - 240 * sc); c.curve_to(hx - R * .3, top - 230 * sc, hx - R * .9, top - 150 * sc, hx - R, top + 60 * sc)
    c.close_path(); c.set_source_rgb(*H_("#2b58c8")); c.fill_preserve(); c.set_source_rgba(.1, .1, .2, 1); c.set_line_width(5 * sc); c.stroke()
    c.set_source_rgba(1, 1, 1, .28); c.set_line_width(4 * sc)
    for f in (-.66, 0, .66): c.move_to(hx, top - 240 * sc); c.line_to(hx + f * R, top + 40 * sc); c.stroke()
def umbrella_ground(c, x, y):
    c.save(); c.translate(x, y); c.rotate(-.08)
    c.set_source_rgb(*H_("#2b58c8")); c.move_to(-300, -14); c.line_to(120, -40); c.line_to(120, 6); c.close_path(); c.fill()
    c.set_source_rgb(.2, .2, .25); c.set_line_width(10); c.move_to(-340, -6); c.line_to(220, -24); c.stroke(); c.new_path(); c.arc(240, -2, 22, 3.6, 6.3); c.stroke()
    c.restore()
def lips_crack(c, x, fy, t, sc=1.0):
    if not 31.8 < t < 33.5: return
    k = ease((t - 31.9) / .5); cy = fy - 705 * sc + 4 * sc
    c.set_source_rgba(1, .93, .9, .45 * k); c.save(); c.translate(x, cy + 4 * sc); c.scale(1, .3); c.arc(0, 0, 30 * sc, 0, 6.3); c.restore(); c.fill()   # pale, dry lips
    c.set_source_rgba(.55, .15, .12, .8 * k); c.set_line_width(2.5 * sc)
    for dx in (-12, 9): c.move_to(x + dx * sc, cy - 2 * sc); c.line_to(x + (dx + 3) * sc, cy + 4 * sc); c.line_to(x + (dx - 1) * sc, cy + 9 * sc); c.stroke()
    for i in range(5): c.set_source_rgba(1, 1, 1, .7 * k); c.arc(x - 20 * sc + i * 10 * sc, cy + (3 + 4 * (i % 2)) * sc, 2.2 * sc, 0, 6.3); c.fill()   # dry flakes
def you(c, t, x, fy, sc, exp, pose, rot=0.0, look=None, umb=False, flap=0.0):
    acting.LIGHT = dict(x=x - 700, shade=.26, rim=(1, .96, .9), rim_a=.55, rim_w=5)
    c.save()
    if rot: c.translate(x, fy); c.rotate(rot); c.translate(-x, -fy)
    act(c, "man", YOU, x, fy, sc, t, exp, pose, 1, look_at=look, shadow_w=not rot)
    goggles(c, x, fy, sc); lips_crack(c, x, fy, t, sc)
    if False:
        c.set_source_rgba(.55, .12, .1, .9 * flap); c.set_line_cap(1)
        for k in range(3):
            yy = fy - (520 - k * 90) * sc; ph = math.sin(t * 22 + k * 2)
            c.set_line_width(26 * sc); c.move_to(x + 70 * sc, yy); c.curve_to(x + 130 * sc, yy - 20 * sc * ph, x + 170 * sc, yy + 20 * sc * ph, x + 220 * sc, yy + 6 * sc * ph); c.stroke()
    if umb: umbrella(c, x, fy, sc, pose)
    if umb and pose is POSE["UMB_FEEL"]:                                                            # a drop over your palm... gone to steam
        H = hands2.hw("man", YOU, x, fy, sc, pose)
        if H:
            hx, hy = H["L"]; ph = (t * 1.3) % 1
            if ph < .6: c.set_source_rgba(.62, .72, .88, .95); c.save(); c.translate(hx, hy - 420 + 300 * ph); c.scale(1, 1.5); c.arc(0, 0, 14, 0, 6.3); c.restore(); c.fill()
            else: w = (ph - .6) / .4; c.set_source_rgba(1, 1, 1, .85 * (1 - w)); c.arc(hx, hy - 240, 26 + 60 * w, 0, 6.3); c.fill()
    c.restore(); acting.LIGHT = None

def hero(c, t, v):
    x0, x1, _, _ = view_box(v)
    if not (x0 - 700 < HX < x1 + 700):
        if 6.4 <= t < 55.6: umbrella_ground(c, HX - 330, GY + 40)
        return
    umb = t < 6.45 or t >= 55.6
    if not umb: umbrella_ground(c, HX - 330, GY + 40)
    rot = 0.0; flap = 0.0; fy = GY
    if umb: ex, po, lk = "unsure", (POSE["UMB_FEEL"] if 1.1 < t < 3.5 else POSE["UMB"]), ((VC[0], VC[1] + 300) if not 1.1 < t < 3.5 else (-600, GY - 300))
    elif t < 8.6: ex, po, lk = "unsure", POSE["NERVOUS"], ((2600, 2600) if math.sin((t - 6.5) * 3.2) > 0 else (-2600, 2600))
    elif t < 11.1: ex, po, lk = "idle", POSE["SHRUG"], (HX + 900, GY + 200)
    elif t < 12.3: ex, po, lk = "shocked", POSE["CHEEKS"], None
    elif t < 14.6: ex, po, lk = "unsure", POSE["POINT_R"], (SX, GY - 100)
    elif t < 20.3: ex, po, lk = "unsure", POSE["PALM"], None
    elif t < 22.3: ex, po, lk = "idle", POSE["IDLE"], (-6000, 600)
    elif t < 26.95:
        ex, po, lk = "shocked", POSE["BRACE"], (-3000, GY - 400); rot = -.2 * ease((t - 22.4) / .4) + .05 * math.sin(t * 9); flap = 0.0
    elif t < 31.75:
        ex, po, lk = ("unsure" if t < 29.5 else "shocked"), POSE["POINT_R"] if t < 29.5 else POSE["CHEEKS"], (SNOWX, GY + 60); rot = -.06 * (1 - ease((t - 30.5) / .8)); flap = 1 - ease((t - 30.8) / .8)
    elif t < 33.45: ex, po, lk = "unsure", POSE["IDLE"], None
    elif t < 34.6: ex, po, lk = "shocked", POSE["POINT_R"], (SX, GY)
    else: ex, po, lk = "unsure", POSE["IDLE"], (SX, GY)
    sx_ = 40 * math.sin(t * 6.5) if 22.6 < t < 26.9 else 0.0                                         # staggering in the gust
    you(c, t, HX + sx_, fy, 1.0, ex, po, rot=rot, look=lk, umb=umb, flap=flap)

# ------------------------------------------------ the seal (whole, dried out, not gory) and its ghost crawling inland
def seal(c, x, y, sc, t, ghost=0.0, hump=0.0):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    if ghost: c.push_group()
    if not ghost: c.set_source_rgba(0, 0, 0, .2); c.save(); c.translate(40, 8); c.scale(1, .14); c.arc(0, 0, 640, 0, 6.3); c.restore(); c.fill()
    lift = 40 * hump
    body = [(-560, -90), (-470, -230 - lift), (-250, -300 - lift), (60, -290 - lift * 1.4), (360, -210 - lift), (560, -110), (640, -40), (560, 0), (-520, 0)]
    c.move_to(-600, -60)
    c.curve_to(-620, -190, -520, -250 - lift, -380, -270 - lift); c.curve_to(-120, -320 - lift, 200, -300 - lift * 1.4, 420, -190 - lift)
    c.curve_to(560, -120, 680, -60, 650, -10); c.curve_to(560, 10, -400, 14, -560, 0); c.close_path()
    g = cairo.LinearGradient(0, -320, 0, 0); g.add_color_stop_rgb(0, *H_("#8c8173")); g.add_color_stop_rgb(1, *H_("#5f564c")); c.set_source(g); c.fill_preserve()
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(6); c.stroke()
    c.set_source_rgba(.95, .9, .8, .35)                                                             # pale, dried patches
    for dx, dy, r in ((-200, -200, 50), (60, -230, 38), (260, -160, 44), (-40, -120, 30)): c.save(); c.translate(dx, dy); c.scale(1.4, .7); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.3, .26, .22, .55); c.set_line_width(4)
    for dx in (-330, -260, -190): c.move_to(dx, -255); c.curve_to(dx + 10, -200, dx - 10, -130, dx + 5, -70); c.stroke()   # dry wrinkles
    c.set_source_rgb(*H_("#544a40")); c.move_to(-130, -20); c.curve_to(-60, 30, 40, 40, 60, 10); c.curve_to(20, -10, -60, -20, -130, -20); c.fill()   # front flipper
    c.move_to(560, -40); c.line_to(700, -110); c.line_to(690, 10); c.close_path(); c.fill()                                               # tail flippers
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.move_to(-470, -170); c.curve_to(-455, -160, -440, -160, -425, -172); c.stroke()  # closed eye
    c.arc(-585, -95, 9, 0, 6.3); c.fill()                                                           # nose
    c.set_line_width(2.5)
    for k in range(3): c.move_to(-560, -80 + k * 10); c.line_to(-650, -95 + k * 18); c.stroke()      # whiskers
    if ghost: c.pop_group_to_source(); c.paint_with_alpha(ghost)
    c.restore()
def seal_scene(c, t, v):
    x0, x1, _, _ = view_box(v)
    if x0 - 1400 < SX < x1 + 1400 and t > 12.5: seal(c, SX, GY + 70, 1.0, t)
    if 12.9 < t < 14.7 and x0 < SX + 800:                                                          # "what's lying up ahead?"
        k = back(cl((t - 12.95) / .3)); zr = 1 / v.z
        if k > .01:
            c.save(); c.translate(SX - 150, GY - 520); c.scale(k * zr * .9, k * zr * .9)
            c.set_source_rgba(.85, .15, .1, .9); c.set_line_width(10); c.arc(0, 160, 180, 0, 6.3); c.stroke(); outline_text(c, "?", 0, -40, 160, "#ffffff", 14); c.restore()
    if 42.7 < t < 48.2:                                                                            # its track from the sea, and a ghost of it crawling in
        a = ease((t - 42.8) / .6) * (1 - ease((t - 47.8) / .4)); c.set_line_cap(1)
        c.set_source_rgba(.28, .2, .15, .75 * a); c.set_line_width(34); c.set_dash([70, 50])
        c.move_to(SX + 700, GY + 60)
        for xx in range(SX + 700, 14000, 300): c.line_to(xx, GY + 60 - 30 * math.sin(xx / 900))
        c.stroke(); c.set_dash([])
        u = ease(cl((t - 43.3) / 4.0)); gx = 6400 - (6400 - SX - 1500) * u
        if t < 47.6:
            seal(c, gx, GY + 60 - 30 * math.sin(gx / 900), .8, t, ghost=a, hump=abs(math.sin(t * 5)))


# ------------------------------------------------ the scientists practising for Mars
def rover(c, x, y, t):
    c.save(); c.translate(x, y)
    c.set_source_rgba(0, 0, 0, .2); c.save(); c.translate(0, 6); c.scale(1, .12); c.arc(0, 0, 520, 0, 6.3); c.restore(); c.fill()
    for wx in (-330, 0, 330):
        c.set_source_rgb(.18, .18, .22); c.arc(wx, -80, 80, 0, 6.3); c.fill(); c.set_source_rgb(.55, .56, .6); c.arc(wx, -80, 34, 0, 6.3); c.fill()
    c.set_source_rgb(.4, .4, .45); c.set_line_width(16); c.move_to(-330, -80); c.line_to(-160, -190); c.line_to(0, -80); c.move_to(160, -190); c.line_to(330, -80); c.stroke()
    rr(c, -420, -330, 420, -170, 22); c.set_source_rgb(*H_("#eef0f2")); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*H_("#2f4a7a")); rr(c, -400, -360, 400, -330, 8); c.fill()                     # solar panel
    c.set_source_rgb(.4, .4, .45); c.set_line_width(14); c.move_to(250, -330); c.line_to(250, -620); c.stroke()
    rr(c, 190, -700, 330, -610, 16); c.set_source_rgb(*H_("#eef0f2")); c.fill(); c.set_source_rgb(.1, .12, .18); c.arc(300, -655, 22, 0, 6.3); c.fill()   # camera head
    sw = .5 + .5 * math.sin((t - 49.5) * 2.4) if 49.4 < t < 52.3 else 0                              # the robot arm scooping soil
    ax, ay = -420, -230; ex_, ey_ = ax - 330, ay + 100 + 120 * sw
    c.set_line_width(14); c.move_to(ax, ay); c.line_to(ax - 150, ay - 90 + 60 * sw); c.line_to(ex_, ey_); c.stroke()
    c.set_source_rgb(.55, .56, .6); c.move_to(ex_ - 40, ey_); c.line_to(ex_ + 30, ey_); c.line_to(ex_ + 10, ey_ + 50); c.line_to(ex_ - 50, ey_ + 40); c.close_path(); c.fill()
    if sw > .7: c.set_source_rgba(.45, .32, .24, .9); [c.arc(ex_ - 10 + 30 * math.sin(i), ey_ + 70 + 30 * i, 10, 0, 6.3) or c.fill() for i in range(3)]
    c.restore()
def scientists(c, t, v):
    x0, x1, _, _ = view_box(v)
    if not (x0 - 1500 < SCX < x1 + 1500): return
    rover(c, SCX, GY + 40, t)
    acting.LIGHT = dict(x=SCX - 1500, shade=.26, rim=(1, .96, .9), rim_a=.5, rim_w=5)
    act(c, "man", SCI1, SCX - 640, GY + 10, 1.0, t, "happy" if 50.5 < t < 52.5 else "unsure", POSE["CROSS_LOW"] if t < 50.5 else POSE["CHEER"], 3, look_at=(SCX - 700, GY + 60))
    act(c, "man", SCI2, SCX + 660, GY + 30, 1.0, t, "unsure", POSE["HIPS"] if t < 50.2 else POSE["FISTS_UP"], 4, look_at=(SCX - 300, GY - 60))
    acting.LIGHT = None

# ------------------------------------------------ camera: one continuous take
F1 = (HX + 100, 2250, .78)
CAMK = [(0, *F1), (2.2, HX + 80, 2300, .86), (3.9, HX + 160, 2380, .66), (4.5, HX + 700, 1450, .2), (6.3, HX + 1000, 1400, .19),
        (7.2, HX + 80, 2600, 1.0), (8.5, HX + 250, 2720, .72), (10.9, HX + 720, 2650, .5), (12.4, HX + 900, 2640, .44), (14.3, HX + 1050, 2660, .4),
        (14.9, HX + 1000, 2450, .85), (20.0, HX + 1080, 2440, .88),
        (21.0, HX + 300, 1600, .24), (22.0, HX + 200, 1700, .26),
        (22.9, HX + 120, 2480, .72), (24.8, HX + 60, 2520, .8), (26.6, HX + 200, 2560, .7),
        (27.6, SNOWX - 300, 2770, .85), (31.2, SNOWX - 280, 2780, .88),
        (32.0, HX + 5, 2330, 3.6), (33.3, HX + 5, 2332, 3.8),
        (34.2, SX + 30, 2840, .62), (36.6, SX + 30, 2850, .66),
        (37.5, SX - 330, 2930, 1.5), (39.3, SX - 310, 2925, 1.6), (39.75, SX + 20, 2880, .7), (42.3, SX + 30, 2870, .68),
        (43.1, SX + 40, 2860, .62), (45.1, SX + 60, 2850, .64), (45.9, SX + 1500, 2740, .46), (47.9, SX + 2500, 2720, .44),
        (49.0, SCX, 2700, .56), (52.0, SCX + 60, 2720, .6),
        (53.6, SCX - 2500, 1500, .33), (55.4, SCX - 4200, 1450, .32), (56.4, HX + 300, 2250, .44), (END, *F1)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        sh = 6 * math.sin(t * 37) * (1 if 22.6 < t < 26.8 else 0)
        return CC.View(x + 2 * math.sin(t * .9) + sh, y + 2 * math.sin(t * 1.1), max(.15, z), 0)
CAM = Cam()

def world(c, t, v):
    global GL_HI, GL_T
    GL_HI = min(1, 4 * math.sin(math.pi * cl((t - 20.4) / 1.9))) if 20.4 < t < 22.3 else 0.0; GL_T = t
    sky(c, v, t); far_layers(c, v, t); virga(c, t, v)
    ground(c, v, t); snow_patch(c, t)
    seal_scene(c, t, v); scientists(c, t, v); grit(c, t, v)
    wind(c, t, v)
    hero(c, t, v)
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI
def card(c, x0, y0, x1, y1, a=1.0): rr(c, x0, y0, x1, y1, 32); c.set_source_rgba(.04, .06, .15, .84 * a); c.fill()
def pov_palm(c, t):
    """First person: your gloved... no, bare hand held out. Nothing falls. A few flakes drift down and fizzle to vapour just above your palm."""
    if not 14.75 < t < 20.3: return
    u = ease((t - 14.78) / .35) * (1 - ease((t - 20.0) / .3)); bx, by = 560 + 300 * (1 - u), 1000 + 800 * (1 - u)
    top = YOU["top"]; sk = YOU["skin"]; OL = (.17, .14, .19)
    c.save(); c.translate(bx, by); c.rotate(-.55)
    c.set_source_rgb(*top); rr(c, -150, 160, 150, 1300, 80); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(7); c.stroke()
    c.set_source_rgb(.95, .92, .88); rr(c, -156, 150, 156, 215, 30); c.fill_preserve(); c.set_source_rgb(*OL); c.stroke()
    c.set_line_cap(1)
    def hand_shape(w):
        c.set_line_width(w)
        for fx, fl in ((-78, 44), (-27, 58), (27, 56), (78, 42)): c.move_to(fx, -30); c.line_to(fx * 1.1, -30 - fl); c.stroke()
        c.move_to(-112, 40); c.line_to(-160, -20); c.stroke()
    c.set_source_rgb(*OL); hand_shape(60); c.save(); c.translate(0, 40); c.scale(1, .62); c.arc(0, 0, 137, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*sk); hand_shape(46); c.save(); c.translate(0, 40); c.scale(1, .62); c.arc(0, 0, 130, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(1, .9, .8, .3); c.save(); c.translate(-10, 40); c.scale(1, .5); c.arc(0, 0, 80, 0, 6.3); c.restore(); c.fill()
    c.restore()
    for j, (x0_, t0) in enumerate(((470, 16.4), (640, 16.9), (540, 17.5), (700, 18.0))):         # big flakes... gone before they land
        k = cl((t - t0) / 1.3); fy = 300 + (by - 330 - 300) * k; fx = x0_ + 50 * math.sin(k * 6 + j)
        if 0 < k < .9:
            c.save(); c.translate(fx, fy); c.rotate(t + j); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(9); c.set_line_cap(1)
            for d in range(3): an = d * math.pi / 3; c.move_to(-44 * math.cos(an), -44 * math.sin(an)); c.line_to(44 * math.cos(an), 44 * math.sin(an)); c.stroke()
            c.set_source_rgba(.35, .5, .72, .9); c.set_line_width(3); c.arc(0, 0, 50, 0, 6.3); c.stroke(); c.restore()
        elif .9 <= k < 1 or (t0 + 1.17 < t < t0 + 1.9):
            w = cl((t - t0 - 1.17) / .7)
            for i in range(6): c.set_source_rgba(1, 1, 1, .7 * (1 - w)); c.arc(fx + 34 * math.sin(i * 2), fy - 70 * w - i * 10, 16 + 34 * w, 0, 6.3); c.fill()
def tags(c, t):
    if 5.4 < t < 6.45: tag(c, 540, 330, "98% OF ANTARCTICA IS ICE. NOT HERE.", cl((t - 5.45) / .2), 52, "#ffcf6a")
    if 35.0 < t < 36.9: tag(c, 540, 330, "UP TO 66 KM FROM THE SEA", cl((t - 35.05) / .2), 56, "#ffcf6a")
    if 38.3 < t < 39.4:
        for k, (ta, lab, y) in enumerate(((38.35, "1 WEEK?", 300), (38.68, "100 YEARS?", 390), (39.0, "1,000 YEARS?", 480))):
            if t > ta: tag(c, 540, y, lab, cl((t - ta) / .12), 58, "#ffffff")
    if 39.85 < t < 42.6:
        k = back(cl((t - 39.9) / .3)) * (1 - ease((t - 42.35) / .25))
        if k > .01:
            c.save(); c.translate(540, 380); c.scale(k, k); c.rotate(-.05); card(c, -380, -130, 380, 130)
            c.set_source_rgba(.95, .3, .2, 1); c.set_line_width(10); rr(c, -360, -110, 360, 110, 26); c.stroke()
            outline_text(c, "≈ 2,000", 0, -10, 120, "#ffcf6a", 12); outline_text(c, "YEARS OLD", 0, 80, 54, "#ffffff", 8); c.restore()
        if t > 40.4: tag(c, 540, 600, "CARBON-DATED", cl((t - 40.45) / .2), 52, "#9fd8ff")
    if 43.0 < t < 45.3: tag(c, 540, 330, "WINTERS DOWN TO −60°C", cl((t - 43.05) / .2), 58, "#9fd8ff")
    if 45.9 < t < 48.1: tag(c, 540, 330, "MOST ARE YOUNG SEALS, UNDER A YEAR OLD", cl((t - 45.95) / .2), 46, "#ffcf6a")
    if 49.2 < t < 52.0: tag(c, 540, 330, "TRAINING FOR MARS", cl((t - 49.25) / .2), 58, "#ff9a6a")
def gauge(c, t):
    if not 24.5 < t < 26.95: return
    a = ease((t - 24.55) / .2) * (1 - ease((t - 26.75) / .2)); n = int(round(320 * ease((t - 24.6) / .6)))
    card(c, 170, 210, 910, 530, a); text(c, "WIND: UP TO", 540, 270, 44, (.85, .95, 1)); outline_text(c, f"{n} KM/H", 540, 375, 96, "#ffffff", 10)
    if n >= 320: text(c, "FASTER THAN A CATEGORY 5 HURRICANE", 540, 490, 36, (1, .82, .4))
def sahara(c, t):
    if not 4.1 < t < 5.45: return
    a = ease((t - 4.12) / .15) * (1 - ease((t - 5.25) / .2))
    g = cairo.LinearGradient(0, 600, 0, 1920); g.add_color_stop_rgba(0, 1, .8, .45, .55 * a); g.add_color_stop_rgba(1, .95, .7, .35, .75 * a); c.set_source(g)
    c.move_to(0, 1100)
    for x in range(0, 1100, 40): c.line_to(x, 1100 - 140 * math.sin(x / 180) - 60 * math.sin(x / 70))
    c.line_to(1080, 1920); c.line_to(0, 1920); c.close_path(); c.fill()
    glow(c, 820, 520, 200, "#fff3b0", .8 * a); c.set_source_rgba(1, .95, .6, a); c.arc(820, 520, 80, 0, 6.3); c.fill()
    if t > 4.6:
        k = ease((t - 4.6) / .15) * a; c.set_source_rgba(.92, .15, .12, k); c.set_line_width(48); c.set_line_cap(1)
        c.move_to(240, 700); c.line_to(840, 1300); c.move_to(840, 700); c.line_to(240, 1300); c.stroke()
def thermo(c, t):
    """'As it drops, it warms up': a little thermometer creeping up."""
    if not 26.95 < t < 29.4: return
    a = ease((t - 27.0) / .2) * (1 - ease((t - 29.2) / .2)); k = ease((t - 27.1) / 1.4)
    rr(c, 860, 240, 940, 620, 40); c.set_source_rgba(1, 1, 1, .9 * a); c.fill()
    c.set_source_rgba(.95, .25, .15, a); c.arc(900, 580, 46, 0, 6.3); c.fill(); rr(c, 885, 560 - 300 * (.2 + .7 * k), 915, 580, 15); c.fill()
    outline_text(c, "+", 900, 220, 70, "#ff9a6a", 8)
def mars_tint(c, t):
    if 11.15 < t < 12.4:
        a = math.sin(math.pi * (t - 11.15) / 1.25); c.set_source_rgba(.85, .28, .08, .32 * a); c.paint()
def timeline(c, t):
    if not 52.3 < t < 55.55: return
    a = ease((t - 52.35) / .3) * (1 - ease((t - 55.3) / .25)); card(c, 80, 200, 1000, 640, a)
    x0, x1, y = 150, 930, 420
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(8); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    k1 = ease((t - 52.5) / .4); k2 = ease((t - 53.9) / .4)
    if k1 > 0:
        c.set_source_rgba(.55, .75, 1, a); c.arc(x0 + 30, y, 22 * k1, 0, 6.3); c.fill()
        text(c, "LAST RAIN HERE?", x0 + 230, y - 130, 54, (.75, .88, 1)); text(c, "≈ 2,000,000 YRS AGO", x0 + 230, y - 66, 46, (1, 1, 1))
    if k2 > 0:
        xs = x0 + (x1 - x0) * .85; c.set_source_rgba(1, .82, .4, a); c.arc(xs, y, 22 * k2, 0, 6.3); c.fill()
        text(c, "FIRST HUMANS LIKE US", xs - 190, y + 96, 50, (1, .85, .5)); text(c, "≈ 300,000 YRS AGO", xs - 190, y + 156, 46, (1, 1, 1))
    text(c, "TODAY", x1 - 20, y - 40, 40, (1, 1, 1))
def timelapse(c, t):
    """'Too cold and dry to rot': days and nights flicker past and the seal doesn't change."""
    if not 42.8 < t < 45.3: return
    a = ease((t - 42.85) / .2) * (1 - ease((t - 45.1) / .2)); ph = (t - 42.8) * 3.2
    c.set_source_rgba(.02, .04, .15, .38 * a * (.5 + .5 * math.sin(ph * 2 * math.pi))); c.paint()
    yrs = int(2000 * ease((t - 42.9) / 2.1)); outline_text(c, f"{yrs:,} YEARS LATER", 540, 470, 64, "#ffffff", 9)
    for i in range(16): c.set_source_rgba(.85, .95, 1, .7 * a); star_icon(c, 160 + (i * 193) % 760, 1000 + (i * 97) % 260, 10 + (i % 3) * 4, .9)
def U_world(c, t):
    timelapse(c, t)
    sahara(c, t); mars_tint(c, t); thermo(c, t); pov_palm(c, t); tags(c, t); gauge(c, t); timeline(c, t)
def title(c):
    rr(c, 60, 60, 1020, 300, 36); c.set_source_rgba(.04, .06, .15, .82); c.fill()
    outline_text(c, "2 MILLION YEARS. NO RAIN.", 540, 172, 76, "#ffcf6a", 12)
    outline_text(c, "IN A PLACE SURROUNDED BY ICE", 540, 258, 46, "#ffffff", 8)

# ------------------------------------------------ captions
PHRASES = ["This valley may", "not have seen rain...", "in almost", "two million years.", "And it's not", "in the Sahara.", "It's in Antarctica.", "You're standing in it", "right now.",
           "Almost no snow.", "Just bare brown rock...", "like you've landed", "on Mars.", "And wait till", "you see what's lying", "on the rocks", "up ahead.", "Hold out your hand.",
           "Nothing falls.", "The little snow", "that ever lands here...", "vanishes before it", "can even melt.", "Because the mountains", "block the ice out...", "and freezing air",
           "pours off the", "ice sheet at", "up to three hundred", "and twenty kilometres", "an hour.", "As it drops,", "it warms up...", "and dries out", "any water, ice",
           "or snow it touches.", "Even your lips", "start to crack.", "Then you see it.", "A seal.", "Dozens of kilometres", "from the sea.", "It looks like", "it died last week.",
           "Guess how old", "it is.", "Some of these seals", "could be around", "two thousand years old.", "Out here,", "it's too cold", "and dry for them", "to rot.", "And nobody knows",
           "for sure why", "they crawl this far", "inland.", "It's so much", "like Mars,", "scientists come here", "to practise searching", "for life there.", "The last time", "it might have",
           "rained here,", "our species", "didn't even exist.", "So don't bother", "waiting for rain...", "because..."]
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
        if sp > 40: img = cv2.blur(img, (int(min(16, sp * .15)) | 1, 1))
        if sv > 40: img = cv2.blur(img, (1, int(min(9, sv * .08)) | 1))
    img = Q.grade(np.ascontiguousarray(img), 0.0)
    if t < END - .35:
        for T in (6.48, 22.83, 39.91, 34.38): img = punch(img, t, T)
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
        cv2.imwrite(os.environ.get("OUT", "/tmp/dv.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "dryv", "/home/claude/dryv_v.mp4", only)
