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
    if o.get("back") and hair not in ("cap", "beanie", "helmet", "ffhelmet", None):          # back of the head: mostly hair
        col = hexc(o.get("hair_col", {"swoop": "#1d1a2b", "curly": "#d9a53a", "bob": "#2a2030", "bun": "#6b3d24", "spiky": "#4a2e1f",
                                      "buzz": "#3a2a22", "tuft": "#7a4a2a"}.get(hair, "#2a2030")))
        c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
        smooth(c, [(x - R * 1.1, y + R * (.45 if hair == "bob" else .12)), (x - R * 1.1, y - R * 1.2), (x + R * 1.1, y - R * 1.2), (x + R * 1.1, y + R * (.45 if hair == "bob" else .12)),
                   (x + R * .5, y + R * (.55 if hair == "bob" else .25)), (x - R * .5, y + R * (.55 if hair == "bob" else .25))], tension=.3)
        c.set_source_rgba(*col); c.fill()
        c.new_path(); c.move_to(x - R * .5, y - R * .7); c.curve_to(x - R * .1, y - R * .9, x + R * .3, y - R * .85, x + R * .6, y - R * .6)
        c.set_source_rgba(1, 1, 1, .16); c.set_line_width(R * .08); c.stroke(); c.restore()
    c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(R * .062); c.stroke()
    hairs(c, x, y, hx, R, hair, o, back=False, over=True)
    if o.get("back"): return
    lx, ly = o.get("look", (0, 0)); lx = (lx + tn * .3) * R; ly *= R
    tb = t + o.get("bph", 0.0); ph_ = tb % 3.3
    bk = math.sin(math.pi * ph_ / .17) if (t > .6 and ph_ < .17 and not o.get("noblink")) else 0.0
    for bt in o.get("blinks", ()):                                                    # scripted blinks
        if 0 <= t - bt < .17: bk = max(bk, math.sin(math.pi * (t - bt) / .17))
    lid0 = o.get("lid", .2)
    br = o.get("brow", "flat")
    for sd in (-1, 1):
        lid = o.get("lids", (lid0, lid0))[0 if sd < 0 else 1]; lid = lid + (1 - lid) * bk
        sp = .41 * (1 - .25 * tn * sd); ex, ey = x + sd * R * sp + lx, y + R * .11 + ly
        ew, eh = R * .195 * (1 + .15 * tn * sd), R * .24
        if o.get("wink") and sd == 1 or lid > .85:
            c.new_path(); c.move_to(ex - ew * 1.1, ey); c.curve_to(ex - ew * .4, ey + eh * .35, ex + ew * .4, ey + eh * .35, ex + ew * 1.1, ey)
            c.set_source_rgba(*INK); c.set_line_width(R * .06); c.set_line_cap(1); c.stroke()
        else:
            c.new_path(); c.save(); c.translate(ex, ey); c.scale(ew, eh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            g = cairo.LinearGradient(ex, ey - eh, ex, ey + eh); g.add_color_stop_rgb(0, *EYE); g.add_color_stop_rgb(.55, *EYE); g.add_color_stop_rgb(1, *EYE2)
            c.set_source(g); c.fill()
            yl = ey - eh * 1.05 + eh * 2.1 * lid                                               # upper lid line
            hy_ = max(ey - eh * .42, yl + ew * .55) if lid > 0 else ey - eh * .42
            c.new_path(); c.arc(ex + ew * .3, hy_, ew * .38, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .96); c.fill()
            c.new_path(); c.arc(ex - ew * .32, ey + eh * .45, ew * .17, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .75); c.fill()
            if lid > 0:                                                                          # heavy upper lid: skin down to a thick ink line
                c.save(); c.new_path(); c.save(); c.translate(ex, ey); c.scale(ew * 1.3, eh * 1.15); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
                c.new_path(); c.move_to(ex - ew * 2, ey - eh * 1.4); c.line_to(ex + ew * 2, ey - eh * 1.4); c.line_to(ex + ew * 2, yl + eh * .06)
                c.curve_to(ex + ew * .4, yl - eh * .08, ex - ew * .4, yl - eh * .08, ex - ew * 2, yl + eh * .06); c.close_path()
                c.set_source_rgba(*HEAD); c.fill(); c.restore()
                wl = ew * (1.0 + .25 * min(1, lid * 2.5))
                c.new_path(); c.move_to(ex - wl * sd * -1 if False else ex - wl, yl + eh * .07); c.curve_to(ex - ew * .4, yl - eh * .09, ex + ew * .4, yl - eh * .09, ex + wl, yl + eh * .07)
                c.set_source_rgba(*INK); c.set_line_width(R * .06); c.set_line_cap(1); c.stroke()
        # eyebrows: thick tapered strokes
        tilt = {"flat": 0, "smug": .2, "worry": .4, "angry": -.5, "up": .15, "sad": .5}.get(br, 0) * sd
        lift = {"up": -.07, "worry": -.03, "sad": -.02, "angry": .04}.get(br, 0) * R
        if br == "smug" and sd == 1: tilt = -.25; lift = -.06 * R
        if o.get("brows"): lift, tilt = o["brows"][0 if sd < 0 else 1][0] * R, o["brows"][0 if sd < 0 else 1][1] * sd
        bx, by = ex - sd * R * .02, ey - eh - R * .085 + lift
        p0 = (bx - R * .24, by - tilt * R * .18 + R * .02); p1 = (bx, by - R * .04); p2 = (bx + R * .24, by + tilt * R * .18 + R * .02)
        c.new_path(); c.move_to(*p0); c.curve_to(p0[0] + R * .07, p1[1] - R * .045, p2[0] - R * .07, p1[1] - R * .045, *p2)
        c.curve_to(p2[0] - R * .06, p1[1] + R * .055, p0[0] + R * .06, p1[1] + R * .055, *p0); c.close_path()
        c.set_source_rgba(*INK); c.fill()
    mouth2(c, x + lx * 1.05, y + R * .54 + ly, R, o, t)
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
    if m == "p":
        w = R * o.get("mw", .12); cv = R * o.get("mc", .3) * .2; asy = R * o.get("ma", 0.0) * .09; op = o.get("mo", 0.0)
        lx_, ly_ = mx - w, my - cv * .6 + asy * .3; rx_, ry_ = mx + w, my - cv * .6 - asy
        if op > .05:
            c.move_to(lx_, ly_); c.curve_to(mx - w * .4, my + cv + R * .12 * op, mx + w * .4, my + cv + R * .12 * op, rx_, ry_)
            c.curve_to(mx + w * .4, my + cv * .3 - R * .02 * op, mx - w * .4, my + cv * .3 - R * .02 * op, lx_, ly_); c.close_path(); c.fill(); return
        c.move_to(lx_, ly_); c.curve_to(mx - w * .4, my + cv, mx + w * .3, my + cv * (1 - .6 * min(1, abs(o.get("ma", 0)))), rx_, ry_); c.stroke(); return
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
                       (hx + R * .84, y + R * .3), (hx + R * .8, y - R * .32), (hx, y - R * .46), (hx - R * .8, y - R * .32), (hx - R * .84, y + R * .3)])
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


