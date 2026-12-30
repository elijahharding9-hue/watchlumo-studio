"""Round-head character v2: detailed 'illustrated' cast to match the reference (proper proportions, puffy hoodie with folds,
cuffs, drawstrings, fingered gloves, big glossy eyes, long legs, sneakers, accessories). Feet at (x, y); height 420 units at s=1."""
import math
import cairocffi as cairo
from rhstyle import hexc, lerp, cl, rr, poly, INK, ease

HEAD = (0.975, 0.97, 0.995); HSHADE = (0.80, 0.78, 0.93)
GLOVE = (0.985, 0.985, 1.0); GSHADE = (0.80, 0.80, 0.92)
EYE = hexc("#221d4f"); EYE2 = hexc("#4b4596")


def shade(c3, k): return tuple(max(0, min(1, v * k)) for v in c3)
def tint(c3, k): return tuple(v + (1 - v) * k for v in c3)


def smooth(c, pts, closed=True, tension=.5):
    """Catmull-Rom through pts -> cubic beziers"""
    n = len(pts); c.new_path(); c.move_to(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[0]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else pts[-1]
        k = tension / 3 * 2
        c.curve_to(p1[0] + (p2[0] - p0[0]) * k / 2, p1[1] + (p2[1] - p0[1]) * k / 2,
                   p2[0] - (p3[0] - p1[0]) * k / 2, p2[1] - (p3[1] - p1[1]) * k / 2, p2[0], p2[1])
    if closed: c.close_path()


def fs(c, col, w=4.5, a=1.0):
    w *= .8
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(w); c.set_line_join(1); c.stroke()


def tube(c, pts, w, col, ow=3.6):
    c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.set_source_rgba(*INK); c.set_line_width(w + ow * 2); c.stroke_preserve(); c.set_source_rgba(*col); c.set_line_width(w); c.stroke()


def glove(c, x, y, ang, side=1, curl=.3, k=1.0):
    """cartoon glove at the wrist (x, y), hand pointing along ang; side = thumb side"""
    c.save(); c.translate(x, y); c.rotate(ang - math.pi / 2); c.scale(k, k)
    for i, (fx, fl) in enumerate(((-9, 19), (-3, 23), (3.5, 22), (9.5, 18))):                    # fingers, slightly curled
        c.save(); c.translate(fx * 1.05, 18); c.rotate((i - 1.5) * .09 * side)
        rr(c, -4.6, 0, 4.6, fl * (1 - .3 * curl), 4.6); fs(c, GLOVE, 3.0); c.restore()
    c.new_path(); c.save(); c.translate(0, 13); c.scale(15.5, 14); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, GLOVE, 3.2)
    c.save(); c.translate(-12.5 * side, 10); c.rotate(-.75 * side); rr(c, -5.2, 0, 5.2, 16, 5.2); fs(c, GLOVE, 3.0); c.restore()
    for fx in (-6, 0, 6.5): c.new_path(); c.move_to(fx, 22); c.line_to(fx, 27); c.set_source_rgba(*GSHADE); c.set_line_width(2.2); c.stroke()
    c.restore()


