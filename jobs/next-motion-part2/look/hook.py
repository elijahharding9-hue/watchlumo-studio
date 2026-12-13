"""Motion Detected Part 2 - HOOK (0-8s). Recap flash -> 'you picked A' -> 3D slide under bed -> dial 911 POV -> whisper close-up."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, "/home/claude/v3d")
import nmcomp as N
from nmcomp import F, ease, lerp, OW, OH, YELLOW
FPS = 30; D = "/home/claude/p2"
W = json.load(open(f"{D}/hook_words.json")); END = 8.15
def at(i): return W[i][1]
T_PICK, T_SO, T_AND, T_YOU = at(3), at(4) - 0.08, at(10) - 0.05, at(15) - 0.12
def fr(folder, t, n):
    k = min(n - 1, int(t * 24)); return Image.open(f"{D}/{folder}/{k:04d}.png").convert("RGB").resize((OW, OH), Image.LANCZOS)
NB = len([f for f in os.listdir(f"{D}/fB") if f.endswith(".png")])
DS = {k: Image.open(f"{D}/d_{k}.png").convert("RGB").resize((OW, OH), Image.LANCZOS) for k in ("scared", "flat")} if os.path.exists(f"{D}/d_flat.png") else None
def dshot(t, mouth=False):
    im = DS["flat" if mouth and int(t * 7) % 2 else "scared"]; z = 1 + 0.16 * ease(t / 3.4); w, h = OW / z, OH / z
    cx, cy = OW / 2 + 20 * math.sin(t * 1.1), OH * 0.5 + 10 * math.sin(t * 1.6)
    o = im.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((OW, OH), Image.LANCZOS)
    return ImageEnhance.Brightness(o).enhance(0.93 + 0.07 * math.sin(t * 23))
def stamp(o, text, y, t, col=(230, 40, 40)):
    d = ImageDraw.Draw(o); sc = 1 + 0.7 * max(0, 1 - t / 0.16); f = F(int(100 * sc)); w = d.textlength(text, font=f)
    d.rounded_rectangle([540 - w / 2 - 36, y - 80 * sc, 540 + w / 2 + 36, y + 80 * sc], radius=22, fill=col, outline=(0, 0, 0), width=7); d.text((540, y), text, font=f, fill=(255, 255, 255), anchor="mm")
def dial(t):
    s = Image.new("RGB", (900, 1950), (10, 10, 14)); d = ImageDraw.Draw(s); typed = "".join(ch for ch, tt in (("9", at(12)), ("1", at(13)), ("1", at(14))) if T_AND + t >= tt)
    d.text((450, 330), typed or " ", font=F(170, "Medium"), fill=(255, 255, 255), anchor="mm")
    keys = "123456789*0#"; hot = {"9": at(12), "1": max(at(13), at(14))}
    for i, k in enumerate(keys):
        x = 190 + (i % 3) * 260; y = 640 + (i // 3) * 250; on = k in hot and 0 <= T_AND + t - (at(12) if k == "9" else (at(14) if T_AND + t >= at(14) else at(13))) < 0.22
        d.ellipse([x - 100, y - 100, x + 100, y + 100], fill=(200, 200, 210) if on else (52, 52, 60)); d.text((x, y), k, font=F(90, "Medium"), fill=(20, 20, 20) if on else (255, 255, 255), anchor="mm")
    call = T_AND + t >= W[14][2]
    d.ellipse([350, 1640, 550, 1840], fill=(52, 199, 89)); d.text((450, 1740), "CALL", font=F(44), fill=(255, 255, 255), anchor="mm")
    if call: d.text((450, 470), "calling…", font=F(56, "Medium"), fill=(150, 220, 160), anchor="mm")
    return s
def shot(T):
    if T < 0.55:   # recap flash: Part 1 living-room camera pointed at your room
        t = T; f = N.cctv(N.stairs_feed(t), t, "LIVING ROOM", "02:58:41").resize((1280, 720)); bg = f.resize((int(1280 * 2.67), 1920)).crop((int(1280 * 2.67 / 2 - 540 - 60 * t), 0, int(1280 * 2.67 / 2 + 540 - 60 * t), 1920))
        o = bg.copy(); d = ImageDraw.Draw(o); d.rounded_rectangle([300, 260, 780, 360], radius=18, fill=(0, 0, 0)); d.text((540, 310), "LAST TIME…", font=F(56), fill=YELLOW, anchor="mm"); return o
    if T < T_SO:   # the A/B choice from Part 1, A gets picked
        t = T - 0.55; o = N.ending(N.at("what do you") + 0.3, N.at("what do you")); z = 1 + 0.06 * ease(t / 1.2)
        o = o.resize((int(OW * z), int(OH * z))).crop((int((OW * z - OW) / 2), int((OH * z - OH) * 0.7), int((OW * z - OW) / 2) + OW, int((OH * z - OH) * 0.7) + OH))
        if T >= T_PICK:
            d = ImageDraw.Draw(o); k = T - T_PICK; d.rounded_rectangle([86, 1396 - 4, 994, 1574], radius=28, outline=(80, 230, 120), width=12)
            stamp(o, "YOU PICKED A", 760, k, (40, 170, 80))
        return o
    if T < T_AND:  # 3D: drop and slide under the bed
        return fr("fB", T - T_SO, NB)
    if T < T_YOU:  # POV: dial 911 under the bed
        t = T - T_AND; bg = ImageEnhance.Brightness(DS["scared"].filter(ImageFilter.GaussianBlur(14))).enhance(0.6)
        return N.hand_phone(bg, dial(t), t, tilt=-3 + 2 * math.sin(t * 2), zoom=1.0)
    t = T - T_YOU; o = dshot(t, T > W[16][1] + 0.9 and T < W[20][2])   # whisper close-up
    if T > W[17][1]:
        d = ImageDraw.Draw(o); a = min(1, (T - W[17][1]) / 0.2)
    return o
GROUPS = [[0, 1, 2], [3], [4, 5, 6], [7, 8, 9], [10, 11], [12, 13, 14], [15, 16], [17, 18, 19], [20]]
KEY = {"a", "slide", "bed", "nine", "one", "whisper", "someone's", "house"}
def caption(o, T):
    if T > W[-1][2] + 0.3 or T_AND <= T < T_YOU: return
    i = max([k for k, w in enumerate(W) if w[1] <= T + 0.02] or [0]); g = next(g for g in GROUPS if i in g); d = ImageDraw.Draw(o); f = F(88)
    txt = [W[k][0].upper().strip('".,') for k in g]; txt = ["911" if x == "NINE" else x for x in txt]
    if g == [12, 13, 14]: txt = ["911"]
    ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w, wd in zip(txt, ws):
        c = YELLOW if w.lower() in KEY or w == "911" else (255, 255, 255)
        d.text((x, 1230), w, font=f, fill=c, anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
def badge(o):
    d = ImageDraw.Draw(o); d.rounded_rectangle([40, 70, 210, 130], radius=14, fill=YELLOW, outline=(0, 0, 0), width=4); d.text((125, 100), "PART 2", font=F(36), fill=(0, 0, 0), anchor="mm")
CUTS = [0.55, T_SO, T_AND, T_YOU]
def frame(T):
    o = shot(T).convert("RGB")
    for c in CUTS:
        if 0 <= T - c < 0.08: o = Image.blend(o, Image.new("RGB", o.size, (255, 255, 255)), (1 - (T - c) / 0.08) * 0.35)
    if T > T_YOU: o = Image.blend(o, Image.new("RGB", o.size, (0, 0, 0)), 0)
    caption(o, T); badge(o); return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [0.2, 1.2, 2.0, 2.9, 3.3, 4.3, 5.5, 7.5]; c = Image.new("RGB", (270 * 8, 480))
        for i, t in enumerate(ts): c.paste(frame(t).resize((270, 480)), (i * 270, 0))
        c.save(sys.argv[2]); print("ok", T_SO, T_AND, T_YOU)
    else:
        out = sys.argv[2]; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for k in range(int(END * FPS)): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); print("ok", out)
