"""What if every lie glowed red? IQ-1000 format (41s winner, rule 46): dark Look 2.0, one actor + one set per beat, no subtitles,
the lie = a speech bubble that flickers to glowing red (same hit every time). Ending: the mirror, 'I'm fine' glows red. Daniel."""
import math, subprocess, sys, json, random, os
os.environ["SXJOB"] = "/home/claude/watchlumo-studio/jobs/2026-12-06-0515"   # iq.py loads its own words at import
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import iq as Q
from iq import actor, seat, kitchen, cls, night, street, room, card_bg, kids_at_desks, blank, bgset
from look2 import tagtext, add_light, bigface, HEAD, WHITE, MINT, LOW, RIM
from sx import W, H, FPS, K, P, lerp, ease, eout, D, glow, font, camera, title
JOB = os.environ.get("LJOB", "/home/claude/lie")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
END = WORDS[-1][2] + 2.0
RED = (255, 50, 60); CREAM = (240, 225, 200); ICE = (150, 210, 255)
def bubble(im, x, y, txt, red=0.0, sz=54, w=None, tail=(0, 1)):
    """speech bubble centred (x, y). red 0..1 = how far it has flipped to a glowing red lie."""
    d = D(im); f = font(sz); tw = w or d.textlength(txt, font=f) / K + 80; h = sz * 1.9
    x0, y0, x1, y1 = x - tw / 2, y - h / 2, x + tw / 2, y + h / 2
    fill = tuple(int(lerp(a, b, red)) for a, b in zip((245, 245, 248), (60, 8, 14))) + (255,)
    if red > 0: glow(im, lambda dd: dd.rounded_rectangle([P(x0 - 6), P(y0 - 6), P(x1 + 6), P(y1 + 6)], radius=P(40), outline=RED + (255,), width=P(14)), 26, 3); add_light(im, x, y, tw * 0.8, RED, 0.5 * red)
    d = D(im); d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(36), fill=fill, outline=RED + (255,) if red > 0.3 else (30, 30, 40, 255), width=P(5))
    tx, ty = x + tail[0] * tw * 0.3, y1; d.polygon([(P(tx - 26), P(ty - 2)), (P(tx + 26), P(ty - 2)), (P(tx + tail[0] * 40), P(ty + 46))], fill=fill)
    col = tuple(int(lerp(a, b, red)) for a, b in zip((25, 25, 35), (255, 90, 90))) + (255,)
    d.text((P(x), P(y)), txt, font=f, fill=col, anchor="mm")
def flip(t, t0):   # flicker into red over ~0.35s
    if t < t0: return 0.0
    k = (t - t0) / 0.35
    return 1.0 if k >= 1 else (1.0 if int(k * 7) % 2 else 0.25)
def red_tag(im, t, t0, word="RED"):
    if t >= t0: s = 1 + 0.5 * max(0, 1 - (t - t0) * 5); glow(im, lambda dd: None, 1, 1); tagtext(im, 540, 360, word, int(150 * s), RED)
# ---------------- shots
def s_wake(im, t, u):   # frame 1: you jolt awake, a red glow pulsing in your eyes, title
    im.paste(room(False)); d = D(im); d.rectangle([P(140), P(1260), P(700), P(1400)], fill=(26, 18, 20)); d.rounded_rectangle([P(250), P(1235), P(700), P(1290)], radius=P(14), fill=(80, 100, 150))
    x, y, r = actor(im, 330, 1300, 1.3, t, "shock", (0.4, -0.3), rim=RED, arms="up")
    add_light(im, x, y, 160, RED, 0.6 + 0.3 * math.sin(t * 6))
    bubble(im, 720, 900, "I'M NOT LYING", flip(t, 0.25), 50)
    title(im, [("EVERY LIE YOU HEAR", 78, CREAM), ("GLOWS RED", 120, RED)], 1.0, 300)
def lie_shot(setfn, speaker_x, txt, red_phrase, n=0, you_x=None, sx=0, word="RED", bun=False):
    def f(im, t, u):
        im.paste(setfn()); T0 = at(red_phrase, n) - SHOT_T[f.__name__]
        x, y, r = actor(im, speaker_x, 1780, 2.0, t, "calm", (-1 if you_x and you_x < speaker_x else 1, 0), rim=ICE, arms="shrug")
        if bun: d = D(im); d.ellipse([P(x - 30), P(y - r - 50), P(x + 30), P(y - r + 10)], fill=HEAD); d.ellipse([P(x - 30), P(y - r - 50), P(x + 30), P(y - r + 10)], outline=ICE + (200,), width=P(3))
        if you_x: actor(im, you_x, 1800, 2.1, t, "calm" if t < T0 else "worried", (1 if you_x < speaker_x else -1, -0.2), rim=RED if t >= T0 else RIM)
        bubble(im, speaker_x + sx, y - r - 170, txt, flip(t, T0), 46, tail=(-0.5 if sx > 0 else 0.5 if sx < 0 else 0, 1))
        red_tag(im, t, T0, word)
    return f
SHOT_T = {}
def mom_set(): return kitchen()
s_mom = lie_shot(mom_set, 730, "I LOVE YOUR NEW HAIRCUT!", "red", 1, you_x=280, sx=-180, bun=True); s_mom.__name__ = "s_mom"
s_mate = lie_shot(lambda: street(False), 720, "CAN'T COME OUT TONIGHT, SORRY", "red", 2, you_x=280, sx=-200); s_mate.__name__ = "s_mate"
def s_teacher(im, t, u):   # classroom, teacher's bubble turns BRIGHT red
    im.paste(cls()); T0 = at("bright red") - SHOT_T["s_teacher"]
    actor(im, 820, 1120, 0.9, t, "calm", (-1, 0), rim=ICE, arms="point"); kids_at_desks(im, t, (0.4, -0.8), "calm" if t < T0 else "shock")
    k = flip(t, T0); bubble(im, 560, 700, "THE TEST WILL BE EASY", k, 50)
    if t >= T0: add_light(im, 560, 700, 700, RED, 0.6); red_tag(im, t, T0, "BRIGHT RED")
