"""WatchLumo - 'Tomorrow Earth is closest to the sun... and you're freezing' (perihelion, post 2 Jan 2027).
vidIQ's script, Daniel voice. Three new worlds joined by zoom-through transitions:
  winter bedroom (bed + desk)  ->  space (orbit, speed, tilt)  ->  Australian beach  -> split screen -> bedroom."""
import sys, math, os
sys.path.insert(0, "/home/claude/kit")
from stage import *
import stage
import cairocffi as cairo
from sets25 import quad, wall_text
from sets26 import stick_line
from fx import burst

DUR = 43.3
# word times (s)
T_JUMP, T_PERI, T_SPACE, T_147, T_JULY, T_FAST, T_303, T_29, T_TILT0, T_TILT, T_BACK = 4.8, 7.28, 8.95, 11.68, 14.72, 17.1, 19.0, 21.6, 22.88, 25.1, 25.95
T_LEAN, T_LOW, T_THIN, T_BEACH, T_AUS, T_SPLIT, T_SAMESUN, T_SAMEDAY, T_END, T_STILL = 26.16, 28.16, 29.7, 32.3, 33.9, 35.5, 36.5, 37.45, 38.3, 41.1
SKIN = '#F5C9A3'
JST = dict(B.JAKE, top='#C8342F', top_d='#9E2622', skin=SKIN)          # red chunky jumper (the top one of three)

