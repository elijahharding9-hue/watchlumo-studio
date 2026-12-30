"""Round-head story style (reference: IG "What If You Were the MAFIA BOSS..." episodes).
Letterboxed panel inside 9:16, title above, EPISODE label below. Characters: white round heads,
dark-purple outlines, mitten hands, hoodies. Sets: detailed, softly lit, one-point perspective."""
import math
import cairocffi as cairo
import numpy as np
import cv2

W, H = 1080, 1920
PW, PH = 1080, 860          # the story panel
PY = 560                    # panel top in the 9:16 frame
INK = (0.17, 0.11, 0.32)    # outline purple
HEAD = (0.955, 0.945, 0.985)
SHADE = (0.85, 0.83, 0.93)


def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def cl(u): return max(0.0, min(1.0, u))
def lerp(a, b, u): return a + (b - a) * u
def seg(t, a, b): return ease(cl((t - a) / max(1e-6, b - a)))
def back(u, s=1.7): u = cl(u); u -= 1; return u * u * ((s + 1) * u + s) + 1


def rr(c, x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    c.new_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()


def fs(c, col, lw=5.0, a=1.0):
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(lw); c.stroke()


def poly(c, pts):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()


def shade(col, k): return tuple(max(0, min(1, v * k)) for v in col)


# ------------------------------------------------------------------ characters
def limb(c, x0, y0, a1, l1, a2, l2, w, col):
    """two-segment limb from (x0, y0); angles from straight down (radians, + = toward +x)."""
    ex, ey = x0 + l1 * math.sin(a1), y0 + l1 * math.cos(a1)
    hx, hy = ex + l2 * math.sin(a1 + a2), ey + l2 * math.cos(a1 + a2)
    c.set_line_cap(1); c.set_line_join(1)
    c.new_path(); c.move_to(x0, y0); c.line_to(ex, ey); c.line_to(hx, hy)
    c.set_source_rgba(*INK); c.set_line_width(w + 10); c.stroke_preserve()
    c.set_source_rgba(*col); c.set_line_width(w); c.stroke()
    return hx, hy


def mitten(c, x, y, r, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); fs(c, (0.99, 0.99, 1.0), 4.5)
    c.new_path(); c.arc(-r * .78, -r * .35, r * .42, 0, 2 * math.pi); fs(c, (0.99, 0.99, 1.0), 4.0)
    c.restore()


def head(c, x, y, R, o, t):
    """o: dict(look=(lx,ly), lid=0..1, brow=..., mouth=..., hair=..., glasses=False, back=False,
    light=-1..1 (key light side), turn=-1..1 (3/4 turn), amt=0..1 (mouth open for 'talk'))"""
    L = o.get("light", 0.6); tn = o.get("turn", 0.0)
    c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*HEAD); c.fill()
    c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()                          # shading: crescent away from the key light
    g = cairo.LinearGradient(x + L * R, y - R * .6, x - L * R, y + R * .7)
    g.add_color_stop_rgba(0, *SHADE, 0); g.add_color_stop_rgba(.45, *SHADE, .15); g.add_color_stop_rgba(1, *shade(SHADE, .86), .95)
    c.set_source(g); c.paint()
    c.new_path(); c.arc(x + L * R * .38, y - R * .45, R * .26, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .55); c.fill()
    c.restore()
    hair = o.get("hair")
    hx = x - tn * R * .12
    if hair == "slick":                                                                           # dark side-swept hair
        c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
        c.new_path(); c.move_to(hx - R * 1.1, y - R * .05); c.curve_to(hx - R * .9, y - R * 1.3, hx + R * .9, y - R * 1.35, hx + R * 1.1, y - R * .2)
        c.line_to(hx + R * .7, y - R * .35); c.curve_to(hx + R * .2, y - R * .62, hx - R * .4, y - R * .55, hx - R * 1.1, y - R * .05); c.close_path()
        c.set_source_rgba(.13, .11, .17); c.fill()
        c.new_path(); c.move_to(hx - R * .2, y - R * .9); c.curve_to(hx + R * .2, y - R * 1.0, hx + R * .5, y - R * .85, hx + R * .7, y - R * .6)
        c.set_source_rgba(1, 1, 1, .25); c.set_line_width(R * .07); c.stroke(); c.restore()
    if hair == "bun":
        c.new_path(); c.arc(hx + R * .1, y - R * 1.05, R * .38, 0, 2 * math.pi); fs(c, hexc("#6b3d24"), R * .08)
        c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
        c.new_path(); c.arc(hx, y - R * 1.02, R * .8, 0, 2 * math.pi); c.set_source_rgba(*hexc("#6b3d24")); c.fill(); c.restore()
    if hair == "helmet":                                                                          # mom's new bowl haircut
        c.save(); c.new_path(); c.move_to(hx - R * 1.12, y + R * .15); c.curve_to(hx - R * 1.25, y - R * 1.45, hx + R * 1.25, y - R * 1.45, hx + R * 1.12, y + R * .15)
        c.line_to(hx + R * .95, y + R * .15); c.line_to(hx + R * .95, y - R * .2); c.line_to(hx - R * .95, y - R * .2); c.line_to(hx - R * .95, y + R * .15); c.close_path()
        fs(c, hexc("#c8742e"), R * .07); c.new_path(); c.move_to(hx - R * .62, y - R * .82); c.curve_to(hx - R * .3, y - R * .98, hx + R * .3, y - R * .98, hx + R * .62, y - R * .82)
        c.set_source_rgba(1, 1, 1, .45); c.set_line_width(R * .07); c.stroke(); c.restore()
    if hair == "curly":
        for k in range(11):
            a = math.pi * (1.02 + k * .1); c.new_path(); c.arc(hx + R * .95 * math.cos(a), y + R * .95 * math.sin(a) + R * .05, R * .32, 0, 2 * math.pi); fs(c, hexc("#d9a53a"), R * .06)
    c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()                          # rim light on the lit edge
    a0 = -math.pi * .42 if L >= 0 else math.pi * .58
    c.new_path(); c.arc(x - (1 if L >= 0 else -1) * R * .06, y + R * .03, R * .97, a0, a0 + math.pi * .78)
    rc = o.get("rim"); c.set_source_rgba(*(rc or (1, .97, .9)), (.55 * abs(L)) if rc is None else .8); c.set_line_width(R * (.09 if rc is None else .12)); c.stroke(); c.restore()
    c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(max(3.0, R * .085)); c.stroke()
    if hair == "spiky":                                                                           # the hero: brown spikes over the outline
        c.new_path(); n = 10
        for k in range(n + 1):
            a = math.pi * (1.06 + .88 * k / n); r = R * (1.0 if k % 2 == 0 else 1.2)
            if k == 0: c.move_to(hx + r * math.cos(a), y + r * math.sin(a) + R * .02)
            else: c.line_to(hx + r * math.cos(a), y + r * math.sin(a) + R * .02)
        for k in range(7):                                                                        # jagged fringe back to the left
            fx = hx + R * (.92 - k * .3); fy = y - R * (.42 if k % 2 == 0 else .58) - R * .1 * math.cos((fx - hx) / R * 1.3)
            c.line_to(fx, fy)
        c.close_path(); fs(c, hexc("#5a3522"), R * .07)
        c.new_path(); c.move_to(hx - R * .35, y - R * .85); c.curve_to(hx, y - R * .98, hx + R * .3, y - R * .95, hx + R * .55, y - R * .78)
        c.set_source_rgba(1, .9, .8, .3); c.set_line_width(R * .07); c.stroke()
    if hair == "tuft":                                                                            # little kid: a curl on top
        c.new_path(); c.move_to(hx - R * .25, y - R * .97); c.curve_to(hx - R * .2, y - R * 1.45, hx + R * .45, y - R * 1.4, hx + R * .2, y - R * 1.1)
        c.curve_to(hx + R * .05, y - R * 1.25, hx - R * .05, y - R * 1.15, hx + R * .05, y - R * .99)
        c.set_source_rgba(*hexc("#7a4a2a")); c.set_line_width(R * .1); c.set_line_cap(1); c.stroke()
        c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
        c.new_path(); c.arc(hx, y - R * 1.05, R * .62, 0, 2 * math.pi); c.set_source_rgba(*hexc("#7a4a2a")); c.fill(); c.restore()
        c.new_path(); c.arc(x, y, R, -math.pi * .82, -math.pi * .18); c.set_source_rgba(*INK); c.set_line_width(max(3.0, R * .085)); c.stroke()
    if hair == "ffhelmet":                                                                        # firefighter helmet
        hc = hexc(o.get("helmet", "#d8261c"))
        c.new_path(); c.save(); c.translate(hx, y - R * .3); c.scale(R * 1.5, R * .22); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, hc, R * .07)
        c.new_path(); c.arc(hx, y - R * .3, R * 1.02, math.pi, 2 * math.pi); c.close_path(); fs(c, hc, R * .07)
        c.new_path(); c.move_to(hx, y - R * 1.3); c.line_to(hx, y - R * .35); c.set_source_rgba(*shade(hc, .7)); c.set_line_width(R * .14); c.stroke()
        if not o.get("back"):
            c.new_path(); c.move_to(hx, y - R * .95); c.line_to(hx + R * .26, y - R * .72); c.line_to(hx, y - R * .45); c.line_to(hx - R * .26, y - R * .72); c.close_path()
            fs(c, hexc("#f2c230"), R * .05)
        c.new_path(); c.arc(hx - R * .45, y - R * .85, R * .2, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(1, 1, 1, .45); c.set_line_width(R * .08); c.stroke()
    if o.get("back"):
        if hair in ("spiky", "slick", "curly", "bun"):                                            # back of the head: mostly hair
            col = {"spiky": hexc("#5a3522"), "slick": (.13, .11, .17), "curly": hexc("#d9a53a"), "bun": hexc("#6b3d24")}[hair]
            c.save(); c.new_path(); c.arc(x, y, R * 1.0, 0, 2 * math.pi); c.clip()
            c.new_path(); c.move_to(x - R * 1.1, y + R * .3)
            for k in range(9): c.line_to(x - R * .9 + k * R * .225, y + R * (.42 if k % 2 else .28))
            c.line_to(x + R * 1.1, y + R * .3); c.line_to(x + R * 1.1, y - R * 1.2); c.line_to(x - R * 1.1, y - R * 1.2); c.close_path()
            c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(R * .06); c.stroke()
            c.new_path(); c.arc(x + R * .25, y - R * .45, R * .35, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(1, .9, .8, .25); c.set_line_width(R * .08); c.stroke()
            c.restore()
            c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(max(3.0, R * .085)); c.stroke()
        return
    lx, ly = o.get("look", (0, 0)); lx = (lx + tn * .3) * R; ly *= R
    tb = t + o.get("bph", 0.0); blink = t > .6 and (tb % 3.3) < .12
    lid = 1.0 if blink else o.get("lid", 0.0)
    for sd in (-1, 1):
        sp = .33 * (1 - .28 * tn * sd)                                                             # far eye squeezes toward the edge
        ew = .14 * (1 + .18 * tn * sd)
        ex, ey = x + sd * R * sp + lx, y - R * .02 + ly
        if o.get("wink") and sd == 1:
            c.new_path(); c.move_to(ex - R * .16, ey + R * .02); c.curve_to(ex - R * .06, ey - R * .14, ex + R * .06, ey - R * .14, ex + R * .16, ey + R * .02)
            c.set_source_rgba(*INK); c.set_line_width(R * .07); c.set_line_cap(1); c.stroke()
        elif lid > .85:                                                                           # closed (blink): a soft curved line, no box
            c.new_path(); c.move_to(ex - R * .15, ey - R * .01); c.curve_to(ex - R * .05, ey + R * .07, ex + R * .05, ey + R * .07, ex + R * .15, ey - R * .01)
            c.set_source_rgba(*INK); c.set_line_width(R * .065); c.set_line_cap(1); c.stroke()
        else:
            c.new_path(); c.save(); c.translate(ex, ey); c.scale(R * ew, R * .21); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*INK); c.fill()
            c.new_path(); c.arc(ex + R * .04, ey - R * .07, R * .05, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .95); c.fill()
        if o.get("tears"):
            c.new_path(); c.move_to(ex, ey + R * .2); c.curve_to(ex - R * .08, ey + R * .32, ex - R * .05, ey + R * .42, ex, ey + R * .42)
            c.curve_to(ex + R * .05, ey + R * .42, ex + R * .08, ey + R * .32, ex, ey + R * .2); c.set_source_rgba(.45, .75, 1, .9); c.fill()
        if 0 < lid <= .85 and not (o.get("wink") and sd == 1):                                  # eyelid: clipped to the eye, shaded like the face
            c.save(); c.new_path(); c.save(); c.translate(ex, ey); c.scale(R * ew * 1.18, R * .25); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.clip()
            sh = (.5 + .5 * (-L * sd)) * .55
            c.new_path(); c.rectangle(ex - R * .3, ey - R * .3, R * .6, R * .52 * lid); c.set_source_rgba(*[lerp(h, s_, sh) for h, s_ in zip(HEAD, SHADE)]); c.fill(); c.restore()
            yl = ey - R * .25 + R * .5 * lid; wl = R * ew * 1.05
            c.new_path(); c.move_to(ex - wl, yl); c.line_to(ex + wl, yl)
            c.set_source_rgba(*INK); c.set_line_width(R * .06); c.set_line_cap(1); c.stroke()
        b = o.get("brow", "flat"); by = ey - R * .32
        tilt = {"flat": 0, "smug": .25, "worry": .35, "angry": -.45, "up": .12}.get(b, 0) * sd
        if b == "smug" and sd == 1: tilt = -.15; by -= R * .05                                        # one brow up = cocky
        lift = -R * .08 if b in ("up", "worry") else 0
        c.new_path(); c.move_to(ex - R * .16, by + lift - tilt * R * .2); c.line_to(ex + R * .16, by + lift + tilt * R * .2)
        c.set_source_rgba(*INK); c.set_line_width(R * .08); c.set_line_cap(1); c.stroke()
    if o.get("sweat"):
        sx_, sy_ = x + R * .78 + lx * .5, y - R * .45
        c.new_path(); c.move_to(sx_, sy_ - R * .2); c.curve_to(sx_ - R * .12, sy_, sx_ - R * .1, sy_ + R * .12, sx_, sy_ + R * .12)
        c.curve_to(sx_ + R * .1, sy_ + R * .12, sx_ + R * .12, sy_, sx_, sy_ - R * .2); fs(c, (.6, .85, 1), R * .04)
    if o.get("blush"):
        for sd in (-1, 1):
            c.new_path(); c.save(); c.translate(x + sd * R * .5 + lx * .8, y + R * .25 + ly); c.scale(R * .14, R * .07); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(1, .45, .55, .45); c.fill()
    if o.get("glasses"):
        for sd in (-1, 1):
            c.new_path(); c.arc(x + sd * R * .33 * (1 - .28 * tn * sd) + lx, y - R * .02 + ly, R * .25, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(R * .05); c.stroke()
        c.new_path(); c.move_to(x - R * .08 + lx, y - R * .04 + ly); c.line_to(x + R * .08 + lx, y - R * .04 + ly); c.stroke()
    m = o.get("mouth", "smile"); mx, my = x + lx * 1.1, y + R * .42 + ly
    amt = None
    vis = o.get("vis")
    if m == "talk" and vis:                                                                        # word-driven mouth shapes
        a_ = min(1.0, o.get("amt", .6)); c.set_source_rgba(*INK); c.set_line_width(R * .07); c.set_line_cap(1); c.new_path()
        if vis == "closed" or a_ < .1:
            c.move_to(mx - R * .12, my); c.curve_to(mx - R * .04, my + R * .02, mx + R * .04, my + R * .02, mx + R * .12, my); c.stroke(); return
        if vis == "o":
            rw, rh = R * (.09 + .05 * a_), R * (.11 + .07 * a_)
        elif vis == "wide":
            rw, rh = R * (.22 + .04 * a_), R * (.08 + .14 * a_)
        elif vis == "f":
            rw, rh = R * .16, R * .05
        else:
            rw, rh = R * (.16 + .03 * a_), R * (.07 + .11 * a_)
        c.save(); c.translate(mx, my); c.scale(rw, rh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        if vis in ("wide", "mid") and rh > R * .08:
            c.new_path(); c.save(); c.translate(mx, my - rh * .55); c.scale(rw * .7, rh * .28); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, .95); c.fill()
            c.new_path(); c.save(); c.translate(mx, my + rh * .5); c.scale(rw * .55, rh * .35); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.85, .35, .45); c.fill()
        if vis == "f":
            c.new_path(); c.rectangle(mx - rw * .6, my - rh * 1.2, rw * 1.2, rh * .9); c.set_source_rgba(1, 1, 1, .95); c.fill()
        return
    if m == "talk":
        amt = o.get("amt")
        if amt is None: amt = 1.0 if (t * 7.5) % 2 < 1 else 0.0
        m = "open" if amt > .12 else "flat"
    c.set_source_rgba(*INK); c.set_line_width(R * .07); c.set_line_cap(1); c.new_path()
    if m == "smile": c.arc(mx, my - R * .14, R * .16, .25 * math.pi, .75 * math.pi); c.stroke()
    elif m == "grin":
        c.move_to(mx - R * .2, my - R * .04); c.curve_to(mx - R * .1, my + R * .16, mx + R * .1, my + R * .16, mx + R * .2, my - R * .04); c.close_path(); c.fill()
    elif m == "smirk": c.move_to(mx - R * .14, my); c.curve_to(mx - R * .02, my + R * .05, mx + R * .1, my + R * .02, mx + R * .18, my - R * .09); c.stroke()
    elif m == "flat": c.move_to(mx - R * .11, my); c.line_to(mx + R * .11, my); c.stroke()
    elif m == "frown": c.arc(mx, my + R * .14, R * .14, 1.25 * math.pi, 1.75 * math.pi); c.stroke()
    elif m == "o": c.arc(mx, my, R * .08, 0, 2 * math.pi); c.fill()
    elif m == "open":
        k = 1.0 if amt is None else .45 + .55 * min(1, amt)
        c.save(); c.translate(mx, my); c.scale(R * .17 * (.8 + .2 * k), R * .13 * k); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill_preserve()
        c.stroke(); c.new_path(); c.arc(mx, my + R * .07 * k, R * .07 * k, math.pi, 2 * math.pi); c.set_source_rgba(.85, .35, .45); c.fill()


def person(c, x, y, s, t, o=None):
    """feet at (x, y). o: top (hoodie color), pants, outfit 'hoodie|suit|sweater|dress', walk (speed or 0), arms preset, + head opts."""
    o = o or {}
    top = hexc(o.get("top", "#f08a2c")); pants = hexc(o.get("pants", "#23284a"))
    outfit = o.get("outfit", "hoodie")
    walk = o.get("walk", 0.0); p = t * 2 * math.pi * walk
    bob = abs(math.sin(p)) * 9 * s if walk else 2 * s * math.sin(t * 2.1)
    L = o.get("light", 0.6); tn = o.get("turn", 0.0)
    ph = o.get("bph", 0.0) * 1.7
    sway = 0.0 if (walk or o.get("seated") or o.get("still")) else 2.6 * math.sin(t * 1.15 + ph)
    c.save(); c.translate(x + sway * s, y - bob); c.scale(s, s)
    if o.get("shadow", True) and not o.get("seated"):                                             # soft contact shadow on the floor
        c.save(); c.translate(0, bob / s); c.scale(1, .22)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 115); g.add_color_stop_rgba(0, .1, .06, .2, .42); g.add_color_stop_rgba(.6, .1, .06, .2, .22); g.add_color_stop_rgba(1, .1, .06, .2, 0)
        c.set_source(g); c.arc(0, 0, 115, 0, 2 * math.pi); c.fill(); c.restore()
    if o.get("seated"):                                                                           # seated, facing us: lap + shins hanging to the floor
        rr(c, -58, -126, 58, -92, 14); fs(c, pants, 4.5)
        for sd in (-1, 1):
            c.set_line_cap(1); c.new_path(); c.move_to(sd * 26, -100); c.line_to(sd * 28, -14)
            c.set_source_rgba(*INK); c.set_line_width(38); c.stroke_preserve(); c.set_source_rgba(*pants); c.set_line_width(28); c.stroke()
            rr(c, sd * 28 - 21, -20, sd * 28 + 21, 0, 9); fs(c, (0.93, 0.93, 0.97), 4.5)
    if not o.get("seated"):                                                                       # legs: thigh + shin with a knee bend
        for sd, ph in ((-1, 0.0), (1, math.pi)):
            hx, hy = sd * 22, -118
            if walk and abs(tn) >= .45:                                                              # side walk: swing with a knee bend
                dr = 1 if tn > 0 else -1
                a = .42 * math.sin(p + ph) * dr; bend = max(0.0, math.sin(p + ph + 1.9)) * .75 * dr
                kx, ky = hx + 56 * math.sin(a), hy + 56 * math.cos(a)
                fx, fy = kx + 54 * math.sin(a - bend), ky + 54 * math.cos(a - bend)
            elif o.get("legs") == "tuck":                                                            # mid-jump: knees up and out
                kx, ky = hx + sd * 40, hy + 34; fx, fy = hx + sd * 30, hy + 74
            else:                                                                                   # toward camera: the stepping leg lifts
                lift = max(0.0, math.sin(p + ph)) if walk else 0.0
                kx, ky = hx + sd * 7 * lift, hy + 56 - 6 * lift
                fx, fy = hx + sd * 2 * lift, hy + 110 - 30 * lift
            c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.move_to(hx, hy); c.line_to(kx, ky); c.line_to(fx, fy)
            c.set_source_rgba(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgba(*pants); c.set_line_width(30); c.stroke()
            fd = 1 if o.get("turn", 0) >= 0 else -1
            rr(c, fx - 20 + fd * 6, fy - 8, fx + 22 + fd * 6, fy + 12, 10); fs(c, (0.93, 0.93, 0.97), 4.5)
            c.new_path(); c.move_to(fx - 18 + fd * 6, fy + 7); c.line_to(fx + 20 + fd * 6, fy + 7); c.set_source_rgba(.55, .6, .78); c.set_line_width(4); c.stroke()
    arms = o.get("arms", "walk" if walk else "idle")
    sw = 10 * math.sin(p) if walk else 3 * math.sin(t * 1.7)
    TG = {"idle": ((-88, -130 + sw), (88, -130 - sw)), "walk": ((-90, -134 + sw), (90, -134 - sw)),
          "mouth": ((-20, -292), (20, -290)), "shrug": ((-128, -262), (128, -262)), "point": ((-70, -128), (150, -318)),
          "hips": ((-66, -150), (66, -150)), "desk": ((-46, -150), (46, -150)), "wave": ((-70, -128), (118, -372 + 14 * math.sin(t * 9))),
          "cross": ((30, -196), (-30, -186)), "up": ((-92, -420), (92, -420)), "cheeks": ((-52, -318), (52, -318)),
          "chest": ((-88, -130 + sw), (14, -206)), "shh": ((-88, -130 + sw), (4, -288)), "cup": ((-104, -404 + 12 * math.sin(t * 8)), (50, -298)),
          "jump": ((-120, -400), (120, -400)), "hold": ((-104, -176), (104, -176)), "reach": ((-70, -128), (128, -230))}
    g = o.get("gesture", 0.0)
    if g and arms in ("idle", "chest"):                                                            # talking hand beats
        TG["idle"] = (TG["idle"][0], (lerp(88, 74, g), lerp(-130, -222, g)))
    ELB = {"mouth": ((-74, -176), (74, -178)), "cheeks": ((-92, -200), (92, -200)), "chest": (None, (84, -168)), "shh": (None, (76, -184)),
           "cup": (None, (100, -214))}
    FRONT = ("mouth", "cheeks", "cross", "desk", "chest", "shh", "cup")
    def solve(name, sd):
        tg_ = TG.get(name, TG["idle"]); tx, ty = tg_[0 if sd < 0 else 1]
        sx, sy = sd * 56, -250; l1, l2 = 70.0, 66.0
        if name in ELB and ELB[name][0 if sd < 0 else 1] is not None:
            ex, ey = ELB[name][0 if sd < 0 else 1]; return ex, ey, tx, ty, True
        dx, dy = tx - sx, ty - sy; d = max(1e-3, min(l1 + l2 - .5, math.hypot(dx, dy)))
        a0 = math.atan2(dy, dx); ca = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); ca = max(-1, min(1, ca))
        el = a0 + sd * math.acos(ca) * (-1 if name in ("cross", "hips") else 1)                    # elbows bend outward
        ex, ey = sx + l1 * math.cos(el), sy + l1 * math.sin(el)
        an = math.atan2(ty - ey, tx - ex); return ex, ey, ex + l2 * math.cos(an), ey + l2 * math.sin(an), False
    afrom = o.get("arms_from"); ak = o.get("arms_k", 1.0)
    if afrom == arms: afrom = None
    sleeve = top if outfit != "suit" else hexc("#1b1a24")
    hands = []; late = []
    for sd in ((-1, 1) if not o.get("blanket") else ()):                                           # arms are under a blanket
        ex, ey, hx, hy, fr = solve(arms, sd)
        if afrom:                                                                                   # blend from the previous pose (ak may overshoot past 1)
            ex0, ey0, hx0, hy0, fr0 = solve(afrom, sd)
            ex, ey, hx, hy = lerp(ex0, ex, ak), lerp(ey0, ey, ak), lerp(hx0, hx, ak), lerp(hy0, hy, ak)
            fr = fr if ak > .5 else fr0
        sx, sy = sd * 56, -250
        if fr: late.append(((sx, sy), (ex, ey), (hx, hy)))
        else:
            c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.move_to(sx, sy); c.line_to(ex, ey); c.line_to(hx, hy)
            c.set_source_rgba(*INK); c.set_line_width(36); c.stroke_preserve(); c.set_source_rgba(*sleeve); c.set_line_width(26); c.stroke()
        hands.append((hx, hy))
    dom = arms if (not afrom or ak > .5) else afrom
    front_hands = dom in FRONT and bool(hands)
    # torso
    c.new_path(); c.move_to(-60, -262); c.curve_to(-66, -200, -62, -150, -56, -114); c.line_to(56, -114); c.curve_to(62, -150, 66, -200, 60, -262)
    c.curve_to(30, -278, -30, -278, -60, -262); c.close_path()
    if outfit == "suit":
        fs(c, hexc("#1b1a24"), 5)
        poly(c, [(-16, -268), (0, -200), (16, -268)]); fs(c, (0.98, 0.98, 1.0), 3.5)
        poly(c, [(-5, -258), (0, -210), (5, -258)]); c.set_source_rgba(*hexc(o.get("tie", "#3a2f6b"))); c.fill()
    elif outfit == "sweater":
        fs(c, top, 5)
        if not o.get("back"):
            c.new_path(); c.move_to(-24, -270); c.line_to(0, -238); c.line_to(24, -270); c.set_source_rgba(*INK); c.set_line_width(4.5); c.stroke()
    elif outfit == "dress":
        fs(c, top, 5)
        c.new_path(); c.move_to(-56, -120); c.line_to(-72, -70); c.line_to(72, -70); c.line_to(56, -120); c.close_path(); fs(c, top, 5)
    elif outfit == "coat":                                                                       # firefighter turnout coat
        fs(c, top, 5)
        c.save(); c.new_path(); c.move_to(-60, -262); c.curve_to(-66, -200, -62, -150, -56, -114); c.line_to(56, -114); c.curve_to(62, -150, 66, -200, 60, -262)
        c.curve_to(30, -278, -30, -278, -60, -262); c.close_path(); c.clip()
        for yy in (-205, -140):
            c.new_path(); c.rectangle(-80, yy, 160, 14); c.set_source_rgb(*hexc("#f2e14a")); c.fill()
            c.new_path(); c.rectangle(-80, yy + 4, 160, 6); c.set_source_rgb(.85, .88, .92); c.fill()
        c.restore()
        c.new_path(); c.move_to(0, -270); c.line_to(0, -116); c.set_source_rgba(*INK); c.set_line_width(4); c.stroke()
    elif outfit == "pjs":
        fs(c, top, 5)
        for k, (dx, dy) in enumerate(((-30, -225), (22, -240), (-12, -180), (34, -160), (-38, -140), (10, -130))):
            c.new_path(); c.arc(dx, dy, 5, 0, 2 * math.pi); c.set_source_rgba(1, 1, .8, .9); c.fill()
        for yy in (-240, -205, -170): c.new_path(); c.arc(0, yy, 4.5, 0, 2 * math.pi); c.set_source_rgba(*INK); c.fill()
    else:
        fs(c, top, 5)
        c.new_path(); c.save(); c.translate(0, -262); c.scale(48, 17); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, shade(top, .82), 4)
        if not o.get("back"):
            for sd in (-1, 1):
                c.new_path(); c.move_to(sd * 12, -256); c.line_to(sd * 15, -210); c.set_source_rgba(.55, .85, .95); c.set_line_width(5); c.stroke()
                c.new_path(); c.arc(sd * 15, -206, 4.5, 0, 2 * math.pi); c.set_source_rgba(.55, .85, .95); c.fill()
            rr(c, -36, -172, 36, -128, 10); fs(c, shade(top, .86), 4)
    c.save(); c.new_path(); c.move_to(-60, -262); c.curve_to(-66, -200, -62, -150, -56, -114); c.line_to(56, -114); c.curve_to(62, -150, 66, -200, 60, -262)
    c.curve_to(30, -278, -30, -278, -60, -262); c.close_path(); c.clip()
    g = cairo.LinearGradient(L * 70, -260, -L * 70, -120); g.add_color_stop_rgba(0, 1, .97, .9, .22); g.add_color_stop_rgba(.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, .08, .04, .18, .32)
    c.set_source(g); c.paint(); c.restore()
    for (a, b, h) in late:                                                                         # front arms drawn over the torso
        c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.move_to(*a); c.line_to(*b); c.line_to(*h)
        c.set_source_rgba(*INK); c.set_line_width(36); c.stroke_preserve(); c.set_source_rgba(*sleeve); c.set_line_width(26); c.stroke()
    if not front_hands:
        for (hx, hy) in hands: mitten(c, hx, hy, 17)
    if o.get("back"):                                                                             # hood seen from behind
        c.new_path(); c.save(); c.translate(0, -282); c.scale(58, 30); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, shade(top, .85), 5)
    if o.get("blanket"):                                                                          # a rescue blanket round the shoulders
        bc = hexc(o["blanket"])
        c.new_path(); c.move_to(-58, -282); c.curve_to(-96, -240, -100, -150, -84, -96); c.line_to(84, -96); c.curve_to(100, -150, 96, -240, 58, -282)
        c.curve_to(30, -296, -30, -296, -58, -282); c.close_path(); fs(c, bc, 5)
        c.new_path(); c.move_to(-14, -282); c.curve_to(-20, -210, -10, -150, -6, -98); c.set_source_rgba(*INK, .7); c.set_line_width(4); c.stroke()
        c.new_path(); c.move_to(-60, -200); c.curve_to(-50, -170, -44, -140, -46, -104); c.set_source_rgba(*shade(bc, .75)); c.set_line_width(6); c.stroke()
        for (hx, hy) in hands[:0]: pass
        mitten(c, -10, -190, 17); mitten(c, 14, -194, 17)
    tilt = o.get("tilt", 0.0) + (.035 * math.sin(t * 1.3 + ph) if not walk else .02 * math.sin(p))
    c.save(); c.translate(tn * 6, -262); c.rotate(tilt); c.translate(-tn * 6, 262)
    ho = dict(o); head(c, tn * 6, -330, 62, ho, t); c.restore()
    if front_hands:
        for (hx, hy) in hands: mitten(c, hx, hy, 17)
        if dom == "shh" and (not afrom or ak > .8):
            hx, hy = hands[1]; rr(c, hx - 5, hy - 30, hx + 5, hy - 6, 5); fs(c, (0.99, 0.99, 1.0), 3.5)
    c.restore()


