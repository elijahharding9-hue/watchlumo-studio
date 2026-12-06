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
    title(im, [("YOU JUST FROZE", 80, CREAM), ("THE ENTIRE WORLD", 96, ICE)], 1.0, 330)
def s_birds(im, t, u):
    im.paste(cached("st", L.street_dusk, frozen=True)); birds(im, t, True, 800)
def s_raindrop(im, t, u):  # extreme close-up: a raindrop hanging an inch from your eye
    im.paste(cached("st", L.street_dusk, 16, True)); bigface(im, 300, 1250, 360, "shock", (1, -0.1), rim=ICE)
    glow(im, lambda dd: dd.ellipse([P(760), P(1020), P(880), P(1180)], fill=(200, 230, 255, 230)), 10, 1)
    d = D(im); d.polygon([(P(820), P(960)), (P(770), P(1060)), (P(870), P(1060))], fill=(200, 230, 255, 230)); d.ellipse([P(790), P(1050), P(830), P(1090)], fill=WHITE)
def ticking(t, a0, a1, dur): return int(lerp(a0, a1, min(1, max(0, t) / dur)))
def s_number(im, t, u):   # a number fades in above your head: 16
    im.paste(cached("st", L.street_dusk, frozen=True)); x, y, r = stick(im, 540, 1560, 1.6, "worried", (0, -1), rim=ICE)
    a = min(1, t / 0.6); add_light(im, x, y - r - 90, 160, MINT, 0.5 * a); tagtext(im, x, y - r - 90, "16", 110, MINT)
def s_fun(im, t, u):   # you shrug it off and stroll through the frozen street
    im.paste(cached("st", L.street_dusk, frozen=True)); birds(im, t, True)
    stick(im, 300, 1520, 1.0, "calm", (1, 0), rim=ICE); stick(im, 820, 1500, 0.9, "calm", (-1, 0), rim=ICE)
    x, y, r = stick(im, lerp(380, 640, ease(u)), 1640, 1.3, "calm", (1, -0.2), rim=ICE, walk=0.6); tagtext(im, x, y - r - 70, "16", 64, MINT)
def s_kid(im, t, u):   # a sign frozen mid-fall over a kid; you walk in and move him clear
    im.paste(cached("st", L.street_dusk, frozen=True)); d = D(im)
    d.rectangle([P(380), P(1020), P(700), P(1180)], fill=(200, 60, 60)); d.text((P(540), P(1100)), "SALE", font=font(80), fill=WHITE, anchor="mm")
    kx = lerp(540, 880, ease((t - 1.2) / 1.0)); stick(im, kx, 1560, 0.9, "shock", (0, -1), rim=ICE)
    x, y, r = stick(im, lerp(200, kx - 150, ease(t / 1.2)), 1560, 1.4, "calm", (1, 0), rim=ICE, walk=0.5); tagtext(im, x, y - r - 80, "17", 64, MINT)
def s_nobody(im, t, u):  # the world moves again; the kid is safe; you walk away
    im.paste(cached("st", L.street_dusk)); rain(im, False, t); d = D(im)
    yy = min(1480, 1100 + 1600 * t * t); d.rectangle([P(380), P(yy - 80), P(700), P(yy + 80)], fill=(200, 60, 60))
    if t < 0.4: debris(im, t, 540, 1500, 16, 3, (200, 60, 60), 500, 500, 2400, (10, 24))
    stick(im, 880, 1560, 0.9, "shock", (-1, -0.3)); stick(im, 980, 1560, 1.2, "worried", (-1, 0))
    x, y, r = stick(im, lerp(250, 120, u), 1640, 1.1, "calm", (-1, 0), walk=0.5); tagtext(im, x, y - r - 70, "18", 60, MINT)
def s_tests(im, t, u):  # papers pile up; mom frozen mid-call in the doorway
    im.paste(cached("bd", L.bedroom_sunset, frozen=True)); d = D(im); rr = random.Random(5)
    d.rectangle([P(640), P(1420), P(1000), P(1460)], fill=(60, 44, 40))
    for k in range(int(4 + t * 14)): d.rectangle([P(700 - (k % 2) * 6), P(1400 - k * 14), P(940 - (k % 2) * 6), P(1412 - k * 14)], fill=(240, 240, 245), outline=(180, 180, 190))
    x, y, r = stick(im, 540, 1560, 1.3, "calm", (0, 0.6), rim=ICE); tagtext(im, x, y - r - 80, str(ticking(t, 19, 22, 3)), 70, MINT)
def s_sunset(im, t, u):  # a warm, frozen sunset; you sit and watch it for hours
    im.paste(cached("bd", L.bedroom_sunset)); x, y, r = stick(im, 400, 1300, 1.0, "calm", (1, -0.6), sit=True)
    tagtext(im, x, y - r - 60, str(ticking(t, 23, 34, 3)), 60, (255, 200, 90))
def s_keepsup(im, t, u):  # close-up: you smile; the number races up behind your head
    im.paste(cached("st", L.street_dusk, 14, True)); bigface(im, 540, 1220, 300, "calm", (0, 0.2), rim=ICE)
    n = ticking(t, 35, 49, 2.2); tagtext(im, 540, 700, str(n), 160, (255, 200, 90) if n < 45 else LOW)
