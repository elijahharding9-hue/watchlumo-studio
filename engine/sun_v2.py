"""Sun Never Set v2: ~35 shots, characters animated every frame, quieter sound."""
import numpy as np, math, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import sun_full as f, sun_demo as sd
from sun_full import W, H, FPS, K, WORDS, SKIN, at, person, shadow_at, BOLD, SEMI
REAL_PERSON, REAL_SHADOW = f.person, f.shadow_at
def nop(*a, **k): pass
def build(fn, keep):
    if not keep: f.person = nop; f.shadow_at = nop; sd_sam = sd.sam
    try: return fn()
    finally: f.person = REAL_PERSON; f.shadow_at = REAL_SHADOW
def closeup_bg(cols):
    w, h = W * K, H * K; return f.img(f.grad(w, h, cols) + f.noise(w, h, 4, 3))
BASES = {
    "street": (lambda: f.street(True), True), "streetE": (lambda: f.street(False), True), "bed3": (lambda: f.bedroom("3:00"), True), "bed4": (lambda: f.bedroom("4:12", face="tired"), True),
    "phone": (f.phone_pov, True), "party": (f.party, False), "warm": (lambda: closeup_bg([(0, (250, 200, 150)), (1, (235, 160, 120))]), True),
    "dusk": (lambda: closeup_bg([(0, (60, 50, 80)), (1, (30, 26, 44))]), True), "shop": (f.shop, False), "heat": (f.heat, False), "river": (f.riverbed, True),
    "crops": (f.crops, False), "lab": (f.lab, False), "globe": (f.globe, True), "migr": (f.migration, False), "porch": (f.porch, False),
    "eve": (lambda: closeup_bg([(0, (80, 70, 120)), (0.5, (230, 140, 100)), (1, (255, 200, 140))]), True),
}
CACHE = {}
def base(k):
    if k not in CACHE: CACHE[k] = build(*BASES[k])
    return CACHE[k]
B = lambda t: 3 * math.sin(t * 1.8)   # breathing bob
def blink(t, off=0): return ((t + off) % 3.3) < 0.13
# ------------------------------------------------ actors: draw(d, layer, t) in design units (TX already set)
def a_party(d, im, t):
    for (cx, fy, s, top, skin, pose, kid, ph) in ((250, 1600, 0.9, (200, 70, 70), SKIN[1], "wave", False, 0), (560, 1660, 0.95, (30, 110, 120), SKIN[0], "stand", False, 1), (980, 1620, 0.9, (120, 90, 170), SKIN[1], "hold", False, 2)):
        shadow_at(im, cx, fy, s); person(d, cx, fy + B(t + ph), s, top=top, skin=skin, pose=pose, face="blink" if blink(t, ph) else "happy", kid=kid, phase=t)
    for k, (top, sk) in enumerate((((240, 190, 60), SKIN[2]), ((90, 160, 90), SKIN[3]))):   # kids running across
        x = -100 + ((t * 260 + k * 420) % 1300); fy = 1560 + k * 40
        shadow_at(im, x, fy, 0.6); person(d, x, fy - abs(math.sin(t * 9 + k)) * 14, 0.6, top=top, skin=sk, pose="walk", face="happy", kid=True, phase=t * 9 + k)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)   # bbq smoke rising
    for i in range(6):
        y = 1300 - ((t * 60 + i * 50) % 300); x = 800 + 20 * math.sin(t + i); r = 30 + (1300 - y) * 0.15
        dl.ellipse(Q(x - r, y - r) + Q(x + r, y + r), fill=(235, 230, 225, 60))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
def a_kids(d, im, t): a_party(d, im, t)
def a_smile(face="happy", old=False, top=(30, 110, 120), skin=SKIN[0], kid=False, fy=2700, s=3.2):
    def fn(d, im, t):
        fc = "blink" if blink(t, 0.7) else face
        person(d, 540, fy + B(t) * 2, s, top=top, skin=skin, face=fc, old=old, kid=kid)
    return fn
def a_tired(d, im, t):
    fc = "blink" if (t % 2.2) < 0.45 else "tired"   # heavy, slow blinks
    person(d, 540 + 6 * math.sin(t * 0.8), 2700 + B(t) * 2, 3.2, face=fc)
