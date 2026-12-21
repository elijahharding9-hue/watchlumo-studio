"""stage.py - WatchLumo 2.5D engine v2.

What it fixes (owner feedback Dec 2026):
  * DEPTH: every solid object and character is registered; each frame they are sorted so whatever is really in
    front gets drawn in front (no more people walking 'on' the baggage belt or 'inside' shelves).
  * PATHS: characters walk routes planned with A* around solid objects (+ checked every frame).
  * CAMERA: a follow camera keeps the hero a set size on screen (never tiny, never cut off), with shot cues
    (push in on reactions, pull out for reveals) and spring smoothing.
  * CHECKS: every frame is tested before render: overlaps (actor/object, actor/actor), hero size, hero cut off,
    hero face covered by something in front. Render refuses to finish until the report is clean (unless forced).
  * SOUND: footsteps come from the walk cycle itself (a step every time a foot lands); objects/actions add
    their own events; ambience per scene. Real recordings from the FilmCow library (/home/claude/sfx48).
  * POSES: a small pose library (idle, walk, run, wave, point, reach, carry, phone, shock, cheer) and props
    held in the hands (they follow the hand every frame).
"""
import sys, math, heapq, subprocess
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
from room25 import Cam, poly, box, glow, hx, INK, W, H, FPS
import bean as B
from polish import grade, bloom
from fx import outline_text, react
from dogvid import label, ease, lerp

HUMAN_H = 1.25          # world height of a bean character (m)

# ------------------------------------------------------------------ helpers for outdoor scenes
def footfalls(actor, dur):
    """(time, x, z, side) of every footstep, from the walk cycle"""
    out = []; prev = None
    for k in range(int(dur * FPS)):
        t = k / FPS; x, z, _, moving = actor.pos(t); w = actor.pose_at(t).get('walk')
        if w is None or not moving: prev = None; continue
        ph = math.floor(w / math.pi)
        if prev is not None and ph != prev: out.append((t, x, z, ph % 2))
        prev = ph
    return out
def footprint_decals(actors, dur, col=(0.62, 0.68, 0.82)):
    cache = {a.name: footfalls(a, dur) for a in actors}
    def draw(c, cam, t, scene):
        for a in actors:
            for (tt, x, z, side) in cache[a.name]:
                if tt > t or z - cam.z < 0.3: continue
                age = t - tt; al = max(0.0, 0.55 - age * 0.04)
                if al <= 0: continue
                p = cam.P((x, 0.002, z + (0.06 if side else -0.06))); r = cam.f * 0.07 / (z - cam.z)
                c.save(); c.translate(*p); c.scale(r, r * 0.35); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*col, al); c.fill()
    return draw
def arc_pos(p0, p1, t0, t1, t, h=0.6):
    """thrown object: straight line + parabola height h, returns world point or None"""
    if not (t0 <= t <= t1): return None
    u = (t - t0) / (t1 - t0); return (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) + 4 * h * u * (1 - u), lerp(p0[2], p1[2], u))
def snowfall(wind_x, n=260, seed=4, spread=7.0, top=5.5, size=0.028):
    """wind_x(t) -> horizontal drift integral (m). Flakes live in a box around the camera, so it's endless."""
    rng = np.random.default_rng(seed); X = rng.uniform(-spread, spread, n); Y = rng.uniform(0, top, n); Z = rng.uniform(0.6, 9, n); V = rng.uniform(0.5, 1.0, n); P = rng.uniform(0, 6.3, n)
    def draw(c, cam, t):
        dx = wind_x(t)
        for i in range(n):
            z = cam.z + Z[i]; y = (Y[i] - V[i] * t) % top
            x = cam.x + ((X[i] + dx * (0.6 + 0.4 * V[i]) + 0.15 * math.sin(t * 2 + P[i]) + spread) % (2 * spread) - spread)
            p = cam.P((x, y, z)); r = max(1.6, cam.f * size / (z - cam.z))
            c.arc(*p, r, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.85 if Z[i] > 1.5 else 0.6); c.fill()
    return draw

# ------------------------------------------------------------------ lighting
def light_pass(c, cam, t, dark, lights, tint=(0.02, 0.03, 0.10)):
    """darken the frame, then cut light out of the dark and add a coloured glow.
    lights: ('point', sx, sy, r_px, col, k) | ('beam', (x0,y0), [(x,y)...polygon], col, k)"""
    m = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); mc = cairo.Context(m)
    mc.set_source_rgba(*tint, dark); mc.paint(); mc.set_operator(cairo.OPERATOR_DEST_OUT)
    for L in lights:
        if L[0] == 'point':
            _, x, y, r, col, k = L[:6]; g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, k); g.add_color_stop_rgba(1, 0, 0, 0, 0)
            mc.set_source(g); mc.arc(x, y, r, 0, 6.3); mc.fill()
        else:
            _, (x0, y0), polyg, col, k, ell = L; cx_ = sum(p[0] for p in ell) / len(ell); cy_ = sum(p[1] for p in ell) / len(ell)
            rx = (max(p[0] for p in ell) - min(p[0] for p in ell)) / 2; ry = max(4, (max(p[1] for p in ell) - min(p[1] for p in ell)) / 2)
            g = cairo.LinearGradient(x0, y0, cx_, cy_); g.add_color_stop_rgba(0, 0, 0, 0, k * 0.5); g.add_color_stop_rgba(1, 0, 0, 0, k * 0.15)
            mc.set_source(g); mc.move_to(x0, y0); [mc.line_to(*p) for p in polyg]; mc.close_path(); mc.fill()
            mc.save(); mc.translate(cx_, cy_); mc.scale(1, ry / rx); g = cairo.RadialGradient(0, 0, 0, 0, 0, rx * 1.15)
            g.add_color_stop_rgba(0, 0, 0, 0, k * 0.9); g.add_color_stop_rgba(1, 0, 0, 0, 0); mc.set_source(g); mc.arc(0, 0, rx * 1.15, 0, 6.3); mc.fill(); mc.restore()
    c.set_source_surface(m, 0, 0); c.paint()
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for L in lights:
        if L[0] == 'point':
            _, x, y, r, col, k = L[:6]; g = cairo.RadialGradient(x, y, 0, x, y, r * 0.8); g.add_color_stop_rgba(0, *col, 0.22 * k); g.add_color_stop_rgba(1, *col, 0)
            c.set_source(g); c.arc(x, y, r, 0, 6.3); c.fill()
            if len(L) > 6 and L[6]:                          # shiny-floor reflection streak under the light
                fx_, fy_ = L[6]; c.save(); c.translate(fx_, fy_); c.scale(r * 0.12, r * 0.6)
                g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, *col, 0.25 * k); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()
        else:
            _, (x0, y0), polyg, col, k, ell = L; cx_ = sum(p[0] for p in ell) / len(ell); cy_ = sum(p[1] for p in ell) / len(ell)
            g = cairo.LinearGradient(x0, y0, cx_, cy_); g.add_color_stop_rgba(0, *col, 0.30 * k); g.add_color_stop_rgba(1, *col, 0.04 * k)
            c.set_source(g); c.move_to(x0, y0); [c.line_to(*p) for p in polyg]; c.close_path(); c.fill()
    c.restore()

