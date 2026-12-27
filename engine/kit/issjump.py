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
WARP = os.environ.get("WARP")                       # re-voice: path to the new voice's words.json; animation is time-warped to it
if WARP:
    import isswarp; ANC, END_OUT = isswarp.build("/home/claude/issjump/words.json", WARP, END)
else: ANC, END_OUT = None, END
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
from readaloud import random_casual, MUM
ASTRO2 = dict(random_casual("mom", 31, MUM), top=H_("#eceef2"), top2=H_("#eceef2"), pants=H_("#e2e4ea"), shoe=H_("#7a7e88"), hair=H_("#e3c27a"), skin=H_("#f0c4a0"))
ASTRO2["over_torso"] = suit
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
POSE["LEAP"] = dict(L=(55, 40, False), R=(140, 150, False), legs="leap")
POSE["TUCK"] = dict(L=(150, 168, False), R=(150, 168, False), legs="kick")
POSE["KICK"] = dict(L=(150, 168, False), R=(150, 168, False), legs="kick")
POSE["DIVEL"] = dict(L=(135, 150, False), R=(135, 150, False), legs="dive")
POSE["CROUCH"] = dict(L=(28, 18, False), R=(28, 18, False), legs="tuck")
def K(*pairs): return list(pairs)
def LG(*pairs): return [(a, math.log(b)) for a, b in pairs]
LER = LG((0, 400), (0.5, 430), (1.72, 1300), (2.5, 8000), (3.25, 8000), (3.9, 1500), (4.87, 1250), (5.4, 7600), (6.55, 7600), (9.15, 7600), (9.6, 1300), (10.5, 1250),
         (11.0, 7600), (11.42, 7600), (11.9, 9500), (12.6, 420), (13.6, 440), (14.0, 7000), (15.2, 7000), (15.6, 1100), (16.6, 1150), (16.9, 2200), (18.75, 7000),
         (28.8, 6000), (29.93, 6000), (30.6, 5000), (31.1, 4800), (31.7, 430), (32.3, 450), (32.9, 6000), (34.05, 5600), (35.45, 1400), (36.3, 1400), (END, 400))
LIMB = K((0, 1240), (0.5, 1250), (1.72, 1320), (2.5, 1050), (3.25, 1060), (3.9, 1260), (4.87, 1270), (5.4, 1350), (6.55, 1350), (9.15, 1350), (9.6, 1150), (10.5, 1150),
         (11.0, 1350), (11.42, 1350), (11.9, 1050), (12.6, 630), (13.6, 630), (14.0, 1300), (15.2, 1300), (15.6, 760), (18.75, 1750), (22.6, 1750), (28.8, 1750),
         (29.93, 1750), (30.6, 1400), (31.1, 1300), (31.7, 620), (32.3, 600), (32.9, 1750), (34.05, 1750), (35.45, 1300), (36.3, 1300), (END, 1240))
ECX = K((0, 500), (1.72, 540), (36.3, 540), (END, 500))
LON = K((0, 22), (1.72, 17), (3.25, 15), (4.87, 8), (7.5, 4), (7.85, 0), (9.2, -16), (11.4, -36), (12.6, -42), (13.6, -44), (15.2, -60), (16.9, -35), (19.0, -55),
        (28.8, -60), (34.0, -66), (35.4, 24), (END, 22))
G = K((0, 0), (11.95, 0), (12.5, 1), (13.6, 1), (13.95, 0), (31.15, 0), (31.6, 1), (32.35, 1), (32.75, 0), (END, 0))
FOL = K((0, 0), (15.3, 0), (15.75, 1), (17.1, 1), (17.15, 0), (END, 0))
YX = K((0, 600), (1.0, 620), (1.72, 600), (2.5, 560), (3.25, 560), (3.9, 540), (6.55, 540), (10.3, 540), (11.0, 430), (11.42, 430), (11.9, 540), (13.6, 540),
       (15.2, 540), (15.6, 540), (18.75, 330), (19.1, 380), (19.89, 560), (20.3, 680), (21.15, 690), (21.6, 540), (28.6, 540), (29.3, 540), (29.93, 560), (31.1, 560),
       (32.9, 500), (34.05, 500), (35.45, 470), (36.3, 470), (END, 600))
YY = K((0, 880), (1.0, 900), (1.72, 1010), (2.5, 560), (3.25, 560), (3.9, 520), (4.87, 520), (5.4, 720), (6.55, 740), (7.0, 760), (7.85, 860), (9.2, 900),
       (9.6, 880), (10.5, 880), (11.0, 1000), (11.42, 1000), (11.9, 900), (13.6, 900), (14.0, 800), (15.2, 840), (15.6, 860), (17.1, 860), (18.75, 760),
       (19.1, 820), (19.89, 900), (20.3, 1080), (21.15, 1090), (21.6, 860 + 284 * 3.4), (22.25, 860 + 284 * 3.4), (22.6, 860 + 284 * 6.0), (28.6, 860 + 284 * 1.9), (29.3, 860 + 284 * 1.9),
       (29.85, 860), (29.93, 860), (30.3, 900), (31.1, 900), (32.9, 1000), (34.05, 1000), (35.45, 880), (36.3, 900), (END, 880))
LYS = LG((0, .95), (1.0, 1.0), (1.72, .95), (2.5, .8), (3.25, .8), (3.9, .8), (4.87, .8), (5.4, .8), (6.55, .85), (7.0, 1.05), (7.85, 1.05), (9.15, .8), (9.6, .38),
         (10.5, .38), (11.0, 1.05), (11.42, 1.05), (11.9, .85), (12.5, .05), (13.6, .05), (14.0, .8), (15.2, .95), (15.6, .62), (17.1, .62), (18.75, 1.6),
         (19.1, 1.4), (19.89, 1.22), (20.3, 1.1), (21.15, 1.15), (21.6, 3.4), (22.25, 3.4), (22.6, 6.0), (28.6, 1.9), (29.3, 1.9), (29.85, .8), (29.93, .8), (30.3, .75), (31.1, .75),
         (31.6, .05), (32.35, .05), (32.9, .75), (34.05, .75), (35.45, .8), (36.3, .8), (END, .95))
YR = K((0, 60), (1.72, 30), (2.5, 40), (3.25, -20), (3.9, 0), (4.87, 40), (5.4, 0), (5.6, -10), (6.55, -10), (7.85, -270), (9.2, -272), (11.0, -268),
       (11.42, -268), (11.9, -420), (12.5, -420), (14.0, -456), (15.2, -440), (15.36, -207), (17.0, 90), (18.75, 8), (19.1, 6), (19.89, -6), (21.15, 4), (21.6, 0), (28.6, -6), (29.3, 6),
       (29.85, 178), (30.3, 182), (31.1, 185), (31.6, 360), (32.35, 360), (32.9, 366), (34.05, 360), (35.45, 360), (36.3, 355), (END, 420))
