"""One side-view renderer for every body type and look: walk (planted feet) and run (keyframed), facing right.

body: "kid", "young", "woman", "man". Old people are woman/man with st["old"] = True (slower, slight lean, cane).
"""
import math, sys
import cairocffi as cairo
sys.path.insert(0, "/home/claude/kit")
from styles import Art, hexc, dark
from side_face import side_head
from walk import rot, ease
from run import run_leg

BODY = {   # leg segment, torso, head, limb width, arm upper/fore, body depth (back, front), shoulder y
    "kid":   dict(seg=150, torso=200, arm=(95, 90), back=56, front=58, sh=44, foot="shoe"),
    "woman": dict(seg=205, torso=235, arm=(118, 112), back=48, front=46, sh=50, foot="flat"),
    "man":   dict(seg=205, torso=260, arm=(124, 118), back=58, front=56, sh=56, foot="shoe"),
}

def dims(body, st):
    b = dict(BODY["kid" if body == "young" else body])
    if st.get("old"):
        b["seg"] = 185
    if body == "young":   # drawn with the kid body, then scaled down (see draw)
        b["torso"] = 185
    return b

def shoe(A, ank, col, sole, big=1.0):
    x, y = ank
    A.poly([(x - 30 * big, y - 22), (x + 10 * big, y - 26), (x + 50 * big, y - 6), (x + 54 * big, y + 10), (x - 34 * big, y + 10), (x - 36 * big, y - 6)], col, smooth=True)
    A.poly([(x - 36 * big, y + 6), (x + 56 * big, y + 6), (x + 56 * big, y + 18), (x - 36 * big, y + 18)], sole)

def flat(A, ank, col, sole):
    x, y = ank
    A.poly([(x - 26, y - 20), (x + 12, y - 22), (x + 50, y - 4), (x + 52, y + 8), (x - 30, y + 8), (x - 32, y - 6)], col, smooth=True)
    A.poly([(x - 32, y + 4), (x + 54, y + 4), (x + 54, y + 13), (x - 32, y + 13)], sole)

def ik(hip, ank, seg):
    dx, dy = ank[0] - hip[0], ank[1] - hip[1]
    d = min(math.hypot(dx, dy), 2 * seg - 1); base = math.atan2(dy, dx)
    k = math.acos(d / (2 * seg)); ang = base - k
    return (hip[0] + seg * math.cos(ang), hip[1] + seg * math.sin(ang)), (hip[0] + d * math.cos(base), hip[1] + d * math.sin(base))

def gait(body, st, mode):
    """Returns (period, speed in px/s) for this body + mode."""
    b = dims(body, st); leg = 2 * b["seg"]
    if mode == "run":
        return (0.56 if body in ("kid", "young") else 0.62), leg * 2.2
    per = {"kid": 0.95, "young": 0.8, "woman": 1.05, "man": 1.1}[body] * (1.35 if st.get("old") else 1.0)
    return per, leg * 1.04 / per * (0.75 if st.get("old") else 1.0)

def draw(ctx, body, st, x, t, mode="walk", exp=None, ground=1250):
    """Draw the character with its hip at screen x, feet on `ground`, at time t."""
    exp = exp or ("scared" if mode == "run" else "idle")
    if body == "young":
        from young import SCALE
        ctx.save(); ctx.translate(x, ground); ctx.scale(SCALE, SCALE); ctx.translate(-x, -ground)
        _draw(ctx, "young", st, x, t / 1.0, mode, exp, ground); ctx.restore(); return
    _draw(ctx, body, st, x, t, mode, exp, ground)

