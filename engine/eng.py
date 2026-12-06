"""Style 3.0 engine: layered parallax scenes, new character rig, overshoot easing, kinetic text, shading, grade."""
import os, sys, math, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FBK = "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"
_F = {}
def F(s, heavy=False):
    k = (s, heavy)
    if k not in _F:
        from PIL import ImageFont
        try: _F[k] = ImageFont.truetype(FBK if heavy and os.path.exists(FBK) else FB, max(2, int(s)))
        except Exception: _F[k] = ImageFont.truetype(FB, max(2, int(s)))
    return _F[k]
W, H, FPS, K = (1920, 1080, 30, 2) if os.environ.get("WL_LAND") else (1080, 1920, 30, 2)
INK = (18, 18, 26); WHITE = (255, 255, 255); RED = (232, 68, 58); NAVY = (24, 32, 62); GOLD = (250, 200, 70)

# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x, s=1.9):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
def elastic(x):
    x = clamp(x)
    if x in (0, 1): return x
    return 2 ** (-10 * x) * math.sin((x * 10 - 0.75) * (2 * math.pi) / 3) + 1
def lerp(a, b, k): return a + (b - a) * k
def keyed(T, keys, fn=ease):
    if T <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if T < t1:
            k = fn((T - t0) / (t1 - t0))
            return tuple(lerp(a, b, k) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, k)
    return keys[-1][1]
def shade(col, f): return tuple(int(clamp(v * f, 0, 255)) for v in col)
def mix(a, b, k): return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))

# ---------------- canvas with a transform (supersampled RGBA layer) ----------------
class Cv:
    def __init__(self, w=W, h=H, bg=None):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0)) if bg is None else bg.copy()
        self.d = ImageDraw.Draw(self.im)
    def p(self, v): return v * K
    def pt(self, x, y): return (x * K, y * K)
    def poly(self, pts, col): self.d.polygon([self.pt(x, y) for x, y in pts], fill=col)
    def line(self, pts, col, w):
        P = [self.pt(x, y) for x, y in pts]; self.d.line(P, fill=col, width=int(w * K), joint="curve")
        r = w * K / 2
        for x, y in (P[0], P[-1]): self.d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    def circ(self, x, y, r, col): self.d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=col)
    def ell(self, x0, y0, x1, y1, col): self.d.ellipse([x0 * K, y0 * K, x1 * K, y1 * K], fill=col)
    def rect(self, x0, y0, x1, y1, col, r=0): self.d.rounded_rectangle([x0 * K, y0 * K, x1 * K, y1 * K], radius=int(r * K), fill=col)
    def arc(self, box, a0, a1, col, w): self.d.arc([v * K for v in box], a0, a1, fill=col, width=int(w * K))
    def text(self, x, y, s, size, col, anchor="mm", heavy=False): self.d.text((x * K, y * K), s, font=F(size * K, heavy), fill=col, anchor=anchor)
    def out(self): return self.im.resize((self.w, self.h), Image.LANCZOS)
def bezier(p0, p1, p2, n=12):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]

# ---------------- character rig ----------------
SKIN = INK
HOODIE = ((46, 96, 210), (34, 74, 172))
def ik(sx, sy, tx, ty, l1, l2, bend=1):
    dx, dy = tx - sx, ty - sy; dist = clamp(math.hypot(dx, dy), 1, l1 + l2 - 0.01)
    a = math.atan2(dy, dx); c = clamp((l1 * l1 + dist * dist - l2 * l2) / (2 * l1 * dist), -1, 1)
    a1 = a + bend * math.acos(c)
    ex, ey = sx + math.cos(a1) * l1, sy + math.sin(a1) * l1
    k = (l1 + l2) / max(1, math.hypot(dx, dy)); hx, hy = (sx + dx * min(1, k), sy + dy * min(1, k))
    return (ex, ey), (hx, hy)
