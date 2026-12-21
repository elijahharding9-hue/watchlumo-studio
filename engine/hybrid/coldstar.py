"""The star as cold as your fridge (WISE 0855) - HYBRID style: old look + spring camera / acting.
Usage: python3 coldstar.py png T | sheet T0 T1 step | render [ONLY=a,b] | mix"""
import os, sys, math, json
sys.path.insert(0, "/home/claude/v3")
from hyb import *
from shots import *
import iron3 as I
import dust3 as D
blink = M.blink

JOB = "/home/claude/watchlumo-studio/jobs/2026-12-28-coldstar"
END = 33.75
# ---- beats (word times) ----
T_FRIDGE, T_FAILED, T_SCI, T_BD, T_FORMED, T_STAR, T_NEVER, T_LIGHT = 4.32, 6.16, 7.40, 8.24, 9.52, 10.40, 11.12, 12.24
T_SO, T_BURN, T_COLD, T_FLY, T_SEE, T_PITCH, T_NEED, T_HEAT = 13.04, 13.88, 15.48, 16.64, 18.64, 19.68, 20.68, 21.24
T_CLOSE, T_NOBODY, T_NOTICED, T_2014, T_HIDE, T_DARK, T_WHAT = 23.52, 25.40, 26.40, 27.20, 28.46, 30.40, 31.04
# ---- shots ----
SH = [(0.0, 'hook'), (5.20, 'failed'), (7.30, 'lab1'), (9.45, 'nursery'), (12.95, 'cooling'), (14.60, 'shiver'),
      (16.50, 'flight'), (19.25, 'pov_black'), (20.60, 'pov_heat'), (21.95, 'thermal'), (22.80, 'map'),
      (25.35, 'lab2'), (28.35, 'hide'), (31.00, 'whatelse'), (END - 0.42, 'loop')]
def shot(t):
    cur = SH[0]
    for s in SH:
        if t >= s[0]: cur = s
    i = SH.index(cur); t1 = SH[i + 1][0] if i + 1 < len(SH) else END
    return cur[1], t - cur[0], t1 - cur[0]

# ======================================================== textures (built once)
def _sphere(N, kind):
    yy, xx = np.mgrid[0:N, 0:N].astype(float); u = (xx - N / 2) / (N / 2); v = (yy - N / 2) / (N / 2); rr = np.sqrt(u * u + v * v)
    inside = rr <= 1.0; z = np.sqrt(np.clip(1 - rr * rr, 0, 1))
    lam = np.clip(-0.55 * u - 0.6 * v + 0.6 * z, 0, 1) * 0.75 + 0.25
    band = np.sin(v * 9.0 + 0.8 * np.sin(u * 3 + v * 2)) * 0.5 + 0.5
    if kind == 'cold':
        base = np.array([70, 30, 34]); alt = np.array([96, 44, 42]); col = base * (1 - band[..., None]) + alt * band[..., None]
        col = col * lam[..., None] + np.array([40, 6, 10]) * (rr ** 6)[..., None]
    elif kind == 'hot':
        base = np.array([255, 120, 40]); alt = np.array([255, 190, 90]); col = base * (1 - band[..., None]) + alt * band[..., None]
        col = col * (0.55 + 0.45 * lam[..., None])
    else:   # thermal camera palette: hot core -> cool limb
        k = np.clip(1 - rr, 0, 1) * 0.85 + 0.12 * band
        stops = [(0.0, (40, 0, 90)), (0.3, (150, 20, 140)), (0.55, (240, 70, 60)), (0.8, (255, 170, 30)), (1.0, (255, 250, 200))]
        col = np.zeros((N, N, 3))
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            m = (k >= a) & (k <= b); f = ((k - a) / (b - a))[..., None]; col[m] = (np.array(ca) * (1 - f) + np.array(cb) * f)[m]
    a = (np.clip((1 - rr) * N * 0.5, 0, 1) * 255) * inside
    img = np.dstack([np.clip(col, 0, 255), a]).astype(np.uint8)
    return Image.fromarray(img, 'RGBA')
TEX = {k: _sphere(640, k) for k in ('cold', 'hot', 'thermal')}
def _frost_tex(N=640, seed=3):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rr = np.random.default_rng(seed)
    for i in range(260):
        a = rr.uniform(0, 2 * math.pi); r = N / 2 * math.sqrt(rr.uniform(0.25, 1.0)); x, y = N / 2 + math.cos(a) * r, N / 2 + math.sin(a) * r; s_ = rr.uniform(2, 9)
        d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=(230, 245, 255, int(rr.uniform(90, 200))))
    for i in range(40):
        a = rr.uniform(0, 2 * math.pi); r0 = N / 2 * rr.uniform(0.55, 0.95); L = rr.uniform(20, 60)
        x, y = N / 2 + math.cos(a) * r0, N / 2 + math.sin(a) * r0
        d.line([(x, y), (x - math.cos(a) * L, y - math.sin(a) * L)], fill=(235, 248, 255, 170), width=3)
    m = Image.new('L', (N, N), 0); ImageDraw.Draw(m).ellipse([0, 0, N, N], fill=255); im.putalpha(ImageChops.multiply(im.split()[3], m)); return im
FROST = _frost_tex()
def _ring(src, r0=0.8):
    m = Image.new('L', src.size, 0); d_ = ImageDraw.Draw(m); N = src.size[0]; d_.ellipse([0, 0, N, N], fill=255); d_.ellipse([N / 2 * (1 - r0), N / 2 * (1 - r0), N / 2 * (1 + r0), N / 2 * (1 + r0)], fill=0)
    o = src.copy(); o.putalpha(ImageChops.multiply(src.split()[3], m.filter(ImageFilter.GaussianBlur(N * 0.02)))); return o
FROST_RING = _ring(FROST)
def _cloud_tex(seed=7, N=1600):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rr = np.random.default_rng(seed)
    for i in range(60):
        a = rr.uniform(0, 2 * math.pi); r = N * 0.3 * math.sqrt(rr.uniform()); x, y = N / 2 + math.cos(a) * r, N / 2 + math.sin(a) * r * 0.7; s_ = rr.uniform(80, 220)
        col = [(140, 70, 200), (90, 80, 210), (200, 90, 170)][i % 3]
        d.ellipse([x - s_, y - s_ * 0.8, x + s_, y + s_ * 0.8], fill=col + (60,))
    return im.filter(ImageFilter.GaussianBlur(40))
CLOUD = _cloud_tex()