def _draw(ctx, body, st, x, t, mode, exp, ground):
    hurry = False
    if mode == "run" and st.get("old"):
        mode, hurry = "walk", True
    b = dims(body, st); seg = b["seg"]; leg = 2 * seg
    A = Art(ctx, st["ol"], st["olc"])
    sk, top, pants = st["skin"], st["top"], st["pants"]
    lw = st["limb"] if body != "young" else st["limb"]
    outfit = st.get("outfit") or st.get("woutfit") or st.get("moutfit") or ("hoodie" if body in ("kid", "young") else "jumper")
    per, speed = gait(body, st, mode)
    if hurry: per *= 0.72
    u = (t / per) % 1.0
    if mode == "walk":
        hip_h = 0.953 * leg
        off = 0.3 * speed * per
        def foot(o):
            c = t / per + o; n = math.floor(c); uu = c - n
            plant = lambda k: x + speed * ((k + 0.3 - o) * per - t)
            if uu < 0.6: return plant(n), ground - 14
            s = (uu - 0.6) / 0.4
            return plant(n) + (plant(n + 1) - plant(n)) * ease(s), ground - 14 - leg * 0.11 * math.sin(math.pi * s)
        bob = leg * 0.017 * math.cos(2 * math.pi * 2 * (u - 0.3))
        hip = (x, ground - 14 - hip_h - bob)
        legs = {o: ik(hip, foot(o), seg) for o in (0.0, 0.5)}
        rel = {o: foot(o)[0] - x for o in (0.0, 0.5)}
        arm_a = {o: math.radians(20) * max(-1, min(1, rel[o] / max(off, 1))) for o in (0.0, 0.5)}
        fore = math.radians(12); lean = (12 if hurry else 6) if st.get("old") else 0
    else:
        la = {o: run_leg((u + o) % 1.0) for o in (0.0, 0.5)}
        def ank_dy(th, kn):
            k = rot((0, 0), th, seg); return rot(k, th + kn, seg)[1]
        low = max(ank_dy(*la[0.0]), ank_dy(*la[0.5]))
        flight = leg * 0.045 * max(0.0, math.sin(2 * math.pi * 2 * (u - 0.25)))
        hip = (x, ground - 14 - 8 - low - flight)
        legs = {}
        for o in (0.0, 0.5):
            th, kn = la[o]; kn_ = rot(hip, th, seg); legs[o] = (kn_, rot(kn_, th + kn, seg))
        arm_a = {o: -la[o][0] * 0.8 for o in (0.0, 0.5)}
        fore = math.radians(100); lean = 12
    bt = hip[1] - b["torso"] + 10; sh = (x + 2, bt + b["sh"])
    def leaned():
        ctx.save(); ctx.translate(*hip); ctx.rotate(math.radians(lean)); ctx.translate(-hip[0], -hip[1])
    def arm(o, near):
        a = arm_a[o]; col = top if near else dark(top, 0.82)
        el = rot(sh, a, b["arm"][0]); hd = rot(el, a + fore, b["arm"][1])
        if outfit in ("tee", "dress"):
            A.limb([sh, el, hd], lw * 0.9, sk if near else dark(sk, 0.9))
            A.limb([sh, rot(sh, a, b["arm"][0] * 0.42)], lw + 8, col)
        else:
            A.limb([sh, el, hd], lw, col)
        A.ell(hd[0], hd[1] + 4, lw * 0.6, lw * 0.66, sk if near else dark(sk, 0.9))
        return hd
    def leg_draw(o, near):
        knee, ank = legs[o]
        pc = (sk if outfit == "dress" else pants)
        A.limb([hip, knee, ank], lw * (1.1 if body != "kid" else 1.05), pc if near else dark(pc, 0.85))
        sc, so = (st["shoe"], st["sole"]) if near else (dark(st["shoe"], 0.85), dark(st["sole"], 0.85))
        (flat if b["foot"] == "flat" else shoe)(A, ank, sc, so)
    # far arm, far leg, near leg
    leaned(); arm(0.0, False); ctx.restore()
    leg_draw(0.5, False); leg_draw(0.0, True)
    leaned()
    torso(ctx, A, body, st, b, x, bt, hip, outfit)
    if st.get("role"):
        from wardrobe import side_torso
        side_torso(ctx, A, st, x, bt, hip[1] - bt, b["back"], b["front"], hip)
    hr = st["head"]
    ctx.save(); ctx.translate(x + 6 + (4 if body == "man" else 0), bt - hr * (0.72 if st.get("old") else 0.88))
    if mode == "walk": ctx.translate(0, 2 * math.sin(4 * math.pi * t / per + 0.6))
    side_head(ctx, A, 0, 0, st, exp)
    if st.get("role"):
        from wardrobe import side_hat
        side_hat(ctx, A, st, 0, 0, st["head"])
    ctx.restore()
    hd = arm(0.5, True)
    ctx.restore()
    if st.get("cane") and mode == "walk":
        A.limb([(hd[0] + 4, hd[1]), (hd[0] + 30, ground - 10)], 12, hexc("#7a4a24"))
        A.ell(hd[0], hd[1] + 4, lw * 0.6, lw * 0.66, sk)

