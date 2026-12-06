"""Style 3.1 epic POV: WASP-76b, the planet where it rains iron (loop). Usage: python3 iron3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
from kelt3 import hotplanet
OUT = "/home/claude/v3/iron3"
WD = json.load(open("/home/claude/v21/words.json"))
def w(i): return WD[i][1]
blink = M.blink; stamp = M.stamp
END = 32.45
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
SUIT = ((206, 210, 222), (168, 172, 188))
ORANGE = (255, 140, 40); HOTY = (255, 220, 120)

# ---------------- backdrops ----------------
def vgrad(a, b, w_=W, h=H):
    k = np.linspace(0, 1, h)[:, None]; arr = (np.array(a) * (1 - k) + np.array(b) * k)[:, None, :] * np.ones((1, w_, 1)); return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
def cloud_strip(seed, h, col, rim, n=26, ymin=0.0):
    """tileable vertical strip of puffy clouds (height h), drawn at 1x"""
    im = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rr = np.random.default_rng(seed)
    for i in range(n):
        x = rr.uniform(-100, W + 100); y = rr.uniform(0, h); r = rr.uniform(120, 260)
        for dy in (0, h, -h):
            d.ellipse([x - r * 1.5, y + dy - r * 0.6, x + r * 1.5, y + dy + r * 0.6], fill=rim)
            d.ellipse([x - r * 1.45, y + dy - r * 0.52 + 14, x + r * 1.45, y + dy + r * 0.6], fill=col)
    return im.filter(ImageFilter.GaussianBlur(3))
NIGHT_BG = vgrad((26, 8, 24), (120, 34, 20))
CL_FAR = cloud_strip(1, 2400, (70, 20, 26, 200), (190, 70, 30, 200), 22)
CL_NEAR = cloud_strip(2, 2400, (46, 12, 18, 235), (240, 110, 40, 235), 14)
def scroll(strip, off):
    h = strip.height; o = int(off) % h
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out.alpha_composite(strip.crop((0, o, W, min(h, o + H))), (0, 0))
    if o + H > h: out.alpha_composite(strip.crop((0, 0, W, o + H - h)), (0, h - o))
    return out
def night_sky(T, fall=1.0, speed=260):
    im = NIGHT_BG.copy(); glow(im, 540, 2100, 1400, (255, 120, 40), 110)
    im.alpha_composite(scroll(CL_FAR, -T * speed * 0.45 * fall))
    return im
def near_clouds(im, T, fall=1.0, speed=260, alpha=1.0):
    lay = scroll(CL_NEAR, -T * speed * fall)
    if alpha < 1: lay.putalpha(lay.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(lay)
RR = np.random.default_rng(9); DROPS = [(RR.uniform(-200, W + 200), RR.uniform(0, 1), RR.uniform(0.7, 1.3)) for _ in range(140)]
def rain(im, T, slant=0.25, speed=1.0, dens=1.0, length=80, umb=None):
    """glowing molten drops; umb=(cx, top_y, r) stops drops that hit the canopy -> returns hit points"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); hits = []
    n = int(len(DROPS) * dens)
    for i, (x0, ph, sp) in enumerate(DROPS[:n]):
        q = (ph + T * 0.9 * sp * speed) % 1.0; y = -200 + q * (H + 400); x = x0 + slant * y
        if umb is not None:
            cx, ty, r = umb
            if abs(x - cx) < r * 0.98:
                yy_top = ty + (r * 0.55) * (1 - math.sqrt(max(0, 1 - ((x - cx) / r) ** 2)))
                if y > yy_top:
                    if y < yy_top + 140: hits.append((x, yy_top))
                    continue
        L = length * sp; d.line([(x - slant * L, y - L), (x, y)], fill=ORANGE + (230,), width=7); d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=HOTY + (255,))
    g = lay.filter(ImageFilter.GaussianBlur(9)); im.alpha_composite(g); im.alpha_composite(lay)
    return hits
def sparks(im, pts, T, n=5):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for j, (x, y) in enumerate(pts[:30]):
        for k in range(n):
            a = -math.pi / 2 + (k - n / 2) * 0.5 + math.sin(j * 3.1 + k); L = 10 + 12 * ((j * 7 + k * 3) % 5) / 5
            px_, py_ = x + math.cos(a) * L, y + math.sin(a) * L; d.ellipse([px_ - 4, py_ - 4, px_ + 4, py_ + 4], fill=(255, 230, 150, 230))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3))); im.alpha_composite(lay)