def a_shop(d, im, t):
    for k, (cx, top, sk) in enumerate(((180 + min(t, 1.5) * 40, (120, 90, 170), SKIN[1]), (900 - min(t, 1.5) * 40, (30, 110, 120), SKIN[0]))):
        shadow_at(im, cx, 1820, 1.0); person(d, cx, 1820 + B(t + k), 1.0, top=top, skin=sk, pose="head", face="blink" if blink(t, k) else "tired")
def a_heat(d, im, t):
    lvl = 900 - 380 * min(1, t / 4); tx = 880
    d.rounded_rectangle(R(tx - 22, lvl, tx + 22, 1100), radius=int(22 * TXs()), fill=(220, 50, 40))
    shadow_at(im, 400, 1640, 1.1); person(d, 400 + 8 * math.sin(t * 0.7), 1640 + B(t), 1.1, pose="head", face="blink" if blink(t) else "tired")
def a_river(d, im, t):
    k = 1 - 0.55 * min(1, t / 3.5)   # stream narrows
    d.polygon([Q(540 - 20 * k, 830), Q(540 + 20 * k, 830), Q(540 + 160 * k, 1920), Q(540 - 160 * k, 1920)], fill=(90, 140, 170)); d.polygon([Q(540 - 10 * k, 830), Q(540 + 10 * k, 830), Q(540 + 60 * k, 1920), Q(540 - 60 * k, 1920)], fill=(130, 180, 210))
def a_crops(d, im, t):
    x = 220 + t * 45; shadow_at(im, x, 1800, 1.15); person(d, x, 1800 - abs(math.sin(t * 4)) * 6, 1.15, top=(160, 110, 70), skin=SKIN[2], pose="walk", face="blink" if blink(t) else "calm", phase=t * 4)
def a_farmer(d, im, t):
    person(d, 540 + 14 * math.sin(t * 2.2), 2700 + B(t) * 2, 3.2, top=(160, 110, 70), skin=SKIN[2], face="blink" if blink(t) else "tired")
def a_lab(d, im, t):
    person(d, 270, 1560 + B(t), 1.0, top=(245, 245, 245), leg=(60, 60, 70), skin=SKIN[1], pose="head" if t > 0.8 else "stand", face="blink" if blink(t) else "calm")
    person(d, 810, 1560 + B(t + 1), 1.0, top=(245, 245, 245), leg=(60, 60, 70), skin=SKIN[3], pose="wave", face="blink" if blink(t, 1) else "calm", phase=t * 0.3)
def a_migr(d, im, t):
    rr = np.random.default_rng(9); ppl = []
    for i in range(40):
        u = (i / 40 + t * 0.035) % 1; ox = (-1) ** i * (120 + rr.uniform(0, 280)); col = tuple(int(v) for v in rr.choice([(30, 110, 120), (200, 70, 70), (240, 190, 60), (120, 90, 170), (160, 110, 70)]))
        ppl.append((u, ox, col, i))
    for u, ox, col, i in sorted(ppl, key=lambda p: -p[0]):   # u=1 far ... u=0 near: far drawn first
        y = 1880 - u ** 0.6 * 820; s = 0.58 * (1 - u) ** 1.5 + 0.05; x = 540 + ox * (1 - u) ** 1.3
        person(d, x, y, s, top=col, skin=SKIN[i % 4], pose="walk", back=True, phase=t * 5 + i)
def a_porch(d, im, t):
    person(d, 320, 1640 + 4 * math.sin(t * 1.2), 1.0, top=(30, 110, 120), face="blink" if blink(t) else "smile", old=True)
    person(d, 720, 1700 + B(t + 1), 0.68, top=(240, 190, 60), skin=SKIN[0], face="blink" if blink(t, 1.4) else "calm", kid=True, pose="stand")
def a_scientists_close(d, im, t):
    person(d, 540, 2700 + B(t) * 2, 3.2, top=(245, 245, 245), skin=SKIN[3], face="blink" if blink(t) else "calm")
