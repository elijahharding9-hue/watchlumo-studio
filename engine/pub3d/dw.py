"""Dire wolves Short in the new look: 3D plates (forest / lab) + 2D cartoon cast and animals, slow camera moves, smooth crossfades, white bold labels.
Scene start times come from the voice's word timings (words.json); without it they use the planned estimates."""
import json, math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
sys.path.insert(0, "/home/claude/v3d")
from cast import draw, SCI1, SCI2, ease, lerp
from animals import wolf, wolf_face, mammoth, dodo, WHITE_FUR, GREY_FUR
HERE = "/home/claude/v3d"; OW, OH, FPS = 1080, 1920, 30
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"; BLACK = "/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf"
if not os.path.exists(BLACK): BLACK = BOLD
class Plate:
    def __init__(s, name, js):
        s.bg = Image.open(f"{HERE}/{name}_bg.png").convert("RGBA"); s.fg = Image.open(f"{HERE}/{name}_fg.png").convert("RGBA"); j = json.load(open(f"{HERE}/{js}.json")); s.sp = j["spots"]; s.j = j
        if s.bg.size != (1404, 2496): s.bg = s.bg.resize((1404, 2496)); s.fg = s.fg.resize((1404, 2496))
P_FOREST = Plate("forest_plain", "forest_plain"); P_SECRET = Plate("forest_secret", "forest_secret") if os.path.exists(f"{HERE}/forest_secret_bg.png") else P_FOREST; P_LAB = Plate("lab", "lab")
# ---------------------------------------------------------------- timing
WJ = os.environ.get("DWJOB", "/home/claude/dw") + "/words.json"
PLAN = [("hook", "scientists just", 0.0), ("what", "it's called", 3.2), ("how", "so how do", 7.6), ("dna", "you start with", 11.0), ("worked", "and it worked", 16.0),
        ("khaleesi", "and one of", 19.6), ("pack", "there are five", 23.4), ("mammoth", "and after the", 28.4), ("end", "so is this", 31.6)]
END_EST = 37.0
if os.path.exists(WJ):
    WORDS = json.load(open(WJ)); WS = [w[0].lower().strip('.,?!"…:') for w in WORDS]
    def at(ph):
        p = ph.split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[0]][1] - 0.08 if hits else None
    STARTS = [(n, 0.0 if i == 0 else at(ph)) for i, (n, ph, _) in enumerate(PLAN)]; END = WORDS[-1][2] + 1.6
else:
    def at(ph): return None
    STARTS = [(n, t) for n, _, t in PLAN]; END = END_EST
def word(ph, scene, est):   # local time (within scene) when a phrase is spoken
    t = at(ph); s0 = dict(STARTS)[scene]; return (t - s0) if t is not None else est
# ---------------------------------------------------------------- drawing helpers
def F(sz, black=True): return ImageFont.truetype(BLACK if black else BOLD, sz)
def label(im, txt, y, sz, col=(255, 255, 255), t=1.0, key=None, keycol=(120, 220, 255)):
    """Reference look: big white bold text, thick black outline, pops in. key = word drawn in keycol."""
    if t <= 0: return
    s = min(1.0, 0.6 + 0.4 * ease(t / 0.25)) if t < 0.25 else 1.0; f = F(int(sz * s)); d = ImageDraw.Draw(im)
    parts = txt.split(" "); widths = [d.textlength(p + " ", font=f) for p in parts]; x = OW / 2 - (sum(widths) - d.textlength(" ", font=f)) / 2
    for p, w in zip(parts, widths):
        c = keycol if key and p.strip(",.!?").upper() == key.upper() else col
        d.text((x, y), p, font=f, fill=c, anchor="lm", stroke_width=max(6, sz // 9), stroke_fill=(10, 10, 16)); x += w
def place(canvas, img_anchor, fx, fy, shadow_w=0):
    im, ax, ay = img_anchor
    if shadow_w:
        sh = Image.new("RGBA", canvas.size); ImageDraw.Draw(sh).ellipse([fx - shadow_w, fy - shadow_w * 0.14, fx + shadow_w, fy + shadow_w * 0.14], fill=(10, 20, 40, 120)); canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow_w * 0.12)))
    canvas.alpha_composite(im, (int(fx - ax), int(fy - ay)))
