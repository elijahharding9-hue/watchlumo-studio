"""Channel demo (~24 s), ONE continuous shot: can't sleep -> snacks idea -> sneak past mom's door -> creak -> fridge -> note.
Sound effects follow what Jake does (footsteps, tiptoes, scratching, creak, fridge) - no whooshes."""
import sys, math, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
import room25 as R, oneshot15 as O
from room25 import Cam, poly, box, glow, hx, INK, W, H, FPS
import bean as B
from polish import grade, bloom
from fx import outline_text
J = '/home/claude/watchlumo-studio/jobs/2026-12-21-demo-snack/'
WORDS = [w for w in json.load(open(J + 'words_raw.json')) if not w[0].startswith('[')]
END = 23.8
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

def kitchen(c, cam, t, fridge_open):
    Y = "#F2C94C"; Y2 = "#D9AE33"; KX0, KX1 = O.KX0, O.KX1
    poly(c, cam, [(KX0, 0, 5), (KX1, 0, 5), (KX1, 2.7, 5), (KX0, 2.7, 5)], hx(Y))
    poly(c, cam, [(KX0, 2.7, -3), (KX1, 2.7, -3), (KX1, 2.7, 5), (KX0, 2.7, 5)], hx("#F5EFE0"))
    poly(c, cam, [(KX1, 0, -3), (KX1, 0, 5), (KX1, 2.7, 5), (KX1, 2.7, -3)], hx(Y2))
    for i in range(int((KX1 - KX0) / 0.4) + 1):
        for j in range(20):
            x0 = KX0 + i * 0.4; z0 = -3 + j * 0.4
            col = hx("#2E8C9A") if (i + j) % 2 else hx("#F4F1EA")
            poly(c, cam, [(x0, 0, z0), (min(KX1, x0 + 0.4), 0, z0), (min(KX1, x0 + 0.4), 0, z0 + 0.4), (x0, 0, z0 + 0.4)], col, ol=False)
    # MOM'S door (back wall), light under it, sign
    poly(c, cam, [(2.75, 0, 4.99), (3.55, 0, 4.99), (3.55, 2.05, 4.99), (2.75, 2.05, 4.99)], hx("#B9774A"), lw=5)
    for a0, a1 in ((2.85, 3.45), ):
        poly(c, cam, [(a0, 1.15, 4.985), (a1, 1.15, 4.985), (a1, 1.85, 4.985), (a0, 1.85, 4.985)], hx("#A5683F"), lw=3)
        poly(c, cam, [(a0, 0.2, 4.985), (a1, 0.2, 4.985), (a1, 0.95, 4.985), (a0, 0.95, 4.985)], hx("#A5683F"), lw=3)
    poly(c, cam, [(2.75, 0.0, 4.98), (3.55, 0.0, 4.98), (3.55, 0.03, 4.98), (2.75, 0.03, 4.98)], hx("#FFE7A0"), ol=False)
    gl = cam.P((3.15, 0.02, 4.9)); glow(c, gl[0], gl[1], cam.f * 0.5 / max(0.3, 4.9 - cam.z), hx("#FFD27A"), 0.4)
    kn = cam.P((3.45, 1.0, 4.98)); c.arc(*kn, 8, 0, 6.3); c.set_source_rgb(*hx("#F2C14E")); c.fill()
    poly(c, cam, [(2.95, 1.92, 4.98), (3.35, 1.92, 4.98), (3.35, 2.02, 4.98), (2.95, 2.02, 4.98)], hx("#FFFFFF"), lw=3)
    p0 = cam.P((3.15, 1.97, 4.98)); sz = cam.f * 0.07 / max(0.3, 4.98 - cam.z)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(sz); e = c.text_extents("MOM"); c.move_to(p0[0] - e[2] / 2, p0[1] + e[3] / 2); c.set_source_rgb(*INK); c.show_text("MOM")
    # window above counters
    wx0, wx1 = 4.1, 5.2
    poly(c, cam, [(wx0, 1.3, 4.99), (wx1, 1.3, 4.99), (wx1, 2.2, 4.99), (wx0, 2.2, 4.99)], hx("#22357A"))
    p = cam.P((4.9, 2.0, 7)); c.arc(p[0], p[1], 5, 0, 6.3); c.set_source_rgb(1, 1, 0.9); c.fill()
    for a0, a1, b0, b1 in ((wx0 - 0.05, wx1 + 0.05, 2.2, 2.26), (wx0 - 0.05, wx1 + 0.05, 1.24, 1.3), (wx0 - 0.05, wx0, 1.3, 2.2), (wx1, wx1 + 0.05, 1.3, 2.2), (4.63, 4.67, 1.3, 2.2)):
        box(c, cam, a0, b0, 4.94, a1, b1, 5.0, "#F4F1EA", 3)
    poly(c, cam, [(wx0 - 0.1, 2.0, 4.93), (wx1 + 0.1, 2.0, 4.93), (wx1 + 0.1, 2.3, 4.93), (wx0 - 0.1, 2.3, 4.93)], hx("#E2554B"))
    poly(c, cam, [(3.8, 0.9, 4.985), (5.5, 0.9, 4.985), (5.5, 1.25, 4.985), (3.8, 1.25, 4.985)], hx("#FFFFFF"), lw=3)
    box(c, cam, 3.8, 0, 4.4, 5.5, 0.88, 5.0, "#45B5B0")
    box(c, cam, 3.75, 0.88, 4.35, 5.55, 0.94, 5.0, "#F4F1EA", 3)
    for i in range(3):
        x = 3.88 + i * 0.55; box(c, cam, x, 0.1, 4.38, x + 0.48, 0.78, 4.4, "#3A9F9A", 2)
        p = cam.P((x + 0.24, 0.7, 4.37)); c.rectangle(p[0] - 10, p[1] - 3, 20, 6); c.set_source_rgb(*INK); c.fill()
    box(c, cam, 3.95, 0.94, 4.6, 4.2, 1.2, 4.85, "#E8E8EE", 3)
    box(c, cam, 4.9, 0.94, 4.5, 5.3, 1.05, 4.9, "#9C6B3E", 3)
    # clock + fridge + lamp + table (same as before)
    p = cam.P((6.0, 2.15, 4.99)); r = cam.f * 0.18 / max(0.3, 4.99 - cam.z)
    c.arc(*p, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for a, L in ((t * 0.6, 0.7), (0.05, 0.5)):
        c.move_to(*p); c.line_to(p[0] + r * L * math.sin(a), p[1] - r * L * math.cos(a)); c.set_line_width(5); c.stroke()
    FX0, FX1, FZ0, FZ1 = 5.75, 6.65, 4.3, 5.0
    if fridge_open > 0:
        box(c, cam, FX0, 0, FZ0, FX1, 1.95, FZ1, "#9FD8E8")
        poly(c, cam, [(FX0 + 0.06, 0.08, FZ0), (FX1 - 0.06, 0.08, FZ0), (FX1 - 0.06, 1.88, FZ0), (FX0 + 0.06, 1.88, FZ0)], hx("#FFFDF0"), lw=4)
        for y in (0.55, 1.0, 1.45): box(c, cam, FX0 + 0.06, y, FZ0 - 0.01, FX1 - 0.06, y + 0.025, FZ0 + 0.02, "#C9E9F2", 2)
        poly(c, cam, [(6.0, 1.05, FZ0 - 0.012), (6.4, 1.05, FZ0 - 0.012), (6.4, 1.4, FZ0 - 0.012), (6.0, 1.4, FZ0 - 0.012)], hx("#FFF6A8"), lw=3)
        p0 = cam.P((6.2, 1.27, FZ0 - 0.012)); sz = cam.f * 0.06 / max(0.3, FZ0 - cam.z)
        c.select_font_face("Poppins", 0, 1); c.set_font_size(sz)
        for k, line in enumerate(("NICE TRY.", "- MOM")):
            e = c.text_extents(line); c.move_to(p0[0] - e[2] / 2, p0[1] + k * sz * 1.3 - sz * 0.2); c.set_source_rgb(*INK); c.show_text(line)
        q = cam.P((6.2, 1.0, FZ0 - 0.6)); glow(c, q[0], q[1], cam.f * 1.6 / max(0.3, FZ0 - 0.6 - cam.z), (1, 0.97, 0.85), 0.35 * fridge_open)
        a = math.radians(100 * fridge_open); ex, ez = FX1 - 0.9 * math.cos(a), FZ0 - 0.9 * math.sin(a)
        poly(c, cam, [(FX1, 0.02, FZ0), (ex, 0.02, ez), (ex, 1.93, ez), (FX1, 1.93, FZ0)], hx("#BFE6F1"), lw=6)
    else:
        box(c, cam, FX0, 0, FZ0, FX1, 1.95, FZ1, "#BFE6F1")
        box(c, cam, FX0 + 0.08, 0.9, FZ0 - 0.03, FX0 + 0.12, 1.5, FZ0, "#8A9AA6", 2)
    lp = cam.P((4.6, 2.2, 2.6)); top = cam.P((4.6, 2.7, 2.6)); c.move_to(*top); c.line_to(*lp); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    poly(c, cam, [(4.4, 2.1, 2.6), (4.8, 2.1, 2.6), (4.7, 2.3, 2.6), (4.5, 2.3, 2.6)], hx("#2E8C9A"), lw=4)
    glow(c, lp[0], lp[1] + 10, cam.f * 1.4 / max(0.3, 2.6 - cam.z), hx("#FFD27A"), 0.3)
    box(c, cam, 6.6, 0, 1.4, 7.25, 0.72, 2.8, "#C98B55"); box(c, cam, 6.5, 0.72, 1.3, 7.3, 0.78, 2.9, "#E0A46A", 4)

KEYS = [(0, 0.55, 1.3, 0.7, 1150), (5.9, 0.85, 1.38, 1.35, 1150), (7.3, 0.95, 1.35, 1.0, 1100), (8.8, 2.3, 1.3, 0.6, 1100),
        (11.7, 3.5, 1.3, 0.9, 1100), (12.3, 3.6, 1.34, 1.45, 1160), (14.2, 3.8, 1.3, 1.0, 1100), (16.2, 5.2, 1.3, 1.3, 1100),
        (17.6, 6.0, 1.25, 2.2, 1150), (19.4, 6.3, 1.25, 2.95, 1200), (20.8, 6.3, 1.25, 3.0, 1210), (22.2, 5.45, 1.36, 2.2, 1150), (END, 5.1, 1.33, 1.3, 1100)]
def camera(t):
    for (t0, *a), (t1, *b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)); return Cam(*[x + (y - x) * u for x, y in zip(a, b)])
    return Cam(*KEYS[-1][1:])

