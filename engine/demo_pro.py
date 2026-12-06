"""Style demo: detailed illustration, slow and clean (1964 bedroom at night + alarm clock close-up)."""
import numpy as np, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, FPS = 1080, 1920, 30
K = 2
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
import glob
for f in glob.glob("/usr/share/fonts/**/*.ttf", recursive=True):
    if "PlayfairDisplay" in f and "Regular" in f: SERIF = f
SANS = "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf"
rng = np.random.default_rng(3)
def grad(w, h, top, bot):
    t = np.linspace(0, 1, h)[:, None, None]; a = np.array(top, np.float32); b = np.array(bot, np.float32)
    return np.repeat(a * (1 - t) + b * t, w, axis=1)
def noise(w, h, amt, scale=1):
    n = rng.normal(0, 1, (h // scale + 1, w // scale + 1)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 40) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) - 128
    return n[..., None] / 40 * amt
def to_img(a): return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
def light(im, x, y, r, col, a):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([x - r, y - r, x + r, y + r], fill=col + (a,)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r * 0.5)))
def shadow(im, poly, blur=30, a=120):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon(poly, fill=(5, 5, 15, a)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur)))
# ---------------- shot 1: the bedroom, 1964, night (built once, big, then a slow drift)
def build_room():
    w, h = W * K, H * K
    wall = grad(w, h, (38, 44, 70), (22, 24, 40)) + noise(w, h, 6, 3)
    for x in range(0, w, 90 * K):   # faint wallpaper stripes
        wall[:, x:x + 6 * K] += 6
    im = to_img(wall); d = ImageDraw.Draw(im)
    fy = 1450 * K; floor = grad(w, h - fy, (70, 48, 34), (40, 28, 22)) + noise(w, h - fy, 10, 2)
    for i in range(0, w, 160 * K): floor[:, i:i + 3 * K] -= 25
    im.paste(to_img(floor), (0, fy)); d = ImageDraw.Draw(im)
    d.rectangle([0, fy - 30 * K, w, fy], fill=(60, 44, 36))   # skirting
    # window with moonlight and a city skyline
    wx0, wy0, wx1, wy1 = 600 * K, 330 * K, 960 * K, 900 * K
    sky = to_img(grad(wx1 - wx0, wy1 - wy0, (40, 60, 110), (90, 110, 160)) + noise(wx1 - wx0, wy1 - wy0, 4, 2)); im.paste(sky, (wx0, wy0)); d = ImageDraw.Draw(im)
    d.ellipse([820 * K, 400 * K, 900 * K, 480 * K], fill=(240, 240, 225)); light(im, 860 * K, 440 * K, 120 * K, (220, 225, 255), 90); d = ImageDraw.Draw(im)
    for i in range(9):
        bx = wx0 + i * 42 * K; bh = (80 + (i * 53) % 140) * K; d.rectangle([bx, wy1 - bh, bx + 38 * K, wy1], fill=(25, 30, 55))
        for j in range(3):
            if (i + j) % 3 == 0: d.rectangle([bx + 8 * K, wy1 - bh + (20 + j * 30) * K, bx + 16 * K, wy1 - bh + (28 + j * 30) * K], fill=(255, 210, 120))
    for x0, y0, x1, y1 in ((wx0 - 20 * K, wy0 - 20 * K, wx1 + 20 * K, wy0), (wx0 - 20 * K, wy1, wx1 + 20 * K, wy1 + 30 * K), (wx0 - 20 * K, wy0, wx0, wy1), (wx1, wy0, wx1 + 20 * K, wy1), ((wx0 + wx1) // 2 - 6 * K, wy0, (wx0 + wx1) // 2 + 6 * K, wy1)):
        d.rectangle([x0, y0, x1, y1], fill=(200, 190, 170))
    # moonlight on the floor
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon([(wx0, wy1), (wx1, wy1), (wx1 + 80 * K, fy + 300 * K), (wx0 - 250 * K, fy + 300 * K)], fill=(150, 170, 230, 40)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(25 * K)))
    # desk with lamp, radio, books
    d = ImageDraw.Draw(im); dy = 1180 * K
    shadow(im, [(70 * K, fy + 40 * K), (560 * K, fy + 40 * K), (620 * K, fy + 120 * K), (40 * K, fy + 120 * K)], 20 * K, 140); d = ImageDraw.Draw(im)
    d.rectangle([60 * K, dy, 560 * K, dy + 40 * K], fill=(110, 72, 48)); d.rectangle([60 * K, dy + 30 * K, 560 * K, dy + 46 * K], fill=(80, 52, 36))
    for lx in (80, 520): d.rectangle([lx * K, dy + 46 * K, (lx + 22) * K, fy], fill=(90, 60, 40))
    d.rectangle([330 * K, dy - 120 * K, 520 * K, dy], fill=(120, 90, 60)); d.rectangle([345 * K, dy - 105 * K, 430 * K, dy - 15 * K], fill=(60, 50, 40))
    for i in range(6): d.ellipse([(450 + (i % 2) * 30) * K, dy - (100 - (i // 2) * 30) * K, (470 + (i % 2) * 30) * K, dy - (80 - (i // 2) * 30) * K], fill=(200, 180, 140))
    for i, col in enumerate(((140, 50, 40), (50, 80, 120), (160, 130, 60))): d.rectangle([(100 + i * 34) * K, dy - (150 - i * 10) * K, (130 + i * 34) * K, dy], fill=col)
    # lamp
    d.rectangle([240 * K, dy - 200 * K, 252 * K, dy], fill=(60, 60, 60)); d.ellipse([200 * K, dy - 14 * K, 292 * K, dy + 4 * K], fill=(50, 50, 50))
    d.polygon([(180 * K, dy - 200 * K), (310 * K, dy - 200 * K), (280 * K, dy - 300 * K), (210 * K, dy - 300 * K)], fill=(230, 190, 120))
    # bed corner on the right
    d.rectangle([700 * K, 1250 * K, 1100 * K, fy + 60 * K], fill=(70, 60, 90)); d.rectangle([700 * K, 1220 * K, 1100 * K, 1290 * K], fill=(220, 215, 205)); d.rectangle([680 * K, 1150 * K, 720 * K, fy + 60 * K], fill=(90, 60, 40))
    # poster
    d.rectangle([60 * K, 420 * K, 300 * K, 740 * K], fill=(180, 60, 50)); d.rectangle([78 * K, 438 * K, 282 * K, 722 * K], fill=(230, 210, 170)); d.ellipse([120 * K, 480 * K, 240 * K, 600 * K], fill=(180, 60, 50))
    d.text((180 * K, 670 * K), "SCIENCE FAIR", font=ImageFont.truetype(SANS, 22 * K), fill=(60, 40, 30), anchor="mm")
    return im
def teen(im, T):   # seen from behind at the desk: silhouette with a warm rim light
    d = ImageDraw.Draw(im); x, y = 300 * K, 1180 * K; br = 2 * math.sin(T * 1.6) * K
    d.rounded_rectangle([x - 120 * K, y - 230 * K + br, x + 120 * K, y + 60 * K], radius=70 * K, fill=(20, 22, 32))   # back/shoulders
    d.ellipse([x - 82 * K, y - 400 * K + br, x + 82 * K, y - 220 * K + br], fill=(18, 18, 26))   # head
    d.chord([x - 86 * K, y - 410 * K + br, x + 86 * K, y - 260 * K + br], 180, 360, fill=(40, 28, 22))   # hair
    d.arc([x - 84 * K, y - 402 * K + br, x + 84 * K, y - 218 * K + br], 200, 300, fill=(255, 190, 110), width=6 * K)   # rim light
    d.arc([x - 122 * K, y - 232 * K + br, x + 122 * K, y + 40 * K], 200, 260, fill=(255, 190, 110), width=6 * K)
    d.rectangle([x - 140 * K, y + 40 * K, x + 140 * K, y + 260 * K], fill=(50, 34, 26))   # chair back
ROOM = None
def shot1(T):
    global ROOM
    if ROOM is None: ROOM = build_room()
    im = ROOM.copy(); fl = 0.9 + 0.1 * math.sin(T * 7) * math.sin(T * 3.1)
    light(im, 245 * K, 960 * K, 420 * K, (255, 190, 110), int(110 * fl)); teen(im, T)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    for i in range(40):   # dust in the lamp light
        px = (200 + (i * 37) % 300 + 20 * math.sin(T * 0.5 + i)) * K; py = (700 + (i * 91) % 500 - T * 12) * K % (1300 * K)
        dd.ellipse([px, py, px + 4 * K, py + 4 * K], fill=(255, 230, 180, 120))
    im.alpha_composite(lay)
    z = 1.0 + 0.06 * (T / 5); cx, cy = (540 - 40 * T / 5) * K, (1000 - 20 * T / 5) * K
    cw, ch = W * K / z, H * K / z; cx = min(max(cx, cw / 2), W * K - cw / 2); cy = min(max(cy, ch / 2), H * K - ch / 2); out = im.resize((W, H), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    return out
# ---------------- shot 2: alarm clock close-up at 3:07 AM
def shot2(t):
    im = to_img(grad(W, H, (20, 22, 36), (10, 10, 18)) + noise(W, H, 5, 2)); d = ImageDraw.Draw(im)
    d.rectangle([0, 1380, W, H], fill=(70, 46, 32)); light(im, 540, 1380, 500, (255, 190, 110), 60)
    cx, cy, r = 540, 980, 300; shadow(im, [(cx - 260, 1390), (cx + 300, 1390), (cx + 340, 1440), (cx - 300, 1440)], 30, 160); d = ImageDraw.Draw(im)
    d.arc([cx - 120, cy - r - 150, cx + 120, cy - r + 40], 200, 340, fill=(120, 110, 90), width=14); d.rectangle([cx - 8, cy - r - 90, cx + 8, cy - r + 10], fill=(120, 110, 90))
    for bx in (-170, 170): d.chord([cx + bx - 95, cy - r - 110, cx + bx + 95, cy - r + 60], 180, 360, fill=(185, 165, 120)); d.arc([cx + bx - 80, cy - r - 95, cx + bx + 80, cy - r + 50], 200, 260, fill=(240, 225, 180), width=6)
    d.ellipse([cx - r - 20, cy - r - 20, cx + r + 20, cy + r + 20], fill=(150, 130, 95)); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 232, 210))
    for i in range(60):
        a = i / 60 * 2 * math.pi; L = 34 if i % 5 == 0 else 14; d.line([(cx + math.sin(a) * (r - 20), cy - math.cos(a) * (r - 20)), (cx + math.sin(a) * (r - 20 - L), cy - math.cos(a) * (r - 20 - L))], fill=(40, 34, 30), width=8 if i % 5 == 0 else 3)
    for n in range(1, 13):
        a = n / 12 * 2 * math.pi; d.text((cx + math.sin(a) * (r - 85), cy - math.cos(a) * (r - 85)), str(n), font=ImageFont.truetype(SERIF, 52), fill=(40, 34, 30), anchor="mm")
    sec = (7 + t) / 60 * 2 * math.pi
    hh = (3 + 7 / 60) / 12 * 2 * math.pi; mm = 7 / 60 * 2 * math.pi
    for a, L, wd, col in ((hh, 150, 16, (30, 28, 26)), (mm, 220, 10, (30, 28, 26)), (sec, 240, 4, (180, 40, 30))): d.line([(cx, cy), (cx + math.sin(a) * L, cy - math.cos(a) * L)], fill=col, width=wd)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(180, 40, 30))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([cx - r + 40, cy - r + 30, cx + 40, cy - 60], fill=(255, 255, 255, 40)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(20)))
    z = 1.0 + 0.08 * t / 4; cw, ch = W / z, H / z; cyy = min(max(1000, ch / 2), H - ch / 2)
    return im.resize((W, H), Image.LANCZOS, box=(540 - cw / 2, cyy - ch / 2, 540 + cw / 2, cyy + ch / 2))
def subtitle(o, T, words):
    started = [i for i, x in enumerate(words) if x[1] - 0.05 <= T]
    if not started: return
    idx = started[-1]
    if T > words[idx][2] + 0.8: return
    groups = [(0, 4), (4, 8), (8, 13), (13, 18), (18, 22)]
    g = next((g for g in groups if g[0] <= idx < g[1]), (idx, idx + 1)); chunk = words[g[0]:min(g[1], idx + 1)]
    txt = " ".join(x[0].replace("...", "") for x in chunk)
    d = ImageDraw.Draw(o); f = ImageFont.truetype(SANS, 54)
    d.text((W / 2 + 3, 1653), txt, font=f, fill=(0, 0, 0, 150), anchor="mm"); d.text((W / 2, 1650), txt, font=f, fill=(245, 245, 245), anchor="mm")
def title(o, T):
    a = max(0, min(1, (T - 0.3) / 0.8)) * max(0, min(1, (3.2 - T) / 0.6))
    if a <= 0: return
    lay = Image.new("RGBA", o.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((W / 2, 300), "1964", font=ImageFont.truetype(SERIF, 120), fill=(240, 230, 210, int(255 * a)), anchor="mm")
    d.line([(W / 2 - 120, 390), (W / 2 + 120, 390)], fill=(240, 230, 210, int(200 * a)), width=3)
    d.text((W / 2, 440), "SAN DIEGO, CALIFORNIA", font=ImageFont.truetype(SANS, 34), fill=(240, 230, 210, int(220 * a)), anchor="mm")
    o.alpha_composite(lay)
if __name__ == "__main__":
    import json
    words = json.load(open("/home/claude/pro/words.json")); END = float(sys.argv[1]); CUT = words[[x[0].lower().strip('.') for x in words].index("he")][1] - 0.15
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "/home/claude/pro/vo.wav",
                          "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "/home/claude/pro/StyleDemo_Documentary.mp4"], stdin=subprocess.PIPE)
    for fr in range(int(END * FPS)):
        T = fr / FPS
        o = shot1(T) if T < CUT else shot2(T - CUT)
        if T >= CUT and T - CUT < 0.5: o = Image.blend(shot1(T).convert("RGB"), o.convert("RGB"), (T - CUT) / 0.5).convert("RGBA")   # slow crossfade
        if T < 0.6: o = Image.blend(Image.new("RGB", (W, H)), o.convert("RGB"), T / 0.6).convert("RGBA")   # fade in
        title(o, T); subtitle(o, T, words)
        p.stdin.write(o.convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print("ok")