def paste_center(im, spr, x, y, size, alpha=1.0):
    size = int(max(2, size)); sp = spr.resize((size, size), Image.BILINEAR)
    if alpha < 1: sp.putalpha(sp.split()[3].point(lambda a_: int(a_ * alpha)))
    im.alpha_composite(sp, (int(x - size / 2), int(y - size / 2)))

def dwarf(im, x, y, R, T, cool=1.0, frost=0.0, dark=0.0, glow_a=1.0):
    """the brown dwarf: cool=1 cold dull maroon, cool=0 glowing hot. dark=1 nearly invisible."""
    if R < 2: return
    glow(im, x, y, R * 2.6, mix((255, 120, 40), (150, 40, 34), cool), int((60 + 120 * (1 - cool)) * glow_a * (1 - 0.8 * dark)))
    tex = TEX['cold'] if cool >= 1 else (TEX['hot'] if cool <= 0 else Image.blend(TEX['hot'], TEX['cold'], cool))
    paste_center(im, tex, x, y, 2 * R)
    if frost > 0: paste_center(im, FROST, x, y, 2 * R, frost * 0.8)
    if dark > 0:
        c = Cv(); c.circ(x, y, R + 1, (6, 7, 18, int(255 * min(1, dark * 0.96)))); im.alpha_composite(c.out())
    # faint red rim (it still glows a tiny bit in infrared)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([x - R, y - R, x + R, y + R], outline=(200, 60, 50, int(90 * (1 - 0.7 * dark))), width=max(2, int(R * 0.025)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, R * 0.015))))

def fridge(c, x, y, s, door, T):
    """floating fridge, (x, y) = centre. door 0..1 opens to the left (hinge left)."""
    w, h = 300 * s, 520 * s; x0, y0 = x - w / 2, y - h / 2
    c.rect(x0 + 12 * s, y0 + 14 * s, x0 + w + 12 * s, y0 + h + 14 * s, (0, 0, 0, 70), 26 * s)
    c.rect(x0, y0, x0 + w, y0 + h, (226, 232, 240), 26 * s); c.rect(x0 + 10 * s, y0 + 10 * s, x0 + w - 10 * s, y0 + h - 10 * s, (240, 244, 250), 20 * s)
    if door > 0.02:   # the inside: light + shelves + milk + a little jelly
        c.rect(x0 + 18 * s, y0 + 18 * s, x0 + w - 18 * s, y0 + h - 18 * s, (205, 235, 255), 16 * s)
        for yy in (0.36, 0.64): c.rect(x0 + 22 * s, y0 + h * yy, x0 + w - 22 * s, y0 + h * yy + 8 * s, (160, 190, 215))
        c.rect(x0 + 50 * s, y0 + h * 0.36 - 110 * s, x0 + 110 * s, y0 + h * 0.36, (250, 250, 255), 8 * s); c.rect(x0 + 50 * s, y0 + h * 0.36 - 80 * s, x0 + 110 * s, y0 + h * 0.36 - 50 * s, (60, 130, 220))
        c.ell(x0 + 160 * s, y0 + h * 0.64 - 70 * s, x0 + 250 * s, y0 + h * 0.64, (240, 80, 90))
        c.ell(x0 + 60 * s, y0 + h * 0.85 - 60 * s, x0 + 150 * s, y0 + h * 0.85 + 10 * s, (120, 200, 90))
        dw = w * 0.42 * door                                    # the door swings out to the left (seen at an angle)
        c.poly([(x0, y0), (x0 - dw, y0 + 40 * s), (x0 - dw, y0 + h - 40 * s), (x0, y0 + h)], (204, 210, 222))
        c.poly([(x0 - dw * 0.15, y0 + 60 * s), (x0 - dw * 0.85, y0 + 80 * s), (x0 - dw * 0.85, y0 + h * 0.45), (x0 - dw * 0.15, y0 + h * 0.45)], (186, 194, 208))
    else:
        c.rect(x0 + w - 46 * s, y0 + 70 * s, x0 + w - 30 * s, y0 + 230 * s, (170, 176, 188), 8 * s)
    c.line([(x0 + 20 * s, y0 + h * 0.3), (x0 + w - 20 * s, y0 + h * 0.3)], (200, 206, 216), 4 * s) if door < 0.02 else None

def mist(im, x, y, s, door, T):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(6):
        k = ((T * 0.5) + i / 6) % 1; cx = x - 60 * s + (i - 2.5) * 40 * s - 120 * s * k; cy = y + 40 * s + k * 300 * s; r = (50 + 90 * k) * s
        d.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=(235, 246, 255, int(150 * (1 - k) * door)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18 * s)))
def thermo(c, x, y, s, level, txt, pop=1.0):
    s *= pop
    if s < 0.05: return
    c.rect(x - 34 * s, y - 300 * s, x + 34 * s, y + 70 * s, (245, 248, 252), 34 * s); c.circ(x, y + 90 * s, 62 * s, (245, 248, 252))
    c.circ(x, y + 90 * s, 46 * s, (225, 60, 55)); top = y + 60 * s - level * 330 * s
    c.rect(x - 16 * s, top, x + 16 * s, y + 90 * s, (225, 60, 55), 16 * s)
    for i in range(6): c.line([(x + 34 * s, y - 260 * s + i * 60 * s), (x + 56 * s, y - 260 * s + i * 60 * s)], (245, 248, 252), 6 * s)
    c.rect(x - 130 * s, y + 170 * s, x + 130 * s, y + 270 * s, NAVY + (255,), 30 * s); c.text(x, y + 220 * s, txt, 70 * s, WHITE, heavy=True)

def astro(x, fy, s, T, **kw):
    r = Rig(x=x, fy=fy, s=s, face=kw.pop('face', 1), col=I.SUIT, look=(0.3, -0.1), mouth='smile'); r.blink = blink(T, 1.3); r.__dict__.update(kw); return r