def point_light(cam, p, radius_m, col, k=1.0, reflect=False):
    q = cam.P(p); fl = cam.P((p[0], 0.0, p[2] - 0.6)) if reflect else None
    return ('point', q[0], q[1], cam.f * radius_m / max(0.3, p[2] - cam.z), col, k, fl)

def torch_beam(cam, hand_xy, target, spread=0.55, col=(1.0, 0.95, 0.75), k=1.0, n=14):
    """cone from the hand (screen) to an ellipse on the floor around world target (x,z)"""
    tx, tz = target; pts = [cam.P((tx + spread * math.cos(a), 0.0, tz + spread * 0.55 * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
    hull = cv2.convexHull(np.array([hand_xy] + pts, np.float32)).reshape(-1, 2)
    i0 = int(np.argmin([math.hypot(p[0] - hand_xy[0], p[1] - hand_xy[1]) for p in hull])); hull = np.roll(hull, -i0, axis=0)
    return ('beam', tuple(hull[0]), [tuple(p) for p in hull[1:]], col, k, pts)

# ------------------------------------------------------------------ scene objects
class Thing:
    """A solid (or not) object with a floor footprint (x0,z0)-(x1,z1) and height y0..y1. draw(c, cam, t)."""
    def __init__(s, name, x0, z0, x1, z1, draw, y0=0.0, y1=1.0, solid=True):
        s.name, s.x0, s.z0, s.x1, s.z1, s.y0, s.y1, s.draw_fn, s.solid = name, x0, z0, x1, z1, y0, y1, draw, solid
    move = None; owner = None; floor = False
    def aabb(s, t):
        if s.move: dx, dz = s.move(t); return s.x0 + dx, s.z0 + dz, s.x1 + dx, s.z1 + dz
        return s.x0, s.z0, s.x1, s.z1
    def draw(s, c, cam, t): s.draw_fn(c, cam, t)
    def screen_box(s, cam, t=0.0):
        if s.move:
            dx, dz = s.move(t); pts = [cam.P((x + dx, y, z + dz)) for x in (s.x0, s.x1) for y in (s.y0, s.y1) for z in (s.z0, s.z1) if z + dz - cam.z > 0.05]
            if not pts: return None
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]; return min(xs), min(ys), max(xs), max(ys)
        pts = [cam.P((x, y, z)) for x in (s.x0, s.x1) for y in (s.y0, s.y1) for z in (s.z0, s.z1) if z - cam.z > 0.05]
        if not pts: return None
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]; return min(xs), min(ys), max(xs), max(ys)

def box_thing(name, x0, y0, z0, x1, y1, z1, col, lw=4, solid=True, extra=None):
    def d(c, cam, t):
        box(c, cam, x0, y0, z0, x1, y1, z1, col, lw)
        if extra: extra(c, cam, t)
    return Thing(name, x0, z0, x1, z1, d, y0, y1, solid)

# ------------------------------------------------------------------ poses (return kwargs for bean.draw)
def pose(name, t=0.0, moving=False, speed=7.0, facing=0):
    w = t * speed
    P = {
        'idle':  dict(arms=((14, 20), (14, 20)), exp='idle', tilt=2 * math.sin(t * 1.3)),
        'walk':  dict(arms=((25 + 20 * math.sin(w), 35), (25 - 20 * math.sin(w), 35)), exp='idle', lean=4, walk=w),
        'run':   dict(arms=((40 + 45 * math.sin(w), 95), (40 - 45 * math.sin(w), 95)), exp='happy', lean=14, walk=w, bob=-8 * abs(math.sin(w))),
        'wave':  dict(arms=((14, 20), (150 + 18 * math.sin(t * 9), 25)), exp='happy'),
        'point': dict(arms=((14, 20), (95, 0)), exp='shock'),
        'reach': dict(arms=((14, 20), (160, 10)), exp='idle'),
        'carry': dict(arms=((60, 60), (60, 60)), exp='idle'),
        'phone': dict(arms=((14, 20), (40, 150)), exp='happy', tilt=-6),
        'shock': dict(arms=((130, 30), (130, 30)), exp='shock'),
        'cheer': dict(arms=((155 + 10 * math.sin(t * 8), 15), (155 - 10 * math.sin(t * 8), 15)), exp='happy', bob=-12 * abs(math.sin(t * 8))),
        'sit':   dict(arms=((14, 20), (40, 60)), exp='idle', legs_pose='sit'),
        'sneak': dict(arms=((60 + 10 * math.sin(w), 85), (60 - 10 * math.sin(w), 85)), exp='worried', lean=10, walk=w),
        'push':  dict(arms=((80, 10), (80, 10)), exp='idle', lean=10, walk=w),
        'crouch': dict(arms=((40, 50), (40, 50)), exp='worried', legs_pose='crouch', bob=115),
        'hide':  dict(arms=((40, 60), (40, 60)), exp='worried', legs_pose='crouch', bob=120, lean=8),
        'pickup': dict(arms=((14, 20), (35, -10)), exp='idle', legs_pose='crouch', bob=112, lean=14),
        'jump':  dict(arms=((150, 20), (150, 20)), exp='happy', legs_pose='tuck', bob=-30),
        'windup': dict(arms=((30, 30), (165, 70)), exp='smug', lean=-10),
        'throw': dict(arms=((30, 30), (95, 0)), exp='happy', lean=12),
        'relief': dict(arms=((14, 20), (14, 20)), exp='happy', tilt=-6),
        'float': dict(arms=((70 + 12 * math.sin(t * 1.7), 40), (70 - 12 * math.sin(t * 1.9), 40)), exp='happy', legs_pose='float', tilt=4 * math.sin(t * 1.1), pivot='center'),
        'glide': dict(arms=((175, 5), (175, 5)), exp='happy', legs_pose='float', pivot='center'),
    }
    p = dict(P[name]); p['facing'] = facing
    if moving and 'walk' not in p: p['walk'] = w
    return p

BLEND = 0.22
def blend(a, b, u):
    """smoothly mix two poses (arms, lean, tilt, bob); discrete fields switch half way"""
    u = ease(max(0.0, min(1.0, u))); out = dict(b if u >= 0.5 else a)
    A = a.get('arms', ((14, 20), (14, 20))); Bm = b.get('arms', ((14, 20), (14, 20)))
    out['arms'] = tuple(Bm[i] if isinstance(Bm[i][0], str) or isinstance(A[i][0], str) else tuple(lerp(A[i][j], Bm[i][j], u) for j in range(2)) for i in range(2))
    for k in ('lean', 'tilt', 'bob'): out[k] = lerp(a.get(k, 0.0), b.get(k, 0.0), u)
    if (a.get('legs_pose') == 'crouch') != (b.get('legs_pose') == 'crouch'):
        out['bob'] = lerp(a.get('bob', 0.0), b.get('bob', 0.0), u); out['legs_pose'] = 'crouch' if out['bob'] > 30 else None
    return out

# ------------------------------------------------------------------ actors
class Actor:
    """route: list of (t, x, z) keyframes (use plan() to build them around obstacles). poses: list of (t, name) or fn(t)->dict.
    props: list of (t0, t1, hand_index, draw_fn(c, x, y, sc))  -> prop drawn at that hand while t0<=t<t1."""
    def __init__(s, name, st, route, poses='walk', hero=False, speed=7.0, y=0.0, props=(), r=0.2, exp=None, look=None, step='floor', gain=0.4, scale=1.0):
        s.scale = scale
        s.name, s.st, s.route, s.poses, s.hero, s.speed, s.y, s.props, s.r, s.exp, s.look, s.step, s.gain = name, st, route, poses, hero, speed, y, list(props), r, exp, look, step, gain
        s.solid = True; s.light_from = None; s.ground = None; s.drawer = None; s.yoff = None
    def yat(s, t):
        x, z, _, _ = s.pos(t); g = s.ground(x, z, t) if s.ground else 0.0
        return g + (s.yoff(t) if s.yoff else s.y)
    def pos(s, t):
        R = s.route
        if t <= R[0][0]: return R[0][1], R[0][2], 0.0, False
        for (t0, x0, z0), (t1, x1, z1) in zip(R, R[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / max(1e-6, t1 - t0); dx = x1 - x0
                return x0 + (x1 - x0) * u, z0 + (z1 - z0) * u, dx, (abs(dx) + abs(z1 - z0)) > 1e-4
        return R[-1][1], R[-1][2], 0.0, False
    def aabb(s, t):
        x, z, _, _ = s.pos(t); return x - s.r, z - s.r * 0.6, x + s.r, z + s.r * 0.6
    def pose_at(s, t):
        x, z, dx, moving = s.pos(t)
        facing = 1 if dx > 0.01 else (-1 if dx < -0.01 else 0)
        if callable(s.poses): p = s.poses(t, moving, facing)
        elif isinstance(s.poses, str):
            name = 'walk' if (moving and s.poses == 'idle') else s.poses; p = pose(name, t, moving, s.speed, facing)
        else:
            idx = max([i for i, (t0, n) in enumerate(s.poses) if t >= t0] or [0]); t0, name = s.poses[idx]
            if moving and name == 'idle': name = 'walk'
            p = pose(name, t, moving, s.speed, facing)
            if idx > 0 and t - t0 < BLEND:
                pn = s.poses[idx - 1][1]; pn = 'walk' if pn == 'idle' and moving else pn
                p = blend(pose(pn, t, moving, s.speed, facing), p, (t - t0) / BLEND)
        if s.exp: p['exp'] = s.exp(t) if callable(s.exp) else s.exp
        if s.look: p['look'] = s.look(t) if callable(s.look) else s.look
        return p
    def draw(s, c, cam, t):
        x, z, _, _ = s.pos(t)
        if z - cam.z < 0.35: return
        y = s.yat(t); gy = s.ground(x, z, t) if s.ground else 0.0
        feet = cam.P((x, y, z)); sc = cam.f / max(0.3, z - cam.z) * HUMAN_H / B.HEIGHT * s.scale
        g = cam.P((x, gy, z))
        if not getattr(s, 'noshadow', False): c.save(); c.translate(g[0], g[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.25); c.fill()
        p = s.pose_at(t); reach = p.pop('reach', None); rw = p.pop('reach_w', 1.0); rot = p.pop('rot', 0.0); pivot = p.pop('pivot', 'feet')
        if s.drawer:                                                # custom character (dog, cat...)
            s.drawer(c, feet, sc, t, p); s._sc = sc; s._feet = feet; s._hands = [None, None]
            fx = p.get('facing', 0) or 0; s._head = (feet[0] + fx * 70 * sc * 1.4, feet[1] - (190 + p.get('hop', 0)) * sc * 1.1)
            for (t0, t1, hi, fn) in s.props:
                if t0 <= t < t1 and hi == 'head': fn(c, s._head[0], s._head[1], sc, 0.0)
            return
        if s.light_from and s.light_from(t):                       # long shadow away from a torch / lamp
            lx, lz = s.light_from(t); dx, dz = x - lx, z - lz; L = math.hypot(dx, dz)
            if 0.2 < L < 4.5:
                k = (4.5 - L) / 4.5; tip = cam.P((x + dx / L * 1.6 * k, 0, z + dz / L * 1.6 * k)); a_ = cam.P((x - 0.15, 0, z)); b_ = cam.P((x + 0.15, 0, z))
                c.move_to(*a_); c.line_to(*tip); c.line_to(*b_); c.close_path(); c.set_source_rgba(0, 0, 0.05, 0.35 * k); c.fill()
        if reach:
            arms = list(p.get('arms', ((14, 20), (14, 20))))
            if rw < 0.999:                                           # where would the hands be without reaching?
                tmp = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None); B.draw(cairo.Context(tmp), feet[0], feet[1], sc, st=s.st, **p); nat = list(B.HAND)
            for i, wp in reach.items():
                q = cam.P(wp)
                if rw < 0.999 and nat[i]: q = (lerp(nat[i][0], q[0], ease(rw)), lerp(nat[i][1], q[1], ease(rw)))
                arms[i] = ('ik', q[0], q[1])
            p['arms'] = tuple(arms)
        if rot:
            c.save(); c.translate(*feet)
            if pivot == 'center': c.translate(0, -B.HEIGHT * sc * 0.5); c.rotate(rot); c.translate(0, B.HEIGHT * sc * 0.5)
            else: c.rotate(rot)
            B.draw(c, 0, 0, sc, st=s.st, **p); hp = c.user_to_device(*B.head_point(0, 0, sc, p.get('bob', 0.0))); c.restore()
        else:
            B.draw(c, feet[0], feet[1], sc, st=s.st, **p); hp = B.head_point(feet[0], feet[1], sc, p.get('bob', 0.0))
        s._hands = list(B.HAND); s._head = hp; s._sc = sc; s._feet = feet
        for (t0, t1, hi, fn) in s.props:
            if not (t0 <= t < t1): continue
            if hi == 'head': fn(c, s._head[0], s._head[1], sc, p.get('rot', 0.0))
            elif s._hands[hi]: fn(c, s._hands[hi][0], s._hands[hi][1], sc)
    def head_at(s, cam, t):
        """real head centre on screen (sitting, lying, falling all handled) - used by the face check"""
        x, z, _, _ = s.pos(t)
        if z - cam.z < 0.35: return None
        p = s.pose_at(t); feet = cam.P((x, s.yat(t), z)); sc = cam.f / max(0.3, z - cam.z) * HUMAN_H / B.HEIGHT * s.scale
        if s.drawer:
            fx = p.get('facing', 0) or 0; return (feet[0] + fx * 70 * sc * 1.4, feet[1] - (190 + p.get('hop', 0)) * sc * 1.1)
        hx_, hy_ = B.head_point(0, 0, sc, p.get('bob', 0.0)); r = p.get('rot', 0.0)
        if p.get('pivot') == 'center':
            cy = -B.HEIGHT * sc * 0.5; hy_ -= cy
            return (feet[0] + hx_ * math.cos(r) - hy_ * math.sin(r), feet[1] + cy + hx_ * math.sin(r) + hy_ * math.cos(r))
        return (feet[0] + hx_ * math.cos(r) - hy_ * math.sin(r), feet[1] + hx_ * math.sin(r) + hy_ * math.cos(r))
    def body_box(s, cam, t):
        """tight box around what is really drawn (for overlap checks)"""
        hd = s.head_at(cam, t)
        if hd is None: return None
        x, z, _, _ = s.pos(t); f = cam.P((x, s.yat(t), z)); sc = cam.f / max(0.3, z - cam.z) * s.scale
        if s.drawer: w = 0.62 * sc; return (min(f[0], hd[0]) - w / 2, hd[1] - 0.22 * sc, max(f[0], hd[0]) + w / 2, f[1])
        R = 100 * sc * HUMAN_H / B.HEIGHT; xs = [f[0], hd[0]]; ys = [f[1], hd[1]]
        return (min(xs) - R * 1.2, min(ys) - R * 1.1, max(xs) + R * 1.2, max(ys) + 4)
    def screen_box(s, cam, t):
        x, z, _, _ = s.pos(t)
        if z - cam.z < 0.35: return None
        sc = cam.f / (z - cam.z); f = cam.P((x, s.yat(t), z)); h = HUMAN_H * sc * s.scale * (0.62 if s.drawer else 1.0); w = 0.55 * sc * s.scale
        if s.drawer: return f[0] - w / 2, f[1] - h, f[0] + w / 2, f[1]
        p = s.pose_at(t); r = p.get('rot', 0.0)
        if not r: return f[0] - w / 2, f[1] - h, f[0] + w / 2, f[1]
        py = -h / 2 if p.get('pivot') == 'center' else 0.0                      # rotate the box with the body
        pts = []
        for (dx, dy) in ((-w / 2, 0), (w / 2, 0), (-w / 2, -h), (w / 2, -h)):
            dy2 = dy - py; pts.append((f[0] + dx * math.cos(r) - dy2 * math.sin(r), f[1] + py + dx * math.sin(r) + dy2 * math.cos(r)))
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]; return min(xs), min(ys), max(xs), max(ys)

# ------------------------------------------------------------------ depth sort
def in_front(a, b, cam, t):
    """True if a must be drawn after b (a is nearer the camera)."""
    ax0, az0, ax1, az1 = a.aabb(t); bx0, bz0, bx1, bz1 = b.aabb(t)
    ov = ax0 < bx1 and bx0 < ax1 and az0 < bz1 and bz0 < az1
    if ov and getattr(b, 'floor', False) and isinstance(a, Actor): return True
    if ov and getattr(a, 'floor', False) and isinstance(b, Actor): return False
    if az1 <= bz0 + 1e-6: return True
    if bz1 <= az0 + 1e-6: return False
    if ax1 <= bx0 + 1e-6: return cam.x < bx0      # a left of b: a is nearer if camera is left of b's edge
    if bx1 <= ax0 + 1e-6: return not (cam.x < ax0)
    return (az0 + az1) < (bz0 + bz1)               # overlapping footprints: nearer centre in front

def depth_order(items, cam, t):
    n = len(items); after = [[] for _ in range(n)]; indeg = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if in_front(items[i], items[j], cam, t): after[j].append(i); indeg[i] += 1
            else: after[i].append(j); indeg[j] += 1
    far = sorted(range(n), key=lambda k: -(items[k].aabb(t)[1] + items[k].aabb(t)[3]))
    ready = [k for k in far if indeg[k] == 0]; out = []
    while ready:
        k = ready.pop(0); out.append(items[k])
        for j in after[k]:
            indeg[j] -= 1
            if indeg[j] == 0: ready.append(j)
    if len(out) < n: out += [items[k] for k in far if items[k] not in out]
    return out

# ------------------------------------------------------------------ A* planning on a floor grid
def plan(things, start, goal, t0, speed=1.1, r=0.25, bounds=(-7, -2, 7, 9), cell=0.1, waypoints=()):
    """Route from start (x,z) to goal (x,z) [through optional waypoints] avoiding solid things -> [(t,x,z), ...]"""
    bx0, bz0, bx1, bz1 = bounds; nx, nz = int((bx1 - bx0) / cell) + 1, int((bz1 - bz0) / cell) + 1
    block = np.zeros((nx, nz), bool)
    for th in things:
        if not th.solid: continue
        x0, z0, x1, z1 = th.aabb(0)
        i0, i1 = int((x0 - r - bx0) / cell), int((x1 + r - bx0) / cell) + 1; j0, j1 = int((z0 - r - bz0) / cell), int((z1 + r - bz0) / cell) + 1
        block[max(0, i0):max(0, min(nx, i1)), max(0, j0):max(0, min(nz, j1))] = True
    def astar(a, b):
        A = (int(round((a[0] - bx0) / cell)), int(round((a[1] - bz0) / cell))); Bc = (int(round((b[0] - bx0) / cell)), int(round((b[1] - bz0) / cell)))
        block[A] = block[Bc] = False
        openq = [(0, A)]; g = {A: 0}; came = {}
        while openq:
            _, cur = heapq.heappop(openq)
            if cur == Bc: break
            for dx, dz, cst in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
                nb = (cur[0] + dx, cur[1] + dz)
                if not (0 <= nb[0] < nx and 0 <= nb[1] < nz) or block[nb]: continue
                ng = g[cur] + cst
                if ng < g.get(nb, 1e9):
                    g[nb] = ng; came[nb] = cur; heapq.heappush(openq, (ng + math.hypot(nb[0] - Bc[0], nb[1] - Bc[1]), nb))
        if Bc not in came and Bc != A: raise ValueError("no path %s -> %s" % (a, b))
        path = [Bc]
        while path[-1] != A: path.append(came[path[-1]])
        pts = [(bx0 + p[0] * cell, bz0 + p[1] * cell) for p in reversed(path)]
        # string-pull: drop points while the straight line stays clear
        out = [pts[0]]; i = 0
        while i < len(pts) - 1:
            j = len(pts) - 1
            while j > i + 1:
                ok = True
                for u in np.linspace(0, 1, 20):
                    x = pts[i][0] + (pts[j][0] - pts[i][0]) * u; z = pts[i][1] + (pts[j][1] - pts[i][1]) * u
                    if block[int(round((x - bx0) / cell)), int(round((z - bz0) / cell))]: ok = False; break
                if ok: break
                j -= 1
            out.append(pts[j]); i = j
        return out
    seq = [start] + list(waypoints) + [goal]; pts = [start]
    for a, b in zip(seq, seq[1:]): pts += astar(a, b)[1:]
    route = [(t0, pts[0][0], pts[0][1])]; tt = t0
    for a, b in zip(pts, pts[1:]):
        tt += math.hypot(b[0] - a[0], b[1] - a[1]) / speed; route.append((tt, b[0], b[1]))
    return route

def hold(route, t):
    """extend a route by standing still until t"""
    return route + [(t, route[-1][1], route[-1][2])] if t > route[-1][0] else route

# ------------------------------------------------------------------ follow camera
class FollowCam:
    """Keeps actor `hero` at screen height frac*H, at screen x position sx (0..1).
    cues: list of (t, dict(frac=, sx=, eye=, f=)) -> framing changes; spring smoothing (critically damped)."""
    def __init__(s, hero, frac=0.30, sx=0.5, eye=1.3, f=1100, cues=(), stiff=4.0, look_y=0.62):
        s.hero, s.frac, s.sx, s.eye, s.f, s.cues, s.k, s.look_y = hero, frac, sx, eye, f, sorted(cues, key=lambda q: q[0]), stiff, look_y
        s._cache = {}
    def target(s, t):
        fr, sx, eye = s.frac, s.sx, s.eye; at = None
        for (tc, d) in s.cues:
            if t >= tc: fr, sx, eye, at = d.get('frac', fr), d.get('sx', sx), d.get('eye', eye), d.get('at')
        x, z, _, _ = s.hero.pos(t)
        gy = s.hero.ground(x, z, t) if (s.hero.ground and not at) else 0.0
        if callable(at): at = at(t)                                   # follow a moving thing (a thrown hat, a ball...)
        if at: x, z = at[0], at[1]; gy = at[2] if len(at) > 2 else 0.0
        d = s.f * HUMAN_H / (fr * H)                              # distance that gives that screen height
        cx = x - (sx - 0.5) * W * d / s.f
        withs = [d_ for (tc, d_) in s.cues if t >= tc][-1:] if s.cues else []
        others = withs[0].get('with', []) if withs else []
        if others:                                                   # two-shot: fit hero + others with a margin
            xs = [x] + [o.pos(t)[0] for o in others]; zs = [z] + [o.pos(t)[1] for o in others]
            span = max(xs) - min(xs) + 1.0; zmin = min(zs)
            dz = max(d, span * s.f / W * 1.05)
            cx = (max(xs) + min(xs)) / 2; d = dz + (z - zmin); z = zmin + 0 * z
            return np.array([cx, eye + gy, zmin - dz])
        cy = eye + gy
        return np.array([cx, cy, z - d])
    def looking_away(s, t):
        """True while a cue deliberately points the camera somewhere else ('at'), plus the time it takes to come back"""
        at_on = None
        for (tc, d) in s.cues:
            if t >= tc: at_on = d.get('at')
        if at_on: return True
        prev = [tc for (tc, d) in s.cues if t >= tc]
        if not prev: return False
        last = max(prev); before = [d for (tc, d) in s.cues if tc < last]
        return bool(before and before[-1].get('at')) and t - last < 0.7
    def __call__(s, t):
        n = int(round(t * FPS))
        if 0 not in s._cache: s._cache[0] = (s.target(0), np.zeros(3))
        m = max(k for k in s._cache if k <= n) if n not in s._cache else n
        while m < n:
            p, v = s._cache[m]; dt = 1 / FPS; tgt = s.target((m + 1) / FPS); k = s.k
            for (tc, d_) in s.cues:
                if (m + 1) / FPS >= tc: k = d_.get('k', s.k)
            a = k * k * (tgt - p) - 2 * k * v; v = v + a * dt; p = p + v * dt
            m += 1; s._cache[m] = (p, v)
        p = s._cache[n][0]; return Cam(p[0], p[1], p[2], s.f)

# ------------------------------------------------------------------ helpers for outdoor scenes
def footfalls(actor, dur):
    """(time, x, z, side) of every footstep, from the walk cycle"""
    out = []; prev = None
    for k in range(int(dur * FPS)):
        t = k / FPS; x, z, _, moving = actor.pos(t); w = actor.pose_at(t).get('walk')
        if w is None or not moving: prev = None; continue
        ph = math.floor(w / math.pi)
        if prev is not None and ph != prev: out.append((t, x, z, ph % 2))
        prev = ph
    return out
def footprint_decals(actors, dur, col=(0.62, 0.68, 0.82)):
    cache = {a.name: footfalls(a, dur) for a in actors}
    def draw(c, cam, t, scene):
        for a in actors:
            for (tt, x, z, side) in cache[a.name]:
                if tt > t or z - cam.z < 0.3: continue
                age = t - tt; al = max(0.0, 0.55 - age * 0.04)
                if al <= 0: continue
                p = cam.P((x, 0.002, z + (0.06 if side else -0.06))); r = cam.f * 0.07 / (z - cam.z)
                c.save(); c.translate(*p); c.scale(r, r * 0.35); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(*col, al); c.fill()
    return draw
def arc_pos(p0, p1, t0, t1, t, h=0.6):
    """thrown object: straight line + parabola height h, returns world point or None"""
    if not (t0 <= t <= t1): return None
    u = (t - t0) / (t1 - t0); return (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) + 4 * h * u * (1 - u), lerp(p0[2], p1[2], u))
def snowfall(wind_x, n=260, seed=4, spread=7.0, top=5.5, size=0.028):
    """wind_x(t) -> horizontal drift integral (m). Flakes live in a box around the camera, so it's endless."""
    rng = np.random.default_rng(seed); X = rng.uniform(-spread, spread, n); Y = rng.uniform(0, top, n); Z = rng.uniform(0.6, 9, n); V = rng.uniform(0.5, 1.0, n); P = rng.uniform(0, 6.3, n)
    def draw(c, cam, t):
        dx = wind_x(t)
        for i in range(n):
            z = cam.z + Z[i]; y = (Y[i] - V[i] * t) % top
            x = cam.x + ((X[i] + dx * (0.6 + 0.4 * V[i]) + 0.15 * math.sin(t * 2 + P[i]) + spread) % (2 * spread) - spread)
            p = cam.P((x, y, z)); r = max(1.6, cam.f * size / (z - cam.z))
            c.arc(*p, r, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.85 if Z[i] > 1.5 else 0.6); c.fill()
    return draw

# ------------------------------------------------------------------ lighting
def light_pass(c, cam, t, dark, lights, tint=(0.02, 0.03, 0.10)):
    """darken the frame, then cut light out of the dark and add a coloured glow.
    lights: ('point', sx, sy, r_px, col, k) | ('beam', (x0,y0), [(x,y)...polygon], col, k)"""
    m = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); mc = cairo.Context(m)
    mc.set_source_rgba(*tint, dark); mc.paint(); mc.set_operator(cairo.OPERATOR_DEST_OUT)
    for L in lights:
        if L[0] == 'point':
            _, x, y, r, col, k = L[:6]; g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, k); g.add_color_stop_rgba(1, 0, 0, 0, 0)
            mc.set_source(g); mc.arc(x, y, r, 0, 6.3); mc.fill()
        else:
            _, (x0, y0), polyg, col, k, ell = L; cx_ = sum(p[0] for p in ell) / len(ell); cy_ = sum(p[1] for p in ell) / len(ell)
            rx = (max(p[0] for p in ell) - min(p[0] for p in ell)) / 2; ry = max(4, (max(p[1] for p in ell) - min(p[1] for p in ell)) / 2)
            g = cairo.LinearGradient(x0, y0, cx_, cy_); g.add_color_stop_rgba(0, 0, 0, 0, k * 0.5); g.add_color_stop_rgba(1, 0, 0, 0, k * 0.15)
            mc.set_source(g); mc.move_to(x0, y0); [mc.line_to(*p) for p in polyg]; mc.close_path(); mc.fill()
            mc.save(); mc.translate(cx_, cy_); mc.scale(1, ry / rx); g = cairo.RadialGradient(0, 0, 0, 0, 0, rx * 1.15)
            g.add_color_stop_rgba(0, 0, 0, 0, k * 0.9); g.add_color_stop_rgba(1, 0, 0, 0, 0); mc.set_source(g); mc.arc(0, 0, rx * 1.15, 0, 6.3); mc.fill(); mc.restore()
    c.set_source_surface(m, 0, 0); c.paint()
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for L in lights:
        if L[0] == 'point':
            _, x, y, r, col, k = L[:6]; g = cairo.RadialGradient(x, y, 0, x, y, r * 0.8); g.add_color_stop_rgba(0, *col, 0.22 * k); g.add_color_stop_rgba(1, *col, 0)
            c.set_source(g); c.arc(x, y, r, 0, 6.3); c.fill()
            if len(L) > 6 and L[6]:                          # shiny-floor reflection streak under the light
                fx_, fy_ = L[6]; c.save(); c.translate(fx_, fy_); c.scale(r * 0.12, r * 0.6)
                g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, *col, 0.25 * k); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(0, 0, 1, 0, 6.3); c.fill(); c.restore()
        else:
            _, (x0, y0), polyg, col, k, ell = L; cx_ = sum(p[0] for p in ell) / len(ell); cy_ = sum(p[1] for p in ell) / len(ell)
            g = cairo.LinearGradient(x0, y0, cx_, cy_); g.add_color_stop_rgba(0, *col, 0.30 * k); g.add_color_stop_rgba(1, *col, 0.04 * k)
            c.set_source(g); c.move_to(x0, y0); [c.line_to(*p) for p in polyg]; c.close_path(); c.fill()
    c.restore()