def lerp(a, b, u): return a + (b - a) * u
STEPS = []      # (time, kind) for the sound
def jake_at(t):
    if t < 2.4:     # can't sleep
        return 0.9, 3.2, dict(facing=0, exp='worried', look=(0, 0.3), tilt=3 * math.sin(t * 1.5), arms=((10, 10), (10, 10)), blink=(1.0 < t < 1.25))
    if t < 4.8:     # one thing on your mind: looks up thinking
        return 0.9, 3.2, dict(facing=0, exp='idle', look=(0.6, -1), tilt=-5, arms=((10, 10), (25, 95)))
    if t < 5.95:    # hmm... scratches head
        sc = 12 * math.sin(t * 22)
        return 0.9, 3.2, dict(facing=0, exp='worried', look=(0.7, -1), tilt=-7, arms=((10, 10), (165, -15 + sc * 0.7)))
    if t < 7.36:    # snacks! (mischievous)
        return 0.9, 3.2, dict(facing=0, exp='smug', look=(1, 0), tilt=6, arms=((20, 60), (20, 60)))
    sneak = lambda ph: dict(facing=1, walk=ph, arms=((50, 70), (50, 70)), lean=9, bob=-4 * abs(math.cos(ph)), exp='worried', look=(1, 0))
    if t < 8.4:     # sneak to the door
        u = (t - 7.36) / 1.04; return lerp(0.9, 2.1, u), lerp(3.2, 3.15, u), sneak(2 * math.pi * (t - 7.36) / 1.3)
    if t < 8.75:    # pushes the door
        r = ease((t - 8.4) / 0.25); return 2.1, 3.15, dict(facing=1, exp='worried', look=(1, 0), arms=((50, 70), (50 + 30 * r, 70 - 50 * r)), lean=6)
    if t < 11.86:   # tiptoe past mom's door (one step... two steps...)
        u = (t - 8.75) / 3.11; return lerp(2.1, 3.6, u), lerp(3.15, 3.45, u), sneak(2 * math.pi * (t - 8.75) / 1.25)
    if t < 13.1:    # CREAK - freeze
        ph = 2 * math.pi * (11.86 - 8.75) / 1.25
        return 3.6, 3.45, dict(sneak(ph), exp='shock', look=(-1, 0), lean=4, bob=0)
    if t < 14.3:    # don't wake up: looks at mom's door
        ph = 2 * math.pi * (11.86 - 8.75) / 1.25
        return 3.6, 3.45, dict(sneak(ph), exp='worried', look=(-0.6, -1), tilt=-5, bob=0)
    if t < 15.9:    # to the fridge
        u = (t - 14.3) / 1.6; ph = 2 * math.pi * (t - 14.3) / 0.9
        return lerp(3.6, 5.5, u), lerp(3.45, 3.6, u), dict(facing=1, walk=ph, arms=((6 + 9 * math.sin(ph - 0.35), 22), (6 - 9 * math.sin(ph - 0.35), 22)), bob=-8 * abs(math.cos(ph)), lean=4, exp='happy', look=(1, 0))
    if t < 16.8:    # opens it
        r = ease((t - 15.9) / 0.3); return 5.5, 3.6, dict(facing=1, exp='happy', look=(1, -0.3), arms=((8, 10), (8 + 75 * r, 15 + 25 * r)))
    if t < 21.3:    # empty... a note
        return 5.5, 3.6, dict(facing=1, exp='worried' if t > 17.3 else 'idle', look=(1, -0.3), tilt=6 * math.sin((t - 16.8) * 1.6), arms=((14, 30), (40, 40)), blink=(18.5 < t < 18.58))
    u = ease((t - 21.3) / 0.4)   # so... what would YOU do next? (turns to us)
    return 5.5, 3.6, dict(facing=0, exp='smug', look=(0, 0), tilt=6, arms=((20 + 40 * u, 100 * u), (20 + 40 * u, 100 * u)))

