"""15 s, ONE continuous shot: bedroom -> through the door -> kitchen -> empty fridge. Dollhouse cutaway, camera never cuts."""
import sys, math, subprocess
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
import room25 as R
from room25 import Cam, poly, box, glow, hx, INK, W, H, FPS
import bean as B
from polish import grade, bloom
from fx import outline_text
from bro import whoosh, pop, ding, place, SR, write_wav
DUR = 15.0
KX0, KX1 = 2.45, 7.3          # kitchen x range
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

def kitchen(c, cam, t, fridge_open):
    Y = "#F2C94C"; Y2 = "#D9AE33"
    poly(c, cam, [(KX0, 0, 5), (KX1, 0, 5), (KX1, 2.7, 5), (KX0, 2.7, 5)], hx(Y))
    poly(c, cam, [(KX0, 2.7, -3), (KX1, 2.7, -3), (KX1, 2.7, 5), (KX0, 2.7, 5)], hx("#F5EFE0"))
    poly(c, cam, [(KX1, 0, -3), (KX1, 0, 5), (KX1, 2.7, 5), (KX1, 2.7, -3)], hx(Y2))
    # checker floor
    for i in range(int((KX1 - KX0) / 0.4) + 1):
        for j in range(20):
            x0 = KX0 + i * 0.4; z0 = -3 + j * 0.4
            col = hx("#2E8C9A") if (i + j) % 2 else hx("#F4F1EA")
            poly(c, cam, [(x0, 0, z0), (min(KX1, x0 + 0.4), 0, z0), (min(KX1, x0 + 0.4), 0, z0 + 0.4), (x0, 0, z0 + 0.4)], col, ol=False)
    # back window (night) + checked curtain
    wx0, wx1 = 3.4, 4.6
    poly(c, cam, [(wx0, 1.3, 4.99), (wx1, 1.3, 4.99), (wx1, 2.2, 4.99), (wx0, 2.2, 4.99)], hx("#22357A"))
    p = cam.P((4.25, 2.0, 7)); c.arc(p[0], p[1], 5, 0, 6.3); c.set_source_rgb(1, 1, 0.9); c.fill()
    for a0, a1, b0, b1 in ((wx0 - 0.05, wx1 + 0.05, 2.2, 2.26), (wx0 - 0.05, wx1 + 0.05, 1.24, 1.3), (wx0 - 0.05, wx0, 1.3, 2.2), (wx1, wx1 + 0.05, 1.3, 2.2), (3.98, 4.02, 1.3, 2.2)):
        box(c, cam, a0, b0, 4.94, a1, b1, 5.0, "#F4F1EA", 3)
    poly(c, cam, [(wx0 - 0.1, 2.0, 4.93), (wx1 + 0.1, 2.0, 4.93), (wx1 + 0.1, 2.3, 4.93), (wx0 - 0.1, 2.3, 4.93)], hx("#E2554B"))
    # tiles splashback
    poly(c, cam, [(2.6, 0.9, 4.985), (5.5, 0.9, 4.985), (5.5, 1.25, 4.985), (2.6, 1.25, 4.985)], hx("#FFFFFF"), lw=3)
    # counters + cabinets (teal) along the back wall
    box(c, cam, 2.6, 0, 4.4, 5.5, 0.88, 5.0, "#45B5B0")
    box(c, cam, 2.55, 0.88, 4.35, 5.55, 0.94, 5.0, "#F4F1EA", 3)
    for i in range(5):
        x = 2.7 + i * 0.57; box(c, cam, x, 0.1, 4.38, x + 0.5, 0.78, 4.4, "#3A9F9A", 2)
        p = cam.P((x + 0.25, 0.7, 4.37)); c.rectangle(p[0] - 10, p[1] - 3, 20, 6); c.set_source_rgb(*INK); c.fill()
    box(c, cam, 2.8, 1.5, 4.7, 3.3, 2.2, 5.0, "#45B5B0", 3); box(c, cam, 4.7, 1.5, 4.7, 5.4, 2.2, 5.0, "#45B5B0", 3)
    box(c, cam, 3.0, 0.94, 4.6, 3.25, 1.2, 4.85, "#E8E8EE", 3)                        # kettle
    box(c, cam, 4.8, 0.94, 4.5, 5.2, 1.05, 4.9, "#9C6B3E", 3)                         # bread board
    # wall clock + magnets poster
    p = cam.P((6.0, 2.15, 4.99)); r = cam.f * 0.18 / max(0.3, 4.99 - cam.z)
    c.arc(*p, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for a, L in ((t * 0.6, 0.7), (t * 0.05 + 2, 0.5)):
        c.move_to(*p); c.line_to(p[0] + r * L * math.sin(a), p[1] - r * L * math.cos(a)); c.set_line_width(5); c.stroke()
    # fridge (right of counters)
    FX0, FX1, FZ0, FZ1 = 5.75, 6.65, 4.3, 5.0
    if fridge_open > 0:
        box(c, cam, FX0, 0, FZ0, FX1, 1.95, FZ1, "#9FD8E8")
        # glowing inside
        poly(c, cam, [(FX0 + 0.06, 0.08, FZ0), (FX1 - 0.06, 0.08, FZ0), (FX1 - 0.06, 1.88, FZ0), (FX0 + 0.06, 1.88, FZ0)], hx("#FFFDF0"), lw=4)
        for y in (0.55, 1.0, 1.45):
            box(c, cam, FX0 + 0.06, y, FZ0 - 0.01, FX1 - 0.06, y + 0.025, FZ0 + 0.02, "#C9E9F2", 2)
        # the note
        poly(c, cam, [(6.02, 1.05, FZ0 - 0.012), (6.38, 1.05, FZ0 - 0.012), (6.38, 1.38, FZ0 - 0.012), (6.02, 1.38, FZ0 - 0.012)], hx("#FFF6A8"), lw=3)
        p0 = cam.P((6.2, 1.25, FZ0 - 0.012)); sz = cam.f * 0.045 / max(0.3, FZ0 - cam.z)
        c.select_font_face("Poppins", 0, 1); c.set_font_size(sz)
        for k, line in enumerate(("NO SNACKS", "TILL MONDAY", "- MOM x")):
            e = c.text_extents(line); c.move_to(p0[0] - e[2] / 2, p0[1] + k * sz * 1.15 - sz * 0.3); c.set_source_rgb(*INK); c.show_text(line)
        q = cam.P((6.2, 1.0, FZ0 - 0.6)); glow(c, q[0], q[1], cam.f * 1.6 / max(0.3, FZ0 - 0.6 - cam.z), (1, 0.97, 0.85), 0.35 * fridge_open)
        # door swung open towards the camera (hinge at the right edge)
        a = math.radians(100 * fridge_open); hx_, hz_ = FX1, FZ0
        ex, ez = hx_ - 0.9 * math.cos(a), hz_ - 0.9 * math.sin(a)
        poly(c, cam, [(hx_, 0.02, hz_), (ex, 0.02, ez), (ex, 1.93, ez), (hx_, 1.93, hz_)], hx("#BFE6F1"), lw=6)
    else:
        box(c, cam, FX0, 0, FZ0, FX1, 1.95, FZ1, "#BFE6F1")
        box(c, cam, FX0 + 0.08, 0.9, FZ0 - 0.03, FX0 + 0.12, 1.5, FZ0, "#8A9AA6", 2)
        poly(c, cam, [(5.95, 1.25, FZ0 - 0.005), (6.4, 1.25, FZ0 - 0.005), (6.4, 1.55, FZ0 - 0.005), (5.95, 1.55, FZ0 - 0.005)], hx("#FF8FA3"), lw=3)
    # pendant lamp + table
    lp = cam.P((4.6, 2.2, 2.6)); top = cam.P((4.6, 2.7, 2.6)); c.move_to(*top); c.line_to(*lp); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    poly(c, cam, [(4.4, 2.1, 2.6), (4.8, 2.1, 2.6), (4.7, 2.3, 2.6), (4.5, 2.3, 2.6)], hx("#2E8C9A"), lw=4)
    glow(c, lp[0], lp[1] + 10, cam.f * 1.4 / max(0.3, 2.6 - cam.z), hx("#FFD27A"), 0.35)
    box(c, cam, 6.6, 0, 1.4, 7.25, 0.72, 2.8, "#C98B55")
    box(c, cam, 6.5, 0.72, 1.3, 7.3, 0.78, 2.9, "#E0A46A", 4)
    box(c, cam, 6.75, 0.78, 2.0, 6.95, 0.98, 2.2, "#E2554B", 3)

def shared_wall(c, cam, door_open):
    col = "#3E5C9A" if cam.x < 2.4 else "#E8C24A"
    box(c, cam, 2.35, 0, 1.0, 2.45, 2.7, 2.6, col, 5)
    box(c, cam, 2.35, 0, 3.5, 2.45, 2.7, 5.0, col, 5)
    box(c, cam, 2.35, 2.05, 2.6, 2.45, 2.7, 3.5, col, 5)
    box(c, cam, 2.35, 2.05, 2.56, 2.46, 2.12, 3.54, "#F4F1EA", 3)
    # door panel hinged at z=3.5, swings into the kitchen
    a = math.radians(95 * door_open); ex, ez = 2.45 + 0.9 * math.sin(a), 3.5 - 0.9 * math.cos(a)
    poly(c, cam, [(2.42, 0.01, 3.5), (ex, 0.01, ez), (ex, 2.04, ez), (2.42, 2.04, 3.5)], hx("#C88B55"), lw=5)
    kn = cam.P((2.42 + (ex - 2.42) * 0.88, 1.0, 3.5 + (ez - 3.5) * 0.88)); c.arc(*kn, 8, 0, 6.3); c.set_source_rgb(*hx("#F2C14E")); c.fill()

KEYS = [(0, -0.2, 1.25, -0.6, 1100), (1.2, 0.0, 1.25, -0.4, 1100), (4.2, 1.8, 1.25, -0.1, 1100), (7.6, 4.9, 1.3, 0.3, 1100),
        (9.2, 5.3, 1.35, 1.3, 1150), (10.9, 6.35, 1.22, 2.9, 1200), (12.1, 5.45, 1.36, 2.15, 1150), (12.5, 5.47, 1.36, 2.3, 1260),
        (15.0, 4.7, 1.3, 0.4, 1050)]
def camera(t):
    for (t0, *a), (t1, *b) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)); return Cam(*[x + (y - x) * u for x, y in zip(a, b)])
    return Cam(*KEYS[-1][1:])

