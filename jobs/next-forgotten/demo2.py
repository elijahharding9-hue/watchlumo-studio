"""'Nobody remembers you' demo v2 (0-4.6s).
1 'You wake up tomorrow...'   alarm rings, you sit up in bed and stretch (warm morning room).
2 'and nobody'                 you wave at your best mate on the corner -> he stares blankly, big '?'.
3 'on Earth remembers'         the neighbour you've known forever: blank stare, '?', turns away.
4 'you exist.'                 the camera rises over the town and out to the whole Earth; '?' pop up everywhere."""
import json, math, sys, subprocess, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
sys.path.insert(0, "/home/claude/v3d")
import shcomp as S
from shcomp import fig, crop, ease, lerp, F, YELLOW, OW, OH, INK
W = json.load(open("/home/claude/watchlumo-studio/jobs/next-forgotten/words.json")); END = 4.6; FPS = 30
BED = Image.open("/home/claude/fg/bed_morning.png").convert("RGBA"); TOWN = S.P["town"].convert("RGBA")
S.SPECS["mate"] = dict(S.JAKE); S.SPECS["neigh"] = dict(S.DAD, coat=(120, 70, 50), sleeve=(120, 70, 50), hat=None, hair="short", hairc=(150, 150, 155), tache="walrus", tachec=(150, 150, 155))
def place(b, who, pose, x, fy, px, light=(255, 246, 232)):
    """Character with a soft contact shadow, tinted to the set's light so it sits in the scene."""
    im, ax, ay = fig(who, pose, px); sh = Image.new("RGBA", b.size); w = im.size[0] * 0.42
    ImageDraw.Draw(sh).ellipse([x - w, fy - w * 0.16, x + w, fy + w * 0.16], fill=(20, 15, 25, 110)); b.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(4, px / 40))))
    a = im.getchannel("A"); im = ImageChops.multiply(im.convert("RGB"), Image.new("RGB", im.size, light)).convert("RGBA"); im.putalpha(a)
    b.alpha_composite(im, (int(x - ax), int(fy - ay)))
def qmark(d, x, y, s, t):
    k = min(1, t / 0.18); sc = s * (0.4 + 0.6 * k + 0.15 * math.sin(min(1, t / 0.3) * math.pi))
    d.ellipse([x - sc, y - sc, x + sc, y + sc], fill=(255, 255, 255), outline=INK, width=max(3, int(sc / 9)))
    d.text((x, y + sc * 0.05), "?", font=F(int(sc * 1.45)), fill=(30, 30, 40), anchor="mm")
def grade(o, warm):
    o = o.convert("RGB"); c = (255, int(lerp(225, 244, warm)), int(lerp(255, 222, warm))); return ImageChops.multiply(o, Image.new("RGB", o.size, c))
T1, T2, T3 = W[4][1] - 0.05, W[6][1] - 0.05, W[10][1] - 0.12
def wake(t):
    b = BED.copy(); u = ease((t - 0.35) / 0.7)      # stretch from 0.35s
    arms = lerp(15, 165, u) if t < 1.15 else lerp(165, 20, ease((t - 1.15) / 0.3))
    pose = dict(L=(arms, -10, None), R=(arms, -10, None), mood="o" if 0.3 < t < 1.1 else "flat", eyes="blink" if t < 0.5 else "dot", look=0.15, nod=-8 * u)
    im, ax, ay = fig("kid", pose, 620); hip = ay - int(250 * 620 * 1.5 / 1.8 / 1000)
    a = im.getchannel("A"); im = ImageChops.multiply(im.convert("RGB"), Image.new("RGB", im.size, (255, 238, 215))).convert("RGBA"); im.putalpha(a)
    X, HIPY = 600, 980; top = im.crop((0, 0, im.size[0], hip + 10)); b.alpha_composite(top, (int(X - ax), int(HIPY - hip)))
    d = ImageDraw.Draw(b)   # duvet pulled up to the waist
    d.polygon([(300, 965), (420, 945), (560, 958), (720, 948), (880, 972), (900, 1060), (280, 1070)], fill=(176, 52, 54)); d.line([(300, 965), (420, 945), (560, 958), (720, 948), (880, 972)], fill=(214, 96, 92), width=9)
    cx, cy = 845, 700; sh = 6 * math.sin(t * 70) if t < 1.0 else 0   # alarm clock on the headboard, ringing
    d.ellipse([cx - 52 + sh, cy - 52, cx + 52 + sh, cy + 52], fill=(225, 60, 50), outline=INK, width=6); d.ellipse([cx - 38 + sh, cy - 38, cx + 38 + sh, cy + 38], fill=(250, 248, 240), outline=INK, width=4)
    d.line([(cx + sh, cy), (cx + sh, cy - 26)], fill=INK, width=6); d.line([(cx + sh, cy), (cx + 18 + sh, cy + 8)], fill=INK, width=6)
    for sx in (-1, 1): d.ellipse([cx + sx * 40 - 18 + sh, cy - 70, cx + sx * 40 + 18 + sh, cy - 40], fill=(200, 200, 205), outline=INK, width=4)
    if t < 1.0:
        for k in range(3): d.arc([cx - 90 - k * 22, cy - 90 - k * 22, cx + 90 + k * 22, cy + 90 + k * 22], -40, 40, fill=(255, 255, 255), width=7); d.arc([cx - 90 - k * 22, cy - 90 - k * 22, cx + 90 + k * 22, cy + 90 + k * 22], 140, 220, fill=(255, 255, 255), width=7)
    z = ease(t / T1); o = crop(b.convert("RGB"), lerp(620, 640, z), lerp(860, 820, z), lerp(0.62, 0.5, z), t)
    return grade(o, 1.0)
