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

def man(ctx, st, exp="idle", view="front", pose=None):
    back = view == "back"; tq = view == "3q"
    A = Art(ctx, st["ol"], st["olc"]); g = 960; cx = 300
    hr = st["head"]; lw = st["limb"]; sk = st["skin"]; top = st["top"]; pants = st["pants"]
    hip_y = g - st["leg"]; bt = hip_y - st["torso"]
    ctx.save()
    if tq:
        ctx.translate(cx, 0); ctx.scale(0.82, 1); ctx.translate(-cx, 0)
    # legs + shoes
    for sg, col in ((1, dark(pants, 0.9)), (-1, pants)):
        A.limb([(cx + sg * 34, hip_y), (cx + sg * 36, hip_y + st["leg"] * 0.5), (cx + sg * 40, g - 18)], lw * 1.15, col)
    if back:
        from styles import back_shoe
        for sg in (1, -1): back_shoe(A, cx + sg * 40, g, st["shoe"], st["sole"])
    for sg, fx in ((() if back else ((1, cx + 50 + 14), (1, cx - 50 + 14))) if tq else ((sg_, cx + sg_ * 50) for sg_ in (() if back else (1, -1)))):
        A.poly([(fx - sg * 28, g - 34), (fx + sg * 14, g - 36), (fx + sg * 52, g - 8), (fx + sg * 52, g + 4), (fx - sg * 34, g + 4), (fx - sg * 34, g - 14)], st["shoe"], smooth=True)
        A.poly([(fx - sg * 36, g), (fx + sg * 54, g), (fx + sg * 54, g + 10), (fx - sg * 36, g + 10)], st["sole"])
    # arms
    outfit = st.get("moutfit", "jumper")
    front_arms = []
    for sg, col in ((-1, top), (1, dark(top, 0.92))):
        kx = -22 if (tq and sg == 1) else 0
        sh = (cx + sg * 84 + kx, bt + 58); el = (cx + sg * 96 + kx, bt + st["torso"] * 0.6); hd = (cx + sg * 100 + kx, hip_y + 70)
        spec = (pose or {}).get("L" if sg < 0 else "R")
        if spec == "hide":
            continue
        if spec:
            from poses import pose_arm
            if spec[2]:
                front_arms.append((sh, sg, spec, col)); continue
            pose_arm(A, sh, sg, spec[0], spec[1], st.get("arm_u", 160), st.get("arm_f", 156), col, sk, lw, outfit, spec[3] if len(spec) > 3 else None, hand=st.get("gloves")); continue
        if outfit == "tee":
            A.limb([sh, el, hd], lw * 0.9, sk if sg < 0 else dark(sk, 0.95))
            A.limb([sh, (cx + sg * 92, bt + 112)], lw + 10, col)
        else:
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
    if back:
        if outfit == "hoodie":
            A.poly([T(-56, 4), T(56, 4), T(46, 74), T(0, 100), T(-46, 74)], dark(top, 0.85), smooth=True)
        elif outfit == "jacket":
            c.set_source_rgb(*st["olc"]); c.set_line_width(4); c.move_to(cx, bt + 30); c.line_to(cx, bt + tb); c.stroke()
        elif outfit == "shirt":
            A.poly([T(-34, -2), T(34, -2), T(30, 16), T(-30, 16)], st["top2"])
    elif outfit in ("jumper", "tee"):
        A.poly([T(-36, 0), T(36, 0), T(24, 28), T(-24, 28)], dark(top, 0.85), smooth=True)
        A.poly([T(-28, 1), T(28, 1), T(16, 18), T(-16, 18)], sk, smooth=True)
    elif outfit == "hoodie":
        A.poly([T(-50, 2), T(50, 2), T(28, 30), T(-28, 30)], dark(top, 0.82), smooth=True)
        A.poly([T(-38, tb * 0.55), T(38, tb * 0.55), T(46, tb * 0.82), T(-46, tb * 0.82)], dark(top, 0.82))
        for dx in (-14, 14):
            A.limb([T(dx, 24), T(dx + 2, 70)], 5, (1, 1, 1))
    elif outfit == "shirt":
        A.poly([T(-30, 0), T(30, 0), T(0, 36)], sk)
        for sg in (-1, 1):
            A.poly([T(sg * 34, -2), T(sg * 4, 30), T(sg * 30, 30)], st["top2"])        # collar points
        A.poly([T(-9, 26), T(9, 26), T(14, tb * 0.7), T(0, tb * 0.8), T(-14, tb * 0.7)], hexc(st.get("tie", "#c0392b")))
        c.set_source_rgb(*st["olc"]); c.set_line_width(3)
    elif outfit == "jacket":
        A.poly([T(-22, 2), T(22, 2), T(24, tb + 4), T(-24, tb + 4)], st["top2"])
        for sg in (-1, 1):
            A.poly([T(sg * 46, 2), T(sg * 20, 4), T(sg * 24, 50)], dark(top, 0.85))
    if back and st.get("role"):
        from wardrobe import back_torso; back_torso(ctx, A, st, cx, bt, st["torso"], hip_y, g)
    elif st.get("over_torso") and not back:
        st["over_torso"](ctx, A, st, cx, bt, st["torso"], hip_y, g)
    for sh_, sg_, spec_, col_ in front_arms:   # arms in front of the body (texting, checking a watch...)
        from poses import pose_arm
        pose_arm(A, sh_, sg_, spec_[0], spec_[1], st.get("arm_u", 160), st.get("arm_f", 156), col_, sk, lw, outfit, spec_[3] if len(spec_) > 3 else None, hand=st.get("gloves"))
    ctx.restore()
    # head
    hx, hy = cx + 2, bt - hr * 0.88 + (hr * 0.2 if st.get("old") else 0)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(st["tilt"])); ctx.translate(-hx, -hy)
    if not tq:
        A.ell(hx - hr * 0.97, hy + 8, hr * 0.16, hr * 0.21, sk); A.ell(hx + hr * 0.97, hy + 8, hr * 0.16, hr * 0.21, sk)
    A.ell(hx, hy, hr, hr * st["hsq"], sk)
    if back:
        from styles import draw_back_hair
        hs_ = st.get("hstyle", "short")
        if st.get("beard") == "full":    # beard shows at the sides of the jaw
            for sg in (-1, 1):
                A.ell(hx + sg * hr * 0.86, hy + hr * 0.5, hr * 0.2, hr * 0.32, st["hair"])
        draw_back_hair(A, hx, hy, hr, {"short": "messy", "slick": "messy", "manbun": "bun"}.get(hs_, hs_), st["hair"])
        if st.get("cap"):
            from old import flat_cap; flat_cap(A, hx, hy, hr, hexc(st["cap"]))
        if st.get("role"):
            from wardrobe import back_hat; back_hat(ctx, A, st, hx, hy, hr)
        ctx.restore()
        if st.get("cane"):
            from old import cane; cane(A, (cx - 100, hip_y + 70), g + 6, sk, lw)
        return
    if st.get("stubble") and st.get("beard") in (None, "stubble"):   # jaw shadow, clipped to the face
        ctx.save()
        ctx.save(); ctx.translate(hx, hy); ctx.scale(hr, hr * st["hsq"]); ctx.arc(0, 0, 0.97, 0, 2 * math.pi); ctx.restore(); ctx.clip()
        from styles import curve
        pts = [(hx + hr * a, hy + hr * b) for a, b in ((-1.0, 0.1), (-0.62, 0.3), (-0.3, 0.34), (0, 0.4), (0.3, 0.34), (0.62, 0.3), (1.0, 0.1), (1.0, 1.2), (-1.0, 1.2))]
        curve(ctx, pts); ctx.close_path(); ctx.set_source_rgba(*dark(sk, 0.7), 0.42); ctx.fill()
        ctx.restore()
    hs = st.get("hstyle", "short"); hc = st["hair"]; P = lambda a, b: (hx + hr * a, hy + hr * b)
    if hs == "short":
        man_hair(A, hx, hy, hr, hc)
    elif hs == "bald":   # just a little hair at the sides
        for sg in (-1, 1):
            A.poly([P(sg * 1.0, 0.1), P(sg * 1.02, -0.45), P(sg * 0.8, -0.6), P(sg * 0.86, 0.1)], hc, smooth=True)
        A.ell(hx - hr * 0.3, hy - hr * 0.7, hr * 0.26, hr * 0.08, (1, 1, 1), ol=False)
    elif hs == "slick":
        A.poly([P(-1.02, -0.05), P(-1.04, -0.62), P(-0.5, -1.08), P(0.2, -1.12), P(0.8, -0.95), P(1.04, -0.55), P(1.02, -0.05),
                P(0.88, -0.4), P(0.4, -0.62), P(-0.4, -0.5), P(-0.88, -0.35)], hc, smooth=True)
    elif hs == "manbun":
        A.ell(hx + hr * 0.1, hy - hr * 1.12, hr * 0.32, hr * 0.26, hc)
        draw_hair(A, hx, hy, hr, "buzz", hc)
    else:
        draw_hair(A, hx, hy, hr, hs, hc)
    bd = st.get("beard")
    if bd == "full":
        A.poly([P(-0.98, 0.0), P(-0.94, 0.6), P(-0.55, 1.06), P(0, 1.2), P(0.55, 1.06), P(0.94, 0.6), P(0.98, 0.0),
                P(0.74, 0.3), P(0.38, 0.36), P(0, 0.4), P(-0.38, 0.36), P(-0.74, 0.3)], hc, smooth=True)
        A.ell(hx, hy + hr * 0.6, hr * 0.2, hr * 0.08, dark(sk, 0.62), ol=False)
    elif bd == "tache":
        A.poly([P(-0.36, 0.48), P(-0.1, 0.38), P(0, 0.42), P(0.1, 0.38), P(0.36, 0.48), P(0.2, 0.52), P(0, 0.48), P(-0.2, 0.52)], hc, smooth=True)
    if tq:
        ctx.save(); ctx.translate(hx + hr * 0.3, 0); ctx.scale(0.78, 1); ctx.translate(-hx, 0)
    face(ctx, A, hx, hy + hr * (0.04 if bd != "tache" else 0.12), hr, st, exp, hc)
    if tq:
        ctx.restore()
        ctx.set_source_rgb(*dark(sk, 0.7)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(hx + hr * 0.36, hy + hr * 0.22); ctx.curve_to(hx + hr * 0.46, hy + hr * 0.3, hx + hr * 0.44, hy + hr * 0.4, hx + hr * 0.34, hy + hr * 0.4); ctx.stroke(); ctx.new_path()
        if not st.get("whair") in ("shoulder", "long", "curly") and not (False and st.get("whair", "shoulder") in ("shoulder", "long", "curly")):
            A.poly([(hx - hr * 1.0, hy - hr * 0.35), (hx - hr * 0.62, hy - hr * 0.42), (hx - hr * 0.66, hy + hr * 0.02), (hx - hr * 0.96, hy + hr * 0.28)], st["hair"], smooth=True) if st.get("hstyle") != "bald" else None
            A.ell(hx - hr * 0.78, hy + hr * 0.14, hr * 0.14, hr * 0.2, sk)
    if st.get("old"):
        from old import wrinkles; wrinkles(ctx, hx, hy, hr, st)
    if st.get("cap"):
        from old import flat_cap; flat_cap(A, hx, hy, hr, hexc(st["cap"]))
    if tq:
        ctx.save(); ctx.translate(hx + hr * 0.3, 0); ctx.scale(0.78, 1); ctx.translate(-hx, 0)
    if st.get("glasses"):
        er = hr * st["eye"]
        for sg in (-1, 1):
            ctx.save(); ctx.translate(hx + sg * hr * 0.36, hy + hr * 0.12); ctx.scale(er * 1.9, er * 1.7); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
            ctx.set_source_rgb(*hexc(st.get("glasses_col", "#1d1b33"))); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(hx - hr * 0.36 + er * 1.9, hy + hr * 0.1); ctx.line_to(hx + hr * 0.36 - er * 1.9, hy + hr * 0.1); ctx.stroke()
    if tq:
        ctx.restore()
    if st.get("over_head"):
        st["over_head"](ctx, A, st, hx, hy, hr)
    ctx.restore()
    if st.get("cane"):
        from old import cane; cane(A, (cx + 100, hip_y + 70), g + 6, sk, lw)

if __name__ == "__main__":
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 600, 1000); c = cairo.Context(out)
    c.set_source_rgb(*hexc("#7fd3ff")); c.paint(); man(c, MAN, "idle")
    out.write_to_png("/home/claude/Man.png")