def bubble(c, x, y, k, t):
    if k <= 0: return
    s = 0.6 + 0.4 * min(1, k * 1.6)
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx, dy, r in ((-70, 120, 12), (-45, 80, 20)):
        c.arc(dx, dy, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.save(); c.scale(1.35, 1); c.arc(0, -30, 95, 0, 6.3); c.restore(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    # pizza slice + cookie
    c.move_to(-75, -75); c.line_to(-5, -60); c.line_to(-50, 20); c.close_path(); c.set_source_rgb(*hx("#F6C453")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.move_to(-78, -78); c.line_to(-2, -62); c.set_line_width(14); c.set_source_rgb(*hx("#C9853F")); c.stroke()
    for px, py in ((-45, -45), (-30, -20), (-50, -15)): c.arc(px, py, 8, 0, 6.3); c.set_source_rgb(*hx("#D9473F")); c.fill()
    c.arc(60, -30, 42, 0, 6.3); c.set_source_rgb(*hx("#D9A35E")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for px, py in ((45, -45), (72, -25), (55, -10), (78, -50)): c.arc(px, py, 6, 0, 6.3); c.set_source_rgb(*hx("#4A2B18")); c.fill()
    c.restore()

def captions(c, t):
    for i, (w, a, b) in enumerate(WORDS):
        nxt = WORDS[i + 1][1] if i + 1 < len(WORDS) else END
        if a <= t < min(nxt, b + 0.6):
            k = min(1, (t - a) / 0.08)
            outline_text(c, w.strip('"').strip('.').strip(','), W / 2, 1520 - 10 * (1 - k), 84, '#ffd23f' if w.lower().strip('.,"!?') in ('midnight', 'snacks', 'sneak', 'creeeak', 'fridge', 'empty', 'note', 'you') else '#ffffff', 10)
            return

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    cam = camera(t)
    door = ease((t - 8.45) / 0.35); fr = ease((t - 16.1) / 0.45)
    jx, jz, pose = jake_at(t)
    def draw_jake():
        feet = cam.P((jx, 0, jz)); sc = cam.f / max(0.3, jz - cam.z) * 1.25 / B.HEIGHT
        c.save(); c.translate(feet[0], feet[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.28); c.fill()
        B.draw(c, feet[0], feet[1], sc, **pose)
        if 5.9 < t < 7.4:
            hp = B.head_point(feet[0], feet[1], sc); bubble(c, hp[0] + 210 * sc / 0.9, hp[1] - 260 * sc / 0.9, (t - 5.9) / 0.25 if t < 7.2 else (7.4 - t) / 0.2, t)
    jake_side = jx < 2.4; cam_side = cam.x < 2.4; at_door = abs(jx - 2.4) < 0.35
    order = [lambda: R.room(c, cam, t, right=False), lambda: kitchen(c, cam, t, fr)]
    if not cam_side: order.reverse()
    for f_ in order: f_()
    if not at_door and jake_side != cam_side: draw_jake()
    O.shared_wall(c, cam, door)
    R.lights(c, cam, t)
    if at_door or jake_side == cam_side: draw_jake()
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.4)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    captions(c, t)
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    return bloom(grade(img, 1.08), 230, 0.18)

# ---------------- action sounds (synth, quiet, under the voice)
SR = 48000
def env(n, a=0.004, d=0.08):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, k):     # one-pole low-pass
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y
rng = np.random.default_rng(3)
def footstep(soft=1.0):
    n = int(0.12 * SR); x = lp(rng.standard_normal(n), 0.08) * env(n, 0.003, 0.03)
    th = np.sin(2 * np.pi * 70 * np.arange(n) / SR) * env(n, 0.002, 0.04) * 0.6
    return (x * 3 + th) * soft
def tiptoe():
    n = int(0.07 * SR); return lp(rng.standard_normal(n), 0.25) * env(n, 0.001, 0.012) * 1.2
def scratch(dur=1.1):
    n = int(dur * SR); t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 0.35) - lp(rng.standard_normal(n), 0.05)
    am = (0.5 + 0.5 * np.sin(2 * np.pi * 11 * t)) ** 2
    return x * am * np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.1) * 0.6
def creak(dur=0.75):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 150 + 70 * np.sin(2 * np.pi * 1.3 * t) + 30 * np.sin(2 * np.pi * 7 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR; saw = (ph / (2 * np.pi)) % 1 * 2 - 1
    pulses = (np.sin(2 * np.pi * 38 * t) > 0.6).astype(float)
    return lp(saw * (0.4 + 0.6 * pulses), 0.15) * np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.15) * 0.9
def fridge_open():
    n = int(1.2 * SR); t = np.arange(n) / SR
    seal = lp(rng.standard_normal(n), 0.3) * env(n, 0.002, 0.05) * 1.5
    hum = np.sin(2 * np.pi * 60 * t) * 0.15 + np.sin(2 * np.pi * 120 * t) * 0.08
    return seal + hum * np.minimum(1, t / 0.2) * np.minimum(1, (1.2 - t) / 0.3)
def door_soft():
    return creak(0.5) * 0.35
def bubble_pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (500 + 900 * t / 0.12) * t) * env(n, 0.002, 0.03) * 0.5
def put(buf, at, s, g):
    i = int(at * SR); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g

