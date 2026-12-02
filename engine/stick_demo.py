"""10s demo of the hand-drawn stick-figure style (black outlines, white round heads, flat colours, line boil)."""
import math, subprocess, sys, json, random
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, SS = 1080, 1920, 30, 2
MARK = "/tmp/pm.ttf"; INK = (20, 18, 18)
WORDS = json.load(open("/home/claude/sun/words.json"))
def at(w, n=0): return [x for x in WORDS if x[0].lower().strip(".,?!") == w][n][1] - 0.1
CUTS = [0, at("forever"), at("imagine"), at("you"), 10.0]
class Pen:
    """Draws with a slightly wobbly, hand-drawn line that 'boils' every 3 frames."""
    def __init__(s, im, seed): s.d = ImageDraw.Draw(im); s.r = random.Random(seed)
    def j(s, a=3): return s.r.uniform(-a, a) * SS
    def P(s, x, y, a=3): return (x * SS + s.j(a), y * SS + s.j(a))
    def line(s, pts, w=7, col=INK):
        pp = [s.P(x, y) for x, y in pts]; s.d.line(pp, fill=col, width=int(w * SS), joint="curve")
        for p in (pp[0], pp[-1]): s.d.ellipse([p[0] - w * SS / 2, p[1] - w * SS / 2, p[0] + w * SS / 2, p[1] + w * SS / 2], fill=col)
    def circle(s, x, y, r, fill=(255, 255, 255), w=7):
        pts = [s.P(x + math.cos(a / 24 * 2 * math.pi) * r, y + math.sin(a / 24 * 2 * math.pi) * r, 1.5) for a in range(25)]
        s.d.polygon(pts, fill=fill); s.d.line(pts, fill=INK, width=int(w * SS), joint="curve")
    def poly(s, pts, fill, w=6):
        pp = [s.P(x, y, 2) for x, y in pts]; s.d.polygon(pp, fill=fill); s.d.line(pp + [pp[0]], fill=INK, width=int(w * SS), joint="curve")
    def text(s, x, y, t, sz, col=INK):
        s.d.text((x * SS, y * SS), t, font=ImageFont.truetype(MARK, int(sz * SS)), fill=col, anchor="mm")
def hair(p, x, y, r):
    for k in range(13):   # curly hair: overlapping black bumps over the top of the head
        a = math.pi * (0.95 + k / 12 * 1.1); p.d.ellipse([(x + math.cos(a) * r * 0.95 - r * 0.3) * SS, (y + math.sin(a) * r * 0.95 - r * 0.3) * SS, (x + math.cos(a) * r * 0.95 + r * 0.3) * SS, (y + math.sin(a) * r * 0.95 + r * 0.3) * SS], fill=INK)
def head(p, x, y, r, face="calm", look=(0, 0), blink=False):
    p.circle(x, y, r); hair(p, x, y, r)
    for sg in (-1, 1):
        ex, ey = x + sg * r * 0.3 + r * 0.12, y + r * 0.05; er = r * (0.2 if face == "shock" else 0.16)
        if blink: p.line([(ex - er, ey), (ex + er, ey)], 6); continue
        p.circle(ex, ey, er, w=5); pr = er * (0.35 if face == "shock" else 0.5)
        p.d.ellipse([(ex + look[0] * er * 0.4 - pr) * SS, (ey + look[1] * er * 0.4 - pr) * SS, (ex + look[0] * er * 0.4 + pr) * SS, (ey + look[1] * er * 0.4 + pr) * SS], fill=INK)
    mx, my = x + r * 0.12, y + r * 0.5
    if face == "shock": p.circle(mx, my, r * 0.13, fill=INK, w=4)
    elif face == "smile": p.d.arc([(mx - r * 0.25) * SS, (my - r * 0.2) * SS, (mx + r * 0.25) * SS, (my + r * 0.12) * SS], 20, 160, fill=INK, width=6 * SS)
    else: p.line([(mx - r * 0.15, my), (mx + r * 0.15, my - r * 0.02)], 6)
    if face == "shock":
        for sg in (-1, 1): p.line([(x + sg * r * 0.3 + r * 0.12 - r * 0.16, y - r * 0.38), (x + sg * r * 0.3 + r * 0.12 + r * 0.16, y - r * 0.42 - sg * r * 0.05)], 6)