def point_light(cam, p, radius_m, col, k=1.0, reflect=False):
    q = cam.P(p); fl = cam.P((p[0], 0.0, p[2] - 0.6)) if reflect else None
    return ('point', q[0], q[1], cam.f * radius_m / max(0.3, p[2] - cam.z), col, k, fl)

def torch_beam(cam, hand_xy, target, spread=0.55, col=(1.0, 0.95, 0.75), k=1.0, n=14):
    """cone from the hand (screen) to an ellipse on the floor around world target (x,z)"""
    tx, tz = target; pts = [cam.P((tx + spread * math.cos(a), 0.0, tz + spread * 0.55 * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
    hull = cv2.convexHull(np.array([hand_xy] + pts, np.float32)).reshape(-1, 2)
    i0 = int(np.argmin([math.hypot(p[0] - hand_xy[0], p[1] - hand_xy[1]) for p in hull])); hull = np.roll(hull, -i0, axis=0)
    return ('beam', tuple(hull[0]), [tuple(p) for p in hull[1:]], col, k, pts)

# ------------------------------------------------------------------ scene
class Scene:
    def __init__(s, background, things, actors, cam, overlay=None, foreground=None, ambience=(), sfx_events=(), name='scene', darkness=0.0, lights=None):
        s.darkness, s.lights = darkness, lights; s.must_see = []; s.allow_overlap = []; s.decals = None; s.weather = None; s.roll = None
        s.background, s.things, s.actors, s.cam, s.overlay, s.foreground = background, things, actors, cam, overlay, foreground
        s.ambience, s.sfx_events, s.name = list(ambience), list(sfx_events), name
    def draw(s, t):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf); cam = s.cam(t)
        s.background(c, cam, t)
        if s.decals: s.decals(c, cam, t, s)
        order = depth_order(s.things + s.actors, cam, t)
        for it in order:
            if isinstance(it, Actor): it.draw(c, cam, t)
            else: it.draw(c, cam, t)
        if s.weather: s.weather(c, cam, t)
        if s.foreground: s.foreground(c, cam, t)
        s._order = order; s._cam = cam
        dk = s.darkness(t) if callable(s.darkness) else s.darkness
        if dk > 0.01: light_pass(c, cam, t, dk, s.lights(c, cam, t, s) if s.lights else [])
        if s.overlay: s.overlay(c, cam, t, s)
        r = s.roll(t) if s.roll else 0.0
        if abs(r) > 1e-4:
            out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); oc = cairo.Context(out)
            oc.translate(W / 2, H / 2); oc.rotate(r); k = 1.0 + abs(math.sin(r)) * 1.9; oc.scale(k, k); oc.translate(-W / 2, -H / 2)
            oc.set_source_surface(surf, 0, 0); oc.paint(); return out, oc
        return surf, c

    # ---------------- automatic checks
    def check(s, dur, step=1 / 15, hero_min=0.18, margin=30, top_safe=320, verbose=True):
        problems = []
        for k in range(int(dur / step) + 1):
            t = k * step; cam = s.cam(t)
            for a in s.actors:
                ax = a.aabb(t)
                for th in s.things:
                    if not th.solid or th.owner is a or th.floor: continue
                    bx = th.aabb(t)
                    if ax[0] < bx[2] and bx[0] < ax[2] and ax[1] < bx[3] and bx[1] < ax[3]:
                        problems.append((t, 'WALKS THROUGH', a.name, th.name))
                for b in s.actors:
                    if b is a or b.name < a.name: continue
                    bx = b.aabb(t)
                    if ax[0] < bx[2] and bx[0] < ax[2] and ax[1] < bx[3] and bx[1] < ax[3]:
                        problems.append((t, 'BUMPS INTO', a.name, b.name))
            away = getattr(s.cam, 'looking_away', lambda t: False)(t)
            for a in s.actors:
                if not a.hero or away: continue
                sb = a.screen_box(cam, t)
                if sb is None: problems.append((t, 'HERO BEHIND CAMERA', a.name, '')); continue
                hgt = max(sb[3] - sb[1], (sb[2] - sb[0]) * (0.9 if a.pose_at(t).get('rot') else 0)) / H
                if hgt < hero_min: problems.append((t, 'HERO TOO SMALL', a.name, '%.0f%%' % (hgt * 100)))
                rr = s.roll(t) if s.roll else 0.0; kz = 1.0 + abs(math.sin(rr)) * 1.9
                if kz > 1.0: sb = tuple(W / 2 + (v - W / 2) * kz if i % 2 == 0 else H / 2 + (v - H / 2) * kz for i, v in enumerate(sb))
                if sb[0] < margin or sb[2] > W - margin or sb[3] > H - margin: problems.append((t, 'HERO CUT OFF', a.name, ''))
                if sb[1] < top_safe: problems.append((t, 'HERO UNDER THE TOP LABEL', a.name, ''))
            # faces + pile-ups for EVERY character (the hero and the cast)
            order = depth_order(s.things + s.actors, cam, t)
            for a in s.actors:
                if not getattr(a, 'important', True): continue                 # crowd extras may pass behind each other
                hd = a.head_at(cam, t)
                if hd is None or not (0 < hd[0] < W and 0 < hd[1] < H): continue
                i = order.index(a); hx_, hy_ = hd
                for it in order[i + 1:]:
                    if getattr(it, 'see_through', False) or it is a: continue
                    if isinstance(it, Actor) and abs(it.pos(t)[1] - a.pos(t)[1]) > 1.2 and not a.hero: continue
                    bb = it.body_box(cam, t) if isinstance(it, Actor) else it.screen_box(cam, t)
                    if bb and bb[0] < hx_ < bb[2] and bb[1] < hy_ < bb[3]:
                        if any(t0 <= t <= t1 and w is it for (t0, t1, w) in getattr(s, 'wipes', [])): continue
                        if not a.hero and any(t0 <= t <= t1 and (c_ is it or c_ is a) for (t0, t1, c_) in s.allow_overlap): continue   # contact beat (hero's face: never)
                        problems.append((t, 'FACE COVERED', a.name, getattr(it, 'name', '?')))
                ab = a.body_box(cam, t)
                for b in s.actors:
                    if b is a or not ab or b.name < a.name or abs(b.pos(t)[1] - a.pos(t)[1]) > 1.2 or not getattr(b, 'important', True): continue
                    bb = b.body_box(cam, t)
                    if not bb: continue
                    ix = max(0, min(ab[2], bb[2]) - max(ab[0], bb[0])); iy = max(0, min(ab[3], bb[3]) - max(ab[1], bb[1]))
                    small = min((ab[2] - ab[0]) * (ab[3] - ab[1]), (bb[2] - bb[0]) * (bb[3] - bb[1]))
                    if ix * iy > 0.3 * small and not any(t0 <= t <= t1 and (c_ is b or c_ is a) for (t0, t1, c_) in s.allow_overlap):
                        problems.append((t, 'PILED ON (overlap >30%)', a.name, b.name))
        for (t0, t1, a) in s.must_see:
            for k in range(int(t0 / step), int(t1 / step) + 1):
                t = k * step; cam = s.cam(t); sb = a.screen_box(cam, t)
                if sb is None or sb[2] < 0 or sb[0] > W or (sb[0] < 0 or sb[2] > W): problems.append((t, 'SHOULD BE ON SCREEN', a.name, ''))
        # merge into ranges
        merged = {}
        for (t, kind, a, b) in problems:
            key = (kind, a, b if not b.endswith('%') else ''); merged.setdefault(key, []).append(t)
        rep = []
        for k, v in merged.items():                       # report each continuous stretch separately
            v = sorted(v); a0 = prev = v[0]
            for x in v[1:] + [None]:
                if x is None or x - prev > step * 1.5:
                    rep.append('%-26s %-10s %-14s %5.2fs-%5.2fs' % (k[0], k[1], k[2], a0, prev)); a0 = x
                if x is not None: prev = x
        if verbose: print('CHECK %s: %s' % (s.name, 'CLEAN' if not rep else '%d problem(s)' % len(rep))); [print('  ' + r) for r in rep]
        return rep

    # ---------------- automatic sound
    def sound_events(s, dur):
        ev = list(s.sfx_events)
        for a in s.actors:
            if a.y > 0.05 or a.drawer or a.step is None: continue
            prev = None
            for k in range(int(dur * FPS)):
                t = k / FPS; _, _, _, moving = a.pos(t)
                p = a.pose_at(t); w = p.get('walk')
                if w is None or not moving: prev = None; continue
                ph = math.floor(w / math.pi)
                if prev is not None and ph != prev:
                    tt = k / FPS
                    ev.append((tt, a.step(tt) if callable(a.step) else a.step, a.gain * (1.0 if a.hero else 0.45)))
                prev = ph
        return sorted(ev, key=lambda e: e[0])

# ------------------------------------------------------------------ audio
from scipy.io import wavfile
SR = 48000; LIB = "/home/claude/sfx48/"
_cache = {}
def snd(name, a=0.0, d=None):
    if name not in _cache:
        sr, x = wavfile.read(LIB + name + ".wav"); x = x.astype(np.float32); x /= max(1e-6, np.abs(x).max()); _cache[name] = x
    x = _cache[name]; i = int(a * SR); j = len(x) if d is None else min(len(x), i + int(d * SR)); y = x[i:j].copy()
    f = min(len(y) // 4, int(0.02 * SR))
    if f > 0: y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return y
FOOT = [23.93, 24.47, 24.99, 25.55, 26.17, 26.72, 33.74, 34.47, 35.1, 35.72, 36.33, 37.03]
_fi = [0]
def step_sound(kind):
    _fi[0] += 1
    if kind == 'snow': return snd("footstep dirt %d" % (3 + _fi[0] % 2), 0, 0.4)
    if kind == 'creak':
        import santavid as SV
        st = step_sound('floor'); cr = SV.stair_creak().astype(np.float32)[:int(0.5 * SR)]; n = max(len(st), len(cr))
        out = np.zeros(n, np.float32); out[:len(st)] += st; out[:len(cr)] += cr * 0.8; return out
    if kind == 'heavy':                                   # bigger person: same foley pitched down + a touch longer
        x = snd("walking foley", FOOT[_fi[0] % len(FOOT)] - 0.05, 0.32); n = int(len(x) / 0.78)
        return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
    return snd("walking foley", FOOT[_fi[0] % len(FOOT)] - 0.05, 0.32)

def mix(scene, dur, path):
    buf = np.zeros(int((dur + 1) * SR), np.float32)
    def put(at, s, g):
        i = max(0, int(at * SR)); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g
    for (name, a, g) in scene.ambience: put(0, snd(name, a, dur), g)
    for ev in scene.sound_events(dur):
        t, what, g = ev[:3]
        if what in ('floor', 'snow', 'heavy', 'creak'): put(t - 0.04, step_sound(what), g)
        elif callable(what): put(t, what(), g)
        else: put(t, snd(what) if isinstance(what, str) else snd(*what), g)
    buf = buf[:int(dur * SR)]; buf /= max(1.0, np.abs(buf).max() / 0.89)
    wavfile.write(path, SR, buf)

# ------------------------------------------------------------------ render
def finish_frame(surf):
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    return bloom(grade(img, 1.08), 232, 0.18)

_RSCENE = [None]
def _render_seg(args):
    i, f0, f1, path = args; scene = _RSCENE[0]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-g', str(FPS), path], stdin=subprocess.PIPE)
    for k in range(f0, f1):
        surf, c = scene.draw(k / FPS); p.stdin.write(finish_frame(surf).tobytes())
    p.stdin.close(); p.wait(); return i

def render(scene, dur, out, force=False, jobs=None, only=None, seg=2.0):
    """Renders in 2 s segments on every CPU core at once, cached in /tmp/segs/<scene name>/.
    only=[(t0, t1), ...] re-renders just the segments touching those times (a quick fix) and reuses the rest."""
    import os, multiprocessing as mp
    rep = scene.check(dur)
    if rep and not force: raise SystemExit('fix the check report first (or force=True)')
    mix(scene, dur, '/tmp/stage_fx.wav')
    d = '/tmp/segs/' + ''.join(ch if ch.isalnum() else '_' for ch in scene.name); os.makedirs(d, exist_ok=True)
    nf = int(dur * FPS); sf = int(seg * FPS); n = (nf + sf - 1) // sf
    paths = [os.path.join(d, 'seg_%03d.mp4' % i) for i in range(n)]
    if only is None: todo = list(range(n))
    else:
        todo = [i for i in range(n) if not os.path.exists(paths[i]) or any(t0 < (i + 1) * seg and t1 > i * seg for (t0, t1) in only)]
    jobs = jobs or os.cpu_count() or 2
    work = [(i, i * sf, min(nf, (i + 1) * sf), paths[i]) for i in todo]; _RSCENE[0] = scene     # inherited by the forked workers (no pickling)
    print('rendering %d of %d segments on %d cores' % (len(work), n, jobs))
    with mp.get_context('fork').Pool(jobs) as pool:
        for i in pool.imap_unordered(_render_seg, work): pass
    with open(os.path.join(d, 'list.txt'), 'w') as f: f.writelines("file '%s'\n" % q for q in paths)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(d, 'list.txt'), '-i', '/tmp/stage_fx.wav',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', str(dur), out], check=True)
    print('ok', out)

def contact_sheet(scene, dur, path, every=0.5, cols=6, w=180):
    ts = list(np.arange(0, dur, every)); rows = (len(ts) + cols - 1) // cols; hh = int(w * H / W)
    sheet = np.zeros((rows * (hh + 22), cols * w, 3), np.uint8)
    for k, t in enumerate(ts):
        surf, c = scene.draw(t); im = cv2.resize(finish_frame(surf), (w, hh), interpolation=cv2.INTER_AREA)
        r, q = divmod(k, cols); sheet[r * (hh + 22):r * (hh + 22) + hh, q * w:(q + 1) * w] = im
        cv2.putText(sheet, '%.1fs' % t, (q * w + 4, r * (hh + 22) + hh + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.imwrite(path, sheet)