# ======================================================================= WORLD 1: winter bedroom
RX0, RX1, RZ = -3.0, 3.4, 6.0               # side walls, back wall
WIN = (-0.75, 0.75, 1.25, 2.35)             # window on the back wall (x0, x1, y0, y1)
rng = np.random.default_rng(11)
SNOW = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.5, 1.4)) for _ in range(70)]
def bedroom_bg(c, cam, t):
    BAR['t'] = t
    # back wall + side walls + floor
    quad(c, cam, RX0, 0, RX1, 3.0, RZ, hx("#8FA8C9"), lw=5)
    poly(c, cam, [(RX0, 0, -1), (RX0, 0, RZ), (RX0, 3.0, RZ), (RX0, 3.0, -1)], hx("#7C95B8"), lw=5)
    poly(c, cam, [(RX1, 0, -1), (RX1, 0, RZ), (RX1, 3.0, RZ), (RX1, 3.0, -1)], hx("#7891B4"), lw=5)
    poly(c, cam, [(RX0, 0, -1), (RX1, 0, -1), (RX1, 0, RZ), (RX0, 0, RZ)], hx("#9C7650"), lw=5)
    for k in range(-6, 8):                                                     # floorboards
        a, b = cam.P((k * 0.5, 0.001, 0.2)), cam.P((k * 0.5, 0.001, RZ)); c.move_to(*a); c.line_to(*b); c.set_source_rgba(0.35, 0.22, 0.12, 0.35); c.set_line_width(3); c.stroke()
    poly(c, cam, [(-1.9, 0.002, 2.6), (1.4, 0.002, 2.6), (1.4, 0.002, 4.2), (-1.9, 0.002, 4.2)], hx("#3F8F86"), lw=4)   # rug
    # skirting
    quad(c, cam, RX0, 0, RX1, 0.12, RZ - 0.01, hx("#EDEFF4"), lw=3)
    # window: outside = bright winter morning, LOW huge sun, snow falling
    x0, x1, y0, y1 = WIN; a, b = cam.P((x0, y1, RZ - 0.01)), cam.P((x1, y0, RZ - 0.01))
    c.save(); c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.clip()
    g = cairo.LinearGradient(0, a[1], 0, b[1]); g.add_color_stop_rgb(0, *hx("#9CC8F0")); g.add_color_stop_rgb(1, *hx("#F7E2B8")); c.set_source(g); c.paint()
    sp = (lerp(a[0], b[0], 0.62), lerp(a[1], b[1], 0.72)); w_ = b[0] - a[0]
    glow(c, sp[0], sp[1], w_ * 0.55, (1, 0.9, 0.55), 0.9); c.arc(*sp, w_ * 0.16, 0, 6.3); c.set_source_rgb(1, 0.97, 0.82); c.fill()
    for k in range(5):                                                         # snowy rooftops
        rx = lerp(a[0], b[0], k / 4.0); ry = lerp(a[1], b[1], 0.82 + 0.05 * (k % 2))
        c.rectangle(rx - w_ * 0.12, ry, w_ * 0.22, b[1] - ry); c.set_source_rgb(*hx("#6D7F9E")); c.fill()
        c.rectangle(rx - w_ * 0.13, ry - w_ * 0.03, w_ * 0.24, w_ * 0.04); c.set_source_rgb(1, 1, 1); c.fill()
    for (sx, sy, sp_) in SNOW:
        x = lerp(a[0], b[0], (sx + 0.04 * math.sin(t * sp_ + sy * 9)) % 1); y = lerp(a[1], b[1], (sy + t * 0.12 * sp_) % 1)
        c.arc(x, y, 3 + 3 * sp_, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    # frost creeping in from the corners
    for (cx, cy) in ((a[0], a[1]), (b[0], a[1]), (a[0], b[1]), (b[0], b[1])):
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, w_ * 0.45); g.add_color_stop_rgba(0, 1, 1, 1, 0.85); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.paint()
    c.restore()
    c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    m = cam.P(((x0 + x1) / 2, y1, RZ - 0.01)); n = cam.P(((x0 + x1) / 2, y0, RZ - 0.01)); c.move_to(*m); c.line_to(*n); c.set_line_width(7); c.stroke()
    m = cam.P((x0, (y0 + y1) / 2, RZ - 0.01)); n = cam.P((x1, (y0 + y1) / 2, RZ - 0.01)); c.move_to(*m); c.line_to(*n); c.stroke()
    quad(c, cam, x0 - 0.1, y0 - 0.1, x1 + 0.1, y0, RZ - 0.02, hx("#F2F2F2"), lw=4)          # sill
    for sx in (x0 - 0.38, x1 + 0.08):                                         # curtains
        quad(c, cam, sx, y0 - 0.25, sx + 0.3, y1 + 0.15, RZ - 0.03, hx("#5B4B8A"), lw=4)
    # calendar on the wall: JAN 3 circled
    cx0, cy0 = -2.2, 1.35
    quad(c, cam, cx0, cy0, cx0 + 0.62, cy0 + 0.78, RZ - 0.01, hx("#FFFFFF"), lw=4)
    quad(c, cam, cx0, cy0 + 0.6, cx0 + 0.62, cy0 + 0.78, RZ - 0.015, hx("#D63B3B"), lw=4)
    wall_text(c, cam, "JANUARY", cx0 + 0.31, cy0 + 0.69, RZ - 0.02, 0.1, "#ffffff")
    for r in range(3):
        for k in range(5):
            q = cam.P((cx0 + 0.08 + k * 0.115, cy0 + 0.47 - r * 0.15, RZ - 0.02)); num = r * 5 + k + 1
            c.select_font_face("Poppins", 0, 1); c.set_font_size(cam.f * 0.07 / (RZ - cam.z)); e = c.text_extents(str(num))
            c.move_to(q[0] - e[4] / 2, q[1]); c.set_source_rgb(*INK); c.show_text(str(num))
            if num == 3:
                c.arc(q[0], q[1] - e[3] / 2, cam.f * 0.065 / (RZ - cam.z), 0, 6.3); c.set_source_rgb(0.9, 0.15, 0.15); c.set_line_width(5); c.stroke()
    # radiator (cold!) with icicle
    quad(c, cam, 1.3, 0.25, 2.3, 0.85, RZ - 0.02, hx("#E6E9EF"), lw=4)
    for k in range(7):
        q0, q1 = cam.P((1.38 + k * 0.13, 0.3, RZ - 0.03)), cam.P((1.38 + k * 0.13, 0.8, RZ - 0.03)); c.move_to(*q0); c.line_to(*q1); c.set_source_rgba(0, 0, 0, 0.3); c.set_line_width(3); c.stroke()
    # poster: a planet
    quad(c, cam, -2.85, 0.9, -2.3, 1.2, RZ - 0.01, hx("#1E2A52"), lw=3) if False else None
    quad(c, cam, 2.55, 1.35, 3.15, 2.15, RZ - 0.01, hx("#1E2A52"), lw=4)
    q = cam.P((2.85, 1.75, RZ - 0.02)); r = cam.f * 0.17 / (RZ - cam.z); c.arc(*q, r, 0, 6.3); c.set_source_rgb(*hx("#F2A848")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.save(); c.translate(*q); c.scale(r * 1.7, r * 0.35); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#FFE08A")); c.set_line_width(4); c.stroke()
    # cold light pouring through the window onto the floor
    p1, p2, p3, p4 = cam.P((x0, y1, RZ)), cam.P((x1, y1, RZ)), cam.P((x1 + 0.6, 0.002, 3.4)), cam.P((x0 + 0.2, 0.002, 3.4))
    c.move_to(*p1); c.line_to(*p2); c.line_to(*p3); c.line_to(*p4); c.close_path(); c.set_source_rgba(1, 0.95, 0.8, 0.08); c.fill()

# bed along the back wall, under the window; Jake sits up in it
BX0, BX1, BZ0, BZ1, BH = -1.25, 1.25, 4.45, 5.75, 0.42
def bed_draw(c, cam, t):
    box(c, cam, BX0, 0, BZ0, BX1, BH - 0.08, BZ1, "#7A5235", 4)
    box(c, cam, BX0 + 0.04, BH - 0.08, BZ0 + 0.04, BX1 - 0.04, BH + 0.06, BZ1 - 0.02, "#F1EEF6", 3)
    box(c, cam, BX0 - 0.06, 0, BZ1 - 0.06, BX1 + 0.06, 1.05, BZ1, "#7A5235", 4)                    # headboard
    box(c, cam, -0.9, BH + 0.06, BZ1 - 0.35, 0.9, BH + 0.36, BZ1 - 0.08, "#FFFFFF", 4)                  # bolster pillow
BED = Thing('bed', BX0 - 0.06, BZ0, BX1 + 0.06, BZ1, bed_draw, 0, 1.05); BED.floor = True
def duvet_h(t): return 0.78 if t > T_END - 0.2 else 0.58          # at the end it's pulled right up to his chin
def duvet_draw(c, cam, t):
    h = duvet_h(t); z0 = BZ0 - 0.02
    poly(c, cam, [(BX0, BH - 0.15, z0), (BX1, BH - 0.15, z0), (BX1, h, z0), (BX0, h, z0)], hx("#3F7CC4"), lw=5)
    poly(c, cam, [(BX0, h, z0), (BX1, h, z0), (BX1, h - 0.05, z0 + 0.35), (BX0, h - 0.05, z0 + 0.35)], hx("#5B97DE"), lw=4)
    for k in range(5):                                                           # snowflake pattern on the duvet
        q = cam.P((BX0 + 0.3 + k * 0.48, BH + 0.02 + 0.08 * (k % 2), z0 - 0.005)); r = cam.f * 0.05 / (z0 - cam.z)
        for j in range(3):
            ang = j * math.pi / 3; c.move_to(q[0] - r * math.cos(ang), q[1] - r * math.sin(ang)); c.line_to(q[0] + r * math.cos(ang), q[1] + r * math.sin(ang))
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(3); c.stroke()
DUVET = Thing('duvet', BX0, BZ0 - 0.04, BX1, BZ0, duvet_draw, 0, 0.8); DUVET.solid = False; DUVET.see_through = True

# desk on the right with a tilted globe and a torch
DX0, DX1, DZ0, DZ1, DH = 1.55, 2.95, 4.2, 5.0, 0.76
GX, GY, GZ, GR = 2.55, DH + 0.42, 4.65, 0.2
def desk_draw(c, cam, t):
    box(c, cam, DX0, DH - 0.06, DZ0, DX1, DH, DZ1, "#B98652", 4)
    for lx in (DX0 + 0.05, DX1 - 0.1): box(c, cam, lx, 0, DZ0 + 0.05, lx + 0.06, DH - 0.06, DZ0 + 0.11, "#8A6038", 3)
    # globe on a stand, axis TILTED
    base = cam.P((GX, DH, GZ)); top = cam.P((GX, GY, GZ)); r = cam.f * GR / (GZ - cam.z)
    stick_line(c, base, cam.P((GX, DH + 0.15, GZ)), "#6F5236", r * 0.12)
    c.save(); c.translate(base[0], base[1]); c.scale(r * 0.6, r * 0.15); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#6F5236")); c.fill()
    tilt = math.radians(23.4)
    c.save(); c.translate(*top); c.rotate(tilt)
    c.move_to(0, -r * 1.35); c.line_to(0, r * 1.35); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*hx("#3C8FD8")); c.fill_preserve(); c.save(); c.clip()
    spin = t * 0.4
    for (u, v, s_) in ((0.2, -0.45, 0.35), (-0.35, -0.2, 0.3), (0.45, 0.35, 0.28), (-0.15, 0.4, 0.22)):   # continents
        c.save(); c.translate(r * (((u + spin) % 2) - 1), r * v); c.scale(r * s_, r * s_ * 0.7); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#4FB36A")); c.fill()
    c.move_to(-r, 0); c.line_to(r, 0); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(2); c.stroke()
    c.restore(); c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.arc(0, 0, r * 1.12, math.pi * 0.95, math.pi * 2.05); c.set_source_rgb(*hx("#C9A24A")); c.set_line_width(4); c.stroke()     # meridian ring
    c.restore()
    BAR['globe'] = top; BAR['globe_r'] = r
    # the torch's light patch on the desk top (straight = small & bright, slanted = big & faint)
    k = BAR.get('beam', 0.0)
    if k > 0:
        slant = BAR.get('slant', 0.0); px, pz = DX0 + 0.45, DZ0 + 0.35
        w = 0.11 + 0.32 * slant; d = 0.11 + 0.05 * slant
        q = cam.P((px + 0.12 * slant, DH + 0.001, pz)); rx = cam.f * w / (pz - cam.z); ry = cam.f * d / (pz - cam.z) * 0.55
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        g.add_color_stop_rgba(0, 1, 1, 0.85, k * (1.0 - 0.55 * slant)); g.add_color_stop_rgba(0.8, 1, 0.95, 0.65, k * (0.95 - 0.55 * slant)); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.save(); c.translate(*q); c.scale(rx, ry); c.set_source(g); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()
        BAR['patch'] = (q, rx, ry)
