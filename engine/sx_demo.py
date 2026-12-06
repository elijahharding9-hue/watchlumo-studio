"""5s demo in the Stickadox-like look: black round heads, big white eyes, orange hoodie, moody navy night scenes, soft glow rings."""
import math, subprocess, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, FPS, K = 1080, 1920, 30, 2
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
HOOD, HOOD_D, HEAD = (226, 92, 52), (180, 64, 38), (14, 14, 20)
def P(v): return int(v * K)
def grad(top, bot):
    im = Image.new("RGB", (W * K, H * K)); d = ImageDraw.Draw(im)
    for y in range(0, H * K, 4): u = y / (H * K); d.rectangle([0, y, W * K, y + 4], fill=tuple(int(top[i] + (bot[i] - top[i]) * u) for i in range(3)))
    return im.convert("RGBA")
def glow(im, draw_fn, blur, strength=1):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(lay))
    g = lay.filter(ImageFilter.GaussianBlur(P(blur)))
    for _ in range(strength): im.alpha_composite(g)
    im.alpha_composite(lay)
def stars(d, n, seed, t):
    rr = random.Random(seed)
    for k in range(n):
        x, y, r = rr.uniform(0, W), rr.uniform(0, H * 0.6), rr.uniform(1, 3); a = int(120 + 120 * (0.5 + 0.5 * math.sin(t * 2 + k)))
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(200, 210, 255, a))
def skyline(d, base, seed=2, col=(20, 26, 58), win=(255, 210, 120)):
    rr = random.Random(seed); x = -10
    while x < W:
        bw = rr.randint(70, 150); bh = rr.randint(250, 650); d.rectangle([P(x), P(base - bh), P(x + bw), P(base)], fill=col)
        for wy in range(base - bh + 30, base - 20, 34):
            for wx in range(x + 12, x + bw - 14, 24):
                if rr.random() < 0.35: d.rectangle([P(wx), P(wy), P(wx + 10), P(wy + 14)], fill=win)
        x += bw + rr.randint(4, 20)
def face(d, cx, cy, r, look=(0, 0), mood="calm", blink=False):
    for sg in (-1, 1):   # big white oval eyes with small black pupils, white brows
        ex, ey = cx + sg * r * 0.36, cy - r * 0.05; ew, eh = r * 0.2, r * 0.26
        if blink: d.line([(P(ex - ew), P(ey)), (P(ex + ew), P(ey))], fill=(255, 255, 255), width=P(r * 0.05)); continue
        d.ellipse([P(ex - ew), P(ey - eh), P(ex + ew), P(ey + eh)], fill=(255, 255, 255))
        pr = r * 0.09; px, py = ex + look[0] * ew * 0.45, ey + look[1] * eh * 0.45
        d.ellipse([P(px - pr), P(py - pr), P(px + pr), P(py + pr)], fill=HEAD)
        by = ey - eh - r * 0.12; tilt = {"calm": 0, "shock": -0.06, "worried": 0.08}[mood] * r
        d.line([(P(ex - ew), P(by + sg * tilt)), (P(ex + ew), P(by - sg * tilt))], fill=(255, 255, 255), width=P(r * 0.06))
    my = cy + r * 0.45
    if mood == "shock": d.ellipse([P(cx - r * 0.1), P(my - r * 0.12), P(cx + r * 0.1), P(my + r * 0.14)], fill=(255, 255, 255))
    elif mood == "worried": d.arc([P(cx - r * 0.18), P(my - r * 0.05), P(cx + r * 0.18), P(my + r * 0.2)], 200, 340, fill=(255, 255, 255), width=P(r * 0.05))
    else: d.arc([P(cx - r * 0.2), P(my - r * 0.18), P(cx + r * 0.2), P(my + r * 0.08)], 20, 160, fill=(255, 255, 255), width=P(r * 0.05))
