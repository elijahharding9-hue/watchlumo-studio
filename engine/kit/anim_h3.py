"""Animated hallway test in the new look.
Shot A (0-3.2s): the camera really dollies back down the corridor (rendered set frames) while the hero walks in to a close-up;
he blinks, then a slow smirk with one brow up. Kids pass the lens, the background idles and chats.
Wipe (2.8-3.47s): a kid crosses right in front of the lens; shot B is revealed behind him.
Shot B (3.2-4.7s): low camera on the glossy floor, the hero's sneakers step in, with floor reflections.
usage:  python3 anim_h3.py path            -> writes the camera path json for sets3d (SEQ=...)
        python3 anim_h3.py sheet f f f ...   -> contact sheet of frames
        python3 anim_h3.py render            -> /home/claude/nolie/hallway_anim_test.mp4 (with sound)"""
import sys, os, math, json, subprocess
import numpy as np, cv2
import cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rh2 import person2
from look3 import comp3, finish, SeqPlate
from rhstyle import PW, PH, W, H, PY, furniture

FPS = 30; NA = 96; NB = 45; N_ = NA + NB; SEQ = "h3anim"
TITLE = "In This World, Nobody Can Lie"
W0, W1, WCUT = 84, 104, 96                                                     # wipe frames, cut frame


def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def sstep(a, b, u): return ease((u - a) / (b - a))
def lerp(a, b, u): return a + (b - a) * u


def campath(i):
    if i < NA:
        u = i / (NA - 1); cy = 2.6 - 1.65 * u
        return [.42 - .08 * u, cy, .98 + .05 * u, -.25 + .3 * u, cy + 18, 1.5 + .55 * sstep(.5, 1, u), 19 + 5 * sstep(.55, 1, u)]
    u = (i - NA) / (NB - 1); cy = .6 - .25 * u
    return [.55, cy, .17, .3, cy + 12, 1.35, 21]


# ------------------------------------------------------------------ cast
HERO = dict(top="#2f66e6", hair="spiky", strings="#7fe3f0", bph=2.0, arms="carry", noblink=True)


def hero_face(t):
    u = sstep(1.45, 2.2, t)                                                    # the smirk builds over ~0.75s
    return dict(mouth="p", mw=lerp(.11, .13, u), mc=lerp(.28, .42, u), ma=lerp(0.0, .62, u),
                brows=((lerp(0, -.075, u), lerp(0, .12, u)), (lerp(0, .025, u), lerp(0, -.28, u))),
                lids=(lerp(.2, .36, u), lerp(.2, .28, u)), blinks=(.85,), look=(lerp(.06, 0, u), lerp(.05, 0, u)), tilt=lerp(0, .06, u))


STAND = [  # x, y, opts, h  -- the row by the windows and kids by the lockers (idle, chatting, looking around)
    (1.0, 5.1, dict(top="#d9a07a", hair="curly", hair_col="#3a2a22", outfit="sweater", pants="#5a6a8a", talkf=1.3), 1.55),
    (1.38, 5.7, dict(top="#c9a3cf", hair="bob", hair_col="#e8c25a", backpack="#e85a5a", talkf=0, lookf=.7), 1.55),
    (1.12, 6.5, dict(top="#7fb0d8", hair="tuft", pants="#3a4050", lookf=.5), 1.5),
    (1.45, 7.3, dict(top="#e8b33a", hair="buzz", arms="phone", look=(.1, .3), mouth="flat"), 1.66),
    (1.2, 8.3, dict(top="#a7d3b0", hair="swoop", back=True, backpack="#3b3b4f"), 1.6),
    (1.5, 9.3, dict(top="#e87ca0", hair="bun", talkf=1.1), 1.52),
    (1.25, 10.5, dict(top="#5aa04a", hair="cap", cap_col="#3b6fd1", lookf=.6), 1.62),
    (1.5, 11.9, dict(top="#d9603a", hair="curly", talkf=.9), 1.58),
    (1.2, 13.4, dict(top="#9fb8d8", hair="bob", back=True), 1.55),
    (.85, 5.5, dict(top="#c9443f", hair="buzz", back=True), 1.62),
    (1.65, 7.8, dict(top="#e8d6b8", hair="curly", hair_col="#d9a53a", outfit="sweater", pants="#4a3a5a", lookf=.8), 1.56),
    (-1.3, 5.2, dict(top="#3b6fd1", hair="beanie", cap_col="#e85a5a", arms="carry", book="#3bb07a", lookf=.4), 1.64),
    (-1.15, 7.4, dict(top="#9fb8d8", hair="bob", outfit="sweater", pants="#2a2a3a", talkf=1.2), 1.55),
    (-1.35, 9.4, dict(top="#b5452f", hair="swoop", outfit="jacket", lookf=.5), 1.68),
    (-1.1, 11.6, dict(top="#4fb0a5", hair="tuft", backpack="#e8b33a", back=True), 1.5),
]
WALK = [  # x0, y0, vx, vy, opts, h  -- people moving through the corridor
    (-.5, 4.1, 0, .95, dict(top="#7fae8f", hair="swoop", back=True, backpack="#3b3b4f"), 1.64),          # walks away just ahead of us
    (-1.0, 4.9, .02, -1.32, dict(top="#6b4a32", hair="cap", backpack="#4fb0a5", outfit="sweater", pants="#b39a6a", stripe="#8a8aa0",
                                 arms="watch", turn=.3, look=(.25, .15), mouth="flat"), 1.6),               # cap kid passes us on the left
    (.15, 13.0, 0, -1.1, dict(top="#e8b33a", hair="cap", cap_col="#e85a5a"), 1.6),
    (-.6, 14.5, 0, .9, dict(top="#7a8fe0", hair="bob", back=True), 1.56),
    (.7, 16.0, 0, -1.0, dict(top="#e87ca0", hair="buzz"), 1.62),
    (-.2, 18.5, 0, -1.2, dict(top="#5aa04a", hair="spiky"), 1.6),
]


