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
POSE["DIVE"] = dict(L=(135, 150, False), R=(135, 150, False))
POSE["FLOAT2"] = dict(L=(85, 135, False), R=(85, 135, False))
POSE["PUSH"] = dict(L=(150, 168, False), R=(150, 168, False))
def K(*pairs): return list(pairs)
def LG(*pairs): return [(a, math.log(b)) for a, b in pairs]
LER = LG((0, 5200), (1.72, 4900), (2.5, 8000), (3.25, 8000), (3.9, 1500), (4.87, 1550), (5.4, 7600), (6.55, 7600), (9.2, 7600), (9.7, 9000), (10.3, 9000), (11.0, 7600),
         (11.45, 7600), (12.5, 420), (13.89, 440), (15.36, 440), (15.8, 1100), (16.6, 1150), (16.95, 2600), (18.75, 7000), (28.8, 6000), (31.1, 6000), (31.7, 430),
         (32.3, 450), (32.9, 6000), (35.5, 5600), (36.6, 5200), (END, 5200))
LIMB = K((0, 1450), (1.72, 1470), (2.5, 1050), (3.25, 1060), (3.9, 1150), (4.87, 1160), (5.4, 1350), (6.55, 1350), (9.2, 1350), (9.7, 950), (10.3, 960), (11.0, 1300), (11.45, 1300),
         (12.5, 630), (13.89, 630), (14.3, 760), (15.36, 760), (18.75, 1450), (28.8, 1450), (31.1, 1600), (31.7, 620), (32.3, 600), (32.9, 1500), (35.5, 1480),
         (36.6, 1450), (END, 1450))
ECX = K((0, 540), (13.89, 540), (14.3, 430), (15.36, 430), (15.8, 540), (END, 540))
LON = K((0, 22), (1.72, 21), (7.5, 18), (7.85, 12), (9.2, 0), (11.4, -12), (12.6, -20), (15.36, -30), (16.9, -35), (19.0, -55), (28.8, -60), (34.0, -66), (35.5, 30),
        (36.6, 22), (END, 22))
G = K((0, 0), (11.6, 0), (12.4, 1), (17.3, 1), (17.35, 0), (31.15, 0), (31.6, 1), (32.35, 1), (32.75, 0), (END, 0))
FOL = K((0, 0), (15.3, 0), (15.75, 1), (17.3, 1), (17.35, 0), (END, 0))
YX = K((0, 680), (1.72, 660), (2.5, 560), (3.25, 560), (3.9, 540), (6.55, 540), (10.3, 540), (11.0, 330), (11.45, 330), (18.75, 540), (19.1, 560), (19.89, 560),
       (20.5, 700), (21.15, 700), (21.6, 540), (28.8, 540), (29.93, 540), (31.1, 560), (32.9, 760), (34.1, 760), (34.35, 760), (35.5, 640), (36.6, 680), (END, 680))
YY = K((0, 1050), (1.72, 1080), (2.5, 560), (3.25, 560), (3.9, 650), (4.87, 640), (5.4, 720), (6.55, 740), (7.0, 760), (7.85, 860), (9.2, 900), (9.7, 760), (10.3, 760), (11.0, 1000),
       (11.45, 1000), (18.75, 860 + 284 * 3.0), (19.1, 1000), (19.89, 1000), (20.5, 1120), (21.15, 1120), (21.6, 860 + 284 * 3.4), (22.25, 860 + 284 * 3.4),
       (22.6, 860 + 284 * 6.0), (28.8, 1000), (29.93, 990), (30.25, 900), (31.0, 1080), (31.1, 1090), (32.9, 1150), (34.1, 1150), (34.35, 860 + 284 * 2.2),
       (35.5, 900), (36.6, 1050), (END, 1050))
LYS = LG((0, .95), (1.72, .88), (2.5, .8), (3.25, .8), (3.9, .14), (4.87, .14), (5.4, .8), (6.55, .85), (7.0, 1.05), (7.85, 1.05), (9.2, .8), (9.7, .45), (10.3, .45), (11.0, 1.25),
         (11.45, 1.25), (12.4, .05), (16.95, .05), (18.75, 3.0), (19.1, 1.2), (19.89, 1.2), (20.5, .95), (21.15, .95), (21.6, 3.4), (22.25, 3.4), (22.6, 6.0),
         (28.8, .85), (29.93, .85), (30.25, .78), (31.1, .7), (31.6, .05), (32.35, .05), (32.9, .75), (34.1, .75), (34.35, 2.2), (35.5, 1.0), (36.6, .95), (END, .95))
