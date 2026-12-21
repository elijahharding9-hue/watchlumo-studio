"""Practice round 4 (engine v2): outdoors, weather, crowd. Snowy town square at dusk.
A friend ambushes Jake with a snowball, Jake throws back - knocks the snowman's head off - a gust blows Jake's beanie
across the square onto a dog's head, he weaves through the crowd to get it, it ends up on the snowman, high five.
New: wind-driven snowfall, footprints, breath clouds, thrown/rolling objects, hats on heads, crowd lanes, dusk lighting."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import cairocffi as cairo
from sets25 import quad, wall_text, floor
from sets26 import NPC, stick_line
import dog_bean as D
from fx import sparkles, burst

DUR = 15.5
T_THROW1, T_HIT1, T_SCOOP, T_THROW2, T_HEADOFF, T_GUST, T_HATLAND, T_GRAB, T_HEADBACK, T_HATON, T_FIVE = 2.75, 3.05, 3.4, 4.55, 5.05, 7.2, 8.45, 9.55, 10.4, 12.45, 13.1
SNOWMAN = (2.0, 3.6)

def wind_x(t): return -0.35 * t - 5.0 * ease((t - T_GUST) / 1.5)
# ------------------------------------------------------------------ background
def background(c, cam, t):
    g = cairo.LinearGradient(0, 0, 0, H * 0.62)
    for k, col in ((0, "#151B4A"), (0.45, "#4B3A7A"), (0.8, "#C26A6A"), (1, "#F2A65A")): g.add_color_stop_rgb(k, *hx(col))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for i in range(40):
        x = (i * 263) % W; y = (i * 137) % int(H * 0.25); c.arc(x - cam.x * 4, y, 1.6, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    # far town (hazy): houses, spire, lit windows
    for i in range(16):
        x = -26 + i * 3.4; h = 3.5 + ((i * 7) % 5) * 0.7
        quad(c, cam, x, 0, x + 3.0, h, 26, "#3D3F72", ol=False)
        poly(c, cam, [(x - 0.2, h, 26), (x + 3.2, h, 26), (x + 1.5, h + 1.4, 26)], hx("#E8EEF8"), ol=False)
        for j in range(2):
            if (i + j) % 2 == 0: quad(c, cam, x + 0.6 + j * 1.2, 1.2, x + 1.1 + j * 1.2, 1.9, 25.9, "#FFD36B", ol=False)
    poly(c, cam, [(6.5, 0, 25.5), (8.0, 0, 25.5), (8.0, 7.5, 25.5), (7.25, 11.0, 25.5), (6.5, 7.5, 25.5)], hx("#34366A"), ol=False)
    floor(c, cam, -16, 16, -2, 26, "#E6ECF6")
    for k in range(12):                                                        # soft snow drifts / sledge tracks
        z = 1 + k * 1.9; pts = [cam.P((x, 0.003, z + 0.25 * math.sin(x * 0.7 + k))) for x in np.linspace(-14, 14, 30)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(*hx("#C9D4E8"), 0.8); c.set_line_width(3); c.stroke()
    poly(c, cam, [(-16, 0.004, 5.8), (16, 0.004, 5.8), (16, 0.004, 7.6), (-16, 0.004, 7.6)], hx("#CBD2E0"), lw=3)     # snowy cobbled path
    for i in range(-20, 21):
        a, b = cam.P((i * 0.8, 0.005, 5.8)), cam.P((i * 0.8 + 0.2, 0.005, 7.6)); c.move_to(*a); c.line_to(*b)
    c.set_source_rgba(*hx("#AEB7CA"), 0.8); c.set_line_width(2); c.stroke()
    # market stalls
    for i, (x0, aw) in enumerate(((-11.5, "#E24A3B"), (-7.5, "#3E9B5A"), (-3.5, "#3F7CC4"), (0.5, "#E24A3B"), (4.5, "#8E6CC8"), (8.5, "#3E9B5A"))):
        box(c, cam, x0, 0, 8.6, x0 + 3.0, 1.0, 9.4, "#8A5E3C", 4)                                      # counter
        quad(c, cam, x0 + 0.1, 1.0, x0 + 2.9, 2.2, 9.39, "#FFD98A", lw=3)                              # lit inside
        for k in range(5): box(c, cam, x0 + 0.25 + k * 0.55, 1.0, 8.7, x0 + 0.6 + k * 0.55, 1.25 + 0.08 * (k % 2), 8.95, ["#E24A3B", "#F2C94C", "#3E9B5A", "#F4F1EA", "#3F7CC4"][(i + k) % 5], 2)
        for k in range(6):                                                                               # striped awning
            xa = x0 - 0.15 + k * 0.55; poly(c, cam, [(xa, 2.55, 8.45), (xa + 0.55, 2.55, 8.45), (xa + 0.55, 2.2, 8.2), (xa, 2.2, 8.2)], hx(aw if k % 2 == 0 else "#F4F1EA"), lw=3)
        for xp in (x0 + 0.05, x0 + 2.85): a, b = cam.P((xp, 0, 8.6)), cam.P((xp, 2.5, 8.45)); stick_line(c, a, b, "#5A3A26", 4)
        wall_text(c, cam, ["COCOA", "GIFTS", "CANDY", "HATS", "TOYS", "BAKERY"][i], x0 + 1.5, 2.32, 8.19, 0.17, "#FFFFFF", 4)
    # vendors behind the counters (waving / serving)
    for i, x0 in enumerate((-7.5, 0.5, 8.5)):
        f = cam.P((x0 + 1.5, 0.35, 9.15)); sc = cam.f / max(0.3, 9.15 - cam.z) * 1.25 / B.HEIGHT
        B.draw(c, f[0], f[1], sc, st=NPC(["#E24A3B", "#2F9C9C", "#F2C94C"][i], "#4E2B16"), arms=((14, 20), (140 + 20 * math.sin(t * 5 + i), 30)), exp='happy')
        box(c, cam, x0, 0, 8.6, x0 + 3.0, 1.0, 8.62, "#8A5E3C", 4)                                      # counter front again over their legs
    # big christmas tree
    tx, tz = 11.0, 10.5
    for k, w in enumerate((2.2, 1.7, 1.2, 0.7)):
        poly(c, cam, [(tx - w, 0.4 + k * 1.1, tz), (tx + w, 0.4 + k * 1.1, tz), (tx, 2.0 + k * 1.1, tz)], hx("#2E7D4F"), lw=4)
    for k in range(18):
        a = k * 2.4; yy = 0.6 + (k % 9) * 0.45; ww = 2.0 * (1 - yy / 5.0); q = cam.P((tx + ww * math.sin(a) * 0.8, yy, tz - 0.01))
        glow(c, q[0], q[1], 14, [hx("#FFD36B"), hx("#FF6B5B"), hx("#7AD7FF")][k % 3], 0.9 if (t * 2 + k) % 2 < 1.4 else 0.3)
    # string lights across the square
    for (xa, xb) in ((-8, -3), (-3, 2), (2, 7)):
        pts = [cam.P((lerp(xa, xb, u), 3.15 - 0.45 * math.sin(math.pi * u), 5.65)) for u in np.linspace(0, 1, 14)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(*INK, 0.8); c.set_line_width(2); c.stroke()
        for i, p in enumerate(pts[1:-1]): c.arc(*p, 6, 0, 6.3); c.set_source_rgb(*[hx("#FFD36B"), hx("#FF6B5B"), hx("#9BFF8A")][i % 3]); c.fill()

# ------------------------------------------------------------------ things
def lamp_draw(x):
    def d(c, cam, t):
        a, b = cam.P((x, 0, 5.65)), cam.P((x, 3.3, 5.65)); stick_line(c, a, b, "#2A2F3D", cam.f * 0.07 / max(0.3, 5.65 - cam.z))
        box(c, cam, x - 0.18, 3.25, 5.55, x + 0.18, 3.6, 5.75, "#FFE7A0", 3); box(c, cam, x - 0.22, 3.6, 5.52, x + 0.22, 3.66, 5.78, "#2A2F3D", 2)
    return d
def head_world(t):
    """where the snowman's head is (world), and whether it's rolling"""
    sx, sz = SNOWMAN
    if t < T_HEADOFF: return (sx, 1.3, sz)
    if t < T_HEADOFF + 0.9:                                                    # knocked off: arcs, then rolls
        u = (t - T_HEADOFF) / 0.9; x = lerp(sx, 3.45, ease(u)); z = lerp(sz, 2.95, u)
        y = 1.3 * max(0, 1 - u * 2.2) + 0.2 * abs(math.sin(u * 7)) * (1 - u) + 0.24
        return (x, max(0.24, y), z)
    if t < 8.75: return (3.45, 0.24, 2.95)
    if t < 9.7: u = ease((t - 8.75) / 0.95); return (lerp(3.45, sx + 0.55, u), lerp(0.75, 1.3, u), lerp(2.95, sz + 0.55, u))   # friend carries it
    if t < T_HEADBACK: u = ease((t - 9.7) / (T_HEADBACK - 9.7)); return (lerp(sx + 0.55, sx, u), lerp(1.3, 1.3, u), lerp(sz + 0.55, sz, u))
    return (sx, 1.3, sz)
def ball(c, p, r, col=(1, 1, 1)):
    c.arc(*p, r, 0, 6.3); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(3, r * 0.12)); c.stroke()
def snowman_draw(c, cam, t):
    sx, sz = SNOWMAN
    for (r_, y_) in ((0.34, 0.34), (0.25, 0.86)):
        p = cam.P((sx, y_, sz)); ball(c, p, cam.f * r_ / max(0.3, sz - cam.z))
    p = cam.P((sx, 0.86, sz)); rr = cam.f * 0.25 / max(0.3, sz - cam.z)
    for k in range(3): c.arc(p[0], p[1] - rr * 0.4 + k * rr * 0.4, rr * 0.08, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    for s_ in (-1, 1):                                                         # stick arms
        a = cam.P((sx + s_ * 0.22, 0.92, sz)); b = cam.P((sx + s_ * 0.55, 1.2, sz)); stick_line(c, a, b, "#6B4A33", 4)
    hw = head_world(t)
    if t < T_HEADOFF or t >= T_HEADBACK: draw_head(c, cam, hw, t)
def draw_head(c, cam, hw, t):
    p = cam.P(hw); rr = cam.f * 0.19 / max(0.3, hw[2] - cam.z); rot = 0 if (t < T_HEADOFF or t > T_HEADBACK) else (t - T_HEADOFF) * 6 if t < T_HEADOFF + 0.9 else 5.4
    ball(c, p, rr); c.save(); c.translate(*p); c.rotate(rot)
    for ex in (-0.35, 0.35): c.arc(ex * rr, -0.15 * rr, rr * 0.1, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    c.move_to(0, 0.05 * rr); c.line_to(rr * 0.75, 0.15 * rr); c.line_to(0, 0.28 * rr); c.close_path(); c.set_source_rgb(*hx("#F07A22")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    c.restore()
    if t >= T_HATON: beanie(c, p[0], p[1] - rr * 0.1, rr / 100 * 1.15, 0.0, "#E24A3B")
def head_thing_draw(c, cam, t):
    if T_HEADOFF <= t < T_HEADBACK: draw_head(c, cam, head_world(t), t)
HEADTHING = Thing('snowman head', 0, 0, 0.3, 0.3, head_thing_draw, 0, 0.5); HEADTHING.solid = False
HEADTHING.move = lambda t: (head_world(t)[0] - 0.15, head_world(t)[2] - 0.15)
def bench_draw(c, cam, t):
    box(c, cam, 4.6, 0.35, 4.85, 6.2, 0.42, 5.3, "#8A5E3C", 3); box(c, cam, 4.6, 0.42, 5.25, 6.2, 0.8, 5.32, "#8A5E3C", 3)
    for x in (4.7, 6.05): box(c, cam, x, 0, 4.9, x + 0.08, 0.35, 5.25, "#2A2F3D", 2)
    poly(c, cam, [(4.6, 0.43, 4.85), (6.2, 0.43, 4.85), (6.2, 0.48, 5.3), (4.6, 0.48, 5.3)], hx("#F7FAFF"), ol=False)   # snow on the bench
THINGS = [Thing('lamp%d' % i, x - 0.08, 5.57, x + 0.08, 5.73, lamp_draw(x), 0, 3.66) for i, x in enumerate((-8, -3, 2, 7))]
THINGS += [Thing('snowman', SNOWMAN[0] - 0.36, SNOWMAN[1] - 0.22, SNOWMAN[0] + 0.36, SNOWMAN[1] + 0.22, snowman_draw, 0, 1.5), HEADTHING,
           Thing('bench', 4.6, 4.85, 6.2, 5.32, bench_draw, 0, 0.8)]

# ------------------------------------------------------------------ props
def beanie(c, x, y, sc, rot=0.0, col="#E24A3B"):
    R = 100 * sc; c.save(); c.translate(x, y); c.rotate(rot); c.translate(0, -R * 0.42); c.scale(0.92, 0.92)       # sits on top of the head, above the brows
    c.move_to(-R * 1.02, -R * 0.38); c.curve_to(-R * 1.0, -R * 1.35, R * 1.0, -R * 1.35, R * 1.02, -R * 0.38); c.close_path()
    c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(3, 7 * sc)); c.stroke()
    c.rectangle(-R * 1.06, -R * 0.52, R * 2.12, R * 0.26); c.set_source_rgb(*hx("#F4F1EA")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.arc(0, -R * 1.18, R * 0.22, 0, 6.3); c.set_source_rgb(*hx("#F4F1EA")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()
def snowball_prop(c, x, y, sc): ball(c, (x, y), 30 * sc)
def hat_in_hand(c, x, y, sc): beanie(c, x, y + 75 * sc, sc * 0.55, 0.0)
def head_hat(col):
    def f(c, x, y, sc, rot=0.0): beanie(c, x, y, sc, rot, col)
    return f

# ------------------------------------------------------------------ Jake
JX = 1.0
JR = [(0, -1.2, 3.05), (3.0, JX, 3.05), (7.75, JX, 3.05)]
JR = JR + plan(THINGS, (JX, 3.05), (-5.05, 5.6), 7.75, speed=3.4)[1:]
JR = hold(JR, 9.95) + plan(THINGS, (-5.05, 5.6), (1.5, 3.05), 9.95, speed=3.4)[1:]
JR = hold(JR, DUR + 1)
def jake_poses(t, moving, facing):
    if t < 3.0: p = pose('walk', t, True, 6.5, 1); p['exp'] = 'happy'; p['look'] = (1, 0); return p
    if t < T_SCOOP: return dict(pose('shock', t), facing=0, exp='scared', look=(1, -0.2), tilt=8 * math.exp(-(t - T_HIT1) * 6))
    if t < 4.05:                                                               # scoops snow
        p = blend(dict(pose('idle', t), facing=1), dict(pose('pickup', t), facing=1), (t - T_SCOOP) / 0.2); p['exp'] = 'smug'; p['look'] = (1, 0.6)
        p['reach'] = {1: (JX + 0.25, 0.05, 2.95)}; p['reach_w'] = min(1, (t - T_SCOOP) / 0.25); return p
    if t < 4.3: p = blend(dict(pose('pickup', t), facing=1), dict(pose('idle', t), facing=1, arms=((14, 20), (60, 40))), (t - 4.05) / 0.2); p['exp'] = 'smug'; return p
    if t < T_THROW2: p = blend(dict(pose('idle', t), facing=1, arms=((14, 20), (60, 40))), dict(pose('windup', t), facing=1), (t - 4.3) / 0.2); p['look'] = (1, -0.1); return p
    if t < 5.4: p = blend(dict(pose('windup', t), facing=1), dict(pose('throw', t), facing=1), (t - T_THROW2) / 0.1); p['look'] = (1, -0.1); return p
    if t < T_GUST: return dict(pose('cheer', t) if t < 6.2 else pose('idle', t), facing=0 if t > 6.2 else 1, exp='happy', look=(1, 0), bob=-10 * abs(math.sin(t * 9)))
    if moving and t < T_GRAB: p = pose('run', t, True, 11, facing); p['exp'] = 'scared' if t < 8.6 else 'worried'; p['arms'] = ((40 + 45 * math.sin(t * 11), 95), (150, 20)) if t < 8.2 else p['arms']; return p
    if t < 7.75: return dict(pose('shock', t), facing=-1, exp='scared', look=(-1, -0.6), arms=((160, 40), (160, 40)))          # grabs at his head - too late
    if t < T_GRAB + 0.4:
        p = dict(pose('idle', t), facing=-1, exp='happy', look=(-1, 0.4)); dx, dz = DOGA.pos(t)[:2]
        p['reach'] = {0: (dx + 0.05, 0.55, dz)}; p['reach_w'] = min(1, (t - (T_GRAB - 0.3)) / 0.3) if t < T_GRAB else max(0, 1 - (t - T_GRAB) / 0.4); return p
    if moving: p = pose('run', t, True, 11, facing); p['exp'] = 'happy'; return p
    if t < T_HATON + 0.15:
        p = dict(pose('jump', t) if t > T_HATON - 0.35 else pose('idle', t), facing=1, exp='happy', look=(1, -0.5)); p['reach'] = {1: (SNOWMAN[0] - 0.05, 1.5, SNOWMAN[1])}; p['reach_w'] = min(1, (t - (T_HATON - 0.45)) / 0.3); return p
    if t < T_FIVE - 0.25: return dict(pose('idle', t), facing=1, exp='happy', look=(1, 0))
    if t < T_FIVE + 0.3:
        p = dict(pose('idle', t), facing=1, exp='happy', look=(1, -0.3)); p['reach'] = {1: (FIVE_X, 1.08, 2.98)}; p['reach_w'] = min(1, (t - (T_FIVE - 0.25)) / 0.25); return p
    return dict(pose('cheer', t), facing=0, exp='happy', look=(0, 0))
JAKE = Actor('Jake', B.JAKE, JR, poses=jake_poses, hero=True, gain=0.5, step='snow')
JAKE.yoff = lambda t: 0.32 * math.sin(math.pi * min(1, max(0, (t - (T_HATON - 0.35)) / 0.5))) if T_HATON - 0.35 < t < T_HATON + 0.15 else 0.0
JAKE.props = [(0, T_GUST, 'head', head_hat("#E24A3B")), (4.05, T_THROW2, 1, snowball_prop), (T_GRAB, T_HATON, 1, hat_in_hand)]

# ------------------------------------------------------------------ friend
FRIEND = NPC('#3E9B5A', '#C98B3E')
FIVE_X = 2.05
FR = [(0, 2.5, 4.2), (7.9, 2.5, 4.2), (8.6, 3.75, 3.0), (8.75, 3.75, 3.0), (9.6, 2.6, 4.2), (12.6, 2.6, 4.2), (12.95, 2.62, 2.95), (DUR + 1, 2.62, 2.95)]
def friend_poses(t, moving, facing):
    if t < 2.35: return dict(pose('hide', t), facing=-1, exp='smug', look=(-1, 0.2))
    if t < T_THROW1: p = blend(dict(pose('hide', t), facing=-1), dict(pose('windup', t), facing=-1), (t - 2.35) / 0.25); p['exp'] = 'smug'; return p
    if t < 3.1: return dict(pose('throw', t), facing=-1, exp='happy')
    if t < 4.6: return dict(pose('cheer', t), facing=0, exp='happy')
    if t < 5.25: return dict(pose('hide', t), facing=-1, exp='scared', look=(-1, -0.3))                    # ducks!
    if t < T_GUST: return dict(pose('cheer', t) if t < 6.2 else pose('idle', t), facing=0, exp='happy', bob=-10 * abs(math.sin(t * 9 + 1)))
    if moving: p = pose('walk', t, True, 7, facing); p['exp'] = 'happy'; return p
    if t < 7.9: return dict(pose('shock', t), facing=-1, exp='scared', look=(-1, -0.3))
    if t < 8.75:                                                               # picks the head up
        p = dict(pose('pickup', t), facing=1, look=(1, 0.6)); p['reach'] = {1: head_world(t)}; return p
    if t < T_HEADBACK + 0.2: p = dict(pose('idle', t), facing=-1, exp='happy', look=(-1, -0.3)); p['reach'] = {0: head_world(t)}; return p
    if t < T_FIVE - 0.25: return dict(pose('idle', t), facing=-1 if t < 12.6 else 0, exp='happy', look=(-1, 0))
    if t < T_FIVE + 0.3:
        p = dict(pose('idle', t), facing=-1, exp='happy', look=(-1, -0.3)); p['reach'] = {0: (FIVE_X + 0.02, 1.08, 2.98)}; p['reach_w'] = min(1, (t - (T_FIVE - 0.25)) / 0.25); return p
    return dict(pose('cheer', t), facing=0, exp='happy')
FRIENDA = Actor('friend', FRIEND, FR, poses=friend_poses, gain=0.4, step='snow')
FRIENDA.yoff = lambda t: 0.3 * math.sin(math.pi * min(1, max(0, (t - (T_HEADBACK - 0.4)) / 0.5))) if T_HEADBACK - 0.4 < t < T_HEADBACK + 0.1 else 0.0
FRIENDA.props = [(0, 99, 'head', head_hat("#3F7CC4")), (2.1, T_THROW1, 0, snowball_prop)]

# ------------------------------------------------------------------ crowd + dog walker
CROWD = []
cols = [('#E57AA8', '#2B1B12'), ('#2F9C9C', '#E8C25A'), ('#F2C94C', '#6B3E22'), ('#5C6E8A', '#1B1B1B'), ('#C0663A', '#2B1B12'), ('#8E6CC8', '#9AA0A8')]
for i, (lane, x0, sp, d) in enumerate(((6.68, -13, 1.0, 1), (6.98, 12, 0.9, -1), (7.28, -9, 1.1, 1), (7.55, 9, 0.85, -1), (6.68, -2, 0.95, 1), (6.98, 3, 1.0, -1))):
    x1 = x0 + d * sp * (DUR + 2)
    a = Actor('walker%d' % i, NPC(*cols[i], scale=1.0), [(-1, x0, lane), (DUR + 1, x1, lane)], poses='walk', speed=6.5, step='snow', gain=0.25, scale=1.15 if i % 2 else 1.08)
    a.props = [(-1, 99, 'head', head_hat(["#F2C94C", "#3E9B5A", "#E24A3B", "#F4F1EA", "#3F7CC4", "#E57AA8"][i]))] if i % 2 == 0 else []
    a.important = False; CROWD.append(a)
WALKER = NPC('#1F3A6B', '#5A2E1A')
WR = [(0, 3.5, 6.3), (8.2, -5.7, 6.3), (DUR + 1, -5.7, 6.3)]
WALKERA = Actor('dog walker', WALKER, WR, poses=lambda t, m, f: (dict(pose('walk', t, True, 6, -1), arms=((25, 35), (60, 30)), exp='happy') if m else
                dict(pose('idle', t), facing=0, exp='happy' if t < T_HATLAND else 'shock' if t < 9.0 else 'happy', arms=((14, 20), (60, 30)))), gain=0.3, step='snow', scale=1.2)
DR_ = [(0, 2.85, 5.92), (8.2, -6.4, 5.92), (DUR + 1, -6.4, 5.92)]
def dog_draw(c, feet, sc, t, p): D.draw(c, feet[0], feet[1], sc * B.HEIGHT / D.HEIGHT_SIT * 0.62, **p)
DOGA = Actor('dog', None, DR_, poses=lambda t, m, f: dict(pose='stand' if m else 'sit', facing=-1 if m else 1, exp='happy', look=(1, 0) if not m else (-1, 0), wag=t, hop=10 * abs(math.sin(t * 14)) if m else 0), r=0.16)
DOGA.drawer = dog_draw
def dog_hat(c, x, y, sc, rot=0.0):
    beanie(c, x + 8 * sc, y + 40 * sc, sc * 0.75, 0.25)
_T = [0.0]
DOGA.props = [(T_HATLAND, T_GRAB, 'head', dog_hat)]
ACTORS = [JAKE, FRIENDA, WALKERA, DOGA] + CROWD

CAM = FollowCam(JAKE, frac=0.30, sx=0.42, eye=1.1, f=1100, stiff=3.2, cues=[
    (1.9, {'frac': 0.30, 'eye': 1.0, 'with': [FRIENDA], 'k': 4.0}),                 # the ambush: both in frame
    (T_HEADOFF, {'frac': 0.30, 'eye': 0.9, 'with': [FRIENDA], 'k': 4.0}),
    (T_GUST, dict(frac=0.36, sx=0.62, eye=1.05, k=5.0)),                            # hat blows away (to the left)
    (T_GUST + 0.2, {'at': lambda t: (hat_world(t + 0.25)[0], hat_world(t)[1], 0.0), 'frac': 0.26, 'eye': 1.1, 'k': 10.0}),   # camera chases the hat
    (8.6, {'at': lambda t: (DOGA.pos(t)[0] + 0.9, DOGA.pos(t)[1], 0.0), 'frac': 0.26, 'eye': 1.0, 'k': 4.0}),       # it lands on the dog... Jake runs in
    (9.25, {'frac': 0.28, 'eye': 0.95, 'with': [DOGA], 'k': 5.0}),
    (9.95, dict(frac=0.28, sx=0.27, eye=1.0, k=6.0)),
    (11.7, {'frac': 0.32, 'eye': 0.95, 'with': [FRIENDA], 'k': 3.0})])

def darkness(t): return 0.32
def lights(c, cam, t, sc):
    L = [point_light(cam, (x, 3.4, 5.65), 1.6, (1.0, 0.9, 0.6), 0.8) for x in (-8, -3, 2, 7)]
    L += [point_light(cam, (x0 + 1.5, 1.4, 9.0), 1.7, (1.0, 0.85, 0.5), 0.75) for x0 in (-11.5, -7.5, -3.5, 0.5, 4.5, 8.5)]
    L += [point_light(cam, (11.0, 2.4, 10.4), 2.4, (1.0, 0.8, 0.5), 0.5)]
    if hasattr(JAKE, '_head'): L.append(('point', JAKE._head[0], JAKE._head[1] + 150 * JAKE._sc, 460 * JAKE._sc, (1.0, 0.92, 0.85), 0.6))
    return L

def hat_world(t):
    u = min(1, max(0, (t - T_GUST) / (T_HATLAND - T_GUST))); x0, z0 = JX, 3.05; dx_, dz_ = DOGA.pos(T_HATLAND)[:2]
    return lerp(x0, dx_, ease(u)), lerp(z0, dz_, u), 1.3 + 0.7 * math.sin(math.pi * u) - 0.75 * u
def puff(c, x, y, s, u):
    for k in range(3):
        c.arc(x + (20 + 30 * u + k * 14) * s, y - (10 + 25 * u) * s - k * 6 * s, (14 + 26 * u) * s, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.5 * (1 - u)); c.fill()
def overlay(c, cam, t, sc_):
    _T[0] = t
    a = JAKE
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    for who, ph in ((JAKE, 0.0), (FRIENDA, 0.7)):                                   # breath clouds in the cold
        if hasattr(who, '_head'):
            u = ((t + ph) % 1.7) / 0.7
            if u < 1: f = who.pose_at(t).get('facing', 0) or 1; puff(c, who._head[0] + f * 40 * who._sc, who._head[1] + 40 * who._sc, who._sc * f, u)
    # snowball 1: friend -> Jake's face
    q = arc_pos((2.3, 1.0, 4.1), (JX, 1.05, 3.05), T_THROW1, T_HIT1, t, 0.35)
    if q: p = cam.P(q); ball(c, p, cam.f * 0.07 / max(0.3, q[2] - cam.z))
    if T_HIT1 <= t < T_HIT1 + 0.9:                                                 # splat on his face, chunks fall
        u = (t - T_HIT1) / 0.9
        c.arc(hx_ + 45 * s, hy_ - 10 * s, 70 * s * (1 - 0.3 * u), 0, 6.3); c.set_source_rgba(1, 1, 1, 1 - u * 0.6); c.fill()
        for k in range(6):
            c.arc(hx_ + (20 + k * 15) * s, hy_ + (40 + 260 * u * (0.6 + 0.1 * k)) * s, 14 * s, 0, 6.3); c.set_source_rgba(1, 1, 1, 1 - u); c.fill()
        if u < 0.5: outline_text(c, "SPLAT!", min(W - 200, hx_ + 260 * s), hy_ - 200 * s, 84, "#ffffff", 9)
    # snowball 2: Jake -> snowman's head
    q = arc_pos((JX + 0.3, 1.1, 3.05), (SNOWMAN[0], 1.3, SNOWMAN[1]), T_THROW2, T_HEADOFF, t, 0.45)
    if q: p = cam.P(q); ball(c, p, cam.f * 0.07 / max(0.3, q[2] - cam.z))
    if T_HEADOFF <= t < T_HEADOFF + 0.5:
        p = cam.P((SNOWMAN[0], 1.3, SNOWMAN[1])); burst(c, p[0], p[1], (t - T_HEADOFF) / 0.5, r=180, col="#ffffff")
        outline_text(c, "BONK!", p[0], p[1] - 150, 90, "#ffd23f", 10)
    if 5.4 < t < 6.8 and hasattr(FRIENDA, '_head'): react(c, FRIENDA._head[0] + 110 * FRIENDA._sc, FRIENDA._head[1] - 150 * FRIENDA._sc, '!', (t - 5.4) / 1.4, 1.0)
    # the beanie flies away in the gust
    if T_GUST <= t < T_HATLAND:
        wx, wz, wy = hat_world(t)
        p = cam.P((wx, wy, wz)); beanie(c, p[0], p[1], cam.f / max(0.3, wz - cam.z) * 1.25 / B.HEIGHT, t * 9)
    if T_GUST < t < T_GUST + 1.0: outline_text(c, "WHOOSH", W * 0.45, 640, 96, "#ffffff", 10)
    if T_HATLAND < t < T_HATLAND + 0.7 and hasattr(DOGA, '_feet'): react(c, DOGA._feet[0] + 60, DOGA._feet[1] - 260 * DOGA._sc, '?', (t - T_HATLAND) / 0.7, 0.9)
    if T_FIVE < t < T_FIVE + 0.45:
        p = cam.P((FIVE_X, 1.1, 2.98)); burst(c, p[0], p[1], (t - T_FIVE) / 0.45, r=200, col="#ffd23f")
    if t > T_FIVE + 0.2: sparkles(c, W / 2, H * 0.5, t, n=8, spread=420)
    if t < 2.4: label(c, "SNOW DAY", t, 0.05, "#ffd23f", size=84)
    if t > T_FIVE + 0.3: label(c, "BEST. SNOW DAY. EVER.", t, T_FIVE + 0.3, "#ffd23f", size=64)

def gust_sound():
    n = int(2.2 * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(8); x = rng.standard_normal(n).astype(np.float32)
    env = np.sin(np.pi * np.minimum(1, tt / 2.2)) ** 2; y = np.convolve(x, np.ones(40) / 40, 'same') * env * 3
    return y.astype(np.float32)
EV = [(T_THROW1 - 0.03, 'swoosh 1', 0.45), (T_HIT1, ('land in dirt 1', 0, 0.6), 0.85), (T_SCOOP + 0.1, ('footstep dirt 3', 0, 0.4), 0.6),
      (T_THROW2 - 0.03, 'woosh 2', 0.45), (T_HEADOFF, ('orange hit soft 1', 0, 0.6), 0.8), (T_HEADOFF + 0.35, ('land in dirt 1', 0, 0.6), 0.5),
      (T_HEADOFF + 0.6, ('footstep dirt 4', 0, 0.4), 0.35), (T_GUST - 0.2, gust_sound, 0.6), (T_GUST, ('clothing movement 1', 0, 0.6), 0.4),
      (T_HATLAND, ('clothes ruffle 1', 0, 0.4), 0.4), (T_HEADBACK, ('footstep dirt 3', 0, 0.4), 0.45), (T_HATON, ('clothes ruffle 1', 0, 0.4), 0.35),
      (T_FIVE, ('punch soft thud 2', 0, 0.25), 0.8), (T_FIVE + 0.03, 'ding 1', 0.35)]
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, ambience=[('ambience - woods near suburbs', 10, 0.4)], sfx_events=EV,
              name='snow square', darkness=darkness, lights=lights)
SCENE.decals = footprint_decals([JAKE, FRIENDA, WALKERA] + CROWD, DUR)
SCENE.weather = snowfall(wind_x)
SCENE.must_see = [(8.7, 9.2, DOGA), (2.5, 3.2, FRIENDA), (9.75, T_GRAB + 0.3, DOGA), (12.4, DUR, FRIENDA)]
SCENE.allow_overlap = [(T_GRAB - 0.3, T_GRAB + 0.3, DOGA), (T_FIVE - 0.3, T_FIVE + 0.4, FRIENDA)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Engine v2 Snow.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/sn_sheet.png', every=0.5); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    render(SCENE, DUR, out, force='--force' in sys.argv)
