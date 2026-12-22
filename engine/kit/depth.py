"""Depth kit: every shot gets a foreground, the action, and a detailed background.

    from depth import glow, crowd_fg, fg_leaves, grade
    crowd_fg(c, xs, base_y, t)        # dark crowd silhouettes in front (arms up, phones, party hats)
    fg_leaves(c, x, y, t, side=-1)    # big out-of-focus leaves framing a shot edge
    glow(c, x, y, r, "#ffd23f")      # soft light around screens, lamps, fireworks
    img = grade(img, "night")        # whole-frame colour grade (uint8 BGRA), cheap LUTs
"""
import math
import numpy as np, cv2
from y3026 import cairo
from y3026 import Art, OLC, H_
from acting import party_hat

FWC = ["#ff5a7a", "#ffd23f", "#4fd1ff", "#7dff8a", "#c77dff", "#ff9f43"]

def glow(c, x, y, r, col="#ffd23f", a=.45):
    rr, gg, bb = H_(col); g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, rr, gg, bb, a); g.add_color_stop_rgba(.45, rr, gg, bb, a * .35); g.add_color_stop_rgba(1, rr, gg, bb, 0)
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()

def crowd_fg(c, xs, base, t, s=1.0, seed=0, col=(.11, .13, .30), hats=True, phones=True):
    """Foreground crowd silhouettes. base = world y of their shoulders' bottom (put it below the frame bottom)."""
    A = Art(c, 6, OLC)
    for i, x in enumerate(xs):
        b = base - 14 * abs(math.sin(t * 5 + i * 1.7 + seed)); up = (i + seed) % 3
        for sd in (-1, 1):
            if (sd < 0 and up == 1) or (sd > 0 and up == 2): continue
            A.limb([(x + sd * 80 * s, b - 250 * s), (x + sd * 118 * s, b - 410 * s), (x + sd * 128 * s, b - 545 * s)], 34 * s, col); A.ell(x + sd * 128 * s, b - 560 * s, 30 * s, 30 * s, col)
            if phones and up == 0 and sd < 0:
                hx, hy = x - 128 * s, b - 600 * s
                A.shape(lambda q, hx=hx, hy=hy: _rr(q, hx - 26 * s, hy - 44 * s, hx + 26 * s, hy + 44 * s, 8 * s), (.15, .15, .2))
                c.set_source_rgba(.6, .85, 1, .9); c.rectangle(hx - 18 * s, hy - 36 * s, 36 * s, 72 * s); c.fill(); glow(c, hx, hy, 70 * s, "#9fd6ff", .25)
        A.shape(lambda q, x=x, b=b: _rr(q, x - 125 * s, b - 300 * s, x + 125 * s, b + 500 * s, 90 * s), col); A.ell(x, b - 380 * s, 80 * s, 88 * s, col)
        if hats and (i + seed) % 2 == 0: party_hat(c, x + 6 * s, b - 455 * s, FWC[(i + seed) % 6], .9 * s)

def fg_leaves(c, x, y, t, side=-1, s=1.0, col="#1f6b3a"):
    """A cluster of big dark leaves poking in from a frame edge (side=-1 left, +1 right)."""
    A = Art(c, 7, OLC); sw = .05 * math.sin(t * 1.3 + x)
    for i, a in enumerate((-.5, -.1, .3, .7)):
        c.save(); c.translate(x, y + i * 90 * s); c.rotate(math.pi * (side < 0) + side * a + sw); A.ell(-260 * s, 0, 260 * s, 70 * s, H_(col)); c.restore()

def _rr(q, x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); q.new_path(); q.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); q.arc(x1 - r, y1 - r, r, 0, math.pi / 2); q.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); q.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); q.close_path()

_LUT = {}
def _lut(mode):
    if mode in _LUT: return _LUT[mode]
    x = np.arange(256, dtype=np.float32)
    if mode == "night": b, g, r = x * 1.04 + 4, x * .97, x * .92          # cooler
    elif mode == "warm": b, g, r = x * .93, x * 1.0, x * 1.05 + 4          # golden
    elif mode == "pop": b = g = r = np.clip((x - 128) * 1.08 + 128, 0, 255)  # a touch more contrast
    else: b = g = r = x
    L = np.stack([np.clip(v, 0, 255).astype(np.uint8) for v in (b, g, r)], 1); _LUT[mode] = L; return L

_VIG = {}
def grade(img, mode="night", vignette=.18):
    """Colour grade + soft vignette on a BGRA uint8 frame (returns a new array)."""
    h, w = img.shape[:2]; L = _lut(mode); out = img.copy()
    for ch in range(3): out[:, :, ch] = cv2.LUT(img[:, :, ch], L[:, ch])
    if vignette:
        if (h, w) not in _VIG:
            yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32); d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8))
            _VIG[(h, w)] = cv2.resize(np.clip(1 - vignette * np.clip(d - .55, 0, 1) ** 1.5 * 2.2, 0, 1), (w, h)).astype(np.float32)
        v = _VIG[(h, w)]
        for ch in range(3): out[:, :, ch] = (out[:, :, ch].astype(np.float32) * v).astype(np.uint8)
    return out

def spotlight(img, x, y, r, k=1.0, dim=.45):
    """Focus pull for a key reveal: everything outside a soft circle at (x, y) dims (k 0..1 fades it in/out)."""
    if k <= 0: return img
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32)
    d = np.hypot(xx * 4 - x, yy * 4 - y); m = np.clip((d - r) / (r * .6), 0, 1)
    m = cv2.resize(1 - dim * k * m, (w, h)).astype(np.float32); out = img.copy()
    for ch in range(3): out[:, :, ch] = (img[:, :, ch].astype(np.float32) * m).astype(np.uint8)
    return out

def punch(img, t, t0, amt=.07, d=.28, shake=14):
    """Twist / reveal hit: a quick zoom punch with a little shake on the whole frame, easing out over d seconds."""
    u = t - t0
    if not 0 <= u < d: return img
    k = (1 - u / d) ** 2; z = 1 + amt * k; h, w = img.shape[:2]
    dx, dy = shake * k * math.sin(u * 90), shake * k * math.cos(u * 70)
    M_ = np.float32([[z, 0, (1 - z) * w / 2 + dx], [0, z, (1 - z) * h / 2 + dy]])
    return cv2.warpAffine(img, M_, (w, h), borderMode=cv2.BORDER_REFLECT)