def stick(p, x, fy, s, t, face="calm", pose="stand", look=(0, 0), blink=False):
    hip = (x, fy - 260 * s); neck = (x, fy - 520 * s)
    sw = math.sin(t * 2) * 6 * s
    if pose == "point_up": arms = [((x - 70 * s, fy - 400 * s), (x - 60 * s, fy - 300 * s)), ((x + 150 * s, fy - 470 * s), (x + 270 * s, fy - 620 * s + sw))]
    elif pose == "hands_head": arms = [((x - 110 * s, fy - 470 * s), (x - 70 * s, fy - 640 * s)), ((x + 110 * s, fy - 470 * s), (x + 70 * s, fy - 640 * s))]
    else: arms = [((x - 60 * s, fy - 400 * s + sw), (x - 70 * s, fy - 280 * s)), ((x + 60 * s, fy - 400 * s - sw), (x + 70 * s, fy - 280 * s))]
    for el, ha in arms: p.line([neck, el, ha], 8 * s ** 0.3)
    p.line([neck, hip], 8 * s ** 0.3)
    for sg in (-1, 1): p.line([hip, (x + sg * 55 * s, fy - 120 * s), (x + sg * 75 * s, fy)], 8 * s ** 0.3); p.line([(x + sg * 75 * s, fy), (x + sg * 75 * s + sg * 30 * s, fy)], 8 * s ** 0.3)
    head(p, x, fy - 640 * s, 120 * s, face, look, blink)
def sky_ground(p, horizon, sky=(130, 205, 240), ground=(222, 176, 104)):
    p.d.rectangle([0, 0, W * SS, horizon * SS], fill=sky); p.d.rectangle([0, horizon * SS, W * SS, H * SS], fill=ground)
    p.line([(0, horizon), (W, horizon)], 6)
    for bx in (90, 380, 820, 1000): p.poly([(bx - 70, horizon), (bx - 40, horizon - 50), (bx, horizon - 70), (bx + 40, horizon - 45), (bx + 70, horizon)], (95, 140, 90), 5)
    for rx, ry in ((200, horizon + 420), (760, horizon + 600), (930, horizon + 300)): p.poly([(rx - 40, ry), (rx - 20, ry - 28), (rx + 25, ry - 30), (rx + 45, ry)], (130, 130, 135), 5)
def sun(p, x, y, r, t):
    for k in range(14):
        a = k / 14 * 2 * math.pi + t * 0.3; L = r + 60 + 15 * math.sin(t * 4 + k)
        p.line([(x + math.cos(a) * (r + 25), y + math.sin(a) * (r + 25)), (x + math.cos(a) * L, y + math.sin(a) * L)], 9, (240, 170, 30))
    p.circle(x, y, r, fill=(255, 215, 70), w=8)
def shot0(p, t):   # street/desert, guy points up at a huge stuck sun, title
    sky_ground(p, 1250); sun(p, 800, 640, 150, t)
    stick(p, 360, 1650, 1.25, t, face="shock" if t > 0.8 else "calm", pose="point_up" if t > 0.5 else "stand", look=(0.6, -0.8))
    p.text(540, 230, "WHAT IF THE SUN", 62); p.text(540, 320, "NEVER SET?", 92, (200, 40, 30))
def shot1(p, t):   # FOREVER: big face close-up, sun reflected in his eyes
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(130, 205, 240)); sun(p, 880, 260, 120, t)
    head(p, 500, 1150, 430 + 20 * t, "shock", (0.5, -0.7))
    p.text(540, 520 - 10 * t, "FOREVER.", 150 + 15 * t, (200, 40, 30))