def embers(im, T, n=40, seed=3, up=1.0, col=(255, 170, 70)):
    d = ImageDraw.Draw(im); rr = np.random.default_rng(seed)
    for i in range(n):
        x = rr.uniform(0, W); q = (rr.uniform() + T * rr.uniform(0.1, 0.3) * up) % 1; y = H - q * H; s = rr.uniform(2, 6)
        d.ellipse([x + 20 * math.sin(T + i) - s, y - s, x + 20 * math.sin(T + i) + s, y + s], fill=col + (int(200 * (1 - q)),))

# ---------------- astronaut + umbrella ----------------
def astro(T, x=540, fy=1800, s=1.35, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, col=SUIT, look=(0.2, -0.2), mouth="smile"); r.__dict__.update(kw); r.blink = blink(T, 1.3); return r
def head_of(r): return r.P(r.tilt * 10, 640)
def helmet(c0, r, glare=(255, 160, 80)):
    c = Cv(); _helmet(c, r, glare); c0.im.alpha_composite(c.im)
def _helmet(c, r, glare):
    hx, hy = head_of(r); s = r.s; R = 112 * s
    c.circ(hx, hy, R, (200, 225, 255, 50)); c.arc([hx - R, hy - R, hx + R, hy + R], 0, 360, (240, 244, 250), 9 * s)
    c.arc([hx - R * 0.75, hy - R * 0.75, hx + R * 0.75, hy + R * 0.75], 200, 250, glare + (220,), 8 * s)
    c.rect(hx - 70 * s, hy + R - 18 * s, hx + 70 * s, hy + R + 8 * s, (180, 184, 196), 8 * s)
def umbrella(c, r, melt=0.0, col=(40, 40, 52)):
    """held in the front hand above the head. Returns (cx, top_y, radius) of canopy."""
    hx, hy = r.hand_pos; s = r.s; hdx, hdy = head_of(r)
    top = hdy - 190 * s; R = 250 * s * (1 - 0.15 * melt)
    c.line([(hx, hy + 10 * s), (hx, top)], (60, 60, 70), 10 * s); c.arc([hx - 34 * s, hy, hx + 6 * s, hy + 50 * s], 0, 180, (60, 60, 70), 10 * s)
    cx = hx
    if melt < 0.98:
        k = 1 - melt
        pts = [(cx - R, top + R * 0.5)]
        for i in range(25):
            a = math.pi - i / 24 * math.pi; pts.append((cx + math.cos(a) * R, top + R * 0.5 - math.sin(a) * R * 0.5 * k - (0 if k > 0.5 else 0)))
        pts.append((cx + R, top + R * 0.5))
        # scalloped bottom with drips
        for i in range(8, -1, -1):
            xx = cx - R + i * R / 4; drip = melt * (60 + 50 * math.sin(i * 2.3)) * s
            pts.append((xx, top + R * 0.5 + drip * 0.4))
        c.poly(pts, mix(col, (255, 120, 40), melt * 0.8))
        if melt > 0.05:
            for i in (0, 8):
                xx = cx - R + i * R / 4; L = melt * (60 + 50 * math.sin(i * 2.3)) * s
                c.circ(xx, top + R * 0.5 + L + 20 * s, 10 * s * min(1, melt * 2), (255, 170, 60))
    for i in range(5):
        a = math.pi - i / 4 * math.pi; c.line([(cx, top - R * 0.02), (cx + math.cos(a) * R, top + R * 0.5 - math.sin(a) * R * 0.5 * (1 - melt))], (90, 90, 100), 5 * s)
    return (cx, top - R * 0.05, R)
def falling_pose(r, T, panic=0.0):
    r.footR = (34 + 10 * math.sin(T * 3), 30); r.footL = (-34, 10 + 10 * math.sin(T * 3 + 1)); r.kneeR = 0.3; r.kneeL = -0.3
    if panic:
        r.handR = (110 + 20 * math.sin(T * 9), -150); r.handL = (-110, -150 + 20 * math.sin(T * 9 + 1)); r.mouth = "open"; r.mouth_k = 1.5; r.brow = 1.0; r.look = (0, 0.8)