class Rig:
    """All positions relative: x = centre, fy = floor. Arms by hand targets (relative to shoulder), legs by foot offsets."""
    def __init__(self, **kw):
        self.x = 540; self.fy = 1600; self.s = 1.45; self.face = 1
        self.lean = 0.0; self.tilt = 0.0; self.squash = 1.0; self.bob = 0.0
        self.handR = (22, 236); self.handL = (-22, 236)       # relative to each shoulder (facing right = +x)
        self.footR = (26, 0); self.footL = (-26, 0); self.kneeR = 0.0; self.kneeL = 0.0; self.hipw = 22
        self.look = (1.0, 0.0); self.blink = 0.0; self.brow = 0.0; self.mouth = "smile"; self.mouth_k = 1.0
        self.outfit = "hoodie"; self.col = HOODIE; self.noface = False; self.handshapeR = 'fist'; self.handshapeL = 'fist'; self.glasses = False; self.shirt = None; self.shades = False; self.glint = -1.0; self.hat = None; self.hair = None
        self.__dict__.update(kw)
    def P(self, lx, ly):
        """local (x right=facing, y up from floor) -> screen, applying lean, squash."""
        s = self.s; sq = self.squash
        y = ly * s * sq; x = lx * s / math.sqrt(sq)
        x += self.lean * y * 0.35
        return (self.x + x * self.face, self.fy - y - self.bob)
    def draw(self, c):
        s = self.s; f = self.face
        hip = 300; sh = 530; neck = 560; head = 640
        body, body_d = self.col
        # legs
        for side, foot, knee in ((-1, self.footL, self.kneeL), (1, self.footR, self.kneeR)):
            hp = self.P(side * self.hipw, hip); fp = self.P(foot[0], foot[1] + 10)
            if getattr(self, "sit", False):
                kp = self.P(foot[0] + 6, hip - 4); c.line([hp, kp, fp], INK, 28 * s)
            else:
                kp = self.P((side * self.hipw + foot[0]) / 2 + knee * 70, (hip + foot[1]) / 2 + abs(knee) * 15)
                c.line(bezier(hp, kp, fp), INK, 28 * s)
            sx, sy = fp
            if getattr(self, "barefoot", False): c.ell(sx - 22 * s + f * 12 * s, sy - 6 * s, sx + 26 * s + f * 12 * s, sy + 14 * s, INK); continue
            c.ell(sx - 34 * s + f * 14 * s, sy - 12 * s, sx + 34 * s + f * 14 * s, sy + 16 * s, (238, 238, 242))
            c.ell(sx - 30 * s + f * 14 * s, sy + 6 * s, sx + 30 * s + f * 14 * s, sy + 16 * s, (200, 200, 210))
        # neck (behind torso), back arm
        c.line([self.P(0, sh - 20), self.P(0, neck + 20)], INK, 40 * s)
        self._arm(c, -1, body_d)
        # torso (capsule)
        low = hip - (90 if self.outfit == "labcoat" else 2)
        tor = [self.P(-56, sh + 6), self.P(56, sh + 6), self.P(54 if self.outfit == "labcoat" else 48, low), self.P(-54 if self.outfit == "labcoat" else -48, low)]
        c.poly(tor, body); c.line(tor + [tor[0]], body, 34 * s)
        # shading strip on the shadow side
        st, sb = self.P(-52, sh - 10), self.P(-52, hip)
        c.line([st, sb], body_d, 40 * s)
        if self.outfit == "hoodie":
            pk = [self.P(-42, hip + 70), self.P(42, hip + 70), self.P(34, hip + 120), self.P(-34, hip + 120)]; c.poly(pk, body_d)
            for dx in (-14, 14): c.line([self.P(dx, sh - 10), self.P(dx * 1.1, sh - 70)], (235, 235, 240), 5 * s)
        elif self.outfit == "suit":
            c.poly([self.P(-26, sh + 4), self.P(26, sh + 4), self.P(0, sh - 110)], (240, 240, 245))
            c.poly([self.P(-8, sh - 6), self.P(8, sh - 6), self.P(10, sh - 100), self.P(0, sh - 118), self.P(-10, sh - 100)], (190, 40, 45))
            c.line([self.P(-30, sh + 2), self.P(-6, sh - 120)], body_d, 10 * s); c.line([self.P(30, sh + 2), self.P(6, sh - 120)], body_d, 10 * s)
        elif self.outfit == "labcoat":
            shirt = self.shirt or (90, 140, 210)
            c.poly([self.P(-30, sh + 4), self.P(30, sh + 4), self.P(16, hip + 40), self.P(-16, hip + 40)], shirt)
            c.line([self.P(-30, sh + 2), self.P(-4, hip - 40)], (215, 218, 226), 12 * s); c.line([self.P(30, sh + 2), self.P(4, hip - 40)], (215, 218, 226), 12 * s)
            c.rect(*self.P(24, hip + 120), *self.P(50, hip + 90), (215, 218, 226), 4 * s) if False else None
            c.line([self.P(34, sh - 40), self.P(34, sh - 60)], (60, 120, 220), 6 * s)
        elif self.outfit == "cardigan":
            c.line([self.P(0, sh - 10), self.P(0, hip)], body_d, 8 * s)
            for dy in (50, 100, 150): c.circ(*self.P(10, sh - dy), 6 * s, (235, 225, 210))
        elif self.outfit == "coat":
            for dy in (60, 110, 160): c.circ(*self.P(16, sh - dy), 6 * s, body_d)
            c.line([self.P(0, sh - 10), self.P(0, hip)], body_d, 6 * s)
        # head
        hc = self.P(self.tilt * 10, head); hx, hy = hc; r = 74 * s
        if self.hair == "bun": c.circ(hx - f * 22 * s, hy - 76 * s, 40 * s, getattr(self, "hair_col", (200, 200, 205)))
        c.circ(hx, hy, r, INK)
        c.arc([hx - r, hy - r, hx + r, hy + r], 200 if f > 0 else -20, 260 if f > 0 else 40, (70, 74, 96), 6 * s)   # rim light
        if not self.noface: self._face(c, hx, hy)
        if self.hair == "puff":
            for dx, dy, rr in ((-60, -40, 34), (-40, -78, 32), (0, -92, 34), (40, -78, 32), (60, -40, 34)): c.circ(hx + dx * s, hy + dy * s, rr * s, (215, 215, 222))
        if self.hair == "cap":
            c.d.chord([(hx - 76 * s) * K, (hy - 86 * s) * K, (hx + 76 * s) * K, (hy + 40 * s) * K], 180, 360, fill=(220, 60, 60)); c.rect(hx + (0 if f > 0 else -110) * s, hy - 30 * s, hx + (110 if f > 0 else 0) * s, hy - 18 * s, (190, 45, 45), 6 * s)
        if self.hair == "bun":
            c.d.chord([(hx - 74 * s) * K, (hy - 76 * s) * K, (hx + 74 * s) * K, (hy + 30 * s) * K], 180, 360, fill=getattr(self, "hair_col", (200, 200, 205)))
        if self.glasses and not self.shades:
            ex = hx + f * 20 * s + self.look[0] * 6 * s; ey = hy - 10 * s
            for dx in (-19, 19): c.arc([ex + dx * s - 22 * s, ey - 22 * s, ex + dx * s + 22 * s, ey + 20 * s], 0, 360, (210, 215, 225), 5 * s)
            c.line([(ex - 3 * s, ey - 4 * s), (ex + 3 * s, ey - 4 * s)], (210, 215, 225), 5 * s)
        if self.hat == "trilby":
            c.rect(hx - 110 * s, hy - 62 * s, hx + 110 * s, hy - 46 * s, (40, 40, 48), 8 * s); c.rect(hx - 66 * s, hy - 128 * s, hx + 66 * s, hy - 52 * s, (52, 52, 62), 20 * s)
            c.rect(hx - 66 * s, hy - 74 * s, hx + 66 * s, hy - 58 * s, (150, 40, 40))
        if self.hat == "police":
            hc_ = getattr(self, "hat_col", (30, 40, 80))
            c.rect(hx - 80 * s, hy - 70 * s, hx + 80 * s, hy - 40 * s, hc_, 14 * s); c.rect(hx - 66 * s, hy - 112 * s, hx + 66 * s, hy - 60 * s, hc_, 16 * s)
            c.rect(hx + (10 if f > 0 else -100) * s, hy - 50 * s, hx + (100 if f > 0 else -10) * s, hy - 36 * s, (12, 12, 16), 6 * s); c.circ(hx + f * 10 * s, hy - 88 * s, 12 * s, GOLD)
        if self.hat == "straw":
            c.ell(hx - 130 * s, hy - 74 * s, hx + 130 * s, hy - 40 * s, (226, 196, 120)); c.rect(hx - 64 * s, hy - 124 * s, hx + 64 * s, hy - 56 * s, (232, 204, 130), 20 * s)
            c.rect(hx - 64 * s, hy - 76 * s, hx + 64 * s, hy - 60 * s, (170, 60, 50))
        # front arm
        self._arm(c, 1, body)
    def _arm(self, c, side, col):
        s = self.s; f = self.face
        hand = self.handR if side > 0 else self.handL
        shx = side * 58; shy = 505
        sp = self.P(shx, shy)
        tx, ty = self.P(shx + hand[0], shy - hand[1])
        (ex, ey), (hx, hy) = ik(sp[0], sp[1], tx, ty, 125 * s, 118 * s, bend=(1 if (side > 0) == (f > 0) else -1) * f)
        c.line([sp, (ex, ey), (hx, hy)], col, 38 * s)
        shape = (self.handshapeR if side > 0 else self.handshapeL)
        ang = math.atan2(hy - ey, hx - ex)
        draw_hand(c, hx, hy, ang, s, f, shape)
        if side > 0: self.hand_pos = (hx, hy)
        else: self.hand_back = (hx, hy)
    def _face(self, c, hx, hy):
        s = self.s; f = self.face; lx, ly = self.look
        ex = hx + f * 20 * s + lx * 6 * s; ey = hy - 10 * s + ly * 5 * s
        if self.shades:
            c.rect(ex - 58 * s, ey - 22 * s, ex + 58 * s, ey + 12 * s, (8, 8, 12), 10 * s); c.line([(ex - 74 * s, ey - 12 * s), (ex + 74 * s, ey - 12 * s)], (8, 8, 12), 6 * s)
            if self.glint >= 0:
                gx = ex - 50 * s + 100 * s * self.glint; c.line([(gx, ey - 18 * s), (gx - 14 * s, ey + 8 * s)], (255, 255, 255, 220), 6 * s)
        else:
            for dx in (-19, 19):
                cx = ex + dx * s; ew, eh = 13 * s, 17 * s * (1 - 0.92 * self.blink)
                c.ell(cx - ew, ey - eh, cx + ew, ey + eh, WHITE)
                if self.blink < 0.6: c.circ(cx + lx * 5 * s, ey + ly * 6 * s, 6.5 * s, INK)
            if self.brow:
                for dx, sg in ((-19, -1), (19, 1)):
                    cx = ex + dx * s; a = self.brow * sg
                    c.line([(cx - 13 * s, ey - 30 * s - a * 7 * s), (cx + 13 * s, ey - 30 * s + a * 7 * s)], WHITE, 6 * s)
        mx, my = ex - f * 2 * s, ey + 40 * s; k = self.mouth_k
        if self.mouth == "smile": c.arc([mx - 24 * s, my - 22 * s, mx + 24 * s, my + 10 * s], 20, 160, WHITE, 6 * s)
        elif self.mouth == "grin": c.d.chord([(mx - 26 * s) * K, (my - 20 * s) * K, (mx + 26 * s) * K, (my + 18 * s) * K], 0, 180, fill=WHITE)
        elif self.mouth == "open": c.ell(mx - 13 * s * k, my - 12 * s * k, mx + 13 * s * k, my + 16 * s * k, WHITE)
        elif self.mouth == "flat": c.line([(mx - 16 * s, my), (mx + 16 * s, my)], WHITE, 6 * s)
        elif self.mouth == "frown": c.arc([mx - 20 * s, my, mx + 20 * s, my + 26 * s], 200, 340, WHITE, 6 * s)
        elif self.mouth == "smirk": c.arc([mx - 24 * s, my - 22 * s, mx + 24 * s, my + 10 * s], 20, 90, WHITE, 6 * s)
