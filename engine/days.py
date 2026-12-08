"""What if you could see how many days everyone has left? IQ format (rule 46): dark Look 2.0, no subtitles, numbers glowing above heads.
Twist: the mirror, your number counts down to a red 1. Ending: would you still want to see the numbers? Daniel."""
import math, subprocess, sys, json, random, os
os.environ["SXJOB"] = "/home/claude/watchlumo-studio/jobs/2026-12-06-0515"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import lie as Lm
from iq import actor, kitchen, cls, night, street, room, card_bg, kids_at_desks, blank, bgset
from look2 import tagtext, add_light, bigface, HEAD, MINT, RIM
from sx import W, H, FPS, K, P, lerp, ease, eout, D, glow, font, camera, title
JOB = os.environ.get("DJOB", "/home/claude/days")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
END = WORDS[-1][2] + 2.0
GOLD, ORANGE, RED, CREAM, ICE = (255, 205, 90), (255, 140, 60), (255, 50, 60), (240, 225, 200), (150, 210, 255)
def col_for(n): return MINT if n >= 10000 else GOLD if n >= 2000 else ORANGE if n > 1 else RED
def num(im, x, y, n, sz=60, pop=1.0):
    if pop <= 0: return
    c = col_for(n); s = int(sz * (0.6 + 0.4 * min(1, pop)) * (1 + 0.25 * max(0, 1 - pop * 3)))
    add_light(im, x, y, s * 1.8, c, 0.45); tagtext(im, x, y, f"{n:,}", s, c)
def head_num(im, a, n, t, t0=0.0, sz=56, count=False):   # a = (x, hy, hr) from actor(); number floats + bobs above the head
    x, hy, hr = a; p = (t - t0) / 0.35
    if p <= 0: return
    v = int(n * eout(min(1, (t - t0) / 1.0))) if count else n
    num(im, x, hy - hr - 70 + 8 * math.sin(t * 2.5), max(1, v), sz, p)
def dog(im, x, fy, s, t, wag=True):
    d = D(im); tw = math.sin(t * 14) * 25 * s if wag else 0
    d.ellipse([P(x - 110 * s), P(fy - 170 * s), P(x + 90 * s), P(fy - 70 * s)], fill=(150, 100, 60))
    for k in (-80, -40, 30, 70): d.line([(P(x + k * s), P(fy - 90 * s)), (P(x + k * s), P(fy))], fill=(120, 80, 50), width=P(16 * s))
    d.line([(P(x - 105 * s), P(fy - 140 * s)), (P(x - 170 * s), P(fy - 200 * s + tw))], fill=(120, 80, 50), width=P(14 * s))
    hx, hy = x + 110 * s, fy - 200 * s; d.ellipse([P(hx - 60 * s), P(hy - 55 * s), P(hx + 60 * s), P(hy + 55 * s)], fill=(160, 110, 65))
    d.ellipse([P(hx + 25 * s), P(hy), P(hx + 95 * s), P(hy + 45 * s)], fill=(170, 120, 75)); d.ellipse([P(hx + 75 * s), P(hy + 5 * s), P(hx + 98 * s), P(hy + 25 * s)], fill=(20, 20, 20))
    for sg in (-1, 1): d.ellipse([P(hx - 50 * s + sg * 20 * s), P(hy - 80 * s), P(hx - 10 * s + sg * 20 * s), P(hy - 20 * s)], fill=(110, 70, 45))
    d.ellipse([P(hx + 5 * s), P(hy - 22 * s), P(hx + 25 * s), P(hy - 2 * s)], fill=(250, 250, 250)); d.ellipse([P(hx + 11 * s), P(hy - 16 * s), P(hx + 21 * s), P(hy - 6 * s)], fill=(10, 10, 10))
    return (hx, hy, 55 * s)
CROWD = [(150, 1560, 1.15, 23000), (390, 1640, 1.3, 4100), (690, 1600, 1.2, 15600), (930, 1560, 1.1, 31000)]
def s_hook(im, t, u):   # frame 1: a street, a glowing number over every head
    im.paste(street(False))
    for k, (x, fy, s, n) in enumerate(CROWD): a = actor(im, x, fy, s, t + k, "calm", (1 if k % 2 else -1, 0), RIM, walk=1 if k % 2 else 0); head_num(im, a, n, t, -1, 66)
    title(im, [("YOU CAN SEE", 80, CREAM), ("HOW MANY DAYS", 96, MINT), ("EVERYONE HAS LEFT", 78, CREAM)], 1.0, 280)
