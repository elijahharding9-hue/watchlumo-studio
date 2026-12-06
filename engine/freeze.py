"""What if you could freeze time, but you age a year every second? ~33s, Look 2.0, playbook rule 23, choice ending, Daniel."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look2 as L
from look2 import stick, bigface, tagtext, add_light, grade, vignette, dof, blank, HEAD, WHITE, SHIRT, MINT, LOW
from sx import W, H, FPS, K, P, lerp, ease, eout, grad, D, glow, font, camera, zoom_through, debris, burst, ring_wave, title
JOB = os.environ.get("SXJOB", "/home/claude/freeze")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 2.2
ICE = (150, 210, 255); CREAM = (240, 225, 200)
SETS = {}
def cached(key, fn, blur=0, frozen=False):
    k = (key, blur, frozen)
    if k not in SETS:
        if (key, 0, False) not in SETS:
            im = fn(); grade(im); vignette(im); SETS[(key, 0, False)] = im
        im = SETS[(key, 0, False)].copy()
        if frozen:
            g = ImageOps.grayscale(im.convert("RGB")).convert("RGB"); tint = Image.new("RGB", im.size, (70, 120, 190))
            im = Image.blend(Image.blend(im.convert("RGB"), g, 0.7), tint, 0.25).convert("RGBA")
        if blur: im = dof(im, blur)
        SETS[k] = im
    return SETS[k].copy()
def age_tag(im, x, y, n, sz=70, col=None):
    c = col or (MINT if n < 20 else (255, 200, 90) if n < 30 else LOW); tagtext(im, x, y, f"AGE {n}", sz, c)
def birds(im, t, frozen=True, y0=520):
    d = D(im); rr = random.Random(4)
    for k in range(9):
        x = 120 + k * 110 + rr.uniform(-30, 30) + (0 if frozen else t * 200); y = y0 + rr.uniform(-80, 120); wing = 0.5 if frozen else math.sin(t * 15 + k)
        d.line([(P(x - 30), P(y - 14 * wing)), (P(x), P(y)), (P(x + 30), P(y - 14 * wing))], fill=(20, 20, 30), width=P(6), joint="curve")
def rain(im, frozen=True, t=0):
    d = D(im); rr = random.Random(8)
    for k in range(70):
        x, y = rr.uniform(0, W), rr.uniform(0, H)
        if not frozen: y = (y + t * 1800) % H
        d.line([(P(x), P(y)), (P(x - 4), P(y + 26))], fill=(200, 225, 255, 150), width=P(3))
def fade(t, s=0.3): return max(0.0, min(1.0, t / s))
# ---------------- shots
def s_hook(im, t, u):   # frame 0: the snap; colour drains to frozen blue; birds stop mid-flight
    fr = t > 0.35; im.paste(cached("st", L.street_dusk, frozen=fr)); birds(im, t, fr); rain(im, fr, t)
    x, y, r = stick(im, 540, 1560, 1.6, "shock" if fr else "calm", (0, -0.4), rim=ICE if fr else L.RIM)
    if 0.3 < t < 0.6: ring_wave(im, 600, 1200, (t - 0.3) / 0.3, 900, (220, 240, 255), 14, 1.0, 1.0); im.alpha_composite(Image.new("RGBA", im.size, (220, 240, 255, int(160 * (1 - (t - 0.3) / 0.3)))))
    title(im, [("YOU JUST FROZE", 80, CREAM), ("THE ENTIRE WORLD", 96, ICE)], 1.0, 250)
def s_birds(im, t, u):
    im.paste(cached("st", L.street_dusk, frozen=True)); birds(im, t, True, 800)
def s_raindrop(im, t, u):  # extreme close-up: a raindrop hanging an inch from your eye
    im.paste(cached("st", L.street_dusk, 16, True)); bigface(im, 300, 1250, 360, "shock", (1, -0.1), rim=ICE)
    glow(im, lambda dd: dd.ellipse([P(760), P(1020), P(880), P(1180)], fill=(200, 230, 255, 230)), 10, 1)
    d = D(im); d.polygon([(P(820), P(960)), (P(770), P(1060)), (P(870), P(1060))], fill=(200, 230, 255, 230)); d.ellipse([P(790), P(1050), P(830), P(1090)], fill=WHITE)
def s_number(im, t, u):
    im.paste(cached("st", L.street_dusk, frozen=True)); x, y, r = stick(im, 540, 1560, 1.6, "worried", (0, -1), rim=ICE)
    n = 16 if t < (wt("seventeen") - at("then a number")) else 17; age_tag(im, x, y - r - 90, n, 90)
def s_rule(im, t, u):
    im.paste(cached("xr", lambda: blank((6, 10, 22)))); add_light(im, 540, 900, 600, (60, 110, 200), 0.6)
    tagtext(im, 540, 700, "1 SECOND", 140, ICE); tagtext(im, 540, 880, "=", 110, CREAM); tagtext(im, 540, 1060, "1 YEAR", 150, LOW)
def s_kid(im, t, u):   # a sign frozen mid-fall over a kid; you walk in and pull them clear
    im.paste(cached("st", L.street_dusk, frozen=True)); d = D(im)
    d.rectangle([P(380), P(1020), P(700), P(1180)], fill=(200, 60, 60)); d.text((P(540), P(1100)), "SALE", font=font(80), fill=WHITE, anchor="mm")
    kx = lerp(540, 860, ease((t - 0.6) / 0.8)); stick(im, kx, 1560, 0.9, "shock", (0, -1), rim=ICE)
    x, y, r = stick(im, lerp(220, kx - 140, ease(t / 0.8)), 1560, 1.4, "calm", (1, 0), rim=ICE, walk=0.5); age_tag(im, x, y - r - 80, 19 if t > 1.0 else 18, 64)
def s_tests(im, t, u):  # a blur of paper; you scribble through years of exams
    im.paste(cached("bd", L.bedroom_sunset, frozen=True)); d = D(im); rr = random.Random(5)
    for k in range(int(10 + t * 30)): x, y = rr.uniform(100, 980), rr.uniform(1200, 1500); d.rectangle([P(x - 60), P(y - 40), P(x + 60), P(y + 40)], fill=(240, 240, 245))
    x, y, r = stick(im, 540, 1560, 1.3, "calm", (0, 0.6), rim=ICE); n = int(lerp(20, 26, min(1, t / 1.6))); age_tag(im, x, y - r - 80, n, 70)
    L.add_light(im, 540, 1300, 200, (255, 255, 255), 0.2)
def s_sunset(im, t, u):   # you stand alone in the frozen world, watching a sun that doesn't move
    im.paste(cached("st", L.street_dusk, frozen=True)); n = int(lerp(27, 35, min(1, t / 2.2)))
    x, y, r = stick(im, 540, 1720, 0.7, "calm", (0, -1), rim=ICE); age_tag(im, x, y - r - 60, n, 60)
def s_snap(im, t, u):   # colour floods back, birds fly, rain falls
    k = fade(t, 0.4); im.paste(cached("st", L.street_dusk)); rain(im, False, t); birds(im, t, False)
    x, y, r = stick(im, 540, 1560, 1.6, "worried", (0, -0.4)); d = D(im)
    for sg in (-1, 1): d.arc([P(x - r), P(y - r - 6), P(x + r), P(y + r * 0.2)], 200 if sg < 0 else 270, 270 if sg < 0 else 340, fill=(200, 200, 210), width=P(10))
    if t < 0.3: ring_wave(im, 540, 1100, t / 0.3, 900, (255, 230, 200), 14, 1.0, 1.0)
    age_tag(im, x, y - r - 90, 35, 90)
def s_mom(im, t, u):
    im.paste(cached("bd", L.bedroom_sunset, 14)); bigface(im, 540, 1180, 300, "worried", (0.3, 0), rim=(255, 180, 120)); d = D(im); d.ellipse([P(470), P(780), P(610), P(900)], fill=HEAD)
    if t > 0.6: tagtext(im, 540, 600, "WHO ARE YOU?", 90, CREAM)
def s_choice(im, t, u):
    im.paste(cached("xr", lambda: blank((6, 10, 22)))); d = D(im)
    d.rounded_rectangle([P(60), P(560), P(520), P(1340)], radius=P(36), outline=ICE, width=P(6)); d.rounded_rectangle([P(560), P(560), P(1020), P(1340)], radius=P(36), outline=LOW, width=P(6))
    tagtext(im, 290, 760, "SNAP", 110, ICE); tagtext(im, 290, 900, "AGAIN", 90, ICE); tagtext(im, 790, 760, "NEVER", 100, LOW); tagtext(im, 790, 900, "USE IT", 90, LOW)
    stick(im, 290, 1260, 0.8, "calm", (0, 0), rim=ICE); stick(im, 790, 1260, 0.8, "calm", (0, 0))
    tagtext(im, 540, 380, "WHAT WOULD YOU DO?", 72, CREAM); tagtext(im, 540, 1560, "COMMENT 👇" if False else "COMMENT BELOW", 64, MINT)
S = [
    ("you just froze", s_hook, "push", 0.06, (540, 1200), {"shake": 8, "hit": 0.35}),
    ("birds hang in", s_birds, "pan_r", 0.06, (540, 900), {}),
    ("a raindrop stops", s_raindrop, "push", 0.1, (700, 1100), {}),
    ("then a number", s_number, "pull", 0.08, (540, 1100), {}),
    ("every second the", s_rule, "push", 0.08, (540, 900), {}),
    ("you pull a", s_kid, "pan_r", 0.06, (540, 1300), {}),
    ("you finish every", s_tests, "push", 0.08, (540, 1300), {}),
    ("you just stand", s_sunset, "pull", 0.12, (540, 1200), {}),
    ("you snap", s_snap, "crash", 0.1, (540, 1100), {"shake": 10, "hit": 0.05}),
    ("your mom walks", s_mom, "push", 0.08, (540, 1000), {"zi": True}),
    ("would you snap", s_choice, "pull", 0.05, (540, 960), {}),
]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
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
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
