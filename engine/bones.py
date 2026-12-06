"""What if your bones disappeared for 10 seconds? 35s, Look 2.0 + X-ray, playbook rule 23 (hook text 2s, timer motif). Brady J."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look2 as L
from look2 import stick, bigface, tagtext, add_light, shaft, grade, vignette, dof, blank, HEAD, WHITE, SHIRT, MINT, LOW
from sx import W, H, FPS, K, P, lerp, ease, eout, grad, D, glow, font, camera, zoom_through, debris, burst, ring_wave, title
JOB = os.environ.get("SXJOB", "/home/claude/bones")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 1.6
XR = (120, 220, 255); CREAM = (240, 225, 200); PINK = (255, 140, 170)
SETS = {}
def cached(key, fn, blur=0):
    if key not in SETS:
        im = fn(); grade(im); vignette(im); SETS[key] = im
    if blur:
        k2 = (key, blur)
        if k2 not in SETS: SETS[k2] = dof(SETS[key], blur)
        return SETS[k2].copy()
    return SETS[key].copy()
def xray_bg():
    im = Image.new("RGBA", (W * K, H * K)); im.paste(grad((4, 14, 30), (2, 6, 16))); d = D(im)
    for y in range(0, H, 60): d.line([(0, P(y)), (P(W), P(y))], fill=(20, 50, 80, 90), width=P(2))
    for x in range(0, W, 60): d.line([(P(x), 0), (P(x), P(H))], fill=(20, 50, 80, 90), width=P(2))
    add_light(im, 540, 900, 700, (40, 120, 200), 0.6); return im
def street(): return L.street_dusk()
def bedroom(): return L.bedroom_sunset()
# ---------------- body / skeleton (front view, centred at x, feet at fy, scale s ~ 1 = 1300px tall)
def silhouette(im, x, fy, s, a=90):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = D(lay); c = (120, 200, 255, a); top = fy - 1300 * s
    d.ellipse([P(x - 95 * s), P(top), P(x + 95 * s), P(top + 220 * s)], fill=c); d.rounded_rectangle([P(x - 170 * s), P(top + 250 * s), P(x + 170 * s), P(top + 720 * s)], radius=P(90 * s), fill=c)
    for sg in (-1, 1):
        d.rounded_rectangle([P(x + sg * 175 * s - 45 * s), P(top + 270 * s), P(x + sg * 175 * s + 45 * s), P(top + 760 * s)], radius=P(45 * s), fill=c)
        d.rounded_rectangle([P(x + sg * 75 * s - 60 * s), P(top + 700 * s), P(x + sg * 75 * s + 60 * s), P(fy)], radius=P(55 * s), fill=c)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(P(6))))
def skeleton(im, x, fy, s, a=1.0, gone=0.0, col=XR, extra=False):
    """gone 0..1: bones dissolve from the feet up into particles."""
    top = fy - 1300 * s; lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = D(lay); cc = col + (int(255 * a),); w = P(16 * s)
    cut = fy - (fy - top + 100) * gone
    def bone(p0, p1, ww=1.0):
        (x0, y0), (x1, y1) = p0, p1
        if min(y0, y1) > cut: return
        if max(y0, y1) > cut:
            f = (cut - y0) / (y1 - y0 + 1e-6) if y1 > y0 else (cut - y1) / (y0 - y1 + 1e-6)
            if y1 > y0: x1, y1 = x0 + (x1 - x0) * f, cut
            else: x0, y0 = x1 + (x0 - x1) * f, cut
        d.line([(P(x0), P(y0)), (P(x1), P(y1))], fill=cc, width=int(w * ww))
        for px, py in ((x0, y0), (x1, y1)): d.ellipse([P(px) - w * ww * 0.7, P(py) - w * ww * 0.7, P(px) + w * ww * 0.7, P(py) + w * ww * 0.7], fill=cc)
    if top + 200 * s < cut:
        d.ellipse([P(x - 85 * s), P(top + 10 * s), P(x + 85 * s), P(top + 190 * s)], outline=cc, width=w)
        for sg in (-1, 1): d.ellipse([P(x + sg * 35 * s - 22 * s), P(top + 80 * s), P(x + sg * 35 * s + 22 * s), P(top + 120 * s)], fill=cc)
    for k in range(9): bone((x, top + 210 * s + k * 55 * s), (x, top + 250 * s + k * 55 * s), 1.1)
    for k in range(6):
        y = top + 300 * s + k * 55 * s
        if y < cut:
            for sg in (-1, 1): d.arc([P(x - 150 * s), P(y - 30 * s), P(x + 150 * s), P(y + 60 * s)], 200 if sg < 0 else 270, 270 if sg < 0 else 340, fill=cc, width=int(w * 0.7))
    bone((x - 140 * s, top + 280 * s), (x + 140 * s, top + 280 * s))
    bone((x - 90 * s, top + 720 * s), (x + 90 * s, top + 720 * s), 1.3)
    for sg in (-1, 1):
        sx = x + sg * 150 * s; bone((sx, top + 290 * s), (sx + sg * 30 * s, top + 520 * s)); bone((sx + sg * 30 * s, top + 520 * s), (sx + sg * 40 * s, top + 740 * s))
        hx = x + sg * 75 * s; bone((hx, top + 740 * s), (hx, top + 1010 * s), 1.2); bone((hx, top + 1010 * s), (hx, fy - 40 * s), 1.1); bone((hx, fy - 30 * s), (hx + sg * 50 * s, fy), 0.9)
    if extra:
        ex, ey = x + 190 * s, top + 600 * s; d.line([(P(ex), P(ey)), (P(ex + 60 * s), P(ey + 150 * s))], fill=LOW + (255,), width=w)
    glow(im, lambda dd: dd.bitmap((0, 0), lay.split()[3], fill=col + (200,)), 10, 1); im.alpha_composite(lay)
    if extra: add_light(im, x + 220 * s, top + 680 * s, 160 * s, LOW, 0.9)
    return cut
def particles(im, x, cut, s, t, n=40, col=XR):
    rr = random.Random(int(t * 30)); d = D(im)
    for k in range(n):
        px = x + rr.uniform(-200, 200) * s; py = cut + rr.uniform(-40, 120) * s - (t * 300 % 200)
        r = rr.uniform(3, 9); d.ellipse([P(px - r), P(py - r), P(px + r), P(py + r)], fill=col + (rr.randint(80, 220),))
def timer(im, x, y, n, sz=90, col=None):
    c = col or (MINT if n > 3 else LOW); tagtext(im, x, y, f"00:{n:02d}", sz, c)
def secs_left(T): return max(0, 10 - int(T * 10 / max(1, at("second ten") + 0.5)))
def puddle(im, x, fy, s, t):
    d = D(im); d.ellipse([P(x - 220 * s), P(fy - 40 * s), P(x + 220 * s), P(fy + 30 * s)], fill=SHIRT); d.ellipse([P(x + 120 * s), P(fy - 70 * s), P(x + 230 * s), P(fy + 10 * s)], fill=HEAD)
    for sg in (-1, 1): d.ellipse([P(x + 160 * s + sg * 22 * s - 10 * s), P(fy - 45 * s), P(x + 160 * s + sg * 22 * s + 10 * s), P(fy - 25 * s)], fill=WHITE)
    for sg in (-1, 1): d.line([(P(x + sg * 210 * s), P(fy)), (P(x + sg * 300 * s), P(fy + 10 * s))], fill=HEAD, width=P(5 * s))
# ---------------- shots
def s_hook(im, t, u):   # frame 0: X-ray of you, skeleton dissolving from the feet up, timer above; big hook text 2s
    im.paste(cached("xr", xray_bg)); silhouette(im, 540, 1820, 1.0)
    g = min(1, t / 2.0); cut = skeleton(im, 540, 1820, 1.0, 1.0, g); particles(im, 540, cut, 1.0, t)
    timer(im, 540, 380, 10)
    if t < 2.4: title(im, [("YOUR BONES JUST", 84, CREAM), ("DISAPPEARED", 120, LOW)], 1.0, 140)
def s_count(im, t, u):
    im.paste(cached("xr", xray_bg)); n = int(lerp(206, 0, ease(t / 1.2)))
    tagtext(im, 540, 820, f"{n}", 300, XR); tagtext(im, 540, 1060, "BONES", 90, CREAM); timer(im, 540, 380, 9)
def s_drop(im, t, u):
    im.paste(cached("st", street)); k = ease(t / 0.35)
    if k < 1: stick(im, 540, 1560, 1.6 * (1 - 0.7 * k), "shock", (0, -0.3))
    else: puddle(im, 520, 1560, 1.3, t)
    x = 540; tagtext(im, x, 900, "00:08", 80, MINT)
def s_brain(im, t, u):
    im.paste(cached("st", street, 14)); d = D(im)
    glow(im, lambda dd: dd.ellipse([P(300), P(700), P(780), P(1120)], outline=(255, 140, 170, 220), width=P(8)), 14, 1)
    d = D(im); d.ellipse([P(320), P(720), P(760), P(1100)], fill=(240, 120, 150))
    for k in range(7): d.arc([P(340 + k * 40), P(740 + (k % 2) * 60), P(520 + k * 40), P(1000)], 200, 340, fill=(200, 80, 110), width=P(8))
    d.line([(P(540), P(730)), (P(540), P(1090))], fill=(200, 80, 110), width=P(6)); tagtext(im, 540, 1300, "NO SKULL", 80, LOW)
def s_lungs(im, t, u):
    im.paste(cached("xr", xray_bg)); sc = 1 - 0.18 * (0.5 + 0.5 * math.sin(t * 5)) * min(1, t); d = D(im)
    for sg in (-1, 1):
        cx = 540 + sg * 140; glow(im, lambda dd, cx=cx: dd.ellipse([P(cx - 110 * sc), P(800 - 240 * sc), P(cx + 110 * sc), P(800 + 240 * sc)], fill=PINK + (200,)), 12, 1)
    d = D(im); d.line([(P(540), P(450)), (P(540), P(620))], fill=PINK, width=P(30)); timer(im, 540, 380, 7)
    if t < 0.8: skeleton(im, 540, 1820, 1.0, max(0, 0.8 - t))
def s_breath(im, t, u):
    im.paste(cached("st", street, 14)); bigface(im, 540, 1150, 300, "worried", (0, 0.3)); timer(im, 540, 640, 6)
    for k in range(3):
        p = (t * 0.8 + k * 0.33) % 1; D(im).ellipse([P(540 - 30 - p * 80), P(1300 + p * 100), P(540 + 30 + p * 80), P(1340 + p * 140)], fill=(220, 230, 255, int(120 * (1 - p))))
def s_heart(im, t, u):
    im.paste(cached("xr", xray_bg)); beat = (t % 0.75) / 0.75; sc = 1 + 0.15 * max(0, 1 - beat * 5)
    pts = [(540, 1180), (360, 980), (360, 860), (440, 790), (540, 860), (640, 790), (720, 860), (720, 980)]
    glow(im, lambda dd: dd.polygon([(P(540 + (x - 540) * sc), P(950 + (y - 950) * sc)) for x, y in pts], fill=(255, 70, 80)), 18, 2)
    ring_wave(im, 540, 960, beat, 600, (255, 90, 90), 10, 0.7, 1.0); timer(im, 540, 380, 5)
def s_marrow(im, t, u):   # the blood-cell factory shuts down
    im.paste(cached("xr", xray_bg)); d = D(im); stop = min(1, t / 1.5)
    d.rounded_rectangle([P(380), P(700), P(700), P(1300)], radius=P(140), outline=XR + (200,), width=P(10))
    rr = random.Random(3)
    for k in range(int(60 * (1 - stop)) + 4):
        p = ((t * 0.7 + k * 0.137) % 1); x = 540 + rr.uniform(-110, 110) + p * rr.uniform(-300, 300); y = 1000 - p * 700
        d.ellipse([P(x - 16), P(y - 10), P(x + 16), P(y + 10)], fill=(220, 50, 60, int(230 * (1 - stop * p))))
    n = int(lerp(500, 0, stop)); tagtext(im, 540, 1480, f"{n} BILLION / DAY", 70, LOW if stop > 0.6 else CREAM); timer(im, 540, 380, 4)
def s_eight(im, t, u):
    im.paste(cached("st", street)); puddle(im, 520, 1560, 1.5, t); tagtext(im, 540, 900, "00:02", 160, LOW)
def s_cantmove(im, t, u):
    im.paste(cached("st", street, 14)); bigface(im, 540, 1150, 300, "shock", (0, 0), rim=LOW); tagtext(im, 540, 640, "00:01", 110, LOW)
def s_snap(im, t, u):   # flash, bones fly back in, you stand
    im.paste(cached("xr", xray_bg)); k = min(1, t / 0.6)
    if t < 0.12: im.alpha_composite(Image.new("RGBA", im.size, (220, 240, 255, 255))); return
    silhouette(im, 540, 1820, 1.0); skeleton(im, 540, 1820, 1.0, 1.0, 1 - eout(k)); burst(im, 540, 1100, t, 600, (200, 240, 255)); timer(im, 540, 380, 0)
def s_all(im, t, u):
    im.paste(cached("xr", xray_bg)); silhouette(im, 540, 1820, 1.0); skeleton(im, 540, 1820, 1.0, 1.0, 0); tagtext(im, 540, 380, "206", 160, XR)
def s_plusone(im, t, u):
    im.paste(cached("xr", xray_bg)); silhouette(im, 540, 1820, 1.0); skeleton(im, 540, 1820, 1.0, 1.0, 0, extra=True)
    n = "206" if t < 0.35 else "207"; tagtext(im, 540, 380, n, 170, XR if n == "206" else LOW)
    if 0.35 < t < 0.6:
        for dx, c in ((-14, (255, 70, 90)), (14, (80, 200, 255))): D(im).text((P(540 + dx), P(380)), n, font=font(170), fill=c + (170,), anchor="mm")
S = [
    ("your bones just", s_hook, "push", 0.06, (540, 1000), {}),
    ("all two hundred", s_count, "crash", 0.08, (540, 900), {"shake": 4}),
    ("you drop like", s_drop, "push", 0.06, (540, 1400), {"hit": 0.35, "shake": 14}),
    ("your skull's gone", s_brain, "push", 0.08, (540, 900), {"zi": True}),
    ("your ribs vanish", s_lungs, "pull", 0.08, (540, 900), {}),
    ("every breath gets", s_breath, "push", 0.06, (540, 1100), {}),
    ("your heart's a", s_heart, "push", 0.1, (540, 960), {"zi": True}),
    ("your bone marrow", s_marrow, "pull", 0.06, (540, 1000), {}),
    ("second eight", s_eight, "push", 0.08, (540, 1200), {"shake": 4}),
    ("you can't move", s_cantmove, "push", 0.1, (540, 1100), {}),
    ("second ten", s_snap, "crash", 0.12, (540, 1000), {"shake": 12}),
    ("all two hundred and six#1", s_all, "pull", 0.06, (540, 1000), {}),
    ("plus one", s_plusone, "push", 0.14, (720, 900), {"shake": 6}),
]
def ph(p):
    if "#" in p: a, n = p.split("#"); return at(a, int(n))
    return at(p)
SHOTS = [(0.0 if i == 0 else ph(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
GR = {}
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; dur = max(0.1, nxt - st[0]); u = t / dur; ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); st[1](im, t, u)
    h = ex.get("hit", 0.05); sh = ex.get("shake", 0) * max(0, 1 - (t - h) / 0.5) if ex.get("shake") and t >= h else 0
    o = camera(im, u, st[2], st[3], st[4], sh, T, 0)
    if ex.get("zi") and t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    o = o.convert("RGB"); k = int(T * 12) % 6
    if k not in GR: GR[k] = Image.effect_noise((W // 2, H // 2), 40).resize((W, H)).convert("RGB")
    return Image.blend(o, GR[k], 0.035)
def cuts(): return [s[0] for s in SHOTS[1:]]
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.3, 0.85):
                T = s[0] + (nxt - s[0]) * f; tl = frame(T).resize((216, 384)); dd = ImageDraw.Draw(tl)
                dd.rectangle([0, 0, 110, 22], fill=(0, 0, 0)); dd.text((4, 3), f"{i} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 9; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