def s_floats(im, t, u):   # numbers pop in one by one
    im.paste(street(False, 6))
    for k, (x, fy, s, n) in enumerate(CROWD): a = actor(im, x, fy, s, t + k, "calm", (0, -0.3), RIM); head_num(im, a, n, t, k * 0.3, 60, count=True)
def s_mom(im, t, u):   # breakfast: mom's 11,000, you relieved
    im.paste(kitchen()); a = actor(im, 730, 1780, 2.0, t, "calm", (-1, 0), ICE, arms="shrug"); x, y, r = a
    d = D(im); d.ellipse([P(x - 30), P(y - r - 50), P(x + 30), P(y - r + 10)], fill=HEAD)
    good = t >= at("good") - SH["mom"]; actor(im, 280, 1800, 2.1, t, "smile" if good else "worried", (1, -0.3), RIM)
    head_num(im, (x, y - 30, r), 11000, t, 0.4, 72, count=True)
def s_mate(im, t, u):   # best mate: 19,000
    im.paste(street(False)); a = actor(im, 680, 1780, 2.0, t, "smile", (-1, 0), ICE, arms="wave"); actor(im, 280, 1800, 2.1, t, "smile", (1, -0.3), RIM)
    head_num(im, a, 19000, t, 0.3, 72, count=True)
def s_teacher(im, t, u):   # teacher: 9,000
    im.paste(cls()); a = actor(im, 820, 1120, 0.95, t, "calm", (-1, 0), ICE, arms="write"); kids_at_desks(im, t, (0.4, -0.8))
    head_num(im, a, 9000, t, 0.2, 66, count=True)
def s_dog(im, t, u):   # your dog: 400... you give him an extra treat
    im.paste(kitchen(8)); dg = dog(im, 640, 1700, 1.5, t); head_num(im, dg, 400, t, 0.3, 80, count=True)
    treat = t >= at("you give him") - SH["dog"]
    actor(im, 280, 1800, 2.0, t, "worried" if not treat else "smile", (1, 0.3), RIM, arms="point" if treat else "down")
    if treat:
        k = min(1, (t - (at("you give him") - SH["dog"])) / 0.6); bx, by = lerp(420, 700, k), lerp(1380, 1500, k); d = D(im)
        d.rounded_rectangle([P(bx - 45), P(by - 12), P(bx + 45), P(by + 12)], radius=P(10), fill=(245, 235, 210))
        for sx in (-45, 45):
            for sy in (-12, 12): d.ellipse([P(bx + sx - 14), P(by + sy - 14), P(bx + sx + 14), P(by + sy + 14)], fill=(245, 235, 210))
def s_strangers(im, t, u):   # by lunch you stop looking at strangers: crowd blurred, you walking with head down
    im.paste(street(False, 14))
    for k, (x, fy, s, n) in enumerate(CROWD): a = actor(im, x, fy - 120, s * 0.8, t + k, "calm", (0, 0), RIM, walk=1); head_num(im, a, n, t, -1, 44)
    ov = Image.new("RGBA", im.size, (8, 10, 20, 120)); im.alpha_composite(ov)
    actor(im, lerp(300, 700, ease(min(1, t / 2.5))), 1850, 2.2, t, "worried", (0, 0.9), RIM, walk=1)
def s_mirror(im, t, u):   # by night: you walk past the mirror (reflection, no number yet)
    im.paste(Lm.bathroom()); d = D(im); d.chord([P(330), P(1000), P(750), P(1420)], 180, 360, fill=(52, 96, 190))
    bigface(im, 540, 820, 210 + 20 * ease(min(1, t / 2)), "calm", (0, 0), rim=(120, 140, 200))
    d = D(im); d.rectangle([0, P(1205), P(W), P(H)], fill=(16, 18, 26)); d.rectangle([P(240), P(1360), P(840), P(1460)], fill=(220, 222, 230))
