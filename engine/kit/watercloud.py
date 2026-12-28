"""WatchLumo Short: There's a Cloud in Space With 140 Trillion Times More Water Than Earth (Liam voice).
One continuous camera: every place change is a zoom-through, iris, slide or whip. python3 watercloud.py sheet t1 t2 ... | board | render"""
import sys, os, math, json
os.environ.pop("WARP", None)
sys.path.insert(0, "/home/claude/kit")
import issjump as I
from issjump import (cairo, Art, OLC, H_, glow, arrow, counter, iris, slide, ease, cl, lerp, back, rr, outline_text, act, POSE, CC, np, cv2, T,
                     P_, space_bg, earth_draw, AMBER, astro, side_streaks, burst, STARS, E)
import locations as L
from readaloud import random_casual, MUM, ME
from capk import karaoke

W, H = 1080, 1920
WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/watercloud/words.json"))]
END = 38.0
TITLE_UNTIL = 2.72
KID = random_casual("kid", 23, ME)
MOMST = random_casual("mom", 31, MUM)
rng = np.random.default_rng(7)
BLOBS = [(0.06 + 0.94 * rng.uniform() ** 1.25, rng.uniform(0, 6.283), rng.uniform(.05, .15), int(rng.integers(0, 4)), rng.uniform(.10, .22)) for _ in range(170)]
BCOL = [(.35, .82, 1), (.6, .93, 1), (.3, .6, 1), (.85, .98, 1)]


def cam(c, fn, t, cx, cy, z, clamp=False):
    """Draw fn so that world point (cx, cy) sits at the screen centre, zoomed z (clamp keeps a 1080x1920 set filling the frame)."""
    if clamp:
        z = max(z, 1.0); cx = min(max(cx, 540 / z), W - 540 / z); cy = min(max(cy, 960 / z), H - 960 / z)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy); fn(c, t); c.restore()


def seg(t, a, b): return ease(cl((t - a) / max(1e-6, b - a)))


# ------------------------------------------------------------------ the cloud itself
def cloud_core(c, cx, cy, s, t, ghost=0.0, bh=True, alpha=1.0, mist=0.0):
    R = 520 * s; t = t * 2.4
    c.push_group()
    for k_, (L_, col) in enumerate(((620, "#2a5fb8"), (360, "#6fb6ff"))): glow(c, cx, cy, L_ * s, col, .35 if k_ == 0 else .45)
    c.save(); c.translate(cx, cy); c.rotate(-.18)
    for sd in (-1, 1):                                                             # faint jets
        g = cairo.LinearGradient(0, 0, 0, sd * 420 * s); g.add_color_stop_rgba(0, .7, .9, 1, .16); g.add_color_stop_rgba(1, .7, .9, 1, 0)
        c.set_source(g); c.new_path(); c.move_to(-18 * s, 0); c.line_to(-40 * s, sd * 420 * s); c.line_to(40 * s, sd * 420 * s); c.line_to(18 * s, 0); c.close_path(); c.fill()
    for arm in range(2):                                                          # two swirling spiral arms
        pts = []
        for j in range(40):
            rr0 = .12 + .9 * j / 39; a = arm * math.pi + 2.4 * math.log(rr0 / .12) + t * (.32 / (.22 + rr0)) * .6
            pts.append((R * rr0 * math.cos(a), R * rr0 * math.sin(a) * .42))
        for wdt, al, col in ((110, .10, (.5, .78, 1)), (50, .16, (.75, .92, 1)), (14, .22, (.95, 1, 1))):
            c.set_source_rgba(*col, al); c.set_line_width(wdt * s); c.set_line_cap(1); c.new_path(); c.move_to(*pts[0])
            for q_ in pts[1:]: c.line_to(*q_)
            c.stroke()
    for r0, a0, sz, ci, al in BLOBS:
        a = a0 + t * (.32 / (.22 + r0)); x, y = R * r0 * math.cos(a), R * r0 * math.sin(a) * .42
        rad = sz * R * 1.15; col = BCOL[ci]
        g = cairo.RadialGradient(x, y, 0, x, y, rad); g.add_color_stop_rgba(0, *col, min(.6, al * 1.5 * (1.25 - .5 * r0))); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.new_path(); c.arc(x, y, rad, 0, 6.3); c.fill()
    for i in range(60):                                                            # glittering ice/vapour sparkles
        r0 = .1 + (i * 0.618 % 1) * .95; a = i * 2.39 + t * (.32 / (.22 + r0)); x, y = R * r0 * math.cos(a), R * r0 * math.sin(a) * .42
        c.set_source_rgba(1, 1, 1, .45 + .4 * math.sin(t * 3 + i)); c.new_path(); c.arc(x, y, 3.0 * max(.6, s), 0, 6.3); c.fill()
    for i in range(96):                                                            # the cloud is made of water drops riding the swirl
        r0 = .15 + .85 * ((i * 0.618034) % 1); a = i * 2.39996 + t * (.32 / (.22 + r0)); x, y = R * r0 * math.cos(a), R * r0 * math.sin(a) * .42
        if mist < 1: drop_shape(c, x, y, max(2.5, (5 + 7 * ((i * 7) % 3)) * s) * (1 + mist), k=.85 * (1 - mist))
        if mist > 0: c.set_source_rgba(.9, .97, 1, .22 * mist); c.new_path(); c.arc(x, y, (30 + 40 * ((i * 7) % 3)) * s * mist, 0, 6.3); c.fill()
    if bh:
        c.push_group()
        g = cairo.RadialGradient(0, 0, 30 * s, 0, 0, 150 * s); g.add_color_stop_rgba(0, 1, .85, .55, .95); g.add_color_stop_rgba(1, 1, .5, .2, 0)
        c.save(); c.scale(1, .36); c.set_source(g); c.new_path(); c.arc(0, 0, 150 * s, 0, 6.3); c.fill(); c.restore()
        c.set_source_rgb(0, 0, 0); c.new_path(); c.arc(0, 0, 40 * s, 0, 6.3); c.fill()
        c.set_source_rgba(1, .9, .7, .95); c.set_line_width(6 * s); c.new_path(); c.arc(0, 0, 44 * s, 0, 6.3); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(float(bh))
    else:
        glow(c, 0, 0, 120 * s, "#ffffff", .55)
    c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(alpha * (1 - .55 * ghost))


