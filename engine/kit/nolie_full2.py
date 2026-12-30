"""Episode 1, v2 (all 12 review fixes): "In this world, nobody can lie" - 71.7 s.
Fixes: smooth pose changes + idle life, a camera move on every shot (+ whip transitions), a real jump climax,
less orange at night, cold-open hook, crowd from a raised camera, fewer duplicate bubbles, close-up sets (no mushy zooms),
clearer POV, word-driven lip-sync, readable flashback, real sound effects (in nl_sfx_full2.py)."""
import sys, os, math, subprocess, bisect
import numpy as np, cv2
import cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nolie15b as N
import nolie_full as F0
from nolie_full import (flames, smoke, embers, fire_layer, net_layer, net_front, truck_glow, sparks, ppm, layer, flicker,
                        WINS, KX, KY, KZ, NX, NY, NZ, NR, FFS, CROWD_B, CROWD_BC, CROWD_BH, crowd_b, CLASS3, sepia)
from rhstyle import *

FPS = 30
END = 71.7
TITLE = N.TITLE
HERO, MOM = N.HERO, N.MOM
LITTLE = dict(HERO, bph=1.4)
TEACH = dict(top="#b07ad1", outfit="sweater", hair="bun")
KID = dict(top="#8fc8f0", pants="#8fc8f0", outfit="pjs", hair="tuft", bph=1.3)
FF = dict(top="#cfa95f", pants="#cfa95f", outfit="coat", hair="ffhelmet")
lip, pose, amt = N.lip, N.pose, N.amt
FIRE_RIM = (1.0, .62, .28)


# ---------------------------------------------------------------- plates (night ones colour-corrected)
CFG = {"classroom2": dict(tint=(.96, .99, 1.0), light=-1.0), "classroom3": dict(tint=(.96, .99, 1.0), light=-1.0),
       "classteach": dict(tint=(.96, .99, 1.0), light=.8), "hallway": dict(tint=(.94, .98, 1.02), light=1.0), "street": dict(tint=(1.0, 1.0, 1.0), light=-.8),
       "night_bldg": dict(tint=(.86, .88, .97), light=.3), "night_net": dict(tint=(.86, .88, .98), light=.2),
       "night_ledge": dict(tint=(.9, .93, 1.0), light=.9), "night_ledge_cu": dict(tint=(.92, .94, 1.0), light=.9),
       "night_down": dict(tint=(.86, .88, .97), light=.2), "night_crowd": dict(tint=(.88, .9, 1.0), light=.35),
       "night_crowd_cu": dict(tint=(.9, .92, 1.0), light=.35)}
PL = {}


