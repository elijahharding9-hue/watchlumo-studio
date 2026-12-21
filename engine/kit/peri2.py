"""WatchLumo - perihelion REBUILD (21 Dec 2026). vidIQ script, Daniel voice (same audio as v1).
Every beat has an action; only real recorded sounds; no static stretches; nothing crosses faces.
Worlds: winter bedroom (window + calendar + desk)  ->  space  ->  bedroom desk demo  ->  Australian beach  -> split  -> bedroom."""
import sys, math, os
sys.path.insert(0, "/home/claude/kit")
from stage import *
import stage
import cairocffi as cairo
from sets25 import quad, wall_text
from sets26 import stick_line
from fx import burst

DUR = 43.3
T_SUN, T_JULYB, T_JUMP, T_J2, T_J3, T_PERI, T_SPACE, T_147, T_JULY, T_FAST, T_303, T_29 = 1.7, 3.4, 4.8, 5.3, 5.9, 7.28, 8.95, 11.68, 14.72, 17.1, 19.0, 21.6
T_TILT0, T_TILT, T_BACK, T_LEAN, T_LOW, T_THIN, T_SPIN, T_BEACH, T_AUS, T_SPLIT, T_SAMESUN, T_SAMEDAY, T_END, T_STILL = \
    22.88, 25.1, 25.95, 26.16, 28.16, 29.7, 31.4, 32.45, 33.9, 35.5, 36.5, 37.45, 38.45, 41.1
SKIN = '#F5C9A3'
RED, YEL, GRN = '#C8342F', '#F2C94C', '#3E9C5A'
JST = dict(B.JAKE, top=RED, top_d='#9E2622', skin=SKIN, layers=[GRN, YEL], bw=1.24)
BAR = {}

def jumpers(t):
    """how many jumpers he has on (the video opens with one; two more go on during 'still in three jumpers')"""
    return 1 if t < T_J2 + 0.15 else (2 if t < T_J3 + 0.15 else 3)
def set_layers(t):
    n = jumpers(t); tops = [GRN, YEL, RED][:n]
    JST['top'] = tops[-1]; JST['top_d'] = {GRN: '#2E7A45', YEL: '#C9A43A', RED: '#9E2622'}[tops[-1]]; JST['layers'] = tops[:-1]
    pop = 0.0
    for tj in (T_J2 + 0.15, T_J3 + 0.15):
        if tj <= t < tj + 0.25: pop = math.sin((t - tj) / 0.25 * math.pi) * 0.08
    JST['bw'] = 1.0 + 0.12 * (n - 1) + pop