DESK = Thing('desk', DX0, DZ0, DX1, DZ1, desk_draw, 0, DH + 0.7)

# ------------------------------------------------------------------ Jake in bed (scene A) and at the desk (scene B)
BAR = {}
def chest(a, t, dx=0.0):
    x, z, _, _ = a.pos(t); return (x + dx, a.yat(t) + 0.42, z - 0.12)
def bed_poses(t, moving, facing):
    shiver = 2.5 * math.sin(t * 38)
    if t < T_JUMP:                                   # shivering, hugging himself
        p = dict(pose('sit', t), facing=0, bob=150, exp='scared', look=(0.3 * math.sin(t * 2), -0.2), tilt=shiver)
        p['reach'] = {0: chest(JAKE_A, t, 0.08), 1: chest(JAKE_A, t, -0.08)}; return p
    if t < T_PERI:                                   # tugs at his jumpers: look, three!
        u = (t - T_JUMP); f = math.sin(u * 7)
        return dict(pose('sit', t), facing=0, bob=150, arms=((40 + 25 * f, 120), (40 - 25 * f, 120)), exp='shock', look=(0, 0.6), tilt=shiver)
    if t > 9.3 and t < T_END:                        # (seen in the split screen) shivering, hugging himself
        p = dict(pose('sit', t), facing=0, bob=150, exp='scared', look=(0.2, -0.1), tilt=shiver)
        p['reach'] = {0: chest(JAKE_A, t, 0.08), 1: chest(JAKE_A, t, -0.08)}; return p
    if t < T_END:                                    # points at the calendar
        return dict(pose('sit', t), facing=-1, bob=150, arms=((100, 0), (25, 30)), exp='idle', look=(-1, -0.4), tilt=shiver * 0.5)
    if t < T_STILL:                                  # under the duvet to the chin, to camera
        return dict(pose('sit', t), facing=0, bob=150, arms=((20, 20), (20, 20)), exp='worried', look=(0, 0), tilt=shiver)
    return dict(pose('sit', t), facing=0, bob=150, arms=((20, 20), (20, 20)), exp='shock', look=(0, 0), tilt=shiver * 0.6)
JAKE_A = Actor('Jake', JST, [(0, 0.0, BZ0 + 0.55), (DUR + 1, 0.0, BZ0 + 0.55)], poses=bed_poses, hero=True, step=None)
JAKE_A.yoff = lambda t: BH + 0.02

def desk_poses(t, moving, facing):
    shiver = 1.5 * math.sin(t * 38)
    if t < T_LOW:                                    # points at the globe's tilted axis
        return dict(pose('idle', t), facing=1, arms=((14, 20), (100, 10)), exp='idle', look=(1, -0.3), tilt=shiver)
    p = dict(pose('idle', t), facing=1, arms=((14, 20), (60, 30)), exp='shock' if t > T_THIN + 0.3 else 'idle', look=(1, 0.7), tilt=shiver)
    x, z, _, _ = JAKE_B.pos(t)
    p['reach'] = {1: (x + 0.62, DH + 0.22, z - 0.05)}; p['reach_w'] = min(1, (t - T_LOW) / 0.25); return p
