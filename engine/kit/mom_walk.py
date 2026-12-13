"""Mom side view + planted-foot walk (same method as the kid's locked walk)."""
import math, subprocess, sys
import cairocffi as cairo
sys.path.insert(0, "/home/claude/kit")
from styles import Art, hexc, dark
from side_face import side_head
from woman import MOM
from walk import rot, ease

W, H, FPS, DUR = 1080, 1350, 30, 4.4
G = 1250
THIGH, SHIN = 205, 205
PER, SPEED, HIP_H = 1.05, 340, 394
ST = dict(MOM, side_hair="shoulder")

def foot_at(t, off, x0):
    c = t / PER + off; n = math.floor(c); u = c - n
    plant = lambda k: x0 + SPEED * (k + 0.3 - off) * PER
    if u < 0.6:
        return plant(n), G - 14
    s = (u - 0.6) / 0.4
    return plant(n) + (plant(n + 1) - plant(n)) * ease(s), G - 14 - 36 * math.sin(math.pi * s)

def ik(hip, ank):
    dx, dy = ank[0] - hip[0], ank[1] - hip[1]
    d = min(math.hypot(dx, dy), THIGH + SHIN - 1); base = math.atan2(dy, dx)
    k = math.acos((THIGH ** 2 + d ** 2 - SHIN ** 2) / (2 * THIGH * d)); ang = base - k
    return (hip[0] + THIGH * math.cos(ang), hip[1] + THIGH * math.sin(ang)), (hip[0] + d * math.cos(base), hip[1] + d * math.sin(base))

def flat(A, ank, col, sole):
    x, y = ank
    A.poly([(x - 26, y - 20), (x + 12, y - 22), (x + 50, y - 4), (x + 52, y + 8), (x - 30, y + 8), (x - 32, y - 6)], col, smooth=True)
    A.poly([(x - 32, y + 4), (x + 54, y + 4), (x + 54, y + 13), (x - 32, y + 13)], sole)

def mom_side(ctx, x0, t, exp="idle"):
    st = ST; A = Art(ctx, st["ol"], st["olc"])
    x = x0 + SPEED * t
    bob = 5 * math.cos(2 * math.pi * 2 * (t / PER - 0.3))
    hip = (x, G - 14 - HIP_H - bob)
    top, pants, sk = st["top"], st["pants"], st["skin"]; lw = st["limb"]
    bt = hip[1] - st["torso"]; sh = (x + 2, bt + 50)
    feet = {o: foot_at(t, o, x0) for o in (0.0, 0.5)}
    def arm(rel, col, near):
        a = math.radians(20) * max(-1, min(1, rel / 113))
        el = rot(sh, a, 118); hd = rot(el, a + math.radians(12), 112)
        A.limb([sh, el, hd], lw, col)
        A.ell(hd[0], hd[1] + 4, lw * 0.58, lw * 0.66, sk if near else dark(sk, 0.9))
    def leg(o, col, near):
        knee, ank = ik(hip, feet[o])
        A.limb([hip, knee, ank], lw * 1.1, col)
        flat(A, ank, st["shoe"] if near else dark(st["shoe"], 0.85), st["sole"] if near else dark(st["sole"], 0.85))
    rel_near, rel_far = feet[0.0][0] - x, feet[0.5][0] - x
    arm(rel_near, dark(top, 0.82), False)
    leg(0.5, dark(pants, 0.85), False)
    leg(0.0, pants, True)
    # torso in profile: chest, waist, hips
    T = lambda a, b: (x + a, bt + b)
    tb = st["torso"]
    A.poly([T(-30, 0), T(26, -2), T(44, 40), T(48, 78), T(34, tb * 0.62), T(44, tb + 6), T(-54, tb + 6), T(-40, tb * 0.62), T(-44, 60), T(-40, 16)], top, smooth=True)
    A.poly([T(-52, tb - 12), T(44, tb - 12), T(44, tb + 6), T(-54, tb + 6)], dark(top, 0.85), smooth=True)
    A.poly([T(-4, 0), T(26, -2), T(22, 18), T(2, 18)], sk, smooth=True)
    A.ell(x + 22, bt + 30, 7, 7, hexc("#ffd23f"))
    hr = st["head"]
    ctx.save(); ctx.translate(x + 6, bt - hr * 0.9); ctx.translate(0, 2 * math.sin(4 * math.pi * t / PER + 0.6))
    side_head(ctx, A, 0, 0, st, exp); ctx.restore()
    arm(rel_far, top, True)

def background(ctx, cam):
    ctx.set_source_rgb(*hexc("#7fd3ff")); ctx.paint()
    ctx.set_source_rgb(*hexc("#5fc46a")); ctx.rectangle(0, G - 4, W, H - G + 4); ctx.fill()
    ctx.set_source_rgb(*hexc("#c9c3b8")); ctx.rectangle(0, G - 40, W, 40); ctx.fill()
    ctx.set_source_rgb(*hexc("#aaa397"))
    for i in range(-2, 14):
        px = i * 120 - cam % 120; ctx.rectangle(px, G - 40, 4, 40); ctx.fill()
    for i in range(-1, 6):
        px = i * 260 - (cam * 0.6) % 260
        ctx.set_source_rgb(*hexc("#f2efe8")); ctx.rectangle(px, G - 190, 26, 150); ctx.fill()
    ctx.rectangle(0, G - 160, W, 14); ctx.fill(); ctx.rectangle(0, G - 100, W, 14); ctx.fill()

def frame(t, exp="idle"):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    background(ctx, 0)
    x = -180 + SPEED * t
    ctx.save(); ctx.translate(x, G - 4); ctx.scale(110, 12); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    mom_side(ctx, -180, t, exp)
    return surf

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 6 * 300, 900); sc = cairo.Context(sheet)
        for i in range(6):
            t = 2.0 + i * PER / 12; f = frame(t); x = -180 + SPEED * t
            sc.save(); sc.rectangle(i * 300, 0, 300, 900); sc.clip(); sc.translate(i * 300 + 150 - x * 0.7, -330); sc.scale(0.7, 0.7)
            sc.set_source_surface(f, 0, 0); sc.paint(); sc.restore()
        sheet.write_to_png("/tmp/mom_walk.png")
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/home/claude/Mom Walk Test.mp4"], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            f = frame(i / FPS); f.flush(); p.stdin.write(bytes(f.get_data()))
        p.stdin.close(); p.wait()