SX = K((0, 260), (1.0, 200), (1.72, 120), (2.5, -150), (7.55, 1500), (9.2, -900), (19.4, -500), (20.1, 300), (21.1, 330), (28.8, 260), (29.35, 260), (29.85, 560),
       (29.93, 560), (30.6, 600), (31.1, 600), (32.35, 1100), (32.9, 980), (33.9, 800), (34.05, 800), (35.45, 420), (36.3, 410), (END, 260))
SY = K((0, 1500), (1.0, 1400), (1.72, 650), (2.5, -700), (7.55, 470), (9.2, 470), (19.4, 380), (20.1, 380), (21.1, 330), (28.8, 560), (29.35, 560), (29.85, 370),
       (29.93, 370), (30.6, -450), (31.1, -450), (32.35, 640), (34.05, 640), (35.45, 1250), (36.3, 1250), (END, 1500))
LSS = LG((0, .55), (1.72, .2), (7.55, .55), (9.2, .55), (19.4, .45), (20.1, .36), (21.1, .12), (28.8, .22), (29.35, .22), (29.85, .9), (31.1, .9), (32.35, .45),
         (32.9, .7), (33.9, .95), (34.05, .95), (35.45, .45), (36.3, .45), (END, .55))
def SHOW_ISS(t): return t < 2.5 or 7.5 < t < 9.3 or 19.45 < t < 21.4 or 28.75 < t < 31.8 or 32.25 < t
PS = [(0, "shocked", "LEAP"), (1.72, "scared", "DIVE"), (3.26, "unsure", "FLOAT2"), (4.87, "scared", "HANDS_UP"), (5.35, "scared", "REACH_UL"), (5.8, "scared", "REACH_UR"),
      (6.25, "scared", "HANDS_UP"), (6.55, "shocked", "FLOAT2"), (7.56, "shocked", "DIVEL"), (11.42, "scared", "HANDS_UP"), (11.95, "shocked", "FLOAT2"), (15.3, "shocked", "DIVE"), (18.75, "shocked", "NERVOUS"),
      (19.89, "scared", "REACH_UL"), (21.15, "scared", "CHEEKS"), (28.6, "happy", "REACH_UL"), (29.35, "unsure", "TUCK"), (29.93, "shocked", "KICK"), (30.7, "shocked", "DIVE"),
      (31.09, "unsure", "FLOAT2"), (32.28, "happy", "REACH_UR"), (35.45, "unsure", "CROUCH"), (36.3, "shocked", "LEAP")]
W1, W2 = 2 * math.pi * 16 / 37.0, 2 * math.pi * 21 / 37.0
def pose_at(t):
    e, po = pose_at0(t); po = dict(po)
    for j, sd in enumerate(("L", "R")):
        a = po[sd]; po[sd] = (a[0] + 9 * math.sin(t * W1 + j * 2.1), a[1] + 13 * math.sin(t * W2 + j * 1.3), a[2])
    return e, po
def pose_at0(t):
    i = max(k for k in range(len(PS)) if PS[k][0] <= t + 1e-9)
    t0, e, nm = PS[i]; cur = POSE[nm]
    if i == 0: return e, cur
    pe, pn = PS[i - 1][1], PS[i - 1][2]; prv = POSE[pn]; k = ease(cl((t - t0) / .28))
    if k >= 1: return e, cur
    out = {}
    for sd in ("L", "R"):
        a, b = prv[sd], cur[sd]; out[sd] = (lerp(a[0], b[0], k), lerp(a[1], b[1], k), b[2] if k > .5 else a[2])
    lg = (cur if k > .4 else prv).get("legs")
    if lg: out["legs"] = lg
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
    if t < 1.75 or t > 36.0:                                                                 # frame 1: handheld shake as you shove off
        sh = 1 - cl((t - 1.4) / .35) if t < 1.75 else cl((t - 36.0) / .5); tt = t if t < 1.75 else t - END
        p.yx += 9 * sh * math.sin(tt * 37); p.yy += 7 * sh * math.sin(tt * 29 + 1); p.sx += 5 * sh * math.sin(tt * 31)
    if 18.8 < t < 22.3 or 32.9 < t < 34.1: p.yy += 14 * math.sin(t * 2.2)  # floating, never standing
    if 29.93 < t < 30.4:                                                                     # the kick: camera jolt
        sh = 1 - cl((t - 29.93) / .47); p.yx += 16 * sh * math.sin(t * 61); p.yy += 12 * sh * math.sin(t * 47); p.sx += 10 * sh * math.sin(t * 53)
    fol = kf(FOL, t)
    if fol > 0:                                                                             # camera rides along with the dot round the planet
        th = th_you(t); R = (1 + ALT) * p.er
        p.ecx = lerp(p.ecx, 540 - R * math.sin(th), fol); p.ecy = lerp(p.ecy, 860 + R * math.cos(th), fol)
    p.lat0 = lat_for(p.er)
    return p

# ------------------------------------------------ drawing pieces
def space_bg(c, t, drift=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .02, .025, .07); g.add_color_stop_rgb(1, .04, .05, .12); c.set_source(g); c.rectangle(-20, -20, W + 40, H + 40); c.fill()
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

LEGS = {"leap": [((40, 0), (175, 140), (120, 330)), ((-40, 0), (-130, 175), (-265, 285))],
        "tuck": [((40, 0), (150, 130), (75, 262)), ((-40, 0), (-150, 130), (-75, 262))],
        "kick": [((40, 0), (72, 190), (84, 385)), ((-40, 0), (-72, 190), (-84, 385))],
        "dive": [((40, 0), (82, 185), (62, 375)), ((-40, 0), (-72, 160), (-150, 318))]}
def float_legs(t):
    a, b = math.sin(t * W1 * .5), math.sin(t * W1 * .5 + 2.2)
    return [((40, 0), (78 + 22 * a, 176), (52 + 34 * a, 362)), ((-40, 0), (-74 - 22 * b, 172), (-58 - 30 * b, 356))]
def draw_legs(c, cx, fy, sc, kind, t=0.0):
    hy = fy - 400 * sc; A = Art(c, 6, OLC)
    for pts in (float_legs(t) if kind == "float" else LEGS[kind]):
        P = [(cx + x * sc, hy + y * sc) for x, y in pts]
        A.limb(P, 66 * sc, H_("#e2e5ea"))
        (kx, ky), (ax, ay) = P[1], P[2]; a = math.atan2(ay - ky, ax - kx); fw = 1 if pts[2][0] >= 0 else -1
        c.save(); c.translate(ax, ay); c.rotate(a - math.pi / 2); c.scale(fw, 1); A2 = Art(c, 6, OLC)
        A2.shape(lambda q: rr(q, -38 * sc, -12 * sc, 52 * sc, 36 * sc, 15 * sc), H_("#80858f")); c.restore()
