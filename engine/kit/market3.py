"""Supermarket round 2, FIXED after frame-by-frame review (see ENGINE_V2.md 'Round 2 review').
Hands really hold the trolley (IK), Jake turns to what he uses, crouches side-on to take the crisps off the shelf,
a readable throw, a real hiding place behind the bin, a guard with build-up, shot changes inside the one take,
proper dark lighting (light pools, flicker tube, torch cone with shadows), a real trolley, set life, heart icon,
heavier guard steps, tension drone."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text, floor, gridlines, PROD, rnd
from sets26 import NPC, stick_line
from fx import sparkles

DUR = 15.0
GUARD = NPC('#1F3A6B', '#2B1B12', cap=True, legs='#141A2E', bw=1.15)
SHELF_Z, SHELF_H = 4.8, 2.5
GRAB_X = -1.3
T_GRAB, T_REL, T_LAND, T_TORCH = 3.85, 4.65, 5.2, 5.5

def flick(t):                               # flickering tube: mostly on, stutters
    return 0.15 if (math.sin(t * 23) > 0.6 and (t % 2.7) < 0.5) or (t % 4.1) < 0.12 else 1.0

# ------------------------------------------------------------------ background (walls, ceiling, far stuff)
def background(c, cam, t):
    floor(c, cam, -9, 9, -2, 10, "#C9CFD9"); gridlines(c, cam, -9, 9, -2, 10, 0.5, 0.5, "#A3ABB9", 0.9)
    quad(c, cam, -9, 0, 9, 3.4, 9.5, "#E9E3D6")
    poly(c, cam, [(-9, 3.4, -2), (9, 3.4, -2), (9, 3.4, 9.5), (-9, 3.4, 9.5)], hx("#3A4050"))
    for k in range(-4, 5):                                                    # ceiling tiles
        a, b = cam.P((k * 2.0, 3.39, -2)), cam.P((k * 2.0, 3.39, 9.5)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgba(*hx("#2A2F3D"), 0.8); c.set_line_width(2); c.stroke()
    for z in (2.6, 4.3):                                                     # light fixtures
        for x in (-4.0, -1.0, 3.0, 6.0):
            box(c, cam, x - 0.7, 3.22, z - 0.15, x + 0.7, 3.34, z + 0.15, "#D8DCE3", 3)
            on = (x == 3.0 and z == 4.3)
            quad(c, cam, x - 0.62, 3.21, x + 0.62, 3.225, z - 0.1, "#FFFBE8" if (on and flick(t) > 0.5) else "#7F8796", ol=False)
    # security camera with blinking LED
    p0 = cam.P((1.2, 3.4, 4.0)); p1 = cam.P((1.2, 3.18, 4.0)); stick_line(c, p0, p1, "#2A2F3D", 4)
    box(c, cam, 1.05, 3.0, 3.9, 1.45, 3.18, 4.1, "#2A2F3D", 3)
    if (t % 1.0) < 0.5: q = cam.P((1.08, 3.1, 3.89)); c.arc(*q, 7, 0, 6.3); c.set_source_rgb(1, 0.2, 0.2); c.fill()
    for x in ():
        a, b = cam.P((x, 3.4, 4.4)), cam.P((x, 3.05, 4.4)); c.move_to(*a); c.line_to(*b); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        box(c, cam, x - 0.7, 2.75, 4.35, x + 0.7, 3.05, 4.45, "#E24A3B", 4); wall_text(c, cam, "AISLE 7  SNACKS", x, 2.84, 4.34, 0.13, "#FFFFFF", 3)

# ------------------------------------------------------------------ the shelf (with the exact crisps Jake takes)
def crisps_bag(c, x, y, sc, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); w, h = 95 * sc, 125 * sc
    c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2); c.line_to(w / 2 * 0.88, h / 2); c.line_to(-w / 2 * 0.88, h / 2); c.close_path()
    c.set_source_rgb(*hx("#F2C94C")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(2, 6 * sc)); c.stroke()
    for k in (-1, 1): c.move_to(-w / 2, k * h / 2); c.line_to(w / 2, k * h / 2)
    c.set_line_width(max(2, 9 * sc)); c.stroke()
    c.arc(0, 0, 24 * sc, 0, 6.3); c.set_source_rgb(*hx("#E24A3B")); c.fill(); c.restore()
def shelf_draw(c, cam, t):
    box(c, cam, -9.0, 0, SHELF_Z, 9.0, SHELF_H, SHELF_Z + 0.7, "#D8DCE3", 4)
    r = rnd(7)
    for lvl in range(4):
        y = 0.08 + lvl * 0.5
        quad(c, cam, -9.0, y, 9.0, y + 0.04, SHELF_Z - 0.001, "#9AA3B0", lw=2)
        x = -8.95
        while x < 8.8:
            w = 0.14 + r.random() * 0.14; h = 0.24 + r.random() * 0.16; col = r.choice(PROD)
            if not (lvl == 0 and GRAB_X - 0.3 < x < GRAB_X + 0.22):
                quad(c, cam, x, y + 0.04, x + w, y + 0.04 + h, SHELF_Z - 0.002, col, lw=2)
            x += w + 0.025
    for k in range(3):                                                          # the crisps row (one gets taken)
        if k == 1 and t >= T_GRAB: continue
        q = cam.P((GRAB_X - 0.18 + k * 0.18, 0.25, SHELF_Z - 0.003)); crisps_bag(c, q[0], q[1], cam.f / (SHELF_Z - cam.z) * 0.0023)
    for (px, txt) in ((-3.0, "2 FOR 1"), (2.2, "SALE"), (5.0, "NEW!")):
        quad(c, cam, px - 0.25, 1.98, px + 0.25, 2.2, SHELF_Z - 0.003, "#F2C94C", lw=3); wall_text(c, cam, txt, px, 2.05, SHELF_Z - 0.004, 0.11, "#E24A3B", 0)
    for i in range(14):                                                         # overstock boxes on top
        x = -8.5 + i * 1.25; box(c, cam, x, SHELF_H, SHELF_Z + 0.1, x + 0.9, SHELF_H + 0.45 + 0.1 * (i % 2), SHELF_Z + 0.6, "#C9A46A", 3)

def bin_draw(c, cam, t):
    box(c, cam, 0.4, 0, 3.6, 1.1, 0.85, 4.5, "#E24A3B", 4)
    for i in range(6):
        x = 0.45 + (i % 3) * 0.22; z = 3.7 + (i // 3) * 0.35
        box(c, cam, x, 0.85, z, x + 0.18, 1.0 + 0.04 * (i % 2), z + 0.25, PROD[(i + 2) % 8], 2)
    quad(c, cam, 0.5, 0.35, 1.0, 0.6, 3.599, "#FFFFFF", lw=3); wall_text(c, cam, "SALE", 0.75, 0.42, 3.598, 0.14, "#E24A3B", 0)
def mop_draw(c, cam, t):
    c.save(); _mop(c, OffCam(cam, -2.2), t); c.restore()
class OffCam(Cam):
    def __init__(s, cam, dx): Cam.__init__(s, cam.x - dx, cam.y, cam.z, cam.f)
def _mop(c, cam, t):
    box(c, cam, -3.9, 0, 3.5, -3.45, 0.4, 3.9, "#F2C94C", 4); box(c, cam, -3.85, 0.38, 3.55, -3.5, 0.41, 3.85, "#6FA8D6", 2)
    a, b = cam.P((-3.6, 0.35, 3.7)), cam.P((-3.4, 1.5, 3.75)); stick_line(c, a, b, "#C98B3E", 6)
    sp = [cam.P(q) for q in ((-2.9, 0, 3.4), (-2.75, 0.7, 3.45), (-2.6, 0, 3.5))]
    c.move_to(*sp[0]); c.line_to(*sp[1]); c.line_to(*sp[2]); c.close_path(); c.set_source_rgb(*hx("#F2C94C")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    wall_text(c, cam, "!", -2.75, 0.18, 3.44, 0.3, "#1B1F2E", 0)

# ------------------------------------------------------------------ trolley (real shape) + where its handle is
def trolley_x0(t):
    if t < 3.0 or t >= 12.0: return JAKE.pos(t)[0] + 0.36
    return -0.95 + 0.36
def handle_pts(t):
    x0 = trolley_x0(t); return (x0 - 0.1, 0.6, 4.07), (x0 - 0.1, 0.6, 4.33)
def trolley_draw(c, cam, t):
    x0 = trolley_x0(t); x1 = x0 + 0.56; z0, z1 = 4.04, 4.36; yb, yt = 0.28, 0.64
    # chassis + wheels
    for (wx, wz) in ((x0 + 0.06, z0 + 0.04), (x1 - 0.04, z0 + 0.04), (x0 + 0.06, z1 - 0.04), (x1 - 0.04, z1 - 0.04)):
        a = cam.P((wx, yb, wz)); b = cam.P((wx, 0.09, wz)); stick_line(c, a, b, "#8A93A3", 3)
        p = cam.P((wx, 0.05, wz)); r = cam.f * 0.05 / max(0.3, wz - cam.z); c.arc(*p, r, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    a = cam.P((x0 + 0.06, 0.14, z0 + 0.04)); b = cam.P((x1 - 0.04, 0.14, z0 + 0.04)); stick_line(c, a, b, "#8A93A3", 3)
    # wire basket: back + floor + items + front grid
    poly(c, cam, [(x0, yb, z1), (x1, yb, z1), (x1 + 0.05, yt, z1), (x0, yt, z1)], (0.78, 0.82, 0.88), lw=3, a=0.55)
    items = [("#E24A3B", 0.0), ("#3E9B5A", 0.18), ("#3F7CC4", 0.36)]
    for (col, dx) in items: box(c, cam, x0 + 0.06 + dx * 0.7, yb, z0 + 0.08, x0 + 0.17 + dx * 0.7, yb + 0.28 + 0.04 * (dx > 0.2), z0 + 0.22, col, 3)
    if t >= T_LAND:
        bounce = max(0, 0.08 * math.sin((t - T_LAND) * 14) * math.exp(-(t - T_LAND) * 5))
        q = cam.P((x0 + 0.42, yt + 0.0 + bounce, z0 + 0.15)); crisps_bag(c, q[0], q[1], cam.f / (z0 + 0.15 - cam.z) * 0.0016, 0.4)
    c.set_source_rgba(*hx("#AEB6C4"), 1); c.set_line_width(2.5)
    for i in range(7):
        x = x0 + i * 0.09; a, b = cam.P((x, yb, z0)), cam.P((x + 0.006 * i, yt, z0)); c.move_to(*a); c.line_to(*b)
    for j in range(5):
        y = yb + j * (yt - yb) / 4; a, b = cam.P((x0, y, z0)), cam.P((x1 + 0.04 * j / 4, y, z0)); c.move_to(*a); c.line_to(*b)
    c.stroke()
    for (pa, pb) in (((x0, yt, z0), (x1 + 0.05, yt, z0)), ((x0, yb, z0), (x1, yb, z0)), ((x0, yb, z0), (x0, yt, z0)), ((x1, yb, z0), (x1 + 0.05, yt, z0)), ((x1 + 0.05, yt, z0), (x1 + 0.05, yt, z1))):
        stick_line(c, cam.P(pa), cam.P(pb), "#C9CED6", 3)
    h0, h1 = handle_pts(t)
    stick_line(c, cam.P((x0, yt, z0 + 0.02)), cam.P(h0), "#C9CED6", 3); stick_line(c, cam.P((x0, yt, z1 - 0.02)), cam.P(h1), "#C9CED6", 3)
    stick_line(c, cam.P(h0), cam.P(h1), "#E24A3B", 6)                        # red handle bar
TROLLEY = Thing('trolley', -0.12, 4.04, 0.62, 4.36, trolley_draw, 0, 0.66)
TROLLEY.move = lambda t: (trolley_x0(t), 0.0)

# ------------------------------------------------------------------ Jake
JR = [(0.0, -4.2, 4.2), (3.0, -0.95, 4.2), (6.6, -0.95, 4.2), (6.85, -0.95, 3.6), (7.15, 0.15, 3.6), (11.0, 0.15, 3.6),
      (11.6, -0.95, 3.6), (11.9, -0.95, 4.2), (12.0, -0.95, 4.2), (DUR, -3.6, 4.2)]
def jake_poses(t, moving, facing):
    h0, h1 = handle_pts(t)
    if t < 3.0:
        p = pose('push', t, True, 6.5, 1); p['exp'] = 'smug'; p['look'] = (1, 0.2); p['reach'] = {0: h0, 1: h1}; return p
    if t < 3.35:
        p = dict(pose('idle', t), facing=1, exp='happy', look=(-1, -0.6)); p['reach'] = {0: h0, 1: h1}; p['reach_w'] = 1 - (t - 3.0) / 0.35; return p
    if t < T_GRAB + 0.1:                                                        # crouch side-on, hand to the crisps
        p = blend(dict(pose('idle', t), facing=-1), dict(pose('pickup', t), facing=-1), (t - 3.35) / 0.25); p['exp'] = 'happy'; p['look'] = (-1, 0.6)
        p['reach'] = {0: (GRAB_X, 0.25, SHELF_Z)}; p['reach_w'] = min(1, (t - 3.35) / 0.4); return p
    if t < 4.35:
        p = blend(dict(pose('pickup', t), facing=-1), dict(pose('idle', t), facing=1, arms=((14, 20), (60, 40))), (t - T_GRAB - 0.1) / 0.3); p['exp'] = 'smug'; return p
    if t < T_REL: p = blend(dict(pose('idle', t), facing=1, arms=((14, 20), (60, 40))), dict(pose('windup', t), facing=1), (t - 4.35) / 0.25); p['look'] = (1, 0.3); return p
    if t < 5.45: p = blend(dict(pose('windup', t), facing=1), dict(pose('throw', t), facing=1), (t - T_REL) / 0.1); p['look'] = (1, 0.3); return p
    if t < 6.6: p = blend(dict(pose('throw', t), facing=1), dict(pose('shock', t), facing=1), (t - 5.6) / 0.15) if t > 5.6 else dict(pose('throw', t), facing=1); p['look'] = (1, 0); return p
    if t < 7.15: p = pose('sneak', t, True, 11, 1 if JAKE.pos(t)[2] >= 0 else 0); p['exp'] = 'shock'; return p
    if t < 11.0:                                                                # hiding behind the bin, peeking
        p = blend(dict(pose('shock', t), facing=1), dict(pose('hide', t), facing=1), (t - 7.15) / 0.2)
        p['reach'] = {1: (0.4, 0.62, 3.7)}; p['reach_w'] = min(1, (t - 7.15) / 0.3)
        peek = 9.0 < t < 9.8
        p['exp'] = 'happy' if t > 10.5 else 'worried'; p['look'] = (1, -0.2) if not peek else (1, -0.6); p['bob'] = p.get('bob', 120) - (30 if peek else 0)
        if t > 10.5: p = blend(p, dict(pose('relief', t), facing=1), (t - 10.5) / 0.4)
        return p
    if t < 12.0: p = pose('walk', t, True, 7, -1 if t < 11.6 else 0); p['exp'] = 'smug'; p['reach'] = {1: h0}; p['reach_w'] = max(0, (t - 11.6) / 0.4); return p
    p = pose('walk', t, True, 6.5, -1); p['exp'] = 'happy'; p['look'] = (-1, 0); p['reach'] = {1: h0}; return p
JAKE = Actor('Jake', B.JAKE, JR, poses=jake_poses, hero=True, gain=0.3)
def held_crisps(c, x, y, sc):
    crisps_bag(c, x, y + 40 * sc, sc * 0.9, 0.2)
JAKE.props = [(T_GRAB, 4.2, 0, held_crisps), (4.2, T_REL, 1, held_crisps)]
TROLLEY.owner = JAKE

# ------------------------------------------------------------------ guard
GR = [(5.6, 5.2, 4.0), (8.3, 2.3, 4.0), (10.4, 2.3, 4.0), (DUR + 1, 6.8, 4.0)]
def sweep(t): return math.sin((t - 5.5) * 1.5)
def torch_target(t):
    gx = GUARDA.pos(t)[0]
    if t < 7.2: return (gx - 2.2 + 0.5 * sweep(t), 4.0 + 0.35 * sweep(t))
    if t < 8.3: return (max(0.95, gx - 1.6 + 0.4 * sweep(t)), 3.9 + 0.3 * sweep(t))
    if t < 8.9: return (max(0.95, gx - 1.3 + 0.5 * sweep(t)), 3.8 + 0.3 * sweep(t))
    if t < 10.0: return (trolley_x0(t) + 0.4, 4.2)                           # spots the trolley
    if t < 10.4: return (gx - 0.8, 4.0)
    return (gx + 2.0, 4.0)
def guard_poses(t, moving, facing):
    gx = GUARDA.pos(t)[0]; tt = torch_target(t)
    if moving and t < 9: p = pose('walk', t, True, 5.5, -1); p['exp'] = 'idle'; p['look'] = (-1, 0.2)
    elif t < 9.4: p = dict(pose('idle', t), facing=-1, exp='idle', look=(-1, 0.4))
    elif t < 10.0: p = dict(pose('idle', t), facing=-1, exp='worried', look=(-1, 0.2))
    elif t < 10.4: p = dict(pose('idle', t), facing=0, arms=((60, 70), (14, 20)), exp='idle', look=(0, -0.4))      # shrug
    else: p = pose('walk', t, True, 5.5, 1); p['look'] = (1, 0)
    hand = 1 if p['facing'] == 1 else 0; GUARDA._th = hand
    dirn = 1 if p['facing'] == 1 else -1
    if t >= T_TORCH: p['reach'] = {hand: (gx + dirn * 0.4, 0.95, 3.9)}
    if 9.4 < t < 10.0: p['reach'][1 - hand] = (gx + 0.05, 1.6, 3.95)            # scratches his head with the other hand
    return p
GUARDA = Actor('guard', GUARD, GR, poses=guard_poses, gain=0.75, step='heavy')
def torch_prop(c, x, y, sc):
    c.save(); c.translate(x, y); c.rectangle(-30 * sc, -14 * sc, 60 * sc, 28 * sc); c.set_source_rgb(*hx("#2A2F3D")); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(5 * sc); c.stroke(); c.restore()
GUARDA._th = 0
GUARDA.props = [(T_TORCH, 99, 0, lambda c, x, y, sc: torch_prop(c, x, y, sc) if GUARDA._th == 0 else None), (T_TORCH, 99, 1, lambda c, x, y, sc: torch_prop(c, x, y, sc) if GUARDA._th == 1 else None)]
JAKE.light_from = lambda t: GUARDA.pos(t)[:2] if T_TORCH < t < 10.6 and GUARDA.pos(t)[0] < 4.0 else None

THINGS = [Thing('shelf', -9.0, SHELF_Z, 9.0, SHELF_Z + 0.7, shelf_draw, 0, SHELF_H), Thing('sale bin', 0.4, 3.6, 1.1, 4.5, bin_draw, 0, 1.05),
          Thing('mop', -6.15, 3.4, -4.75, 3.9, mop_draw, 0, 1.5), TROLLEY]
ACTORS = [JAKE, GUARDA]

CAM = FollowCam(JAKE, frac=0.31, sx=0.38, eye=1.05, f=1100, stiff=3.0, cues=[
    (3.2, dict(frac=0.44, sx=0.55, eye=0.7)),                                  # low, close on the grab
    (4.3, dict(frac=0.33, sx=0.33, eye=1.0)),                                  # the throw, trolley in frame
    (T_TORCH - 0.05, {'at': (3.9, 4.0), 'frac': 0.27, 'sx': 0.5, 'eye': 1.0, 'k': 9.0}),   # whip to the torch coming down the aisle
    (6.45, dict(frac=0.33, sx=0.4, eye=1.0, k=7.0)),                           # back to Jake: run!
    (7.2, dict(frac=0.50, sx=0.36, eye=0.6, k=3.0)),                           # tight + low behind the bin
    (8.0, {'frac': 0.27, 'eye': 0.85, 'with': [GUARDA], 'k': 3.0}),            # two-shot: guard spots the trolley
    (10.45, dict(frac=0.48, sx=0.42, eye=0.65, k=3.5)),                        # relief close-up
    (11.0, dict(frac=0.30, sx=0.56, eye=1.05, k=5.0))])                        # walk away

def lights(c, cam, t, sc):
    f = flick(t)
    L = [point_light(cam, (3.0, 1.2, 4.3), 1.1 * f, (1.0, 0.98, 0.9), 0.85 * f), point_light(cam, (3.0, 3.2, 4.3), 0.5, (1, 1, 0.9), f),
         point_light(cam, (-1.0, 1.0, 4.2), 0.8, (0.75, 0.85, 1.0), 0.5), point_light(cam, (-4.0, 1.0, 4.2), 0.7, (0.75, 0.85, 1.0), 0.4),
         point_light(cam, (0.7, 1.0, 3.5), 0.8, (1.0, 0.4, 0.35), 0.25),       # the red bin catches a bit of light
         point_light(cam, (1.08, 3.1, 3.89), 0.15, (1, 0.2, 0.2), 1.0 if (t % 1.0) < 0.5 else 0.0)]
    if t > T_TORCH and getattr(GUARDA, '_hands', None):
        hand = GUARDA._hands[GUARDA._th]
        if hand: L.append(torch_beam(cam, hand, torch_target(t), spread=0.65, k=1.0)); L.append(('point', hand[0], hand[1], 70, (1, 0.95, 0.8), 1.0))
    return L

def heart(c, x, y, s, col="#FF4A5A"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0.35); c.curve_to(-1.2, -0.4, -0.6, -1.3, 0, -0.6); c.curve_to(0.6, -1.3, 1.2, -0.4, 0, 0.35); c.close_path(); c.restore()
    c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def overlay(c, cam, t, sc_):
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    if 5.6 < t < 6.6: react(c, hx_ + 120 * s, hy_ - 150 * s, '!', (t - 5.6) / 1.0, 1.1)
    if 7.2 < t < 10.5:
        ph = (t * 2.2) % 1; k = 1 + 0.25 * math.exp(-ph * 8) + 0.15 * math.exp(-max(0, ph - 0.2) * 8) * (ph > 0.2)
        heart(c, min(W - 90, hx_ + 170 * s), hy_ - 190 * s, 52 * k)
    if 9.0 < t < 10.2 and hasattr(GUARDA, '_head'): react(c, GUARDA._head[0] - 110 * GUARDA._sc, GUARDA._head[1] - 150 * GUARDA._sc, '?', (t - 9.0) / 1.2, 1.0)
    if T_REL < t < T_LAND:                                                      # crisps flying into the trolley (readable arc + spin)
        u = (t - T_REL) / (T_LAND - T_REL); p0 = cam.P((-0.85, 1.0, 4.15)); p1 = cam.P((trolley_x0(t) + 0.42, 0.66, 4.2))
        x = lerp(p0[0], p1[0], u); y = lerp(p0[1], p1[1], u) - 260 * s * math.sin(math.pi * u)
        crisps_bag(c, x, y, s * 0.9, u * 6.0)
    if t < 2.8: label(c, "SUPERMARKET, 2 AM", t, 0.05, "#ffd23f", size=70)
    if T_TORCH + 0.1 < t < 6.4: label(c, "SECURITY!", t, T_TORCH + 0.1, "#ff6b5b", size=80)
    if 12.0 < t < DUR: label(c, "GOT AWAY WITH IT", t, 12.0, "#ffd23f", size=70)
    if 10.6 < t < 11.6: sparkles(c, hx_, hy_ + 40 * s, t, n=5, spread=220)

# ------------------------------------------------------------------ sound
def heartbeat():
    n = int(0.16 * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(3)
    th = (np.sin(2 * np.pi * 48 * tt) + 0.4 * rng.standard_normal(n) * np.exp(-tt * 60)) * np.exp(-tt * 22)
    return np.concatenate([th, np.zeros(int(0.09 * SR)), th * 0.65]).astype(np.float32)
def drone(d):
    n = int(d * SR); tt = np.arange(n) / SR; env = np.minimum(1, tt / 2.5) * np.minimum(1, (d - tt) / 0.8)
    return ((np.sin(2 * np.pi * 41 * tt) + 0.5 * np.sin(2 * np.pi * 61.5 * tt + 0.3 * np.sin(tt * 2))) * env * 0.5).astype(np.float32)
def buzz(d):
    n = int(d * SR); tt = np.arange(n) / SR; on = np.array([flick(x) for x in tt[::480]]).repeat(480)[:n]
    return (0.25 * np.sign(np.sin(2 * np.pi * 100 * tt)) * on * 0.2 + 0.05 * np.random.default_rng(1).standard_normal(n) * (on < 0.5)).astype(np.float32)
EV = [(3.38, ('clothing movement 1', 0, 0.8), 0.45), (T_GRAB - 0.05, ('bag of tortilla chips 1', 0, 0.7), 0.65), (4.0, ('clothing movement 2', 0, 0.6), 0.35),
      (T_REL - 0.03, 'swoosh 1', 0.45), (T_LAND - 0.02, ('bag of tortilla chips 2', 0, 0.6), 0.7), (T_LAND, ('plastic wrapped item set down on wood 1', 0, 0.5), 0.35),
      (T_TORCH, 'light switch on', 0.7), (T_TORCH, lambda: drone(5.0), 0.45), (7.12, ('clothing movement 2', 0, 0.7), 0.6),
      (9.4, ('clothes ruffle 1', 0, 0.7), 0.45), (10.05, ('clothes ruffle 1', 0.3, 0.5), 0.35), (11.0, ('body get up 1', 0, 1.0), 0.45), (0, lambda: buzz(DUR), 0.25)]
for k in range(int((10.4 - 7.2) / 0.45)): EV.append((7.2 + k * 0.45, heartbeat, 0.7))
for k in range(6): EV.append((k * 0.5, ('shelves rattling 1', 0.3 + (k % 3) * 0.8, 0.5), 0.22))
for k in range(7): EV.append((12.0 + k * 0.45, ('shelves rattling 1', 0.2 + (k % 3) * 0.8, 0.45), 0.2))
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, ambience=[('cold storage fan', 2, 0.25), ('ventilation hum', 0, 0.12)],
              sfx_events=EV, name='market v3', darkness=0.8, lights=lights)
SCENE.must_see = [(6.1, 6.4, GUARDA), (8.8, 10.3, GUARDA)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Supermarket v2.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/mk_sheet.png', every=0.5); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
