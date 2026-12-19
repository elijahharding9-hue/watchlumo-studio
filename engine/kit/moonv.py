"""The Moon Vanished. Same calm look and camera as say.py.
python3 moonv.py still t.. | sheet out.png | sfx out.wav | f0 f1 out.mp4"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, H_, OLC, ME, back, ease, text, rrect, person
from anim import actor, shadow
from styles import Art, dark
from fx import outline_text, react, sparkles
import pieces as P
FPS = 30; END = 54.70; OUT = "/home/claude/moonv"

# ---------- helpers ----------
def cl(x): return max(0.0, min(1.0, x))
def lin(y0, y1, *st):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, h in st: g.add_color_stop_rgb(o, *H_(h))
    return g
def sky(c, *st, y1=H):
    c.rectangle(-200, -200, W + 400, H + 400); c.set_source(lin(0, y1, *st)); c.fill()
NIGHT = ((0, "#050818"), (.6, "#0c1533"), (1, "#22356b"))
def few_stars(c, n=16, seed=4, ymax=1050, a=.3):
    r = random.Random(seed)
    for i in range(n): c.arc(r.random() * W, r.random() * ymax, r.choice((2, 2, 3)), 0, 6.3); c.set_source_rgba(1, 1, 1, a); c.fill()
_cache = {}
def starfield():
    if "sf" in _cache: return _cache["sf"]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 200, H); c = cairo.Context(s); r = random.Random(9)
    c.translate(W / 2 + 100, 800); c.rotate(-.95)                      # milky way band
    for i in range(170):
        x, y = r.gauss(0, 620), r.gauss(0, 95); R = r.uniform(60, 190)
        g = cairo.RadialGradient(x, y, 0, x, y, R); q = r.choice(((.55, .5, 1), (.35, .6, 1), (.95, .6, .9)))
        g.add_color_stop_rgba(0, *q, .075); g.add_color_stop_rgba(1, *q, 0); c.set_source(g); c.arc(x, y, R, 0, 6.3); c.fill()
    for i in range(1500):
        x, y = r.gauss(0, 700), r.gauss(0, 110); c.arc(x, y, r.choice((1.2, 1.6, 2.4)), 0, 6.3); c.set_source_rgba(1, 1, 1, r.uniform(.3, .95)); c.fill()
    c.identity_matrix()
    for i in range(1300):
        c.arc(r.random() * (W + 200), r.random() * H, r.choice((1.3, 1.8, 2.4, 3.4)), 0, 6.3); c.set_source_rgba(*r.choice(((1, 1, 1), (.8, .88, 1), (1, .93, .75))), r.uniform(.35, 1)); c.fill()
    for i in range(22):                                                # a few big twinklers
        x, y = r.random() * (W + 200), r.random() * H
        c.set_source_rgba(1, 1, 1, .9); c.arc(x, y, 5, 0, 6.3); c.fill(); c.set_line_width(2.2)
        for dx, dy in ((20, 0), (0, 20)): c.move_to(x - dx, y - dy); c.line_to(x + dx, y + dy); c.stroke()
    s.flush(); _cache["sf"] = s; return s
def stars(c, a, dx=0, clip=None):
    if a <= 0: return
    c.save()
    if clip: c.rectangle(*clip); c.clip()
    c.set_source_surface(starfield(), -100 + dx, 0); c.paint_with_alpha(a); c.restore()
def lit(c, draw, mul=(.62, .52, .5), rim=None):
    """Draw on its own layer, tint it for night (b,g,r), optional rim light (b,g,r, dx, dy)."""
    L = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); k = cairo.Context(L); draw(k); L.flush()
    p = np.ndarray((H, W, 4), np.uint8, L.get_data()).astype(np.float32); al = p[:, :, 3].copy()
    p[:, :, :3] *= np.array(mul, np.float32)
    if rim:
        m = np.float32([[1, 0, rim[3]], [0, 1, rim[4]]]); r = np.clip(al - cv2.warpAffine(al, m, (W, H)), 0, 255) / 255
        r = cv2.GaussianBlur(r, (0, 0), 1.5)[..., None]; p[:, :, :3] = p[:, :, :3] * (1 - r) + np.float32(rim[:3]) * r * (al[..., None] / 255)
    q = np.clip(p, 0, 255).astype(np.uint8).copy()
    c.set_source_surface(cairo.ImageSurface.create_for_data(memoryview(q).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)); c.paint()
def jake(c, x, fy, sc, lt, exp, L=(20, 10, False), R=(20, 10, False), **kw):
    actor(c, "kid", ME, x, fy, sc, [(0, dict(exp=exp, pose=dict(L=L, R=R), **kw))], lt, 1)
def njake(c, *a, mul=(.82, .72, .7), **kw): lit(c, lambda k: jake(k, *a, **kw), mul, (255, 190, 150, 7, 7))
def moon(c, x, y, r, a=1.0, glow=1.0, face=None):
    c.save(); c.push_group()
    g = cairo.RadialGradient(x, y, r * .9, x, y, r * 2.2); g.add_color_stop_rgba(0, 1, .97, .8, .5 * glow); g.add_color_stop_rgba(.4, 1, .97, .8, .16 * glow); g.add_color_stop_rgba(1, 1, .97, .8, 0); c.set_source(g); c.arc(x, y, r * 2.2, 0, 6.3); c.fill()
    A = Art(c, 7, OLC); A.ell(x, y, r, r, H_("#fff3c4"))
    for dx, dy, q in ((-.45, -.4, .2), (.42, -.52, .13), (.58, .3, .17), (-.5, .52, .13), (.05, .72, .1)): A.ell(x + dx * r, y + dy * r, q * r, q * r, H_("#ead9a0"), ol=False)
    if face:
        for sg in (-1, 1): A.ell(x + sg * r * .26, y - r * .05, r * .075, r * .11, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(7); c.set_line_cap(1); c.arc(x, y + r * .1, r * .18, .3, math.pi - .3); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def ghost(c, x, y, r, a=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.arc(0, 0, r, 0, 6.3); c.set_dash([34, 26]); c.set_line_cap(1); c.set_line_width(9); c.set_source_rgba(1, 1, 1, .6 * a); c.stroke(); c.restore()
def earth(c, x, y, r, lt, tilt=23, axis=True, face=None, spin=.35):
    c.save(); c.translate(x, y); c.rotate(math.radians(tilt)); A = Art(c, 8, OLC)
    if axis: A.limb([(0, -r * 1.42), (0, r * 1.42)], 18, H_("#ffd23f")); A.ell(0, -r * 1.42, 24, 24, H_("#ff5a4f")); A.ell(0, r * 1.42, 24, 24, H_("#ff5a4f"))
    A.ell(0, 0, r, r, H_("#3f9bff")); c.save(); c.arc(0, 0, r - 4, 0, 6.3); c.clip()
    for i in range(5):                                                  # continents sliding past = spinning
        u = ((i / 5 + lt * spin / 2.2) % 1) * 2 - 1; px = u * r * 1.55; sq = max(.2, math.cos(min(1.4, abs(u) * 1.4)))
        yy = (-.35, .3, -.05, .5, -.5)[i] * r; w = (.42, .36, .3, .34, .28)[i] * r * sq
        c.set_source_rgb(*H_("#4cc36a"))
        for ox, oy, q in ((0, 0, 1), (.5, .35, .7), (-.4, .4, .6)): c.save(); c.translate(px + ox * w, yy + oy * w); c.scale(w * q, w * q * .75 / max(sq, .5)); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    for sg in (-1, 1): c.save(); c.translate(0, sg * r * 1.02); c.scale(r * .55, r * .2); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(1, 1, 1); c.fill()
    c.save(); c.translate(r * .5, r * .5); c.arc(0, 0, r * 1.25, 0, 6.3); c.restore(); c.new_path()
    g = cairo.RadialGradient(-r * .4, -r * .4, r * .5, -r * .2, -r * .2, r * 1.35); g.add_color_stop_rgba(0, 0, 0, .1, 0); g.add_color_stop_rgba(1, 0, 0, .15, .42); c.set_source(g); c.paint(); c.restore()
    if face:
        c.rotate(0)
        for sg in (-1, 1):
            A.ell(sg * r * .28, -r * .1, r * .15, r * .18, (1, 1, 1))
            if face == "dizzy":
                c.set_source_rgb(*OLC); c.set_line_width(6); c.new_path()
                for j in range(40): q = j / 39; c.line_to(sg * r * .28 + math.cos(q * 13 + lt * 5) * q * r * .11, -r * .1 + math.sin(q * 13 + lt * 5) * q * r * .12)
                c.stroke()
            else: A.ell(sg * r * .28, -r * .08, r * .07, r * .09, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(9); c.set_line_cap(1); c.new_path()
        if face == "dizzy":
            for j in range(30): c.line_to((j / 29 - .5) * r * .5, r * .3 + math.sin(j * .9) * r * .04)
        else: c.arc(0, r * .18, r * .2, .3, math.pi - .3)
        c.stroke()
    c.restore()
def tag(c, s, x, y, size, k, col="#ffffff", bgc="#1d2b63"):
    if k <= 0: return
    q = back(min(1, k / .3)); c.save(); c.translate(x, y); c.scale(q, q); c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(s)
    rrect(c, -e[2] / 2 - 34, -size * .72, e[2] / 2 + 34, size * .72, 26); c.set_source_rgb(*H_(bgc)); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(7); c.stroke()
    c.set_source_rgb(*H_(col)); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s); c.restore()
def fox(c, x, y, s, lt, look=1, tail=0):
    """side-view fox facing right, frozen mid-step. y = ground."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); o, w, d = H_("#f07a2b"), H_("#fff1df"), H_("#3a2420")
    tw = 10 * math.sin(lt * 2.2)
    A.shape(lambda k: (k.move_to(-190, -190), k.curve_to(-330, -170 + tw, -420, -260 + tw, -440, -350 + tw), k.curve_to(-330, -360 + tw, -230, -310, -170, -230), k.close_path()), o)
    A.shape(lambda k: (k.move_to(-385, -262 + tw), k.curve_to(-415, -290 + tw, -432, -320 + tw, -440, -350 + tw), k.curve_to(-405, -352 + tw, -375, -345 + tw, -350, -335 + tw), k.close_path()), w)
    A.limb([(-150, -150), (-165, -70), (-150, -6)], 34, d); A.limb([(110, -150), (120, -80), (112, -6)], 34, d)
    A.ell(-20, -200, 200, 88, o)
    A.limb([(-105, -150), (-120, -75), (-105, -6)], 36, o); A.limb([(150, -165), (215, -125), (205, -62)], 36, o)     # front paw lifted
    A.ell(206, -58, 24, 18, d)
    A.poly([(90, -210), (160, -120), (215, -230), (150, -300)], w, smooth=True)
    for ex in (150, 262): A.poly([(ex - 42, -385), (ex, -490), (ex + 42, -385)], o); A.poly([(ex - 20, -392), (ex, -450), (ex + 20, -392)], d, ol=False)
    A.ell(206, -330, 118, 98, o)
    A.shape(lambda k: (k.move_to(130, -318), k.curve_to(150, -230, 280, -225, 300, -318), k.curve_to(260, -340, 235, -300, 215, -300), k.curve_to(190, -300, 165, -340, 130, -318)), w, ol=False)
    for ex in (162, 254):
        A.ell(ex, -352, 25, 29, (1, 1, 1)); lk = 8 * math.sin(lt * 2.6); A.ell(ex + lk, -358, 12, 15, OLC, ol=False)
    A.ell(212, -290, 18, 13, OLC, ol=False); c.set_source_rgb(*OLC); c.set_line_width(6); c.move_to(192, -258); c.line_to(234, -258); c.stroke(); c.restore()