def tiny_earth(c, x, y, r, t, label=None, k=1.0):
    glow(c, x, y, r * 3.2, "#7fc8ff", .45 * k)
    p = P_(); p.er = r; p.ecx, p.ecy = x, y; p.lon = 20 + t * 30; p.lat0 = 20
    E.globe(c, x, y, r, p.lon, p.lat0, t, land="#4a9a52", ocean="#2b6fc2", atmosphere=False, graticule=False)
    if label: E.tag(c, x - 10, y - r - 60, label, k, 46, "#ffffff")


def water_ball(c, x, y, r, k=1.0):
    if r <= 0: return
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r); g.add_color_stop_rgb(0, .65, .86, 1); g.add_color_stop_rgb(1, .1, .42, .9)
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(5); c.new_path(); c.arc(x, y, r, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .8); c.new_path(); c.arc(x - r * .38, y - r * .42, r * .16, 0, 6.3); c.fill()


def drop_shape(c, x, y, r, k=1.0):
    c.new_path(); c.move_to(x, y - r * 1.9); c.curve_to(x + r * .9, y - r * .6, x + r, y + .2 * r, x + r, y + .3 * r)
    c.arc(x, y + .3 * r, r, 0, math.pi); c.curve_to(x - r, y + .2 * r, x - r * .9, y - r * .6, x, y - r * 1.9); c.close_path()
    g = cairo.LinearGradient(x - r, y - r, x + r, y + r); g.add_color_stop_rgba(0, .7, .9, 1, k); g.add_color_stop_rgba(1, .2, .55, .95, k)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(.1, .2, .4, .9 * k); c.set_line_width(max(2, r * .06)); c.stroke()
    c.set_source_rgba(1, 1, 1, .85 * k); c.new_path(); c.arc(x - r * .35, y, r * .2, 0, 6.3); c.fill()


# ------------------------------------------------------------------ scenes
def ball_of(ex, ey, er): return ex + 1.55 * er, ey - .74 * er, .2 * er


def stream_fx(c, t, k):                                                          # water streaks + drops pouring past the camera
    if k <= 0: return
    c.set_line_cap(1)
    for i in range(44):
        a = i * 2.39996; ph = ((t * 1.25 + i / 44) % 1); d0 = 50 + 1500 * ph ** 2; d1 = d0 + 60 + 520 * ph ** 2; ca, sa = math.cos(a), math.sin(a) * .85
        c.set_source_rgba(.6, .9, 1, .75 * min(1, ph * 3) * k); c.set_line_width(3 + 12 * ph); c.new_path(); c.move_to(540 + d0 * ca, 820 + d0 * sa); c.line_to(540 + d1 * ca, 820 + d1 * sa); c.stroke()
    for i in range(34):
        a = i * 2.39996 + 1.1; ph = ((t * .9 + i / 34) % 1); d = 90 + 1300 * ph ** 2.2; x, y = 540 + d * math.cos(a), 820 + d * math.sin(a) * .8
        if -120 < x < W + 120 and -120 < y < H + 120: drop_shape(c, x, y, 6 + 80 * ph ** 2.4, k=min(1, ph * 4) * .95 * k)


EX0, EY0, ER0 = 210, 1590, 44


def earth_tag(c, ex, ey, er, k):
    if k <= 0: return
    c.set_source_rgba(1, 1, 1, .95 * k); c.set_line_width(6); c.set_dash([14, 10]); c.new_path(); c.move_to(ex + 10, ey - er - 14); c.line_to(ex + 50, ey - er - 96); c.stroke(); c.set_dash([])
    E.tag(c, max(250, ex + 60), ey - er - 150, "EARTH", k, 66, "#ffffff")


def hook(c, ta, labels=1.0):
    space_bg(c, ta)
    s = 3.1 - .8 * ease(cl(ta / 1.23)) if ta >= 0 else 3.1
    cloud_core(c, 540, 860, s, ta, bh=1.0)
    stream_fx(c, ta, 1.0)
    tiny_earth(c, EX0, EY0, ER0, ta)
    earth_tag(c, EX0, EY0, ER0, labels)


KF = {"cs": [(1.23, 2.3), (4.6, 2.55), (5.25, 3.6)], "cx": [(1.23, 540), (4.6, 540), (5.25, 820)], "cy": [(1.23, 860), (4.6, 840), (5.25, -700)],
      "ex": [(1.23, EX0), (4.6, 240), (5.25, 540)], "ey": [(1.23, EY0), (4.6, 1570), (5.25, 1100)], "er": [(1.23, ER0), (4.6, 58), (5.25, 330), (6.0, 345)]}
def counter2(c, x, y, big, small, k, col=AMBER):
    if k <= 0: return
    c.select_font_face("Poppins", 0, 1); size = 96; c.set_font_size(size)
    while c.text_extents(big)[2] > 900 and size > 50: size -= 2; c.set_font_size(size)
    q = back(min(1, k / .4)); c.save(); c.translate(x, y); c.scale(q, q)
    w = max(c.text_extents(big)[2], 560) / 2 + 60
    rr(c, -w, -size * .95, w, size * .2 + 120, 44); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, big, 0, size * .2 - 10, size, col, 12); outline_text(c, small, 0, size * .2 + 72, 58, "#ffffff", 8); c.restore()


def kv(name, t):
    pts = KF[name]
    if t <= pts[0][0]: return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t1: return lerp(v0, v1, ease((t - t0) / (t1 - t0)))
    return pts[-1][1]


