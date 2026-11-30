"""Style 3.1: Why you hiccup (inner tadpole). Usage: python3 hic3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import inset, thud
OUT = "/home/claude/v3/hic3"
WD = json.load(open("/home/claude/v16/words.json"))
def w(i): return WD[i][1]
blink = M.blink; stamp = M.stamp
def pulse(T, t0, rate=9.0): return math.exp(-(T - t0) * rate) if T >= t0 else 0.0
def hic_text(im, x, y, T, t0, size=110):
    if T < t0 or T > t0 + 0.9: return
    k = back((T - t0) / 0.25, 1.8); a = int(255 * (1 - clamp((T - t0 - 0.6) / 0.3)))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((x, y - 40 * clamp((T - t0) / 0.9)), "HIC!", font=F(int(size * max(0.05, k)), True), fill=RED + (a,), anchor="mm", stroke_width=8, stroke_fill=(12, 12, 22, a))
    im.alpha_composite(lay.rotate(-8, center=(x, y)))
def navy():
    yy, xx = np.mgrid[0:H, 0:W]; g = np.clip(1 - np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 1000) / 1300) ** 2), 0, 1)
    return Image.fromarray(np.stack([14 + 30 * g, 20 + 40 * g, 50 + 70 * g], -1).astype(np.uint8)).convert("RGBA")
NAVY = navy()

# ---------------- classroom ----------------
def build_class():
    im = M.grad((214, 226, 206), (196, 210, 190)) if hasattr(M, "grad") else None
    a = np.linspace(0, 1, H)[:, None]; arr = (np.array([214, 226, 206]) * (1 - a) + np.array([196, 210, 190]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    c = Cv(); c.rect(60, 300, 1020, 900, (120, 84, 56), 16); c.rect(80, 320, 1000, 880, (46, 84, 64), 10)
    d = c.d
    for k in range(3): c.line([(160 + k * 40, 700 + k * 50), (420 + k * 90, 680 + k * 60), (560 + k * 60, 720 + k * 40)], (200, 220, 205), 8)
    c.circ(800, 760, 60, (46, 84, 64)); c.arc([740, 700, 860, 820], 0, 360, (200, 220, 205), 8)
    c.circ(880, 200, 70, (250, 250, 245)); c.circ(880, 200, 60, (240, 240, 236)); c.line([(880, 200), (880, 155)], INK, 8); c.line([(880, 200), (912, 214)], INK, 8)
    c.rect(0, 1300, W, H, (176, 130, 90))
    for y in range(1300, H, 60): c.line([(0, y), (W, y)], (160, 116, 80), 4)
    im.alpha_composite(c.out()); return im
CLASS = build_class()
DESK = (150, 108, 70)
def desk(c, x, y, wd=420, front=200):
    c.rect(x - wd / 2, y, x + wd / 2, y + 34, DESK, 10); c.rect(x - wd / 2 + 20, y + 34, x + wd / 2 - 20, y + front, shade(DESK, 0.85), 8)
def pupil(x, fy, s, T, kw, look=(0.3, 0.3), hicT=None):
    r = Rig(x=x, fy=fy, s=s, face=1, bob=-200 * s, footR=(30, 200), footL=(-30, 200), handR=(40, 210), handL=(40, 210), mouth="smile", look=look)
    r.__dict__.update(kw); r.blink = blink(T, x / 400)
    if hicT is not None:
        k = max(pulse(T, t) for t in hicT)
        r.bob += 50 * k; r.squash = 1 + 0.08 * k
        if k > 0.25: r.mouth = "open"; r.brow = 0.9; r.look = (0, -0.3)
    return r
MATES = [(250, 1280, 0.85, dict(col=((220, 90, 80), (190, 70, 60)), hair="puff", hair_col=(60, 40, 30))), (830, 1280, 0.85, dict(col=((80, 160, 110), (60, 130, 90)), hair="cap"))]
def classroom(T, hicT, stare=0.0, grin=False, tad=0.0):
    out = CLASS.copy(); c = Cv()
    for x, fy, s, kw in MATES:
        r = pupil(x, fy, s, T, kw, look=lerp_t((0.2, -0.4), (1 if x < 540 else -1, 0.8), stare)); r.draw(c); desk(c, x, fy - 200 * s - 10, 300, 150)
    t = Rig(x=120, fy=1500, s=1.0, face=1, outfit="cardigan", col=((130, 90, 160), (104, 70, 130)), hair="bun", glasses=True, look=lerp_t((-1, 0), (1, 0.6), stare), mouth="open" if stare > 0.5 else "flat"); t.blink = blink(T, 2); t.draw(c)
    me = pupil(540, 1700, 1.2, T, dict(mouth="grin" if grin else "smile"), hicT=hicT); me.draw(c); desk(c, 540, 1700 - 240 - 10, 520, 260)
    out.alpha_composite(c.out()); return out, me
def lerp_t(a, b, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))

# ---------------- creatures ----------------
def tadpole(c, x, y, s, T, gulp=0.0, shut=0.0, face=1):
    for k in range(14):
        q = k / 13; tx = x - face * (60 + 220 * q) * s; ty = y + math.sin(T * 9 - q * 5) * 30 * q * s
        c.circ(tx, ty, (34 - 26 * q) * s, (60, 72, 48))
    c.ell(x - 80 * s, y - 64 * s, x + 80 * s, y + 64 * s, (52, 64, 42))
    c.circ(x + face * 36 * s, y - 22 * s, 16 * s, WHITE); c.circ(x + face * 40 * s, y - 22 * s, 8 * s, INK)
    for k in range(3): c.line([(x - face * (10 + k * 18) * s, y + 10 * s), (x - face * (16 + k * 18) * s, y + 44 * s)], (110, 140, 90), 6 * s)
    mx, my = x + face * 74 * s, y + 18 * s; o = 22 * s * (1 - shut) * (0.3 + 0.7 * gulp)
    c.ell(mx - 14 * s, my - o, mx + 14 * s, my + o, (20, 20, 20))
def baby(c, x, y, s, T, jolt=0.0):
    c.circ(x, y, 300 * s, (250, 196, 200)); c.circ(x, y, 280 * s, (252, 214, 216))
    by = y - 30 * jolt * s
    c.ell(x - 110 * s, by - 10 * s, x + 90 * s, by + 170 * s, (238, 178, 160)); c.circ(x + 30 * s, by - 80 * s, 100 * s, (240, 186, 168))
    c.line([(x + 50 * s, by - 90 * s), (x + 80 * s, by - 86 * s)], (120, 80, 70), 6 * s); c.line([(x - 70 * s, by + 120 * s), (x + 10 * s, by + 150 * s)], (220, 160, 140), 30 * s)
    c.circ(x + 50 * s, by - 30 * s, 14 * s, (230, 150, 140))
def fish(c, x, y, s):
    c.ell(x - 110 * s, y - 60 * s, x + 110 * s, y + 60 * s, (90, 150, 210)); c.poly([(x - 100 * s, y), (x - 180 * s, y - 60 * s), (x - 180 * s, y + 60 * s)], (70, 130, 190)); c.circ(x + 60 * s, y - 14 * s, 12 * s, INK)
def frog(c, x, y, s):
    c.ell(x - 110 * s, y - 70 * s, x + 110 * s, y + 70 * s, (90, 170, 80))
    for dx in (-50, 50): c.circ(x + dx * s, y - 70 * s, 34 * s, (90, 170, 80)); c.circ(x + dx * s, y - 72 * s, 16 * s, WHITE); c.circ(x + dx * s, y - 72 * s, 8 * s, INK)
    for sg in (-1, 1): c.line([(x + sg * 80 * s, y + 40 * s), (x + sg * 150 * s, y + 80 * s), (x + sg * 120 * s, y + 110 * s)], (70, 150, 60), 22 * s)
    c.arc([x - 50 * s, y - 20 * s, x + 50 * s, y + 30 * s], 20, 160, INK, 6 * s)
def build_pond():
    a = np.linspace(0, 1, H)[:, None]; arr = (np.array([80, 160, 140]) * (1 - a) + np.array([20, 60, 60]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(5): x = 100 + k * 220; d.polygon([(x, 0), (x + 80, 0), (x + 260, H), (x + 160, H)], fill=(220, 255, 230, 30))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(24))); c = Cv(); c.rect(0, 1700, W, H, (70, 60, 40))
    for x in range(40, W, 110):
        for k in range(3): c.line([(x + k * 20, 1720), (x + k * 20 + 30 * math.sin(k), 1720 - 260 - k * 60)], (50, 120, 60), 14)
    im.alpha_composite(c.out()); return im
POND = build_pond()

# ---------------- shots ----------------
def s_hook(t, d, T):
    tad = popk(T, w(12) - 0.1)
    out, me = classroom(T, [w(3)], grin=T > w(12))
    hic_text(out, 560, 975, T, w(3), 120)
    o = zoom(out, keyed(t, [(0, 1.15), (d, 1.25)]), 540, 1150, shake=10 * pulse(T, w(3), 6), T=T)
    def tp(im_, d_, x, y, r): cc = Cv(); tadpole(cc, x + r * 0.25, y, r / 300, T); im_.alpha_composite(cc.out())
    inset(o, 790, 640, 200, tad, tp, bg=(60, 140, 120))
    if T < w(4): kinetic(o, "EVERY HICCUP...", T + 0.3, 230, 80, red=("HICCUP...",))
    else: kinetic(o, "YOU'RE BREATHING LIKE A TADPOLE", T - w(4), 230, 46, red=("TADPOLE",))
    return finish(o, T)
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
def s_body(t, d, T):
    ty, tc, th = w(26), w(38), w(44)
    im = NAVY.copy(); c = Cv()
    r = Rig(x=540, fy=1820, s=1.5, face=1, mouth="open" if T > th - 0.1 and T < th + 0.4 else "flat", look=(0.2, 0.2), col=((60, 90, 150), (50, 76, 130)))
    r.blink = blink(T); k = pulse(T, ty, 4) if T < th else pulse(T, th, 8); r.squash = 1 + 0.05 * k; r.draw(c)
    im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    drop = 90 * ease((T - ty) / 0.25) * (1 - ease((T - ty - 3.0) / 0.6)) if T > ty else 0
    infl = drop / 90
    for sg in (-1, 1): dl.ellipse([540 + sg * 20 - (150 if sg < 0 else -20) - 10 * infl, 1050 - 20 * infl, 540 + sg * 20 + (20 if sg < 0 else 150) + 10 * infl, 1290 + drop * 0.6], fill=(240, 130, 150, 220))
    pts = [(540 + x, 1300 + drop - 60 * math.cos(x / 230 * math.pi / 2)) for x in range(-230, 231, 20)]
    dl.line(pts, fill=(255, 220, 90, 255), width=16)
    if T > w(29) and T < w(32):
        q = ((T - w(29)) * 1.5) % 1
        for k in range(3): yy = 860 + q * 140 + k * 40; dl.line([(560, yy - 30), (560, yy)], fill=(160, 220, 255, 230), width=10); dl.polygon([(546, yy), (574, yy), (560, yy + 22)], fill=(160, 220, 255, 230))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2))); im.alpha_composite(lay)
    o = zoom(im, keyed(T, [(w(17), 1.0), (ty, 1.05)]), 540, 1150, shake=14 * pulse(T, th, 6), T=T)
    def cords(im_, d_, x, y, rr):
        sh = ease((T - w(40)) / 0.15) if T > w(40) else 0.0; op = 0.7 * (1 - sh)
        d2 = ImageDraw.Draw(im_); d2.ellipse([x - rr * 0.7, y - rr * 0.8, x + rr * 0.7, y + rr * 0.8], fill=(200, 110, 120))
        for sg in (-1, 1): d2.line([(x, y - rr * 0.6), (x + sg * rr * 0.5 * op + sg * 6, y + rr * 0.55)], fill=(250, 240, 230), width=int(rr * 0.12))
        d2.text((x, y + rr * 0.82), "VOCAL CORDS", font=F(int(rr * 0.13), True), fill=WHITE, anchor="mm")
    inset(o, 790, 560, 200, popk(T, tc - 0.2), cords, bg=(60, 20, 30))
    hic_text(o, 300, 620, T, th, 150)
    if T < ty: kinetic(o, "YOUR DIAPHRAGM", T - w(17), 230, 76, red=("DIAPHRAGM",))
    elif T < tc: kinetic(o, "IT YANKS DOWN", T - ty, 230, 80, red=("DOWN",))
    else: kinetic(o, "THEN THEY SLAM SHUT", T - tc, 230, 70, red=("SLAM", "SHUT"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.8)
def s_womb(t, d, T):
    im = NAVY.copy(); c = Cv(); j = max(pulse(T, w(50), 7), pulse(T, w(50) + 1.4, 7)); baby(c, 540, 1050, 1.3, T, j); im.alpha_composite(c.out())
    hic_text(im, 780, 640, T, w(50), 90); hic_text(im, 300, 700, T, w(50) + 1.4, 80)
    if T > w(57):
        d_ = ImageDraw.Draw(im)
        for k, (x, y) in enumerate(((180, 620), (900, 820), (220, 1500), (880, 1480))):
            kk = popk(T, w(57) + k * 0.15);
            if kk: d_.text((x, y), "?", font=F(int(140 * min(1.05, kk)), True), fill=WHITE + (230,), anchor="mm", stroke_width=6, stroke_fill=(12, 12, 22))
    o = zoom(im, 1.0 + 0.03 * t, 540, 1050)
    if T < w(54): kinetic(o, "EVEN BEFORE YOU'RE BORN", T - w(48), 230, 58, red=("BORN",))
    else: kinetic(o, "NOBODY KNOWS WHY", T - w(54), 230, 76, red=("WHY",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)
def s_tad(t, d, T):
    tg, ts, tm = w(75), w(78), w(89)
    if T < tm:
        out = POND.copy(); c = Cv(); gulp = ease((T - tg) / 0.4) if T > tg else 0; shut = ease((T - ts) / 0.12) if T > ts else 0
        j = pulse(T, ts, 7); tadpole(c, 600, 1050 - 40 * j, 2.2, T, gulp=gulp, shut=shut); out.alpha_composite(c.out())
        d_ = ImageDraw.Draw(out)
        if tg < T < ts:
            for k in range(10): q = ((T - tg) * 1.4 + k / 10) % 1; px = lerp(1060, 780, q); py = 1090 + 30 * math.sin(k * 2); d_.ellipse([px - 10, py - 10, px + 10, py + 10], fill=(200, 240, 255, 220))
        rr = np.random.default_rng(1)
        for k in range(16): q = ((T * 0.25 + rr.uniform()) % 1); bx = rr.uniform(60, 1020); d_.ellipse([bx - 9, 1700 - q * 1700 - 9, bx + 9, 1700 - q * 1700 + 9], outline=(220, 255, 240, 200), width=3)
        if T > ts: hic_text(out, 860, 760, T, ts, 110)
        o = zoom(out, 1.0 + 0.03 * t, 600, 1050)
        if T < w(68): kinetic(o, "BUT ONE IDEA IS WILD", T - w(63), 230, 66, red=("WILD",))
        elif T < tg: kinetic(o, "TADPOLES BREATHE WITH GILLS", T - w(68), 230, 50, red=("GILLS",))
        elif T < ts: kinetic(o, "THEY GULP WATER...", T - tg, 230, 70, red=("GULP",))
        else: kinetic(o, "...AND SNAP SHUT", T - ts, 230, 74, red=("SNAP",))
        if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
        return finish(o, T, bloom=0.4)
    # split: tadpole + you doing the same jolt
    top = POND.copy().crop((0, 520, W, 1480)); c = Cv(W, 960); hits = [tm + 0.2, tm + 1.0]
    j = max(pulse(T, h_, 7) for h_ in hits); tadpole(c, 560, 480 - 40 * j, 1.6, T, gulp=0.5, shut=1.0 if j > 0.3 else 0.0); top.alpha_composite(c.out())
    bot, me = classroom(T, hits); bot = bot.crop((0, 900, W, 1860))
    im = Image.new("RGBA", (W, H)); im.paste(top, (0, 0)); im.paste(bot, (0, 960)); ImageDraw.Draw(im).rectangle([0, 952, W, 968], fill=WHITE)
    for h_ in hits: hic_text(im, 860, 660, T, h_, 90); hic_text(im, 860, 1400, T, h_, 90)
    o = zoom(im, 1.0)
    kinetic(o, "THE EXACT SAME MOVE", T - tm, 230, 68, red=("SAME",))
    return finish(o, T)
def s_evo(t, d, T):
    im = NAVY.copy(); c = Cv(); items = [(w(98), "fish"), (w(102), "tad"), (w(104), "frog"), (w(107), "you")]
    for i, (tt, kind) in enumerate(items):
        k = popk(T, tt)
        if not k: continue
        y = 560 + i * 330; x = 380 if i % 2 == 0 else 700
        if kind == "fish": fish(c, x, y, 1.2 * min(1, k))
        if kind == "tad": tadpole(c, x, y, 0.9 * min(1, k), T)
        if kind == "frog": frog(c, x, y, 1.1 * min(1, k))
        if kind == "you": Rig(x=x, fy=y + 260, s=0.55 * min(1, k), face=1, mouth="grin", look=(0.3, 0.2)).draw(c)
        if i > 0 and k > 0.8: px = 380 if (i - 1) % 2 == 0 else 700; c.line([(px + (110 if px < x else -110), y - 230), (x + (-110 if px < x else 110), y - 110)], (200, 210, 230), 10)
    im.alpha_composite(c.out()); o = zoom(im, 1.0)
    kinetic(o, "A LEFTOVER FROM THE WATER", T - w(101), 230, 54, red=("WATER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)
def s_man(t, d, T):
    out = M.COUNTRY.copy(); c = Cv(); hits = [w(110) + 0.4 + k * 0.7 for k in range(6)]
    r = Rig(x=480, fy=1620, s=1.3, face=1, look=(0.3, 0.1), mouth="frown", **M.FARMER); r.blink = blink(T); k = max(pulse(T, h_) for h_ in hits); r.bob = 40 * k; r.squash = 1 + 0.06 * k
    if k > 0.3: r.mouth = "open"
    r.draw(c); out.alpha_composite(c.out())
    for h_ in hits: hic_text(out, 760, 760, T, h_, 90)
    o = zoom(out, 1.1, 540, 1150)
    yr = 1922 + int(68 * ease(clamp((T - w(113)) / 2.2))) if T > w(113) else 1922
    d_ = ImageDraw.Draw(o); d_.rounded_rectangle([700, 380, 1020, 500], radius=18, fill=(245, 245, 240)); d_.text((860, 440), str(yr), font=F(80, True), fill=RED, anchor="mm")
    if T > w(119): stamp(o, "68 YEARS", T - w(119), 540, 1500, size=110)
    kinetic(o, "ONE MAN GOT STUCK WITH THEM", T - w(110), 230, 50, red=("STUCK",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def s_end(t, d, T):
    th = w(126); stare = ease((T - th - 0.3) / 0.5) if T > th + 0.3 else 0
    out, me = classroom(T, [th], stare=stare, grin=T > w(136))
    hic_text(out, 560, 965, T, th, 140)
    o = zoom(out, keyed(T, [(w(122), 1.1), (th, 1.2), (d + w(122), 1.3)]), 540, 1150, shake=12 * pulse(T, th, 6), T=T)
    def tp(im_, d_, x, y, r): cc = Cv(); tadpole(cc, x + r * 0.25, y, r / 300, T); im_.alpha_composite(cc.out())
    inset(o, 790, 640, 200, popk(T, w(136)), tp, bg=(60, 140, 120))
    if T < th: kinetic(o, "A SILENT CLASSROOM...", T - w(122), 230, 66, red=("SILENT",))
    elif T < w(131): kinetic(o, "EVERYONE HEARD THAT", T - th - 0.3, 230, 66, red=("EVERYONE",))
    else: kinetic(o, "IT'S YOUR INNER TADPOLE", T - w(131), 230, 58, red=("TADPOLE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

SH = [(0, s_hook), (w(13) - .1, s_body), (w(48) - .1, s_womb), (w(63) - .1, s_tad), (w(96) - .1, s_evo), (w(110) - .1, s_man), (w(122) - .1, s_end)]
END = WD[-1][2] + 0.8
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/hc_{T:.1f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [0.0, w(4), w(17), w(26), w(38), w(48), w(54), w(63), w(68), w(75), w(78), w(89), w(101), w(110), w(122), w(131)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(12), w(119), w(136)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    for t_ in [w(44), w(126)]: place(fx, t_, thud(), 0.7)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v16/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