def a_phone(d, im, t): pass
# helpers mapping design units through the current camera
def Q(x, y): return ((x - f.TX[0]) * f.TX[2], (y - f.TX[1]) * f.TX[2])
def R(x0, y0, x1, y1): return list(Q(x0, y0) + Q(x1, y1))
def TXs(): return f.TX[2]
# ------------------------------------------------ shot list (phrase, base, cx, cy, z0, z1, move, actor, label)
S = [
    ("what if", "street", 540, 1050, 1.0, 1.08, "push", None, "title"),
    ("forever", "streetE", 540, None, 1.6, 1.75, "sun", None, "FOREVER"),
    ("imagine", "bed3", 600, 1150, 1.0, 1.1, "push", None, None),
    ("and it's broad", "bed3", 920, 1225, 2.6, 2.9, "push", None, None),
    ("you check", "phone", 540, 1000, 1.12, 1.0, "pull", None, None),
    ("every country", "phone", 540, 1110, 2.0, 2.3, "pan_r", None, None),
    ("the sun is just", "streetE", 540, 800, 1.3, 1.5, "tilt_up", None, None),
    ("at first", "party", 520, 1180, 1.12, 1.12, "pan_r", a_party, None),
    ("kids play", "party", 600, 1450, 1.6, 1.7, "pan_l", a_kids, None),
    ("it feels", "warm", 540, 900, 1.0, 1.08, "push", a_smile("happy"), None),
    ("but by", "bed4", 920, 1225, 2.4, 2.7, "push", None, None),
    ("nobody can", "bed4", 450, 1250, 1.2, 1.35, "push", None, None),
    ("your body", "dusk", 540, 900, 1.0, 1.06, "push", a_tired, "NO DARK = NO MELATONIN"),
    ("without it people", "dusk", 540, 760, 1.25, 1.35, "tilt_down", a_tired, None),
    ("blackout", "shop", 540, 1050, 1.12, 1.0, "pull", a_shop, None),
    ("sell out", "shop", 540, 1000, 1.8, 2.0, "push", a_shop, None),
    ("then the heat", "heat", 560, 1100, 1.0, 1.1, "push", a_heat, None),
    ("without it every", "heat", 860, 800, 1.7, 1.9, "tilt_up", a_heat, None),
    ("roads go", "heat", 540, 1650, 1.8, 2.0, "push", a_heat, None),
    ("rivers start", "river", 540, 1100, 1.15, 1.15, "tilt_down", a_river, None),
    ("the crops", "crops", 600, 1250, 1.12, 1.12, "pan_l", a_crops, None),
    ("without darkness", "crops", 700, 1500, 2.2, 2.4, "pan_r", a_crops, None),
    ("and the harvest", "warm", 540, 900, 1.0, 1.06, "push", a_farmer, None),
    ("then scientists", "lab", 540, 1000, 1.0, 1.12, "push", a_lab, None),
    ("the night hasn't", "lab", 540, 680, 1.9, 2.1, "push", None, None),
    ("for the sun", "globe", 540, 980, 1.0, 1.15, "push", None, None),
    ("that means", "globe", 380, 980, 1.6, 1.8, "pan_l", None, None),
    ("so people", "migr", 540, 1200, 1.0, 1.1, "push", a_migr, "THE TWILIGHT STRIP"),
    ("where the sun", "migr", 540, 1050, 1.7, 1.85, "tilt_up", a_migr, None),
    ("it's the only", "migr", 540, 1500, 1.5, 1.6, "pan_r", a_migr, None),
    ("sam grows", "porch", 480, 1250, 1.05, 1.15, "push", a_porch, None),
    ("his grandchildren", "eve", 540, 900, 1.0, 1.08, "push", a_smile("calm", kid=True, top=(240, 190, 60), fy=2350, s=3.4), None),
    ("one evening", "porch", 520, 1300, 1.4, 1.55, "pan_r", a_porch, None),
    ("sam just", "eve", 540, 900, 1.0, 1.08, "push", a_smile("smile", old=True), None),
    ("would you", "streetE", 540, None, 1.5, 1.65, "sun", None, "ONE MORE NIGHT?"),
]
SHOTS = [(at(s[0]) if i else 0.0,) + s[1:] for i, s in enumerate(S)]
END = f.END
RAYF = ImageFont.truetype(BOLD, 150)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = min(1, t / max(0.1, nxt - st[0])); e = u * u * (3 - 2 * u)
    _, bk, cx, cy, z0, z1, mv, actor, label = st
    z = z0 + (z1 - z0) * e
    if mv == "pan_r": cx += -70 + 140 * e
    if mv == "pan_l": cx += 70 - 140 * e
    if mv == "tilt_down": cy += -90 + 180 * e
    if mv == "tilt_up": cy += 90 - 180 * e
    if mv == "sun": cy = sd.SUNY - 150 / z
    cw, ch = W / z, H / z; cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2); x0, y0 = cx - cw / 2, cy - ch / 2
    o = base(bk).resize((W, H), Image.BILINEAR, box=(x0 * K, y0 * K, (x0 + cw) * K, (y0 + ch) * K))
    if actor:
        lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); f.TX[:] = [x0, y0, 2 * z]
        actor(ImageDraw.Draw(lay), lay, t); f.TX[:] = [0, 0, K]
        o.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    # gentle floating dust/light motes on every shot so nothing is ever frozen
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    for k in range(26):
        px = (k * 131 + 25 * math.sin(T * 0.7 + k)) % W; py = (k * 263 - T * 22 * (1 + k % 3)) % H
        dd.ellipse([px, py, px + 4, py + 4], fill=(255, 245, 215, 90))
    o.alpha_composite(lay)
    if mv == "sun":
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rx, ry = 540, int((sd.SUNY - y0) * z)
        for k in range(16):
            a = k / 16 * 2 * math.pi + t * 0.15; d.polygon([(rx, ry), (rx + math.cos(a - 0.05) * 1500, ry + math.sin(a - 0.05) * 1500), (rx + math.cos(a + 0.05) * 1500, ry + math.sin(a + 0.05) * 1500)], fill=(255, 240, 200, 38))
        o.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    if label == "ONE MORE NIGHT?" and T > WORDS[-3][1]:   # night finally falls: sky darkens, stars appear
        k = min(1, (T - WORDS[-3][1]) / 1.6); lay = Image.new("RGBA", (W, H), (8, 10, 35, int(200 * k))); d = ImageDraw.Draw(lay); rr = np.random.default_rng(5)
        for s_ in range(120):
            x, y = rr.uniform(0, W), rr.uniform(0, 1200); r = rr.uniform(1, 3); tw = 0.6 + 0.4 * math.sin(T * 3 + s_)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(255 * k * tw)))
        o.alpha_composite(lay)
    if label == "title": sd.title(o, T, SHOTS[1][0])
    elif label:
        a = max(0, min(1, (t - 0.15) / 0.4)); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        big = label in ("FOREVER", "ONE MORE NIGHT?"); fnt = ImageFont.truetype(BOLD, 150 if label == "FOREVER" else (100 if big else 58)); y = 560 if big else 300
        sc = 1 + 0.15 * max(0, 1 - t / 0.35)
        if not big:
            tw = d.textlength(label, font=fnt); d.rounded_rectangle([540 - tw / 2 - 36, y - 56, 540 + tw / 2 + 36, y + 56], radius=28, fill=(20, 22, 40, int(200 * a)))
        d.text((544, y + 6), label, font=fnt, fill=(90, 40, 20, int(130 * a)), anchor="mm"); d.text((540, y), label, font=fnt, fill=(255, 248, 232, int(255 * a)), anchor="mm")
        o.alpha_composite(lay)
    f.subtitle(o, T)
    if i > 0 and t < 0.18: o = Image.blend(prev_last(i), o, t / 0.18)   # short dissolve between shots
    return o
_PREV = {}
def prev_last(i):
    if i not in _PREV:
        _PREV.clear(); _PREV[i] = frame(SHOTS[i][0] - 1 / FPS)
    return _PREV[i]
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END; T = (s[0] + nxt) / 2
            tl = frame(T).convert("RGB").resize((180, 320)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        sh = Image.new("RGB", (180 * 9, 320 * 4)); [sh.paste(tl, (180 * (k % 9), 320 * (k // 9))) for k, tl in enumerate(tiles)]; sh.save("/home/claude/sun/review2.png"); print(len(SHOTS), "shots")
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            T = fr / FPS; o = frame(T)
            if T < 0.4: o = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), o, T / 0.4)
            if T > END - 0.5: o = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), o, max(0, (END - T) / 0.5))
            p.stdin.write(o.convert("RGB").tobytes())
        p.stdin.close(); p.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
