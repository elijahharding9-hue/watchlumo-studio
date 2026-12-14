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

def woman_back_hair(A, hx, hy, hr, hs, hc):
    P = lambda a, b: (hx + hr * a, hy + hr * b); hl = tuple(min(1, v * 1.3) for v in hc)
    if hs in ("shoulder", "long"):
        end = 1.42 if hs == "shoulder" else 2.6
        A.poly([P(-1.1, 0.1), P(-1.12, -0.6), P(-0.6, -1.1), P(0, -1.18), P(0.6, -1.1), P(1.12, -0.6), P(1.1, 0.1), P(1.22, end - 0.15),
                P(0.6, end), P(0, end - 0.06), P(-0.6, end), P(-1.22, end - 0.15)], hc, smooth=True)
        A.limb([P(0, -1.05), P(0.05, end - 0.3)], 3, tuple(v * 0.8 for v in hc))           # parting / strand line
    elif hs == "curly":
        import math as _m
        for k in range(18):
            a_ = _m.radians(k * 20)
            A.ell(hx + hr * 1.05 * _m.cos(a_), hy + hr * 0.2 + hr * 1.15 * _m.sin(a_), hr * 0.36, hr * 0.36, hc)
        A.ell(hx, hy + hr * 0.2, hr * 1.1, hr * 1.2, hc, ol=False)
    else:   # bun, ponytail, pixie: hair close to the head, neck showing
        A.poly([P(-1.04, 0.3), P(-1.08, -0.5), P(-0.6, -1.06), P(0, -1.14), P(0.6, -1.06), P(1.08, -0.5), P(1.04, 0.3),
                P(0.7, 0.55), P(0, 0.62), P(-0.7, 0.55)], hc, smooth=True)
        if hs == "bun":
            A.ell(hx, hy - hr * 0.7, hr * 0.38, hr * 0.34, hc)
        elif hs == "ponytail":
            A.ell(hx, hy - hr * 0.3, hr * 0.14, hr * 0.1, hexc("#ff6fb0"))
            A.poly([P(-0.14, -0.26), P(0.14, -0.26), P(0.22, 0.6), P(0.06, 1.2), P(-0.12, 0.7)], hc, smooth=True)
    A.ell(hx + hr * 0.2, hy - hr * 0.8, hr * 0.3, hr * 0.08, hl, ol=False)