def sounds():
    buf = np.zeros(int((END + 1) * SR))
    put(buf, 4.85, scratch(1.05), 0.18)
    put(buf, 5.95, bubble_pop(), 0.15)
    for k in range(40):                                        # sneaking: tiptoes on each step
        tt = 7.36 + k * 0.65
        if tt < 8.4: put(buf, tt, tiptoe(), 0.22)
        tt2 = 8.75 + k * 0.625
        if tt2 < 11.8: put(buf, tt2, tiptoe(), 0.22)
    put(buf, 8.45, door_soft(), 0.25)
    put(buf, 11.86, creak(0.8), 0.35)
    for k in range(10):
        tt = 14.3 + k * 0.45
        if tt < 15.9: put(buf, tt, footstep(), 0.16)
    put(buf, 16.1, fridge_open(), 0.3)
    return buf[:int(END * SR)].astype(np.float32)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/Demo - Midnight Snack.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]))); sys.exit()
    from scipy.io import wavfile
    wavfile.write('/tmp/demo_fx.wav', SR, sounds())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', J + 'raw.mp3', '-af', 'apad', '-t', str(END), '-ar', '48000', '-ac', '1', '/tmp/demo_vo.wav'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/demo_vo.wav', '-i', '/tmp/demo_fx.wav', '-filter_complex',
                    '[0]loudnorm=I=-15:TP=-1.5,apad,atrim=0:%s[v]' % END + ';[1]volume=1.6[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89', '-ar', '48000', '/tmp/demo_mix.wav'])
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', '/tmp/demo_mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-af', 'apad', '-t', str(END), out], stdin=subprocess.PIPE)
    for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
