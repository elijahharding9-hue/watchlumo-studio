"""Practice round 5 (engine v2): zero gravity on a space station. Jake wakes in a sleeping bag strapped to the wall,
floats out, somersaults, hauls himself along the handrails past the commander (working upside down), squeezes out a
ball of water, chases and gulps it, then floats to the big window for a sunrise over Earth. Fact: ~16 sunrises a day.
New: floating/spinning actors (no ground, no shadows, no footsteps), push-offs, floating liquid, Earth + sunrise."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text, floor
from sets26 import NPC, stick_line
from fx import sparkles, burst

DUR = 15.0
ZB = 4.5                     # back wall
T_WAKE, T_OUT, T_FLIP, T_RAIL, T_PUSH, T_POUCH, T_SQUEEZE, T_GULP, T_WIN, T_SUN, T_BUMP = 1.4, 2.6, 3.3, 4.4, 5.0, 6.4, 6.9, 8.6, 10.0, 11.0, 12.9
SUIT = dict(B.JAKE, top='#3F6FB0', top_d='#2E5590', string='#F2C94C')
CMDR = NPC('#E8E8EC', '#2B1B12', legs='#9AA3B0')

# ------------------------------------------------------------------ module interior (all background: nobody touches the floor)
def panel_wall(c, cam, x0, x1, z, y0, y1, base, seed=1):
    quad(c, cam, x0, y0, x1, y1, z, base)
    r = np.random.default_rng(seed)
    x = x0 + 0.1
    while x < x1 - 0.3:
        w = r.uniform(0.35, 0.8); h = r.uniform(0.3, 0.7); y = r.uniform(y0 + 0.1, y1 - h - 0.1)
        quad(c, cam, x, y, x + w, y + h, z - 0.005, ["#D8DCE3", "#C9CED6", "#AEB6C4", "#E9EDF5"][int(r.integers(0, 4))], lw=3)
        if r.random() < 0.4:                                                     # little lights / switches
            for k in range(3): p = cam.P((x + 0.1 + k * 0.1, y + h - 0.08, z - 0.01)); c.arc(*p, 4, 0, 6.3); c.set_source_rgb(*[hx("#9BFF8A"), hx("#FF6B5B"), hx("#7AD7FF")][k]); c.fill()
        x += w + r.uniform(0.05, 0.25)
def background(c, cam, t):
    c.rectangle(0, 0, W, H); c.set_source_rgb(*hx("#0B0E1A")); c.fill()
    # floor / ceiling / back wall of the module, all covered in kit
    poly(c, cam, [(-8, 0, 1.2), (5.0, 0, 1.2), (5.0, 0, ZB), (-8, 0, ZB)], hx("#C9CED6"))
    poly(c, cam, [(-8, 2.4, 1.2), (5.0, 2.4, 1.2), (5.0, 2.4, ZB), (-8, 2.4, ZB)], hx("#D8DCE3"))
    panel_wall(c, cam, -8, 5.0, ZB, 0, 2.4, "#E9EDF5", 3)
    for k in range(-8, 5):                                                       # floor/ceiling panel seams
        for yy in (0.002, 2.398):
            a, b = cam.P((k, yy, 1.2)), cam.P((k, yy, ZB)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgba(*hx("#9AA3B0"), 0.9); c.set_line_width(2.5); c.stroke()
    for x in (-6.5, -3.5, -0.5, 2.5): quad(c, cam, x, 2.28, x + 1.4, 2.36, ZB - 0.01, "#FFFBE8", lw=2)                 # light strips along the top of the wall
    # stuff strapped to the 'floor' (in zero-g it's just another wall): bags, boxes, a treadmill, cables
    for i, (x, col) in enumerate(((-7.2, "#F4F1EA"), (-3.0, "#E8C25A"), (-0.2, "#F4F1EA"), (3.4, "#9AA3B0"))):
        box(c, cam, x, 0, 3.9, x + 0.9, 0.35, 4.45, col, 3)
        a, b = cam.P((x + 0.45, 0.36, 3.9)), cam.P((x + 0.45, 0.36, 4.45)); stick_line(c, a, b, "#2A2F3D", 3)
    for k in range(3):
        pts = [cam.P((-6 + k * 4 + u * 2.0, 0.01, 2.0 + 0.4 * math.sin(u * 6 + k))) for u in np.linspace(0, 1, 16)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*hx(["#3F7CC4", "#E24A3B", "#3E9B5A"][k])); c.set_line_width(4); c.stroke()
    # yellow handrails along the back wall
    for (xa, xb, y) in ((-7.5, -4.6, 1.55), (-3.4, 0.6, 1.45), (1.0, 4.6, 0.35)):
        a, b = cam.P((xa, y, ZB - 0.08)), cam.P((xb, y, ZB - 0.08)); stick_line(c, a, b, "#F2C94C", cam.f * 0.035 / max(0.3, ZB - cam.z))
        for x in (xa, xb): a, b = cam.P((x, y, ZB - 0.08)), cam.P((x, y, ZB - 0.005)); stick_line(c, a, b, "#C9A23A", 4)
    # cables looping, laptops, food pouches on velcro, a sign
    for k in range(4):
        x0 = -7 + k * 3.1; pts = [cam.P((x0 + u * 1.2, 2.2 - 0.25 * math.sin(math.pi * u) - 0.03 * math.sin(t * 2 + k), ZB - 0.05)) for u in np.linspace(0, 1, 12)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*hx(["#E24A3B", "#3F7CC4", "#2A2F3D", "#3E9B5A"][k])); c.set_line_width(5); c.stroke()
    quad(c, cam, -1.3, 1.55, -0.5, 2.0, ZB - 0.02, "#22252E", lw=3); quad(c, cam, -1.25, 1.6, -0.55, 1.95, ZB - 0.025, "#3E7BD6", ol=False)
    for i in range(8):
        if i == 3 and t >= T_POUCH: continue                                         # the pouch Jake takes
        x = 1.1 + (i % 4) * 0.28; y = 1.2 + (i // 4) * 0.42
        quad(c, cam, x, y, x + 0.22, y + 0.34, ZB - 0.02, ["#F2C94C", "#E24A3B", "#3E9B5A", "#7AD7FF"][i % 4], lw=3)
    quad(c, cam, -7.2, 1.85, -5.4, 2.2, ZB - 0.02, "#1F3A6B", lw=3); wall_text(c, cam, "LUMO STATION", -6.3, 1.96, ZB - 0.025, 0.16, "#FFFFFF", 3)
    # the big window (cupola) at the end: Earth + sunrise
    earth_window(c, cam, t)

def earth_window(c, cam, t):
    x0, x1, y0, y1, z = 5.0, 8.4, 0.15, 2.25, 4.0
    poly(c, cam, [(5.0, 0, 1.2), (9.0, 0, 1.2), (9.0, 0, ZB), (5.0, 0, ZB)], hx("#AEB6C4"))
    poly(c, cam, [(5.0, 2.4, 1.2), (9.0, 2.4, 1.2), (9.0, 2.4, ZB), (5.0, 2.4, ZB)], hx("#C9CED6"))
    quad(c, cam, 5.0, 0, 9.0, 2.4, ZB, "#9AA3B0")
    a, b = cam.P((x0, y1, z)), cam.P((x1, y0, z)); wx, wy, ww, wh = a[0], a[1], b[0] - a[0], b[1] - a[1]
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
    c.rectangle(wx, wy, ww, wh); c.set_source_rgb(0.01, 0.01, 0.04); c.fill()
    for i in range(60): c.arc(wx + (i * 97) % max(1, int(ww)), wy + (i * 53) % max(1, int(wh * 0.6)), 1.6, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.7); c.fill()
    R = ww * 1.4; ex, ey = wx + ww * 0.5, wy + wh * 0.55 + R                   # huge Earth below, curved horizon
    sun = ease((t - T_SUN) / 1.2)
    g = cairo.RadialGradient(ex, ey, R * 0.98, ex, ey, R * 1.06); g.add_color_stop_rgba(0, 0.4, 0.7, 1, 0.9); g.add_color_stop_rgba(1, 0.4, 0.7, 1, 0)
    c.set_source(g); c.arc(ex, ey, R * 1.06, 0, 6.3); c.fill()
    c.arc(ex, ey, R, 0, 6.3); c.set_source_rgb(*[lerp(a_, b_, sun) for a_, b_ in zip((0.05, 0.1, 0.25), (0.15, 0.4, 0.8))]); c.fill()
    c.save(); c.arc(ex, ey, R, 0, 6.3); c.clip()
    for k in range(7):                                                           # continents drifting by
        cx = ex - R * 0.6 + ((k * 0.37 + t * 0.012) % 1.2) * R; cy = ey - R * 0.93 + (k % 3) * R * 0.035
        c.save(); c.translate(cx, cy); c.scale(R * 0.09, R * 0.025); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgba(*[lerp(a_, b_, sun) for a_, b_ in zip((0.08, 0.14, 0.12), (0.25, 0.55, 0.3))], 1); c.fill()
    if sun < 1:                                                                  # city lights on the night side
        for k in range(30): c.arc(ex - R * 0.5 + (k * 0.071 % 1) * R, ey - R * 0.97 + (k * 0.13 % 0.1) * R, 2.2, 0, 6.3); c.set_source_rgba(1, 0.85, 0.4, 0.8 * (1 - sun)); c.fill()
    c.restore()
    if t > T_SUN - 0.4:                                                          # the sunrise: orange band, then the sun bursts over the limb
        k = min(1, (t - (T_SUN - 0.4)) / 0.6); sx_, sy_ = ex + R * 0.28, ey - R * 0.985
        g = cairo.RadialGradient(sx_, sy_, 0, sx_, sy_, R * 0.6); g.add_color_stop_rgba(0, 1, 0.75, 0.35, 0.9 * k); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
        c.set_source(g); c.arc(sx_, sy_, R * 0.6, 0, 6.3); c.fill()
        if t > T_SUN:
            b_ = min(1, (t - T_SUN) / 0.5); glow(c, sx_, sy_ - 10, 160 * b_, (1, 0.95, 0.8), 1.0)
            c.arc(sx_, sy_ - 8, 26 * b_, 0, 6.3); c.set_source_rgb(1, 1, 0.92); c.fill()
            for i in range(8):
                a_ = i * math.pi / 4 + t * 0.2; c.move_to(sx_, sy_ - 8); c.line_to(sx_ + math.cos(a_) * 220 * b_, sy_ - 8 + math.sin(a_) * 220 * b_)
            c.set_source_rgba(1, 0.95, 0.8, 0.5 * b_); c.set_line_width(4); c.stroke()
    c.restore()
    for (a0, a1, b0, b1) in ((x0 - 0.1, x1 + 0.1, y1, y1 + 0.12), (x0 - 0.1, x1 + 0.1, y0 - 0.12, y0), (x0 - 0.1, x0, y0, y1), (x1, x1 + 0.1, y0, y1), (6.65, 6.75, y0, y1)):
        box(c, cam, a0, b0, z - 0.06, a1, b1, z, "#D8DCE3", 3)

# ------------------------------------------------------------------ sleeping bag (Jake is IN it), drink pouch
BAG_X = -4.8
def bag_draw(c, cam, t):
    zip_open = ease((t - 2.0) / 0.5)
    pts = [(BAG_X - 0.38, 0.15, ZB - 0.25), (BAG_X + 0.38, 0.15, ZB - 0.25), (BAG_X + 0.42, 1.05, ZB - 0.25), (BAG_X - 0.42, 1.05, ZB - 0.25)]
    poly(c, cam, pts, hx("#3E9B5A"), lw=5)
    for k in range(4): a, b = cam.P((BAG_X - 0.36, 0.3 + k * 0.2, ZB - 0.251)), cam.P((BAG_X + 0.36, 0.3 + k * 0.2, ZB - 0.251)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgba(*hx("#2E7D4F"), 1); c.set_line_width(3); c.stroke()
    a, b = cam.P((BAG_X, 1.05, ZB - 0.252)), cam.P((BAG_X, 1.05 - 0.85 * zip_open, ZB - 0.252)); stick_line(c, a, b, "#2A2F3D", 3)        # zip line
    for yy in (0.4, 0.9): a, b = cam.P((BAG_X - 0.45, yy, ZB - 0.25)), cam.P((BAG_X - 0.45, yy, ZB - 0.02)); stick_line(c, a, b, "#F2C94C", 4)  # straps to the wall
BAG = Thing('sleeping bag', BAG_X - 0.42, ZB - 0.27, BAG_X + 0.42, ZB - 0.24, bag_draw, 0.15, 1.05); BAG.solid = False; BAG.see_through = True

# ------------------------------------------------------------------ Jake (floating)
JR = [(0, BAG_X, ZB - 0.16), (T_OUT, BAG_X, ZB - 0.16), (T_FLIP, -3.9, 3.3), (T_RAIL, -3.5, 3.6), (T_PUSH, -2.7, 3.6), (T_POUCH, 1.35, 3.7),
      (T_SQUEEZE + 0.3, 1.25, 3.4), (T_GULP, 1.75, 3.1), (T_WIN, 5.4, 3.2), (DUR + 1, 5.6, 3.25)]
def jake_y(t):
    if t < T_OUT: return 0.42 + 0.02 * math.sin(t * 2)
    if t < T_FLIP: return lerp(0.42, 0.7, ease((t - T_OUT) / 0.7))
    if t < T_RAIL: return 0.7 + 0.15 * math.sin((t - T_FLIP) * 3)
    if t < T_PUSH: return 0.55
    if t < T_POUCH: return 0.55 - 0.1 * math.sin(math.pi * (t - T_PUSH) / (T_POUCH - T_PUSH))
    if t < T_GULP: return 0.9 + 0.08 * math.sin(t * 2.5)
    return lerp(0.9, 0.55, ease((t - T_GULP) / 0.8)) + 0.05 * math.sin(t * 1.6)
def jake_poses(t, moving, facing):
    if t < T_WAKE: return dict(pose('idle', t), facing=0, arms=((40 + 10 * math.sin(t * 1.3), 60), (35 + 10 * math.sin(t * 1.1), 60)), blink=True, exp='idle', tilt=6 * math.sin(t))
    if t < 2.0: return dict(pose('idle', t), facing=0, exp='happy', arms=((150, 20), (150, 20)), look=(0, -0.3))               # big stretch
    if t < T_OUT:
        p = dict(pose('idle', t), facing=0, exp='happy', look=(0, 0.6)); p['reach'] = {1: (BAG_X + 0.03, 1.05 - 0.85 * ease((t - 2.0) / 0.5), ZB - 0.3)}; return p   # unzips
    if t < T_FLIP: p = pose('float', t); p['facing'] = 1; p['exp'] = 'happy'; return p
    if t < T_RAIL: u = (t - T_FLIP) / (T_RAIL - T_FLIP); p = pose('float', t); p.update(facing=1, exp='happy', rot=2 * math.pi * ease(u), legs_pose='tuck', bob=-40, arms=((150, 60), (150, 60)) if 0.2 < u < 0.8 else p['arms']); return p   # somersault (tucked, spins round his middle)
    if t < T_PUSH:                                                              # hand over hand along the rail
        x, z, _, _ = JAKE.pos(t); ph = (t * 3) % 1
        p = pose('float', t); p.update(facing=1, exp='happy', rot=-0.5); p['reach'] = {1: (x + 0.25 + 0.15 * ph, 1.45, ZB - 0.08), 0: (x + 0.1 - 0.15 * ph, 1.45, ZB - 0.08)}; return p
    if t < T_POUCH: p = pose('glide', t); p.update(facing=1, exp='happy', rot=-1.25, look=(1, 0)); return p                # superman glide
    if t < T_SQUEEZE:
        p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0.3), rot=-0.2); p['reach'] = {1: (1.95, 1.4, ZB - 0.05)}; p['reach_w'] = min(1, (t - T_POUCH) / 0.25); return p
    if t < T_GULP: p = pose('float', t); p.update(facing=1, exp='happy' if t < 7.0 else 'shock', look=(1, -0.3), rot=-0.25, arms=((60, 40), (95, 20))); return p
    if t < T_WIN: p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0)); return p
    if t < T_BUMP - 0.25: p = pose('float', t); p.update(facing=1, exp='shock' if t > T_SUN else 'happy', look=(1, -0.4)); return p
    if t < T_BUMP + 0.3: p = pose('float', t); p.update(facing=-1, exp='happy', look=(-1, 0)); p['reach'] = {0: (BUMP_X, 0.95, 3.3)}; return p
    p = pose('float', t); p.update(facing=0, exp='happy', look=(1, -0.3), rot=0.15 * math.sin(t * 0.8)); return p
JAKE = Actor('Jake', SUIT, JR, poses=jake_poses, hero=True, step=None); JAKE.yoff = jake_y; JAKE.noshadow = True
JAKE.props = [(T_POUCH + 0.2, T_SQUEEZE + 0.5, 1, lambda c, x, y, sc: (c.rectangle(x - 22 * sc, y - 30 * sc, 44 * sc, 70 * sc), c.set_source_rgb(*hx("#7AD7FF")), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(5 * sc), c.stroke()))]

# ------------------------------------------------------------------ commander (upside down at the laptop), then floats to the window
BUMP_X = 5.0
CR = [(0, -0.9, 3.95), (10.6, -0.9, 3.95), (10.61, -0.9, 3.6), (T_BUMP - 0.2, 4.55, 3.3), (DUR + 1, 4.45, 3.3)]
def cmdr_y(t): return 2.3 if t < 10.6 else lerp(2.3, 0.6, ease((t - 10.6) / 1.4))       # feet on the ceiling = upside down
def cmdr_poses(t, moving, facing):
    if t < 10.6:
        wave = 5.0 < t < 6.0
        p = dict(pose('idle', t), facing=0, exp='happy' if wave else 'idle', look=(0, -0.5), rot=math.pi + 0.08 * math.sin(t))
        p['arms'] = ((60, 60), (150 + 20 * math.sin(t * 9), 20)) if wave else ((70, 80), (70, 80)); return p             # typing upside down
    if t < T_BUMP - 0.25: p = pose('float', t); p.update(facing=1, rot=math.pi * (1 - ease((t - 10.6) / 1.2)), exp='happy', pivot='center'); return p
    if t < T_BUMP + 0.3: p = pose('float', t); p.update(facing=1, exp='happy', look=(1, 0)); p['reach'] = {1: (BUMP_X + 0.02, 0.95, 3.3)}; return p
    p = pose('float', t); p.update(facing=0, exp='happy', look=(-1, -0.3), rot=-0.15 * math.sin(t * 0.8)); return p
CMDRA = Actor('commander', CMDR, CR, poses=cmdr_poses, step=None, scale=1.15); CMDRA.yoff = cmdr_y; CMDRA.noshadow = True
ACTORS = [JAKE, CMDRA]
THINGS = [BAG]

CAM = FollowCam(JAKE, frac=0.34, sx=0.5, eye=1.15, f=1100, stiff=3.5, cues=[
    (T_OUT, dict(frac=0.28, sx=0.4, eye=1.4, k=4.5)),
    (T_PUSH - 0.2, dict(frac=0.25, sx=0.3, eye=1.3, k=7.0)),                          # gliding past the upside-down commander
    (T_POUCH - 0.1, dict(frac=0.34, sx=0.42, eye=1.6, k=4.0)),
    (T_SQUEEZE + 0.2, dict(frac=0.40, sx=0.38, eye=1.7, k=3.5)),                     # the water ball, close
    (T_GULP + 0.25, dict(frac=0.30, sx=0.3, eye=1.4, k=6.0)), (9.55, {'at': (6.0, 3.3, 0.9), 'frac': 0.28, 'eye': 0.35, 'k': 2.5}),     # turn to the window: Earth
    (11.6, {'frac': 0.30, 'eye': 1.3, 'with': [CMDRA], 'k': 3.0})])

def darkness(t): return 0.18 if t < T_GULP else lerp(0.25, 0.5, ease((t - T_GULP) / 1.5)) * (1 - 0.5 * ease((t - T_SUN) / 1.0))
def lights(c, cam, t, sc):
    L = [point_light(cam, (x + 0.7, 2.0, 2.9), 1.1, (0.9, 0.95, 1.0), 0.45) for x in (-6.5, -3.5, -0.5, 2.5)]
    L.append(point_light(cam, (6.7, 1.2, 3.9), 2.0, (0.5, 0.7, 1.0), 0.6 + 0.4 * ease((t - T_SUN) / 0.8)))
    if t > T_SUN: L.append(point_light(cam, (6.4, 1.6, 3.5), 2.2, (1.0, 0.75, 0.45), 0.8 * ease((t - T_SUN) / 0.6)))
    return L

def water_pos(t):
    """the water ball: squeezed out at T_SQUEEZE, wobbles off, Jake gulps it at T_GULP"""
    u = (t - T_SQUEEZE) / (T_GULP - T_SQUEEZE); return (lerp(1.6, 2.1, u) + 0.12 * math.sin(u * 5), 1.45 + 0.25 * math.sin(u * 3.2), lerp(3.45, 3.15, u))
def overlay(c, cam, t, sc_):
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    if t < T_WAKE:
        for i in range(3):
            u = ((t * 0.6) + i / 3) % 1; outline_text(c, "Z", hx_ + 60 + 80 * u, hy_ - 120 - 200 * u, 44 + 36 * u, "#ffffff", 6)
    if T_WAKE < t < T_WAKE + 0.9: outline_text(c, "BEEP BEEP", W / 2, 560, 76, "#7AD7FF", 8)
    if T_SQUEEZE <= t < T_GULP:                                                  # the floating water ball, wobbling
        q = water_pos(t); p = cam.P(q); r = cam.f * 0.09 / max(0.3, q[2] - cam.z); wob = 0.18 * math.sin(t * 13)
        c.save(); c.translate(*p); c.scale(r * (1 + wob), r * (1 - wob)); c.arc(0, 0, 1, 0, 6.3); c.restore()
        g = cairo.RadialGradient(p[0] - r * 0.3, p[1] - r * 0.3, 0, p[0], p[1], r * 1.2); g.add_color_stop_rgba(0, 1, 1, 1, 0.95); g.add_color_stop_rgba(1, 0.4, 0.75, 1, 0.85)
        c.set_source(g); c.fill_preserve(); c.set_source_rgb(*hx("#2E6FB0")); c.set_line_width(4); c.stroke()
        if t > T_GULP - 0.5:                                                     # mouth open to catch it
            c.save(); c.translate(hx_ + 40 * s, hy_ + 45 * s); c.scale(22 * s, 26 * s); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#5A1E24")); c.fill()
    if T_GULP < t < T_GULP + 0.7: outline_text(c, "GULP!", min(W - 180, hx_ + 230 * s), hy_ - 180 * s, 84, "#ffffff", 9)
    if T_SUN < t < T_SUN + 0.6:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 0.95, 0.85, 0.35 * (1 - (t - T_SUN) / 0.6)); c.fill()
    if T_BUMP < t < T_BUMP + 0.45: p = cam.P((BUMP_X, 0.95, 3.3)); burst(c, p[0], p[1], (t - T_BUMP) / 0.45, r=170, col="#ffd23f")
    if t < 3.0: label(c, "400 KM ABOVE EARTH", t, 0.05, "#ffd23f", size=70)
    if T_SUN + 0.8 < t < T_BUMP: label(c, "SUNRISE...", t, T_SUN + 0.8, "#ffd23f", size=80)
    if t > T_BUMP + 0.2: label(c, "16 SUNRISES. EVERY DAY.", t, T_BUMP + 0.2, "#ffd23f", size=64)

def shimmer(d=2.5):
    n = int(d * SR); tt = np.arange(n) / SR; env = np.minimum(1, tt / 0.6) * np.exp(-tt * 0.9)
    y = sum(np.sin(2 * np.pi * f * tt + k) for k, f in enumerate((523, 659, 784, 1046))) * env * 0.12
    return y.astype(np.float32)
EV = [(T_WAKE, 'beep 1', 0.4), (T_WAKE + 0.25, 'beep 1', 0.4), (T_WAKE + 0.5, 'beep 2', 0.4), (2.0, ('zipper 10', 0, 0.6), 0.6),
      (T_OUT, ('velcro 1', 0, 0.5), 0.35), (T_FLIP, 'swoosh 1', 0.35), (T_RAIL, ('clothing movement 1', 0, 0.5), 0.3), (T_PUSH, 'woosh 2', 0.45),
      (T_POUCH + 0.2, ('velcro 1', 0, 0.6), 0.55), (T_SQUEEZE, ('wet sounds 1', 0, 0.4), 0.5), (T_GULP - 0.05, ('gulp 1', 0, 0.8), 0.8),
      (T_SUN - 0.3, shimmer, 0.7), (T_BUMP, ('punch soft thud 2', 0, 0.25), 0.6), (T_BUMP + 0.03, 'ding 1', 0.35), (5.2, 'beep 3', 0.25)]
for k in range(10): EV.append((0.3 + k * 1.3, ('beep 2', 0, 0.2), 0.08))                                   # station chirps
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, ambience=[('ventilation hum', 0, 0.35), ('ambience - air conditioner', 3, 0.15)],
              sfx_events=EV, name='space station', darkness=darkness, lights=lights)
SCENE.must_see = [(T_PUSH + 0.3, T_PUSH + 0.75, CMDRA), (12.3, DUR, CMDRA)]
SCENE.allow_overlap = [(T_BUMP - 0.3, T_BUMP + 0.4, CMDRA)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Space.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/sp_sheet.png', every=0.5); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
