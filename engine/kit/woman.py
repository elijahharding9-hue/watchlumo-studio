"""Adult woman (mom) body, front view, same bold-cartoon style as the main kid but with adult proportions."""
import math, sys
import cairocffi as cairo
sys.path.insert(0, "/home/claude/kit")
from styles import Art, hexc, dark, face, STYLES

W, H = 600, 1000

MOM = dict(STYLES["A  Bold cartoon"])
MOM.update(dict(
    head=80, hsq=1.06, eye=0.16, tilt=-4, lashes=True, white=False,
    leg=420, torso=235, limb=34,
    skin=hexc("#f2c6a0"), hair=hexc("#5a3420"),
    top=hexc("#e85d8a"), top2=hexc("#ffffff"), pants=hexc("#2e3a66"),
    shoe=hexc("#3a3a48"), sole=hexc("#ffffff"), bg="#7fd3ff",
))

def mom(ctx, st, exp="idle"):
    A = Art(ctx, st["ol"], st["olc"]); g = 960; cx = 300
    hr = st["head"]; lw = st["limb"]; sk = st["skin"]; top = st["top"]; pants = st["pants"]; hc = st["hair"]
    hip_y = g - st["leg"]; bt = hip_y - st["torso"]
    hx, hy = cx + 2, bt - hr * 0.9
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    # back hair: shoulder length, behind everything
    A.poly([P(-1.12, -0.5), P(1.12, -0.5), P(1.26, 1.25), P(0.9, 1.42), P(-0.9, 1.42), P(-1.26, 1.25)], hc, smooth=True)
    # legs (slight taper toward the ankle) + flats
    for sg, col in ((1, dark(pants, 0.9)), (-1, pants)):
        A.limb([(cx + sg * 30, hip_y), (cx + sg * 32, hip_y + st["leg"] * 0.5), (cx + sg * 36, g - 16)], lw * 1.1, col)
    for sg in (1, -1):
        fx = cx + sg * 44
        A.poly([(fx - sg * 24, g - 30), (fx + sg * 16, g - 30), (fx + sg * 46, g - 6), (fx + sg * 46, g + 4), (fx - sg * 30, g + 4), (fx - sg * 30, g - 12)], st["shoe"], smooth=True)
        A.poly([(fx - sg * 30, g), (fx + sg * 42, g), (fx + sg * 42, g + 8), (fx - sg * 30, g + 8)], st["sole"])
    # arms (behind the shoulder caps), slight elbow bend, hands at mid-thigh
    for sg, col in ((-1, top), (1, dark(top, 0.92))):
        sh = (cx + sg * 68, bt + 52); el = (cx + sg * 80, bt + st["torso"] * 0.62); hd = (cx + sg * 84, hip_y + 74)
        A.limb([sh, el, hd], lw, col)
        A.ell(hd[0], hd[1] + 6, lw * 0.58, lw * 0.68, sk)
    # torso: narrower shoulders than a man, defined waist, wider hips
    T = lambda a, b: (cx + a, bt + b)
    tor = [T(-30, 0), T(30, 0), T(62, 12), T(84, 40), T(60, 74), T(48, st["torso"] * 0.62), T(64, st["torso"] + 6),
           T(-64, st["torso"] + 6), T(-48, st["torso"] * 0.62), T(-60, 74), T(-84, 40), T(-62, 12)]
    A.poly(tor, top, smooth=True)
    c = ctx
    for sg in (-1, 1):   # sleeve seams
        c.set_source_rgb(*st["olc"]); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx + sg * 52, bt + 16); c.curve_to(cx + sg * 46, bt + 40, cx + sg * 50, bt + 58, cx + sg * 58, bt + 70); c.stroke()
    # belt line at the hips so the jumper reads as tucked/finished
    A.poly([T(-62, st["torso"] - 12), T(62, st["torso"] - 12), T(64, st["torso"] + 6), T(-64, st["torso"] + 6)], dark(top, 0.85), smooth=True)
    # neckline (scoop) + necklace
    A.poly([T(-28, 1), T(28, 1), T(16, 26), T(-16, 26)], sk, smooth=True)
    A.ell(cx, bt + 34, 8, 8, hexc("#ffd23f"))
    # head
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(st["tilt"])); ctx.translate(-hx, -hy)
    A.ell(hx - hr * 0.97, hy + 8, hr * 0.15, hr * 0.2, sk); A.ell(hx + hr * 0.97, hy + 8, hr * 0.15, hr * 0.2, sk)
    A.ell(hx, hy, hr, hr * st["hsq"], sk)
    # front hair: side part, fringe sweeping to one side, framing the face down to the jaw
    A.poly([P(-1.1, 0.75), P(-1.14, -0.4), P(-0.7, -1.06), P(0, -1.16), P(0.72, -1.06), P(1.14, -0.4), P(1.1, 0.75),
            P(0.9, 0.78), P(0.86, -0.05), P(0.7, -0.4), P(0.3, -0.62), P(-0.1, -0.5), P(-0.5, -0.32), P(-0.82, -0.02), P(-0.88, 0.78)], hc, smooth=True)
    A.ell(hx + hr * 0.3, hy - hr * 0.82, hr * 0.3, hr * 0.08, tuple(min(1, v * 1.35) for v in hc), ol=False)
    face(ctx, A, hx, hy + hr * 0.04, hr, st, exp, hc)
    ctx.restore()

if __name__ == "__main__":
    from styles import kid
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 900, 1000); c = cairo.Context(out)
    c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    c.save(); c.translate(-20, 0); mom(c, MOM, "idle"); c.restore()
    kd = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 900); kc = cairo.Context(kd); kid(kc, STYLES["A  Bold cartoon"], "idle")
    c.save(); c.translate(380, 110); c.set_source_surface(kd, 0, 0); c.paint(); c.restore()
    out.write_to_png("/home/claude/Mom Step 1.png")
