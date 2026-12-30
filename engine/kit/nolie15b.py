"""Style test v2 ("upgrades"): the same 20.3 s, with the 2D cast composited into lit Blender sets.
Depth-tested so desks and props hide the characters correctly; lip-sync from the voice; DOF on close-ups."""
import sys, os, math, json, subprocess, wave
import numpy as np, cv2
import cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhstyle import *
from nolie15 import burger, billboard, stopwatch, TITLE, FPS, END

SETS = "/home/claude/sets"
HERO = dict(top="#f08a2c", pants="#23284a", hair="spiky", bph=2.0)
MOM = dict(top="#e27aa0", outfit="dress", hair="helmet", bph=.7)


# ---------------------------------------------------------------- plates
class Plate:
    def __init__(s, name, tint=(1.0, 1.0, 1.0), light=0.6):
        s.bg = cv2.imread(f"{SETS}/{name}_bg.png")
        if os.path.exists(f"{SETS}/{name}_fg.png"):                                  # foreground props (desks) belong in the plate too
            f = cv2.imread(f"{SETS}/{name}_fg.png", -1).astype(np.float32); a = f[:, :, 3:4] / 255
            s.bg = (f[:, :, :3] * a + s.bg.astype(np.float32) * (1 - a)).astype(np.uint8)
        j = json.load(open(f"{SETS}/{name}.json")); s.j = j; s.W, s.H = j["W"], j["H"]
        s.inv = np.array(j["inv"]); s.f = j["lens"] / j["sensor"] * s.W
        v = cv2.imread(f"{SETS}/{name}_z.png", -1)[:, :, 0].astype(np.float32) / 65535
        d = np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4) * j.get("zmax", 60.0)
        d[d < 1e-3] = 1e4; s.z = d.astype(np.float32)
        s.tint = np.array(tint, np.float32); s.light = light

    def proj(s, x, y, z=0.0):
        X, Y, Z, _ = s.inv @ np.array([x, y, z, 1.0]); return s.W / 2 + s.f * X / -Z, s.H / 2 - s.f * Y / -Z, -Z

    def place(s, x, y, h=1.45, hip=None):
        px, py, d = s.proj(x, y, 0.0); _, ty, _ = s.proj(x, y, h); sc = (py - ty) / 392.0
        if hip is not None:
            hx, hy, _ = s.proj(x, y, hip); return hx, hy + 118 * sc, sc, d
        return px, py, sc, d


PL = {}
def plate(name):
    if name not in PL:
        PL[name] = Plate(name, **{"hallway": dict(tint=(.94, .98, 1.02), light=1.0), "classroom2": dict(tint=(.96, .99, 1.0), light=-1.0),
                                  "street": dict(tint=(1.0, 1.0, 1.0), light=-.8), "office": dict(tint=(.97, .98, 1.0), light=-.6),
                                  "kitchen": dict(tint=(.93, .97, 1.03), light=-.7)}[name])
    return PL[name]


# ---------------------------------------------------------------- lip-sync envelope from the voice
def _env():
    w = wave.open("/home/claude/nolie/vo.wav"); sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels()
    a = np.frombuffer(w.readframes(n), np.int16).astype(np.float32).reshape(-1, ch).mean(1) / 32768
    hop = sr // FPS; m = len(a) // hop
    e = np.sqrt((a[:m * hop].reshape(m, hop) ** 2).mean(1))
    e = e / max(1e-6, np.percentile(e, 95)); e = np.clip((e - .12) / .7, 0, 1)
    return np.convolve(e, [.25, .5, .25], "same")
ENV = _env()
def amt(t): i = int(t * FPS); return float(ENV[i]) if 0 <= i < len(ENV) else 0.0


WORDS = json.load(open("/home/claude/watchlumo-studio/jobs/nolie-story/words.json"))
def vis_at(t):
    """mouth shape from the word being spoken at time t (letter at the same fraction of the word)"""
    for w, a, b in WORDS:
        if a <= t < b:
            L = [ch for ch in w.lower() if ch.isalpha()]
            if not L: return "closed"
            ch = L[min(len(L) - 1, int((t - a) / max(1e-3, b - a) * len(L)))]
            if ch in "mbp": return "closed"
            if ch in "ouwq": return "o"
            if ch in "ai": return "wide"
            if ch in "fv": return "f"
            return "mid"
    return "closed"