YR = K((0, -15), (1.72, -28), (2.5, -50), (3.25, -50), (3.9, 0), (4.9, 10), (5.6, -10), (6.55, -10), (7.85, -270), (9.2, -272), (11.0, -268), (11.45, -268),
       (12.4, -240), (16.95, -240), (18.75, 8), (21.15, 4), (21.6, 0), (28.8, 10), (29.93, 0), (31.1, 0), (32.9, 6), (34.1, 0), (35.5, 30), (36.6, -15), (END, -15))
SX = K((0, 170), (1.72, 90), (2.5, 60), (7.55, 1500), (9.2, -900), (19.4, -500), (20.1, 300), (21.1, 330), (28.8, 260), (29.6, 260), (30.25, 560), (31.1, 600), (32.8, -500), (33.9, 400), (35.5, 760),
       (36.6, 170), (END, 170))
SY = K((0, 760), (1.72, 700), (2.5, -700), (7.55, 470), (9.2, 470), (19.4, 380), (20.1, 380), (21.1, 330), (28.8, 560), (29.6, 560), (30.25, 300), (31.1, 300), (32.8, 640), (33.9, 640), (35.5, 520),
       (36.6, 760), (END, 760))
LSS = LG((0, .42), (1.72, .34), (7.55, .55), (9.2, .55), (19.4, .45), (20.1, .36), (21.1, .12), (28.8, .22), (29.6, .22), (30.25, .9), (31.1, .9), (32.8, .9), (33.9, .95), (35.5, .8), (36.6, .42), (END, .42))
def SHOW_ISS(t): return t < 2.5 or 7.5 < t < 9.3 or 19.45 < t < 21.4 or 28.75 < t < 31.8 or 32.25 < t
PS = [(0, "scared", "HANDS_UP"), (0.85, "scared", "REACH_UL"), (1.72, "scared", "HANDS_UP"), (3.26, "unsure", "FLOAT2"), (4.87, "scared", "HANDS_UP"), (5.35, "scared", "REACH_UL"), (5.8, "scared", "REACH_UR"),
      (6.25, "scared", "HANDS_UP"), (6.55, "shocked", "FLOAT2"), (7.56, "shocked", "DIVE"), (11.42, "shocked", "FLOAT2"), (18.75, "shocked", "NERVOUS"),
      (19.89, "scared", "REACH_UL"), (21.15, "scared", "CHEEKS"), (28.8, "unsure", "REACH_UL"), (29.93, "unsure", "PUSH"), (31.09, "unsure", "FLOAT2"),
      (32.28, "happy", "REACH_UL"), (35.5, "scared", "REACH_UL"), (36.2, "scared", "HANDS_UP")]
def pose_at(t):
    i = max(k for k in range(len(PS)) if PS[k][0] <= t + 1e-9)
    t0, e, nm = PS[i]; cur = POSE[nm]
    if i == 0: return e, cur
    pe, pn = PS[i - 1][1], PS[i - 1][2]; prv = POSE[pn]; k = ease(cl((t - t0) / .28))
    if k >= 1: return e, cur
    out = {}
    for sd in ("L", "R"):
        a, b = prv[sd], cur[sd]; out[sd] = (lerp(a[0], b[0], k), lerp(a[1], b[1], k), b[2] if k > .5 else a[2])
    return (e if k > .3 else pe), out

ALT = .13
def th_you(t):
    if t < 12.4: return 0.0
    if t < 13.89: return .55 * ease((t - 12.4) / 1.49)
    if t < 15.36: return .55 + .55 * ease((t - 13.89) / 1.47)
    if t < 17.0: return 1.1 + (2 * math.pi - 1.1) * ease((t - 15.36) / 1.6)
    if t < 17.4: return 2 * math.pi
    if 31.1 < t < 32.9: return 2 * math.pi * ease(cl((t - 31.55) / .75))
    return 0.0

