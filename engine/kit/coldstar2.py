"""There's a star as cold as your fridge (WISE 0855). CAME TRUE LOOK + new-engine camera:
flat outlined cartoon sets/characters/caption boxes (moonv/longnight/y3026), but a spring camera
(follow, push-ins, whips, close-ups by zooming the vector scene so it stays crisp) and characters that act.
python3 coldstar2.py still t.. | sheet | render [ONLY=a,b] | thumb"""
import sys, os, math, json, random, subprocess
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import sungone as G
import ctrun as R
OUT = "/home/claude/coldstar2"; END = 33.75; FPS = 30
os.makedirs(OUT, exist_ok=True)
_raw = json.load(open("/home/claude/watchlumo-studio/jobs/2026-12-28-coldstar/words_raw.json"))
WORDS = [[w, a, b] for w, a, b in _raw if not w.startswith("[")]
json.dump(WORDS, open(OUT + "/words.json", "w"))
WT = lambda s, n=0: [w[1] for w in WORDS if w[0].strip(".,?!").lower() == s][n]
T_FRIDGE, T_FAILED, T_BD, T_STAR, T_NEVER, T_LIGHT = WT("fridge"), WT("failed"), WT("dwarf"), WT("star", 2), WT("never"), WT("light", 1)
T_COLD, T_FLY, T_SEE, T_PITCH, T_HEAT, T_CLOSE = WT("cold", 1), WT("fly"), WT("see"), WT("pitch"), WT("heat"), WT("closest")
T_NOTICED, T_2014, T_HIDE, T_WHAT = WT("noticed"), WT("twenty"), WT("hide"), WT("what")
NIGHTK = dict(L=(20, 10, False), R=(20, 10, False))

# ======================================================== spring camera (same brain as the new engine)
class View:
    def __init__(s, x, y, z, r): s.x, s.y, s.z, s.rot = x, y, z, r
class SpringCam:
    def __init__(s, cues):
        s.cues = sorted(cues, key=lambda q: q[0]); n = int(END * FPS) + 3; s.tr = np.zeros((n, 4)); st = None; vel = np.zeros(4); dt = 1 / FPS
        for i in range(n):
            t = i * dt; cue = [q for q in s.cues if q[0] <= t + 1e-9][-1]; d = cue[1]
            g = lambda k, df: d[k](t) if callable(d.get(k)) else d.get(k, df)
            tgt = np.array([g('x', 540.0), g('y', 960.0), g('z', 1.0), g('rot', 0.0)])
            if st is None or (d.get('cut') and t - cue[0] < dt * 0.999): st = tgt.copy(); vel[:] = 0
            else:
                w = d.get('k', 4.0); vel += (w * w * (tgt - st) - 2 * w * vel) * dt; st = st + vel * dt
                if d.get('follow'): st[0], st[1] = tgt[0], tgt[1]
            s.tr[i] = st
    def __call__(s, t):
        i = t * FPS; i0 = int(min(max(i, 0), len(s.tr) - 2)); f = i - i0; x, y, z, r = s.tr[i0] * (1 - f) + s.tr[i0 + 1] * f
        return View(float(x), float(y), float(max(1.0, z)), float(r))

