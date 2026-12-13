"""Mom run: keyframed run (same poses as the kid's locked run), forward lean, pumping arms, camera follows."""
import math, subprocess, sys
import cairocffi as cairo
sys.path.insert(0, "/home/claude/kit")
from styles import Art, hexc, dark
from side_face import side_head
from walk import rot
from run import run_leg
import mom_walk as MW

W, H, FPS, DUR = 1080, 1350, 30, 3.0
G = MW.G; THIGH, SHIN = MW.THIGH, MW.SHIN
PER, SPEED, LEAN = 0.62, 820, 12
ST = MW.ST

def mom_run(ctx, x, t, exp="scared"):
    st = ST; A = Art(ctx, st["ol"], st["olc"])
    u = (t / PER) % 1.0
    top, pants, sk = st["top"], st["pants"], st["skin"]; lw = st["limb"]
    la = {o: run_leg((u + o) % 1.0) for o in (0.0, 0.5)}
    def ank_dy(th, kn):
        k = rot((0, 0), th, THIGH); return rot(k, th + kn, SHIN)[1]
    low = max(ank_dy(*la[0.0]), ank_dy(*la[0.5]))
    flight = 18 * max(0.0, math.sin(2 * math.pi * 2 * (u - 0.25)))
    hip = (x, G - 14 - 8 - low - flight)
    bt = hip[1] - st["torso"]; sh = (x + 2, bt + 50)
    def lean(): ctx.save(); ctx.translate(*hip); ctx.rotate(math.radians(LEAN)); ctx.translate(-hip[0], -hip[1])
    def arm(th_opp, col, near):
        a = -th_opp * 0.8
        el = rot(sh, a, 112); hd = rot(el, a + math.radians(100), 100)
        A.limb([sh, el, hd], lw, col)
        A.ell(hd[0], hd[1] + 4, lw * 0.58, lw * 0.66, sk if near else dark(sk, 0.9))
    def leg(o, col, near):
        th, kn = la[o]; knee = rot(hip, th, THIGH); ank = rot(knee, th + kn, SHIN)
        A.limb([hip, knee, ank], lw * 1.1, col)
        MW.flat(A, ank, st["shoe"] if near else dark(st["shoe"], 0.85), st["sole"] if near else dark(st["sole"], 0.85))
    lean(); arm(la[0.0][0], dark(top, 0.82), False); ctx.restore()
    leg(0.5, dark(pants, 0.85), False); leg(0.0, pants, True)
    lean()
    T = lambda a, b: (x + a, bt + b); tb = st["torso"]
    A.poly([T(-30, 0), T(26, -2), T(44, 40), T(48, 78), T(34, tb * 0.62), T(44, tb + 6), T(-54, tb + 6), T(-40, tb * 0.62), T(-44, 60), T(-40, 16)], top, smooth=True)
    A.poly([T(-52, tb - 12), T(44, tb - 12), T(44, tb + 6), T(-54, tb + 6)], dark(top, 0.85), smooth=True)
    A.poly([T(-4, 0), T(26, -2), T(22, 18), T(2, 18)], sk, smooth=True)
    A.ell(x + 22, bt + 30, 7, 7, hexc("#ffd23f"))
    hr = st["head"]
    ctx.save(); ctx.translate(x + 6, bt - hr * 0.9); side_head(ctx, A, 0, 0, st, exp); ctx.restore()
    arm(la[0.5][0], top, True)
    ctx.restore()

def frame(t, exp="scared"):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    MW.background(ctx, SPEED * t)
    x = W * 0.42
    ctx.save(); ctx.translate(x, G - 4); ctx.scale(110, 12); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    mom_run(ctx, x, t, exp)
    return surf

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 8 * 260, 760); sc = cairo.Context(sheet)
        for i in range(8):
            f = frame(1.0 + i * PER / 8)
            sc.save(); sc.rectangle(i * 260, 0, 260, 760); sc.clip(); sc.translate(i * 260 + 130 - 454 * 0.6, -260); sc.scale(0.6, 0.6)
            sc.set_source_surface(f, 0, 0); sc.paint(); sc.restore()
        sheet.write_to_png("/tmp/mom_run.png")
    else:
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/home/claude/Mom Run Test.mp4"], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            f = frame(i / FPS); f.flush(); p.stdin.write(bytes(f.get_data()))
        p.stdin.close(); p.wait()
