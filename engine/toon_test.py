"""Style test: bright outlined toon look (owner's 'burglar who moved furniture' reference). Same opening as See Them Again."""
import math, subprocess, sys, os, random, json
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sx import W, H, FPS, K, P, lerp, ease, eout, grad, D, glow, soft_light, shade, camera, zoom_through, font, title
OL = (34, 26, 38); OW = 6
SKIN = (250, 248, 244); MINT = (90, 225, 170)
def R(d, x0, y0, x1, y1, fill, r=0, w=OW): d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(r), fill=fill, outline=OL, width=P(w))
def E(d, x, y, rx, ry, fill, w=OW): d.ellipse([P(x - rx), P(y - ry), P(x + rx), P(y + ry)], fill=fill, outline=OL, width=P(w))
def PL(d, pts, fill, w=OW): d.polygon([(P(a), P(b)) for a, b in pts], fill=fill, outline=OL, width=P(w))
def LN(d, pts, col, w): d.line([(P(a), P(b)) for a, b in pts], fill=col, width=P(w), joint="curve")
def limb(d, pts, w=11):
    LN(d, pts, OL, w)
    for a, b in (pts[0], pts[-1]): d.ellipse([P(a - w * 0.5), P(b - w * 0.5), P(a + w * 0.5), P(b + w * 0.5)], fill=OL)