def draw_hand(c, hx, hy, ang, s, f, shape):
    """fist | point | open | thumb | grip"""
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): return (hx + (u * ca - v * sa * f) * s, hy + (u * sa + v * ca * f) * s)
    if shape == "fist":
        c.circ(hx, hy, 22 * s, INK); c.circ(*P(6, -16), 10 * s, INK)
    elif shape == "point":
        c.circ(hx, hy, 22 * s, INK); c.line([P(8, -4), P(50, -6)], INK, 17 * s); c.circ(*P(2, -18), 11 * s, INK)
    elif shape == "open":
        c.ell(*P(-6, -2), *P(0, 0), INK) if False else None
        c.circ(hx, hy, 24 * s, INK); c.circ(*P(14, -2), 19 * s, INK); c.circ(*P(4, -22), 10 * s, INK)
    elif shape == "thumb":
        c.circ(hx, hy, 22 * s, INK); c.rect(hx - 7 * s, hy - 56 * s, hx + 7 * s, hy - 14 * s, INK, 7 * s)
    elif shape == "grip":
        c.circ(hx, hy, 22 * s, INK); c.circ(*P(14, 10), 11 * s, INK)
def mouth_from_audio(env, T, fps=100):
    """env: per-10ms loudness 0..1 array. Returns (shape, k)."""
    i = int(T * fps)
    if i < 0 or i >= len(env): return "flat", 1.0
    v = env[i]
    if v < 0.12: return "flat", 1.0
    return "open", 0.45 + 1.1 * min(1.0, v)