# ------------------------------------------------------------------ body (v2: matched to the reference's proportions)
# units at s=1: feet on y=0, head top ~ -420. Head is ~31% of height, torso narrower than the head, sleeves hang
# straight down the sides, big relaxed gloves at the thigh, straight baggy trousers, small dome sneakers.
HR, HY = 66, -354            # head radius / centre
SHX, SHY = 55, -270          # shoulder joints
L1, L2 = 58.0, 54.0          # upper arm, forearm (shoulder -> wrist)
HEM = -152                   # bottom of the top
OW = 3.3                     # body outline width


def HOOD(ts):
    return [(-75 * ts, -326), (-70 * ts, -350), (-34, -362), (34, -362), (70 * ts, -350), (75 * ts, -326), (70 * ts, -292), (38, -280), (-38, -280), (-70 * ts, -292)]


def capsule(c, p0, p1, r0, r1):
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    c.new_sub_path(); c.arc(p0[0], p0[1], r0, a + math.pi / 2, a + 3 * math.pi / 2)
    c.arc(p1[0], p1[1], r1, a - math.pi / 2, a + math.pi / 2); c.close_path()


def limb(c, segs, col, light_side=1, hi=True, fold=None, dark=.8):
    """segs: [(p0, p1, r0, r1), ...] drawn as one soft union shape with an ink outline."""
    c.new_path()
    for (p0, p1, r0, r1) in segs: capsule(c, p0, p1, r0 + OW, r1 + OW)
    c.set_source_rgba(*INK); c.fill()
    c.new_path()
    for (p0, p1, r0, r1) in segs: capsule(c, p0, p1, r0, r1)
    c.set_source_rgba(*col); c.fill_preserve(); c.save(); c.clip()
    for (p0, p1, r0, r1) in segs:                                              # shade the side away from the light
        a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); nx, ny = -math.sin(a), math.cos(a)
        if nx * light_side > 0: nx, ny = -nx, -ny
        off = (r0 + r1) * .5 * .62
        c.new_path(); c.move_to(p0[0] + nx * off, p0[1] + ny * off); c.line_to(p1[0] + nx * off, p1[1] + ny * off)
        c.set_source_rgba(*shade(col, dark), .42); c.set_line_width((r0 + r1) * .5 * .8); c.set_line_cap(1); c.stroke()
        if hi:                                                                 # puffy highlight dashes on the lit side
            hx0 = p0[0] - nx * off * .78; hy0 = p0[1] - ny * off * .78; dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            for (u0, u1) in ((.22, .42), (.52, .62)):
                c.new_path(); c.move_to(hx0 + dx * u0, hy0 + dy * u0); c.line_to(hx0 + dx * u1, hy0 + dy * u1)
                c.set_source_rgba(*tint(col, .42), .85); c.set_line_width(3.2); c.stroke()
    c.restore()
    if fold:
        (fx, fy, fa) = fold                                                    # crease at a bent joint
        c.new_path(); c.move_to(fx - 9 * math.cos(fa), fy - 9 * math.sin(fa)); c.curve_to(fx, fy + 3, fx, fy + 3, fx + 9 * math.cos(fa), fy + 9 * math.sin(fa))
        c.set_source_rgba(*shade(col, .55)); c.set_line_width(2.8); c.set_line_cap(1); c.stroke()