def draw_astro(im, r, frost=0.0, jet=0.0, T=0.0, rot=0.0, breath=0.0):
    """draws the astronaut on its own layer (so it can be rotated for flying). jetpack on the back."""
    c = Cv(); s = r.s; f = r.face
    bx, by = r.P(-75, 420); c.rect(bx - 48 * s, by - 120 * s, bx + 48 * s, by + 110 * s, (150, 156, 172), 18 * s); c.rect(bx - 30 * s, by - 90 * s, bx + 30 * s, by - 60 * s, (230, 80, 70), 6 * s)
    if jet > 0:
        for i in range(4):
            k = (T * 9 + i / 4) % 1; c.circ(bx - f * 10 * s, by + (130 + 140 * k) * s * jet, (34 - 22 * k) * s * jet, (255, int(200 - 120 * k), 60, int(230 * (1 - k))))
    r.draw(c); I.helmet(c, r, glare=(160, 210, 255))
    if frost > 0:
        hx, hy = I.head_of(r); R = 112 * s; lay = c.out(); paste_center(lay, FROST_RING, hx, hy, 2 * R, frost)
    else: lay = c.out()
    if breath > 0:
        hx, hy = I.head_of(r); bl = Image.new('RGBA', lay.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(bl)
        for i in range(3):
            k = ((T * 0.9) + i / 3) % 1; bx_, by_ = hx + f * (150 + 120 * k) * s, hy + (40 - 70 * k) * s; rr_ = (16 + 26 * k) * s
            dd.ellipse([bx_ - rr_, by_ - rr_, bx_ + rr_, by_ + rr_], fill=(245, 250, 255, int(170 * (1 - k) * breath)))
        lay.alpha_composite(bl.filter(ImageFilter.GaussianBlur(max(1, 6 * s))))
    if rot:
        hx, hy = r.P(0, 380); lay = lay.rotate(rot, center=(hx, hy), resample=Image.BICUBIC)
    im.alpha_composite(lay); return r

def stamp(im, txt, t, x, y, size=130, col=(220, 40, 40)):
    if t < 0: return
    k = clamp(t / 0.16); sc = lerp(2.4, 1.0, ease(k))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F(int(size * sc), True)
    tw = d.textlength(txt, font=f); pad = 30 * sc
    d.rounded_rectangle([x - tw / 2 - pad, y - size * sc * 0.75, x + tw / 2 + pad, y + size * sc * 0.75], radius=int(20 * sc), outline=col + (240,), width=int(16 * sc))
    d.text((x, y), txt, font=f, fill=col + (250,), anchor='mm')
    im.alpha_composite(lay.rotate(-12, center=(x, y), resample=Image.BICUBIC))

# ======================================================== camera (world coords; places far apart)
HOOK = (0, 0); NUR = (20000, 0); FLY = (40000, 0); LAB = (60000, 0); MAP = (80000, 0)
DW = (330, -420, 640)                     # hook dwarf (x, y, R) in HOOK place
AST = (-40, 700)                         # hook astronaut feet (x, fy)
FR = (330, 640)                           # fridge centre
SMALL = (NUR[0] + 380, 260); BIG = (NUR[0] - 330, -260)
def fly_x(t):
    """flight: speeds up, then brakes at 'you wouldn't even see it'"""
    u = t - SH[6][0]; v1 = 2600.0; tb = T_SEE - 0.7 - SH[6][0]
    if u < tb: return FLY[0] + v1 * (u * u / (2 * 0.6) if u < 0.6 else 0.3 + (u - 0.6))
    xb = FLY[0] + v1 * (0.3 + (tb - 0.6)); ub = u - tb; return xb + v1 * (ub - ub * ub / (2 * 0.9) if ub < 0.9 else 0.45)
CAM = SpringCam(END, [
    (0.00, dict(x=150, y=120, z=0.95, rot=-2, cut=True, k=9)),
    (0.05, dict(x=110, y=260, z=1.08, rot=0, k=0.7)),                        # slow push toward astronaut + fridge
    (T_FRIDGE - 0.5, dict(x=180, y=400, z=1.3, rot=2, k=3.5)),               # onto the fridge as it opens
    (5.20, dict(x=280, y=-260, z=0.95, rot=-3, k=5)),                         # swing up to the dwarf
    (T_FAILED - 0.1, dict(x=330, y=-380, z=1.1, rot=0, k=6)),
    (7.30, dict(x=LAB[0] + 60, y=-60, z=1.08, cut=True)), (7.35, dict(x=LAB[0] - 40, y=40, z=0.98, k=1.5)),   # lab: drift left
    (9.45, dict(x=NUR[0], y=0, z=0.62, rot=0, cut=True)), (9.5, dict(x=NUR[0], y=0, z=0.78, k=1.6)),
    (T_STAR - 0.15, dict(x=BIG[0] + 60, y=BIG[1] + 60, z=1.0, k=5)),            # the big one ignites
    (T_NEVER - 0.1, dict(x=SMALL[0], y=SMALL[1], z=1.55, rot=-3, k=5)),         # ... the small one never does
    (12.95, dict(x=SMALL[0] - 40, y=SMALL[1], z=3.2, rot=0, cut=True)), (13.0, dict(x=SMALL[0] - 120, y=SMALL[1] + 10, z=3.9, k=1.2)),
    (16.50, dict(x=lambda t: fly_x(t) + 60, y=-40, z=0.95, rot=-6, cut=True, follow=True)), (16.55, dict(x=lambda t: fly_x(t) - 20 + 80 * math.sin(t * 2), y=-60, z=1.3, rot=-4, k=3.2, follow=True)),
    (T_SEE - 0.4, dict(x=lambda t: fly_x(t) + 60, y=-40, z=1.25, rot=0, k=3, follow=True)),
    (22.80, dict(x=MAP[0] + 500, y=-500, z=1.6, cut=True)), (22.85, dict(x=MAP[0] + 320, y=-280, z=0.85, k=2.6)),   # pull back to the neighbourhood
    (T_CLOSE + 0.6, dict(x=MAP[0] + 380, y=-330, z=1.0, k=3)),
    (25.35, dict(x=LAB[0] + 60, y=0, z=1.0, cut=True)), (25.4, dict(x=LAB[0] + 140, y=-20, z=1.12, k=1.5)),
    (27.10, dict(x=LAB[0] + 180, y=-40, z=1.02, rot=-2, cut=True)), (27.15, dict(x=LAB[0] + 120, y=-20, z=1.1, rot=0, k=4)),
    (28.35, dict(x=-120, y=380, z=1.3, cut=True)), (28.4, dict(x=20, y=200, z=0.85, k=0.9)),          # pull way back: alone in the dark
    (31.00, dict(x=20, y=150, z=0.85, rot=2, k=1.2)),
])

# ======================================================== places
def space_bg(T, v, par=0.06):
    return space3(T, clamp(v.x * par, -190, 190) if abs(v.x) < 15000 else 0, clamp(v.y * par, -190, 190))
def label_bank(o, t):
    items = [(0.0, "AS COLD AS YOUR FRIDGE", ("FRIDGE",)), (5.25, "A FAILED STAR", ("FAILED",)), (T_BD - 0.05, "BROWN DWARF", ("DWARF",)),
             (T_NEVER, "NEVER LIT UP", ("NEVER",)), (T_COLD - 0.1, "IT WENT COLD", ("COLD",)), (16.5, None, ()), (T_PITCH - 0.1, "PITCH BLACK", ("BLACK",)),
             (T_HEAT - 0.1, "HEAT CAMERA", ("HEAT",)), (T_CLOSE - 0.1, "ONE OF OUR CLOSEST", ("CLOSEST",)), (T_NOBODY + 0.3, None, ()),
             (T_2014 - 0.1, "FOUND IN 2014", ("2014",)), (T_HIDE + 0.1, "HIDING IN THE DARK", ("DARK",)), (T_WHAT - 0.05, "WHAT ELSE IS OUT THERE?", ("ELSE",)),
             (END - 0.42, "AS COLD AS YOUR FRIDGE", ("FRIDGE",))]
    cur = None
    for t0, tx, rd in items:
        if t >= t0: cur = (t0, tx, rd)
    if cur and cur[1]:
        tt = (t - cur[0]) if cur[0] > 0 else 1.0
        if cur[0] == END - 0.42: tt = 1.0
        kinetic(o, cur[1], tt, 230, 86 if len(cur[1]) < 16 else (76 if len(cur[1]) < 21 else 68), red=cur[2])

def hook_place(t, v, T, dark=0.0, astro_kw=None, fridge_on=True, extra=None):
    im = space_bg(T, v)
    dx, dy = v.S(DW[0], DW[1]); dwarf(im, dx, dy, v.sz(DW[2]), T, cool=1.0, frost=0.0, dark=dark)
    if extra: extra(im)
    c = Cv()
    if fridge_on:
        door = ease(clamp((t - (T_FRIDGE - 0.35)) / 0.4)) if t < 5.3 else 1.0
        fx, fy = v.S(FR[0], FR[1] + 22 * math.sin(T * 1.1)); fridge(c, fx, fy, v.z * 0.8, door, T)
        im.alpha_composite(c.out())
        if door > 0.02: mist(im, fx, fy, v.z * 0.8, door, T)
    ax, afy = v.S(AST[0], AST[1] + 26 * math.sin(T * 0.9 + 1))
    kw = dict(look=(0.4, -0.5), mouth='smile', handR=(150, 60), handL=(-90, 140), footR=(30, 40), footL=(-40, 0), kneeR=0.3)
    if astro_kw: kw.update(astro_kw(t) if callable(astro_kw) else astro_kw)
    r = astro(ax, afy, v.z * 0.95, T, **kw)
    draw_astro(im, r, frost=kw.pop('_frost', 0.35), T=T, breath=1.0, rot=4 * math.sin(T * 0.7))
    return im, r

def lab_place(t, v, T, screen, people):
    """control room: wall, big screen on the wall, desk, 2 scientists. world origin = LAB."""
    im = I.vgrad((44, 58, 92), (26, 34, 58)); c = Cv()
    S = lambda x, y: v.S(LAB[0] + x, y); z = v.z
    fl = S(0, 620)[1]; c.rect(0, fl, W, H, (52, 56, 76))
    for i in range(-8, 9): x0, _ = S(i * 240, 620); c.line([(x0, fl), (x0 + (x0 - W / 2) * 0.6, H)], (62, 66, 88), 3)
    for i in range(-3, 4):                                       # ceiling lights
        lx, ly = S(i * 420, -900); c.rect(lx - 120 * z, ly - 14 * z, lx + 120 * z, ly + 14 * z, (230, 240, 255), 10 * z)
    sx0, sy0 = S(-430, -560); sx1, sy1 = S(430, -20)            # the big screen
    c.rect(sx0 - 22 * z, sy0 - 22 * z, sx1 + 22 * z, sy1 + 22 * z, (20, 22, 32), 18 * z)
    for i in (-1, 1):                                            # side monitors with graphs
        mx, my = S(i * 720, -380); c.rect(mx - 170 * z, my - 120 * z, mx + 170 * z, my + 120 * z, (20, 22, 32), 12 * z); c.rect(mx - 154 * z, my - 104 * z, mx + 154 * z, my + 104 * z, (18, 60, 70))
        pts = [(mx - 140 * z + k * 28 * z, my + 60 * z - 70 * z * abs(math.sin(k * 0.8 + T * 1.5 + i))) for k in range(11)]; c.line(pts, (90, 230, 160), 5 * z)
    dx0, dy0 = S(-900, 300); dx1, dy1 = S(900, 360); c.rect(dx0, dy0, dx1, dy1, (120, 92, 70), 10 * z); c.rect(dx0 + 40 * z, dy1, dx0 + 80 * z, fl, (90, 70, 54)); c.rect(dx1 - 80 * z, dy1, dx1 - 40 * z, fl, (90, 70, 54))
    for k, (kx) in enumerate((-640, 520)):                       # desk computers
        kx_, ky_ = S(kx, 300); c.rect(kx_ - 90 * z, ky_ - 150 * z, kx_ + 90 * z, ky_ - 20 * z, (30, 32, 44), 10 * z); c.rect(kx_ - 76 * z, ky_ - 136 * z, kx_ + 76 * z, ky_ - 34 * z, (40, 110, 170))
        c.rect(kx_ - 12 * z, ky_ - 20 * z, kx_ + 12 * z, ky_, (30, 32, 44))
    im.alpha_composite(c.out())
    scr = Image.new('RGBA', (int(sx1 - sx0), int(sy1 - sy0)), (6, 8, 22, 255)); screen(scr, T); im.alpha_composite(scr, (int(sx0), int(sy0)))
    c = Cv()
    for p in people(t, T):
        x, fy = S(p.pop('wx'), 620 - 0); r = Rig(x=x, fy=fy, s=z * 1.05, **D.SCI); r.__dict__.update(p); r.blink = blink(T, p.get('_b', 0.3)); r.draw(c)
        if getattr(r, '_clip', None) is not None:
            hx, hy = r.hand_pos; k = r._clip
            if k < 0.001: c.rect(hx - 50 * z, hy - 150 * z, hx + 40 * z, hy - 10 * z, (180, 140, 90), 8 * z); c.rect(hx - 38 * z, hy - 136 * z, hx + 28 * z, hy - 24 * z, (250, 250, 245), 4 * z)
    im.alpha_composite(c.out())
    return im

def lab_screen_dwarf(T, txt="BROWN DWARF", alert=0.0):
    def f(scr, T_=T):
        w_, h_ = scr.size; d = ImageDraw.Draw(scr)
        for i in range(60): rr_ = np.random.default_rng(i); d.point((rr_.uniform(0, w_), rr_.uniform(0, h_)), fill=(200, 210, 255))
        dwarf(scr, w_ * 0.36, h_ * 0.5, h_ * 0.36, T, cool=1.0)
        d = ImageDraw.Draw(scr); d.text((w_ * 0.72, h_ * 0.38), "WISE 0855", font=F(int(h_ * 0.09), True), fill=(150, 220, 255), anchor='mm')
        d.text((w_ * 0.72, h_ * 0.56), txt, font=F(int(h_ * 0.075), True), fill=(255, 210, 90), anchor='mm')
        if alert > 0:
            a = int(255 * min(1, alert)) if int(T * 6) % 2 == 0 else int(160 * min(1, alert))
            d.rounded_rectangle([w_ * 0.08, h_ * 0.06, w_ * 0.92, h_ * 0.24], radius=12, fill=(220, 40, 40, a)); d.text((w_ / 2, h_ * 0.15), "NEW OBJECT FOUND!", font=F(int(h_ * 0.09), True), fill=(255, 255, 255, a), anchor='mm')
    return f

def heat_device(c, x, y, store):
    """handheld heat camera held in the right hand"""
    c.rect(x - 240, y - 170, x + 240, y + 170, (44, 46, 58), 30); c.rect(x - 220, y - 150, x + 220, y + 150, (20, 20, 28), 22)
    c.rect(x + 150, y - 230, x + 210, y - 170, (230, 80, 60), 10); c.circ(x - 190, y - 190, 26, (60, 62, 76))
    store['scr'] = (x - 205, y - 135, x + 205, y + 135)

def thermal_view(T, R=620, cx=540, cy=980):
    im = Image.new('RGBA', (W, H), (14, 0, 40, 255)); g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for i in range(14): d.ellipse([cx - R * (2.2 - i * 0.08), cy - R * (2.2 - i * 0.08), cx + R * (2.2 - i * 0.08), cy + R * (2.2 - i * 0.08)], fill=(60 + i * 8, 0, 110 - i * 3, 14))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(60))); paste_center(im, TEX['thermal'], cx, cy, 2 * R)
    d = ImageDraw.Draw(im)                                       # camera HUD
    for (x, y, sx, sy) in ((60, 300, 1, 1), (W - 60, 300, -1, 1), (60, H - 300, 1, -1), (W - 60, H - 300, -1, -1)):
        d.line([(x, y), (x + 90 * sx, y)], fill=(255, 255, 255), width=8); d.line([(x, y), (x, y + 90 * sy)], fill=(255, 255, 255), width=8)
    d.line([(cx - 60, cy), (cx + 60, cy)], fill=(255, 255, 255), width=5); d.line([(cx, cy - 60), (cx, cy + 60)], fill=(255, 255, 255), width=5)
    if int(T * 3) % 2 == 0: d.ellipse([90, 350, 130, 390], fill=(240, 40, 40))
    d.text((150, 370), "REC", font=F(44, True), fill=(255, 255, 255), anchor='lm'); d.text((W - 110, H - 360), "3\u00b0C", font=F(64, True), fill=(255, 255, 255), anchor='rm')
    return im