def audio_env(path):
    import subprocess as sp
    raw = sp.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(float) / 32768; n = 80
    e = np.sqrt(np.convolve(a ** 2, np.ones(n) / n, "same"))[::n]
    e = e / (np.percentile(e, 98) + 1e-6); return np.clip(np.convolve(e, np.ones(3) / 3, "same"), 0, 1)
def walk_pose(rig, phase, amp=1.0):
    """fills feet/knees/arms/bob for a walk cycle (phase in radians)."""
    sw = math.sin(phase) * amp
    # a foot is lifted while it swings forward and planted while it slides back (no moonwalking)
    rig.footR = (16 + 60 * sw, max(0, math.cos(phase)) * 42 * amp); rig.footL = (-16 - 60 * sw, max(0, -math.cos(phase)) * 42 * amp)
    rig.kneeR = 0.6 * max(0, math.cos(phase)) * amp; rig.kneeL = 0.6 * max(0, -math.cos(phase)) * amp
    rig.bob = -abs(math.cos(phase)) * 8 * amp + 8 * amp
    rig.hipw = 5; rig.lean = 0.05 * amp
    rig.handR = (-50 * sw, 232); rig.handL = (50 * sw, 232)
    return rig

# ---------------- scene: layered parallax ----------------
class Layer:
    def __init__(self, img, depth, y=0): self.img, self.depth, self.y = img, depth, y