def actor(pl, x, y, o, h, t, reflect=.14, **kw):
    px, py, d = pl.proj(x, y, 0.0); _, ty, _ = pl.proj(x, y, h); sc = (py - ty) / 420.0
    if d < .25: return None
    oo = dict(o); oo.setdefault("light", pl.light)
    return dict(d=d, draw=lambda c, tt: person2(c, px, py, sc, tt, oo), reflect=(px, py) if reflect else None, ralpha=reflect, **kw)


def idle(o, t, k):
    o = dict(o)
    if o.pop("talkf", 0): o.update(mouth="talk", amt=max(0, math.sin(t * 9.0 + k) * .5 + math.sin(t * 5.3 + k * 2) * .3), look=(-.25 * math.copysign(1, o.get("lx", -1)), 0))
    lf = o.pop("lookf", 0)
    if lf: o["look"] = (.28 * math.sin(t * lf + k), .05 * math.sin(t * lf * .7 + k))
    o.setdefault("bph", k * .37)
    return o


def cast(pl, t, shot):
    acts = []
    for k, (x, y, o, h) in enumerate(STAND):
        oo = idle(o, t, k); oo.setdefault("turn", -.35 if x > 0 else .35)
        a = actor(pl, x, y, oo, h, t)
        if a: acts.append(a)
    for k, (x0, y0, vx, vy, o, h) in enumerate(WALK):
        oo = dict(o, walk=.85 + .1 * (k % 3), bph=k * .5)
        a = actor(pl, x0 + vx * t, y0 + vy * t, oo, h, t)
        if a: acts.append(a)
    if shot == "A":
        cy = 2.6 - 1.65 * min(1, t * FPS / (NA - 1)); D = lerp(4.0, 1.22, 1 - (1 - min(1, t / 2.5)) ** 2)
        hy = cy + D; hx = .05 + .27 * ease(t / 2.5)
        a = actor(pl, hx, hy, dict(HERO, walk=1.2, **hero_face(t)), 1.62, t, reflect=.16)
        if a: acts.append(a)
    else:
        u = (t - WCUT / FPS) / ((NB - 1) / FPS); u = max(0.0, u)
        cy = .6 - .25 * u; hy = cy + lerp(1.0, .52, u)
        a = actor(pl, .52, hy, dict(HERO, walk=1.2, **hero_face(t)), 1.62, t, reflect=.24)
        if a: acts.append(a)
    return acts


def shotA(i, t):
    pl = SeqPlate(SEQ, min(i, NA - 1), light=.9)
    u = min(1, i / (NA - 1))
    return comp3(pl, t, (pl.W / 2, pl.H / 2 + 10, 1.0 + .02 * sstep(.6, 1, u)), cast(pl, t, "A"), focus=lerp(4.2, 1.1, ease(t / 3.17)), dof=2.0, drift=2.2)