def night_grade(bg):
    """pull the fire-orange out of the shadows: cool navy darks, warm highlights, less red overall"""
    b = bg.astype(np.float32) / 255
    lum = (.114 * b[..., 0] + .587 * b[..., 1] + .299 * b[..., 2])[..., None]
    w = np.clip(1 - lum * 1.7, 0, 1) * .62
    cool = b * np.array([1.0, .78, .5], np.float32) + np.array([.07, .03, .0], np.float32)
    b = b * (1 - w) + cool * w
    b = b * np.array([1.06, .97, .88], np.float32)
    hsv = cv2.cvtColor((b.clip(0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2HSV); hsv[..., 1] = (hsv[..., 1] * .85).astype(np.uint8)
    out = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    return np.where(out > 200, 200 + (out.astype(np.float32) - 200) * .45, out).clip(0, 255).astype(np.uint8)


def plate(name):
    if name not in PL:
        p = F0.NPlate(name, **CFG[name]); p.base_tint = p.tint.copy()
        if name.startswith("night"): p.bg = night_grade(p.bg)
        if name.startswith("night_ledge"):                                            # the facade next to the fire was blown out: darker, more contrast
            b = p.bg.astype(np.float32); b = (b - 128) * 1.18 + 128 - 34; p.bg = b.clip(0, 255).astype(np.uint8)
        PL[name] = p
    return PL[name]


def actor(pl, x, y, opts, h=1.45, hip=None, z0=0.0, blur=False):
    px, py, sc, d = pl.place(x, y, h, hip, z0)
    o = dict(opts); o.setdefault("light", pl.light)
    if hip is not None: o["seated"] = True
    return dict(d=d, blur=blur, draw=lambda c, tt: person(c, px, py, sc, tt, o))


def screen_actor(x, y, sc, opts):                                                    # drawn in panel space, always in front
    def fn(c, tt): c.identity_matrix(); person(c, x, y, sc, tt, opts)
    return layer(.05, fn)


def fire_behind(pl, t, k, sm, d_front):
    f = fire_layer(pl, t, k, sm); f["mask_d"] = f["d"]; f["d"] = d_front + .35; return f       # drawn behind the kid, masked by the wall


def tog(t, on=True): return (1.0 if (t * 7.5) % 2 < 1 else 0.0) if on else 0.0


def comp(name, t, cam, acts, dof=0.0, ov=None, bg=None):
    pl = plate(name)
    pl.tint = pl.base_tint * (1 + .5 * (flicker(t) - 1) if name.startswith("night") else 1.0)
    return N.comp(pl, t, cam, acts, bg=bg, dof=dof, ov=ov)


# ---------------------------------------------------------------- camera: a move on every shot, clamped inside the set
CUTS = [0.95, 2.2, 3.35, 5.45, 7.3, 9.2, 11.55, 11.95, 14.15, 16.75, 18.15, 20.4, 21.6, 22.85, 24.15, 25.7, 27.7, 28.62, 29.5, 31.0,
        32.6, 34.39, 36.3, 37.4, 39.5, 41.6, 43.4, 44.47, 45.75, 46.69, 48.85, 51.2, 52.26, 54.0, 56.15, 57.8, 59.4, 59.78, 60.5, 61.35,
        61.8, 63.65, 65.45, 68.25, 69.95]
STARTS = [0.0] + CUTS; ENDS = CUTS + [END]
MOVES = {0.0: "crash", 0.95: "track", 2.2: "crash", 3.35: "pan_r", 5.45: "dutch", 7.3: None, 9.2: "pan_l", 11.55: "crash", 11.95: "pan_r",
         14.15: "pull", 16.75: "dutch", 18.15: "push", 20.4: "pan_l", 21.6: "pull", 22.85: "crash", 24.15: "pull", 25.7: "pan_r", 27.7: "push",
         28.62: "crash", 29.5: "tilt_down", 31.0: "dutch", 32.6: "pan_l", 34.39: None, 36.3: "crash", 37.4: None, 39.5: "orbit", 41.6: "pan_r",
         43.4: "crash", 44.47: None, 45.75: "push", 46.69: "pan_l", 48.85: "tilt_up", 51.2: "push", 52.26: "track", 54.0: "tilt_up",
         56.15: "crash", 57.8: "dutch", 59.4: "crash", 59.78: None, 60.5: "shake", 61.35: "pan_r", 61.8: "pull", 63.65: "push",
         65.45: "orbit", 68.25: "push", 69.95: "pull"}


def eio(u): return u * u * (3 - 2 * u)


def apply_move(pl, t, cam):
    cx, cy, z = cam[:3]; rot = cam[3] if len(cam) > 3 else 0.0
    i = bisect.bisect_right(STARTS, t) - 1; t0, t1 = STARTS[i], ENDS[i]; u = cl((t - t0) / max(.01, t1 - t0)); mv = MOVES.get(t0)
    vw = pl.W / z; vh = vw * PH / PW
    if mv == "pan_r": cx += lerp(-.06, .06, eio(u)) * vw
    elif mv == "pan_l": cx += lerp(.06, -.06, eio(u)) * vw
    elif mv == "tilt_up": cy += lerp(.06, -.06, eio(u)) * vh
    elif mv == "tilt_down": cy += lerp(-.06, .06, eio(u)) * vh
    elif mv == "push": z *= lerp(1.0, 1.07, eio(u))
    elif mv == "pull": z *= lerp(1.12, 1.0, eio(u))
    elif mv == "crash": z *= lerp(.84, 1.0, 1 - (1 - cl((t - t0) / .22)) ** 3)
    elif mv == "dutch": rot += lerp(-.045, .04, eio(u))
    elif mv == "orbit": cx += lerp(-.07, .07, eio(u)) * vw; rot += lerp(.03, -.03, eio(u))
    elif mv == "track": cx += lerp(.08, -.04, eio(u)) * vw; z *= lerp(1.04, 1.0, u)
    elif mv == "shake":
        k = math.exp(-max(0, t - 60.78) * 6) if t > 60.78 else 0
        cx += 14 * k * math.sin(t * 61); cy += 10 * k * math.sin(t * 47)
    # clamp so the view never leaves the plate (no smeared edges)
    for _ in range(3):
        k_ = z * PW / pl.W; ca, sa = abs(math.cos(rot)), abs(math.sin(rot))
        hw = (PW / 2 * ca + PH / 2 * sa) / k_ + 4; hh = (PW / 2 * sa + PH / 2 * ca) / k_ + 4
        if hw * 2 > pl.W or hh * 2 > pl.H: z *= max(hw * 2 / pl.W, hh * 2 / pl.H) * 1.01; continue
        break
    dx, dy = N.drift(t, 3.0)
    cx = min(max(cx, hw + abs(dx)), pl.W - hw - abs(dx)); cy = min(max(cy, hh + abs(dy)), pl.H - hh - abs(dy))
    return (cx, cy, z, rot)


_ORIG_COMP = N.comp
def _moved_comp(pl, t, cam, actors, bg=None, dof=0.0, ov=None):
    return _ORIG_COMP(pl, t, apply_move(pl, t, cam), actors, bg=bg, dof=dof, ov=ov)
N.comp = _moved_comp


WHIPS = {0.95: 1, 14.15: -1, 20.4: 1, 34.39: -1, 52.26: 1, 61.8: -1}
def whip(pan, t):
    for tc, dr in WHIPS.items():
        u = (t - tc) / .1
        if -1 < u < 1:
            tx = -dr * .35 * PW * (1 + u) if u < 0 else dr * .35 * PW * (1 - u)          # old shot slides out, new one slides in
            M = np.float32([[1, 0, tx], [0, 1, 0]])
            p = cv2.warpAffine(pan, M, (PW, PH), borderMode=cv2.BORDER_REPLICATE)
            k = int(9 + 70 * (1 - abs(u))) | 1
            return cv2.blur(p, (k, 1))
    return pan


# ---------------------------------------------------------------- cast helpers
def ff_cast(pl, t, mood="up", talk=None, blur=False, k_catch=0.0):
    out = []
    for i, (x, y, turn) in enumerate(FFS):
        speaking = talk is not None and i in talk[0] and talk[1]
        o = dict(FF, turn=turn, look=(0, -.28), brow={"up": "up", "worry": "worry", "angry": "angry"}[mood], bph=.4 * i,
                 **(lip(t) if speaking else dict(mouth="open" if mood == "angry" else "flat")),
                 arms="hold", rim=FIRE_RIM)
        out.append(actor(pl, x, y, o, h=1.8, z0=-.04 * k_catch, blur=blur))
    return out


def solve_x(pl, y, target):
    lo, hi = -9.0, 9.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if pl.proj(mid, y, 0)[0] > target: lo = mid
        else: hi = mid
    return (lo + hi) / 2


CROWD_SPEC = [(1450, 3.7, dict(top="#7a8fe0", outfit="pjs", hair="curly"), 1.55, "reach"), (1010, 2.35, dict(top="#e87ca0", outfit="dress", hair="bun"), 1.6, "mouth"),
              (1180, 4.4, dict(top="#5a9e6f", hair="slick"), 1.72, "hips"), (900, 3.0, dict(top="#c9a3cf", outfit="sweater", hair="bun"), 1.62, "cheeks"),
              (525, 4.0, dict(top="#e8b33a", outfit="pjs", hair="spiky"), 1.1, "idle"), (700, 2.5, dict(top="#4fb0a5", hair="curly"), 1.66, "reach"),
              (420, 3.45, dict(top="#d9a07a", outfit="sweater", hair="slick"), 1.75, "idle"), (1320, 2.6, dict(top="#a7d3b0", outfit="pjs", hair="tuft"), 1.05, "cheeks"),
              (290, 2.3, dict(top="#9fb8d8", outfit="sweater", hair="bun"), 1.58, "hips")]
_CROWD = {}
def crowd_pos():
    if not _CROWD:
        pl = plate("night_crowd")
        _CROWD["n"] = [(solve_x(pl, y, px), y, o, h, ps) for (px, y, o, h, ps) in CROWD_SPEC]
    return _CROWD["n"]


def crowd_n(pl, t, look=(0, -.18), brow="worry", mouth="o", blur=False, skip=(), awkward=False, cheer_at=None, part=None):
    out = []
    for i, (x, y, o, h, ps) in enumerate(crowd_pos()):
        if i in skip: continue
        lk = look
        if awkward: lk = ((.28 if math.sin(t * 2.1 + i * 1.9) > 0 else -.28), 0)
        pz = pose(t, [(0, ps), (cheer_at, "up" if i % 2 == 0 else "cheeks")], .25) if cheer_at else dict(arms=ps)
        dx = 0.0
        if part is not None:                                                         # people step aside for the hero
            hx, hy, k = part
            if abs(x - hx) < 1.25 and y < hy + .5: dx = .6 * k * (1 if x < hx else -1)
        oo = dict(o, look=lk, brow=brow, mouth=("grin" if cheer_at and t > cheer_at else mouth), bph=.37 * i, turn=.25 * math.sin(i * 2.3),
                  sweat=awkward and i % 3 == 0, rim=FIRE_RIM, **pz)
        out.append(actor(pl, x + dx, y, oo, h=h, blur=blur))
    return out


def tag(c, txt):                                                                     # flashback tag, big and clear
    c.save(); c.select_font_face("Poppins", 0, 1); c.set_font_size(54); e = c.text_extents(txt)
    x0 = PW / 2 - (e[2] + 60) / 2
    rr(c, x0, 22, x0 + e[2] + 60, 22 + 82, 22); fs(c, hexc("#fff3c4"), 5)
    c.move_to(x0 + 30 - e[0], 22 + 60); c.set_source_rgba(*INK); c.show_text(txt); c.restore()


_FALLBG = {}
def fall_bg():
    if not _FALLBG:
        pl = plate("night_bldg"); _FALLBG["b"] = cv2.blur(pl.bg, (1, 75))
    return _FALLBG["b"]


# ---------------------------------------------------------------- shots
def shot(t):
    if t < 0.95:                                                                      # COLD OPEN: the kid on the burning ledge (the craziest image first)
        pl = plate("night_ledge"); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        acts = [fire_behind(pl, t + 40, 1.3, 1.0, d), actor(pl, KX, KY, dict(KID, arms="cheeks", brow="worry", mouth="open", look=(.15, .25), tears=True, rim=FIRE_RIM), h=1.05, z0=KZ)]
        return comp("night_ledge", t, (px + 120, py - 230 * sc, lerp(1.55, 1.8, t / .95), .03), acts, ov=lambda c, tt: sparks(c, tt + 40))
    if t < 20.4: return N.shot(t)
    if t < 21.6:                                                                      # "Then there's me." talks to us, hand to chest
        pl = plate("hallway"); px, py, sc, d = pl.place(.15, 2.3)
        cast = [actor(pl, .15, 2.3, dict(HERO, turn=.1, look=(0, 0), gesture=.5 + .5 * math.sin(t * 3), **lip(t), **pose(t, [(0, "idle"), (21.1, "chest")])))]
        cast += [actor(pl, -2.6 + 1.1 * (t - 20.4), 4.6, dict(top="#4fb0a5", turn=.8, walk=.9, hair="bun"), blur=True),
                 actor(pl, 2.4 - 1.0 * (t - 20.4), 5.8, dict(top="#7a8fe0", turn=-.8, walk=.9, hair="curly"), blur=True),
                 actor(pl, -.9, 7.2, dict(top="#e8b33a", back=True, hair="spiky"), blur=True)]
        return comp("hallway", t, (px + 10, py - 250 * sc, 1.8), cast, dof=3.5)
    if t < 22.85:                                                                     # "I'm the only person on Earth" (everyone else walks past)
        pl = plate("hallway")
        hero = actor(pl, .15, 2.3, dict(HERO, turn=.05, **lip(t), arms="chest"))
        others = [actor(pl, x + .9 * (t - 21.6) * dr, y, dict(top=col, turn=.8 * dr, walk=.9, hair=hr))
                  for (x, y, dr, col, hr) in ((-2.4, 3.6, 1, "#e87ca0", "bun"), (2.0, 4.4, -1, "#5a9e6f", "slick"), (-1.6, 6.0, 1, "#c9a3cf", "curly"),
                                              (1.4, 7.4, -1, "#4fb0a5", "tuft"), (-.4, 9.5, 1, "#e8b33a", "tuft"))]
        return comp("hallway", t, (820, 740, 1.36), [hero] + others)
    if t < 24.15:                                                                     # "who can lie." -> wink
        pl = plate("hallway"); px, py, sc, d = pl.place(.15, 2.3); win = t > 23.62
        cast = [actor(pl, .15, 2.3, dict(HERO, wink=win, brow="smug" if win else "flat", turn=.15, **(lip(t) if not win else dict(mouth="smirk")),
                                         **pose(t, [(0, "chest"), (23.62, "idle")])))]
        return comp("hallway", t, (px + 12, py - 330 * sc + 50, 2.6), cast, dof=5.0)
    if t < 25.7:                                                                      # flashback: age six, at the same desk
        pl = plate("classroom2"); px, py, sc, d = pl.place(.2, 2.72, 1.1, .45)
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", mouth="smile", look=(.05, 0)), h=1.1, hip=.45),
                actor(pl, 2.0, 3.35, dict(top="#7a8fe0", hair="bun", arms="desk", look=(-.2, 0)), h=1.1, hip=.45)]
        return comp("classroom2", t, (px + 10, py - 250 * sc, 2.45), cast, ov=lambda c, tt: tag(c, "AGE 6"))
    if t < 27.7:                                                                      # "I told my teacher a dog ate my homework" (no bubble: he says it)
        pl = plate("classroom2"); px, py, sc, d = pl.place(.2, 2.72, 1.1, .45)
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", look=(-.1, -.05), brow="up", **lip(t, t > 26.3)), h=1.1, hip=.45),
                actor(pl, 1.1, 4.4, dict(TEACH, back=True, arms="hips"), h=1.75)]
        return comp("classroom2", t, (780, py - 265 * sc, 1.45), cast, ov=lambda c, tt: tag(c, "AGE 6"))
    if t < 29.5:                                                                      # "and the whole class gasped"
        pl = plate("classroom3"); gasp = t > 28.62
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", mouth="smile" if not gasp else "flat", look=(0, 0), sweat=gasp), h=1.1, hip=.45)]
        for i, (x, y, o) in enumerate(CLASS3):
            lk = (.3 if x < .2 else -.3, .05)
            cast.append(actor(pl, x, y, dict(o, mouth="o" if gasp else "flat", brow="up" if gasp else "flat", look=lk if gasp else (0, 0), bph=.5 * i,
                                             **pose(t, [(0, "desk"), (28.62 + .04 * i, "cheeks")], .2)), h=1.12, hip=.45))
        if gasp: return comp("classroom3", t, (1300, 640, 2.7), cast, ov=lambda c, tt: tag(c, "AGE 6"), dof=2.0)
        return comp("classroom3", t, (860, 620, 1.5), cast, ov=lambda c, tt: tag(c, "AGE 6"))
    if t < 31.0:                                                                      # the teacher: nobody had ever heard a lie (chalk drops)
        pl = plate("classteach"); px, py, sc, d = pl.place(-.5, 6.55, 1.75); drop = cl((t - 29.75) / .5)
        cast = [actor(pl, -.5, 6.55, dict(TEACH, mouth="o", brow="up", look=(0, .05), glasses=True, bph=1.0, **pose(t, [(0, "idle"), (29.9, "cheeks")], .25)), h=1.75)]
        def chalk(c, tt):
            if drop >= 1: return
            x0, y0 = px + 88 * sc, py - 142 * sc + drop * drop * 150 * sc
            c.save(); c.translate(x0, y0); c.rotate(drop * 5); rr(c, -16 * sc, -4 * sc, 16 * sc, 4 * sc, 3 * sc); fs(c, (1, 1, 1), 2.5); c.restore()
        cast.append(layer(d - .5, chalk))
        return comp("classteach", t, (px, py - 300 * sc, 1.35), cast, dof=2.0, ov=lambda c, tt: tag(c, "AGE 6"))
    if t < 32.6:                                                                      # little me, sweating: "a sentence that wasn't true"
        pl = plate("classroom2"); px, py, sc, d = pl.place(.2, 2.72, 1.1, .45)
        side = (.25 if math.sin((t - 31) * 5) > 0 else -.25)
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", mouth="flat", look=(side, 0), sweat=True, brow="worry"), h=1.1, hip=.45)]
        return comp("classroom2", t, (px, py - 300 * sc + 40, 2.3), cast, dof=4.0, ov=lambda c, tt: tag(c, "AGE 6"))
    if t < 34.39:                                                                     # back to now: "I've kept it secret ever since." (shh + wink)
        pl = plate("street"); px, py, sc, d = pl.place(-.2, 2.7)
        cast = [actor(pl, -.2, 2.7, dict(HERO, wink=t > 33.25, mouth="smirk", turn=.2, brow="smug" if t > 33.0 else "flat", **pose(t, [(0, "idle"), (33.0, "shh")], .3)))]
        return comp("street", t, (px + 10, py - 300 * sc + 20, 1.78), cast, bg=N.street_bg(12.0), dof=4.0)
    if t < 36.3:                                                                      # night: "Until the night the building across the street" (tilt up)
        pl = plate("night_bldg"); u = seg(t, 34.39, 36.3)
        return comp("night_bldg", t, (810, lerp(1500, 1080, eio(u)), lerp(1.1, 1.04, u)), [fire_layer(pl, t, .22 + .15 * u, .5)])
    if t < 37.4:                                                                      # "caught fire." the flames burst
        pl = plate("night_bldg"); u = seg(t, 36.3, 37.4); k = .35 + 1.0 * back(cl((t - 36.5) / .35))
        sh = 14 * math.exp(-max(0, t - 36.5) * 6) * math.sin(max(0, t - 36.5) * 50) if t > 36.5 else 0
        return comp("night_bldg", t, (895 + sh, 995 + sh * .5, lerp(1.45, 1.6, u)), [fire_layer(pl, t, k, 1.0)])
    if t < 39.5:                                                                      # "Everyone got out except one little kid" (crowd -> push to the kid)
        pl = plate("night_bldg"); kx, ky, ks, kd = pl.place(KX, KY, 1.05, z0=KZ); v = seg(t, 38.6, 39.5)
        acts = [fire_layer(pl, t, 1.25, 1.0), truck_glow(pl, t), actor(pl, KX, KY, dict(KID, arms="idle", brow="worry", mouth="o", look=(0, .2), rim=FIRE_RIM), h=1.05, z0=KZ)]
        acts += crowd_b(pl, t)
        return comp("night_bldg", t, (lerp(810, kx + 40, eio(v)), lerp(lerp(1640, 1150, eio(seg(t, 37.4, 38.6))), ky - 60, eio(v)), lerp(1.04, 1.9, eio(v))), acts)
    if t < 41.6:                                                                      # "stuck on a fourth-floor window ledge"
        pl = plate("night_ledge"); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        acts = [fire_behind(pl, t, 1.2, .9, d), actor(pl, KX, KY, dict(KID, brow="worry", mouth="open", look=(.15, .25), tears=True, rim=FIRE_RIM,
                                                                     **pose(t, [(0, "idle"), (40.4, "cheeks")], .3)), h=1.05, z0=KZ)]
        return comp("night_ledge", t, (px + 120, py - 210 * sc, 1.7), acts, ov=lambda c, tt: sparks(c, tt))
    if t < 43.4:                                                                      # "The firefighters held out the big net"
        pl = plate("night_net")
        acts = ff_cast(pl, t, "up") + [net_layer(pl, t), fire_layer(pl, t, 1.2, .9), truck_glow(pl, t)]
        return comp("night_net", t, (795, 750, 1.6), acts, ov=lambda c, tt: sparks(c, tt))
    if t < 44.47:                                                                     # "and yelled, 'Jump!'" (one punch word kept)
        pl = plate("night_net")
        acts = ff_cast(pl, t, "angry") + [net_layer(pl, t), fire_layer(pl, t, 1.2, .9)]
        def ov(c, tt): sparks(c, tt); bubble(c, 540, 150, "JUMP!", cl((tt - 43.8) / .2), 70, (0, 1), shout=True)
        return comp("night_net", t, (785, 720, 1.92), acts, ov=ov)
    if t < 45.75:                                                                     # POV: he looks down. A long way down (vertigo zoom on the net)
        pl = plate("night_down"); u = seg(t, 44.47, 45.75); nx, ny, nd = pl.proj(NX, NY, NZ)
        def tops(c, tt):
            for (x, y, turn) in FFS:
                hx, hy, d = pl.proj(x, y, 1.75); m = pl.f / d
                ax, ay, _ = pl.proj(NX + (x - NX) * .55, NY + (y - NY) * .55, 1.0)
                c.set_line_cap(1); c.new_path(); c.move_to(hx, hy); c.line_to(ax, ay); c.set_source_rgba(*INK); c.set_line_width(.13 * m + 3); c.stroke()
                c.new_path(); c.move_to(hx, hy); c.line_to(ax, ay); c.set_source_rgba(*hexc("#cfa95f")); c.set_line_width(.13 * m); c.stroke()
                c.new_path(); c.save(); c.translate(hx, hy); c.scale(.3 * m, .2 * m); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, hexc("#cfa95f"), 2.5)
                c.new_path(); c.arc(hx, hy, .2 * m, 0, 2 * math.pi); fs(c, hexc("#d8261c"), 2.5)
                c.new_path(); c.arc(hx, hy, .11 * m, 0, 2 * math.pi); c.set_source_rgba(1, .55, .45, .8); c.fill()
        acts = [net_layer(pl, t), layer(nd - 1.2, tops)]
        def ov(c, tt):                                                               # the ledge edge and his pyjama feet at the bottom of frame
            c.new_path(); c.rectangle(0, 700, PW, PH - 700); c.set_source_rgba(*hexc("#d9cbb8")); c.fill()
            c.new_path(); c.rectangle(0, 700, PW, 16); c.set_source_rgba(.25, .2, .3, 1); c.fill()
            for sd in (-1, 1):
                fx = 540 + sd * 112
                c.new_path(); c.move_to(fx - 52, PH + 10); c.line_to(fx - 40, 735); c.line_to(fx + 40, 735); c.line_to(fx + 52, PH + 10); c.close_path(); fs(c, hexc("#8fc8f0"), 6)
                c.new_path(); c.save(); c.translate(fx, 712); c.scale(62, 40); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.close_path(); fs(c, hexc("#a9d6f5"), 6)
                for j in range(4): c.new_path(); c.arc(fx - 33 + j * 22, 690, 10, 0, 2 * math.pi); fs(c, hexc("#a9d6f5"), 4)
        z = lerp(1.25, 1.9, eio(u))
        return comp("night_down", t, (nx, ny + 40, z, .05 * math.sin(t * 2.4)), acts, ov=ov)
    if t < 46.69:                                                                     # "and asked, 'Is it high?'" (close set, he says it)
        pl = plate("night_ledge_cu"); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ); tr = 2.5 * math.sin(t * 40)
        acts = [fire_behind(pl, t, 1.0, .7, d), actor(pl, KX, KY, dict(KID, arms="idle", brow="worry", look=(0, .3), tears=True, rim=FIRE_RIM,
                                                                     **lip(t, 45.82 < t < 46.45)), h=1.05, z0=KZ)]
        return comp("night_ledge_cu", t, (px + tr, py - 300 * sc + 40, 1.25), acts, dof=3.0)
    if t < 48.85:                                                                     # "And everyone had to answer truthfully." (awkward glances)
        pl = plate("night_crowd")
        return comp("night_crowd", t, (760, 820, 1.85), crowd_n(pl, t, brow="worry", mouth="flat", awkward=True))
    if t < 51.2:                                                                      # "Yes. Really high. It might hurt." (they say it, no bubbles)
        pl = plate("night_net")
        talk = ((0,) if t < 49.3 else ((3,) if t < 50.25 else (2,)), True)
        acts = ff_cast(pl, t, "worry", talk=talk) + [net_layer(pl, t), fire_layer(pl, t, 1.2, .9)]
        return comp("night_net", t, (800, 742, 1.72), acts, ov=lambda c, tt: sparks(c, tt))
    if t < 52.26:                                                                     # "And he froze." (crisp close-up)
        pl = plate("night_ledge_cu"); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        acts = [fire_behind(pl, t, 1.0, .7, d), actor(pl, KX, KY, dict(KID, arms="idle", brow="worry", mouth="o", look=(0, .3), tears=True, lid=0, still=True, rim=FIRE_RIM), h=1.05, z0=KZ)]
        return comp("night_ledge_cu", t, (px + 1.5 * math.sin(t * 50), py - 330 * sc + 15, lerp(1.9, 2.15, seg(t, 51.2, 52.26))), acts, dof=5.0)
    if t < 54.0:                                                                      # "So I pushed to the front"
        pl = plate("night_crowd"); u = seg(t, 52.26, 54.0); hy = lerp(2.0, 5.3, u); part = cl((t - 52.4) / .8)
        acts = [actor(pl, .9, hy, dict(HERO, walk=1.1, brow="angry", mouth="flat", look=(0, -.1), rim=FIRE_RIM))]
        acts += crowd_n(pl, t, look=(0, 0), brow="up", mouth="o", part=(.9, hy, part))
        return comp("night_crowd", t, (830, 720, 1.4), acts)
    if t < 56.15:                                                                     # "and yelled the only lie I've ever been proud of." (low, heroic)
        pl = plate("night_crowd_cu"); px, py, sc, d = pl.place(.9, 5.4)
        acts = [actor(pl, .9, 5.4, dict(HERO, brow="angry", mouth="flat", look=(0, -.25), turn=.1, rim=FIRE_RIM, **pose(t, [(0, "idle"), (55.6, "cup")], .35)))]
        acts += crowd_n(pl, t, look=(0, -.2), blur=True)
        return comp("night_crowd_cu", t, (px, py - 250 * sc, 1.2), acts, dof=3.0)
    if t < 57.8:                                                                      # "It's just a tiny step!" (he yells it, lip-synced)
        pl = plate("night_crowd_cu"); px, py, sc, d = pl.place(.9, 5.4)
        acts = [actor(pl, .9, 5.4, dict(HERO, arms="cup", brow="angry", look=(0, -.3), rim=FIRE_RIM, **lip(t)))] + crowd_n(pl, t, look=(0, -.2), blur=True)
        return comp("night_crowd_cu", t, (px - 20, py - 300 * sc + 30, 1.5), acts, dof=3.5)
    if t < 59.4:                                                                      # "I've done it a hundred times!" (he hears it; fear turns to courage)
        pl = plate("night_ledge_cu"); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ); brave = t > 58.6
        acts = [fire_behind(pl, t, 1.0, .7, d), actor(pl, KX, KY, dict(KID, brow="up" if not brave else "angry", mouth="o" if not brave else "flat",
                                                                     look=(0, .3), tears=not brave, rim=FIRE_RIM, **pose(t, [(0, "cheeks"), (58.6, "idle")], .35)), h=1.05, z0=KZ)]
        return comp("night_ledge_cu", t, (px, py - 290 * sc + 10, 1.55), acts, dof=3.0)
    if t < 59.78:                                                                     # CLIMAX 1: eyes shut, a breath... eyes open, crouch
        pl = plate("night_ledge_cu"); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ); shut = t < 59.56
        acts = [fire_behind(pl, t, 1.0, .7, d), actor(pl, KX, KY, dict(KID, brow="angry", mouth="flat", lid=1.0 if shut else 0.0, look=(0, .3), rim=FIRE_RIM, still=True,
                                                                     **pose(t, [(0, "idle"), (59.58, "hold")], .15)), h=(1.05 if t < 59.6 else .95), z0=KZ)]
        return comp("night_ledge_cu", t, (px, py - 300 * sc + 25, lerp(1.7, 2.1, seg(t, 59.4, 59.78))), acts, dof=4.0)
    if t < 60.5:                                                                      # CLIMAX 2: the fall - camera drops with him, building streaks past
        pl = plate("night_bldg"); u = seg(t, 59.78, 60.5); kx, ky, ks, kd = pl.place(KX, KY, 1.05, z0=KZ)
        cy = lerp(ky - 40, 1700, u ** 1.6)
        o = dict(KID, arms="jump", legs="tuck", mouth="open", brow="up", look=(0, -.1), tilt=.15 * math.sin(t * 9), still=True, rim=FIRE_RIM)
        def wind(c, tt):
            c.identity_matrix()
            for j in range(14):
                x = (j * 89 + 40) % PW; y0 = (PH - ((tt * 2600 + j * 233) % (PH + 400))) + 200
                c.new_path(); c.move_to(x, y0); c.line_to(x, y0 + 120 + (j % 3) * 60); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(4 + j % 3); c.stroke()
        acts = [layer(.06, wind), screen_actor(540, 760, 1.55, o)]
        return comp("night_bldg", t, (kx, cy, 2.0), acts, bg=fall_bg())
    if t < 61.35:                                                                     # CLIMAX 3: straight into the net (impact flash, dust ring, brace)
        pl = plate("night_net"); f = cl((t - 60.5) / .28); land = t > 60.78
        dip = (.55 * math.exp(-(t - 60.78) * 5) * abs(math.cos((t - 60.78) * 11))) if land else 0
        zk = lerp(6.5, NZ - .35 - dip, f * f) if not land else NZ - .35 - dip + .3 * max(0, math.sin((t - 60.78) * 11)) * math.exp(-(t - 60.78) * 5)
        kid = actor(pl, NX, NY, dict(KID, legs="tuck" if not land else None, mouth="open" if not land else "grin", brow="up", look=(0, 0), rim=FIRE_RIM,
                                     **pose(t, [(0, "jump"), (61.12, "up")], .25)), h=1.05, z0=zk)
        acts = ff_cast(pl, t, "up", k_catch=1.0 if land else 0) + [net_layer(pl, t, dip), kid, fire_layer(pl, t, 1.1, .9)]
        if land or zk < NZ + 1.0: acts.append(net_front(pl, t, dip))
        if land and t < 61.15:
            g = cl((t - 60.78) / .37); cxn, cyn, dn = pl.proj(NX, NY, .05); m = ppm(pl, NX, NY, .05)[0]
            def ring(c, tt):
                c.new_path(); c.save(); c.translate(cxn, cyn); c.scale(m * (1.0 + 1.6 * g), m * (1.0 + 1.6 * g) * .32); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                c.set_source_rgba(.9, .85, .8, .6 * (1 - g)); c.set_line_width(10 * (1 - g) + 2); c.stroke()
            acts.append(layer(dn + .3, ring))
        def ov(c, tt):
            sparks(c, tt)
            if 60.78 < tt < 60.9: c.set_source_rgba(1, .95, .85, .55 * (1 - (tt - 60.78) / .12)); c.paint()
        return comp("night_net", t, (795, 735, 1.8), acts, ov=ov)
    if t < 61.8:                                                                      # the crowd cheers
        pl = plate("night_crowd")
        return comp("night_crowd", t, (820, 760, 1.6), crowd_n(pl, t, look=(0, -.1), brow="up", mouth="grin", cheer_at=61.35))
    if t < 63.65:                                                                     # "Afterwards, he came up to me and asked,"
        pl = plate("night_crowd_cu"); kx = lerp(2.3, 1.55, seg(t, 61.8, 63.2))
        acts = [actor(pl, .7, 5.3, dict(HERO, turn=.45, look=(.2, .1), mouth="smile", rim=FIRE_RIM)),
                actor(pl, kx, 5.5, dict(KID, blanket="#e8883a", turn=-.6, walk=.9 if t < 63.2 else 0, look=(-.25, -.2), mouth="flat", rim=FIRE_RIM), h=1.05)
                ] + crowd_n(pl, t, look=(.1, -.1), brow="up", mouth="smile", blur=True)
        return comp("night_crowd_cu", t, (810, 760, 1.05), acts, dof=2.5)
    if t < 65.45:                                                                     # "Was it really a tiny step?" (he asks it, no bubble)
        pl = plate("night_crowd_cu"); px, py, sc, d = pl.place(1.55, 5.5, 1.05)
        acts = [actor(pl, 1.55, 5.5, dict(KID, blanket="#e8883a", turn=-.5, look=(-.3, -.3), brow="up", rim=FIRE_RIM, **lip(t, 63.68 < t < 65.0)), h=1.05)]
        return comp("night_crowd_cu", t, (px - 30, py - 300 * sc + 40, 1.8), acts, dof=6.0)
    if t < 68.25:                                                                     # "And for the first time in my life, I told the truth."
        pl = plate("night_crowd_cu"); px, py, sc, d = pl.place(.7, 5.3)
        acts = [actor(pl, .7, 5.3, dict(HERO, turn=.3, look=(.25, .2), mouth="smile", brow="flat", lid=.15, rim=FIRE_RIM)),
                actor(pl, 1.55, 5.5, dict(KID, blanket="#e8883a", turn=-.5, look=(-.3, -.3)), h=1.05, blur=True)]
        return comp("night_crowd_cu", t, (px + 10, py - 320 * sc + 50, 1.45), acts, dof=6.5)
    if t < 69.95:                                                                     # "No. It was terrifying." (lip-synced)
        pl = plate("night_crowd_cu"); px, py, sc, d = pl.place(.7, 5.3)
        acts = [actor(pl, .7, 5.3, dict(HERO, turn=.3, look=(.25, .2), brow="worry" if t < 69.5 else "flat", gesture=.4, rim=FIRE_RIM, **lip(t)))]
        return comp("night_crowd_cu", t, (px + 10, py - 330 * sc + 50, 1.7), acts, dof=6.5)
    pl = plate("night_crowd_cu"); px, py, sc, d = pl.place(1.55, 5.5, 1.05); happy = t > 70.5     # "And you did it anyway." -> his face lights up
    acts = [actor(pl, 1.55, 5.5, dict(KID, blanket="#e8883a", turn=-.45, look=(-.3, -.3), mouth="grin" if happy else "o", brow="up", blush=happy, bph=3.0, rim=FIRE_RIM), h=1.05)]
    return comp("night_crowd_cu", t, (px + 20, py - 300 * sc + 40, 1.75), acts, dof=6.5)