DISCS = [(-420, -420, 150), (430, -560, 180), (470, 620, 150), (-460, 880, 130), (80, -980, 120), (500, 60, 110)]

# ======================================================== frame
def frame(t):
    name, u, d = shot(t); T = t; v = CAM(t)
    if name in ('hook', 'failed', 'loop'):
        tt = 0.0 if name == 'loop' else t; vv = CAM(0.0) if name == 'loop' else v
        def akw(t_):
            k = dict()
            if 1.4 < t_ < 3.2: k.update(mouth='frown', brow=0.8, handR=(60, 140), handL=(-60, 140), bob=6 * math.sin(t_ * 40))           # shiver
            if t_ >= 3.2: k.update(look=(0.9, 0.2), mouth='open', brow=0.6)
            if name == 'failed': k.update(look=(0.6, -0.9), mouth='flat', handR=(150, -60), handL=(-150, -60), handshapeR='open', handshapeL='open')   # shrug
            return k
        im, r = hook_place(tt, vv, tt if name != 'loop' else 0.0, astro_kw=akw)
        if name == 'hook' and t >= 2.6:                           # thermometer pops: 3 C
            k = back((t - 2.6) / 0.35, 1.6); c = Cv(); thermo(c, 920, 800, 0.8, 0.18, "3\u00b0C", k); im.alpha_composite(c.out())
        if name == 'failed':
            dx, dy = v.S(DW[0], DW[1])
            if u < d - 0.4: stamp(im, "FAILED", t - T_FAILED, dx, dy + 60, 120)
            if 0 < t - T_FAILED < 0.35: c = Cv(); burst_rays(c, dx, dy + 60, (t - T_FAILED) / 0.35); im.alpha_composite(c.out())
        im = apply_rot(im, vv.rot)
        if name == 'failed': im = zoom_through(im, u, d, pt_out=v.S(DW[0] - 220, DW[1] - 200), dur=0.3)
        if name == 'loop':
            k = 1 - ease(clamp(u / 0.3)); im = whip(im, k * 0.6, -1) if k > 0.02 else im
        label_bank(im, t if name != 'loop' else 0.0); return finish(im, t, lut=LUT_NIGHT, bloom=0.4)
    if name == 'lab1' or name == 'lab2':
        alert = clamp((t - T_NOTICED + 0.1) / 0.2) if name == 'lab2' else 0.0
        def people(t_, T_):
            if name == 'lab1':
                return [dict(wx=-200, face=1, look=(0.6, -0.8), handR=(170, -210), handshapeR='point', mouth='open' if (T_ * 4) % 1 < 0.5 else 'smile', _b=0.2),
                        dict(wx=290, face=-1, look=(-0.5, -0.8), handR=(40, 140), handL=(-30, 230), mouth='smile', _clip=0.0, _b=1.5, hair=None, shirt=(200, 90, 90))]
            j = jump_pose_k(t_, T_NOTICED); drop = clamp((t_ - T_NOTICED - 0.1) / 0.5)
            return [dict(wx=-250, face=1, look=(0.6, -0.8), bob=220 * j, handR=(150, -190), handL=(-150, -190), handshapeR='open', handshapeL='open', mouth='open' if t_ > T_NOTICED else 'flat', brow=1.0 if t_ > T_NOTICED else 0),
                    dict(wx=330, face=-1, look=(-0.5, -0.8), bob=180 * jump_pose_k(t_, T_NOTICED + 0.08), handR=(160, -170) if t_ > T_NOTICED else (40, 140), handL=(-150, -170) if t_ > T_NOTICED else (-30, 230),
                         mouth='open' if t_ > T_NOTICED else 'smile', brow=1.0 if t_ > T_NOTICED else 0, _clip=drop if t_ > T_NOTICED else 0.0, hair=None, shirt=(200, 90, 90))]
        im = lab_place(t, v, T, lab_screen_dwarf(T, "BROWN DWARF" if name == 'lab1' else "FOUND: 2014", alert), people)
        if name == 'lab2' and t > T_NOTICED + 0.1:                # the clipboard + papers fly
            c = Cv(); px, py = v.S(LAB[0] + 330, 300); debris(c, t - T_NOTICED, px, py, n=10, seed=4, spread=500, cols=((250, 250, 245), (235, 235, 230), (180, 140, 90))); im.alpha_composite(c.out())
        if name == 'lab2' and t >= T_2014:                        # calendar slams in
            k = back((t - T_2014) / 0.3, 1.8); c = Cv(); cx, cy = 540, 1420; s_ = k * 0.85
            c.rect(cx - 230 * s_, cy - 250 * s_, cx + 230 * s_, cy + 250 * s_, (250, 250, 248), 30 * s_); c.rect(cx - 230 * s_, cy - 250 * s_, cx + 230 * s_, cy - 120 * s_, (220, 60, 55), 30 * s_)
            c.text(cx, cy - 185 * s_, "FOUND", 60 * s_, WHITE, heavy=True); c.text(cx, cy + 50 * s_, "2014", 170 * s_, INK, heavy=True)
            for i in (-1, 1): c.circ(cx + i * 120 * s_, cy - 250 * s_, 18 * s_, (60, 60, 70))
            im.alpha_composite(c.out())
        im = apply_rot(im, v.rot)
        if name == 'lab2' and T_NOTICED + 0.0 <= t < T_2014 - 0.1:   # close-up: the scientist's face as the alert goes off
            q = t - T_NOTICED; bg = im.filter(ImageFilter.GaussianBlur(14))
            lay = closeup(T, x=540 + 20 * math.sin(T * 30) * (q < 0.3), y=1080, s=4.6, outfit='labcoat', col=D.SCI['col'], glasses=False, hair='puff', mouth='open', mouth_k=1.6, brow=1.0, look=(0.2, -0.6), face=-1)
            bg.alpha_composite(lay); im = cam(bg, q, T_2014 - 0.1 - T_NOTICED, 'crash', (540, 980), 0.5)
        if name == 'lab1': im = zoom_through(im, u, d, pt_in=v.S(LAB[0] - 140, -290), pt_out=None, dur=0.35)
        label_bank(im, t); return finish(im, t, lut=LUT_DAY, bloom=0.25)
    if name in ('nursery', 'cooling'):
        im = space_bg(T, v, 0.0); c = Cv()
        if name == 'nursery':
            gx, gy = v.S(NUR[0], 0); collapse = ease(clamp((t - 9.45) / 1.0)); paste_center(im, CLOUD, gx, gy, v.sz(2600 * (1.0 - 0.45 * collapse)), 1.0); paste_center(im, CLOUD, gx, gy, v.sz(1900 * (1.0 - 0.45 * collapse)), 1.0 - 0.5 * collapse)
            bx, by = v.S(*BIG); sx_, sy_ = v.S(*SMALL)
            gb = clamp((t - 9.6) / 0.8); gs = clamp((t - 9.7) / 0.9)
            if t < T_STAR: glow(im, bx, by, v.sz(260 * gb), (255, 170, 80), 140); c.circ(bx, by, v.sz(120 * gb), (255, 190, 110))
            else:
                k = clamp((t - T_STAR) / 0.25); sun3(im, bx, by, v.sz(170 + 40 * (1 - k)), T)
                if k < 1: im = flash(im, (1 - k) * 0.7, (255, 230, 180))
            fz = clamp((t - (T_LIGHT - 0.05)) / 0.5)                 # the small one: sputters... and fizzles
            hot = 1.0 - 0.75 * fz
            glow(im, sx_, sy_, v.sz(160 * gs) * (0.5 + 0.5 * hot), (255, 140, 60), int(150 * hot))
            if T_NEVER - 0.2 < t < T_LIGHT + 0.1:
                for i in range(7):
                    k = ((T * 3) + i / 7) % 1; a = i * 0.9 + T; c.circ(sx_ + math.cos(a) * v.sz(70 + 90 * k), sy_ + math.sin(a) * v.sz(70 + 90 * k), v.sz(10 * (1 - k)), (255, 210, 120, int(255 * (1 - k))))
            im.alpha_composite(c.out()); c = Cv()
            dwarf(im, sx_, sy_, v.sz(70 * gs), T, cool=fz * 0.5)
            if fz > 0:
                for i in range(5):
                    k = clamp(fz * 1.2 - i * 0.12); c.circ(sx_ + v.sz((i - 2) * 26 + 30 * k * (i - 2)), sy_ - v.sz(80 + 150 * k + i * 12), v.sz(12 + 16 * k), (190, 190, 205, int(150 * (1 - k))))
                im.alpha_composite(c.out())
            if t >= T_LIGHT:
                c = Cv(); c.text(sx_ + v.sz(140), sy_ - v.sz(140), "pfft...", v.sz(54), (230, 230, 240), heavy=True); im.alpha_composite(c.out())
        else:
            sx_, sy_ = v.S(*SMALL); cool = ease(clamp((t - 13.0) / (T_COLD - 13.0 + 0.2)))
            dwarf(im, sx_, sy_, v.sz(70), T, cool=0.5 + 0.5 * cool, frost=clamp((t - T_COLD + 0.3) / 0.6) * 0.7)
            c = Cv(); thermo(c, 250, 1330, 1.05, 0.95 - 0.8 * cool, "3\u00b0C" if cool > 0.97 else "COOLING"); im.alpha_composite(c.out())
        im = apply_rot(im, v.rot)
        if name == 'nursery': im = zoom_through(im, u, d, pt_in=(540, 960), dur=0.3)
        label_bank(im, t); return finish(im, t, lut=LUT_NIGHT, bloom=0.5)
    if name == 'shiver':
        im = space_bg(T, v, 0.0); dwarf(im, 860, 380, 520, T, cool=1.0, frost=0.5)
        s_ = 3.6; jit = 7 * math.sin(T * 47); fr = clamp((u + 0.6) / 1.6)
        r = astro(520 + jit, 860 + 640 * s_ + 120, s_, T, look=(0.7, -0.5), mouth='frown', brow=0.9, handR=(30, 230), handL=(-30, 230))
        if t >= T_COLD: r.mouth = 'open'; r.mouth_k = 0.8
        draw_astro(im, r, frost=0.25 + 0.6 * fr, T=T, breath=1.0)
        im = cam(im, u, d, 'push', (520, 860), 0.6); im = zoom(im, 1.0, shake=6 if u < 0.25 else 2, T=T)
        label_bank(im, t); return finish(im, t, lut=LUT_NIGHT, bloom=0.4)
    if name == 'flight':
        im = space_bg(T, v, 0.0); c = Cv(); rr = np.random.default_rng(11); x0 = fly_x(t); spd = (fly_x(t + 0.02) - x0) / 0.02
        for i in range(140):                                      # parallax star streaks show speed
            wx = rr.uniform(0, 5000); wy = rr.uniform(-1400, 1400); par = rr.uniform(0.3, 1.0)
            sx = ((wx - (x0 - FLY[0]) * par) % 5000) - 2500; px, py = v.S(v.x + sx, v.y + wy * 0.7)
            L = min(260, spd * par * 0.05); c.line([(px, py), (px + L, py)], (210, 225, 255, int(120 + 100 * par)), max(2, 3 * par))
        im.alpha_composite(c.out())
        ax, ay = v.S(x0, 330 + 40 * math.sin(T * 2)); braking = t > T_SEE - 0.7
        k = clamp((t - (T_SEE - 0.7)) / 0.6)
        r = astro(ax, ay, v.z * 0.85, T, look=(1.0, 0.0) if not braking else (math.sin(T * 5), -0.4), mouth='grin' if not braking else 'flat', brow=0.0 if not braking else 0.7,
                  handR=lerp(190, 80, k) and (lerp(190, 60, k), lerp(-20, 140, k)), handL=(lerp(-160, -60, k), lerp(60, 140, k)), footR=(lerp(-90, 30, k), lerp(70, 20, k)), footL=(lerp(-140, -30, k), lerp(20, 0, k)), kneeR=0.4)
        draw_astro(im, r, jet=1.0 - 0.8 * k, T=T, rot=lerp(-62, 0, ease(k)), frost=0.2)
        if t > T_SEE - 0.2:
            c = Cv()
            for i in range(3): kq = back((t - (T_SEE - 0.2) - i * 0.12) / 0.3, 1.6); c.text(ax + (150 + i * 70) * v.z, ay - (900 + 40 * i) * v.z, "?", 110 * kq * v.z, GOLD, heavy=True)
            im.alpha_composite(c.out())
        if t < T_SEE - 0.7: speedlines(im, T, 28, cx=540, cy=960)
        im = apply_rot(im, v.rot)
        if u < 0.3: im = whip(im, 1 - u / 0.3, 1)
        label_bank(im, t); return finish(im, t, lut=LUT_NIGHT, bloom=0.4)
    if name == 'pov_black':
        im = space3(T, -60 + 40 * u, 0); c = Cv(); c.circ(560, 820, 470, (5, 6, 16, 255)); im.alpha_composite(c.out())
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([90, 350, 1030, 1290], outline=(120, 40, 40, 40), width=6); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
        c = Cv(); pov_hands(c, T, col=(200, 205, 220), spread=1.05, lift=-40 + 60 * ease(clamp(u / 0.6))); im.alpha_composite(c.out())
        c = Cv()
        for i in range(3): kq = back((u - 0.5 - i * 0.15) / 0.3, 1.6); c.text(400 + i * 150, 760 - (i % 2) * 70, "?", 120 * max(0, kq), GOLD, heavy=True)
        im.alpha_composite(c.out()); im = cam(im, u, d, 'pan_r', (540, 900), 0.6)
        label_bank(im, t); return finish(im, t, lut=LUT_NIGHT, bloom=0.3)
    if name == 'pov_heat':
        im = space3(T, 40, 0); c = Cv(); c.circ(560, 760, 470, (5, 6, 16, 255)); im.alpha_composite(c.out())
        store = {}; c = Cv(); lift = 260 * back(clamp(u / 0.45), 1.4)
        pov_hands(c, T, col=(200, 205, 220), spread=1.0, lift=lift, hold=lambda c_, x, y: heat_device(c_, x - 260, y - 120, store)); im.alpha_composite(c.out())
        if 'scr' in store:
            x0, y0, x1, y1 = [int(q) for q in store['scr']]; on = clamp((t - (T_HEAT - 0.25)) / 0.15)
            if on > 0:
                th = thermal_view(T, R=500, cx=540, cy=900).resize((x1 - x0, y1 - y0), Image.BILINEAR); th.putalpha(int(255 * on)); im.alpha_composite(th, (x0, y0))
            pt = ((x0 + x1) / 2, (y0 + y1) / 2)
        else: pt = (540, 960)
        im = cam(im, u, d, 'tilt_up', (540, 1100), 0.5); im = zoom_through(im, u, d, pt_out=(pt[0], pt[1] - 60), dur=0.35)
        label_bank(im, t); return finish(im, t, lut=LUT_NIGHT, bloom=0.3)
    if name == 'thermal':
        im = thermal_view(T, R=560 + 40 * u); im = cam(im, u, d, 'push', (540, 980), 0.5); im = zoom_through(im, u, d, pt_in=(540, 980), dur=0.3)
        label_bank(im, t); return finish(im, t, lut=None, bloom=0.5, vig=0.6)
    if name == 'map':
        im = space_bg(T, v, 0.0); c = Cv(); sx_, sy_ = v.S(*MAP)
        for rr_ in (700, 1400): c.arc([sx_ - v.sz(rr_), sy_ - v.sz(rr_), sx_ + v.sz(rr_), sy_ + v.sz(rr_)], 0, 360, (120, 150, 220, 110), 4)
        im.alpha_composite(c.out()); sun3(im, sx_, sy_, v.sz(70), T); c = Cv()
        c.text(sx_, sy_ + v.sz(150), "THE SUN", v.sz(52), (255, 230, 170), heavy=True)
        for (x, y, r_) in ((-620, 300, 26), (-500, 380, 18), (900, -900, 20), (-1100, -500, 18), (400, 1200, 16)):
            q = v.S(MAP[0] + x, y); glow(im, q[0], q[1], v.sz(r_ * 5), (255, 220, 180), 120); c.circ(q[0], q[1], v.sz(r_), (255, 245, 225))
        dx_, dy_ = v.S(MAP[0] + 640, -560); pop = back(clamp((t - (T_CLOSE - 0.6)) / 0.4), 1.7)
        im.alpha_composite(c.out()); dwarf(im, dx_, dy_, v.sz(46), T, cool=1.0); c = Cv()
        if pop > 0:
            pr = v.sz(110 + 20 * math.sin(T * 6)) * pop; c.arc([dx_ - pr, dy_ - pr, dx_ + pr, dy_ + pr], 0, 360, (230, 60, 55), max(3, v.sz(10)))
            c.line([(sx_ + v.sz(80), sy_ - v.sz(60)), (lerp(sx_, dx_, pop * 0.8), lerp(sy_, dy_, pop * 0.8))], (255, 255, 255, 160), 5)
            if u < d - 0.4: c.rect(dx_ - v.sz(230) * pop, dy_ + v.sz(150), dx_ + v.sz(230) * pop, dy_ + v.sz(250), NAVY + (255,), v.sz(30)); c.text(dx_, dy_ + v.sz(200), "4th CLOSEST", v.sz(52) * pop, WHITE, heavy=True)
        im.alpha_composite(c.out()); im = apply_rot(im, v.rot)
        if u > d - 0.35: im = zoom_through(im, u, d, pt_out=(dx_, dy_), dur=0.35)
        label_bank(im, t); return finish(im, t, lut=LUT_NIGHT, bloom=0.45)
    if name in ('hide', 'whatelse'):
        dk = clamp((t - 28.6) / 1.6)
        def akw(t_):
            if name == 'hide': return dict(look=(0.8, -0.6), mouth='flat', brow=0.4, handR=(60, 150), handL=(-60, 150))
            lk = math.sin((t_ - T_WHAT) * 4.2)
            return dict(look=(lk, -0.3), mouth='open', mouth_k=0.8, brow=1.0, squash=0.9, handR=(40, -110), handL=(-40, -110), handshapeR='open', handshapeL='open', face=1 if lk > 0 else -1)
        def extra(im_):
            if name != 'whatelse': return
            for i, (x, y, r_) in enumerate(DISCS):                 # other dark things, blotting out the stars
                k = clamp((t - T_WHAT - 0.25 * i) / 0.5)
                if k <= 0: continue
                q = v.S(x, y); c = Cv(); c.circ(q[0], q[1], v.sz(r_), (5, 6, 16, int(250 * k))); im_.alpha_composite(c.out())
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([q[0] - v.sz(r_), q[1] - v.sz(r_), q[0] + v.sz(r_), q[1] + v.sz(r_)], outline=(200, 70, 60, int(170 * k)), width=6)
                im_.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))
                c = Cv(); c.text(q[0], q[1], "?", v.sz(r_ * 0.9) * back(k, 1.5), (200, 210, 255, int(230 * k)), heavy=True); im_.alpha_composite(c.out())
        im, r = hook_place(t, v, T, dark=dk, astro_kw=akw, fridge_on=False, extra=extra)
        im = apply_rot(im, v.rot)
        label_bank(im, t); return finish(im, t, lut=LUT_NIGHT, bloom=0.35)
    return Image.new('RGB', (W, H))