def lip(t, on=True):
    if not on: return dict(mouth="flat")
    return dict(mouth="talk", amt=amt(t), vis=vis_at(t))


def pose(t, keys, dur=.3):
    """keys = [(t0, preset), ...]: eased, slightly overshooting blend into each new pose"""
    prev, cur, tk = None, keys[0][1], -99.0
    for tt, pz in keys[1:]:
        if t >= tt: prev, cur, tk = cur, pz, tt
    k = (t - tk) / dur
    if prev is None or k >= 1: return dict(arms=cur)
    e = 1 - (1 - k) ** 3 + .05 * math.sin(math.pi * k)
    return dict(arms=cur, arms_from=prev, arms_k=e)


# ---------------------------------------------------------------- compositor
def cam_m(pl, cx, cy, z, rot=0.0):
    k = z * PW / pl.W; c_, s_ = math.cos(rot), math.sin(rot)
    A = np.array([[k * c_, -k * s_, 0.0], [k * s_, k * c_, 0.0]])
    A[:, 2] = np.array([PW / 2, PH / 2]) - A[:, :2] @ np.array([cx, cy]); return A, k


def drift(t, amp=4.0): return amp * (math.sin(t * 1.3) + .6 * math.sin(t * 2.9 + 1)), amp * (math.sin(t * 1.1 + 2) + .5 * math.sin(t * 2.3))


def actor(pl, x, y, opts, h=1.45, hip=None, t=0.0, blur=False):
    px, py, sc, d = pl.place(x, y, h, hip)
    o = dict(opts); o.setdefault("light", pl.light)
    if hip is not None: o["seated"] = True
    return dict(d=d, blur=blur, draw=lambda c, tt: person(c, px, py, sc, tt, o))


def comp(pl, t, cam, actors, bg=None, dof=0.0, ov=None):
    cx, cy, z = cam[:3]; rot = cam[3] if len(cam) > 3 else 0.0
    dx, dy = drift(t, 3.0); A, k = cam_m(pl, cx + dx, cy + dy, z, rot)
    img = cv2.warpAffine(pl.bg if bg is None else bg, A, (PW, PH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    zz = cv2.warpAffine(pl.z, A, (PW, PH), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    acts = sorted(actors, key=lambda a: -a["d"])
    def layer(a):
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); c = cairo.Context(S)
        c.translate(PW / 2, PH / 2); c.rotate(rot); c.scale(k, k); c.translate(-(cx + dx), -(cy + dy)); a["draw"](c, t)
        L = np.ndarray((PH, PW, 4), np.uint8, S.get_data()).astype(np.float32) / 255
        m = cv2.GaussianBlur((zz > a.get("mask_d", a["d"]) - .45).astype(np.float32), (0, 0), 1.2)[..., None]
        L *= m; L[..., :3] *= pl.tint; return L
    def over(img, L): return L[..., :3] * 255 + img * (1 - L[..., 3:4])
    for a in acts:                                                         # out-of-focus cast first, then the blur, then the sharp cast
        if a["blur"]: img = over(img, layer(a))
    if dof > 0: img = cv2.GaussianBlur(img, (0, 0), dof)
    for a in acts:
        if not a["blur"]: img = over(img, layer(a))
    img = img.clip(0, 255).astype(np.uint8)
    if ov is not None:
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); c = cairo.Context(S); ov(c, t)
        O = np.ndarray((PH, PW, 4), np.uint8, S.get_data()).astype(np.float32) / 255
        img = (O[..., :3] * 255 + img.astype(np.float32) * (1 - O[..., 3:4])).astype(np.uint8)
    return img


# ---------------------------------------------------------------- billboard on the street plate
_BBF = {}
def street_bg(t):
    pl = plate("street"); w = [cl((t - 9.32) / .25), cl((t - 10.04) / .25), cl((t - 11.25) / .25)]
    key = tuple(round(v, 2) for v in w)
    if key in _BBF: return _BBF[key]
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1640, 640); c = cairo.Context(S)
    c.scale(1640 / 850, 640 / 330); c.translate(-115, 395); billboard(c, t, w)
    face = np.ndarray((640, 1640, 4), np.uint8, S.get_data())[:, :, :3].copy()
    q = np.float32([pl.proj(*p)[:2] for p in pl.j["billboard"]])
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [1640, 0], [1640, 640], [0, 640]]), q)
    warp = cv2.warpPerspective(face, M, (pl.W, pl.H), flags=cv2.INTER_LINEAR)
    mask = cv2.warpPerspective(np.full((640, 1640), 255, np.uint8), M, (pl.W, pl.H))
    out = pl.bg.copy(); m = (mask.astype(np.float32) / 255)[..., None]
    out = (warp.astype(np.float32) * .97 * m + out.astype(np.float32) * (1 - m)).astype(np.uint8)
    _BBF[key] = out; return out


