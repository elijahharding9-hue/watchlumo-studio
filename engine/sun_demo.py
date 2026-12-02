"""5s demo: What if the sun never set? Street at a frozen low sun, Sam from behind, then FOREVER."""
import numpy as np, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, FPS, K = 1080, 1920, 30, 2
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SEMI = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
rng = np.random.default_rng(7)
def grad(w, h, stops):
    t = np.linspace(0, 1, h); out = np.zeros((h, w, 3), np.float32)
    ps = [s[0] for s in stops]
    for c in range(3):
        out[:, :, c] = np.interp(t, ps, [s[1][c] for s in stops])[:, None]
    return out
def noise(w, h, amt, s=2):
    n = rng.normal(0, 1, (h // s + 1, w // s + 1)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 40) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) - 128
    return n[..., None] / 40 * amt
def img(a): return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
def glow(im, x, y, r, col, a):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([x - r, y - r, x + r, y + r], fill=col + (a,)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r * 0.45)))
SUNX, SUNY, HOR = 540, 800, 1080   # sun centre and horizon (design units)
def build_street():
    w, h = W * K, H * K
    sky = grad(w, h, [(0, (70, 90, 150)), (0.25, (235, 150, 90)), (0.42, (255, 205, 130)), (0.56, (255, 225, 160)), (1, (255, 225, 160))]) + noise(w, h, 4, 4)
    im = img(sky)
    glow(im, SUNX * K, SUNY * K, 700 * K, (255, 170, 90), 120); glow(im, SUNX * K, SUNY * K, 330 * K, (255, 230, 170), 230)
    d = ImageDraw.Draw(im); d.ellipse([(SUNX - 120) * K, (SUNY - 120) * K, (SUNX + 120) * K, (SUNY + 120) * K], fill=(255, 250, 225))
    # thin clouds across the sun
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for cx, cy, cw in ((250, 560, 420), (860, 640, 360), (560, 470, 300)):
        dl.ellipse([(cx - cw) * K, (cy - 26) * K, (cx + cw) * K, (cy + 26) * K], fill=(255, 215, 180, 90))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(22 * K)))
    # far skyline (hazy), then near buildings on both sides of the street
    d = ImageDraw.Draw(im)
    x = -20
    while x < W:
        bw = 40 + (x * 37) % 70; bh = 60 + (x * 53) % 150
        d.rectangle([x * K, (HOR - bh) * K, (x + bw) * K, HOR * K], fill=(205, 140, 110)); x += bw + 4
    for side in (0, 1):   # perspective buildings
        for i in range(5):
            near = 1 - i / 5; xo = 0 if side == 0 else W; bw = 120 + 170 * near; top = HOR - 160 - 620 * near
            x0 = xo + (-1 if side == 0 else 1) * (0) ; inner = (330 - 260 * near) if side == 0 else (W - 330 + 260 * near)
            xa, xb = (min(xo, inner), max(xo, inner))
            col = (int(60 + 50 * (1 - near)), int(42 + 40 * (1 - near)), int(48 + 40 * (1 - near)))
            if i == 0: d.rectangle([xa * K, top * K, xb * K, (HOR + 260) * K], fill=col)
            else: d.rectangle([xa * K if side == 0 else (inner) * K, top * K, (inner) * K if side == 0 else xb * K, (HOR + 30) * K], fill=col)
    # windows catching the sun on the near buildings
    for side in (0, 1):
        for r in range(9):
            for c in range(3):
                wx = (40 + c * 60) if side == 0 else (W - 220 + c * 60); wy = HOR - 620 + r * 80
                warm = 120 + (r * 31 + c * 17) % 100
                d.rectangle([wx * K, wy * K, (wx + 34) * K, (wy + 50) * K], fill=(255, warm + 60, warm))
    # road in perspective with a bright reflection strip
    road = grad(w, h - HOR * K, [(0, (150, 100, 90)), (1, (60, 44, 50))]) + noise(w, h - HOR * K, 6, 2)
    rd = img(road); mask = Image.new("L", rd.size, 0)
    ImageDraw.Draw(mask).polygon([(330 * K, 0), (750 * K, 0), (W * K + 600 * K, rd.size[1]), (-600 * K, rd.size[1])], fill=255)
    im.paste(rd, (0, HOR * K), mask)
    pav = img(grad(w, h - HOR * K, [(0, (190, 140, 110)), (1, (90, 70, 70))]))
    m2 = Image.new("L", rd.size, 0); ImageDraw.Draw(m2).polygon([(0, 0), (330 * K, 0), (-600 * K, rd.size[1]), (0, rd.size[1])], fill=255)
    ImageDraw.Draw(m2).polygon([(750 * K, 0), (W * K, 0), (W * K, rd.size[1]), (W * K + 600 * K, rd.size[1])], fill=255); im.paste(pav, (0, HOR * K), m2)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon([(500 * K, HOR * K), (580 * K, HOR * K), (720 * K, H * K), (360 * K, H * K)], fill=(255, 220, 160, 90))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30 * K)))
    d = ImageDraw.Draw(im)
    for i in range(7):   # centre line dashes
        t0 = (i / 7) ** 1.8; t1 = ((i + 0.5) / 7) ** 1.8
        y0 = HOR + (H - HOR) * t0; y1 = HOR + (H - HOR) * t1; w0 = 3 + 14 * t0; w1 = 3 + 14 * t1
        d.polygon([((540 - w0) * K, y0 * K), ((540 + w0) * K, y0 * K), ((540 + w1) * K, y1 * K), ((540 - w1) * K, y1 * K)], fill=(255, 235, 190))
    # street lamps (off) on the pavements
    for lx, ly, s in ((180, 1250, 1.0), (900, 1250, 1.0), (300, 1150, 0.6), (780, 1150, 0.6)):
        d.rectangle([(lx - 5 * s) * K, (ly - 420 * s) * K, (lx + 5 * s) * K, ly * K], fill=(45, 32, 38))
        d.rounded_rectangle([(lx - 40 * s) * K, (ly - 430 * s) * K, (lx + 40 * s) * K, (ly - 410 * s) * K], radius=8 * K, fill=(45, 32, 38))
    return im