def burst_rays(c, x, y, k, n=12, col=(255, 90, 80)):
    for i in range(n):
        a = i / n * 2 * math.pi; r0 = 160 + 200 * k; r1 = r0 + 120 * (1 - k)
        c.line([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)], col + (int(255 * (1 - k)),), 10)
def jump_pose_k(t, t0):
    q = clamp((t - t0) / 0.55); return math.sin(math.pi * q) if t > t0 else 0.0

# ======================================================== sound
EV = [(0.05, 'cold storage fan', 0.10), (1.4, 'clothes ruffle 1', 0.25), (2.6, 'ding 1', 0.18), (T_FRIDGE - 0.35, 'medicine cabinet opening 1', 0.45), (T_FRIDGE - 0.1, ('gas leak', 0, 1.0), 0.12),
      (5.2, 'woosh 10', 0.25), (T_FAILED, 'punch soft thud 2', 0.6), (T_FAILED + 0.01, 'wood hit 1', 0.35), (7.0, 'woosh 13', 0.3), (7.5, 'beep 1', 0.12), (T_BD, 'ding 2', 0.15),
      (9.45, 'woosh 17', 0.25), (T_STAR, 'woosh 12', 0.3), (T_STAR, 'light switch on', 0.3), (T_LIGHT - 0.05, ('balloon let out air', 0, 0.9), 0.3),
      (12.95, 'woosh 21', 0.2), (T_COLD, 'glass clink 1', 0.3), (14.6, 'clothing movement 1', 0.3), (16.5, 'woosh 14', 0.3), (16.55, ('gas leak', 0, 2.2), 0.16),
      (19.25, 'woosh 2', 0.2), (20.7, 'velcro 1', 0.2), (T_HEAT - 0.25, 'switch press 1', 0.35), (T_HEAT - 0.15, 'beep 2', 0.18), (21.6, 'woosh 11', 0.3),
      (22.8, 'woosh 15', 0.3), (T_CLOSE - 0.6, 'ding 1', 0.18), (25.0, 'woosh 16', 0.25), (T_NOTICED, 'beep 3', 0.3), (T_NOTICED + 0.1, 'paper handled 1', 0.3),
      (T_NOTICED + 0.5, 'metal hit floor small 1', 0.2), (T_2014, 'punch soft thud 1', 0.5), (28.35, 'woosh 18', 0.22), (T_WHAT, 'rock 1 low', 0.18), (END - 0.42, 'woosh 20', 0.25)]

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == 'png': frame(float(sys.argv[2])).save(sys.argv[3] if len(sys.argv) > 3 else '/tmp/cs.png')
    elif cmd == 'sheet':
        a, b, st = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); sheet(frame, list(np.arange(a, b, st)), '/tmp/cs_sheet.png')
    elif cmd == 'render':
        only = None
        if os.environ.get('ONLY'): a_, b_ = os.environ['ONLY'].split(','); only = [(float(a_), float(b_))]
        render(frame, END, '/home/claude/coldstar_v.mp4', 'coldstar', only=only)
    elif cmd == 'mix': mix_sfx(EV, END, '/tmp/cs_fx.wav'); print('mixed')