class P_:
    lat0 = -46
def lat_for(er): return lerp(-46, 18, cl((math.log(7000) - math.log(er)) / (math.log(7000) - math.log(700))))
def params(t):
    p = P_(); p.er = math.exp(kf(LER, t)); p.limb = kf(LIMB, t); p.ecx = kf(ECX, t); p.ecy = p.limb + p.er; p.lon = kf(LON, t); p.g = kf(G, t)
    p.yx, p.yy, p.ys, p.yr = kf(YX, t), kf(YY, t), math.exp(kf(LYS, t)), math.radians(kf(YR, t))
    p.sx, p.sy, p.ss = kf(SX, t), kf(SY, t), math.exp(kf(LSS, t))
    fol = kf(FOL, t)
    if fol > 0:                                                                             # camera rides along with the dot round the planet
        th = th_you(t); R = (1 + ALT) * p.er
        p.ecx = lerp(p.ecx, 540 - R * math.sin(th), fol); p.ecy = lerp(p.ecy, 860 + R * math.cos(th), fol)
    p.lat0 = lat_for(p.er)
    return p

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
        x0, y0 = cx + 60 * sc, fy - 430 * sc; L = 300 * sc * tether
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
    rr(c, -w, -size * .95, w, size * 1.15 + 40, 44); c.set_source_rgba(.04, .06, .15, .92); c.fill()
    outline_text(c, big, 0, size * .2, size, col, 12); outline_text(c, small, 0, size * .2 + size * .9, 44, "#ffffff", 7); c.restore()

def speedlines(c, t, k, ang=0.0, n=26):
    if k <= 0: return
    r2 = np.random.default_rng(int(abs(t) * 30) + (7 if t < 0 else 0)); dx, dy = math.cos(ang), math.sin(ang)
    c.set_line_cap(1)
    for _ in range(n):
        x = r2.uniform(-300, W + 300); y = r2.uniform(-300, H + 300); L = r2.uniform(180, 520)
        c.set_source_rgba(1, 1, 1, .28 * k); c.set_line_width(r2.uniform(2, 6)); c.new_path(); c.move_to(x, y); c.line_to(x + L * dx, y + L * dy); c.stroke()

def clock_ui(c, t):
    k = cl((t - 13.8) / .15) * (1 - cl((t - 15.3) / .2))
    if k <= 0: return
    u = ease(cl((t - 13.8) / .25)); q = back(min(1, k / .4)); c.save(); c.translate(820, 400); c.scale(q, q)
    c.set_source_rgba(.04, .06, .15, .94); c.new_path(); c.arc(0, 0, 175, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, .15); c.set_line_width(26); c.new_path(); c.arc(0, 0, 135, 0, 6.3); c.stroke()
    c.set_source_rgb(*H_(AMBER)); c.set_line_cap(1); c.new_path(); c.arc(0, 0, 135, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, u)); c.stroke()
    outline_text(c, "%d" % int(round(90 * u)), 0, 30, 104, AMBER, 10); outline_text(c, "MIN", 0, 88, 42, "#ffffff", 6); c.restore()
    E.tag(c, 820, 640, "ONE LAP OF EARTH", k, 40, "#ffffff")

