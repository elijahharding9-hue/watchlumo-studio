"""Full-body actions: sit, crouch, cower, sleep (lying down), fall."""
import sys, math; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import kid, STYLES, hexc, Art, dark

def chair(ctx, cx, seat_y, w=150):
    A = Art(ctx, 6, hexc("#1d1b33")); col = hexc("#b07a45")
    A.poly([(cx - w * 0.55, seat_y - 230), (cx + w * 0.55, seat_y - 230), (cx + w * 0.55, seat_y + 10), (cx - w * 0.55, seat_y + 10)], dark(col, 0.85))   # back rest
    for sg in (-1, 1):
        A.limb([(cx + sg * w * 0.5, seat_y + 10), (cx + sg * w * 0.5, seat_y + 190)], 16, dark(col, 0.8))
    A.poly([(cx - w * 0.62, seat_y), (cx + w * 0.62, seat_y), (cx + w * 0.62, seat_y + 22), (cx - w * 0.62, seat_y + 22)], col)

def draw(ctx, name, st):
    if name == "Sitting":
        chair(ctx, 300, 850 - st["leg"] + st["leg"] * 0.42 + 6)
        kid(ctx, st, "idle", "front", dict(legs="sit"))
    elif name == "Crouching":
        kid(ctx, st, "idle", "front", dict(legs="crouch", L=(30, -20, True), R=(30, -20, True)))
    elif name == "Hiding (cower)":
        kid(ctx, st, "scared", "front", dict(legs="crouch", L=(150, -150, False), R=(150, -150, False)))
    elif name == "Sleeping":
        from side_face import side_head
        A = Art(ctx, 6, hexc("#1d1b33"))
        A.poly([(-20, 700), (640, 700), (640, 860), (-20, 860)], hexc("#7b5cff"))                      # mattress
        A.ell(130, 690, 130, 42, hexc("#ffffff"))                                                        # pillow
        A.poly([(200, 640), (300, 560), (520, 560), (640, 600), (640, 710), (200, 710)], hexc("#3fa7ff"), smooth=True)   # body under the blanket
        A.poly([(196, 640), (300, 566), (330, 600), (226, 676)], hexc("#ffffff"), smooth=True)          # sheet fold at the chest
        ctx.save(); ctx.translate(150, 630); ctx.rotate(math.radians(-90)); side_head(ctx, A, 0, 0, st, "sleep"); ctx.restore()   # lying on his back, nose up
        ctx.set_source_rgb(*hexc("#1d1b33")); ctx.select_font_face("Poppins", 0, 1)
        for k, (x, y, sz) in enumerate(((170, 470, 34), (210, 420, 44), (260, 360, 56))):
            ctx.set_font_size(sz); ctx.move_to(x, y); ctx.show_text("Z")
    elif name == "Falling":
        ctx.save(); ctx.translate(330, 700); ctx.rotate(math.radians(-28)); ctx.translate(-300, -700)
        kid(ctx, st, "shocked", "front", dict(legs="kick", L=(105, 140, False), R=(120, 160, False))); ctx.restore()
        ctx.set_source_rgb(*hexc("#1d1b33")); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(4):   # motion lines
            ctx.move_to(520 + k * 14, 220 + k * 70); ctx.line_to(580 + k * 14, 246 + k * 70); ctx.stroke()

if __name__ == "__main__":
    st = STYLES["A  Bold cartoon"]
    names = ["Sitting", "Crouching", "Hiding (cower)", "Sleeping", "Falling"]
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, len(names) * 400, 760); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, n in enumerate(names):
        c.save(); c.rectangle(i * 400, 0, 400, 700); c.clip(); c.translate(i * 400 + 200, 690); c.scale(0.62, 0.62); c.translate(-300, -850); draw(c, n, dict(st)); c.restore()
        c.set_source_rgb(1, 1, 1); c.rectangle(i * 400, 700, 400, 60); c.fill()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(28)
        e = c.text_extents(n); c.move_to(i * 400 + 200 - e[2] / 2, 742); c.show_text(n)
    out.write_to_png("/home/claude/Actions 2.png")
