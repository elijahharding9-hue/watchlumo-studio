from eng import *
import iron3 as I, rogue3 as R
from kelt3 import hotplanet
OUTD = "/home/claude/v3/brand"; os.makedirs(OUTD, exist_ok=True)
def starbg(w_, h_, seed=3):
    yy, xx = np.mgrid[0:h_, 0:w_]; g = np.clip(1 - np.sqrt(((xx - w_ * 0.5) / (w_ * 0.8)) ** 2 + ((yy - h_ * 0.5) / (h_ * 0.8)) ** 2), 0, 1)
    im = Image.fromarray(np.stack([8 + 30 * g, 10 + 30 * g, 30 + 70 * g], -1).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (w_, h_), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(seed)
    for i in range(14): x, y, r = rr.uniform(0, w_), rr.uniform(0, h_), rr.uniform(w_ * 0.08, w_ * 0.2); d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=[(90, 60, 160), (40, 90, 170), (150, 60, 120)][i % 3] + (40,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(w_ * 0.04))); d = ImageDraw.Draw(im)
    for i in range(int(w_ * h_ / 3000)): x, y, s = rr.uniform(0, w_), rr.uniform(0, h_), rr.uniform(0.6, 2.2); d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255, int(rr.uniform(100, 255))))
    return im
def ringed(im, x, y, r):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([x - r * 2.0, y - r * 0.45, x + r * 2.0, y + r * 0.45], outline=(240, 200, 150, 220), width=int(r * 0.12))
    back = lay.crop((0, 0, im.width, int(y))); im.alpha_composite(back, (0, 0))
    d2 = ImageDraw.Draw(im)
    for k in range(int(r), 0, -2):
        q = k / r; col = (int(255 - 60 * q), int(170 - 70 * q), int(90 - 40 * q)); d2.ellipse([x - k - (r - k) * 0.25, y - k - (r - k) * 0.25, x + k - (r - k) * 0.25, y + k - (r - k) * 0.25], fill=col)
    front = lay.crop((0, int(y), im.width, im.height)); im.alpha_composite(front, (0, int(y)))
# ---------------- profile picture 800x800 ----------------
pf = starbg(800, 800, 5)
ringed(pf, 640, 170, 70)
c = Cv(800, 800); r = Rig(x=400, fy=1560, s=1.85, face=1, col=I.SUIT, look=(0.2, -0.1), mouth="grin", handR=(22, 236)); r.draw(c)
hc = Cv(800, 800); I._helmet(hc, r, (170, 200, 255)); c.im.alpha_composite(hc.im)
pf.alpha_composite(c.out()); pf = finish(pf.resize((W, H)) if False else pf, 0) if False else pf
pf.convert("RGB").save(f"{OUTD}/pfp.png")
# ---------------- banner 2560x1440 (safe area 1546x423 centred) ----------------
BW, BH = 2560, 1440; bn = starbg(BW, BH, 9)
hotplanet(bn, 2060, 720, 330, 1.0, lit=(-0.7, -0.3))
R.rogue(bn, 470, 760, 300, rim=0.8, light=(0.9, -0.2))
c = Cv(BW, BH); r = Rig(x=700, fy=1130, s=0.74, face=1, col=I.SUIT, look=(1, -0.2), mouth="grin", handR=(150, -120), handL=(-140, -60), footR=(40, 30), footL=(-40, 10), kneeR=0.25, kneeL=-0.2); r.draw(c)
hc = Cv(BW, BH); I._helmet(hc, r, (170, 200, 255)); c.im.alpha_composite(hc.im); bn.alpha_composite(c.out())
d = ImageDraw.Draw(bn)
d.text((1420, 640), "WATCHLUMO", font=F(150, True), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(10, 14, 40))
d.rounded_rectangle([1420 - 430, 720, 1420 + 430, 810], radius=45, fill=NAVY + (255,))
d.text((1420 - 10, 765), "SPACE IS SCARY.", font=F(56, True), fill=RED, anchor="rm"); d.text((1420 + 10, 765), "WE PROVE IT.", font=F(56, True), fill=WHITE, anchor="lm")
d.text((1420, 860), "Weird planets  •  What ifs  •  Scary space", font=F(40, True), fill=(190, 200, 230), anchor="mm")
bn.convert("RGB").save(f"{OUTD}/banner.png")
# preview with safe area + mobile crop
pv = bn.convert("RGB").resize((1280, 720)); dp = ImageDraw.Draw(pv)
dp.rectangle([640 - 773 / 2, 360 - 211.5 / 2, 640 + 773 / 2, 360 + 211.5 / 2], outline=(0, 255, 120), width=3)
pv.save("/tmp/banner_preview.png")
print("ok")