def sam(im, T):
    """Sam seen from behind, standing in the road looking at the sun. Proper body: hair, hoodie, jeans, trainers, hands."""
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, fy = 540 * K, 1560 * K; S = K * 1.0; br = math.sin(T * 1.7) * 2 * K
    # long shadow stretching toward the camera
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(cx - 60 * S, fy), (cx + 60 * S, fy), (cx + 170 * S, H * K), (cx - 170 * S, H * K)], fill=(40, 20, 30, 200))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8 * K)))
    rim = (255, 215, 150)
    # legs (jeans) and trainers
    for s in (-1, 1):
        d.rounded_rectangle([cx + s * 12 * S - (34 if s < 0 else 0) * S, fy - 250 * S, cx + s * 12 * S + (0 if s < 0 else 34) * S, fy - 20 * S], radius=14 * S, fill=(38, 48, 78))
        d.rounded_rectangle([cx + s * 12 * S - (44 if s < 0 else -2) * S, fy - 30 * S, cx + s * 12 * S + (2 if s < 0 else 44) * S, fy + 4 * S], radius=14 * S, fill=(235, 232, 225))
    # hoodie body
    top = fy - 470 * S + br
    d.rounded_rectangle([cx - 90 * S, top, cx + 90 * S, fy - 230 * S], radius=50 * S, fill=(30, 110, 120))
    d.rounded_rectangle([cx - 92 * S, fy - 270 * S, cx + 92 * S, fy - 225 * S], radius=18 * S, fill=(24, 92, 100))   # waistband
    d.chord([cx - 70 * S, top - 25 * S, cx + 70 * S, top + 90 * S], 0, 180, fill=(24, 92, 100))   # hood lying on the back
    # arms hanging naturally, slightly away from the body, with hands
    for s in (-1, 1):
        sx = cx + s * 86 * S; sw = math.sin(T * 1.7 + s) * 2 * S
        d.line([(sx, top + 40 * S), (sx + s * 20 * S + sw, top + 180 * S), (sx + s * 26 * S + sw, top + 300 * S)], fill=(30, 110, 120), width=int(46 * S), joint="curve")
        hx, hy = sx + s * 26 * S + sw, top + 318 * S
        d.ellipse([hx - 22 * S, hy - 24 * S, hx + 22 * S, hy + 24 * S], fill=(120, 80, 60))
    # neck, head and hair (from behind)
    d.rectangle([cx - 24 * S, top - 40 * S, cx + 24 * S, top + 10 * S], fill=(110, 72, 54))
    hy = top - 110 * S
    d.ellipse([cx - 74 * S, hy - 80 * S, cx + 74 * S, hy + 80 * S], fill=(120, 80, 60))
    for s in (-1, 1): d.ellipse([cx + s * 74 * S - 14 * S, hy - 14 * S, cx + s * 74 * S + 14 * S, hy + 22 * S], fill=(120, 80, 60))   # ears
    d.ellipse([cx - 80 * S, hy - 92 * S, cx + 80 * S, hy + 58 * S], fill=(34, 24, 22))   # hair covers the back of the head
    d.chord([cx - 60 * S, hy + 20 * S, cx + 60 * S, hy + 78 * S], 0, 180, fill=(34, 24, 22))
    for i in range(7):   # hair tufts
        a = math.pi * (1.1 + i * 0.13); d.ellipse([cx + math.cos(a) * 70 * S - 22 * S, hy + math.sin(a) * 70 * S - 22 * S, cx + math.cos(a) * 70 * S + 22 * S, hy + math.sin(a) * 70 * S + 22 * S], fill=(34, 24, 22))
    im.alpha_composite(lay)
    # rim light from the sun on the outline
    a = np.array(lay)[..., 3]; edge = Image.fromarray(a).filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1.2 * K))
    rl = Image.new("RGBA", im.size, rim + (0,)); rl.putalpha(edge.point(lambda v: min(255, v * 2))); im.alpha_composite(rl)
