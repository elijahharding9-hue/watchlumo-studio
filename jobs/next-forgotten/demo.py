"""'Nobody remembers you' - 5s look demo: wake up in a cold morning bedroom, then a pull-back on the street where nobody looks at you."""
import json, math, sys, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
sys.path.insert(0, "/home/claude/v3d")
import shcomp as S
from shcomp import fig, put, crop, ease, lerp, F, YELLOW, OW, OH
W = json.load(open("/home/claude/watchlumo-studio/jobs/next-forgotten/words.json")); END = 4.6; FPS = 30
BED = Image.open("/home/claude/fg/bed_morning.png").convert("RGBA")
TOWN = S.P["town"].convert("RGBA")
def grade(o, cold):
    o = o.convert("RGB"); g = o.convert("L").convert("RGB"); o = Image.blend(o, g, 0.35 * cold)
    o = ImageChops.multiply(o, Image.new("RGB", o.size, (int(lerp(255, 200, cold)), int(lerp(240, 220, cold)), 255))); return ImageEnhance.Brightness(o).enhance(lerp(1.0, 1.12, cold))
def wake(t):
    b = BED.copy(); u = ease((t - 0.7) / 0.6)   # sits up from 0.7s
    eyes = "blink" if t < 0.45 or 0.62 < t < 0.7 else "wide" if t > 0.9 else "dot"
    im, ax, ay = fig("kid", dict(L=S.DOWN, R=S.DOWN, mood="o" if t > 0.9 else "flat", eyes=eyes, brow=1 if t > 0.9 else 0, look=0.3), 520)
    hip = (ax, ay - int(250 * 520 * 1.5 / 1.8 / 1000)); rot = lerp(-90, -8, u)
    pad = max(im.size) * 2; canvas = Image.new("RGBA", (pad, pad)); ox, oy = pad // 2 - hip[0], pad // 2 - hip[1]; canvas.alpha_composite(im, (int(ox), int(oy)))
    r = canvas.rotate(rot, resample=Image.BICUBIC, center=(pad // 2, pad // 2))
    HX, HY = 470, 975   # hip on the mattress
    b.alpha_composite(r, (int(HX - pad // 2), int(HY - pad // 2)))
    d = ImageDraw.Draw(b)   # duvet over the legs/body, follows the sit-up
    top = lerp(905, 985, u); ex = HX + lerp(175, 45, u)
    duv = Image.new("RGBA", b.size); dd = ImageDraw.Draw(duv)
    dd.polygon([(185, 955), (ex - 30, top - 6), (ex, top + 18), (ex + 18, 1070), (200, 1095)], fill=(186, 58, 56, 255))
    for k in range(3): dd.arc([260 + k * 90, top - 10 + k * 8, 380 + k * 90, top + 60 + k * 8], 200, 330, fill=(150, 40, 40, 255), width=6)
    dd.line([(185, 955), (ex - 30, top - 6), (ex, top + 18)], fill=(225, 110, 100, 255), width=7)
    b.alpha_composite(duv.filter(ImageFilter.GaussianBlur(1.2)))
    o = crop(b.convert("RGB"), lerp(520, 520, ease(t / 1.6)), lerp(1000, 960, ease(t / 1.6)), lerp(0.62, 0.5, ease(t / 1.6)), t)
    return grade(o, 0.3)
PEOPLE = [("dad", 0.0, 1420, 300, 0.55), ("gran", 0.55, 1500, 360, 0.45), ("jake", 0.2, 1800, 560, 0.75), ("dad", 0.8, 1880, 600, 0.9)]
def street(t):
    b = TOWN.copy()
    order = sorted(PEOPLE, key=lambda p: p[2])
    def ppl(lo, hi):
        for who, ph, fy, px, sp in order:   # strangers walking past left to right, never looking at you
            if lo <= fy < hi: put(b, who, S.walkp(t + ph * 3, dict(look=0.7)), -250 + ((t * 420 * sp + ph * 1300) % 1600), fy, px, shadow=S.TOWN_SH)
    ppl(0, 1640)
    put(b, "kid", dict(L=S.DOWN, R=S.DOWN, mood="o", eyes="wide", brow=1, look=-0.25 * math.sin(t * 2), bob=S.bob(t, 4)), 560, 1640, 470, shadow=S.TOWN_SH)
    ppl(1640, 9999)
    u = ease(t / 3.0); o = crop(b.convert("RGB"), 560, lerp(1380, 1200, u), lerp(0.5, 0.95, u), t)
    return grade(o, 1.0)
def caption(o, T):
    groups = [[0, 1, 2], [3], [4, 5], [6, 7], [8, 9, 10]]
    i = max([k for k, w in enumerate(W) if w[1] <= T + 0.02] or [0])
    if i > 10 or T > W[10][2] + 0.4: return
    g = next(g for g in groups if i in g); d = ImageDraw.Draw(o); f = F(88); key = {"wake", "tomorrow", "nobody", "earth", "exist"}
    txt = [W[k][0].upper().strip('".,') for k in g]; ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w_, wd in zip(txt, ws): d.text((x, 1230), w_, font=f, fill=YELLOW if w_.lower() in key else (255, 255, 255), anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
CUT = W[4][1] - 0.05
def frame(T):
    o = wake(T) if T < CUT else street(T - CUT)
    if 0 <= T - CUT < 0.08: o = Image.blend(o, Image.new("RGB", o.size, (255, 255, 255)), 0.35)
    caption(o, T); return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        c = Image.new("RGB", (5 * 216, 384))
        for i, t in enumerate([0.2, 0.8, 1.3, 2.2, 4.2]): c.paste(frame(t).resize((216, 384)), (i * 216, 0))
        c.save(sys.argv[2])
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "/tmp/demo_v.mp4"], stdin=subprocess.PIPE)
        for k in range(int(END * FPS)): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok")