def compose(layers, camx, camy=0.0, dyn=None):
    """layers: list of (Layer | callable(img,offx,offy)) back to front."""
    out = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    for L in layers:
        if callable(L): L(out, camx, camy); continue
        ox = (L.img.width - W) / 2 + camx * L.depth; oy = camy * L.depth
        box = (int(ox), int(-L.y + oy), int(ox) + W, int(-L.y + oy) + H)
        out.alpha_composite(L.img.crop(box))
    return out
def drop_shadow_of(layer_img, light=(-0.6, 1.0), strength=110, blur=18, floor=None):
    a = layer_img.split()[3]
    sh = Image.new("RGBA", layer_img.size, (20, 30, 40, 0)); sh.putalpha(a.point(lambda v: int(v * strength / 255)))
    return sh.filter(ImageFilter.GaussianBlur(blur))

# ---------------- finishing ----------------
def _vig():
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    return Image.fromarray((np.clip((d - 0.55) * 0.9, 0, 0.55) * 255).astype(np.uint8), "L")
VIG = _vig(); BLK = Image.new("RGB", (W, H), (8, 8, 18))
GRAIN = [Image.merge("RGB", [Image.fromarray(np.random.default_rng(i).integers(116, 140, (H // 2, W // 2), dtype=np.uint8), "L").resize((W, H))] * 3) for i in range(4)]
def grade_lut(shadow=(10, 22, 34), high=(255, 236, 205), contrast=1.08):
    luts = []
    for ch in range(3):
        t = []
        for v in range(256):
            x = v / 255; x = clamp((x - 0.5) * contrast + 0.5)
            lo = shadow[ch] / 255 * (1 - x) ** 2 * 0.6; hi = (high[ch] / 255)
            t.append(int(clamp((x * hi + lo) * 255, 0, 255)))
        luts += t
    return luts
LUT_DAY = grade_lut(); LUT_NIGHT = grade_lut((20, 30, 70), (225, 235, 255), 1.1)
def finish(im, T, lut=None, bloom=0.35, vig=1.0):
    """clean finish (Style 3.2): no grain, gentle bloom, light vignette, crisp sharpen"""
    im = im.convert("RGB")
    if bloom:
        hi = im.point(lambda v: max(0, v - 215) * 3).filter(ImageFilter.GaussianBlur(18))
        im = ImageChops.add(im, hi.point(lambda v: int(v * bloom * 0.5)))
    im = im.point(lut or LUT_DAY)
    im = Image.composite(BLK, im, VIG.point(lambda v: int(v * vig * 0.6)))
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
ZOOM_CAP = 1.06
def zoom(im, z, cx=W / 2, cy=H / 2, shake=0.0, T=0.0, rot=0.0):
    if shake: cx += math.sin(T * 63) * shake; cy += math.cos(T * 71) * shake
    z = min(max(z, 1.0), ZOOM_CAP); cw, ch = W / z, H / z
    cx = clamp(cx, cw / 2, W - cw / 2); cy = clamp(cy, ch / 2, H - ch / 2)
    out = im.resize((W, H), Image.BICUBIC, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    return out.rotate(rot, resample=Image.BICUBIC) if rot else out
def whip(im, k, direction=1):
    if k <= 0: return im
    dx = int(direction * W * ease(k)); out = Image.new(im.mode, (W, H)); out.paste(im, (-dx, 0))
    return out.filter(ImageFilter.BoxBlur(int(4 + 40 * math.sin(math.pi * clamp(k)))))

# ---------------- kinetic text ----------------
def kinetic(im, text, t, y, size=78, red=(), col=WHITE, box=True, stagger=0.07, x=None):
    """words pop in one by one with overshoot; optional navy box behind."""
    if t < 0: return
    d = ImageDraw.Draw(im); f = F(size, True); words = text.split(" ")
    widths = [d.textlength(w_, font=f) for w_ in words]; gap = size * 0.28; tot = sum(widths) + gap * (len(words) - 1)
    x0 = (x or W / 2) - tot / 2
    if box:
        kb = back(t / 0.3, 1.4); pad = size * 0.45; bw = (tot + pad * 2) * kb
        if bw > 4:
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rounded_rectangle([W / 2 - bw / 2 + 8, y - size * 0.82 + 10, W / 2 + bw / 2 + 8, y + size * 0.82 + 10], radius=int(size * 0.5), fill=(0, 0, 0, 90))
            im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(8)))
            d = ImageDraw.Draw(im); d.rounded_rectangle([W / 2 - bw / 2, y - size * 0.82, W / 2 + bw / 2, y + size * 0.82], radius=int(size * 0.5), fill=NAVY + (255,))
    xx = x0
    for i, (w_, ww) in enumerate(zip(words, widths)):
        k = min(1.08, back((t - 0.08 - i * stagger) / 0.28, 1.6))
        if k > 0.02:
            c = RED if w_.strip("?.,!\"") in red else col
            sz = max(4, int(size * k)); fw = F(sz, True)
            d.text((xx + ww / 2, y + (1 - min(1, k)) * 30), w_, font=fw, fill=c + (255,), anchor="mm", stroke_width=0 if box else 7, stroke_fill=(12, 12, 22))
        xx += ww + gap

# ---------------- render ----------------
def render_parts(out, frame, END, mode):
    os.makedirs(out, exist_ok=True)
    if mode.startswith("part"):
        i = int(mode[4:]); t0 = i * 4.0; t1 = min(END, t0 + 4)
        tmp = f"{out}/part{i}_tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-tune", "animation", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for fr in range(round(t0 * FPS), round(t1 * FPS)): p.stdin.write(frame(fr / FPS).convert("RGB").tobytes())
        p.stdin.close()
        if p.wait() == 0: os.replace(tmp, f"{out}/part{i}.mp4")
def nparts(END): return int(math.ceil(END / 4.0 - 1e-6))

def walk_phase(dist_px, scale):
    """phase that keeps the planted foot locked to the ground for a body that has travelled dist_px."""
    return abs(dist_px) / (60 * scale * 2 / math.pi)

def portal(scene, spc, shape, box, p):
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; pw, ph = max(1, x1 - x0), max(1, y1 - y0)
    zmax = (math.hypot(W, H) / min(pw, ph) * 1.02) if shape == "circle" else max(W / pw, H / ph) * 1.03
    e = ease(p); z = zmax ** e; X0 = cx + (W / 2 - cx) * e; Y0 = cy + (H / 2 - cy) * e
    scene = scene.convert("RGB")
    img = scene.resize((W, H), Image.BICUBIC, box=(cx + (0 - X0) / z, cy + (0 - Y0) / z, cx + (W - X0) / z, cy + (H - Y0) / z)) if z > 1.0001 else scene.copy()
    sx0, sy0 = (x0 - cx) * z + X0, (y0 - cy) * z + Y0; sx1, sy1 = (x1 - cx) * z + X0, (y1 - cy) * z + Y0
    sc = (sx1 - sx0) / W if shape == "circle" else max((sx1 - sx0) / W, (sy1 - sy0) / H); sc = clamp(sc, 0.02, 1.0)
    sp = spc.convert("RGB").resize((max(1, int(W * sc)), max(1, int(H * sc))), Image.BILINEAR)
    pcx, pcy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    mask = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(mask)
    if shape == "circle": dm.ellipse([sx0, sy0, sx1, sy1], fill=255)
    else: dm.rounded_rectangle([sx0, sy0, sx1, sy1], radius=max(1, int(8 * z)), fill=255)
    lay = Image.new("RGB", (W, H)); lay.paste(sp, (int(pcx - sp.width / 2), int(pcy - sp.height / 2)))
    img.paste(lay, (0, 0), mask); return img.convert("RGBA")
def motion_blur(frames):
    """average a list of frames (temporal supersampling)."""
    a = np.mean([np.asarray(f.convert("RGB"), dtype=np.float32) for f in frames], axis=0); return Image.fromarray(a.astype(np.uint8)).convert("RGBA")
# ---- space ----
def _starfield(seed, n, size, bright):
    im = Image.new("RGBA", (W + 400, H + 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for i in range(n):
        x, y, s_ = r.uniform(0, im.width), r.uniform(0, im.height), r.uniform(*size); a = int(r.uniform(*bright))
        col = [(255, 255, 255), (200, 220, 255), (255, 230, 200)][i % 3]
        d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=col + (a,))
    return im
def _nebula_bg(seed=5):
    yy, xx = np.mgrid[0:H + 400, 0:W + 400]
    base = np.zeros((H + 400, W + 400, 3)); g = np.clip(1 - np.sqrt(((xx - (W + 400) / 2) / W) ** 2 + ((yy - (H + 400) / 2) / H) ** 2) * 1.2, 0, 1)
    base[..., 0] = 6 + 18 * g; base[..., 1] = 8 + 22 * g; base[..., 2] = 22 + 55 * g
    im = Image.fromarray(base.astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for i in range(18):
        x, y, rr = r.uniform(0, im.width), r.uniform(0, im.height), r.uniform(180, 420)
        col = [(90, 60, 160), (40, 90, 170), (150, 60, 120), (30, 120, 150)][i % 4]
        d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=col + (38,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(90))); im.alpha_composite(_starfield(seed + 1, 900, (0.5, 1.4), (60, 200))); return im
SPACE_BG = None; STARS_NEAR = None
def space3(T, ox=0.0, oy=0.0):
    global SPACE_BG, STARS_NEAR
    if SPACE_BG is None: SPACE_BG = _nebula_bg(); STARS_NEAR = _starfield(77, 160, (1.4, 3.2), (150, 255))
    out = SPACE_BG.crop((int(200 + ox * 0.2), int(200 + oy * 0.2), int(200 + ox * 0.2) + W, int(200 + oy * 0.2) + H))
    tw = STARS_NEAR.crop((int(200 + ox), int(200 + oy), int(200 + ox) + W, int(200 + oy) + H))
    a = tw.split()[3].point(lambda v: int(v * (0.75 + 0.25 * math.sin(T * 3)))); tw.putalpha(a); out.alpha_composite(tw); return out
def glow(im, x, y, r, col, a=120):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7], fill=int(a))
    im.paste(Image.new(im.mode, im.size, col + ((255,) if im.mode == "RGBA" else ())), (0, 0), m.filter(ImageFilter.GaussianBlur(r * 0.45)))
def sun3(im, x, y, r, T):
    glow(im, x, y, r * 4.2, (255, 170, 70), 90); glow(im, x, y, r * 2.4, (255, 210, 120), 150)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(14):
        a = i / 14 * 2 * math.pi + T * 0.1; L_ = r * (1.6 + 0.3 * math.sin(T * 2 + i))
        d.polygon([(x + math.cos(a - 0.08) * r, y + math.sin(a - 0.08) * r), (x + math.cos(a) * L_, y + math.sin(a) * L_), (x + math.cos(a + 0.08) * r, y + math.sin(a + 0.08) * r)], fill=(255, 220, 150, 90))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 236, 180)); glow(im, x - r * 0.25, y - r * 0.25, r * 1.1, (255, 255, 240), 140)
def planet3(im, x, y, r, T, kind="earth"):
    sys.path.insert(0, "/home/claude/space"); import glass as G
    spr = G.planet(kind, T * 0.12); spr = spr.resize((int(2 * r), int(2 * r)), Image.LANCZOS)
    glow(im, x, y, r * 2.6, (90, 160, 255), 110); im.alpha_composite(spr, (int(x - r), int(y - r)))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([x - r * 1.03, y - r * 1.03, x + r * 1.03, y + r * 1.03], outline=(140, 200, 255, 170), width=max(2, int(r * 0.05)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, r * 0.03))))
