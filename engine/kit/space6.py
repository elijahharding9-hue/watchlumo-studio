"""Space station v2 (after review): a real tunnel module packed with kit, zero-g everywhere (floating hair, drifting
bodies, loose objects, slow camera roll), a proper crew sleeping pod, a readable tucked somersault, hands on the rail,
a pouch he squeezes, a round Earth with atmosphere and clouds, a clean sunrise and fist bump. Fact: ~16 sunrises/day."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text
from sets26 import NPC, stick_line
from fx import sparkles, burst, speedlines

DUR = 15.5
T_WAKE, T_UNZIP, T_OUT, T_FLIP, T_RAIL, T_PUSH, T_POUCH, T_SQUEEZE, T_GULP, T_WIN, T_SUN, T_BUMP = 1.3, 1.9, 2.6, 3.2, 4.3, 5.1, 6.5, 7.0, 8.7, 10.1, 11.1, 13.0
CY, CZ, RAD = 1.25, 3.0, 1.75                 # tunnel axis height / depth, radius
X0, X1 = -7.5, 5.2                            # module length; the cupola sits past X1
def oct_pts(k):                               # corner k of the octagonal cross-section
    a = math.radians(22.5 + 45 * k); return (CY + RAD * math.sin(a), CZ + RAD * math.cos(a))
ZG = dict(B.JAKE, top='#2E5FA8', top_d='#244C88', string='#F2C94C', zero_g=True)
CMDR = NPC('#E24A3B', '#2B1B12', legs='#1B1F2E', zero_g=True)

# ------------------------------------------------------------------ the module: octagonal tunnel, back half drawn (cut-away)
KIT = ["#D8DCE3", "#C9CED6", "#E9EDF5", "#AEB6C4", "#F4F1EA"]
def panel(c, cam, k, x0, x1, seed):
    (ya, za), (yb, zb) = oct_pts(k), oct_pts(k + 1)
    if min(za, zb) < CZ - 0.1 and max(ya, yb) > CY - 0.2: return               # front-upper half is cut away (front-lower 'floor' stays, so no void below)
    if min(za, zb) < cam.z + 0.4: return
    poly(c, cam, [(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)], hx("#E9EDF5"), lw=4)
    r = np.random.default_rng(seed); x = x0 + 0.08
    while x < x1 - 0.25:                                                        # racks, bags, laptops, cables, strips
        w = r.uniform(0.3, 0.75); u0 = r.uniform(0.08, 0.4); u1 = min(0.92, u0 + r.uniform(0.25, 0.5))
        P = lambda xx, u: (xx, ya + (yb - ya) * u, za + (zb - za) * u - 0.01)
        col = KIT[int(r.integers(0, 5))] if r.random() < 0.75 else ["#E24A3B", "#3F7CC4", "#F2C94C", "#3E9B5A"][int(r.integers(0, 4))]
        poly(c, cam, [P(x, u0), P(x + w, u0), P(x + w, u1), P(x, u1)], hx(col), lw=3)
        if r.random() < 0.35:
            for j in range(3):
                q = cam.P(P(x + 0.08 + j * 0.08, u1 - 0.06)); c.arc(*q, 4, 0, 6.3); c.set_source_rgb(*[hx("#9BFF8A"), hx("#FF6B5B"), hx("#7AD7FF")][j]); c.fill()
        if r.random() < 0.25:                                                   # strap
            a_, b_ = cam.P(P(x + w * 0.5, u0 - 0.05)), cam.P(P(x + w * 0.5, u1 + 0.05)); stick_line(c, a_, b_, "#2A2F3D", 3)
        x += w + r.uniform(0.05, 0.3)
def ring(c, cam, x, col="#AEB6C4", w=0.18):
    pts = [oct_pts(k) for k in range(9)]
    for (ya, za), (yb, zb) in zip(pts, pts[1:]):
        if min(za, zb) < CZ - 0.1: continue
        box_pts = [(x, ya, za), (x + w, ya, za), (x + w, yb, zb), (x, yb, zb)]; poly(c, cam, box_pts, hx(col), lw=4)
def background(c, cam, t):
    c.rectangle(0, 0, W, H); c.set_source_rgb(*hx("#0B0E1A")); c.fill()
    for k in sorted(range(8), key=lambda k: -min(oct_pts(k)[1], oct_pts(k + 1)[1])):       # far panels first
        for seg, (xa, xb) in enumerate(((X0, -3.0), (-2.8, 1.6), (1.8, X1))):
            panel(c, cam, k, xa, xb, 10 * k + seg)
    for x in (-3.0, 1.6): ring(c, cam, x)                                       # hatch rings between modules
    # porthole on the upper back panel: stars + a sliver of blue Earth
    (ya, za), (yb, zb) = oct_pts(0), oct_pts(1); pc = cam.P((-5.4, (ya + yb) / 2, (za + zb) / 2 - 0.02)); pr = cam.f * 0.28 / max(0.3, (za + zb) / 2 - cam.z)
    c.arc(*pc, pr, 0, 6.3); c.set_source_rgb(0.02, 0.03, 0.08); c.fill()
    c.save(); c.arc(*pc, pr, 0, 6.3); c.clip(); c.arc(pc[0] - pr * 0.2, pc[1] + pr * 2.1, pr * 1.6, 0, 6.3); c.set_source_rgb(*hx("#2F6FD6")); c.fill()
    for i in range(10): c.arc(pc[0] + (i * 37 % 100 - 50) / 50 * pr, pc[1] + (i * 53 % 60 - 50) / 50 * pr, 1.8, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    c.restore(); c.arc(*pc, pr, 0, 6.3); c.set_source_rgb(*hx("#AEB6C4")); c.set_line_width(pr * 0.22); c.stroke(); c.arc(*pc, pr, 0, 6.3); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # yellow handrails on the back wall + cable loops, sign, laptop where the commander works
    (yr, zr) = oct_pts(1)
    for (xa, xb) in ((-6.8, -3.4), (-2.6, 1.2), (2.2, 4.8)):
        a, b = cam.P((xa, 1.55, 4.62)), cam.P((xb, 1.55, 4.62)); stick_line(c, a, b, "#F2C94C", cam.f * 0.035 / max(0.3, 4.62 - cam.z))
    for k in range(4):
        x0 = -6.5 + k * 3.0; pts = [cam.P((x0 + u * 1.1, 2.45 - 0.3 * math.sin(math.pi * u) - 0.05 * math.sin(t * 1.5 + k), 4.3)) for u in np.linspace(0, 1, 12)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*hx(["#E24A3B", "#3F7CC4", "#2A2F3D", "#3E9B5A"][k])); c.set_line_width(5); c.stroke()
    quad(c, cam, -6.9, 0.55, -5.3, 0.85, 4.7, "#1F3A6B", lw=3); wall_text(c, cam, "LUMO STATION", -6.1, 0.64, 4.69, 0.15, "#FFFFFF", 3)
    # crew sleeping pod (a booth in the wall), sleeping bag drawn as a Thing in front of Jake
    quad(c, cam, BAG_X - 0.55, 0.25, BAG_X + 0.55, 2.2, 4.7, "#2A3552", lw=4); quad(c, cam, BAG_X - 0.45, 1.75, BAG_X - 0.1, 2.05, 4.69, "#F2C94C", lw=2)   # photo in the pod
    # drink pouches on a velcro panel
    quad(c, cam, 1.95, 1.05, 3.05, 1.95, 4.7, "#C9CED6", lw=3)
    for i in range(6):
        if i == 2 and t >= T_POUCH: continue
        x = 2.05 + (i % 3) * 0.33; y = 1.12 + (i // 3) * 0.4; pouch(c, cam.P((x + 0.12, y + 0.16, 4.69)), cam.f / max(0.3, 4.69 - cam.z) * 0.0011, ["#7AD7FF", "#F2C94C", "#E57AA8"][i % 3])
    # the commander's laptop on the ceiling panel
    quad(c, cam, -1.4, 2.62, -0.5, 2.65, 3.95, "#22252E", lw=3)
    cupola(c, cam, t)

def pouch(c, p, s, col):
    c.save(); c.translate(*p); c.scale(s * 100, s * 100)
    c.move_to(-0.4, -0.55); c.line_to(0.4, -0.55); c.curve_to(0.5, 0, 0.5, 0.5, 0.35, 0.65); c.line_to(-0.35, 0.65); c.curve_to(-0.5, 0.5, -0.5, 0, -0.4, -0.55); c.close_path()
    c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(0.07); c.stroke()
    c.rectangle(-0.06, -0.85, 0.12, 0.32); c.set_source_rgb(*hx("#F4F1EA")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()

# ------------------------------------------------------------------ cupola at the end: a big window onto a ROUND Earth
WX0, WX1 = 5.4, 8.2
def cupola(c, cam, t):
    for k in sorted(range(8), key=lambda k: -min(oct_pts(k)[1], oct_pts(k + 1)[1])):
        (ya, za), (yb, zb) = oct_pts(k), oct_pts(k + 1)
        if (min(za, zb) < CZ - 0.1 and max(ya, yb) > CY - 0.2) or min(za, zb) < cam.z + 0.4: continue
        poly(c, cam, [(X1, ya, za), (9.0, ya, za), (9.0, yb, zb), (X1, yb, zb)], hx("#AEB6C4"), lw=4)
    a, b = cam.P((WX0, 2.35, 4.6)), cam.P((WX1, 0.25, 4.6)); wx, wy, ww, wh = a[0], a[1], b[0] - a[0], b[1] - a[1]
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
    c.rectangle(wx, wy, ww, wh); c.set_source_rgb(0.01, 0.01, 0.04); c.fill()
    for i in range(70): c.arc(wx + (i * 97) % max(1, int(ww)), wy + (i * 53) % max(1, int(wh * 0.55)), 1.5 + (i % 3) * 0.6, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
    sun = ease((t - T_SUN) / 1.4)
    R = ww * 0.95; ex, ey = wx + ww * 0.42, wy + wh * 0.62 + R * 0.78            # Earth: a ball, edge clearly curved inside the window
    for k, a_ in ((1.10, 0.10), (1.06, 0.22), (1.03, 0.45)):                     # atmosphere rim
        c.arc(ex, ey, R * k, 0, 6.3); c.set_source_rgba(0.35, 0.65, 1.0, a_ * (0.5 + 0.5 * sun)); c.fill()
    g = cairo.RadialGradient(ex - R * 0.3, ey - R * 0.4, R * 0.1, ex, ey, R)
    g.add_color_stop_rgb(0, *[lerp(a_, b_, sun) for a_, b_ in zip((0.08, 0.14, 0.32), (0.25, 0.55, 0.95))]); g.add_color_stop_rgb(1, *[lerp(a_, b_, sun) for a_, b_ in zip((0.02, 0.04, 0.12), (0.08, 0.25, 0.6))])
    c.arc(ex, ey, R, 0, 6.3); c.set_source(g); c.fill()
    c.save(); c.arc(ex, ey, R, 0, 6.3); c.clip()
    for k in range(9):                                                           # continents + cloud swirls
        cx = ex - R * 0.75 + ((k * 0.23 + t * 0.01) % 1.5) * R; cy = ey - R * 0.85 + (k % 4) * R * 0.09
        c.save(); c.translate(cx, cy); c.rotate(0.3 * k); c.scale(R * 0.13, R * 0.05); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgba(*[lerp(a_, b_, sun) for a_, b_ in zip((0.07, 0.12, 0.1), (0.3, 0.6, 0.32))], 1); c.fill()
    for k in range(10):
        cx = ex - R * 0.8 + ((k * 0.19 + t * 0.014) % 1.6) * R; cy = ey - R * 0.92 + (k % 5) * R * 0.07
        c.save(); c.translate(cx, cy); c.scale(R * 0.1, R * 0.018); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.25 + 0.55 * sun); c.fill()
    if sun < 1:
        for k in range(40): c.arc(ex - R * 0.6 + (k * 0.071 % 1) * R * 1.1, ey - R * 0.96 + (k * 0.13 % 0.16) * R, 2.0, 0, 6.3); c.set_source_rgba(1, 0.85, 0.4, 0.85 * (1 - sun)); c.fill()
    c.restore()
    if t > T_SUN - 0.5:                                                          # sunrise on the limb
        k = min(1, (t - (T_SUN - 0.5)) / 0.7); sa = -1.25; sx_, sy_ = ex + R * math.cos(sa) * 1.0, ey + R * math.sin(sa) * 1.0
        g = cairo.RadialGradient(sx_, sy_, 0, sx_, sy_, R * 0.55); g.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.95 * k); g.add_color_stop_rgba(1, 1, 0.45, 0.15, 0)
        c.set_source(g); c.arc(sx_, sy_, R * 0.55, 0, 6.3); c.fill()
        if t > T_SUN:
            b_ = min(1, (t - T_SUN) / 0.5); glow(c, sx_, sy_ - 8, 150 * b_, (1, 0.95, 0.8), 1.0)
            c.arc(sx_, sy_ - 6, 24 * b_, 0, 6.3); c.set_source_rgb(1, 1, 0.94); c.fill()
            for i in range(8):
                a_ = i * math.pi / 4 + t * 0.15; c.move_to(sx_, sy_ - 6); c.line_to(sx_ + math.cos(a_) * 200 * b_, sy_ - 6 + math.sin(a_) * 200 * b_)
            c.set_source_rgba(1, 0.95, 0.8, 0.45 * b_); c.set_line_width(4); c.stroke()
    c.restore()
    for (a0, a1, b0, b1) in ((WX0 - 0.12, WX1 + 0.12, 2.35, 2.5), (WX0 - 0.12, WX1 + 0.12, 0.1, 0.25), (WX0 - 0.12, WX0, 0.25, 2.35), (WX1, WX1 + 0.12, 0.25, 2.35), (6.75, 6.85, 0.25, 2.35)):
        box(c, cam, a0, b0, 4.54, a1, b1, 4.6, "#D8DCE3", 3)

# ------------------------------------------------------------------ sleeping bag (soft, strapped in the pod; Jake is inside)
BAG_X = -4.9
def bag_draw(c, cam, t):
    u = ease((t - T_UNZIP) / 0.6); z = 4.42
    top, bot = 1.22, 0.35
    P = lambda x, y: cam.P((x, y, z))
    a, b, c_, d = P(BAG_X - 0.36, top), P(BAG_X + 0.36, top), P(BAG_X + 0.32, bot), P(BAG_X - 0.32, bot)
    if u < 0.98:                                                                 # closed bag, opening down the middle as he unzips
        mid_top = P(BAG_X, top); zp = P(BAG_X, top - (top - bot) * u)
        c.move_to(*a); c.line_to(*mid_top); c.line_to(*zp); c.line_to(*P(BAG_X, bot)); c.line_to(*d); c.close_path()
        c.move_to(*mid_top); c.line_to(*b); c.line_to(*c_); c.line_to(*P(BAG_X, bot)); c.line_to(*zp); c.close_path()
        c.set_source_rgb(*hx("#3E9B5A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        for k in range(4): q0, q1 = P(BAG_X - 0.33, bot + 0.25 + k * 0.25), P(BAG_X - 0.04, bot + 0.25 + k * 0.25); c.move_to(*q0); c.line_to(*q1)
        c.set_source_rgba(*hx("#2E7D4F"), 1); c.set_line_width(3); c.stroke()
        q = cam.P((BAG_X, top - (top - bot) * u, z)); c.rectangle(q[0] - 7, q[1] - 10, 14, 20); c.set_source_rgb(*hx("#C9CED6")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()   # zip pull
    else:                                                                       # empty bag hanging open
        c.move_to(*a); c.line_to(*P(BAG_X - 0.05, top)); c.line_to(*P(BAG_X - 0.12, bot)); c.line_to(*d); c.close_path()
        c.move_to(*P(BAG_X + 0.05, top)); c.line_to(*b); c.line_to(*c_); c.line_to(*P(BAG_X + 0.12, bot)); c.close_path()
        c.set_source_rgb(*hx("#3E9B5A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for yy in (top - 0.15, bot + 0.2): q0, q1 = P(BAG_X - 0.42, yy), P(BAG_X + 0.42, yy); stick_line(c, q0, q1, "#F2C94C", 4)   # straps
BAG = Thing('sleeping bag', BAG_X - 0.4, 4.4, BAG_X + 0.4, 4.44, bag_draw, 0.35, 1.22); BAG.solid = False; BAG.see_through = True

# ------------------------------------------------------------------ Jake
JZ = 3.65
JR = [(0, BAG_X, 4.5), (T_OUT, BAG_X, 4.5), (T_FLIP, -3.9, JZ), (T_RAIL, -3.1, JZ), (T_PUSH, -2.3, JZ), (T_POUCH, 2.3, JZ),
      (T_SQUEEZE + 0.4, 2.2, 3.5), (T_GULP, 2.75, 3.25), (T_WIN, 5.55, 3.3), (DUR + 1, 5.75, 3.35)]
def drift(t, k=1.0): return 0.06 * k * math.sin(t * 1.3) + 0.04 * k * math.sin(t * 2.1 + 1)
def jake_y(t):
    if t < T_OUT: return 0.36 + 0.02 * math.sin(t * 2)
    if t < T_FLIP: return lerp(0.36, 0.75, ease((t - T_OUT) / 0.6)) + drift(t)
    if t < T_RAIL: return 0.75 + 0.12 * math.sin((t - T_FLIP) * math.pi / (T_RAIL - T_FLIP))
    if t < T_PUSH: return 0.62 + drift(t, 0.5)
    if t < T_POUCH: return 0.62 - 0.72 * math.sin(math.pi * (t - T_PUSH) / (T_POUCH - T_PUSH))      # dips low to glide under the commander
    if t < T_GULP: return 0.72 + drift(t)
    return lerp(0.72, 0.6, ease((t - T_GULP) / 0.8)) + drift(t)
def zg(p, t):                                                                    # zero-g styling on any pose: floating hair, slow drift spin
    p.setdefault('legs_pose', 'float'); p['pivot'] = 'center'; p['rot'] = p.get('rot', 0.0) + 0.12 * math.sin(t * 0.9) + 0.06 * math.sin(t * 1.7); return p
def jake_poses(t, moving, facing):
    ZG['zg_t'] = t
    if t < T_WAKE: return dict(pose('idle', t), facing=0, arms=((40 + 10 * math.sin(t * 1.3), 60), (35 + 10 * math.sin(t * 1.1), 60)), blink=True, exp='idle', tilt=6 * math.sin(t))
    if t < T_UNZIP: return dict(pose('idle', t), facing=0, exp='happy', arms=((150, 20), (150, 20)), look=(0, -0.3))              # big stretch
    if t < T_OUT: return dict(pose('idle', t), facing=0, exp='happy', look=(0, 0.6), arms=((60, 70), (60, 70)))
    if t < T_FLIP: p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0)); return zg(p, t)
    if t < T_RAIL:                                                             # tucked somersault round his middle
        u = ease((t - T_FLIP) / (T_RAIL - T_FLIP)); p = pose('float', t)
        p.update(facing=1, exp='happy', legs_pose='tuck', bob=-30, arms=((130, 120), (130, 120)), rot=2 * math.pi * u, pivot='center'); return p
    if t < T_PUSH:                                                             # hand over hand along the rail
        x, z, _, _ = JAKE.pos(t); ph = (t * 2.5) % 1
        p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0.2), rot=-0.35)
        p['reach'] = {1: (x + 0.32 + 0.12 * ph, 1.55, 4.62), 0: (x + 0.12 - 0.12 * ph, 1.55, 4.62)}; return zg(p, t)
    if t < T_POUCH:                                                            # superman glide (under the commander)
        u = (t - T_PUSH) / (T_POUCH - T_PUSH); r = -0.35 - 0.95 * ease(min(1, u / 0.2)) if u < 0.8 else -1.3 + 1.3 * ease((u - 0.8) / 0.2)
        p = pose('glide', t); p.update(facing=1, exp='happy', look=(1, 0), rot=r); p['pivot'] = 'center'; return p
    if t < T_SQUEEZE:                                                          # grabs the pouch off the velcro
        p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0.2)); p['reach'] = {1: (2.83, 1.6, 4.69)}; p['reach_w'] = min(1, (t - T_POUCH) / 0.25); return zg(p, t)
    if t < T_SQUEEZE + 0.6:                                                    # squeezes it with both hands
        x, z, _, _ = JAKE.pos(t); p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0.1))
        p['reach'] = {0: (x + 0.2, 1.0, z - 0.05), 1: (x + 0.28, 1.08, z - 0.05)}; return zg(p, t)
    if t < T_GULP: p = pose('float', t); p.update(facing=1, exp='shock' if t > 7.9 else 'happy', look=(1, -0.3), arms=((60, 40), (90, 30))); return zg(p, t)
    if t < T_WIN: p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0)); return zg(p, t)
    if t < T_BUMP - 0.3: p = pose('float', t); p.update(facing=1, exp='scared' if T_SUN < t < T_SUN + 0.8 else 'happy', look=(1, -0.3), arms=((60, 40), (100, 20))); return zg(p, t)
    if t < T_BUMP + 0.35:
        p = pose('float', t); p.update(facing=-1, exp='happy', look=(-1, 0)); p['reach'] = {0: (BUMP[0] + 0.03, BUMP[1], BUMP[2])}; return zg(p, t)
    p = pose('float', t); p.update(facing=0, exp='happy', look=(1, -0.3)); return zg(p, t)
JAKE = Actor('Jake', ZG, JR, poses=jake_poses, hero=True, step=None); JAKE.yoff = jake_y; JAKE.noshadow = True
def held_pouch(c, x, y, sc): pouch(c, (x, y), sc * 0.9, "#E57AA8")
JAKE.props = [(T_POUCH + 0.2, T_GULP - 0.6, 1, held_pouch)]

# ------------------------------------------------------------------ commander: feet on the ceiling at her laptop, then floats over
BUMP = (5.15, 1.05, 3.45)
CR = [(0, -0.95, 4.05), (11.5, -0.95, 4.05), (12.7, 4.55, 3.5), (DUR + 1, 4.45, 3.5)]
def cmdr_y(t): return 2.55 if t < 11.5 else lerp(2.55, 0.62, ease((t - 11.5) / 1.3)) + drift(t)
def cmdr_poses(t, moving, facing):
    CMDR['zg_t'] = t + 1.7
    if t < 11.5:
        wave = T_PUSH + 0.4 < t < T_PUSH + 1.3
        p = dict(pose('idle', t), facing=0, exp='happy' if wave else 'idle', look=(0, -0.6), rot=math.pi + 0.06 * math.sin(t), legs_pose='float')
        p['arms'] = ((60, 60), (150 + 20 * math.sin(t * 9), 20)) if wave else ((70, 80), (70, 80)); return p          # typing upside down, waves
    if t < T_BUMP - 0.3: p = pose('float', t); p.update(facing=1, exp='happy', rot=math.pi * (1 - ease((t - 11.5) / 1.1)), pivot='center'); return p
    if t < T_BUMP + 0.35: p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0)); p['reach'] = {1: (BUMP[0] - 0.03, BUMP[1], BUMP[2])}; return zg(p, t)
    p = pose('float', t); p.update(facing=0, exp='happy', look=(-1, -0.3)); return zg(p, t + 2)
CMDRA = Actor('commander', CMDR, CR, poses=cmdr_poses, step=None, scale=1.15); CMDRA.yoff = cmdr_y; CMDRA.noshadow = True
ACTORS = [JAKE, CMDRA]
THINGS = [BAG]

CAM = FollowCam(JAKE, frac=0.36, sx=0.5, eye=1.15, f=1100, stiff=3.5, cues=[
    (T_OUT, dict(frac=0.28, sx=0.42, eye=1.35, k=4.0)),
    (T_FLIP - 0.1, dict(frac=0.27, sx=0.42, eye=1.45, k=5.0)),
    (T_PUSH - 0.2, dict(frac=0.27, sx=0.3, eye=1.0, k=7.0)),                          # glide under the commander
    (T_POUCH - 0.1, dict(frac=0.35, sx=0.42, eye=1.4, k=4.5)),
    (T_SQUEEZE + 0.2, dict(frac=0.40, sx=0.4, eye=1.45, k=3.5)),                      # the water ball, close
    (T_GULP + 0.1, dict(frac=0.31, sx=0.32, eye=1.4, k=6.0)),
    (T_WIN - 0.2, {'at': lambda t: (JAKE.pos(t)[0] + 0.3, JAKE.pos(t)[1], 0.6), 'frac': 0.33, 'eye': 0.75, 'k': 3.0}),   # Jake + the window
    (12.3, {'frac': 0.33, 'eye': 0.95, 'with': [CMDRA], 'k': 3.0})])

def darkness(t): return 0.22 if t < T_WIN - 0.5 else lerp(0.22, 0.45, ease((t - (T_WIN - 0.5)) / 1.0)) - 0.15 * ease((t - T_SUN) / 1.0)
def lights(c, cam, t, sc):
    L = [point_light(cam, (x, 2.1, 3.8), 0.9, (0.92, 0.96, 1.0), 0.45) for x in (-6.0, -3.6, -1.0, 1.4, 3.8)]
    L.append(point_light(cam, (6.8, 1.3, 4.4), 1.8, (0.5, 0.7, 1.0), 0.55 + 0.35 * ease((t - T_SUN) / 0.8)))
    if t > T_SUN and hasattr(JAKE, '_head'):                                     # warm sunrise light on their faces, not a white-out
        k = ease((t - T_SUN) / 0.6); L.append(('point', JAKE._head[0] + 60, JAKE._head[1], 300 * JAKE._sc, (1.0, 0.75, 0.45), 0.6 * k))
    return L
def roll(t):                                                                    # slow zero-g camera roll (stronger in the somersault)
    return math.radians(3.0 * math.sin(t * 0.55) + 2.5 * math.sin(math.pi * min(1, max(0, (t - T_FLIP) / (T_RAIL - T_FLIP)))))

FLOATERS = [((-3.6, 1.95, 3.9), "#F2C94C", 'pen'), ((0.4, 0.55, 3.9), "#E24A3B", 'cube'), ((3.6, 1.9, 3.8), "#7AD7FF", 'cube'), ((-5.9, 1.2, 3.6), "#F4F1EA", 'pen')]
def water_pos(t):
    u = (t - T_SQUEEZE) / (T_GULP - T_SQUEEZE); x, z, _, _ = JAKE.pos(T_SQUEEZE)
    return (lerp(x + 0.4, 2.95, u) + 0.1 * math.sin(u * 5), lerp(1.2, 1.3, u) + 0.2 * math.sin(u * 3.2), lerp(z - 0.1, 3.2, u))
def overlay(c, cam, t, sc_):
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    for (p0, col, kind) in FLOATERS:                                             # loose things drifting about
        q = (p0[0] + 0.15 * math.sin(t * 0.5 + p0[0]), p0[1] + 0.12 * math.sin(t * 0.7 + p0[2]), p0[2]); p = cam.P(q); r = cam.f * 0.05 / max(0.3, q[2] - cam.z)
        c.save(); c.translate(*p); c.rotate(t * 0.8 + p0[0])
        if kind == 'pen': c.rectangle(-r * 1.6, -r * 0.2, r * 3.2, r * 0.4)
        else: c.rectangle(-r * 0.6, -r * 0.6, r * 1.2, r * 1.2)
        c.restore(); c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    if t < T_WAKE:
        for i in range(3):
            u = ((t * 0.6) + i / 3) % 1; outline_text(c, "Z", hx_ + 60 + 80 * u, hy_ - 120 - 200 * u, 44 + 36 * u, "#ffffff", 6)
    if T_WAKE < t < T_WAKE + 0.8: outline_text(c, "BEEP BEEP", W / 2, 600, 76, "#7AD7FF", 8)
    if T_UNZIP < t < T_UNZIP + 0.6: outline_text(c, "ZZZIP", min(W - 170, hx_ + 230 * s), hy_ + 120 * s, 64, "#ffffff", 7)
    if T_FLIP < t < T_RAIL:                                                      # motion arcs around the somersault
        u = (t - T_FLIP) / (T_RAIL - T_FLIP); cx_, cy_ = a._feet[0], a._feet[1] - B.HEIGHT * s * 0.5; rr = B.HEIGHT * s * 0.65
        for k in range(3):
            c.arc(cx_, cy_, rr + k * 16, 2 * math.pi * u - 1.6 - k * 0.2, 2 * math.pi * u - 0.3 - k * 0.2); c.set_source_rgba(1, 1, 1, 0.8 - k * 0.2); c.set_line_width(6); c.stroke()
        outline_text(c, "WHEEE!", min(W - 230, cx_ + 240 * s), cy_ - 260 * s, 70, "#ffd23f", 8)
    if T_SQUEEZE <= t < T_GULP:                                                  # the water ball: grows out of the straw, then wobbles off
        q = water_pos(t); p = cam.P(q); grow = min(1, (t - T_SQUEEZE) / 0.5); r = cam.f * 0.09 * grow / max(0.3, q[2] - cam.z); wob = 0.18 * math.sin(t * 13)
        c.save(); c.translate(*p); c.scale(max(1, r * (1 + wob)), max(1, r * (1 - wob))); c.arc(0, 0, 1, 0, 6.3); c.restore()
        g = cairo.RadialGradient(p[0] - r * 0.3, p[1] - r * 0.3, 0, p[0], p[1], r * 1.2 + 1); g.add_color_stop_rgba(0, 1, 1, 1, 0.95); g.add_color_stop_rgba(1, 0.4, 0.75, 1, 0.85)
        c.set_source(g); c.fill_preserve(); c.set_source_rgb(*hx("#2E6FB0")); c.set_line_width(4); c.stroke()
        if t < T_SQUEEZE + 0.6: outline_text(c, "SQUEEZE", min(W - 190, hx_ + 230 * s), hy_ - 190 * s, 60, "#ffffff", 7)
        if t > T_GULP - 0.5:
            c.save(); c.translate(hx_ + 40 * s, hy_ + 45 * s); c.scale(22 * s, 26 * s); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#5A1E24")); c.fill()
    if T_GULP < t < T_GULP + 0.7: outline_text(c, "GULP!", min(W - 180, hx_ + 230 * s), hy_ - 180 * s, 84, "#ffffff", 9)
    if T_BUMP < t < T_BUMP + 0.35: p = cam.P(BUMP); burst(c, p[0], p[1] - 70, (t - T_BUMP) / 0.35, r=80, col="#ffd23f")
    if t < 3.0: label(c, "400 KM ABOVE EARTH", t, 0.05, "#ffd23f", size=70)
    if T_SUN + 0.8 < t < T_BUMP: label(c, "SUNRISE...", t, T_SUN + 0.8, "#ffd23f", size=80)
    if t > T_BUMP + 0.2: label(c, "16 SUNRISES. EVERY DAY.", t, T_BUMP + 0.2, "#ffd23f", size=64)

def shimmer(d=2.5):
    n = int(d * SR); tt = np.arange(n) / SR; env = np.minimum(1, tt / 0.6) * np.exp(-tt * 0.9)
    return (sum(np.sin(2 * np.pi * f * tt + k) for k, f in enumerate((523, 659, 784, 1046))) * env * 0.12).astype(np.float32)
EV = [(T_WAKE, 'beep 1', 0.4), (T_WAKE + 0.25, 'beep 1', 0.4), (T_WAKE + 0.5, 'beep 2', 0.4), (T_UNZIP, ('zipper 10', 0, 0.7), 0.6),
      (T_OUT, ('velcro 1', 0, 0.5), 0.3), (T_FLIP, 'swoosh 1', 0.45), (T_RAIL, ('clothing movement 1', 0, 0.5), 0.3), (T_PUSH, 'woosh 2', 0.5),
      (T_POUCH + 0.15, ('velcro 1', 0, 0.6), 0.6), (T_SQUEEZE, ('wet sounds 1', 0, 0.5), 0.55), (T_GULP - 0.05, ('gulp 1', 0, 0.8), 0.8),
      (T_SUN - 0.4, shimmer, 0.7), (T_BUMP, ('punch soft thud 2', 0, 0.25), 0.6), (T_BUMP + 0.03, 'ding 1', 0.35), (T_PUSH + 0.5, 'beep 3', 0.25)]
for k in range(11): EV.append((0.3 + k * 1.35, ('beep 2', 0, 0.2), 0.07))
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, ambience=[('ventilation hum', 0, 0.35), ('ambience - air conditioner', 3, 0.15)],
              sfx_events=EV, name='space station v2', darkness=darkness, lights=lights)
SCENE.roll = roll
SCENE.must_see = [(T_PUSH + 0.3, T_PUSH + 0.85, CMDRA), (12.9, DUR, CMDRA)]
SCENE.allow_overlap = [(T_BUMP - 0.3, T_BUMP + 0.45, CMDRA)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Space v2.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/sp_sheet.png', every=0.5); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
