"""You've never actually seen anything with your eyes. RULE 43 clean + simple: dark navy background, ONE big subject per shot
(eye / brain / screen), calm moves, one hit per beat. Includes a still, real blind-spot test (no camera move, no subtitles)."""
import math, subprocess, sys, json, random, os
os.environ.setdefault("JDIR", "/home/claude/jul")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from juliane import Pen, rect, bg, label as _label, rgba, glow, head, person, lerp, ease, rot, INK, RED, W, H, FPS, SS, MARK
JOB = os.environ.get("EDIR", "/home/claude/eyes")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
END = WORDS[-1][2] + 0.45
def label(p, txt, y, col, sz, *a): _label(p, txt, y, col, min(sz, int(1650 / max(1, len(txt)))), *a)
NAVY, CYAN, PINK, YEL, IRIS, APPLE = (16, 22, 44), (110, 220, 255), (240, 140, 170), (255, 226, 70), (60, 140, 220), (220, 50, 50)
def eye(p, x, y, r, t, look=(0, 0), lid=0.0):
    p.circle(x, y, r, fill=(250, 250, 252), w=max(5, r * 0.03))
    ix, iy = x + look[0] * r * 0.35, y + look[1] * r * 0.3
    p.circle(ix, iy, r * 0.45, fill=IRIS, w=max(4, r * 0.02)); p.circle(ix, iy, r * 0.22, fill=(8, 8, 12), w=0)
    p.circle(ix - r * 0.1, iy - r * 0.12, r * 0.07, fill=(255, 255, 255), w=0)
    if lid > 0: p.d.rectangle([(x - r - 10) * SS, (y - r - 10) * SS, (x + r + 10) * SS, (y - r + 2 * r * lid) * SS], fill=NAVY)
def brain(p, x, y, s, t, glowa=0):
    if glowa: glow(p, x, y, 260 * s, PINK, int(glowa))
    for k, (dx, dy, r) in enumerate([(-90, -20, 110), (0, -60, 120), (90, -20, 110), (-50, 50, 100), (60, 50, 100)]): p.circle(x + dx * s, y + dy * s, r * s, fill=PINK, w=6)
    p.line([(x, y - 170 * s), (x, y + 140 * s)], 6)
    for k in range(5): a = k * 1.3 + 0.4; p.d.arc([(x - 60 * s + k * 20 * s) * SS, (y - 80 * s + (k % 2) * 60 * s) * SS, (x + 20 * s + k * 20 * s) * SS, (y - 10 * s + (k % 2) * 60 * s) * SS], 200, 340, fill=(190, 90, 120), width=int(6 * SS))
def apple(p, x, y, s, a=0.0):
    f = rot(x, y, s, a); p.poly([f(math.cos(k / 16 * 2 * math.pi) * 60 * (1 + 0.1 * math.cos(k / 16 * 4 * math.pi)), math.sin(k / 16 * 2 * math.pi) * 55 + 5) for k in range(16)], APPLE, 5 * s ** 0.5)
    p.line([f(0, -50), f(8, -85)], 6 * s ** 0.5, (110, 70, 40)); p.poly([f(8, -75), f(50, -95), f(30, -60)], (80, 170, 80), 4 * s ** 0.5)
def pulses(p, pts, t, n=5, col=YEL):
    L = len(pts) - 1
    for k in range(n):
        u = (t * 0.9 + k / n) % 1; seg = min(L - 1, int(u * L)); v = u * L - seg
        x, y = lerp(pts[seg][0], pts[seg + 1][0], v), lerp(pts[seg][1], pts[seg + 1][1], v); glow(p, x, y, 40, col, 120); p.circle(x, y, 14, fill=col, w=0)