def mate(t):                     # wave at your best mate; he stares, '?'
    b = TOWN.copy(); w = ease(min(1, t / 0.25))
    place(b, "kid", dict(L=S.DOWN, R=(lerp(20, 150, w) + 15 * math.sin(t * 16), -20, None), mood="smile", look=0.5), 330, 1700, 620)
    place(b, "mate", dict(L=S.DOWN, R=S.DOWN, mood="flat" if t < 0.3 else "frown", brow=1, look=-0.6, eyes="dot"), 760, 1600, 600)
    o = crop(b.convert("RGB"), lerp(540, 600, ease(t / (T2 - T1))), 1290, 0.6, t); d = ImageDraw.Draw(o)
    if t > 0.2: qmark(d, 820, 640, 90, t - 0.2)
    return grade(o, 0.4)
def neigh(t):                    # the neighbour you've known forever: blank stare, '?', turns away
    b = TOWN.copy(); turn = ease((t - 0.7) / 0.3)
    place(b, "neigh", dict(L=S.DOWN, R=(lerp(10, 40, turn), -30, None), mood="flat", brow=1, look=lerp(-0.4, 0.8, turn), eyes="dot"), 560, 1640, 560)
    o = crop(b.convert("RGB"), 560, lerp(1150, 1110, ease(t / (T3 - T2))), lerp(0.42, 0.36, ease(t / (T3 - T2))), t); d = ImageDraw.Draw(o)
    if t > 0.15: qmark(d, 760, 420, 110, t - 0.15)
    return grade(o, 0.25)
random.seed(4); QS = [(random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(0, 0.9)) for _ in range(26)]
def earth(t, dur):               # rise over the town, then the whole planet with '?' everywhere
    u = ease(t / dur)
    if u < 0.45:
        k = u / 0.45; o = crop(TOWN.convert("RGB"), 560, lerp(1250, 600, k), lerp(0.55, 1.0, k), t); o = Image.blend(o, Image.new("RGB", o.size, (235, 245, 255)), max(0, (k - 0.7) / 0.3))
        return grade(o, 0.2)
    k = (u - 0.45) / 0.55; o = Image.new("RGB", (OW, OH), (10, 14, 34)); d = ImageDraw.Draw(o)
    random.seed(1)
    for _ in range(120): x, y = random.randint(0, OW), random.randint(0, OH); d.ellipse([x, y, x + 3, y + 3], fill=(200, 210, 255))
    R = int(lerp(900, 360, ease(k))); cx, cy = 540, 860
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(40, 110, 200), outline=INK, width=8)
    for (bx, by, br) in ((-0.35, -0.25, 0.32), (0.3, 0.1, 0.28), (-0.1, 0.45, 0.22), (0.45, -0.45, 0.15)):
        d.ellipse([cx + bx * R - br * R, cy + by * R - br * R * 0.8, cx + bx * R + br * R, cy + by * R + br * R * 0.8], fill=(80, 170, 90))
    for qx, qy, q0 in QS:
        if k > q0 * 0.8 and qx * qx + qy * qy < 0.8: qmark(d, cx + qx * R * 0.85, cy + qy * R * 0.85, 30, (k - q0 * 0.8) * 3)
    return o
def caption(o, T):
    groups = [[0, 1, 2], [3], [4, 5], [6, 7], [8, 9, 10]]
    i = max([k for k, w in enumerate(W) if w[1] <= T + 0.02] or [0])
    if i > 10 or T > W[10][2] + 0.4: return
    g = next(g for g in groups if i in g); d = ImageDraw.Draw(o); f = F(88); key = {"wake", "tomorrow", "nobody", "earth", "exist"}
    txt = [W[k][0].upper().strip('".,') for k in g]; ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w_, wd in zip(txt, ws): d.text((x, 1230), w_, font=f, fill=YELLOW if w_.lower() in key else (255, 255, 255), anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
def frame(T):
    o = wake(T) if T < T1 else mate(T - T1) if T < T2 else neigh(T - T2) if T < T3 else earth(T - T3, END - T3)
    for c in (T1, T2, T3):
        if 0 <= T - c < 0.07: o = Image.blend(o, Image.new("RGB", o.size, (255, 255, 255)), 0.3)
    caption(o, T); return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [0.2, 0.7, 1.2, 1.7, 2.5, 3.1, 3.8, 4.5]; c = Image.new("RGB", (len(ts) * 216, 384))
        for i, t in enumerate(ts): c.paste(frame(t).resize((216, 384)), (i * 216, 0))
        c.save(sys.argv[2])
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "/tmp/demo_v.mp4"], stdin=subprocess.PIPE)
        for k in range(int(END * FPS)): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok")