# ------------------------------------------------ the space view
def space(c, t, ta=None):
    ta = t if ta is None else ta
    p = params(t)
    space_bg(c, ta, drift=-(p.lon - 22) * 6)
    earth_draw(c, ta, p)
    hd = (math.sin(p.yr), -math.cos(p.yr))                                                     # where your head points
    if t < 1.9 or t > 36.0: speedlines(c, ta, (1 - cl((t - 1.6) / .3)) if t < 1.9 else cl((t - 36.0) / .5), -math.pi / 2, 22)
    if SHOW_ISS(t):
        mult = cl(p.er / 6000) if (31.0 < t < 31.8 or 32.2 < t < 33.0) else 1.0; a = 1 - p.g
        if a > .02 and p.ss * mult > .03:
            if a < .99: c.push_group()
            iss(c, p.sx, p.sy, p.ss * mult, .12 + .05 * math.sin(ta * .4), ta)
            if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
    k = 1 - cl((t - 3.05) / .25)
    if k > 0:                                                                                  # your path: down, but bending along the planet instead of hitting it
        sx_, sy_ = p.yx - hd[0] * 470 * p.ys, p.yy - hd[1] * 470 * p.ys
        c.set_source_rgba(1, .85, .35, .9 * k); c.set_line_width(8); c.set_dash([24, 16], -ta * 140); c.new_path(); c.move_to(sx_, sy_)
        c.curve_to(sx_, sy_ + 260, W - 60, p.limb - 150, W + 400, p.limb - 130); c.stroke(); c.set_dash([])
    k = cl((t - 3.2) / .12) * (1 - cl((t - 4.85) / .2))
    if k > 0:
        x = p.yx; y0 = p.yy + 470 * p.ys; y1 = p.limb + 10
        c.set_source_rgba(1, .85, .35, k); c.set_line_width(6); c.set_dash([22, 16]); c.new_path(); c.move_to(x, y0); c.line_to(x, y0 + (y1 - y0) * cl((t - 3.4) / .5)); c.stroke(); c.set_dash([])
        for i in range(9):
            yy = y0 + (y1 - y0) * i / 8; c.set_line_width(5); c.new_path(); c.move_to(x - 22, yy); c.line_to(x + 22, yy); c.stroke()
        counter(c, 760, 930, "%d KM" % int(round(400 * ease(cl((t - 3.2) / .12)))), "STRAIGHT UP", k, size=92)
    k = cl((t - 5.35) / .2) * (1 - cl((t - 6.55) / .2))
    if k > 0:
        for i in range(6):
            ph = ((t * 1.6 + i / 6) % 1)
            for sd in (-1, 1):
                x = p.yx + sd * (170 + 30 * (i % 3)) * p.ys; y = p.yy - 150 * p.ys + ph * 900 * p.ys
                arrow(c, x, y, x, y + 80 * p.ys, "#ffcf5a", k * (1 - ph) * .9, 13 * p.ys)
        E.tag(c, 540, 250, "GRAVITY PULLS YOU DOWN", k, 52, "#ffcf5a")
    k = cl((t - 6.55) / .2) * (1 - cl((t - 7.6) / .2))
    if k > 0:                                                                                  # tumbling: motion arcs round you
        c.set_source_rgba(1, 1, 1, .35 * k); c.set_line_width(10); c.set_line_cap(1)
        for i in range(3):
            a0 = p.yr + i * 2.1; c.new_path(); c.arc(p.yx, p.yy, 560 * p.ys, a0, a0 + .9); c.stroke()
    exp, pose = pose_at(t)
    ys = p.ys; vis = cl((ys - .05) / .07)
    th = th_you(t)
    if p.g > 0:
        ox, oy = (orbit_xy(p, th + .08 * (1 - math.cos(th)) * .5, wob=.07 * math.sin(th)) if 31 < t < 33 else orbit_xy(p, th))
        ax, ay = lerp(p.yx, ox, p.g), lerp(p.yy, oy, p.g)
    else: ax, ay = p.yx, p.yy
    tether = cl((t - 18.85) / .3) if 18.75 < t < 21.2 else 0.0
    fog = cl((t - 21.6) / .9) if 21.4 < t < 23 else 0.0
    if vis > .01:
        if vis < 1: c.push_group()
        look = (p.sx, p.sy) if 19.89 < t < 21.15 else ((ax + 700, ay + 300) if 18.75 < t < 19.89 else None)
        astro(c, ax, ay, ys, p.yr, ta, exp, pose, look=look, tether=tether, fog=fog)
        if vis < 1: c.pop_group_to_source(); c.paint_with_alpha(vis)
    if p.g > .02:
        if 12.2 < t < 17.4:
            trail(c, p, -.3, min(th, 2 * math.pi + .2), alpha=.85 * p.g)
            if 11.9 < t < 13.4:
                kk = cl((t - 11.9) / .2) * (1 - cl((t - 13.1) / .3)) * p.g
                arrow(c, ax, ay + 30, ax, ay + 170, "#ffffff", kk, 10); arrow(c, ax + 30, ay, ax + 200, ay, "#ffcf5a", kk, 10)
                E.tag(c, ax - 150, ay + 250, "FALLING", kk, 38, "#ffffff"); E.tag(c, ax + 250, ay - 70, "SIDEWAYS", kk, 38, "#ffcf5a")
            dot(c, ax, ay, k=p.g, label="YOU" if t < 13.4 else None)
        if 31.2 < t < 32.85:
            c.set_source_rgba(1, 1, 1, .5 * p.g); c.set_line_width(5); c.new_path(); c.arc(p.ecx, p.ecy, p.er * (1 + ALT), 0, 6.3); c.stroke()
            trail(c, p, 0, th, alpha=.9 * p.g, wobf=lambda a: .07 * math.sin(a), thoff=lambda a: .08 * (1 - math.cos(a)) * .5)
            sx_, sy_ = orbit_xy(p, th)
            lab = 31.5 < t < 32.05 and p.g > .9
            dot(c, sx_, sy_, "#ffffff", p.g); dot(c, ax, ay, "#ffd25a", p.g)
            if lab: E.tag(c, sx_ - 200, sy_ - 40, "STATION", p.g, 44, "#ffffff"); E.tag(c, ax + 170, ay + 70, "YOU", p.g, 44, "#ffd25a")
    clock_ui(c, t)
    k = cl((t - 7.6) / .2) * (1 - cl((t - 11.45) / .2)); speedlines(c, t, k, 0.0)
    k = cl((t - 9.0) / .12) * (1 - cl((t - 11.4) / .2))
    if k > 0: counter(c, 540, 360, "{:,} KM/H".format(int(round(28000 * ease(cl((t - 9.0) / .2)) / 100) * 100)), "SIDEWAYS", k)
    k = cl((t - 31.1) / .12) * (1 - cl((t - 32.1) / .15))
    if k > 0: counter(c, 540, 250, "+%d MIN" % int(round(90 * ease(cl((t - 31.1) / .12)))), "ONE LAP LATER", k)
    k = cl((t - 30.25) / .2) * (1 - cl((t - 31.1) / .2))
    if k > 0: arrow(c, p.yx + 300, p.yy - 60, p.yx + 300, p.yy + 260, AMBER, k, 18); E.tag(c, p.yx + 300, p.yy - 130, "TOWARD EARTH", k, 40, "#ffcf5a")

