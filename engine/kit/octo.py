"""Cartoon octopus for the clean-look Shorts: friendly, 8 wiggly tapered arms, optional X-ray of its 3 hearts."""
import math, random
import cairocffi as cairo
from styles import Art, dark
from bro import H_, OLC

ORANGE = H_("#ff7a59")
ORANGE_D = H_("#d9503a")

def heart_path(c, x, y, s):
    c.move_to(x, y + 0.35 * s)
    c.curve_to(x - 1.1 * s, y - 0.35 * s, x - 0.55 * s, y - 1.0 * s, x, y - 0.45 * s)
    c.curve_to(x + 0.55 * s, y - 1.0 * s, x + 1.1 * s, y - 0.35 * s, x, y + 0.35 * s)
    c.close_path()

def heart(c, x, y, s, col="#ff3b5c", ol=6):
    A = Art(c, ol, OLC)
    A.shape(lambda q: heart_path(q, x, y, s), H_(col))
    c.save(); c.set_source_rgba(1, 1, 1, 0.55); c.translate(x - 0.42 * s, y - 0.55 * s); c.scale(0.18 * s, 0.11 * s)
    c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()

def arm(c, x0, y0, ang, L, w0, t, ph, col, curl=1.0, suckers=True):
    """Tapered arm from (x0,y0) heading ang (radians, 0 = down) with a travelling wiggle."""
    pts = []
    n = 18
    for i in range(n + 1):
        u = i / n
        a = ang + curl * 0.9 * u * u * math.sin(ph) + 0.35 * math.sin(t * 3.2 + ph + u * 4.0) * u
        if i == 0: x, y = x0, y0
        else: x += math.sin(a) * L / n; y += math.cos(a) * L / n
        pts.append((x, y, a))
    for outline in (True, False):
        for i in range(n):
            u = i / n
            w = w0 * (1 - 0.82 * u)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(pts[i][0], pts[i][1]); c.line_to(pts[i + 1][0], pts[i + 1][1])
            if outline: c.set_source_rgb(*OLC); c.set_line_width(w + 12)
            else: c.set_source_rgb(*col); c.set_line_width(w)
            c.stroke()
    if suckers:
        for i in range(2, n, 2):
            u = i / n; w = w0 * (1 - 0.82 * u)
            x, y, a = pts[i]
            nx, ny = math.cos(a), -math.sin(a)
            r = max(3, w * 0.16)
            c.arc(x + nx * w * 0.28, y + ny * w * 0.28, r, 0, 6.3); c.set_source_rgb(*H_("#ffd2c2")); c.fill()
    return pts[-1]

def octo(c, x, y, s, t, mood="happy", xray=0.0, beat=(1, 1, 1), stop_mid=False, col=None, look=(0, 0),
         arm_spread=1.0, squash=0.0, camo=0.0, glow_arms=0.0):
    """x,y = centre of the head (mantle). s = scale (1 = head about 300 px wide)."""
    col = col or ORANGE
    c.save(); c.translate(x, y); c.scale(s * (1 + 0.12 * squash), s * (1 - 0.18 * squash))
    A = Art(c, 10, OLC)
    # arms first (behind the head)
    base = [(-150, 120), (-105, 145), (-55, 160), (-15, 165), (15, 165), (55, 160), (105, 145), (150, 120)]
    angs = [-1.45, -1.0, -0.55, -0.18, 0.18, 0.55, 1.0, 1.45]
    tips = []
    for i, ((bx, by), a) in enumerate(zip(base, angs)):
        tip = arm(c, bx, by, a * arm_spread, 300, 70, t, i * 0.9, col, curl=(-1.0 if bx < 0 else 1.0) * 0.8)
        tips.append(tip)
    if glow_arms > 0:   # the 8 "mini-brains", one in each arm
        for (bx, by), a in zip(base, angs):
            gx = bx + math.sin(a * arm_spread) * 110; gy = by + math.cos(a * arm_spread) * 110
            r = 24 * glow_arms
            g = cairo.RadialGradient(gx, gy, 0, gx, gy, r * 2.2); g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.9 * glow_arms); g.add_color_stop_rgba(1, 1, 0.9, 0.3, 0)
            c.set_source(g); c.arc(gx, gy, r * 2.2, 0, 6.3); c.fill()
            A.ell(gx, gy, r, r * 0.8, H_("#ffd23f"))
    # mantle (head)
    A.poly([(-165, 125), (-185, -60), (-140, -230), (0, -290), (140, -230), (185, -60), (165, 125), (0, 150)], col, smooth=True)
    c.save(); c.translate(-85, -200); c.rotate(-0.5); c.scale(50, 24); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
    if camo > 0:   # rock-coloured blotches fade in
        rnd = random.Random(3)
        for i in range(14):
            bx, by, r = rnd.uniform(-150, 150), rnd.uniform(-250, 110), rnd.uniform(18, 40)
            c.set_source_rgba(0.42, 0.38, 0.34, 0.75 * camo); c.arc(bx, by, r, 0, 6.3); c.fill()
    if xray > 0:   # see-through window showing the three hearts
        c.save(); c.push_group()
        A.poly([(-135, -40), (-140, -150), (-90, -235), (0, -262), (90, -235), (140, -150), (135, -40), (0, -25)], H_("#ffe6de"), smooth=True)
        # gills
        for gx in (-95, 95):
            for k in range(5):
                c.set_source_rgb(*H_("#ff9db0")); c.set_line_width(10); c.set_line_cap(1)
                c.move_to(gx, -170 + k * 22); c.line_to(gx + (34 if gx > 0 else -34), -184 + k * 22); c.stroke()
        b0, b1, b2 = beat
        heart(c, -62, -105, 34 * b0, "#ff3b5c", 5)                      # branchial heart
        heart(c, 62, -105, 34 * b2, "#ff3b5c", 5)                       # branchial heart
        heart(c, 0, -170, 54 * b1, "#9aa0ad" if stop_mid else "#ff3b5c", 6)   # systemic heart
        c.pop_group_to_source(); c.paint_with_alpha(xray); c.restore()
    # eyes
    for ex in (-62, 62):
        A.ell(ex, 15, 40, 46, H_("#ffffff"))
        A.ell(ex + 10 * look[0], 20 + 10 * look[1], 19, 23, OLC, ol=False)
        A.ell(ex + 10 * look[0] - 7, 12 + 10 * look[1], 7, 7, H_("#ffffff"), ol=False)
        if mood == "tired":
            A.poly([(ex - 44, -10), (ex + 44, -10), (ex + 44, 20), (ex - 44, 20)], col, ol=False)
            c.set_source_rgb(*OLC); c.set_line_width(8); c.move_to(ex - 42, 18); c.line_to(ex + 42, 18); c.stroke()
    # mouth
    c.set_source_rgb(*OLC); c.set_line_width(9); c.set_line_cap(1)
    if mood == "happy":
        c.arc(0, 75, 24, 0.2, math.pi - 0.2); c.stroke()
    elif mood == "shocked":
        A.ell(0, 92, 16, 20, H_("#6b1d2a"))
    elif mood == "tired":
        c.move_to(-18, 92); c.curve_to(-6, 84, 6, 100, 18, 92); c.stroke()
    else:
        c.move_to(-20, 88); c.line_to(20, 88); c.stroke()
    # cheeks
    for ex in (-105, 105):
        c.set_source_rgba(1, 0.4, 0.45, 0.45); c.arc(ex, 70, 20, 0, 6.3); c.fill()
    c.restore()