def tint(img_anchor, col):
    im, ax, ay = img_anchor; rgb = ImageChops.multiply(im.convert("RGB"), Image.new("RGB", im.size, col)); return Image.merge("RGBA", (*rgb.split(), im.getchannel("A"))), ax, ay
MOON = (205, 222, 255); LABLIGHT = (238, 246, 255)
def person(spec, pose, plate, spot, x=None, scale=1.0, lift=0.0):
    fx, fy, ppm = plate.sp[spot]; fx = x if x is not None else fx; fy -= lift * ppm
    return draw(spec, pose, spec["h"] * ppm * scale), fx, fy, ppm
SNOW = [(random.Random(i).uniform(0, 1404), random.Random(i + 99).uniform(0, 2496), random.Random(i + 7).uniform(3, 9), random.Random(i + 3).uniform(40, 120)) for i in range(160)]
def snow(c, t, amt=1.0):
    d = ImageDraw.Draw(c)
    for x, y, r, v in SNOW[: int(160 * amt)]:
        yy = (y + t * v * 2.2) % 2496; xx = (x + math.sin(t * 0.8 + y) * 30 + t * 25) % 1404; d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 255, 255, 200))
def cam(c, cx, cy, s, t=0.0, shake=0.0):
    w, h = OW * s, OH * s; cx += shake * math.sin(t * 60); cy += shake * math.cos(t * 47)
    return c.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((OW, OH), Image.LANCZOS)
def move(u, a, b): e = ease(u); return tuple(lerp(x, y, e) for x, y in zip(a, b))
VIG = None
def finish(o):
    global VIG
    if VIG is None:
        m = Image.new("L", (OW, OH), 0); ImageDraw.Draw(m).ellipse([-300, -200, OW + 300, OH + 200], fill=255); VIG = m.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(70 + v * 185 / 255))
    return Image.composite(o, Image.new("RGB", (OW, OH), (6, 8, 16)), VIG)
# ---------------------------------------------------------------- scenes: each returns an output frame (RGB, OW x OH)
def s_hook(t, u):   # huge white wolf face in the snow, glowing eyes, snarl builds
    c = P_FOREST.bg.copy(); snow(c, t, 0.6)
    fx, fy = 702, 1520 + 25 * math.sin(t * 1.2); face = wolf_face(760, t + 1.3, snarl=0.6 + 0.4 * min(1, t / 1.2)); place(c, face, fx, fy)
    c.alpha_composite(P_FOREST.fg); snow(c, t + 3, 0.5)
    z = 0.8 + 0.2 * (1 - ease(min(1, t / 0.6)))   # fast punch-in on frame 1, then a slow creep
    o = cam(c, 702, 1440, z - 0.06 * ease(u), t); o = o.convert("RGBA")
    label(o, "EXTINCT ANIMAL", 260, 90, t=1.0, key="EXTINCT", keycol=(255, 120, 110)); label(o, "BACK TO LIFE", 370, 104, t=1.0, key="LIFE", keycol=(120, 220, 255))
    return o
def s_what(t, u):   # the dire wolf walks into the clearing (left -> right), stops and howls
    c = P_FOREST.bg.copy(); snow(c, t, 1.0); fx0, fy, ppm = P_FOREST.sp["wolf"]
    stop = word("the last one", "what", 1.8); k = min(1, t / max(0.5, stop)); x = lerp(240, 600, ease(k)); howl = ease(min(1, max(0, (t - stop - 0.4) / 0.6)))
    w = wolf(WHITE_FUR, px_h=0.8 * ppm, phase=t * 7, walk=1 - k if k < 1 else 0, howl=0.75 * howl, glow=howl > 0.3); place(c, tint(w, MOON), x, fy, shadow_w=ppm * 0.9)
    c.alpha_composite(P_FOREST.fg)
    o = cam(c, *move(u, (640, 1330, 0.86), (680, 1330, 0.8)), t).convert("RGBA")
    if t < stop: label(o, "A DIRE WOLF", 300, 104, t=t - 0.2, key="DIRE")
    else: label(o, "EXTINCT FOR", 260, 80, t=t - stop); label(o, "12,000 YEARS", 370, 104, t=t - stop - 0.1, key="12,000", keycol=(255, 120, 110))
    return o