def astro(c, cx, cy, sc, rot, t, exp, pose, seed=3, look=None, tether=0.0, fog=0.0, pack=True, kind="man", st=None, legs=None):
    fy = cy + 450 * sc
    legs = legs or (pose.get("legs") if isinstance(pose, dict) else None) or "float"
    c.save(); c.translate(cx, cy); c.rotate(rot); c.translate(-cx, -cy)
    if legs: draw_legs(c, cx, fy, sc, legs, t)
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
    if legs: c.save(); c.rectangle(cx - 3000, fy - 4000, 6000, 4000 - 385 * sc); c.clip()
    act(c, kind, st or ASTRO, cx, fy, sc, t + 1000, exp, pose, seed, shadow_w=False, look_at=look)
    if legs: c.restore()
    acting.LIGHT = None
    hx, hy, r = cx, fy - 734 * sc, 150 * sc
    c.set_source_rgba(.85, .92, 1, .1); c.new_path(); c.arc(hx, hy, r, 0, 6.3); c.fill()
    if fog > 0:
        c.save(); c.new_path(); c.arc(hx, hy, r, 0, 6.3); c.clip()
        g = cairo.RadialGradient(hx, hy + r * .95, r * .15, hx, hy + r * .95, r * (.3 + .62 * fog)); g.add_color_stop_rgba(0, 1, 1, 1, .9 * fog); g.add_color_stop_rgba(.7, 1, 1, 1, .6 * fog); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.paint(); c.restore()
    c.set_source_rgba(.92, .93, .96, 1); c.set_line_width(12 * sc); c.new_path(); c.arc(hx, hy, r, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .55); c.set_line_width(8 * sc); c.new_path(); c.arc(hx, hy, r - 18 * sc, 3.6, 4.3); c.stroke()
    A = Art(c, 5, OLC); A.ell(hx, hy + r - 8 * sc, r * .78, 26 * sc, H_("#b8bcc6"))
    c.restore()

def dot(c, x, y, col="#ffd25a", k=1.0, label=None):
    if k <= 0: return
    glow(c, x, y, 70, col, .55 * k); c.set_source_rgba(*H_(col), k); c.new_path(); c.arc(x, y, 13, 0, 6.3); c.fill()
    c.set_source_rgba(*OLC, k); c.set_line_width(4); c.stroke()
    if label: E.tag(c, x, y - 75, label, k, 50, col)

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

def burst(c, x, y, age, s=1.0):
    """A clean white push-off burst: a flash disc and radiating strokes (opaque, no smudge)."""
    if age < 0 or age > .9: return
    u = age / .9; a = (1 - u) ** 1.3
    glow(c, x, y, 190 * s, "#ffffff", .8 * a)
    c.set_source_rgba(1, 1, 1, 1 - cl((u - .5) / .5)); c.new_path(); c.arc(x, y, (18 + 40 * (1 - u)) * s, 0, 6.3); c.fill()
    c.set_line_cap(1); c.set_line_width(9 * s)
    for i in range(10):
        an = i * .628 + .3; r0 = (40 + 120 * ease(min(1, age / .4))) * s; r1 = r0 + (60 + 40 * (i % 2)) * s * (1 - u)
        c.set_source_rgba(1, 1, 1, a); c.new_path(); c.move_to(x + r0 * math.cos(an), y + r0 * math.sin(an)); c.line_to(x + r1 * math.cos(an), y + r1 * math.sin(an)); c.stroke()
def puff(c, x, y, age, s=1.0):
    """A burst of suit-thruster vapour plus a few flecks, growing and fading with age (s)."""
    if age < 0 or age > 1.1: return
    u = age / 1.1; a = (1 - u) ** 1.4
    for i in range(9):
        an = i * 2.4 + 1.1; d = (40 + 150 * ease(min(1, age / .5))) * s * (.6 + .4 * ((i * 37) % 10) / 10)
        r = (46 + 60 * u) * s * (.7 + .3 * ((i * 53) % 7) / 7)
        c.set_source_rgba(1, 1, 1, .55 * a); c.new_path(); c.arc(x + d * math.cos(an), y + d * math.sin(an) * .7, r, 0, 6.3); c.fill()
    for i in range(8):
        an = i * .79 + .3; d = 420 * s * ease(min(1, age / .7))
        c.set_source_rgba(.78, .8, .86, a); c.new_path(); c.arc(x + d * math.cos(an), y + d * math.sin(an), 7 * s, 0, 6.3); c.fill()
def orbit_streaks(c, p, ta, k):
    """Speed streaks that run along your orbit (concentric with the Earth), sliding back past you."""
    if k <= 0: return
    a_you = math.atan2(p.yx - p.ecx, p.ecy - p.yy); R0 = math.hypot(p.yx - p.ecx, p.ecy - p.yy)
    c.set_line_cap(1)
    for i in range(30):
        dr = ((i * 97) % 23 - 11) * 55; ln = .03 + .05 * ((i * 31) % 7) / 7
        a = a_you + .35 - (((ta * .55 + i * .173) % 1.0) * 1.0)
        al = (.18 + .35 * ((i * 13) % 5) / 5) * k
        c.set_source_rgba(1, 1, 1, al); c.set_line_width(3 + (i % 3) * 2); c.new_path(); c.arc(p.ecx, p.ecy, R0 + dr, -math.pi / 2 + a - ln, -math.pi / 2 + a); c.stroke()
def side_streaks(c, ta, k):
    """Bright sideways streaks sliding across the whole screen (smooth, loop-safe)."""
    if k <= 0: return
    c.set_line_cap(1)
    for i in range(34):
        y = 60 + (i * 571) % 1800; L = 220 + (i * 137) % 420; sp = 2200 + (i * 211) % 1400
        x = (i * 389 - ta * sp) % (W + 900) - 450
        c.set_source_rgba(1, 1, 1, (.22 + .4 * ((i * 7) % 5) / 5) * k); c.set_line_width(3 + (i * 3) % 7)
        c.new_path(); c.move_to(x, y); c.line_to(x + L, y); c.stroke()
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
    u = ease(cl((t - 13.8) / .25)); q = back(min(1, k / .4)); c.save(); c.translate(760, 400); c.scale(q, q)
    c.set_source_rgba(.04, .06, .15, .94); c.new_path(); c.arc(0, 0, 175, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, .15); c.set_line_width(26); c.new_path(); c.arc(0, 0, 135, 0, 6.3); c.stroke()
    c.set_source_rgb(*H_(AMBER)); c.set_line_cap(1); c.new_path(); c.arc(0, 0, 135, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, u)); c.stroke()
    outline_text(c, "90", 0, 30, 104, AMBER, 10); outline_text(c, "MIN", 0, 88, 42, "#ffffff", 6); c.restore()
    E.tag(c, 760, 640, "ONE LAP OF EARTH", k, 42, "#ffffff")