def s_window(im, t, u):   # walking past a shop window
    im.paste(cached("st", L.street_dusk)); d = D(im)
    d.rectangle([P(140), P(820), P(940), P(1500)], fill=(30, 40, 60)); d.rectangle([P(160), P(840), P(920), P(1480)], fill=(60, 80, 110, 255))
    add_light(im, 540, 1150, 400, (120, 160, 220), 0.4); x = lerp(300, 540, ease(u))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); stick(lay, x + 20, 1440, 1.1, "calm", (-1, 0)); im.alpha_composite(Image.blend(Image.new("RGBA", im.size, (0, 0, 0, 0)), lay, 0.35))
    stick(im, x, 1700, 1.2, "calm", (1, -0.3), walk=0.5)
def old_face(im, x, y, r, t):
    bigface(im, x, y, r, "shock", (0, 0), rim=LOW); d = D(im)
    for sg in (-1, 1): d.chord([P(x + sg * r * 0.55 - r * 0.45), P(y - r * 0.85), P(x + sg * r * 0.55 + r * 0.45), P(y + r * 0.1)], 180 if sg < 0 else 270, 270 if sg < 0 else 360, fill=(210, 210, 215))
    for k in range(3): d.arc([P(x - r * 0.35), P(y - r * 0.75 + k * r * 0.09), P(x + r * 0.35), P(y - r * 0.45 + k * r * 0.09)], 200, 340, fill=(90, 90, 100), width=P(5))
    for sg in (-1, 1): d.arc([P(x + sg * r * 0.55 - r * 0.15), P(y - r * 0.05), P(x + sg * r * 0.55 + r * 0.15), P(y + r * 0.2)], 20, 160, fill=(90, 90, 100), width=P(4))
def s_reflection(im, t, u):  # the glass: an old man stares back, 52 glowing red
    im.paste(cached("st", L.street_dusk, 18)); d = D(im); d.rectangle([0, 0, P(W), P(H)], fill=(20, 30, 50, 120))
    old_face(im, 540, 1220, 320, t); a = min(1, t / 0.5); add_light(im, 540, 660, 260, LOW, 0.7 * a); tagtext(im, 540, 660, "52", 220, LOW)
    if 0.4 < t < 0.6: [D(im).text((P(540 + dx), P(660)), "52", font=font(220), fill=c + (170,), anchor="mm") for dx, c in ((-16, (255, 70, 90)), (16, (80, 200, 255)))]
def s_yourage(im, t, u):
    im.paste(cached("xr", lambda: blank((10, 6, 10)))); add_light(im, 540, 900, 600, (200, 60, 60), 0.5)
    tagtext(im, 540, 640, "52", 300, LOW); tagtext(im, 540, 900, "IT WAS NEVER", 70, CREAM); tagtext(im, 540, 1000, "A COUNTDOWN", 70, CREAM)
    if t > 1.0: tagtext(im, 540, 1180, "IT WAS YOUR AGE", 90, LOW)
def s_choice(im, t, u):
    im.paste(cached("xr", lambda: blank((6, 10, 22)))); d = D(im)
    d.rounded_rectangle([P(60), P(560), P(520), P(1340)], radius=P(36), outline=ICE, width=P(6)); d.rounded_rectangle([P(560), P(560), P(1020), P(1340)], radius=P(36), outline=LOW, width=P(6))
    tagtext(im, 290, 800, "USE IT", 100, ICE); tagtext(im, 790, 760, "NEVER", 100, LOW); tagtext(im, 790, 880, "AGAIN", 100, LOW)
    stick(im, 290, 1260, 0.8, "calm", (0, 0), rim=ICE); stick(im, 790, 1260, 0.8, "worried", (0, 0))
    tagtext(im, 540, 380, "WOULD YOU STILL USE IT?", 66, CREAM); tagtext(im, 540, 1560, "COMMENT BELOW", 64, MINT)
S = [
    ("you just froze", s_hook, "push", 0.05, (540, 960), {"shake": 8, "hit": 0.35}),
    ("birds hang in", s_birds, "pan_r", 0.06, (540, 900), {}),
    ("a raindrop stops", s_raindrop, "push", 0.1, (700, 1100), {}),
    ("then you notice", s_number, "push", 0.08, (540, 1000), {}),
    ("you've got no", s_fun, "pan_r", 0.06, (540, 1300), {}),
    ("later that day", s_kid, "push", 0.06, (540, 1300), {}),
    ("nobody ever knows", s_nobody, "pull", 0.08, (540, 1300), {"shake": 6, "hit": 0.1}),
    ("that night you", s_tests, "push", 0.08, (540, 1300), {}),
    ("by the weekend", s_sunset, "pull", 0.1, (500, 1100), {}),
    ("the number keeps", s_keepsup, "push", 0.08, (540, 1000), {}),
    ("then one morning", s_window, "pan_r", 0.06, (540, 1200), {}),
    ("grey hair wrinkles", s_reflection, "push", 0.12, (540, 1000), {"zi": True, "shake": 6, "hit": 0.4}),
    ("it was never", s_yourage, "pull", 0.06, (540, 900), {}),
    ("so would you", s_choice, "pull", 0.05, (540, 960), {}),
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