def compare(c, t):
    space_bg(c, t)
    cs, cx, cy = kv("cs", t), kv("cx", t), kv("cy", t)
    cloud_core(c, cx, cy, cs, t, bh=1.0)
    stream_fx(c, t, 1 - cl((t - 1.23) / .5))
    ex, ey, er = kv("ex", t), kv("ey", t), kv("er", t)
    tiny_earth(c, ex, ey, er, t)
    earth_tag(c, ex, ey, er, 1 - cl((t - 2.45) / .25))
    dr = seg(t, 5.3, 5.8)                                                            # the oceans drain into one ball of water
    if dr > 0:
        c.save(); c.new_path(); c.arc(ex, ey, er, 0, 6.3); c.clip()
        E.globe(c, ex, ey, er, 20 + t * 30, 20, t, land="#4a9a52", ocean="#cdb98f", atmosphere=False, graticule=False); c.restore()
        c.push_group(); E.globe(c, ex, ey, er, 20 + t * 30, 20, t, land="#4a9a52", ocean="#2b6fc2", atmosphere=False, graticule=False); c.pop_group_to_source(); c.paint_with_alpha(1 - dr)
        for i in range(10):                                                          # water lifting off the planet into the ball
            ph = (t * 1.6 + i / 10) % 1; a = i * 2.4
            x = lerp(ex + er * .8 * math.cos(a), 850, ph); y = lerp(ey + er * .8 * math.sin(a), 600, ph) - 120 * math.sin(math.pi * ph)
            c.push_group(); drop_shape(c, x, y, 12 * (1 - .5 * ph)); c.pop_group_to_source(); c.paint_with_alpha(min(1, (1 - dr) * 3))
    bk = ease(seg(t, 5.25, 5.75))
    if bk > 0: water_ball(c, 850, 600, 85 * bk)
    if 5.5 < t < 6.05: E.tag(c, 660, 460, "ALL EARTH'S WATER", cl((t - 5.5) / .2) * (1 - cl((t - 5.85) / .2)), 56, "#ffffff")
    k = cl((t - 2.72) / .12) * (1 - cl((t - 4.5) / .15))
    if k > 0: counter2(c, 540, 330, "140,000,000,000,000", "× EARTH'S OCEANS", k)


def compare_z(c, t):                                                                 # dive into the ball of water
    z = 1 + 14 * ease(cl((t - 6.0) / .45)) ** 2
    cam(c, compare, t, lerp(540, 850, seg(t, 6.0, 6.2)), lerp(960, 600, seg(t, 6.0, 6.2)), z)


def sea(c, t):
    z = 1.04 + .1 * seg(t, 6.4, 7.5); cam(c, lambda q, tt: L.loc(q, "beach", tt), t, 540, lerp(960, 1150, seg(t, 6.4, 7.5)), z, clamp=True)


def lake(c, t):
    z = 1.04 + 1.3 * seg(t, 7.55, 8.3); cam(c, lambda q, tt: L.loc(q, "park", tt), t, lerp(540, 800, seg(t, 7.55, 8.3)), lerp(960, 1430, seg(t, 7.55, 8.3)), z, clamp=True)


SPOUT = (180, 1040)
def kitchen_base(c, t, freezer=0.0):
    L.loc(c, "kitchen", t)
    if freezer > 0: freezer_door(c, t, freezer)


def freezer_door(c, t, k):
    x0, y0, x1, y1 = 750, 708, 1110, 976
    A = Art(c, 5, OLC)
    A.shape(lambda q: rr(q, x0 + 8, y0 + 8, x1 - 8, y1 - 4, 10), H_("#cfe9ff"))                 # frosty inside
    for i in range(7): A.poly([(x0 + 40 + i * 48, y0 + 10), (x0 + 56 + i * 48, y0 + 10), (x0 + 48 + i * 48, y0 + 60 + 25 * (i % 3))], H_("#ffffff"), smooth=False)
    for i in range(3): A.shape(lambda q, i=i: rr(q, x0 + 40 + i * 100, y0 + 150, x0 + 120 + i * 100, y0 + 230, 8), H_(("#e9f6ff", "#bfe0ff", "#dff2ff")[i]))
    w = (x1 - x0) * (1 - 1.25 * ease(k))
    if abs(w) > 4:
        A.shape(lambda q: rr(q, min(x0, x0 + w), y0, max(x0, x0 + w), y1, 10), H_("#e9edf2"))
    for i in range(14):                                                          # cold mist pours out
        ph = (t * .6 + i / 14) % 1; mx = x0 + 60 + (i * 53) % 300 + 40 * ph; my = y1 - 20 + ph * 380
        c.set_source_rgba(1, 1, 1, .45 * k * (1 - ph)); c.new_path(); c.arc(mx, my, 40 + 60 * ph, 0, 6.3); c.fill()


def kitchen_tap(c, t):                                                           # push into the tap, a drop forms and falls
    u = seg(t, 8.55, 9.3); z = 1 + 3.4 * u
    def fn(q, tt):
        kitchen_base(q, tt)
        dr = cl((t - 9.15) / .45); fall = ease(cl((t - 9.65) / .35))
        if dr > 0: drop_shape(q, SPOUT[0], SPOUT[1] + 8 + 6 * dr + 60 * fall, 4 + 12 * dr)
    cam(c, fn, t, lerp(540, SPOUT[0], u), lerp(960, SPOUT[1] + 30, u), z)


def drop_z(c, t):                                                                # zoom-through the drop
    z = 4.4 * (1 + 22 * ease(cl((t - 9.95) / .3)) ** 2)
    def fn(q, tt):
        kitchen_base(q, tt); drop_shape(q, SPOUT[0], SPOUT[1] + 74, 16)
    cam(c, fn, t, SPOUT[0], lerp(SPOUT[1] + 30, SPOUT[1] + 72, ease(cl((t - 9.95) / .15))), z)


_TILE = {}
def drop_tile():
    if "t" not in _TILE:
        ts = cairo.ImageSurface(cairo.FORMAT_ARGB32, 64, 64); q = cairo.Context(ts); drop_shape(q, 32, 36, 13); _TILE["t"] = ts
    return _TILE["t"]
