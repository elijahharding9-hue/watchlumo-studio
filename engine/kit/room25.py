"""2.5D room sample (burglar-video look): a detailed room built as 3D boxes, drawn flat with cairo
(thick ink outlines, flat shaded faces), so the camera can push/pan with real perspective + parallax.
Jake is the 2D kit kid, placed and scaled by perspective. Fast: plain cairo, no 3D renderer."""
import sys, math, subprocess
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, numpy as np, cv2
from bro import person, STYLES, H_, ease
from polish import grade, bloom
from fx import outline_text

W, H, FPS = 1080, 1920, 30
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
INK = (0.09, 0.08, 0.14)
ME = dict(STYLES["A  Bold cartoon"])

def hx(h, k=1.0):
    h = h.lstrip('#'); return tuple(min(1, int(h[i:i + 2], 16) / 255 * k) for i in (0, 2, 4))

class Cam:
    def __init__(s, x, y, z, f): s.x, s.y, s.z, s.f = x, y, z, f
    def P(s, p):
        d = max(0.05, p[2] - s.z); return (W / 2 + s.f * (p[0] - s.x) / d, H * 0.45 - s.f * (p[1] - s.y) / d)
    def depth(s, p): return p[2] - s.z

def poly(c, cam, pts, col, ol=True, lw=5, a=1.0):
    q = [cam.P(p) for p in pts]
    c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path()
    c.set_source_rgba(*col, a)
    if ol:
        c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(lw); c.set_line_join(1); c.stroke()
    else: c.fill()

def box(c, cam, x0, y0, z0, x1, y1, z1, col, lw=5):
    """Axis box; draws the faces that face the camera (front, top/bottom, left/right)."""
    base = hx(col) if isinstance(col, str) else col
    top = tuple(min(1, v * 1.18 + 0.03) for v in base); side = tuple(v * 0.78 for v in base); bot = tuple(v * 0.6 for v in base)
    faces = []
    if cam.y > y1: faces.append(([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], top))
    if cam.y < y0: faces.append(([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], bot))
    if cam.x < x0: faces.append(([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], side))
    if cam.x > x1: faces.append(([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side))
    faces.append(([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], base))
    for pts, cl in faces: poly(c, cam, pts, cl, lw=lw)

def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 6.3); c.fill()

# ---------------- the room (metres; floor y=0, back wall z=5, room x -2.4..2.4, ceiling 2.7)
RX, RZ, RH = 2.4, 5.0, 2.7
WALL = "#3E5C9A"; WALL2 = "#344F86"; FLOOR = "#8A5A3C"; CEIL = "#2F4677"