def screen(p, x, y, w, h): rect(p, x - w / 2, y - h / 2, x + w / 2, y + h / 2, (230, 240, 250), 8)
# ---------------------------------------------------------------- shots
def hook(p, t):   # frame 1: a giant eye darting around, light streaming in
    bg(p, NAVY)
    for k in range(7): yy = 600 + k * 120; p.line([(0, yy + 30 * math.sin(t * 2 + k)), (300, 960)], 4, (255, 240, 180))
    lk = (math.sin(t * 3.1) * 0.8, math.cos(t * 2.3) * 0.5); eye(p, 560, 980, 330, t, lk)
    label(p, "YOU'VE NEVER SEEN ANYTHING", 250, (255, 255, 255), 74, 8); label(p, "WITH YOUR EYES", 370, YEL, 120, 9)
def s_catch(p, t):   # your eyes just catch light: apple -> rays -> eye
    bg(p, NAVY); apple(p, 180, 960, 1.3); eye(p, 760, 960, 230, t, (-0.8, 0))
    for k in range(5): yy = 900 + k * 30; u = (t * 1.5 + k / 5) % 1; p.line([(250, yy), (250 + 300 * u, yy + (960 - yy) * u)], 6, (255, 240, 180))
    label(p, "JUST LIGHT", 330, YEL, 120)
def s_signal(p, t):   # ...as electrical signals to your brain (left -> right)
    bg(p, NAVY); eye(p, 220, 1000, 150, t, (1, 0)); brain(p, 800, 980, 1.05, t, 40)
    pts = [(370, 1000), (480, 900), (580, 1080), (660, 990)]; p.line(pts, 10, (90, 110, 160)); pulses(p, pts, t)
    label(p, "ELECTRICAL SIGNALS", 330, CYAN, 100)