# ------------------------------------------------ the space view
def space(c, t, ta=None):
    ta = t if ta is None else ta
    p = params(t)
    space_bg(c, ta, drift=-(p.lon - 22) * 6)
    earth_draw(c, ta, p)
    hd = (math.sin(p.yr), -math.cos(p.yr))                                                     # where your head points
    if t < 1.9 or t > 36.2: side_streaks(c, ta, (1 - cl((t - 1.5) / .4)) if t < 1.9 else cl((t - 36.2) / .45))
    if SHOW_ISS(t):
        mult = cl(p.er / 6000) if (31.0 < t < 31.8 or 32.2 < t < 33.0) else 1.0; a = 1 - p.g
        if a > .02 and p.ss * mult > .03:
            if a < .99: c.push_group()
            iss(c, p.sx, p.sy, p.ss * mult, .12 + .05 * math.sin(ta * .4), ta)
            if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
    k = 1 - cl((t - 2.0) / .3) if t < 2.3 else (cl((t - 36.2) / .4) if t > 36.2 else 0)
    if k > 0:                                                                                  # frame 1: your orbit, a glowing path wrapping round the curved Earth
        hd_ = (math.sin(p.yr), -math.cos(p.yr)); S = (p.yx + hd_[0] * 400 * p.ys, p.yy + hd_[1] * 400 * p.ys)
        R2 = p.er * 1.3; th_e = .85; E_ = (p.ecx + R2 * math.sin(th_e), p.ecy - R2 * math.cos(th_e)); tg = (math.cos(th_e), math.sin(th_e))
        def pth(q):
            q.new_path(); q.move_to(*S); q.curve_to(S[0] + 110, S[1] + 10, E_[0] - tg[0] * 230, E_[1] - tg[1] * 230, *E_)
            q.arc(p.ecx, p.ecy, R2, -math.pi / 2 + th_e, -math.pi / 2 + 1.95)
        c.set_line_cap(1)
        for wdt, al in ((40, .12), (22, .25)): c.set_source_rgba(1, .82, .3, al * k); c.set_line_width(wdt); pth(c); c.stroke()
        c.set_source_rgba(1, .86, .4, .95 * k); c.set_line_width(11); c.set_dash([28, 20], -ta * 260); pth(c); c.stroke(); c.set_dash([])
        th = 1.95; ex, ey = p.ecx + R2 * math.sin(th), p.ecy - R2 * math.cos(th)
        arrow(c, ex - 55 * math.cos(th), ey - 55 * math.sin(th), ex, ey, (1, .86, .4), k, 18)
    pa = ta + .3                                                                                # push-off puff where your boots left the station
    if (t < 1.4 or t > 36.3) and pa > 0: burst(c, p.sx - 30 * p.ss / .55, p.sy - 330 * p.ss / .55, pa, 1.0)
    pa = t - 29.93
    if 29.93 < t < 31.0: burst(c, p.sx, p.sy + 170 * p.ss / .9, pa, 1.3)
    k = (1 - cl((t - 3.05) / .25)) * cl((t - 1.85) / .25)
    if k > 0:                                                                                  # your path: down, but bending along the planet instead of hitting it
        sx_, sy_ = p.yx + hd[0] * 420 * p.ys, p.yy + hd[1] * 420 * p.ys
        c.set_source_rgba(1, .85, .35, .9 * k); c.set_line_width(8); c.set_dash([24, 16], -ta * 140); c.new_path(); c.move_to(sx_, sy_)
        c.curve_to(sx_, sy_ + 260, W - 60, p.limb - 150, W + 400, p.limb - 130); c.stroke(); c.set_dash([])
    k = cl((t - 3.2) / .12) * (1 - cl((t - 4.85) / .2))
    if k > 0:
        x = p.yx + 150; y0 = p.yy + 440 * p.ys; y1 = p.limb + 4; gr = cl((t - 3.35) / .45); yb = y0 + (y1 - y0) * gr
        c.set_source_rgba(1, .85, .35, k); c.set_line_width(10); c.set_line_cap(1); c.new_path(); c.move_to(x, y0); c.line_to(x, yb); c.stroke()
        for i in range(11):
            yy = y0 + (y1 - y0) * i / 10
            if yy <= yb: c.set_line_width(6); c.new_path(); c.move_to(x - (34 if i % 5 == 0 else 20), yy); c.line_to(x + (34 if i % 5 == 0 else 20), yy); c.stroke()
        arrow(c, x, y0 + 40, x, y0, "#ffd25a", k, 16)
        if gr > .95: arrow(c, x, y1 - 40, x, y1, "#ffd25a", k, 16)
        counter(c, x - 210, (y0 + y1) / 2 + 20, "400 KM", "STRAIGHT UP", k, size=72)
    k = cl((t - 5.35) / .2) * (1 - cl((t - 6.55) / .2))
    if k > 0:
        for i in range(6):
            ph = ((t * 1.6 + i / 6) % 1)
            for sd in (-1, 1):
                x = p.yx + sd * (170 + 30 * (i % 3)) * p.ys; y = p.yy - 150 * p.ys + ph * 900 * p.ys
                arrow(c, x, y, x, y + 80 * p.ys, "#ffcf5a", k * (1 - ph) * .9, 13 * p.ys)
    k = max(cl((t - 6.55) / .2) * (1 - cl((t - 7.6) / .2)), cl((t - 11.42) / .1) * (1 - cl((t - 11.9) / .1)))
    if k > 0:                                                                                  # tumbling: motion arcs round you
        c.set_source_rgba(1, 1, 1, .35 * k); c.set_line_width(10); c.set_line_cap(1)
        for i in range(3):
            a0 = p.yr + i * 2.1; c.new_path(); c.arc(p.yx, p.yy, 560 * p.ys, a0, a0 + .9); c.stroke()
    exp, pose = pose_at(t)
    ys = p.ys; vis = cl((ys - .05) / .07)
    th = th_you(t)
    if p.g > 0:
        ox, oy = (orbit_xy(p, th + .08 * (1 - math.cos(th)) * .5, wob=.16 * math.sin(th)) if 31 < t < 33 else orbit_xy(p, th))
        ax, ay = lerp(p.yx, ox, p.g), lerp(p.yy, oy, p.g)
    else: ax, ay = p.yx, p.yy
    tether = 1.0 if 18.7 < t < 21.2 else 0.0
    fog = cl((t - 21.25) / .7) if 21.2 < t < 23 else 0.0
    kk = cl((.42 - ys) / .15) * vis * (1 - p.g)
    if kk > 0: glow(c, ax, ay, 230, "#ffd25a", .55 * kk)
    if vis > .01:
        if vis < 1: c.push_group()
        look = (p.sx, p.sy) if 19.89 < t < 21.15 else ((ax + 700, ay + 300) if 18.75 < t < 19.89 else None)
        astro(c, ax, ay, ys, p.yr, ta, exp, pose, look=look, tether=tether, fog=fog)
        if vis < 1: c.pop_group_to_source(); c.paint_with_alpha(vis)
    if p.g > .02:
        if 12.2 < t < 13.8:
            trail(c, p, -.3, min(th, 2 * math.pi + .2), alpha=.85 * p.g)
            if 11.9 < t < 13.4:
                kk = cl((t - 11.9) / .2) * (1 - cl((t - 13.1) / .3)) * p.g
                arrow(c, ax, ay + 60, ax, ay + 220, "#ffffff", kk, 10); arrow(c, ax + 60, ay, ax + 220, ay, "#ffcf5a", kk, 10)
                E.tag(c, ax, ay + 300, "FALLING", kk, 50, "#ffffff"); E.tag(c, min(ax + 250, 870), ay - 80, "SIDEWAYS", kk, 50, "#ffcf5a")
            glow(c, ax, ay, 110, "#ffd25a", .5 * p.g); astro(c, ax, ay, .2 * p.g, math.pi / 2 + th, ta, "shocked", POSE["DIVE"])
            if t < 13.4: E.tag(c, max(130, ax - 140), ay - 120, "YOU", p.g, 50, "#ffd25a")
        if 31.2 < t < 32.85:
            c.set_source_rgba(1, 1, 1, .5 * p.g); c.set_line_width(5); c.new_path(); c.arc(p.ecx, p.ecy, p.er * (1 + ALT), 0, 6.3); c.stroke()
            trail(c, p, 0, 2 * math.pi, alpha=.3 * p.g, wobf=lambda a: .16 * math.sin(a), thoff=lambda a: .08 * (1 - math.cos(a)) * .5)
            trail(c, p, 0, th, alpha=.95 * p.g, dashed=False, wobf=lambda a: .16 * math.sin(a), thoff=lambda a: .08 * (1 - math.cos(a)) * .5)
            sx_, sy_ = orbit_xy(p, th)
            lab = 31.5 < t < 32.05 and p.g > .9
            dot(c, sx_, sy_, "#ffffff", p.g); dot(c, ax, ay, "#ffd25a", p.g)
            if lab: E.tag(c, max(190, min(sx_ - 190, 890)), sy_ - 40, "STATION", p.g, 44, "#ffffff"); E.tag(c, max(150, min(ax + 150, 930)), min(ay + 80, 1240), "YOU", p.g, 44, "#ffd25a")
    k = cl((t - 9.45) / .15) * (1 - cl((t - 10.6) / .2))
    if k > 0:                                                                                   # streak: you cross the planet
        R = math.hypot(p.yx - p.ecx, p.ecy - p.yy); a0 = math.atan2(p.yx - p.ecx, p.ecy - p.yy); c.set_line_cap(1)
        for wdt, al in ((90, .14), (44, .3), (18, 1.0)):
            g = cairo.LinearGradient(p.ecx + R * math.sin(a0 - 1.0), 0, p.yx, 0); g.add_color_stop_rgba(0, 1, .85, .4, 0); g.add_color_stop_rgba(1, 1, .85, .4, al * k)
            c.set_source(g); c.set_line_width(wdt); c.new_path(); c.arc(p.ecx, p.ecy, R, -math.pi / 2 + a0 - 1.0, -math.pi / 2 + a0 - .03); c.stroke()
    clock_ui(c, t)
    k = cl((t - 7.6) / .2) * (1 - cl((t - 11.45) / .2)); speedlines(c, t, k, 0.0)
    k = cl((t - 9.0) / .12) * (1 - cl((t - 11.4) / .2))
    if k > 0: counter(c, 540, 360, "28,000 KM/H", "SIDEWAYS", k)
    k = cl((t - 31.1) / .12) * (1 - cl((t - 32.1) / .15))
    if k > 0: counter(c, 540, 250, "+90 MIN", "ONE LAP LATER", k)
    k = cl((t - 29.95) / .1) * (1 - cl((t - 31.0) / .15))
    if k > 0: speedlines(c, ta, k, -math.pi / 2, 22)