BGC = {}
def kitchen():
    if "k" in BGC: return BGC["k"].copy()
    im = Image.new("RGBA", (W * K, H * K), (255, 255, 255, 255)); d = D(im)
    VX, VY, WALL_B = 540, 760, 1180
    # back wall: warm yellow wallpaper with a soft stripe
    R(d, -20, -20, W + 20, WALL_B, (250, 214, 92), 0, 0)
    for x in range(0, W, 60): d.rectangle([P(x), 0, P(x + 22), P(WALL_B)], fill=(244, 202, 78))
    # ceiling strip + hanging lamp
    R(d, -20, -20, W + 20, 120, (236, 238, 245), 0, OW)
    LN(d, [(540, 120), (540, 260)], OL, 6); PL(d, [(450, 330), (630, 330), (590, 255), (490, 255)], (60, 190, 200)); E(d, 540, 335, 40, 14, (255, 250, 210), 4)
    # window with sky and houses
    R(d, 600, 320, 960, 700, (255, 255, 255), 10, 8); R(d, 625, 345, 935, 675, (150, 210, 250), 4, 4)
    for k, (x, c) in enumerate(((650, (240, 130, 110)), (760, (120, 170, 230)), (860, (250, 200, 120)))):
        R(d, x, 560, x + 90, 675, c, 4, 4); PL(d, [(x - 8, 562), (x + 98, 562), (x + 45, 515)], (200, 80, 70), 4); R(d, x + 30, 600, x + 60, 640, (255, 250, 200), 2, 3)
    LN(d, [(780, 345), (780, 675)], OL, 6); LN(d, [(625, 510), (935, 510)], OL, 6)
    d.rectangle([P(610), P(330), P(700), P(470)], fill=(230, 80, 80));
    for k in range(4):
        for j in range(5):
            if (k + j) % 2: d.rectangle([P(610 + k * 22.5), P(330 + j * 28), P(632 + k * 22.5), P(358 + j * 28)], fill=(255, 255, 255))
    # framed pictures + wall phone
    for x, y, c in ((120, 300, (120, 200, 230)), (300, 260, (250, 150, 160)), (230, 450, (150, 220, 150))):
        R(d, x, y, x + 120, y + 140, (255, 250, 240), 6, 5); R(d, x + 16, y + 16, x + 104, y + 124, c, 3, 3); E(d, x + 60, y + 60, 22, 22, (255, 255, 255), 3)
    R(d, 470, 470, 540, 600, (220, 60, 60), 10, 5); LN(d, [(505, 600), (500, 700), (520, 760)], OL, 4)
    # counters + cabinets (teal) along the back wall
    R(d, -20, 860, 420, WALL_B + 30, (70, 190, 190), 8, 7); R(d, -30, 830, 440, 880, (240, 240, 235), 8, 7)
    for x in (20, 220): R(d, x, 920, x + 160, 1140, (90, 210, 205), 8, 5); E(d, x + 140, 1030, 9, 9, (240, 240, 240), 3)
    # fridge
    R(d, 820, 720, 1060, WALL_B + 40, (180, 230, 245), 30, 8); LN(d, [(820, 900), (1060, 900)], OL, 6); R(d, 840, 940, 860, 1060, (240, 240, 245), 8, 4)
    for x, y, c in ((880, 760, (255, 230, 90)), (960, 980, (250, 140, 160)), (900, 1040, (140, 220, 150))): R(d, x, y, x + 60, y + 50, c, 4, 3)
    # perspective checker floor
    fl = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0)); fd = D(fl)
    rows = [WALL_B]; y = WALL_B; step = 38
    while y < H + 400: y += step; step *= 1.26; rows.append(y)
    def xat(xb, yy):  # line from vanishing point through (xb, H) evaluated at yy
        return VX + (xb - VX) * (yy - VY) / (H - VY)
    cols = [VX + c * 150 for c in range(-24, 25)]
    for i in range(len(rows) - 1):
        for j in range(len(cols) - 1):
            y0, y1 = rows[i], rows[i + 1]
            q = [(xat(cols[j], y0), y0), (xat(cols[j + 1], y0), y0), (xat(cols[j + 1], y1), y1), (xat(cols[j], y1), y1)]
            fd.polygon([(P(a), P(b)) for a, b in q], fill=(40, 170, 180) if (i + j) % 2 else (240, 246, 244))
    im.alpha_composite(fl); d = D(im); LN(d, [(-20, WALL_B), (W + 20, WALL_B)], OL, 7)
    # warm window light falling on the floor
    soft_light(im, 760, 1450, 520, (255, 230, 170), 70); soft_light(im, 540, 340, 300, (255, 250, 210), 80)
    # paper grain
    rr = random.Random(3); g = Image.effect_noise((W * K // 2, H * K // 2), 22).resize((W * K, H * K)).convert("L")
    im = Image.composite(im, Image.blend(im, Image.new("RGBA", im.size, (90, 70, 60, 255)), 0.06), g.point(lambda v: 255 if v > 118 else 0))
    BGC["k"] = im; return im.copy()
def toon(im, x, fy, s, t, top=(240, 120, 70), hair=None, face="smile", look=(0, 0), arms="down", glasses=False, blink=0.0):
    d = D(im); hr = 105 * s; hip = fy - 230 * s; sh = hip - 200 * s; hy = sh - hr * 0.95; bob = 3 * s * math.sin(t * 2)
    for sg in (-1, 1): limb(d, [(x + sg * 30 * s, hip), (x + sg * 34 * s, fy - 6 * s)], 11 * s); E(d, x + sg * 42 * s, fy, 30 * s, 13 * s, (255, 255, 255), 4 * s)
    R(d, x - 78 * s, sh + bob, x + 78 * s, hip + 18 * s, top, 40 * s, OW * s)
    if arms == "down":
        for sg in (-1, 1): limb(d, [(x + sg * 70 * s, sh + 40 * s + bob), (x + sg * 100 * s, sh + 150 * s), (x + sg * 92 * s, hip + 10 * s)], 10 * s)
    elif arms == "mug":
        limb(d, [(x - 70 * s, sh + 40 * s + bob), (x - 100 * s, sh + 150 * s), (x - 92 * s, hip + 10 * s)], 10 * s)
        limb(d, [(x + 70 * s, sh + 40 * s + bob), (x + 120 * s, sh + 110 * s), (x + 60 * s, sh + 70 * s)], 10 * s)
        R(d, x + 30 * s, sh + 20 * s, x + 90 * s, sh + 90 * s, (240, 90, 90), 10 * s, 5 * s); LN(d, [(x + 92 * s, sh + 40 * s), (x + 112 * s, sh + 50 * s), (x + 92 * s, sh + 72 * s)], OL, 5 * s)
    face_draw(im, x, hy + bob, hr, t, hair, face, look, glasses, blink)
    return (x, hy + bob, hr)
def face_draw(im, x, hy, hr, t, hair=None, face="smile", look=(0, 0), glasses=False, blink=0.0):
    d = D(im); s = hr / 105
    if hair == "bun": E(d, x, hy - hr * 1.0, hr * 0.38, hr * 0.32, (120, 70, 50), OW * s)
    E(d, x, hy, hr, hr, SKIN, OW * s)
    if hair == "bun": d.chord([P(x - hr), P(hy - hr), P(x + hr), P(hy + hr * 0.2)], 190, 350, fill=(120, 70, 50), outline=OL, width=P(OW * s))
    if hair == "spiky":
        PL(d, [(x - hr * 0.9, hy - hr * 0.35), (x - hr * 0.7, hy - hr * 1.15), (x - hr * 0.35, hy - hr * 0.85), (x - hr * 0.1, hy - hr * 1.25), (x + hr * 0.2, hy - hr * 0.88), (x + hr * 0.55, hy - hr * 1.15), (x + hr * 0.6, hy - hr * 0.75), (x + hr * 0.95, hy - hr * 0.6), (x + hr * 0.7, hy - hr * 0.35)], (150, 90, 60), OW * s)
    ex, ey = hr * 0.34, hy - hr * 0.05; lx, ly = look[0] * hr * 0.06, look[1] * hr * 0.05
    bl = (t + blink) % 3.4 < 0.12
    for sg in (-1, 1):
        if glasses: E(d, x + sg * ex, ey, hr * 0.27, hr * 0.27, None, 5 * s)
        if bl: LN(d, [(x + sg * ex - hr * 0.09, ey), (x + sg * ex + hr * 0.09, ey)], OL, 5 * s)
        else: d.ellipse([P(x + sg * ex + lx - hr * 0.075), P(ey + ly - hr * 0.075), P(x + sg * ex + lx + hr * 0.075), P(ey + ly + hr * 0.075)], fill=OL)
        LN(d, [(x + sg * ex - hr * 0.13, ey - hr * 0.33 + (sg * hr * 0.03 if face == "smug" else 0)), (x + sg * ex + hr * 0.13, ey - hr * 0.35)], OL, 5 * s)
    if glasses: LN(d, [(x - ex + hr * 0.27, ey), (x + ex - hr * 0.27, ey)], OL, 5 * s)
    my = hy + hr * 0.45
    if face == "smile": d.arc([P(x - hr * 0.22), P(my - hr * 0.2), P(x + hr * 0.22), P(my + hr * 0.1)], 20, 160, fill=OL, width=P(5 * s))
    elif face == "shock": E(d, x, my, hr * 0.1, hr * 0.13, (60, 30, 40), 4 * s)
    elif face == "smug": LN(d, [(x - hr * 0.18, my), (x + hr * 0.12, my - hr * 0.06)], OL, 5 * s)
def number(im, x, y, txt, sz, a=1.0):
    f = font(sz); col = MINT + (int(255 * a),)
    glow(im, lambda dd: dd.text((P(x), P(y)), txt, font=f, fill=col, anchor="mm"), 16, 1)
    D(im).text((P(x), P(y)), txt, font=f, fill=col, anchor="mm", stroke_width=P(7), stroke_fill=OL + (int(255 * a),))
def subtitle(o, T, words):
    cur = [w for w in words if w[1] - 0.05 <= T <= w[2] + 0.25]
    if not cur: return
    d = ImageDraw.Draw(o); txt = cur[-1][0].strip('".,?:')
    d.text((540, 1420), txt, font=ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 78), fill=(255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(20, 16, 24))
from PIL import ImageFont
JOB = "/home/claude/seeagain"; WORDS = json.load(open(f"{JOB}/words_toon.json"))
T2 = [w[1] for w in WORDS if w[0].lower().startswith("your")][0] - 0.1; DUR = WORDS[-1][2] + 0.8
TICK = WORDS[-1][2] + 0.1
def frame(T):
    im = kitchen()
    if T < T2:
        t = T; toon(im, 230, 1700, 0.95, t, (240, 120, 70), "spiky", "shock" if t > 1.3 else "smile", (1, -0.4), glasses=True)
        hx, hy, hr = toon(im, 640, 1580, 1.05, t, (60, 170, 160), "bun", "smile", (-0.6, 0.2), "mug", blink=1.1)
        if t > 1.0: number(im, hx, hy - hr - 80, "4,112", 96, min(1, (t - 1.0) / 0.4))
        o = camera(im, T / T2, "push", 0.09, (540, 1200), 0, T)
    else:
        t = T - T2; im = im.resize((int(W * K * 1.6), int(H * K * 1.6))).crop((int(W * K * 0.45), int(H * K * 0.15), int(W * K * 0.45) + W * K, int(H * K * 0.15) + H * K)).filter(ImageFilter.GaussianBlur(P(4)))
        d = D(im); R(d, 300, 1300, 780, 2100, (60, 170, 160), 160, 9)
        face_draw(im, 540, 1020, 300, t, "bun", "smile", (0.2, -0.1), blink=0.6)
        n = "4,112" if T < TICK else "4,111"; number(im, 540, 470, n, 170)
        if T >= TICK: number(im, 780, 600, "-1", 80);
        sh = 8 * max(0, 1 - (T - TICK) / 0.4) if T >= TICK else 0
        o = camera(im, t / (DUR - T2), "pull", 0.06, (540, 900), sh, T)
        if t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    o = o.convert("RGB"); subtitle(o, T, WORDS); return o
if __name__ == "__main__":
    if sys.argv[1] == "one":
        for T in sys.argv[2:]: frame(float(T)).save(f"{JOB}/t_{T}.png")
    else:
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", sys.argv[1]], stdin=subprocess.PIPE)
        for fr in range(int(DUR * FPS)): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); print("ok", DUR)