def torso(ctx, A, body, st, b, x, bt, hip, outfit):
    top, sk = st["top"], st["skin"]; bk, fr = b["back"], b["front"]; tb = hip[1] - bt
    T = lambda a, yy: (x + a, bt + yy)
    if body == "woman":
        shape = [T(-30, 0), T(26, -2), T(fr - 2, 40), T(fr + 2, 78), T(fr - 12, tb * 0.62), T(fr - 2, tb + 6), T(-bk - 6, tb + 6), T(-bk + 8, tb * 0.62), T(-bk + 4, 60), T(-bk + 8, 16)]
    else:
        shape = [T(-bk + 18, 4), T(fr - 22, 2), T(fr, 50), T(fr, tb + 8), T(-bk + 4, tb + 8), T(-bk, 60), T(-bk + 2, 18)]
    if outfit == "dress":
        A.poly([T(-bk + 6, tb * 0.6), T(fr - 8, tb * 0.6), T(fr + 30, tb + 150), T(-bk - 30, tb + 150)], top)
    A.poly(shape, top, smooth=True)
    if outfit == "hoodie":
        A.poly([T(-bk + 6, -4), T(-bk + 46, -8), T(-bk + 36, 30), T(-bk - 2, 32)], st["top2"], smooth=True)
        A.poly([T(-bk + 4, tb - 10), T(fr, tb - 10), T(fr, tb + 8), T(-bk + 4, tb + 8)], st["top2"], smooth=True)
        A.poly([T(8, tb * 0.56), T(fr - 4, tb * 0.56), T(fr - 2, tb * 0.8), T(10, tb * 0.8)], dark(top, 0.8))
        A.limb([T(fr - 28, 18), T(fr - 22, 62)], 5, hexc(st["string"]) if isinstance(st.get("string"), str) else (1, 1, 1))
    elif outfit in ("jumper", "tee"):
        A.poly([T(-bk + 4, tb - 10), T(fr, tb - 10), T(fr, tb + 8), T(-bk + 4, tb + 8)], dark(top, 0.85), smooth=True)
        A.poly([T(-4, 0), T(fr - 22, -2), T(fr - 26, 16), T(0, 16)], sk, smooth=True)
        if body == "woman" and st.get("necklace", True) and outfit != "tee":
            A.ell(x + fr - 24, bt + 30, 7, 7, hexc("#ffd23f"))
    elif outfit == "jacket":
        A.poly([T(fr - 18, 2), T(fr - 2, 2), T(fr - 2, tb + 6), T(fr - 18, tb + 6)], st["top2"])
        A.poly([T(fr - 40, 0), T(fr - 16, 2), T(fr - 22, 44)], dark(top, 0.85))
    elif outfit == "shirt":
        A.poly([T(fr - 30, -2), T(fr - 4, 4), T(fr - 14, 30)], st["top2"])
        tie = st.get("tie", "#c0392b"); tie = hexc(tie) if isinstance(tie, str) else tie
        A.poly([T(fr - 6, 24), T(fr + 4, 30), T(fr + 2, tb * 0.75), T(fr - 6, tb * 0.7)], tie)
    elif outfit == "dress":
        belt = st["top2"]
        A.poly([T(-bk + 8, tb * 0.58), T(fr - 8, tb * 0.58), T(fr - 8, tb * 0.66), T(-bk + 8, tb * 0.66)], belt)