# ------------------------------------------------ 16 sunrises: through your visor
def sunpov(c, t):
    space_bg(c, t, drift=-(t - 16) * 40)
    per = .34; ph = ((t - 16.95) / per) % 1; s_ = math.sin(math.pi * ph)
    p = P_(); p.lat0 = -46; p.er = 9000; p.limb = 1180; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = -40 - (t - 17) * 25
    sx_, sy_ = 760, p.limb + 120 - 420 * s_
    glow(c, sx_, sy_, 640, "#fff0b0", .7 * s_); c.set_source_rgba(1, .97, .82, 1); c.new_path(); c.arc(sx_, sy_, 95, 0, 6.3); c.fill()
    earth_draw(c, t, p)
    c.save(); c.new_path(); c.arc(p.ecx, p.ecy, p.er, 0, 6.3); c.clip(); c.set_source_rgba(.01, .02, .08, .6 * (1 - .65 * s_)); c.paint(); c.restore()
    g = cairo.LinearGradient(0, p.limb - 180, 0, p.limb + 60); g.add_color_stop_rgba(0, 1, .6, .25, 0); g.add_color_stop_rgba(.75, 1, .62, .3, .55 * s_); g.add_color_stop_rgba(1, 1, .62, .3, 0)
    c.set_source(g); c.rectangle(0, p.limb - 180, W, 240); c.fill()
    n = 16
    counter(c, 540, 330, "%d SUNRISES" % n, "EVERY DAY", cl((t - 16.9) / .1))
    for i in range(n):
        xx = 540 - 15 * 54 / 2 + i * 54; kk = back(cl((t - 16.95 - i * .2 / 15) / .1)) * .72
        c.save(); c.translate(xx, 540); c.scale(kk, kk); c.set_source_rgb(1, .8, .25); c.new_path(); c.arc(0, 0, 16, 0, 6.3); c.fill(); c.set_line_width(4)
        for a in range(8): c.move_to(22 * math.cos(a * .785), 22 * math.sin(a * .785)); c.line_to(30 * math.cos(a * .785), 30 * math.sin(a * .785))
        c.stroke(); c.restore()
    c.new_path(); c.rectangle(-50, -50, W + 100, H + 100); c.arc(540, 980, 1010, 0, 6.3); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(.05, .06, .1, .92); c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.set_source_rgba(.85, .88, .95, 1); c.set_line_width(36); c.new_path(); c.arc(540, 980, 1010, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .12); c.set_line_width(40); c.new_path(); c.arc(540, 980, 900, 3.5, 4.3); c.stroke()