def owl(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); b, l = H_("#8a6a4f"), H_("#e9cfa8")
    for sg in (-1, 1): A.poly([(sg * 60, -380), (sg * 150, -480), (sg * 150, -330)], b)
    A.ell(0, -170, 170, 200, b); A.ell(0, -120, 112, 140, l, ol=False)
    for i in range(3):
        for j in range(-1, 2): c.arc(j * 58 + (i % 2) * 26, -150 + i * 50, 18, .2, 2.9); c.set_source_rgb(*dark(l, .7)); c.set_line_width(6); c.stroke()
    rot = 12 * math.sin(lt * 1.6); c.save(); c.translate(0, -330); c.rotate(math.radians(rot)); A.ell(0, 0, 168, 122, b)
    bl = (lt % 1.9) < .12
    for sg in (-1, 1):
        A.ell(sg * 66, -4, 64, 64, l)
        if bl: c.set_source_rgb(*OLC); c.set_line_width(8); c.move_to(sg * 66 - 34, -4); c.line_to(sg * 66 + 34, -4); c.stroke()
        else: A.ell(sg * 66, -4, 46, 46, H_("#ffc92e")); A.ell(sg * 66 + 12 * math.sin(lt * 2.1), -4, 23, 25, OLC, ol=False)
    A.poly([(-20, 20), (20, 20), (0, 62)], H_("#f29a2e")); c.restore()
    for sg in (-1, 1): A.shape(lambda k: (k.move_to(sg * 130, -280), k.curve_to(sg * 225, -200, sg * 200, -60, sg * 120, -20), k.curve_to(sg * 110, -120, sg * 100, -200, sg * 130, -280)), dark(b, .85))
    for sg in (-1, 1):
        for j in (-1, 0, 1): A.ell(sg * 55 + j * 22, 26, 11, 20, H_("#f29a2e"))
    c.restore()