def hero_umb(T, x=470, fy=1760, s=1.35, melt=0.0, **kw):
    """astronaut holding umbrella; returns canvas and canopy"""
    c = Cv(); r = astro(T, x, fy, s, handR=(62, 70), **kw); falling_pose(r, T)
    r.handR = (62, 70); r.draw(c); helmet(c, r); umb = umbrella(c, r, melt); return c, r, umb

# ---------------- shots ----------------
LOOPL = END - w(100) + 0.05
def hook_scene(Tm, label_t):
    im = night_sky(Tm); near_clouds(im, Tm, alpha=0.9)
    c, r, umb = hero_umb(Tm, fy=1780, mouth="smile", look=(0.3, -0.6))
    hits = rain(im, Tm, umb=umb); im.alpha_composite(c.out()); sparks(im, hits, Tm)
    embers(im, Tm)
    o = zoom(im, 1.12, 540, 1150)
    kinetic(o, "THIS RAIN IS MELTED IRON", label_t, 230, 66, red=("IRON",))
    return finish(o, Tm, bloom=0.6, vig=1.0)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(100) - 0.05))

def jupiter(im, x, y, r, T):
    r = int(r); yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32); dd = np.sqrt(xx ** 2 + yy ** 2) / r; ins = dd <= 1
    lat = yy / r; band = 0.5 + 0.5 * np.sin(lat * 18 + 0.6 * np.sin(xx / r * 4 + T))
    sh = np.clip(0.25 + 0.9 * (-xx * 0.6 - yy * 0.4) / r + 0.5, 0.15, 1)
    R = (210 - 40 * band) * sh; G = (180 - 50 * band) * sh; B = (140 - 50 * band) * sh
    spr = Image.fromarray(np.stack([R, G, B], -1).clip(0, 255).astype(np.uint8)).convert("RGBA"); spr.putalpha(Image.fromarray((ins * 255).astype(np.uint8)))
    im.alpha_composite(spr, (int(x - r), int(y - r)))
