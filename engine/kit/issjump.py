"""You jump off the space station... and never hit the ground (Thu 7 Jan 2027 08:00). POV physics lane, rule 74: NO HARD CUTS.
One continuous camera made of scene parameters (Earth size/position, you, the station) eased between beats:
frame 1 at the station | tilt down to Earth | altitude ruler | gravity | whip sideways + speed counter | pull back to the globe (orbit) |
lap timer | 16 sunrises | zoom into you: cut tether | station shrinking | visor fog -> (fog wipe) 2008 tool bag -> (dive) garden with binoculars ->
(zoom-through the glint) back in orbit | push toward Earth | globe: one lap, the station comes back | POV grab | glide to frame 1.
python3 issjump.py sheet t.. | board | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import bodyswap as B
from bodyswap import (T, H_, Art, OLC, cairo, act, POSE, tag, outline_text, glow, punch, karaoke, cl, kf, CC, np, cv2, ease, back, rr, win, lerp, AMBER,
                      ltxt, ctxt)
from bro import guy
import acting
import earth as E

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/issjump/words.json"))]
END = 37.0
W, H = 1080, 1920
rng = np.random.default_rng(7)
STARS = [(rng.uniform(-200, 1280), rng.uniform(-200, 2120), rng.uniform(1.2, 3.6), rng.uniform(0, 6.3)) for _ in range(340)]
CLOUDS = [(rng.uniform(-180, 180), rng.uniform(-60, 70), rng.uniform(.5, 1.6)) for _ in range(150)]

def suit(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 46, bt + 40), (cx + 46, bt + 40), (cx + 46, bt + 104), (cx - 46, bt + 104)], H_("#c9ccd4"))
    for k, colr in enumerate(((.95, .3, .2), (.3, .85, .45), (.95, .8, .3))): ctx.set_source_rgb(*colr); ctx.new_path(); ctx.arc(cx - 24 + k * 24, bt + 72, 8, 0, 6.3); ctx.fill()
    A.poly([(cx - 74, hip_y - 34), (cx + 74, hip_y - 34), (cx + 76, hip_y - 8), (cx - 76, hip_y - 8)], H_("#8a8e98")); ctx.new_path()
ASTRO = guy(58, moutfit="jumper", top=H_("#eceef2"), top2=H_("#eceef2"), pants=H_("#e2e4ea"), shoe=H_("#7a7e88"), sole=H_("#4a4e58"), hair=H_("#3a2618"), hstyle="short",
            beard=None, stubble=False, glasses=False, skin=H_("#d29a72"), eye=.13, hsq=1.1)
ASTRO["over_torso"] = suit; ASTRO.update(arm_u=150, arm_f=128)
NEIGH = guy(23, moutfit="jumper", top=H_("#7a4a3a"), top2=H_("#7a4a3a"), pants=H_("#33384a"), hair=H_("#cfc6b8"), hstyle="short", beard=None, glasses=False, skin=H_("#e0b090"))
POSE["FLOAT"] = dict(L=(95, 80, False), R=(95, 80, False))
POSE["LAUNCH"] = dict(L=(150, 170, False), R=(150, 170, False))
POSE["REACH_UR"] = dict(L=(55, 40, False), R=(140, 150, False))
POSE["REACH_UL"] = dict(L=(140, 150, False), R=(55, 40, False))
POSE["BINOC"] = dict(L=(12, 178, True), R=(12, 178, True))

# ------------------------------------------------ scene parameters (one camera)
def K(*pairs): return list(pairs)
LER = K((0, math.log(5200)), (1.72, math.log(5300)), (2.4, math.log(9000)), (3.3, math.log(9000)), (3.9, math.log(7000)), (4.9, math.log(7000)), (6.2, math.log(7600)),
        (7.5, math.log(7600)), (11.5, math.log(7600)), (12.6, math.log(420)), (13.9, math.log(440)), (16.85, math.log(470)), (18.55, math.log(560)), (19.1, math.log(7000)),
        (28.8, math.log(6000)), (31.1, math.log(6000)), (31.7, math.log(430)), (32.3, math.log(450)), (32.9, math.log(6000)), (35.55, math.log(5600)), (36.6, math.log(5200)), (END, math.log(5200)))
LIMB = K((0, 1500), (1.72, 1480), (2.4, 820), (3.3, 800), (3.9, 1350), (4.9, 1340), (6.2, 1160), (7.5, 1180), (11.5, 1250), (12.6, 630), (13.9, 610), (16.85, 640), (18.55, 600),
         (19.1, 1450), (28.8, 1450), (29.9, 1500), (31.1, 1700), (31.7, 620), (32.3, 600), (32.9, 1500), (35.55, 1480), (36.6, 1500), (END, 1500))
LON = K((0, 22), (1.72, 21), (7.5, 18), (7.85, 10), (11.4, -12), (12.6, -20), (16.85, -35), (18.8, -55), (28.8, -60), (34.0, -66), (35.55, 30), (36.6, 22), (END, 22))
G = K((0, 0), (11.6, 0), (12.4, 1), (18.6, 1), (19.0, 0), (31.15, 0), (31.6, 1), (32.35, 1), (32.75, 0), (END, 0))
YX = K((0, 470), (1.72, 440), (2.4, 470), (3.3, 470), (3.9, 520), (4.9, 520), (6.2, 540), (7.5, 540), (11.5, 540), (18.6, 540), (19.1, 560), (19.9, 560), (20.5, 700),
       (21.15, 700), (21.7, 540), (28.8, 540), (29.9, 540), (30.2, 560), (31.1, 560), (32.9, 760), (34.0, 760), (35.55, 640), (36.6, 470), (END, 470))
YY = K((0, 1080), (1.72, 1110), (2.4, 520), (3.3, 520), (3.9, 470), (4.9, 470), (6.2, 780), (7.5, 820), (11.5, 830), (18.6, 700), (19.1, 1000), (19.9, 1000), (20.5, 1120),
       (21.15, 1120), (21.7, 860 + 284 * 3.4), (28.8, 1000), (29.9, 980), (30.2, 960), (31.0, 1250), (31.1, 1260), (32.9, 1150), (34.0, 1150), (35.55, 960), (36.6, 1080), (END, 1080))
LYS = K((0, math.log(.95)), (1.72, math.log(.95)), (2.4, math.log(.55)), (3.3, math.log(.55)), (3.9, math.log(.42)), (4.9, math.log(.42)), (6.2, math.log(.7)), (7.5, math.log(.62)),
        (9.2, math.log(.62)), (11.4, math.log(.75)), (12.4, math.log(.05)), (18.6, math.log(.05)), (19.1, math.log(1.2)), (19.9, math.log(1.2)), (20.5, math.log(.95)),
        (21.15, math.log(.95)), (21.7, math.log(3.4)), (28.8, math.log(.8)), (29.9, math.log(.85)), (30.2, math.log(.7)), (31.1, math.log(.62)), (31.6, math.log(.05)),
        (32.35, math.log(.05)), (32.9, math.log(.75)), (35.55, math.log(.9)), (36.6, math.log(.95)), (END, math.log(.95)))
YR = K((0, -14), (1.72, -18), (3.3, 25), (4.9, 10), (6.2, 0), (7.5, 0), (7.85, -78), (11.4, -84), (12.4, -60), (18.6, -60), (19.1, 8), (21.15, 4), (21.7, 0), (28.8, 8),
       (29.9, 0), (31.1, 0), (32.9, 6), (35.55, -8), (36.6, -14), (END, -14))
SX = K((0, 860), (1.72, 900), (2.4, 1060), (19.89, 300), (21.1, 330), (28.8, 260), (29.9, 250), (30.0, 600), (31.1, 640), (32.9, -500), (33.9, 400), (35.55, 820),
       (36.6, 860), (END, 860))
SY = K((0, 640), (1.72, 600), (2.4, -700), (19.89, 380), (21.1, 330), (28.8, 560), (29.9, 560), (30.0, 520), (31.1, 380), (32.9, 640), (33.9, 640), (35.55, 660),
       (36.6, 640), (END, 640))
LSS = K((0, math.log(.56)), (1.72, math.log(.54)), (19.89, math.log(.36)), (21.1, math.log(.12)), (28.8, math.log(.22)), (29.9, math.log(.24)), (30.0, math.log(.95)),
        (31.1, math.log(.9)), (32.9, math.log(.9)), (33.9, math.log(.95)), (35.55, math.log(.6)), (36.6, math.log(.56)), (END, math.log(.56)))
def SHOW_ISS(t): return t < 2.5 or 19.85 < t < 21.4 or 28.75 < t < 31.3 or 32.7 < t
def pose_at(t):
    if t < 1.72 or t > 35.55: return "shocked", POSE["REACH_UR"]
    if t < 4.87: return "scared", POSE["FLOAT"]
    if t < 7.56: return "scared", POSE["HANDS_UP"]
    if t < 11.5: return "shocked", POSE["LAUNCH"]
    if t < 19.89: return "shocked", POSE["FLOAT"]
    if t < 21.15: return "scared", POSE["REACH_UL"]
    if t < 28.8: return "scared", POSE["FLOAT"]
    if t < 29.93: return "happy", POSE["FLOAT"]
    if t < 31.1: return "happy", POSE["LAUNCH"]
    return "happy", POSE["REACH_UL"]

class P_:
    lat0 = -46
def lat_for(er): return lerp(-46, 18, cl((math.log(7000) - math.log(er)) / (math.log(7000) - math.log(700))))
def params(t):
    p = P_(); p.er = math.exp(kf(LER, t)); p.limb = kf(LIMB, t); p.ecx = 540; p.ecy = p.limb + p.er; p.lon = kf(LON, t); p.g = kf(G, t); p.lat0 = lat_for(p.er)
    p.yx, p.yy, p.ys, p.yr = kf(YX, t), kf(YY, t), math.exp(kf(LYS, t)), math.radians(kf(YR, t))
    p.sx, p.sy, p.ss = kf(SX, t), kf(SY, t), math.exp(kf(LSS, t))
    return p

# ------------------------------------------------ orbit angle of the dot in the globe views (0 = top, clockwise)
def th_you(t):
    if t < 12.4: return 0.0
    if t < 13.89: return .55 * ease((t - 12.4) / 1.49)
    if t < 16.85: return .55 + (2 * math.pi - .55) * ease((t - 13.89) / 2.96)
    if t < 18.6: return 2 * math.pi + 3 * 2 * math.pi * cl((t - 16.95) / 1.5) ** 1.1
    if 31.1 < t < 32.9: return 2 * math.pi * ease(cl((t - 31.55) / .75))
    return 0.0
ALT = .13

# ------------------------------------------------ drawing pieces
def space_bg(c, t, drift=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .02, .025, .07); g.add_color_stop_rgb(1, .04, .05, .12); c.set_source(g); c.paint()
    for x, y, r, ph in STARS:
        xx = (x + drift) % 1480 - 200; a = .55 + .45 * math.sin(t * 2.3 + ph)
        c.set_source_rgba(1, 1, 1, .35 + .5 * a); c.new_path(); c.arc(xx, y, r, 0, 6.3); c.fill()

def earth_draw(c, t, p, night=0.0, sun_a=0.0):
    r = p.er; cx, cy = p.ecx, p.ecy
    band = min(260, max(16, r * .045))
    g = cairo.RadialGradient(cx, cy, r, cx, cy, r + band); g.add_color_stop_rgba(0, .5, .8, 1, .75); g.add_color_stop_rgba(.35, .35, .65, 1, .35); g.add_color_stop_rgba(1, .3, .6, 1, 0)
    c.set_source(g); c.new_path(); c.arc(cx, cy, r + band, 0, 6.3); c.fill()
    P = E.globe(c, cx, cy, r, p.lon, p.lat0, t, land="#4a9a52", ocean="#2b6fc2", atmosphere=False, graticule=False)
    c.save(); c.new_path(); c.arc(cx, cy, r, 0, 6.3); c.clip()
    for lon, lat, s in CLOUDS:
        x, y, v = P(lon + t * .6, lat)
        if v < .08: continue
        if not (-300 < x < W + 300 and -300 < y < H + 300): continue
        rad = max(1.5, s * r * .03) ; a = .5 * min(1, v * 1.6)
        c.set_source_rgba(1, 1, 1, a)
        for k, (dx, dy, f) in enumerate(((0, 0, 1), (.9, .15, .7), (-.8, .2, .65), (.3, -.35, .6))):
            c.new_path(); c.save(); c.translate(x + dx * rad, y + dy * rad * v); c.scale(1, max(.25, v)); c.arc(0, 0, rad * f, 0, 6.3); c.restore(); c.fill()
    if night > 0:
        dx, dy = math.cos(sun_a), math.sin(sun_a)
        g = cairo.LinearGradient(cx + dx * r * .12, cy + dy * r * .12, cx - dx * r * .32, cy - dy * r * .32)
        g.add_color_stop_rgba(0, .01, .02, .08, 0); g.add_color_stop_rgba(1, .01, .02, .08, .82 * night); g.set_extend(cairo.EXTEND_PAD); c.set_source(g); c.paint()
    g = cairo.LinearGradient(cx, cy - r, cx, cy - r + min(900, r * .4)); g.add_color_stop_rgba(0, .75, .9, 1, .35); g.add_color_stop_rgba(1, .75, .9, 1, 0)
    c.set_source(g); c.paint()
    c.restore()
    return P

def iss(c, x, y, s, rot=0.0, t=0.0):
    if s < .02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    A = Art(c, 5 / max(.35, s) * .6, OLC)
    for wx in (-650, -470, 470, 650):
        for sg in (-1, 1):
            y0, y1 = (-70, -640) if sg < 0 else (70, 640)
            c.set_source_rgb(.55, .57, .6); c.set_line_width(8); c.new_path(); c.move_to(wx, 0); c.line_to(wx, y0); c.stroke()
            A.poly([(wx - 72, y0), (wx + 72, y0), (wx + 72, y1), (wx - 72, y1)], H_("#c88a30"), smooth=False)
            c.set_source_rgba(.38, .22, .06, .6); c.set_line_width(3); c.new_path()
            for k in range(1, 10): yy = y0 + (y1 - y0) * k / 10; c.move_to(wx - 72, yy); c.line_to(wx + 72, yy)
            c.move_to(wx, y0); c.line_to(wx, y1); c.stroke()
            c.set_source_rgba(1, .9, .6, .18); c.new_path(); c.move_to(wx - 72, y0); c.line_to(wx - 20, y0); c.line_to(wx - 72, y0 + (y1 - y0) * .4); c.close_path(); c.fill()
    for rx in (-250, 250): A.poly([(rx - 44, 40), (rx + 44, 40), (rx + 44, 340), (rx - 44, 340)], H_("#e7eaee"), smooth=False)
    A.poly([(-780, -26), (780, -26), (780, 26), (-780, 26)], H_("#9aa1aa"), smooth=False)
    c.set_source_rgba(.3, .32, .36, .7); c.set_line_width(3); c.new_path()
    for k in range(-780, 780, 44): c.move_to(k, -26); c.line_to(k + 44, 26)
    c.stroke()
    for (x0, y0, x1, y1) in ((-320, 34, 320, 150), (-62, 150, 62, 430), (-62, -360, 62, -34), (-200, -150, 200, -60)):
        A.shape(lambda q, a=(x0, y0, x1, y1): rr(q, *a, 46), H_("#eef0f4"))
        c.set_source_rgba(.6, .62, .68, .5); c.set_line_width(3); c.new_path()
        if x1 - x0 > y1 - y0:
            for k in range(1, 5): xx = x0 + (x1 - x0) * k / 5; c.move_to(xx, y0 + 6); c.line_to(xx, y1 - 6)
        else:
            for k in range(1, 5): yy = y0 + (y1 - y0) * k / 5; c.move_to(x0 + 6, yy); c.line_to(x1 - 6, yy)
        c.stroke()
    for wx_ in (-180, 0, 180): c.set_source_rgb(.15, .25, .45); c.new_path(); c.arc(wx_, 92, 14, 0, 6.3); c.fill()
    c.set_source_rgb(*H_("#f2c230")); c.set_line_width(10); c.set_line_cap(1); c.new_path(); c.move_to(-120, 160); c.line_to(120, 160); c.stroke()   # handrail
    glow(c, 0, 100, 900, "#ffffff", .06)
    c.restore()

def astro(c, cx, cy, sc, rot, t, exp, pose, seed=3, look=None, tether=0.0, fog=0.0, pack=True):
    fy = cy + 450 * sc
    c.save(); c.translate(cx, cy); c.rotate(rot); c.translate(-cx, -cy)
    if pack:
        A = Art(c, 6, OLC); A.shape(lambda q: rr(q, cx - 135 * sc, fy - 770 * sc, cx + 135 * sc, fy - 420 * sc, 36 * sc), H_("#d3d6dc"))
    if tether > 0:
        x0, y0 = cx + 60 * sc, fy - 430 * sc; L = 520 * sc * tether
        c.set_source_rgb(.85, .86, .9); c.set_line_width(14 * sc); c.set_line_cap(1); c.new_path(); c.move_to(x0, y0)
        ex, ey = x0 + L, y0 - 120 * sc + 60 * sc * math.sin(t * 2)
        c.curve_to(x0 + L * .35, y0 + 160 * sc, x0 + L * .7, y0 - 260 * sc + 40 * sc * math.sin(t * 1.7), ex, ey); c.stroke()
        c.set_source_rgba(.5, .52, .58, 1); c.set_line_width(4 * sc); c.new_path()
        for k in range(5): an = -.9 + k * .45; c.move_to(ex, ey); c.line_to(ex + 40 * sc * math.cos(an), ey + 40 * sc * math.sin(an))
        c.stroke()
    acting.LIGHT = dict(x=cx + 700, shade=.26, rim=(1, .95, .85), rim_a=.5, rim_w=5)
    act(c, "man", ASTRO, cx, fy, sc, t, exp, pose, seed, shadow_w=False, look_at=look)
    acting.LIGHT = None
    hx, hy, r = cx, fy - 734 * sc, 150 * sc
    c.set_source_rgba(.85, .92, 1, .1); c.new_path(); c.arc(hx, hy, r, 0, 6.3); c.fill()
    if fog > 0:
        c.save(); c.new_path(); c.arc(hx, hy, r, 0, 6.3); c.clip()
        g = cairo.RadialGradient(hx, hy + 60 * sc, 10 * sc, hx, hy + 60 * sc, r * (.4 + 1.4 * fog)); g.add_color_stop_rgba(0, 1, 1, 1, min(1, .9 * fog + .1)); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.paint(); c.restore()
    c.set_source_rgba(.92, .93, .96, 1); c.set_line_width(12 * sc); c.new_path(); c.arc(hx, hy, r, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .55); c.set_line_width(8 * sc); c.new_path(); c.arc(hx, hy, r - 18 * sc, 3.6, 4.3); c.stroke()
    A = Art(c, 5, OLC); A.ell(hx, hy + r - 8 * sc, r * .78, 26 * sc, H_("#b8bcc6"))
    c.restore()

def dot(c, x, y, col="#ffd25a", k=1.0, label=None):
    if k <= 0: return
    glow(c, x, y, 70, col, .55 * k); c.set_source_rgba(*H_(col), k); c.new_path(); c.arc(x, y, 13, 0, 6.3); c.fill()
    c.set_source_rgba(*OLC, k); c.set_line_width(4); c.stroke()
    if label: E.tag(c, x, y - 60, label, k, 34, col)

def orbit_xy(p, th, alt=ALT, wob=0.0):
    rr_ = p.er * (1 + alt) * (1 - wob)
    return p.ecx + rr_ * math.sin(th), p.ecy - rr_ * math.cos(th)

def trail(c, p, th0, th1, col=(1, .82, .35), alpha=.9, dashed=True, wobf=None, thoff=None):
    if th1 <= th0: return
    c.set_source_rgba(*col, alpha); c.set_line_width(6); c.set_line_cap(1)
    if dashed: c.set_dash([18, 14])
    c.new_path(); n = max(8, int((th1 - th0) * 60))
    for k in range(n + 1):
        th = th0 + (th1 - th0) * k / n; w = wobf(th) if wobf else 0.0; o = thoff(th) if thoff else 0.0
        x, y = orbit_xy(p, th + o, wob=w); (c.line_to if k else c.move_to)(x, y)
    c.stroke(); c.set_dash([])

def arrow(c, x0, y0, x1, y1, col=AMBER, k=1.0, w=16):
    if k <= 0: return
    c.set_source_rgba(*H_(col) if isinstance(col, str) else col, k); c.set_line_width(w); c.set_line_cap(1); c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    a = math.atan2(y1 - y0, x1 - x0); c.new_path(); c.move_to(x1 + 3 * w * math.cos(a), y1 + 3 * w * math.sin(a))
    c.line_to(x1 + 2.2 * w * math.cos(a + 2.2), y1 + 2.2 * w * math.sin(a + 2.2)); c.line_to(x1 + 2.2 * w * math.cos(a - 2.2), y1 + 2.2 * w * math.sin(a - 2.2)); c.close_path(); c.fill()

def counter(c, x, y, big, small, k, col=AMBER, size=104):
    if k <= 0: return
    q = back(min(1, k / .4)); c.save(); c.translate(x, y); c.scale(q, q)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(big); w = max(e[2], 420) / 2 + 60
    rr(c, -w, -size * .95, w, size * 1.05 + 40, 44); c.set_source_rgba(.04, .06, .15, .92); c.fill()
    outline_text(c, big, 0, size * .2, size, col, 12); outline_text(c, small, 0, size * .2 + size * .8, 44, "#ffffff", 7); c.restore()

def speedlines(c, t, k, horiz=True):
    if k <= 0: return
    r2 = np.random.default_rng(int(t * 30))
    c.set_line_cap(1)
    for _ in range(26):
        y = r2.uniform(0, H); x = r2.uniform(-200, W); L = r2.uniform(180, 520)
        c.set_source_rgba(1, 1, 1, .28 * k); c.set_line_width(r2.uniform(2, 6)); c.new_path(); c.move_to(x, y); c.line_to(x + L, y); c.stroke()

# ------------------------------------------------ the space view
def space(c, t):
    p = params(t)
    space_bg(c, t, drift=-(p.lon + 20) * 6)
    night = 0.0; sun_a = 0.0
    if 16.8 < t < 18.75: night = cl((t - 16.85) / .3) * (1 - cl((t - 18.45) / .3))
    if night > 0:
        sx_, sy_ = W + 140, p.ecy - 40; glow(c, sx_, sy_, 520, "#fff2c0", .55 * night); c.set_source_rgba(1, .96, .8, night); c.new_path(); c.arc(sx_, sy_, 120, 0, 6.3); c.fill()
    Pp = earth_draw(c, t, p, night, sun_a)
    iss_k = 1.0 if SHOW_ISS(t) else 0.0
    # station behind you
    if iss_k and p.g < .5: iss(c, p.sx, p.sy, p.ss, .12 + .05 * math.sin(t * .4), t)
    # ruler (altitude)
    k = cl((t - 3.35) / .3) * (1 - cl((t - 4.9) / .25))
    if k > 0:
        x = p.yx; y0 = p.yy + 470 * p.ys; y1 = p.limb + 10
        c.set_source_rgba(1, .85, .35, k); c.set_line_width(6); c.set_dash([22, 16]); c.new_path(); c.move_to(x, y0); c.line_to(x, y0 + (y1 - y0) * cl((t - 3.35) / .5)); c.stroke(); c.set_dash([])
        for i in range(9):
            yy = y0 + (y1 - y0) * i / 8; c.set_line_width(5); c.new_path(); c.move_to(x - 22, yy); c.line_to(x + 22, yy); c.stroke()
        n = int(round(400 * ease(cl((t - 3.5) / 1.1))))
        counter(c, x + 20, (y0 + y1) / 2 + 20, "%d KM" % n, "STRAIGHT UP", k, size=96)
    # gravity
    k = cl((t - 4.95) / .25) * (1 - cl((t - 7.45) / .2))
    if k > 0:
        for i in range(5):
            ph = ((t * 1.6 + i / 5) % 1)
            for sd in (-1, 1):
                x = p.yx + sd * (150 + 40 * i % 3 * 20) * max(.5, p.ys); y = p.yy - 200 * p.ys + ph * 900 * p.ys
                arrow(c, x, y, x, y + 70 * p.ys, "#ffcf5a", k * (1 - ph) * .9, 12 * max(.6, p.ys))
        E.tag(c, 540, 330, "GRAVITY PULLS YOU DOWN", k, 52, "#ffcf5a")
    # fall path that never lands
    k = cl((t - 2.3) / .25) * (1 - cl((t - 3.3) / .2))
    if k > 0:
        c.set_source_rgba(1, .85, .35, .9 * k); c.set_line_width(7); c.set_dash([20, 14]); c.new_path(); x0, y0 = p.yx + 30, p.yy + 300 * p.ys
        c.move_to(x0, y0); c.curve_to(x0 + 60, y0 + 160, x0 + 340, p.limb - 120, x0 + 900, p.limb - 140); c.stroke(); c.set_dash([])
    # you
    exp, pose = pose_at(t)
    ys = p.ys; vis = cl((ys - .05) / .07)
    if p.g > 0:
        th = th_you(t)
        ox, oy = orbit_xy(p, th, wob=(.07 * math.sin(th) if t > 31 else 0.0))
        if t > 31: ox, oy = orbit_xy(p, th + .08 * (1 - math.cos(th)) * .5, wob=.07 * math.sin(th))
        ax, ay = lerp(p.yx, ox, p.g), lerp(p.yy, oy, p.g)
    else: ax, ay = p.yx, p.yy
    tether = cl((t - 18.9) / .3) if 18.8 < t < 21.2 else 0.0
    fog = cl((t - 21.6) / 1.0) if 21.4 < t < 23 else 0.0
    if vis > .01:
        if vis < 1: c.push_group()
        look = (p.sx, p.sy) if 19.89 < t < 21.15 else ((ax + 700, ay + 300) if 18.8 < t < 19.89 else None)
        astro(c, ax, ay, ys, p.yr, t, exp, pose, look=look, tether=tether, fog=fog)
        if vis < 1: c.pop_group_to_source(); c.paint_with_alpha(vis)
    if p.g > .02:
        th = th_you(t)
        if 12.2 < t < 18.7:
            trail(c, p, max(-.3, th - 2 * math.pi + .05) if th > 2 * math.pi else -.3, min(th, 2 * math.pi + .3 if t < 16.9 else th), alpha=.85 * p.g)
            if 11.9 < t < 13.2:
                kk = cl((t - 11.9) / .2) * (1 - cl((t - 12.9) / .3)) * p.g
                arrow(c, ax, ay + 30, ax, ay + 170, "#ffffff", kk, 9); arrow(c, ax + 30, ay, ax + 190, ay, "#ffcf5a", kk, 9)
            dot(c, ax, ay, k=p.g, label="YOU" if t < 13.0 else None)
        if 31.2 < t < 32.85:
            c.set_source_rgba(1, 1, 1, .5 * p.g); c.set_line_width(4); c.new_path(); c.arc(p.ecx, p.ecy, p.er * (1 + ALT), 0, 6.3); c.stroke()
            trail(c, p, 0, th, alpha=.9 * p.g, wobf=lambda a: .07 * math.sin(a), thoff=lambda a: .08 * (1 - math.cos(a)) * .5)
            sx_, sy_ = orbit_xy(p, th); dot(c, sx_, sy_, "#ffffff", p.g, "STATION" if t < 31.9 else None); dot(c, ax, ay, "#ffd25a", p.g, "YOU" if t < 31.9 else None)
    if 16.85 < t < 18.7:                                                                                  # sunrise flashes when the dot comes round into the light
        th = th_you(t); ph = (th / (2 * math.pi)) % 1
        if .2 < ph < .32: kk = 1 - abs(ph - .26) / .06; glow(c, ax, ay, 160, "#fff0b0", .8 * kk)
    # station in front when it comes back to you
    if iss_k and p.g < .5 and 32.6 < t < 34.2: pass
    # speed + whip
    k = cl((t - 7.6) / .2) * (1 - cl((t - 11.45) / .2)); speedlines(c, t, k)
    k = cl((t - 9.3) / .25) * (1 - cl((t - 11.4) / .2))
    if k > 0: counter(c, 540, 380, "{:,} KM/H".format(int(round(28000 * ease(cl((t - 9.35) / 1.5)) / 100) * 100)), "SIDEWAYS", k)
    k = cl((t - 14.0) / .25) * (1 - cl((t - 16.85) / .2))
    if k > 0: counter(c, 540, 330, "%d MIN" % int(round(90 * ease(cl((t - 14.0) / 2.6)))), "ONE LAP OF EARTH", k)
    k = cl((t - 16.95) / .2) * (1 - cl((t - 18.7) / .2))
    if k > 0:
        n = min(16, 1 + int(15 * cl((t - 17.0) / 1.25)))
        counter(c, 540, 330, "%d SUNRISES" % n, "EVERY DAY", k)
        for i in range(n):
            xx = 540 - 15 * 54 / 2 + i * 54; yy = 528
            kk = back(cl((t - 17.0 - i * 1.25 / 15) / .15)) * .72; c.save(); c.translate(xx, yy); c.scale(kk, kk)
            c.set_source_rgb(1, .8, .25); c.new_path(); c.arc(0, 0, 16, 0, 6.3); c.fill(); c.set_line_width(4)
            for a in range(8): c.move_to(22 * math.cos(a * .785), 22 * math.sin(a * .785)); c.line_to(30 * math.cos(a * .785), 30 * math.sin(a * .785))
            c.stroke(); c.restore()
    k = cl((t - 31.65) / .2) * (1 - cl((t - 32.75) / .2))
    if k > 0: counter(c, 540, 330, "+%d MIN" % int(round(90 * ease(cl((t - 31.65) / .6)))), "ONE LAP LATER", k)
    # push toward Earth
    k = cl((t - 30.2) / .2) * (1 - cl((t - 31.1) / .2))
    if k > 0: arrow(c, p.yx, p.yy + 520 * p.ys, p.yx, p.yy + 520 * p.ys + 260, AMBER, k, 18)
    # station gliding back in front of you
    if 32.7 < t < 35.0 and SHOW_ISS(t): pass

def flash(c, t, at, d=.15, col=(1, 1, 1)):
    k = 1 - abs(t - at) / d
    if k > 0: c.set_source_rgba(*col, k); c.paint()

# ------------------------------------------------ 2008: the tool bag
def bag(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rr(q, -150, -95, 150, 105, 40), H_("#f2f3f5"))
    c.set_source_rgba(.55, .58, .64, 1); c.set_line_width(7); c.new_path(); c.move_to(-130, -20); c.line_to(130, -20); c.stroke()
    A.shape(lambda q: (q.move_to(-70, -95), q.curve_to(-60, -190, 60, -190, 70, -95), q.line_to(48, -95), q.curve_to(40, -160, -40, -160, -48, -95), q.close_path()), H_("#c9ccd2"))
    c.set_source_rgb(.85, .3, .2); c.new_path(); c.rectangle(-30, 20, 60, 34); c.fill()
    c.restore()
def scene2008(c, t):
    pan = 260 * ease(cl((t - 22.8) / 3.4)); tilt = 1100 * ease(cl((t - 25.75) / .55))
    space_bg(c, t, drift=-pan * .2)
    p = P_(); p.lat0 = -46; p.er = 7600; p.limb = 1500 - tilt; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = 10 - (t - 22) * 2
    earth_draw(c, t, p)
    iss(c, 140 - pan, 760 - tilt * .4, 2.2, .05, t)
    bx = 520 + 360 * ease(cl((t - 24.3) / 1.8)) - pan * .4; by = 920 + 120 * ease(cl((t - 24.3) / 1.8)) - tilt * .5
    rot = .3 * math.sin(t * .9) + .5 * cl((t - 24.3) / 2)
    A = Art(c, 8, OLC)
    gx, gy = 330 - pan * .5 - 30 * ease(cl((t - 24.6) / .6)), 980 - tilt * .5
    A.limb([(-260, 1600 - tilt * .5), (80 - pan * .5, 1250 - tilt * .5), (gx - 40, gy + 40)], 150, H_("#eceef2"))
    A.ell(gx, gy, 92, 80, H_("#f4f5f7"))
    for i in range(4): A.limb([(gx + 40, gy - 50 + i * 30), (gx + 100, gy - 60 + i * 34)], 34, H_("#f4f5f7"))
    bag(c, bx, by, 1.15, rot)
    E.tag(c, 540, 380, "2008", cl((t - 22.95) / .3), 96, "#ffcf5a")
    k = cl((t - 24.4) / .3) * (1 - cl((t - 25.75) / .2))
    if k > 0: E.tag(c, bx, by - 230, "LOST TOOL BAG", k, 44, "#ffffff")

# ------------------------------------------------ the garden: watching it with binoculars
def garden(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .04, .06, .16); g.add_color_stop_rgb(1, .12, .16, .3); c.set_source(g); c.paint()
    for x, y, r, ph in STARS:
        if y < 1300: c.set_source_rgba(1, 1, 1, .3 + .4 * (.5 + .5 * math.sin(t * 2 + ph))); c.new_path(); c.arc(x, y, r * .8, 0, 6.3); c.fill()
    bx = 300 + 480 * cl((t - 26.3) / 2.2); glow(c, bx, 330, 40, "#ffffff", .9); c.set_source_rgb(1, 1, 1); c.new_path(); c.arc(bx, 330, 5, 0, 6.3); c.fill()
    A = Art(c, 7, OLC)
    A.poly([(-80, 1240), (420, 1240), (420, 1520), (-80, 1520)], H_("#2a2c3e"), smooth=False); A.poly([(-120, 1240), (170, 1040), (460, 1240)], H_("#1e2030"), smooth=False)
    c.set_source_rgb(1, .78, .4); c.rectangle(110, 1310, 120, 100); c.fill(); glow(c, 170, 1360, 220, "#ffc060", .3)
    c.set_source_rgb(*H_("#22301f")); c.rectangle(0, 1500, W, 420); c.fill()
    for i in range(13): A.poly([(i * 90, 1350), (i * 90 + 70, 1350), (i * 90 + 70, 1520), (i * 90, 1520)], H_("#4a3a30"), smooth=False)
    acting.LIGHT = dict(x=300, shade=.3, rim=(1, .82, .55), rim_a=.45, rim_w=4)
    act(c, "man", NEIGH, 640, 1840, 1.1, t, "happy", POSE["BINOC"], 9, view="back")
    acting.LIGHT = None
    hx, hy = 640, 1840 - 734 * 1.1
    for sd in (-1, 1):                                                         # seen from behind: binoculars poking out past his head, aimed at the sky
        c.save(); c.translate(hx - 40 + sd * 34, hy - 70); c.rotate(-.28)
        A.shape(lambda q: rr(q, -26, -95, 26, 30, 14), H_("#22252c")); A.shape(lambda q: rr(q, -32, -112, 32, -80, 12), H_("#30343c")); c.restore()
    E.tag(c, bx + 10, 420, "THE TOOL BAG", cl((t - 26.5) / .3), 40, "#ffffff")
def binocs(c, t):
    c.set_source_rgb(0, 0, 0); c.paint()
    zt = ease(cl((t - 28.45) / .35)); z = 1 + 7 * zt
    gx, gy = 300 + 480 * cl((t - 27.6) / 1.0), 900 - 60 * cl((t - 27.6) / 1.0)
    c.save(); c.translate(gx, gy); c.scale(z, z); c.translate(-gx, -gy)
    c.new_path(); c.arc(390, 900, 330, 0, 6.3); c.new_sub_path(); c.arc(690, 900, 330, 0, 6.3); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.clip()
    g = cairo.LinearGradient(0, 560, 0, 1240); g.add_color_stop_rgb(0, .03, .05, .14); g.add_color_stop_rgb(1, .07, .1, .22); c.set_source(g); c.paint()
    for x, y, r, ph in STARS: c.set_source_rgba(1, 1, 1, .4 + .4 * math.sin(t * 2 + ph)); c.new_path(); c.arc(x, y * .6 + 400, r, 0, 6.3); c.fill()
    glow(c, gx, gy, 90, "#ffffff", .8); bag(c, gx, gy, .16, t)
    c.restore()
    if zt > 0: c.set_source_rgba(1, 1, 1, zt ** 2); c.paint()
    E.tag(c, 540, 380, "VISIBLE FOR MONTHS", cl((t - 27.8) / .3) * (1 - zt), 64, "#ffcf5a")

# ------------------------------------------------ POV: your gloves reach for the handrail
def pov_grab(c, t):
    p = P_(); p.lat0 = -46; p.er = 6000; p.limb = 1350; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = 25
    space_bg(c, t); earth_draw(c, t, p)
    A = Art(c, 8, OLC)
    A.shape(lambda q: (q.move_to(-100, -50), q.line_to(1180, -50), q.line_to(1180, 820), q.curve_to(800, 900, 280, 900, -100, 820), q.close_path()), H_("#eef0f4"))
    c.set_source_rgba(.6, .62, .68, .5); c.set_line_width(4); c.new_path()
    for k in range(1, 6): c.move_to(k * 190, 0); c.line_to(k * 190 - 20, 860)
    c.stroke()
    for sd in (-1, 1): A.poly([(540 + sd * 260 - 18, 720), (540 + sd * 260 + 18, 720), (540 + sd * 260 + 18, 800), (540 + sd * 260 - 18, 800)], H_("#c9a020"), smooth=False)
    c.set_source_rgb(*H_("#f2c230")); c.set_line_width(40); c.set_line_cap(1); c.new_path(); c.move_to(250, 800); c.line_to(830, 800); c.stroke()
    reach = ease(cl((t - 34.3) / 1.0)); grip = cl((t - 35.2) / .25)
    for sd in (-1, 1):
        hx, hy = 540 + sd * (430 - 230 * reach), 1500 - 640 * reach
        A.limb([(540 + sd * 700, 2150), (540 + sd * 560, 1800 - 200 * reach), (hx, hy + 60)], 210, H_("#eceef2"))
        A.ell(hx, hy, 105, 95, H_("#f4f5f7"))
        for i in range(4): A.limb([(hx - 60 + i * 40, hy - 60), (hx - 66 + i * 44, hy - 150 + 50 * grip)], 42, H_("#f4f5f7"))
    c.set_source_rgba(.85, .92, 1, .07); c.paint()
    c.set_source_rgba(0, 0, 0, .55); c.set_line_width(120); c.new_path(); c.arc(540, 960, 1080, 0, 6.3); c.stroke()

# ------------------------------------------------ the whole timeline (one camera)
def S_world(c, lt):
    t = lt; c.identity_matrix()
    if t < 22.75 or 28.75 <= t < 34.25 or t >= 35.55: space(c, t)
    elif t < 26.3: scene2008(c, t)
    elif t < 27.6: garden(c, t)
    elif t < 28.75: binocs(c, t)
    else: pov_grab(c, t)
    k = cl((t - 22.35) / .4) * (1 - cl((t - 22.95) / .25))
    if k > 0: c.set_source_rgba(1, 1, 1, k); c.paint()
    k = 1 - abs(t - 26.3) / .2
    if k > 0: c.set_source_rgba(.75, .85, 1, k); c.paint()
    k = 1 - cl((t - 28.75) / .25) if 28.75 <= t < 29.0 else 0
    if k > 0: c.set_source_rgba(1, 1, 1, k); c.paint()
    for at in (34.25, 35.55): flash(c, t, at, .14, (.9, .95, 1))
def U_world(c, t): pass
def title(c):
    rr(c, 30, 200, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, "YOU JUMP OFF", 540, 312, 84, "#ffffff", 12); outline_text(c, "THE SPACE STATION", 540, 420, 80, AMBER, 14)

PHRASES = ["You jump off the space station...", "and you never hit the ground.", "You're four hundred kilometres up,", "and Earth is pulling you down", "the whole time.",
           "But you're also flying sideways", "at twenty eight thousand", "kilometres an hour.", "So you fall...", "and keep missing the planet.", "Every ninety minutes,",
           "you go all the way round.", "Sixteen sunrises a day.", "Your tether's gone.", "The station's shrinking.", "Your breath fogs the visor.", "In two thousand and eight,",
           "an astronaut lost a tool bag", "like this.", "People watched it through binoculars", "for months.", "But here's the crazy part.", "Push off toward Earth...",
           "and one lap later,", "the station floats right back to you.", "So... do you grab it,", "or jump again?"]
def build_caps():
    out, i = [], 0
    for ph_ in PHRASES: n = T._n(ph_); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t): return karaoke(c, t, WORDS, CAP, END, y=1500, maxw=760)

class Cam:
    def __call__(s, t): return CC.View(540, 960, 1.0, 0)
CAM = Cam()
TITLE_UNTIL = 1.75
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
BLUR_H = [(7.5, 7.95), (32.75, 33.2)]; BLUR_Z = [(11.45, 12.55), (18.55, 19.1), (31.1, 31.7), (32.3, 32.9), (21.15, 21.6), (2.0, 2.4)]
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        for a, b in BLUR_H:
            k = win(t, a, b, .12) if a < t < b else 0
            if k > 0: img = cv2.blur(img, (int(1 + 70 * k) | 1, 1))
        for a, b in BLUR_Z:
            if a < t < b: kk = math.sin(math.pi * (t - a) / (b - a)); k = int(1 + 24 * kk) | 1; img = cv2.GaussianBlur(img, (k, k), 0)
    img = T.cinematic(np.ascontiguousarray(img), .18)
    if t < END - .35:
        for TT in (2.64, 29.63): img = punch(img, t, TT)
    img = np.ascontiguousarray(img)
    if t < END - .35 and t >= TITLE_UNTIL:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s); caption(c, t); s.flush()
    return img

BOARD = [(0.6, "You jump off the space station..."), (2.7, "...and you never hit the ground."), (4.2, "You're four hundred kilometres up,"),
         (5.6, "and Earth is pulling you down"), (7.0, "the whole time."), (8.4, "But you're also flying sideways"), (10.4, "at 28,000 km/h."),
         (11.9, "So you fall..."), (13.3, "...and keep missing the planet."), (15.0, "Every ninety minutes,"), (16.4, "you go all the way round."),
         (17.8, "Sixteen sunrises a day."), (19.5, "Your tether's gone."), (20.7, "The station's shrinking."), (22.2, "Your breath fogs the visor."),
         (23.5, "In 2008,"), (25.3, "an astronaut lost a tool bag like this."), (27.0, "People watched it through binoculars"), (28.1, "for months."),
         (29.3, "But here's the crazy part."), (30.6, "Push off toward Earth..."), (31.9, "and one lap later,"), (33.5, "the station floats right back to you."),
         (34.9, "So... do you grab it,"), (36.1, "or jump again?"), (36.9, "(loop = frame 1)")]

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/is.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "board": B.make_board(BOARD, frame, os.environ.get("OUT", "/tmp/isboard.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "issjump", "/home/claude/issjump_v.mp4", only)
