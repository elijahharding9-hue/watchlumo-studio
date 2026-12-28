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
END = 37.7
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
def cloud_core(c, cx, cy, s, t, ghost=0.0, bh=True, alpha=1.0, mist=0.0, vap=0.0, disk=1.0):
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
        if vap > 0:                                                                  # thick glowing vapour along the arms
            for j, (x_, y_) in enumerate(pts[::2]):
                rad = (70 + 120 * j / 20) * s; g = cairo.RadialGradient(x_, y_, 0, x_, y_, rad)
                g.add_color_stop_rgba(0, .62, .9, 1, .32 * vap); g.add_color_stop_rgba(1, .4, .75, 1, 0); c.set_source(g); c.new_path(); c.arc(x_, y_, rad, 0, 6.3); c.fill()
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
        glow(c, 0, 0, 200 * s, "#fff0c0", .55 * disk)
        g = cairo.RadialGradient(0, 0, 20 * s, 0, 0, 270 * s * (.45 + .55 * disk)); g.add_color_stop_rgba(0, 1, 1, .96, 1); g.add_color_stop_rgba(.35, 1, .86, .5, .92 * disk); g.add_color_stop_rgba(1, 1, .5, .2, 0)
        c.save(); c.scale(1, .34); c.set_source(g); c.new_path(); c.arc(0, 0, 270 * s * (.45 + .55 * disk), 0, 6.3); c.fill(); c.restore()
        c.set_source_rgb(0, 0, 0); c.new_path(); c.arc(0, 0, 40 * s, 0, 6.3); c.fill()
        c.set_source_rgba(1, .97, .85, 1); c.set_line_width(8 * s); c.new_path(); c.arc(0, 0, 46 * s, 0, 6.3); c.stroke()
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


def stream_fx(c, t, k, ox=540, oy=820, sp=1.25, n=44):                                                          # water streaks + drops pouring past the camera
    if k <= 0: return
    c.set_line_cap(1)
    for i in range(n):
        a = i * 2.39996; ph = ((t * sp + i / n) % 1); d0 = 50 + 1500 * ph ** 2; d1 = d0 + 60 + 520 * ph ** 2; ca, sa = math.cos(a), math.sin(a) * .85
        c.set_source_rgba(.6, .9, 1, .75 * min(1, ph * 3) * k); c.set_line_width(3 + 12 * ph); c.new_path(); c.move_to(ox + d0 * ca, oy + d0 * sa); c.line_to(ox + d1 * ca, oy + d1 * sa); c.stroke()
    for i in range(34):
        a = i * 2.39996 + 1.1; ph = ((t * .9 + i / 34) % 1); d = 90 + 1300 * ph ** 2.2; x, y = ox + d * math.cos(a), oy + d * math.sin(a) * .8
        if -120 < x < W + 120 and -120 < y < H + 120: drop_shape(c, x, y, 6 + 80 * ph ** 2.4, k=min(1, ph * 4) * .95 * k)


EX0, EY0, ER0 = 300, 1620, 66             # Earth (world): tiny next to the cloud
DX0, DY0 = 450, 1560                       # its one pinprick of water
WX0, WY0, WS0 = 540, 760, 1.28             # the water cloud, filling the sky


def fmt_count(v): return f"{int(v):,}"


PUFFS = [(-560, 60, 250), (-330, -120, 300), (-60, -210, 330), (240, -140, 300), (520, 30, 260), (-400, 170, 240), (-130, 150, 290), (170, 160, 290), (440, 180, 230), (0, 0, 340)]
def water_cloud(c, cx, cy, s, t, alpha=1.0):
    glow(c, cx, cy, 980 * s, "#6fbaff", .38 * alpha)
    c.push_group()
    for layer, dy_, cols in ((0, 34, ((.36, .62, .95), (.28, .52, .9))), (1, 0, ((1, 1, 1), (.62, .84, 1)))):
        for i, (dx, dy, r) in enumerate(PUFFS):
            x = cx + dx * s + 14 * s * math.sin(t * 1.2 + i); y = cy + (dy + dy_) * s + 10 * s * math.cos(t * 1.05 + i * 1.3); rr_ = r * s * (1 + .03 * math.sin(t * 2 + i))
            g = cairo.RadialGradient(x - .3 * rr_, y - .45 * rr_, .1 * rr_, x, y, rr_); g.add_color_stop_rgba(0, *cols[0], 1); g.add_color_stop_rgba(1, *cols[1], 1)
            c.set_source(g); c.new_path(); c.arc(x, y, rr_, 0, 6.3); c.fill()
    for i, (dx, dy, r) in enumerate(PUFFS):                                           # it's made of water: drops glinting inside each puff
        for j in range(3):
            a_ = i * 1.9 + j * 2.1 + t * .6; rad = r * (.25 + .2 * j)
            x = cx + (dx + rad * math.cos(a_)) * s; y = cy + (dy + rad * .7 * math.sin(a_)) * s
            drop_shape(c, x, y, (16 + 6 * ((i + j) % 3)) * s, k=.8)
            c.set_source_rgba(1, 1, 1, .6 + .4 * math.sin(t * 4 + i * 3 + j)); c.new_path(); c.arc(x + 30 * s, y - 34 * s, 5 * s, 0, 6.3); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(alpha)


