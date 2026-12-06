"""5-second look test: 'What if you could see how many times you'll ever see someone again?' Battery-video look (LEARNINGS rule 19)."""
import math, subprocess, sys, os, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sx import *
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/seeagain/preview.mp4"
DUR = float(os.environ.get("DUR", "5.6")); TICK = float(os.environ.get("TICK", "4.3")); T2 = float(os.environ.get("T2", "2.9"))
MINT = (120, 235, 190)
BGC = {}
def kitchen_dark():
    if "k" not in BGC:
        im = grad((34, 26, 40), (20, 16, 26)); d = D(im)
        rect(d, 560, 300, 1000, 900, (24, 18, 30), 14); win = grad((255, 170, 110), (120, 70, 120)).crop((0, 0, P(410), P(570)))
        im.alpha_composite(win, (P(575), P(315))); d = D(im)
        skyline(d, 880, 41, (40, 28, 50), (255, 200, 130), 80, 260, 0.3, 575, 985)
        line(d, [(790, 315), (790, 885)], (24, 18, 30), 12); line(d, [(575, 600), (985, 600)], (24, 18, 30), 12)
        soft_light(im, 780, 600, 520, (255, 170, 110), 90); d = D(im)
        for k in range(3): rect(d, 60 + k * 160, 330, 200 + k * 160, 560, (46, 36, 56), 8)
        rect(d, 0, 1220, W, 1270, (60, 46, 60)); rect(d, 0, 1270, W, H, (28, 22, 34))
        BGC["k"] = im.filter(ImageFilter.GaussianBlur(P(3)))
    return BGC["k"].copy()
def number(im, x, y, n, sz, a=1.0, col=MINT):
    title(im, [(f"{n:,}", sz, col)], 1.0 if a >= 1 else a, y)
def shot1(im, t):   # wide: you come down, mom at the counter, a glowing number above her head; title card
    im.paste(kitchen_dark()); d = D(im)
    character(im, 540, 1640, 0.8, t, "smile", (-0.6, 0.2), hood=PURPH, hair="bun", pose="cup")
    ch = character(im, 170, 1760, 0.6, t, "shock" if t > 1.4 else "calm", (1, -0.6), ORANGE_ if False else HOOD, pose="stand")
    if t > 1.0: soft_light(im, 540, 1000, 220, MINT, int(90 * min(1, (t - 1.0) / 0.4))); number(im, 540, 960, 4112, 96, min(1, (t - 1.0) / 0.4))
    rect(D(im), 120, 190, 960, 560, (14, 18, 40, 230), 40, MINT, 4)
    title(im, [("HOW MANY TIMES", 66, CREAM), ("WILL YOU SEE THEM", 66, CREAM), ("AGAIN?", 118, MINT)], 1.0, 255)
def shot2(im, t):   # close-up: mom's face, the number ticks 4,112 -> 4,111
    im.paste(kitchen_dark()); shade(im, (10, 8, 20), 60)
    circ(D(im), 540, 880, 105, HEAD); big_head(im, 540, 1200, 300, t, "smile", (0.2, 0.1), hood=PURPH, hair="bun")
    soft_light(im, 540, 560, 300, MINT, 70)
    tick = TICK - T2; n = 4112 if t < tick else 4111
    k = t - tick
    if k > 0 and k < 0.25:
        for dx, c in ((-14, (255, 80, 90)), (14, (80, 200, 255))): title(im, [(f"{4112:,}", 150, c)], 1.0, 520 + 0 * dx)
    number(im, 540, 520, n, 150)
    if k > 0: title(im, [("-1", 80, (255, 100, 100))], min(1, k * 3), 720)
def frame(T):
    im = Image.new("RGBA", (W * K, H * K))
    if T < T2: shot1(im, T); u = T / T2; o = camera(im, u, "push", 0.08, (540, 1000), 0, T)
    else:
        t = T - T2; shot2(im, t); u = t / (DUR - T2); sh = 8 * max(0, 1 - (t - (TICK - T2)) / 0.4) if t > TICK - T2 else 0
        o = camera(im, u, "pull", 0.06, (540, 900), sh, T)
        if t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    return o.convert("RGB")
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "one":
        for T in sys.argv[3:]: frame(float(T)).save(os.path.dirname(OUT) + f"/p_{T}.png")
    else:
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
        for fr in range(int(DUR * FPS)): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); print("ok")