# ------------------------------------------------ 16 sunrises: through your visor
def sunpov(c, t):
    space_bg(c, t, drift=-(t - 16) * 40)
    per = .32; ph = ((t - 16.85) / per) % 1; s_ = math.sin(math.pi * ph)
    p = P_(); p.lat0 = -46; p.er = 9000; p.limb = 1180; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = -40 - (t - 17) * 25
    sx_, sy_ = 330 + 460 * ph, p.limb + 150 - 470 * s_
    g = cairo.LinearGradient(0, 0, 0, p.limb); g.add_color_stop_rgba(0, .2, .42, .85, .2 + .2 * s_); g.add_color_stop_rgba(1, 1, .55, .2, .3 + .3 * s_)
    c.set_source(g); c.rectangle(0, 0, W, p.limb); c.fill()
    glow(c, sx_, sy_, 700, "#ffb347", .5 + .3 * s_); c.set_source_rgb(1, .86, .38); c.new_path(); c.arc(sx_, sy_, 115, 0, 6.3); c.fill()
    c.set_source_rgba(1, .75, .3, .9); c.set_line_width(10)
    for a in range(12): c.new_path(); c.move_to(sx_ + 140 * math.cos(a * .5236), sy_ + 140 * math.sin(a * .5236)); c.line_to(sx_ + 185 * math.cos(a * .5236), sy_ + 185 * math.sin(a * .5236)); c.stroke()
    earth_draw(c, t, p)
    c.save(); c.new_path(); c.arc(p.ecx, p.ecy, p.er, 0, 6.3); c.clip(); c.set_source_rgba(.01, .02, .08, .45 + .15 * (1 - s_)); c.paint(); c.restore()
    g = cairo.LinearGradient(0, p.limb - 180, 0, p.limb + 60); g.add_color_stop_rgba(0, 1, .6, .25, 0); g.add_color_stop_rgba(.75, 1, .62, .3, .55 * s_); g.add_color_stop_rgba(1, 1, .62, .3, 0)
    c.set_source(g); c.rectangle(0, p.limb - 180, W, 240); c.fill()
    n = 16
    counter(c, 540, 330, "%d SUNRISES" % n, "EVERY DAY", cl((t - 16.9) / .1))
    for i in range(n):
        xx = 540 - 15 * 54 / 2 + i * 54; kk = back(cl((t - 16.95 - i * .1) / .1)) * .72
        c.save(); c.translate(xx, 540); c.scale(kk, kk); c.set_source_rgb(1, .8, .25); c.new_path(); c.arc(0, 0, 16, 0, 6.3); c.fill(); c.set_line_width(4)
        for a in range(8): c.move_to(22 * math.cos(a * .785), 22 * math.sin(a * .785)); c.line_to(30 * math.cos(a * .785), 30 * math.sin(a * .785))
        c.stroke(); c.restore()
    c.new_path(); c.rectangle(-50, -50, W + 100, H + 100); c.new_sub_path(); c.arc(540, 980, 1010, 0, 6.3); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(.05, .06, .1, .92); c.fill()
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
    zz = 1 + .16 * ease(cl((t - 22.9) / 2.8)); c.save(); c.translate(540, 900); c.scale(zz, zz); c.translate(-540, -900)
    scene2008b(c, t); c.restore()
