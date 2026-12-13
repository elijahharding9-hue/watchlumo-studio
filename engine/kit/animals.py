"""Pets, side view facing right: dog and cat, same bold-cartoon style."""
import math, sys
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import Art, hexc, dark, STYLES, INKF, MOUTH, TONGUE

OL, OLC = 6, STYLES["A  Bold cartoon"]["olc"]

import math as _m
GAIT = {"t": 0.0, "mode": "stand"}      # set by animate(); legs read it

def legs4(A, x, gy, col, far, h, w, spread):
    t, mode = GAIT["t"], GAIT["mode"]
    per = 0.7 if mode == "walk" else 0.42
    amp = _m.radians(24 if mode == "walk" else 34)
    # walk = trot (diagonal pairs); run = bound (front pair, back pair)
    ph = {"walk": (_m.pi, 0.0, 0.0, _m.pi), "run": (0.0, _m.pi, 0.3, _m.pi + 0.3)}.get(mode, (0, 0, 0, 0))
    for (dx, c), p in zip(((-spread + 10, far), (spread + 10, far), (-spread, col), (spread, col)), ph):
        hip = (x + dx, gy - h)
        if mode == "stand":
            A.limb([hip, (x + dx + 2, gy - 8)], w, c); A.ell(x + dx + 8, gy - 6, w * 0.62, w * 0.4, c); continue
        s_ = _m.sin(2 * _m.pi * t / per + p); a = amp * s_
        bend = _m.radians(50 if mode == "walk" else 45) * max(0.0, _m.cos(2 * _m.pi * t / per + p))
        L1, L2 = (h - 8) * 0.52, (h - 8) * 0.5
        knee = (hip[0] + L1 * _m.sin(a), hip[1] + L1 * _m.cos(a))
        paw = (knee[0] + L2 * _m.sin(a - bend), knee[1] + L2 * _m.cos(a - bend))
        A.limb([hip, knee, paw], w, c); A.ell(paw[0] + 8, paw[1] + 2, w * 0.62, w * 0.4, c)

def body_bob():
    t, mode = GAIT["t"], GAIT["mode"]
    if mode == "stand": return 0.0
    per = 0.7 if mode == "walk" else 0.42
    return (5 if mode == "walk" else 16) * abs(_m.sin(2 * _m.pi * t / per))

def dog(ctx, st, base=(300, 600), exp="idle"):
    A = Art(ctx, OL, OLC); x, gy = base; gy = gy - body_bob(); c1 = hexc(st["coat"]); c2 = hexc(st.get("patch", st["coat"])); far = dark(c1, 0.82)
    s = st.get("size", 1.0)
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s); ctx.translate(-x, -gy)
    # tail (wagging up)
    A.limb([(x - 100, gy - 150), (x - 136, gy - 190), (x - 142, gy - 232)], 18, c1)
    legs4(A, x, gy, c1, far, 120, 30, 72)
    A.ell(x, gy - 150, 118, 58, c1)                                     # body
    if st.get("patch"):
        A.ell(x - 30, gy - 168, 48, 30, c2, ol=False)
    if st.get("collar"):
        A.limb([(x + 82, gy - 196), (x + 104, gy - 150)], 14, hexc(st["collar"]))
        A.ell(x + 100, gy - 140, 10, 10, hexc("#ffd23f"))
    # head
    hx, hy = x + 120, gy - 230
    A.poly([(hx - 30, hy - 30), (hx - 70, hy - 18), (hx - 64, hy + 46), (hx - 40, hy + 30)], dark(c1, 0.8) if st.get("floppy", True) else c1, smooth=True)  # ear (far side, floppy)
    A.ell(hx, hy, 66, 60, c1)
    A.ell(hx + 60, hy + 22, 44, 30, c2 if st.get("patch") else tuple(min(1, v * 1.12) for v in c1))   # snout
    A.ell(hx + 100, hy + 10, 14, 11, INKF)                                # nose
    A.ell(hx + 14, hy - 12, 11, 14, INKF, ol=False); A.ell(hx + 18, hy - 18, 4, 4, (1, 1, 1), ol=False)
    if exp == "happy":
        A.shape(lambda c: (c.move_to(hx + 50, hy + 40), c.curve_to(hx + 66, hy + 70, hx + 96, hy + 64, hx + 100, hy + 36), c.close_path()), MOUTH)
        A.ell(hx + 74, hy + 58, 12, 14, TONGUE)
    else:
        ctx.set_source_rgb(*MOUTH); ctx.set_line_width(5); ctx.move_to(hx + 58, hy + 44); ctx.curve_to(hx + 70, hy + 52, hx + 86, hy + 50, hx + 96, hy + 40); ctx.stroke()
    # near ear (floppy) on top
    A.poly([(hx - 24, hy - 46), (hx - 4, hy - 50), (hx - 6, hy + 20), (hx - 34, hy + 30)], dark(c1, 0.75) if st.get("floppy", True) else c1, smooth=True)
    ctx.restore()

