"""WatchLumo - You've Actually Never Swallowed a Spider in Your Sleep (post Sun 27 Dec 18:30). Daniel voice.
World: a moonlit kid's bedroom at night. Cast: Jake (asleep, real skin) + a cute cartoon spider. One take, action on every beat."""
import sys, math, os
sys.path.insert(0, "/home/claude/kit")
from stage import *
import stage
import cairocffi as cairo
from sets25 import quad, wall_text
from sets26 import stick_line
from fx import burst

DUR = 37.9
T_NOT, T_HEARD, T_8, T_FAKE, T_NOBODY, T_NEVER, T_VIB, T_YOU, T_QUAKE, T_HEART, T_CHEST, T_SNORE, T_TOA, T_MONSTER, T_AWAY, T_FAR, T_WHICH, T_ISYOU, T_WHO = \
    2.72, 4.0, 5.28, 8.88, 10.08, 12.72, 14.4, 16.88, 18.8, 19.96, 21.28, 23.64, 24.84, 26.88, 28.64, 29.44, 31.2, 34.12, 35.16
SKIN = '#F5C9A3'
JST = dict(B.JAKE, top='#2E5FA8', top_d='#244C88', skin=SKIN)            # blue pyjama top
BAR = {}

# ======================================================================= the bedroom at night
RX0, RX1, RZ, CEIL = -3.2, 3.2, 6.0, 2.8
WIN = (0.35, 1.35, 1.25, 2.2)
BX0, BX1, BZ0, BZ1, BH = -1.45, 1.25, 4.35, 5.55, 0.48       # bed (head end = left)
NX0, NX1, NZ0, NZ1, NH = -2.25, -1.6, 4.6, 5.25, 0.62         # nightstand
SH = (2.35, 3.15, 0.9, 1.75)                                   # bookshelf on the back wall (x0, x1, y0, y1)
rng = np.random.default_rng(4)
STARS = [(rng.uniform(0, 1), rng.uniform(0, 0.6), rng.uniform(0, 6.3)) for _ in range(28)]
BOOKS = [(rng.uniform(0.06, 0.12), rng.uniform(0.22, 0.32), ["#D64545", "#3F7CC4", "#F2C94C", "#3E9C5A", "#9B59B6", "#E67E22"][k % 6]) for k in range(14)]
def room_bg(c, cam, t):
    BAR['t'] = t
    poly(c, cam, [(RX0, CEIL, -1), (RX1, CEIL, -1), (RX1, CEIL, RZ), (RX0, CEIL, RZ)], hx("#2A3466"), lw=4)
    quad(c, cam, RX0, 0, RX1, CEIL, RZ, hx("#3A4A8C"), lw=5)
    poly(c, cam, [(RX0, 0, -1), (RX0, 0, RZ), (RX0, CEIL, RZ), (RX0, CEIL, -1)], hx("#33427E"), lw=5)
    poly(c, cam, [(RX1, 0, -1), (RX1, 0, RZ), (RX1, CEIL, RZ), (RX1, CEIL, -1)], hx("#33427E"), lw=5)
    poly(c, cam, [(RX0, 0, -1), (RX1, 0, -1), (RX1, 0, RZ), (RX0, 0, RZ)], hx("#6B4E3A"), lw=5)
    for k in range(-6, 7):
        a, b = cam.P((k * 0.5, 0.001, max(cam.z + 0.3, 0.2))), cam.P((k * 0.5, 0.001, RZ)); c.move_to(*a); c.line_to(*b); c.set_source_rgba(0.2, 0.12, 0.08, 0.35); c.set_line_width(3); c.stroke()
    poly(c, cam, [(-1.2, 0.002, 2.6), (2.0, 0.002, 2.6), (2.0, 0.002, 4.2), (-1.2, 0.002, 4.2)], hx("#7A4FA0"), lw=4)       # rug
    for k in range(4): poly(c, cam, [(-1.2 + k * 0.8 + 0.1, 0.003, 2.75), (-1.2 + k * 0.8 + 0.5, 0.003, 2.75), (-1.2 + k * 0.8 + 0.5, 0.003, 4.05), (-1.2 + k * 0.8 + 0.1, 0.003, 4.05)], hx("#8E63B5"), ol=False)
    quad(c, cam, RX0, 0, RX1, 0.1, RZ - 0.01, hx("#4A5AA0"), lw=3)
    # glow-in-the-dark stars on the wall
    for (u, v, ph) in STARS:
        q = cam.P((lerp(RX0 + 0.2, RX1 - 0.2, u), CEIL - 0.15 - v, RZ - 0.01)); r = cam.f * 0.035 / (RZ - cam.z); a = 0.6 + 0.3 * math.sin(t * 2 + ph)
        c.move_to(q[0], q[1] - r)
        for k in range(1, 10): ang = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45; c.line_to(q[0] + rr * math.cos(ang), q[1] + rr * math.sin(ang))
        c.close_path(); c.set_source_rgba(0.85, 1, 0.6, a); c.fill()
    # moonlit window
    x0, x1, y0, y1 = WIN; a, b = cam.P((x0, y1, RZ - 0.01)), cam.P((x1, y0, RZ - 0.01)); w_ = b[0] - a[0]
    c.save(); c.rectangle(a[0], a[1], w_, b[1] - a[1]); c.clip()
    g = cairo.LinearGradient(0, a[1], 0, b[1]); g.add_color_stop_rgb(0, *hx("#0E1640")); g.add_color_stop_rgb(1, *hx("#24346E")); c.set_source(g); c.paint()
    mp = (lerp(a[0], b[0], 0.68), lerp(a[1], b[1], 0.3)); glow(c, mp[0], mp[1], w_ * 0.45, (0.8, 0.85, 1), 0.8)
    c.arc(*mp, w_ * 0.13, 0, 6.3); c.set_source_rgb(0.97, 0.96, 0.85); c.fill()
    c.arc(mp[0] - w_ * 0.04, mp[1] - w_ * 0.03, w_ * 0.025, 0, 6.3); c.set_source_rgba(0.8, 0.8, 0.7, 0.8); c.fill()
    for k in range(5):
        rx = lerp(a[0], b[0], k / 4.0); ry = lerp(a[1], b[1], 0.78 + 0.07 * (k % 2)); c.rectangle(rx - w_ * 0.1, ry, w_ * 0.2, b[1] - ry); c.set_source_rgb(*hx("#141C40")); c.fill()
        c.rectangle(rx - w_ * 0.05, ry + w_ * 0.05, w_ * 0.04, w_ * 0.05); c.set_source_rgb(1, 0.85, 0.4); c.fill()
    c.restore(); c.rectangle(a[0], a[1], w_, b[1] - a[1]); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    m, n = cam.P(((x0 + x1) / 2, y1, RZ - 0.01)), cam.P(((x0 + x1) / 2, y0, RZ - 0.01)); c.move_to(*m); c.line_to(*n); c.set_line_width(7); c.stroke()
    for sx in (x0 - 0.36, x1 + 0.08):                                                               # curtains with folds + tie-back
        quad(c, cam, sx, y0 - 0.25, sx + 0.28, y1 + 0.18, RZ - 0.03, hx("#C0504D"), lw=4)
        for k in (0.09, 0.19):
            q1, q2 = cam.P((sx + k, y1 + 0.16, RZ - 0.035)), cam.P((sx + k + 0.01, y0 - 0.23, RZ - 0.035)); c.move_to(*q1); c.line_to(*q2)
            c.set_source_rgba(0.45, 0.1, 0.12, 0.3); c.set_line_width(max(2, cam.f * 0.018 / (RZ - cam.z))); c.stroke()
    # moonlight patch on the floor
    p1, p2, p3, p4 = cam.P((x0, y1, RZ)), cam.P((x1, y1, RZ)), cam.P((x1 + 0.5, 0.002, 3.4)), cam.P((x0 + 0.2, 0.002, 3.4))
    c.move_to(*p1); c.line_to(*p2); c.line_to(*p3); c.line_to(*p4); c.close_path(); c.set_source_rgba(0.75, 0.82, 1, 0.08); c.fill()
    # bookshelf (the spider's hiding place)
    sx0, sx1, sy0, sy1 = SH
    box(c, cam, sx0, sy0, RZ - 0.3, sx1, sy1, RZ - 0.02, "#8A6038", 4)
    for shelf in (sy0 + 0.03, sy0 + 0.45):
        x = sx0 + 0.05
        for (bw, bh, col) in BOOKS:
            if x + bw > sx1 - 0.05: break
            if shelf > sy0 + 0.1 and x > sx1 - 0.35: break
            box(c, cam, x, shelf, RZ - 0.29, x + bw, shelf + bh, RZ - 0.32 + 0.3, col, 3); x += bw + 0.005
    # poster
    quad(c, cam, -2.9, 1.2, -2.35, 1.9, RZ - 0.01, hx("#F2C94C"), lw=4)
    q = cam.P((-2.62, 1.55, RZ - 0.02)); r = cam.f * 0.14 / (RZ - cam.z); c.arc(*q, r, 0, 6.3); c.set_source_rgb(*hx("#E67E22")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()

def bed_draw(c, cam, t):
    box(c, cam, BX0, 0, BZ0, BX1, BH - 0.1, BZ1, "#6B4A33", 4)
    box(c, cam, BX0 + 0.03, BH - 0.1, BZ0 + 0.03, BX1 - 0.03, BH + 0.02, BZ1 - 0.03, "#E9E6F2", 3)
    box(c, cam, BX0 - 0.08, 0, BZ0, BX0, 1.05, BZ1, "#6B4A33", 4)                    # headboard (left end)
    box(c, cam, BX1, 0, BZ0, BX1 + 0.08, 0.7, BZ1, "#6B4A33", 4)                      # footboard
    p0 = cam.P((BX0 + 0.3, BH + 0.12, 4.95)); rr = cam.f * 0.26 / max(0.3, 4.95 - cam.z)   # pillow
    c.save(); c.translate(*p0); c.scale(rr, rr * 0.42); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def room_bg2(c, cam, t): room_bg(c, cam, t); bed_draw(c, cam, t)        # the bed is part of the set (always under Jake)
def duvet_h(t):
    h = (0.72 if t < T_WHO else 0.72 - 0.14 * ease((t - T_WHO) / 0.3)) + 0.012 * math.sin(t * 2.2)   # he shoves it down when he sits up
    if T_CHEST <= t < T_SNORE: h += 0.09 * max(0, math.sin((t - T_CHEST) * 3.6))                    # chest rising and falling, BIG
    if T_HEART <= t < T_CHEST: h += 0.025 * max(0, math.sin((t - T_HEART) * 10)) ** 4                  # thumps
    if T_YOU + 1.5 <= t < T_HEART or T_SNORE <= t < T_TOA: h += 0.02 * math.sin(t * 47)                # quaking
    return h
DX0 = -0.36                                                                                          # duvet starts at his neck
def duvet_draw(c, cam, t):
    """a soft, puffy duvet: wavy top edge, rounded corners, fold lines - not a box"""
    h = duvet_h(t); z0 = BZ0 - 0.03; xs = np.linspace(DX0, BX1 + 0.05, 24)
    prof = lambda x: h - 0.1 * max(0, 1 - (x - DX0) / 0.25) ** 2 + 0.025 * math.sin(x * 5.0) - 0.05 * max(0, (x - (BX1 - 0.25)) / 0.3)
    top_front = [cam.P((x, prof(x), z0)) for x in xs]; top_back = [cam.P((x, prof(x) - 0.03, BZ1 - 0.08)) for x in xs[::-1]]
    c.move_to(*top_front[0])
    for q in top_front[1:]: c.line_to(*q)
    for q in top_back: c.line_to(*q)
    c.close_path(); c.set_source_rgb(*hx("#5B97DE")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    bot = [cam.P((x, BH - 0.14 + 0.02 * math.sin(x * 7), z0 + 0.01)) for x in xs[::-1]]
    c.move_to(*top_front[0])
    for q in top_front[1:]: c.line_to(*q)
    for q in bot: c.line_to(*q)
    c.close_path(); c.set_source_rgb(*hx("#3F7CC4")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for k in range(4):                                                                               # soft fold lines
        x = DX0 + 0.35 + k * 0.42; a, b = cam.P((x, prof(x) - 0.01, z0 - 0.001)), cam.P((x + 0.06, BH - 0.1, z0 - 0.001))
        c.move_to(*a); c.curve_to(a[0] + 10, (a[1] + b[1]) / 2, b[0] - 10, (a[1] + b[1]) / 2, *b); c.set_source_rgba(0, 0, 0.2, 0.25); c.set_line_width(4); c.stroke()
    for k in range(5):                                                                               # little moons + dots print
        x = DX0 + 0.25 + k * 0.33; q = cam.P((x, lerp(BH - 0.1, prof(x) - 0.03, 0.5), z0 - 0.005)); r = cam.f * 0.035 / (z0 - cam.z)
        if k % 2: c.arc(*q, r, 0.6, 5.7); c.set_source_rgba(1, 0.95, 0.6, 0.9); c.set_line_width(max(2, r * 0.6)); c.stroke()
        else: c.arc(*q, r * 0.45, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    BAR['duvet_h'] = h
DUVET = Thing('duvet', DX0, BZ0 - 0.05, BX1, BZ0 - 0.03, duvet_draw, 0, 0.85); DUVET.solid = False; DUVET.see_through = True
def stand_draw(c, cam, t):
    box(c, cam, NX0, 0, NZ0, NX1, NH, NZ1, "#8A6038", 4)
    box(c, cam, NX0 + 0.05, 0.3, NZ0 - 0.005, NX1 - 0.05, 0.5, NZ0, "#A87A4E", 3)
    # night light (warm)
    lp = cam.P((NX0 + 0.15, NH + 0.12, NZ0 + 0.3)); s = cam.f / (NZ0 + 0.3 - cam.z)
    glow(c, lp[0], lp[1], 0.4 * s, (1, 0.8, 0.45), 0.55)
    c.arc(*lp, 0.08 * s, 0, 6.3); c.set_source_rgb(1, 0.85, 0.5); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    box(c, cam, NX0 + 0.1, NH, NZ0 + 0.25, NX0 + 0.2, NH + 0.05, NZ0 + 0.35, "#E9E6F2", 2)
    # open book (the "search for the source" prop)
    box(c, cam, NX1 - 0.42, NH, NZ0 + 0.15, NX1 - 0.06, NH + 0.03, NZ0 + 0.42, "#F7F3E8", 3)
STAND = Thing('nightstand', NX0, NZ0, NX1, NZ1, stand_draw, 0, NH + 0.3)

# ------------------------------------------------------------------ Jake: asleep (mouth open), then sits up for the question
JX, JZ = 0.42, 4.95
def jake_y(t):
    if t < T_WHO - 0.05: return BH + 0.12          # head up on the pillow
    return BH + 0.03
def jposes(t, moving, facing):
    if t < T_WHO - 0.05:
        return dict(pose('idle', t), facing=0, arms=((0, 0), (0, 0)), exp='idle', blink=True, look=(0, 0), rot=-math.pi / 2)
    u = ease((t - T_WHO + 0.05) / 0.3)
    return dict(pose('sit', t), facing=0, bob=150, arms=((40, 60), (40, 60)), exp='worried', look=((-1 if (t - T_WHO) % 1.4 < 0.7 else 1) if t > T_WHO + 0.6 else 0, 0), rot=-1.3 * (1 - u), tilt=-6 * u)
JAKE = Actor('Jake', JST, [(0, JX, JZ), (DUR + 1, JX, JZ)], poses=jposes, hero=True, step=None)
JAKE.yoff = jake_y

# ------------------------------------------------------------------ the spider (cute, drawn in the world, always facing us)
def spider_path(t):
    """world position (x, y, z) of the spider + its mood"""
    hx_, hy_ = (JX - 1.0, BH + 0.3)
    if t < T_NOT: return (hx_ + 0.12, BH + 0.95 - 0.38 * ease(t / T_NOT) + 0.02 * math.sin(t * 5), JZ - 0.25), 'curious', None   # lowers itself toward his mouth...
    if t < T_NOBODY - 0.6: return (hx_ + 0.12, BH + 0.57 + 0.22 * ease((t - T_NOT) / 0.35) + 0.04 * math.sin(t * 2.2), JZ - 0.25), 'happy', None   # ...NOPE, zips back up
    if t < T_NOBODY: u = ease((t - T_NOBODY + 0.6) / 0.6); return (lerp(hx_ + 0.05, NX1 - 0.25, u), lerp(BH + 0.95, NH + 0.08, u) + 0.25 * math.sin(math.pi * u), lerp(JZ - 0.25, NZ0 + 0.28, u)), 'happy', None
    if t < T_NEVER - 0.3: return (NX1 - 0.25 + 0.06 * math.sin(t * 3), NH + 0.08, NZ0 + 0.28), 'curious', 'glass'      # searching the book
    if t < T_NEVER + 0.5: u = ease((t - T_NEVER + 0.3) / 0.8); return (lerp(NX1 - 0.25, -0.1, u), lerp(NH + 0.08, duvet_h(t) - 0.04, u) + 0.2 * math.sin(math.pi * u), lerp(NZ0 + 0.28, 4.5, u)), 'happy', None
    if t < T_AWAY:                                                                                    # on the duvet: feels everything
        shake = 0.0
        if T_YOU + 1.5 <= t < T_HEART or T_SNORE <= t < T_TOA: shake = 0.012 * math.sin(t * 53)
        mood = 'happy' if t < T_YOU else 'scared'
        return (-0.1 + shake, duvet_h(t) - 0.04, 4.5), mood, None
    if t < T_WHICH - 0.2:                                                                             # RUNS: off the bed, across the floor, up to the shelf
        u = (t - T_AWAY) / (T_WHICH - 0.2 - T_AWAY)
        pts = [(-0.1, duvet_h(t) - 0.04, 4.5), (1.3, 0.75, 4.3), (1.6, 0.03, 4.2), (2.5, 0.03, 4.8), (2.75, SH[2] + 0.48, RZ - 0.33)]
        seg = min(3, int(u * 4)); f = u * 4 - seg; a, b = pts[seg], pts[seg + 1]
        y = lerp(a[1], b[1], f) + (0.18 * math.sin(math.pi * f) if seg == 0 else 0)
        return (lerp(a[0], b[0], f), y, lerp(a[2], b[2], f)), 'scared', None
    return (2.78, SH[2] + 0.48, RZ - 0.33), ('scared' if t < T_WHO else 'happy'), 'sign'
def draw_spider(c, cam, t):
    (x, y, z), mood, held = spider_path(t)
    if z - cam.z < 0.3: return
    p = cam.P((x, y, z)); s = cam.f * 0.075 / (z - cam.z)                                             # body radius (cartoon-big)
    BAR['spider'] = p; BAR['spider_s'] = s
    if t < T_NOBODY - 0.6:                                                                            # silk thread to the ceiling
        top = cam.P((x, CEIL, z)); c.move_to(p[0], p[1] - s); c.line_to(*top); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(2.5); c.stroke()
    running = T_AWAY <= t < T_WHICH - 0.2 or (T_NOBODY - 0.6 <= t < T_NOBODY) or (T_NEVER - 0.3 <= t < T_NEVER + 0.5)
    spider_glyph(c, p[0], p[1], s, t, mood, held, running)
def spider_glyph(c, px, py, s, t, mood, held, running):
    ph = t * (28 if running else 3)
    shiver = (2.5 * math.sin(t * 60) * s / 40) if mood == 'scared' else 0
    c.save(); c.translate(px + shiver, py)
    for side in (-1, 1):                                                                              # 8 legs
        for k in range(4):
            a0 = math.radians(-35 + k * 24); sw = math.sin(ph + k * 1.6 + (0 if side > 0 else math.pi)) * (0.35 if running else 0.08)
            kx = side * s * (1.0 + 0.55 * math.cos(a0 + sw)); ky = -s * (0.25 + 0.6 * math.sin(a0 + sw)) * (1 if k < 2 else -0.6) - s * 0.2
            fx = side * s * (1.55 + 0.35 * k * 0.2); fy = s * (0.75 + 0.1 * k) + (0.25 * s * math.sin(ph + k) if running else 0)
            c.move_to(side * s * 0.6, -s * 0.1 + k * s * 0.12); c.line_to(kx, ky); c.line_to(fx, fy)
            c.set_source_rgb(*INK); c.set_line_width(max(3, s * 0.2)); c.set_line_cap(1); c.set_line_join(1); c.stroke_preserve()
            c.set_source_rgb(*hx("#5A4038")); c.set_line_width(max(1.5, s * 0.1)); c.stroke()
    c.arc(0, s * 0.15, s * 1.0, 0, 6.3); c.set_source_rgb(*hx("#4A332C")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(3, s * 0.12)); c.stroke()
    c.arc(0, s * 0.35, s * 0.55, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.08); c.fill()
    look = (0, 0)
    for ex in (-1, 1):                                                                               # big cute eyes
        er = s * 0.34 * (1.25 if mood == 'scared' else 1.0)
        c.arc(ex * s * 0.38, -s * 0.15, er, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(2, s * 0.07)); c.stroke()
        pr = er * (0.3 if mood == 'scared' else 0.5); c.arc(ex * s * 0.38 + look[0] * er * 0.3, -s * 0.12, pr, 0, 6.3); c.set_source_rgb(*INK); c.fill()
        c.arc(ex * s * 0.38 - pr * 0.3, -s * 0.12 - pr * 0.4, pr * 0.35, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_line_width(max(2, s * 0.08)); c.set_source_rgb(1, 1, 1)
    if mood == 'scared': c.arc(0, s * 0.45, s * 0.16, 0, 6.3); c.set_source_rgb(0.15, 0.05, 0.05); c.fill()
    elif mood == 'curious': c.move_to(-s * 0.15, s * 0.45); c.line_to(s * 0.15, s * 0.42); c.set_source_rgb(1, 1, 1); c.stroke()
    else: c.arc(0, s * 0.3, s * 0.22, 0.3, math.pi - 0.3); c.stroke()
    if held == 'glass':                                                                              # magnifying glass
        c.move_to(s * 1.1, s * 0.4); c.line_to(s * 1.9, s * 1.3); c.set_source_rgb(*INK); c.set_line_width(s * 0.25); c.stroke()
        c.arc(s * 1.0, s * 0.25, s * 0.55, 0, 6.3); c.set_source_rgba(0.8, 0.95, 1, 0.5); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(s * 0.15); c.stroke()
    if held == 'sign':                                                                               # "TOO SCARY" sign on a stick
        c.move_to(s * 1.2, s * 0.2); c.line_to(s * 1.2, -s * 2.2); c.set_source_rgb(*hx("#8A6038")); c.set_line_width(s * 0.18); c.stroke()
        c.rectangle(-s * 0.4, -s * 4.3, s * 3.4, s * 2.1); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(s * 0.12); c.stroke()
        c.select_font_face("Poppins", 0, 1); c.set_font_size(s * 0.78)
        for j, w in enumerate(("TOO", "SCARY")): e = c.text_extents(w); c.move_to(s * 1.3 - e[4] / 2, -s * 3.4 + j * s * 0.9); c.set_source_rgb(0.85, 0.15, 0.15); c.show_text(w)
    c.restore()

# ------------------------------------------------------------------ overlay: Zs, imagination, FAKE stamp, vibrations, heart, labels
def ring(c, x, y, rx, a, col=(1, 1, 1)):
    c.save(); c.translate(x, y); c.scale(rx, rx * 0.3); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*col, a); c.set_line_width(4); c.stroke()
def overlay(c, cam, t, sc_):
    a = JAKE
    if hasattr(a, '_head'):
        hx_, hy_ = a._head; s = a._sc
        BAR['head_s'] = (hx_, hy_, s)
        # head position in the world (for the spider): invert along the pillow line
        d = JZ - cam.z; BAR['head_w'] = (cam.x + (hx_ - W / 2) * d / cam.f, BH + 0.25)
        if t < T_WHO - 0.1:                                                                          # Zs (bigger and shakier while snoring)
            big = 1.8 if T_SNORE <= t < T_TOA else 1.0
            for j in range(3):
                u = ((t * 0.55) + j / 3) % 1
                outline_text(c, "Z", hx_ + (40 + 110 * u) * s, hy_ - (80 + 170 * u) * s, (34 + 34 * u) * s * big, "#ffffff", 6)
    if T_HEARD <= t < T_FAKE + 0.6:                                                                  # the rumour: 8 ghost spiders queueing for his mouth
        k = min(1, (t - T_HEARD) / 0.3); fade = 1 - max(0, (t - T_FAKE - 0.2) / 0.4)
        if hasattr(a, '_head'):
            hx_, hy_ = a._head[0], a._head[1]; s = a._sc
            n = int(min(8, max(0, (t - T_8) / 0.32 + 1))) if t >= T_8 else 0
            for i in range(8):
                row, col = divmod(i, 4); x = W * (0.2 + 0.2 * col) + 18 * math.sin(t * 3 + i); y = H * (0.23 + 0.12 * row) + 12 * math.sin(t * 4 + i * 2)
                c.save(); c.translate(x, y); c.set_line_width(4)
                c.arc(0, 0, 46, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.25 * k * fade); c.fill_preserve(); c.set_dash([8, 6]); c.set_source_rgba(1, 1, 1, 0.9 * k * fade); c.stroke(); c.set_dash([])
                for side in (-1, 1):
                    for j in range(4): c.move_to(side * 42, -18 + j * 13); c.line_to(side * 88, -42 + j * 28); c.stroke()
                if i < n: outline_text(c, str(i + 1), 0, -78, 70, "#ffd23f", 6)
                c.restore()
            c.move_to(W * 0.2, H * 0.35 + 50); c.line_to(hx_ + 30 * s, hy_ - 40 * s); c.set_dash([14, 10]); c.set_source_rgba(1, 1, 1, 0.7 * k * fade); c.set_line_width(5); c.stroke(); c.set_dash([])
    if T_FAKE <= t < T_NOBODY - 0.35:                                                                 # FAKE stamp slams down
        u = min(1, (t - T_FAKE) / 0.16); sc = lerp(2.4, 1.0, ease(u)); a2 = min(1, (T_NOBODY + 0.2 - t) / 0.3)
        c.save(); c.translate(W / 2, H * 0.36); c.rotate(-0.18); c.scale(sc, sc)
        c.rectangle(-260, -95, 520, 190); c.set_source_rgba(0.85, 0.1, 0.1, 0.9 * a2); c.set_line_width(18); c.stroke()
        c.select_font_face("Poppins", 0, 1); c.set_font_size(150); e = c.text_extents("FAKE"); c.move_to(-e[4] / 2, 55); c.set_source_rgba(0.85, 0.1, 0.1, a2); c.show_text("FAKE")
        c.restore()
        if u < 1: burst(c, W / 2, H * 0.36, u, r=260, col="#ff4d4d")
    if T_NOBODY + 0.3 <= t < T_NEVER - 0.3 and 'spider' in BAR:                                      # question marks over the book
        p = BAR['spider']; s = BAR['spider_s']
        for j in range(3):
            u = ((t * 0.8) + j / 3) % 1; outline_text(c, "?", p[0] + (j - 1) * s * 2.2, p[1] - s * (2.2 + 2.5 * u), s * 1.6 * (0.7 + 0.5 * u), "#ffd23f", 7)
    if T_VIB <= t < T_AWAY and 'spider' in BAR:                                                      # vibration rings through the duvet to the spider
        p = BAR['spider']; s = BAR['spider_s']
        strong = 1.0 if t < T_YOU else 2.0
        for j in range(4):
            u = ((t * (1.2 if t < T_YOU else 2.4)) + j / 4) % 1
            ring(c, p[0], p[1] + s * 0.9, s * (1.5 + 8 * u) * strong, 0.85 * (1 - u))
    if T_HEART <= t < T_CHEST + 0.3 and hasattr(a, '_feet'):                                         # the heartbeat
        fx, fy = a._feet; s = a._sc; hx_, hy_ = a._head
        q = cam.P((DX0 + 0.35, duvet_h(t) + 0.12, BZ0 - 0.05)); cx, cy = q[0], q[1] + 80 * s
        beat = max(0, math.sin((t - T_HEART) * 10)) ** 4; R = (70 + 40 * beat) * s
        c.save(); c.translate(cx, cy - 210 * s); c.scale(R / 50, R / 50)
        c.move_to(0, 20); c.curve_to(-60, -20, -30, -70, 0, -40); c.curve_to(30, -70, 60, -20, 0, 20); c.close_path()
        c.set_source_rgb(0.9, 0.2, 0.25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
        if beat > 0.5: outline_text(c, "THUMP", min(W - 260, max(260, cx + 200)), cy - 330 * s, 100, "#ffffff", 9)
    if T_SNORE <= t < T_TOA and hasattr(a, '_head'):                                                 # the snore blast
        hx_, hy_ = a._head; s = a._sc; u = (t - T_SNORE) % 0.6 / 0.6
        for j in range(5):
            y = hy_ + (j - 2) * 40 * s; c.move_to(hx_ + 80 * s, y); c.line_to(hx_ + (200 + 500 * u) * s, y + (j - 2) * 30 * s * u)
            c.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); c.set_line_width(6); c.stroke()
    if T_POV0 <= t < T_POV1: monster_pov(c, t)
    # ---------------- labels (few, key words only)
    if t < T_HEARD: label(c, "8 SPIDERS A YEAR?", t, -1, "#ffd23f", size=96); outline_text(c, "IN YOUR SLEEP", W / 2, 390, 60, "#ffffff", 8)
    if T_NOBODY + 0.1 <= t < T_NEVER: label(c, "SOURCE: NOBODY KNOWS", t, T_NOBODY + 0.1, "#ffffff", size=70)
    if T_VIB <= t < T_YOU: label(c, "SPIDERS FEEL VIBRATIONS", t, T_VIB, "#ffd23f", size=66)
    if T_QUAKE - 0.2 <= t < T_HEART: label(c, "YOU = EARTHQUAKE", t, T_QUAKE - 0.2, "#ff6b3d", size=86)
    if T_MONSTER - 0.1 <= t < T_AWAY: label(c, "GIANT BREATHING MONSTER", t, T_MONSTER - 0.1, "#ffffff", size=64)
    if T_WHICH <= t < T_ISYOU: label(c, "THE SCARIEST THING HERE?", t, T_WHICH, "#ffffff", size=68)
    if T_ISYOU <= t < T_WHO: label(c, "...IS YOU", t, T_ISYOU, "#ffd23f", size=110)
    if t >= T_WHO: label(c, "WHO TOLD YOU?", t, T_WHO, "#ffd23f", size=100)
def foreground(c, cam, t): draw_spider(c, cam, t)

T_POV0, T_POV1 = T_TOA + 0.25, T_AWAY - 0.05
def monster_pov(c, t):
    u = t - T_POV0; br = math.sin((t - T_POV0) * 2.4)            # slow giant breathing
    zoom = 1.0 + 0.025 * u + (0.06 * ease(min(1, (t - T_MONSTER) / 0.25)) if t >= T_MONSTER else 0)
    c.save(); c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-W / 2, -H / 2)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx("#0A0F2C")); g.add_color_stop_rgb(1, *hx("#1C2758")); c.set_source(g); c.paint()
    # the giant sleeping face looming over the duvet
    fx_, fy_, R = W * 0.5, H * (0.30 - 0.01 * br), W * 0.5 * (1 + 0.025 * br)
    glow(c, fx_, fy_, R * 1.5, (0.7, 0.78, 1), 0.3)
    c.arc(fx_ - R * 0.98, fy_ + R * 0.05, R * 0.2, 0, 6.3); c.arc(fx_ + R * 0.98, fy_ + R * 0.05, R * 0.2, 0, 6.3)   # ears
    c.set_source_rgb(*hx("#E8B48C")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    c.arc(fx_, fy_, R, 0, 6.3); c.set_source_rgb(*hx("#F0BD93")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    c.save(); c.arc(fx_, fy_, R, 0, 6.3); c.clip()
    c.arc(fx_, fy_ - R * 1.15, R * 0.75, 0, 6.3); c.set_source_rgb(*hx("#6B3E22")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()   # hair
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(16); c.set_line_cap(1)
    for ex in (-1, 1):
        c.arc(fx_ + ex * R * 0.36, fy_ - R * 0.02, R * 0.15, 0.25, math.pi - 0.25); c.stroke()             # closed eyes
        c.move_to(fx_ + ex * R * 0.5, fy_ - R * 0.3); c.line_to(fx_ + ex * R * 0.22, fy_ - R * 0.27); c.stroke()  # brows
        c.arc(fx_ + ex * R * 0.55, fy_ + R * 0.25, R * 0.11, 0, 6.3); c.set_source_rgba(0.95, 0.5, 0.5, 0.45); c.fill(); c.set_source_rgb(*INK)
    c.arc(fx_, fy_ + R * 0.16, R * 0.06, 0.3, math.pi - 0.3); c.set_line_width(10); c.stroke()            # nose
    c.arc(fx_, fy_, R, 0, 6.3); c.set_source_rgba(0.08, 0.1, 0.35, 0.22); c.fill(); c.set_source_rgb(*INK)   # moonlit night tint
    mo = R * (0.09 + 0.05 * max(0, br))                                                                # snoring mouth
    c.save(); c.translate(fx_, fy_ + R * 0.5); c.scale(1, 1.25); c.arc(0, 0, mo, 0, 6.3); c.restore()
    c.set_source_rgb(*hx("#5A1E1E")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    for j in range(4):                                                                                # breath gusts down at the spider
        v = ((t * 1.1) + j / 4) % 1; x0 = fx_ + (j - 1.5) * 90 + v * 200; y0 = fy_ + R * 0.68 + v * H * 0.22
        c.move_to(x0, y0); c.curve_to(x0 + 50, y0 + 30, x0 + 20, y0 + 70, x0 + 70, y0 + 110); c.set_source_rgba(1, 1, 1, 0.55 * (1 - v)); c.set_line_width(8); c.stroke()
    for j in range(3):
        v = ((t * 0.5) + j / 3) % 1; outline_text(c, "Z", fx_ + R * 0.62 + v * 110, fy_ - R * 0.05 - v * 110, 70 + 50 * v, "#ffffff", 10)
    # the duvet the spider stands on (heaves with the breath)
    hy = H * (0.80 - 0.03 * br)
    c.move_to(0, H); c.line_to(0, hy + 40)
    for k in range(9): c.curve_to(W * (k + 0.3) / 8, hy + 40 - 50 * math.sin(k * 1.3), W * (k + 0.7) / 8, hy + 20, W * (k + 1) / 8, hy + 30 * math.sin(k * 2.1))
    c.line_to(W, H); c.close_path(); c.set_source_rgb(*hx("#3F86D8")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    c.restore()
    # the tiny terrified spider (not zoomed: stays the same size, shaking with every breath)
    sp_s = 115; sx_ = W * 0.74 + 8 * math.sin(t * 61); sy_ = hy - 0.9 * sp_s + 6 * math.sin(t * 47)
    spider_glyph(c, sx_, sy_, sp_s, t, 'scared', None, False)
    if t >= T_MONSTER - 0.05:
        for j in range(3): ring(c, sx_, sy_ + sp_s * 0.9, sp_s * (1.4 + 3 * (((t * 2.2) + j / 3) % 1)), 0.7 * (1 - (((t * 2.2) + j / 3) % 1)))
    a = min(1, (t - T_POV0) / 0.18)                                                                   # iris in
    if a < 1:
        c.save(); c.rectangle(0, 0, W, H); c.new_sub_path(); c.arc_negative(W * 0.74, H * 0.75, 2200 * a + 1, 6.3, 0)
        c.set_source_rgb(*hx("#0A0F2C")); c.fill(); c.restore()
    if t > T_POV1 - 0.15: c.set_source_rgba(0.04, 0.06, 0.17, (t - T_POV1 + 0.15) / 0.15); c.paint()

def roll(t):
    if T_YOU + 1.5 <= t < T_HEART or T_SNORE <= t < T_TOA: return 0.012 * math.sin(t * 45)
    if T_HEART <= t < T_CHEST: return 0.01 * max(0, math.sin((t - T_HEART) * 10)) ** 4
    return 0.0

def SP(t): return spider_path(t)[0]
CAM = FollowCam(JAKE, frac=0.30, sx=0.5, eye=0.9, f=1100, stiff=4.0, cues=[
    (0, {'at': (JX - 0.75, JZ, 0.55), 'frac': 0.4, 'eye': 0.55, 'k': 8.0}),
    (0.1, {'at': (JX - 0.9, JZ, 0.6), 'frac': 0.52, 'eye': 0.5, 'k': 0.9}),                                    # frame 1: Jake asleep + spider dangling
    (T_NOT - 0.2, {'at': (JX - 0.95, JZ, 0.65), 'frac': 0.58, 'eye': 0.45, 'k': 3.0}),                          # push in
    (T_HEARD, {'at': (JX - 0.4, JZ, 0.65), 'frac': 0.36, 'eye': 0.7, 'k': 4.0}),                                # pull back for the rumour queue
    (T_NOBODY - 0.5, {'at': lambda t: (SP(t)[0], SP(t)[2], SP(t)[1]), 'frac': 0.55, 'eye': 0.25, 'k': 6.0}),   # follow the spider to the book
    (T_NEVER - 0.45, {'at': (-1.0, 4.6, 0.75), 'frac': 0.34, 'eye': 0.6, 'k': 8.0}),
    (T_VIB, {'at': lambda t: (SP(t)[0], SP(t)[2], SP(t)[1] - 0.05), 'frac': 0.75, 'eye': 0.2, 'k': 5.0}),       # close-up: spider on the duvet
    (T_YOU, {'at': lambda t: (SP(t)[0] - 0.28, SP(t)[2] + 0.15, SP(t)[1]), 'frac': 0.6, 'eye': 0.12, 'k': 4.0}),   # spider-level: the giant in the bed
    (T_HEART - 0.1, {'at': (DX0 + 0.4, BZ0 + 0.1, 0.8), 'frac': 0.5, 'eye': 0.9, 'k': 8.0}),                 # heartbeat close-up                          # heartbeat
    (T_CHEST - 0.1, {'at': (-0.2, 4.6, 0.85), 'frac': 0.7, 'eye': 0.05, 'k': 7.0}),
    (T_CHEST + 1.15, {'at': (JX - 0.4, JZ, 0.6), 'frac': 0.34, 'eye': 1.6, 'k': 6.0}),                            # chest heaving, spider surfing it
    (T_SNORE - 0.1, {'at': (JX - 1.15, JZ, 0.75), 'frac': 0.75, 'eye': 0.4, 'k': 8.0}),                         # snore blast
    (T_TOA - 0.1, {'at': lambda t: (SP(t)[0] - 0.35, SP(t)[2] + 0.1, SP(t)[1] + 0.12), 'frac': 0.5, 'eye': 0.1, 'k': 5.0}),  # spider's eye view of the monster
    (T_AWAY - 0.1, {'at': lambda t: (SP(t)[0], SP(t)[2], max(0.2, SP(t)[1] - 0.05)), 'frac': 0.6, 'eye': 0.25, 'k': 6.0}),   # chase the runaway
    (T_WHICH - 0.1, {'at': (2.75, RZ - 0.35, SH[2] + 0.55), 'frac': 0.95, 'eye': 0.2, 'k': 5.0}),                # peeking from the bookshelf
    (T_ISYOU - 0.45, {'at': (JX - 1.15, JZ, 0.6), 'frac': 0.55, 'eye': 0.45, 'k': 10.0}),                         # whip back to Jake
    (T_WHO - 0.2, {'at': (JX, JZ, 0.7), 'frac': 0.46, 'eye': 0.9, 'k': 6.0}),
    (T_WHO + 1.0, {'at': (JX, JZ, 0.8), 'frac': 0.62, 'eye': 0.85, 'k': 1.2})])                          # he sits up: who told you?

# ------------------------------------------------------------------ sound: REAL recordings only, quiet
def tap(): return snd('orange hit soft 1', 0, 0.25)
def heartbeat():
    n = int(2.2 * SR); out = np.zeros(n, np.float32); th = snd('punch soft thud 1', 0, 0.25)
    for k in range(3):
        for dt in (0.0, 0.18):
            i = int((k * 0.63 + 0.16 + dt) * SR); j = min(n, i + len(th)); out[i:j] += th[:j - i] * (0.9 if dt == 0 else 0.6)
    return out
EV = [(0.0, 'clothes ruffle 1', 0.18), (T_NOT, tap, 0.18), (T_HEARD, 'woosh 2', 0.2), (T_8, ('plastic scamper 1', 0, 2.4), 0.18),
      (T_FAKE, 'punch soft thud 2', 0.6), (T_FAKE + 0.02, 'wood hit 1', 0.35), (T_NOBODY - 0.6, ('plastic scamper 2', 0, 0.6), 0.2), (T_NOBODY + 0.1, ('book handled 1', 0, 1.2), 0.3),
      (T_NEVER - 0.3, ('plastic scamper 2', 0, 0.7), 0.2), (T_VIB, ('plastic scamper 2', 0, 0.5), 0.12), (T_VIB, tap, 0.15), (T_VIB + 0.9, tap, 0.12), (T_VIB + 1.7, tap, 0.12), (T_YOU, ('plastic scamper 2', 0, 0.4), 0.15), (T_TOA + 0.25, 'woosh 2', 0.22),
      (T_QUAKE - 0.3, ('rock 1 low', 0, 0.85), 0.25), (T_QUAKE + 0.4, ('rock 5 low', 0, 0.78), 0.22), (T_QUAKE - 0.2, tap, 0.15),
      (T_HEART, heartbeat, 0.3), (T_CHEST, ('clothes ruffle 2', 0, 2.0), 0.35), (T_SNORE, ('rock 1 low', 0, 0.85), 0.35), (T_SNORE + 0.5, ('rock 5 low', 0, 0.78), 0.4),
      (T_MONSTER, tap, 0.15), (T_AWAY, ('plastic scamper 1', 0, 2.5), 0.3), (T_WHICH, ('book handled 1', 0, 1.0), 0.3), (T_WHICH, tap, 0.15),
      (T_ISYOU - 0.15, 'woosh 1', 0.25), (T_ISYOU, tap, 0.2), (T_WHO - 0.1, 'clothes ruffle 1', 0.3), (T_WHO, tap, 0.18)]
SCENE = Scene(room_bg2, [DUVET, STAND], [JAKE], CAM, overlay=overlay, foreground=foreground, sfx_events=EV, name='spider')
SCENE.roll = roll

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/spider_fx.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/spider_sheet.png', every=float(sys.argv[2]) if len(sys.argv) > 2 else 0.5, cols=10); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    only = None
    if os.environ.get('ONLY'): a_, b_ = os.environ['ONLY'].split(','); only = [(float(a_), float(b_))]
    render(SCENE, DUR, out, force=True, only=only)