def multiply(c, t):
    space_bg(c, t)
    sp = max(62, 330 * 2 ** (-(t - 10.15) / .32))                                             # spacing halves every 0.32 s = copies double every 0.16 s
    gather = ease(seg(t, 11.05, 12.85))
    c.save()
    if gather > 0:                                                                  # the field of drops pulls into the cloud's disc
        rx = lerp(1400, 520 * .95, gather); ry = lerp(1400, 520 * .95 * .42, gather)
        c.translate(540, lerp(980, 1050, gather)); c.rotate(-.18 * gather); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.save(); c.clip()
    if sp > 46:
        c.translate(540, 980); c.rotate(-.25 * gather); c.translate(-540, -980)
        n = int(1500 / sp) + 2
        for gx in range(-n, n + 1):
            for gy in range(-n, n + 1):
                x, y = 540 + gx * sp, 980 + gy * sp
                if -sp < x < W + sp and -sp < y < H + sp: drop_shape(c, x, y + sp * .15, sp * .3)
    else:
        pat = cairo.SurfacePattern(drop_tile()); pat.set_extend(cairo.EXTEND_REPEAT)
        m = cairo.Matrix(); m.scale(64 / sp, 64 / sp); m.translate(-540 * sp / 64 * (64 / sp) + 540 * 0, 0)
        mm = cairo.Matrix(xx=64 / sp, yy=64 / sp, x0=-540 * 64 / sp, y0=-980 * 64 / sp); pat.set_matrix(mm)
        c.set_source(pat); c.paint_with_alpha(1 - .7 * gather)
    c.restore()
    if gather > 0: cloud_core(c, 540, 1050, .95, t, bh=False, alpha=gather)
    k = cl((t - 10.55) / .12) * (1 - cl((t - 12.95) / .15))
    if k > 0: counter2(c, 540, 330, "140,000,000,000,000", "COPIES OF EVERY DROP", k)


def blackhole(c, t):
    space_bg(c, t)
    s = lerp(.95, 2.5, seg(t, 13.0, 15.1))
    cloud_core(c, 540, 1050, s, t, bh=seg(t, 13.15, 13.9))
    k = cl((t - 14.35) / .15) * (1 - cl((t - 15.05) / .1))
    if k > 0: pass


def seesaw(c, t):
    space_bg(c, t)
    cloud_core(c, 540, 600, .55, t, bh=False, alpha=.35)
    pile = cl((t - 15.4) / 1.9)                                                    # suns pour onto the right pan
    tilt = lerp(-.32, 0.0, ease(cl((t - 16.6) / .8)))
    px, py = 540, 1150; Lh = 330
    A = Art(c, 8, OLC)
    A.poly([(px, py), (px - 90, py + 230), (px + 90, py + 230)], H_("#8a94a8"), smooth=False)
    c.save(); c.translate(px, py); c.rotate(tilt)
    A2 = Art(c, 8, OLC); A2.shape(lambda q: rr(q, -Lh - 40, -18, Lh + 40, 18, 10), H_("#c9d0dc"))
    A2.shape(lambda q: rr(q, -Lh - 110, -40, -Lh + 110, -18, 8), H_("#9aa4b6")); A2.shape(lambda q: rr(q, Lh - 110, -40, Lh + 110, -18, 8), H_("#9aa4b6"))
    bx, by = -Lh, -128                                                              # black hole sits on the left pan
    g = cairo.RadialGradient(bx, by, 60, bx, by, 190); g.add_color_stop_rgba(0, 1, .7, .3, .9); g.add_color_stop_rgba(1, 1, .5, .2, 0)
    c.save(); c.translate(bx, by); c.scale(1, .45); c.translate(-bx, -by); c.set_source(g); c.new_path(); c.arc(bx, by, 190, 0, 6.3); c.fill(); c.restore()
    c.set_source_rgb(0, 0, 0); c.new_path(); c.arc(bx, by, 85, 0, 6.3); c.fill(); c.set_source_rgba(1, .9, .7, 1); c.set_line_width(8); c.new_path(); c.arc(bx, by, 91, 0, 6.3); c.stroke()
    nsun = int(3 + 25 * pile); rows = [7, 6, 5, 4, 3, 2, 1]; k_ = 0
    for r_, cnt in enumerate(rows):                                                  # a heap of glowing suns on the right pan
        for j_ in range(cnt):
            if k_ >= nsun: break
            sx = Lh + (j_ - (cnt - 1) / 2) * 34; sy = -58 - r_ * 30; k_ += 1
            glow(c, sx, sy, 34, "#ffd25a", .5); c.set_source_rgb(1, .82, .25); c.new_path(); c.arc(sx, sy, 15, 0, 6.3); c.fill()
    for i in range(6):                                                               # more suns still falling in
        ph = (t * 1.6 + i / 6) % 1; sx = Lh - 50 + (i * 37) % 100; sy = -760 + ph * 640
        if pile < 1:
            glow(c, sx, sy, 36, "#ffd25a", .6); c.set_source_rgb(1, .85, .3); c.new_path(); c.arc(sx, sy, 16, 0, 6.3); c.fill()
            if i == 0 and t < 16.4: E.tag(c, sx + 110, sy, "SUN", 1 - cl((t - 16.2) / .2), 58, "#ffffff")
    c.restore()
    k = cl((t - 15.15) / .12) * (1 - cl((t - 17.5) / .12))
    if k > 0: counter2(c, 540, 330, "20,000,000,000", "SUNS ON THE OTHER SIDE", k)