STREET = None
def shotA(T):
    global STREET
    if STREET is None: STREET = build_street()
    im = STREET.copy()
    glow(im, SUNX * K, SUNY * K, 200 * K, (255, 240, 200), int(70 + 15 * math.sin(T * 2))); sam(im, T)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)   # floating dust in the light
    for i in range(50):
        px = ((i * 97) % W + 15 * math.sin(T * 0.6 + i)) * K; py = ((i * 173) % 1500 + 200 - T * 18) * K
        dd.ellipse([px, py, px + 5 * K, py + 5 * K], fill=(255, 240, 200, 110))
    im.alpha_composite(lay)
    z = 1.0 + 0.07 * T / 3; cw, ch = W * K / z, H * K / z; cx, cy = 540 * K, 1050 * K
    cy = min(max(cy, ch / 2), H * K - ch / 2)
    return im.resize((W, H), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
def shotB(t, base):
    """FOREVER over the blazing sun: tighter on the sun, rays turning, word fades up."""
    im = base.copy(); z = 1.6 + 0.08 * t
    cw, ch = W * K / z, H * K / z; out = im.resize((W, H), Image.LANCZOS, box=(SUNX * K - cw / 2, SUNY * K - ch / 2 - 150 * K / z, SUNX * K + cw / 2, SUNY * K + ch / 2 - 150 * K / z))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); cx, cy = 540, 960 + int(150 - 150 / z * 1)
    for i in range(16):
        a = i / 16 * 2 * math.pi + t * 0.12; d.polygon([(cx, cy), (cx + math.cos(a - 0.05) * 1400, cy + math.sin(a - 0.05) * 1400), (cx + math.cos(a + 0.05) * 1400, cy + math.sin(a + 0.05) * 1400)], fill=(255, 240, 200, 38))
    out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    al = max(0, min(1, t / 0.5)); sc = 1.0 + 0.04 * t
    f = ImageFont.truetype(BOLD, int(150 * sc)); tl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
    td.text((W / 2 + 4, 560 + 6), "FOREVER", font=f, fill=(90, 40, 20, int(140 * al)), anchor="mm")
    td.text((W / 2, 560), "FOREVER", font=f, fill=(255, 250, 235, int(255 * al)), anchor="mm")
    out.alpha_composite(tl.filter(ImageFilter.GaussianBlur(0.6)))
    return out
def title(o, T, end):
    a = max(0, min(1, (T - 0.25) / 0.5)) * max(0, min(1, (end - T) / 0.3))
    if a <= 0: return
    lay = Image.new("RGBA", o.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (txt, sz, col) in enumerate((("WHAT IF THE SUN", 64, (255, 255, 255)), ("NEVER SET?", 96, (255, 214, 120)))):
        y = 300 + i * 100; f = ImageFont.truetype(BOLD, sz)
        d.text((W / 2 + 3, y + 4), txt, font=f, fill=(60, 30, 30, int(150 * a)), anchor="mm"); d.text((W / 2, y), txt, font=f, fill=col + (int(255 * a),), anchor="mm")
    o.alpha_composite(lay)
if __name__ == "__main__":
    CUT, END, VO, OUT = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
    if len(sys.argv) > 5:   # stills only
        for T in map(float, sys.argv[5].split(",")):
            o = shotA(T) if T < CUT else shotB(T - CUT, STREET or (shotA(0) and STREET))
            if T < CUT: title(o, T, CUT)
            o.convert("RGB").save(f"/tmp/sun_{T:.1f}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", VO,
                          "-filter_complex", "[1:a]loudnorm=I=-15,apad[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], stdin=subprocess.PIPE)
    for fr in range(int(END * FPS)):
        T = fr / FPS
        o = shotA(T) if T < CUT else shotB(T - CUT, STREET)
        if T < CUT: title(o, T, CUT)
        if 0 <= T - CUT < 0.25: o = Image.blend(Image.new("RGB", (W, H), (255, 250, 235)), o.convert("RGB"), (T - CUT) / 0.25).convert("RGBA")   # soft white flash
        if T < 0.4: o = Image.blend(Image.new("RGB", (W, H)), o.convert("RGB"), T / 0.4).convert("RGBA")
        if T > END - 0.4: o = Image.blend(Image.new("RGB", (W, H)), o.convert("RGB"), max(0, (END - T) / 0.4)).convert("RGBA")
        p.stdin.write(o.convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print("ok")