def mom(ctx, st, exp="idle", view="front"):
    back = view == "back"
    A = Art(ctx, st["ol"], st["olc"]); g = 960; cx = 300
    hr = st["head"]; lw = st["limb"]; sk = st["skin"]; top = st["top"]; pants = st["pants"]; hc = st["hair"]
    hip_y = g - st["leg"]; bt = hip_y - st["torso"]
    hx, hy = cx + 2, bt - hr * 0.9 + (hr * 0.2 if st.get("old") else 0)
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    hs = st.get("whair", "shoulder"); outfit = st.get("woutfit", "jumper")
    if back:
        pass
    elif hs == "shoulder":
        A.poly([P(-1.12, -0.5), P(1.12, -0.5), P(1.26, 1.25), P(0.9, 1.42), P(-0.9, 1.42), P(-1.26, 1.25)], hc, smooth=True)
    elif hs == "long":
        A.poly([P(-1.12, -0.5), P(1.12, -0.5), P(1.3, 2.4), P(0.9, 2.6), P(-0.9, 2.6), P(-1.3, 2.4)], hc, smooth=True)
    elif hs == "curly":
        import math as _m
        for k in range(16):
            a_ = _m.radians(150 + k * 16); r_ = 1.15
            A.ell(hx + hr * r_ * _m.cos(a_) * 1.05, hy + hr * (r_ * _m.sin(a_) * 0.95 + 0.3), hr * 0.36, hr * 0.36, hc)
        A.ell(hx, hy + hr * 0.2, hr * 1.2, hr * 1.25, hc, ol=False)
    elif hs == "ponytail":
        A.poly([P(0.7, -0.6), P(1.25, -0.7), P(1.5, 0.2), P(1.35, 1.1), P(1.05, 0.4), P(0.85, -0.2)], hc, smooth=True)
    # legs (slight taper toward the ankle) + flats
    legc = (sk, dark(sk, 0.94)) if outfit == "dress" else (pants, dark(pants, 0.9))
    for sg, col in ((1, legc[1]), (-1, legc[0])):
        A.limb([(cx + sg * 30, hip_y), (cx + sg * 32, hip_y + st["leg"] * 0.5), (cx + sg * 36, g - 16)], lw * 1.1, col)
    if back:
        from styles import back_shoe
        for sg in (1, -1): back_shoe(A, cx + sg * 36, g, st["shoe"], st["sole"], 0.9)
    for sg in (() if back else (1, -1)):
        fx = cx + sg * 44
        A.poly([(fx - sg * 24, g - 30), (fx + sg * 16, g - 30), (fx + sg * 46, g - 6), (fx + sg * 46, g + 4), (fx - sg * 30, g + 4), (fx - sg * 30, g - 12)], st["shoe"], smooth=True)
        A.poly([(fx - sg * 30, g), (fx + sg * 42, g), (fx + sg * 42, g + 8), (fx - sg * 30, g + 8)], st["sole"])
    # arms (behind the shoulder caps), slight elbow bend, hands at mid-thigh
    for sg, col in ((-1, top), (1, dark(top, 0.92))):
        sh = (cx + sg * 68, bt + 52); el = (cx + sg * 80, bt + st["torso"] * 0.62); hd = (cx + sg * 84, hip_y + 74)
        if outfit in ("tee", "dress"):
            A.limb([sh, el, hd], lw * 0.9, sk if sg < 0 else dark(sk, 0.95))
            A.limb([sh, (cx + sg * 76, bt + 104)], lw + 8, col)
        else:
            A.limb([sh, el, hd], lw, col)
        A.ell(hd[0], hd[1] + 6, lw * 0.58, lw * 0.68, sk)
    # torso: narrower shoulders than a man, defined waist, wider hips
    T = lambda a, b: (cx + a, bt + b)
    tor = [T(-30, 0), T(30, 0), T(62, 12), T(84, 40), T(60, 74), T(48, st["torso"] * 0.62), T(64, st["torso"] + 6),
           T(-64, st["torso"] + 6), T(-48, st["torso"] * 0.62), T(-60, 74), T(-84, 40), T(-62, 12)]
    if outfit == "dress":
        A.poly([T(-50, st["torso"] * 0.62), T(50, st["torso"] * 0.62), T(98, st["torso"] + 150), T(-98, st["torso"] + 150)], top, smooth=False)
    A.poly(tor, top, smooth=True)
    c = ctx
    for sg in (-1, 1):   # sleeve seams
        c.set_source_rgb(*st["olc"]); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx + sg * 52, bt + 16); c.curve_to(cx + sg * 46, bt + 40, cx + sg * 50, bt + 58, cx + sg * 58, bt + 70); c.stroke()
    if outfit == "dress":
        A.poly([T(-50, st["torso"] * 0.6), T(50, st["torso"] * 0.6), T(50, st["torso"] * 0.68), T(-50, st["torso"] * 0.68)], st["top2"])   # belt
    else:
        A.poly([T(-62, st["torso"] - 12), T(62, st["torso"] - 12), T(64, st["torso"] + 6), T(-64, st["torso"] + 6)], dark(top, 0.85), smooth=True)
    if back:
        if outfit == "jacket":
            c.set_source_rgb(*st["olc"]); c.set_line_width(4); c.move_to(cx, bt + 30); c.line_to(cx, hip_y + 4); c.stroke()
        if outfit == "dress":
            A.limb([T(-30, st["torso"] * 0.64), T(30, st["torso"] * 0.64)], 6, dark(st["top2"], 0.85))
    elif outfit == "jacket":
        A.poly([T(-20, 2), T(20, 2), T(22, st["torso"] + 4), T(-22, st["torso"] + 4)], st["top2"])
        for sg in (-1, 1):
            A.poly([T(sg * 40, 2), T(sg * 18, 4), T(sg * 22, 44)], dark(top, 0.85))
    else:
        A.poly([T(-28, 1), T(28, 1), T(16, 26), T(-16, 26)], sk, smooth=True)
        if st.get("necklace", True):
            A.ell(cx, bt + 34, 8, 8, hexc("#ffd23f"))
    if back and st.get("role"):
        from wardrobe import back_torso; back_torso(ctx, A, st, cx, bt, st["torso"], hip_y, g)
    elif st.get("over_torso") and not back:
        st["over_torso"](ctx, A, st, cx, bt, st["torso"], hip_y, g)
    # head
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(st["tilt"])); ctx.translate(-hx, -hy)
    A.ell(hx - hr * 0.97, hy + 8, hr * 0.15, hr * 0.2, sk); A.ell(hx + hr * 0.97, hy + 8, hr * 0.15, hr * 0.2, sk)
    A.ell(hx, hy, hr, hr * st["hsq"], sk)
    if back:
        woman_back_hair(A, hx, hy, hr, hs, hc)
        if st.get("role"):
            from wardrobe import back_hat; back_hat(ctx, A, st, hx, hy, hr)
        ctx.restore()
        if st.get("cane"):
            from old import cane; cane(A, (cx - 84, hip_y + 74), g + 4, sk, lw)
        return
    # front hair: side part, fringe sweeping to one side, framing the face down to the jaw
    if hs in ("shoulder", "long"):
        A.poly([P(-1.1, 0.75), P(-1.14, -0.4), P(-0.7, -1.06), P(0, -1.16), P(0.72, -1.06), P(1.14, -0.4), P(1.1, 0.75),
                P(0.9, 0.78), P(0.86, -0.05), P(0.7, -0.4), P(0.3, -0.62), P(-0.1, -0.5), P(-0.5, -0.32), P(-0.82, -0.02), P(-0.88, 0.78)], hc, smooth=True)
    elif hs in ("bun", "ponytail"):
        if hs == "bun":
            A.ell(hx, hy - hr * 1.12, hr * 0.36, hr * 0.3, hc)
        A.poly([P(-1.04, 0.1), P(-1.08, -0.5), P(-0.6, -1.06), P(0, -1.14), P(0.62, -1.06), P(1.08, -0.5), P(1.04, 0.1),
                P(0.9, -0.3), P(0.5, -0.6), P(0, -0.66), P(-0.5, -0.6), P(-0.9, -0.3)], hc, smooth=True)
    elif hs == "curly":
        import math as _m
        for k in range(9):
            a_ = _m.radians(200 + k * 17.5)
            A.ell(hx + hr * 0.95 * _m.cos(a_), hy + hr * 0.95 * _m.sin(a_) - hr * 0.08, hr * 0.3, hr * 0.3, hc)
        A.ell(hx, hy - hr * 0.66, hr * 0.8, hr * 0.38, hc, ol=False)
    elif hs == "pixie":
        A.poly([P(-1.04, 0.0), P(-1.08, -0.55), P(-0.6, -1.08), P(0.1, -1.16), P(0.7, -1.04), P(1.08, -0.5), P(1.02, -0.05),
                P(0.8, -0.4), P(0.3, -0.42), P(-0.1, -0.22), P(-0.5, -0.4), P(-0.86, -0.3)], hc, smooth=True)
    A.ell(hx + hr * 0.3, hy - hr * 0.82, hr * 0.3, hr * 0.08, tuple(min(1, v * 1.35) for v in hc), ol=False)
    face(ctx, A, hx, hy + hr * 0.04, hr, st, exp, hc)
    if st.get("old"):
        from old import wrinkles; wrinkles(ctx, hx, hy, hr, st)
    if st.get("glasses"):
        er = hr * st["eye"]
        for sg in (-1, 1):
            ctx.save(); ctx.translate(hx + sg * hr * 0.36, hy + hr * 0.12); ctx.scale(er * 1.9, er * 1.7); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
            ctx.set_source_rgb(*hexc(st.get("glasses_col", "#1d1b33"))); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(hx - hr * 0.36 + er * 1.9, hy + hr * 0.1); ctx.line_to(hx + hr * 0.36 - er * 1.9, hy + hr * 0.1); ctx.stroke()
    if st.get("over_head"):
        st["over_head"](ctx, A, st, hx, hy, hr)
    ctx.restore()
    if st.get("cane"):
        from old import cane; cane(A, (cx + 84, hip_y + 74), g + 4, sk, lw)

if __name__ == "__main__":
    from styles import kid
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 900, 1000); c = cairo.Context(out)
    c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    c.save(); c.translate(-20, 0); mom(c, MOM, "idle"); c.restore()
    kd = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 900); kc = cairo.Context(kd); kid(kc, STYLES["A  Bold cartoon"], "idle")
    c.save(); c.translate(380, 110); c.set_source_surface(kd, 0, 0); c.paint(); c.restore()
    out.write_to_png("/home/claude/Mom Step 1.png")
