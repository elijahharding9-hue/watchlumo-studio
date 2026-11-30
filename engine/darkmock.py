"""Dark 2D crime style test: two stills."""
from eng import *
import iron3 as I
vgrad = I.vgrad
PALE = (214, 216, 222); PALE_D = (150, 154, 164); ORANGE = (214, 96, 30); ORANGE_D = (150, 60, 18)

def shaded_ell(im, box, col, dark, light_dir=(-1, -1), blur=0):
    x0, y0, x1, y1 = box; w_, h_ = int(x1 - x0), int(y1 - y0)
    yy, xx = np.mgrid[0:h_, 0:w_].astype(np.float32); u = (xx / w_ - 0.5) * 2; v = (yy / h_ - 0.5) * 2; d = u * u + v * v
    k = np.clip(0.5 - 0.5 * (u * light_dir[0] + v * light_dir[1]) * 0.8 + d * 0.15, 0, 1)[..., None]
    arr = np.array(col) * (1 - k) + np.array(dark) * k
    spr = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA"); m = Image.new("L", (w_, h_), 0); ImageDraw.Draw(m).ellipse([0, 0, w_ - 1, h_ - 1], fill=255)
    spr.putalpha(m); im.alpha_composite(spr, (int(x0), int(y0)))
def shaded_poly(im, pts, col, dark, light_x=-1):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; x0, y0, x1, y1 = int(min(xs)), int(min(ys)), int(max(xs)) + 1, int(max(ys)) + 1
    w_, h_ = x1 - x0, y1 - y0; xx = np.linspace(0, 1, w_)[None, :, None]
    k = xx if light_x < 0 else 1 - xx
    arr = (np.array(col) * (1 - k * 0.9) + np.array(dark) * k * 0.9) * np.ones((h_, 1, 1))
    spr = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA"); m = Image.new("L", (w_, h_), 0); ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in pts], fill=255)
    spr.putalpha(m); im.alpha_composite(spr, (x0, y0))
def inmate_back_sitting(im, x, y, s):
    """mannequin inmate seen from behind, sitting on a chair; (x, y) = seat centre"""
    d = ImageDraw.Draw(im)
    # chair back
    d.rounded_rectangle([x - 150 * s, y - 160 * s, x + 150 * s, y + 40 * s], radius=int(30 * s), outline=(70, 70, 76), width=int(18 * s))
    for dx in (-140, 140): d.line([(x + dx * s, y + 40 * s), (x + dx * s * 1.05, y + 360 * s)], fill=(60, 60, 66), width=int(14 * s))
    # arms
    for sg in (-1, 1): shaded_poly(im, [(x + sg * 150 * s, y - 380 * s), (x + sg * 200 * s, y - 360 * s), (x + sg * 190 * s, y - 120 * s), (x + sg * 150 * s, y - 120 * s)], PALE, PALE_D, sg)
    # torso (t-shirt)
    shaded_poly(im, [(x - 60 * s, y - 490 * s), (x + 60 * s, y - 490 * s), (x + 170 * s, y - 460 * s), (x + 210 * s, y - 400 * s), (x + 215 * s, y - 320 * s), (x + 155 * s, y - 315 * s), (x + 140 * s, y - 30 * s), (x - 140 * s, y - 30 * s), (x - 155 * s, y - 315 * s), (x - 215 * s, y - 320 * s), (x - 210 * s, y - 400 * s), (x - 170 * s, y - 460 * s)], ORANGE, ORANGE_D, 1)
    # neck + head
    shaded_poly(im, [(x - 40 * s, y - 560 * s), (x + 40 * s, y - 560 * s), (x + 60 * s, y - 460 * s), (x - 60 * s, y - 460 * s)], PALE, PALE_D, 1)
    shaded_ell(im, (x - 80 * s, y - 770 * s, x + 80 * s, y - 540 * s), PALE, PALE_D, (1, -0.5))
    for sg in (-1, 1): shaded_ell(im, (x + sg * 96 * s - 18 * s, y - 660 * s, x + sg * 96 * s + 18 * s, y - 600 * s), PALE, PALE_D, (1, 0))
def light_shafts(im, src, pts, a=60):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([src[0], src[1]] + pts, fill=(230, 235, 255, a)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(40)))
def dust(im, seed, box, n=70):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(seed)
    for _ in range(n): x, y = rr.uniform(box[0], box[2]), rr.uniform(box[1], box[3]); s_ = rr.uniform(1, 3); d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=(255, 255, 255, int(rr.uniform(60, 180))))
    im.alpha_composite(lay)