def bb_center():
    pl = plate("street"); q = np.array([pl.proj(*p)[:2] for p in pl.j["billboard"]]); return q.mean(0), q[:, 0].max() - q[:, 0].min()


# ---------------------------------------------------------------- shots
def hall_cast(pl, t, hero_y, hero_o, blur_others=False):
    a = [actor(pl, .15, hero_y, hero_o, t=t)]
    xw = -.3 + .0 * t
    a += [actor(pl, -1.35, 6.2, dict(top="#4fb0a5", back=True, hair="bun"), blur=blur_others),
          actor(pl, 1.15, 7.6, dict(top="#7a8fe0", turn=-.75, mouth="talk", amt=.6 * (math.sin(t * 9) > 0), hair="curly", arms="shrug" if (t % 2.4) < 1.0 else "idle"), blur=blur_others),
          actor(pl, .45, 8.1, dict(top="#e87ca0", turn=.75, mouth="smile", hair="bun"), blur=blur_others),
          actor(pl, -.4, 12.5 + .6 * t, dict(top="#e8b33a", back=True, walk=.9), blur=blur_others),
          actor(pl, -1.35, 5.0, dict(top="#5a9e6f", turn=.65, look=(.2, 0), hair="slick", mouth="flat", bph=1.3), blur=blur_others)]
    return a