def scene2008b(c, t):
    pan = 220 * ease(cl((t - 22.8) / 3.2)); tilt = 1100 * ease(cl((t - 25.7) / .5))
    space_bg(c, t, drift=-pan * .2)
    p = P_(); p.lat0 = -46; p.er = 7600; p.limb = 1500 - tilt; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = 10 - (t - 22) * 2
    earth_draw(c, t, p)
    iss(c, 180 - pan, 640 - tilt * .4, 1.45, .05, t)
    ax, ay = 380 - pan * .6, 910 - tilt * .5
    u = ease(cl((t - 24.05) / 1.6))
    hx0, hy0 = ax + 250, ay - 360
    bx = lerp(hx0, 700, u) + 20 * math.sin(t * 1.4); by = lerp(hy0, 1120 - tilt * .5, u); rot = .3 * math.sin(t * .9) + 2.6 * u; bs = .55 + 1.05 * u
    lu = ease(cl((t - 24.0) / .9))
    po = dict(L=(55 + 12 * math.sin(t * 2.7), 40 + 16 * math.sin(t * 3.4), False), R=(140 + 14 * lu + 8 * math.sin(t * 2.9), 150 + 10 * math.sin(t * 3.1), False))
    astro(c, ax + 70 * lu, ay, .85, .12 + .22 * lu + .05 * math.sin(t * 1.3), t, "shocked" if t > 24.2 else "unsure", po, look=(bx, by), kind="mom", st=ASTRO2)
    bag(c, bx, by, bs, rot)
    E.tag(c, 540, 300, "2008", cl((t - 22.95) / .3) * (1 - cl((t - 24.3) / .15)), 96, "#ffcf5a")

# ------------------------------------------------ the garden: people watching it with binoculars (silhouettes)
def silhouette(c, x, y, s, fc, t, look=(0, -1), point=False):
    c.save(); c.translate(x, y); c.scale(s * fc, s); A = Art(c, 7, OLC); col = H_("#06080f")
    A.shape(lambda q: rr(q, -62, -430, -8, 0, 22), col); A.shape(lambda q: rr(q, 8, -430, 62, 0, 22), col)
    A.poly([(-112, -770), (112, -770), (84, -400), (-84, -400)], col)
    if point:
        A.limb([(100, -750), (200, -920), (250, -1100)], 58, col); A.ell(256, -1120, 34, 34, col); A.limb([(262, -1140), (290, -1205)], 22, col)
        A.limb([(-100, -750), (-150, -560), (-40, -520)], 58, col)
        c.save(); c.translate(-30, -520); c.rotate(.2); A.shape(lambda q: rr(q, -60, -26, 60, 26, 12), H_("#0a0e1a")); c.restore()
    else:
        for sd in (-1, 1): A.limb([(sd * 100, -750), (sd * 175, -800), (sd * 46, -915)], 58, col)
    A.ell(-14, -880, 82, 86, col)
    if not point:
        c.save(); c.translate(-6, -940); c.rotate(.32)
        for sd in (-1, 1): A.shape(lambda q, sd=sd: rr(q, sd * 30 - 22, -118, sd * 30 + 22, 0, 12), H_("#0b0f1c"))
        A.shape(lambda q: rr(q, -14, -80, 14, -40, 6), H_("#0b0f1c"))
        c.set_source_rgba(.75, .88, 1, .8); c.set_line_width(6)
        for sd in (-1, 1): c.new_path(); c.move_to(sd * 30 + 22, -112); c.line_to(sd * 30 + 22, -8); c.stroke()
        c.restore()
    c.set_source_rgba(.75, .88, 1, .85); c.set_line_width(10); c.new_path(); c.arc(-14, -880, 88, -1.5, .3); c.stroke()
    c.new_path(); c.arc(0, -760, 112, -1.2, -.1); c.stroke()
    c.restore()