def swim(c, t, close=0.0):
    space_bg(c, t)
    mist = seg(t, 18.4, 19.4)
    cloud_core(c, 540, 980, 3.0, t, bh=False, mist=mist)
    for i in range(16):                                                             # vapour drifting past, behind him
        ph2 = (t * .5 + i / 16) % 1; mx = 1180 - ph2 * 1400; my = 420 + (i * 97) % 1100
        c.set_source_rgba(.85, .95, 1, .16 + .2 * mist); c.new_path(); c.arc(mx, my, 60 + 50 * ((i * 7) % 3), 0, 6.3); c.fill()
    fl = seg(t, 18.3, 18.6)                                                          # strokes turn into flailing: there's nothing to push against
    sp_ = 7 + 6 * fl; ph = math.sin(t * sp_); ph2 = math.sin(t * sp_ * 1.37 + 1)
    po = dict(L=(90 + 85 * ph, 110 + 50 * ph2, False), R=(90 - 85 * ph2, 110 - 50 * ph, False), legs="float")
    if close > 0: po = dict(L=(95 + 20 * ph, 60 + 20 * ph2, False), R=(95 + 20 * ph2, 60 + 20 * ph, False), legs="float")
    z = 1 + 1.0 * close
    def fn(q, tt):
        rot = math.radians(lerp(95 + 10 * math.sin(t * 7), 12 + 5 * math.sin(t * 5), close))
        astro(q, 540, 940 + 18 * math.sin(t * 7), .9, rot, t * 3, "scared" if fl > .5 else "shocked", po, pack=False)
    cam(c, fn, t, lerp(540, 540, close), lerp(960, 760, close), z)


def freezer_scene(c, t):
    op = cl((t - 20.0) / .5)
    cam(c, lambda q, tt: kitchen_base(q, tt, freezer=op), t, lerp(860, 900, seg(t, 19.9, 21.1)), 880, 1.6, clamp=True)
    # thermometer (no numbers, just which is colder)
    k = cl((t - 20.1) / .2)
    if k > 0:
        x, y0, y1 = 175, 400, 1230
        c.save(); c.translate(x, (y0 + y1) / 2); c.scale(k, k); c.translate(-x, -(y0 + y1) / 2)
        rr(c, x - 95, y0 - 80, x + 95, y1 + 150, 40); c.set_source_rgba(.04, .06, .15, .9); c.fill()
        A = Art(c, 7, OLC); A.shape(lambda q: rr(q, x - 44, y0 - 30, x + 44, y1 + 40, 44), H_("#ffffff")); A.ell(x, y1 + 62, 74, 74, H_("#ffffff"))
        lvl = lerp(y0 + 40, y0 + 300, seg(t, 20.05, 20.3)); lvl = lerp(lvl, y1 - 50, seg(t, 20.35, 20.8))
        c.set_source_rgb(.35, .6, 1); c.rectangle(x - 22, lvl, 44, y1 + 40 - lvl); c.fill(); c.new_path(); c.arc(x, y1 + 62, 56, 0, 6.3); c.fill()
        c.restore()
        for yy, lab, col, t0 in ((y0 + 300, "FREEZER", "#ffffff", 20.1), (y1 - 50, "THE CLOUD", "#ffcf5a", 20.25)):
            c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.new_path(); c.move_to(x + 44, yy); c.line_to(x + 100, yy); c.stroke()
            E.tag(c, x + 290, yy, lab, cl((t - t0) / .15), 66, col)


def thinner(c, t):
    space_bg(c, t)
    k = back(cl((t - 21.15) / .35))
    for bx, lab, n in ((300, "AIR", 420), (780, "THE CLOUD", 1)):
        c.save(); c.translate(bx, 1080); c.scale(k, k)
        A = Art(c, 8, OLC); A.shape(lambda q: rr(q, -200, -280, 200, 280, 26), H_("#162447"))
        rr2 = np.random.default_rng(3 if n > 1 else 9)
        for i in range(n):
            x = rr2.uniform(-180, 180) + 14 * math.sin(t * 11 + i); y = rr2.uniform(-260, 260) + 14 * math.cos(t * 9 + i * 1.7)
            c.set_source_rgb(.6, .85, 1); c.new_path(); c.arc(x, y, 8 if n > 1 else 12, 0, 6.3); c.fill()
            if n == 1 and t > 22.2: c.set_source_rgba(1, .85, .35, .9 * cl((t - 22.2) / .3)); c.set_line_width(6); c.new_path(); c.arc(x, y, 40 + 10 * math.sin(t * 6), 0, 6.3); c.stroke()
        c.restore()
        E.tag(c, bx, 1080 + 340 * k, lab, k, 56, "#ffffff")

    kk = cl((t - 21.3) / .12) * (1 - cl((t - 23.4) / .12))
    if kk > 0: counter2(c, 540, 330, "300,000,000,000,000", "× THINNER THAN AIR", kk)


def breathe_fn(q, tt):
        t = tt
        kitchen_base(q, tt)
        sw = 1 + .08 * math.sin(math.pi * cl((t - 23.6) / .9))
        q.save(); q.translate(560, 1700); q.scale(1, sw); q.translate(-560, -1700)
        inh = math.sin(math.pi * cl((t - 23.55) / 1.0))
        act(q, "kid", KID, 560, 1700 - 25 * inh, 1.3, t, "shocked" if t < 24.2 else "idle", POSE["HEART"], 3, shadow_w=False, look_at=(560, 0))
        pf = cl((t - 24.15) / .45)
        if 0 < pf < 1:
            for j_ in range(5): q.set_source_rgba(1, 1, 1, .55 * (1 - pf)); q.new_path(); q.arc(590 + 40 + 150 * pf + 26 * j_, 935 - 30 * pf - 8 * j_, 14 + 34 * pf, 0, 6.3); q.fill()
        q.restore()
        mx, my = 575, 895
        for i in range(26):                                                         # the air you're breathing flows in
            ph = ((t - 23.4) * .9 + i / 26) % 1; a = math.pi * (.08 + .84 * ((i * 0.618) % 1))
            rr_ = 420 * (1 - ph); x, y = mx + rr_ * math.cos(a), my + 40 + rr_ * math.sin(a) * .7
            q.set_source_rgba(.55, .8, 1, .8 * min(1, (1 - ph) * 3)); q.new_path(); q.arc(x, y, 8, 0, 6.3); q.fill()
def breathe(c, t):
    _breathe(c, t)