def bird(c, x, y, s, ph, flip=1, col="#dfe8ff"):
    c.save(); c.translate(x, y); c.scale(s * flip, s); A = Art(c, 5, OLC); f = math.sin(ph); k = H_(col)
    A.poly([(-20, -4), (-62, -95 * f), (18, -4)], dark(k, .8), smooth=False)
    A.shape(lambda q: (q.move_to(-80, -8), q.curve_to(-40, -30, 30, -34, 62, -6), q.curve_to(30, 24, -30, 22, -80, -8)), k)
    A.ell(58, -14, 22, 20, k); A.poly([(76, -20), (104, -10), (76, -4)], H_("#f2a33c")); A.ell(64, -18, 4, 5, OLC, ol=False)
    A.poly([(-26, -8), (-34, -120 * f), (22, -8)], k); c.restore()
def arrow(c, x0, y0, x1, y1, a=1.0, w=16, col=(1, .85, .3)):
    an = math.atan2(y1 - y0, x1 - x0); c.save(); c.set_line_cap(1); c.set_source_rgba(*col, a); c.set_line_width(w); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.move_to(x1 + 26 * math.cos(an), y1 + 26 * math.sin(an))
    for q in (2.5, -2.5): c.line_to(x1 + 40 * math.cos(an + q), y1 + 40 * math.sin(an + q))
    c.close_path(); c.fill(); c.restore()
def pines(c, y, seed, col, n=9, h0=260, h1=520):
    r = random.Random(seed); c.set_source_rgb(*H_(col))
    for i in range(n):
        x = -60 + i * (W + 120) / (n - 1) + r.uniform(-30, 30); h = r.uniform(h0, h1); w = h * .24
        for j in range(3): yy = y - h * (j * .27); c.move_to(x - w * (1 - j * .24), yy); c.line_to(x, yy - h * .46); c.line_to(x + w * (1 - j * .24), yy); c.close_path(); c.fill()
    c.rectangle(-100, y - 4, W + 200, H); c.fill()
def waves(c, y, t, col, amp=14, wl=260, sp=60, x0=-100, x1=W + 100, bottom=H + 100):
    c.move_to(x0, bottom); x = x0
    while x <= x1: c.line_to(x, y + amp * math.sin((x + t * sp) / wl * 6.283) + amp * .4 * math.sin((x - t * sp * 1.4) / wl * 15)); x += 12
    c.line_to(x1, bottom); c.close_path(); c.set_source_rgb(*H_(col)); c.fill()