def screen(c, t, mode):   # 2D overlay on the lab's big screen: "???" or a DNA helix with code being rewritten
    x0, y0, x1, y1 = P_LAB.j["screen"]; w, h = x1 - x0, y1 - y0; lay = Image.new("RGBA", c.size); d = ImageDraw.Draw(lay)
    d.rectangle([x0, y0, x1, y1], fill=(8, 22, 44, 255))
    if mode == "q":
        f = F(int(h * 0.55)); d.text(((x0 + x1) / 2, (y0 + y1) / 2), "???", font=f, fill=(255, 210, 90), anchor="mm")
    else:
        for i in range(40):   # helix
            xx = x0 + w * 0.06 + i * w * 0.022; ph = i * 0.45 + t * 2.4; a = (y0 + y1) / 2 + math.sin(ph) * h * 0.3; b = (y0 + y1) / 2 - math.sin(ph) * h * 0.3
            d.line([xx, a, xx, b], fill=(80, 160, 220, 200), width=3)
            for yy, col in ((a, (120, 230, 255)), (b, (255, 120, 190))): d.ellipse([xx - 6, yy - 6, xx + 6, yy + 6], fill=col)
        f = F(int(h * 0.09), False); rr = random.Random(int(t * 6)); xs = x0 + w * 0.62
        for row in range(6):
            line = "".join(rr.choice("ATGC") for _ in range(9)); y = y0 + h * 0.15 + row * h * 0.13
            d.text((xs, y), line, font=f, fill=(140, 255, 190) if row == int(t * 2) % 6 else (120, 170, 220), anchor="lm")
            if row == int(t * 2) % 6: d.rectangle([xs - 6, y - h * 0.06, x1 - 10, y + h * 0.06], outline=(140, 255, 190), width=3)
    c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    g = lay.filter(ImageFilter.GaussianBlur(30)); c.alpha_composite(Image.blend(Image.new("RGBA", c.size), g, 0.35))
def s_how(t, u):   # scientist stares at "???" on the screen, scratches head
    c = P_LAB.bg.copy(); screen(c, t, "q")
    scratch = 30 * math.sin(t * 9)
    sh_ = 8 * math.sin(t * 4); im = person(SCI1, dict(L=(62 + sh_, 70, None), R=(62 + sh_, 70, None), look=-0.9, brow=1, mood="o" if t > 1 else "flat"), P_LAB, "sci_r", x=700)
    place(c, tint(im[0], LABLIGHT), im[1], im[2], shadow_w=im[3] * 0.4); c.alpha_composite(P_LAB.fg)
    o = cam(c, *move(u, (540, 1360, 0.78), (560, 1320, 0.7)), t).convert("RGBA")
    label(o, "BUT HOW?", 300, 110, t=t - 0.3, key="HOW?", keycol=(255, 210, 90)); return o
def s_dna(t, u):   # grey wolf in the glass pen; scientist points at the DNA being rewritten like a cheat code
    c = P_LAB.bg.copy(); screen(c, t, "dna"); px, py, ppm = P_LAB.sp["pen"]
    gk = word("until it grows", "dna", 3.4); morph = ease(min(1, max(0, (t - gk) / 1.0)))
    fur = tuple(tuple(int(lerp(a, b, morph)) for a, b in zip(GREY_FUR[i], WHITE_FUR[i])) for i in range(2))
    w = wolf(fur, px_h=1.0 * ppm * (1 + 0.2 * morph), phase=0, walk=0); place(c, tint(w, LABLIGHT), px - 480, py, shadow_w=ppm * 0.7)
    im = person(SCI2, dict(L=(118, -6, None), look=-0.8, mood="smile", brow=-0.5), P_LAB, "mid", x=620)
    place(c, tint(im[0], LABLIGHT), im[1], im[2], shadow_w=im[3] * 0.4); c.alpha_composite(P_LAB.fg)
    o = cam(c, *move(u, (720, 1420, 0.88), (730, 1420, 0.82)), t).convert("RGBA")
    cc = word("like a cheat", "dna", 2.0)
    if t < cc: label(o, "GREY WOLF DNA", 290, 92, t=t - 0.2, key="DNA")
    else: label(o, "REWRITTEN LIKE A", 260, 72, t=t - cc); label(o, "CHEAT CODE", 360, 108, t=t - cc - 0.1, key="CHEAT", keycol=(140, 255, 190))
    return o