# ------------------------------------------------------------------ speech bubble
def bubble(c, x, y, text, k, size=40, tail=(0, 1), maxw=520, shout=False):
    if k <= 0: return
    c.save(); c.select_font_face("Poppins", 0, 1); c.set_font_size(size)
    words = text.split(); lines = []; cur = ""
    for w in words:
        tt = (cur + " " + w).strip()
        if c.text_extents(tt)[2] > maxw and cur: lines.append(cur); cur = w
        else: cur = tt
    lines.append(cur)
    tw = max(c.text_extents(l)[2] for l in lines); th = size * 1.2 * len(lines)
    q = back(min(1, k / .35)); c.translate(x, y); c.scale(q, q)
    w2, h2 = tw / 2 + 30, th / 2 + 22
    tx, ty = tail[0] * w2 * .4, h2
    def path(ox=0, oy=0):
        rr(c, -w2 + ox, -h2 + oy, w2 + ox, h2 + oy, 30)
        c.move_to(tx - 18 + ox, ty - 2 + oy); c.line_to(tx + tail[0] * 30 + ox, ty + 34 * tail[1] + oy); c.line_to(tx + 18 + ox, ty - 2 + oy)
    if shout:                                                                                      # jagged shout burst
        def path(ox=0, oy=0):
            n = 22; c.new_path()
            for i in range(n):
                a = 2 * math.pi * i / n; r = 1.0 if i % 2 == 0 else 1.22
                px_, py_ = ox + math.cos(a) * (w2 + 14) * r, oy + math.sin(a) * (h2 + 14) * r
                (c.move_to if i == 0 else c.line_to)(px_, py_)
            c.close_path()
    path(5, 9); c.set_source_rgba(.08, .04, .16, .28); c.fill()                                      # soft drop shadow
    path(); fs(c, (1, 1, 1) if not shout else (1, .97, .75), 5)
    c.set_source_rgba(*INK)
    for i, l in enumerate(lines):
        e = c.text_extents(l); c.move_to(-e[2] / 2 - e[0], -th / 2 + size * (i + .95) * 1.2 - size * .2); c.show_text(l)
    c.restore()


