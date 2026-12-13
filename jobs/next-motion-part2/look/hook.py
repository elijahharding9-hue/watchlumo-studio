"""Motion Detected Part 2 - HOOK (0-8s). Recap flash -> 'you picked A' -> 3D slide under bed -> dial 911 POV -> whisper close-up."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, "/home/claude/v3d")
import nmcomp as N
from nmcomp import F, ease, lerp, OW, OH, YELLOW
FPS = 30; D = "/home/claude/p2"
W = json.load(open(f"{D}/p2_words.json")); END = float(os.environ.get("END", 25.3))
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
    d = ImageDraw.Draw(o); sc = 1 + 0.25 * max(0, 1 - t / 0.16); f = F(int(100 * sc)); w = d.textlength(text, font=f)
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
COLD = Image.open(f"{D}/h_cold.png").convert("RGB").resize((OW, OH), Image.LANCZOS)
DIAL = {k: Image.open(f"{D}/h_dial_{k}.png").convert("RGB").resize((OW, OH), Image.LANCZOS) for k in ("s0", "s1", "s2", "s3", "s4")}
BLURBG = ImageEnhance.Brightness(Image.open(f"{D}/fB/0000.png").convert("RGB").resize((OW, OH)).filter(ImageFilter.GaussianBlur(22))).enhance(0.45)
NW = len([f for f in os.listdir(f"{D}/fW") if f.endswith(".png")]) if os.path.isdir(f"{D}/fW") else 0
def push(im, t, z0, z1, dur, dx=0, dy=0):
    z = lerp(z0, z1, ease(t / dur)); w, h = OW / z, OH / z; cx, cy = OW / 2 + dx * ease(t / dur), OH / 2 + dy * ease(t / dur)
    return im.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((OW, OH), Image.LANCZOS)
def cctv_overlay(o, t):
    g = o.convert("L").convert("RGB"); o = Image.blend(o, g, 0.35); o = Image.blend(o, Image.effect_noise(o.size, 70).convert("RGB"), 0.05); d = ImageDraw.Draw(o)
    if int(t * 2.5) % 2 == 0: d.ellipse([60, 190, 100, 230], fill=(230, 40, 40))
    d.text((115, 210), "LIVE  •  BEDROOM", font=F(46), fill=(255, 255, 255), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((1020, 1830), "03:02:14", font=F(46), fill=(255, 255, 255), anchor="rm", stroke_width=3, stroke_fill=(0, 0, 0))
    for (x, y, sx, sy) in ((40, 160, 1, 1), (1040, 160, -1, 1), (40, 1880, 1, -1), (1040, 1880, -1, -1)): d.line([(x, y + sy * 90), (x, y), (x + sx * 90, y)], fill=(255, 255, 255), width=6)
    return o
def choice_card(T):
    o = BLURBG.copy(); d = ImageDraw.Draw(o); k = T - T_PICK
    d.text((540, 600), "LAST TIME YOU VOTED", font=F(64), fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    for i, (L, txt) in enumerate((("A", "HIDE UNDER THE BED + CALL 911"), ("B", "OPEN THE DOOR"))):
        y = 820 + i * 200; win = i == 0 and k >= 0; d.rounded_rectangle([90, y, 990, y + 160], radius=30, fill=(40, 170, 80) if win else (25, 25, 30), outline=(255, 255, 255) if win else (80, 80, 90), width=8)
        d.ellipse([120, y + 30, 220, y + 130], fill=YELLOW); d.text((170, y + 80), L, font=F(60), fill=(0, 0, 0), anchor="mm"); d.text((250, y + 80), txt, font=F(46), fill=(255, 255, 255) if (win or k < 0) else (130, 130, 140), anchor="lm")
    if k >= 0: stamp(o, "YOU PICKED A", 1360, k, (40, 170, 80))
    return o
T_S1 = W[21][1] - 0.06; T_S2 = W[25][1] - 0.06; T_S3 = W[28][1] - 0.06; T_S4 = W[39][1] - 0.06; T_S5 = W[41][1] - 0.06
S2 = {k: Image.open(f"{D}/s2_{k}.png").convert("RGB").resize((OW, OH), Image.LANCZOS) for k in ("call6", "call7", "call8", "call9", "call10", "recents") if os.path.exists(f"{D}/s2_{k}.png")}
def seqf(folder, t):
    n = len([f for f in os.listdir(f"{D}/{folder}") if f.endswith(".png")]); return Image.open(f"{D}/{folder}/{min(n - 1, int(t * 24)):04d}.png").convert("RGB").resize((OW, OH), Image.LANCZOS)
def hand(im, t, amt=6):
    return im.transform(im.size, Image.AFFINE, (1, 0, amt * math.sin(t * 2.3), 0, 1, amt * math.cos(t * 1.7)), Image.BICUBIC)
T_S6 = W[43][1] - 0.06; T_S7 = W[44][1] - 0.06; T_S8 = W[51][1] - 0.06; T_S9 = W[55][1] - 0.06; T_S10 = W[58][1] - 0.06; T_S11 = W[60][1] - 0.06
S3 = {k: Image.open(f"{D}/{k}.png").convert("RGB").resize((OW, OH), Image.LANCZOS) for k in ("s3_notif", "s3_notif2", "s3_shelf") if os.path.exists(f"{D}/{k}.png")}
GAM = [int(255 * ((v / 255) ** 0.55)) for v in range(256)] * 3
def flashback(o, t):
    o = o.point(GAM); g = o.convert("L").convert("RGB"); o = Image.blend(o, g, 0.7); o = Image.blend(o, Image.effect_noise(o.size, 80).convert("RGB"), 0.08)
    o = ImageEnhance.Contrast(o).enhance(1.2); d = ImageDraw.Draw(o)
    d.rounded_rectangle([300, 190, 780, 280], radius=16, fill=(170, 20, 20)); d.text((540, 235), "2 MINUTES AGO", font=F(50), fill=(255, 255, 255), anchor="mm")
    if int(t * 2.5) % 2 == 0: d.ellipse([60, 1800, 96, 1836], fill=(230, 40, 40))
    return o
def buzz(im, t, amt):
    return im.transform(im.size, Image.AFFINE, (1, 0, amt * math.sin(t * 95), 0, 1, amt * 0.6 * math.cos(t * 83)), Image.BICUBIC)
def seg3(T):
    if T < T_S7: return flashback(seqf("fM2", T - T_S6), T - T_S6)
    if T < T_S8: t = T - T_S7; return flashback(push(seqf("fP2", t), t, 1.25, 1.25, 1, 0, 230), t)
    if T < T_S9: return seqf("fK", (T - T_S8) * 0.6)
    if T < T_S10:
        t = T - T_S9; on = (t % 0.5) < 0.32; return buzz(seqf("fZ", t), t, 8 if on else 0)   # phone buzzing on the floor
    if T < T_S11: t = T - T_S10; return hand(push(S3["s3_notif"], t, 1.3, 2.0, T_S11 - T_S10, 0, -330), t, 4)
    t = T - T_S11
    if t < 0.3: return push(S3["s3_notif2"], t, 2.0, 2.1, 0.3, 0, -330)
    o = push(S3["s3_shelf"], t - 0.3, 1.0, 1.35, 1.2); 
    if int((t - 0.3) * 3) % 2 == 1: o = ImageEnhance.Brightness(o).enhance(0.85)
    return o
def seg2(T):
    if T < T_S2:
        t = T - T_S1; k = f"call{min(8, 6 + int(t + 0.3))}"; return hand(push(S2.get(k, S2["call6"]), t, 2.3, 2.6, T_S2 - T_S1, 0, -60), t, 9)   # extreme close on the ticking timer
    if T < T_S3: return seqf("fS", T - T_S2)
    if T < T_S4:
        t = T - T_S3; T2 = W[36][1] - 0.06
        if T < T2: return seqf("fA", t * 1.6 / (T2 - T_S3))                                  # wide: your house, your bed
        t = T - T2; return hand(push(S2["recents"], t, 1.2, 2.3, T_S4 - T2, 0, 40), t, 4)  # fast zoom on '911 - 2 min ago' 
    if T < T_S5: return seqf("fT", T - T_S4)   # seen from the dark corner under the bed
    if T < T_S6: t = T - T_S5; return push(seqf("fC", t * 0.45), t, 1.0, 1.7, T_S6 - T_S5, 80, 110)   # hold and push in on the eyes
    return seg3(T)
def shot(T):
    if T < 0.75: return cctv_overlay(push(COLD, T, 1.0, 1.12, 0.75, 0, -40), T)   # cold open: you under the bed on the bedroom camera
    if T < T_SO: return choice_card(T)
    if T < T_AND: t = T - T_SO; return push(fr("fB", t + 0.4, NB), t, 1.15, 1.15, 1)
    if T < T_YOU:
        t = T - T_AND; tt = T_AND + t; k = "s0" if tt < at(12) else "s1" if tt < at(13) else "s2" if tt < at(14) else "s3" if tt < W[14][2] else "s4"
        o = push(DIAL[k], t, 1.0, 1.1, T_YOU - T_AND, 0, -30)
        if k != "s0" and tt - max(at(12) if k == "s1" else at(13) if k == "s2" else at(14), 0) < 0.06: o = push(o, 0, 1.02, 1.02, 1)
        return o
    if T >= T_S1: return seg2(T)
    t = T - T_YOU
    if NW: return Image.open(f"{D}/fW/{min(NW - 1, int(t * 24)):04d}.png").convert("RGB").resize((OW, OH), Image.LANCZOS)
    return dshot(t, True)
GROUPS = [[0, 1, 2], [3], [4, 5, 6], [7, 8, 9], [10, 11], [12, 13, 14], [15, 16], [17, 18, 19], [20], [21, 22], [23, 24], [25, 26, 27], [28, 29, 30], [31, 32], [33, 34, 35], [36, 37, 38], [39, 40], [41, 42], [43], [44, 45, 46], [47, 48, 49, 50], [51, 52], [53, 54], [55, 56, 57], [58, 59], [60]]
KEY = {"a", "slide", "bed", "nine", "one", "whisper", "someone's", "house", "quiet", "already", "call", "address", "two", "minutes", "ago", "who", "kid", "whispering", "hiding", "bed", "didn't", "anyone", "buzzes", "motion", "detected", "bedroom"}
def caption(o, T):
    if T > W[-1][2] + 0.3 or T_AND <= T < T_YOU or 0.75 <= T < T_SO or W[36][1] - 0.06 <= T < T_S4: return
    i = max([k for k, w in enumerate(W) if w[1] <= T + 0.02] or [0]); g = next(g for g in GROUPS if i in g); d = ImageDraw.Draw(o); f = F(88)
    if T > W[g[-1]][2] + 0.1 and (i + 1 >= len(W) or T < W[i + 1][1]): return   # don't let a finished caption hang into the next shot
    txt = [W[k][0].upper().strip('".,') for k in g]; txt = ["911" if x == "NINE" else x for x in txt]
    if g == [12, 13, 14]: txt = ["911"]
    while sum(d.textlength(x + " ", font=f) for x in txt) > 960 and f.size > 50: f = F(f.size - 4)
    ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w, wd in zip(txt, ws):
        c = YELLOW if w.lower() in KEY or w == "911" else (255, 255, 255)
        d.text((x, 300 if (T_S2 <= T < T_S3 or T_S8 <= T < T_S9) else 1230), w, font=f, fill=c, anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
def badge(o):
    d = ImageDraw.Draw(o); d.rounded_rectangle([40, 70, 210, 130], radius=14, fill=YELLOW, outline=(0, 0, 0), width=4); d.text((125, 100), "PART 2", font=F(36), fill=(0, 0, 0), anchor="mm")
CUTS = [0.75, T_SO, T_AND, T_YOU, T_S1, T_S2, T_S3, T_S4, T_S5, T_S6, T_S7, T_S8, T_S9, T_S10, T_S11]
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