def cosmos(c, t, lab=1.0, drain=0.0, dk=1.0):
    space_bg(c, t)
    water_cloud(c, WX0, WY0, WS0, t)
    stream_fx(c, t, dk, WX0, WY0 + 80, 1.9, 56)
    tiny_earth(c, EX0, EY0, ER0, t)
    if drain > 0:                                                                    # the oceans drain into the drop
        c.save(); c.new_path(); c.arc(EX0, EY0, ER0, 0, 6.3); c.clip()
        E.globe(c, EX0, EY0, ER0, 20 + t * 30, 20, t, land="#4a9a52", ocean="#cdb98f", atmosphere=False, graticule=False); c.restore()
        c.push_group(); E.globe(c, EX0, EY0, ER0, 20 + t * 30, 20, t, land="#4a9a52", ocean="#2b6fc2", atmosphere=False, graticule=False); c.pop_group_to_source(); c.paint_with_alpha(1 - drain)
        if drain < 1:
            for i in range(12):
                ph = (t * 1.8 + i / 12) % 1; a = i * 2.4
                x = lerp(EX0 + ER0 * .8 * math.cos(a), DX0, ph); y = lerp(EY0 + ER0 * .8 * math.sin(a), DY0, ph) - 90 * math.sin(math.pi * ph)
                drop_shape(c, x, y, 10 * (1 - .5 * ph), k=.9)
    ds = 14 * (1 + .4 * drain) * (1 + .04 * math.sin(t * 6))
    glow(c, DX0, DY0, ds * 3.2, "#bfe6ff", .75); water_ball(c, DX0, DY0, ds)
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(4); c.new_path(); c.arc(DX0, DY0, ds + 10 + 3 * math.sin(t * 5), 0, 6.3); c.stroke()



def ball_label(c, z, cx, cy, k):
    if k <= 0: return
    bx, by = (DX0 - cx) * z + 540, (DY0 - cy) * z + 960; r = 24 * z
    c.set_source_rgba(1, 1, 1, .95 * k); c.set_line_width(6); c.set_dash([14, 10]); c.new_path(); c.move_to(bx + 16, by - r - 4); c.line_to(bx + 70, by - r - 70); c.stroke(); c.set_dash([])
    E.tag(c, min(max(bx + 200, 330), 750), by - r - 120, "ALL OF EARTH'S WATER", k, 60, "#ffffff")


def hook(c, ta, labels=1.0):
    z = 1.24 - .24 * ease(cl(ta / 1.23)) if ta >= 0 else 1.24
    cam(c, lambda q, tt: cosmos(q, tt, labels), ta, 540, 960, z)
    ball_label(c, z, 540, 960, labels)


KF = {"x": [(1.23, 540), (1.7, 540), (2.0, 540)], "y": [(1.23, 960), (1.7, 960), (2.0, WY0)], "z": [(1.23, 1.0), (1.7, .97), (2.0, 9.0)]}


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
    cx, cy, z = kv("x", t), kv("y", t), kv("z", t)
    cam(c, lambda q, tt: cosmos(q, tt, 0), t, cx, cy, z)
    ball_label(c, z, cx, cy, 1 - cl((t - 1.55) / .2))
    wk = ease(cl((t - 1.82) / .18))
    if wk > 0: c.set_source_rgba(.92, .97, 1, wk); c.paint()


STEPS = [(2.72, "1,000,000,000"), (3.05, "1,000,000,000,000"), (3.4, "100,000,000,000,000"), (3.75, "140,000,000,000,000")]
def edge_shot(c, t):
    space_bg(c, t)
    u = seg(t, 2.0, 4.6); zi = lerp(5.0, 1.0, ease(seg(t, 2.0, 2.35)))
    def fn(q, tt):
        q.save(); q.translate(540, 980); q.rotate(-.22); q.scale(1, .62); q.translate(-540, -980)
        cloud_core(q, 540, 980, 2.7, tt, bh=1.0, vap=.8, disk=.45); q.restore()
        for i in range(16):                                                          # big drops rushing past in front
            ph = (tt * .8 + i / 16) % 1; x = lerp(-250, 1450, ph); y = 260 + (i * 233) % 1450 - 120 * ph
            drop_shape(q, x, y, 28 + 30 * ((i * 7) % 3), k=.9)
    cam(c, fn, t, lerp(540, lerp(380, 700, u), ease(seg(t, 2.0, 2.35))), 980, (1.3 - .15 * u) * zi)
    bk = 1 - cl((t - 2.0) / .25)                                                     # out of the white
    if bk > 0: c.set_source_rgba(.92, .97, 1, bk); c.paint()
    if t >= 2.72:
        k = cl((t - 2.72) / .12) * (1 - cl((t - 4.5) / .15))
        ts, val = [x for x in STEPS if x[0] <= t][-1]
        pop = 1 + .1 * (1 - cl((t - ts) / .14))
        c.save(); c.translate(540, 330); c.scale(pop, pop); c.translate(-540, -330)
        counter2(c, 540, 330, val + " ×", "EARTH'S OCEANS", k); c.restore()


