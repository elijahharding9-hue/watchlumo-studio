"""Engine v2 proof: one continuous shot at baggage claim. Jake walks in, waits, spots his bag, grabs it, celebrates,
walks off - with travellers, a kid, staff and a person on the seats all on planned routes, auto depth, follow cam,
auto checks and action-timed real sound."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text, floor, gridlines
from sets26 import NPC, P_BLUE, P_GREEN, P_PURP, P_RED, P_TEAL, stick_line
from fx import sparkles

DUR = 12.0
def tint(h, k):
    r, g, b = hx(h); return '#%02X%02X%02X' % (int(r * k * 255), int(g * k * 255), int(b * k * 255))
STAFF = NPC('#1F3A6B', '#2B1B12', cap=True)
KID = dict(NPC('#F2C94C', '#8E4A22'))
MUM = NPC('#E57AA8', '#2B1B12')

# ---------------- background (never in front of anything)
def background(c, cam, t):
    floor(c, cam, -7, 7, -3, 9, "#C9CDD6"); gridlines(c, cam, -7, 7, -3, 9, 1.0, 1.0, "#AEB3BF", 0.9)
    quad(c, cam, -7, 0, 7, 4.2, 9, "#1E2F55")
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx("#23336E")); g.add_color_stop_rgb(1, *hx("#F08A5D"))
    a, b = cam.P((-6.9, 4.1, 8.99)), cam.P((6.9, 0.5, 8.99)); c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.set_source(g); c.fill()
    px = -8 + (t * 0.9) % 16; s_ = cam.f / max(0.3, 16 - cam.z); o = cam.P((px, 1.1, 16))         # plane taxiing outside
    c.save(); c.translate(*o); c.scale(s_, s_)
    c.move_to(-2.2, 0); c.line_to(2.0, 0); c.curve_to(2.5, 0, 2.5, -0.5, 2.0, -0.5); c.line_to(-2.0, -0.5); c.close_path()
    c.move_to(-0.3, -0.25); c.line_to(0.6, 1.0); c.line_to(1.0, 1.0); c.line_to(0.6, -0.25); c.close_path()
    c.move_to(-2.0, -0.5); c.line_to(-2.4, -1.4); c.line_to(-1.8, -1.4); c.line_to(-1.3, -0.5); c.close_path()
    c.restore(); c.set_source_rgb(*hx("#E9EDF5")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for i in range(13):
        x = -6.9 + i * 1.15; p, q = cam.P((x, 0.5, 8.98)), cam.P((x, 4.1, 8.98)); c.move_to(*p); c.line_to(*q)
    c.set_source_rgb(*hx("#11182E")); c.set_line_width(cam.f * 0.06 / max(0.3, 9 - cam.z)); c.stroke()
    poly(c, cam, [(-7, 4.2, -3), (7, 4.2, -3), (7, 4.2, 9), (-7, 4.2, 9)], hx("#3A4357"))
    for k in range(4):                                                                         # ceiling light strips
        box(c, cam, -5, 4.12, 1 + k * 2, 5, 4.18, 1.2 + k * 2, "#F4F2EA", 2)
    box(c, cam, 1.4, 2.7, 8.8, 4.6, 4.0, 8.9, "#1B1F2E", 4)                                    # arrivals board
    for i, (txt, col) in enumerate((("LDN   LANDED", "#9BFF8A"), ("NYC   DELAYED", "#FF6B5B"), ("TKY   BAGGAGE 3", "#FFD23F"), ("SYD   ON TIME", "#9BFF8A"))):
        blink = not (col == "#FFD23F" and (t * 2) % 1 < 0.3)
        if blink: wall_text(c, cam, txt, 3.0, 3.7 - i * 0.28, 8.79, 0.15, col, 2)
    p0, p1 = cam.P((-2.0, 4.2, 4.7)), cam.P((-2.0, 3.6, 4.7)); c.move_to(*p0); c.line_to(*p1); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    box(c, cam, -3.4, 3.4, 4.65, -0.6, 4.0, 4.75, "#F2C94C", 4); wall_text(c, cam, "BAGGAGE 3", -2.0, 3.57, 4.64, 0.3, "#1B1F2E", 0)

# ---------------- solid things
BELT_X0, BELT_X1 = -4.2, 2.8
def bag_x(spawn, t): return -3.9 + 0.7 * (t - spawn)
BAGS = [(-6.0, "#3F7CC4", 0.7, 0.5), (-3.8, "#F2C94C", 0.5, 0.36), (-1.2, "#3E9B5A", 0.6, 0.45), (1.43, "#E24A3B", 0.62, 0.44),
        (3.6, "#8E6CC8", 0.65, 0.4), (5.7, "#F07A22", 0.55, 0.42), (8.2, "#2F9C9C", 0.6, 0.4), (10.5, "#3F7CC4", 0.55, 0.38)]
GRAB = 7.15
def belt_draw(c, cam, t):
    box(c, cam, BELT_X0, 0, 4.2, BELT_X1, 0.45, 5.2, "#7E8798", 4)
    poly(c, cam, [(BELT_X0 + 0.1, 0.46, 4.3), (BELT_X1 - 0.1, 0.46, 4.3), (BELT_X1 - 0.1, 0.46, 5.1), (BELT_X0 + 0.1, 0.46, 5.1)], hx("#2C3140"))
    for i in range(20):
        x = BELT_X0 + 0.1 + ((i * 0.35 + t * 0.7) % 6.8); p, q = cam.P((x, 0.47, 4.3)), cam.P((x, 0.47, 5.1)); c.move_to(*p); c.line_to(*q)
    c.set_source_rgba(*hx("#4A5166"), 1); c.set_line_width(3); c.stroke()
    for (sp, col, w, h) in BAGS:
        x = bag_x(sp, t)
        if not (-3.95 < x < BELT_X1 - w - 0.05): continue
        if col == "#E24A3B" and t >= GRAB: continue
        box(c, cam, x, 0.47, 4.45, x + w, 0.47 + h, 4.95, col, 4)
        hp0, hp1 = cam.P((x + w * 0.3, 0.47 + h, 4.7)), cam.P((x + w * 0.7, 0.47 + h, 4.7))
        c.move_to(*hp0); c.curve_to(hp0[0], hp0[1] - 14, hp1[0], hp1[1] - 14, *hp1); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    box(c, cam, -4.6, 0.45, 4.25, -3.9, 1.7, 5.15, "#5A6170", 4)                         # chute
    quad(c, cam, -4.5, 0.55, -3.95, 1.35, 4.24, "#1B1F2E")
    for i in range(6):
        x = -4.45 + i * 0.09; a = cam.P((x, 1.35, 4.24)); b = cam.P((x, 0.6 + 0.08 * math.sin(t * 6 + i), 4.24)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgb(*hx("#3A4050")); c.set_line_width(5); c.stroke()

def seats_draw(c, cam, t):
    for k in range(4):
        x0 = 3.4 + k * 0.5
        box(c, cam, x0, 0, 2.0, x0 + 0.45, 0.45, 2.45, "#3F7CC4", 3); box(c, cam, x0, 0.45, 2.35, x0 + 0.45, 0.95, 2.45, "#3F7CC4", 3)
def desk_draw(c, cam, t):
    box(c, cam, 2.6, 0, 7.2, 4.6, 1.05, 7.7, "#E9EDF5", 4); quad(c, cam, 2.8, 0.4, 4.4, 0.8, 7.19, "#3F7CC4", lw=3)
    wall_text(c, cam, "INFO", 3.6, 0.52, 7.18, 0.2, "#FFFFFF", 3)
def pillar_draw(c, cam, t):
    box(c, cam, -1.2, 0, 6.8, -0.8, 4.2, 7.2, "#D8DCE3", 4)
    quad(c, cam, -1.18, 1.4, -0.82, 2.2, 6.79, "#F2C94C", lw=3); wall_text(c, cam, "EXIT", -1.0, 1.72, 6.78, 0.13, "#1B1F2E", 0)
def plant_draw(c, cam, t):
    box(c, cam, -5.6, 0, 2.4, -5.0, 0.6, 3.0, "#C0663A", 4)
    base = cam.P((-5.3, 0.6, 2.7))
    for i in range(7):
        a = -0.9 + i * 0.3; tip = cam.P((-5.3 + 0.5 * math.sin(a), 0.6 + 0.8 * math.cos(a * 0.7), 2.7))
        stick_line(c, base, tip, "#3E9B5A", cam.f * 0.06 / max(0.3, 2.7 - cam.z))
def trolleys_draw(c, cam, t):
    for i in range(4):
        z = 6.5 + i * 0.22; box(c, cam, -6.2, 0.3, z, -5.4, 0.9, z + 0.18, (0.8, 0.83, 0.88), 3)
def bin_draw(c, cam, t):
    box(c, cam, 5.6, 0, 5.8, 6.0, 0.8, 6.2, "#2E8B57", 4)

THINGS = [Thing('belt', BELT_X0, 4.2, BELT_X1, 5.2, belt_draw, 0, 0.47), Thing('chute', -4.6, 4.25, -3.9, 5.15, lambda c, cam, t: None, 0, 1.7),
          Thing('seats', 3.4, 2.0, 5.35, 2.45, seats_draw, 0, 0.95), Thing('info desk', 2.6, 7.2, 4.6, 7.7, desk_draw, 0, 1.05),
          Thing('pillar', -1.2, 6.8, -0.8, 7.2, pillar_draw, 0, 4.2), Thing('plant', -5.6, 2.4, -5.0, 3.0, plant_draw, 0, 1.4),
          Thing('trolleys', -6.2, 6.5, -5.4, 7.35, trolleys_draw, 0, 0.9), Thing('bin', 5.6, 5.8, 6.0, 6.2, bin_draw, 0, 0.8)]
THINGS[1].draw = lambda c, cam, t: None          # chute is drawn with the belt
THINGS[1].solid = True

# ---------------- props in hands
def red_bag(c, x, y, sc):
    w, h = 150 * sc, 110 * sc
    c.rectangle(x - w / 2, y + 10 * sc, w, h); c.set_source_rgb(*hx("#E24A3B")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7 * sc); c.stroke()
    c.move_to(x - 25 * sc, y + 10 * sc); c.curve_to(x - 25 * sc, y - 15 * sc, x + 25 * sc, y - 15 * sc, x + 25 * sc, y + 10 * sc); c.stroke()
    c.rectangle(x - w / 2 + 12 * sc, y + 40 * sc, w - 24 * sc, 14 * sc); c.set_source_rgb(*hx("#F2C94C")); c.fill()
def roller(col):
    def f(c, x, y, sc):
        w, h = 110 * sc, 160 * sc; bx, by = x + 30 * sc, y + 60 * sc
        c.move_to(x, y); c.line_to(bx, by); c.set_source_rgb(*hx("#6A7280")); c.set_line_width(9 * sc); c.stroke()
        c.rectangle(bx - w / 2, by, w, h); c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7 * sc); c.stroke()
        for dx in (-0.3, 0.3): c.arc(bx + dx * w, by + h + 10 * sc, 11 * sc, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    return f
def phone(c, x, y, sc):
    c.rectangle(x - 14 * sc, y - 30 * sc, 28 * sc, 46 * sc); c.set_source_rgb(*hx("#1B1F2E")); c.fill()
    c.rectangle(x - 10 * sc, y - 26 * sc, 20 * sc, 36 * sc); c.set_source_rgb(*hx("#7AD7FF")); c.fill()

# ---------------- actors
SOLIDS = THINGS
r_jake = plan(SOLIDS, (-4.6, 2.2), (-0.15, 3.75), 0.0, speed=1.25)
r_jake = hold(r_jake, GRAB + 0.9)
r_jake = r_jake + plan(SOLIDS, (-0.15, 3.75), (2.6, 1.4), GRAB + 0.9, speed=1.3)[1:]
r_jake = hold(r_jake, DUR)
def jake_pose(t, moving, facing):
    if moving:
        p = pose('walk', t, True, 7.0, facing)
        if t > GRAB: p['arms'] = ((25 + 20 * math.sin(t * 7), 35), (40, 25)) if facing >= 0 else ((40, 25), (25 + 20 * math.sin(t * 7), 35))
        return p
    if t < 5.6: return dict(pose('idle', t), facing=0, look=(1, 0.4))
    if t < 6.6: return dict(pose('point', t), facing=0, arms=((95, 0), (14, 20)), look=(-1, 0.4))
    if t < GRAB: return dict(pose('reach', t), facing=0, arms=((14, 20), (60 + 60 * (t - 6.6) / 0.55, 10)), look=(1, 0.6), exp='happy')
    return dict(pose('cheer', t), facing=0, arms=((155 + 10 * math.sin(t * 8), 15), (40, 25)), exp='happy')
JAKE = Actor('Jake', B.JAKE, r_jake, poses=jake_pose, hero=True, props=[(GRAB, DUR, 1, red_bag)], gain=0.5)

def walker(name, st, start, goal, t0, speed=1.0, col="#3F7CC4", via=()):
    r = plan(SOLIDS, start, goal, t0, speed=speed, waypoints=via)
    return Actor(name, st, hold(r, DUR + 1), poses='walk', props=[(-1, 99, 1, roller(col))], speed=6.5)
A1 = walker('traveller1', P_PURP, (-6.2, 5.9), (6.4, 6.3), -1.5, 1.0, "#3F7CC4")
A2 = walker('traveller2', P_TEAL, (6.4, 8.5), (-6.4, 8.5), 0.5, 0.9, "#E24A3B")
A3 = walker('traveller3', P_RED, (6.5, 3.4), (-6.6, 1.0), 6.0, 1.1, "#2E8B57", via=((4.0, 3.2),))
KIDR = plan(SOLIDS, (3.6, 3.2), (0.75, 3.7), 1.0, speed=2.4)
KIDR = hold(KIDR, 4.0) + plan(SOLIDS, (0.75, 3.7), (1.9, 2.9), 4.0, speed=2.4)[1:]
KIDR = hold(KIDR, 5.0) + plan(SOLIDS, (1.9, 2.9), (0.8, 3.65), 5.0, speed=2.4)[1:]
KIDR = hold(KIDR, DUR + 1)
def kid_pose(t, moving, facing):
    if moving: return pose('run', t, True, 11.0, facing)
    return dict(pose('wave', t), facing=0, look=(-1, 0))
KIDA = Actor('kid', dict(KID), KIDR, poses=kid_pose, speed=11.0, scale=0.72, r=0.15)
MUMA = Actor('mum', MUM, hold(plan(SOLIDS, (3.8, 3.8), (1.6, 3.85), 0.8, speed=0.8), DUR + 1), poses=[(0, 'walk'), (5.0, 'phone')],
             props=[(5.0, 99, 1, phone)], look=(0, -0.3))
STAFFA = Actor('staff', STAFF, [(0, 3.6, 7.95), (DUR + 1, 3.6, 7.95)], poses=lambda t, m, f: dict(pose('idle', t), arms=((14, 20), (60 + 20 * math.sin(t * 2), 40)), facing=0, look=(-0.5, 0.3)))
SITTER = Actor('sitter', P_GREEN, [(0, 4.17, 2.62), (DUR + 1, 4.17, 2.62)], poses=lambda t, m, f: dict(pose('sit', t), arms=((14, 20), (40, 150)), facing=0, look=(0, 0.6), blink=(t % 3.1) < 0.15),
               props=[(0, 99, 1, phone)])
ACTORS = [JAKE, A1, A2, A3, KIDA, MUMA, STAFFA, SITTER]

CAM = FollowCam(JAKE, frac=0.26, sx=0.36, eye=1.35, f=1100, stiff=3.2,
                cues=[(5.5, dict(frac=0.36, sx=0.34)), (7.9, dict(frac=0.29, sx=0.36)), (8.9, dict(frac=0.28, sx=0.4))])

def overlay(c, cam, t, sc_):
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    if 5.6 < t < 6.9: react(c, hx_ + 120 * s, hy_ - 150 * s, '!', (t - 5.6) / 1.3, 1.1)
    if GRAB + 0.1 < t < GRAB + 1.6: sparkles(c, hx_, hy_ + 60 * s, t, n=6, spread=260)
    if 5.6 < t < 7.0: label(c, "THAT'S MINE!", t, 5.6, "#ffd23f", size=74)

def foreground(c, cam, t):
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.3)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

EVENTS = [(0.3, 'ding 1', 0.45), (GRAB - 0.05, ('suitcase dropped to floor 1', 0, 0.6), 0.35), (GRAB + 0.3, 'swoosh 1', 0.2)]
for (sp, col, w, h) in BAGS:
    if 0 < sp < DUR: EVENTS.append((sp, ('suitcase dropped to floor 1', 0, 0.8), 0.3))      # each bag thumps out of the chute
for k in range(int(DUR / 2.1) + 1): EVENTS.append((k * 2.1, ('metal sliding 1', 0, 2.1), 0.22))   # belt rumble
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, foreground=foreground,
              ambience=[('ambience - air conditioner', 5, 0.25)], sfx_events=EVENTS, name='airport')

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Airport.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/air_sheet.png', every=0.5); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
