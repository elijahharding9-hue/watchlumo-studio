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

def draw_hair(A, hx, hy, hr, style, hc, shade=True):
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    if style in ("messy", "bun", "long"):
        pts = [P(-1.02, 0.05), P(-1.05, -0.55), P(-0.6, -1.02), P(0, -1.12), P(0.6, -1.05), P(1.05, -0.6), P(1.02, 0.05),
               P(0.78, -0.3), P(0.62, -0.16), P(0.3, -0.42), P(0.05, -0.2), P(-0.25, -0.45), P(-0.6, -0.2), P(-0.8, -0.35)]
        if style == "bun":
            A.ell(hx, hy - hr * 1.15, hr * 0.32, hr * 0.28, hc)
        if style == "long":   # side curtains over the ears
            for sg in (-1, 1):
                A.poly([P(sg * 0.7, -0.6), P(sg * 1.1, -0.3), P(sg * 1.16, 0.9), P(sg * 0.86, 1.0), P(sg * 0.82, 0.1)], hc, smooth=True)
        A.poly(pts, hc, smooth=True)
    elif style == "bob":
        A.poly([P(-1.12, 0.62), P(-1.16, -0.4), P(-0.7, -1.04), P(0, -1.14), P(0.7, -1.04), P(1.16, -0.4), P(1.12, 0.62),
                P(0.86, 0.66), P(0.84, -0.1), P(0.6, -0.36), P(0.1, -0.44), P(-0.2, -0.3), P(-0.62, -0.38), P(-0.84, -0.1), P(-0.86, 0.66)], hc, smooth=True)
    elif style == "buzz":
        A.poly([P(-1.0, -0.15), P(-0.9, -0.7), P(-0.45, -1.0), P(0, -1.04), P(0.45, -1.0), P(0.9, -0.7), P(1.0, -0.15),
                P(0.82, -0.36), P(0.4, -0.48), P(0, -0.5), P(-0.4, -0.48), P(-0.82, -0.36)], hc, smooth=True)
    elif style == "curly":
        for k in range(11):
            ang = math.radians(195 + k * 15); r = 0.98
            A.ell(hx + hr * r * math.cos(ang), hy + hr * 0.95 * math.sin(ang) - hr * 0.05, hr * 0.3, hr * 0.3, hc)
        A.ell(hx, hy - hr * 0.62, hr * 0.85, hr * 0.42, hc, ol=False)
        for k in range(5):
            A.ell(hx + hr * (-0.5 + k * 0.25), hy - hr * 0.38, hr * 0.17, hr * 0.15, hc, ol=False)
    elif style == "spiky":
        pts = [P(-1.02, 0.0), P(-1.2, -0.5), P(-0.85, -0.6), P(-0.95, -1.05), P(-0.45, -0.9), P(-0.25, -1.35), P(0.1, -0.98),
               P(0.45, -1.3), P(0.55, -0.88), P(1.05, -0.98), P(0.9, -0.55), P(1.2, -0.38), P(1.02, 0.0),
               P(0.75, -0.3), P(0.45, -0.2), P(0.2, -0.38), P(-0.1, -0.22), P(-0.4, -0.38), P(-0.7, -0.2)]
        A.poly(pts, hc)
    if shade and style not in ("curly",):
        A.ell(hx - hr * 0.35, hy - hr * 0.78, hr * 0.28, hr * 0.08, tuple(min(1, v * 1.35) for v in hc), ol=False)

def back_shoe(A, fx, g, shoe, sole, k=1.0):
    A.poly([(fx - 26 * k, g - 34 * k), (fx + 26 * k, g - 34 * k), (fx + 32 * k, g - 6), (fx + 30 * k, g + 4), (fx - 30 * k, g + 4), (fx - 32 * k, g - 6)], shoe, smooth=True)
    A.poly([(fx - 9 * k, g - 36 * k), (fx + 9 * k, g - 36 * k), (fx + 8 * k, g - 18 * k), (fx - 8 * k, g - 18 * k)], dark(shoe, 0.8))
    A.poly([(fx - 32 * k, g - 2), (fx + 32 * k, g - 2), (fx + 32 * k, g + 10), (fx - 32 * k, g + 10)], sole)