def s_worked(t, u):   # one big fluffy pup up front, both scientists cheering behind it
    c = P_LAB.bg.copy(); screen(c, t + 5, "dna"); px, py, ppm = P_LAB.sp["pen"]
    cheer = abs(math.sin(t * 5)) * 20
    for spec, x, lk in ((SCI1, 430, 0.6), (SCI2, 1000, -0.6)):
        im = person(spec, dict(L=(150 + cheer, -30, None), R=(150 + cheer, -30, None), look=lk, mood="smile"), P_LAB, "pen", x=x)
        place(c, tint(im[0], LABLIGHT), im[1], im[2], shadow_w=im[3] * 0.4)
    mx, my, mppm = P_LAB.sp["mid"]
    w = wolf(WHITE_FUR, px_h=0.55 * mppm, young=1, phase=t * 5, walk=0.3); place(c, tint(w, LABLIGHT), 640, my, shadow_w=mppm * 0.45)
    c.alpha_composite(P_LAB.fg)
    o = cam(c, *move(u, (720, 1400, 0.86), (720, 1420, 0.8)), t).convert("RGBA")
    label(o, "IT WORKED", 300, 120, t=t - 0.1, key="WORKED", keycol=(140, 255, 190)); return o
def s_khaleesi(t, u):   # close on a white pup with a "KHALEESI" name tag
    c = P_LAB.bg.copy(); px, py, ppm = P_LAB.sp["pen"]
    w = wolf(WHITE_FUR, px_h=0.9 * ppm, young=1, phase=0, walk=0); place(c, tint(w, LABLIGHT), px - 420, py, shadow_w=ppm * 0.5)
    bb = w[0].getbbox(); hx = px - 420 - w[1] + bb[2] - 0.35 * (bb[2] - bb[0]); hy = py - w[2] + bb[1] + 0.45 * (bb[3] - bb[1])
    d = ImageDraw.Draw(c); tx, ty = hx, hy
    sw = math.sin(t * 3) * 4; d.rounded_rectangle([tx - 90 + sw, ty - 26, tx + 90 + sw, ty + 26], radius=14, fill=(250, 210, 80), outline=(20, 16, 22), width=5)
    d.text((tx + sw, ty), "KHALEESI", font=F(30), fill=(30, 24, 30), anchor="mm")
    c.alpha_composite(P_LAB.fg)
    o = cam(c, *move(u, (px - 420, py - 0.5 * ppm, 0.6), (px - 410, py - 0.5 * ppm, 0.55)), t).convert("RGBA")
    got = word("like in game", "khaleesi", 2.0)
    if t < got: label(o, "THIS ONE'S NAMED...", 330, 84, t=t - 0.2)
    else: label(o, "LIKE GAME OF THRONES", 330, 74, t=t - got, key="THRONES", keycol=(255, 210, 90))
    return o
def s_pack(t, u):   # five white wolves behind a fence, floodlight, TOP SECRET
    pl = P_SECRET; c = pl.bg.copy(); snow(c, t, 0.8); fx, fy, ppm = pl.sp["pack"]
    for i, (x, dy, sc_) in enumerate(((360, -0.45, 0.85), (640, -0.5, 0.85), (300, 0.95, 1.15), (580, 1.0, 1.15), (860, 0.95, 1.15))):
        w = wolf(WHITE_FUR, px_h=sc_ * ppm, phase=t * 6 + i, walk=0.4, glow=(i == 4)); place(c, tint(w, MOON), x + t * 10, fy + dy * ppm, shadow_w=ppm * 0.8 * sc_)
    c.alpha_composite(pl.fg)
    sec = word("kept somewhere secret", "pack", 1.8)
    o = cam(c, *move(u, (700, 1360, 1.0), (720, 1350, 0.95)), t).convert("RGBA")
    if t < sec: label(o, "THERE ARE 5", 300, 108, t=t - 0.15, key="5", keycol=(120, 220, 255))
    else: label(o, "SECRET LOCATION", 300, 92, t=t - sec, key="SECRET", keycol=(255, 110, 100))
    return o