def character(im, x, fy, s, t, mood="calm", look=(0, 0), ring=None, hood=HOOD):
    """Black round head, orange hoodie torso, thin black legs, rim glow from the city light."""
    d = ImageDraw.Draw(im); br = 3 * math.sin(t * 1.8) * s
    hipy = fy - 300 * s; d.line([(P(x - 25 * s), P(hipy)), (P(x - 40 * s), P(fy))], fill=HEAD, width=P(14 * s)); d.line([(P(x + 25 * s), P(hipy)), (P(x + 40 * s), P(fy))], fill=HEAD, width=P(14 * s))
    for sg in (-1, 1): d.ellipse([P(x + sg * 40 * s - 30 * s), P(fy - 12 * s), P(x + sg * 40 * s + 30 * s), P(fy + 12 * s)], fill=(240, 240, 240))
    top = fy - 560 * s + br
    d.rounded_rectangle([P(x - 85 * s), P(top), P(x + 85 * s), P(hipy + 20 * s)], radius=P(55 * s), fill=hood)
    d.rounded_rectangle([P(x - 87 * s), P(hipy - 25 * s), P(x + 87 * s), P(hipy + 22 * s)], radius=P(16 * s), fill=tuple(c - 40 for c in hood))
    for sg in (-1, 1):   # sleeves with elbows bent down, black hands
        d.line([(P(x + sg * 78 * s), P(top + 40 * s)), (P(x + sg * 100 * s), P(top + 160 * s)), (P(x + sg * 95 * s), P(top + 250 * s))], fill=hood, width=P(42 * s), joint="curve")
        d.ellipse([P(x + sg * 95 * s - 20 * s), P(top + 245 * s), P(x + sg * 95 * s + 20 * s), P(top + 285 * s)], fill=HEAD)
    hr = 125 * s; hy = top - hr * 0.85
    if ring: glow(im, lambda dd: dd.ellipse([P(x - hr - 10 * s), P(hy - hr - 10 * s), P(x + hr + 10 * s), P(hy + hr + 10 * s)], outline=ring, width=P(9 * s)), 14 * s)
    d = ImageDraw.Draw(im); d.ellipse([P(x - hr), P(hy - hr), P(x + hr), P(hy + hr)], fill=HEAD)
    face(d, x, hy, hr, look, mood, blink=(t % 3.2) < 0.12)
def bubble(im, x, y, txt, sz, a=1.0):
    if a <= 0: return
    f = ImageFont.truetype(BOLD, P(sz)); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tw = d.textlength(txt, font=f) / K; w2, h2 = tw / 2 + 34, sz * 0.85 + 14; sc = 0.6 + 0.4 * a
    d.rounded_rectangle([P(x - w2 * sc), P(y - h2 * sc), P(x + w2 * sc), P(y + h2 * sc)], radius=P(h2 * sc), fill=(20, 30, 70, int(200 * a)), outline=(140, 200, 255, int(255 * a)), width=P(4))
    for k, rr in enumerate((12, 8)): d.ellipse([P(x - 30 - k * 26 - rr), P(y + h2 * sc + 12 + k * 22 - rr), P(x - 30 - k * 26 + rr), P(y + h2 * sc + 12 + k * 22 + rr)], outline=(140, 200, 255, int(255 * a)), width=P(4))
    d.text((P(x), P(y)), txt, font=ImageFont.truetype(BOLD, P(sz * sc)), fill=(235, 245, 255, int(255 * a)), anchor="mm")
    g = lay.filter(ImageFilter.GaussianBlur(P(8))); im.alpha_composite(g); im.alpha_composite(lay)
def title(im, lines, t, y0=330):
    a = min(1, t / 0.35)
    for k, (txt, sz, col) in enumerate(lines):
        y = y0 + k * sz * 1.1
        glow(im, lambda d, txt=txt, sz=sz, col=col, y=y: d.text((P(540), P(y)), txt, font=ImageFont.truetype(BOLD, P(sz * (1 + 0.15 * (1 - a)))), fill=col + (int(255 * a),), anchor="mm"), 10)