# ------------------------------------------------------------------ frame furniture
def furniture(c, title, ep="EPISODE - 1"):
    c.set_source_rgb(0, 0, 0); c.paint()
    c.select_font_face("Poppins", 0, 1); size = 50; c.set_font_size(size)
    lines = title.split("\n"); y0 = PY - 40 - (len(lines) - 1) * size * 1.25
    for i, l in enumerate(lines):
        e = c.text_extents(l); c.move_to(W / 2 - e[2] / 2 - e[0], y0 + i * size * 1.25); c.set_source_rgb(1, 1, 1); c.show_text(l)
    c.set_font_size(36); e = c.text_extents(ep); c.move_to(W / 2 - e[2] / 2 - e[0], PY + PH + 70); c.show_text(ep)


def panel_fx(img, bloom=.22, vig=.35):
    """img: HxWx4 uint8 (BGRA). soft bloom + vignette, like the reference's lit sets."""
    small = cv2.resize(img[:, :, :3], (PW // 4, PH // 4), interpolation=cv2.INTER_AREA)
    br = cv2.GaussianBlur(cv2.threshold(small, 200, 255, cv2.THRESH_TOZERO)[1], (0, 0), 9)
    br = cv2.resize(br, (PW, PH), interpolation=cv2.INTER_LINEAR)
    out = cv2.addWeighted(img[:, :, :3], 1.0, br, bloom, 0)
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    v = 1 - vig * (((xx - PW / 2) / (PW / 2)) ** 2 * .6 + ((yy - PH / 2) / (PH / 2)) ** 2 * .5)
    return (out.astype(np.float32) * np.clip(v, 0, 1)[..., None]).clip(0, 255).astype(np.uint8)


_VIG = {}
def panel_fx_fast(bgr, bloom=.22, vig=.35):
    if vig not in _VIG:
        yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
        v = 1 - vig * (((xx - PW / 2) / (PW / 2)) ** 2 * .6 + ((yy - PH / 2) / (PH / 2)) ** 2 * .5)
        _VIG[vig] = (np.clip(v, 0, 1) * 255).astype(np.uint8)
    small = cv2.resize(bgr, (PW // 4, PH // 4), interpolation=cv2.INTER_AREA)
    br = cv2.GaussianBlur(cv2.threshold(small, 200, 255, cv2.THRESH_TOZERO)[1], (0, 0), 9)
    out = cv2.addWeighted(bgr, 1.0, cv2.resize(br, (PW, PH)), bloom, 0)
    return cv2.multiply(out, cv2.merge([_VIG[vig]] * 3), scale=1 / 255)