def s_mammoth(t, u):   # a woolly mammoth walks out of the snow, left -> right
    c = P_FOREST.bg.copy(); snow(c, t, 1.0); fx, fy, ppm = P_FOREST.sp["far"]
    fx, fy, ppm = P_FOREST.sp["wolf"]; m = mammoth(px_h=1.9 * ppm, phase=t * 3, walk=1); place(c, tint(m, MOON), lerp(430, 600, ease(min(1, t / 3.0))), fy, shadow_w=ppm * 1.4)
    c.alpha_composite(P_FOREST.fg)
    o = cam(c, *move(u, (690, 1300, 1.0), (700, 1300, 0.95)), t).convert("RGBA")
    label(o, "NEXT UP:", 250, 78, t=t - 0.4); label(o, "WOOLLY MAMMOTH", 360, 96, t=t - 0.55, key="MAMMOTH", keycol=(255, 190, 110)); return o
def s_end(t, u):   # the question; ends on the same wolf face as frame 1 (loop)
    c = P_FOREST.bg.copy(); snow(c, t, 0.6); face = wolf_face(760, t + 4, snarl=1.0); place(c, face, 702, 1520); c.alpha_composite(P_FOREST.fg)
    o = cam(c, 702, 1440, lerp(0.68, 0.86, ease(min(1, t / 3.5))), t).convert("RGBA")
    if END - (dict(STARTS)["end"] + t) < 0.5:   # last half-second = frame 1 again, so the loop is seamless
        return s_hook(0.0, 0.0)
    label(o, "COOL?", 270, 120, t=t - 0.1, key="COOL?", keycol=(140, 255, 190))
    jp = word("how jurassic park", "end", 1.6)
    label(o, "OR JURASSIC PARK?", 410, 98, t=t - jp, key="PARK?", keycol=(255, 110, 100))
    if t > jp + 0.8: label(o, "COMMENT BELOW", 1760, 66, t=t - jp - 0.8)
    return o
SCENES = {"hook": s_hook, "what": s_what, "how": s_how, "dna": s_dna, "worked": s_worked, "khaleesi": s_khaleesi, "pack": s_pack, "mammoth": s_mammoth, "end": s_end}
XF = 0.3
def frame(T):
    i = max(j for j, (n, s0) in enumerate(STARTS) if s0 <= T); n, s0 = STARTS[i]; s1 = STARTS[i + 1][1] if i + 1 < len(STARTS) else END
    o = SCENES[n](T - s0, (T - s0) / max(0.1, s1 - s0)).convert("RGB")
    if i + 1 < len(STARTS) and T > s1 - XF:   # smooth crossfade into the next scene
        n2 = STARTS[i + 1][0]; o2 = SCENES[n2](0.0, 0.0).convert("RGB"); o = Image.blend(o, o2, ease((T - (s1 - XF)) / XF))
    return finish(o)
if __name__ == "__main__":
    if sys.argv[1] == "board":   # one still per scene, labelled
        tiles = []
        for i, (n, s0) in enumerate(STARTS):
            s1 = STARTS[i + 1][1] if i + 1 < len(STARTS) else END
            for fr in (0.3, 0.8):
                T = s0 + (s1 - s0) * fr; tl = frame(T).resize((270, 480)); ImageDraw.Draw(tl).text((6, 4), f"{i + 1}.{n} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 6; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (270 * cols, 480 * rows))
        for k, tl in enumerate(tiles): sh.paste(tl, (270 * (k % cols), 480 * (k // cols)))
        sh.save(sys.argv[2]); print("ok", len(tiles))
    elif sys.argv[1] == "still":
        frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for f in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