def s_one(im, t, u):   # above your head... the number counts down fast and lands on a red 1
    im.paste(Lm.bathroom()); d = D(im); d.chord([P(330), P(1050), P(750), P(1470)], 180, 360, fill=(52, 96, 190))
    T1 = at("one") - SH["one"]; k = min(1, t / max(0.1, T1)); n = max(1, int(30000 * (1 - eout(k)) ** 2)) if t < T1 else 1
    bigface(im, 540, 900, 240, "calm" if n > 1 else "shock", (0, -0.4), rim=(120, 140, 200) if n > 1 else RED)
    num(im, 540, 520, n, 120 if n > 1 else 200, 1.0)
    if n == 1: add_light(im, 540, 520, 600, RED, 0.6)
    d = D(im); d.rectangle([0, P(1205), P(W), P(H)], fill=(16, 18, 26))
def s_left(im, t, u):   # ONE DAY LEFT card, quiet
    im.paste(card_bg((14, 2, 4))); add_light(im, 540, 900, 700, RED, 0.5 + 0.1 * math.sin(t * 4))
    tagtext(im, 540, 860, "1", 360, RED); tagtext(im, 540, 1130, "DAY LEFT", 120, CREAM)
def s_choice(im, t, u):
    im.paste(card_bg()); d = D(im)
    d.rounded_rectangle([P(60), P(560), P(520), P(1340)], radius=P(36), outline=MINT, width=P(6)); d.rounded_rectangle([P(560), P(560), P(1020), P(1340)], radius=P(36), outline=RED, width=P(6))
    tagtext(im, 290, 760, "KEEP", 100, MINT); tagtext(im, 290, 880, "SEEING THEM", 60, MINT); tagtext(im, 790, 760, "NEVER", 100, RED); tagtext(im, 790, 880, "WANT TO KNOW", 54, RED)
    a = actor(im, 290, 1260, 0.8, t, "calm", (0, 0), MINT, arms="up"); head_num(im, a, 1, t, -1, 40); actor(im, 790, 1260, 0.8, t, "worried", (0, 0), RED, arms="shrug")
    tagtext(im, 540, 380, "WOULD YOU STILL WANT", 64, CREAM); tagtext(im, 540, 460, "TO SEE THE NUMBERS?", 64, CREAM); tagtext(im, 540, 1560, "COMMENT BELOW", 64, MINT)
S = [("you wake up", s_hook, "push", 0.05, (540, 1100), {}),
     ("a number floats", s_floats, "push", 0.06, (540, 1300), {}),
     ("at breakfast", s_mom, "pan_r", 0.05, (540, 1200), {}),
     ("at school", s_mate, "push", 0.06, (540, 1200), {}),
     ("your teacher", s_teacher, "pull", 0.05, (540, 900), {}),
     ("your dog", s_dog, "push", 0.06, (540, 1400), {}),
     ("by lunch", s_strangers, "pan_r", 0.05, (540, 1300), {}),
     ("by night", s_mirror, "push", 0.08, (540, 1000), {}),
     ("above your head", s_one, "push", 0.1, (540, 800), {"shake": 7, "hit": "one"}),
     ("one day left", s_left, "push", 0.06, (540, 960), {}),
     ("so would you", s_choice, "pull", 0.05, (540, 960), {})]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
SH = {s[1].__name__[2:]: SHOTS[i][0] for i, s in enumerate(S)}
GR = {}
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0]); ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); st[1](im, t, u)
    h = (at(ex["hit"]) - st[0]) if isinstance(ex.get("hit"), str) else 0.05
    sh = ex.get("shake", 0) * max(0, 1 - (t - h) / 0.5) if ex.get("shake") and t >= h else 0
    o = camera(im, u, st[2], st[3], st[4], sh, T, 0).convert("RGB"); k = int(T * 12) % 6
    if k not in GR: GR[k] = Image.effect_noise((W // 2, H // 2), 40).resize((W, H)).convert("RGB")
    return Image.blend(o, GR[k], 0.035)
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for fr in (0.25, 0.85):
                T = s[0] + (nxt - s[0]) * fr; tl = frame(T).resize((216, 384)); dd = ImageDraw.Draw(tl); dd.text((4, 3), f"{i} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 6; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