def flash(c, t, at, d=.15, col=(1, 1, 1)):
    k = 1 - abs(t - at) / d
    if k > 0: c.set_source_rgba(*col, k); c.paint()

# ------------------------------------------------ 2008: the tool bag drifts away from an astronaut
def bag(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rr(q, -150, -95, 150, 105, 40), H_("#e3e6ea"))
    c.set_source_rgba(.5, .53, .6, 1); c.set_line_width(8); c.new_path(); c.move_to(-130, -20); c.line_to(130, -20); c.stroke()
    for xx in (-80, 80): c.new_path(); c.move_to(xx, -95); c.line_to(xx, 105); c.stroke()
    A.shape(lambda q: (q.move_to(-70, -95), q.curve_to(-60, -190, 60, -190, 70, -95), q.line_to(48, -95), q.curve_to(40, -160, -40, -160, -48, -95), q.close_path()), H_("#b9bdc5"))
    c.restore()
def scene2008(c, t):
    pan = 220 * ease(cl((t - 22.8) / 3.2)); tilt = 1100 * ease(cl((t - 25.7) / .5))
    space_bg(c, t, drift=-pan * .2)
    p = P_(); p.lat0 = -46; p.er = 7600; p.limb = 1500 - tilt; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = 10 - (t - 22) * 2
    earth_draw(c, t, p)
    iss(c, 180 - pan, 640 - tilt * .4, 1.45, .05, t)
    ax, ay = 430 - pan * .6, 1080 - tilt * .5
    u = ease(cl((t - 24.3) / 1.8))
    bx = ax + 250 + 380 * u; by = ay - 330 - 120 * u; rot = .3 * math.sin(t * .9) + .6 * u
    astro(c, ax, ay, .66, .12, t, "shocked" if t > 24.7 else "unsure", POSE["REACH_UR"], look=(bx, by))
    bag(c, bx, by, .62, rot)
    E.tag(c, 540, 360, "2008", cl((t - 22.95) / .3) * (1 - cl((t - 25.55) / .15)), 96, "#ffcf5a")
    k = cl((t - 24.5) / .3) * (1 - cl((t - 25.7) / .2))
    if k > 0: E.tag(c, min(bx, 800), by - 150, "LOST TOOL BAG", k, 44, "#ffffff")

# ------------------------------------------------ the garden: people watching it with binoculars (silhouettes)
def silhouette(c, x, y, s, fc, t, look=(0, -1)):
    c.save(); c.translate(x, y); c.scale(s * fc, s); A = Art(c, 7, OLC); col = H_("#06080f")
    A.shape(lambda q: rr(q, -62, -430, -8, 0, 22), col); A.shape(lambda q: rr(q, 8, -430, 62, 0, 22), col)
    A.poly([(-112, -770), (112, -770), (84, -400), (-84, -400)], col)
    for sd in (-1, 1): A.limb([(sd * 100, -750), (sd * 175, -800), (sd * 46, -915)], 58, col)
    A.ell(-14, -880, 82, 86, col)
    for sd in (-1, 1):
        c.save(); c.translate(sd * 34 + 20, -930); c.rotate(-.75); A.shape(lambda q: rr(q, -26, -150, 26, 10, 14), H_("#0a0e1a")); c.restore()
    c.set_source_rgba(.75, .88, 1, .85); c.set_line_width(10); c.new_path(); c.arc(-14, -880, 88, -1.5, .3); c.stroke()
    c.new_path(); c.move_to(112, -770); c.line_to(84, -400); c.stroke()
    c.restore()