def jake_at(t):
    """position + pose over time."""
    ph = 2 * math.pi * t / 1.0
    walkpose = lambda f: dict(facing=f, walk=ph, arms=((6 + 9 * math.sin(ph - 0.35), 22), (6 - 9 * math.sin(ph - 0.35), 22)), bob=-8 * abs(math.cos(ph)), lean=4 * f)
    if t < 1.1:
        return -0.5, 2.8, dict(facing=0, exp='happy', arms=((10, 10), (150 + 15 * math.sin(t * 9), 30)), tilt=3)
    if t < 4.0:
        u = (t - 1.1) / 2.9; return -0.5 + 2.6 * u, 2.8 + 0.25 * u, dict(walkpose(1), exp='idle', look=(1, 0))
    if t < 4.6:     # reaches for the door
        r = ease((t - 4.0) / 0.3); return 2.1, 3.05, dict(facing=1, exp='idle', look=(1, -0.2), arms=((8, 10), (8 + 70 * r, 10 + 20 * r)))
    if t < 7.6:
        u = (t - 4.6) / 3.0; return 2.1 + 3.4 * u, 3.05 + 0.55 * u, dict(walkpose(1), exp='happy' if t > 6.5 else 'idle', look=(1, 0))
    if t < 8.3:
        r = ease((t - 7.6) / 0.3); return 5.5, 3.6, dict(facing=1, exp='happy', look=(1, -0.3), arms=((8, 10), (8 + 75 * r, 15 + 25 * r)))
    if t < 9.3:
        return 5.5, 3.6, dict(facing=1, exp='idle', look=(1, -0.4), tilt=-6, arms=((8, 10), (20, 30)))
    if t < 11.6:
        return 5.5, 3.6, dict(facing=1, exp='worried', look=(1, -0.2), tilt=8 * math.sin((t - 9.3) * 2), arms=((14, 30), (14, 30)), blink=(10.0 < t < 10.07))
    if t < 12.4:
        u = min(1, (t - 11.6) / 0.2)
        return 5.5, 3.6, dict(facing=0, exp='worried', look=(0, 0), arms=((14, 30), (14, 30)))
    if t < 13.4:
        u = min(1, (t - 12.4) / 0.18)
        return 5.5, 3.6, dict(facing=0, exp='shock', arms=((20 + 115 * u, 30 * u), (20 + 115 * u, 30 * u)), squash=1 + 0.06 * math.sin(min(1, (t - 12.4) / 0.3) * math.pi))
    u = ease((t - 13.4) / 0.4)
    return 5.5, 3.6, dict(facing=0, exp='smug', look=(1, 0), tilt=6, arms=((20 + 40 * u, 100 * u), (20 + 40 * u, 100 * u)))

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    cam = camera(t)
    door = ease((t - 4.15) / 0.45); fr = ease((t - 7.85) / 0.45)
    jx, jz, pose = jake_at(t)
    def draw_jake():
        feet = cam.P((jx, 0, jz)); sc = cam.f / max(0.3, jz - cam.z) * 1.25 / B.HEIGHT
        c.save(); c.translate(feet[0], feet[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0.05, 0.28); c.fill()
        B.draw(c, feet[0], feet[1], sc, **pose)
    jake_side = jx < 2.4; cam_side = cam.x < 2.4; at_door = abs(jx - 2.4) < 0.35
    # far room first, then the near one, then the shared wall (it hides whatever is behind it)
    order = [lambda: R.room(c, cam, t, right=False), lambda: kitchen(c, cam, t, fr)]
    if not cam_side: order.reverse()
    for f_ in order: f_()
    if not at_door and jake_side != cam_side: draw_jake()
    shared_wall(c, cam, door)
    R.lights(c, cam, t)
    if at_door or jake_side == cam_side: draw_jake()
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.4)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if 12.4 < t < 13.6: outline_text(c, "WAIT...", W / 2, 300, 110, "#ffd23f", 10)
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    return bloom(grade(img, 1.08), 230, 0.18)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/One Shot 15s Example.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]))); sys.exit()
    fx = np.zeros(int((DUR + 1) * SR))
    for k in range(40):                                   # soft footsteps while walking
        tt = 1.1 + k * 0.5
        if tt < 4.0 or 4.6 < tt < 7.6: place(fx, tt, pop() * 0.25, 0.08)
    place(fx, 4.2, whoosh(0.4), 0.12); place(fx, 7.9, ding(1318, 0.8), 0.18); place(fx, 12.4, pop(), 0.3); place(fx, 12.42, whoosh(0.3), 0.12)
    write_wav('/tmp/os_fx.wav', fx[:int(DUR * SR)])
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', '/tmp/os_fx.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
