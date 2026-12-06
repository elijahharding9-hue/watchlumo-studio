from eng import *
OUTD = "/home/claude/v3/brand"; os.makedirs(OUTD, exist_ok=True)
YEL = (250, 204, 40); SUITC = ((44, 46, 58), (30, 32, 42)); COP = ((36, 60, 130), (26, 44, 100))

def nightbg(w_, h_, seed=3):
    yy, xx = np.mgrid[0:h_, 0:w_]
    g = np.clip(1 - np.sqrt(((xx - w_ * 0.5) / (w_ * 0.8)) ** 2 + ((yy - h_ * 0.55) / (h_ * 0.8)) ** 2), 0, 1)
    im = Image.fromarray(np.stack([10 + 22 * g, 12 + 22 * g, 24 + 40 * g], -1).astype(np.uint8)).convert("RGBA")
    # police light glows: red left, blue right
    lay = Image.new("RGBA", (w_, h_), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = w_ * 0.35
    d.ellipse([-r * 0.6, h_ * 0.1 - r * 0.5, r * 1.0, h_ * 0.1 + r * 0.9], fill=(230, 40, 50, 90))
    d.ellipse([w_ - r * 1.0, h_ * 0.1 - r * 0.5, w_ + r * 0.6, h_ * 0.1 + r * 0.9], fill=(40, 90, 240, 90))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(w_ * 0.08)))
    return im

def skyline(im, base, seed=1, col=(16, 18, 32)):
    d = ImageDraw.Draw(im); rr = np.random.default_rng(seed); x = 0
    while x < im.width:
        bw = rr.uniform(0.04, 0.09) * im.width; bh = rr.uniform(0.15, 0.4) * im.height
        d.rectangle([x, base - bh, x + bw, im.height], fill=col)
        for wy in np.arange(base - bh + 20, base - 20, 34):
            for wx in np.arange(x + 14, x + bw - 14, 30):
                if rr.random() < 0.35: d.rectangle([wx, wy, wx + 12, wy + 16], fill=(250, 210, 120, 255))
        x += bw + 6

def tape(im, x0, y0, x1, y1, wdt, text="CRIME SCENE  DO NOT CROSS", size=None):
    L = int(math.hypot(x1 - x0, y1 - y0)) + 40; t = Image.new("RGBA", (L, wdt), YEL + (255,)); d = ImageDraw.Draw(t)
    size = size or int(wdt * 0.55); f = F(size, True); step = int(d.textlength(text + "   ", font=f))
    for k in range(-1, L // step + 2): d.text((k * step + 10, wdt / 2), text, font=f, fill=INK, anchor="lm")
    d.rectangle([0, 0, L, wdt * 0.08], fill=INK); d.rectangle([0, wdt * 0.92, L, wdt], fill=INK)
    ang = -math.degrees(math.atan2(y1 - y0, x1 - x0)); t = t.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", t.size, (0, 0, 0, 0)); sh.putalpha(t.split()[3].point(lambda v: v // 3))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)), (int(cx - t.width / 2 + 6), int(cy - t.height / 2 + 10)))
    im.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))

def vault(im, x, y, r):
    d = ImageDraw.Draw(im)
    d.ellipse([x - r * 1.1, y - r * 1.1, x + r * 1.1, y + r * 1.1], fill=(70, 74, 86))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(150, 156, 170))
    d.ellipse([x - r * 0.86, y - r * 0.86, x + r * 0.86, y + r * 0.86], fill=(122, 128, 142))
    for k in range(12):
        a = k * math.pi / 6; d.ellipse([x + math.cos(a) * r * 0.93 - r * 0.05, y + math.sin(a) * r * 0.93 - r * 0.05, x + math.cos(a) * r * 0.93 + r * 0.05, y + math.sin(a) * r * 0.93 + r * 0.05], fill=(90, 94, 108))
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.3; d.line([x, y, x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6], fill=(220, 224, 232), width=int(r * 0.08))
    d.ellipse([x - r * 0.18, y - r * 0.18, x + r * 0.18, y + r * 0.18], fill=(220, 224, 232))

def moneybag(im, x, y, s):
    d = ImageDraw.Draw(im)
    d.ellipse([x - 70 * s, y - 60 * s, x + 70 * s, y + 80 * s], fill=(196, 168, 110))
    d.polygon([(x - 30 * s, y - 55 * s), (x + 30 * s, y - 55 * s), (x + 45 * s, y - 95 * s), (x - 45 * s, y - 95 * s)], fill=(196, 168, 110))
    d.rectangle([x - 34 * s, y - 62 * s, x + 34 * s, y - 50 * s], fill=(120, 90, 50))
    d.text((x, y + 15 * s), "$", font=F(int(90 * s), True), fill=(60, 120, 60), anchor="mm")

# ---------------- profile picture (draw 1600, save 800) ----------------
S = 1600; pf = nightbg(S, S, 5)
yy, xx = np.mgrid[0:S, 0:S]
tape(pf, -100, 1150, S + 100, 820, 200, "CRIME   ")
d = ImageDraw.Draw(pf)
d.text((800, 720), "WL", font=F(820, True), fill=WHITE, anchor="mm", stroke_width=16, stroke_fill=INK)
pf.convert("RGB").resize((800, 800), Image.LANCZOS).save(f"{OUTD}/Crime_ProfilePic.png")

# ---------------- banner 2560x1440 (safe area 1546x423 centred: x 507-2053, y 508-931) ----------------
BW, BH = 2560, 1440; bn = nightbg(BW, BH, 9)
skyline(bn, BH * 0.78, 4)
vault(bn, 2230, 700, 250)
moneybag(bn, 2050, 1000, 1.0)
c = Cv(BW, BH)
boss = Rig(x=250, fy=1120, s=0.82, face=1, col=SUITC, hat="trilby", shades=True, mouth="smirk" if False else "smile", look=(1, 0), handR=(60, 220), handL=(-30, 236), footR=(30, 0), footL=(-30, 0))
boss.draw(c)
cop = Rig(x=470, fy=1120, s=0.78, face=-1, col=COP, hat="police", look=(-1, 0), mouth="smile", handR=(30, 236), handL=(-20, 236))
cop.draw(c)
bn.alpha_composite(c.out())
tape(bn, -50, 1290, BW + 50, 1180, 120, "CRIME SCENE  DO NOT CROSS   ")
sh = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([1320 - 640, 500, 1320 + 640, 940], radius=60, fill=(8, 10, 22, 200))
bn.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
d = ImageDraw.Draw(bn)
cx = 1320
d.text((cx, 590), "WATCHLUMO", font=F(150, True), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
d.text((cx, 712), "CRIME", font=F(110, True), fill=YEL, anchor="mm", stroke_width=6, stroke_fill=INK)
d.rounded_rectangle([cx - 470, 772, cx + 470, 846], radius=40, fill=NAVY + (255,))
d.text((cx - 10, 809), "TRUE STORIES.", font=F(50, True), fill=WHITE, anchor="rm"); d.text((cx + 10, 809), "SOUND FAKE.", font=F(50, True), fill=RED, anchor="lm")
d.text((cx, 890), "Heists  •  Mafia  •  Prison escapes  •  Scams", font=F(38, True), fill=(200, 205, 225), anchor="mm")
bn.convert("RGB").save(f"{OUTD}/Crime_Banner_2560x1440.png")
pv = bn.convert("RGB").resize((1280, 720)); dp = ImageDraw.Draw(pv)
dp.rectangle([253.5, 254, 1026.5, 465.5], outline=(0, 255, 120), width=3)
pv.save("/tmp/crime_banner_prev.png"); print("ok")