def glove(c, x, y, ang, side=1, curl=.3, k=1.0, fist=False):
    """cartoon glove at the wrist (x, y), fingers pointing along ang; side = which side the thumb is on"""
    c.save(); c.translate(x, y); c.rotate(ang - math.pi / 2); c.scale(k, k)
    if fist:
        rr(c, -15, -2, 15, 27, 12); fs(c, GLOVE, 3.4)
        for fx in (-9, -3, 3, 9):
            c.new_path(); c.arc(fx, 25, 5.4, 0, 2 * math.pi); fs(c, GLOVE, 2.6)
        c.save(); c.translate(-6 * side, 12); c.rotate(1.35 * side); rr(c, -5, -2, 5, 17, 5); fs(c, GLOVE, 2.8); c.restore()
        c.restore(); return
    fl = ((-10.6, 17.5, .05), (-3.6, 20.0, .015), (3.6, 19.5, -.015), (10.6, 16.0, -.05)) if curl > .05 else ((-11.5, 19, .2), (-4, 22.5, .07), (4, 22, -.06), (11.5, 18, -.2))
    for (fx, ln, rot) in fl:                                                   # fingers, slightly curled together
        c.save(); c.translate(fx, 17); c.rotate(rot * side + curl * .12 * side)
        rr(c, -6.0, -4, 6.0, ln * (1 - .38 * curl), 6.0); fs(c, GLOVE, 2.4); c.restore()
    rr(c, -15.5, -2, 15.5, 24, 11); fs(c, GLOVE, 3.3)                          # palm over the finger roots
    c.save(); rr(c, -15.5, -2, 15.5, 24, 11); c.clip()
    g = cairo.LinearGradient(-15 * side, 0, 15 * side, 0); g.add_color_stop_rgba(0, *GSHADE, 0); g.add_color_stop_rgba(1, *GSHADE, .55)
    c.set_source(g); c.paint(); c.restore()
    for fx in (-7.5, 0, 7.5):
        c.new_path(); c.move_to(fx, 17); c.line_to(fx, 23); c.set_source_rgba(*INK, .55); c.set_line_width(1.8); c.stroke()
    c.save(); c.translate(-12.5 * side, 8); c.rotate(.42 * side)                # thumb on top
    rr(c, -5.8, -3, 5.8, 15, 5.8); fs(c, GLOVE, 2.8); c.restore()
    c.restore()


def shoe_front(c, x, y, col, stripe, k=1.0):
    c.save(); c.translate(x, y); c.scale(k, k)
    c.new_path(); c.move_to(-18, -4); c.curve_to(-19, -20, -11, -31, 0, -31); c.curve_to(11, -31, 19, -20, 18, -4); c.close_path()
    fs(c, col, 3.6)
    c.save(); c.new_path(); c.move_to(-18, -4); c.curve_to(-19, -20, -11, -31, 0, -31); c.curve_to(11, -31, 19, -20, 18, -4); c.close_path(); c.clip()
    g = cairo.LinearGradient(-18, 0, 18, -20); g.add_color_stop_rgba(0, *GSHADE, .55); g.add_color_stop_rgba(.6, *GSHADE, 0); c.set_source(g); c.paint(); c.restore()
    c.new_path(); c.move_to(-9, -14); c.line_to(9, -14); c.set_source_rgba(*stripe); c.set_line_width(4); c.set_line_cap(1); c.stroke()
    rr(c, -19.5, -7, 19.5, 0, 3); fs(c, stripe, 3.2)
    c.restore()


def shoe_side(c, x, y, col, stripe, dr=1, k=1.0):
    c.save(); c.translate(x, y); c.scale(dr * k, k)
    smooth(c, [(-15, -3), (-15, -16), (-4, -21), (10, -16), (24, -9), (26, -3)], tension=.35); fs(c, col, 3.6)
    c.new_path(); c.move_to(-6, -12); c.line_to(12, -10); c.set_source_rgba(*stripe); c.set_line_width(4); c.set_line_cap(1); c.stroke()
    rr(c, -17, -6, 27, 0, 3); fs(c, stripe, 3.2)
    c.restore()