# ---------- shots: f(c, lt, k) ----------
def beach(c, t, lamp=True):
    """Matches the approved thumbnail: huge hooded lamp up high, sea, Jake from behind in the light."""
    sky(c, (0, "#050818"), (.6, "#0c1746"), (1, "#22399a"), y1=1330); few_stars(c)
    c.rectangle(-100, 1292, W + 200, 260); c.set_source(lin(1292, 1500, (0, "#1b3068"), (1, "#0d1a42"))); c.fill()
    r = random.Random(2)
    for i in range(18):
        y = 1306 + i * 10; x = (r.random() * W + 26 * math.sin(t * .9 + i)); c.rectangle(x, y, 60 + r.random() * 160, 3); c.set_source_rgba(.65, .75, 1, .16 + .07 * math.sin(t * 1.7 + i)); c.fill()
    c.move_to(-100, 1294); c.line_to(-100, 1218); c.curve_to(100, 1195, 220, 1250, 385, 1294); c.close_path(); c.set_source_rgb(*H_("#0a0b12")); c.fill()
    c.move_to(-100, 1478); c.curve_to(350, 1430, 750, 1445, W + 100, 1400); c.line_to(W + 100, H + 100); c.line_to(-100, H + 100); c.close_path(); c.set_source(lin(1400, 1900, (0, "#12100f"), (1, "#05060c"))); c.fill()
    fl = 1 + .03 * math.sin(t * 7) * math.sin(t * 2.3)
    # pole + beam
    c.move_to(922, 90); c.line_to(972, 90); c.line_to(1016, 1545); c.line_to(905, 1545); c.close_path(); c.set_source_rgb(*H_("#07070d")); c.fill()
    c.set_source_rgba(1, .62, .2, .26); c.rectangle(922, 100, 14, 900); c.fill()
    c.set_source_rgb(*H_("#07070d")); c.set_line_width(40); c.move_to(660, 52); c.line_to(820, 26); c.curve_to(920, 8, 948, 40, 948, 110); c.stroke()
    c.move_to(526, 250); c.line_to(792, 250); c.line_to(588, 1680); c.line_to(130, 1680); c.line_to(-100, 1230); c.line_to(-60, 1110); c.close_path()
    g = cairo.LinearGradient(660, 250, 400, 1680); g.add_color_stop_rgba(0, 1, .78, .36, .78 * fl); g.add_color_stop_rgba(.5, 1, .68, .3, .36 * fl); g.add_color_stop_rgba(1, 1, .6, .2, .12); c.set_source(g); c.fill()
    g = cairo.RadialGradient(665, 235, 10, 665, 235, 330); g.add_color_stop_rgba(0, 1, .78, .35, .6 * fl); g.add_color_stop_rgba(1, 1, .6, .2, 0); c.set_source(g); c.arc(665, 235, 330, 0, 6.3); c.fill()
    c.move_to(590, 72); c.line_to(774, 66); c.line_to(838, 200); c.line_to(474, 204); c.close_path(); c.set_source_rgb(*H_("#08080e")); c.fill()
    c.move_to(774, 66); c.line_to(890, 222); c.line_to(838, 256); c.line_to(798, 200); c.close_path(); c.set_source_rgb(*H_("#15121a")); c.fill()
    c.move_to(474, 204); c.line_to(800, 200); c.line_to(850, 256); c.line_to(526, 256); c.close_path(); c.set_source_rgb(*H_("#e39a35")); c.fill()
    c.move_to(510, 213); c.line_to(792, 210); c.line_to(822, 249); c.line_to(540, 249); c.close_path(); c.set_source_rgb(1, .95, .72); c.fill()
    c.save(); c.translate(428, 1680); c.scale(1, .15); g = cairo.RadialGradient(0, 0, 20, 0, 0, 300); g.add_color_stop_rgba(0, 1, .66, .25, .85); g.add_color_stop_rgba(1, 1, .6, .2, 0); c.set_source(g); c.arc(0, 0, 300, 0, 6.3); c.fill(); c.restore()
    def j(k):
        S = .74; b = 1 + .008 * math.sin(t * 2.4); k.translate(428, 1680); k.scale(1 / b, b)
        person(k, "kid", ME, 0, 0, S, "idle", "back", dict(L=(10, 8, False), R=(10, 8, False))); A = Art(k, 5, OLC); A.ell(0, -452 * S, 80 * S, 66 * S, H_("#ff7a1a"))
        for sg in (-1, 1): A.ell(sg * 31 * S, -13 * S, 26 * S, 15 * S, H_("#e83a4e"))
    lit(c, j, (.62, .55, .64), (90, 190, 255, -9, 9))

def S_hook(c, lt, k): beach(c, lt)
def title(c):
    outline_text(c, "THE MOON", 540, 600, 174, "#ffffff", 18); outline_text(c, "IS GONE", 540, 782, 204, "#ffffff", 18)
def S_gone(c, lt, k):                    # Not drifted away. Gone.   (moon blinks out on "Gone")
    sky(c, *NIGHT); few_stars(c, 22, 6, 1300); g0 = 1.16; a = 1 - cl((lt - g0) / .1); d = min(lt, g0)
    if a > 0: moon(c, 540, 900, 250 * (1 + .25 * (1 - a)), a)
    if lt > g0: ghost(c, 540, 900, 250, cl((lt - g0) / .15), lt * .12)
    waves(c, 1500, lt, "#16265a", 12); waves(c, 1600, lt + 3, "#0f1c46", 12, 320, -50)
    if a > 0:
        for i in range(7): c.rectangle(540 - 100 + 14 * math.sin(lt * 2 + i), 1530 + i * 34, 200 - i * 14, 8); c.set_source_rgba(1, .95, .75, .4 * a); c.fill()
