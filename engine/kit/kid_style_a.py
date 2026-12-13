"""Three kid style options, same relaxed stance (weight on one leg, hand in pocket, head tilt)."""
import cairocffi as cairo, math

W, H = 600, 900

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def dark(c, k=0.72): return tuple(v * k for v in c)

def curve(ctx, pts):
    """Smooth path through points (Catmull-Rom -> bezier)."""
    ctx.move_to(*pts[0])
    p = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        ctx.curve_to(*c1, *c2, *p2)

class Art:
    def __init__(s, ctx, ol, olc): s.c, s.ol, s.olc = ctx, ol, olc
    def limb(s, pts, w, col):
        c = s.c; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if s.ol:
            curve(c, pts); c.set_source_rgb(*s.olc); c.set_line_width(w + 2 * s.ol); c.stroke()
        curve(c, pts); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    def shape(s, fn, col, ol=True):
        c = s.c; fn(c); c.set_source_rgb(*col)
        if s.ol and ol:
            c.fill_preserve(); c.set_source_rgb(*s.olc); c.set_line_width(s.ol); c.stroke()
        else: c.fill()
    def ell(s, x, y, rx, ry, col, ol=True):
        def f(c):
            c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        s.shape(f, col, ol)
    def poly(s, pts, col, ol=True, smooth=False):
        def f(c):
            if smooth: curve(c, pts + [pts[0]])
            else:
                c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
            c.close_path()
        s.shape(f, col, ol)