def draw_back_hair(A, hx, hy, hr, style, hc):
    """Back of the head: hair covers it, with the style's own outline and a bit of neck skin showing for short hair."""
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    hl = tuple(min(1, v * 1.3) for v in hc)
    if style == "bald":
        A.poly([P(-1.0, 0.1), P(-0.9, 0.6), P(0, 0.75), P(0.9, 0.6), P(1.0, 0.1), P(0.8, 0.35), P(0, 0.45), P(-0.8, 0.35)], hc, smooth=True); return
    if style in ("long",):
        A.poly([P(-1.04, -0.2), P(-1.0, -0.8), P(0, -1.12), P(1.0, -0.8), P(1.04, -0.2), P(1.16, 1.3), P(0, 1.42), P(-1.16, 1.3)], hc, smooth=True)
    elif style == "curly":
        import math as _m
        for k in range(14):
            a_ = _m.radians(k * 360 / 14)
            A.ell(hx + hr * 0.82 * _m.cos(a_), hy + hr * 0.8 * _m.sin(a_) - hr * 0.08, hr * 0.32, hr * 0.32, hc)
        A.ell(hx, hy - hr * 0.08, hr * 0.85, hr * 0.82, hc, ol=False)
    elif style == "spiky":
        A.poly([P(-1.02, 0.4), P(-1.2, -0.4), P(-0.9, -0.6), P(-1.0, -1.05), P(-0.45, -0.92), P(-0.2, -1.35), P(0.15, -0.98), P(0.5, -1.3),
                P(0.6, -0.9), P(1.05, -1.0), P(0.92, -0.55), P(1.2, -0.38), P(1.02, 0.4), P(0.5, 0.62), P(0, 0.66), P(-0.5, 0.62)], hc)
    else:   # messy, buzz, bun, short, slick, pixie, ponytail, shoulder...
        low = 0.62 if style not in ("buzz",) else 0.45
        A.poly([P(-1.02, 0.3), P(-1.06, -0.5), P(-0.6, -1.04), P(0, -1.14), P(0.6, -1.04), P(1.06, -0.5), P(1.02, 0.3),
                P(0.7, low), P(0.3, low + 0.08), P(0, low + 0.02), P(-0.3, low + 0.08), P(-0.7, low)], hc, smooth=True)
        if style == "bun":
            A.ell(hx, hy - hr * 0.8, hr * 0.34, hr * 0.3, hc)
    A.ell(hx - hr * 0.2, hy - hr * 0.76, hr * 0.3, hr * 0.08, hl, ol=False)