def _puff_unused(): pass
def _breathe(c, t):
    u = seg(t, 23.5, 24.6); cam(c, breathe_fn, t, lerp(540, 560, u), lerp(1080, 1050, u), lerp(1.15, 1.6, u), clamp=True)


def window_z(c, t):                                                              # out through the kitchen window into space
    z = 1.6 * (1 + 8 * ease(cl((t - 24.45) / .5)) ** 2)
    cam(c, breathe_fn, t, lerp(560, 540, seg(t, 24.45, 24.7)), lerp(1050, 520, seg(t, 24.45, 24.7)), z)


def lightbeam(c, t, pull=0.0):
    space_bg(c, t)
    x0, y0 = lerp(260, 180, pull), lerp(680, 1000, pull); x1, y1 = lerp(860, 960, pull), lerp(1180, 1000, pull)
    cloud_core(c, x0, y0, lerp(.75, .26, pull), t)
    tiny_earth(c, x1, y1, lerp(70, 34, pull), t)
    u = cl((t - 25.0) / 5.9)
    px, py = lerp(x0, x1, u), lerp(y0, y1, u)
    for w, a in ((44, .15), (20, .35), (8, 1.0)):
        c.set_source_rgba(1, .95, .7, a); c.set_line_width(w); c.set_line_cap(1); c.new_path(); c.move_to(x0, y0); c.line_to(px, py); c.stroke()
    glow(c, px, py, 120, "#fff2b0", .95); c.set_source_rgb(1, 1, .9); c.new_path(); c.arc(px, py, 14, 0, 6.3); c.fill()
    if pull > 0:                                                                    # the beam becomes a timeline
        c.set_source_rgba(1, 1, 1, .85 * pull); c.set_line_width(6)
        for i in range(13):
            tx = lerp(x0, x1, i / 12); c.new_path(); c.move_to(tx, y0 + 40); c.line_to(tx, y0 + (95 if i % 3 == 0 else 70)); c.stroke()

    k = cl((t - 25.95) / .12) * (1 - cl((t - 28.0) / .12))



def tl_cam(c, t):
    e = seg(t, 26.35, 27.0); px = lerp(180, 960, cl((t - 25.0) / 5.9))
    fn = (lambda q, tt: lightbeam(q, tt, seg(tt, 26.15, 26.7))) if t < 28.0 else before
    cam(c, fn, t, lerp(540, min(px + 60, 820), e), lerp(960, 940, e), 1 + 1.05 * e)
def before(c, t):
    lightbeam(c, t, 1.0)
    x0, y0, x1 = 180, 1000, 960
    k = cl((t - 28.05) / .2) * (1 - cl((cl((t - 25.0) / 5.9) - .64) / .04))
    if k > 0:                                                                       # no Sun, no Earth yet: dashed ghosts
        c.set_source_rgba(1, 1, 1, .75 * k); c.set_line_width(6); c.set_dash([14, 12])
        sx0 = lerp(x0, x1, .66)
        for cx_, cy_, r_ in ((sx0, 720, 70), (sx0 + 150, 740, 34)): c.new_path(); c.arc(cx_, cy_, r_, 0, 6.3); c.stroke()
        c.save(); c.translate(sx0, 720); c.scale(1, .35); c.new_path(); c.arc(0, 0, 150, 0, 6.3); c.restore(); c.set_line_width(3); c.stroke()
        c.set_dash([]); 0 and E.tag(c, 330, 600, "NO SUN. NO EARTH.", k * (1 - cl((cl((t - 25.0) / 5.9) - .64) / .04)), 34, "#ffcf5a")
    sx = lerp(x0, x1, .66); bk = cl((cl((t - 25.0) / 5.9) - .66) / .05)
    if bk > 0:                                                                      # they're born as the light passes them
        glow(c, sx, 720, 380 * (1 - bk) + 10, "#ffffff", .9 * (1 - bk))
        glow(c, sx, 720, 200 * back(bk), "#ffd25a", .8); c.set_source_rgb(1, .82, .25); c.new_path(); c.arc(sx, 720, 70 * back(bk), 0, 6.3); c.fill()
        tiny_earth(c, sx + 150, 740, 34 * back(bk), t)
        c.set_source_rgba(1, 1, 1, .8 * bk); c.set_line_width(5); c.set_dash([12, 10]); c.new_path(); c.move_to(sx, 800); c.line_to(sx, y0 + 30); c.stroke(); c.set_dash([])
        E.tag(c, sx + 40, 860, "SUN + EARTH", bk * (1 - cl((t - 30.08) / .15)), 36, "#ffffff")


def biggest(c, t, ghost=0.0):
    space_bg(c, t)
    s = lerp(1.2, 1.7, seg(t, 30.3, 32.2))
    cloud_core(c, 540, 900, s, t, ghost=ghost)
    if ghost < .99:
        gk = 1 - ghost; er = 110
        c.push_group(); tiny_earth(c, 820, 1560, er, t); bx, by, br = ball_of(820, 1560, er); water_ball(c, bx - 260, by - 40, br); c.pop_group_to_source(); c.paint_with_alpha(gk)

    if ghost > 0:                                                                   # the vapour takes a ghostly shape
        gk = ghost * (.85 + .15 * math.sin(t * 3)); y = 1050 - 20 * math.sin(t * 1.6); gs = 2.0 * back(cl((t - 32.22) / .35))
        c.save(); c.translate(540, y); c.scale(gs, gs)
        c.new_path(); c.move_to(-170, 220); c.line_to(-170, -40); c.curve_to(-170, -260, 170, -260, 170, -40); c.line_to(170, 220)
        for i in range(6): c.curve_to(170 - i * 57 - 10, 260, 170 - i * 57 - 47, 260, 170 - (i + 1) * 57, 220)
        c.close_path(); c.set_source_rgba(.88, .96, 1, .42 * gk); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .95 * gk); c.set_line_width(7); c.stroke()
        for sd in (-1, 1):
            c.set_source_rgba(.03, .06, .18, .95 * gk); c.new_path(); c.save(); c.translate(sd * 62, -158); c.scale(1, 1.35); c.arc(0, 0, 28, 0, 6.3); c.restore(); c.fill()
            c.set_source_rgba(1, 1, 1, .9 * gk); c.new_path(); c.arc(sd * 62 + 9, -172, 8, 0, 6.3); c.fill()
        c.restore()