# ------------------------------------------------------------------ head
def head2(c, x, y, R, o, t):
    L = o.get("light", .6); tn = o.get("turn", 0.0); hair = o.get("hair")
    hx = x - tn * R * .12
    if hair in ("hoodup",):
        pass
    c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*HEAD); c.fill()
    c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
    g = cairo.RadialGradient(x + L * R * .35, y - R * .45, R * .2, x, y, R * 1.08)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.62, *HSHADE, .0); g.add_color_stop_rgba(1, *HSHADE, .95); c.set_source(g); c.paint()
    g = cairo.LinearGradient(x + L * R, y, x - L * R, y + R * .4); g.add_color_stop_rgba(0, *HSHADE, 0); g.add_color_stop_rgba(1, *HSHADE, .45); c.set_source(g); c.paint()
    c.restore()
    hairs(c, x, y, hx, R, hair, o, back=False)
    c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(R * .075); c.stroke()
    hairs(c, x, y, hx, R, hair, o, back=False, over=True)
    if o.get("back"): return
    lx, ly = o.get("look", (0, 0)); lx = (lx + tn * .3) * R; ly *= R
    tb = t + o.get("bph", 0.0); blink = t > .6 and (tb % 3.3) < .12
    lid = 1.0 if blink else o.get("lid", 0.0)
    br = o.get("brow", "flat")
    for sd in (-1, 1):
        sp = .3 * (1 - .25 * tn * sd); ex, ey = x + sd * R * sp + lx, y + R * .04 + ly
        ew, eh = R * .155 * (1 + .15 * tn * sd), R * .235
        if o.get("wink") and sd == 1 or lid > .85:
            c.new_path(); c.move_to(ex - ew * 1.1, ey); c.curve_to(ex - ew * .4, ey + eh * .35, ex + ew * .4, ey + eh * .35, ex + ew * 1.1, ey)
            c.set_source_rgba(*INK); c.set_line_width(R * .06); c.set_line_cap(1); c.stroke()
        else:
            c.new_path(); c.save(); c.translate(ex, ey); c.scale(ew, eh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            g = cairo.LinearGradient(ex, ey - eh, ex, ey + eh); g.add_color_stop_rgb(0, *EYE); g.add_color_stop_rgb(.55, *EYE); g.add_color_stop_rgb(1, *EYE2)
            c.set_source(g); c.fill()
            c.new_path(); c.arc(ex + ew * .32, ey - eh * .42, ew * .42, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .96); c.fill()
            c.new_path(); c.arc(ex - ew * .3, ey + eh * .38, ew * .2, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .8); c.fill()
            if lid > 0:                                                                          # heavy upper lid
                c.save(); c.new_path(); c.save(); c.translate(ex, ey); c.scale(ew * 1.25, eh * 1.12); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
                c.new_path(); c.rectangle(ex - ew * 2, ey - eh * 1.3, ew * 4, eh * 2.1 * lid); c.set_source_rgba(*tint(HSHADE, .5)); c.fill(); c.restore()
                yl = ey - eh * 1.1 + eh * 2.1 * lid
                c.new_path(); c.move_to(ex - ew * 1.15, yl + eh * .08); c.curve_to(ex - ew * .4, yl - eh * .1, ex + ew * .4, yl - eh * .1, ex + ew * 1.15, yl + eh * .08)
                c.set_source_rgba(*INK); c.set_line_width(R * .055); c.set_line_cap(1); c.stroke()
        # eyebrows: thick tapered strokes
        tilt = {"flat": 0, "smug": .2, "worry": .4, "angry": -.5, "up": .15, "sad": .5}.get(br, 0) * sd
        lift = {"up": -.07, "worry": -.03, "sad": -.02, "angry": .04}.get(br, 0) * R
        if br == "smug" and sd == 1: tilt = -.25; lift = -.06 * R
        bx, by = ex, ey - eh - R * .17 + lift
        p0 = (bx - R * .2, by - tilt * R * .16 + R * .025); p1 = (bx, by - R * .045); p2 = (bx + R * .2, by + tilt * R * .16 + R * .025)
        c.new_path(); c.move_to(*p0); c.curve_to(p0[0] + R * .07, p1[1] - R * .045, p2[0] - R * .07, p1[1] - R * .045, *p2)
        c.curve_to(p2[0] - R * .06, p1[1] + R * .055, p0[0] + R * .06, p1[1] + R * .055, *p0); c.close_path()
        c.set_source_rgba(*INK); c.fill()
    mouth2(c, x + lx * 1.05, y + R * .5 + ly, R, o, t)
    if o.get("blush"):
        for sd in (-1, 1):
            c.new_path(); c.save(); c.translate(x + sd * R * .52 + lx * .8, y + R * .35 + ly); c.scale(R * .13, R * .065); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(1, .45, .55, .45); c.fill()
    if o.get("sweat"):
        sx_, sy_ = x + R * .8 + lx * .5, y - R * .35
        c.new_path(); c.move_to(sx_, sy_ - R * .2); c.curve_to(sx_ - R * .12, sy_, sx_ - R * .1, sy_ + R * .12, sx_, sy_ + R * .12)
        c.curve_to(sx_ + R * .1, sy_ + R * .12, sx_ + R * .12, sy_, sx_, sy_ - R * .2); fs(c, (.6, .85, 1), R * .04)
    if o.get("tears"):
        for sd in (-1, 1):
            ex = x + sd * R * .3 + lx; ey = y + R * .28 + ly
            c.new_path(); c.move_to(ex, ey); c.curve_to(ex - R * .07, ey + R * .12, ex - R * .04, ey + R * .2, ex, ey + R * .2)
            c.curve_to(ex + R * .04, ey + R * .2, ex + R * .07, ey + R * .12, ex, ey); c.set_source_rgba(.5, .78, 1, .92); c.fill()
    if o.get("glasses"):
        for sd in (-1, 1):
            c.new_path(); c.arc(x + sd * R * .3 + lx, y + R * .04 + ly, R * .24, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(R * .05); c.stroke()
        c.new_path(); c.move_to(x - R * .07 + lx, y + ly); c.line_to(x + R * .07 + lx, y + ly); c.stroke()


def mouth2(c, mx, my, R, o, t):
    m = o.get("mouth", "smile"); vis = o.get("vis"); a_ = min(1.0, o.get("amt", .6) if o.get("amt") is not None else (1.0 if (t * 7.5) % 2 < 1 else 0))
    c.set_source_rgba(*INK); c.set_line_width(R * .055); c.set_line_cap(1); c.new_path()
    if m == "talk":
        if vis is None: vis = "mid" if a_ > .15 else "closed"
        if vis == "closed" or a_ < .1: c.move_to(mx - R * .09, my); c.line_to(mx + R * .09, my); c.stroke(); return
        rw, rh = {"o": (R * (.07 + .04 * a_), R * (.09 + .06 * a_)), "wide": (R * (.17 + .03 * a_), R * (.06 + .11 * a_)),
                  "f": (R * .12, R * .04)}.get(vis, (R * (.12 + .02 * a_), R * (.05 + .09 * a_)))
        c.save(); c.translate(mx, my); c.scale(rw, rh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        if rh > R * .07:
            c.new_path(); c.save(); c.translate(mx, my + rh * .45); c.scale(rw * .55, rh * .35); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.85, .38, .5); c.fill()
        return
    if m == "smile": c.move_to(mx - R * .12, my - R * .03); c.curve_to(mx - R * .05, my + R * .05, mx + R * .05, my + R * .05, mx + R * .12, my - R * .03); c.stroke()
    elif m == "grin":
        c.move_to(mx - R * .17, my - R * .04); c.curve_to(mx - R * .08, my + R * .16, mx + R * .08, my + R * .16, mx + R * .17, my - R * .04); c.close_path(); c.fill()
        c.new_path(); c.move_to(mx - R * .1, my + R * .05); c.curve_to(mx - R * .04, my + R * .1, mx + R * .04, my + R * .1, mx + R * .1, my + R * .05); c.set_source_rgba(.85, .38, .5); c.fill()
    elif m == "smirk": c.move_to(mx - R * .1, my + R * .01); c.curve_to(mx, my + R * .04, mx + R * .08, my + R * .02, mx + R * .14, my - R * .06); c.stroke()
    elif m == "flat": c.move_to(mx - R * .08, my); c.line_to(mx + R * .08, my); c.stroke()
    elif m == "frown": c.move_to(mx - R * .1, my + R * .04); c.curve_to(mx - R * .04, my - R * .04, mx + R * .04, my - R * .04, mx + R * .1, my + R * .04); c.stroke()
    elif m == "o": c.save(); c.translate(mx, my); c.scale(R * .065, R * .08); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    elif m == "open":
        c.save(); c.translate(mx, my); c.scale(R * .14, R * .11); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        c.new_path(); c.save(); c.translate(mx, my + R * .05); c.scale(R * .08, R * .04); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.85, .38, .5); c.fill()


def hairs(c, x, y, hx, R, hair, o, back=False, over=False):
    col = hexc(o.get("hair_col", {"swoop": "#1d1a2b", "cap": "#6b4a2b", "curly": "#d9a53a", "bob": "#2a2030", "bun": "#6b3d24", "spiky": "#4a2e1f",
                                    "buzz": "#3a2a22", "beanie": "#2a2030", "tuft": "#7a4a2a", "helmet": "#c8742e"}.get(hair, "#2a2030")))
    if not over:
        if hair == "swoop":                                                                   # dark swept hair like a helmet
            c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
            smooth(c, [(hx - R * 1.1, y - R * .05), (hx - R * .95, y - R * .7), (hx - R * .2, y - R * 1.15), (hx + R * .8, y - R * .85), (hx + R * 1.1, y - R * .3),
                       (hx + R * .55, y - R * .5), (hx - R * .1, y - R * .45), (hx - R * .7, y - R * .25)])
            c.set_source_rgba(*col); c.fill()
            c.new_path(); c.move_to(hx - R * .5, y - R * .78); c.curve_to(hx - R * .1, y - R * .95, hx + R * .4, y - R * .85, hx + R * .7, y - R * .6)
            c.set_source_rgba(1, 1, 1, .22); c.set_line_width(R * .08); c.stroke(); c.restore()
        if hair == "bob":
            c.save(); c.new_path(); c.arc(x, y, R * 1.02, 0, 2 * math.pi); c.clip()
            smooth(c, [(hx - R * 1.05, y + R * .35), (hx - R * 1.0, y - R * .5), (hx, y - R * 1.1), (hx + R * 1.0, y - R * .5), (hx + R * 1.05, y + R * .35),
                       (hx + R * .75, y + R * .3), (hx + R * .7, y - R * .3), (hx, y - R * .42), (hx - R * .7, y - R * .3), (hx - R * .75, y + R * .3)])
            c.set_source_rgba(*col); c.fill(); c.restore()
        if hair == "spiky":
            c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
            c.new_path(); c.arc(hx, y - R * 1.0, R * .72, 0, 2 * math.pi); c.set_source_rgba(*col); c.fill(); c.restore()
        if hair == "buzz":
            c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
            c.new_path(); c.arc(hx, y - R * .95, R * .78, 0, 2 * math.pi); c.set_source_rgba(*col, .85); c.fill(); c.restore()
        if hair == "bun":
            c.new_path(); c.arc(hx + R * .05, y - R * 1.02, R * .34, 0, 2 * math.pi); fs(c, col, R * .07)
            c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
            c.new_path(); c.arc(hx, y - R * 1.02, R * .8, 0, 2 * math.pi); c.set_source_rgba(*col); c.fill(); c.restore()
        if hair == "tuft":
            c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
            c.new_path(); c.arc(hx, y - R * 1.05, R * .62, 0, 2 * math.pi); c.set_source_rgba(*col); c.fill(); c.restore()
        return
    # drawn over the outline
    if hair == "spiky":
        c.new_path(); n = 10
        for k in range(n + 1):
            a = math.pi * (1.08 + .84 * k / n); r = R * (1.0 if k % 2 == 0 else 1.18)
            (c.move_to if k == 0 else c.line_to)(hx + r * math.cos(a), y + r * math.sin(a) + R * .02)
        for k in range(7):
            fx = hx + R * (.88 - k * .29); fy = y - R * (.4 if k % 2 == 0 else .55) - R * .1 * math.cos((fx - hx) / R * 1.3)
            c.line_to(fx, fy)
        c.close_path(); fs(c, col, R * .065)
    if hair == "curly":
        for k in range(12):
            a = math.pi * (1.0 + k * .092); c.new_path(); c.arc(hx + R * .93 * math.cos(a), y + R * .93 * math.sin(a) + R * .06, R * .3, 0, 2 * math.pi); fs(c, col, R * .055)
        for k in range(4):
            c.new_path(); c.arc(hx - R * .45 + k * R * .3, y - R * .78, R * .26, 0, 2 * math.pi); fs(c, col, R * .055)
    if hair == "cap":                                                                         # baseball cap with a brim
        cc = hexc(o.get("cap_col", "#e8dcc0"))
        c.new_path(); c.arc(hx, y - R * .15, R * 1.04, math.pi * 1.0, math.pi * 2.0); c.close_path(); fs(c, cc, R * .065)
        c.new_path(); c.save(); c.translate(hx + R * .35 * (1 if o.get("turn", 0) >= 0 else -1), y - R * .15); c.scale(R * .95, R * .2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        fs(c, shade(cc, .92), R * .065)
        c.new_path(); c.arc(hx, y - R * 1.17, R * .1, 0, 2 * math.pi); fs(c, cc, R * .05)
        c.new_path(); c.move_to(hx, y - R * 1.1); c.line_to(hx, y - R * .2); c.set_source_rgba(*INK, .5); c.set_line_width(R * .035); c.stroke()
    if hair == "beanie":
        bc = hexc(o.get("cap_col", "#3b6fd1"))
        c.new_path(); c.arc(hx, y - R * .25, R * 1.03, math.pi, 2 * math.pi); c.close_path(); fs(c, bc, R * .065)
        rr(c, hx - R * 1.06, y - R * .4, hx + R * 1.06, y - R * .12, R * .12); fs(c, shade(bc, .85), R * .065)
        for k in range(-4, 5): c.new_path(); c.move_to(hx + k * R * .22, y - R * .38); c.line_to(hx + k * R * .22, y - R * .14); c.set_source_rgba(*INK, .35); c.set_line_width(R * .03); c.stroke()
    if hair == "helmet":
        hc = col
        c.new_path(); c.move_to(hx - R * 1.1, y + R * .15); c.curve_to(hx - R * 1.22, y - R * 1.42, hx + R * 1.22, y - R * 1.42, hx + R * 1.1, y + R * .15)
        c.line_to(hx + R * .92, y + R * .15); c.line_to(hx + R * .92, y - R * .25); c.line_to(hx - R * .92, y - R * .25); c.line_to(hx - R * .92, y + R * .15); c.close_path()
        fs(c, hc, R * .065)
    if hair == "ffhelmet":
        hc = hexc(o.get("helmet", "#d8261c"))
        c.new_path(); c.save(); c.translate(hx, y - R * .3); c.scale(R * 1.45, R * .22); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, hc, R * .065)
        c.new_path(); c.arc(hx, y - R * .3, R * 1.0, math.pi, 2 * math.pi); c.close_path(); fs(c, hc, R * .065)
        c.new_path(); c.move_to(hx, y - R * .95); c.line_to(hx + R * .25, y - R * .72); c.line_to(hx, y - R * .48); c.line_to(hx - R * .25, y - R * .72); c.close_path(); fs(c, hexc("#f2c230"), R * .045)


# ------------------------------------------------------------------ body
def person2(c, x, y, s, t, o=None):
    o = o or {}
    top = hexc(o.get("top", "#2f6fe8")); pants = hexc(o.get("pants", "#1f2450")); outfit = o.get("outfit", "hoodie")
    shoe = hexc(o.get("shoe", "#f4f4fa")); stripe = hexc(o.get("stripe", "#4f8fe8"))
    walk = o.get("walk", 0.0); p = t * 2 * math.pi * walk; tn = o.get("turn", 0.0); L = o.get("light", .6); ph = o.get("bph", 0.0) * 1.7
    bob = abs(math.sin(p)) * 8 * s if walk else 1.8 * s * math.sin(t * 2.1 + ph)
    sway = 0.0 if (walk or o.get("still")) else 2.4 * math.sin(t * 1.15 + ph)
    c.save(); c.translate(x + sway * s, y - bob); c.scale(s, s)
    if o.get("shadow", True):
        c.save(); c.translate(0, bob / s); c.scale(1, .2)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 105); g.add_color_stop_rgba(0, .08, .05, .18, .45); g.add_color_stop_rgba(.6, .08, .05, .18, .22); g.add_color_stop_rgba(1, .08, .05, .18, 0)
        c.set_source(g); c.arc(0, 0, 105, 0, 2 * math.pi); c.fill(); c.restore()
    # ---- legs + sneakers
    for sd, lph in ((-1, 0.0), (1, math.pi)):
        hx_, hy_ = sd * 25, -188
        lift = max(0.0, math.sin(p + lph)) if walk else 0.0
        if walk and abs(tn) >= .45:
            dr = 1 if tn > 0 else -1; a = .38 * math.sin(p + lph) * dr; bend = max(0.0, math.sin(p + lph + 1.9)) * .7 * dr
            kx, ky = hx_ + 84 * math.sin(a), hy_ + 84 * math.cos(a); fx, fy = kx + 80 * math.sin(a - bend), ky + 80 * math.cos(a - bend)
        else:
            kx, ky = hx_ + sd * 4 * lift, hy_ + 84 - 8 * lift; fx, fy = hx_ + sd * 2, hy_ + 166 - 30 * lift
        tube(c, [(hx_, hy_), (kx, ky), (fx, fy - 6)], 38, pants)
        c.new_path(); c.move_to(kx - 10, ky - 6); c.curve_to(kx - 3, ky + 2, kx + 3, ky + 2, kx + 10, ky - 6); c.set_source_rgba(*shade(pants, .6)); c.set_line_width(3); c.stroke()
        c.new_path(); c.move_to(fx - 14, fy - 22); c.line_to(fx - 6, fy - 14); c.set_source_rgba(*shade(pants, .6)); c.set_line_width(3); c.stroke()
        fd = sd * .35 + (1 if tn > .2 else (-1 if tn < -.2 else 0)) * .8
        c.save(); c.translate(fx, fy); smooth(c, [(-20 + fd * 8, -10), (12 + fd * 14, -12), (26 + fd * 16, 0), (24 + fd * 14, 8), (-22 + fd * 6, 8), (-24 + fd * 6, -2)])
        fs(c, shoe, 4); c.new_path(); c.move_to(-20 + fd * 6, 4); c.line_to(24 + fd * 14, 4); c.set_source_rgba(*INK); c.set_line_width(2.5); c.stroke()
        c.new_path(); c.move_to(-12 + fd * 8, -3); c.line_to(10 + fd * 12, -6); c.set_source_rgba(*stripe); c.set_line_width(4.5); c.stroke(); c.restore()
    # ---- arm targets
    sw = 9 * math.sin(p) if walk else 3 * math.sin(t * 1.7 + ph)
    arms = o.get("arms", "walk" if walk else "idle")
    TG = {"idle": ((-74, -150 + sw), (74, -150 - sw)), "walk": ((-76 - sw * .5, -152), (76 - sw * .5, -152)),
          "mouth": ((-14, -322), (14, -320)), "shrug": ((-128, -300), (128, -300)), "point": ((-92, -150), (170, -340)),
          "hips": ((-74, -200), (74, -200)), "desk": ((-44, -196), (44, -196)), "wave": ((-92, -150), (118, -420 + 14 * math.sin(t * 9))),
          "up": ((-96, -470), (96, -470)), "cheeks": ((-46, -346), (46, -346)), "chest": ((-92, -150 + sw), (14, -258)),
          "shh": ((-92, -150 + sw), (4, -326)), "cup": ((-108, -452 + 12 * math.sin(t * 8)), (50, -348)), "jump": ((-120, -450), (120, -450)),
          "hold": ((-108, -222), (108, -222)), "reach": ((-92, -150), (126, -280)), "phone": ((-92, -150), (24, -250)), "book": ((-30, -220), (30, -220))}
    g_ = o.get("gesture", 0.0)
    if g_ and arms in ("idle",): TG["idle"] = (TG["idle"][0], (lerp(92, 70, g_), lerp(-150, -262, g_)))
    ELB = {"mouth": ((-78, -228), (78, -230)), "cheeks": ((-96, -250), (96, -250)), "chest": (None, (86, -210)), "shh": (None, (80, -230)),
           "cup": (None, (104, -262)), "phone": (None, (78, -205)), "book": ((-74, -205), (74, -205))}
    FRONT = ("mouth", "cheeks", "desk", "chest", "shh", "cup", "phone", "book")

    def solve(name, sd):
        tg_ = TG.get(name, TG["idle"]); tx, ty = tg_[0 if sd < 0 else 1]; sx, sy = sd * 62, -288; l1, l2 = 72.0, 68.0
        if name in ELB and ELB[name][0 if sd < 0 else 1] is not None:
            ex, ey = ELB[name][0 if sd < 0 else 1]; return ex, ey, tx, ty, True
        dx, dy = tx - sx, ty - sy; d = max(1e-3, min(l1 + l2 - .5, math.hypot(dx, dy)))
        a0 = math.atan2(dy, dx); ca = max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))
        el = a0 + sd * math.acos(ca) * (-1 if name in ("hips",) else 1)
        ex, ey = sx + l1 * math.cos(el), sy + l1 * math.sin(el); an = math.atan2(ty - ey, tx - ex)
        return ex, ey, ex + l2 * math.cos(an), ey + l2 * math.sin(an), False
    afrom = o.get("arms_from"); ak = o.get("arms_k", 1.0)
    if afrom == arms: afrom = None
    sols = []
    for sd in (-1, 1):
        ex, ey, hx, hy, fr = solve(arms, sd)
        if afrom:
            ex0, ey0, hx0, hy0, fr0 = solve(afrom, sd); ex, ey, hx, hy = lerp(ex0, ex, ak), lerp(ey0, ey, ak), lerp(hx0, hx, ak), lerp(hy0, hy, ak); fr = fr if ak > .5 else fr0
        sols.append((sd, ex, ey, hx, hy, fr))
    dom = arms if (not afrom or ak > .5) else afrom
    sleeve = top if outfit not in ("suit",) else hexc("#1b1a24")

    def draw_arm(sd, ex, ey, hx, hy):
        sx, sy = sd * 62, -288
        tube(c, [(sx, sy), (ex, ey)], 40, sleeve); tube(c, [(ex, ey), (hx, hy)], 35, sleeve)
        c.new_path(); c.arc(sx, sy, 19, 0, 2 * math.pi); c.set_source_rgba(*sleeve); c.fill()
        c.new_path(); c.arc(ex, ey, 13, 0, 2 * math.pi); c.set_source_rgba(*sleeve); c.fill()                 # smooth elbow
        an = math.atan2(hy - ey, hx - ex)
        c.new_path(); c.move_to(ex - 12 * math.cos(an + 1.2), ey - 12 * math.sin(an + 1.2)); c.line_to(ex + 6 * math.cos(an + 1.2), ey + 6 * math.sin(an + 1.2))
        c.set_source_rgba(*shade(sleeve, .62)); c.set_line_width(3.5); c.stroke()
        cx_, cy_ = hx - 10 * math.cos(an), hy - 10 * math.sin(an)                                             # ribbed cuff
        tube(c, [(cx_ - 8 * math.cos(an), cy_ - 8 * math.sin(an)), (cx_ + 4 * math.cos(an), cy_ + 4 * math.sin(an))], 32, tint(sleeve, .12) if outfit != "suit" else (0.95, 0.95, 1.0), 3.5)
        return an
    if o.get("blanket"): sols = []
    # ---- torso
    torso = [(-36, -310), (-62, -300), (-74, -278), (-74, -236), (-68, -200), (-64, -184), (64, -184), (68, -200), (74, -236), (74, -278), (62, -300), (36, -310)]
    if outfit == "dress":
        torso = [(-34, -308), (-58, -298), (-66, -270), (-64, -226), (-60, -200), (-84, -140), (84, -140), (60, -200), (64, -226), (66, -270), (58, -298), (34, -308)]
    if outfit in ("hoodie", "pjs", "coat", "sweater", "jacket", "dress", "suit"):
        hood = [(-58, -300), (-60, -318), (-44, -334), (44, -334), (60, -318), (58, -300)]
        if outfit == "hoodie" and not o.get("back"):
            smooth(c, hood, closed=True); fs(c, shade(top, .82), 4.5)                                       # the hood behind the head
    body_col = top if outfit != "suit" else hexc("#1b1a24")
    smooth(c, torso); fs(c, body_col, 4.8)
    c.save(); smooth(c, torso); c.clip()
    g = cairo.LinearGradient(L * 80, -300, -L * 80, -190); g.add_color_stop_rgba(0, 1, 1, 1, .2); g.add_color_stop_rgba(.45, 0, 0, 0, 0); g.add_color_stop_rgba(1, .05, .03, .15, .35)
    c.set_source(g); c.paint()
    if outfit == "hoodie":
        rr(c, -70, -200, 70, -182, 6); c.set_source_rgba(*shade(top, .88)); c.fill()                       # hem band
        for k in range(-8, 9): c.new_path(); c.move_to(k * 8, -198); c.line_to(k * 8, -184); c.set_source_rgba(*shade(top, .7)); c.set_line_width(1.6); c.stroke()
        c.new_path(); c.move_to(-70, -200); c.line_to(70, -200); c.set_source_rgba(*INK, .7); c.set_line_width(2.5); c.stroke()
        for (a, b) in (((-70, -262), (-50, -246)), ((70, -262), (50, -246)), ((-66, -222), (-46, -214)), ((66, -222), (46, -214))):   # folds
            c.new_path(); c.move_to(*a); c.curve_to(a[0] * .9, a[1] + 6, b[0] * 1.1, b[1] - 2, *b); c.set_source_rgba(*shade(top, .62)); c.set_line_width(3.2); c.stroke()
    c.restore()
    if outfit == "hoodie" and not o.get("back"):
        smooth(c, [(-40, -244), (40, -244), (48, -206), (-48, -206)], tension=.15); fs(c, shade(top, .93), 3.8)   # kangaroo pocket
        for sd in (-1, 1):
            c.new_path(); c.move_to(sd * 40, -244); c.curve_to(sd * 30, -236, sd * 34, -216, sd * 48, -207); c.set_source_rgba(*INK); c.set_line_width(3); c.stroke()
            c.new_path(); c.move_to(sd * 36, -240); c.line_to(sd * 42, -212); c.set_source_rgba(*tint(top, .35)); c.set_line_width(1.8); c.set_dash([5, 4]); c.stroke(); c.set_dash([])
    if outfit == "jacket":
        poly(c, [(-20, -306), (0, -240), (20, -306)]); fs(c, hexc(o.get("shirt", "#f2efe6")), 3.5)
        c.new_path(); c.move_to(0, -240); c.line_to(0, -186); c.set_source_rgba(*INK); c.set_line_width(3.5); c.stroke()
        for sd in (-1, 1): poly(c, [(sd * 20, -306), (sd * 36, -270), (sd * 14, -262)]); fs(c, shade(top, .85), 3.5)
    if outfit == "suit":
        poly(c, [(-16, -310), (0, -246), (16, -310)]); fs(c, (0.98, 0.98, 1.0), 3.5)
        poly(c, [(-5, -300), (0, -252), (5, -300)]); c.set_source_rgba(*hexc(o.get("tie", "#3a2f6b"))); c.fill()
    if outfit == "sweater":
        c.new_path(); c.move_to(-26, -308); c.line_to(0, -276); c.line_to(26, -308); c.set_source_rgba(*INK); c.set_line_width(4); c.stroke()
    if outfit == "pjs":
        for (dx, dy) in ((-30, -270), (22, -284), (-12, -226), (34, -210), (-40, -200), (10, -196)):
            c.new_path(); c.arc(dx, dy, 5, 0, 2 * math.pi); c.set_source_rgba(1, 1, .8, .9); c.fill()
        for yy in (-288, -255, -222): c.new_path(); c.arc(0, yy, 4.5, 0, 2 * math.pi); c.set_source_rgba(*INK); c.fill()
    if outfit == "coat":
        c.save(); smooth(c, torso); c.clip()
        for yy in (-258, -214):
            c.new_path(); c.rectangle(-90, yy, 180, 15); c.set_source_rgb(*hexc("#f2e14a")); c.fill()
            c.new_path(); c.rectangle(-90, yy + 5, 180, 5); c.set_source_rgb(.85, .88, .92); c.fill()
        c.restore()
    if o.get("backpack") and not o.get("back"):                                                        # straps over the shoulders
        bc = hexc(o["backpack"])
        for sd in (-1, 1):
            c.new_path(); c.move_to(sd * 44, -304); c.curve_to(sd * 56, -270, sd * 58, -240, sd * 56, -214); c.set_source_rgba(*INK); c.set_line_width(17); c.stroke_preserve()
            c.set_source_rgba(*bc); c.set_line_width(11); c.stroke()
    if o.get("back"):
        if o.get("backpack"):
            rr(c, -56, -300, 56, -196, 22); fs(c, hexc(o["backpack"]), 4.5); rr(c, -40, -252, 40, -206, 12); fs(c, shade(hexc(o["backpack"]), .85), 3.5)
        else:
            smooth(c, [(-56, -306), (0, -326), (56, -306), (40, -268), (-40, -268)]); fs(c, shade(top, .86), 4.5)
    for (sd, ex, ey, hx, hy, fr) in sols:                                                              # side arms, over the torso edge
        if not fr:
            an = draw_arm(sd, ex, ey, hx, hy); glove(c, hx, hy, an, -sd, .3, 1.12)
    # ---- head
    tilt = o.get("tilt", 0.0) + (.03 * math.sin(t * 1.3 + ph) if not walk else .018 * math.sin(p))
    c.save(); c.translate(tn * 6, -306); c.rotate(tilt); c.translate(-tn * 6, 306)
    head2(c, tn * 6, -364, 58, dict(o), t); c.restore()
    if outfit == "hoodie" and not o.get("back"):                                                       # collar + drawstrings over the chin line
        smooth(c, [(-46, -312), (-30, -300), (0, -296), (30, -300), (46, -312), (32, -318), (0, -312), (-32, -318)], tension=.3); fs(c, shade(top, .9), 3.8)
        for sd in (-1, 1):
            pts = [(sd * 12, -300), (sd * 16, -282), (sd * 11, -266), (sd * 15, -250), (sd * 14, -240)]
            smooth(c, pts, closed=False); c.set_source_rgba(*INK); c.set_line_width(9.5); c.set_line_cap(1); c.stroke()
            smooth(c, pts, closed=False); c.set_source_rgba(*hexc(o.get("strings", "#62d6ea"))); c.set_line_width(5); c.stroke()
            rr(c, sd * 14 - 5, -244, sd * 14 + 5, -230, 3); fs(c, shade(hexc(o.get("strings", "#62d6ea")), .7), 2.8)
    if o.get("blanket"):
        bc = hexc(o["blanket"])
        smooth(c, [(-60, -320), (-104, -260), (-96, -150), (96, -150), (104, -260), (60, -320), (0, -330)], tension=.35); fs(c, bc, 5)
        c.new_path(); c.move_to(-12, -318); c.curve_to(-20, -250, -8, -190, -4, -152); c.set_source_rgba(*INK, .7); c.set_line_width(4); c.stroke()
        glove(c, -12, -240, math.pi / 2, 1, .7); glove(c, 16, -246, math.pi / 2, -1, .7)
    for (sd, ex, ey, hx, hy, fr) in sols:                                                              # front arms over the torso
        if fr:
            an = draw_arm(sd, ex, ey, hx, hy); glove(c, hx, hy, an, -sd, .5, 1.12)
            if dom == "shh" and sd == 1 and (not afrom or ak > .8):
                c.save(); c.translate(hx, hy); rr(c, -5, -34, 5, -6, 5); fs(c, GLOVE, 3.2); c.restore()
    c.restore()