def bedroom(p):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(240, 222, 190)); p.d.rectangle([0, 1450 * SS, W * SS, H * SS], fill=(170, 120, 80)); p.line([(0, 1450), (W, 1450)], 6)
    p.poly([(600, 300), (1000, 300), (1000, 900), (600, 900)], (150, 215, 245), 8); p.line([(800, 300), (800, 900)], 7); p.line([(600, 600), (1000, 600)], 7)
    p.circle(900, 420, 60, fill=(255, 215, 70), w=6)
    p.poly([(820, 1180), (1020, 1180), (1020, 1300), (820, 1300)], (60, 55, 60), 6); p.poly([(800, 1300), (1040, 1300), (1040, 1460), (800, 1460)], (150, 100, 65), 6)
    p.d.text((920 * SS, 1240 * SS), "3:00", font=ImageFont.truetype(MARK, 70 * SS), fill=(255, 70, 50), anchor="mm")
def shot2(p, t):   # wakes up and sits bolt upright, sunbeam through the window
    bedroom(p); lay = ImageDraw.Draw(p.im, "RGBA"); lay.polygon([(600 * SS, 300 * SS), (1000 * SS, 300 * SS), (500 * SS, 1600 * SS), (0, 1500 * SS)], fill=(255, 240, 160, 70))
    up = min(1, max(0, (t - 0.6) / 0.35)); yy = 1190 - 120 * up
    if up < 1: head(p, 300, yy, 115, "calm", blink=True)
    else: stick(p, 330, 1440, 1.0, t, face="shock", look=(1, -0.3))
    p.poly([(80, 1210), (760, 1210), (760, 1470), (80, 1470)], (90, 140, 200), 7)   # duvet
    p.poly([(60, 1150), (120, 1150), (120, 1470), (60, 1470)], (150, 100, 65), 6)
    if up >= 1 and t > 1.3: p.text(560, 1080, "?!", 120, (200, 40, 30))
def shot3(p, t):   # POV holding the phone: breaking news
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(240, 222, 190)); sh = 6 * math.sin(t * 3)
    p.poly([(280, 450 + sh), (800, 450 + sh), (800, 1450 + sh), (280, 1450 + sh)], (40, 40, 45), 9); p.poly([(310, 500 + sh), (770, 500 + sh), (770, 1400 + sh), (310, 1400 + sh)], (250, 250, 250), 5)
    p.poly([(310, 560 + sh), (770, 560 + sh), (770, 650 + sh), (310, 650 + sh)], (210, 50, 40), 4); p.text(540, 605 + sh, "BREAKING", 54, (255, 255, 255))
    p.text(540, 760 + sh, "THE SUN", 72); p.text(540, 860 + sh, "IS STUCK", 72, (200, 40, 30))
    sun(p, 540, 1130 + sh, 110, t)
    for hx in (300, 780): p.circle(hx, 1300 + sh, 75, fill=(255, 255, 255), w=7)   # thumbs/hands
    for sg, hx in ((-1, 300), (1, 780)): p.line([(hx, 1370 + sh), (hx + sg * 60, 1920)], 9)
SHOTS = [shot0, shot1, shot2, shot3]
def frame(T):
    i = max(j for j in range(4) if CUTS[j] <= T); t = T - CUTS[i]
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i); p.im = im
    SHOTS[i](p, t)
    z = 1 + 0.04 * t; o = im.resize((W, H), Image.LANCZOS, box=(W * SS * (1 - 1 / z) / 2, H * SS * (1 - 1 / z) / 2, W * SS * (1 + 1 / z) / 2, H * SS * (1 + 1 / z) / 2))
    return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [1.5, 3.2, 5.5, 9.0]; sh = Image.new("RGB", (270 * 4, 480))
        for k, T in enumerate(ts): sh.paste(frame(T).resize((270, 480)), (270 * k, 0))
        sh.save("/tmp/stick.png"); sys.exit()
    out = sys.argv[2]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "/home/claude/sun/vo.wav", "-filter_complex", "[1:a]atrim=0:10,loudnorm=I=-15[a]", "-map", "0:v", "-map", "[a]",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-t", "10", out], stdin=subprocess.PIPE)
    for fr in range(10 * FPS): p.stdin.write(frame(fr / FPS).tobytes())
    p.stdin.close(); p.wait(); print("ok")
