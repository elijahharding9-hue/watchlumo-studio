"""Side-view walk for the locked kid (style A). Faces right, walks left to right."""
import math, subprocess, sys
import cairocffi as cairo
sys.path.insert(0, "/home/claude/kit")
from styles import Art, STYLES, hexc, dark, INKF, MOUTH

ST = STYLES["A  Bold cartoon"]
W, H, FPS, DUR = 1080, 1350, 30, 4.2
G = 1150                      # ground line
THIGH, SHIN = 150, 150
AMP = math.radians(22)
STEP = 2 * (THIGH + SHIN) * math.sin(AMP)

def rot(p, a, L):            # angle from straight down, + = forward (right)
    return (p[0] + L * math.sin(a), p[1] + L * math.cos(a))

def leg_pts(hip, ph):
    th = AMP * math.sin(ph)
    knee_bend = math.radians(55) * max(0.0, math.cos(ph)) ** 1.5   # bends while swinging forward
    k = rot(hip, th, THIGH)
    a = rot(k, th - knee_bend, SHIN)
    return k, a, knee_bend

def shoe(A, ankle, col, sole):
    x, y = ankle
    A.poly([(x - 30, y - 22), (x + 10, y - 26), (x + 50, y - 6), (x + 54, y + 10), (x - 34, y + 10), (x - 36, y - 6)], col, smooth=True)
    A.poly([(x - 36, y + 6), (x + 56, y + 6), (x + 56, y + 18), (x - 36, y + 18)], sole)

PER = 0.95         # seconds per full cycle (two steps)
SPEED = 330        # px per second
HIP_H = 286

def ease(u): return u * u * (3 - 2 * u)

def foot_at(t, off, x0):
    """Planted-foot walk: stance 60% (foot fixed on the ground), swing 40% (arc to the next spot)."""
    c = t / PER + off; n = math.floor(c); u = c - n
    plant = lambda k: x0 + SPEED * (k + 0.3 - off) * PER
    if u < 0.6:
        return plant(n), G - 18, 0.0
    s = (u - 0.6) / 0.4
    return plant(n) + (plant(n + 1) - plant(n)) * ease(s), G - 18 - 34 * math.sin(math.pi * s), s

def ik(hip, ank):
    dx, dy = ank[0] - hip[0], ank[1] - hip[1]
    d = min(math.hypot(dx, dy), THIGH + SHIN - 1)
    base = math.atan2(dy, dx)
    k = math.acos((THIGH ** 2 + d ** 2 - SHIN ** 2) / (2 * THIGH * d))
    ang = base - k                     # knee bends forward (toward +x)
    knee = (hip[0] + THIGH * math.cos(ang), hip[1] + THIGH * math.sin(ang))
    ank = (hip[0] + d * math.cos(base), hip[1] + d * math.sin(base))
    return knee, ank