def earth_shot(c, t, zx=1.0):
    def fn(q, tt): cosmos(q, tt, 0.0, seg(tt, 5.25, 5.8), .35)
    cx, cy, z = 380, 1560, lerp(2.5, 2.7, seg(t, 4.85, 6.0))
    if zx > 1: cx, cy = lerp(cx, DX0, cl((zx - 1) / 2)), lerp(cy, DY0, cl((zx - 1) / 2))
    cam(c, fn, t, cx, cy, z * zx)
    if 5.5 < t < 6.05: E.tag(c, 600, 680, "ALL EARTH'S WATER", cl((t - 5.5) / .15) * (1 - cl((t - 5.9) / .15)), 66, "#ffffff")


def compare_z(c, t):                                                                 # dive into the ball of water
    earth_shot(c, t, 1 + 22 * ease(cl((t - 6.0) / .45)) ** 2)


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
    sp = max(62, 330 * 2 ** (-(t - 10.15) / .5))                                             # spacing halves every 0.32 s = copies double every 0.16 s
    gather = ease(seg(t, 11.05, 12.85))
    c.save()
    n = int(1500 / sp) + 2
    for gx in range(-n, n + 1):
        for gy in range(-n, n + 1):
            hx = ((gx * 73856093) ^ (gy * 19349663)) & 1023
            x, y = 540 + (gx + (hx % 32) / 64 - .25) * sp, 980 + (gy + (hx // 32) / 64 - .25) * sp
            if not (-sp - 200 < x < W + sp + 200 and -sp - 200 < y < H + sp + 200): continue
            r = sp * .3
            if gather > 0:
                dx, dy = (x - 540) / 760, (y - 980) / 1100; rad = min(1.0, math.hypot(dx, dy)); a = math.atan2(dy, dx) + 1.6 * gather
                tx, ty = 540 + 470 * rad * math.cos(a - .18), 1050 + 200 * rad * math.sin(a - .18)
                x, y, r = lerp(x, tx, gather), lerp(y, ty, gather), r * (1 - .55 * gather)
            if -sp < x < W + sp and -sp < y < H + sp: drop_shape(c, x, y + r * .5, r)
    c.restore()
    if gather > .55: cloud_core(c, 540, 1050, .95, t, bh=False, alpha=cl((gather - .55) / .45))
    k = cl((t - 10.55) / .12) * (1 - cl((t - 12.95) / .15))
    if k > 0: counter2(c, 540, 330, "140,000,000,000,000", "COPIES OF EVERY DROP", k)


def blackhole(c, t):
    space_bg(c, t)
    u = ease(seg(t, 13.0, 15.1)); s = lerp(.95, 4.6, u ** 1.4)
    c.save(); c.translate(540, 1050); c.rotate(.32 * u); c.translate(-540, -1050)
    cloud_core(c, 540, 1050, s, t, bh=seg(t, 13.15, 13.7)); c.restore()
    k = cl((t - 14.35) / .15) * (1 - cl((t - 15.05) / .1))
    if k > 0: pass


def seesaw(c, t):
    space_bg(c, t)
    uz = seg(t, 15.3, 17.55); shk = 14 * math.exp(-max(0, t - 17.35) * 9) * (t > 17.35)
    c.save(); c.translate(540 + shk * math.sin(t * 80), 960 + shk * math.cos(t * 67)); c.scale(1 + .22 * uz, 1 + .22 * uz); c.translate(-540, -lerp(960, 1060, uz))
    cloud_core(c, 540, 600, .55, t, bh=False, alpha=.35)
    pile = cl((t - 15.4) / 1.9)                                                    # suns pour onto the right pan
    tilt = lerp(-.32, 0.0, back(cl((t - 16.6) / .75)))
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
    nsun = int(3 + 52 * pile); rows = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]; k_ = 0
    glow(c, Lh, -140, 260 * pile + 40, "#ffd25a", .55)
    for r_, cnt in enumerate(rows):                                                  # a heap of glowing suns on the right pan
        for j_ in range(cnt):
            if k_ >= nsun: break
            sx = Lh + (j_ - (cnt - 1) / 2) * 24; sy = -52 - r_ * 22; k_ += 1
            glow(c, sx, sy, 26, "#ffd25a", .5); c.set_source_rgb(1, .82, .25); c.new_path(); c.arc(sx, sy, 11, 0, 6.3); c.fill()
    for i in range(6):                                                               # more suns still falling in
        ph = (t * 1.6 + i / 6) % 1; sx = Lh - 50 + (i * 37) % 100; sy = -760 + ph * 640
        if pile < 1:
            glow(c, sx, sy, 36, "#ffd25a", .6); c.set_source_rgb(1, .85, .3); c.new_path(); c.arc(sx, sy, 16, 0, 6.3); c.fill()
    c.restore(); c.restore()
    k = cl((t - 15.15) / .12) * (1 - cl((t - 17.5) / .12))
    if k > 0: counter2(c, 540, 330, "20,000,000,000 SUNS", "= ONE BLACK HOLE", k)


FALL_DROPS = ((-210, 1180), (190, 1290), (-120, 1400), (230, 1500), (-230, 1610), (120, 1700))
def swim(c, t, close=0.0):
    space_bg(c, t)
    mist = seg(t, 18.7, 19.4)
    cloud_core(c, 540, 980, 3.0, t, bh=False, mist=mist)
    for i in range(16):                                                             # vapour drifting past, behind him
        ph2 = (t * .5 + i / 16) % 1; mx = 1180 - ph2 * 1400; my = 420 + (i * 97) % 1100
        c.set_source_rgba(.85, .95, 1, .16 + .2 * mist); c.new_path(); c.arc(mx, my, 60 + 50 * ((i * 7) % 3), 0, 6.3); c.fill()
    u = seg(t, 17.75, 19.15); ay = lerp(700, 1120, ease(u))                         # he dives in and drops straight through
    feet = ay + 450 * 1.05
    for dx_, dy_ in FALL_DROPS:                                                      # the 'water' bursts into mist as he hits it
        hit = feet - dy_
        if hit < 0: glow(c, 540 + dx_, dy_, 110, "#bfe6ff", .45); drop_shape(c, 540 + dx_, dy_, 64, k=1.0)
        else:
            pk = cl(hit / 220)
            for j_ in range(6):
                a_ = j_ * 1.05; c.set_source_rgba(.95, .98, 1, .75 * (1 - pk)); c.new_path(); c.arc(540 + dx_ + math.cos(a_) * 110 * pk, dy_ + math.sin(a_) * 80 * pk, 40 + 90 * pk, 0, 6.3); c.fill()
    ph = math.sin(t * 13); ph2 = math.sin(t * 17 + 1)
    sw_ = t * 7.5; po = dict(L=(95 + 75 * math.sin(sw_), 50 + 25 * math.cos(sw_), False), R=(95 - 75 * math.sin(sw_), 50 - 25 * math.cos(sw_), False), legs="float")
    def fn(q, tt):
        astro(q, 540, ay + 12 * math.sin(t * 9), 1.0, math.radians(6 * math.sin(t * 5)), t * 3, "scared", po, pack=False, collar=False)
    cam(c, fn, t, 540, lerp(960, ay - 120, close), 1 + .55 * close)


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
    for bx, lab, n in ((305, "AIR", 640), (775, "THE CLOUD", 1)):
        c.save(); c.translate(bx, 1060); c.scale(k, k)
        A = Art(c, 8, OLC); A.shape(lambda q: rr(q, -210, -440, 210, 440, 30), H_("#162447"))
        rr2 = np.random.default_rng(3 if n > 1 else 9)
        if n > 1:
            for i in range(n):
                x = rr2.uniform(-190, 190) + 14 * math.sin(t * 11 + i); y = rr2.uniform(-420, 420) + 14 * math.cos(t * 9 + i * 1.7)
                c.set_source_rgb(.6, .85, 1); c.new_path(); c.arc(x, y, 8, 0, 6.3); c.fill()
        else:
            path = [(130 * math.sin(tt * 1.7 + 1) , 330 * math.sin(tt * 1.1)) for tt in (t - .06 * j for j in range(10))]
            for j, (x, y) in enumerate(path[::-1]):
                c.set_source_rgba(.6, .85, 1, .08 * j); c.new_path(); c.arc(x, y, 10 + j, 0, 6.3); c.fill()
            x, y = path[0]; glow(c, x, y, 70, "#9fd8ff", .6); c.set_source_rgb(.7, .92, 1); c.new_path(); c.arc(x, y, 22, 0, 6.3); c.fill()
            if t > 22.0: c.set_source_rgba(1, .85, .35, .95 * cl((t - 22.0) / .3)); c.set_line_width(7); c.new_path(); c.arc(x, y, 52 + 10 * math.sin(t * 6), 0, 6.3); c.stroke()
        c.restore()
        E.tag(c, bx, 1060 + 500 * k, lab, k, 62, "#ffffff")




def breathe_fn(q, tt):
        t = tt
        kitchen_base(q, tt)
        sw = 1 + .08 * math.sin(math.pi * cl((t - 23.6) / .9))
        q.save(); q.translate(560, 1700); q.scale(1, sw); q.translate(-560, -1700)
        inh = math.sin(math.pi * cl((t - 23.55) / 1.0))
        act(q, "kid", KID, 560, 1700 - 25 * inh, 1.3, t, "shocked", dict(L=(25 + 55 * inh, 35, False), R=(25 + 55 * inh, 35, False)), 3, shadow_w=False, look_at=(560, 0))
        pf = cl((t - 24.15) / .45)
        if 0 < pf < 1:
            for j_ in range(5): q.set_source_rgba(1, 1, 1, .55 * (1 - pf)); q.new_path(); q.arc(590 + 40 + 150 * pf + 26 * j_, 935 - 30 * pf - 8 * j_, 14 + 34 * pf, 0, 6.3); q.fill()
        q.restore()
        mx, my = 575, 895
        for i in range(26):                                                         # the air you're breathing flows in
            ph = ((t - 23.4) * .9 + i / 26) % 1; a = -.32 + .64 * ((i * 0.618) % 1)
            rr_ = 460 * (1 - ph); x, y = mx + 60 + rr_ * math.cos(a), my + 20 + rr_ * math.sin(a)
            q.set_source_rgba(.55, .8, 1, .8 * min(1, (1 - ph) * 3) * cl((rr_ - 90) / 80)); q.new_path(); q.arc(x, y, 9, 0, 6.3); q.fill()
def breathe(c, t):
    _breathe(c, t)
def _puff_unused(): pass
def _breathe(c, t):
    u = seg(t, 23.5, 24.6); cam(c, breathe_fn, t, lerp(540, 560, u), lerp(1080, 1050, u), lerp(1.15, 1.6, u), clamp=True)


def window_z(c, t):                                                              # out through the kitchen window into space
    z = 1.6 * (1 + 8 * ease(cl((t - 24.45) / .5)) ** 2)
    cam(c, breathe_fn, t, lerp(560, 540, seg(t, 24.45, 24.7)), lerp(1050, 520, seg(t, 24.45, 24.7)), z)


def eye_icon(c, x, y, r):
    c.save(); c.translate(x, y)
    c.new_path(); c.move_to(-r * 1.6, 0); c.curve_to(-r * .8, -r * 1.1, r * .8, -r * 1.1, r * 1.6, 0); c.curve_to(r * .8, r * 1.1, -r * .8, r * 1.1, -r * 1.6, 0); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(max(3, r * .12)); c.stroke()
    c.set_source_rgb(.25, .55, .95); c.new_path(); c.arc(0, 0, r * .62, 0, 6.3); c.fill(); c.set_source_rgb(.03, .03, .08); c.new_path(); c.arc(0, 0, r * .3, 0, 6.3); c.fill()
    c.set_source_rgb(1, 1, 1); c.new_path(); c.arc(r * .16, -r * .16, r * .1, 0, 6.3); c.fill(); c.restore()


def nebula(c):
    for gx, gy, gr, gc, ga in ((300, 760, 520, "#5b3cff", .22), (720, 1120, 640, "#1fb5c9", .18), (980, 640, 460, "#c94cff", .16), (520, 420, 420, "#3a7bff", .14)):
        glow(c, gx, gy, gr, gc, ga)


def beam(c, x0, y0, px, py, k=1.0):
    for w, a in ((80, .14), (34, .35), (12, 1.0)):
        c.set_source_rgba(1, .95, .7, a * k); c.set_line_width(w); c.set_line_cap(1); c.new_path(); c.move_to(x0, y0); c.line_to(px, py); c.stroke()
    glow(c, px, py, 210, "#fff2b0", .95 * k); c.set_source_rgba(1, 1, .9, k); c.new_path(); c.arc(px, py, 22, 0, 6.3); c.fill()


def tl_a(c, t, zx=1.0):                                                           # the light leaves the cloud and races to your eye
    def fn(q, tt):
        space_bg(q, tt); nebula(q)
        x0, y0, x1, y1 = 250, 720, 820, 1260
        cloud_core(q, x0, y0, .8, tt, vap=.6, disk=.6); eye_icon(q, x1, y1, 100)
        u = ease(cl((tt - 24.9) / 1.45)); beam(q, x0, y0, lerp(x0, x1 - 130, u), lerp(y0, y1 - 120, u))
    u = ease(cl((t - 24.9) / 1.45))
    cam(c, fn, t, lerp(560, lerp(250, 690, u), cl((zx - 1) / 2)), lerp(990, lerp(720, 1140, u), cl((zx - 1) / 2)), (1.0 + .12 * seg(t, 24.8, 26.2)) * zx)
    if zx > 1:
        wk = ease(cl((t - 26.25) / .2))
        if wk > 0: c.set_source_rgba(1, .98, .9, wk); c.paint()


def clock_sun(c, t):                                                              # 12 billion years: a giant clock spins back, then flares into the Sun
    space_bg(c, t)
    def fn(q, tt):
        nebula(q)
        cx_, cy_, R_ = 540, 820, 330
        sun = seg(tt, 28.4, 28.85)
        if sun < 1:
            k = 1 - sun
            q.set_source_rgba(.06, .09, .22, .85 * k); q.new_path(); q.arc(cx_, cy_, R_, 0, 6.3); q.fill()
            q.set_source_rgba(1, 1, 1, .95 * k); q.set_line_width(14); q.new_path(); q.arc(cx_, cy_, R_, 0, 6.3); q.stroke()
            for h in range(12):
                a_ = h * math.pi / 6; q.set_line_width(10 if h % 3 == 0 else 6); q.new_path(); q.move_to(cx_ + (R_ - 20) * math.cos(a_), cy_ + (R_ - 20) * math.sin(a_)); q.line_to(cx_ + (R_ - 60) * math.cos(a_), cy_ + (R_ - 60) * math.sin(a_)); q.stroke()
            spin = -(max(0, tt - 26.4)) ** 1.6 * 14                                  # hands whirl backwards, faster and faster
            for i in range(40):                                                      # years streaming backwards round the dial
                a_ = i * .157 - (tt - 26.4) * 2.2; rr_ = R_ + 60 + 40 * math.sin(i * 1.7 + tt * 3)
                q.set_source_rgba(1, .85, .4, .55 * k); q.new_path(); q.arc(cx_ + rr_ * math.cos(a_), cy_ + rr_ * math.sin(a_), 5 + 3 * (i % 3), 0, 6.3); q.fill()
            for ln, wd, sp_ in ((R_ * .55, 16, 1 / 12), (R_ * .82, 10, 1.0)):
                a_ = spin * sp_ - math.pi / 2; q.set_source_rgba(1, .82, .3, k); q.set_line_width(wd); q.set_line_cap(1); q.new_path(); q.move_to(cx_, cy_); q.line_to(cx_ + ln * math.cos(a_), cy_ + ln * math.sin(a_)); q.stroke()
            q.set_source_rgba(1, .82, .3, k); q.new_path(); q.arc(cx_, cy_, 22, 0, 6.3); q.fill()
        if sun > 0:
            glow(q, cx_, cy_, 620 * (1 - sun) + 380, "#ffffff", .9 * (1 - sun))
            glow(q, cx_, cy_, 520 * back(sun), "#ffd25a", .85); q.set_source_rgb(1, .82, .25); q.new_path(); q.arc(cx_, cy_, R_ * .62 * back(sun), 0, 6.3); q.fill()
        ek = back(seg(tt, 28.95, 29.35))
        if ek > 0: tiny_earth(q, 820, 1150, 85 * ek, tt)
        px = lerp(-150, 1250, seg(tt, 26.4, 30.25)); beam(q, -400, 1460, px, 1460)        # the old light keeps racing past
    c.save(); c.translate(540, 960); c.rotate(.06 * math.sin(t * 1.3)); c.translate(-540, -960)
    cam(c, fn, t, 540, lerp(980, 960, seg(t, 26.4, 30.25)), lerp(1.08, 1.0, ease(seg(t, 26.4, 26.8))) * (1 + .25 * seg(t, 26.8, 30.25)))
    c.restore()
    wk = 1 - cl((t - 26.45) / .3)                                                    # out of the flash of light
    if wk > 0: c.set_source_rgba(1, .98, .9, wk); c.paint()


def ghost_shape(c, x, y, gs, t, k):
    c.save(); c.translate(x, y); c.scale(gs, gs)
    glow(c, 0, 0, 330, "#cfeaff", .6 * k)
    c.new_path(); c.move_to(-170, 220); c.line_to(-170, -40); c.curve_to(-170, -260, 170, -260, 170, -40); c.line_to(170, 220)
    for i in range(6): c.curve_to(170 - i * 57 - 10, 260, 170 - i * 57 - 47, 260, 170 - (i + 1) * 57, 220)
    c.close_path(); g = cairo.LinearGradient(0, -230, 0, 250); g.add_color_stop_rgba(0, 1, 1, 1, .97 * k); g.add_color_stop_rgba(1, .7, .87, 1, .92 * k)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*OLC, .9 * k); c.set_line_width(6); c.stroke()
    for i in range(12):                                                              # still made of water
        drop_shape(c, -120 + (i * 53) % 240, -60 + (i * 97) % 260 + 6 * math.sin(t * 3 + i), 11, k=.55 * k)
    for sd in (-1, 1):
        c.set_source_rgba(.03, .06, .18, k); c.new_path(); c.save(); c.translate(sd * 62, -120); c.scale(1, 1.35); c.arc(0, 0, 28, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(1, 1, 1, k); c.new_path(); c.arc(sd * 62 + 9, -134, 8, 0, 6.3); c.fill()
    c.set_source_rgba(.03, .06, .18, k); c.new_path(); c.save(); c.translate(0, -20); c.scale(1, 1.3); c.arc(0, 0, 26, 0, 6.3); c.restore(); c.fill()
    c.restore()


def biggest(c, t, ghost=0.0):
    space_bg(c, t)
    z = lerp(1.75, 1.0, ease(seg(t, 30.3, 32.2)))
    def fn(q, tt):
        water_cloud(q, 540, 800, .95, tt, alpha=1 - ghost)
        tiny_earth(q, 840, 1480, 34, tt, k=1 - ghost)
        if ghost > 0: ghost_shape(q, 540, 860 - 20 * math.sin(tt * 1.6), 1.75 * back(cl((tt - 32.22) / .35)), tt, ghost)
    cam(c, fn, t, 540, lerp(820, 960, ease(seg(t, 30.3, 32.2))), z)


def rare_fn(q, tt):
        t = tt
        kitchen_base(q, tt)
        act(q, "mom", MOMST, 400, 1700 - 10 * abs(math.sin(t * 5)), 1.2, t, "angry", POSE["HIPS"], 5, shadow_w=False, look_at=(760, 900))
        act(q, "kid", KID, 820, 1700, 1.15, t, "smug", POSE["ONE_UP"] if t > 35.6 else POSE["HIPS"], 3, shadow_w=False, look_at=(330, 900))
        kk = back(cl((t - 34.45) / .3)) * (1 - cl((t - 36.3) / .12))
        if kk > 0:
            q.save(); q.translate(620, 600); q.scale(kk, kk); A = Art(q, 8, OLC)
            A.shape(lambda r_: rr(r_, -150, -150, 150, 150, 50), H_("#ffffff")); A.poly([(-140, 70), (-110, 130), (-150, 300)], H_("#ffffff"), smooth=False)
            G = Art(q, 6, OLC); G.poly([(-60, -90), (60, -90), (45, 95), (-45, 95)], H_("#e8f4ff"), smooth=False)     # an empty glass...
            q.set_source_rgb(.35, .65, 1); q.new_path(); q.move_to(-43, 80); q.line_to(43, 80); q.line_to(45, 95); q.line_to(-45, 95); q.close_path(); q.fill()
            drop_shape(q, 0, -30 + 40 * ((t * 1.2) % 1), 14)                                                            # ...and one last drop
            q.restore()
KEYE = (788, 1052)
def rare(c, t):
    u = seg(t, 34.4, 36.3); v = ease(seg(t, 36.3, 37.05))
    cx, cy, z = lerp(600, 610, u), lerp(1080, 1020, u), lerp(1.05, 1.14, u)
    cam(c, rare_fn, t, lerp(cx, KEYE[0], v), lerp(cy, KEYE[1], v), lerp(z, 3.2, v), clamp=v < .01)


def remember_z(c, t):                                                            # push into the tap, through the drop, back to the cloud
    u = seg(t, 37.05, 37.4); z = 3.2 * 31 ** (u ** 1.3)
    cam(c, rare_fn, t, KEYE[0], KEYE[1] + 2 * u, z)
    dk = cl((u - .55) / .4)                                                          # into the dark of his eye
    if dk > 0: c.set_source_rgba(.04, .05, .12, dk); c.paint()


def world(c, t):
    world0(c, t)
    kk = cl((t - 21.3) / .12) * (1 - cl((t - 23.4) / .12))
    if kk > 0: counter2(c, 540, 330, "300,000,000,000,000", "× THINNER THAN AIR", kk)
    sk = cl((t - 26.5) / .3) * (1 - cl((t - 30.0) / .25))                          # riding the light: streaks rushing past
    if sk > 0:
        c.set_line_cap(1)
        for i in range(40):
            y = (i * 211) % 1700 + 110; sp = 1400 + (i * 37) % 900; ln = 120 + (i * 53) % 260
            x = W + 300 - ((t * sp + i * 377) % (W + 700))
            c.set_source_rgba(1, .93, .7, (.18 + .25 * ((i * 7) % 3) / 2) * sk); c.set_line_width(2 + (i % 3) * 2)
            c.new_path(); c.move_to(x, y); c.line_to(x + ln, y); c.stroke()


def world0(c, t):
    ta = t - END
    if t < 1.23: hook(c, t)
    elif t < 2.0: compare(c, t)
    elif t < 4.6: edge_shot(c, t)
    elif t < 4.85: slide(c, t, edge_shot, earth_shot, cl((t - 4.6) / .25), 0, H)
    elif t < 6.0: earth_shot(c, t)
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
    elif t < 15.35: iris(c, t, blackhole, seesaw, 540, 1050, cl((t - 15.05) / .3))
    elif t < 17.55: seesaw(c, t)
    elif t < 17.8: slide(c, t, seesaw, swim, cl((t - 17.55) / .25), 0, -H)
    elif t < 19.1: swim(c, t)
    elif t < 19.8: swim(c, t, seg(t, 19.1, 19.45))
    elif t < 20.0: slide(c, t, lambda q, tt: swim(q, tt, 1.0), freezer_scene, cl((t - 19.8) / .2), W, 0)
    elif t < 21.05: freezer_scene(c, t)
    elif t < 21.25: slide(c, t, freezer_scene, thinner, cl((t - 21.05) / .2), 0, H)
    elif t < 23.22: cam(c, thinner, t, 540, lerp(960, 1000, seg(t, 21.4, 23.2)), 1 + .06 * seg(t, 21.4, 23.2))
    elif t < 23.6: iris(c, t, lambda q, tt: cam(q, thinner, tt, lerp(540, 300, ease(cl((tt - 23.22) / .38))), lerp(960, 1080, ease(cl((tt - 23.22) / .38))), 1.12 + 6 * ease(cl((tt - 23.22) / .38))), breathe, 540, 960, cl((t - 23.3) / .3))
    elif t < 24.45: breathe(c, t)
    elif t < 24.8: window_z(c, t)
    elif t < 25.15: iris(c, t, window_z, tl_a, 540, 960, cl((t - 24.8) / .35))
    elif t < 26.2: tl_a(c, t)
    elif t < 26.45: tl_a(c, t, 1 + 9 * ease(cl((t - 26.2) / .25)) ** 2)
    elif t < 30.25: clock_sun(c, t)
    elif t < 30.5: slide(c, t, clock_sun, biggest, cl((t - 30.25) / .25), -W, 0)
    elif t < 32.15: biggest(c, t)
    elif t < 34.3: cam(c, lambda q, tt: biggest(q, tt, seg(tt, 32.2, 32.5)), t, 540, lerp(960, 900, seg(t, 32.6, 34.2)), 1 + .15 * seg(t, 32.6, 34.2))
    elif t < 34.5: slide(c, t, lambda q, tt: cam(q, lambda q2, t2: biggest(q2, t2, 1.0), tt, 540, 900, 1.15), rare, cl((t - 34.3) / .2), W, 0)
    elif t < 37.05: rare(c, t)
    elif t < 37.34: remember_z(c, t)
    elif t < 37.56: iris(c, t, remember_z, lambda q, tt: hook_in(q, tt), 540, 960, cl((t - 37.34) / .22))
    else: hook_in(c, t)


def hook_in(c, t):                                                               # the cloud settles back to frame 1
    ta = t - END; zf = lerp(2.6, 1.0, ease(cl((t - 37.34) / .28)))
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
    return [(0, 4), (5, 6), (7, 11), (12, 13), (14, 18), (19, 20), (21, 22), (23, 27), (28, 32), (33, 34), (35, 37), (38, 41), (42, 44), (45, 48), (49, 52), (53, 55),
            (56, 57), (58, 61), (62, 65), (66, 67), (68, 72), (73, 77), (78, 81), (82, 85), (86, 88), (89, 92), (93, 96), (97, 101), (102, 105), (106, 108), (109, 111),
            (112, 113), (114, 114)]
CAP = build_caps()
NOCAP = [(2.7, 4.71), (10.55, 12.97), (15.15, 17.52), (21.3, 23.42)]
def caption(c, t):
    if any(a <= t < b for a, b in NOCAP): return
    if t > 36.95: return
    return karaoke(c, t, WORDS, CAP, END, y=300 if t > 36.3 else 1390, maxw=820, keys=True, edge=(1, 1, 1, .28))


BLUR_Z = [(1.8, 2.2), (26.25, 26.65), (6.05, 6.5), (9.95, 10.3), (23.3, 23.55), (24.55, 24.95), (37.2, 37.45), (30.25, 30.5)]
BLUR_H = [(7.42, 7.62), (8.38, 8.58), (19.8, 20.0), (34.3, 34.5)]; BLUR_V = [(17.55, 17.8), (21.05, 21.25), (4.6, 4.85)]
def frame(i):
    t = i / CC.FPS
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1)
    world(c, t)
    tk = (1 - cl((t - 2.5) / .22)) if t < TITLE_UNTIL else cl((t - 37.5) / .12)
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
    if TITLE_UNTIL <= t < 37.34:
        s2 = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2); caption(c2, t); s2.flush()
    return img


BOARD = [(0.6, "There's a cloud in space"), (2.9, "holding 140 trillion times more water"), (5.5, "than all of Earth's oceans."), (6.9, "Every sea,"), (8.0, "every lake,"),
         (9.6, "every drop in your tap..."), (11.9, "copied 140 trillion times."), (14.3, "It's wrapped around a giant black hole,"), (16.3, "20 billion times heavier than the Sun."),
         (18.4, "But you could never swim in it."), (19.6, "It's vapour,"), (20.6, "colder than your freezer,"), (22.4, "and 300 trillion times thinner"),
         (24.0, "than the air you're breathing."), (25.4, "And the light we see left it"), (27.0, "more than 12 billion years ago..."), (29.3, "before the Sun and Earth even existed."),
         (31.3, "So the biggest ocean ever found"), (33.3, "is a ghost from the early universe."), (35.4, "So next time someone tells you water's rare..."), (37.0, "remember."), (37.67, "(loop = frame 1)")]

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