# ======================================================== characters & props
def cface(c, x, y, r, exp, lt, look=(0, 0), seed=0):
    """big cartoon face for the star / sun / dwarf (eyes, brows, mouth)."""
    A = Art(c, max(4, r * .05), OLC); bl = ((lt + seed + 1.3) % 3.1) < .11 and exp not in ("shocked", "scared")
    for sg in (-1, 1):
        ex, ey = x + sg * r * .34, y - r * .12
        if bl: c.set_source_rgb(*OLC); c.set_line_width(r * .05); c.move_to(ex - r * .13, ey); c.line_to(ex + r * .13, ey); c.stroke(); continue
        ew = r * (.17 if exp in ("shocked", "scared") else .14); eh = r * (.21 if exp in ("shocked", "scared") else .18)
        A.ell(ex, ey, ew, eh, (1, 1, 1)); pr = r * (.06 if exp in ("shocked", "scared") else .085)
        A.ell(ex + look[0] * r * .05, ey + look[1] * r * .06 + r * .02, pr, pr, OLC, ol=False); c.arc(ex + look[0] * r * .05 - pr * .35, ey + look[1] * r * .06 - pr * .2, pr * .35, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
        c.set_source_rgb(*OLC); c.set_line_width(r * .045); c.set_line_cap(1)
        tilt = {"sad": -.35, "scared": -.4, "angry": .45, "shiver": -.3, "smug": .15}.get(exp, 0) * sg
        by = ey - r * (.3 if exp in ("shocked", "scared") else .26); c.move_to(ex - r * .13, by - tilt * r * .12); c.line_to(ex + r * .13, by + tilt * r * .12); c.stroke()
    my = y + r * .32; c.set_source_rgb(*OLC); c.set_line_width(r * .05)
    if exp in ("happy", "smug"): c.arc(x, my - r * .1, r * .2, .35, math.pi - .35); c.stroke()
    elif exp in ("shocked", "scared"): A.ell(x, my, r * .09, r * .12, H_("#5a1620"))
    elif exp == "sad": c.arc(x, my + r * .14, r * .17, math.pi + .5, -.5); c.stroke()
    elif exp == "angry": c.move_to(x - r * .16, my); c.line_to(x + r * .16, my); c.stroke()
    elif exp == "shiver":
        c.move_to(x - r * .2, my)
        for i in range(1, 9): c.line_to(x - r * .2 + i * r * .05, my + (r * .04 if i % 2 else -r * .04))
        c.stroke()
    else: c.arc(x, my - r * .05, r * .13, .4, math.pi - .4); c.stroke()
    if exp in ("happy", "smug", "shiver"):
        for sg in (-1, 1): c.arc(x + sg * r * .55, y + r * .18, r * .1, 0, 6.3); c.set_source_rgba(1, .45, .5, .35); c.fill()

def dwarf(c, x, y, r, lt, exp="sad", heat=0.0, beanie=0.0, scarf=0.0, frost=0.0, arms=None, look=(0, 0), glow_=1.0):
    """the brown dwarf as a character: a dull maroon ball with stripes. heat=1 glowing orange (young)."""
    col = mix_(H_("#7a3b3a"), H_("#ff9a3c"), heat); band = mix_(H_("#5e2b2e"), H_("#ffc35a"), heat)
    if glow_ > 0:
        g = cairo.RadialGradient(x, y, r * .9, x, y, r * 1.9); a0 = (.18 + .5 * heat) * glow_; g.add_color_stop_rgba(0, *mix_((.75, .25, .2), (1, .7, .3), heat), a0); g.add_color_stop_rgba(1, .7, .2, .2, 0)
        c.set_source(g); c.arc(x, y, r * 1.9, 0, 6.3); c.fill()
    A = Art(c, max(5, r * .045), OLC)
    if arms:
        for sg, (ang, wav) in zip((-1, 1), arms):
            a = math.radians(ang); hx, hy = x + sg * (r * .95 + r * .45 * math.cos(a)), y + r * .25 - r * .45 * math.sin(a) + wav
            A.limb([(x + sg * r * .82, y + r * .2), (hx, hy)], r * .14, col); A.ell(hx, hy, r * .12, r * .12, col)
    A.ell(x, y, r, r, col)
    c.save(); c.arc(x, y, r - r * .03, 0, 6.3); c.clip()
    for i, yy in enumerate((-.55, -.15, .3, .7)):
        c.save(); c.translate(x, y + yy * r); c.scale(1, .22); c.arc(0, 0, r * 1.1, 0, 6.3); c.restore(); c.set_source_rgba(*band, .55); c.fill()
    c.arc(x + r * .35, y + r * .35, r * .95, 0, 6.3); c.set_source_rgba(0, 0, .05, .22); c.fill()
    if frost > 0:
        rr = random.Random(3)
        for i in range(int(60 * frost)):
            a = rr.uniform(0, 6.3); d = r * rr.uniform(.72, 1.0); c.arc(x + math.cos(a) * d, y + math.sin(a) * d, r * rr.uniform(.02, .05), 0, 6.3); c.set_source_rgba(.85, .95, 1, .85); c.fill()
    c.restore(); c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*OLC); c.set_line_width(max(5, r * .045)); c.stroke()
    cface(c, x, y + r * .05, r * .8, exp, lt, look)
    if scarf > 0:
        sy = y + r * .78; A.shape(lambda k: (k.move_to(x - r * .7, sy - r * .12), k.curve_to(x - r * .2, sy + r * .1, x + r * .2, sy + r * .1, x + r * .7, sy - r * .12), k.line_to(x + r * .66, sy + r * .1), k.curve_to(x + r * .2, sy + r * .3, x - r * .2, sy + r * .3, x - r * .66, sy + r * .1), k.close_path()), H_("#e23b3b"))
        A.poly([(x + r * .3, sy + r * .1), (x + r * .52, sy + r * .14), (x + r * .5, sy + r * .62 * scarf), (x + r * .28, sy + r * .58 * scarf)], H_("#e23b3b"), smooth=False)
    if beanie > 0:
        q = back(min(1, beanie), 1.6); by = y - r * .62 - (1 - min(1, beanie)) * r * .6
        c.save(); c.translate(x, by); c.scale(q, q)
        A.shape(lambda k: (k.move_to(-r * .72, r * .05), k.curve_to(-r * .72, -r * .75, r * .72, -r * .75, r * .72, r * .05), k.close_path()), H_("#3fa7ff"))
        A.poly([(-r * .78, -r * .04), (r * .78, -r * .04), (r * .78, r * .16), (-r * .78, r * .16)], H_("#ffffff"), smooth=True); A.ell(0, -r * .6, r * .17, r * .17, H_("#ffffff"))
        c.restore()
def mix_(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))

def starface(c, x, y, r, lt, exp="happy", shades=True):
    """a proper star: big, bright, smug, sunglasses."""
    g = cairo.RadialGradient(x, y, r * .8, x, y, r * 2.4); g.add_color_stop_rgba(0, 1, .85, .35, .7); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.arc(x, y, r * 2.4, 0, 6.3); c.fill()
    A = Art(c, max(5, r * .045), OLC)
    for i in range(12):
        a = i / 12 * 6.283 + lt * .3; L = r * (1.32 + .08 * math.sin(lt * 4 + i))
        A.poly([(x + math.cos(a - .13) * r * .95, y + math.sin(a - .13) * r * .95), (x + math.cos(a) * L, y + math.sin(a) * L), (x + math.cos(a + .13) * r * .95, y + math.sin(a + .13) * r * .95)], H_("#ffb43f"), smooth=False)
    A.ell(x, y, r, r, H_("#ffd23f")); cface(c, x, y + r * .05, r * .8, exp, lt, seed=2)
    if shades:
        for sg in (-1, 1): A.ell(x + sg * r * .27, y - r * .06, r * .22, r * .15, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(r * .05); c.move_to(x - r * .1, y - r * .1); c.line_to(x + r * .1, y - r * .1); c.stroke()

def naut(c, x, y, s, lt, arm=1, look=0, exp="happy", face_rot=0.0):
    """astronaut (moonleave style) with a visor that shows a little face"""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); wh = (1, 1, 1); g = H_("#c9d2e0")
    A.poly([(-105, -430), (105, -430), (105, -210), (-105, -210)], g, smooth=True)
    for sg in (-1, 1): A.limb([(sg * 46, -190), (sg * 52, -40)], 70, wh); A.ell(sg * 58, -20, 56, 30, g)
    A.ell(0, -290, 108, 130, wh); A.limb([(-84, -360), (-160, -280), (-130, -210)], 56, wh)
    if arm == 1: A.limb([(84, -360), (180, -330), (268, -250)], 56, wh); A.ell(272, -246, 34, 32, g)
    elif arm == 2: A.limb([(84, -360), (200, -420), (250, -520)], 56, wh); A.ell(254, -528, 34, 32, g)      # holding something up
    A.poly([(-46, -320), (46, -320), (46, -250), (-46, -250)], g, smooth=False)
    for i, cc in enumerate(("#e23b3b", "#3fa7ff", "#ffd23f")): A.ell(-26 + i * 26, -286, 8, 8, H_(cc), ol=False)
    A.ell(0, -520, 138, 130, wh); A.ell(8, -516, 102, 92, H_("#2a3566"))
    c.save(); c.arc(8, -516, 100, 0, 6.3); c.clip(); c.translate(8, -516); c.rotate(-face_rot); c.translate(-8, 516); A2 = Art(c, 5, OLC)
    A2.ell(8, -500, 84, 88, ME["skin"]); A2.shape(lambda q: (q.move_to(-76, -540), q.curve_to(-60, -610, 76, -610, 92, -540), q.curve_to(40, -575, -20, -575, -76, -540), q.close_path()), H_("#6b3e22"))
    cface(c, 8 + look * 8, -498, 62, exp, lt, (look, 0), seed=5); c.restore()
    c.set_source_rgba(1, 1, 1, .5); c.save(); c.translate(-36, -566); c.rotate(-.6); c.scale(40, 14); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill(); c.restore()
