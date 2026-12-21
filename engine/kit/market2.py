"""Practice round 2 (engine v2): supermarket after closing, lights off.
Jake sneaks a trolley along the aisle, crouches for crisps on the bottom shelf, throws them in, a security guard's torch
sweeps the aisle, Jake hides behind the sale bin, the guard gives up, Jake sneaks off.
New skills: pose blending, crouch/pickup/hide/windup/throw poses, a pushed trolley that moves with Jake,
dark scene + light pools + a sweeping torch beam."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text, floor, gridlines, PROD, rnd
from sets26 import NPC, P_GREEN, stick_line
from fx import sparkles

DUR = 14.0
GUARD = NPC('#1F3A6B', '#2B1B12', cap=True, legs='#141A2E')
SHELF_Z = 4.8

def background(c, cam, t):
    floor(c, cam, -8, 8, -2, 10, "#D9DEE6"); gridlines(c, cam, -8, 8, -2, 10, 0.5, 0.5, "#AEB5C2", 0.9)
    quad(c, cam, -8, 0, 8, 3.4, 9.5, "#E9E3D6")
    poly(c, cam, [(-8, 3.4, -2), (8, 3.4, -2), (8, 3.4, 9.5), (-8, 3.4, 9.5)], hx("#2A2F3D"))
    for k in range(5):                                                       # back-wall freezers (behind the tall shelf)
        x0 = -7.5 + k * 3.1; box(c, cam, x0, 0, 8.9, x0 + 2.9, 2.2, 9.5, "#E9EEF5", 4); quad(c, cam, x0 + 0.1, 0.2, x0 + 2.8, 2.1, 8.89, "#9FD8F2")
    quad(c, cam, 3.6, 2.6, 4.6, 2.95, 9.45, "#1E8B4C"); wall_text(c, cam, "EXIT", 4.1, 2.68, 9.44, 0.22, "#FFFFFF", 3)
    for x in (-4.5, 0.0, 4.5):                                               # hanging aisle signs
        p0, p1 = cam.P((x, 3.4, 7.0)), cam.P((x, 2.75, 7.0)); c.move_to(*p0); c.line_to(*p1); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        box(c, cam, x - 0.6, 2.45, 6.95, x + 0.6, 2.75, 7.05, "#E24A3B", 4)
        wall_text(c, cam, {-4.5: "AISLE 6", 0.0: "AISLE 7", 4.5: "AISLE 8"}[x], x, 2.53, 6.94, 0.17, "#FFFFFF", 4)
    for k in range(4): box(c, cam, -6 + k * 4, 3.3, 3.5, -4.5 + k * 4, 3.36, 3.8, "#F4F2EA", 2)          # ceiling lights (off)

def aisle_sign(c, cam, t):
    for x in (-3.0, 3.0):
        p0, p1 = cam.P((x, 3.4, 4.3)), cam.P((x, 2.7, 4.3)); c.move_to(*p0); c.line_to(*p1); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        box(c, cam, x - 0.55, 2.4, 4.25, x + 0.55, 2.7, 4.35, "#E24A3B", 4); wall_text(c, cam, "AISLE 7  SNACKS", x, 2.48, 4.24, 0.12, "#FFFFFF", 3)

def shelf_draw(c, cam, t):
    box(c, cam, -7.0, 0, SHELF_Z, 7.0, 2.0, SHELF_Z + 0.7, "#D8DCE3", 4)
    r = rnd(7)
    for lvl in range(4):
        y = 0.08 + lvl * 0.47
        quad(c, cam, -7.0, y, 7.0, y + 0.04, SHELF_Z - 0.001, "#9AA3B0", lw=2)
        x = -6.95
        while x < 6.8:
            w = 0.14 + r.random() * 0.14; h = 0.22 + r.random() * 0.15; col = r.choice(PROD)
            if not (lvl == 0 and -1.15 < x < -0.65 and t > PICK):          # the crisps Jake takes leave a gap
                quad(c, cam, x, y + 0.04, x + w, y + 0.04 + h, SHELF_Z - 0.002, col, lw=2)
            x += w + 0.025
    for (px, txt) in ((-3.0, "2 FOR 1"), (2.2, "SALE"), (5.0, "NEW!")):
        quad(c, cam, px - 0.25, 1.98, px + 0.25, 2.2, SHELF_Z - 0.003, "#F2C94C", lw=3); wall_text(c, cam, txt, px, 2.05, SHELF_Z - 0.004, 0.11, "#E24A3B", 0)

def bin_draw(c, cam, t):
    box(c, cam, 0.4, 0, 3.6, 1.1, 0.85, 4.5, "#E24A3B", 4)
    for i in range(6):
        x = 0.45 + (i % 3) * 0.22; z = 3.7 + (i // 3) * 0.35
        box(c, cam, x, 0.85, z, x + 0.18, 1.0 + 0.04 * (i % 2), z + 0.25, PROD[(i + 2) % 8], 2)
    quad(c, cam, 0.5, 0.35, 1.0, 0.6, 3.599, "#FFFFFF", lw=3); wall_text(c, cam, "SALE", 0.75, 0.42, 3.598, 0.14, "#E24A3B", 0)
def cans_draw(c, cam, t):
    for row in range(4):
        for i in range(4 - row):
            x = -5.6 + row * 0.12 + i * 0.25; y = row * 0.26
            box(c, cam, x, y, 3.2, x + 0.22, y + 0.26, 3.45, ["#3F7CC4", "#E24A3B", "#3E9B5A", "#F2C94C"][row], 3)

# ---------------- Jake + trolley
PICK, THROW = 4.1, 4.75
r1 = [(0.0, -4.0, 4.2), (3.0, -0.95, 4.2)]
JR = hold(r1, 10.9) + [(14.0, -4.4, 4.2)]
def jake_poses(t, moving, facing):
    if t < 3.0: p = pose('push', t, True, 6.0, 1)
    elif t < 3.4: p = dict(pose('idle', t), facing=0, look=(-0.5, 0.7))
    elif t < PICK + 0.05: p = blend(dict(pose('idle', t), facing=0), pose('pickup', t), (t - 3.4) / 0.3)
    elif t < 4.45: p = blend(pose('pickup', t), dict(pose('idle', t), facing=0), (t - PICK - 0.05) / 0.3)
    elif t < THROW: p = blend(dict(pose('idle', t), facing=0), pose('windup', t), (t - 4.45) / 0.2)
    elif t < 5.3: p = blend(pose('windup', t), pose('throw', t), (t - THROW) / 0.12)
    elif t < 5.85: p = dict(pose('shock', t), facing=0, look=(1, 0))
    elif t < 10.3: p = blend(dict(pose('shock', t), facing=0), pose('hide', t), (t - 5.85) / 0.25); p['look'] = (1, 0); p['exp'] = 'worried'
    elif t < 10.9: p = blend(pose('hide', t), dict(pose('relief', t), facing=0), (t - 10.3) / 0.4)
    else: p = dict(pose('sneak', t, True, 6.5, -1), arms=((60 + 10 * math.sin(t * 6.5), 85), (70, 5)), exp='smug')
    if 'facing' not in p or p['facing'] is None: p['facing'] = 0
    return p
def chips(c, x, y, sc):
    w, h = 90 * sc, 120 * sc
    c.move_to(x - w / 2, y - 10 * sc); c.line_to(x + w / 2, y - 10 * sc); c.line_to(x + w / 2 * 0.9, y + h); c.line_to(x - w / 2 * 0.9, y + h); c.close_path()
    c.set_source_rgb(*hx("#F2C94C")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6 * sc); c.stroke()
    c.arc(x, y + h * 0.5, 22 * sc, 0, 6.3); c.set_source_rgb(*hx("#E24A3B")); c.fill()
JAKE = Actor('Jake', B.JAKE, JR, poses=jake_poses, hero=True, props=[(PICK, THROW, 1, chips)], gain=0.28)

def trolley_offset(t):
    x, z, _, _ = JAKE.pos(t); return x + 0.42 - (-0.95), 0.0          # trolley sits just right of Jake (in front when pushing, pulled behind after)
def trolley_draw(c, cam, t):
    dx, _ = trolley_offset(t); x = -0.95 + dx - 0.42 + 0.35; z = 4.2
    box(c, cam, x, 0.35, z - 0.25, x + 0.75, 0.95, z + 0.25, (0.85, 0.88, 0.92), 3)
    for i in range(1, 5):
        a = cam.P((x + i * 0.15, 0.35, z - 0.25)); b = cam.P((x + i * 0.15, 0.95, z - 0.25)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgba(*hx("#6A7280"), 0.9); c.set_line_width(2.5); c.stroke()
    a = cam.P((x, 0.95, z - 0.25)); b = cam.P((x - 0.12, 1.1, z - 0.25)); stick_line(c, a, b, "#6A7280", 5)        # handle
    for (wx, wz) in ((x + 0.05, z - 0.2), (x + 0.7, z - 0.2)):
        a = cam.P((wx, 0.35, wz)); b = cam.P((wx, 0.07, wz)); stick_line(c, a, b, "#6A7280", 4)
        p = cam.P((wx, 0.07, wz)); r = cam.f * 0.07 / max(0.3, wz - cam.z); c.arc(*p, r, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    items = [("#E24A3B", 0), ("#3E9B5A", 0), ("#3F7CC4", 0)] + ([("#F2C94C", 1)] if t > THROW + 0.3 else [])
    for i, (col, chip) in enumerate(items):
        box(c, cam, x + 0.08 + i * 0.16, 0.95, z - 0.15, x + 0.22 + i * 0.16, 1.12 + 0.05 * (i % 2), z + 0.1, col, 3)
    if THROW < t < THROW + 0.3:                                              # crisps flying into the trolley
        u = (t - THROW) / 0.3; hp = JAKE._hands[1] if getattr(JAKE, '_hands', None) else cam.P((-0.9, 1.4, 4.2))
        tgt = cam.P((x + 0.55, 1.15, z)); px_, py_ = lerp(hp[0], tgt[0], u), lerp(hp[1], tgt[1], u) - 160 * math.sin(math.pi * u)
        chips(c, px_, py_, JAKE._sc * 0.9 if hasattr(JAKE, '_sc') else 0.5)
TROLLEY = Thing('trolley', -0.95 - 0.42 + 0.35, 3.95, -0.95 - 0.42 + 1.1, 4.45, trolley_draw, 0, 1.1)
TROLLEY.move = lambda t: (trolley_offset(t)[0], 0.0); TROLLEY.owner = JAKE

# ---------------- guard with torch
GR = [(5.0, 4.6, 4.0), (7.6, 1.5, 4.0), (9.9, 1.5, 4.0), (13.0, 5.5, 4.0), (DUR + 1, 5.5, 4.0)]
def sweep(t): return 0.9 * math.sin((t - 5.0) * 1.6)
def guard_poses(t, moving, facing):
    if moving: p = pose('walk', t, True, 6.0, facing); p['arms'] = ((25 + 20 * math.sin(t * 6), 35), (85 + 6 * math.sin(t * 3), 5)) if facing < 0 else ((85, 5), (25 + 20 * math.sin(t * 6), 35))
    elif t < 9.6: p = dict(pose('idle', t), facing=-1, arms=((14, 20), (85 + 12 * sweep(t), 5)), look=(-1, 0.3 * sweep(t)))
    else: p = dict(pose('idle', t), facing=0, arms=((40, 60), (40, 60)), exp='idle', look=(0, -0.3))         # shrug
    p['exp'] = p.get('exp', 'idle'); return p
def torch(c, x, y, sc):
    c.save(); c.translate(x, y); c.rotate(math.pi / 2 if GUARDA.pos(c._t)[2] <= 0 else -math.pi / 2)
    c.rectangle(-12 * sc, -20 * sc, 60 * sc, 26 * sc); c.set_source_rgb(*hx("#2A2F3D")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5 * sc); c.stroke(); c.restore()
def torch_prop(c, x, y, sc):
    c.arc(x, y, 22 * sc, 0, 6.3); c.set_source_rgb(*hx("#2A2F3D")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5 * sc); c.stroke()
    if 5.05 < c._t if hasattr(c, '_t') else True: c.arc(x, y, 12 * sc, 0, 6.3); c.set_source_rgb(1, 0.97, 0.8); c.fill()
GUARDA = Actor('guard', GUARD, GR, poses=guard_poses, gain=0.7, props=[(5.0, 99, 1, torch_prop)])

THINGS = [Thing('shelf', -7.0, SHELF_Z, 7.0, SHELF_Z + 0.7, shelf_draw, 0, 2.0), Thing('sale bin', 0.4, 3.6, 1.1, 4.5, bin_draw, 0, 1.05),
          Thing('cans', -5.65, 3.2, -4.6, 3.45, cans_draw, 0, 1.05), TROLLEY]
ACTORS = [JAKE, GUARDA]

CAM = FollowCam(JAKE, frac=0.30, sx=0.40, eye=1.3, f=1100, stiff=3.0,
                cues=[(3.3, dict(frac=0.34, sx=0.42)), (5.0, dict(frac=0.27, sx=0.3)), (7.3, {'frac': 0.26, 'eye': 0.95, 'with': [GUARDA]}), (10.2, dict(frac=0.31, sx=0.5, eye=1.3)), (11.2, dict(frac=0.29, sx=0.62))])

def torch_on(t): return 5.0 < t < 13.4 and not (9.9 < t < 10.0)
def lights(c, cam, t, sc):
    L = [point_light(cam, (-6.5, 2.2, 4.6), 2.5, (0.6, 0.9, 1.0), 0.8),
         point_light(cam, (-1.0, 1.1, 4.3), 0.95, (0.8, 0.85, 1.0), 0.6),               # dim night light over Jake's spot
         point_light(cam, (-3.5, 1.4, 4.6), 0.9, (0.8, 0.85, 1.0), 0.4), point_light(cam, (2.5, 1.4, 4.6), 0.9, (0.8, 0.85, 1.0), 0.4)]
    if torch_on(t) and t > 5.05 and getattr(GUARDA, '_hands', None):
        gx, gz, _, _ = GUARDA.pos(t); moving = GUARDA.pos(t)[3]
        hand = GUARDA._hands[0] if (moving and GUARDA.pos(t)[2] > 0) else GUARDA._hands[1]
        dirn = 1 if (moving and GUARDA.pos(t)[2] > 0) else -1
        tgt = (gx + dirn * (2.0 + 0.4 * sweep(t)), 4.0 + 0.4 * sweep(t)) if not (7.6 < t < 9.9) else (gx - 1.9 + 0.9 * sweep(t), 3.6 + 0.3 * math.cos(t * 1.6))
        L.append(torch_beam(cam, hand, tgt, spread=0.6, k=1.0))
        L.append(('point', hand[0], hand[1], 90, (1, 0.95, 0.8), 1.0))
    return L

def overlay(c, cam, t, sc_):
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    if 5.3 < t < 6.4: react(c, hx_ + 120 * s, hy_ - 150 * s, '!', (t - 5.3) / 1.1, 1.1)
    if 6.5 < t < 10.2:
        k = 1 + 0.12 * abs(math.sin(t * 7.5)); outline_text(c, "thump thump", min(W - 230, max(230, hx_ + 40 * s)), hy_ - 250 * s * k, 58 * k, "#FF6B5B", 7)
    if 9.6 < t < 10.7 and hasattr(GUARDA, '_head'): react(c, GUARDA._head[0] - 110 * GUARDA._sc, GUARDA._head[1] - 150 * GUARDA._sc, '?', (t - 9.5) / 1.1, 1.0)
    if t < 2.6: label(c, "SUPERMARKET, 2 AM", t, 0.05, "#ffd23f", size=70)
    if 11.0 < t < 14: label(c, "GOT AWAY WITH IT", t, 11.0, "#ffd23f", size=70)
    if 10.6 < t < 12.0: sparkles(c, hx_, hy_ + 40 * s, t, n=5, spread=220)

def foreground(c, cam, t): pass

def heartbeat():
    n = int(0.25 * SR); tt = np.arange(n) / SR; s = np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 18)
    return np.concatenate([s, np.zeros(int(0.06 * SR)), s * 0.7]).astype(np.float32)
EV = [(5.0, 'light switch on', 0.6), (3.45, ('clothing movement 1', 0, 0.8), 0.45), (PICK, ('bag of tortilla chips 1', 0, 0.7), 0.6),
      (THROW - 0.02, 'swoosh 1', 0.35), (THROW + 0.3, ('bag of tortilla chips 2', 0, 0.6), 0.6), (5.88, ('clothing movement 2', 0, 0.7), 0.5),
      (9.5, ('clothes ruffle 1', 0, 0.6), 0.4), (10.35, ('body get up 1', 0, 1.0), 0.4)]
for k in range(int((10.2 - 6.4) / 0.75)): EV.append((6.4 + k * 0.75, heartbeat, 0.55))
for k in range(6): EV.append((k * 0.5, ('shelves rattling 1', 0.3 + (k % 3) * 0.8, 0.5), 0.22))     # trolley wheels while pushing
for k in range(6): EV.append((11.0 + k * 0.5, ('shelves rattling 1', 0.2 + (k % 3) * 0.8, 0.5), 0.2))
CAM.cues = sorted(CAM.cues, key=lambda q: q[0])
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, foreground=foreground,
              ambience=[('cold storage fan', 2, 0.28), ('ventilation hum', 0, 0.12)], sfx_events=EV, name='market', darkness=0.72, lights=lights)

def _draw(t):           # torch prop needs t
    return Scene.draw(SCENE, t)

SCENE.must_see = [(8.15, 10.1, GUARDA)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Supermarket.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/mk_sheet.png', every=0.5); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
