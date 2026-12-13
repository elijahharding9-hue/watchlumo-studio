"""Side-view (profile, facing right) head for the locked kid, with all 4 expressions + idle."""
import math, sys
import cairocffi as cairo
sys.path.insert(0, "/home/claude/kit")
from styles import Art, STYLES, hexc, dark, INKF, MOUTH, TONGUE

DROP = hexc("#8fd8ff")

def drop(A, dx, dy, hr):
    A.shape(lambda c: (c.move_to(dx, dy - hr * 0.2), c.curve_to(dx + hr * 0.13, dy, dx + hr * 0.12, dy + hr * 0.14, dx, dy + hr * 0.14),
                       c.curve_to(dx - hr * 0.12, dy + hr * 0.14, dx - hr * 0.13, dy, dx, dy - hr * 0.2), c.close_path()), DROP)

def side_head(ctx, A, hx, hy, st, exp="idle"):
    hr = st["head"]; sk = st["skin"]; hc = st["hair"]; bc = dark(hc, 0.8)
    shoulder = st.get("side_hair") == "shoulder"
    A.ell(hx, hy, hr, hr * st.get("hsq", 1.0), sk)
    if shoulder:   # one hair shape: top of the head, the back, falling to the shoulders, fringe at the front
        A.poly([(hx + hr * 1.04, hy - hr * 0.4), (hx + hr * 0.8, hy - hr * 0.88), (hx + hr * 0.15, hy - hr * 1.14), (hx - hr * 0.6, hy - hr * 1.02),
                (hx - hr * 1.1, hy - hr * 0.4), (hx - hr * 1.16, hy + hr * 0.6), (hx - hr * 1.0, hy + hr * 1.45), (hx - hr * 0.35, hy + hr * 1.4),
                (hx - hr * 0.36, hy + hr * 0.7), (hx - hr * 0.38, hy + hr * 0.1), (hx - hr * 0.2, hy - hr * 0.3), (hx + hr * 0.1, hy - hr * 0.42),
                (hx + hr * 0.45, hy - hr * 0.56), (hx + hr * 0.8, hy - hr * 0.5)], hc, smooth=True)
    else:
      A.poly([(hx - hr * 1.02, hy + hr * 0.35), (hx - hr * 1.06, hy - hr * 0.4), (hx - hr * 0.6, hy - hr * 1.0), (hx + hr * 0.1, hy - hr * 1.12),
            (hx + hr * 0.75, hy - hr * 0.88), (hx + hr * 1.02, hy - hr * 0.42), (hx + hr * 0.82, hy - hr * 0.32), (hx + hr * 0.62, hy - hr * 0.18),
            (hx + hr * 0.42, hy - hr * 0.42), (hx + hr * 0.1, hy - hr * 0.3), (hx - hr * 0.3, hy - hr * 0.22), (hx - hr * 0.5, hy - hr * 0.05), (hx - hr * 0.56, hy + hr * 0.3),
            (hx - hr * 0.8, hy + hr * 0.55)], hc, smooth=True)
    A.ell(hx - hr * 0.3 + (hr * 0.4 if shoulder else 0), hy - hr * 0.8, hr * 0.26, hr * 0.07, tuple(min(1, v * 1.35) for v in hc), ol=False)
    if not shoulder:
        A.ell(hx - hr * 0.2, hy + hr * 0.16, hr * 0.16, hr * 0.21, sk)            # ear
    A.ell(hx + hr * 0.98, hy + hr * 0.24, hr * 0.1, hr * 0.09, sk)            # nose
    er = hr * st["eye"]; ex, ey = hx + hr * 0.5, hy + hr * 0.04
    def stroke(fn, w=5, col=MOUTH):
        ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); fn(); ctx.stroke()
    def brow(back_dy, front_dy):     # + = down; front end is the inner (nose) end
        if st.get("lashes"):
            o_ = A.ol; A.ol = 0
            A.limb([(hx + hr * 0.3, hy - hr * 0.18 + back_dy), (hx + hr * 0.5, hy - hr * 0.27 + (back_dy + front_dy) / 2), (hx + hr * 0.7, hy - hr * 0.22 + front_dy)], 7, dark(bc, 0.8))
            A.ol = o_
        else:
            A.limb([(hx + hr * 0.32, hy - hr * 0.2 + back_dy), (hx + hr * 0.68, hy - hr * 0.24 + front_dy)], 8, bc)
    def big_eye(p):
        A.ell(ex, ey, er * 1.15, er * 1.5, (1, 1, 1))
        A.ell(ex + er * 0.3, ey + er * 0.08, er * p, er * p * 1.15, INKF, ol=False)
        A.ell(ex + er * 0.42, ey - er * 0.1, er * 0.13, er * 0.13, (1, 1, 1), ol=False)
    if st.get("lashes") and exp in ("idle", "scared", "shocked"):
        w_ = er * (1.15 if exp != "idle" else 0.7); h_ = er * (1.5 if exp != "idle" else 1.0)
        stroke(lambda: (ctx.move_to(ex + w_ * 0.4, ey - h_ * 0.9), ctx.line_to(ex + w_ * 0.9, ey - h_ * 1.25)), 5, INKF)
        stroke(lambda: (ctx.move_to(ex + w_ * 0.75, ey - h_ * 0.65), ctx.line_to(ex + w_ * 1.3, ey - h_ * 0.9)), 5, INKF)
    if exp == "idle":
        A.ell(ex, ey, er * 0.7, er, INKF, ol=False)
        A.ell(ex + er * 0.25, ey - er * 0.35, er * 0.2, er * 0.2, (1, 1, 1), ol=False)
        brow(0, -2)
        stroke(lambda: (ctx.move_to(hx + hr * 0.6, hy + hr * 0.52), ctx.curve_to(hx + hr * 0.7, hy + hr * 0.6, hx + hr * 0.82, hy + hr * 0.56, hx + hr * 0.88, hy + hr * 0.46)))
    elif exp == "happy":
        stroke(lambda: (ctx.move_to(ex - er * 0.9, ey + er * 0.3), ctx.curve_to(ex - er * 0.45, ey - er * 0.9, ex + er * 0.45, ey - er * 0.9, ex + er * 0.9, ey + er * 0.3)), 7, INKF)
        brow(-8, -10)
        # open grin seen from the side: wedge at the front of the face
        def m(c):
            c.move_to(hx + hr * 0.5, hy + hr * 0.42); c.line_to(hx + hr * 0.93, hy + hr * 0.36)
            c.curve_to(hx + hr * 0.9, hy + hr * 0.7, hx + hr * 0.62, hy + hr * 0.7, hx + hr * 0.5, hy + hr * 0.42); c.close_path()
        A.shape(m, MOUTH)
        ctx.save(); m(ctx); ctx.clip()
        A.ell(hx + hr * 0.76, hy + hr * 0.66, hr * 0.14, hr * 0.09, TONGUE, ol=False)
        ctx.move_to(hx + hr * 0.5, hy + hr * 0.42); ctx.line_to(hx + hr * 0.95, hy + hr * 0.36); ctx.line_to(hx + hr * 0.95, hy + hr * 0.45); ctx.line_to(hx + hr * 0.5, hy + hr * 0.5)
        ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.restore()
    elif exp == "scared":
        big_eye(0.36); brow(8, -14)
        mx, my = hx + hr * 0.5, hy + hr * 0.55
        stroke(lambda: (ctx.move_to(mx, my), ctx.curve_to(mx + hr * 0.06, my - hr * 0.1, mx + hr * 0.11, my + hr * 0.1, mx + hr * 0.17, my),
                        ctx.curve_to(mx + hr * 0.22, my - hr * 0.1, mx + hr * 0.26, my + hr * 0.1, mx + hr * 0.34, my)))
        drop(A, hx + hr * (0.12 if st.get("side_hair") == "shoulder" else 0.14), hy + hr * (0.28 if st.get("side_hair") == "shoulder" else -0.12), hr)
    elif exp == "shocked":
        big_eye(0.3); brow(*((-8, -10) if st.get("lashes") else (-20, -22)))
        A.ell(hx + hr * 0.66, hy + hr * 0.56, hr * 0.12, hr * 0.17, MOUTH)
    elif exp == "sad":
        A.ell(ex, ey + er * 0.2, er * 0.85, er * 1.1, INKF, ol=False)
        fx_, bx_ = ex + er * 1.1, ex - er * 1.1        # front (inner) lid end higher, back end droops
        A.poly([(bx_, ey - er * 0.05), (fx_, ey - er * 0.3), (fx_, ey - er * 2), (bx_, ey - er * 2)], sk, ol=False)
        stroke(lambda: (ctx.move_to(bx_, ey - er * 0.05), ctx.curve_to(ex - er * 0.3, ey - er * 0.45, ex + er * 0.4, ey - er * 0.55, fx_, ey - er * 0.3)), 6, INKF)
        stroke(lambda: (ctx.move_to(hx + hr * 0.34, hy - hr * 0.1), ctx.curve_to(hx + hr * 0.44, hy - hr * 0.14, hx + hr * 0.56, hy - hr * 0.22, hx + hr * 0.62, hy - hr * 0.3)), 7, bc)
        stroke(lambda: (ctx.move_to(hx + hr * 0.56, hy + hr * 0.62), ctx.curve_to(hx + hr * 0.64, hy + hr * 0.5, hx + hr * 0.76, hy + hr * 0.5, hx + hr * 0.82, hy + hr * 0.6)))
        drop(A, ex - er * 0.2, ey + er * 2.2, hr * 0.6)