def shot(t):
    if t < 2.2:                                                             # S1 wide: walking down the lit corridor
        pl = plate("hallway"); u = seg(t, 0, 2.2); hy = lerp(3.4, 2.3, t / 2.2)
        cast = hall_cast(pl, t, hy, dict(HERO, walk=.95, look=(.05, 0), mouth="smile"))
        return comp(pl, t, (815, lerp(730, 750, u), lerp(1.22, 1.38, u)), cast)
    if t < 3.35:                                                            # S2 push-in: the smirk (background out of focus)
        pl = plate("hallway"); u = seg(t, 2.2, 3.35); px, py, sc, d = pl.place(.15, 2.3)
        cast = hall_cast(pl, t, 2.3, dict(HERO, look=(.1 - .1 * u, 0), turn=.25, lid=.42, brow="smug", mouth="smirk"), blur_others=True)
        return comp(pl, t, (px + 12, py - 330 * sc + 55, lerp(2.35, 2.75, u)), cast, dof=5.0)
    if t < 5.45:                                                            # S3a reverse classroom: teacher asks
        pl = plate("classroom2"); u = seg(t, 3.35, 5.45)
        cast = [actor(pl, .2, 2.72, dict(top="#5a9e6f", hair="slick", look=(-.15, 0), mouth="smile", arms="desk", bph=1.5), hip=.45, t=t),
                actor(pl, 1.1, 4.4, dict(top="#b07ad1", outfit="sweater", back=True, hair="bun", arms="hips"), h=1.75)]
        def ov(c, tt): bubble(c, 330, 120, "Did you do your homework?", cl((tt - 3.55) / .3), 40, (.4, 1))
        px, py, sc, d = pl.place(.2, 2.72, hip=.45)
        return comp(pl, t, (855, lerp(650, 625, u), lerp(1.07, 1.12, u)), cast, ov=ov)
    if t < 7.3:                                                             # S3b close: the truth comes out, hands slap over mouth
        pl = plate("classroom2"); u = seg(t, 5.45, 7.3); trap = t > 5.95
        cast = [actor(pl, .2, 2.72, dict(top="#5a9e6f", hair="slick", bph=1.5, look=(-.1, -.02), brow="worry" if trap else "flat", lid=0,
                                         mouth="talk" if not trap else "open", amt=1.0 if (t * 7.5) % 2 < 1 else 0.0, **pose(t, [(0, "desk"), (5.95, "mouth")], .18)), hip=.45),
                actor(pl, 2.0, 3.4, dict(top="#7a8fe0", hair="bun", look=(-.3, 0), arms="cheeks" if t > 6.2 else "desk", mouth="o" if t > 6.2 else "flat"), hip=.45, blur=True)]
        def ov(c, tt): bubble(c, 540, 110, "No. I was gaming all night.", cl((tt - 5.5) / .3), 44, (0, 1))
        px, py, sc, d = pl.place(.2, 2.72, hip=.45)
        jolt = 14 * math.exp(-max(0, t - 5.95) * 9) * math.sin(max(0, t - 5.95) * 60) if trap else 0
        return comp(pl, t, (px, py - 300 * sc + 30 + jolt, lerp(1.95, 2.25, u)), cast, dof=3.5, ov=ov)
    if t < 9.2:                                                             # S4a street: tilt up from the hero to the billboard
        pl = plate("street"); u = seg(t, 7.3, 9.2); (bx, by), bw = bb_center()
        px, py, sc, d = pl.place(-.2, 2.7)
        cast = [actor(pl, -.2, 2.7, dict(HERO, look=(0, -.22), turn=.15, brow="up", mouth="flat"), t=t),
                actor(pl, -3.0 + .7 * (t - 7.3), 5.6, dict(top="#e87ca0", hair="bun", turn=.8, walk=.9)),
                actor(pl, 3.8 - .6 * (t - 7.3), 6.8, dict(top="#7a8fe0", outfit="suit", pants="#1b1a24", turn=-.8, walk=.85), h=1.7)]
        return comp(pl, t, (lerp(px, bx, u), lerp(py - 330 * sc, by + 60, u), lerp(1.5, 1.05, u), lerp(.04, 0, u)), cast, bg=street_bg(t))
    if t < 11.55:                                                           # S4b billboard: the honest ad
        pl = plate("street"); u = seg(t, 9.2, 11.55); (bx, by), bw = bb_center(); z0 = 1000 / bw * pl.W / PW
        return comp(pl, t, (bx, by + 45, lerp(z0 * .93, z0 * 1.0, u)), [], bg=street_bg(t))
    if t < 11.95:                                                           # S4c the hero shrugs
        pl = plate("street"); u = seg(t, 11.55, 11.95); px, py, sc, d = pl.place(-.2, 2.7)
        cast = [actor(pl, -.2, 2.7, dict(HERO, look=(.05, -.05), turn=.2, brow="up", mouth="flat", **pose(t, [(0, "idle"), (11.6, "shrug")], .25)), t=t)]
        return comp(pl, t, (px, py - 250 * sc, lerp(1.6, 1.75, u)), cast, bg=street_bg(t), dof=3.0)
    if t < 14.15:                                                           # S5 office: the ten-second interview (over the hero's shoulder)
        pl = plate("office"); u = seg(t, 11.95, 14.15)
        talk = tt_iv = (t < 12.85 or 13.45 < t < 14.0)
        cast = [actor(pl, 0.0, 3.3, dict(outfit="suit", pants="#1b1a24", glasses=True, look=(.18, 0), turn=.2, mouth="talk", amt=1.0 if talk and (t * 7.5) % 2 < 1 else 0.0,
                                         **pose(t, [(0, "desk"), (13.42, "point")], .3)), h=1.75, hip=.5),
                actor(pl, 1.15, .75, dict(HERO, back=True), t=t)]
        def ov(c, tt):
            bubble(c, 330, 120, "Why do you want this job?", cl((tt - 12.0) / .25) * (tt < 12.86), 40, (.3, 1))
            bubble(c, 780, 300, "Money.", cl((tt - 12.9) / .25) * (tt < 13.43), 46, (.4, 1))
            bubble(c, 330, 120, "Fair. You're hired.", cl((tt - 13.45) / .25), 42, (.3, 1))
            stopwatch(c, 960, 140, cl((tt - 13.1) / .3))
        px, py, sc, d = pl.place(0.0, 3.3, 1.75, .5)
        return comp(pl, t, (lerp(835, 850, u), lerp(660, 650, u), lerp(1.55, 1.66, u)), cast, ov=ov)
    if t < 16.75:                                                           # S6a kitchen two-shot: mom asks
        pl = plate("kitchen"); u = seg(t, 14.15, 16.75)
        cast = [actor(pl, -.7, 2.3, dict(MOM, look=(.22, 0), turn=.35, brow="up", arms="hips", **(lip(t) if 15.0 < t < 16.3 else dict(mouth="smile"))), h=1.7),
                actor(pl, .75, 2.5, dict(HERO, look=(-.22, 0), turn=-.35, mouth="flat", brow="flat"), t=t)]
        ov = None
        return comp(pl, t, (lerp(800, 815, u), lerp(660, 650, u), lerp(1.48, 1.58, u)), cast, ov=ov)
    if t < 18.15:                                                           # S6b hero close-up, lip-synced to the voice: "It looks like a helmet."
        pl = plate("kitchen"); u = seg(t, 16.75, 18.15); px, py, sc, d = pl.place(.75, 2.5)
        cast = [actor(pl, .75, 2.5, dict(HERO, look=(-.25, 0), turn=-.4, brow="flat", **lip(t, t < 18.0)), t=t),
                actor(pl, -.7, 2.3, dict(MOM, look=(.25, 0), turn=.35, mouth="smile", brow="up", arms="hips"), h=1.7, blur=True)]
        return comp(pl, t, (px - 40, py - 320 * sc + 45, lerp(2.3, 2.55, u)), cast, dof=4.5)
    u = seg(t, 18.15, END)                                                  # S7 mom close-up: she just nods... because she knew
    pl = plate("kitchen"); px, py, sc, d = pl.place(-.7, 2.3, 1.7)
    nod = math.sin(cl((t - 18.4) / .9) * math.pi * 2) * 0.06
    cast = [actor(pl, -.7, 2.3, dict(MOM, look=(.2, .05 + nod), turn=.3, mouth="flat", brow="flat", lid=.42, arms="hips"), h=1.7)]
    return comp(pl, t, (px + 30, py - 330 * sc + 40 - 60 * nod, lerp(2.45, 2.75, u)), cast, dof=4.5)