def kid(ctx, st):
    """st: style dict. Stance: weight on viewer-left leg, right hand in pocket, left arm relaxed bent."""
    A = Art(ctx, st["ol"], st["olc"]); g = 850; cx = 300
    hr = st["head"]; body_top = g - st["leg"] - st["torso"]
    hipL, hipR = (cx - 30, g - st["leg"]), (cx + 30, g - st["leg"])   # level hips
    shL, shR = (cx - 64, body_top + 34), (cx + 64, body_top + 34)
    sk, hood, hood2, pants, shoe, sole = st["skin"], st["top"], st["top2"], st["pants"], st["shoe"], st["sole"]
    lw = st["limb"]
    # back leg (relaxed, knee in, foot out)
    # relaxed leg: knee drifts in a little, foot steps out
    A.limb([(cx + 30, hipR[1]), (cx + 42, g - 18)], lw * 1.0, dark(pants, 0.88))
    # standing leg: straight, foot under the hip
    A.limb([(cx - 30, hipL[1]), (cx - 42, g - 18)], lw * 1.0, pants)
    for fx, f in ((cx + 58, 1), (cx - 58, -1)):
        sh_ = [(-30, -34), (8, -36), (46, -10), (46, 4), (-40, 4), (-40, -16)]
        so_ = [(-42, -4), (48, -4), (48, 10), (-42, 10)]
        A.poly([(fx + f * x - (12 * f), g + y) for x, y in sh_], shoe, smooth=True)
        A.poly([(fx + f * x - (12 * f), g + y) for x, y in so_], sole)
    # arms first (behind the shoulder caps)
    shL, shR = (cx - 78, body_top + 58), (cx + 78, body_top + 58)
    hand = (cx - 88, body_top + st["torso"] + 40); handR = (cx + 88, body_top + st["torso"] + 40)
    A.limb([shL, (cx - 86, body_top + st["torso"] * 0.55), hand], lw, hood)
    A.limb([shR, (cx + 86, body_top + st["torso"] * 0.55), handR], lw, dark(hood, 0.92))
    A.ell(hand[0], hand[1] + 6, lw * 0.62, lw * 0.7, sk)
    A.ell(handR[0], handR[1] + 6, lw * 0.62, lw * 0.7, sk)
    # torso: neck base -> sloping shoulders -> rounded shoulder caps -> body -> hips
    bt = body_top
    torso = [(cx - 34, bt), (cx + 34, bt), (cx + 70, bt + 14), (cx + 96, bt + 46), (cx + 66, bt + 74),
             (cx + 60, hipR[1] + 8), (cx - 60, hipL[1] + 8), (cx - 66, bt + 74), (cx - 96, bt + 46), (cx - 70, bt + 14)]
    A.poly(torso, hood, smooth=True)
    if st["shade"]:
        pass  # A.poly([(cx + 26, bt + 78), (cx + 58, bt + 80), (cx + 56, hipR[1] - 12), (cx + 28, hipR[1] - 12)], dark(hood, 0.86), ol=False)
    # sleeve seams show the shoulder
    for sgn in (-1, 1):
        c = ctx; c.set_source_rgb(*st["olc"]); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx + sgn * 60, bt + 22); c.curve_to(cx + sgn * 52, bt + 46, cx + sgn * 56, bt + 64, cx + sgn * 64, bt + 76); c.stroke()
    A.poly([(cx - 56, hipL[1] - 8), (cx + 56, hipR[1] - 8), (cx + 54, hipR[1] + 8), (cx - 54, hipL[1] + 8)], hood2, smooth=True)  # waistband
    A.poly([(cx - 34, bt + st["torso"] * 0.55), (cx + 34, bt + st["torso"] * 0.55), (cx + 42, bt + st["torso"] * 0.8), (cx - 42, bt + st["torso"] * 0.8)], dark(hood, 0.8))  # pocket
    # hood collar + strings
    A.poly([(cx - 46, bt + 2), (cx + 46, bt + 2), (cx + 26, bt + 26), (cx - 26, bt + 26)], hood2, smooth=True)
    for dx in (-14, 14):
        A.limb([(cx + dx, bt + 22), (cx + dx + 2, bt + 62)], 5, hexc(st["string"]))
    # neck + head (tilted)
    hx, hy = cx + 4, body_top - hr * 0.86
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(st["tilt"])); ctx.translate(-hx, -hy)
    A.ell(hx - hr * 0.95, hy + 6, hr * 0.17, hr * 0.22, sk)
    A.ell(hx + hr * 0.95, hy + 6, hr * 0.17, hr * 0.22, sk)
    A.ell(hx, hy, hr, hr * st["hsq"], sk)
    if st["shade"] and st.get("blush"):
        A.ell(hx + hr * 0.55, hy + hr * 0.35, hr * 0.28, hr * 0.18, hexc(st["blush"]), ol=False)
        A.ell(hx - hr * 0.55, hy + hr * 0.35, hr * 0.28, hr * 0.18, hexc(st["blush"]), ol=False)
    # hair: messy swoop
    hc = st["hair"]
    pts = [(hx - hr * 1.02, hy + hr * 0.05), (hx - hr * 1.05, hy - hr * 0.55), (hx - hr * 0.6, hy - hr * 1.02), (hx, hy - hr * 1.12),
           (hx + hr * 0.6, hy - hr * 1.05), (hx + hr * 1.05, hy - hr * 0.6), (hx + hr * 1.02, hy - hr * 0.05),
           (hx + hr * 0.78, hy - hr * 0.3), (hx + hr * 0.62, hy - hr * 0.16), (hx + hr * 0.3, hy - hr * 0.42),
           (hx + hr * 0.05, hy - hr * 0.2), (hx - hr * 0.25, hy - hr * 0.45), (hx - hr * 0.6, hy - hr * 0.2), (hx - hr * 0.8, hy - hr * 0.35)]
    A.poly(pts, hc, smooth=True)
    if st["shade"]:
        A.ell(hx - hr * 0.35, hy - hr * 0.78, hr * 0.28, hr * 0.08, tuple(min(1, v * 1.35) for v in hc), ol=False)
    # face
    er = hr * st["eye"]
    for ex in (-0.36, 0.36):
        A.ell(hx + hr * ex, hy + hr * 0.08, er * 0.8, er, (1, 1, 1) if st["white"] else hexc("#1c1830"), ol=st["white"])
        if st["white"]:
            A.ell(hx + hr * ex + er * 0.15, hy + hr * 0.1, er * 0.55, er * 0.7, hexc(st["iris"]), ol=False)
            A.ell(hx + hr * ex + er * 0.15, hy + hr * 0.1, er * 0.3, er * 0.38, hexc("#141020"), ol=False)
        A.ell(hx + hr * ex + er * 0.3, hy + hr * 0.08 - er * 0.35, er * 0.22, er * 0.22, (1, 1, 1), ol=False)
        # brows
        A.limb([(hx + hr * ex - er * 0.8, hy - hr * 0.22 - (6 if ex > 0 else 0)), (hx + hr * ex + er * 0.8, hy - hr * 0.26 - (10 if ex > 0 else 0))], 6, dark(hc, 0.8))
    # smirk
    ctx.set_source_rgb(*hexc("#3a1a1a")); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(hx - hr * 0.22, hy + hr * 0.5); ctx.curve_to(hx - hr * 0.05, hy + hr * 0.62, hx + hr * 0.2, hy + hr * 0.6, hx + hr * 0.3, hy + hr * 0.42); ctx.stroke()
    ctx.restore()

