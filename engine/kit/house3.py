"""Practice round 3 (engine v2): stairs + height. 3 AM, a clank downstairs. Jake tiptoes from his bedroom down the stairs
(feet on every step, creaks), one step CREAKS and he freezes, the dog bursts up the stairs, Jake slips and bumps down
the last steps on his bum, the dog licks him... lights on: Mum. BUSTED.
New: ground heights (stairs), floor objects, falls/slides, custom-drawn dog actor, lights switching on, camera follows height."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text, floor, gridlines
from sets26 import NPC, stick_line
import dog_bean as D
from fx import sparkles, burst

DUR = 15.0
MUM = NPC('#8E6CC8', '#5A2E1A', legs='#2A2F3D')
UP = 2.9                     # upstairs floor height
SX0, SX1, NST = 1.0, 4.5, 14
RUN, RISE = (SX1 - SX0) / NST, UP / NST
SZ0, SZ1 = 2.4, 3.6          # stair width (z)
T_CREAK, T_DOG, T_SLIP, T_LAND, T_LIGHT = 6.6, 8.3, 9.0, 9.9, 11.8

def stair_y(x):
    k = int((x - SX0) / RUN); f = (x - SX0) / RUN - k
    top_prev = UP - k * RISE; top = UP - (k + 1) * RISE
    return top_prev - RISE * ease(min(1, f / 0.35))
def ground(x, z, t=0):
    if x < SX0 and 1.0 < z < 5.0: return UP
    if SX0 <= x < SX1 and SZ0 - 0.05 < z < SZ1 + 0.05: return stair_y(x)
    return 0.0

# ------------------------------------------------------------------ background: house cutaway
def background(c, cam, t):
    c.rectangle(0, 0, W, H); c.set_source_rgb(*hx("#0B0E1A")); c.fill()
    # downstairs hall (x>1) + living room under the bedroom
    floor(c, cam, -4.5, 8.5, 1.0, 5.0, "#8A5A3C")
    c.set_source_rgba(*hx("#6E4630"), 0.8); c.set_line_width(2.5)
    for i in range(-22, 43): a, b = cam.P((i * 0.2, 0.002, 1.0)), cam.P((i * 0.2, 0.002, 5.0)); c.move_to(*a); c.line_to(*b)
    c.stroke()
    quad(c, cam, -4.5, 0, 8.5, 2.7, 5.0, "#3F5E8C")                                 # back wall downstairs
    quad(c, cam, -4.5, 2.9, 4.5, 5.6, 5.0, "#46679A")                                # back wall upstairs + stairwell
    quad(c, cam, 4.5, 2.7, 8.5, 5.6, 5.0, "#151A2C")                                 # above the hall ceiling (cut)
    for x in range(-4, 9): quad(c, cam, x * 1.0 - 0.02, 0.1, x * 1.0 + 0.02, 2.6, 4.99, "#365380", ol=False)     # wallpaper stripes
    poly(c, cam, [(4.5, 2.7, 1.0), (8.5, 2.7, 1.0), (8.5, 2.7, 5.0), (4.5, 2.7, 5.0)], hx("#2A3552"))   # hall ceiling
    # living room bits under the bedroom (sofa, lamp, TV)
    box(c, cam, -3.8, 0, 3.9, -1.6, 0.45, 4.8, "#5B4A8A", 4); box(c, cam, -3.8, 0.45, 4.55, -1.6, 0.95, 4.8, "#5B4A8A", 4)
    box(c, cam, -0.9, 0.5, 4.75, 0.5, 1.3, 4.85, "#1B1F2E", 4); quad(c, cam, -0.85, 0.55, 0.45, 1.25, 4.74, "#2A3552", lw=3)
    box(c, cam, -0.9, 0, 4.5, 0.5, 0.5, 4.9, "#8A5E3C", 4)
    # hall: front door, coat rack, pictures, light switch, radiator, shoes, dog bed + knocked bowl
    box(c, cam, 6.9, 0, 4.95, 7.9, 2.1, 5.0, "#C0663A", 4); quad(c, cam, 7.15, 1.3, 7.65, 1.85, 4.94, "#1E2F6B", lw=3)
    p = cam.P((7.75, 1.0, 4.94)); c.arc(*p, 7, 0, 6.3); c.set_source_rgb(*hx("#F2C94C")); c.fill()
    box(c, cam, 6.3, 1.9, 4.85, 6.7, 1.95, 5.0, "#7A4E30", 3)
    for i, col in enumerate(("#E24A3B", "#3F7CC4", "#F2C94C")):
        a = cam.P((6.38 + i * 0.13, 1.9, 4.9)); b = cam.P((6.38 + i * 0.13, 1.1, 4.88)); stick_line(c, a, b, col, cam.f * 0.07 / max(0.3, 4.9 - cam.z))
    box(c, cam, 5.85, 1.05, 4.97, 6.05, 1.3, 5.0, "#F4F1EA", 2)                      # light switch
    box(c, cam, 4.9, 0.15, 4.85, 5.9, 0.75, 5.0, "#E9E4D8", 3)                        # radiator
    for i in range(7): quad(c, cam, 4.95 + i * 0.14, 0.18, 5.0 + i * 0.14, 0.72, 4.84, "#CFC8B8", ol=False)
    for (x, col) in ((5.3, "#F2C94C"), (6.5, "#3E9B5A")): quad(c, cam, x - 0.25, 1.5, x + 0.25, 1.95, 4.99, col, lw=4)
    for i in range(3): box(c, cam, 6.95 + i * 0.25, 0, 4.4, 7.15 + i * 0.25, 0.1, 4.7, ["#1B1F2E", "#E24A3B", "#F4F4F4"][i], 2)
    # bedroom upstairs (floor slab + room)
    poly(c, cam, [(-4.5, UP, 1.0), (SX0, UP, 1.0), (SX0, UP, 5.0), (-4.5, UP, 5.0)], hx("#9A6A46"))
    c.set_source_rgba(*hx("#7A4E30"), 0.8); c.set_line_width(2.5)
    for i in range(-22, 6): a, b = cam.P((i * 0.2, UP + 0.002, 1.0)), cam.P((i * 0.2, UP + 0.002, 5.0)); c.move_to(*a); c.line_to(*b)
    c.stroke()
    poly(c, cam, [(-4.5, 5.6, 1.0), (SX1, 5.6, 1.0), (SX1, 5.6, 5.0), (-4.5, 5.6, 5.0)], hx("#2E3F66"))
    quad(c, cam, -3.4, UP + 1.0, -2.0, UP + 2.1, 4.99, "#14204D"); mp = cam.P((-2.4, UP + 1.8, 7)); c.arc(*mp, cam.f * 0.12 / max(0.3, 7 - cam.z), 0, 6.3); c.set_source_rgb(*hx("#F4F1DE")); c.fill()
    for (a0, a1, b0, b1) in ((-3.45, -1.95, UP + 2.05, UP + 2.12), (-3.45, -1.95, UP + 0.95, UP + 1.0), (-2.72, -2.68, UP + 1.0, UP + 2.05)):
        box(c, cam, a0, b0, 4.94, a1, b1, 5.0, "#ECE6D6", 3)
    box(c, cam, -3.7, UP, 3.9, -2.3, UP + 0.42, 4.95, "#3F7CC4", 4); box(c, cam, -3.65, UP + 0.42, 4.35, -3.15, UP + 0.56, 4.9, "#F7F5FA", 3)   # bed (duvet thrown back)
    box(c, cam, -3.7, UP, 4.9, -3.6, UP + 0.85, 4.98, "#6B4A33", 3); box(c, cam, -2.9, UP + 0.42, 3.95, -2.3, UP + 0.55, 4.9, "#2E5FA8", 3)
    p = cam.P((-1.75, UP + 1.0, 4.97)); quad(c, cam, -1.9, UP + 0.0, -1.5, UP + 0.6, 4.9, "#8A5E3C", lw=3)
    lc = cam.P((-1.7, UP + 0.68, 4.85)); outline_text(c, '3:00', lc[0], lc[1], cam.f * 0.1 / max(0.3, 4.85 - cam.z), '#FF4A3D', 3)
    for (x, col) in ((-1.4, "#E24A3B"), (-0.6, "#F2C94C")): quad(c, cam, x - 0.25, UP + 1.3, x + 0.25, UP + 1.9, 4.99, col, lw=4)       # posters
    for (x, z, col) in ((-1.0, 4.3, "#E24A3B"), (-0.6, 4.5, "#3E9B5A")): box(c, cam, x, UP, z, x + 0.2, UP + 0.18, z + 0.2, col, 3)  # toys
    # stair wall picture frames (go down with the stairs)
    for i, col in enumerate(("#F2C94C", "#5FA8D3", "#E57562", "#9BCF7A")):
        x = 1.6 + i * 0.8; y = stair_y(x) + 1.5
        quad(c, cam, x - 0.22, y - 0.28, x + 0.22, y + 0.28, 4.99, "#F4F1EA", lw=4); quad(c, cam, x - 0.16, y - 0.22, x + 0.16, y + 0.22, 4.985, col, lw=3)
    # cutaway section between floors (front edge) + under-stairs wall
    poly(c, cam, [(-4.5, 2.7, 1.0), (SX0, 2.7, 1.0), (SX0, UP, 1.0), (-4.5, UP, 1.0)], hx("#1B1F2E"))

def stairs_draw(c, cam, t):
    order = sorted(range(NST), key=lambda k: -abs((SX0 + (k + 0.5) * RUN) - cam.x))
    for k in order:
        x0 = SX0 + k * RUN; top = UP - (k + 1) * RISE
        box(c, cam, x0, 0, SZ0, x0 + RUN + 0.002, top, SZ1, "#B07A48" if k % 2 else "#9C6B3E", 3)
        quad(c, cam, x0, top - 0.02, x0 + RUN, top, SZ0 - 0.001, "#7A4E30", ol=False)
STAIRS = Thing('stairs', SX0, SZ0, SX1, SZ1, stairs_draw, 0, UP); STAIRS.floor = True
def landing_draw(c, cam, t):
    box(c, cam, SX0 - 0.12, UP, SZ0 - 0.1, SX0 - 0.04, UP + 0.6, SZ0 - 0.02, "#5A3A26", 3)        # newel post top
def banister_draw(c, cam, t):
    for k in range(0, NST + 1, 2):
        x = SX0 + k * RUN; y = UP - k * RISE; a = cam.P((x, y, SZ0 - 0.04)); b = cam.P((x, y + 0.5, SZ0 - 0.04)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgb(*hx("#5A3A26")); c.set_line_width(cam.f * 0.025 / max(0.3, SZ0 - cam.z)); c.stroke()
    a = cam.P((SX0 - 0.1, UP + 0.58, SZ0 - 0.04)); b = cam.P((SX1 + 0.1, 0.5, SZ0 - 0.04)); stick_line(c, a, b, "#7A4E30", cam.f * 0.03 / max(0.3, SZ0 - cam.z))
    a = cam.P((SX1 + 0.1, 0, SZ0 - 0.04)); b = cam.P((SX1 + 0.1, 0.9, SZ0 - 0.04)); stick_line(c, a, b, "#5A3A26", cam.f * 0.05 / max(0.3, SZ0 - cam.z))
BANISTER = Thing('banister', SX0, SZ0 - 0.08, SX1 + 0.15, SZ0 - 0.01, banister_draw, 0, UP + 0.6); BANISTER.solid = False; BANISTER.see_through = True
def dogbed_draw(c, cam, t):
    box(c, cam, 4.8, 0, 4.0, 5.8, 0.22, 4.7, "#C0663A", 4); box(c, cam, 4.9, 0.12, 4.1, 5.7, 0.2, 4.6, "#E8B04A", 2)
    # knocked-over bowl (on its side) + spilled biscuits
    p = cam.P((6.05, 0.09, 4.1)); r = cam.f * 0.12 / max(0.3, 4.1 - cam.z)
    c.save(); c.translate(*p); c.scale(0.6, 1); c.arc(0, 0, r, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#3F7CC4")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for i in range(6): q = cam.P((6.2 + 0.1 * i, 0.01, 4.05 + 0.07 * (i % 3))); c.arc(*q, 5, 0, 6.3); c.set_source_rgb(*hx("#8A5A3C")); c.fill()
DOGBED = Thing('dog bed', 4.8, 4.0, 5.8, 4.7, dogbed_draw, 0, 0.3)
THINGS = [STAIRS, BANISTER, DOGBED]

# ------------------------------------------------------------------ Jake
JR = [(0, -1.9, 3.3), (1.25, -1.9, 3.3), (1.6, -1.6, 3.0), (3.0, 0.95, 3.0), (T_CREAK, SX0 + 8 * RUN, 3.0), (7.6, SX0 + 8 * RUN, 3.0), (8.5, SX0 + 10 * RUN, 3.0),
      (T_SLIP, SX0 + 10 * RUN, 3.0), (T_LAND, 4.85, 3.0), (DUR + 1, 4.85, 3.0)]
def jake_poses(t, moving, facing):
    if t < 1.25:
        p = dict(pose('idle', t), facing=0, exp='idle' if t < 0.65 else 'shock', look=(1, 0.6) if t > 0.65 else (0, 0)); return p
    if t < 3.0: p = pose('sneak', t, True, 7, 1); p['exp'] = 'worried'; p['look'] = (1, 0.4); return p
    if t < T_CREAK: p = pose('sneak', t, True, 7, 1); p['exp'] = 'worried'; p['look'] = (1, 0.6); p['arms'] = ((60 + 8 * math.sin(t * 7), 85), (70, 10)); return p
    if t < 7.6: p = dict(pose('shock', t), facing=0, arms=((45, 70), (45, 70)), exp='shock', look=(0, 0)); p['legs_pose'] = None; return p        # freeze: stares at us
    if t < T_DOG + 0.2: p = pose('sneak', t, moving, 7, 1); p['exp'] = 'worried'; return p
    if t < T_SLIP: p = dict(pose('shock', t), facing=1, look=(1, 0.5)); return p
    if t < T_LAND:                                                               # slips: sits and bumps down the steps
        u = (t - T_SLIP) / (T_LAND - T_SLIP); bump = abs(math.sin(u * math.pi * 4)) * 10
        return dict(pose('sit', t), facing=1, arms=((150, 20), (150, 20)), exp='shock', look=(0, -0.5), bob=150 - bump * 0.5, rot=-0.12 - 0.08 * math.sin(u * 25))
    if t < T_LIGHT: return dict(pose('sit', t), facing=1, arms=((20, 30), (60, 40)), exp='happy', look=(1, 0), tilt=-8 + 6 * math.sin(t * 9), bob=150)
    return dict(pose('sit', t), facing=0, arms=((30, 30), (30, 30)), exp='shock', look=(1, -0.2), bob=150)
def jake_step(t): return 'creak' if SX0 <= JAKE.pos(t)[0] < SX1 else 'floor'
JAKE = Actor('Jake', B.JAKE, JR, poses=jake_poses, hero=True, gain=0.3, step=jake_step)
JAKE.ground = ground

# ------------------------------------------------------------------ the dog (custom drawn actor)
DR = [(0, 5.3, 3.55), (T_DOG, 5.3, 3.55), (8.75, SX0 + 12 * RUN, 3.4), (T_SLIP + 0.3, SX0 + 12 * RUN, 3.4), (9.85, 5.3, 3.75), (10.1, 5.3, 3.25), (DUR + 1, 5.3, 3.25)]
def dog_draw(c, feet, sc, t, p):
    D.draw(c, feet[0], feet[1], sc * B.HEIGHT / D.HEIGHT_SIT * 0.62, **p)
def dog_poses(t, moving, facing):
    if t < T_DOG: return dict(pose='sit', facing=0, exp='idle', blink=True, wag=0)                 # asleep-ish in the dark
    if moving: return dict(pose='stand', facing=facing or -1, exp='happy', look=(facing or -1, 0), wag=t, hop=18 * abs(math.sin(t * 16)))
    if t < T_LAND: return dict(pose='stand', facing=-1, exp='happy', look=(-1, -0.4), wag=t, hop=10 * abs(math.sin(t * 9)))
    if t < T_LIGHT: return dict(pose='sit', facing=-1, exp='happy', look=(-1, 0.3), wag=t, talk=abs(math.sin(t * 12)), hop=8 * abs(math.sin(t * 6)))
    return dict(pose='sit', facing=0, exp='happy', look=(1, 0), wag=t)
DOG = Actor('dog', None, DR, poses=dog_poses, r=0.18); DOG.drawer = dog_draw; DOG.ground = ground

# ------------------------------------------------------------------ Mum
MR = [(0, 8.6, 4.55), (10.6, 8.6, 4.55), (11.6, 6.25, 4.55), (DUR + 1, 6.25, 4.55)]
def mum_poses(t, moving, facing):
    if moving: p = pose('walk', t, True, 6, -1); p['exp'] = 'idle'; return p
    if t < T_LIGHT + 0.2: p = dict(pose('idle', t), facing=-1, exp='idle'); p['reach'] = {0: (5.95, 1.18, 4.96)}; p['reach_w'] = min(1, (t - 11.6) / 0.2); return p
    tap = abs(math.sin(t * 7)) * 6
    p = dict(pose('idle', t), facing=0, exp='smug', look=(-1, 0.3), bob=-tap * 0.3, tilt=-5)
    mx = MUMA.pos(t)[0]; p['reach'] = {0: (mx + 0.1, 0.6, 4.4), 1: (mx - 0.1, 0.63, 4.4)}       # arms folded
    return p
MUMA = Actor('mum', MUM, MR, poses=mum_poses, gain=0.5)
ACTORS = [JAKE, DOG, MUMA]

CAM = FollowCam(JAKE, frac=0.32, sx=0.45, eye=1.0, f=1100, stiff=3.2, cues=[
    (2.0, dict(frac=0.30, sx=0.36, eye=0.95, k=4.5)),
    (T_CREAK, dict(frac=0.50, sx=0.5, eye=0.75, k=7.0)),                        # CREAK: snap close
    (7.6, dict(frac=0.30, sx=0.4, eye=0.95, k=3.5)),
    (T_DOG, {'frac': 0.30, 'eye': 0.9, 'with': [DOG], 'k': 4.0}),
    (T_SLIP, dict(frac=0.30, sx=0.42, eye=0.9, k=6.0)),
    (T_LAND + 0.2, {'frac': 0.34, 'eye': 0.75, 'with': [DOG], 'k': 3.5}),
    (T_LIGHT - 0.4, {'frac': 0.28, 'eye': 0.95, 'with': [DOG, MUMA], 'k': 4.0})])

def darkness(t): return 0.78 if t < T_LIGHT else max(0.05, 0.78 - (t - T_LIGHT) / 0.12 * 0.73)
def lights(c, cam, t, sc):
    return [point_light(cam, (-2.7, UP + 1.3, 4.9), 1.2, (0.7, 0.8, 1.0), 0.8),            # moonlight in the bedroom
            point_light(cam, (-2.7, UP + 0.4, 3.8), 1.0, (0.7, 0.8, 1.0), 0.35),
            point_light(cam, (2.2, 3.4, 4.9), 1.0, (1.0, 0.85, 0.6), 0.45),               # landing night light
            point_light(cam, (5.2, 0.4, 4.9), 1.1, (1.0, 0.8, 0.5), 0.7), point_light(cam, (-1.7, UP + 0.7, 4.85), 0.4, (1, 0.3, 0.25), 0.9),                 # plug-in night light in the hall
            point_light(cam, (3.4, 1.4, 3.6), 1.0, (0.8, 0.85, 1.0), 0.35)]

def overlay(c, cam, t, sc_):
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    if 0.65 < t < 1.6: react(c, hx_ + 120 * s, hy_ - 150 * s, '!', (t - 0.65) / 0.95, 1.1)
    if 0.6 < t < 1.5:
        k = min(1, (t - 0.6) / 0.1); outline_text(c, "CLANK!", W * 0.66, 520, 92 * (0.7 + 0.3 * k), "#ffd23f", 10)
    if T_CREAK < t < 7.5:
        k = min(1, (t - T_CREAK) / 0.1); c.save(); c.translate(W / 2 + 8 * math.sin(t * 50), 1420); c.rotate(-0.08); c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        outline_text(c, "CREEEAK", 0, 0, 120, "#ffd23f", 12); c.restore()
    if T_DOG + 0.1 < t < T_SLIP + 0.2 and hasattr(DOG, '_head'):
        outline_text(c, "WOOF!", DOG._feet[0] - 40, DOG._feet[1] - 260 * DOG._sc, 80, "#ffffff", 9)
    if T_SLIP < t < T_SLIP + 0.9: react(c, hx_ + 120 * s, hy_ - 150 * s, '!', (t - T_SLIP) / 0.9, 1.0)
    if T_LAND < t < T_LAND + 0.5: burst(c, a._feet[0], a._feet[1] - 30, (t - T_LAND) / 0.5, r=150, col="#ffd23f")
    if T_LAND + 0.3 < t < T_LIGHT:
        for i in range(3):
            u = ((t * 0.8) + i / 3) % 1; hearts = (hx_ + 90 * s + 30 * math.sin(u * 7), hy_ - 60 * s - 200 * u * s)
            c.save(); c.translate(*hearts); c.scale(22 * s * 3, 22 * s * 3)
            c.move_to(0, 0.35); c.curve_to(-1.2, -0.4, -0.6, -1.3, 0, -0.6); c.curve_to(0.6, -1.3, 1.2, -0.4, 0, 0.35); c.close_path(); c.restore()
            c.set_source_rgba(1, 0.35, 0.45, 1 - u); c.fill()
    if t < 2.6: label(c, "3 AM", t, 0.05, "#ffd23f", size=84)
    if t > T_LIGHT + 0.25: label(c, "BUSTED.", t, T_LIGHT + 0.25, "#ff6b5b", size=92)

def taps():
    return snd("wood hit 2", 0, 0.3)
EV = [(0.62, ('metal cup on metal tray 1', 0, 0.8), 0.6), (0.66, ('metal hit floor small 1', 0, 1.0), 0.5),
      (T_CREAK, lambda: (lambda SV: (SV.stair_creak() * 1.0).astype(np.float32))(__import__('santavid')), 1.2),
      (T_CREAK + 0.05, ('wood hit 1', 0, 0.2), 0.4), (T_DOG, ('chew toy 1', 0, 0.35), 0.5), (T_SLIP - 0.02, 'swoosh 1', 0.5),
      (T_LAND - 0.05, ('body fall 2', 0, 1.0), 0.7), (T_LIGHT, 'light switch on', 0.9)]
for k in range(4): EV.append((T_SLIP + 0.12 + k * 0.2, ('punch soft thud %d' % (1 + k % 2), 0, 0.3), 0.6))        # bum-bumps on each step
for k in range(6): EV.append((T_DOG + 0.05 + k * 0.08, ('wood hit 1', 0, 0.15), 0.18))                            # dog claws
for k in range(4): EV.append((T_LAND + 0.4 + k * 0.32, ('wet sounds 1', k * 0.1, 0.25), 0.35))                     # licks
for k in range(5): EV.append((T_LIGHT + 0.6 + k * 0.45, taps, 0.35))                                               # Mum taps her foot
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, ambience=[('ventilation hum', 0, 0.06)], sfx_events=EV,
              name='house', darkness=darkness, lights=lights)
SCENE.must_see = [(8.7, T_SLIP, DOG), (T_LIGHT + 0.4, DUR, MUMA)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Stairs.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/hs_sheet.png', every=0.5); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