def kid(ctx, st, exp="idle", view="front", pose=None):
    back = view == "back"; tq = view == "3q"
    real_ctx = None
    if pose and pose.get("arms_only"):   # draw only the in-front arms onto ctx (used to layer hugs over another character)
        real_ctx = ctx; ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
    """st: style dict. Stance: weight on viewer-left leg, right hand in pocket, left arm relaxed bent."""
    A = Art(ctx, st["ol"], st["olc"]); g = 850; cx = 300
    hr = st["head"]; body_top = g - st["leg"] - st["torso"]
    hipL, hipR = (cx - 30, g - st["leg"]), (cx + 30, g - st["leg"])   # level hips
    shL, shR = (cx - 64, body_top + 34), (cx + 64, body_top + 34)
    sk, hood, hood2, pants, shoe, sole = st["skin"], st["top"], st["top2"], st["pants"], st["shoe"], st["sole"]
    lw = st["limb"]
    if tq:
        shR = (shR[0] - 22, shR[1]); shL = (shL[0] + 4, shL[1])
    ctx.save()
    if tq:   # three-quarter: body turned toward the viewer's right, so it reads narrower
        ctx.translate(cx, 0); ctx.scale(0.82, 1); ctx.translate(-cx, 0)
    legs = (pose or {}).get("legs")
    walk_feet = {}
    drop = 0
    shorts = st.get("shorts")          # swim shorts / shorts: bare legs (+ bare feet if st["barefoot"])
    if shorts:
        pants = st["skin"]
        if st.get("barefoot"): shoe, sole = st["skin"], dark(st["skin"], 0.85)
    if legs == "surf":
        drop = st["leg"] * 0.22; hy_ = hipL[1] + drop
        for sg, col in ((1, dark(pants, 0.88)), (-1, pants)):
            kn = (cx + sg * 62, hy_ + (g - hy_) * 0.48)
            A.limb([(cx + sg * 30, hy_), kn, (cx + sg * 70, g - 18)], lw * 1.05, col)
    elif legs in ("sit", "crouch"):
        # front view, knees bent: hips drop; thighs come toward the camera (short), shins go down to the feet
        drop = st["leg"] * (0.42 if legs == "sit" else 0.55)
        hy_ = hipL[1] + drop
        if legs == "sit":
            for sg, col in ((1, dark(pants, 0.88)), (-1, pants)):
                A.limb([(cx + sg * 34, hy_), (cx + sg * 40, hy_ + 26)], lw * 1.25, col)        # thigh, foreshortened
                A.ell(cx + sg * 40, hy_ + 30, lw * 0.72, lw * 0.62, col)                     # knee
                A.limb([(cx + sg * 40, hy_ + 34), (cx + sg * 42, g - 18)], lw, col)          # shin
        else:
            for sg, col in ((1, dark(pants, 0.88)), (-1, pants)):
                kn = (cx + sg * 92, hy_ - 30)
                A.limb([(cx + sg * 30, hy_), kn], lw * 1.1, col)                             # thigh out to the knee
                A.limb([kn, (cx + sg * 58, g - 18)], lw, col)                               # shin down to the foot
    elif legs == "kick":   # one leg flung up (falling, tripping, kicking)
        A.limb([(cx - 30, hipL[1]), (cx - 42, g - 18)], lw * 1.0, pants)
        kn = (cx + 96, hipR[1] - 34); ft = (cx + 178, hipR[1] + 40)
        A.limb([(cx + 30, hipR[1]), kn, ft], lw * 1.0, dark(pants, 0.88))
        ctx.save(); ctx.translate(*ft); ctx.rotate(math.radians(-55))
        A.poly([(-30, -34), (8, -36), (46, -10), (46, 4), (-40, 4), (-40, -16)], shoe, smooth=True)
        A.poly([(-42, -4), (48, -4), (48, 10), (-42, 10)], sole); ctx.restore()
    elif legs == "walk":
        # front/3q walk: each foot lifts and swings in turn, knee bends; the other leg stays planted
        ph = (pose or {}).get("walkph", 0.0)
        for sg, col, off in ((1, dark(pants, 0.88), 0.0), (-1, pants, math.pi)):
            lift = max(0.0, math.sin(ph + off)); fwd = math.cos(ph + off)
            fy_ = g - 18 - lift * st["leg"] * 0.38
            fx_ = cx + sg * (42 + 6 * fwd)
            kn = (cx + sg * (38 + 22 * lift), hipL[1] + (fy_ - hipL[1]) * 0.5 - lift * 18)
            A.limb([(cx + sg * 30, hipL[1]), kn, (fx_, fy_)], lw * 1.0, col)
            walk_feet[sg] = (fx_, -lift * st["leg"] * 0.38)
    else:
        # back leg (relaxed, knee in, foot out)
        # relaxed leg: knee drifts in a little, foot steps out
        A.limb([(cx + 30, hipR[1]), (cx + 42, g - 18)], lw * 1.0, dark(pants, 0.88))
        # standing leg: straight, foot under the hip
        A.limb([(cx - 30, hipL[1]), (cx - 42, g - 18)], lw * 1.0, pants)
    if shorts:   # the shorts over the top of the bare legs
        sc_ = shorts
        if legs == "crouch":
            hy_ = hipL[1] + drop
            for sg in (1, -1):
                kn = (cx + sg * 92, hy_ - 30)
                A.limb([(cx + sg * 30, hy_), (cx + sg * 30 + (kn[0] - cx - sg * 30) * 0.7, hy_ + (kn[1] - hy_) * 0.7)], lw * 1.3, sc_)
        elif legs == "surf":
            hy_ = hipL[1] + drop
            for sg in (1, -1):
                A.limb([(cx + sg * 30, hy_ - 30), (cx + sg * 50, hy_ + (g - hy_) * 0.34)], lw * 1.3, sc_)
        elif legs not in ("sit", "kick"):
            for sg, (hx_, hy0) in ((1, hipR), (-1, hipL)):
                A.limb([(cx + sg * 30, hy0), (cx + sg * 35, hy0 + (g - hy0) * 0.38)], lw * 1.28, sc_)
        A.poly([(cx - 64, hipL[1] - 14 + drop), (cx + 64, hipR[1] - 14 + drop), (cx + 64, hipR[1] + 16 + drop), (cx - 64, hipL[1] + 16 + drop)], sc_)
    if back:   # seen from behind: heels, not toes
        for fx in (cx + 42, cx - 42):
            A.poly([(fx - 26, g - 34), (fx + 26, g - 34), (fx + 32, g - 6), (fx + 30, g + 4), (fx - 30, g + 4), (fx - 32, g - 6)], shoe, smooth=True)
            A.poly([(fx - 9, g - 36), (fx + 9, g - 36), (fx + 8, g - 18), (fx - 8, g - 18)], dark(shoe, 0.8))          # heel tab
            A.poly([(fx - 32, g - 2), (fx + 32, g - 2), (fx + 32, g + 10), (fx - 32, g + 10)], sole)
    for fx, f in (((cx - 58, -1),) if legs == "kick" else () if back else (((cx + 62, 1), (cx - 34, 1)) if tq else ((cx + 58, 1), (cx - 58, -1)))):
        sh_ = [(-30, -34), (8, -36), (46, -10), (46, 4), (-40, 4), (-40, -16)]
        so_ = [(-42, -4), (48, -4), (48, 10), (-42, 10)]
        sg_ = 1 if fx > cx else -1; gy = g
        if walk_feet: fx = walk_feet[sg_][0] + sg_ * 16; gy = g + walk_feet[sg_][1]
        A.poly([(fx + f * x - (12 * f), gy + y) for x, y in sh_], shoe, smooth=True)
        A.poly([(fx + f * x - (12 * f), gy + y) for x, y in so_], sole)
    ctx.save(); ctx.translate(0, drop)    # everything above the hips sits lower when sitting/crouching
    if st.get("hstyle") == "long":      # back hair sits behind the body
        bhx, bhy = cx + 4, body_top - hr * 0.86
        A.poly([(bhx - hr * 1.1, bhy - hr * 0.4), (bhx + hr * 1.1, bhy - hr * 0.4), (bhx + hr * 1.08, bhy + hr * 1.3), (bhx - hr * 1.08, bhy + hr * 1.3)], st["hair"], smooth=True)
    # arms first (behind the shoulder caps)
    shL, shR = (cx - 78, body_top + 58), (cx + 78, body_top + 58)
    ax = st.get("arm_ext", 40); hand = (cx - 88, body_top + st["torso"] + ax); handR = (cx + 88, body_top + st["torso"] + ax)
    outfit = st.get("outfit", "hoodie")
    L1, L2 = st["torso"] * 0.56, st["torso"] * 0.55
    def arm(side, a1, a2, near_col, prop=None):
        """side -1 = viewer-left arm, +1 = viewer-right. Angles in degrees from straight down; + swings outward/up."""
        sh = shL if side < 0 else shR
        r1, r2 = math.radians(a1), math.radians(a2)
        el = (sh[0] + side * L1 * math.sin(r1), sh[1] + L1 * math.cos(r1))
        hd = (el[0] + side * L2 * math.sin(r2), el[1] + L2 * math.cos(r2))
        if outfit == "tee":
            A.limb([sh, el, hd], lw * 0.9, sk if side < 0 else dark(sk, 0.95))
            mid = (sh[0] + (el[0] - sh[0]) * 0.6, sh[1] + (el[1] - sh[1]) * 0.6)
            A.limb([sh, mid], lw + 8, near_col)
        else:
            A.limb([sh, el, hd], lw, near_col)
        if prop == "phone_ear":   # phone held up to the ear
            A.poly([(hd[0] - 4, hd[1] - 46), (hd[0] + 22, hd[1] - 44), (hd[0] + 20, hd[1] + 30), (hd[0] - 6, hd[1] + 28)], hexc("#22232b"))
        if prop == "phone_text":  # phone held flat in both hands, screen toward the face
            px = hd[0] - side * 20
            A.poly([(px - 26, hd[1] - 22), (px + 26, hd[1] - 22), (px + 26, hd[1] + 22), (px - 26, hd[1] + 22)], hexc("#22232b"))
            A.ell(px, hd[1], 6, 6, hexc("#555a66"), ol=False)
        if prop == "phone":
            A.poly([(hd[0] - 22, hd[1] - 74), (hd[0] + 22, hd[1] - 74), (hd[0] + 22, hd[1] + 6), (hd[0] - 22, hd[1] + 6)], hexc("#22232b"))   # back of the phone
            A.ell(hd[0] - 10, hd[1] - 62, 5, 5, hexc("#555a66"), ol=False)                                                               # camera dot
        A.ell(hd[0], hd[1] + 6, lw * 0.62 * (1.15 if st.get('gloves') else 1), lw * 0.7 * (1.15 if st.get('gloves') else 1), st.get('gloves') or sk)
    P_ = dict(pose or {}); front_arms = []
    for side, key, col in ((-1, "L", hood), (1, "R", dark(hood, 0.92))):
        spec = P_.get(key)
        if spec == "hide":   # drawn separately (e.g. a hug arm layered over someone else)
            continue
        if spec is None:   # resting arm (the locked idle look)
            el = (cx + side * 86, body_top + st["torso"] * 0.55); hd = hand if side < 0 else handR
            sh = shL if side < 0 else shR
            if outfit == "tee":
                A.limb([sh, el, hd], lw * 0.9, sk if side < 0 else dark(sk, 0.95)); A.limb([sh, (cx + side * 82, body_top + 100)], lw + 8, col)
            else:
                A.limb([sh, el, hd], lw, col)
            A.ell(hd[0], hd[1] + 6, lw * 0.62 * (1.15 if st.get('gloves') else 1), lw * 0.7 * (1.15 if st.get('gloves') else 1), st.get('gloves') or sk)
        elif spec[2]:
            front_arms.append((side, spec, col))
        else:
            arm(side, spec[0], spec[1], col, spec[3] if len(spec) > 3 else None)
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
    if tq:
        ctx.save(); ctx.translate(18, 0)
    if back:
        if outfit in ("hoodie", "jumper"):
            A.poly([(cx - 56, hipL[1] - 8), (cx + 56, hipR[1] - 8), (cx + 54, hipR[1] + 8), (cx - 54, hipL[1] + 8)], hood2 if outfit == "hoodie" else dark(hood, 0.85), smooth=True)
        if outfit == "hoodie":   # hood lying on the back
            A.poly([(cx - 52, bt + 4), (cx + 52, bt + 4), (cx + 44, bt + 70), (cx, bt + 96), (cx - 44, bt + 70)], dark(hood, 0.9), smooth=True)
            A.poly([(cx - 34, bt + 10), (cx + 34, bt + 10), (cx + 26, bt + 56), (cx, bt + 72), (cx - 26, bt + 56)], hood2, smooth=True)
        elif outfit == "jacket":
            c = ctx; c.set_source_rgb(*st["olc"]); c.set_line_width(4); c.move_to(cx, bt + 30); c.line_to(cx, hipR[1] + 6); c.stroke()
        if st.get("role"):
            from wardrobe import back_torso
            back_torso(ctx, A, st, cx, bt, st["torso"], hipL[1], g)
    elif outfit == "hoodie":
        A.poly([(cx - 56, hipL[1] - 8), (cx + 56, hipR[1] - 8), (cx + 54, hipR[1] + 8), (cx - 54, hipL[1] + 8)], hood2, smooth=True)  # waistband
        A.poly([(cx - 34, bt + st["torso"] * 0.55), (cx + 34, bt + st["torso"] * 0.55), (cx + 42, bt + st["torso"] * 0.8), (cx - 42, bt + st["torso"] * 0.8)], dark(hood, 0.8))  # pocket
        A.poly([(cx - 46, bt + 2), (cx + 46, bt + 2), (cx + 26, bt + 26), (cx - 26, bt + 26)], hood2, smooth=True)
        for dx in (-14, 14):
            A.limb([(cx + dx, bt + 22), (cx + dx + 2, bt + 62)], 5, hexc(st["string"]))
    elif outfit == "jumper":
        A.poly([(cx - 56, hipL[1] - 8), (cx + 56, hipR[1] - 8), (cx + 54, hipR[1] + 8), (cx - 54, hipL[1] + 8)], dark(hood, 0.85), smooth=True)
        A.poly([(cx - 36, bt), (cx + 36, bt), (cx + 22, bt + 26), (cx - 22, bt + 26)], dark(hood, 0.85), smooth=True)
        A.poly([(cx - 26, bt + 1), (cx + 26, bt + 1), (cx + 14, bt + 16), (cx - 14, bt + 16)], sk, smooth=True)
        if st.get("necklace"):
            A.ell(cx, bt + 40, 9, 9, hexc(st["necklace"]))
    elif outfit == "bare":   # no top (swimming): belly button + the shorts' waistband over the hips
        A.ell(cx, bt + st["torso"] * 0.72, 5, 6, dark(sk, 0.7), ol=False)
        if st.get("shorts"):
            A.poly([(cx - 66, hipL[1] - 22), (cx + 66, hipR[1] - 22), (cx + 66, hipR[1] + 30), (cx - 66, hipL[1] + 30)], st["shorts"])
            A.limb([(cx, hipL[1] - 20), (cx + 4, hipL[1] + 6)], 4, dark(st["shorts"], 0.75))
    elif outfit == "tee":
        A.poly([(cx - 30, bt + 1), (cx + 30, bt + 1), (cx + 18, bt + 22), (cx - 18, bt + 22)], sk, smooth=True)   # round neck
        if st.get("logo"):
            A.ell(cx, bt + 90, 24, 24, hexc(st["logo"]))
    elif outfit == "jacket":
        A.poly([(cx - 20, bt + 2), (cx + 20, bt + 2), (cx + 22, hipR[1] + 6), (cx - 22, hipL[1] + 6)], hood2)     # shirt showing through
        c = ctx; c.set_source_rgb(*st["olc"]); c.set_line_width(4)
        for sgn in (-1, 1):
            c.move_to(cx + sgn * 20, bt + 2); c.line_to(cx + sgn * 22, hipR[1] + 6); c.stroke()
        A.poly([(cx - 46, bt + 2), (cx - 18, bt + 4), (cx - 22, bt + 40)], dark(hood, 0.85))                     # collar flaps
        A.poly([(cx + 46, bt + 2), (cx + 18, bt + 4), (cx + 22, bt + 40)], dark(hood, 0.85))
    if st.get("over_torso") and not back:
        st["over_torso"](ctx, A, st, cx, bt, st["torso"], hipL[1], g)
    if tq:
        ctx.restore()
    if real_ctx is not None:
        ctx = real_ctx; A = Art(ctx, st["ol"], st["olc"]); ctx.save()
        if tq: ctx.translate(cx, 0); ctx.scale(0.82, 1); ctx.translate(-cx, 0)
        ctx.translate(0, drop)
        for side, spec, col in front_arms:
            arm(side, spec[0], spec[1], col, spec[3] if len(spec) > 3 else None)
        ctx.restore(); return
    for side, spec, col in front_arms:   # arms that come in front of the body (crossed, holding things)
        arm(side, spec[0], spec[1], col, spec[3] if len(spec) > 3 else None)
    ctx.restore()   # sit/crouch drop (body)
    ctx.restore()   # three-quarter body scale
    ctx.save(); ctx.translate(0, drop)   # head drops with the body
    # neck + head (tilted)
    hx, hy = cx + 4, body_top - hr * 0.86
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(st["tilt"])); ctx.translate(-hx, -hy)
    if tq:
        A.ell(hx - hr * 0.72, hy + 8, hr * 0.17, hr * 0.22, sk)        # near ear, further round the head; far ear hidden
    else:
        A.ell(hx - hr * 0.95, hy + 6, hr * 0.17, hr * 0.22, sk)
        A.ell(hx + hr * 0.95, hy + 6, hr * 0.17, hr * 0.22, sk)
    A.ell(hx, hy, hr, hr * st["hsq"], sk)
    if st["shade"] and st.get("blush"):
        A.ell(hx + hr * 0.55, hy + hr * 0.35, hr * 0.28, hr * 0.18, hexc(st["blush"]), ol=False)
        A.ell(hx - hr * 0.55, hy + hr * 0.35, hr * 0.28, hr * 0.18, hexc(st["blush"]), ol=False)
    hc = st["hair"]
    if back:
        draw_back_hair(A, hx, hy, hr, st.get("hstyle", "messy"), hc)
    else:
        draw_hair(A, hx, hy, hr, st.get("hstyle", "messy"), hc, st["shade"])
        if tq:   # face slides toward the turned side; the far eye gets narrower
            ctx.save(); ctx.translate(hx + hr * 0.3, 0); ctx.scale(0.78, 1); ctx.translate(-hx, 0)
            face(ctx, A, hx, hy, hr, st, exp, hc); ctx.restore()
            ctx.set_source_rgb(*dark(sk, 0.7)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)   # small nose line, inside the face
            ctx.move_to(hx + hr * 0.36, hy + hr * 0.18); ctx.curve_to(hx + hr * 0.46, hy + hr * 0.26, hx + hr * 0.44, hy + hr * 0.36, hx + hr * 0.34, hy + hr * 0.36); ctx.stroke(); ctx.new_path()
            A.poly([(hx - hr * 1.0, hy - hr * 0.35), (hx - hr * 0.62, hy - hr * 0.42), (hx - hr * 0.66, hy + hr * 0.02), (hx - hr * 0.96, hy + hr * 0.28)], hc, smooth=True)   # hair round the turned-away side
            A.ell(hx - hr * 0.78, hy + hr * 0.14, hr * 0.14, hr * 0.2, sk)           # near ear
        else:
            face(ctx, A, hx, hy, hr, st, exp, hc)
    if st.get("over_head"):
        st["over_head"](ctx, A, st, hx, hy, hr)
    ctx.restore()
    ctx.restore()   # head drop