def torch(c, x, y, sc):
    t = BAR['t']; slant = BAR.get('slant', 0.0); ang = math.radians(90 - 62 * slant)          # 90 = pointing straight down
    c.save(); c.translate(x, y); c.rotate(-ang + math.pi / 2)
    L, w = 120 * sc, 34 * sc
    c.rectangle(-w / 2, 0, w, L); c.set_source_rgb(*hx("#2B2F3A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.rectangle(-w * 0.7, L, w * 1.4, 22 * sc); c.set_source_rgb(*hx("#C9CED8")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    tip = c.user_to_device(0, L + 22 * sc); c.restore(); BAR['tip'] = tip
JAKE_B = Actor('Jake', JST, [(0, 1.0, 4.35), (DUR + 1, 1.0, 4.35)], poses=desk_poses, hero=True, step=None)
JAKE_B.props = [(T_LOW, T_BEACH + 1, 1, torch)]

def breath(c, a, t, k=1.0):
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    for j in range(3):
        u = ((t * 0.55) + j / 3) % 1
        c.arc(hx_ + (40 + 160 * u) * s, hy_ + (70 - 60 * u) * s, (14 + 40 * u) * s, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.55 * (1 - u) * k); c.fill()
def collars(c, a, t):
    """three jumpers: three chunky collars stacked at the neck"""
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc; p = a.pose_at(t); fy = (p.get('facing', 0) or 0)
    for j, col in enumerate(("#3E9C5A", "#F2C94C", "#C8342F")):
        y = hy_ + (128 - j * 13) * s
        c.save(); c.translate(hx_ + fy * 6 * s, y + 6 * s); c.scale((74 - j * 6) * s, 17 * s); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()

def bed_overlay(c, cam, t, sc_):
    breath(c, JAKE_A, t)
    if t < T_END and t > 0: pass
    BAR['bedwin'] = cam.P((0.0, 1.8, RZ))
def bed_fg(c, cam, t): collars(c, JAKE_A, t)
CAM_A = FollowCam(JAKE_A, frac=0.46, sx=0.5, eye=1.25, f=1100, stiff=4.0, cues=[
    (T_JUMP - 0.1, dict(frac=0.56, sx=0.5, eye=1.2, k=6.0)),                              # close on the three jumpers
    (T_PERI - 0.15, {'at': (-1.4, 4.9, 0.95), 'frac': 0.36, 'sx': 0.5, 'eye': 0.85, 'k': 5.0}),   # calendar + Jake pointing
    (8.4, {'at': (0.0, 5.2, 1.2), 'frac': 0.48, 'eye': 0.55, 'k': 7.0}),                       # push to the window (zoom through)
    (T_SPLIT - 0.4, dict(frac=0.46, sx=0.5, eye=1.25, k=12.0))])                                 # the ending: same as frame 1
BEDROOM = Scene(bedroom_bg, [BED, DUVET, DESK], [JAKE_A], CAM_A, overlay=bed_overlay, foreground=bed_fg, name='peri_bed')

def desk_overlay(c, cam, t, sc_):
    breath(c, JAKE_B, t, 0.8)
    if T_LOW < t < T_BEACH and 'tip' in BAR and 'patch' in BAR:          # the torch beam
        (q, rx, ry) = BAR['patch']; tip = BAR['tip']; slant = BAR.get('slant', 0)
        c.move_to(*tip); c.line_to(q[0] - rx, q[1]); c.line_to(q[0] + rx, q[1]); c.close_path()
        c.set_source_rgba(1, 0.95, 0.7, 0.28 - 0.12 * slant); c.fill()
    if False:                       # arrow along the tilted axis
        g = BAR['globe']; r = BAR['globe_r']; a = math.radians(23.4)
        x0, y0 = g[0] + math.sin(a) * r * 1.5, g[1] - math.cos(a) * r * 1.5; x1, y1 = g[0] + math.sin(a) * r * 2.6, g[1] - math.cos(a) * r * 2.6
        outline_text(c, "YOU", x1 + 70, y1 - 30, 56, "#ffd23f", 8)
        c.move_to(x1 + 30, y1 - 5); c.line_to(x0 + 10, y0 - 10); c.set_source_rgb(1, 0.82, 0.25); c.set_line_width(8); c.stroke()
def desk_fg(c, cam, t): collars(c, JAKE_B, t)
CAM_B = FollowCam(JAKE_B, frac=0.36, sx=0.36, eye=1.1, f=1100, stiff=4.0, cues=[
    
    (T_LOW - 0.2, dict(frac=0.40, sx=0.30, eye=1.25, k=4.0)),
    (T_THIN, dict(frac=0.42, sx=0.28, eye=1.3, k=3.0)),
    (31.4, {'at': (GX, GZ, GY - 0.35), 'frac': 0.55, 'eye': 0.35, 'k': 6.0})])
CAM_B.cues = [(0, {'at': (1.45, 4.5), 'frac': 0.30, 'eye': 1.45, 'k': 8.0}), (T_LOW - 0.2, {'at': (1.4, 4.45), 'frac': 0.35, 'eye': 1.6, 'k': 4.0}),
              (31.3, {'at': (GX, GZ, GY - 0.35), 'frac': 0.6, 'eye': 0.35, 'k': 6.0})]               # push into the globe
def beam_state(t):
    BAR['beam'] = 0.0 if t < T_LOW else min(1, (t - T_LOW) / 0.2); BAR['slant'] = ease((t - T_THIN) / 0.8)
DESKSC = Scene(lambda c, cam, t: (beam_state(t), bedroom_bg(c, cam, t)), [BED, DUVET, DESK], [JAKE_B], CAM_B, overlay=desk_overlay, foreground=desk_fg, name='peri_desk')

# ======================================================================= WORLD 3: the beach (Australia)
MST = dict(B.JAKE, top='#FFD23F', top_d='#D9B12E', hair='#2A1D16', hair_d='#1A120D', skin='#C98D62', legs='#C98D62', shoe='#FF6FB0', sole='#E0559A')
rng2 = np.random.default_rng(5)
SHELLS = [(rng2.uniform(-6, 7), rng2.uniform(1.5, 9), rng2.uniform(0, 1)) for _ in range(40)]
def beach_bg(c, cam, t):
    g = cairo.LinearGradient(0, 0, 0, H * 0.45); g.add_color_stop_rgb(0, *hx("#2E8BE6")); g.add_color_stop_rgb(1, *hx("#9ED8FF")); c.rectangle(0, 0, W, H * 0.46); c.set_source(g); c.fill()
    sp = (W * 0.78, H * 0.12); glow(c, *sp, 260, (1, 0.95, 0.6), 0.9); c.arc(*sp, 85, 0, 6.3); c.set_source_rgb(1, 0.97, 0.7); c.fill()
    for (x, y, s) in ((-8, 6, 2.0), (4, 7, 2.6), (12, 6.5, 1.8)):
        p = cam.P((x + t * 0.1, y, 40)); r = cam.f * s / (40 - cam.z)
        for dx in (-0.6, 0, 0.6): c.arc(p[0] + dx * r, p[1], r * 0.55, 0, 6.3)
        c.set_source_rgb(1, 1, 1); c.fill()
    poly(c, cam, [(cam.x - 80, 0, 60), (cam.x + 80, 0, 60), (cam.x + 80, 0, 11), (cam.x - 80, 0, 11)], hx("#1F9BD1"), ol=False)       # sea
    for k in range(6):                                                         # waves rolling in
        z = 11 + ((k * 2.2 - t * 0.9) % 13)
        a, b = cam.P((cam.x - 40, 0.002, z)), cam.P((cam.x + 40, 0.002, z)); c.move_to(*a); c.line_to(*b)
        c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(max(2, 60 / (z - cam.z))); c.stroke()
    zf = 10.6 + 0.4 * math.sin(t * 1.3)                                        # foam line
    poly(c, cam, [(cam.x - 80, 0.001, zf + 0.5), (cam.x + 80, 0.001, zf + 0.5), (cam.x + 80, 0.001, zf), (cam.x - 80, 0.001, zf)], hx("#E9F8FF"), ol=False)
    poly(c, cam, [(cam.x - 80, 0, zf), (cam.x + 80, 0, zf), (cam.x + 80, 0, cam.z + 0.3), (cam.x - 80, 0, cam.z + 0.3)], hx("#F2D49B"), ol=False)  # sand
    for (x, z, v) in SHELLS:
        if z < cam.z + 0.5: continue
        q = cam.P((x, 0.002, z)); r = cam.f * 0.04 / (z - cam.z); c.arc(*q, r, 0, 6.3); c.set_source_rgb(*hx("#E8B98A" if v < 0.5 else "#FFFFFF")); c.fill()
    # palm tree (left) + umbrella + towel
    base, top = cam.P((-2.6, 0, 6.5)), cam.P((-2.2, 3.4, 6.5)); s = cam.f / (6.5 - cam.z)
    c.move_to(*base); c.curve_to(base[0] + 0.3 * s, base[1] - 1.5 * s, top[0] - 0.2 * s, top[1] + 0.8 * s, *top); c.set_source_rgb(*INK); c.set_line_width(0.28 * s); c.stroke_preserve()
    c.set_source_rgb(*hx("#9A6A3A")); c.set_line_width(0.2 * s); c.stroke()
    for k in range(6):
        a = -2.6 + k * 0.85 + 0.08 * math.sin(t * 2 + k); e = (top[0] + math.cos(a) * 1.3 * s, top[1] + math.sin(a) * 0.9 * s + 0.4 * s)
        c.move_to(*top); c.curve_to(top[0] + math.cos(a) * 0.6 * s, top[1] - 0.4 * s, e[0], e[1] - 0.3 * s, *e); c.set_source_rgb(*INK); c.set_line_width(0.2 * s); c.stroke_preserve()
        c.set_source_rgb(*hx("#3FA64F")); c.set_line_width(0.13 * s); c.stroke()
    poly(c, cam, [(-0.6, 0.003, 4.1), (0.9, 0.003, 4.1), (0.9, 0.003, 5.0), (-0.6, 0.003, 5.0)], hx("#FF6FB0"), lw=4)       # towel
    for k in range(3): poly(c, cam, [(-0.6 + k * 0.5, 0.004, 4.1), (-0.35 + k * 0.5, 0.004, 4.1), (-0.35 + k * 0.5, 0.004, 5.0), (-0.6 + k * 0.5, 0.004, 5.0)], hx("#FFFFFF"), ol=False)
def umbrella_draw(c, cam, t):
    x, z = 1.25, 5.4; base, top = cam.P((x, 0, z)), cam.P((x, 1.7, z)); s = cam.f / (z - cam.z)
    stick_line(c, base, top, "#EDEDED", 0.06 * s)
    for k in range(6):
        a0, a1 = math.pi + k * math.pi / 6, math.pi + (k + 1) * math.pi / 6
        c.move_to(*top); c.line_to(top[0] + math.cos(a0) * 1.0 * s, top[1] + 0.35 * s + math.sin(a0) * 0.35 * s); c.line_to(top[0] + math.cos(a1) * 1.0 * s, top[1] + 0.35 * s + math.sin(a1) * 0.35 * s); c.close_path()
        c.set_source_rgb(*hx("#FF4D4D" if k % 2 else "#FFFFFF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
UMB = Thing('umbrella', 1.15, 5.3, 1.35, 5.5, umbrella_draw, 0, 2.2); UMB.solid = False; UMB.see_through = True
def mia_poses(t, moving, facing):
    if t < T_SPLIT: return dict(pose('sit', t), facing=0, bob=150, arms=((25, 30), (150 + 10 * math.sin(t * 9), 20)), exp='happy', look=(0, 0))   # waves
    return dict(pose('sit', t), facing=1, bob=150, arms=((25, 30), (60, 120)), exp='happy', look=(1, -0.2))
def icecream(c, x, y, sc):
    c.move_to(x - 16 * sc, y - 4 * sc); c.line_to(x + 16 * sc, y - 4 * sc); c.line_to(x, y + 46 * sc); c.close_path(); c.set_source_rgb(*hx("#E0A45A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.arc(x, y - 18 * sc, 20 * sc, 0, 6.3); c.set_source_rgb(*hx("#FF9EC4")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
def shades(c, x, y, sc, rot):
    for dx in (-30, 30):
        c.save(); c.translate(x + dx * sc, y - 6 * sc); c.scale(26 * sc, 18 * sc); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(0.08, 0.08, 0.12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.move_to(x - 6 * sc, y - 8 * sc); c.line_to(x + 6 * sc, y - 8 * sc); c.set_line_width(5); c.stroke()
MIA = Actor('Mia', MST, [(0, 0.15, 4.55), (DUR + 1, 0.15, 4.55)], poses=mia_poses, hero=True, step=None)
MIA.props = [(0, DUR, 1, icecream), (0, DUR, 'head', shades)]
CAM_C = FollowCam(MIA, frac=0.36, sx=0.5, eye=1.0, f=1100, stiff=4.0, cues=[(T_AUS, dict(frac=0.40, sx=0.5, eye=0.9, k=2.0))])
BEACH = Scene(beach_bg, [UMB], [MIA], CAM_C, name='peri_beach')

# ======================================================================= WORLD 2: space (drawn directly)
rng3 = np.random.default_rng(2)
STARS = [(rng3.uniform(0, W), rng3.uniform(0, H), rng3.uniform(1, 3.2), rng3.uniform(0, 6.3)) for _ in range(260)]
OC, OA, OB = (640, 960), 390, 320                      # orbit (eccentricity exaggerated, labelled)
FOC = math.sqrt(OA * OA - OB * OB); SUN = (OC[0] - FOC, OC[1])
def opos(th): return (OC[0] + OA * math.cos(th), OC[1] + OB * math.sin(th))
def earth_th(t):
    if t < T_147: return math.pi - 1.3 * (1 - ease((t - T_SPACE) / (T_147 - T_SPACE - 0.3)))
    if t < T_JULY: return math.pi
    if t < T_FAST: return math.pi + math.pi * ease((t - T_JULY) / 1.2)
    return 2 * math.pi + math.pi * ease((t - T_FAST) / 0.8)
def draw_earth(c, x, y, r, t, tilt=0.0, night=True):
    c.save(); c.translate(x, y); c.rotate(tilt)
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*hx("#2F7FD6")); c.fill_preserve(); c.save(); c.clip()
    for (u, v, s_) in ((0.1, -0.5, 0.38), (-0.45, -0.15, 0.3), (0.5, 0.25, 0.3), (-0.1, 0.5, 0.25), (0.75, -0.2, 0.2)):
        c.save(); c.translate(r * (((u + t * 0.05) % 2) - 1), r * v); c.scale(r * s_, r * s_ * 0.7); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#4FB36A")); c.fill()
    c.save(); c.translate(0, -r * 0.92); c.scale(r * 0.5, r * 0.15); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    if night:
        c.save(); c.rotate(-tilt); c.arc(0, 0, r, 0, 6.3); c.clip(); c.rectangle(0, -r, r * 1.05, 2 * r); c.set_source_rgba(0.02, 0.03, 0.12, 0.55); c.fill(); c.restore()
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*INK); c.set_line_width(max(3, r * 0.05)); c.stroke()
    c.restore()
def speedo(c, x, y, t, v_now, ghost=None):
    R = 170
    c.arc(x, y, R, math.pi, 2 * math.pi); c.line_to(x - R, y); c.set_source_rgba(0.08, 0.1, 0.25, 0.92); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.stroke()
    for k in range(7):
        a = math.pi + k * math.pi / 6; c.move_to(x + math.cos(a) * R * 0.82, y + math.sin(a) * R * 0.82); c.line_to(x + math.cos(a) * R * 0.95, y + math.sin(a) * R * 0.95); c.set_line_width(5); c.stroke()
    def needle(v, col, w):
        a = math.pi + math.pi * (v - 26) / 6; c.move_to(x, y); c.line_to(x + math.cos(a) * R * 0.8, y + math.sin(a) * R * 0.8); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    if ghost: needle(ghost, (0.6, 0.7, 0.9), 8)
    needle(v_now, (1, 0.35, 0.2), 11)
    outline_text(c, "%.1f KM/S" % v_now, x, y + 60, 54, "#ffffff", 8)
def space_frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(*hx("#070A1E")); c.paint()
    g = cairo.RadialGradient(W * 0.3, H * 0.5, 0, W * 0.3, H * 0.5, H * 0.8); g.add_color_stop_rgba(0, 0.25, 0.12, 0.45, 0.5); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
    zoom = 1.0; zc = (W / 2, H / 2)
    if T_FAST + 0.8 < t < T_TILT0:                                                  # follow the racing Earth, zoomed
        k = ease((t - T_FAST - 0.8) / 0.6); zoom = 1 + 1.3 * k; e = opos(earth_th(t)); zc = (lerp(W / 2, e[0], k), lerp(H / 2, e[1], k))
    for (x, y, r, ph) in STARS:
        sx = (x - zc[0]) * (1 + (zoom - 1) * 0.2) + W / 2; sy = (y - zc[1]) * (1 + (zoom - 1) * 0.2) + H / 2
        c.arc(sx % W, sy % H, r, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(t * 2 + ph)); c.fill()
    if t < T_TILT0:
        c.save(); c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.translate(-zc[0], -zc[1])
        c.save(); c.translate(*OC); c.scale(OA, OB); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_dash([18, 14]); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(4); c.stroke(); c.set_dash([])
        glow(c, SUN[0], SUN[1], 260, (1, 0.75, 0.3), 0.9); c.arc(*SUN, 95, 0, 6.3); c.set_source_rgb(1, 0.82, 0.3); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        for (th, txt) in ((math.pi, "JAN"), (0.0, "JUL")):
            q = opos(th); outline_text(c, txt, q[0] + (-10 if th else -40), q[1] + 110, 46, "#ffffff", 7)
        th = earth_th(t); e = opos(th)
        if T_147 - 0.3 < t < T_FAST + 0.2:                                           # the distance line
            c.move_to(*SUN); c.line_to(*e); c.set_source_rgb(1, 0.85, 0.3); c.set_line_width(7); c.stroke()
        if t > T_FAST:                                                                # speed lines behind Earth
            for k in range(7):
                d = 30 + k * 26; tht = th - d / 330.0; q = opos(tht)
                c.move_to(*q); c.line_to(*opos(tht - 0.12)); c.set_source_rgba(1, 1, 1, 0.7 - k * 0.08); c.set_line_width(10 - k); c.stroke()
        draw_earth(c, e[0], e[1], 62, t)
        c.restore()
        outline_text(c, "(not to scale)", W / 2, H - 120, 36, "#9fb2d8", 5)
        if T_FAST + 1.4 < t < T_TILT0:
            v = 29.3 + 1.0 * ease((t - T_FAST - 1.4) / 0.8); speedo(c, W / 2, H - 330, t, min(30.3, v), ghost=29.3 if t > T_29 else None)
            if t > T_29: outline_text(c, "JULY: 29.3", W / 2 - 230, H - 470, 40, "#9fb2d8", 6)
    else:                                                                              # THE TILT: big Earth lit from the left
        k = ease((t - T_TILT0) / 0.7); sx = lerp(-200, -60, k)
        glow(c, sx, H * 0.5, 520, (1, 0.75, 0.3), 0.95); c.arc(sx, H * 0.5, 230, 0, 6.3); c.set_source_rgb(1, 0.82, 0.3); c.fill()
        ex, ey, er = W * 0.62, H * 0.52, 300; tilt = math.radians(23.4) * ease((t - T_TILT0 - 0.3) / 1.2)
        for j in range(9):                                                             # parallel sunlight
            y = ey - er * 1.1 + j * er * 0.275; c.move_to(170, y); c.line_to(ex - math.sqrt(max(0, er * er - (y - ey) ** 2)) - 4, y)
            c.set_source_rgba(1, 0.9, 0.5, 0.55); c.set_line_width(6); c.stroke()
        draw_earth(c, ex, ey, er, t, tilt=tilt)
        c.save(); c.translate(ex, ey); c.rotate(tilt); c.move_to(0, -er * 1.3); c.line_to(0, er * 1.3); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.set_dash([20, 12]); c.stroke(); c.set_dash([])
        yp = (-er * 0.62 * math.sin(math.radians(50)) * 1.2 - 40, -er * 0.75)                                         # "YOU" pin in the northern half
        px, py = -er * 0.35, -er * 0.62
        c.move_to(px, py); c.line_to(px - 18, py - 50); c.line_to(px + 18, py - 50); c.close_path(); c.set_source_rgb(1, 0.3, 0.3); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.arc(px, py - 58, 22, 0, 6.3); c.set_source_rgb(1, 0.3, 0.3); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        BAR['pin'] = c.user_to_device(px, py - 30); c.restore()
        outline_text(c, "YOU", BAR['pin'][0] - 10, BAR['pin'][1] - 100, 58, "#ffd23f", 8)
        if t > T_TILT: outline_text(c, "23.4°", ex + 140, ey - er - 60, 56, "#ffffff", 8)
    # labels
    if T_SPACE + 0.2 < t < T_147: label(c, "CLOSEST POINT ALL YEAR", t, T_SPACE + 0.2, "#ffd23f", size=66)
    if T_147 <= t < T_JULY: label(c, "147,000,000 KM", t, T_147, "#ffd23f", size=86)
    if T_JULY <= t < T_FAST: label(c, "JULY: 152,000,000 KM", t, T_JULY, "#9fd0ff", size=72)
    if T_303 - 0.2 <= t < T_TILT0: label(c, "30.3 KM EVERY SECOND", t, T_303 - 0.2, "#ff6b3d", size=70)
    if t >= T_TILT: label(c, "IT'S THE TILT", t, T_TILT, "#ffd23f", size=90)
    return surf

# ======================================================================= the one take: worlds joined by zoom-throughs
def zoom_surf(src, fx, fy, s, a=1.0):
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out)
    c.translate(fx, fy); c.scale(s, s); c.translate(-fx, -fy); c.set_source_surface(src, 0, 0); c.paint_with_alpha(a); return out
def through(A, B, fx, fy, u):
    """dive into point (fx, fy) of A, coming out into B"""
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out)
    c.set_source_surface(zoom_surf(B, W / 2, H / 2, lerp(0.55, 1.0, ease(u))), 0, 0); c.paint()
    c.set_source_surface(zoom_surf(A, fx, fy, 1 + 9 * u ** 2.2), 0, 0); c.paint_with_alpha(max(0.0, 1 - u ** 1.6))
    return out
def win_point(): return BAR.get('bedwin', (W / 2, H * 0.45))
TR = [(8.75, 9.25), (25.75, 26.2), (32.0, 32.45), (38.05, 38.45)]
def split(top, bot, t):
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out)
    k = ease((t - T_SPLIT) / 0.4)
    c.save(); c.rectangle(0, 0, W, H / 2); c.clip(); c.set_source_surface(top, 0, -H * 0.2 * k); c.paint(); c.restore()
    c.save(); c.rectangle(0, H / 2, W, H / 2); c.clip(); c.set_source_surface(bot, 0, H * 0.2 * k); c.paint(); c.restore()
    c.rectangle(0, H / 2 - 6, W, 12); c.set_source_rgb(1, 1, 1); c.fill()
    outline_text(c, "FREEZING", W - 190, H / 2 - 90, 52, "#9fd0ff", 8); outline_text(c, "BEACH DAY", W - 200, H / 2 + 110, 52, "#ffd23f", 8)
    txt = "SAME PLANET" if t < T_SAMESUN else ("SAME SUN" if t < T_SAMEDAY else "SAME DAY")
    tt = T_SPLIT if t < T_SAMESUN else (T_SAMESUN if t < T_SAMEDAY else T_SAMEDAY)
    label(c, txt, t, tt, "#ffd23f", y=H / 2 + 30, size=84)
    return out

class Comp:
    name = 'perihelion'; ambience = []
    def __init__(s, events): s.events = events
    def check(s, dur):
        rep = []
        for (sc, a, b) in ((BEDROOM, 0, 8.4), (BEDROOM, T_END, dur), (DESKSC, T_BACK, 31.4), (BEACH, T_BEACH, dur)):
            print('--', sc.name, a, b); rep += sc.check(dur) and [] or []
        return []
    def sound_events(s, dur): return sorted(s.events, key=lambda e: e[0])
    def draw(s, t):
        if t < TR[0][0]: surf, c = BEDROOM.draw(t)
        elif t < TR[0][1]: A, _ = BEDROOM.draw(t); fx, fy = win_point(); surf = through(A, space_frame(t), fx, fy, (t - TR[0][0]) / (TR[0][1] - TR[0][0]))
        elif t < TR[1][0]: surf = space_frame(t)
        elif t < TR[1][1]: A = space_frame(TR[1][0]); fx, fy = BAR.get('pin', (W / 2, H / 2)); B_, _ = DESKSC.draw(t); surf = through(A, B_, fx, fy, (t - TR[1][0]) / (TR[1][1] - TR[1][0]))
        elif t < TR[2][0]: surf, c = DESKSC.draw(t)
        elif t < TR[2][1]: A, _ = DESKSC.draw(t); g = BAR.get('globe', (W / 2, H / 2)); B_, _ = BEACH.draw(t); surf = through(A, B_, g[0] - 20, g[1] + 40, (t - TR[2][0]) / (TR[2][1] - TR[2][0]))
        elif t < T_SPLIT: surf, c = BEACH.draw(t)
        elif t < TR[3][0]: top, _ = BEDROOM.draw(t); bot, _ = BEACH.draw(t); surf = split(top, bot, t)
        elif t < TR[3][1]:
            top, _ = BEDROOM.draw(t); bot, _ = BEACH.draw(t); A = split(top, bot, TR[3][0]); B_, _ = BEDROOM.draw(t)
            u = ease((t - TR[3][0]) / (TR[3][1] - TR[3][0])); out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(out)
            c.set_source_surface(B_, 0, 0); c.paint(); c.set_source_surface(A, 0, 0); c.paint_with_alpha(1 - u); surf = out
        else: surf, c = BEDROOM.draw(t)
        c = cairo.Context(surf)
        # bedroom labels (drawn on the final frame so transitions carry them)
        if t < 4.7: label(c, "5,000,000 KM CLOSER", t, -1, "#ffd23f", size=86); outline_text(c, "TOMORROW", W / 2, 380, 60, "#ffffff", 8)
        if T_JUMP < t < T_PERI: label(c, "STILL IN 3 JUMPERS", t, T_JUMP, "#ffffff", size=82)
        if T_PERI < t < 8.8: label(c, "PERIHELION", t, T_PERI, "#ffd23f", size=100)
        if T_LEAN < t < T_LOW: label(c, "OUR HALF LEANS AWAY", t, T_LEAN, "#ffd23f", size=74)
        if T_LOW < t < T_THIN: label(c, "SUN HIGH = HOT SPOT", t, T_LOW, "#ffd23f", size=74)
        if T_THIN < t < 32.0: label(c, "SUN LOW = SPREAD THIN", t, T_THIN, "#9fd0ff", size=72)
        if T_AUS < t < T_SPLIT: label(c, "AUSTRALIA, SAME DAY", t, T_AUS, "#ffd23f", size=72)
        if T_END + 0.1 < t < T_STILL: label(c, "5,000,000 KM CLOSER...", t, T_END + 0.1, "#ffd23f", size=72)
        if t > T_STILL: label(c, "...STILL IN 3 JUMPERS?", t, T_STILL, "#ffffff", size=70)
        return surf, c

# ------------------------------------------------------------------ sound
def synth(name, fn):
    path = LIB + name + ".wav"
    if not os.path.exists(path): x = fn(); wavfile.write(path, SR, (x / np.abs(x).max() * 0.9).astype(np.float32))
def _wind():
    n = int(50 * SR); r = np.random.default_rng(9); x = r.normal(0, 1, n); y = np.convolve(x, np.ones(60) / 60, 'same'); tt = np.arange(n) / SR
    return y * (0.55 + 0.45 * np.sin(tt * 0.6) * np.sin(tt * 0.17 + 2))
def _space():
    tt = np.arange(int(50 * SR)) / SR; return 0.5 * np.sin(2 * np.pi * 55 * tt) * (0.7 + 0.3 * np.sin(tt * 0.4)) + 0.3 * np.sin(2 * np.pi * 82.5 * tt + np.sin(tt))
def _waves():
    n = int(50 * SR); r = np.random.default_rng(4); x = r.normal(0, 1, n); y = np.convolve(x, np.ones(25) / 25, 'same'); tt = np.arange(n) / SR
    return y * (0.25 + 0.75 * np.maximum(0, np.sin(tt * 2 * np.pi / 4.5)) ** 2)
synth('peri winter wind', _wind); synth('peri space hum', _space); synth('peri waves', _waves)
def amb(name, a, b, fade=0.3):
    def f():
        x = snd(name, 0, b - a).copy(); m = int(fade * SR); x[:m] *= np.linspace(0, 1, m); x[-m:] *= np.linspace(1, 0, m); return x
    return f
def pop():
    n = int(0.09 * SR); tt = np.arange(n) / SR; return (np.sin(2 * np.pi * (900 - 5000 * tt) * tt) * np.exp(-tt * 45) * 0.8).astype(np.float32)
def chatter(d=1.2):
    n = int(d * SR); out = np.zeros(n, np.float32); tk = snd('switch press 1', 0, 0.05)
    for k in range(int(d / 0.07)):
        i = int(k * 0.07 * SR); j = min(n, i + len(tk)); out[i:j] += tk[:j - i] * 0.5
    return out
def whoosh_rise(d=0.6):
    n = int(d * SR); tt = np.arange(n) / SR; r = np.random.default_rng(1); x = r.normal(0, 1, n); x = np.convolve(x, np.ones(8) / 8, 'same')
    return (x * (tt / d) ** 2 * np.exp(-(tt - d) ** 2 * 30) * 0.7).astype(np.float32)
EV = [(0, amb('peri winter wind', 0, 9.2), 0.28), (TR[1][0], amb('peri winter wind', TR[1][0], 32.4), 0.2), (TR[3][0], amb('peri winter wind', TR[3][0], DUR), 0.28),
      (8.6, amb('peri space hum', 8.6, 26.1), 0.35), (T_BEACH - 0.2, amb('peri waves', T_BEACH - 0.2, T_END + 0.2), 0.35),
      (0.05, chatter, 0.45), (0.0, 'sheets rustling', 0.35), (T_JUMP, ('clothing movement 1', 0, 1.0), 0.6), (T_JUMP, pop, 0.5), (T_PERI, pop, 0.5), (T_PERI + 0.4, 'ding 1', 0.3),
      (TR[0][0] - 0.2, whoosh_rise, 0.6), (TR[0][0] + 0.2, 'woosh 2', 0.45), (T_SPACE + 0.2, pop, 0.4), (T_147, pop, 0.45), (T_147 + 0.1, ('metal sliding 1', 0, 0.8), 0.25),
      (T_JULY, 'woosh 1', 0.45), (T_JULY, pop, 0.4), (T_FAST, 'woosh 10', 0.55), (T_FAST + 1.4, ('metal spinning 1', 0, 1.0), 0.3), (T_303 - 0.2, pop, 0.45), (T_29, 'beep 2', 0.3),
      (T_TILT0, 'woosh 11', 0.4), (T_TILT, 'ding 1', 0.35), (T_TILT, pop, 0.45), (TR[1][0] - 0.2, whoosh_rise, 0.6), (TR[1][0] + 0.2, 'woosh 2', 0.4),
      (T_LEAN, pop, 0.45), (T_LOW, 'light switch on', 0.6), (T_LOW, pop, 0.4), (T_THIN, ('chair squeak 1', 0, 0.4), 0.2), (T_THIN, pop, 0.4),
      (TR[2][0] - 0.2, whoosh_rise, 0.6), (TR[2][0] + 0.2, 'woosh 12', 0.45), (T_AUS, pop, 0.45), (T_SPLIT, 'woosh 1', 0.4), (T_SPLIT, pop, 0.45), (T_SAMESUN, pop, 0.45), (T_SAMEDAY, pop, 0.45),
      (TR[3][0], 'woosh 2', 0.35), (T_END, 'sheets rustling', 0.4), (T_END + 0.1, pop, 0.45), (T_STILL, pop, 0.45), (T_STILL + 0.1, chatter, 0.45)]
COMP = Comp(EV)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/peri_fx.mp4"
    if out == 'check':
        for sc in (BEDROOM, DESKSC, BEACH): sc.check(DUR)
        sys.exit()
    if out == 'sheet': contact_sheet(COMP, DUR, '/tmp/peri_sheet.png', every=float(sys.argv[2]) if len(sys.argv) > 2 else 0.75, cols=8); sys.exit()
    if out.endswith('.png'): surf, c = COMP.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    only = None
    if os.environ.get('ONLY'): a_, b_ = os.environ['ONLY'].split(','); only = [(float(a_), float(b_))]
    render(COMP, DUR, out, force=True, only=only)