def trouser_front(c, sd, fy, pants, k=1.0, xo=0.0, knee=0.0):
    """one trouser leg, front view: from under the hem down to the shoe at height fy"""
    ti, to = sd * 1.0 + xo, sd * 42.0 + xo; bi, bo = sd * 6.0 * k + xo * 1.3, sd * 44.0 * k + xo * 1.3; yt, yb = HEM - 14, fy - 25 * k
    def path():
        c.new_path(); c.move_to(ti, yt); c.line_to(to, yt)
        c.curve_to(to + sd * 2.5, yt + (yb - yt) * .4, bo + sd * 1.5, yb - (yb - yt) * .3, bo, yb)
        c.curve_to(bo - sd * 10, yb + 5 * k, bi + sd * 10, yb + 5 * k, bi, yb)
        c.curve_to(bi - sd * 1, yb - (yb - yt) * .3, ti, yt + (yb - yt) * .4, ti, yt); c.close_path()
    path(); fs(c, pants, OW / .8)
    c.save(); path(); c.clip()
    g = cairo.LinearGradient(ti, 0, to, 0); g.add_color_stop_rgba(0, 0, 0, .05, .32); g.add_color_stop_rgba(.45, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .18)
    c.set_source(g); c.paint()
    for (u, w_, a_) in ((.36, 1.8, .28), (.7, 1.5, .2)):                      # long fold lines like pressed trousers
        x0 = lerp(ti, to, u); x1 = lerp(bi, bo, u)
        c.new_path(); c.move_to(x0, yt + 30); c.curve_to(x0 + sd * 2, lerp(yt, yb, .45), x1 - sd * 2, lerp(yt, yb, .7), x1, yb - 8)
        c.set_source_rgba(*tint(pants, .3), a_); c.set_line_width(w_); c.stroke()
    if knee > .15:                                                             # bent knee on the stepping leg
        ky = lerp(yt, yb, .52); kx0 = lerp(ti, to, .2); kx1 = lerp(ti, to, .82)
        c.new_path(); c.move_to(kx0, ky + 3); c.curve_to(lerp(kx0, kx1, .35), ky - 5 * knee, lerp(kx0, kx1, .65), ky - 5 * knee, kx1, ky + 3)
        c.set_source_rgba(*tint(pants, .25), .55 * min(1, knee * 1.6)); c.set_line_width(2.4); c.stroke()
        c.new_path(); c.move_to(lerp(kx0, kx1, .2), ky + 9); c.curve_to(lerp(kx0, kx1, .4), ky + 4, lerp(kx0, kx1, .6), ky + 4, lerp(kx0, kx1, .8), ky + 9)
        c.set_source_rgba(0, 0, .05, .35 * min(1, knee * 1.6)); c.set_line_width(2.2); c.stroke()
    c.restore()