def garden(c, t):
    z = 1 + 2.6 * ease(cl((t - 27.25) / .35)); zx, zy = 590, 1010
    c.save(); c.translate(zx, zy); c.scale(z, z); c.translate(-zx, -zy)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .05, .07, .2); g.add_color_stop_rgb(.62, .24, .26, .48); g.add_color_stop_rgb(1, .5, .38, .52); c.set_source(g); c.rectangle(-W, 0, 3 * W, H + 400); c.fill()
    for x, y, r, ph in STARS:
        if y < 1300: c.set_source_rgba(1, 1, 1, .3 + .4 * (.5 + .5 * math.sin(t * 2 + ph))); c.new_path(); c.arc(x, y, r * .8, 0, 6.3); c.fill()
    bx = 300 + 420 * cl((t - 26.0) / 2.4); glow(c, bx, 330, 46, "#ffffff", .95); c.set_source_rgb(1, 1, 1); c.new_path(); c.arc(bx, 330, 6, 0, 6.3); c.fill()
    E.tag(c, bx + 10, 425, "THE TOOL BAG", cl((t - 26.4) / .3) * (1 - cl((t - 27.2) / .2)), 40, "#ffffff")
    A = Art(c, 7, OLC)
    A.poly([(-80, 1300), (360, 1300), (360, 1560), (-80, 1560)], H_("#1c1e30"), smooth=False); A.poly([(-120, 1300), (140, 1110), (400, 1300)], H_("#151726"), smooth=False)
    c.set_source_rgb(1, .78, .4); c.rectangle(90, 1370, 110, 90); c.fill(); glow(c, 145, 1415, 220, "#ffc060", .3)
    c.set_source_rgb(*H_("#151f18")); c.rectangle(0, 1540, W, 400); c.fill()
    for i in range(13): A.poly([(i * 90, 1400), (i * 90 + 70, 1400), (i * 90 + 70, 1560), (i * 90, 1560)], H_("#2a2228"), smooth=False)
    silhouette(c, 300, 1900, .95, 1, t); silhouette(c, 600, 1930, 1.05, -1, t); silhouette(c, 900, 1880, .9, -1, t)
    c.restore()
def binocs(c, t):
    c.set_source_rgb(0, 0, 0); c.paint()
    z0 = 1.8 - .8 * ease(cl((t - 27.6) / .3)); zt = ease(cl((t - 28.35) / .45)); z = z0 * (1 + 7 * zt)
    gx, gy = 330 + 420 * cl((t - 27.6) / 1.0), 900 - 60 * cl((t - 27.6) / 1.0)
    c.save(); c.translate(gx, gy); c.scale(z, z); c.translate(-gx, -gy)
    c.new_path(); c.arc(390, 900, 330, 0, 6.3); c.new_sub_path(); c.arc(690, 900, 330, 0, 6.3); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.clip()
    g = cairo.LinearGradient(0, 560, 0, 1240); g.add_color_stop_rgb(0, .03, .05, .14); g.add_color_stop_rgb(1, .07, .1, .22); c.set_source(g); c.paint()
    for x, y, r, ph in STARS: c.set_source_rgba(1, 1, 1, .4 + .4 * math.sin(t * 2 + ph)); c.new_path(); c.arc(x, y * .6 + 400, r, 0, 6.3); c.fill()
    glow(c, gx, gy, 90, "#ffffff", .8); bag(c, gx, gy, .16, t)
    c.restore()
    E.tag(c, 540, 380, "VISIBLE FOR MONTHS", cl((t - 27.75) / .3) * (1 - zt), 64, "#ffcf5a")

# ------------------------------------------------ POV: your gloves reach for the handrail
def pov_grab(c, t):
    p = P_(); p.lat0 = -46; p.er = 6000; p.limb = 1350; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = 25
    z = 1.5 - .5 * ease(cl((t - 34.1) / .4))
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900)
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
    c.restore()
    c.set_source_rgba(.85, .92, 1, .07); c.paint()
    c.set_source_rgba(0, 0, 0, .55); c.set_line_width(120); c.new_path(); c.arc(540, 960, 1080, 0, 6.3); c.stroke()