def rare_fn(q, tt):
        t = tt
        kitchen_base(q, tt)
        ua = seg(t, 36.85, 37.05)
        act(q, "mom", MOMST, 330, 1700, 1.2, t, "angry", dict(L=(55, -40, True), R=(lerp(150 + 12 * math.sin(t * 10), 55, ua), lerp(172, -40, ua), ua > .5)), 5, shadow_w=False, look_at=(760, 900))
        act(q, "kid", KID, 780, 1700, 1.15, t, "smug", POSE["SHRUG"] if t > 35.6 else POSE["HIPS"], 3, shadow_w=False, look_at=(330, 900))
        kk = back(cl((t - 34.9) / .3)) * (1 - cl((t - 36.85) / .12))
        if kk > 0:
            q.save(); q.translate(360, 560); q.scale(kk, kk); A = Art(q, 8, OLC)
            A.shape(lambda r_: rr(r_, -250, -90, 250, 90, 40), H_("#ffffff")); A.poly([(-60, 80), (-10, 80), (-70, 170)], H_("#ffffff"), smooth=False)
            outline_text(q, "WATER'S RARE!", 0, 20, 64, "#1b2440", 0); q.restore()
def rare(c, t):
    u = seg(t, 34.4, 36.9); cam(c, rare_fn, t, lerp(540, 560, u), lerp(1080, 1020, u), lerp(1.08, 1.2, u), clamp=True)


def remember_z(c, t):                                                            # push into the tap, through the drop, back to the cloud
    u = seg(t, 36.93, 37.3); z = 1.2 + 3.2 * u
    z *= 1 + 22 * ease(cl((t - 37.18) / .2)) ** 2
    cam(c, rare_fn, t, lerp(560, 612, u ** .5), lerp(1020, 598, u ** .5), z)


def world(c, t):
    world0(c, t)
    sk = cl((t - 26.5) / .3) * (1 - cl((t - 30.0) / .25))                          # riding the light: streaks rushing past
    if sk > 0:
        c.set_line_cap(1)
        for i in range(40):
            y = (i * 211) % 1700 + 110; sp = 1400 + (i * 37) % 900; ln = 120 + (i * 53) % 260
            x = W + 300 - ((t * sp + i * 377) % (W + 700))
            c.set_source_rgba(1, .93, .7, (.18 + .25 * ((i * 7) % 3) / 2) * sk); c.set_line_width(2 + (i % 3) * 2)
            c.new_path(); c.move_to(x, y); c.line_to(x + ln, y); c.stroke()
    k = cl((t - 25.95) / .12) * (1 - cl((t - 28.0) / .12))                         # screen-space number box over the moving timeline
    if k > 0: counter2(c, 540, 330, "12,000,000,000", "YEARS AGO", k)
    nk = cl((t - 28.05) / .15) * (1 - cl((t - 28.7) / .12))
    if nk > 0: E.tag(c, 540, 250, "NO SUN. NO EARTH. YET.", nk, 64, "#ffcf5a")


def world0(c, t):
    ta = t - END
    if t < 1.23: hook(c, t)
    elif t < 6.0: compare(c, t)
    elif t < 6.3: compare_z(c, t)
    elif t < 6.5: iris(c, t, compare_z, sea, 540, 960, cl((t - 6.3) / .2))
    elif t < 7.42: sea(c, t)
    elif t < 7.62: slide(c, t, sea, lake, cl((t - 7.42) / .2), W, 0)
    elif t < 8.38: lake(c, t)
    elif t < 8.58: slide(c, t, lake, lambda q, tt: cam(q, kitchen_base, tt, 540, 960, 1.0, clamp=True), cl((t - 8.38) / .2), W, 0)
    elif t < 9.95: kitchen_tap(c, t)
    elif t < 10.12: drop_z(c, t)
    elif t < 10.3: iris(c, t, drop_z, multiply, 540, 960, cl((t - 10.12) / .18))
    elif t < 12.95: multiply(c, t)
    elif t < 15.05: blackhole(c, t) if t >= 13.0 else multiply(c, t)
    elif t < 15.3: iris(c, t, blackhole, seesaw, 540, 1050, cl((t - 15.05) / .25))
    elif t < 17.55: seesaw(c, t)
    elif t < 17.8: slide(c, t, seesaw, swim, cl((t - 17.55) / .25), 0, -H)
    elif t < 19.1: swim(c, t)
    elif t < 19.8: swim(c, t, seg(t, 19.1, 19.45))
    elif t < 20.0: slide(c, t, lambda q, tt: swim(q, tt, 1.0), freezer_scene, cl((t - 19.8) / .2), W, 0)
    elif t < 21.05: freezer_scene(c, t)
    elif t < 21.25: slide(c, t, freezer_scene, thinner, cl((t - 21.05) / .2), 0, H)
    elif t < 23.22: cam(c, thinner, t, 540, 960, 1 + .12 * seg(t, 21.4, 23.2))
    elif t < 23.6: iris(c, t, lambda q, tt: cam(q, thinner, tt, lerp(540, 300, ease(cl((tt - 23.22) / .38))), lerp(960, 1080, ease(cl((tt - 23.22) / .38))), 1.12 + 6 * ease(cl((tt - 23.22) / .38))), breathe, 540, 960, cl((t - 23.3) / .3))
    elif t < 24.45: breathe(c, t)
    elif t < 24.8: window_z(c, t)
    elif t < 25.1: iris(c, t, window_z, lightbeam, 540, 960, cl((t - 24.8) / .3))
    elif t < 26.15: lightbeam(c, t)
    elif t < 30.25: tl_cam(c, t)
    elif t < 30.5: slide(c, t, tl_cam, biggest, cl((t - 30.25) / .25), -W, 0)
    elif t < 32.15: biggest(c, t)
    elif t < 34.3: cam(c, lambda q, tt: biggest(q, tt, seg(tt, 32.2, 32.5)), t, 540, lerp(960, 900, seg(t, 32.6, 34.2)), 1 + .5 * seg(t, 32.6, 34.2))
    elif t < 34.5: slide(c, t, lambda q, tt: cam(q, lambda q2, t2: biggest(q2, t2, 1.0), tt, 540, 900, 1.5), rare, cl((t - 34.3) / .2), W, 0)
    elif t < 36.93: rare(c, t)
    elif t < 37.38: remember_z(c, t)
    elif t < 37.6: iris(c, t, remember_z, lambda q, tt: hook_in(q, tt), 540, 960, cl((t - 37.38) / .22))
    else: hook_in(c, t)