INKF = hexc("#1c1830"); MOUTH = hexc("#5a1620"); TONGUE = hexc("#ff7a8a")

NOSE = False   # grown-up look: small nose line on front-view faces
def face(ctx, A, hx, hy, hr, st, exp, hc):
    if NOSE:
        _m = ctx.get_matrix()
        if abs(_m[0]) / max(1e-6, abs(_m[3])) > .9:   # front view only (3/4 views already draw their own nose)
            ctx.set_source_rgba(*dark(st["skin"], 0.68), 1); ctx.set_line_width(max(3, hr * .05)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(hx + hr * .03, hy + hr * .16); ctx.curve_to(hx - hr * .09, hy + hr * .3, hx - hr * .06, hy + hr * .36, hx + hr * .07, hy + hr * .35); ctx.stroke(); ctx.new_path()
    er = hr * st["eye"]; ey = hy + hr * 0.08; bc = dark(hc, 0.8)
    def brows(inner, outer):          # y offsets (px, + = down) for inner/outer brow ends
        for sgn in (-1, 1):
            ex = hx + sgn * hr * 0.36
            if st.get("lashes") or st.get("softbrow"):   # adults + babies: thinner, arched brows
                o_ = A.ol; A.ol = 0
                A.limb([(ex - sgn * er * 1.0, hy - hr * 0.22 + inner + 2), (ex, hy - hr * 0.22 + (inner + outer) / 2 - 4), (ex + sgn * er * 1.2, hy - hr * 0.22 + outer + 5)], 7, dark(bc, 0.8))
                A.ol = o_
            else:
                A.limb([(ex - sgn * er * 0.9, hy - hr * 0.24 + inner), (ex + sgn * er * 0.9, hy - hr * 0.24 + outer)], 7, bc)
    def dot_eyes(scale=1.0, look=(0, 0)):
        for sgn in (-1, 1):
            ex = hx + sgn * hr * 0.36
            A.ell(ex + look[0], ey + look[1], er * 0.8 * scale, er * scale, INKF, ol=False)
            A.ell(ex + look[0] + er * 0.3, ey + look[1] - er * 0.35, er * 0.22, er * 0.22, (1, 1, 1), ol=False)
    def wide_eyes(pupil):
        for sgn in (-1, 1):
            ex = hx + sgn * hr * 0.36
            A.ell(ex, ey, er * 1.25, er * 1.55, (1, 1, 1))
            A.ell(ex, ey + er * 0.1, er * pupil, er * pupil * 1.15, INKF, ol=False)
            A.ell(ex + er * pupil * 0.35, ey - er * pupil * 0.3, er * 0.16, er * 0.16, (1, 1, 1), ol=False)
            if st.get("lashes"):
                stroke(lambda: (ctx.move_to(ex + sgn * er * 0.95, ey - er * 1.1), ctx.line_to(ex + sgn * er * 1.45, ey - er * 1.45)), 5, INKF)
    def stroke(fn, w=5, col=MOUTH):
        ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); fn(); ctx.stroke()
    my = hy + hr * 0.5
    if exp == "sleep":
        for sgn in (-1, 1):
            ex = hx + sgn * hr * 0.36
            stroke(lambda: (ctx.move_to(ex - er * 0.9, ey), ctx.curve_to(ex - er * 0.4, ey + er * 0.7, ex + er * 0.4, ey + er * 0.7, ex + er * 0.9, ey)), 6, INKF)
        brows(4, 4)
        A.ell(hx, my + hr * 0.06, hr * 0.08, hr * 0.06, MOUTH)
    elif exp == "unsure":      # raised brows, wobbly flat mouth (shrugs, "I don't know")
        dot_eyes(look=st.get("look", (0, 0))); brows(-16, -10)
        stroke(lambda: (ctx.move_to(hx - hr * 0.22, my + hr * 0.04), ctx.curve_to(hx - hr * 0.08, my - hr * 0.04, hx + hr * 0.08, my + hr * 0.1, hx + hr * 0.22, my + hr * 0.02)))
    elif exp == "idle":
        dot_eyes(look=st.get("look", (0, 0))); brows(0, -6)
        if st.get("lashes"):
            for sgn in (-1, 1):
                ex = hx + sgn * hr * 0.36
                stroke(lambda: (ctx.move_to(ex + sgn * er * 0.55, ey - er * 0.75), ctx.line_to(ex + sgn * er * 1.05, ey - er * 1.1)), 5, INKF)
        stroke(lambda: (ctx.move_to(hx - hr * 0.22, my), ctx.curve_to(hx - hr * 0.05, my + hr * 0.12, hx + hr * 0.2, my + hr * 0.1, hx + hr * 0.3, my - hr * 0.08)))
    elif exp == "happy":
        for sgn in (-1, 1):   # closed happy arcs
            ex = hx + sgn * hr * 0.36
            stroke(lambda: (ctx.move_to(ex - er, ey + er * 0.3), ctx.curve_to(ex - er * 0.5, ey - er * 0.9, ex + er * 0.5, ey - er * 0.9, ex + er, ey + er * 0.3)), 7, INKF)
        brows(-8, -4)
        def m(c):
            c.move_to(hx - hr * 0.34, my - hr * 0.06); c.line_to(hx + hr * 0.34, my - hr * 0.06)
            c.curve_to(hx + hr * 0.3, my + hr * 0.36, hx - hr * 0.3, my + hr * 0.36, hx - hr * 0.34, my - hr * 0.06); c.close_path()
        A.shape(m, MOUTH)
        ctx.save(); m(ctx); ctx.clip(); A.ell(hx, my + hr * 0.26, hr * 0.2, hr * 0.12, TONGUE, ol=False)
        ctx.rectangle(hx - hr * 0.3, my - hr * 0.06, hr * 0.6, hr * 0.08); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.restore()
    elif exp == "scared":
        wide_eyes(0.38); brows(-14, 6)
        # wobbly mouth
        stroke(lambda: (ctx.move_to(hx - hr * 0.26, my + hr * 0.06), ctx.curve_to(hx - hr * 0.13, my - hr * 0.06, hx - hr * 0.06, my + hr * 0.14, hx, my + hr * 0.04),
                        ctx.curve_to(hx + hr * 0.06, my - hr * 0.06, hx + hr * 0.13, my + hr * 0.14, hx + hr * 0.26, my + hr * 0.04)), 5)
        # sweat drop
        dx, dy = hx + hr * 0.74, hy - hr * 0.02
        A.shape(lambda c: (c.move_to(dx, dy - hr * 0.2), c.curve_to(dx + hr * 0.13, dy, dx + hr * 0.12, dy + hr * 0.14, dx, dy + hr * 0.14),
                           c.curve_to(dx - hr * 0.12, dy + hr * 0.14, dx - hr * 0.13, dy, dx, dy - hr * 0.2), c.close_path()), hexc("#8fd8ff"))
    elif exp == "shocked":
        wide_eyes(0.3); brows(*((-10, -8) if st.get("lashes") else (-22, -18)))
        A.ell(hx, my + hr * 0.06, hr * 0.14, hr * 0.2, MOUTH)
    elif exp == "angry":     # brows slammed down in the middle, flat frown
        dot_eyes(look=st.get("look", (0, 0))); brows(16, -8)
        stroke(lambda: (ctx.move_to(hx - hr * 0.24, my + hr * 0.12), ctx.curve_to(hx - hr * 0.1, my - hr * 0.02, hx + hr * 0.1, my - hr * 0.02, hx + hr * 0.24, my + hr * 0.12)), 6)
    elif exp == "smug":      # mischievous: half-lidded eyes, one brow up, sideways smirk
        for sgn in (-1, 1):
            ex = hx + sgn * hr * 0.36
            A.ell(ex + er * 0.2, ey + er * 0.15, er * 0.8, er * 0.85, INKF, ol=False)
            A.poly([(ex - er * 1.2, ey - er * 2), (ex + er * 1.2, ey - er * 2), (ex + er * 1.2, ey - er * 0.1), (ex - er * 1.2, ey - er * 0.1)], st["skin"], ol=False)
            stroke(lambda: (ctx.move_to(ex - er * 1.05, ey - er * 0.1), ctx.line_to(ex + er * 1.05, ey - er * 0.1)), 6, INKF)
        for sgn, (inn, out) in ((-1, (2, 4)), (1, (-14, -22))):
            ex = hx + sgn * hr * 0.36
            A.limb([(ex - sgn * er * 0.9, hy - hr * 0.24 + inn), (ex + sgn * er * 0.9, hy - hr * 0.24 + out)], 7, bc)
        stroke(lambda: (ctx.move_to(hx - hr * 0.2, my + hr * 0.04), ctx.curve_to(hx, my + hr * 0.12, hx + hr * 0.2, my + hr * 0.06, hx + hr * 0.3, my - hr * 0.1)), 6)
    elif exp == "tired":     # sleepy: heavy half-closed eyelids, droopy brows, big yawn
        for sgn in (-1, 1):
            ex = hx + sgn * hr * 0.36
            A.ell(ex, ey + er * 0.25, er * 0.75, er * 0.7, INKF, ol=False)
            A.poly([(ex - er * 1.2, ey - er * 2), (ex + er * 1.2, ey - er * 2), (ex + er * 1.2, ey + er * 0.15), (ex - er * 1.2, ey + er * 0.15)], st["skin"], ol=False)
            stroke(lambda: (ctx.move_to(ex - er * 1.05, ey + er * 0.15), ctx.curve_to(ex - er * 0.4, ey + er * 0.35, ex + er * 0.4, ey + er * 0.35, ex + er * 1.05, ey + er * 0.15)), 6, INKF)
        brows(-6, 10)
        A.ell(hx, my + hr * 0.16, hr * 0.17, hr * 0.24, MOUTH); A.ell(hx, my + hr * 0.28, hr * 0.1, hr * 0.07, TONGUE, ol=False)
    elif exp == "sad":
        for sgn in (-1, 1):   # droopy lids: inner end high, outer end low
            ex = hx + sgn * hr * 0.36
            ix, ox = ex - sgn * er * 1.1, ex + sgn * er * 1.1
            iy, oy = ey - er * 0.5, ey + er * 0.05
            A.ell(ex, ey + er * 0.1, er * 0.8, er, INKF, ol=False)
            A.poly([(ix, iy), (ox, oy), (ox, ey - er * 2), (ix, ey - er * 2)], st["skin"], ol=False)
            stroke(lambda: (ctx.move_to(ix, iy), ctx.line_to(ox, oy)), 6, INKF)
        brows(-12, 8)
        stroke(lambda: (ctx.move_to(hx - hr * 0.2, my + hr * 0.12), ctx.curve_to(hx - hr * 0.08, my - hr * 0.04, hx + hr * 0.08, my - hr * 0.04, hx + hr * 0.2, my + hr * 0.12)), 5)
        tx, ty = hx - hr * 0.5, ey + er * 1.9
        A.shape(lambda c: (c.move_to(tx, ty - hr * 0.08), c.curve_to(tx + hr * 0.09, ty + hr * 0.06, tx + hr * 0.07, ty + hr * 0.16, tx, ty + hr * 0.16),
                           c.curve_to(tx - hr * 0.07, ty + hr * 0.16, tx - hr * 0.09, ty + hr * 0.06, tx, ty - hr * 0.08), c.close_path()), hexc("#8fd8ff"))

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