def s_builds(p, t):   # your brain builds the picture: screen inside the head fills in, block by block
    bg(p, NAVY); p.circle(540, 960, 420, fill=(30, 40, 70), w=8); screen(p, 540, 960, 480, 360)
    apple(p, 540, 980, 1.6); n = int(min(1, t / 1.6) * 48)
    for k in range(48):
        if k < n: continue
        cx, cy = 300 + (k % 8) * 60 + 30, 780 + (k // 8) * 60 + 30
        p.d.rectangle([(cx - 30) * SS, (cy - 30) * SS, (cx + 30) * SS, (cy + 30) * SS], fill=(40, 52, 86))
    label(p, "YOUR BRAIN BUILDS IT", 300, (255, 255, 255), 96, 8)
def s_lies(p, t):   # and it lies: the screen glitches
    bg(p, NAVY); p.circle(540, 960, 420, fill=(30, 40, 70), w=8); screen(p, 540 + (12 if int(t * 12) % 2 else -12), 960, 480, 360); apple(p, 540, 980, 1.4)
    rr = random.Random(int(t * 10))
    for k in range(5): y = rr.uniform(800, 1120); p.d.rectangle([300 * SS, y * SS, 780 * SS, (y + rr.uniform(8, 30)) * SS], fill=(255, 60, 90) if k % 2 else (60, 255, 220))
    label(p, "AND IT LIES.", 330, RED, 150, 0)
def s_upside(p, t):   # the image on your eye is upside down
    bg(p, NAVY); p.circle(540, 980, 380, fill=(250, 250, 252), w=8); p.d.chord([160 * SS, 600 * SS, 920 * SS, 1360 * SS], 110, 250, fill=(240, 200, 200))
    apple(p, 330, 980, 1.3, math.pi); p.text(420, 1250, "BACK OF YOUR EYE", 30, INK)
    for k in range(3): p.line([(1000, 820 + k * 160), (330, 1140 - k * 160)], 5, (255, 220, 120))
    label(p, "UPSIDE DOWN", 330, YEL, 140)
def s_flip(p, t):   # your brain flips it
    bg(p, NAVY); brain(p, 540, 1500, 0.8, t, 30); screen(p, 540, 900, 520, 400); a = math.pi * (1 - ease(min(1, t / 0.8))); apple(p, 540, 920, 1.6, a)
    label(p, "BRAIN FLIPS IT", 330, PINK, 120)
def s_jump(p, t):   # every time your eyes jump around
    bg(p, NAVY); x = [-0.9, 0.9, -0.3, 0.7, -0.8][int(t * 3) % 5]; eye(p, 330, 980, 200, t, (x, 0)); eye(p, 750, 980, 200, t, (x, 0))
    label(p, "JUMP. JUMP. JUMP.", 330, (255, 255, 255), 110, 8)
def s_blind(p, t):   # you go blind for a split second (flashes to pure black)
    if int(t * 4) % 2 == 1: bg(p, (0, 0, 0)); p.text(540, 960, "BLIND", 170, (60, 60, 70)); return
    bg(p, NAVY); eye(p, 540, 980, 300, t, (math.sin(t * 9) * 0.8, 0)); label(p, "BLIND FOR A SPLIT SECOND", 330, YEL, 78)
def s_edit(p, t):   # your brain edits it out: film strip, black frames snipped
    bg(p, NAVY); sh = (t * 160) % 220
    rect(p, -40, 820, 1120, 1120, (30, 30, 36), 6)
    for k in range(7):
        x = 60 + k * 220 - sh; black = k % 3 == 1
        rect(p, x, 860, x + 180, 1080, (0, 0, 0) if black else (200, 225, 245), 5)
        if not black: apple(p, x + 90, 975, 0.6)
    p.line([(540, 760), (540, 1180)], 6, RED); p.text(540, 700, "CUT", 80, RED)
    label(p, "EDITED OUT", 330, CYAN, 130)
def s_hole(p, t, lab=True):   # a hole in your vision right now
    bg(p, (150, 205, 240)); p.d.rectangle([0, 1250 * SS, W * SS, H * SS], fill=(110, 175, 95)); p.circle(820, 380, 90, fill=YEL, w=6)
    apple(p, 300, 1150, 1.2); r = 120 * ease(min(1, t / 0.5)); p.circle(640, 960, r, fill=(0, 0, 0), w=6)
    if lab: label(p, "A HOLE IN YOUR VISION", 230, (255, 255, 255), 86, 8)
def s_nerve(p, t):   # where your eye connects to your brain: optic nerve, BLIND SPOT
    bg(p, NAVY); p.circle(470, 980, 360, fill=(250, 250, 252), w=8); p.poly([(780, 1020), (1100, 1100), (1100, 1180), (790, 1110)], (240, 200, 120), 6)
    g = 1 + 0.15 * math.sin(t * 6); p.circle(790, 1060, 40 * g, fill=(0, 0, 0), w=4); glow(p, 790, 1060, 120, RED, 60)
    p.line([(700, 760), (780, 1010)], 5, RED); p.text(640, 720, "BLIND SPOT", 70, RED)
    label(p, "WHERE IT CONNECTS", 330, (255, 255, 255), 100, 8)
def s_paint(p, t):   # your brain paints over it
    s_hole(p, 0.6, False); u = ease(min(1, t / 1.2)); bx = lerp(520, 760, u)
    p.circle(640, 960, 120, fill=(150, 205, 240) if u > 0.95 else (0, 0, 0), w=0)
    if u < 0.95: p.d.pieslice([520 * SS, 840 * SS, 760 * SS, 1080 * SS], 180, 180 + 360 * u, fill=(150, 205, 240))
    p.line([(bx, 960), (bx + 120, 800)], 18, (150, 100, 60)); p.poly([(bx - 20, 970), (bx + 20, 970), (bx + 14, 930), (bx - 14, 930)], (150, 205, 240), 4)
    label(p, "PAINTED OVER", 230, (255, 255, 255), 120, 8)
def s_believe(p, t):   # don't believe me?
    bg(p, NAVY); head(p, 540, 1000, 300, "smile", (0.4, 0), False, "short", INK, t=t); label(p, "DON'T BELIEVE ME?", 330, YEL, 110)
def s_test(p, t):   # THE TEST: perfectly still white screen, + on the left, dot on the right. No camera move, no subtitles.
    bg(p, (255, 255, 255)); x0, x1, y = 160, 920, 960
    p.line([(x0 - 45, y), (x0 + 45, y)], 14); p.line([(x0, y - 45), (x0, y + 45)], 14); p.circle(x1, y, 48, fill=(0, 0, 0), w=0)
    T = t + SH["test"]
    steps = [("CLOSE YOUR LEFT EYE", at("close your left")), ("STARE AT THE  +", at("stare at the")), ("MOVE YOUR PHONE CLOSER", at("move your phone")), ("…KEEP STARING AT +", at("watch the dot") + 1.6)]
    txt = [s for s, tt in steps if T >= tt]
    if txt: p.text(540, 420, txt[-1], 64, INK)
    if T >= at("watch the dot") + 1.6:   # slow progress bar during the silent gap
        u = min(1, (T - at("watch the dot") - 1.6) / 4.0); p.d.rectangle([200 * SS, 1500 * SS, (200 + 680 * u) * SS, 1520 * SS], fill=(200, 200, 205))
def s_work(p, t):   # did it work? comment
    bg(p, NAVY); label(p, "DID IT WORK?", 380, YEL, 150)
    for k, (lab, x, c) in enumerate((("YES 😳", 330, (80, 200, 120)), ("NO", 750, RED))):
        a = min(1, max(0, (t - k * 0.2) / 0.25)); rect(p, x - 180, 900, x + 180, 1100, c, 8) if a > 0 else None
        if a > 0: p.text(x, 1000, lab.replace(" 😳", ""), 110 * (0.8 + 0.2 * a), (255, 255, 255))
    p.text(540, 1300, "COMMENT IT", 90, (255, 255, 255))
def s_loop(p, t): hook(p, t - (END - SH["loop"]))
S = [("you've never actually", hook, 1.0, 1.05), ("your eyes just", s_catch, 1.05, 1.0), ("and send it", s_signal, 1.0, 1.05), ("your brain builds", s_builds, 1.0, 1.04),
     ("and it lies", s_lies, 1.04, 1.1), ("the image hitting", s_upside, 1.0, 1.05), ("your brain flips", s_flip, 1.05, 1.0), ("every time your", s_jump, 1.0, 1.05),
     ("you go blind", s_blind, 1.0, 1.0), ("and your brain edits", s_edit, 1.0, 1.04), ("there's even a", s_hole, 1.0, 1.06), ("where your eye", s_nerve, 1.06, 1.0),
     ("and your brain paints", s_paint, 1.0, 1.04), ("don't believe me", s_believe, 1.0, 1.08), ("close your left", s_test, 1.0, 1.0), ("did it work", s_work, 1.0, 1.05),
     ("because you've never", s_loop, 1.05, 1.0)]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
SH = {s[1].__name__[2:] if s[1].__name__.startswith("s_") else s[1].__name__: SHOTS[i][0] for i, s in enumerate(S)}
HITS = [SH["lies"], SH["blind"]]
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 4 or x[0][-1:] in '.,?!":': GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(MARK, 58)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0] for i in g if WORDS[i][1] - 0.08 <= T)
    ImageDraw.Draw(o).text((W / 2, 1330), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=INK)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i)
    st[1](p, t)
    test = st[1] is s_test
    z = 1.0 if test else lerp(st[2], st[3], ease(u)); shk = 0 if test else sum(14 * math.exp(-(T - h) * 5) for h in HITS if T >= h)
    if shk > 0.5: z = max(z, 1.03)
    cx, cy = W * SS / 2 + shk * math.sin(T * 63) * SS, H * SS / 2 + shk * math.cos(T * 47) * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    o = im.resize((W, H), Image.LANCZOS, box=(cx - hw, cy - hh, cx + hw, cy + hh))
    if not test and st[1] is not s_work: subtitle(o, T)
    return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.3, 0.85):
                T = s[0] + (nxt - s[0]) * f; tl = frame(T).resize((216, 384)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]; sh.save(f"{JOB}/review.png"); print(len(SHOTS), END)
    elif sys.argv[1] == "one": frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