def shotB(i, t):
    j = min(NB - 1, max(0, i - NA)); pl = SeqPlate(SEQ, NA + j, light=.9)
    return comp3(pl, t, (pl.W / 2, pl.H / 2, 1.0), cast(pl, t, "B"), focus=1.2, dof=2.6, drift=1.6)


WIPER = dict(top="#3a2f55", hair="swoop", mouth="p", mc=.55, mw=.13, look=(-.3, 0), noblink=True, light=.9)


def wipe_x(i): return lerp(-560, 1640, ease((i - W0) / (W1 - W0)) * .35 + (i - W0) / (W1 - W0) * .65)


def panel(i):
    t = i / FPS
    if i < W0: img = shotA(i, t)
    elif i > W1: img = shotB(i, t)
    else:
        a, b = shotA(i, t), shotB(i, t); xb = wipe_x(i)
        m = np.clip((xb - np.arange(PW, dtype=np.float32)) / 14 + .5, 0, 1)[None, :, None]
        img = (b * m + a * (1 - m)).astype(np.uint8)
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); c = cairo.Context(S)
        person2(c, xb, 300 + 354 * 5.2, 5.2, t, dict(WIPER))
        L = np.ndarray((PH, PW, 4), np.uint8, S.get_data()).astype(np.float32) / 255
        n = 31; L = cv2.filter2D(L, -1, np.ones((1, n), np.float32) / n)
        img = (L[..., :3] * 255 + img.astype(np.float32) * (1 - L[..., 3:4])).clip(0, 255).astype(np.uint8)
    return finish(img, gain=1.1, warm=(1.04, 1.0, .93), sat=1.08)


def frame(i):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); furniture(c, TITLE)
    out = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    out[PY:PY + PH, :, :3] = panel(i); out[:, :, 3] = 255
    return out


# ------------------------------------------------------------------ sound
def snd(name):
    import soundfile as sf
    a, sr = sf.read(f"/home/claude/sfx48/{name}.wav", dtype="float32")
    if a.ndim > 1: a = a.mean(axis=1)
    return a / (np.abs(a).max() + 1e-6)


def mix(path):
    import soundfile as sf
    sr = 48000; n = int(N_ / FPS * sr) + sr // 2; out = np.zeros(n, np.float32)
    def put(a, t, g):
        s0 = int(t * sr); e = min(n, s0 + len(a)); out[s0:e] += a[:e - s0] * g
    amb = snd("nl murmur"); amb = np.tile(amb, n // len(amb) + 2)[:n]; out += amb * .16
    steps = [snd(f"footstep dirt {k}") for k in range(1, 6)]
    for k in range(40):                                                         # hero footfalls: walk=1.2 -> a step every 1/2.4s
        t = .21 + k / 2.4
        if t > N_ / FPS: break
        near = 1.0 if t > WCUT / FPS else lerp(.35, .8, min(1, t / 3.2))
        st = steps[k % 5][: int(.3 * sr)] * np.exp(-np.arange(int(.3 * sr)) / (.07 * sr))[: len(steps[k % 5][: int(.3 * sr)])]   # short tile tap, no crunchy tail
        put(st, t, .55 * near)
    put(snd("swoosh 1"), W0 / FPS + .12, .7)
    peak = np.abs(out).max(); out = out / peak * .7
    sf.write(path, out, sr)


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "path":
        json.dump({"name": SEQ, "frames": [campath(i) for i in range(N_)], **({"only": [int(x) for x in a[2:]]} if len(a) > 2 else {})}, open("/tmp/h3anim_path.json", "w"))
        print("frames", N_)
    elif a[1] == "sheet":
        fs = [int(x) for x in a[2:]]; ims = [cv2.resize(panel(f), (540, 430), interpolation=cv2.INTER_AREA) for f in fs]
        for im, f in zip(ims, fs): cv2.putText(im, f"{f} ({f / FPS:.2f}s)", (8, 30), 0, .8, (0, 0, 255), 2)
        rows = [np.hstack(ims[r:r + 4] + [np.zeros_like(ims[0])] * (4 - len(ims[r:r + 4]))) for r in range(0, len(ims), 4)]
        cv2.imwrite("/tmp/anim_sheet.png", np.vstack(rows)); print("ok")
    elif a[1] == "render":
        out = "/home/claude/nolie/hallway_anim_test.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/tmp/h3anim_v.mp4"], stdin=subprocess.PIPE)
        for i in range(N_): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
        mix("/tmp/h3anim_a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/h3anim_v.mp4", "-i", "/tmp/h3anim_a.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", out])
        print("wrote", out)