if __name__ == "__main__":
    from styles import kid
    st = STYLES["A  Bold cartoon"]
    EXPS = [("happy", "Happy"), ("scared", "Scared"), ("shocked", "Shocked"), ("sad", "Sad")]
    CW = 380
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, CW * 4, 820); c = cairo.Context(out); c.set_source_rgb(1, 1, 1); c.paint()
    for i, (e, lab) in enumerate(EXPS):
        x = i * CW
        one = cairo.ImageSurface(cairo.FORMAT_RGB24, 600, 900); oc = cairo.Context(one)
        oc.set_source_rgb(*hexc(st["bg"])); oc.paint(); kid(oc, st, e)
        c.save(); c.rectangle(x + 5, 5, CW - 10, 360); c.clip(); c.translate(x + CW / 2, 185); c.scale(1.2, 1.2); c.translate(-304, -290)
        c.set_source_surface(one, 0, 0); c.paint(); c.restore()
        c.save(); c.rectangle(x + 5, 375, CW - 10, 360); c.clip(); c.set_source_rgb(*hexc(st["bg"])); c.paint()
        c.translate(x + CW / 2 - 20, 575); c.scale(1.25, 1.25); A = Art(c, st["ol"], st["olc"]); side_head(c, A, 0, 0, st, e); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(32)
        ext = c.text_extents(lab); c.move_to(x + CW / 2 - ext[2] / 2, 785); c.show_text(lab)
    out.write_to_png("/home/claude/Kid Faces Front and Side.png")