CUTS = [2.2, 3.35, 5.45, 7.3, 9.2, 11.55, 11.95, 14.15, 16.75, 18.15]


def wipe(pan, t, tc=7.3, d=.22):
    u = (t - tc) / d
    if not -1 < u < 1: return pan
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); c = cairo.Context(S)
    x = lerp(-700, PW + 700, (u + 1) / 2)
    poly(c, [(x - 420, 0), (x + 120, 0), (x + 420, PH), (x - 120, PH)]); c.set_source_rgb(*hexc("#6b4bd6")); c.fill()
    poly(c, [(x + 120, 0), (x + 170, 0), (x + 470, PH), (x + 420, PH)]); c.set_source_rgb(1, 1, 1); c.fill()
    O = np.ndarray((PH, PW, 4), np.uint8, S.get_data()).astype(np.float32) / 255
    return (O[..., :3] * 255 + pan.astype(np.float32) * (1 - O[..., 3:4])).astype(np.uint8)


def frame(fi):
    t = fi / FPS
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); furniture(c, TITLE)
    out = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    pan = shot(t)
    pan = panel_fx_fast(np.ascontiguousarray(pan), .10, .28)
    pan = cv2.convertScaleAbs(pan, alpha=1.1, beta=-12)
    hsv = cv2.cvtColor(pan, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = cv2.convertScaleAbs(hsv[:, :, 1], alpha=1.28); pan = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    pan = wipe(pan, t)
    out[PY:PY + PH, :, :3] = pan; out[:, :, 3] = 255
    return out


def _work(args):
    i0, i1, path = args
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = [float(x) for x in a[2:]]; ims = [cv2.resize(frame(int(round(x * FPS)))[PY - 20:PY + PH + 20, :, :3], (540, 450), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, f"{x:.2f}", (8, 34), 0, 1.0, (0, 0, 255), 2)
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/nlb.png"), np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]))
    elif a[1] == "big":
        cv2.imwrite(os.environ.get("OUT", "/tmp/nlbbig.png"), frame(int(round(float(a[2]) * FPS)))[:, :, :3])
    elif a[1] == "render":
        import multiprocessing as mp
        nf = int(round(END * FPS)); n = 6; d = "/tmp/nlbsegs"; os.makedirs(d, exist_ok=True)
        jobs = [(k * nf // n, (k + 1) * nf // n, f"{d}/s{k}.mp4") for k in range(n)]
        with mp.get_context("fork").Pool(2) as pool: pool.map(_work, jobs)
        open(d + "/l.txt", "w").writelines(f"file '{j[2]}'\n" for j in jobs)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", d + "/l.txt", "-c", "copy", "/home/claude/nolie/v2_noaudio.mp4"], check=True); print("ok")