def cat(ctx, st, base=(300, 600), exp="idle"):
    A = Art(ctx, OL, OLC); x, gy = base; gy = gy - body_bob(); c1 = hexc(st["coat"]); far = dark(c1, 0.82)
    s = st.get("size", 1.0)
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s); ctx.translate(-x, -gy)
    A.limb([(x - 80, gy - 110), (x - 130, gy - 150), (x - 120, gy - 230), (x - 90, gy - 250)], 16, c1)   # tail curling up
    legs4(A, x, gy, c1, far, 90, 24, 56)
    A.ell(x, gy - 112, 92, 46, c1)
    if st.get("stripes"):
        ctx.save(); ctx.translate(x, gy - 112); ctx.scale(88, 42); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.save(); ctx.clip()
        o_ = A.ol; A.ol = 0
        for k in range(4):
            A.limb([(x - 54 + k * 30, gy - 160), (x - 48 + k * 30, gy - 126)], 10, dark(c1, 0.72))
        A.ol = o_; ctx.restore()
    hx, hy = x + 96, gy - 176
    for dx, col in ((-34, dark(c1, 0.8)), (14, c1)):                       # ears (triangles)
        A.poly([(hx + dx - 18, hy - 30), (hx + dx + 2, hy - 82), (hx + dx + 22, hy - 30)], col)
    A.ell(hx, hy, 54, 48, c1)
    A.ell(hx + 50, hy + 8, 8, 7, hexc("#ff8fa3"))                          # nose
    A.ell(hx + 16, hy - 6, 10, 14, hexc(st.get("eyes", "#7ee08a")), ol=True)
    A.ell(hx + 18, hy - 6, 3.5, 11, INKF, ol=False)
    ctx.set_source_rgb(*MOUTH); ctx.set_line_width(4)
    ctx.move_to(hx + 48, hy + 16); ctx.curve_to(hx + 44, hy + 26, hx + 36, hy + 26, hx + 32, hy + 20); ctx.stroke()
    ctx.set_source_rgb(*OLC); ctx.set_line_width(3)
    for k in (-1, 0, 1):                                                    # whiskers
        ctx.move_to(hx + 40, hy + 12 + k * 6); ctx.line_to(hx + 84, hy + 6 + k * 12); ctx.stroke()
    ctx.restore()

PETS = [
    ("Dog (brown)", dog, dict(coat="#b0743c", patch="#f2e2c8", collar="#e23b3b", size=0.9)),
    ("Dog (black)", dog, dict(coat="#2b2b33", patch="#f2f2f2", collar="#2e6fe0", size=0.85)),
    ("Cat (ginger)", cat, dict(coat="#f2913a", stripes=True)),
    ("Cat (grey)", cat, dict(coat="#9aa0aa", eyes="#ffd23f")),
]

if __name__ == "__main__":
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * 360, 520); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, (lab, fn, st) in enumerate(PETS):
        fn(c, st, (i * 360 + 165, 450))
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(26)
        e = c.text_extents(lab); c.move_to(i * 360 + 180 - e[2] / 2, 505); c.show_text(lab)
    out.write_to_png("/home/claude/Pets.png")
