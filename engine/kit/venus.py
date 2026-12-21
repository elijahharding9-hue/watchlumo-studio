"""WatchLumo - 'You woke up on Venus' (real video, 21 Dec 2026). New world: Venus surface. One continuous take.
Beats keyed to the Daniel voice (word times in jobs/2026-12-21-venus/words_raw.json)."""
import sys, math
sys.path.insert(0, "/home/claude/kit")
from stage import *
import stage
import cairocffi as cairo
from sets25 import quad, wall_text
from sets26 import stick_line
from fx import burst

DUR = 37.9
# beats (seconds, from the voice)
T_SIT, T_SKY, T_HOT, T_LEAD, T_MELT, T_STAND, T_SQUASH, T_WATER, T_RAINCAM, T_ACID, T_BOIL, T_BACK = 1.2, 2.1, 3.85, 5.5, 6.7, 8.75, 10.2, 11.95, 14.5, 15.9, 17.4, 19.0
T_WALK, T_ROCK, T_WAIT, T_DAY, T_NIGHT, T_RISE, T_WEST, T_LANDER, T_TIMER, T_DEAD, T_ASK = 20.85, 21.9, 22.5, 23.5, 26.6, 28.3, 29.6, 30.8, 31.3, 34.75, 35.45
JX, JZ = 0.0, 3.0
ROCK = (1.05, 3.2)
LX, LZ = 3.9, 5.1                 # the lander

ST = dict(B.JAKE, top='#2E5FA8', top_d='#244C88', string='#F2C94C')

# ------------------------------------------------------------------ the world: Venus
rng = np.random.default_rng(7)
CRACKS = []
for _ in range(150):
    x, z = rng.uniform(-14, 16), rng.uniform(0.9, 18); a = rng.uniform(0, math.pi); L = rng.uniform(0.4, 1.6)
    CRACKS.append((x, z, x + L * math.cos(a), z + L * math.sin(a) * 0.6))
PEBBLES = []
for _ in range(170):
    x, z = rng.uniform(-14, 16), rng.uniform(1.6, 24)
    if abs(x - JX) < 1.8 and abs(z - JZ) < 1.0: continue
    if abs(x - LX) < 1.0 and abs(z - LZ) < 0.8: continue
    PEBBLES.append((x, z, rng.uniform(0.05, 0.22) * (1 + z / 12), rng.uniform(0, 1)))
CLOUDS = [(rng.uniform(-40, 40), rng.uniform(11.0, 14.5), rng.uniform(15, 30), rng.uniform(2.0, 4.5)) for _ in range(90)]
RAIN = [(rng.uniform(-14, 16), rng.uniform(8, 22), rng.uniform(4.6, 6.4), rng.uniform(0, 1)) for _ in range(170)]
SHIM = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(0.5, 1.2)) for _ in range(26)]
DUST = [(rng.uniform(0, 1), rng.uniform(0.47, 0.98), rng.uniform(0.6, 1.4)) for _ in range(40)]

def haze(col, z, k=1.0):
    """atmospheric perspective: far things melt into the orange air"""
    u = min(1.0, max(0.0, (z - 2) / 38)) ** 0.7 * k
    return tuple(lerp(a, b, u) for a, b in zip(hx(col), hx("#E9964A")))

def sun_screen(t):
    """the sun's glow (behind the clouds). It crawls west->east (left->right) during the wait, sets, then rises in the WEST."""
    if t < T_WAIT: return (360, 470, 1.0)
    if t < 26.2: u = (t - T_WAIT) / (26.2 - T_WAIT); return (lerp(360, 1060, u), 470 + 420 * max(0, (u - 0.55) / 0.45) ** 1.6, 1 - 0.6 * max(0, (u - 0.75) / 0.25))
    if t < T_RISE: return (1080, 900, 0.0)
    u = ease((t - T_RISE) / 2.2); return (150, lerp(900, 600, u), u)

