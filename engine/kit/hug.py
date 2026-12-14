"""Hug in profile, the standard cartoon way: two people face each other, bodies touching,
each one's near arm wraps round the other's back (one high round the shoulders, one low round the waist
so the arms never collide). Faces stay clear. Works for any two bodies (kid/woman/man)."""
import math, sys
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import Art, hexc, dark
from side_face import side_head
from side import dims, torso, shoe, flat

def stand(ctx, body, st, x, ground):
    """Standing profile figure facing right, far arm hidden behind the body. Returns key points for the hug arms."""
    b = dims(body, st); seg = b["seg"]; A = Art(ctx, st["ol"], st["olc"])
    outfit = st.get("outfit") or st.get("woutfit") or st.get("moutfit") or ("hoodie" if body == "kid" else "jumper")
    hip = (x, ground - 14 - 2 * seg * 0.985)
    pc = st["skin"] if outfit == "dress" else st["pants"]; lw = st["limb"]
    for dx, near in ((14, False), (-4, True)):                       # legs, slight stance
        ank = (x + dx, ground - 14)
        A.limb([hip, ((hip[0] + ank[0]) / 2 + 4, (hip[1] + ank[1]) / 2), ank], lw * 1.08, pc if near else dark(pc, 0.85))
        sc, so = (st["shoe"], st["sole"]) if near else (dark(st["shoe"], 0.85), dark(st["sole"], 0.85))
        (flat if b["foot"] == "flat" else shoe)(A, ank, sc, so)
    bt = hip[1] - b["torso"] + 10
    torso(ctx, A, body, st, b, x, bt, hip, outfit)
    return dict(hip=hip, bt=bt, sh=(x + 2, bt + b["sh"]), b=b, A=A, outfit=outfit)

def head(ctx, st, info, x, exp, tilt=0):
    hr = st["head"]; A = info["A"]
    ctx.save(); ctx.translate(x + 6, info["bt"] - hr * 0.88); ctx.rotate(math.radians(tilt)); side_head(ctx, A, 0, 0, st, exp); ctx.restore()

def _clip_head(c, hx, hy, hr, bt):
    """Round cut just under the jaw so long hair ends in a soft curve instead of a flat line."""
    ry = (bt + 10) - (hy - hr * 1.4)
    c.save(); c.translate(hx, (hy - hr * 1.4 + bt + 10) / 2); c.scale(hr * 1.45, ry / 2); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.clip()

def head_layer(body, st, exp, view="front"):
    """Render just the head (front/3q drawing, so the face shows) and return (surface, anchor x, anchor y)."""
    from styles import kid
    from woman import mom
    from man import man
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 1000); c = cairo.Context(surf)
    if body == "kid":
        bt = 850 - st["leg"] - st["torso"]; hx, hy = 304, bt - st["head"] * 0.86
        _clip_head(c, hx, hy, st["head"], bt); kid(c, st, exp, view, dict(L="hide", R="hide"))
    else:
        g = 960; hip = g - st["leg"]; bt = hip - st["torso"]
        hx, hy = 302, bt - st["head"] * (0.9 if body == "woman" else 0.88)
        _clip_head(c, hx, hy, st["head"], bt); (mom if body == "woman" else man)(c, st, exp, view)
    return surf, hx, hy

def place_head(ctx, body, st, exp, at, mirror=False, tilt=0):
    surf, hx, hy = head_layer(body, st, exp)
    ctx.save(); ctx.translate(*at)
    if mirror: ctx.scale(-1, 1)
    ctx.rotate(math.radians(tilt)); ctx.translate(-hx, -hy); ctx.set_source_surface(surf, 0, 0); ctx.paint(); ctx.restore()

def hug_arm(ctx, st, info, pts):
    A = info["A"]; lw = st["limb"]
    if info["outfit"] in ("tee", "dress"):
        A.limb(pts, lw * 0.9, st["skin"]); A.limb(pts[:2], lw + 8, st["top"])
    else:
        A.limb(pts, lw, st["top"])
    A.ell(pts[-1][0], pts[-1][1] + 4, lw * 0.6, lw * 0.66, st["skin"])

def hug(ctx, left, right, ground=1250, exp=("happy", "happy")):
    """left = (body, st) faces right; right = (body, st) faces left (mirrored). Taller one should be `left`."""
    (bl, sl), (br, sr) = left, right
    dl, dr = dims(bl, sl), dims(br, sr)
    xl, xr = 0, dl["front"] + dr["front"] - 6            # chests touching
    L = stand(ctx, bl, sl, xl, ground)
    ctx.save(); ctx.translate(xr, 0); ctx.scale(-1, 1); R = stand(ctx, br, sr, 0, ground); ctx.restore()
    # 1) left person's arm round the right person's shoulders (high)
    s0 = L["sh"]; yb = R["bt"] + 60
    hug_arm(ctx, sl, L, [s0, (s0[0] + 64, min(s0[1], yb) + 10), (xr + dr["back"] - 6, yb)])
    # 2) heads turned to the camera, cheek to cheek, leaning into each other (both faces show)
    hl, hrr = sl["head"], sr["head"]
    same = abs(L["bt"] - R["bt"]) < 40
    # each head sits on its own neck, leaning in toward the other; the lower/front one nestles a little lower
    place_head(ctx, bl, sl, exp[0], (xl - 18, L["bt"] - hl * 0.86 + 6), tilt=-8)
    place_head(ctx, br, sr, exp[1], (xr + 18, R["bt"] - hrr * 0.86 + (34 if same else 6)), mirror=True, tilt=-8)
    # 3) right person's arm round the left person's waist (low), over everything
    rw = L["hip"][1] - 50
    ctx.save(); ctx.translate(xr, 0); ctx.scale(-1, 1)
    hug_arm(ctx, sr, R, [R["sh"], (R["sh"][0] + 56, max(R["sh"][1] + 60, rw - 40)), (xr + dl["back"] - 6, rw)])
    ctx.restore()

if __name__ == "__main__":
    from woman import MOM
    from styles import STYLES
    from man import MAN
    from lineup import KIDS
    from mom_walk import ST as MOMSIDE
    MOMSIDE = dict(MOMSIDE)
    pairs = [("Mom + kid", ("woman", MOMSIDE), ("kid", dict(STYLES["A  Bold cartoon"]))),
             ("Two friends", ("kid", dict(STYLES["A  Bold cartoon"])), ("kid", dict(KIDS[2][1]))),
             ("Dad + mom", ("man", dict(MAN)), ("woman", MOMSIDE))]
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 520, 900); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, (lab, l, r) in enumerate(pairs):
        c.save(); c.translate(i * 520 + 190, 830); c.scale(0.6, 0.6); c.translate(0, -1250); hug(c, l, r); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(28)
        e = c.text_extents(lab); c.move_to(i * 520 + 260 - e[2] / 2, 880); c.show_text(lab)
    out.write_to_png("/home/claude/Hug.png")