def kid_side(ctx, x0, t, _w=None):
    st = ST; A = Art(ctx, st["ol"], st["olc"])
    x = x0 + SPEED * t
    bob = 5 * math.cos(2 * math.pi * 2 * (t / PER - 0.3))
    hip = (x, G - 18 - HIP_H - bob)
    hood, hood2, pants, sk = st["top"], st["top2"], st["pants"], st["skin"]
    lw = st["limb"]; bt = hip[1] - st["torso"] + 10
    sh = (x + 4, bt + 44)
    feet = {o: foot_at(t, o, x0) for o in (0.0, 0.5)}
    def arm(rel, col, near):
        a = math.radians(22) * max(-1, min(1, rel / 120))
        el = rot(sh, a, 95); hd = rot(el, a + math.radians(14), 90)
        A.limb([sh, el, hd], lw, col)
        A.ell(hd[0], hd[1] + 4, lw * 0.6, lw * 0.66, sk if near else dark(sk, 0.9))
    def leg(o, col, near):
        fx, fy, _ = feet[o]
        knee, ank = ik(hip, (fx, fy))
        A.limb([hip, knee, ank], lw * 1.05, col)
        shoe(A, ank, st["shoe"] if near else dark(st["shoe"], 0.85), st["sole"] if near else dark(st["sole"], 0.85))
    rel_near, rel_far = feet[0.0][0] - x, feet[0.5][0] - x
    arm(rel_near, dark(hood, 0.82), False)
    leg(0.5, dark(pants, 0.82), False)
    leg(0.0, pants, True)
    ph = 2 * math.pi * t / PER
    # torso (side): back curve, front curve, hood bump
    lean = 4
    A.poly([(x - 40, bt + 4), (x + 36, bt + 2), (x + 58 + lean, bt + 50), (x + 58 + lean, hip[1] + 8),
            (x - 54, hip[1] + 8), (x - 60, bt + 60), (x - 58, bt + 18)], hood, smooth=True)
    A.poly([(x - 50, bt - 4), (x - 10, bt - 8), (x - 20, bt + 30), (x - 58, bt + 32)], hood2, smooth=True)  # hood at back of neck
    A.poly([(x - 54, hip[1] - 10), (x + 58 + lean, hip[1] - 10), (x + 58 + lean, hip[1] + 8), (x - 54, hip[1] + 8)], hood2, smooth=True)
    A.poly([(x + 8, bt + 112), (x + 54 + lean, bt + 112), (x + 56 + lean, bt + 160), (x + 10, bt + 160)], dark(hood, 0.8))  # pocket
    A.limb([(x + 30, bt + 18), (x + 36, bt + 62)], 5, hexc(st["string"]))
    # head (profile, facing right)
    hr = st["head"]; hx, hy = x + 12, bt - hr * 0.86 + 2 * math.sin(2 * ph + 0.6)
    A.ell(hx, hy, hr, hr, sk)
    hc = st["hair"]
    A.poly([(hx - hr * 1.02, hy + hr * 0.35), (hx - hr * 1.06, hy - hr * 0.4), (hx - hr * 0.6, hy - hr * 1.0), (hx + hr * 0.1, hy - hr * 1.12),
            (hx + hr * 0.75, hy - hr * 0.88), (hx + hr * 1.02, hy - hr * 0.42), (hx + hr * 0.82, hy - hr * 0.32), (hx + hr * 0.62, hy - hr * 0.18),
            (hx + hr * 0.42, hy - hr * 0.42), (hx + hr * 0.1, hy - hr * 0.3), (hx - hr * 0.3, hy - hr * 0.22), (hx - hr * 0.5, hy - hr * 0.05), (hx - hr * 0.56, hy + hr * 0.3),
            (hx - hr * 0.8, hy + hr * 0.55)], hc, smooth=True)
    A.ell(hx - hr * 0.3, hy - hr * 0.8, hr * 0.26, hr * 0.07, tuple(min(1, v * 1.35) for v in hc), ol=False)
    A.ell(hx - hr * 0.2, hy + hr * 0.16, hr * 0.16, hr * 0.21, sk)                 # ear
    er = hr * st["eye"]
    A.ell(hx + hr * 0.52, hy + hr * 0.06, er * 0.7, er, INKF, ol=False)
    A.ell(hx + hr * 0.6, hy + hr * 0.06 - er * 0.35, er * 0.2, er * 0.2, (1, 1, 1), ol=False)
    A.limb([(hx + hr * 0.36, hy - hr * 0.24), (hx + hr * 0.7, hy - hr * 0.26)], 7, dark(hc, 0.8))
    A.ell(hx + hr * 0.98, hy + hr * 0.24, hr * 0.1, hr * 0.09, sk)                  # nose
    ctx.set_source_rgb(*MOUTH); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(hx + hr * 0.6, hy + hr * 0.52); ctx.curve_to(hx + hr * 0.7, hy + hr * 0.6, hx + hr * 0.82, hy + hr * 0.56, hx + hr * 0.88, hy + hr * 0.46); ctx.stroke()
    # near arm on top
    arm(rel_far, hood, True)

def background(ctx, cam):
    ctx.set_source_rgb(*hexc(ST["bg"])); ctx.paint()
    ctx.set_source_rgb(*hexc("#5fc46a")); ctx.rectangle(0, G - 4, W, H - G + 4); ctx.fill()
    ctx.set_source_rgb(*hexc("#c9c3b8")); ctx.rectangle(0, G - 40, W, 40); ctx.fill()   # pavement
    ctx.set_source_rgb(*hexc("#aaa397"))
    for i in range(-2, 14):
        px = i * 120 - cam % 120; ctx.rectangle(px, G - 40, 4, 40); ctx.fill()
    for i in range(-1, 6):                      # simple fence posts so the motion reads
        px = i * 260 - (cam * 0.6) % 260
        ctx.set_source_rgb(*hexc("#f2efe8")); ctx.rectangle(px, G - 190, 26, 150); ctx.fill()
    ctx.rectangle(0, G - 160, W, 14); ctx.fill(); ctx.rectangle(0, G - 100, W, 14); ctx.fill()

def frame(t, w):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    x = -160 + SPEED * t
    background(ctx, 0)
    ctx.save(); ctx.translate(W / 2, G); ctx.scale(1, 0.1); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.save(); ctx.translate(x, G - 8); ctx.scale(110, 12); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    kid_side(ctx, -160, t)
    return surf

if __name__ == "__main__":
    w = 2 * math.pi / 1.25          # one full stride cycle every 1.1 s
    mode = sys.argv[1] if len(sys.argv) > 1 else "video"
    if mode == "stills":
        sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 6 * 360, 450); sc = cairo.Context(sheet)
        for i in range(6):
            t = 2.0 + i * 1.1 / 6; f = frame(t, w)
            x = -160 + STEP / math.pi * w * t
            sc.save(); sc.translate(i * 360, 0); sc.scale(0.3, 0.3); sc.translate(-(x - 600), -0)
            sc.set_source_surface(f, 0, 0); sc.paint(); sc.restore()
        sheet.write_to_png("/tmp/walk_stills.png")
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/home/claude/Kid Walk Test.mp4"], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            f = frame(i / FPS, w); f.flush(); p.stdin.write(bytes(f.get_data()))
        p.stdin.close(); p.wait()