def background(c, cam, t):
    BAR['t'] = t
    g = cairo.LinearGradient(0, 0, 0, H * 0.45)
    for k, col in ((0, "#4A170A"), (0.35, "#8E3A14"), (0.75, "#D2702A"), (1, "#F2A848")): g.add_color_stop_rgb(k, *hx(col))
    c.rectangle(0, 0, W, H * 0.46); c.set_source(g); c.fill()
    sx_, sy_, sk = sun_screen(t)
    if sk > 0.01:
        g = cairo.RadialGradient(sx_, sy_, 0, sx_, sy_, 330); g.add_color_stop_rgba(0, 1, 0.93, 0.6, 0.85 * sk); g.add_color_stop_rgba(0.35, 1, 0.75, 0.35, 0.45 * sk); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
        c.set_source(g); c.arc(sx_, sy_, 330, 0, 6.3); c.fill()
        c.arc(sx_, sy_, 44, 0, 6.3); c.set_source_rgba(1, 0.97, 0.85, 0.9 * sk); c.fill()
    # haze band on the horizon (behind the mountains so they stay readable)
    hy = H * 0.45 - cam.f * (0 - cam.y) / 60
    g = cairo.LinearGradient(0, hy - 300, 0, hy + 40); g.add_color_stop_rgba(0, 0.93, 0.6, 0.29, 0); g.add_color_stop_rgba(0.85, 0.95, 0.66, 0.32, 0.8); g.add_color_stop_rgba(1, 0.95, 0.66, 0.32, 0.0)
    c.rectangle(0, hy - 300, W, 340); c.set_source(g); c.fill()
    # far volcano (Maat-Mons style shield) with glowing lava streams + smoke drifting with the wind
    vz, vx = 42.0, -7.0
    for k in range(6):
        u = ((t * 0.07 + k / 6) % 1); p = cam.P((vx + 0.3 + 6 * u, 9.6 + 6 * u, vz + 0.5)); r = cam.f * (1.0 + 2.2 * u) / (vz - cam.z)
        c.arc(*p, r, 0, 6.3); c.set_source_rgba(0.55, 0.32, 0.22, 0.4 * (1 - u)); c.fill()
    poly(c, cam, [(vx - 24, 0, vz), (vx - 3, 9.0, vz), (vx + 2.5, 9.3, vz), (vx + 22, 0, vz)], haze("#4E2419", vz, 0.45), ol=False)
    poly(c, cam, [(vx - 3, 9.0, vz - 0.05), (vx + 2.5, 9.3, vz - 0.05), (vx + 0.2, 8.6, vz - 0.05)], (1, 0.55, 0.2), ol=False)
    for k in range(5):
        x0 = vx - 2 + k * 1.1; pts = [cam.P((x0 + (k - 2) * 4.5 * u + 0.5 * math.sin(u * 9 + k), 9.0 - 9.0 * u, vz - 0.1)) for u in np.linspace(0, 0.7, 16)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
        c.set_source_rgba(1, 0.5 + 0.15 * math.sin(t * 3 + k), 0.12, 0.9); c.set_line_width(6); c.stroke()
    # second volcano, right, smaller
    poly(c, cam, [(9, 0, 34), (15, 3.4, 34), (17, 3.5, 34), (25, 0, 34)], haze("#5A2A1E", 34, 0.5), ol=False)
    p = cam.P((16, 3.5, 33.9)); glow(c, p[0], p[1], 40, (1, 0.5, 0.15), 0.8 + 0.2 * math.sin(t * 5))
    # low ridges
    for k in range(8):
        x0 = -30 + k * 8; poly(c, cam, [(x0, 0, 26), (x0 + 3, 1.3 + (k % 3) * 0.5, 26), (x0 + 6, 0.9, 26), (x0 + 9, 0, 26)], haze("#5E3324", 26, 0.6), ol=False)
    # thick cloud deck (acid clouds), slowly rolling
    for (x, y, z, r) in sorted(CLOUDS, key=lambda q: -q[2]):
        xx = x + t * 0.35
        xx = (xx - cam.x + 40) % 80 - 40 + cam.x
        p = cam.P((xx, y, z)); rr = cam.f * r / (z - cam.z)
        c.save(); c.translate(*p); c.scale(rr, rr * 0.45); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgb(*hx("#C9842E")); c.fill()
        c.save(); c.translate(p[0], p[1] - rr * 0.1); c.scale(rr * 0.85, rr * 0.33); c.arc(0, 0, 1, 0, 6.3); c.restore()
        c.set_source_rgb(*hx("#E8B256")); c.fill()
    # ground: dark basalt plates, hazing to orange far away
    zs = [60, 40, 28, 20, 15, 11, 8, 6, 4.8, 3.8, 3.0, 2.3, 1.7, 1.2, 0.8, 0.4]
    for za, zb in zip(zs, zs[1:]):
        if zb < cam.z + 0.3: zb = cam.z + 0.3
        if za <= zb: continue
        poly(c, cam, [(cam.x - 80, 0, za), (cam.x + 80, 0, za), (cam.x + 80, 0, zb), (cam.x - 80, 0, zb)], haze("#57352A", (za + zb) / 2), ol=False)
    for (x0, z0, x1, z1) in CRACKS:                                         # cracked lava plates
        if min(z0, z1) < cam.z + 0.5: continue
        a, b = cam.P((x0, 0.002, z0)), cam.P((x1, 0.002, z1)); d = max(0.5, (z0 + z1) / 2 - cam.z)
        c.move_to(*a); c.line_to(*b); c.set_source_rgba(*haze("#2A1712", (z0 + z1) / 2), 0.9); c.set_line_width(max(1.5, 26 / d)); c.stroke()
        a2, b2 = cam.P((x0, 0.002, z0 - 0.04)), cam.P((x1, 0.002, z1 - 0.04)); c.move_to(*a2); c.line_to(*b2)
        c.set_source_rgba(*haze("#A0624A", (z0 + z1) / 2), 0.55); c.set_line_width(max(1, 10 / d)); c.stroke()
    for (x, z, s, v) in sorted(PEBBLES, key=lambda q: -q[1]):              # flat rocks
        if z < cam.z + 0.8: continue
        pts = [(x - s, 0, z), (x - s * 0.6, s * 0.45, z - s * 0.2), (x + s * 0.5, s * 0.5, z - s * 0.25), (x + s, 0, z)]
        poly(c, cam, pts, haze("#4A2C22" if v < 0.6 else "#6E4232", z), lw=max(1.5, 30 / (z - cam.z)))
        poly(c, cam, [(x - s * 0.6, s * 0.45, z - s * 0.2), (x + s * 0.5, s * 0.5, z - s * 0.25), (x + s * 0.3, s * 0.42, z - s * 0.4)], haze("#B9744E", z), ol=False)
    # the melted lead puddle (stays after he drops it)
    if t > T_MELT + 0.2:
        u = ease((t - T_MELT - 0.2) / 1.3); px, pz = JX + 0.62, JZ - 0.12
        q = cam.P((px, 0.003, pz)); rx = cam.f * 0.17 * u / (pz - cam.z);
        if rx > 1:
            hot = max(0.0, 1 - (t - (T_MELT + 1.5)) / 4.0)
            c.save(); c.translate(*q); c.scale(rx, rx * 0.3); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgb(lerp(0.7, 1.0, hot), lerp(0.74, 0.62, hot), lerp(0.8, 0.25, hot)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
            c.save(); c.translate(q[0] - rx * 0.3, q[1] - rx * 0.06); c.scale(rx * 0.35, rx * 0.07); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.7); c.fill()

# ------------------------------------------------------------------ things
def rock_draw(c, cam, t):
    x, z = ROCK
    poly(c, cam, [(x - 0.38, 0, z + 0.2), (x - 0.32, 0.26, z + 0.12), (x + 0.3, 0.28, z + 0.12), (x + 0.4, 0, z + 0.2)], hx("#4A2C22"), lw=4)
    poly(c, cam, [(x - 0.38, 0, z - 0.15), (x - 0.32, 0.26, z - 0.1), (x + 0.3, 0.28, z - 0.1), (x + 0.4, 0, z - 0.15)], hx("#5E3829"), lw=4)
    poly(c, cam, [(x - 0.32, 0.26, z - 0.1), (x + 0.3, 0.28, z - 0.1), (x + 0.3, 0.28, z + 0.12), (x - 0.32, 0.26, z + 0.12)], hx("#9A5E42"), lw=4)
ROCKT = Thing('rock', ROCK[0] - 0.4, ROCK[1] - 0.15, ROCK[0] + 0.4, ROCK[1] + 0.2, rock_draw, 0, 0.28); ROCKT.floor = True; ROCKT.solid = False

def ellipse(c, p, rx, ry, col, lw=4, a=1.0):
    c.save(); c.translate(*p); c.scale(max(0.5, rx), max(0.5, ry)); c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source_rgba(*hx(col), a); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def lander_draw(c, cam, t):
    dead = t > T_DEAD; tilt = 0.06 * ease((t - T_DEAD) / 0.4)
    d = LZ - cam.z
    if d < 0.5: return
    s = cam.f / d
    base = cam.P((LX, 0, LZ))
    c.save(); c.translate(*base); c.rotate(tilt); c.translate(-base[0], -base[1])
    P = lambda x, y: cam.P((LX + x, y, LZ))
    # landing ring + struts
    for k in (-1, 1): stick_line(c, P(k * 0.28, 0.32), P(k * 0.55, 0.06), "#6F7580", s * 0.05)
    ellipse(c, P(0, 0.14), s * 0.62, s * 0.13, "#8D939E", 5)
    ellipse(c, P(0, 0.2), s * 0.56, s * 0.1, "#B9BFC9", 4)
    # drum body
    top, bot, r = 1.05, 0.3, 0.38
    a, b = P(-r, top), P(r, bot); c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.set_source_rgb(*hx("#C8CDD6")); c.fill()
    g = cairo.LinearGradient(a[0], 0, b[0], 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.25); g.add_color_stop_rgba(0.4, 1, 1, 1, 0.15); g.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.set_source(g); c.fill()
    for yy in (0.5, 0.8):                                                     # gold foil bands
        p0, p1 = P(-r, yy), P(r, yy + 0.07); c.rectangle(p0[0], p0[1], p1[0] - p0[0], p1[1] - p0[1]); c.set_source_rgb(*hx("#D9A93A")); c.fill()
    c.move_to(a[0], a[1]); c.line_to(a[0], b[1]); c.move_to(b[0], a[1]); c.line_to(b[0], b[1]); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ellipse(c, P(0, bot), s * r, s * 0.08, "#9EA4AE", 5) if False else None
    c.new_path(); c.save(); q = P(0, bot); c.translate(*q); c.scale(s * r, s * 0.08); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ellipse(c, P(0, top), s * r, s * 0.08, "#DDE1E8", 5)
    # scorch marks
    for (xx, yy, rr) in ((-0.2, 0.42, 0.07), (0.22, 0.92, 0.06), (0.05, 0.36, 0.05)):
        q = P(xx, yy); c.arc(*q, s * rr, 0, 6.3); c.set_source_rgba(0.35, 0.18, 0.08, 0.5); c.fill()
    # mast + dish (dish droops when it dies)
    stick_line(c, P(0, top), P(0, top + 0.35), "#6F7580", s * 0.035)
    dq = P(0.05, top + 0.38); c.save(); c.translate(*dq); c.rotate(-0.5 + 0.9 * ease((t - T_DEAD - 0.1) / 0.5)); c.scale(s * 0.22, s * 0.08)
    c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*hx("#E6E9EF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # display with the survival timer
    p0, p1 = P(-0.26, 0.98), P(0.26, 0.6); c.rectangle(p0[0], p0[1], p1[0] - p0[0], p1[1] - p0[1]); c.set_source_rgb(0.06, 0.07, 0.08); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if T_TIMER - 0.3 < t:
        u = max(0.0, min(1.0, (t - T_TIMER) / 3.0)); mins = int(127 * u ** 1.4); secs = int((127 * u ** 1.4 * 60) % 60) if u < 1 else 0
        txt = "%d:%02d:%02d" % (mins // 60, mins % 60, secs)
        fs = (p1[0] - p0[0]) * 0.27
        if dead:
            if (t - T_DEAD) < 0.35 and int(t * 20) % 2: txt = "%d:%02d:%02d" % (2, 7, 0)
            else: txt = None
        if txt:
            c.select_font_face("DejaVu Sans Mono", 0, 1); c.set_font_size(fs); e = c.text_extents(txt)
            col = (1, 0.25, 0.2) if u >= 1 else (0.4, 1, 0.5)
            c.move_to((p0[0] + p1[0]) / 2 - e[4] / 2, (p0[1] + p1[1]) / 2 + fs * 0.35); c.set_source_rgb(*col); c.show_text(txt)
        # little status LEDs
        for k in range(3):
            q = P(-0.18 + k * 0.18, 0.4); on = (not dead) and (int(t * 3 + k) % 2 == 0)
            c.arc(*q, s * 0.025, 0, 6.3); c.set_source_rgb(*((0.4, 1, 0.5) if on else (0.25, 0.1, 0.08))); c.fill()
    c.restore()
LANDER = Thing('lander', LX - 0.62, LZ - 0.3, LX + 0.62, LZ + 0.3, lander_draw, 0, 1.5)
THINGS = [ROCKT, LANDER]

# ------------------------------------------------------------------ Jake
JR = [(0, JX, JZ), (T_WALK, JX, JZ), (T_ROCK, ROCK[0], ROCK[1]), (DUR + 1, ROCK[0], ROCK[1])]
def jake_y(t):
    if t < T_SIT: return 0.14
    if t < T_SIT + 0.25: return lerp(0.14, 0.0, (t - T_SIT) / 0.25)
    if t < T_ROCK - 0.35: return 0.0
    return 0.26 * ease((t - (T_ROCK - 0.35)) / 0.3)
BAR = {}
def chest(t, dx=0.0):
    x, z, _, _ = JAKE.pos(t); return (x + dx, JAKE.yat(t) + 0.42, z - 0.12)
def jake_poses(t, moving, facing):
    x, z, _, _ = JAKE.pos(t)
    if t < T_SIT:                                                         # flat on his back, wide awake
        return dict(pose('idle', t), facing=0, arms=((5, 6), (5, 6)), exp='scared', look=(0.8 * math.sin(t * 3.5), 0.5), rot=-math.pi / 2)
    if t < T_SIT + 0.25:                                                  # bolt upright
        u = ease((t - T_SIT) / 0.25); return dict(pose('sit', t), facing=0, bob=150, arms=((40, 40), (40, 40)), exp='scared', look=(0, -0.3), rot=-1.2 * (1 - u))
    if t < T_SKY: return dict(pose('sit', t), facing=0, bob=150, arms=((25, 30), (25, 30)), exp='scared', look=(0.6 * math.sin(t * 4), -0.2))
    if t < T_HOT: return dict(pose('sit', t), facing=1, bob=150, arms=((25, 30), (30, 40)), exp='shock', look=(0.6, -1.0), tilt=-8)       # stares up at the orange sky
    if t < T_LEAD:                                                        # HOT: flaps his arms, sweating
        f = math.sin(t * 16); return dict(pose('sit', t), facing=0, bob=150, arms=((65 + 30 * f, 30), (65 - 30 * f, 30)), exp='scared', look=(0, 0), tilt=4 * f)
    if t < T_MELT + 1.6:                                                  # holds out a lead bar... it droops and drips
        p = dict(pose('sit', t), facing=1, bob=150, arms=((25, 30), (60, 20)), exp='shock' if t > T_MELT else 'idle', look=(1, 0.5))
        p['reach'] = {1: (x + 0.36, 0.42, z - 0.1)}; p['reach_w'] = min(1, (t - T_LEAD) / 0.25); return p
    if t < T_STAND: return dict(pose('sit', t), facing=0, bob=150, arms=((30, 30), (30, 30)), exp='worried', look=(0.5, 0.4))
    if t < T_SQUASH:                                                      # tries to stand up...
        u = ease((t - T_STAND) / (T_SQUASH - T_STAND)); return dict(pose('crouch', t), facing=0, bob=lerp(118, 45, u), arms=((40, 50), (40, 50)), exp='worried', lean=10 * (1 - u), look=(0, -0.2))
    if t < T_RAINCAM:                                                     # ...squashed by the air
        u = ease((t - T_SQUASH) / 0.18); wob = 0.04 * math.sin(t * 9)
        return dict(pose('crouch', t), facing=0, bob=lerp(45, 122, u), squash=1 - 0.16 * u + wob, arms=((150 + 6 * math.sin(t * 7), 25), (150 - 6 * math.sin(t * 7), 25)), exp='scared', look=(0, -0.6))
    if t < T_BACK: return dict(pose('crouch', t), facing=0, bob=122, squash=0.86, arms=((40, 50), (40, 50)), exp='scared', look=(0, -1.0))
    if t < T_WALK:                                                        # rain boils away -> relief
        return dict(pose('crouch', t), facing=0, bob=100, squash=0.9, arms=((30, 30), (30, 30)), exp='happy', look=(0, -0.6), tilt=-6)
    if t < T_ROCK - 0.25:                                                 # trudges to a rock (the air is like syrup)
        p = pose('walk', t, True, 4.0, 1); p.update(exp='worried', lean=16, squash=0.9, look=(1, 0.2)); return p
    if t < T_ROCK + 0.1: u = ease((t - (T_ROCK - 0.25)) / 0.35); return dict(pose('sit', t), facing=0, bob=150 * u, arms=((30, 30), (30, 30)), exp='worried')
    if t < T_DAY + 1.5:                                                   # waits... watching the sun crawl across the sky
        sx_ = sun_screen(t)[0]; lk = (sx_ - W / 2) / (W / 2)
        p = dict(pose('sit', t), facing=0, bob=150, exp='idle', look=(max(-1, min(1, lk)), -0.9), blink=(t * 1.3) % 1 < 0.08, tilt=3 * math.sin(t * 7) if t > T_WAIT + 0.3 else 0)
        p['reach'] = {0: chest(t, -0.06), 1: chest(t, 0.06)}; return p     # arms folded
    if t < T_NIGHT: return dict(pose('sit', t), facing=0, bob=150, arms=((130, 30), (130, 30)), exp='shock', look=(0, 0))      # 1 day > 1 year!?
    if t < T_RISE:                                                        # night: hugs himself, looks around
        p = dict(pose('sit', t), facing=0, bob=150, exp='worried', look=(math.sin(t * 2.5), -0.2)); p['reach'] = {0: chest(t, 0.08), 1: chest(t, -0.08)}; return p
    if t < T_WEST: return dict(pose('sit', t), facing=-1, bob=150, arms=((30, 30), (30, 30)), exp='shock', look=(-1, -0.4))
    if t < T_LANDER: return dict(pose('sit', t), facing=-1, bob=150, arms=((95, 0), (25, 30)), exp='scared', look=(-1, -0.4))     # points at the WEST sunrise
    if t < T_ASK - 0.2: return dict(pose('sit', t), facing=1, bob=150, arms=((25, 30), (25, 30)), exp='worried', look=(1, -0.2))
    return dict(pose('sit', t), facing=0, bob=150, arms=((40, 60), (40, 60)), exp='worried', look=(0, 0), tilt=-5)                  # to camera: how long would YOU last?

def lead_bar(c, x, y, sc):
    t = BAR['t']; u = ease((t - T_MELT) / 1.5); L = 112 * sc * (1 - 0.9 * u); droop = 70 * sc * min(1, u * 1.6)
    tipx, tipy = x + L, y + droop
    c.move_to(x - 6 * sc, y); c.curve_to(x + L * 0.5, y, x + L * 0.8, y + droop * 0.3, tipx, tipy)
    c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(30 * sc); c.stroke_preserve()
    hot = min(1, u * 1.5); c.set_source_rgb(lerp(0.6, 1.0, hot), lerp(0.64, 0.55, hot), lerp(0.7, 0.2, hot)); c.set_line_width(20 * sc); c.stroke()
    BAR['tip'] = (tipx, tipy); BAR['sc'] = sc
JAKE = Actor('Jake', ST, JR, poses=jake_poses, hero=True, step='heavy', gain=0.45)
JAKE.yoff = jake_y
JAKE.props = [(T_LEAD, T_MELT + 1.55, 1, lead_bar)]
ACTORS = [JAKE]

# ------------------------------------------------------------------ camera: one take
CAM = FollowCam(JAKE, frac=0.36, sx=0.8, eye=0.7, f=1100, stiff=4.0, cues=[
    (T_SKY - 0.2, dict(frac=0.21, sx=0.42, eye=1.5, k=2.6)),                            # pull out: the orange sky + volcano
    (T_HOT - 0.1, dict(frac=0.36, sx=0.5, eye=0.9, k=4.5)),                              # 465
    (T_LEAD - 0.1, dict(frac=0.36, sx=0.4, eye=0.7, k=4.0)),                             # lead bar
    (T_STAND - 0.2, dict(frac=0.30, sx=0.5, eye=1.1, k=4.0)),
    (T_SQUASH, dict(frac=0.40, sx=0.5, eye=0.75, k=9.0)),                                # crash in on the squash
    (T_WATER - 0.2, dict(frac=0.34, sx=0.5, eye=0.9, k=4.0)),
    (T_RAINCAM, {'at': (JX + 0.6, JZ, 2.6), 'frac': 0.28, 'eye': 1.2, 'k': 2.6}),         # crane up into the acid rain
    (T_BACK, dict(frac=0.32, sx=0.5, eye=1.0, k=4.8)),                                   # back down: relief
    (T_WALK - 0.1, dict(frac=0.28, sx=0.4, eye=1.0, k=3.5)),
    (T_WAIT - 0.2, dict(frac=0.27, sx=0.5, eye=1.35, k=3.0)),                            # waiting under the crawling sun
    (T_DAY + 1.4, dict(frac=0.38, sx=0.5, eye=0.95, k=6.0)),                             # 1 DAY > 1 YEAR
    (T_NIGHT - 0.1, dict(frac=0.24, sx=0.68, eye=1.25, k=3.0)),                          # night, wide; sunrise on the left
    (T_LANDER, {'at': (LX, LZ), 'frac': 0.30, 'sx': 0.5, 'eye': 0.95, 'k': 5.5}),       # whip to the lander
    (T_ASK - 0.15, dict(frac=0.42, sx=0.5, eye=0.85, k=6.5))])                           # back to him, close

def darkness(t):
    if t < 25.9: return 0.0
    if t < T_RISE: return 0.62 * ease((t - 25.9) / 0.8)
    return 0.62 * (1 - ease((t - T_RISE) / 1.9))
def lights(c, cam, t, sc):
    L = []
    if hasattr(JAKE, '_head'): L.append(('point', JAKE._head[0], JAKE._head[1] + 60 * JAKE._sc, 420 * JAKE._sc, (1.0, 0.6, 0.35), 0.75))
    L.append(point_light(cam, (-7.0, 8.8, 41.5), 6.0, (1.0, 0.45, 0.15), 0.8))
    L.append(point_light(cam, (16, 3.5, 33.5), 4.0, (1.0, 0.45, 0.15), 0.7))
    if t > T_RISE: k = ease((t - T_RISE) / 1.5); L.append(('point', 150, sun_screen(t)[1], 520, (1.0, 0.8, 0.5), 0.9 * k))
    return L
_lp = stage.light_pass
stage.light_pass = lambda c, cam, t, dark, lights, tint=None: _lp(c, cam, t, dark, lights, tint=(0.09, 0.03, 0.03))
def roll(t):
    r = 0.0
    if T_SQUASH < t < T_SQUASH + 0.45: r += 0.022 * math.sin(t * 70) * (1 - (t - T_SQUASH) / 0.45)
    if T_DEAD < t < T_DEAD + 0.4: r += 0.015 * math.sin(t * 80) * (1 - (t - T_DEAD) / 0.4)
    return r

# ------------------------------------------------------------------ overlay: weather, effects, labels
def arrow_down(c, x, y, s):
    c.move_to(x - 22 * s, y - 70 * s); c.line_to(x + 22 * s, y - 70 * s); c.line_to(x + 22 * s, y - 10 * s); c.line_to(x + 48 * s, y - 10 * s)
    c.line_to(x, y + 45 * s); c.line_to(x - 48 * s, y - 10 * s); c.line_to(x - 22 * s, y - 10 * s); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
def fish(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, 0); c.curve_to(-30, -42, 40, -42, 60, 0); c.curve_to(40, 42, -30, 42, -60, 0); c.close_path()
    c.set_source_rgb(*hx("#FF9A3C")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    w = 14 * math.sin(t * 14); c.move_to(-56, 0); c.line_to(-100, -32 + w); c.line_to(-100, 32 + w); c.close_path()
    c.set_source_rgb(*hx("#FF9A3C")); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.arc(30, -8, 9, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.arc(33, -8, 4, 0, 6.3); c.fill()
    c.restore()
def rain(c, cam, t):
    if not (T_RAINCAM - 0.6 < t < T_WALK + 0.3): return
    fade = min(1, (t - (T_RAINCAM - 0.6)) / 0.6) * min(1, (T_WALK + 0.3 - t) / 0.6)
    boil = ease((t - T_BOIL) / 0.8)                                       # after "it boils away" the steam is the star
    for (x, z, yend, ph) in RAIN:
        if z < cam.z + 1.5: continue
        y = 10.8 - ((t * 7.0 + ph * 6) % 6.5)
        if y > yend:
            a, b = cam.P((x, y + 0.6, z)), cam.P((x - 0.08, y, z)); c.move_to(*a); c.line_to(*b)
            c.set_source_rgba(0.85, 0.95, 0.35, 0.8 * fade); c.set_line_width(max(2, 60 / (z - cam.z))); c.stroke()
        else:                                                             # hits the hot air -> puff of steam
            k = (yend - y) / 1.2
            if k < 1:
                p = cam.P((x, yend - 0.2 * k, z)); r = cam.f * (0.12 + 0.35 * k) / (z - cam.z)
                c.arc(*p, r, 0, 6.3); c.set_source_rgba(1, 0.97, 0.9, (0.55 - 0.5 * k) * fade * (0.5 + 0.5 * boil)); c.fill()
    if boil > 0:                                                          # a soft steam layer where the rain dies
        p = cam.P((cam.x, 5.5, 14)); g = cairo.LinearGradient(0, p[1] - 70, 0, p[1] + 70)
        g.add_color_stop_rgba(0, 1, 0.95, 0.85, 0); g.add_color_stop_rgba(0.5, 1, 0.95, 0.85, 0.35 * boil * fade); g.add_color_stop_rgba(1, 1, 0.95, 0.85, 0)
        c.rectangle(0, p[1] - 70, W, 140); c.set_source(g); c.fill()
def overlay(c, cam, t, sc_):
    rain(c, cam, t)
    a = JAKE
    for (x0, ph, sp) in DUST:                                             # hot wind blowing grit along the ground
        x = ((x0 + t * 0.12 * sp) % 1.2 - 0.1) * W; y = ph * H
        c.move_to(x, y); c.line_to(x + 40 * sp, y - 3); c.set_source_rgba(1, 0.75, 0.45, 0.25); c.set_line_width(3); c.stroke()
    shim = 0.10 + (0.25 if T_HOT < t < T_STAND else 0.0)                  # heat shimmer
    for (x0, ph, sp) in SHIM:
        u = (ph + t * 0.35 * sp) % 1; y0 = H * (0.95 - 0.5 * u)
        pts = [(x0 + 10 * math.sin(k * 0.9 + t * 6 * sp), y0 - k * 12) for k in range(10)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(1, 0.9, 0.7, shim * math.sin(u * math.pi)); c.set_line_width(4); c.stroke()
    if not hasattr(a, '_head'): return
    hx_, hy_ = a._head; s = a._sc
    if T_HOT < t < T_STAND + 0.5:                                         # sweat flying off + steam off his head
        for k in range(4):
            u = ((t * 1.6) + k / 4) % 1; side = 1 if k % 2 else -1
            x = hx_ + side * (110 + 140 * u) * s; y = hy_ - 60 * s + 260 * s * (u * u) - 90 * s * u
            c.save(); c.translate(x, y); c.scale(14 * s, 20 * s); c.move_to(0, -1.4); c.curve_to(0.9, -0.2, 0.9, 1, 0, 1); c.curve_to(-0.9, 1, -0.9, -0.2, 0, -1.4); c.restore()
            c.set_source_rgb(*hx("#8FD3FF")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        for k in range(3):
            u = ((t * 0.9) + k / 3) % 1; c.arc(hx_ + (k - 1) * 60 * s + 20 * s * math.sin(t * 4 + k), hy_ - 140 * s - 200 * s * u, (16 + 26 * u) * s, 0, 6.3)
            c.set_source_rgba(1, 1, 1, 0.45 * (1 - u)); c.fill()
    if T_MELT < t < T_MELT + 1.6 and 'tip' in BAR:                        # drips of molten lead
        tx, ty = BAR['tip']; q = cam.P((JX + 0.62, 0, JZ - 0.12))
        for k in range(3):
            u = ((t - T_MELT) * 2.2 + k / 3) % 1; y = lerp(ty, q[1], u * u)
            c.save(); c.translate(lerp(tx, q[0], u * 0.3), y); c.scale(9 * BAR['sc'] * 3, 13 * BAR['sc'] * 3); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.set_source_rgb(1, 0.62, 0.22); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        outline_text(c, "SSSS", min(W - 140, tx + 120), ty - 80, 58, "#FFE08A", 7)
    if T_SQUASH < t < T_WATER + 0.3:                                      # the weight of the air pushing him down
        k = min(1, (t - T_SQUASH) / 0.15)
        for j in (-1, 0, 1):
            bump = 18 * abs(math.sin(t * 6 + j))
            arrow_down(c, hx_ + j * 170 * s, hy_ - (330 + bump) * s - (1 - k) * 200, 1.1 * s / 0.45 * 0.45 + 0.4)
        if t < T_SQUASH + 0.7: outline_text(c, "SQUISH!", min(W - 200, hx_ + 260 * s), hy_ - 40 * s, 76, "#ffffff", 9)
    if T_WATER < t < T_RAINCAM + 0.3:                                     # "like being 900 m underwater"
        k = min(1, (t - T_WATER) / 0.35) * min(1, (T_RAINCAM + 0.3 - t) / 0.4)
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.12, 0.42, 0.85, 0.28 * k); c.fill()
        for j in range(7):                                                # light ripples
            y = 380 + j * 200 + 20 * math.sin(t * 2 + j); c.move_to(0, y)
            for xx in range(0, W + 60, 60): c.line_to(xx, y + 14 * math.sin(xx * 0.02 + t * 3 + j))
            c.set_source_rgba(0.7, 0.9, 1, 0.18 * k); c.set_line_width(5); c.stroke()
        for j in range(6):                                                # bubbles from his mouth
            u = ((t - T_WATER) * 0.8 + j / 6) % 1
            c.arc(hx_ + 30 * s * math.sin(t * 5 + j), hy_ + 40 * s - 500 * s * u, (10 + 8 * (j % 3)) * s, 0, 6.3)
            c.set_source_rgba(1, 1, 1, 0.8 * k); c.set_line_width(4); c.stroke()
        u = (t - T_WATER) / (T_RAINCAM - T_WATER); fish(c, lerp(W + 200, -220, u), hy_ - 260 * s + 20 * math.sin(t * 3), 1.5 * k, t)
    if T_BOIL + 0.2 < t < T_BACK + 0.2: outline_text(c, "TSSSSS", W / 2 + 150, 1080, 70, "#ffffff", 8)
    if T_WAIT < t < T_DAY + 1.5:                                          # time-lapse: a spinning clock beside him
        cx, cy, r = hx_ + 300 * s, hy_ - 60 * s, 95 * s
        c.arc(cx, cy, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        for (ln, sp, w_) in ((0.75, 14.0, 6), (0.5, 1.2, 9)):
            ang = (t - T_WAIT) * sp; c.move_to(cx, cy); c.line_to(cx + r * ln * math.sin(ang), cy - r * ln * math.cos(ang)); c.set_line_width(w_); c.stroke()
    if T_RISE + 0.4 < t < T_LANDER - 0.05:                                 # compass marks on the horizon
        k = min(1, (t - T_RISE - 0.4) / 0.3); y = H * 0.45 + 30
        outline_text(c, "W", 150, y + 20, 90 * k, "#ffd23f", 9); outline_text(c, "E", W - 120, y + 20, 90 * k, "#ffffff", 9)
    if T_DEAD < t < T_DEAD + 1.4:                                         # lander dies: sparks + smoke
        p = cam.P((LX, 1.1, LZ)); u = (t - T_DEAD) / 1.4
        if u < 0.3: burst(c, p[0], p[1], u / 0.3, r=140, col="#ffd23f")
        for k in range(5):
            v = (u + k / 5) % 1; c.arc(p[0] + 40 * math.sin(k * 2 + t), p[1] - 40 - 300 * v, 30 + 60 * v, 0, 6.3); c.set_source_rgba(0.25, 0.2, 0.18, 0.55 * (1 - v)); c.fill()
        if u < 0.5: outline_text(c, "FZZT!", p[0] + 230, p[1] - 120, 80, "#ffffff", 9)
    # ---------------- labels (only the key words)
    if t < 2.0: label(c, "YOU WOKE UP ON VENUS", t, -1.0, "#ffd23f", size=78)
    if T_HOT + 0.4 < t < T_LEAD + 0.2: label(c, "465°C", t, T_HOT + 0.4, "#ff6b3d", size=120)
    if T_MELT < t < T_STAND: label(c, "MELTS LEAD", t, T_MELT, "#ffd23f", size=92)
    if T_WATER + 0.1 < t < T_RAINCAM: label(c, "= 900 M UNDERWATER", t, T_WATER + 0.1, "#7AD7FF", size=76)
    if T_ACID < t < T_BOIL: label(c, "ACID RAIN", t, T_ACID, "#C8F03C", size=100)
    if T_WAIT < t < T_DAY + 1.4:
        n = int(min(243, max(1, 243 * ((t - T_WAIT) / 2.3)))) if t < T_DAY + 1.3 else 243
        label(c, "EARTH DAYS: %d" % n, t, T_WAIT, "#ffffff", size=80)
    if T_DAY + 1.4 < t < T_NIGHT + 0.2: label(c, "1 DAY > 1 YEAR", t, T_DAY + 1.4, "#ffd23f", size=96)
    if T_WEST - 0.3 < t < T_LANDER: label(c, "SUN RISES IN THE WEST", t, T_WEST - 0.3, "#ffd23f", size=68)
    if 32.9 < t < T_ASK: label(c, "RECORD: 2 HRS 7 MIN", t, 32.9, "#ff6b3d", size=74)
    if t > T_ASK: label(c, "HOW LONG WOULD YOU LAST?", t, T_ASK, "#ffd23f", size=64)

# ------------------------------------------------------------------ sound
def wind_wav():
    path = LIB + "venus wind.wav"
    import os
    if os.path.exists(path): return
    n = int(45 * SR); r = np.random.default_rng(3); x = np.cumsum(r.normal(0, 1, n)).astype(np.float64)
    x -= np.convolve(x, np.ones(4801) / 4801, 'same'); x /= np.abs(x).max()
    tt = np.arange(n) / SR; x *= 0.6 + 0.4 * np.sin(tt * 0.7) * np.sin(tt * 0.23 + 1)
    x += 0.35 * np.sin(2 * np.pi * 38 * tt) * (0.5 + 0.5 * np.sin(tt * 0.5))       # deep volcanic rumble
    wavfile.write(path, SR, (x / np.abs(x).max() * 0.9).astype(np.float32))
wind_wav()
def pop():
    n = int(0.09 * SR); tt = np.arange(n) / SR; return (np.sin(2 * np.pi * (900 - 5000 * tt) * tt) * np.exp(-tt * 45) * 0.8).astype(np.float32)
def rainhiss(d=6.0):
    n = int(d * SR); r = np.random.default_rng(5); x = r.normal(0, 1, n); x = np.diff(x, prepend=0)
    tt = np.arange(n) / SR; env = np.minimum(1, tt / 0.8) * np.minimum(1, (d - tt) / 1.0); return (x / np.abs(x).max() * env * 0.5).astype(np.float32)
def shimmer(d=2.5):
    n = int(d * SR); tt = np.arange(n) / SR; env = np.minimum(1, tt / 0.8) * np.exp(-tt * 0.7)
    return (sum(np.sin(2 * np.pi * f * tt + k) for k, f in enumerate((392, 494, 587, 784))) * env * 0.12).astype(np.float32)
def ticks():
    n = int(3.6 * SR); out = np.zeros(n, np.float32); tk = snd('switch press 1', 0, 0.08)
    for k in range(40):
        i = int((k * 0.09) * SR); j = min(n, i + len(tk)); out[i:j] += tk[:j - i] * 0.6
    return out
EV = [(0.02, 'woosh 2', 0.35), (T_SIT, ('body get up 1', 0, 0.6), 0.7), (T_SKY - 0.2, 'woosh 1', 0.3),
      (T_HOT, ('gas leak', 1.0, 1.6), 0.25), (T_HOT + 0.4, pop, 0.5), (T_LEAD, ('metal hit floor small 1', 0, 0.4), 0.35),
      (T_MELT, ('gas leak', 3.0, 1.6), 0.45), (T_MELT + 0.3, ('liquid pouring 1', 0, 1.3), 0.35), (T_MELT, pop, 0.5),
      (T_STAND, ('body get up 1', 0, 0.8), 0.6), (T_SQUASH, ('punch soft thud 2', 0, 0.4), 0.9), (T_SQUASH + 0.02, ('land in dirt 1', 0, 0.5), 0.6),
      (T_WATER, ('bubbles 1', 0, 2.0), 0.55), (T_WATER + 0.1, pop, 0.5), (T_WATER + 1.0, ('water sounds 1', 0, 1.4), 0.3),
      (T_RAINCAM - 0.3, 'woosh 10', 0.35), (T_RAINCAM - 0.4, rainhiss, 0.35), (T_ACID, pop, 0.5), (T_BOIL, ('gas leak', 5.0, 2.2), 0.4),
      (T_BACK, 'woosh 1', 0.25), (T_ROCK + 0.05, ('punch soft thud 1', 0, 0.3), 0.45), (T_WAIT, ticks, 0.5), (T_WAIT, pop, 0.4),
      (T_DAY + 1.4, pop, 0.5), (T_DAY + 1.4, 'woosh 2', 0.3), (T_RISE, shimmer, 0.7), (T_WEST - 0.3, pop, 0.45),
      (T_LANDER - 0.1, 'woosh 11', 0.45), (T_TIMER, 'beep 1', 0.35), (T_TIMER + 1.0, 'beep 2', 0.25), (T_TIMER + 2.0, 'beep 2', 0.25), (32.9, pop, 0.45),
      (T_DEAD, ('feedback 1', 0, 0.6), 0.3), (T_DEAD + 0.05, ('metal clang 1', 0, 0.6), 0.5), (T_DEAD + 0.1, ('gas leak', 2.0, 1.0), 0.3),
      (T_ASK - 0.2, 'woosh 2', 0.4), (T_ASK, pop, 0.45)]
SCENE = Scene(background, THINGS, ACTORS, CAM, overlay=overlay, ambience=[('venus wind', 0, 0.3)], sfx_events=EV, name='venus', darkness=darkness, lights=lights)
SCENE.roll = roll

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/venus_fx.mp4"
    if out == 'check': SCENE.check(DUR); sys.exit()
    if out == 'sheet': contact_sheet(SCENE, DUR, '/tmp/venus_sheet.png', every=float(sys.argv[2]) if len(sys.argv) > 2 else 0.75, cols=8); sys.exit()
    if out.endswith('.png'): surf, c = SCENE.draw(float(sys.argv[2])); cv2.imwrite(out, finish_frame(surf)); sys.exit()
    only = None
    import os
    if os.environ.get('ONLY'): a_, b_ = os.environ['ONLY'].split(','); only = [(float(a_), float(b_))]     # ONLY=30.5,31.5 -> patch just that bit
    render(SCENE, DUR, out, force='--force' in sys.argv, only=only)
