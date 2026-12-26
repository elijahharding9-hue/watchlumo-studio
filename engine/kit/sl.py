"""sl.py: shot-list engine. Every phrase gets its own composition with a hard cut (whip blur), its own camera move,
characters big in frame. Shots: Shot(t0, draw(c, lt, t), cam(lt) -> (x, y, z, rot), ui(c, lt, t)).
A shot's draw works in world coordinates; cam (540, 960, 1, 0) maps world 1:1 to the 1080x1920 frame."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
import qtonight as Q
from qtonight import cairo, CC, np, cv2, punch, ease, cl, kf

W, H, FPS = CC.W, CC.H, CC.FPS

class Shot:
    def __init__(s, t0, draw, cam=None, ui=None, name="", whip=True, shake=None):
        s.t0, s.draw, s.cam, s.ui, s.name, s.whip, s.shake = t0, draw, cam, ui, name, whip, shake

def ez(u): return ease(cl(u))
def mv(a, b, d, e=ez, drift=1.0):
    """Camera from a=(x, y, z[, rot]) to b over d seconds, eased, with a little handheld drift."""
    a = tuple(a) + (0,) * (4 - len(a)); b = tuple(b) + (0,) * (4 - len(b))
    def f(lt):
        u = e(lt / d) if d > 0 else 1
        x, y, z, r = (a[k] + (b[k] - a[k]) * u for k in range(4))
        return (x + drift * 3 * math.sin(lt * 1.3) / z, y + drift * 3 * math.sin(lt * 1.7 + 1) / z, z, r + drift * .15 * math.sin(lt * .9))
    return f
def keys(K, drift=1.0):
    """Camera keyframes [(lt, x, y, z[, rot]), ...]."""
    K = [tuple(k) + (0,) * (5 - len(k)) for k in K]
    def f(lt):
        vals = [kf([(k[0], k[i]) for k in K], lt) for i in range(1, 5)]
        x, y, z, r = vals
        return (x + drift * 3 * math.sin(lt * 1.3) / z, y + drift * 3 * math.sin(lt * 1.7 + 1) / z, z, r)
    return f
SCREEN = mv((540, 960, 1), (540, 960, 1), 1, drift=0)

def make(SHOTS, END, title, caption, title_until, punches=(), post=None, cap_hide=()):
    """Returns frame(i). The last .35 s replays shot 0 at lt=0 (seamless loop, title on)."""
    starts = [s.t0 for s in SHOTS]
    def shot_at(t):
        k = max(i for i, s in enumerate(SHOTS) if s.t0 <= t + 1e-9); return k, SHOTS[k]
    def frame(i):
        t = i / FPS; loop = t >= END - .35
        if loop: k, sh, lt, tg = 0, SHOTS[0], 0.0, 0.0
        else: k, sh = shot_at(t); lt = t - sh.t0; tg = t
        x, y, z, r = sh.cam(lt) if sh.cam else (540, 960, 1, 0)
        if sh.shake:
            a = sh.shake(lt) if callable(sh.shake) else sh.shake
            x += a * math.sin(lt * 53) / z; y += a * math.sin(lt * 41 + 2) / z
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1)
        c.translate(W / 2, H / 2); c.rotate(math.radians(r)); c.scale(z, z); c.translate(-x, -y)
        sh.draw(c, lt, tg); c.identity_matrix()
        s.flush(); img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
        if not loop:
            nxt = [q for q in starts if q > t]
            if nxt and nxt[0] - t < .1 and SHOTS[k + 1].whip: kk = 1 - (nxt[0] - t) / .1; img = cv2.blur(img, (int(1 + 70 * kk) | 1, 1))
            lc = t - sh.t0
            if lc < .08 and t > .2 and sh.whip: kk = 1 - lc / .08; img = cv2.blur(img, (int(1 + 70 * kk) | 1, 1))
        img = Q.grade(np.ascontiguousarray(img), 0.0)
        if not loop:
            for T in punches: img = punch(img, t, T)
        img = np.ascontiguousarray(img)
        s2 = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2)
        if sh.ui: sh.ui(c2, lt, tg)
        if loop or t < title_until: title(c2)
        elif not any(a <= t < b for a, b in cap_hide): caption(c2, t)
        if post: post(c2, t, loop)
        s2.flush()
        return img
    return frame

def sheet(frame, ts, out):
    ims = [cv2.resize(frame(int(round(float(x) * FPS)))[:, :, :3], (270, 480), interpolation=cv2.INTER_AREA) for x in ts]
    for im, x in zip(ims, ts):
        cv2.putText(im, str(x), (6, 24), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 0), 4); cv2.putText(im, str(x), (6, 24), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 255), 2)
    while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + 8]) for i in range(0, len(ims), 8)]))

# ------------------------------------------------ small shared props (screen-ish coordinates)
from qtonight import rr, H_, mix, outline_text, text, glow, back
def stamp(c, x, y, txt, k, size=110, col=(.9, .15, .12), rot=-.12, sub=None):
    """A rubber stamp slamming in (k: 0..1)."""
    if k <= 0: return
    s = 1 + 1.4 * (1 - back(cl(k * 1.3)))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt); ew, exb = e[2], e[0]; w = ew + 80; h = size * 1.35 + (size * .5 if sub else 0)
    al = min(1, k * 3); rr(c, -w / 2, -h / 2, w / 2, h / 2, 26); c.set_source_rgba(*col, .95 * al); c.fill_preserve(); c.set_source_rgba(1, 1, 1, al); c.set_line_width(8); c.stroke()
    c.set_source_rgba(1, 1, 1, al); c.move_to(-ew / 2 - exb, (-size * .25 if sub else 0) + size * .36); c.show_text(txt)
    if sub: c.set_font_size(size * .4); e2 = c.text_extents(sub); c.move_to(-e2[2] / 2 - e2[0], size * .6); c.show_text(sub)
    c.restore()
def x_mark(c, x, y, r, k, w=46):
    if k <= 0: return
    c.set_source_rgba(.92, .15, .12, 1); c.set_line_width(w); c.set_line_cap(1)
    u1 = cl(k * 2); u2 = cl(k * 2 - 1)
    c.move_to(x - r, y - r); c.line_to(x - r + 2 * r * u1, y - r + 2 * r * u1); c.stroke()
    if u2 > 0: c.move_to(x + r, y - r); c.line_to(x + r - 2 * r * u2, y - r + 2 * r * u2); c.stroke()
def qmark(c, x, y, s, k, col="#ffffff"):
    if k <= 0: return
    c.save(); c.translate(x, y); sc = back(cl(k)); c.scale(sc, sc); outline_text(c, "?", 0, 0, s, col, max(6, s // 10)); c.restore()
def card(c, x0, y0, x1, y1, a=1.0, r=32): rr(c, x0, y0, x1, y1, r); c.set_source_rgba(.04, .06, .15, .86 * a); c.fill()
def vignette(c, a=.45):
    g = cairo.RadialGradient(540, 960, 500, 540, 960, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); c.set_source(g); c.paint()
def speedlines(c, t, a=1.0, col=(1, 1, 1), n=26, cx=540, cy=960):
    c.set_line_cap(1)
    for i in range(n):
        an = i * 2.399 + math.floor(t * 12) * .37; r0 = 520 + 160 * ((i * 37) % 5); L = 260 + 140 * ((i * 13) % 4)
        c.set_source_rgba(*col, .55 * a); c.set_line_width(5 + (i % 3) * 4)
        c.move_to(cx + r0 * math.cos(an), cy + r0 * math.sin(an)); c.line_to(cx + (r0 + L) * math.cos(an), cy + (r0 + L) * math.sin(an)); c.stroke()
