"""Adult man body, front view, same bold-cartoon style."""
import math, sys
import cairocffi as cairo
sys.path.insert(0, "/home/claude/kit")
from styles import Art, hexc, dark, face, STYLES, draw_hair

MAN = dict(STYLES["A  Bold cartoon"])
MAN.update(dict(
    head=84, hsq=1.04, eye=0.15, tilt=-3, white=False,
    leg=420, torso=260, limb=42,
    skin=hexc("#e9b48c"), hair=hexc("#3b2416"), hstyle="short", stubble=True,
    top=hexc("#3f8f5a"), top2=hexc("#ffffff"), pants=hexc("#3a4150"),
    shoe=hexc("#6b4a2e"), sole=hexc("#2a2a30"),
))

def man_hair(A, hx, hy, hr, hc):
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    A.poly([P(-1.02, -0.05), P(-1.04, -0.6), P(-0.6, -1.04), P(0, -1.12), P(0.62, -1.04), P(1.04, -0.6), P(1.02, -0.05),
            P(0.86, -0.3), P(0.7, -0.46), P(0.2, -0.5), P(-0.2, -0.56), P(-0.7, -0.46), P(-0.86, -0.3)], hc, smooth=True)
    A.ell(hx - hr * 0.3, hy - hr * 0.8, hr * 0.28, hr * 0.08, tuple(min(1, v * 1.35) for v in hc), ol=False)

def man(ctx, st, exp="idle"):
    A = Art(ctx, st["ol"], st["olc"]); g = 960; cx = 300
    hr = st["head"]; lw = st["limb"]; sk = st["skin"]; top = st["top"]; pants = st["pants"]
    hip_y = g - st["leg"]; bt = hip_y - st["torso"]
    # legs + shoes
    for sg, col in ((1, dark(pants, 0.9)), (-1, pants)):
        A.limb([(cx + sg * 34, hip_y), (cx + sg * 36, hip_y + st["leg"] * 0.5), (cx + sg * 40, g - 18)], lw * 1.15, col)
    for sg in (1, -1):
        fx = cx + sg * 50
        A.poly([(fx - sg * 28, g - 34), (fx + sg * 14, g - 36), (fx + sg * 52, g - 8), (fx + sg * 52, g + 4), (fx - sg * 34, g + 4), (fx - sg * 34, g - 14)], st["shoe"], smooth=True)
        A.poly([(fx - sg * 36, g), (fx + sg * 54, g), (fx + sg * 54, g + 10), (fx - sg * 36, g + 10)], st["sole"])
    # arms
    for sg, col in ((-1, top), (1, dark(top, 0.92))):
        sh = (cx + sg * 84, bt + 58); el = (cx + sg * 96, bt + st["torso"] * 0.6); hd = (cx + sg * 100, hip_y + 70)
        A.limb([sh, el, hd], lw, col)
        A.ell(hd[0], hd[1] + 6, lw * 0.62, lw * 0.72, sk)
    # torso: broad shoulders, straight sides, no waist
    T = lambda a, b: (cx + a, bt + b); tb = st["torso"]
    A.poly([T(-36, 0), T(36, 0), T(78, 12), T(106, 46), T(74, 80), T(66, tb + 6), T(-66, tb + 6), T(-74, 80), T(-106, 46), T(-78, 12)], top, smooth=True)
    c = ctx
    for sg in (-1, 1):
        c.set_source_rgb(*st["olc"]); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx + sg * 66, bt + 18); c.curve_to(cx + sg * 58, bt + 44, cx + sg * 62, bt + 66, cx + sg * 72, bt + 80); c.stroke()
    A.poly([T(-64, tb - 12), T(64, tb - 12), T(66, tb + 6), T(-66, tb + 6)], dark(top, 0.85), smooth=True)
    A.poly([T(-36, 0), T(36, 0), T(24, 28), T(-24, 28)], dark(top, 0.85), smooth=True)
    A.poly([T(-28, 1), T(28, 1), T(16, 18), T(-16, 18)], sk, smooth=True)
    # head
    hx, hy = cx + 2, bt - hr * 0.88
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(st["tilt"])); ctx.translate(-hx, -hy)
    A.ell(hx - hr * 0.97, hy + 8, hr * 0.16, hr * 0.21, sk); A.ell(hx + hr * 0.97, hy + 8, hr * 0.16, hr * 0.21, sk)
    A.ell(hx, hy, hr, hr * st["hsq"], sk)
    if st.get("stubble"):   # jaw shadow, clipped to the face
        ctx.save()
        ctx.save(); ctx.translate(hx, hy); ctx.scale(hr, hr * st["hsq"]); ctx.arc(0, 0, 0.97, 0, 2 * math.pi); ctx.restore(); ctx.clip()
        from styles import curve
        pts = [(hx + hr * a, hy + hr * b) for a, b in ((-1.0, 0.1), (-0.62, 0.3), (-0.3, 0.34), (0, 0.4), (0.3, 0.34), (0.62, 0.3), (1.0, 0.1), (1.0, 1.2), (-1.0, 1.2))]
        curve(ctx, pts); ctx.close_path(); ctx.set_source_rgba(*dark(sk, 0.7), 0.42); ctx.fill()
        ctx.restore()
    if st.get("hstyle") == "short":
        man_hair(A, hx, hy, hr, st["hair"])
    else:
        draw_hair(A, hx, hy, hr, st["hstyle"], st["hair"])
    face(ctx, A, hx, hy + hr * 0.04, hr, st, exp, st["hair"])
    ctx.restore()

if __name__ == "__main__":
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 600, 1000); c = cairo.Context(out)
    c.set_source_rgb(*hexc("#7fd3ff")); c.paint(); man(c, MAN, "idle")
    out.write_to_png("/home/claude/Man.png")