# ------------------------------------------------ the whole timeline (one camera)
def mixs(c, t, fa, fb, k):
    if k <= 0: fa(c, t); return
    if k >= 1: fb(c, t); return
    fa(c, t); c.push_group(); fb(c, t); c.pop_group_to_source(); c.paint_with_alpha(k)
def fog2008(c, t):
    scene2008(c, t); R = 60 + 1500 * ease(cl((t - 22.62) / .45))
    g = cairo.RadialGradient(540, 900, R * .6, 540, 900, R); g.add_color_stop_rgba(0, .93, .95, .98, 0); g.add_color_stop_rgba(1, .93, .95, .98, 1); g.set_extend(cairo.EXTEND_PAD)
    c.set_source(g); c.paint()
def S_world(c, lt):
    t = lt; c.identity_matrix()
    if t < 16.95: space(c, t)
    elif t < 17.1: mixs(c, t, space, sunpov, cl((t - 16.95) / .15))
    elif t < 18.75: sunpov(c, t)
    elif t < 18.9: mixs(c, t, sunpov, space, cl((t - 18.75) / .15))
    elif t < 22.6: space(c, t)
    elif t < 22.75: mixs(c, t, space, fog2008, cl((t - 22.6) / .15))
    elif t < 23.05: fog2008(c, t)
    elif t < 26.0: scene2008(c, t)
    elif t < 26.35:
        u = ease(cl((t - 26.0) / .35)); c.save(); c.translate(0, -H * u); scene2008(c, t); c.restore(); c.save(); c.translate(0, H * (1 - u)); garden(c, t); c.restore()
    elif t < 27.5: garden(c, t)
    elif t < 27.65: mixs(c, t, garden, binocs, cl((t - 27.5) / .15))
    elif t < 28.5: binocs(c, t)
    elif t < 28.68: mixs(c, t, binocs, space, cl((t - 28.5) / .18))
    elif t < 34.1: space(c, t)
    elif t < 34.25: mixs(c, t, space, pov_grab, cl((t - 34.1) / .15))
    elif t < 35.5: pov_grab(c, t)
    elif t < 35.65: mixs(c, t, pov_grab, lambda c_, t_: space(c_, t_, t_ - END), cl((t - 35.5) / .15))
    else:
        space(c, t, t - END)
        k = cl((t - 36.25) / .4)
        if k > 0: c.push_group(); title(c); c.pop_group_to_source(); c.paint_with_alpha(k)
def U_world(c, t): pass
def title(c):
    rr(c, 30, 190, 1050, 600, 40); c.set_source_rgba(.04, .06, .15, .97); c.fill()
    outline_text(c, "YOU JUMP OFF", 540, 300, 80, "#ffffff", 12); outline_text(c, "THE SPACE STATION", 540, 410, 80, "#ffffff", 12)
    outline_text(c, "...AND NEVER LAND", 540, 530, 84, AMBER, 14)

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
def caption(c, t): return karaoke(c, t, WORDS, CAP, END, y=1390, maxw=900)

class Cam:
    def __call__(s, t): return CC.View(540, 960, 1.0, 0)
CAM = Cam()
TITLE_UNTIL = 1.72
SH = [(0.0, "world", S_world, U_world)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
BLUR_H = [(7.5, 7.95), (32.75, 33.2)]; BLUR_V = [(25.95, 26.4)]
BLUR_Z = [(11.45, 12.55), (18.7, 19.1), (31.1, 31.7), (32.3, 32.9), (21.15, 21.6), (1.9, 2.5), (16.6, 17.15), (34.05, 34.3), (35.45, 35.7), (28.4, 28.75), (27.2, 27.7), (22.25, 22.7), (9.15, 9.7), (10.3, 11.0), (3.25, 3.95), (4.87, 5.45), (29.6, 30.3)]
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        for a, b in BLUR_H:
            k = win(t, a, b, .12) if a < t < b else 0
            if k > 0: img = cv2.blur(img, (int(1 + 70 * k) | 1, 1))
        for a, b in BLUR_V:
            k = win(t, a, b, .12) if a < t < b else 0
            if k > 0: img = cv2.blur(img, (1, int(1 + 50 * k) | 1))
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