def S_six(c, lt, k):                     # for the first six hours, nobody notices
    sky(c, *NIGHT); few_stars(c, 18, 8, 900); c.rectangle(-100, 1560, W + 200, 600); c.set_source_rgb(*H_("#121a36")); c.fill()
    def h(q):
        P.house(q, 285, 1580, .95, "#7d6cc9", night=True, lights=(lt < .9, False, False)); P.house(q, 800, 1580, .98, "#c9705a", night=True, lights=(False, lt < 1.6, lt < .5))
    lit(c, h, (.8, .62, .6))
    for i, x in enumerate((285, 800)): react(c, x + 30, 960, "zzz", .3 + .1 * math.sin(lt * 2 + i), .9)
    hr = cl(lt / 2.0); m = int(hr * 360); hh = (22 + m // 60) % 24; s = f"{(hh - 1) % 12 + 1}:{m % 60:02d} {'PM' if hh >= 12 else 'AM'}"
    tag(c, s, 540, 720, 108, 1, "#ffd23f", "#141d42")
def S_notsky(c, lt, k):                  # first thing that changes isn't the sky
    sky(c, *NIGHT); few_stars(c, 22, 12, 1000); c.rectangle(-100, 1660, W + 200, 500); c.set_source_rgb(*H_("#10183a")); c.fill(); ghost(c, 800, 760, 120, .7, lt * .1)
    njake(c, 400, 1740, 1.05, lt, "unsure", L=(42, -55, False), R=(128, 165, False))
def S_water(c, lt, k):                   # It's the water.
    sky(c, *NIGHT); few_stars(c, 14, 13, 700); r = ease(cl(lt / .8))
    for i, (y, col) in enumerate(((1000, "#2a52b8"), (1180, "#2347a3"), (1370, "#1b3a8c"), (1570, "#142e73"))):
        yy = y + 170 * (1 - r) * (1 if i else 1); waves(c, yy, lt * 1.6 + i, "#bcd8ff", 26, 420 + 40 * i, 120 * (-1) ** i, bottom=yy + 60); waves(c, yy + 14, lt * 1.6 + i, col, 26, 420 + 40 * i, 120 * (-1) ** i)
def tide_set(c, lt, ang, bulge, ma):
    sky(c, (0, "#060919"), (1, "#141f52")); few_stars(c, 60, 21, H, .45); x, y, r = 540, 1080, 215
    mx, my = x + 455 * math.cos(ang), y + 455 * math.sin(ang)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(1 + bulge, 1 - bulge * .12); c.arc(0, 0, r + 44, 0, 6.3); c.restore(); c.set_source_rgb(*H_("#6cc4ff")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    earth(c, x, y, r, lt, 0, False)
    if ma > 0:
        moon(c, mx, my, 78 * (1 + .3 * (1 - ma)), ma, face=1)
def S_drag(c, lt, k):                    # moon's gravity drags the ocean around the planet
    ang = -2.3 + 1.75 * ease(k); tide_set(c, lt, ang, .30 * cl(lt / .8), 1)
def S_shrink(c, lt, k):                  # Take it away, and the tides don't stop... they shrink
    ma = 1 - cl((lt - .28) / .15); b = .30 - .20 * ease(cl((lt - 2.2) / .8)); ang = -.55; tide_set(c, lt + 3, ang + .10 * math.sin(max(0, lt - .4) * 2.2) , b, ma)
    if ma < 1: ghost(c, 540 + 455 * math.cos(ang), 1080 + 455 * math.sin(ang), 80, 1 - ma, lt * .2)
    if lt > 2.2: tag(c, "ABOUT 1/3 AS STRONG", 540, 1540, 62, (lt - 2.2) / 1.0, "#ffd23f")
def S_morning(c, lt, k):                 # By morning, the waves barely reach up the beach
    sky(c, (0, "#ffd9a0"), (.5, "#ffe9c9"), (1, "#bfe6ff"), y1=1200); c.arc(800, 900, 95, 0, 6.3); c.set_source_rgb(*H_("#ffb84d")); c.fill()
    waves(c, 1010, lt, "#3fa7e0", 8, 300, 50); c.set_source_rgb(*H_("#f3d9a0"))
    s = 1170 + 18 * math.sin(lt * 1.9)                                 # small lazy edge of the water
    c.move_to(-100, s); x = -100
    while x <= W + 100: c.line_to(x, s + 12 * math.sin(x / 90 + lt)); x += 14
    c.line_to(W + 100, H + 100); c.line_to(-100, H + 100); c.close_path(); c.set_source(lin(1150, 1900, (0, "#d9b87a"), (.16, "#ecd096"), (1, "#f8e3b4"))); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()
    A = Art(c, 5, OLC); r = random.Random(3)                           # old high-tide line of seaweed and shells
    c.set_dash([30, 22]); c.set_line_width(9); c.set_source_rgba(.42, .3, .15, .55); c.move_to(-50, 1440); c.curve_to(300, 1420, 700, 1465, W + 50, 1435); c.stroke(); c.set_dash([])
    for i in range(9):
        xx, yy = 40 + i * 125, 1440 + r.uniform(-14, 14)
        if i % 2: A.ell(xx, yy, 24, 17, H_("#ffc2cf"))
        else:
            c.set_source_rgb(*H_("#3f8a52")); c.set_line_width(9); c.move_to(xx - 30, yy); c.curve_to(xx - 10, yy - 26, xx + 10, yy + 26, xx + 32, yy - 6); c.stroke()
    shadow(c, 300, 1740, 120); jake(c, 300, 1740, .95, lt, "unsure", L=(42, -55, False), R=(42, -55, False))
    tag(c, "USUAL HIGH TIDE", 760, 1545, 50, lt - .5, "#ffffff", "#8a5a2b")
def S_high(c, lt, k):                    # High tide hardly comes in at all  (harbour post, dashed = normal)
    sky(c, (0, "#a9dcff"), (1, "#e8f7ff")); up = 22 * ease(cl(lt / 1.4)); wl = 1440 - up
    A = Art(c, 8, OLC)
    A.poly([(300, 700), (440, 700), (440, 1900), (300, 1900)], H_("#b07a45")); A.poly([(270, 660), (470, 660), (470, 712), (270, 712)], H_("#8a5a2b"))
    for i in range(8):
        y = 780 + i * 100; c.rectangle(322, y, 60 if i % 2 else 96, 10); c.set_source_rgb(1, 1, 1); c.fill()
    waves(c, wl - 14, lt, "#ffffff", 12, 300, 60, bottom=wl + 60); waves(c, wl, lt, "#3fa7e0", 12, 300, 60); waves(c, wl + 170, lt + 2, "#2d8cc7", 12, 340, -50)
    c.set_dash([44, 28]); c.set_line_width(12); c.set_source_rgb(*H_("#e23b3b")); c.move_to(220, 960); c.line_to(1010, 960); c.stroke(); c.set_dash([])
    tag(c, "NORMAL", 770, 880, 66, lt - .1, "#ffffff", "#e23b3b"); tag(c, "NOW", 770, wl - 110, 78, lt - .5, "#ffffff", "#1f6fb5")
def S_fox(c, lt, k):                     # Night animals break first.
    sky(c, *NIGHT); few_stars(c, 14, 15, 800); pines(c, 1440, 3, "#0c1536", 8, 420, 760); pines(c, 1600, 5, "#080f29", 6, 200, 380)
    c.rectangle(-100, 1560, W + 200, 600); c.set_source_rgb(*H_("#0f1a3d")); c.fill()
    lit(c, lambda q: fox(q, 600, 1660, 1.2, lt), (.85, .74, .76), (255, 190, 150, 7, 7)); react(c, 850, 985, "?", .35 + .1 * math.sin(lt * 2), .95) if lt > .5 else None
def S_birds(c, lt, k):                   # Birds that navigate by moonlight just... don't come back
    sky(c, *NIGHT); few_stars(c, 16, 17, 1200); away = ease(cl((lt - 1.75) / 1.1)); pines(c, 1640, 8, "#0a1230", 8, 220, 420)
    for i in range(6):
        a = lt * 1.15 + i * 1.047; x, y = 540 + 300 * math.cos(a), 1000 + 170 * math.sin(a); s = .85 + .25 * math.sin(a)
        x += away * 900 * (1 if i % 2 else 1); y -= away * 500; s *= 1 - .65 * away
        bird(c, x, y, s * 1.15, lt * 11 + i, 1 if math.sin(a) < 0 or away > .05 else -1)
    ghost(c, 540, 1000, 92, .6 * (1 - away * .5), lt * .15)
def S_owl(c, lt, k):                     # Things that only hunt in the dark don't know when to start
    sky(c, *NIGHT); few_stars(c, 14, 18, 1000); pines(c, 1760, 12, "#0a1230", 7, 300, 520); A = Art(c, 9, OLC)
    lit(c, lambda q: (Art(q, 9, OLC).limb([(-60, 1490), (500, 1470), (1140, 1500)], 70, H_("#6b4a33")), owl(q, 400, 1440, 1.25, lt)), (.86, .78, .8), (255, 190, 150, 7, 7))
    P.wall_clock(c, 830, 860, 1.5, 12 + lt * 2.2, (lt * 2.2 % 1) * 60)
    if lt > 1.5: react(c, 830, 1120, "?", .35 + .1 * math.sin(lt * 2), .9)
def S_day4(c, lt, k):                    # By day four, you look up,
    sky(c, *NIGHT); few_stars(c, 16, 19, 900); c.rectangle(-100, 1680, W + 200, 500); c.set_source_rgb(*H_("#10183a")); c.fill()
    njake(c, 540, 1760, 1.12, lt, "unsure", L=(20, 10, False), R=(128, 165, False))
    for i in range(4):
        q = cl((lt - .12 * i) / .2)
        if q > 0: tag(c, str(i + 1), 246 + i * 196, 720, 104, .3 * q + .01, "#1d1b33" if i == 3 else "#ffffff", "#ffd23f" if i == 3 else "#1d2b63")
def S_stars(c, lt, k):                   # the sky is wrong... There are stars everywhere
    sky(c, (0, "#050818"), (.6, "#0d1440"), (1, "#263b80")); few_stars(c); stars(c, ease(cl((lt - .6) / 2.0)), -30 + 16 * lt)
    c.move_to(-100, 1600); c.curve_to(300, 1530, 800, 1530, W + 100, 1620); c.line_to(W + 100, H + 100); c.line_to(-100, H + 100); c.close_path(); c.set_source_rgb(*H_("#070b1d")); c.fill()
    def j(q): person(q, "kid", ME, 540, 1660, .62, "idle", "back", dict(L=(55, 70, False), R=(55, 70, False))); Art(q, 5, OLC).ell(540, 1660 - 452 * .62, 50, 41, H_("#ff7a1a"))
    lit(c, j, (.5, .42, .45), (255, 215, 180, 5, 6))
def S_thousands(c, lt, k):               # Thousands you've never seen
    sky(c, (0, "#070b22"), (1, "#263b80")); stars(c, 1, 20 + 14 * lt); njake(c, 540, 2180, 1.62, lt, "shocked", L=(30, 20, False), R=(30, 20, False))
def S_glare(c, lt, k):                   # the moon's glare has been hiding half the night sky
    sky(c, (0, "#070b22"), (1, "#263b80")); stars(c, 1, 10 + 8 * lt)
    e = ease(cl(lt / .4)); c.save(); c.rectangle(-200, -200, 740 * e + (0), H + 400); c.clip()
    sky(c, (0, "#2a3766"), (1, "#55689f")); few_stars(c, 9, 31, 1500, .35); g = cairo.RadialGradient(250, 1000, 60, 250, 1000, 760); g.add_color_stop_rgba(0, 1, .97, .82, .75); g.add_color_stop_rgba(1, 1, .97, .82, 0); c.set_source(g); c.paint(); moon(c, 262, 1000, 150); c.restore()
    c.rectangle(540 * e + 200 * (e - 1), -200, 12, H + 400); c.set_source_rgb(1, 1, 1); c.fill()
    tag(c, "WITH MOON", 268, 1420, 56, lt - .6); tag(c, "WITHOUT", 812, 1420, 56, lt - 1.1, "#ffd23f")
def S_part(c, lt, k):                    # here's the part nobody expects
    sky(c, (0, "#070b22"), (1, "#263b80")); stars(c, .8, 8 * lt); njake(c, 540, 1980, 1.4, lt, "unsure", L=(42, -55, False), R=(42, -55, False), lean=4)
def S_steady(c, lt, k):                  # The moon is also what keeps the Earth steady
    sky(c, (0, "#060919"), (1, "#16225a")); stars(c, .45, 0); earth(c, 430, 1110, 250, lt, 23 + 1.2 * math.sin(lt * 2), True, "happy", .25); moon(c, 872, 860 + 8 * math.sin(lt * 2), 98, face=1)
    c.save(); c.set_source_rgba(1, .95, .7, .75); c.set_line_width(9); c.set_line_cap(1); c.set_dash([4, 26], -lt * 60)
    for q in (-1, 0, 1): c.move_to(668, 1010 + q * 60); c.line_to(776, 905 + q * 26)
    c.stroke(); c.restore()
def S_drift(c, lt, k):                   # Without it, our axis starts to drift. Slowly.
    sky(c, (0, "#060919"), (1, "#16225a")); stars(c, .45, 0); tl = 23 + 34 * ease(cl((lt - .4) / 2.5)); x, y = 540, 1130
    c.save(); c.translate(x, y); c.rotate(math.radians(23)); c.set_dash([26, 22]); c.set_line_width(9); c.set_source_rgba(1, 1, 1, .5); c.move_to(0, -410); c.line_to(0, 410); c.stroke(); c.restore()
    earth(c, x, y, 250, lt, tl, True, None, .25)
    ghost(c, 900, 720, 80, 1 - .4 * cl(lt), lt * .15)
def S_seasons(c, lt, k):                 # Seasons bend out of shape.
    e = .5 + .06 * math.sin(lt * 2); m = W * e
    sky(c, (0, "#bfe0ff"), (1, "#eef7ff")); c.rectangle(-100, 1640, W + 200, 500); c.set_source_rgb(1, 1, 1); c.fill()
    P.tree(c, 190, 1660, 1.2, "pine", "#5f9c86"); r = random.Random(4)
    for i in range(50): x, sp, p = r.random() * W * .62, r.uniform(160, 300), r.random() * H; c.arc(x + 14 * math.sin(lt * 2 + i), (p + sp * lt) % 1700, r.uniform(5, 11), 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    c.save(); c.move_to(m + 60, -200); c.line_to(W + 300, -200); c.line_to(W + 300, H + 200); c.line_to(m - 60, H + 200); c.close_path(); c.clip()
    sky(c, (0, "#ffb347"), (1, "#ffe29a")); c.arc(890, 760, 110, 0, 6.3); c.set_source_rgb(*H_("#fff1a8")); c.fill(); c.rectangle(-100, 1640, W + 200, 500); c.set_source_rgb(*H_("#f0c66e")); c.fill()
    A = Art(c, 8, OLC); A.limb([(880, 1660), (880, 1250)], 76, H_("#3fa35a")); A.limb([(880, 1450), (985, 1440), (985, 1340)], 48, H_("#3fa35a")); A.limb([(880, 1520), (775, 1505), (775, 1410)], 48, H_("#3fa35a")); c.restore()
    c.move_to(m + 60, -200); c.line_to(m - 60, H + 200); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke()
    shadow(c, 540, 1760, 130); jake(c, 540, 1760, 1.0, lt, "shocked", L=(118, 160, False), R=(118, 160, False))
def S_years(c, lt, k):                   # Not tonight. But over millions of years,
    sky(c, (0, "#060919"), (1, "#16225a")); stars(c, .45, 0); q = cl((lt - .85) / 1.35) ; earth(c, 540, 1150, 250, lt * (1 + 2 * q), 57 + 14 * math.sin(lt * 1.5) * q, True, None, .5)
    v = int(5e6 * q ** 2.2); tag(c, f"{v:,} YEARS" if lt > .85 else "TONIGHT: FINE", 540, 1620, 72, 1 if lt > .3 else lt / .3, "#ffd23f")
def S_forget(c, lt, k):                  # this planet forgets how to stay straight
    sky(c, (0, "#060919"), (1, "#16225a")); stars(c, .45, 0); earth(c, 540, 1130, 280, lt, 71 + 22 * math.sin(lt * 2.0), True, "dizzy", .3)
def S_ask(c, lt, k):                     # So... would you rather keep the moon, or keep the view?
    beach(c, lt)
    for i, (x, t0, s) in enumerate(((285, 1.05, "THE MOON"), (795, 2.18, "THE VIEW"))):
        kk = cl((lt - t0) / .35)
        if kk <= 0: continue
        q = back(kk); c.save(); c.translate(x, 835); c.scale(q, q); rrect(c, -225, -290, 225, 290, 40); c.save(); c.clip_preserve(); c.set_source(lin(-290, 290, (0, "#0a1030"), (1, "#2b4190"))); c.paint()
        if i == 0: moon(c, 0, -40, 125)
        else: c.save(); c.translate(-540, -900); stars(c, 1); c.restore()
        c.restore(); rrect(c, -225, -290, 225, 290, 40); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke(); outline_text(c, s, 0, 215, 70, "#ffd23f", 13); c.restore()

SHOTS = [(0, S_hook, "push"), (1.70, S_gone, "hold"), (3.50, S_six, "pull"), (6.24, S_notsky, "pan_r"), (8.86, S_water, "push"), (9.88, S_drag, "pull"),
         (12.82, S_shrink, "push"), (15.94, S_morning, "pan_l"), (18.53, S_high, "tilt_up"), (20.35, S_fox, "push"), (21.86, S_birds, "pull"), (24.72, S_owl, "pan_r"),
         (27.58, S_day4, "push"), (29.31, S_stars, "tilt_up"), (33.20, S_thousands, "push"), (34.83, S_glare, "pull"), (38.65, S_part, "push"), (40.50, S_steady, "pan_l"),
         (42.95, S_drift, "pull"), (45.87, S_seasons, "push"), (47.41, S_years, "pull"), (49.66, S_forget, "push"), (51.67, S_ask, "hold")]
def shot_at(t):
    for i in range(len(SHOTS) - 1, -1, -1):
        if t >= SHOTS[i][0]:
            t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            return i, SHOTS[i], (t - SHOTS[i][0]) / (t1 - SHOTS[i][0]), t - SHOTS[i][0]
def camera(img, move, k):
    if move == "hold": return img
    e = ease(k); z, dx, dy = 1.0, 0.0, 0.0
    if move == "push": z = 1 + .07 * e
    elif move == "pull": z = 1.07 - .07 * e
    elif move == "pan_r": z = 1.06; dx = 28 - 56 * e
    elif move == "pan_l": z = 1.06; dx = -28 + 56 * e
    elif move == "tilt_up": z = 1.06; dy = -45 + 90 * e
    mx, my = W * (z - 1) / 2, H * (z - 1) / 2; M = np.float32([[z, 0, -mx + dx], [0, z, -my + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# captions: short phrases from the aligned words (start index, gold keyword)
import json
try: WORDS = json.load(open(OUT + "/words.json"))
except FileNotFoundError: WORDS = []          # imported by a later video
CAP = [(5, 7), (8, 8), (9, 11), (12, 14), (15, 16), (17, 20), (21, 23), (24, 25), (26, 28), (29, 31), (32, 36), (37, 39), (40, 42), (43, 47), (48, 49), (50, 51), (52, 55), (56, 58), (59, 61), (62, 65),
       (66, 67), (68, 69), (70, 72), (73, 75), (76, 78), (79, 82), (83, 85), (86, 88), (89, 90), (91, 93), (94, 96), (97, 99), (100, 102), (103, 105), (106, 109), (110, 110), (111, 113), (114, 117), (118, 121), (122, 124), (125, 127),
       (128, 131), (132, 133), (134, 136), (137, 139), (140, 142), (143, 144), (145, 149), (150, 150), (151, 155), (156, 157), (158, 160), (161, 162), (163, 164), (165, 166), (167, 169), (170, 170), (171, 173), (174, 176), (177, 180)]
def caption(c, t):
    for i, (a, b) in enumerate(CAP):
        t0 = WORDS[a][1] - .04; t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if t0 <= t < t1:
            s = " ".join(w[0] for w in WORDS[a:b + 1]).rstrip(".,"); y = 440
            c.select_font_face("Poppins", 0, 1); size = 92; c.set_font_size(size); w = c.text_extents(s)[2]
            size = min(92, 92 * 900 / w); q = .86 + .14 * ease(cl((t - t0) / .12))
            c.save(); c.translate(540, y); c.scale(q, q); outline_text(c, s, 0, 0, size, "#ffffff", 20); c.restore(); return
def frame(i):
    t = i / FPS; idx, (t0, fn, move), k, lt = shot_at(t)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); fn(c, lt, k)
    s.flush(); img = np.ascontiguousarray(camera(np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy(), move, k))
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2); c2.set_line_join(1)
    if idx == 0: title(c2)
    caption(c2, t); s2.flush(); return img
def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, *_ in SHOTS[1:]: place(buf, t0 - .12, whoosh(.35), .10)
    for tb in (19.0, 27.7, 16.5, 35.45, 35.95, 52.72, 53.85): place(buf, tb, pop(), .28)
    for tb in (2.86, 13.1): place(buf, tb, thud(), .5)
    for tb in (31.6, 15.2): place(buf, tb, ding(1320, .9), .22)
    return buf[:int(END * SR)]
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx": from bro import write_wav; write_wav(a[2], make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, *_) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in ((0 if j == 0 else t0 + .35), t0 + (t1 - t0) * .88):
                im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 470), 0, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        R = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]
        for n in range(0, len(R), 3): cv2.imwrite(a[2].replace(".png", f"_{n//3}.png"), np.vstack(R[n:n + 3]))
        sys.exit()
    if a[1] == "still":
        for x in a[2:]: cv2.imwrite(f"{OUT}/st_{x}.png", cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