def jetflame(c, x, y, s, lt, k=1.0):
    c.save(); c.set_operator(12)
    for i in range(7):
        q = ((lt * 8) + i / 7) % 1; c.arc(x - (40 + 300 * q) * s * k, y + 24 * s * math.sin(i * 2.1), (70 - 40 * q) * s * k, 0, 6.3); c.set_source_rgba(1, .85 - .45 * q, .35, .85 * (1 - q)); c.fill()
    c.restore()

def kitchen_night(c, lt, open_k=1.0, star_exp="shiver", star_arms=None, mist_k=1.0):
    sky(c, (0, "#1a1f45"), (1, "#2c3366")); A = Art(c, 10, OLC)
    c.rectangle(-300, 1600, W + 600, 700); c.set_source_rgb(*H_("#5b4a63")); c.fill(); c.rectangle(-300, 1590, W + 600, 20); c.set_source_rgb(*H_("#8a7a9a")); c.fill()
    for i in range(-2, 8):                                                   # floor tiles
        c.move_to(i * 200, 1610); c.line_to(i * 260 - 300, 2100); c.set_source_rgba(0, 0, 0, .15); c.set_line_width(4); c.stroke()
    # window with the night sky (stars)
    c.save(); c.rectangle(60, 560, 330, 440); c.clip(); sky(c, (0, "#04061a"), (1, "#1b2a66")); stars(c, .9, 0); c.restore()
    c.set_source_rgb(*OLC); c.set_line_width(30); c.rectangle(60, 560, 330, 440); c.stroke(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.rectangle(60, 560, 330, 440); c.move_to(225, 560); c.line_to(225, 1000); c.move_to(60, 780); c.line_to(390, 780); c.stroke()
    # counter + cupboards (left)
    A.poly([(-200, 1250), (430, 1250), (430, 1600), (-200, 1600)], H_("#2bb5a5"), smooth=False); A.poly([(-220, 1215), (450, 1215), (450, 1260), (-220, 1260)], H_("#e9e4da"), smooth=False)
    for x0 in (-60, 170): A.poly([(x0, 1300), (x0 + 200, 1300), (x0 + 200, 1560), (x0, 1560)], H_("#249c8e"), smooth=False); A.ell(x0 + 170, 1430, 10, 10, H_("#e9e4da"))
    A.poly([(-200, 300), (430, 300), (430, 520), (-200, 520)], H_("#2bb5a5"), smooth=False) if False else None
    # THE FRIDGE (hero prop), right side
    fx0, fx1, fy0, fy1 = 470, 1010, 520, 1605
    g = cairo.RadialGradient(740, 1100, 50, 740, 1100, 900); g.add_color_stop_rgba(0, .85, .95, 1, .55 * open_k); g.add_color_stop_rgba(1, .85, .95, 1, 0); c.set_source(g); c.paint()
    A.poly([(fx0, fy0), (fx1, fy0), (fx1, fy1), (fx0, fy1)], H_("#e9eef2"), smooth=False)
    if open_k > 0:
        c.save(); c.rectangle(fx0 + 22, fy0 + 22, fx1 - fx0 - 44, fy1 - fy0 - 44); c.clip(); c.set_source(lin(fy0, fy1, (0, "#f4fbff"), (1, "#cfe9ff"))); c.paint(); c.restore()
        A.poly([(fx0 + 22, fy0 + 22), (fx1 - 22, fy0 + 22), (fx1 - 22, fy1 - 22), (fx0 + 22, fy1 - 22)], H_("#eaf6ff"))
        c.save(); c.rectangle(fx0 + 22, fy0 + 22, fx1 - fx0 - 44, fy1 - fy0 - 44); c.clip(); c.set_source(lin(fy0, fy1, (0, "#f4fbff"), (1, "#cfe9ff"))); c.paint()
        for yy in (820, 1280): A.limb([(fx0 + 26, yy), (fx1 - 26, yy)], 10, H_("#a9c4d8"))
        A.poly([(fx0 + 60, 820), (fx0 + 140, 820), (fx0 + 140, 640), (fx0 + 60, 640)], H_("#ffffff"), smooth=False); A.poly([(fx0 + 60, 700), (fx0 + 140, 700), (fx0 + 140, 760), (fx0 + 60, 760)], H_("#3fa7ff"), smooth=False)
        A.ell(fx1 - 120, 790, 70, 30, H_("#ffd23f")); A.ell(fx0 + 110, 1250, 70, 36, H_("#35a36a")); A.ell(fx1 - 110, 1240, 60, 46, H_("#e23b3b"))
        G.icicles(c, fx0 + 22, fx1 - 22, fy0 + 22, 70, 4, 11)
        c.restore()
        # the door swung open towards us (left)
        dw = 230 * open_k; A.poly([(fx0, fy0), (fx0 - dw, fy0 + 60), (fx0 - dw, fy1 - 60), (fx0, fy1)], H_("#d5dce4"), smooth=False)
        A.limb([(fx0 - dw * .8, fy0 + 220), (fx0 - dw * .8, fy0 + 420)], 14, H_("#9aa0aa"))
        dwarf(c, 740, 1060 + 6 * math.sin(lt * 20) * (star_exp == "shiver"), 175, lt, star_exp, beanie=1.0, scarf=1.0, frost=.8, arms=star_arms, glow_=.6)
        rr = random.Random(2)
        for i in range(7):                                                   # cold mist rolling out along the floor
            q = ((lt * .35) + i / 7) % 1; x = 640 - 520 * q + rr.uniform(-40, 40); y = 1560 + 30 * q
            gg = cairo.RadialGradient(x, y, 10, x, y, 170 + 90 * q); gg.add_color_stop_rgba(0, .92, .97, 1, .55 * (1 - q) * mist_k); gg.add_color_stop_rgba(1, .92, .97, 1, 0); c.set_source(gg); c.arc(x, y, 260, 0, 6.3); c.fill()
    else:
        c.set_source_rgb(*OLC); c.set_line_width(6); c.move_to(fx0, 900); c.line_to(fx1, 900); c.stroke(); A.limb([(fx1 - 50, 600), (fx1 - 50, 820)], 14, H_("#9aa0aa"))

def lab(c, lt, screen, alert=0.0):
    sky(c, (0, "#2a3566"), (1, "#3d4a86")); A = Art(c, 10, OLC)
    c.rectangle(-300, 1560, W + 600, 700); c.set_source_rgb(*H_("#4a4f70")); c.fill()
    for i in range(-1, 6): A.poly([(i * 260 - 60, 300), (i * 260 + 60, 300), (i * 260 + 60, 320), (i * 260 - 60, 320)], H_("#eaf2ff"), smooth=False)
    A.poly([(90, 470), (990, 470), (990, 1070), (90, 1070)], H_("#1a1d2b"), smooth=False)
    c.save(); c.rectangle(115, 495, 850, 550); c.clip(); sky(c, (0, "#04061a"), (1, "#14205a")); stars(c, .7, 0); screen(c); c.restore()
    if alert > 0 and int(lt * 6) % 2 == 0: tag(c, "NEW OBJECT FOUND!", 540, 560, 64, 1, "#ffffff", "#d8232f")
    A.poly([(-200, 1300), (1280, 1300), (1280, 1360), (-200, 1360)], H_("#8a5a3a"), smooth=False)
    for x0 in (-80, 760): A.poly([(x0, 1160), (x0 + 220, 1160), (x0 + 220, 1300), (x0, 1300)], H_("#2a2d3d"), smooth=False); A.poly([(x0 + 14, 1174), (x0 + 206, 1174), (x0 + 206, 1286), (x0 + 14, 1286)], H_("#3fa7ff"), smooth=False)

SCI_M = dress_as(guy(62), "scientist", "man"); SCI_W = dress_as(random_casual("woman", 71, MUM), "scientist", "woman")
POINT = dict(L=(20, 10, False), R=(120, 120, False)); CLIP = dict(L=(35, -83, True), R=(35, -83, True))
WOW = dict(L=(150, 168, False), R=(150, 168, False))

# ======================================================== shots: (t0, name, draw(c, lt, k), ui(c, lt), cam cues relative to t0)
EARTH_ = (200, 1700, 130); STAR_ = (770, 1090, 150)
def S_far(c, lt, k):                     # About seven light years away, there's a star...
    space(c, .9); ex, ey, er = EARTH_; sx, sy, sr = STAR_
    earth(c, ex, ey, er, lt, 12, False, "happy")
    q = ease(cl((lt - .3) / 1.3)); c.set_dash([34, 26]); c.set_line_width(12); c.set_source_rgba(1, 1, 1, .85); c.set_line_cap(1)
    pts = [(ex + (sx - ex) * u + 260 * math.sin(math.pi * u), ey + (sy - ey) * u) for u in [x / 40 * q for x in range(41)]]
    c.move_to(*pts[0]); [c.line_to(*p_) for p_ in pts[1:]]; c.stroke(); c.set_dash([])
    dwarf(c, sx + 5 * math.sin(lt * 24), sy, sr, lt, "shiver", beanie=1.0, scarf=1.0, frost=.6, arms=((10, 4 * math.sin(lt * 30)), (10, -4 * math.sin(lt * 30))))
def U_far(c, lt):
    if .45 < lt < 2.2: tag(c, "7 LIGHT YEARS", 540, 1330, 78, lt - .45, "#1d1b33", "#ffd23f")
def S_shiv(c, lt, k):                    # ...as cold...
    space(c, .7); dwarf(c, 540 + 8 * math.sin(lt * 40), 1000, 330, lt, "shiver", beanie=1.0, scarf=1.0, frost=.6 + .4 * cl(lt / .7), arms=((10, 0), (10, 0)))
    G.icicles(c, 330, 750, 1280, 90, 7, 9); G.thermo(c, 900, 1280, .5, .5 - .32 * cl(lt / .6)); tag(c, "3\u00b0C", 900, 1440, 60, lt - .35, "#ffffff", "#3fa7ff")
def S_hook(c, lt, k):                    # ...as the inside of your fridge. (he opens it: there it is)
    op = ease(cl((lt - .1) / .4)); wv = lt > T_FRIDGE - 3.3 - .05
    arms = ((10, 0), (100 + 25 * math.sin(lt * 10), 0)) if wv else ((10, 0), (10, 0))
    kitchen_night(c, lt, max(.001, op), "happy" if wv else "shiver", arms)
    if lt >= .6: G.thermo(c, 640, 1420, .45, .18); tag(c, "3\u00b0C", 640, 1570, 60, lt - .6, "#ffffff", "#3fa7ff")
    njake(c, 300, 1830, 1.05, lt, "shocked" if op > .5 else "unsure", L=(20, 10, False), R=(95, 40, False), mul=(.92, .9, .95))
def U_hook(c, lt): pass
def title(c, lt=1.0):
    outline_text(c, "A STAR AS COLD", 540, 520, 112, "#ffffff", 24); outline_text(c, "AS YOUR FRIDGE", 540, 680, 124, "#ffd23f", 26)

def S_failed(c, lt, k):
    space(c, .9); starface(c, 300, 820, 230, lt, "smug")
    d = ease(cl((lt - (T_FAILED - 5.2) + .2) / .4))
    dwarf(c, 790, 1260 + 30 * d, 150, lt, "sad" if lt > T_FAILED - 5.2 else "happy", arms=((10, 0), (10, 0)), look=(-1, -.4))
def U_failed(c, lt):
    q = lt - (T_FAILED - 5.2)
    if q > 0:
        s = back(min(1, q / .18), 1.5) * 1.0; c.save(); c.translate(790, 1010); c.rotate(-.18); c.scale(2.2 - 1.2 * min(1, q / .14), 2.2 - 1.2 * min(1, q / .14))
        c.select_font_face("Poppins", 0, 1); c.set_font_size(110); e = c.text_extents("FAILED"); rrect(c, -e[2] / 2 - 30, -90, e[2] / 2 + 30, 70, 20)
        c.set_source_rgba(.85, .12, .15, .95); c.set_line_width(14); c.stroke(); c.move_to(-e[2] / 2 - e[0], 40); c.show_text("FAILED"); c.restore()

def scr_dwarf(c): dwarf(c, 380, 770, 190, 0, "sad", glow_=.7); outline_text(c, "WISE 0855", 735, 720, 58, "#9fd6ff", 12); outline_text(c, "BROWN DWARF", 735, 815, 50, "#ffd23f", 12)
def S_lab1(c, lt, k):
    lab(c, lt, scr_dwarf)
    A_(c, "man", SCI_M, 250, 1880, 1.05, lt, "happy" if lt > .6 else "idle", POINT, 3)
    A_(c, "mom", SCI_W, 850, 1880, 1.0, lt, "smug", CLIP, 6)
def U_lab1(c, lt):
    if lt > T_BD - 7.3 - .05: tag(c, "BROWN DWARF", 540, 1300, 96, lt - (T_BD - 7.3 - .05), "#1d1b33", "#ffd23f")

def S_formed(c, lt, k):
    space(c, .7); r = random.Random(4)
    cl_ = ease(cl(lt / 1.0))
    for i in range(26):                                                      # gas cloud collapsing into 2 balls
        a = r.uniform(0, 6.3); d = r.uniform(250, 900) * (1 - .8 * cl_); x, y = 540 + math.cos(a) * d, 1000 + math.sin(a) * d * .8
        g = cairo.RadialGradient(x, y, 10, x, y, 200); q = r.choice(((.6, .35, .9), (.4, .45, 1), (.9, .4, .75))); g.add_color_stop_rgba(0, *q, .22 * (1 - .7 * cl_)); g.add_color_stop_rgba(1, *q, 0); c.set_source(g); c.arc(x, y, 200, 0, 6.3); c.fill()
    gb = ease(cl((lt - .1) / .8)); gs = ease(cl((lt - .25) / .8)); ign = lt - (T_STAR - 9.45)
    if ign < 0:
        if gb > 0: dwarf(c, 300, 760, 150 * gb, lt, "happy", heat=1.0, glow_=1.2)
    else:
        starface(c, 300, 760, 150 + 40 * back(min(1, ign / .3), 1.6), lt, "happy", shades=ign > .5)
    strain = lt - (T_NEVER - 9.45); fz = cl((lt - (T_LIGHT - 9.45)) / .4)
    exp = "happy" if strain < 0 else ("angry" if fz <= 0 else "sad")
    if gs > 0:
        dx = 6 * math.sin(lt * 50) if 0 < strain and fz <= 0 else 0
        dwarf(c, 780 + dx, 1320, 95 * gs, lt, exp, heat=1.0 - .6 * fz, glow_=1.0 - .5 * fz)
        if 0 < strain and fz < 1:
            for i in range(8):
                q = ((lt * 3) + i / 8) % 1; a = i * .8 + lt; c.arc(780 + math.cos(a) * (110 + 90 * q), 1320 + math.sin(a) * (110 + 90 * q), 10 * (1 - q), 0, 6.3); c.set_source_rgba(1, .85, .4, 1 - q); c.fill()
        if fz > 0:
            for i in range(4):
                q = cl(fz * 1.3 - i * .12); c.arc(800 + (i - 1.5) * 34 + 40 * q * (i - 1.5), 1180 - 160 * q - i * 14, 22 + 26 * q, 0, 6.3); c.set_source_rgba(.75, .76, .85, .7 * (1 - q)); c.fill()
def U_formed(c, lt):
    if lt > T_LIGHT - 9.45: outline_text(c, "pfft...", 860, 1080, 74, "#ffffff", 14)

def S_cool(c, lt, k):
    space(c, .6); q = ease(cl(lt / (T_COLD - 12.95)))
    dwarf(c, 540, 1080, 330, lt, "shiver" if lt > T_COLD - 12.95 - .2 else "sad", heat=.4 * (1 - q), frost=q, beanie=cl((lt - (T_COLD - 12.95)) / .3) * 1.0001 if lt > T_COLD - 12.95 else 0, scarf=1.0 if lt > T_COLD - 12.95 + .25 else 0)
    G.icicles(c, 330, 750, 1360, 90 * q, 7, 9)
def U_cool(c, lt):
    q = ease(cl(lt / (T_COLD - 12.95))); G.thermo(c, 150, 1200, .55, .75 - .6 * q)
    if q >= .99: tag(c, "3\u00b0C", 150, 1390, 62, lt - (T_COLD - 12.95), "#ffffff", "#3fa7ff")

def fly_x(lt):
    tb = T_SEE - 16.5 - .5
    if lt < tb: return 300 + 1400 * lt
    u = lt - tb; return 300 + 1400 * tb + 1400 * (u - u * u / 1.2 if u < .6 else .3)
def S_fly(c, lt, k):
    c.set_source(lin(0, H, (0, "#04061a"), (1, "#141f56"))); c.paint(); x = fly_x(lt); r = random.Random(5)
    for i in range(160):
        sx = r.uniform(-600, 9000); sy = r.uniform(-200, 2100); par = r.uniform(.4, 1)
        px = sx + (x - 300) * (1 - par) ; sp = 1400 * par * (1 if lt < T_SEE - 16.5 - .5 else max(0, 1 - (lt - (T_SEE - 16.5 - .5)) / .6))
        c.move_to(px, sy); c.line_to(px - sp * .06, sy); c.set_source_rgba(1, 1, 1, .5 + .4 * par); c.set_line_width(2 + 2 * par); c.set_line_cap(1); c.stroke()
    brake = cl((lt - (T_SEE - 16.5 - .5)) / .6); y = 1180 + 30 * math.sin(lt * 3)
    c.save(); c.translate(x, y); c.rotate(-1.15 * (1 - ease(brake))); jetflame(c, -40, -260, .9, lt, 1 - .9 * brake) if brake < 1 else None
    naut(c, 0, 0, .9, lt, 1, look=.6 * math.sin(lt * 5) if brake > .5 else .3, exp="happy" if brake < .5 else "unsure", face_rot=-1.15 * (1 - ease(brake))); c.restore()
def U_fly(c, lt):
    if lt > T_SEE - 16.5 - .2:
        for i in range(3): kq = back(cl((lt - (T_SEE - 16.5 - .2) - i * .12) / .3), 1.6); outline_text(c, "?", 780 + i * 95, 700 - (i % 2) * 70, 130 * kq, "#ffd23f", 14) if kq > 0 else None

def S_black(c, lt, k):
    space(c, 1.0); c.arc(560, 860, 520, 0, 6.3); c.set_source_rgb(*H_("#04050f")); c.fill()
    c.arc(560, 860, 520, 0, 6.3); c.set_source_rgba(.6, .2, .2, .18); c.set_line_width(8); c.stroke()
    for sg in (-1, 1):                                                       # it's there... only two tiny eyes give it away
        bl = (lt % 1.6) < .12; ex, ey = 520 + sg * 70, 820
        if not bl: c.arc(ex, ey, 18, 0, 6.3); c.set_source_rgba(1, 1, 1, .85); c.fill(); c.arc(ex + 6, ey + 4, 8, 0, 6.3); c.set_source_rgb(*OLC); c.fill()
    naut(c, 500, 1880, .95, lt, 0, look=math.sin(lt * 4), exp="unsure")
def U_black(c, lt): pass

def thermal(c, cx=540, cy=960, R=520, lt=0):
    c.rectangle(-300, -300, W + 600, H + 600); c.set_source_rgb(*H_("#17003a")); c.fill()
    g = cairo.RadialGradient(cx, cy, 0, cx, cy, R)
    for o, col in ((0, (1, .98, .8)), (.25, (1, .78, .2)), (.55, (.95, .3, .25)), (.8, (.6, .1, .55)), (1, (.25, .02, .35))): g.add_color_stop_rgb(o, *col)
    c.set_source(g); c.arc(cx, cy, R, 0, 6.3); c.fill(); cface(c, cx, cy + R * .05, R * .55, "happy", lt, seed=1)
    c.set_source_rgb(1, 1, 1); c.set_line_width(10)
    for x, y, sx, sy in ((80, 300, 1, 1), (W - 80, 300, -1, 1), (80, H - 300, 1, -1), (W - 80, H - 300, -1, -1)): c.move_to(x + 110 * sx, y); c.line_to(x, y); c.line_to(x, y + 110 * sy); c.stroke()
    if int(lt * 3) % 2 == 0: c.arc(130, 370, 20, 0, 6.3); c.set_source_rgb(.95, .15, .15); c.fill()
    outline_text(c, "REC", 220, 372, 52, "#ffffff", 10)
DEV = (760, 1000, 250, 170)      # heat camera (cx, cy, half-w, half-h) in stage coords
def S_heat(c, lt, k):
    space(c, 1.0); c.arc(560, 760, 480, 0, 6.3); c.set_source_rgb(*H_("#04050f")); c.fill()
    lift = back(cl(lt / .4), 1.4); dy = (1 - lift) * 500
    naut(c, 380, 1900 + dy * .2, 1.0, lt, 2, look=1, exp="happy")
    cx, cy, hw, hh = DEV; cy += dy; A = Art(c, 10, OLC)
    A.poly([(cx - hw, cy - hh), (cx + hw, cy - hh), (cx + hw, cy + hh), (cx - hw, cy + hh)], H_("#3b3f52"), smooth=True); A.ell(cx + hw - 50, cy - hh - 10, 26, 22, H_("#e23b3b"))
    c.save(); c.rectangle(cx - hw + 26, cy - hh + 26, 2 * hw - 52, 2 * hh - 52); c.clip()
    if lt > T_HEAT - 20.6 - .25: c.translate(cx, cy); c.scale((2 * hw - 52) / W, (2 * hh - 52) / H * (H / W) * (W / H)); c.translate(-W / 2, -H / 2); thermal(c, lt=lt)
    else: c.set_source_rgb(*H_("#11131c")); c.paint()
    c.restore()
def S_thermal(c, lt, k): thermal(c, 540, 1000, 560 + 30 * lt, lt + 3)

def S_map(c, lt, k):
    space(c, .9); A = Art(c, 7, OLC)
    for R_ in (420, 820):
        c.save(); c.translate(400, 1250); c.scale(1, .62); c.arc(0, 0, R_, 0, 6.3); c.restore(); c.set_dash([30, 24]); c.set_line_width(6); c.set_source_rgba(1, 1, 1, .45); c.stroke(); c.set_dash([])
    starface(c, 400, 1250, 95, lt, "happy", shades=True); outline_text(c, "THE SUN", 400, 1440, 52, "#ffffff", 10)
    for x, y, r_ in ((90, 900, 14), (180, 1660, 12), (820, 1780, 14), (980, 1150, 10), (150, 560, 12)): c.arc(x, y, r_, 0, 6.3); c.set_source_rgb(1, .95, .8); c.fill()
    pop = back(cl((lt - (T_CLOSE - 22.8 - .6)) / .4), 1.7)
    dwarf(c, 790, 700, 70, lt, "smug", look=(-1, .5))
    if pop > 0:
        rr = (120 + 12 * math.sin(lt * 6)) * pop; c.arc(790, 700, rr, 0, 6.3); c.set_source_rgb(.9, .15, .15); c.set_line_width(12); c.stroke()
        tag(c, "4th CLOSEST", 790, 900, 62, (lt - (T_CLOSE - 22.8 - .3)), "#1d1b33", "#ffd23f")
        c.set_dash([22, 16]); c.move_to(470, 1180); c.line_to(470 + (700 - 470) * pop, 1180 + (780 - 1180) * pop); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(7); c.stroke(); c.set_dash([])
def U_map(c, lt): pass

def scr_found(c): dwarf(c, 380, 790, 180, 0, "smug", glow_=.6); outline_text(c, "WISE 0855", 735, 760, 58, "#9fd6ff", 12)
def S_lab2(c, lt, k):
    al = lt - (T_NOTICED - 25.35); lab(c, lt, scr_found, alert=1.0 if al > 0 else 0)
    j = al > 0
    A_(c, "man", SCI_M, 250, 1880, 1.05, lt, "shocked" if j else "idle", WOW if j else P0, 3, jump=110 if j else 0)
    A_(c, "mom", SCI_W, 850, 1880, 1.0, lt, "shocked" if j else "smug", WOW if j else CLIP, 6, jump=90 if j else 0)
    if j:
        r = random.Random(9)
        for i in range(9):
            q = cl((al - .05) / 1.1); a = r.uniform(-2.6, -.5); v = r.uniform(300, 600); x = 850 + math.cos(a) * v * q; y = 1450 + math.sin(a) * v * q + 900 * q * q
            c.save(); c.translate(x, y); c.rotate(q * 6 + i); A = Art(c, 5, OLC); A.poly([(-40, -52), (40, -52), (40, 52), (-40, 52)], H_("#ffffff"), smooth=False); c.restore()
def U_lab2(c, lt):
    q = lt - (T_2014 - 25.35)
    if q > 0:
        s = back(min(1, q / .3), 1.8) * .85; c.save(); c.translate(540, 1260); c.scale(s, s); A = Art(c, 10, OLC)
        A.poly([(-230, -230), (230, -230), (230, 250), (-230, 250)], H_("#fbfbf8"), smooth=True); A.poly([(-230, -230), (230, -230), (230, -100), (-230, -100)], H_("#d8232f"), smooth=True)
        outline_text(c, "FOUND", 0, -160, 66, "#ffffff", 10); text(c, "2014", 0, 110, 170, OLC); c.restore()

def S_hide(c, lt, k):
    sky(c, (0, "#02030a"), (1, "#070a1c")); stars(c, .55, 0)
    c.arc(540, 1000, 420, 0, 6.3); c.set_source_rgb(*H_("#030409")); c.fill()
    vis = 1 - ease(cl(lt / 1.3))
    if vis > 0: c.save(); c.push_group(); dwarf(c, 540, 1000, 420, lt, "smug", glow_=.3); c.pop_group_to_source(); c.paint_with_alpha(vis); c.restore()
    for sg in (-1, 1):                                                        # ...only the eyes are left, and it shushes you
        bl = ((lt + .5) % 2.2) < .12; ex, ey = 540 + sg * 114, 981
        if not bl and vis < .5: c.arc(ex, ey, 47 * (1 + .4 * (1 - 2 * vis)), 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(ex, ey + 6, 22, 0, 6.3); c.set_source_rgb(*OLC); c.fill()
    if lt > 1.5: outline_text(c, "shh...", 540, 1260, 90, "#ffffff", 14)
def S_what(c, lt, k):
    sky(c, (0, "#141a3d"), (1, "#262d5c")); A = Art(c, 10, OLC)
    c.save(); c.rectangle(120, 420, 840, 900); c.clip(); sky(c, (0, "#02030a"), (1, "#0b1238")); stars(c, .8, 0)
    r = random.Random(12)
    for i in range(9):                                                        # eyes blinking open all over the dark sky
        q = cl((lt - .15 - i * .22) / .25)
        if q <= 0: continue
        x, y = r.uniform(240, 840), r.uniform(560, 1220); s_ = r.uniform(1.3, 2.3); op = q * (0 if ((lt + i) % 2.6) < .1 else 1)
        if op < .05: continue
        for sg in (-1, 1):
            c.save(); c.translate(x + sg * 26 * s_, y); c.scale(1, op); c.arc(0, 0, 15 * s_, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, .95); c.fill()
            if op > .5: c.arc(x + sg * 26 * s_ + 3 * s_, y + 3 * s_, 6 * s_, 0, 6.3); c.set_source_rgb(*OLC); c.fill()
    c.restore()
    c.set_source_rgb(*OLC); c.set_line_width(34); c.rectangle(120, 420, 840, 900); c.stroke(); c.set_source_rgb(1, 1, 1); c.set_line_width(18); c.rectangle(120, 420, 840, 900); c.move_to(540, 420); c.line_to(540, 1320); c.stroke()
    A.poly([(-200, 1320), (1280, 1320), (1280, 1380), (-200, 1380)], H_("#e9e4da"), smooth=False); c.rectangle(-300, 1380, W + 600, 700); c.set_source_rgb(*H_("#3a3456")); c.fill()
    njake(c, 540, 1960, 1.15, lt, "scared" if lt > .8 else "shocked", L=(40, -60, True), R=(40, -60, True), shake=1.5 if lt > .8 else 0, mul=(.85, .8, .9), view="back") if False else None
    njake(c, 540, 1980, 1.15, lt, "scared" if lt > .8 else "shocked", L=(60, 120, False), R=(60, 120, False), mul=(.85, .8, .9))
def U_what(c, lt):
    pass
def U_none(c, lt): pass

SH = [(0.0, "far", S_far, U_far), (2.56, "shiv", S_shiv, U_none), (3.30, "hook", S_hook, U_hook), (5.20, "failed", S_failed, U_failed), (7.30, "lab1", S_lab1, U_lab1), (9.45, "formed", S_formed, U_formed),
      (12.95, "cool", S_cool, U_cool), (16.50, "fly", S_fly, U_fly), (19.25, "black", S_black, U_black), (20.60, "heat", S_heat, U_none),
      (21.95, "thermal", S_thermal, U_none), (22.80, "map", S_map, U_map), (25.35, "lab2", S_lab2, U_lab2), (28.35, "hide", S_hide, U_none),
      (31.00, "what", S_what, U_what), (END - 0.40, "loop", None, None)]
CUES = [
    (0.00, dict(x=540, y=1080, z=1.0, rot=0, cut=True)), (0.05, dict(x=580, y=1040, z=1.04, k=1.2)),                # Earth ... dashed line ... the star
    (0.95, dict(x=700, y=1150, z=1.5, rot=-3, k=3)), (1.85, dict(x=770, y=1080, z=2.0, rot=0, k=5)),                    # fly along the line to it
    (2.56, dict(x=540, y=1040, z=1.0, cut=True)), (2.6, dict(x=540, y=1010, z=1.18, rot=2, k=2)),                      # CUT: shivering close-up
    (3.30, dict(x=420, y=1150, z=1.5, rot=-2, cut=True)), (3.65, dict(x=640, y=1050, z=1.3, rot=0, k=3.5)),            # CUT: he opens the fridge
    (T_FRIDGE - .2, dict(x=700, y=1040, z=1.45, rot=-2, k=4)),
    (5.20, dict(x=360, y=860, z=1.35, rot=-3, cut=True)), (5.25, dict(x=520, y=960, z=1.05, rot=0, k=2.2)),             # the big star, swing down to the failed one
    (T_FAILED - .05, dict(x=760, y=1180, z=1.4, rot=3, k=6)),
    (7.30, dict(x=540, y=900, z=1.6, cut=True)), (7.35, dict(x=540, y=1100, z=1.0, k=3)),                                 # out of the lab screen
    (9.45, dict(x=540, y=1000, z=1.0, cut=True)), (T_STAR - .2, dict(x=330, y=820, z=1.5, k=5)),                         # the big one ignites
    (T_NEVER - .1, dict(x=760, y=1300, z=1.8, rot=-3, k=5)),                                                             # ...the small one never does
    (12.95, dict(x=540, y=1100, z=1.0, cut=True)), (13.0, dict(x=540, y=1060, z=1.2, k=1.0)), (T_COLD - .2, dict(x=540, y=1000, z=1.9, rot=2, k=4)),   # close-up: shivering
    (16.50, dict(x=lambda t: fly_x(t - 16.5) - 260, y=1000, z=1.2, rot=-4, cut=True, follow=True)),                    # follow the astronaut
    (17.0, dict(x=lambda t: fly_x(t - 16.5) - 200 + 140 * cl((t - 18.0) / .8), y=lambda t: 1000 - 80 * cl((t - 18.0) / .8), z=1.3, rot=-2, k=3, follow=True)),
    (19.25, dict(x=540, y=1000, z=1.15, cut=True)), (19.3, dict(x=560, y=900, z=1.0, k=1.5)),                            # pull back: a hole in the stars
    (20.60, dict(x=540, y=1100, z=1.0, cut=True)), (21.25, dict(x=DEV[0], y=DEV[1], z=1.3, k=4)), (21.6, dict(x=DEV[0], y=DEV[1], z=4.0, k=6)),   # dive into the heat camera
    (21.95, dict(x=540, y=1000, z=1.5, cut=True)), (22.0, dict(x=540, y=1000, z=1.05, k=4)),
    (22.80, dict(x=790, y=700, z=2.2, cut=True)), (22.85, dict(x=540, y=1050, z=1.0, k=3)), (T_CLOSE + .5, dict(x=640, y=900, z=1.3, k=3)),   # pull back to the neighbourhood
    (25.35, dict(x=540, y=1150, z=1.0, cut=True)), (T_NOTICED, dict(x=250, y=1180, z=2.3, rot=-3, k=7)),               # crash in on the shocked scientist
    (T_2014 - .1, dict(x=540, y=1300, z=1.05, rot=0, k=6)),
    (28.35, dict(x=540, y=1000, z=1.0, cut=True)), (28.4, dict(x=540, y=960, z=1.25, k=.8)),
    (31.00, dict(x=540, y=1150, z=1.0, cut=True)), (31.05, dict(x=540, y=850, z=1.15, k=1.0)),
]
CAM = SpringCam(CUES)
HOOK_CUTS = []
CAP = R.caps(WORDS, 0); SKIP = set()
N.WORDS, N.CAP, N.SKIP, N.END = WORDS, CAP, SKIP, END

def frame(i):
    t = i / FPS; cur = [s for s in SH if s[0] <= t + 1e-9][-1]
    if cur[1] == "loop": cur, t_scene = SH[0], 0.0
    else: t_scene = t
    t0, name, fn, ui = cur; lt = t_scene - t0; v = CAM(t_scene)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1)
    c.translate(W / 2, H / 2); c.rotate(math.radians(v.rot)); c.scale(v.z, v.z); c.translate(-v.x, -v.y)
    fn(c, lt, 0); c.identity_matrix(); ui(c, lt)
    if name == "far" and (lt < 1.45 or t_scene != t): title(c, lt)
    elif t_scene == t: N.caption(c, t)
    s.flush(); img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    nxt = [q for q in ([q[0] for q in SH] + HOOK_CUTS) if q > t]; nxt.sort()
    if nxt and nxt[0] - t < .12 and name not in ("heat",):                    # whip blur into every cut
        k = 1 - (nxt[0] - t) / .12; img = cv2.blur(img, (int(1 + 60 * k), 1))
    lc = min([t - q for q in [x[0] for x in SH] + HOOK_CUTS if q <= t] or [9])
    if lc < .1 and name not in ("thermal", "far") and t_scene == t and t > .2:
        k = 1 - lc / .1; img = cv2.blur(img, (int(1 + 60 * k), 1))
    return img

# ======================================================== render (2 s segments on every core, cached) + sound
_F = [frame]
def _seg(a):
    i, f0, f1, path = a
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for k in range(f0, f1): p.stdin.write(_F[0](k).tobytes())
    p.stdin.close(); p.wait(); return i
def render(out, only=None):
    import multiprocessing as mp
    d = "/tmp/segs/coldstar2"; os.makedirs(d, exist_ok=True); nf = int(round(END * FPS)); sf = 60; n = (nf + sf - 1) // sf
    paths = [f"{d}/seg_{i:03d}.mp4" for i in range(n)]
    todo = [i for i in range(n) if only is None or not os.path.exists(paths[i]) or any(a < (i + 1) * 2 and b > i * 2 for a, b in only)]
    print("rendering", len(todo), "of", n, flush=True)
    with mp.get_context("fork").Pool(os.cpu_count() or 2) as pool:
        for _ in pool.imap_unordered(_seg, [(i, i * sf, min(nf, (i + 1) * sf), paths[i]) for i in todo]): pass
    open(d + "/list.txt", "w").writelines(f"file '{q}'\n" for q in paths)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", d + "/list.txt", "-c", "copy", out], check=True); print("ok", out)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "still": cv2.imwrite("/tmp/cs2.png", np.hstack([cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (270, 480), interpolation=cv2.INTER_AREA) for x in a[2:]]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        render("/home/claude/coldstar2_v.mp4", only)
    elif a[1] == "thumb": cv2.imwrite("/tmp/cs2_thumb.jpg", frame(0)[:, :, :3])