WATCH1 = random_casual("mom", 12, MUM); WATCH2 = guy(40, hstyle="short")
def dusk(c, fn, a=.5):
    c.push_group(); fn(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(.08, .09, .26, a); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
def binocman(c, x, t):
    A = Art(c, 7, OLC); sk = H_("#c98f60"); hood = H_("#3f63c9"); hd = H_("#30509f"); y = 900 + 5 * math.sin(t * 1.3)
    A.shape(lambda q: (q.move_to(x - 285, 1990), q.line_to(x - 285, 1360), q.curve_to(x - 285, 1210, x - 205, 1160, x - 120, 1155), q.line_to(x + 120, 1155),
                       q.curve_to(x + 205, 1160, x + 285, 1210, x + 285, 1360), q.line_to(x + 285, 1990), q.close_path()), hood)
    A.shape(lambda q: rr(q, x - 52, y + 110, x + 52, y + 270, 26), sk)
    A.ell(x, y + 250, 160, 52, hd)
    A.ell(x - 150, y + 20, 24, 38, sk); A.ell(x + 150, y + 20, 24, 38, sk)
    A.ell(x, y, 150, 165, sk)
    A.shape(lambda q: (q.move_to(x - 152, y - 10), q.curve_to(x - 150, y - 200, x + 150, y - 200, x + 152, y - 10), q.curve_to(x + 120, y - 70, x + 40, y - 95, x - 10, y - 92),
                       q.curve_to(x - 70, y - 88, x - 125, y - 60, x - 152, y - 10), q.close_path()), H_("#2e1e14"))
    c.set_source_rgba(.9, .45, .4, .35); c.new_path(); c.arc(x - 85, y + 75, 26, 0, 6.3); c.fill(); c.new_path(); c.arc(x + 85, y + 75, 26, 0, 6.3); c.fill()
    A.shape(lambda q: (q.move_to(x - 8, y + 50), q.curve_to(x + 14, y + 70, x + 14, y + 80, x - 4, y + 86)), H_("#b07850"))
    A.ell(x, y + 122, 24, 28, H_("#5a1e24"))
    slv = H_("#6c8fe8")
    for sd in (-1, 1):                                                                           # shoulders -> elbows out -> hands at the binoculars
        A.limb([(x + sd * 235, 1215), (x + sd * 380, 1430)], 96, slv)
        A.limb([(x + sd * 380, 1430), (x + sd * 128, y - 20)], 84, slv)
        A.ell(x + sd * 235, 1215, 62, 58, slv)
    c.save(); c.translate(x, y - 40); c.rotate(-.24 + .22 * ease(cl((t - 26.0) / 2.2))); B = Art(c, 7, OLC)
    for sd in (-1, 1):
        B.shape(lambda q, sd=sd: rr(q, sd * 60 - 48, -170, sd * 60 + 48, 26, 22), H_("#2b2f3a"))
        B.ell(sd * 60, -170, 48, 20, H_("#6d7690")); c.set_source_rgba(1, 1, 1, .8); c.new_path(); c.arc(sd * 60 - 16, -174, 8, 0, 6.3); c.fill()
        c.set_source_rgba(.75, .88, 1, .6); c.set_line_width(6); c.new_path(); c.move_to(sd * 60 - 32, -140); c.line_to(sd * 60 - 32, 0); c.stroke()
    B.shape(lambda q: rr(q, -16, -110, 16, -30, 8), H_("#22252e"))
    c.restore()
    for sd in (-1, 1): A.ell(x + sd * 124, y - 40, 50, 60, sk)
def garden(c, t):
    z = 1 + .1 * ease(cl((t - 26.1) / 1.15)) + 2.6 * ease(cl((t - 27.25) / .35)); zx, zy = 560, 780
    c.save(); c.translate(zx, zy); c.scale(z, z); c.translate(-zx, -zy)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .05, .07, .2); g.add_color_stop_rgb(.62, .24, .26, .48); g.add_color_stop_rgb(1, .5, .38, .52); c.set_source(g); c.rectangle(-W, 0, 3 * W, H + 400); c.fill()
    for x, y, r, ph in STARS:
        if y < 1300: c.set_source_rgba(1, 1, 1, .3 + .4 * (.5 + .5 * math.sin(t * 2 + ph))); c.new_path(); c.arc(x, y, r * .8, 0, 6.3); c.fill()
    bx = 300 + 420 * cl((t - 26.0) / 2.4); glow(c, bx, 330, 46, "#ffffff", .95); c.set_source_rgb(1, 1, 1); c.new_path(); c.arc(bx, 330, 6, 0, 6.3); c.fill()
    A = Art(c, 7, OLC)
    A.poly([(-80, 1300), (360, 1300), (360, 1560), (-80, 1560)], H_("#1c1e30"), smooth=False); A.poly([(-120, 1300), (140, 1110), (400, 1300)], H_("#151726"), smooth=False)
    c.set_source_rgb(*H_("#151f18")); c.rectangle(0, 1540, W, 400); c.fill()
    for i in range(13): A.poly([(i * 90, 1400), (i * 90 + 70, 1400), (i * 90 + 70, 1560), (i * 90, 1560)], H_("#2a2228"), smooth=False)
    pt = ease(cl((t - 26.55) / .35))
    dusk(c, lambda: act(c, "mom", WATCH1, 150, 1590, .5, t, "shocked", dict(L=(20 + 130 * pt, 20 + 145 * pt, False), R=(25, 15, False)), 4, shadow_w=False, view="3q", look_at=(400, 200)), .4)
    dusk(c, lambda: act(c, "man", WATCH2, 950, 1600, .5, t, "shocked", dict(L=(30, 20, False), R=(20 + 120 * pt, 25 + 130 * pt, False)), 5, shadow_w=False, view="3q", look_at=(500, 200)), .4)
    dusk(c, lambda: binocman(c, 560, t), .25)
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
    E.tag(c, 540, 380, "WATCHED FOR MONTHS", cl((t - 27.75) / .3) * (1 - zt), 60, "#ffcf5a")
    k = cl((t - 27.8) / .12) * (1 - cl(zt / .4))
    if k > 0:
        MON = ["NOV", "DEC", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL"]; m = MON[min(8, int(max(0, t - 27.85) / .07))]
        c.save(); c.translate(540, 1480); c.scale(1.6 * k, 1.6 * k); A = Art(c, 7, OLC)
        A.shape(lambda q: rr(q, -120, -110, 120, 110, 22), H_("#f4f4f2")); A.shape(lambda q: rr(q, -120, -110, 120, -50, 22), H_("#e2483f"))
        c.select_font_face("Poppins", 0, 1); c.set_font_size(84); e = c.text_extents(m); c.set_source_rgb(.1, .1, .14); c.move_to(-e[4] / 2, 70); c.show_text(m); c.restore()

# ------------------------------------------------ POV: your gloves reach for the handrail
def pov_grab(c, t):
    p = P_(); p.lat0 = -46; p.er = 6000; p.limb = 1350; p.ecx = 540; p.ecy = p.limb + p.er; p.lon = 25
    z = 1.5 - .5 * ease(cl((t - 34.1) / .4)) + .08 * ease(cl((t - 34.9) / .6))
    c.save(); c.translate(540, 900 - 40 * ease(cl((t - 34.9) / .6))); c.scale(z, z); c.translate(-540, -900)
    space_bg(c, t); earth_draw(c, t, p)
    A = Art(c, 8, OLC)
    A.shape(lambda q: (q.move_to(-100, -50), q.line_to(1180, -50), q.line_to(1180, 820), q.curve_to(800, 900, 280, 900, -100, 820), q.close_path()), H_("#eef0f4"))
    c.set_source_rgba(.6, .62, .68, .5); c.set_line_width(4); c.new_path()
    for k in range(1, 6): c.move_to(k * 190, 0); c.line_to(k * 190 - 20, 860)
    c.stroke()
    for sd in (-1, 1): A.poly([(540 + sd * 260 - 18, 720), (540 + sd * 260 + 18, 720), (540 + sd * 260 + 18, 800), (540 + sd * 260 - 18, 800)], H_("#c9a020"), smooth=False)
    c.set_source_rgb(*H_("#f2c230")); c.set_line_width(40); c.set_line_cap(1); c.new_path(); c.move_to(250, 800); c.line_to(830, 800); c.stroke()
    reach = ease(cl((t - 34.25) / .65)); grip = cl((t - 34.9) / .15)
    for sd in (-1, 1):
        hx, hy = 540 + sd * (430 - 230 * reach), 1500 - 640 * reach + 18 * grip * math.sin((t - 34.9) * 9 + sd)
        A.limb([(540 + sd * 700, 2150), (540 + sd * 560, 1800 - 200 * reach), (hx, hy + 60)], 210, H_("#eceef2"))
        A.ell(hx, hy, 105, 95, H_("#f4f5f7"))
        for i in range(4): A.limb([(hx - 60 + i * 40, hy - 60), (hx - 66 + i * 44, hy - 150 + 50 * grip)], 42, H_("#f4f5f7"))
    c.restore()
    c.set_source_rgba(.85, .92, 1, .07); c.rectangle(0, 0, W, H); c.fill()
    c.set_source_rgba(0, 0, 0, .55); c.set_line_width(120); c.new_path(); c.arc(540, 960, 1080, 0, 6.3); c.stroke()

# ------------------------------------------------ the whole timeline (one camera)
def visor_at(t):
    p = params(t); return p.yx + 284 * p.ys * math.sin(p.yr), p.yy - 284 * p.ys * math.cos(p.yr)
def iris(c, t, fa, fb, cx, cy, k):
    fa(c, t)
    if k <= 0: return
    R = 1600 * ease(k); c.save(); c.new_path(); c.arc(cx, cy, R, 0, 6.3); c.clip(); fb(c, t); c.restore()
    c.set_source_rgba(1, 1, 1, .5 * (1 - k)); c.set_line_width(14); c.new_path(); c.arc(cx, cy, R, 0, 6.3); c.stroke()
def slide(c, t, fa, fb, u, dx, dy):
    u = ease(u)
    c.save(); c.translate(-dx * u, -dy * u); c.rectangle(0, 0, W, H); c.clip(); fa(c, t); c.restore()
    c.save(); c.translate(dx * (1 - u), dy * (1 - u)); c.rectangle(0, 0, W, H); c.clip(); fb(c, t); c.restore()
def mixs(c, t, fa, fb, k):
    if k <= 0: fa(c, t); return
    if k >= 1: fb(c, t); return
    fa(c, t); c.push_group(); fb(c, t); c.pop_group_to_source(); c.paint_with_alpha(k)
def fog2008(c, t):
    scene2008(c, t); R = 1 + 1800 * ease(cl((t - 22.64) / .22))
    g = cairo.RadialGradient(330, 560, R * .6, 330, 560, R); g.add_color_stop_rgba(0, .93, .95, .98, 0); g.add_color_stop_rgba(1, .93, .95, .98, 1); g.set_extend(cairo.EXTEND_PAD)
    c.set_source(g); c.paint()
def S_world(c, lt):
    t = lt; c.identity_matrix()
    if t < 16.78: space(c, t)
    elif t < 17.05: hx_, hy_ = visor_at(16.78); iris(c, t, space, sunpov, hx_, hy_, cl((t - 16.78) / .27))
    elif t < 18.75: sunpov(c, t)
    elif t < 19.0: iris(c, t, space, sunpov, 1060, 1900, 1 - cl((t - 18.75) / .25))
    elif t < 22.6: space(c, t)
    elif t < 22.68: mixs(c, t, space, fog2008, cl((t - 22.6) / .08))
    elif t < 23.05: fog2008(c, t)
    elif t < 26.0: scene2008(c, t)
    elif t < 26.35:
        u = ease(cl((t - 26.0) / .35)); c.save(); c.translate(0, -H * u); scene2008(c, t); c.restore(); c.save(); c.translate(0, H * (1 - u)); garden(c, t); c.restore()
    elif t < 27.5: garden(c, t)
    elif t < 27.7: iris(c, t, garden, binocs, 560, 780, cl((t - 27.5) / .2))
    elif t < 28.5: binocs(c, t)
    elif t < 28.72: iris(c, t, binocs, space, 370, 670, cl((t - 28.5) / .22))
    elif t < 34.05: space(c, t)
    elif t < 34.3: slide(c, t, space, pov_grab, cl((t - 34.05) / .25), 0, -H)
    elif t < 35.45: pov_grab(c, t)
    elif t < 35.7: slide(c, t, pov_grab, lambda c_, t_: space(c_, t_, t_ - END), cl((t - 35.45) / .25), W, 0)
    else:
        space(c, t, t - END)
        k = cl((t - 36.25) / .4)
        if k > 0: c.push_group(); title(c); c.pop_group_to_source(); c.paint_with_alpha(k)
def U_world(c, t): pass
def title(c):
    rr(c, 30, 200, 1050, 455, 40); c.set_source_rgba(.04, .06, .15, .97); c.fill()
    outline_text(c, "YOU JUMP OFF THE ISS", 540, 300, 74, "#ffffff", 12)
    outline_text(c, "...AND NEVER LAND", 540, 410, 96, AMBER, 14)

PHRASES = ["You jump off the space station...", "and you never hit the ground.", "You're four hundred kilometres up,", "and Earth is pulling you down", "the whole time.",
           "But you're also flying sideways", "at twenty eight thousand", "kilometres an hour.", "So you fall...", "and keep missing the planet.", "Every ninety minutes,",
           "you go all the way round.", "Sixteen sunrises a day.", "Your tether's gone.", "The station's shrinking.", "Your breath fogs the visor.", "In two thousand and eight,",
           "an astronaut lost a tool bag", "like this.", "People watched it through binoculars", "for months.", "But here's the crazy part.", "Push off toward Earth...",
           "and one lap later,", "the station floats right back to you.", "So... do you grab it,", "or jump again?"]
def build_caps():
    out, i = [], 0
    for ph_ in PHRASES:
        n = T._n(ph_)
        if n > 4 and not ph_.startswith("and you never"): h = (n + 1) // 2; out.append((i, i + h - 1)); out.append((i + h, i + n - 1))
        else: out.append((i, i + n - 1))
        i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
NOCAP = [(3.22, 4.86), (9.1, 11.38), (13.85, 15.34), (16.88, 18.8), (22.75, 24.0), (27.74, 28.55), (31.05, 32.1)]
def caption(c, t):
    if any(a <= t < b for a, b in NOCAP): return
    return karaoke(c, t, WORDS, CAP, END, y=640 if 26.1 < t < 27.5 else 1390, maxw=900, keys=True)

class Cam:
    def __call__(s, t): return CC.View(540, 960, 1.0, 0)
CAM = Cam()
TITLE_UNTIL = 1.72
SH = [(0.0, "world", S_world, U_world)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
BLUR_H = [(7.5, 7.95), (35.45, 35.7)]; BLUR_V = [(25.95, 26.4), (34.05, 34.3)]
BLUR_Z = [(11.45, 12.55), (18.7, 19.1), (31.1, 31.7), (32.3, 32.9), (21.15, 21.6), (1.9, 2.5), (16.6, 17.15), (34.05, 34.3), (35.45, 35.7), (28.4, 28.75), (27.2, 27.7), (22.25, 22.7), (9.15, 9.7), (10.3, 11.0), (3.25, 3.6), (4.87, 5.45)]
def frame(i):
    if ANC: t = isswarp.fwd(ANC, i / CC.FPS); i = t * CC.FPS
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
        CC.render(frame, END_OUT, "issliam" if ANC else "issjump", "/home/claude/issliam_v.mp4" if ANC else "/home/claude/issjump_v.mp4", only)