STYLES = {
    "A  Bold cartoon": dict(ol=6, olc=hexc("#1d1b33"), head=92, hsq=1.0, leg=300, torso=200, limb=40, tilt=-6, shade=True,
        skin=hexc("#f6c9a0"), top=hexc("#ff7a1a"), top2=hexc("#ffd23f"), string="#ffffff", pants=hexc("#2e6fe0"), shoe=hexc("#ff3b5c"), sole=hexc("#ffffff"),
        hair=hexc("#5a2e14"), blush=None, eye=0.17, white=False, iris="#2b6", badge="#2fd3a0", bg="#7fd3ff"),
    "B  Flat modern": dict(ol=0, olc=(0, 0, 0), head=88, hsq=1.02, leg=300, torso=205, limb=42, tilt=-5, shade=True,
        skin=hexc("#e9b48c"), top=hexc("#7b5cff"), top2=hexc("#43e0b2"), string="#ffe066", pants=hexc("#20305a"), shoe=hexc("#ffe066"), sole=hexc("#ffffff"),
        hair=hexc("#24160f"), blush="#ff8f8f", eye=0.2, white=True, iris="#5a3a20", badge="#ff6b9a", bg="#ffcf6b"),
    "C  Big-head chibi": dict(ol=5, olc=hexc("#3b2142"), head=128, hsq=0.95, leg=230, torso=170, limb=38, tilt=-7, shade=True,
        skin=hexc("#ffd7b5"), top=hexc("#22c55e"), top2=hexc("#ffffff"), string="#ff4d6d", pants=hexc("#ff9f1c"), shoe=hexc("#3a86ff"), sole=hexc("#ffffff"),
        hair=hexc("#ff6b1f"), blush="#ff8fa3", eye=0.24, white=True, iris="#2a7fff", badge="#ffd23f", bg="#ffb3d1"),
}

STYLES = {"A": STYLES["A  Bold cartoon"]}
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
ctx = cairo.Context(surf); ctx.set_source_rgb(1, 1, 1); ctx.paint()
for i, (name, st) in enumerate(STYLES.items()):
    ctx.save(); ctx.translate(i * W, 0)
    ctx.rectangle(6, 6, W - 12, H - 12); ctx.set_source_rgb(*hexc(st["bg"])); ctx.fill()
    ctx.save(); ctx.translate(W / 2, 852); ctx.scale(1, 0.12); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    kid(ctx, st); ctx.restore()
    continue
    ctx.set_source_rgb(0.1, 0.1, 0.15); ctx.select_font_face("Poppins", 0, 1); ctx.set_font_size(36)
    ext = ctx.text_extents(name); ctx.move_to(W / 2 - ext[2] / 2, H + 46); ctx.show_text(name)
    ctx.restore()
surf.write_to_png("/home/claude/Kid Style A.png")