def s_lunch(im, t, u):   # a crowd: liars ringed in red, real ones in ice-blue
    im.paste(street(False, 8)); xs = [(140, 1520, 0.95, 1), (340, 1600, 1.05, 0), (560, 1540, 1.0, 1), (770, 1610, 1.05, 0), (950, 1520, 0.95, 1)]
    for k, (x, fy, s, fake) in enumerate(xs):
        on = t > 0.3 + k * 0.18; actor(im, x, fy, s, t + k, "calm", (0, 0), rim=(RED if fake else (120, 230, 160)) if on else RIM)
        if on and fake: add_light(im, x, fy - 260 * s, 120, RED, 0.5)
    tagtext(im, 300, 760, "REAL", 90, (120, 230, 160)); tagtext(im, 780, 760, "FAKE", 90, RED)
def s_night(im, t, u):   # nobody can fool you again: you, calm and smug, red bubbles fading around you
    im.paste(night()); actor(im, 540, 1600, 1.35, t, "calm", (0, 0), rim=RED, arms="up")
    for k, txt in enumerate(("TRUST ME", "I PROMISE", "NO WAY", "I SWEAR")):
        a = (t * 0.6 + k * 0.25) % 1; bubble(im, 230 + (k % 2) * 620, 650 + k * 140 - a * 60, txt, 1.0, 40)
    title(im, [("NOBODY CAN", 80, CREAM), ("FOOL YOU", 110, RED)], t, 320)
def bathroom():
    def b():
        im = blank((16, 18, 26)); d = D(im)
        for y in range(0, H, 120):
            for x in range(-60 * ((y // 120) % 2), W, 120): d.rectangle([P(x + 3), P(y + 3), P(x + 117), P(y + 117)], fill=(22, 26, 36))
        d.rectangle([P(180), P(330), P(900), P(1230)], fill=(60, 70, 90)); d.rectangle([P(205), P(355), P(875), P(1205)], fill=(30, 40, 58))
        d.rectangle([0, P(1450), P(W), P(H)], fill=(36, 36, 44)); d.rectangle([P(240), P(1360), P(840), P(1460)], fill=(220, 222, 230))
        add_light(im, 540, 300, 420, (200, 220, 255), 0.5); return im
    return bgset("bath", b)
def s_mirror(im, t, u):   # you at the mirror, your reflection facing you
    im.paste(bathroom()); u2 = ease(min(1, t / 2.0))
    d = D(im); d.chord([P(330), P(1000), P(750), P(1420)], 180, 360, fill=(52, 96, 190))   # shoulders in the reflection
    bigface(im, 540, 820, 210 + 30 * u2, "calm", (0, 0), rim=(120, 140, 200))
    d = D(im); d.rectangle([0, P(1205), P(W), P(1360)], fill=(16, 18, 26)); d.rectangle([P(240), P(1360), P(840), P(1460)], fill=(220, 222, 230))
def s_fine(im, t, u):   # "I'm fine." ... and it glows red (slow push, quiet)
    im.paste(bathroom()); T0 = at("glows red", 1) - SHOT_T["s_fine"]
    bigface(im, 540, 900, 300, "calm" if t < T0 else "worried", (0, 0), rim=RED if t >= T0 else (120, 140, 200))
    bubble(im, 540, 1380, "I'M FINE.", flip(t, T0), 80, w=520, tail=(0, -1) and (0, 1))
    if t >= T0: add_light(im, 540, 1380, 520, RED, 0.5)
def s_choice(im, t, u):
    im.paste(card_bg()); d = D(im)
    d.rounded_rectangle([P(60), P(560), P(520), P(1340)], radius=P(36), outline=RED, width=P(6)); d.rounded_rectangle([P(560), P(560), P(1020), P(1340)], radius=P(36), outline=ICE, width=P(6))
    tagtext(im, 290, 760, "KEEP IT", 96, RED); tagtext(im, 290, 880, "SEE EVERY LIE", 52, RED); tagtext(im, 790, 760, "GIVE IT", 96, ICE); tagtext(im, 790, 880, "BACK", 90, ICE)
    actor(im, 290, 1260, 0.8, t, "calm", (0, 0), arms="up", rim=RED); actor(im, 790, 1260, 0.8, t, "calm", (0, 0), arms="shrug")
    tagtext(im, 540, 380, "WOULD YOU KEEP IT?", 72, CREAM); tagtext(im, 540, 1560, "COMMENT BELOW", 64, MINT)
S = [("you wake up", s_wake, "push", 0.05, (540, 960), {}),
     ("at breakfast", s_mom, "pan_r", 0.05, (540, 1200), {}),
     ("at school", s_mate, "push", 0.06, (540, 1200), {}),
     ("your teacher", s_teacher, "push", 0.06, (540, 900), {"shake": 7, "hit": "bright red"}),
     ("by lunch", s_lunch, "pull", 0.06, (540, 1300), {}),
     ("by night", s_night, "pan_r", 0.05, (540, 1100), {}),
     ("then you look", s_mirror, "push", 0.08, (540, 1000), {}),
     ("and say", s_fine, "push", 0.12, (540, 1100), {}),
     ("so would you", s_choice, "pull", 0.05, (540, 960), {})]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
for s in SHOTS: SHOT_T[s[1].__name__] = s[0]
REDS = [at("red", 0) + 0.06, at("red", 1), at("red", 2), at("bright red"), at("glows red", 1)]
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