# ---------------------------------------------------------------- shots
def shotA(t):   # close-up: head fills the screen, cyan glow ring, thoughts appear around him
    im = grad((14, 20, 52), (40, 30, 80)); d = ImageDraw.Draw(im); stars(d, 60, 1, t)
    character(im, 540, 2950, 2.6, t, mood="calm" if t < 1.2 else "shock", look=(math.sin(t * 2) * 0.8, -0.3), ring=(90, 220, 255))
    for k, (x, y, txt) in enumerate(((230, 760, "late again..."), (830, 640, "is it Friday?"), (260, 1180, "...milk?"), (860, 1240, "so tired"))):
        bubble(im, x, y, txt, 40, min(1, max(0, (t - 0.5 - k * 0.3) / 0.25)))
    title(im, [("WHAT IF YOU COULD", 60, (240, 225, 200)), ("HEAR THOUGHTS?", 92, (255, 200, 90))], t, 260)
    return im
def shotB(t):   # wide: night street, he stands in a crowd of silhouettes, a glowing thought over every head
    im = grad((10, 14, 40), (60, 40, 90)); d = ImageDraw.Draw(im); stars(d, 80, 3, t)
    d.ellipse([P(800), P(220), P(900), P(320)], fill=(235, 235, 255)); skyline(d, 1250, 5, (24, 30, 66)); skyline(d, 1300, 9, (16, 20, 48))
    d.rectangle([0, P(1300), P(W), P(H)], fill=(22, 24, 44))
    for k in range(8):
        x = 70 + k * 135; s = 0.55 + 0.05 * (k % 2)
        if k == 4: continue
        character(im, x, 1700 + (k % 2) * 40, s, t + k, hood=[(70, 80, 120), (90, 70, 110), (60, 90, 110)][k % 3])
    character(im, 600, 1820, 0.8, t, mood="shock", look=(0, -0.8), ring=(255, 120, 80))
    rr = random.Random(7)
    for k in range(7):
        x = 70 + [0, 1, 2, 3, 5, 6, 7][k] * 135; bubble(im, x, 1050 - (k % 2) * 90, rr.choice(["ugh", "lol", "?!", "hmm", "rent...", "zzz", "late"]), 34, min(1, max(0, (t - k * 0.12) / 0.2)))
    title(im, [("NOT 1 PERSON.", 84, (240, 225, 200))], t - 0.6 if t > 0.6 else 0.0001, 330) if t > 0.6 else None
    return im
CUT, END = 2.35, 5.3
if __name__ == "__main__":
    import sys
    if sys.argv[1] == "stills":
        a = shotA(1.8).convert("RGB").resize((540, 960)); b = shotB(1.5).convert("RGB").resize((540, 960))
        s = Image.new("RGB", (1080, 960)); s.paste(a, (0, 0)); s.paste(b, (540, 0)); s.save("/tmp/sx.png"); raise SystemExit
    out = "/home/claude/th/StyleDemo_StickadoxLook.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "/home/claude/th/vo.wav", "-filter_complex", "[1:a]atrim=0:5.3,afade=t=out:st=5.0:d=0.3,loudnorm=I=-15[a]", "-map", "0:v", "-map", "[a]",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-t", str(END), out], stdin=subprocess.PIPE)
    for fr in range(int(END * FPS)):
        T = fr / FPS; im = shotA(T) if T < CUT else shotB(T - CUT)
        z = 1 + 0.05 * ((T if T < CUT else T - CUT) / 2.5); cw, ch = W * K / z, H * K / z
        o = im.resize((W, H), Image.LANCZOS, box=((W * K - cw) / 2, (H * K - ch) / 2, (W * K + cw) / 2, (H * K + ch) / 2)).convert("RGB")
        p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait(); print("ok")