def hook_in(c, t):                                                               # the cloud settles back to frame 1
    ta = t - END; zf = lerp(2.6, 1.0, ease(cl((t - 37.38) / (END - 37.38))))
    lab = 1 - cl((zf - 1.0) / .08)
    cam(c, lambda q, tt: hook(q, ta, lab), t, 540, lerp(960, 1080, (zf - 1) / 1.6), zf) if zf > 1.0005 else hook(c, ta)


def title(c):
    rr(c, 30, 190, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .97); c.fill()
    outline_text(c, "THIS CLOUD =", 540, 290, 84, "#ffffff", 12)
    outline_text(c, "140 TRILLION OCEANS", 540, 405, 84, AMBER, 14)


PHRASES = ["There's a cloud in space", "holding a hundred and forty trillion times", "more water than all of Earth's oceans.", "Every sea,", "every lake,",
           "every drop in your tap...", "copied a hundred and forty trillion times.", "It's wrapped around a giant black hole,", "twenty billion times heavier than the Sun.",
           "But you could never swim in it.", "It's vapour,", "colder than your freezer,", "and three hundred trillion times thinner", "than the air you're breathing.",
           "And the light we see left it", "more than twelve billion years ago...", "before the Sun and Earth even existed.", "So the biggest ocean ever found",
           "is a ghost from the early universe.", "So next time someone tells you", "water's rare...", "remember."]
def build_caps():
    out, i = [], 0
    for ph_ in PHRASES:
        n = len(ph_.split())
        if n > 4: h = (n + 1) // 2; out.append((i, i + h - 1)); out.append((i + h, i + n - 1))
        else: out.append((i, i + n - 1))
        i += n
    assert i == len(WORDS), (i, len(WORDS))
    return out
CAP = build_caps()
NOCAP = [(2.7, 4.71), (10.55, 12.97), (15.15, 17.52), (21.3, 23.42), (25.95, 28.0)]
def caption(c, t):
    if any(a <= t < b for a, b in NOCAP): return
    return karaoke(c, t, WORDS, CAP, END, y=1390, maxw=900, keys=True, edge=(1, 1, 1, .28))


BLUR_Z = [(6.05, 6.5), (9.95, 10.3), (23.3, 23.55), (24.55, 24.95), (37.18, 37.6), (30.25, 30.5)]
BLUR_H = [(7.42, 7.62), (8.38, 8.58), (19.8, 20.0), (34.3, 34.5)]; BLUR_V = [(17.55, 17.8), (21.05, 21.25)]
def frame(i):
    t = i / CC.FPS
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1)
    world(c, t)
    tk = (1 - cl((t - 2.5) / .22)) if t < TITLE_UNTIL else cl((t - 37.45) / .4)
    if tk > 0: c.save(); c.translate(0, -60 * (1 - tk) if t < TITLE_UNTIL else 0); c.push_group(); title(c); c.pop_group_to_source(); c.paint_with_alpha(tk); c.restore()
    s.flush(); img = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    if t < END - .5:
        for a, b in BLUR_H:
            if a < t < b: k = math.sin(math.pi * (t - a) / (b - a)); img = cv2.blur(img, (int(1 + 70 * k) | 1, 1))
        for a, b in BLUR_V:
            if a < t < b: k = math.sin(math.pi * (t - a) / (b - a)); img = cv2.blur(img, (1, int(1 + 50 * k) | 1))
        for a, b in BLUR_Z:
            if a < t < b: k = int(1 + 18 * math.sin(math.pi * (t - a) / (b - a))) | 1; img = cv2.GaussianBlur(img, (k, k), 0)
    img = np.ascontiguousarray(T.cinematic(np.ascontiguousarray(img), .18))
    if TITLE_UNTIL <= t < 37.4:
        s2 = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2); caption(c2, t); s2.flush()
    return img


BOARD = [(0.6, "There's a cloud in space"), (2.9, "holding 140 trillion times more water"), (5.5, "than all of Earth's oceans."), (6.9, "Every sea,"), (8.0, "every lake,"),
         (9.6, "every drop in your tap..."), (11.9, "copied 140 trillion times."), (14.3, "It's wrapped around a giant black hole,"), (16.3, "20 billion times heavier than the Sun."),
         (18.4, "But you could never swim in it."), (19.6, "It's vapour,"), (20.6, "colder than your freezer,"), (22.4, "and 300 trillion times thinner"),
         (24.0, "than the air you're breathing."), (25.4, "And the light we see left it"), (27.0, "more than 12 billion years ago..."), (29.3, "before the Sun and Earth even existed."),
         (31.3, "So the biggest ocean ever found"), (33.3, "is a ghost from the early universe."), (35.4, "So next time someone tells you water's rare..."), (37.2, "remember."), (37.97, "(loop = frame 1)")]

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(round(float(x) * CC.FPS)))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/wc.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "board":
        import bodyswap as B; B.make_board(BOARD, frame, os.environ.get("OUT", "/tmp/wcboard.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "watercloud", "/home/claude/watercloud_v.mp4", only)