def person2(c, x, y, s, t, o=None):
    o = o or {}
    top = hexc(o.get("top", "#2f6fe8")); pants = hexc(o.get("pants", "#1f2450")); outfit = o.get("outfit", "hoodie")
    shoe = hexc(o.get("shoe", "#f4f4fa")); stripe = hexc(o.get("stripe", "#3f7fe0"))
    walk = o.get("walk", 0.0); p = t * 2 * math.pi * walk; tn = o.get("turn", 0.0); L = o.get("light", .6); ph = o.get("bph", 0.0) * 1.7
    back = o.get("back", False); lside = 1 if L >= 0 else -1
    bob = abs(math.sin(p)) * 6 * s if walk else 1.4 * s * math.sin(t * 2.1 + ph)
    sway = (4.5 * math.sin(p) if walk else 1.8 * math.sin(t * 1.15 + ph)) if not o.get("still") else 0.0
    c.save(); c.translate(x + (0 if walk else sway) * s, y); c.scale(s, s)
    if o.get("shadow", True):
        c.save(); c.scale(1, .2)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 82); g.add_color_stop_rgba(0, .08, .05, .18, .5); g.add_color_stop_rgba(.6, .08, .05, .18, .24); g.add_color_stop_rgba(1, .08, .05, .18, 0)
        c.set_source(g); c.arc(0, 0, 82, 0, 2 * math.pi); c.fill(); c.restore()
    c.translate(sway if walk else 0, -bob / s)
    body_col = top if outfit != "suit" else hexc("#1b1a24")
    sleeve = body_col
    ts = 1 - .1 * min(1, abs(tn))                                              # 3/4 view: body a bit narrower
    tx = tn * 7                                                                # front details slide toward the turn
    profile = walk and abs(tn) >= .85
    # ---- legs + shoes
    if outfit != "dress" or True:
        if profile:
            dr = 1 if tn > 0 else -1
            order = sorted(((-1, 0.0), (1, math.pi)), key=lambda q: math.sin(p + q[1]))
            for sd, lph in order:
                a = .3 * math.sin(p + lph) * dr; bend = max(0.0, -math.sin(p + lph + .6)) * .55
                hx_, hy_ = sd * 5, HEM - 8
                kx, ky = hx_ + 82 * math.sin(a), hy_ + 82 * math.cos(a)
                fx, fy = kx + 78 * math.sin(a - bend * dr), ky + 78 * math.cos(a - bend * dr)
                fy = min(fy, 0.0)
                col = pants if math.sin(p + lph) >= 0 else shade(pants, .82)
                limb(c, [((hx_, hy_), (kx, ky), 19, 19), ((kx, ky), (fx, fy - 20), 19, 20)], col, lside, hi=False, dark=.8)
                shoe_side(c, fx + 3 * dr, fy, shoe if math.sin(p + lph) >= 0 else shade(shoe, .9), stripe, dr, .95)
        else:
            for sd, lph in ((-1, 0.0), (1, math.pi)):
                fw = math.sin(p + lph) if walk else 0.0                         # +1 = this foot forward (lower on screen)
                sw_ = max(0.0, math.cos(p + lph)) if walk else 0.0              # swing phase: foot off the floor
                fy = (8 * fw - 17 * sw_) if walk else 0.0; kk = 1 + .08 * fw
                fx = sd * 23 * ts + (tn * 4) - (sway if walk else 0) * .6 - sd * 5 * sw_
                c.save(); c.translate(fx, fy); c.scale(1, 1 - .12 * sw_); c.translate(-fx, -fy)   # lifted foot: toe dips, sole shows
                shoe_front(c, fx, fy, shoe, stripe, .98 * kk); c.restore()
                trouser_front(c, sd, fy, pants, kk, tn * 3 - sd * 3 * sw_, knee=sw_)
            c.new_path(); c.move_to(tn * 3, HEM - 10); c.line_to(tn * 3 + .5, HEM + 34)  # crotch line
            c.set_source_rgba(*INK, .8); c.set_line_width(2.6); c.stroke()
    # ---- arm solve
    sw = 7 * math.sin(p) if walk else 2.5 * math.sin(t * 1.7 + ph)
    arms = o.get("arms", "walk" if walk else "idle")
    TG = {"idle": ((-63, -160 + sw * .3), (63, -160 - sw * .3)), "carry": ((-50, -161 - sw * .35), (63 + sw * .4, -161 + sw)), "walk": ((-63 + sw * .4, -161 - sw), (63 + sw * .4, -161 + sw)),
          "shrug": ((-122, -236), (122, -236)), "point": ((-63, -160), (150, -300)), "hips": ((-58, -192), (58, -192)),
          "wave": ((-63, -160), (96, -368 + 12 * math.sin(t * 9))), "up": ((-84, -420), (84, -420)), "jump": ((-112, -380), (112, -380)),
          "hold": ((-98, -206), (98, -206)), "reach": ((-63, -160), (128, -250)), "desk": ((-40, -190), (40, -190)),
          "mouth": ((-16, -292), (16, -290)), "cheeks": ((-50, -298), (50, -298)), "chest": ((-63, -160 + sw * .3), (14, -234)),
          "shh": ((-63, -160 + sw * .3), (6, -290)), "cup": ((-100, -400 + 10 * math.sin(t * 8)), (46, -300)),
          "phone": ((-63, -160), (18, -228)), "book": ((-28, -210), (28, -210)), "watch": ((22, -224), (44, -238))}
    BEND = {"point": 1, "reach": 1, "shrug": 1, "wave": 1, "up": 1, "jump": 1, "hold": 1}       # +1 = elbow down, else elbow out
    ELB = {"mouth": ((-40, -222), (40, -222)), "cheeks": ((-74, -222), (74, -222)), "chest": (None, (74, -204)), "shh": (None, (66, -212)),
           "cup": (None, (92, -230)), "phone": (None, (70, -196)), "book": ((-66, -198), (66, -198)), "desk": ((-70, -204), (70, -204)),
           "watch": ((-62, -212), (72, -204))}
    FRONT = ("mouth", "cheeks", "desk", "chest", "shh", "cup", "phone", "book", "watch")
    g_ = o.get("gesture", 0.0)
    if g_ and arms == "idle": TG["idle"] = (TG["idle"][0], (lerp(63, 110, g_), lerp(-160, -228, g_)))
    if g_ and arms == "idle": BEND["idle"] = 1

    def solve(name, sd):
        tg_ = TG.get(name, TG["idle"]); tx_, ty_ = tg_[0 if sd < 0 else 1]; sx, sy = sd * SHX * ts, SHY
        if name in ELB and ELB[name][0 if sd < 0 else 1] is not None:
            ex, ey = ELB[name][0 if sd < 0 else 1]; return ex, ey, tx_, ty_, True
        dx, dy = tx_ - sx, ty_ - sy; d = max(1e-3, min(L1 + L2 - .3, math.hypot(dx, dy)))
        a0 = math.atan2(dy, dx); ca = max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)))
        el = a0 + (sd if BEND.get(name) == 1 else -sd) * math.acos(ca)
        ex, ey = sx + L1 * math.cos(el), sy + L1 * math.sin(el); an = math.atan2(ty_ - ey, tx_ - ex)
        return ex, ey, ex + L2 * math.cos(an), ey + L2 * math.sin(an), False
    afrom = o.get("arms_from"); ak = o.get("arms_k", 1.0)
    if afrom == arms: afrom = None
    sols = []
    for sd in (-1, 1):
        ex, ey, hx, hy, fr = solve(arms, sd)
        if afrom:
            ex0, ey0, hx0, hy0, fr0 = solve(afrom, sd); ex, ey, hx, hy = lerp(ex0, ex, ak), lerp(ey0, ey, ak), lerp(hx0, hx, ak), lerp(hy0, hy, ak); fr = fr if ak > .5 else fr0
        sols.append((sd, ex, ey, hx, hy, fr))
    dom = arms if (not afrom or ak > .5) else afrom

    def draw_arm(sd, ex, ey, hx, hy, front=False):
        sx, sy = sd * SHX * ts, SHY
        a1 = math.atan2(ey - sy, ex - sx); a2 = math.atan2(hy - ey, hx - ex); bendang = abs((a2 - a1 + math.pi) % (2 * math.pi) - math.pi)
        fold = (ex, ey, a2 + math.pi / 2) if bendang > .35 else None
        limb(c, [((sx, sy), (ex, ey), 21, 19.5), ((ex, ey), (hx, hy), 19.5, 17)], sleeve, lside, hi=outfit in ("hoodie", "coat", "jacket", "pjs"), fold=fold)
        an = a2; cx_, cy_ = hx - 7 * math.cos(an), hy - 7 * math.sin(an)            # ribbed cuff
        cuff = tint(sleeve, .1) if outfit != "suit" else (0.96, 0.96, 1.0)
        c.save(); c.translate(cx_, cy_); c.rotate(an)
        rr(c, -8, -18, 8, 18, 5); fs(c, shade(cuff, .94), OW / .8)
        if outfit in ("hoodie", "sweater", "pjs"):
            for k_ in range(-3, 4):
                c.new_path(); c.move_to(-5, k_ * 4.6); c.line_to(5, k_ * 4.6); c.set_source_rgba(*shade(cuff, .7)); c.set_line_width(1.4); c.stroke()
        c.restore()
        return an
    if o.get("blanket"): sols = []
    # ---- torso
    def torso_path():
        if outfit == "dress":
            pts = [(-32, -292), (-54, -286), (-64, -268), (-63, -236), (-58, -206), (-76, -148), (-80, -132), (80, -132), (76, -148), (58, -206), (63, -236), (64, -268), (54, -286), (32, -292)]
        else:
            pts = [(-32, -292), (-55, -287), (-68, -271), (-69, -242), (-64, -206), (-58, -168), (-57, HEM), (57, HEM), (58, -168), (64, -206), (69, -242), (68, -271), (55, -287), (32, -292)]
        smooth(c, [(px * ts, py_) for (px, py_) in pts])
    if o.get("backpack") and not back:                                          # the bag itself, peeking out either side of the body
        bc = hexc(o["backpack"])
        bb = 3 * abs(math.sin(p - .7)) if walk else 0.0
        c.save(); c.translate(0, bb); rr(c, -92 * ts, -292, 92 * ts, -168, 26); fs(c, shade(bc, .9), OW / .8); c.restore()
        for sd in (-1, 1):
            rr(c, sd * 92 * ts - (14 if sd > 0 else -14) - 10, -250, sd * 92 * ts - (14 if sd > 0 else -14) + 10, -196, 7); fs(c, shade(bc, .78), 2.8)
        c.new_path(); c.arc(0, -300, 16, math.pi, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgba(*bc); c.set_line_width(4.5); c.stroke()
    if outfit == "hoodie" and not back:                                        # hood bunched behind the head
        smooth(c, HOOD(ts))
        fs(c, shade(top, .78), OW / .8)
        c.save(); smooth(c, HOOD(ts)); c.clip()
        c.new_path(); c.arc(0, HY, HR + 7, 0, 2 * math.pi); c.set_source_rgba(.05, .03, .15, .35); c.fill(); c.restore()   # inner shadow of the hood
    torso_path(); fs(c, body_col, OW / .8)
    c.save(); torso_path(); c.clip()
    g = cairo.LinearGradient(L * 70, -290, -L * 70, -150); g.add_color_stop_rgba(0, 1, 1, 1, .16); g.add_color_stop_rgba(.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, .05, .03, .15, .3)
    c.set_source(g); c.paint()
    if outfit in ("hoodie", "sweater", "pjs"):
        c.new_path(); c.rectangle(-80, HEM - 15, 160, 18); c.set_source_rgba(*shade(body_col, .86)); c.fill()                # ribbed hem band
        for k_ in range(-6, 7): c.new_path(); c.move_to(k_ * 9, HEM - 12); c.line_to(k_ * 9, HEM - 2); c.set_source_rgba(*shade(body_col, .76), .8); c.set_line_width(1.3); c.stroke()
        c.new_path(); c.move_to(-80, HEM - 15); c.line_to(80, HEM - 15); c.set_source_rgba(*INK, .75); c.set_line_width(2.4); c.stroke()
    if not back:
        for (a, b, cc) in (((-50, -262), (-30, -252), .66), ((50, -262), (30, -252), .66), ((-56, -200), (-38, -192), .7), ((56, -200), (38, -192), .7)):
            c.new_path(); c.move_to(a[0] * ts + tx, a[1]); c.curve_to(a[0] * .9 * ts + tx, a[1] + 5, b[0] * 1.05 * ts + tx, b[1] - 2, b[0] * ts + tx, b[1])
            c.set_source_rgba(*shade(body_col, cc)); c.set_line_width(2.6); c.set_line_cap(1); c.stroke()
        if outfit in ("hoodie", "sweater"):
            for (a, b) in (((-36 * lside, -268), (-30 * lside, -246)), ((-44 * lside, -238), (-40 * lside, -222))):    # light streaks
                c.new_path(); c.move_to(a[0] + tx, a[1]); c.line_to(b[0] + tx, b[1]); c.set_source_rgba(*tint(body_col, .45), .7); c.set_line_width(3); c.stroke()
    c.restore()
    if outfit == "hoodie" and not back:                                         # kangaroo pocket
        pk = [(-36 + tx, -222), (36 + tx, -222), (45 + tx, -172), (-45 + tx, -172)]
        smooth(c, [(px * ts, py_) for (px, py_) in pk], tension=.12); fs(c, shade(top, .93), 3.6)
        c.new_path(); c.move_to(-36 * ts + tx, -222); c.line_to(36 * ts + tx, -222); c.set_source_rgba(*shade(top, .62)); c.set_line_width(3); c.stroke()
        for sd in (-1, 1):
            c.new_path(); c.move_to(sd * 36 * ts + tx, -222); c.curve_to(sd * 28 * ts + tx, -212, sd * 32 * ts + tx, -186, sd * 45 * ts + tx, -173)
            c.set_source_rgba(*INK); c.set_line_width(2.8); c.stroke()
    if outfit == "jacket":
        poly(c, [(-18 + tx, -292), (tx, -232), (18 + tx, -292)]); fs(c, hexc(o.get("shirt", "#f2efe6")), 3.4)
        c.new_path(); c.move_to(tx, -232); c.line_to(tx, HEM); c.set_source_rgba(*INK); c.set_line_width(3.2); c.stroke()
        for sd in (-1, 1): poly(c, [(sd * 18 + tx, -292), (sd * 34 + tx, -258), (sd * 12 + tx, -250)]); fs(c, shade(top, .85), 3.2)
    if outfit == "suit":
        poly(c, [(-15 + tx, -294), (tx, -236), (15 + tx, -294)]); fs(c, (0.98, 0.98, 1.0), 3.2)
        poly(c, [(-5 + tx, -286), (tx, -240), (5 + tx, -286)]); c.set_source_rgba(*hexc(o.get("tie", "#3a2f6b"))); c.fill()
    if outfit == "pjs":
        for (dx, dy) in ((-30, -262), (22, -272), (-12, -222), (34, -206), (-40, -196), (10, -186)):
            c.new_path(); c.arc(dx * ts + tx, dy, 5, 0, 2 * math.pi); c.set_source_rgba(1, 1, .8, .9); c.fill()
    if outfit == "coat":
        c.save(); torso_path(); c.clip()
        for yy in (-246, -204):
            c.new_path(); c.rectangle(-90, yy, 180, 14); c.set_source_rgb(*hexc("#f2e14a")); c.fill()
            c.new_path(); c.rectangle(-90, yy + 4.5, 180, 5); c.set_source_rgb(.85, .88, .92); c.fill()
        c.restore()
    if o.get("backpack") and not back:                                          # straps over the shoulders
        bc = hexc(o["backpack"])
        for sd in (-1, 1):
            c.new_path(); c.move_to(sd * 40 * ts + tx * .5, -290); c.curve_to(sd * 50 * ts, -258, sd * 52 * ts, -228, sd * 50 * ts, -200)
            c.set_source_rgba(*INK); c.set_line_width(16); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgba(*bc); c.set_line_width(10); c.stroke()
    if back:
        if o.get("backpack"):
            bc = hexc(o["backpack"])
            rr(c, -50, -284, 50, -186, 20); fs(c, bc, 4.2); rr(c, -36, -240, 36, -196, 11); fs(c, shade(bc, .85), 3.4)
            c.new_path(); c.move_to(-30, -270); c.line_to(30, -270); c.set_source_rgba(*shade(bc, .6)); c.set_line_width(2.4); c.stroke()
        elif outfit == "hoodie":
            smooth(c, [(-50, -292), (0, -306), (50, -292), (34, -250), (0, -240), (-34, -250)]); fs(c, shade(top, .86), 3.8)
    for (sd, ex, ey, hx, hy, fr) in sols:                                       # side arms, over the torso edge
        if not fr:
            an = draw_arm(sd, ex, ey, hx, hy)
            fist = dom in ("jump",)
            hang = dom in ("idle", "walk", "carry")
            if dom == "shrug":                                                  # open palms up, fingers out to the side
                glove(c, hx, hy, (-.3 if sd > 0 else math.pi + .3), -sd, 0, 1.22)
            elif dom == "carry" and sd == -1:                                   # fist holding a book at the side
                c.save(); c.translate(hx + 4, hy + 18); c.rotate(-.12)
                rr(c, -15, -34, 15, 34, 3); fs(c, hexc(o.get("book", "#e8553a")), 3.2)
                c.new_path(); c.move_to(-9, -34); c.line_to(-9, 34); c.set_source_rgba(*INK, .5); c.set_line_width(2); c.stroke(); c.restore()
                c.save(); c.translate(hx, hy + 6); c.scale(1.18, 1.18)           # front-on fist: fingers wrapped round the book
                rr(c, -15, -8, 13, 24, 9); fs(c, GLOVE, 3.2)
                for i in range(4):
                    rr(c, -2, -6 + i * 7.6, 19, 2.6 + i * 7.6, 4.2); fs(c, GLOVE, 2.4)
                rr(c, -17, -10, 6, -1, 4.5); fs(c, GLOVE, 2.6)
                c.restore()
            else:
                glove(c, hx, hy, an - (sd * .22 if hang else 0), sd if hang else -sd, .45 if hang else (0 if dom in ("reach", "wave", "up") else .25), 1.22, fist)
    # ---- head
    tilt = o.get("tilt", 0.0) + (.025 * math.sin(t * 1.3 + ph) if not walk else .045 * math.sin(p - .5))
    c.save(); c.translate(tx * .8, -292); c.rotate(tilt); c.translate(-tx * .8, 292)
    head2(c, tx * .8, HY, HR, dict(o), t); c.restore()
    if not back and outfit in ("hoodie",):                                      # front rim of the hood around the chin
        cp = [(-66 * ts, -305), (-46, -287), (tx * .6, -279), (46, -287), (66 * ts, -305), (48 * ts, -307), (24, -297), (tx * .6, -293), (-24, -297), (-48 * ts, -307)]
        smooth(c, cp, tension=.35); fs(c, shade(top, .9), OW / .8)
        for sd in (-1, 1):
            b0 = sd * 10 + tx * .6; lag = (5 * math.sin(p - 1.2) if walk else 1.5 * math.sin(t * 1.15 + ph - 1.0)) + o.get("string_kick", 0.0)
            pts = [(b0, -288), (b0 + sd * 5 + lag * .3, -272), (b0 + lag * .6, -258), (b0 + sd * 5 + lag * .85, -244), (b0 + sd * 3 + lag, -234)]
            smooth(c, pts, closed=False); c.set_source_rgba(*INK); c.set_line_width(9.5); c.set_line_cap(1); c.stroke()
            smooth(c, pts, closed=False); c.set_source_rgba(*hexc(o.get("strings", "#62d6ea"))); c.set_line_width(5.2); c.stroke()
            rr(c, b0 + sd * 3 + lag - 4.5, -238, b0 + sd * 3 + lag + 4.5, -224, 2.5); fs(c, shade(hexc(o.get("strings", "#62d6ea")), .72), 2.6)
    if not back and outfit in ("sweater", "pjs", "coat"):                       # crew collar
        smooth(c, [(-44, -300), (-26, -288), (tx * .6, -284), (26, -288), (44, -300), (28, -298), (tx * .6, -292), (-28, -298)], tension=.3)
        fs(c, shade(body_col, .88), 3.2)
    if o.get("blanket"):
        bc = hexc(o["blanket"])
        smooth(c, [(-56, -300), (-96, -244), (-90, -140), (90, -140), (96, -244), (56, -300), (0, -310)], tension=.35); fs(c, bc, 4.5)
        c.new_path(); c.move_to(-12, -298); c.curve_to(-20, -236, -8, -180, -4, -142); c.set_source_rgba(*INK, .7); c.set_line_width(3.6); c.stroke()
        glove(c, -12, -232, math.pi / 2, 1, .7, 1.1); glove(c, 16, -238, math.pi / 2, -1, .7, 1.1)
    for (sd, ex, ey, hx, hy, fr) in sols:                                       # front arms over the chest
        if fr:
            an = draw_arm(sd, ex, ey, hx, hy, True)
            if dom == "watch" and sd == -1:
                glove(c, hx, hy, an, 1, .6, 1.15, fist=True)
                c.save(); c.translate(hx - 6 * math.cos(an), hy - 6 * math.sin(an)); c.rotate(an)
                rr(c, -5, -13, 5, 13, 3); fs(c, hexc("#2a2a3a"), 2.4); c.restore()
            elif dom == "phone" and sd == 1:
                glove(c, hx, hy, an, -sd, .5, 1.15)
                c.save(); c.translate(hx + 14 * math.cos(an), hy + 14 * math.sin(an)); c.rotate(an - math.pi / 2 - .5)
                rr(c, -13, -20, 13, 20, 4); fs(c, hexc("#22223a"), 2.6); rr(c, -9, -15, 9, 15, 2); c.set_source_rgba(.55, .8, 1, .9); c.fill(); c.restore()
            else:
                glove(c, hx, hy, an, -sd, .5, 1.15)
            if dom == "shh" and sd == 1 and (not afrom or ak > .8):
                c.save(); c.translate(hx, hy); rr(c, -5, -34, 5, -6, 5); fs(c, GLOVE, 3.0); c.restore()
    c.restore()
