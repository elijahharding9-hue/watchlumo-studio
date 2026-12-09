import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
from cast import draw, ALF, PERCY, BERT, ease, lerp
FPS, DUR = 30, 6.0; OW, OH = 1080, 1920
J = json.load(open("plate.json")); SP = J["spots"]
BG = Image.open("plate_bg.png").convert("RGBA"); FG = Image.open("plate_fg.png").convert("RGBA")
BAR_Y = 1236
def key(t, pts):   # piecewise eased keyframes [(t, value_tuple)]
    if t <= pts[0][0]: return pts[0][1]
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        if t <= t1:
            u = ease((t - t0) / (t1 - t0)); return tuple(lerp(x, y, u) for x, y in zip(a, b)) if isinstance(a, tuple) else lerp(a, b, u)
    return pts[-1][1]
def blink(t, at): return any(a <= t < a + 0.12 for a in at)
def alf(t):
    # right hand target (units, relative to torso top): belly -> mouth -> back down
    hand = key(t, [(0, (150.0, 230.0)), (0.25, (155.0, 245.0)), (0.75, (40.0, -15.0)), (1.8, (36.0, -18.0)), (2.3, (160.0, 200.0)), (6, (160.0, 200.0))])
    tilt = key(t, [(0, 0.0), (0.75, 20.0), (1.1, 70.0), (1.8, 70.0), (2.3, 0.0)])
    look = key(t, [(0, 0.2), (1.9, 0.2), (2.2, 1.0), (4.4, 1.0), (4.8, 0.6)])
    wide = 2.35 <= t
    return dict(R=("ik", hand, "pint"), arm_front=hand[1] < 60, tilt=tilt, look=look, brow=1 if t < 2.3 else -1, bob=-6 * math.sin(t * 2.2),
                eyes="wide" if wide else ("blink" if blink(t, (1.1, 1.4)) else "dot"), mood="o" if 2.4 <= t < 4.6 else ("smile" if t < 0.6 else "flat"),
                L=key(t, [(0, (10, 0)), (4.4, (10, 0)), (4.8, (70, 60)), (6, (70, 60))]) + (None,), nod=key(t, [(0, 0.0), (2.3, 0.0), (2.4, -18.0), (2.6, 0.0)]))
def percy(t):
    pt = key(t, [(0, (6, 4)), (2.0, (6, 4)), (2.2, (-10, 10)), (2.45, (118, -14)), (2.6, (110, -8)), (4.6, (110, -8)), (5.0, (8, 4))])
    return dict(L=(pt[0], pt[1], None), R=(8, 4, None), look=key(t, [(0, 0.4), (1.5, 0.4), (1.8, -1.0)]), brow=key(t, [(0, 0.0), (1.8, 1.0)]),
                mood="frown" if t > 1.8 else "flat", eyes="blink" if blink(t, (0.8, 3.8)) else "dot", lean=key(t, [(0, 0.0), (2.2, 40.0), (2.45, -60.0), (2.7, -30.0)]), bob=-4 * math.sin(t * 1.7 + 1))
def bert(t):
    pol = 1 - ease((t - 2.4) / 0.3); ang = 70 + 18 * math.sin(t * 9) * pol; el = -100 + 14 * math.cos(t * 9) * pol
    return dict(R=(ang, el, "rag"), L=(10, 0, None), look=key(t, [(0, 0.0), (2.4, 0.0), (2.7, 1.0)]), eyes="wide" if t > 2.7 else ("blink" if blink(t, (1.3,)) else "dot"),
                mood="o" if 2.8 < t < 5.2 else "flat", brow=0, nod=key(t, [(0, 0.0), (4.6, 0.0), (4.8, 14.0), (5.0, 0.0), (5.2, 14.0), (5.4, 0.0)]))
WARM = Image.new("RGBA", (10, 10), (255, 232, 205, 255))
def place(canvas, spec, pose, spot, lift=0, clip=None, shadow=True, x=None):
    fx, fy, ppm = SP[spot]; fx = x if x is not None else fx; fy -= lift * ppm; im, ax, ay = draw(spec, pose, spec["h"] * ppm)
    tint = Image.new("RGB", im.size, (255, 234, 208)); rgb = Image.composite(Image.composite(im.convert("RGB"), im.convert("RGB"), im.getchannel("A")), im.convert("RGB"), im.getchannel("A"))
    from PIL import ImageChops; rgb = ImageChops.multiply(im.convert("RGB"), tint); im = Image.merge("RGBA", (*rgb.split(), im.getchannel("A")))
    x0, y0 = int(fx - ax), int(fy - ay)
    if shadow:
        sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([fx - ppm * 0.34, fy - ppm * 0.06, fx + ppm * 0.34, fy + ppm * 0.07], fill=(20, 8, 2, 150))
        canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(ppm * 0.04)))
    if clip is not None:
        a = im.getchannel("A"); ImageDraw.Draw(a).rectangle([0, clip - y0, im.width, im.height], fill=0); im.putalpha(a)
    canvas.alpha_composite(im, (x0, y0))
VIG = None
def frame(t):
    global VIG
    c = BG.copy()
    place(c, BERT, bert(t), "keeper", lift=0.38, clip=BAR_Y, shadow=False, x=410)
    place(c, PERCY, percy(t), "right", x=960); place(c, ALF, alf(t), "left", x=530)
    # camera: slow push toward the two of them, a hit of shake on the point; foreground moves faster (parallax)
    u = ease(t / DUR); s = lerp(0.8, 0.7, u); cx, cy = lerp(730, 735, u), lerp(1370, 1400, u)
    sh = max(0, 1 - (t - 2.45) / 0.35) * 10 if t >= 2.45 else 0; cx += sh * math.sin(t * 90); cy += sh * math.cos(t * 77)
    fg_off = (lerp(0, -90, u), lerp(0, 60, u)); c.alpha_composite(FG, (int(fg_off[0]), int(fg_off[1])))
    w, h = OW * s, OH * s; out = c.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((OW, OH), Image.LANCZOS).convert("RGB")
    if VIG is None:
        m = Image.new("L", (OW, OH), 0); ImageDraw.Draw(m).ellipse([-260, -200, OW + 260, OH + 200], fill=255); VIG = m.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(out, Image.new("RGB", (OW, OH), (20, 8, 4)), VIG.point(lambda v: int(90 + v * 165 / 255)))
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [0.3, 1.2, 2.2, 2.7, 3.5, 5.5]; ims = [frame(t).resize((270, 480)) for t in ts]
        sheet = Image.new("RGB", (270 * len(ts), 480)); [sheet.paste(im, (270 * i, 0)) for i, im in enumerate(ims)]; sheet.save("/tmp/comp.png")
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(int(DUR * FPS)): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok")