def vignette_mask():
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32); r = np.sqrt(((xx - PW / 2) / (PW * .62)) ** 2 + ((yy - PH / 2) / (PH * .62)) ** 2)
    return np.clip(1 - (r - .55) * 1.4, .35, 1)[..., None]
VIG = vignette_mask()


def frame(fi):
    t = fi / FPS
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); furniture(c, TITLE)
    out = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    pan = shot(t)
    night = t < 0.95 or t >= 34.39
    pan = panel_fx_fast(np.ascontiguousarray(pan), .12 if night else .10, .3 if night else .28)
    pan = cv2.convertScaleAbs(pan, alpha=1.1, beta=-12 if not night else -6)
    hsv = cv2.cvtColor(pan, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = cv2.convertScaleAbs(hsv[:, :, 1], alpha=1.25 if not night else 1.1); pan = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    if 24.15 <= t < 32.6: pan = (sepia(pan, .58).astype(np.float32) * VIG).astype(np.uint8)          # memory look
    for tc in (24.15, 32.6):
        k = 1 - abs(t - tc) / .14
        if k > 0: pan = cv2.addWeighted(pan, 1 - .85 * k, np.full_like(pan, 255), .85 * k, 0)
    if 36.45 < t < 36.75:
        k = 1 - abs(t - 36.55) / .2
        if k > 0: pan = cv2.addWeighted(pan, 1 - .5 * k, np.full_like(pan, (60, 160, 255)), .5 * k, 0)
    pan = N.wipe(pan, t); pan = whip(pan, t)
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
        cv2.imwrite(os.environ.get("OUT", "/tmp/nf2.png"), np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]))
    elif a[1] == "big":
        cv2.imwrite(os.environ.get("OUT", "/tmp/nf2big.png"), frame(int(round(float(a[2]) * FPS)))[:, :, :3])
    elif a[1] == "render":
        import multiprocessing as mp
        f0 = int(round(float(a[2]) * FPS)) if len(a) > 2 else 0; f1 = int(round(float(a[3]) * FPS)) if len(a) > 3 else int(round(END * FPS))
        n = max(2, (f1 - f0) // 150); d = "/tmp/nf2segs"; os.makedirs(d, exist_ok=True)
        jobs = [(f0 + k * (f1 - f0) // n, f0 + (k + 1) * (f1 - f0) // n, f"{d}/s{f0:05d}_{k:02d}.mp4") for k in range(n)]
        with mp.get_context("fork").Pool(2) as pool: pool.map(_work, jobs)
        print("ok", len(jobs))