# ======================================================================= WORLD 1: winter bedroom
RX0, RX1, RZ, CEIL = -3.4, 3.4, 6.0, 3.0
WIN = (-0.8, 0.8, 1.35, 2.55)
CAL = (-1.95, -1.15, 1.25, 2.25)            # calendar on the back wall (x0, x1, y0, y1)
rng = np.random.default_rng(11)
SNOW = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.5, 1.4)) for _ in range(80)]
def room_bg(c, cam, t):
    BAR['t'] = t; set_layers(t)
    poly(c, cam, [(RX0, CEIL, -1), (RX1, CEIL, -1), (RX1, CEIL, RZ), (RX0, CEIL, RZ)], hx("#DCE3EE"), lw=4)       # ceiling
    quad(c, cam, RX0, 0, RX1, CEIL, RZ, hx("#8FA8C9"), lw=5)
    poly(c, cam, [(RX0, 0, -1), (RX0, 0, RZ), (RX0, CEIL, RZ), (RX0, CEIL, -1)], hx("#7C95B8"), lw=5)
    poly(c, cam, [(RX1, 0, -1), (RX1, 0, RZ), (RX1, CEIL, RZ), (RX1, CEIL, -1)], hx("#7891B4"), lw=5)
    poly(c, cam, [(RX0, 0, -1), (RX1, 0, -1), (RX1, 0, RZ), (RX0, 0, RZ)], hx("#9C7650"), lw=5)
    for k in range(-7, 8):
        a, b = cam.P((k * 0.5, 0.001, max(cam.z + 0.3, 0.2))), cam.P((k * 0.5, 0.001, RZ)); c.move_to(*a); c.line_to(*b); c.set_source_rgba(0.35, 0.22, 0.12, 0.35); c.set_line_width(3); c.stroke()
    poly(c, cam, [(-1.6, 0.002, 3.4), (1.2, 0.002, 3.4), (1.2, 0.002, 5.2), (-1.6, 0.002, 5.2)], hx("#3F8F86"), lw=4)
    quad(c, cam, RX0, 0, RX1, 0.12, RZ - 0.01, hx("#EDEFF4"), lw=3)
    lamp = cam.P((0, CEIL - 0.02, 3.5)); c.save(); c.translate(*lamp); c.scale(cam.f * 0.25 / max(0.4, 3.5 - cam.z), cam.f * 0.06 / max(0.4, 3.5 - cam.z))
    c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#FFF4D6")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # window: the huge low winter sun, snow falling, snowy roofs
    x0, x1, y0, y1 = WIN; a, b = cam.P((x0, y1, RZ - 0.01)), cam.P((x1, y0, RZ - 0.01)); w_ = b[0] - a[0]
    c.save(); c.rectangle(a[0], a[1], w_, b[1] - a[1]); c.clip()
    g = cairo.LinearGradient(0, a[1], 0, b[1]); g.add_color_stop_rgb(0, *hx("#8CC0EE")); g.add_color_stop_rgb(1, *hx("#F9E3B4")); c.set_source(g); c.paint()
    sp = (lerp(a[0], b[0], 0.6), lerp(a[1], b[1], 0.58)); BAR['sun'] = sp
    glow(c, sp[0], sp[1], w_ * 0.6, (1, 0.88, 0.5), 0.95); glow(c, sp[0], sp[1], w_ * 0.4, (1, 0.9, 0.6), 0.7); c.arc(*sp, w_ * 0.2, 0, 6.3); c.set_source_rgb(1, 0.8, 0.25); c.fill_preserve(); c.set_source_rgb(0.95, 0.55, 0.1); c.set_line_width(max(3, w_ * 0.012)); c.stroke()
    for k in range(6):
        rx = lerp(a[0], b[0], k / 5.0); ry = lerp(a[1], b[1], 0.8 + 0.06 * (k % 2))
        c.rectangle(rx - w_ * 0.1, ry, w_ * 0.19, b[1] - ry); c.set_source_rgb(*hx("#6D7F9E")); c.fill()
        c.rectangle(rx - w_ * 0.11, ry - w_ * 0.03, w_ * 0.21, w_ * 0.04); c.set_source_rgb(1, 1, 1); c.fill()
    for (sx, sy, s_) in SNOW:
        x = lerp(a[0], b[0], (sx + 0.04 * math.sin(t * s_ + sy * 9)) % 1); y = lerp(a[1], b[1], (sy + t * 0.12 * s_) % 1)
        c.arc(x, y, (3 + 3 * s_) * w_ / 500, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    fr = 0.42 + 0.06 * math.sin(t * 0.7)                              # frost in the corners
    for (cx, cy) in ((a[0], a[1]), (b[0], a[1]), (a[0], b[1]), (b[0], b[1])):
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, w_ * fr); g.add_color_stop_rgba(0, 1, 1, 1, 0.9); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()
    c.restore()
    c.rectangle(a[0], a[1], w_, b[1] - a[1]); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for (p0, p1) in ((((x0 + x1) / 2, y1), ((x0 + x1) / 2, y0)), ((x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2))):
        m, n = cam.P((p0[0], p0[1], RZ - 0.01)), cam.P((p1[0], p1[1], RZ - 0.01)); c.move_to(*m); c.line_to(*n); c.set_line_width(7); c.stroke()
    quad(c, cam, x0 - 0.1, y0 - 0.1, x1 + 0.1, y0, RZ - 0.02, hx("#F2F2F2"), lw=4)
    for sx in (x0 - 0.42, x1 + 0.1): quad(c, cam, sx, y0 - 0.3, sx + 0.32, y1 + 0.2, RZ - 0.03, hx("#5B4B8A"), lw=4)
    # calendar (big): JANUARY, the 3rd gets circled when he taps it
    cx0, cx1, cy0, cy1 = CAL
    quad(c, cam, cx0, cy0, cx1, cy1, RZ - 0.01, hx("#FFFFFF"), lw=5)
    quad(c, cam, cx0, cy1 - 0.22, cx1, cy1, RZ - 0.015, hx("#D63B3B"), lw=4)
    wall_text(c, cam, "JANUARY", (cx0 + cx1) / 2, cy1 - 0.11, RZ - 0.02, 0.12, "#ffffff")
    fs = cam.f * 0.085 / (RZ - cam.z)
    for r in range(4):
        for k in range(5):
            num = r * 5 + k + 1; q = cam.P((cx0 + 0.1 + k * 0.15, cy1 - 0.36 - r * 0.17, RZ - 0.02))
            c.select_font_face("Poppins", 0, 1); c.set_font_size(fs); e = c.text_extents(str(num)); c.move_to(q[0] - e[4] / 2, q[1] + e[3] / 2)
            c.set_source_rgb(*INK); c.show_text(str(num))
            if num == 3:
                BAR['cal3'] = q
                u = max(0.0, min(1.0, (t - (T_PERI + 0.9)) / 0.4))
                if u > 0:
                    c.arc(q[0], q[1], fs * 0.95, -math.pi / 2, -math.pi / 2 + 2 * math.pi * u); c.set_source_rgb(0.9, 0.12, 0.12); c.set_line_width(max(4, fs * 0.14)); c.stroke()
    # radiator + planet poster
    quad(c, cam, 1.4, 0.25, 2.5, 0.85, RZ - 0.02, hx("#E6E9EF"), lw=4)
    for k in range(8):
        q0, q1 = cam.P((1.48 + k * 0.13, 0.3, RZ - 0.03)), cam.P((1.48 + k * 0.13, 0.8, RZ - 0.03)); c.move_to(*q0); c.line_to(*q1); c.set_source_rgba(0, 0, 0, 0.3); c.set_line_width(3); c.stroke()
    quad(c, cam, 2.6, 1.4, 3.2, 2.2, RZ - 0.01, hx("#1E2A52"), lw=4)
    q = cam.P((2.9, 1.8, RZ - 0.02)); r = cam.f * 0.17 / (RZ - cam.z); c.arc(*q, r, 0, 6.3); c.set_source_rgb(*hx("#F2A848")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    # cold light through the window
    p1, p2, p3, p4 = cam.P((x0, y1, RZ)), cam.P((x1, y1, RZ)), cam.P((x1 + 0.6, 0.002, 3.6)), cam.P((x0 + 0.2, 0.002, 3.6))
    c.move_to(*p1); c.line_to(*p2); c.line_to(*p3); c.line_to(*p4); c.close_path(); c.set_source_rgba(1, 0.95, 0.8, 0.08); c.fill()

# bed (left, along the left wall) - just set dressing now
def bed_draw(c, cam, t):
    x0, x1, z0, z1 = -3.35, -2.0, 3.6, 5.9
    box(c, cam, x0, 0, z0, x1, 0.36, z1, "#7A5235", 4)
    box(c, cam, x0 + 0.03, 0.36, z0 + 0.03, x1 - 0.03, 0.5, z1 - 0.03, "#F1EEF6", 3)
    box(c, cam, x0 + 0.03, 0.5, z0 + 0.03, x1 - 0.03, 0.6, z1 - 0.7, "#3F7CC4", 3)
    box(c, cam, x0, 0, z1 - 0.06, x1, 1.0, z1, "#7A5235", 4)
BED = Thing('bed', -3.35, 3.6, -2.0, 5.9, bed_draw, 0, 1.0)

# desk (right) with a desk lamp shining at a tilted globe, a sheet of paper for the torch demo
DX0, DX1, DZ0, DZ1, DH = 1.35, 2.95, 4.25, 5.15, 0.76
GX, GY, GZ, GR = 2.45, DH + 0.5, 4.75, 0.27
PX, PZ = 1.68, 4.5                         # paper on the desk (torch target)
def desk_draw(c, cam, t):
    box(c, cam, DX0, DH - 0.06, DZ0, DX1, DH, DZ1, "#B98652", 4)
    for lx in (DX0 + 0.05, DX1 - 0.1): box(c, cam, lx, 0, DZ0 + 0.05, lx + 0.06, DH - 0.06, DZ0 + 0.11, "#8A6038", 3)
    poly(c, cam, [(PX - 0.25, DH + 0.002, PZ - 0.17), (PX + 0.35, DH + 0.002, PZ - 0.17), (PX + 0.35, DH + 0.002, PZ + 0.2), (PX - 0.25, DH + 0.002, PZ + 0.2)], hx("#FFFFFF"), lw=3)
    # the torch's light patch on the paper: straight down = small and BRIGHT, slanted = long and faint
    k = BAR.get('beam', 0.0)
    if k > 0:
        sl = BAR.get('slant', 0.0); w = 0.09 + 0.3 * sl; d = 0.09 + 0.02 * sl
        q = cam.P((PX + 0.1 + 0.16 * sl, DH + 0.003, PZ)); rx = cam.f * w / (PZ - cam.z); ry = cam.f * d / (PZ - cam.z) * max(0.35, (cam.y - DH) / (PZ - cam.z) * 1.6)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); a0 = k * (1.0 - 0.6 * sl)
        g.add_color_stop_rgba(0, 1, 1, 0.85, a0); g.add_color_stop_rgba(0.85, 1, 0.95, 0.6, a0 * 0.9); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.save(); c.translate(*q); c.scale(rx, ry); c.set_source(g); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore(); BAR['patch'] = (q, rx, ry)
        if sl < 0.5: c.save(); c.translate(*q); c.scale(rx * 0.55, ry * 0.55); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, k * (1 - 2 * sl)); c.fill()
    # desk lamp ("the sun") on the left of the globe
    lb = cam.P((GX - 0.7, DH, GZ + 0.15)); lh = cam.P((GX - 0.62, DH + 0.55, GZ + 0.15)); s = cam.f / (GZ + 0.15 - cam.z)
    stick_line(c, lb, lh, "#3A3F4A", 0.035 * s)
    c.save(); c.translate(*lh); c.rotate(-0.25); c.move_to(-0.05 * s, -0.1 * s); c.line_to(0.18 * s, -0.04 * s); c.line_to(0.18 * s, 0.12 * s); c.line_to(-0.05 * s, 0.1 * s); c.close_path()
    c.set_source_rgb(*hx("#3A3F4A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    if BAR.get('lamp', 1.0) > 0: glow(c, lh[0] + 0.17 * s, lh[1] + 0.04 * s, 0.25 * s, (1, 0.9, 0.55), 0.8 * BAR.get('lamp', 1.0))
    # globe, axis TILTED away from the lamp; it spins (fast at the end)
    base = cam.P((GX, DH, GZ)); top = cam.P((GX, GY, GZ)); r = cam.f * GR / (GZ - cam.z)
    stick_line(c, base, cam.P((GX, DH + 0.2, GZ)), "#6F5236", r * 0.1)
    c.save(); c.translate(base[0], base[1]); c.scale(r * 0.55, r * 0.13); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#6F5236")); c.fill()
    spin = t * 0.25 + (0 if t < T_SPIN else 3.0 * (t - T_SPIN) ** 2)
    tilt = math.radians(23.4)
    c.save(); c.translate(*top); c.rotate(tilt)
    c.move_to(0, -r * 1.3); c.line_to(0, r * 1.3); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*hx("#3C8FD8")); c.fill_preserve(); c.save(); c.clip()
    for (u, v, s_) in ((0.2, -0.5, 0.35), (-0.35, -0.2, 0.3), (0.45, 0.35, 0.28), (-0.15, 0.5, 0.25), (0.8, 0.55, 0.2)):
        c.save(); c.translate(r * (((u + spin) % 2) - 1), r * v); c.scale(r * s_, r * s_ * 0.7); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#4FB36A")); c.fill()
    c.move_to(-r, 0); c.line_to(r, 0); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(3); c.stroke()
    c.restore()
    c.save(); c.rotate(-tilt); c.arc(0, 0, r, 0, 6.3); c.clip(); c.rectangle(r * 0.1, -r, r, 2 * r); c.set_source_rgba(0.02, 0.03, 0.15, 0.45); c.fill(); c.restore()  # far side from the lamp = night
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    BAR['globe_top'] = c.user_to_device(0, -r * 0.55); BAR['globe_bot'] = c.user_to_device(0, r * 0.5)
    c.restore(); BAR['globe'] = top; BAR['globe_r'] = r
DESK = Thing('desk', DX0, DZ0, DX1, DZ1, desk_draw, 0, DH + 0.9)

# ------------------------------------------------------------------ Jake (one actor, whole video)
WX, WZ = 0.0, 4.6            # in front of the window
CX, CZ = -1.55, 5.45         # at the calendar
DKX, DKZ = 1.1, 4.05        # at the desk
JR = [(0, WX, WZ), (T_PERI + 0.05, WX, WZ), (T_PERI + 0.95, CX, CZ), (12.0, CX, CZ), (14.5, DKX, DKZ), (T_SPIN + 0.6, DKX, DKZ), (34.5, WX, WZ), (DUR + 1, WX, WZ)]
def chest(t, dx=0.0, dy=0.0):
    x, z, _, _ = JAKE.pos(t); return (x + dx, 0.62 + dy, z - 0.14)
def rub(t, p, k=1.0):
    """rubbing his arms to warm up: hands slide up and down the opposite arms (never near the face)"""
    u = math.sin(t * 9) * 0.06 * k
    p['reach'] = {0: chest(t, 0.17, u), 1: chest(t, -0.17, -u)}; return p
def jposes(t, moving, facing):
    sh = 2.2 * math.sin(t * 38)
    if moving:
        p = pose('walk', t, True, 4.6, facing); p.update(exp='worried', tilt=sh * 0.5); return p
    if t < T_SUN:                                                                       # shivering, rubbing arms, breath
        return rub(t, dict(pose('idle', t), facing=0, exp='scared', look=(0.3 * math.sin(t * 2.5), 0), tilt=sh))
    if t < T_JULYB:                                                                     # turns to stare at the HUGE sun
        return dict(pose('idle', t), facing=1, arms=((14, 20), (125, 30)), exp='shock', look=(-0.2, -1.0), tilt=sh)
    if t < T_JUMP:                                                                      # dreams of July (thought bubble)
        return dict(pose('idle', t), facing=0, arms=((14, 20), (14, 20)), exp='happy', look=(0.6, -0.9), tilt=sh * 0.4, blink=False)
    if t < T_PERI:                                                                      # pulls on jumper 2... jumper 3
        up = 0.0
        for tj in (T_J2, T_J3):
            if tj - 0.05 <= t < tj + 0.35: up = math.sin(min(1, (t - tj + 0.05) / 0.4) * math.pi)
        if up > 0.05: return dict(pose('idle', t), facing=0, arms=((lerp(30, 165, up), 20), (lerp(30, 165, up), 20)), exp='worried', look=(0, -0.5), tilt=sh)
        return dict(pose('idle', t), facing=0, arms=((40, 40), (40, 40)), exp='worried', look=(0, 0.4), tilt=sh)
    if t < T_SPACE + 0.5:                                                               # taps JAN 3 on the calendar
        x, z, _, _ = JAKE.pos(t); p = dict(pose('idle', t), facing=-1, arms=((14, 20), (14, 20)), exp='shock', look=(-1, -0.6), tilt=sh * 0.5)
        tap = 0.03 * max(0, math.sin((t - T_PERI - 0.9) * 14))
        p['reach'] = {0: (CAL[0] + 0.25, CAL[1] - 0.45, RZ - 0.06 - tap)}; p['reach_w'] = min(1, (t - T_PERI - 0.95) / 0.2); return p
    if t < T_LEAN: return dict(pose('idle', t), facing=1, arms=((14, 20), (14, 20)), exp='idle', tilt=sh)
    if t < T_LOW:                                                                       # points at the top half of the globe
        return dict(pose('idle', t), facing=1, arms=((14, 20), (128, 10)), exp='idle', look=(1, -0.6), tilt=sh * 0.5)
    if t < T_SPIN:                                                                      # torch demo: straight down... then low
        x, z, _, _ = JAKE.pos(t)
        p = dict(pose('idle', t), facing=1, arms=((14, 20), (60, 30)), exp='shock' if t > T_THIN + 0.5 else 'idle', look=(1, 0.8), tilt=sh * 0.4)
        p['reach'] = {1: (PX - 0.2, 1.0, PZ - 0.12)}; p['reach_w'] = min(1, (t - T_LOW) / 0.25); return p
    if t < T_BEACH:                                                                     # spins the globe
        x, z, _, _ = JAKE.pos(t); p = dict(pose('idle', t), facing=1, arms=((14, 20), (70, 20)), exp='happy', look=(1, 0), tilt=0)
        p['reach'] = {1: (GX - GR * 0.9, GY - 0.05, GZ - 0.1)}; return p
    if t < T_END:                                                                       # (split screen) freezing at the window
        return rub(t, dict(pose('idle', t), facing=0, exp='scared', look=(0, 0), tilt=sh * 1.3), 1.4)
    if t < T_STILL:                                                                     # points up at the sun behind him
        return dict(pose('idle', t), facing=0, arms=((14, 20), (158, 8)), exp='worried', look=(0.5, -1.0), tilt=sh * 0.6)
    return dict(pose('idle', t), facing=0, arms=((75, 120), (75, 120)), exp='shock', look=(0, 0), tilt=sh)          # shrug: "...still in three jumpers?"
def torch(c, x, y, sc):
    sl = BAR.get('slant', 0.0); ang = math.radians(28 + 50 * sl)
    c.save(); c.translate(x, y); c.rotate(-ang)            # tilts AWAY from his face
    L, w = 125 * sc, 36 * sc
    c.rectangle(-w / 2, -10 * sc, w, L); c.set_source_rgb(*hx("#2B2F3A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.rectangle(-w * 0.7, L - 10 * sc, w * 1.4, 22 * sc); c.set_source_rgb(*hx("#C9CED8")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    BAR['tip'] = c.user_to_device(0, L + 12 * sc); c.restore()
JAKE = Actor('Jake', JST, JR, poses=jposes, hero=True, step='floor', gain=0.35)
JAKE.props = [(T_LOW, T_SPIN, 1, torch)]

def breath(c, t, k=1.0):
    if not hasattr(JAKE, '_head'): return
    hx_, hy_ = JAKE._head; s = JAKE._sc; fx = JAKE.pose_at(t).get('facing', 0) or 0
    for j in range(3):
        u = ((t * 0.6) + j / 3) % 1; d = 1 if fx >= 0 else -1
        c.arc(hx_ + d * (50 + 170 * u) * s, hy_ + (75 - 70 * u) * s, (14 + 44 * u) * s, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.6 * (1 - u) * k); c.fill()
def hem_counts(c, t, t0, n=3):
    """'1 2 3' tags popping next to each jumper hem"""
    if not hasattr(JAKE, '_feet'): return
    fx, fy = JAKE._feet; s = JAKE._sc; hipy = fy - LEGB * s
    hem = [hipy + (12 + 16 * 2 - 4) * s, hipy + (12 + 16 - 4) * s, hipy - 10 * s]          # green (inner, lowest), yellow, red
    colx = fx + 250 * s + 40
    for i in range(n):
        k = min(1, max(0, (t - t0 - i * 0.35) / 0.15))
        if k <= 0: continue
        ty = hipy + (-150 + (2 - i) * 100) * s
        c.move_to(fx + 70 * s, hem[i]); c.line_to(colx - 40, ty); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        c.move_to(fx + 70 * s, hem[i]); c.line_to(colx - 40, ty); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.stroke()
        c.arc(colx, ty, 46 * k, 0, 6.3); c.set_source_rgb(*hx([GRN, YEL, RED][i])); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        outline_text(c, str(i + 1), colx, ty, 62 * k, "#ffffff", 7)
LEGB, BODY_WB = B.LEG, B.BODY_W
def bubble(c, t):
    """thought bubble: July - shorts, sunshine"""
    if not (T_JULYB < t < T_JUMP + 0.1) or not hasattr(JAKE, '_head'): return
    k = ease(min(1, (t - T_JULYB) / 0.25)) * min(1, (T_JUMP + 0.1 - t) / 0.2)
    hx_, hy_ = JAKE._head; s = JAKE._sc; R = 230 * s * k; bx, by = min(W - 250, hx_ + 230 * s), max(560, hy_ - 420 * s)
    for j, (dx, dy, r) in enumerate(((60, -120, 22), (120, -230, 34))):
        c.arc(hx_ + dx * s, hy_ + dy * s, r * s * k, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(bx, by, R, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.save(); c.arc(bx, by, R * 0.9, 0, 6.3); c.clip()
    c.rectangle(bx - R, by - R, 2 * R, R * 1.1); c.set_source_rgb(*hx("#5BB8F5")); c.fill()
    c.rectangle(bx - R, by + R * 0.1, 2 * R, R); c.set_source_rgb(*hx("#F2D49B")); c.fill()
    glow(c, bx + R * 0.45, by - R * 0.45, R * 0.5, (1, 0.9, 0.4), 0.9); c.arc(bx + R * 0.45, by - R * 0.45, R * 0.18, 0, 6.3); c.set_source_rgb(1, 0.85, 0.3); c.fill()
    B.draw(c, bx - R * 0.1, by + R * 0.75, R / 520, facing=0, arms=((150, 20), (150, 20)), exp='happy', st=dict(B.JAKE, top='#FFFFFF', top_d='#DDDDDD', skin=SKIN, legs=SKIN))
    c.restore(); outline_text(c, "JULY", bx, by + R * 0.98, 56 * k, "#ff6b3d", 7)

def room_overlay(c, cam, t, sc_):
    breath(c, t, 0.5 if t > T_LEAN and t < T_SPIN else 1.0)
    bubble(c, t)
    for tj in (T_J2 + 0.15, T_J3 + 0.15):                                   # poof as a jumper goes on
        if tj <= t < tj + 0.35 and hasattr(JAKE, '_head'):
            u = (t - tj) / 0.35; hx_, hy_ = JAKE._head; s = JAKE._sc
            for k in range(8):
                a = k * math.pi / 4; c.arc(hx_ + math.cos(a) * (150 + 120 * u) * s, hy_ + 300 * s + math.sin(a) * (150 + 120 * u) * s, (30 - 20 * u) * s, 0, 6.3)
                c.set_source_rgba(1, 1, 1, 0.8 * (1 - u)); c.fill()
    if T_JUMP < t < T_PERI: hem_counts(c, t, T_JUMP + 0.05, jumpers(t))
    if t > T_STILL: hem_counts(c, t, T_STILL + 0.1)
    if T_LOW < t < T_SPIN and 'tip' in BAR and 'patch' in BAR:               # torch beam
        (q, rx, ry) = BAR['patch']; tip = BAR['tip']; sl = BAR.get('slant', 0)
        c.move_to(*tip); c.line_to(q[0] - rx, q[1]); c.line_to(q[0] + rx, q[1]); c.close_path(); c.set_source_rgba(1, 0.95, 0.7, 0.3 - 0.12 * sl); c.fill()
    if T_LEAN < t < T_LOW and 'globe_top' in BAR:                            # arrow at the top half: "our half leans away"
        g = BAR['globe_top']; k = min(1, (t - T_LEAN) / 0.2); bob = 12 * math.sin(t * 8)
        x1, y1 = g[0] + 30, g[1] - 230 + bob
        c.move_to(x1, y1); c.line_to(g[0] + 30, g[1] - 20 + bob); c.set_source_rgb(*INK); c.set_line_width(16 * k); c.stroke()
        c.move_to(x1, y1); c.line_to(g[0] + 30, g[1] - 20 + bob); c.set_source_rgb(1, 0.82, 0.25); c.set_line_width(9 * k); c.stroke()
        outline_text(c, "US", x1, y1 - 45, 64 * k, "#ffd23f", 8)
        outline_text(c, "SUN", BAR['globe'][0] - 280, BAR['globe'][1] - 40, 52 * k, "#ffffff", 7)
    if T_PERI + 0.9 < t < T_SPACE and 'cal3' in BAR:
        q = BAR['cal3']; burst(c, q[0], q[1], min(1, (t - T_PERI - 0.9) / 0.4), r=110, col="#ffd23f")
def darkness(t):
    if T_LOW - 0.1 < t < T_SPIN + 0.2: return 0.62 * min(1, (t - T_LOW + 0.1) / 0.2) * min(1, (T_SPIN + 0.2 - t) / 0.3)
    return 0.0
def lights(c, cam, t, sc):
    L = []
    if 'patch' in BAR and T_LOW < t < T_SPIN: (q, rx, ry) = BAR['patch']; L.append(('point', q[0], q[1], max(rx, 120) * 1.6, (1, 0.95, 0.75), 1.0))
    if 'tip' in BAR and T_LOW < t < T_SPIN: L.append(('point', BAR['tip'][0], BAR['tip'][1], 160, (1, 0.95, 0.75), 0.8))
    if hasattr(JAKE, '_head'): L.append(('point', JAKE._head[0], JAKE._head[1] + 80 * JAKE._sc, 380 * JAKE._sc, (0.9, 0.9, 1.0), 0.55))
    return L
def lamp_state(t):
    BAR['beam'] = 0.0 if not (T_LOW < t < T_SPIN) else min(1, (t - T_LOW) / 0.15)
    BAR['slant'] = ease((t - T_THIN) / 0.8)
    BAR['lamp'] = 0.0 if T_LOW < t < T_SPIN else 1.0
def room_bg2(c, cam, t): lamp_state(t); room_bg(c, cam, t)

CAM = FollowCam(JAKE, frac=0.48, sx=0.5, eye=1.0, f=1100, stiff=4.0, cues=[
    (0.05, dict(frac=0.42, sx=0.5, eye=1.0, k=1.0)),                                      # slow pull-back from frame 1
    (T_SUN - 0.1, {'at': (0.15, 5.4, 1.15), 'frac': 0.34, 'eye': 0.6, 'k': 5.0}),           # crane up to the sun in the window
    (T_JULYB - 0.15, dict(frac=0.32, sx=0.42, eye=1.0, k=5.0)),                             # room for the thought bubble
    (T_JUMP - 0.1, dict(frac=0.47, sx=0.42, eye=0.95, k=6.0)),                                # the jumpers (full body, hems visible)
    (T_PERI + 0.05, dict(frac=0.34, sx=0.55, eye=0.8, k=4.0)),                               # follows him to the calendar
    (T_PERI + 0.9, {'at': (-1.45, 5.3, 1.0), 'frac': 0.36, 'eye': 0.65, 'k': 5.0}),          # calendar + Jake
    (T_SPACE - 0.45, {'at': (0.15, 5.4, 1.2), 'frac': 0.45, 'eye': 0.65, 'k': 6.0}),         # swing to the window sun (zoom through)
    (12.0, dict(frac=0.30, sx=0.5, eye=0.8, k=3.0)),
    (T_BACK - 0.3, {'at': (GX - 0.1, GZ, GY - 0.25), 'frac': 0.62, 'eye': 0.3, 'k': 9.0}),  # out of the pin: globe close-up
    (T_LEAN + 0.25, {'at': (1.35, 4.5, 0.25), 'frac': 0.29, 'eye': 0.95, 'k': 3.0}),         # pull back: Jake, lamp, globe
    (T_LOW - 0.15, {'at': (1.6, 4.45, 0.15), 'frac': 0.38, 'eye': 1.4, 'k': 4.0}),           # high angle on the torch demo
    (T_SPIN - 0.1, {'at': (GX, GZ, GY - 0.5), 'frac': 0.55, 'eye': 0.35, 'k': 5.0}),         # push into the spinning globe
    (33.0, dict(frac=0.36, sx=0.5, eye=0.7, k=3.0)),
    (T_SPLIT - 0.6, dict(frac=0.36, sx=0.5, eye=0.7, k=8.0)),                                # (top half of the split)
    (T_END, dict(frac=0.40, sx=0.6, eye=1.0, k=4.0)),                                        # ending: Jake + the sun window
    (T_STILL - 0.1, dict(frac=0.50, sx=0.42, eye=0.95, k=2.2))])                              # = frame 1
ROOM = Scene(room_bg2, [BED, DESK], [JAKE], CAM, overlay=room_overlay, name='peri2_room', darkness=darkness, lights=lights)
ROOM.allow_overlap = []

# ======================================================================= WORLD 3: the beach (Australia, same day)
MST = dict(B.JAKE, top='#FFD23F', top_d='#D9B12E', hair='#2A1D16', hair_d='#1A120D', skin='#C98D62', legs='#C98D62', shoe='#FF6FB0', sole='#E0559A')
rng2 = np.random.default_rng(5)
SHELLS = [(rng2.uniform(-6, 7), rng2.uniform(1.5, 9), rng2.uniform(0, 1)) for _ in range(40)]
def gull(c, x, y, s, t):
    f = 0.5 * math.sin(t * 10); c.move_to(x - 40 * s, y - 10 * s - 20 * s * f); c.curve_to(x - 20 * s, y - 20 * s, x - 5 * s, y - 5 * s, x, y)
    c.curve_to(x + 5 * s, y - 5 * s, x + 20 * s, y - 20 * s, x + 40 * s, y - 10 * s - 20 * s * f); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
def beach_bg(c, cam, t):
    BAR['t'] = t
    g = cairo.LinearGradient(0, 0, 0, H * 0.45); g.add_color_stop_rgb(0, *hx("#2E8BE6")); g.add_color_stop_rgb(1, *hx("#9ED8FF")); c.rectangle(0, 0, W, H * 0.46); c.set_source(g); c.fill()
    sp = (W * 0.8, H * 0.2); glow(c, *sp, 260, (1, 0.95, 0.6), 0.9); c.arc(*sp, 85, 0, 6.3); c.set_source_rgb(1, 0.97, 0.7); c.fill()
    for (x, y, s) in ((-8, 6, 2.0), (4, 7, 2.6), (12, 6.5, 1.8)):
        p = cam.P((x + t * 0.15, y, 40)); r = cam.f * s / (40 - cam.z)
        for dx in (-0.6, 0, 0.6): c.arc(p[0] + dx * r, p[1], r * 0.55, 0, 6.3)
        c.set_source_rgb(1, 1, 1); c.fill()
    for k in range(2): gull(c, (W * (0.1 + 0.3 * k) + t * 120) % (W + 200) - 100, H * (0.28 + 0.05 * k), 1.2, t + k)
    poly(c, cam, [(cam.x - 80, 0, 60), (cam.x + 80, 0, 60), (cam.x + 80, 0, 11), (cam.x - 80, 0, 11)], hx("#1F9BD1"), ol=False)
    bx = ((t - T_BEACH) * 0.9) % 30 - 12; p = cam.P((bx, 0.05, 25)); s = cam.f / (25 - cam.z)           # a little sailing boat
    c.move_to(p[0] - 0.6 * s, p[1]); c.line_to(p[0] + 0.6 * s, p[1]); c.line_to(p[0] + 0.4 * s, p[1] + 0.25 * s); c.line_to(p[0] - 0.4 * s, p[1] + 0.25 * s); c.close_path(); c.set_source_rgb(*hx("#D63B3B")); c.fill()
    c.move_to(p[0], p[1]); c.line_to(p[0], p[1] - 1.1 * s); c.line_to(p[0] + 0.6 * s, p[1] - 0.1 * s); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    for k in range(6):
        z = 11 + ((k * 2.2 - t * 0.9) % 13); a, b = cam.P((cam.x - 40, 0.002, z)), cam.P((cam.x + 40, 0.002, z)); c.move_to(*a); c.line_to(*b)
        c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(max(2, 60 / (z - cam.z))); c.stroke()
    zf = 10.6 + 0.4 * math.sin(t * 1.3)
    poly(c, cam, [(cam.x - 80, 0.001, zf + 0.5), (cam.x + 80, 0.001, zf + 0.5), (cam.x + 80, 0.001, zf), (cam.x - 80, 0.001, zf)], hx("#E9F8FF"), ol=False)
    poly(c, cam, [(cam.x - 80, 0, zf), (cam.x + 80, 0, zf), (cam.x + 80, 0, cam.z + 0.3), (cam.x - 80, 0, cam.z + 0.3)], hx("#F2D49B"), ol=False)
    for (x, z, v) in SHELLS:
        if z < cam.z + 0.5: continue
        q = cam.P((x, 0.002, z)); r = cam.f * 0.04 / (z - cam.z); c.arc(*q, r, 0, 6.3); c.set_source_rgb(*hx("#E8B98A" if v < 0.5 else "#FFFFFF")); c.fill()
    # palm tree (fully in frame) and towel
    base, top = cam.P((-1.7, 0, 7.5)), cam.P((-1.4, 3.0, 7.5)); s = cam.f / (7.5 - cam.z)
    c.move_to(*base); c.curve_to(base[0] + 0.3 * s, base[1] - 1.3 * s, top[0] - 0.2 * s, top[1] + 0.7 * s, *top); c.set_source_rgb(*INK); c.set_line_width(0.26 * s); c.stroke_preserve()
    c.set_source_rgb(*hx("#9A6A3A")); c.set_line_width(0.18 * s); c.stroke()
    for k in range(7):
        a = -2.9 + k * 0.75 + 0.08 * math.sin(t * 2 + k); e = (top[0] + math.cos(a) * 1.2 * s, top[1] + math.sin(a) * 0.7 * s + 0.45 * s)
        c.move_to(*top); c.curve_to(top[0] + math.cos(a) * 0.6 * s, top[1] - 0.4 * s, e[0], e[1] - 0.3 * s, *e); c.set_source_rgb(*INK); c.set_line_width(0.2 * s); c.stroke_preserve()
        c.set_source_rgb(*hx("#3FA64F")); c.set_line_width(0.13 * s); c.stroke()
    for k in range(3): c.arc(top[0] + (k - 1) * 0.12 * s, top[1] + 0.12 * s, 0.08 * s, 0, 6.3); c.set_source_rgb(*hx("#6B4A2A")); c.fill()
    poly(c, cam, [(-0.4, 0.003, 4.1), (1.1, 0.003, 4.1), (1.1, 0.003, 5.0), (-0.4, 0.003, 5.0)], hx("#FF6FB0"), lw=4)
    for k in range(3): poly(c, cam, [(-0.4 + k * 0.5, 0.004, 4.1), (-0.15 + k * 0.5, 0.004, 4.1), (-0.15 + k * 0.5, 0.004, 5.0), (-0.4 + k * 0.5, 0.004, 5.0)], hx("#FFFFFF"), ol=False)
def umbrella_draw(c, cam, t):
    x, z = 1.5, 5.6; base, top = cam.P((x, 0, z)), cam.P((x, 1.75, z)); s = cam.f / (z - cam.z)
    stick_line(c, base, top, "#EDEDED", 0.05 * s)
    R = 0.95 * s; cx, cy = top[0], top[1] + 0.05 * s                            # dome canopy (front view), red/white panels
    for k in range(6):
        a0, a1 = math.pi + k * math.pi / 6, math.pi + (k + 1) * math.pi / 6
        c.move_to(cx, cy - R * 0.55)
        c.line_to(cx + math.cos(a0) * R, cy + 0.0 + (0.12 * R if k == 0 else 0))
        c.curve_to(cx + math.cos(a0) * R * 0.9, cy + 0.12 * R, cx + math.cos(a1) * R * 0.9, cy + 0.12 * R, cx + math.cos(a1) * R, cy + (0.12 * R if k == 5 else 0))
        c.close_path(); c.set_source_rgb(*hx("#FF4D4D" if k % 2 else "#FFFFFF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
UMB = Thing('umbrella', 1.4, 5.5, 1.6, 5.7, umbrella_draw, 0, 2.0); UMB.solid = False; UMB.see_through = True
def ball_draw(c, cam, t):
    u = (t - T_BEACH); x = -1.6 + 0.9 * min(u, 2.5); y = 0.15 + abs(math.sin(u * 4.2)) * 0.6 * max(0.2, 1 - u / 4)
    p = cam.P((x, y, 5.6)); r = cam.f * 0.15 / (5.6 - cam.z)
    g = cam.P((x, 0, 5.6)); c.save(); c.translate(g[0], g[1]); c.scale(r, r * 0.25); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, 0.2); c.fill()
    for k, col in enumerate(("#FF4D4D", "#FFFFFF", "#3C8FD8", "#FFFFFF", "#FFD23F", "#FFFFFF")):
        c.move_to(*p); c.arc(p[0], p[1], r, k * math.pi / 3 + u * 5, (k + 1) * math.pi / 3 + u * 5); c.close_path(); c.set_source_rgb(*hx(col)); c.fill()
    c.arc(*p, r, 0, 6.3); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
BALL = Thing('ball', -1.8, 5.5, 0.8, 5.7, ball_draw, 0, 0.9); BALL.solid = False; BALL.see_through = True
MR = [(0, -2.2, 4.4), (T_BEACH + 0.05, -2.2, 4.4), (33.55, 0.3, 4.55), (DUR + 1, 0.3, 4.55)]
def mia_poses(t, moving, facing):
    if moving: p = pose('run', t, True, 7.0, 1); p.update(exp='happy', look=(1, 0)); return p
    if t < T_AUS + 0.1: u = ease((t - 33.55) / 0.3); return dict(pose('sit', t), facing=0, bob=150 * u, arms=((60, 40), (60, 40)), exp='happy', look=(0, 0))
    if t < T_SPLIT: return dict(pose('sit', t), facing=0, bob=150, arms=((25, 30), (150 + 12 * math.sin(t * 9), 20)), exp='happy', look=(0, 0))     # waves at us
    return dict(pose('sit', t), facing=0, bob=150, arms=((120, 60), (120, 60)), exp='happy', look=(0, -0.6), tilt=4 * math.sin(t * 3))        # stretches in the sun
def icecream(c, x, y, sc):
    c.move_to(x - 16 * sc, y - 4 * sc); c.line_to(x + 16 * sc, y - 4 * sc); c.line_to(x, y + 46 * sc); c.close_path(); c.set_source_rgb(*hx("#E0A45A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.arc(x, y - 18 * sc, 20 * sc, 0, 6.3); c.set_source_rgb(*hx("#FF9EC4")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
def shades(c, x, y, sc, rot):
    for dx in (-30, 30):
        c.save(); c.translate(x + dx * sc, y - 6 * sc); c.scale(26 * sc, 18 * sc); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(0.08, 0.08, 0.12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.move_to(x - 6 * sc, y - 8 * sc); c.line_to(x + 6 * sc, y - 8 * sc); c.set_line_width(5); c.stroke()
MIA = Actor('Mia', MST, MR, poses=mia_poses, hero=True, step='snow', gain=0.3)
MIA.props = [(0, DUR, 0, icecream), (0, DUR, 'head', shades)]
CAM_C = FollowCam(MIA, frac=0.34, sx=0.5, eye=0.9, f=1100, stiff=4.0, cues=[(T_BEACH, dict(frac=0.30, sx=0.42, eye=1.0, k=4.0)), (33.6, dict(frac=0.36, sx=0.5, eye=0.85, k=3.0))])
BEACH = Scene(beach_bg, [UMB, BALL], [MIA], CAM_C, name='peri2_beach')

# ======================================================================= WORLD 2: space (drawn directly) - everything keeps moving
rng3 = np.random.default_rng(2)
STARS = [(rng3.uniform(0, W), rng3.uniform(0, H), rng3.uniform(1, 3.2), rng3.uniform(0, 6.3)) for _ in range(300)]
OC, OA, OB = (540, 1010), 600, 470           # orbit: long axis vertical (eccentricity exaggerated, labelled)
FOC = math.sqrt(OA * OA - OB * OB); SUN = (OC[0], OC[1] - FOC)
def opos(th): return (OC[0] + OB * math.sin(th), OC[1] - OA * math.cos(th))      # th=0: JAN (top, nearest the sun); th=pi: JUL (bottom)
def earth_th(t):
    if t < T_147: return -1.1 * (1 - ease((t - T_SPACE) / (T_147 - T_SPACE)))      # swings in to the closest point
    if t < T_JULY: return 0.12 * (t - T_147) / (T_JULY - T_147)                     # keeps drifting
    if t < T_FAST: return 0.12 + (math.pi - 0.12) * ease((t - T_JULY) / 1.3)       # out to July
    return math.pi + math.pi * ease((t - T_FAST) / 1.0) + 0.6 * max(0, t - T_FAST - 1.0)   # races back... and keeps racing
def draw_earth(c, x, y, r, t, sun_dir, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*hx("#2F7FD6")); c.fill_preserve(); c.save(); c.clip()
    for (u, v, s_) in ((0.1, -0.5, 0.38), (-0.45, -0.15, 0.3), (0.5, 0.25, 0.3), (-0.1, 0.5, 0.25), (0.75, -0.2, 0.2)):
        c.save(); c.translate(r * (((u + t * 0.12) % 2) - 1), r * v); c.scale(r * s_, r * s_ * 0.7); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#4FB36A")); c.fill()
    c.save(); c.translate(0, -r * 0.92); c.scale(r * 0.5, r * 0.15); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore(); c.rotate(-tilt)
    # night: the half facing AWAY from the sun
    c.save(); c.arc(0, 0, r, 0, 6.3); c.clip(); c.rotate(sun_dir); c.rectangle(-r * 1.05, -r * 1.05, r * 1.05, r * 2.1); c.set_source_rgba(0.02, 0.03, 0.12, 0.55); c.fill(); c.restore()
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*INK); c.set_line_width(max(3, r * 0.05)); c.stroke()
    c.restore()
def ruler(c, a, b, col, txt, t0, t, side=1):
    L = math.hypot(b[0] - a[0], b[1] - a[1]); a = (a[0] + (b[0] - a[0]) / L * 115, a[1] + (b[1] - a[1]) / L * 115)
    k = min(1, (t - t0) / 0.5); e = (lerp(a[0], b[0], k), lerp(a[1], b[1], k))
    c.move_to(*a); c.line_to(*e); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); c.move_to(*a); c.line_to(*e); c.set_source_rgb(*hx(col)); c.set_line_width(8); c.stroke()
    if k >= 1:
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); outline_text(c, txt, m[0] + 170 * side, m[1], 54, col, 8)
def speedo(c, x, y, v_now, ghost=None):
    R = 190
    c.arc(x, y, R, math.pi, 2 * math.pi); c.line_to(x - R, y); c.set_source_rgba(0.08, 0.1, 0.25, 0.95); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke()
    for k in range(7):
        a = math.pi + k * math.pi / 6; c.move_to(x + math.cos(a) * R * 0.82, y + math.sin(a) * R * 0.82); c.line_to(x + math.cos(a) * R * 0.95, y + math.sin(a) * R * 0.95); c.set_line_width(5); c.stroke()
    def needle(v, col, w):
        a = math.pi + math.pi * (v - 28.5) / 2.5; c.move_to(x, y); c.line_to(x + math.cos(a) * R * 0.8, y + math.sin(a) * R * 0.8); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    if ghost: needle(ghost, (0.55, 0.65, 0.9), 9); outline_text(c, "JULY 29.3", x - R - 20, y - R - 10, 44, "#9fd0ff", 7)
    needle(v_now, (1, 0.35, 0.2), 12); c.arc(x, y, 14, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    outline_text(c, "%.1f KM/S" % v_now, x, y + 60, 60, "#ffffff", 8)
def space_frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(*hx("#070A1E")); c.paint()
    g = cairo.RadialGradient(W * 0.3, H * 0.5, 0, W * 0.3, H * 0.5, H * 0.8); g.add_color_stop_rgba(0, 0.25, 0.12, 0.45, 0.5); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
    if t < T_TILT0:
        th = earth_th(t); e = opos(th)
        zoom = 1.0; zc = (W / 2, H / 2); drift = 0.0
        if T_147 - 0.2 < t < T_JULY + 0.3:                                             # slow push in on the small gap
            k = ease((t - T_147 + 0.2) / 2.5) * (1 - ease((t - T_JULY + 0.2) / 0.5)); zoom = 1 + 0.5 * k; zc = (W / 2, lerp(H / 2, SUN[1] - 120, k))
        if t > T_FAST + 1.0:                                                         # ride along with Earth, stars streaming past
            k = ease((t - T_FAST - 1.0) / 0.6); zoom = 1 + 1.4 * k; zc = (lerp(W / 2, e[0], k), lerp(H / 2, e[1], k)); drift = (t - T_FAST - 1.0) * 900
        for (x, y, r, ph) in STARS:
            sx = (x - drift * 0.9) % W; sy = (y + drift * 0.25) % H
            if drift > 0: c.move_to(sx, sy); c.line_to(sx + 40, sy - 11); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(r); c.stroke()
            else: c.arc(sx, sy, r, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(t * 2 + ph)); c.fill()
        c.save(); c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-zc[0], -zc[1])
        c.save(); c.translate(*OC); c.scale(OB, OA); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_dash([18, 14], -t * 60); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(4); c.stroke(); c.set_dash([])
        sr = 105 + 4 * math.sin(t * 3); glow(c, SUN[0], SUN[1], 300, (1, 0.75, 0.3), 0.9)
        for k in range(12):                                                          # rotating sun rays
            a = k * math.pi / 6 + t * 0.4; c.move_to(SUN[0] + math.cos(a) * (sr + 12), SUN[1] + math.sin(a) * (sr + 12)); c.line_to(SUN[0] + math.cos(a) * (sr + 45), SUN[1] + math.sin(a) * (sr + 45))
            c.set_source_rgba(1, 0.85, 0.35, 0.8); c.set_line_width(8); c.stroke()
        c.arc(*SUN, sr, 0, 6.3); c.set_source_rgb(1, 0.82, 0.3); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        for (thl, txt, dx) in ((0.0, "JAN", 0), (math.pi, "JUL", 0)):
            q = opos(thl); outline_text(c, txt, q[0] - 150, q[1] + (-10 if thl == 0 else 10), 56, "#ffffff", 7)
        for k in range(1, 14):                                                       # motion trail
            q = opos(th - k * 0.03 * (3 if t > T_JULY else 1)); c.arc(*q, max(2, 26 - k * 2), 0, 6.3); c.set_source_rgba(0.5, 0.8, 1, 0.35 - k * 0.022); c.fill()
        if T_147 - 0.1 < t < T_FAST + 0.1:
            j = opos(0.0)
            ruler(c, SUN, (j[0], j[1] + 58), "#ffd23f", "147M KM", T_147, t, side=-1.3)
            if t > T_JULY + 1.3: ruler(c, SUN, (opos(math.pi)[0], opos(math.pi)[1] - 58), "#9fd0ff", "152M KM", T_JULY + 1.3, t, side=1.2)
        sd = math.atan2(SUN[1] - e[1], SUN[0] - e[0])
        draw_earth(c, e[0], e[1], 56, t, sd)
        c.restore()
        if t < T_FAST + 1.0: outline_text(c, "(orbit not to scale)", W / 2, H - 90, 36, "#9fb2d8", 5)
        if t > T_FAST + 1.3:
            v = 29.3 + 1.0 * ease((t - T_FAST - 1.3) / 0.7) + 0.03 * math.sin(t * 20); speedo(c, W / 2, H - 300, v, ghost=29.3 if t > T_29 else None)
    else:                                                                              # THE TILT: big Earth, sun on the left, light hitting the north at a low angle
        for (x, y, r, ph) in STARS: c.arc(x, y, r, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(t * 2 + ph)); c.fill()
        k = ease((t - T_TILT0) / 0.6); sx = lerp(-260, -70, k)
        glow(c, sx, H * 0.5, 540, (1, 0.75, 0.3), 0.95); c.arc(sx, H * 0.5, 240, 0, 6.3); c.set_source_rgb(1, 0.82, 0.3); c.fill()
        ex, ey, er = W * 0.6, H * 0.52, 310; tilt = math.radians(23.4) * ease((t - T_TILT0 - 0.2) / 1.0)
        for j in range(11):
            y = ey - er * 1.05 + j * er * 0.21; xe = ex - math.sqrt(max(0, er * er - (y - ey) ** 2)) - 4
            ph = ((t * 1.8 + j * 0.37) % 1)
            c.move_to(190, y); c.line_to(xe, y); c.set_source_rgba(1, 0.9, 0.5, 0.45); c.set_line_width(5); c.stroke()
            c.arc(lerp(190, xe, ph), y, 7, 0, 6.3); c.set_source_rgba(1, 0.95, 0.6, 0.9); c.fill()
        draw_earth(c, ex, ey, er, t, math.pi, tilt=tilt)
        c.save(); c.translate(ex, ey); c.rotate(tilt); c.move_to(0, -er * 1.3); c.line_to(0, er * 1.3); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.set_dash([20, 12]); c.stroke(); c.set_dash([])
        px, py = -er * 0.42, -er * 0.68
        c.move_to(px, py); c.line_to(px - 18, py - 50); c.line_to(px + 18, py - 50); c.close_path(); c.set_source_rgb(1, 0.3, 0.3); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.arc(px, py - 58, 22, 0, 6.3); c.set_source_rgb(1, 0.3, 0.3); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        BAR['pin'] = c.user_to_device(px, py - 30); c.restore()
        outline_text(c, "YOU", BAR['pin'][0] - 20, BAR['pin'][1] - 110, 64, "#ffd23f", 8)
        if t > T_TILT: outline_text(c, "TILTED 23.4°", ex, ey + er + 110, 58, "#ffffff", 8)
    if T_SPACE + 0.3 < t < T_147: label(c, "CLOSEST POINT ALL YEAR", t, T_SPACE + 0.3, "#ffd23f", size=66)
    if T_147 <= t < T_JULY: label(c, "147,000,000 KM", t, T_147, "#ffd23f", size=86)
    if T_JULY <= t < T_FAST: label(c, "JULY: 152,000,000 KM", t, T_JULY, "#9fd0ff", size=72)
    if T_FAST <= t < T_303 - 0.2: label(c, "AND FASTER", t, T_FAST, "#ffffff", size=90)
    if T_303 - 0.2 <= t < T_TILT0: label(c, "30.3 KM EVERY SECOND", t, T_303 - 0.2, "#ff6b3d", size=70)
    if T_TILT0 + 0.3 <= t < T_TILT: label(c, "NOT THE DISTANCE...", t, T_TILT0 + 0.3, "#ffffff", size=80)
    if t >= T_TILT: label(c, "THE TILT", t, T_TILT, "#ffd23f", size=100)
    return surf

# ======================================================================= the one take
def zoom_surf(src, fx, fy, s, a=1.0):
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out)
    c.translate(fx, fy); c.scale(s, s); c.translate(-fx, -fy); c.set_source_surface(src, 0, 0); c.paint_with_alpha(a); return out
def through(A, B_, fx, fy, u):
    """dive into point (fx, fy) of A (it rushes at you, B is waiting inside)"""
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out)
    c.set_source_surface(zoom_surf(B_, W / 2, H / 2, lerp(0.7, 1.0, ease(u))), 0, 0); c.paint()
    r = lerp(40, 1400, ease(u))                                                 # B opens as a growing circle at the dive point; A outside it zooms away
    A2 = zoom_surf(A, fx, fy, 1 + 5 * ease(u))
    c.save(); c.rectangle(0, 0, W, H); c.arc_negative(fx + (W / 2 - fx) * ease(u), fy + (H / 2 - fy) * ease(u), r, 6.3, 0); c.clip(); c.set_source_surface(A2, 0, 0); c.paint(); c.restore()
    return out
TR = [(8.8, 9.25), (25.6, 26.05), (32.0, 32.45)]
def split(top, bot, t, wipe=0.0):
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out)
    k = ease((t - T_SPLIT) / 0.35); mid = lerp(H, H / 2, k) + (H / 2) * ease(wipe)
    c.save(); c.rectangle(0, 0, W, mid); c.clip(); c.set_source_surface(top, 0, -(H * 0.2) * k * (1 - ease(wipe))); c.paint(); c.restore()
    c.save(); c.rectangle(0, mid, W, H - mid); c.clip(); c.set_source_surface(bot, 0, H * 0.18 * k + H / 2 * ease(wipe)); c.paint(); c.restore()
    c.rectangle(0, mid - 7, W, 14); c.set_source_rgb(1, 1, 1); c.fill()
    if wipe < 0.05 and k > 0.9:
        outline_text(c, "FREEZING", 190, mid - 110, 64, "#9fd0ff", 9); outline_text(c, "BEACH DAY", 210, mid + 120, 64, "#ffd23f", 9)
        txt, tt = ("SAME PLANET", T_SPLIT) if t < T_SAMESUN else (("SAME SUN", T_SAMESUN) if t < T_SAMEDAY else ("SAME DAY", T_SAMEDAY))
        label(c, txt, t, tt, "#ffffff", y=mid + 30, size=84)
    return out

class Comp:
    name = 'perihelion2'; ambience = []
    def __init__(s, events): s.events = events
    def check(s, dur): return []
    def sound_events(s, dur):
        ev = list(s.events)
        for sc, a, b in ((ROOM, 0, T_SPACE), (BEACH, T_BEACH, T_SPLIT)):                  # footsteps only while that world is on screen
            for e in sc.sound_events(dur):
                if a <= e[0] < b and e[1] in ('floor', 'snow'): ev.append(e)
        return sorted(ev, key=lambda e: e[0])
    def draw(s, t):
        if t < TR[0][0]: surf, _ = ROOM.draw(t)
        elif t < TR[0][1]: A, _ = ROOM.draw(t); fx, fy = BAR.get('sun', (W / 2, H * 0.4)); surf = through(A, space_frame(t), fx, fy, (t - TR[0][0]) / (TR[0][1] - TR[0][0]))
        elif t < TR[1][0]: surf = space_frame(t)
        elif t < TR[1][1]: A = space_frame(TR[1][0]); fx, fy = BAR.get('pin', (W / 2, H / 2)); B_, _ = ROOM.draw(t); surf = through(A, B_, fx, fy, (t - TR[1][0]) / (TR[1][1] - TR[1][0]))
        elif t < TR[2][0]: surf, _ = ROOM.draw(t)
        elif t < TR[2][1]: A, _ = ROOM.draw(t); g = BAR.get('globe_bot', (W / 2, H / 2)); B_, _ = BEACH.draw(t); surf = through(A, B_, g[0], g[1], (t - TR[2][0]) / (TR[2][1] - TR[2][0]))
        elif t < T_SPLIT: surf, _ = BEACH.draw(t)
        elif t < T_END: top, _ = ROOM.draw(t); bot, _ = BEACH.draw(t); surf = split(top, bot, t, wipe=max(0.0, (t - (T_END - 0.35)) / 0.35))
        else: surf, _ = ROOM.draw(t)
        c = cairo.Context(surf)
        if t < T_SUN: label(c, "5,000,000 KM CLOSER", t, -1, "#ffd23f", size=86); outline_text(c, "TOMORROW", W / 2, 385, 62, "#ffffff", 8)
        elif t < T_JULYB: label(c, "...TO THE SUN", t, T_SUN, "#ffd23f", size=90)
        elif T_JUMP < t < T_PERI: label(c, "STILL IN 3 JUMPERS", t, T_JUMP, "#ffffff", size=82)
        if T_PERI < t < TR[0][0]: label(c, "PERIHELION", t, T_PERI, "#ffd23f", size=100)
        if T_LEAN < t < T_LOW: label(c, "OUR HALF LEANS AWAY", t, T_LEAN, "#ffd23f", size=74)
        if T_LOW < t < T_THIN: label(c, "SUN HIGH = STRONG", t, T_LOW, "#ffd23f", size=78)
        if T_THIN < t < TR[2][0]: label(c, "SUN LOW = SPREAD THIN", t, T_THIN, "#9fd0ff", size=72)
        if T_AUS < t < T_SPLIT: label(c, "AUSTRALIA, RIGHT NOW", t, T_AUS, "#ffd23f", size=72)
        if T_END + 0.1 < t < T_STILL: label(c, "5,000,000 KM CLOSER...", t, T_END + 0.1, "#ffd23f", size=72)
        if t > T_STILL: label(c, "...STILL IN 3 JUMPERS?", t, T_STILL, "#ffffff", size=70)
        return surf, c

# ------------------------------------------------------------------ sound: REAL recordings only, quiet under the voice
def tap(): return snd('orange hit soft 1', 0, 0.25)
EV = [(0.0, 'clothes ruffle 1', 0.25), (T_SUN - 0.1, 'woosh 2', 0.18), (T_SUN + 0.3, ('glass clink 1', 0, 0.5), 0.1),
      (T_JULYB, tap, 0.2), (T_J2 - 0.05, ('clothing movement 1', 0, 0.6), 0.4), (T_J3 - 0.05, ('clothing movement 2', 0, 0.6), 0.4),
      (T_JUMP, tap, 0.18), (T_PERI + 0.95, ('paper handled 1', 0, 0.5), 0.35), (T_PERI, tap, 0.18),
      (TR[0][0] - 0.1, 'woosh 1', 0.3), (T_SPACE + 0.3, tap, 0.15), (T_147, tap, 0.18), (T_JULY, 'woosh 12', 0.22), (T_FAST, 'woosh 10', 0.3),
      (T_303 - 0.2, tap, 0.18), (T_29, 'beep 2', 0.12), (T_TILT0, 'woosh 2', 0.2), (T_TILT, tap, 0.2),
      (TR[1][0] - 0.1, 'woosh 11', 0.3), (T_LEAN, tap, 0.18), (T_LOW - 0.1, 'light switch on', 0.4), (T_LOW, tap, 0.15), (T_THIN, tap, 0.15),
      (T_SPIN, 'woosh 13', 0.22), (T_SPIN + 0.15, 'light switch on', 0.3), (TR[2][0] - 0.1, 'woosh 1', 0.3),
      (T_BEACH, ('water sounds 1', 0, 3.0), 0.18), (T_BEACH + 3.0, ('water sounds 10', 0, 3.0), 0.15), (T_BEACH + 6.0, ('water sounds 11', 0, 2.0), 0.12),
      (T_BEACH + 0.3, tap, 0.15), (T_BEACH + 0.78, tap, 0.12), (T_BEACH + 1.3, tap, 0.1), (T_AUS, tap, 0.18),
      (T_SPLIT, 'woosh 2', 0.25), (T_SAMESUN, tap, 0.18), (T_SAMEDAY, tap, 0.18), (T_END - 0.3, 'woosh 1', 0.22), (T_STILL, 'clothes ruffle 1', 0.25)]
COMP = Comp(EV)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/peri2_fx.mp4"
    if out == 'check':
        ROOM.check(DUR); BEACH.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(COMP, DUR, '/tmp/peri2_sheet.png', every=float(sys.argv[2]) if len(sys.argv) > 2 else 0.5, cols=10); sys.exit()
    if out.endswith('.png'): surf, c = COMP.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    only = None
    if os.environ.get('ONLY'): a_, b_ = os.environ['ONLY'].split(','); only = [(float(a_), float(b_))]
    render(COMP, DUR, out, force=True, only=only)