# ---------- shot 1: cell ----------
im = vgrad((52, 48, 50), (22, 20, 22)); d = ImageDraw.Draw(im)
d.rectangle([0, 1450, W, H], fill=(22, 20, 22)); d.polygon([(0, 1450), (W, 1450), (W, 1470), (0, 1470)], fill=(40, 38, 40))
# barred window
d.rectangle([380, 380, 700, 760], fill=(150, 165, 190));
for x in range(390, 700, 34): d.rectangle([x, 380, x + 12, 760], fill=(18, 18, 22))
d.rectangle([370, 370, 710, 390], fill=(18, 18, 22)); d.rectangle([370, 750, 710, 770], fill=(18, 18, 22))
lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
dl.polygon([(380, 400), (700, 400), (900, 1700), (300, 1700)], fill=(220, 228, 250, 46))
for x in range(390, 700, 34): dl.polygon([(x + 12, 400), (x + 34, 400), (x + 34 + (x - 380) * 0.65 + 40, 1700), (x + 12 + (x - 380) * 0.65 + 40, 1700)], fill=(230, 236, 255, 28))
im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
dl2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(dl2).polygon([(300, 1500), (900, 1500), (960, 1700), (240, 1700)], fill=(200, 205, 220, 50)); im.alpha_composite(dl2.filter(ImageFilter.GaussianBlur(20)))
# bed right
d.rectangle([700, 1180, 1080, 1260], fill=(46, 48, 50)); d.rectangle([700, 1260, 720, 1460], fill=(30, 30, 32)); d.rectangle([1040, 1260, 1060, 1460], fill=(30, 30, 32))
# small table left
d.rectangle([60, 1200, 330, 1220], fill=(60, 50, 42)); d.rectangle([80, 1220, 92, 1460], fill=(50, 42, 36)); d.rectangle([300, 1220, 312, 1460], fill=(50, 42, 36))
dust(im, 3, (380, 780, 860, 1100), 50)
inmate_back_sitting(im, 540, 1560, 0.95)
# floor shadow + vignette heavy
o = finish(im, 0, lut=grade_lut((10, 12, 20), (240, 236, 228), 1.15), bloom=0.4, vig=1.6)
o = o.convert("RGBA"); kinetic(o, "ALCATRAZ, 1962", 2.0, 230, 70, red=("1962",))
o.convert("RGB").save("/tmp/dark1.png")

# ---------- shot 2: exterior ----------
im = vgrad((30, 40, 52), (120, 130, 136)); d = ImageDraw.Draw(im)
# clouds
lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = np.random.default_rng(5)
for _ in range(18): x, y, r_ = rr.uniform(-100, W + 100), rr.uniform(100, 900), rr.uniform(120, 300); dl.ellipse([x - r_ * 2, y - r_ * 0.4, x + r_ * 2, y + r_ * 0.4], fill=(20, 26, 36, 120))
im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
# tower
d.polygon([(640, 1700), (640, 700), (820, 700), (820, 1700)], fill=(60, 62, 60)); d.polygon([(820, 700), (860, 720), (860, 1700), (820, 1700)], fill=(40, 42, 42))
for y in range(760, 1700, 90): d.line([(640, y), (860, y + 10)], fill=(48, 50, 50), width=3)
d.polygon([(580, 560), (900, 560), (900, 700), (580, 700)], fill=(70, 72, 70)); d.rectangle([570, 540, 910, 570], fill=(40, 42, 42))
for x in (610, 700, 790): d.rectangle([x, 590, x + 60, 660], fill=(18, 20, 24))
# searchlight beam
light_shafts(im, [(740, 620), (760, 640)], [(-200, 1500), (300, 1700)], 70)
glow(im, 750, 625, 90, (255, 250, 220), 230)
# wall
shaded_poly(im, [(-50, 1100), (680, 1380), (680, 1920), (-50, 1920)], (200, 204, 196), (120, 124, 118), -1)
d = ImageDraw.Draw(im); d.line([(-50, 1100), (680, 1380)], fill=(230, 232, 226), width=6)
# fence right
for x in range(860, W + 40, 70): d.line([(x, 1380), (x, 1900)], fill=(40, 42, 44), width=5)
for y in range(1400, 1900, 40): d.line([(860, y), (W, y + 6)], fill=(40, 42, 44, 160), width=2)
d.rectangle([0, 1880, W, H], fill=(30, 32, 30))
o = finish(im, 0, lut=grade_lut((10, 16, 24), (230, 236, 236), 1.15), bloom=0.4, vig=1.8).convert("RGBA")
kinetic(o, "THE ESCAPE-PROOF PRISON", 2.0, 230, 60, red=("ESCAPE-PROOF",))
o.convert("RGB").save("/tmp/dark2.png")
pv = Image.new("RGB", (720, 640)); pv.paste(Image.open("/tmp/dark1.png").resize((360, 640)), (0, 0)); pv.paste(Image.open("/tmp/dark2.png").resize((360, 640)), (360, 0)); pv.save("/tmp/dark_pv.png")
print("ok")