def s_scale(t, d, T):
    im = space3(T, t * 12, 0); tj = w(16) - 0.1; te = w(18)
    k = popk(T, tj, 0.6, 1.2)
    px = lerp(540, 750, ease(clamp((T - tj) / 0.6))) if T > tj else 540
    pr = lerp(470, 300, ease(clamp((T - tj) / 0.6))) if T > tj else 470
    hotplanet(im, px, 1080, pr, T, lit=(-0.6, -0.4))
    dd = ImageDraw.Draw(im)
    if k:
        jr = pr / 1.83; jupiter(im, 210, 1080 + pr - jr, jr * min(1, k), T)
        if k > 0.7: dd.text((210, 1080 + pr + 70), "JUPITER", font=F(46, True), fill=WHITE, anchor="mm")
        dd.text((px, 1080 + pr + 70), "WASP-76b", font=F(46, True), fill=(255, 190, 120), anchor="mm")
    ke = popk(T, te + 0.3)
    if ke:
        er = pr / 1.83 / 11.2; planet3(im, 412, 1080 + pr - er, max(3, er * min(1, ke)), T)
        if ke > 0.7: dd.text((412, 1080 + pr + 70), "EARTH", font=F(36, True), fill=(160, 210, 255), anchor="mm")
    o = zoom(im, 1.0 + 0.01 * t, 540, 1080)
    if T < w(13): kinetic(o, "WELCOME TO WASP-76b", T - (w(7) - 0.1), 230, 66, red=("WASP-76b",))
    else: kinetic(o, "ALMOST 2× JUPITER", T - w(13), 230, 76, red=("2×",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def s_lock(t, d, T):
    im = space3(T, 60, 0); sun3(im, -60, 1000, 300, T)
    hotplanet(im, 760, 1000, 300, T, lit=(-1, 0))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    ang = T * 1.2
    dl.arc([380, 620, 1140, 1380], math.degrees(ang) % 360, math.degrees(ang) % 360 + 70, fill=(255, 255, 255, 180), width=10)
    im.alpha_composite(lay)
    dd = ImageDraw.Draw(im)
    if T > w(23): dd.text((610, 1380), "DAY", font=F(60, True), fill=(255, 220, 160), anchor="mm"); dd.text((910, 1380), "NIGHT", font=F(60, True), fill=(170, 180, 230), anchor="mm")
    o = zoom(im, keyed(t, [(0, 1.0), (d, 1.06)]), 600, 1000)
    kinetic(o, "ONE SIDE ALWAYS FACES ITS STAR", T - (w(21) - 0.1), 230, 50, red=("ALWAYS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.55, vig=0.8)
def s_heat(t, d, T):
    im = vgrad((60, 16, 10), (20, 6, 10)); embers(im, T, 60, 5)
    c = Cv(); items = [("OVEN", 250, (255, 200, 120)), ("LAVA", 1200, (255, 130, 50)), ("WASP-76b", 2400, (255, 70, 40))]
    for i, (lab, temp, col) in enumerate(items):
        k = popk(T, w(29) + i * 0.35, 0.5, 1.2); x = 230 + i * 310; hgt = temp / 2400 * 1000 * min(1, k)
        if k: c.rect(x - 105, 1620 - hgt, x + 105, 1620, col, 26)
    im.alpha_composite(c.out()); dd = ImageDraw.Draw(im)
    for i, (lab, temp, col) in enumerate(items):
        k = popk(T, w(29) + i * 0.35, 0.5, 1.2); x = 230 + i * 310
        if k > 0.6: dd.text((x, 1690), lab, font=F(46, True), fill=WHITE, anchor="mm"); dd.text((x, 1620 - temp / 2400 * 1000 - 55), f"{temp:,}°C", font=F(52, True), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(30, 8, 8))
    if T > w(29) + 1.0: glow(im, 850, 640, 600, (255, 90, 40), int(60 + 40 * math.sin(T * 8)))
    o = zoom(im, 1.0, 540, 1100, shake=4 if T > w(29) + 1.0 else 0, T=T)
    kinetic(o, "2,400°C", T - (w(28) - 0.1), 230, 110, red=("2,400°C",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.6, vig=1.0)
def s_pan(t, d, T):
    im = vgrad((255, 190, 110), (230, 90, 40)); glow(im, 980, 300, 1200, (255, 250, 220), 220)
    embers(im, T, 50, 8, col=(255, 240, 200))
    heat = clamp(t / 0.9); gone = clamp((t - 1.2) / 1.0)
    c = Cv(); r = astro(T, 330, 1840, 1.35, handR=(150, 60), look=(1, 0.5), mouth="open" if gone > 0.2 else "flat", brow=0.8 if gone > 0.2 else 0.0)
    falling_pose(r, T); r.handR = (150, 60); r.draw(c); helmet(c, r, glare=(255, 250, 220))
    hx, hy = r.hand_pos; s = r.s
    c.line([(hx, hy), (hx + 90 * s, hy - 10 * s)], (40, 40, 46), 18 * s)
    pr = 100 * s * (1 - 0.85 * gone); pc = mix(mix((60, 60, 66), (255, 120, 40), heat), (255, 240, 200), clamp(heat * 2 - 1))
    if pr > 4:
        pcx = hx + 90 * s + 100 * s; c.ell(pcx - pr - 8 * s, hy - 10 * s - pr * 0.45 - 8 * s, pcx + pr + 8 * s, hy - 10 * s + pr * 0.45 + 8 * s, shade(pc, 0.7)); c.ell(pcx - pr, hy - 10 * s - pr * 0.45, pcx + pr, hy - 10 * s + pr * 0.45, pc)
    im.alpha_composite(c.out())
    if gone > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); bx, by = hx + 190 * s, hy - 20 * s
        for k in range(14):
            q = ((t * 0.8 + k / 14) % 1); x = bx + 80 * math.sin(k * 1.7 + q * 4) * q; y = by - q * 700
            rr_ = 20 + 50 * q; dl.ellipse([x - rr_, y - rr_, x + rr_, y + rr_], fill=(255, 230, 190, int(170 * (1 - q) * gone)))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    o = zoom(im, keyed(t, [(0, 1.0), (d, 1.1)]), 600, 1200, shake=5 * heat, T=T)
    if gone < 0.2: kinetic(o, "THE DAY SIDE", T - (w(34) - 0.1), 230, 80, red=("DAY",))
    else: kinetic(o, "IRON BOILS INTO GAS", T - (w(34) - 0.1 + 1.2), 230, 66, red=("GAS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.7, vig=0.9)
def s_wind(t, d, T):
    im = Image.new("RGBA", (W, H)); split = 540 + 40 * math.sin(T)
    im.paste(vgrad((255, 170, 90), (220, 80, 40)).crop((0, 0, W, H)), (0, 0))
    night = vgrad((40, 14, 40), (90, 26, 30)); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([split, 0, W, H], fill=255); im.paste(night, (0, 0), m.filter(ImageFilter.GaussianBlur(60)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = np.random.default_rng(12)
    for i in range(46):
        y = rr.uniform(300, 1900); sp = rr.uniform(1.6, 3.0); q = (rr.uniform() + T * sp * 0.6) % 1; x = -300 + q * (W + 600); L = rr.uniform(160, 380)
        col = (255, 230, 170) if x < split else (255, 140, 60)
        dl.line([(x - L, y + 10 * math.sin(x / 200)), (x, y)], fill=col + (200,), width=int(rr.uniform(5, 12)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(8))); im.alpha_composite(lay)
    c = Cv(); r = astro(T, 520 + 40 * math.sin(T * 7), 1760, 1.3, lean=-0.35, tilt=-0.6, look=(-1, 0), mouth="open", brow=1.0,
                        handR=(160 + 30 * math.sin(T * 11), -120), handL=(-160, -60 + 30 * math.sin(T * 9)))
    falling_pose(r, T); r.handR = (160 + 30 * math.sin(T * 11), -120); r.handL = (-160, -60 + 30 * math.sin(T * 9)); r.draw(c); helmet(c, r)
    im.alpha_composite(c.out())
    dd = ImageDraw.Draw(im)
    for x_, tx_ in ((250, "DAY SIDE"), (830, "NIGHT SIDE")): dd.rounded_rectangle([x_ - 170, 1800, x_ + 170, 1880], radius=40, fill=NAVY); dd.text((x_, 1840), tx_, font=F(46, True), fill=WHITE, anchor="mm")
    o = zoom(im, 1.06, 540, 1150, shake=10, T=T)
    if T < w(49): kinetic(o, "11,000 MPH WINDS", T - (w(41) - 0.1), 230, 76, red=("11,000",))
    else: kinetic(o, "BLAST IT TO THE DARK SIDE", T - w(49), 230, 56, red=("DARK",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.5, vig=1.0)
def s_form(t, d, T):
    im = night_sky(T, 0.4); near_clouds(im, T, 0.4, alpha=0.7)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = np.random.default_rng(21); cool = clamp((T - w(61)) / 1.2) if T > w(61) else 0
    for i in range(30):   # vapour streaks slowing and cooling into drops
        y = rr.uniform(300, 900); q = (rr.uniform() + T * 0.25) % 1; x = -200 + q * (W + 400); L = 200 * (1 - cool) + 10
        dl.line([(x - L, y), (x, y)], fill=(255, 200, 120, int(200 * (1 - cool * 0.7))), width=8)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6))); im.alpha_composite(lay)
    if T > w(63) - 0.2: rain(im, T, slant=0.15, dens=clamp((T - w(63) + 0.2) / 0.8), length=90)
    o = zoom(im, keyed(t, [(0, 1.0), (d, 1.1)]), 540, 1000)
    if T < w(61): kinetic(o, "IT REACHES THE DARK SIDE", T - (w(57) - 0.1), 230, 58, red=("DARK",))
    else: kinetic(o, "COOLS... AND FALLS", T - w(61), 230, 76, red=("FALLS",))
    if T > w(58): ImageDraw.Draw(o).text((540, 330), "(scientists think)", font=F(40, True), fill=(230, 210, 220), anchor="mm")
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.6, vig=1.0)
def s_cover(t, d, T):
    im = night_sky(T); near_clouds(im, T, alpha=0.9)
    c, r, umb = hero_umb(T, fy=1800, s=1.35, melt=0.25 * clamp(t / d), mouth="frown", brow=0.8, look=(0.2, -0.8))
    hits = rain(im, T, dens=1.3, umb=umb); im.alpha_composite(c.out()); sparks(im, hits, T)
    # smoke off canopy
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(8):
        q = ((T * 0.7 + k / 8) % 1); x = umb[0] - umb[2] * 0.6 + k * umb[2] * 0.17 + 30 * math.sin(q * 6 + k); y = umb[1] - q * 300
        dl.ellipse([x - 30 - 40 * q, y - 30 - 40 * q, x + 30 + 40 * q, y + 30 + 40 * q], fill=(120, 110, 115, int(140 * (1 - q))))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    o = zoom(im, 1.18, 540, 1150, shake=4, T=T)
    kinetic(o, "NOWHERE TO TAKE COVER", T - (w(66) - 0.1), 230, 64, red=("COVER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.6, vig=1.0)
def s_nogrnd(t, d, T):
    tilt = ease(clamp(t / 0.8)); im = NIGHT_BG.copy()
    glow(im, 540, 1500, 1500, (255, 110, 40), 150)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(9):   # tunnel of cloud rings rushing up past you
        q = ((k / 9) + T * 0.35) % 1; sc = 0.15 + q ** 2 * 2.2; cy = 1400 - 500 * q ** 2 * tilt
        rx, ry = 700 * sc, 260 * sc; a = int(230 * min(1, q * 3) * (1 - max(0, q - 0.8) * 5))
        dl.ellipse([540 - rx, cy - ry, 540 + rx, cy + ry], outline=(240, 110, 40, a), width=int(30 * sc + 4))
        dl.ellipse([540 - rx * 0.92, cy - ry * 0.8, 540 + rx * 0.92, cy + ry * 0.8], outline=(70, 20, 24, a), width=int(50 * sc + 4))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))
    glow(im, 540, 1450, 300, (255, 200, 120), 160)
    rain(im, T, slant=0.0, speed=-0.6, dens=0.6, length=60)
    c = Cv(); r = astro(T, 540, 1000, 0.9); falling_pose(r, T, panic=1.0); r.draw(c); helmet(c, r); im.alpha_composite(c.out())
    o = zoom(im, keyed(t, [(0, 1.15), (d, 1.0)]), 540, 900, shake=6, T=T)
    if T < w(75): kinetic(o, "THERE'S NO GROUND", T - (w(71) - 0.1), 230, 76, red=("NO",))
    elif T < w(79): kinetic(o, "IT'S A GAS GIANT", T - w(75), 230, 80, red=("GAS",))
    else: kinetic(o, "YOU'D JUST KEEP FALLING", T - w(79), 230, 62, red=("FALLING",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.6, vig=1.1)
def s_end(t, d, T):
    im = night_sky(T); near_clouds(im, T, alpha=0.9)
    melt = clamp((T - w(96)) / (w(99) - w(96))) if T > w(96) else 0.25
    c, r, umb = hero_umb(T, fy=1780, s=1.4, melt=melt, mouth="flat" if melt > 0.9 else "smile", look=(0, 0) if melt > 0.9 else (0.3, -0.7))
    hits = rain(im, T, umb=umb if melt < 0.9 else None); im.alpha_composite(c.out())
    if melt < 0.9: sparks(im, hits, T)
    o = zoom(im, keyed(t, [(0, 1.05), (d, 1.2)]), 540, 1150)
    if T < w(95): kinetic(o, "BRING AN UMBRELLA", T - (w(87) - 0.1), 230, 72, red=("UMBRELLA",))
    else: kinetic(o, "A REALLY STRONG ONE", T - w(95), 230, 70, red=("STRONG",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.6, vig=1.0)

SH = [(0, s_hook), (w(7) - .1, s_scale), (w(21) - .1, s_lock), (w(28) - .1, s_heat), (w(34) - .1, s_pan), (w(41) - .1, s_wind),
      (w(57) - .1, s_form), (w(66) - .1, s_cover), (w(71) - .1, s_nogrnd), (w(87) - .1, s_end), (w(100) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/ir_{T:05.2f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(13), w(16), w(23), w(29), w(29) + 0.35, w(29) + 0.7, w(49), w(61), w(75), w(79), w(95)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(18) + 0.3]: place(fx, t_, ding(1320, 1.0, 0.45), 0.7)
    for t_ in [w(71), w(97)]: place(fx, t_, thud(), 0.6)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v21/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
