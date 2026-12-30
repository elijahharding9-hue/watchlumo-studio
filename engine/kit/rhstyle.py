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
    """o: dict(look=(lx,ly), lid=0..1, brow='flat|smug|worry|angry|up', mouth='smile|smirk|flat|open|o|frown|talk', hair=None|..., glasses=False, back=False)"""
    c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*HEAD); c.fill()
    c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()                          # soft shading crescent
    c.new_path(); c.arc(x + R * .55, y + R * .5, R * 1.05, 0, 2 * math.pi); c.set_source_rgba(*SHADE, .55); c.fill()
    c.new_path(); c.arc(x - R * .35, y - R * .45, R * .28, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .6); c.fill()
    c.restore()
    hair = o.get("hair")
    if hair == "slick":                                                                           # dark side-swept hair
        c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
        c.new_path(); c.move_to(x - R * 1.1, y - R * .05); c.curve_to(x - R * .9, y - R * 1.3, x + R * .9, y - R * 1.35, x + R * 1.1, y - R * .2)
        c.line_to(x + R * .7, y - R * .35); c.curve_to(x + R * .2, y - R * .62, x - R * .4, y - R * .55, x - R * 1.1, y - R * .05); c.close_path()
        c.set_source_rgba(.13, .11, .17); c.fill(); c.restore()
    if hair == "bun":
        c.new_path(); c.arc(x + R * .1, y - R * 1.05, R * .38, 0, 2 * math.pi); fs(c, hexc("#6b3d24"), R * .08)
        c.save(); c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
        c.new_path(); c.arc(x, y - R * .9, R * .95, 0, 2 * math.pi); c.set_source_rgba(*hexc("#6b3d24")); c.fill(); c.restore()
    if hair == "helmet":                                                                          # mom's new bowl haircut
        c.save(); c.new_path(); c.move_to(x - R * 1.12, y + R * .15); c.curve_to(x - R * 1.25, y - R * 1.45, x + R * 1.25, y - R * 1.45, x + R * 1.12, y + R * .15)
        c.line_to(x + R * .95, y + R * .15); c.line_to(x + R * .95, y - R * .2); c.line_to(x - R * .95, y - R * .2); c.line_to(x - R * .95, y + R * .15); c.close_path()
        fs(c, hexc("#c8742e"), R * .07); c.new_path(); c.move_to(x - R * .7, y - R * .95); c.curve_to(x - R * .3, y - R * 1.12, x + R * .3, y - R * 1.12, x + R * .7, y - R * .95)
        c.set_source_rgba(1, 1, 1, .45); c.set_line_width(R * .07); c.stroke(); c.restore()
    if hair == "curly":
        for k in range(11):
            a = math.pi * (1.02 + k * .1); c.new_path(); c.arc(x + R * .95 * math.cos(a), y + R * .95 * math.sin(a) + R * .05, R * .32, 0, 2 * math.pi); fs(c, hexc("#d9a53a"), R * .06)
    c.new_path(); c.arc(x, y, R, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(max(3.0, R * .085)); c.stroke()
    if o.get("back"): return
    lx, ly = o.get("look", (0, 0)); lx *= R; ly *= R
    blink = (t % 3.3) < .12
    lid = 1.0 if blink else o.get("lid", 0.0)
    for sd in (-1, 1):
        ex, ey = x + sd * R * .33 + lx, y - R * .02 + ly
        c.new_path(); c.save(); c.translate(ex, ey); c.scale(R * .14, R * .21); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*INK); c.fill()
        c.new_path(); c.arc(ex + R * .04, ey - R * .07, R * .05, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .95); c.fill()
        if lid > 0:                                                                               # half-lidded / blink
            c.new_path(); c.rectangle(ex - R * .2, ey - R * .26, R * .4, R * .45 * lid); c.set_source_rgba(*HEAD); c.fill()
            c.new_path(); c.move_to(ex - R * .17, ey - R * .26 + R * .45 * lid); c.line_to(ex + R * .17, ey - R * .26 + R * .45 * lid)
            c.set_source_rgba(*INK); c.set_line_width(R * .06); c.stroke()
        b = o.get("brow", "flat"); by = ey - R * .32
        tilt = {"flat": 0, "smug": .25, "worry": -.35, "angry": .45, "up": -.1}.get(b, 0) * sd
        lift = -R * .08 if b in ("up", "worry") else 0
        c.new_path(); c.move_to(ex - R * .16, by + lift - tilt * R * .2); c.line_to(ex + R * .16, by + lift + tilt * R * .2)
        c.set_source_rgba(*INK); c.set_line_width(R * .08); c.set_line_cap(1); c.stroke()
    if o.get("glasses"):
        for sd in (-1, 1):
            c.new_path(); c.arc(x + sd * R * .33 + lx, y - R * .02 + ly, R * .25, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(R * .05); c.stroke()
        c.new_path(); c.move_to(x - R * .08 + lx, y - R * .04 + ly); c.line_to(x + R * .08 + lx, y - R * .04 + ly); c.stroke()
    m = o.get("mouth", "smile"); mx, my = x + lx * 1.1, y + R * .42 + ly
    if m == "talk": m = "open" if (t * 7.5) % 2 < 1 else "flat"
    c.set_source_rgba(*INK); c.set_line_width(R * .07); c.set_line_cap(1); c.new_path()
    if m == "smile": c.arc(mx, my - R * .14, R * .16, .25 * math.pi, .75 * math.pi); c.stroke()
    elif m == "smirk": c.move_to(mx - R * .14, my); c.curve_to(mx - R * .02, my + R * .05, mx + R * .1, my + R * .02, mx + R * .18, my - R * .09); c.stroke()
    elif m == "flat": c.move_to(mx - R * .11, my); c.line_to(mx + R * .11, my); c.stroke()
    elif m == "frown": c.arc(mx, my + R * .14, R * .14, 1.25 * math.pi, 1.75 * math.pi); c.stroke()
    elif m == "o": c.arc(mx, my, R * .08, 0, 2 * math.pi); c.fill()
    elif m == "open":
        c.save(); c.translate(mx, my); c.scale(R * .17, R * .13); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill_preserve()
        c.stroke(); c.new_path(); c.arc(mx, my + R * .07, R * .07, math.pi, 2 * math.pi); c.set_source_rgba(.85, .35, .45); c.fill()


def person(c, x, y, s, t, o=None):
    """feet at (x, y). o: top (hoodie color), pants, outfit 'hoodie|suit|sweater|dress', walk (speed or 0), arms preset, + head opts."""
    o = o or {}
    top = hexc(o.get("top", "#f08a2c")); pants = hexc(o.get("pants", "#23284a"))
    outfit = o.get("outfit", "hoodie")
    walk = o.get("walk", 0.0); p = t * 2 * math.pi * walk
    bob = abs(math.sin(p)) * 6 * s if walk else 2 * s * math.sin(t * 2.1)
    c.save(); c.translate(x, y - bob); c.scale(s, s)
    la = 0.38 * math.sin(p) if walk else 0.0
    if not o.get("seated"):                                                                       # legs
        for sd, a in ((-1, la), (1, -la)):
            hx, hy = sd * 22, -118
            fx, fy = hx + 106 * math.sin(a), hy + 106 * math.cos(a)
            c.set_line_cap(1); c.new_path(); c.move_to(hx, hy); c.line_to(fx, fy)
            c.set_source_rgba(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgba(*pants); c.set_line_width(30); c.stroke()
            rr(c, fx - 20 + sd * 4, fy - 8, fx + 22 + sd * 4, fy + 12, 10); fs(c, (0.93, 0.93, 0.97), 4.5)
            c.new_path(); c.move_to(fx - 18 + sd * 4, fy + 7); c.line_to(fx + 20 + sd * 4, fy + 7); c.set_source_rgba(.55, .6, .78); c.set_line_width(4); c.stroke()
    arms = o.get("arms", "walk" if walk else "idle")
    sw = 10 * math.sin(p) if walk else 3 * math.sin(t * 1.7)
    TG = {"idle": ((-70, -128 + sw), (70, -128 - sw)), "walk": ((-74, -132 + sw), (74, -132 - sw)),
          "mouth": ((-16, -300), (16, -296)), "shrug": ((-128, -262), (128, -262)), "point": ((-70, -128), (150, -318)),
          "hips": ((-64, -138), (64, -138)), "desk": ((-46, -150), (46, -150)), "wave": ((-70, -128), (118, -372 + 14 * math.sin(t * 9))),
          "cross": ((30, -196), (-30, -186)), "up": ((-92, -420), (92, -420)), "cheeks": ((-52, -318), (52, -318))}
    tg = o.get("arms_custom") or TG.get(arms, TG["idle"])
    sleeve = top if outfit != "suit" else hexc("#1b1a24")
    hands = []
    for sd, (tx, ty) in ((-1, tg[0]), (1, tg[1])):
        sx, sy = sd * 54, -252; l1, l2 = 70.0, 66.0
        dx, dy = tx - sx, ty - sy; d = max(1e-3, min(l1 + l2 - .5, math.hypot(dx, dy)))
        a0 = math.atan2(dy, dx); ca = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); ca = max(-1, min(1, ca))
        el = a0 + sd * math.acos(ca) * (-1 if arms in ("cross",) else 1)                         # elbows bend outward
        ex, ey = sx + l1 * math.cos(el), sy + l1 * math.sin(el)
        hx, hy = ex + l2 * math.cos(math.atan2(ty - ey, tx - ex)), ey + l2 * math.sin(math.atan2(ty - ey, tx - ex))
        c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.move_to(sx, sy); c.line_to(ex, ey); c.line_to(hx, hy)
        c.set_source_rgba(*INK); c.set_line_width(36); c.stroke_preserve(); c.set_source_rgba(*sleeve); c.set_line_width(26); c.stroke()
        hands.append((hx, hy))
    front_hands = arms in ("mouth", "cheeks", "cross", "desk")
    # torso
    c.new_path(); c.move_to(-60, -262); c.curve_to(-66, -200, -62, -150, -56, -114); c.line_to(56, -114); c.curve_to(62, -150, 66, -200, 60, -262)
    c.curve_to(30, -278, -30, -278, -60, -262); c.close_path()
    if outfit == "suit":
        fs(c, hexc("#1b1a24"), 5)
        poly(c, [(-16, -268), (0, -200), (16, -268)]); fs(c, (0.98, 0.98, 1.0), 3.5)
        poly(c, [(-5, -258), (0, -210), (5, -258)]); c.set_source_rgba(*hexc(o.get("tie", "#3a2f6b"))); c.fill()
    elif outfit == "sweater":
        fs(c, top, 5)
        c.new_path(); c.move_to(-24, -270); c.line_to(0, -238); c.line_to(24, -270); c.set_source_rgba(*INK); c.set_line_width(4.5); c.stroke()
    elif outfit == "dress":
        fs(c, top, 5)
        c.new_path(); c.move_to(-56, -120); c.line_to(-72, -70); c.line_to(72, -70); c.line_to(56, -120); c.close_path(); fs(c, top, 5)
    else:
        fs(c, top, 5)
        c.new_path(); c.save(); c.translate(0, -262); c.scale(48, 17); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, shade(top, .82), 4)
        for sd in (-1, 1):
            c.new_path(); c.move_to(sd * 12, -256); c.line_to(sd * 15, -210); c.set_source_rgba(.55, .85, .95); c.set_line_width(5); c.stroke()
            c.new_path(); c.arc(sd * 15, -206, 4.5, 0, 2 * math.pi); c.set_source_rgba(.55, .85, .95); c.fill()
        rr(c, -36, -172, 36, -128, 10); fs(c, shade(top, .86), 4)
    if not front_hands:
        for (hx, hy) in hands: mitten(c, hx, hy, 17)
    if o.get("back"):                                                                             # hood seen from behind
        c.new_path(); c.save(); c.translate(0, -282); c.scale(58, 30); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, shade(top, .85), 5)
    ho = dict(o); head(c, 0, -330, 62, ho, t)
    if front_hands:
        for (hx, hy) in hands: mitten(c, hx, hy, 17)
    c.restore()


# ------------------------------------------------------------------ speech bubble
def bubble(c, x, y, text, k, size=40, tail=(0, 1), maxw=520):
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
    rr(c, -w2, -h2, w2, h2, 30)
    tx, ty = tail[0] * w2 * .4, h2
    c.move_to(tx - 18, ty - 2); c.line_to(tx + tail[0] * 30, ty + 34 * tail[1]); c.line_to(tx + 18, ty - 2)
    fs(c, (1, 1, 1), 5)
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