def room(c, cam, t, right=True, left=True):
    # shells
    poly(c, cam, [(-RX, 0, RZ), (RX, 0, RZ), (RX, RH, RZ), (-RX, RH, RZ)], hx(WALL))
    poly(c, cam, [(-RX, RH, -3), (RX, RH, -3), (RX, RH, RZ), (-RX, RH, RZ)], hx(CEIL))
    if left: poly(c, cam, [(-RX, 0, -3), (-RX, 0, RZ), (-RX, RH, RZ), (-RX, RH, -3)], hx(WALL2))
    if right: poly(c, cam, [(RX, 0, -3), (RX, 0, RZ), (RX, RH, RZ), (RX, RH, -3)], hx(WALL2))
    poly(c, cam, [(-RX, 0, -3), (RX, 0, -3), (RX, 0, RZ), (-RX, 0, RZ)], hx(FLOOR))
    # floor planks
    c.set_line_width(2.5); c.set_source_rgba(*hx("#5E3B26"), 0.7)
    for i in range(-12, 13):
        x = i * 0.2; a = cam.P((x, 0, -3)); b = cam.P((x, 0, RZ)); c.move_to(*a); c.line_to(*b)
    for k in range(0, 40):
        z = -3 + k * 0.6 + (0.3 if k % 2 else 0)
        for i in range(-12, 12, 2):
            x = i * 0.2 + (0.2 if k % 2 else 0); a = cam.P((x, 0, z)); b = cam.P((x + 0.2, 0, z)); c.move_to(*a); c.line_to(*b)
    c.stroke()
    # fairy lights along the back wall
    pts = [cam.P((-2.3 + i * 0.115, 2.45 - 0.08 * math.sin(i * 0.6) ** 2, RZ - 0.02)) for i in range(41)]
    c.move_to(*pts[0]); [c.line_to(*v) for v in pts[1:]]; c.set_source_rgba(*INK, 0.7); c.set_line_width(2); c.stroke()
    bc = [hx("#FFD36B"), hx("#FF7A8A"), hx("#7AD7FF"), hx("#9BFF8A")]
    for i, p in enumerate(pts[::2]):
        tw = 0.6 + 0.4 * math.sin(t * 3 + i)
        glow(c, p[0], p[1], 22, bc[i % 4], 0.45 * tw); c.arc(p[0], p[1], 5, 0, 6.3); c.set_source_rgb(*bc[i % 4]); c.fill()
    # skirting
    box(c, cam, -RX, 0, RZ - 0.04, RX, 0.12, RZ, "#E9E4D8", 3)
    # window on back wall: night sky + moon + town lights
    wx0, wx1, wy0, wy1 = -0.85, 0.85, 1.0, 2.15
    sky = [cam.P((wx0, wy0, RZ)), cam.P((wx1, wy0, RZ)), cam.P((wx1, wy1, RZ)), cam.P((wx0, wy1, RZ))]
    g = cairo.LinearGradient(0, sky[2][1], 0, sky[0][1]); g.add_color_stop_rgb(0, *hx("#0E1640")); g.add_color_stop_rgb(1, *hx("#2B4FA0"))
    c.move_to(*sky[0]); [c.line_to(*v) for v in sky[1:]]; c.close_path(); c.set_source(g); c.fill()
    c.save(); c.move_to(*sky[0]); [c.line_to(*v) for v in sky[1:]]; c.close_path(); c.clip()
    mx, my = cam.P((0.45, 1.9, RZ + 3)); mr = cam.f * 0.16 / (RZ + 3 - cam.z)
    glow(c, mx, my, mr * 3.2, (0.8, 0.88, 1), 0.35); c.arc(mx, my, mr, 0, 6.3); c.set_source_rgb(*hx("#F4F1DE")); c.fill()
    for (sx, sy) in ((-0.6, 2.0), (-0.3, 1.85), (0.1, 2.05), (-0.7, 1.7), (0.7, 1.6)):
        p = cam.P((sx, sy, RZ + 1)); c.arc(p[0], p[1], 3, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    for i in range(7):                                  # rooftops outside
        x = -1.2 + i * 0.4; h = 1.2 + 0.25 * ((i * 37) % 5) / 5
        poly(c, cam, [(x, 0.5, RZ + 2), (x + 0.38, 0.5, RZ + 2), (x + 0.38, h, RZ + 2), (x, h, RZ + 2)], hx("#1B2350"), ol=False)
        if i % 2 == 0:
            q = cam.P((x + 0.15, h - 0.25, RZ + 2)); c.rectangle(q[0], q[1], 9, 12); c.set_source_rgb(*hx("#FFD36B")); c.fill()
    c.restore()
    for (a0, a1, b0, b1) in ((wx0 - 0.07, wx1 + 0.07, wy1, wy1 + 0.07), (wx0 - 0.07, wx1 + 0.07, wy0 - 0.07, wy0), (wx0 - 0.07, wx0, wy0, wy1),
                             (wx1, wx1 + 0.07, wy0, wy1), (-0.02, 0.02, wy0, wy1), (wx0, wx1, 1.6, 1.64)):
        box(c, cam, a0, b0, RZ - 0.06, a1, b1, RZ, "#ECE6D6", 3)
    box(c, cam, wx0 - 0.15, wy0 - 0.1, RZ - 0.22, wx1 + 0.15, wy0 - 0.04, RZ, "#ECE6D6", 3)        # sill
    # curtains
    for s_ in (-1, 1):
        x0 = s_ * 1.05 - 0.28; pts = []
        for i in range(9):
            pts.append((x0 + i * 0.07, 2.35, RZ - 0.25 + 0.05 * (i % 2)))
        top = [cam.P(p) for p in pts]; bottom = [cam.P((p[0] + 0.04 * s_, 0.7, p[2])) for p in pts]
        c.move_to(*top[0]); [c.line_to(*v) for v in top[1:]]; [c.line_to(*v) for v in reversed(bottom)]; c.close_path()
        c.set_source_rgb(*hx("#C9733A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        for i in range(1, 8, 2):
            a = top[i]; b = bottom[i]; c.move_to(*a); c.line_to(*b); c.set_source_rgba(*hx("#8E4A22"), 0.8); c.set_line_width(5); c.stroke()
    box(c, cam, -1.45, 2.34, RZ - 0.28, 1.45, 2.38, RZ - 0.22, "#4A3426", 2)
    # moonbeam on the floor
    beam = [(wx0, 0.005, RZ - 0.3), (wx1, 0.005, RZ - 0.3), (wx1 + 0.4, 0.005, RZ - 2.4), (wx0 + 0.2, 0.005, RZ - 2.4)]
    poly(c, cam, beam, (0.75, 0.85, 1.0), ol=False, a=0.16)
    # posters + frame + shelf with books on the left wall
    def wallpoly(z0, z1, y0, y1, col, x=-RX + 0.01):
        poly(c, cam, [(x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0)], hx(col), lw=4)
    wallpoly(2.3, 3.2, 1.25, 2.1, "#1B1F45"); p = cam.P((-RX + 0.01, 1.7, 2.75)); glow(c, p[0], p[1], 40, hx("#F29C38"), 0.9)
    wallpoly(3.5, 4.3, 1.4, 1.95, "#E8D9B5"); wallpoly(3.6, 4.2, 1.48, 1.87, "#6BA4C8")
    box(c, cam, -RX, 1.0, 1.2, -RX + 0.28, 1.04, 2.0, "#6B4A33", 3)
    cols = ["#D9534F", "#5BC0DE", "#F0AD4E", "#5CB85C", "#8E6CC8", "#E8E2D0"]
    for i in range(9):
        z = 1.25 + i * 0.075; h = 0.2 + 0.05 * ((i * 7) % 3)
        box(c, cam, -RX + 0.03, 1.04, z, -RX + 0.22, 1.04 + h, z + 0.06, cols[i % 6], 2)
    # right wall: door
    if right:
        poly(c, cam, [(RX - 0.01, 0, 2.6), (RX - 0.01, 0, 3.5), (RX - 0.01, 2.05, 3.5), (RX - 0.01, 2.05, 2.6)], hx("#C88B55"), lw=5)
        p = cam.P((RX - 0.02, 1.0, 3.35)); c.arc(p[0], p[1], 9, 0, 6.3); c.set_source_rgb(*hx("#F2C14E")); c.fill()
    # bed (left, against back wall)
    box(c, cam, -2.35, 0, 4.92, -1.0, 1.05, 5.0, "#6B4A33")             # headboard
    box(c, cam, -2.35, 0, 2.9, -1.0, 0.32, 4.92, "#6B4A33")             # frame
    box(c, cam, -2.3, 0.32, 3.0, -1.05, 0.5, 4.9, "#EDEAF2")            # mattress
    box(c, cam, -2.05, 0.5, 4.35, -1.3, 0.66, 4.8, "#F7F5FA")           # pillow
    box(c, cam, -2.3, 0.5, 3.0, -1.05, 0.58, 4.25, "#4F8FD9")           # duvet
    # bedside + lamp
    box(c, cam, -0.95, 0, 4.4, -0.45, 0.55, 4.95, "#A4704B")
    box(c, cam, -0.9, 0.22, 4.38, -0.5, 0.24, 4.4, "#7A4E30", 2)
    box(c, cam, -0.74, 0.55, 4.62, -0.66, 0.85, 4.7, "#3A3A44", 2)
    for (sx, sz) in ((-2.0, 1.2), ):
        pass
    lp = [(-0.88, 0.85, 4.55), (-0.52, 0.85, 4.55), (-0.6, 1.08, 4.6), (-0.8, 1.08, 4.6)]
    poly(c, cam, lp, hx("#FFD38A"), lw=4)
    # desk + chair (right)
    box(c, cam, 1.0, 0.72, 3.9, 2.35, 0.78, 4.9, "#B9865A")
    box(c, cam, 1.05, 0, 4.0, 1.12, 0.72, 4.8, "#8A5E3C"); box(c, cam, 2.25, 0, 4.0, 2.32, 0.72, 4.8, "#8A5E3C")
    box(c, cam, 1.4, 0.78, 4.55, 2.0, 1.18, 4.62, "#22252E")              # monitor
    box(c, cam, 1.45, 0.83, 4.54, 1.95, 1.13, 4.55, "#3E7BD6", 2)
    box(c, cam, 1.65, 0.78, 4.62, 1.75, 0.9, 4.7, "#22252E", 2)
    box(c, cam, 1.4, 0, 3.4, 1.95, 0.46, 3.9, "#D94F45")                  # chair
    box(c, cam, 1.4, 0.46, 3.82, 1.95, 1.05, 3.9, "#D94F45")
    # rug
    rug = [(-0.9, 0.006, 1.6), (0.9, 0.006, 1.6), (0.9, 0.006, 3.6), (-0.9, 0.006, 3.6)]
    poly(c, cam, rug, hx("#7A5CCF"), lw=4)
    poly(c, cam, [(-0.7, 0.008, 1.8), (0.7, 0.008, 1.8), (0.7, 0.008, 3.4), (-0.7, 0.008, 3.4)], hx("#F2C94C"), ol=False, a=0.85)
    poly(c, cam, [(-0.55, 0.01, 1.95), (0.55, 0.01, 1.95), (0.55, 0.01, 3.25), (-0.55, 0.01, 3.25)], hx("#7A5CCF"), ol=False)

def lights(c, cam, t):
    p = cam.P((-0.7, 0.97, 4.6)); r = cam.f * 1.9 / max(0.3, 4.6 - cam.z)
    glow(c, p[0], p[1], r, hx("#FFB45A"), 0.5)
    q = cam.P((-0.7, 0.3, 4.0)); glow(c, q[0], q[1], r * 0.8, hx("#FFB45A"), 0.25)
    m = cam.P((1.7, 0.98, 4.55)); glow(c, m[0], m[1], cam.f * 0.6 / max(0.3, 4.55 - cam.z), hx("#6FA8FF"), 0.3)

def foreground(c, cam, t):
    # plant + armchair edge close to camera, slide past as the camera moves (parallax)
    box(c, cam, -2.2, 0, 0.2, -1.55, 0.45, 0.85, "#C0663A", 6)
    for i in range(7):
        a = -0.9 + i * 0.3; base = cam.P((-1.88, 0.45, 0.52)); tip = cam.P((-1.88 + 0.45 * math.sin(a), 0.45 + 0.75 * math.cos(a * 0.7), 0.52))
        c.move_to(*base); c.curve_to(base[0], base[1] - 60, tip[0], tip[1] + 40, *tip)
        c.set_source_rgb(*hx("#3E9B5A")); c.set_line_width(cam.f * 0.07 / max(0.3, 0.52 - cam.z)); c.set_line_cap(1); c.stroke_preserve()
        c.set_source_rgba(*INK, 0.6); c.set_line_width(3); c.stroke()
    box(c, cam, 1.6, 0, 0.0, 2.4, 0.95, 0.5, "#2F7C8C", 6)

import bean as B
def jake(c, cam, x, z, **pose):
    feet = cam.P((x, 0, z)); sc = cam.f / max(0.3, z - cam.z) * 1.25 / B.HEIGHT
    c.save(); c.translate(feet[0], feet[1] + 4); c.scale(sc * 130, sc * 20); c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source_rgba(0, 0, 0.05, 0.28); c.fill()
    B.draw(c, feet[0], feet[1], sc, **pose)

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    WALK_END = 2.3
    wk = min(1, t / WALK_END); wk = 1 - (1 - wk) ** 1.3
    jx = 1.35 - 1.3 * wk; jz = 2.6 - 0.35 * wk
    # ONE continuous shot: track him as he walks in, then glide in to his face, small punch when he clocks it
    k1 = ease(min(1, t / 2.4)); k2 = ease(max(0, min(1, (t - 2.2) / 1.2)))
    cx_ = (0.75 - 0.55 * k1) * (1 - k2) + (jx + 0.02) * k2
    cy_ = 1.15 * (1 - k2) + 1.36 * k2
    cz_ = (-0.5 + 0.5 * k1) * (1 - k2) + (jz - 1.25) * k2
    q = ease(min(1, (t - 3.55) / 0.22)) if t > 3.55 else 0
    shake = math.sin(t * 70) * 0.01 * max(0.0, 1 - (t - 3.55) / 0.5) if t > 3.55 else 0
    cam = Cam(cx_ + shake, cy_, cz_ + 0.3 * q, 1150 + 100 * q)
    room(c, cam, t)
    ph = 2 * math.pi * t / 1.0
    if t < WALK_END:
        sw = 9 * math.sin(ph - 0.35)                 # small swing, a beat behind the legs
        jake(c, cam, jx, jz, facing=-1, walk=ph, arms=((6 + sw, 22 + 6 * math.sin(ph)), (6 - sw, 22 - 6 * math.sin(ph))), exp='idle', bob=-8 * abs(math.cos(ph)), lean=-4,
             look=(-1, 0), blink=(0.9 < t < 1.0))
    elif t < 2.75:
        jake(c, cam, jx, jz, facing=0, exp='happy', arms=((10, 10), (10, 10)), tilt=4 * math.sin((t - 2.3) * 8))
    elif t < 3.55:
        lk = (-1, 0.2) if t < 3.1 else (1, 0.2)
        jake(c, cam, jx, jz, facing=0, exp='worried', look=lk, tilt=-6 if t < 3.1 else 5, arms=((14, 20), (14, 20)), blink=(3.12 < t < 3.18))
    else:
        u = min(1, (t - 3.55) / 0.18)
        jake(c, cam, jx, jz, facing=0, exp='shock', look=(0, 0), arms=((20 + 115 * u, 30 * u), (20 + 115 * u, 30 * u)), squash=1.0 + 0.06 * math.sin(min(1, (t - 3.5) / 0.3) * math.pi))
    lights(c, cam, t)
    foreground(c, cam, t)
    # night grade vignette
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.3, W / 2, H * 0.55, H * 0.75); g.add_color_stop_rgba(0, 0, 0, 0.05, 0); g.add_color_stop_rgba(1, 0, 0, 0.08, 0.45)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if t > 3.55: outline_text(c, "WAIT...", W / 2, 300, 110, "#ffd23f", 10)

    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    return bloom(grade(img, 1.08), 230, 0.18)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/2.5D Room Sample.mp4"
    if out.endswith('.png'):
        cv2.imwrite(out, frame(float(sys.argv[2]) if len(sys.argv) > 2 else 1.0)); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('ok', out)