if __name__ == "__main__":
    st = STYLES["A  Bold cartoon"]
    EXPS = [("happy", "Happy"), ("scared", "Scared"), ("shocked", "Shocked"), ("sad", "Sad")]
    CW, CH = 520, 560
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, CW * 2, (CH + 60) * 2)
    sc = cairo.Context(sheet); sc.set_source_rgb(1, 1, 1); sc.paint()
    for i, (e, lab) in enumerate(EXPS):
        one = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(one)
        c.set_source_rgb(*hexc(st["bg"])); c.paint(); kid(c, st, e)
        x, y = (i % 2) * CW, (i // 2) * (CH + 60)
        sc.save(); sc.rectangle(x + 6, y + 6, CW - 12, CH - 12); sc.clip()
        sc.translate(x + CW / 2, y + CH / 2); sc.scale(1.35, 1.35); sc.translate(-300, -330)
        sc.set_source_surface(one, 0, 0); sc.paint(); sc.restore()
        sc.set_source_rgb(0.1, 0.1, 0.15); sc.select_font_face("Poppins", 0, 1); sc.set_font_size(34)
        ext = sc.text_extents(lab); sc.move_to(x + CW / 2 - ext[2] / 2, y + CH + 38); sc.show_text(lab)
    sheet.write_to_png("/home/claude/Kid Expressions.png")
