"""Babies: sitting pose, big round head, chubby limbs, onesie, same bold-cartoon style and shared expressions."""
import math, sys
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import Art, hexc, dark, face, STYLES

BABY = dict(STYLES["A  Bold cartoon"])
BABY.update(dict(head=86, eye=0.22, tilt=-5, skin=hexc("#f8d2b0"), top=hexc("#8fd8ff"), top2=hexc("#ffffff"), hair=hexc("#7a4a24"),
                 bhair="curl", dummy=False, softbrow=True))

def baby(ctx, st, exp="idle", base=(300, 600)):
    A = Art(ctx, st["ol"], st["olc"]); cx, gy = base
    sk, top = st["skin"], st["top"]; hr = st["head"]
    # legs stretched out in front (sitting), chubby feet
    for sg in (-1, 1):
        A.limb([(cx + sg * 26, gy - 40), (cx + sg * 58, gy - 14), (cx + sg * 84, gy - 10)], 40, top if st.get("footed", True) else sk)
        A.ell(cx + sg * 94, gy - 14, 22, 18, top if st.get("footed", True) else sk)
    # round body (onesie)
    A.ell(cx, gy - 82, 70, 64, top)
    A.ell(cx, gy - 70, 34, 26, st["top2"])           # tummy patch / bib
    # arms resting on the tummy-sides, chubby hands
    for sg in (-1, 1):
        A.limb([(cx + sg * 52, gy - 120), (cx + sg * 78, gy - 86), (cx + sg * 70, gy - 58)], 30, dark(top, 0.92) if sg > 0 else top)
        A.ell(cx + sg * 68, gy - 52, 17, 17, sk)
    # head
    hx, hy = cx + 2, gy - 150 - hr * 0.78
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(st["tilt"])); ctx.translate(-hx, -hy)
    for sg in (-1, 1):
        A.ell(hx + sg * hr * 0.98, hy + 10, hr * 0.15, hr * 0.2, sk)
    A.ell(hx, hy, hr, hr * 0.95, sk)
    hc = st["hair"]; bh = st.get("bhair", "curl")
    if bh == "curl":
        ctx.set_source_rgb(*st["olc"]); ctx.set_line_width(st["ol"] + 4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        def path(): ctx.move_to(hx - 4, hy - hr * 0.9); ctx.curve_to(hx - 10, hy - hr * 1.3, hx + 30, hy - hr * 1.32, hx + 22, hy - hr * 1.08); ctx.curve_to(hx + 16, hy - hr * 0.98, hx + 4, hy - hr * 1.06, hx + 8, hy - hr * 1.14)
        path(); ctx.stroke(); ctx.set_source_rgb(*hc); ctx.set_line_width(8); path(); ctx.stroke()
    elif bh == "tuft":
        A.poly([(hx - hr * 0.5, hy - hr * 0.82), (hx - hr * 0.3, hy - hr * 1.2), (hx - hr * 0.05, hy - hr * 0.95), (hx + hr * 0.15, hy - hr * 1.25),
                (hx + hr * 0.35, hy - hr * 0.95), (hx + hr * 0.55, hy - hr * 1.12), (hx + hr * 0.6, hy - hr * 0.78), (hx, hy - hr * 0.86)], hc, smooth=True)
    elif bh == "bow":
        A.ell(hx + hr * 0.45, hy - hr * 0.85, hr * 0.13, hr * 0.13, hexc(st.get("bow", "#ff6fb0")))
        for sg in (-1, 1):
            A.poly([(hx + hr * 0.45, hy - hr * 0.85), (hx + hr * (0.45 + sg * 0.38), hy - hr * 1.05), (hx + hr * (0.45 + sg * 0.38), hy - hr * 0.65)], hexc(st.get("bow", "#ff6fb0")))
    face(ctx, A, hx, hy + hr * 0.12, hr, st, exp, dark(hc, 1.0))
    if st.get("dummy") and exp in ("idle", "sad"):
        A.ell(hx, hy + hr * 0.58, hr * 0.26, hr * 0.15, hexc("#ff8fc7"))
        A.ell(hx, hy + hr * 0.58, hr * 0.08, hr * 0.08, hexc("#ffffff"))
    ctx.restore()

def v(**k):
    d = dict(BABY)
    for kk, vv in k.items():
        d[kk] = hexc(vv) if isinstance(vv, str) and vv.startswith("#") and kk not in ("bow",) else vv
    return d

BABIES = [
    ("Curl", v()),
    ("Bow + dummy", v(bhair="bow", skin="#8d5a3b", top="#ffd23f", top2="#ffffff", dummy=True)),
    ("Tuft", v(bhair="tuft", hair="#e0a03a", top="#7ee08a", top2="#fff3b0")),
    ("Bald", v(bhair="none", skin="#e7b48a", top="#c9a0ff", top2="#ffffff", footed=False)),
]

if __name__ == "__main__":
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * 300, 560); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, (lab, st) in enumerate(BABIES):
        baby(c, st, "idle", (i * 300 + 150, 480))
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(26)
        e = c.text_extents(lab); c.move_to(i * 300 + 150 - e[2] / 2, 540); c.show_text(lab)
    out.write_to_png("/home/claude/Babies.png")

# ---------------- crawling (side view, facing right) ----------------
def baby_crawl(ctx, st, x, gy, t, exp="happy", per=0.9):
    """Hands-and-knees crawl. Diagonal gait: near arm moves with the far leg."""
    from side_face import side_head
    A = Art(ctx, st["ol"], st["olc"]); sk, top = st["skin"], st["top"]
    ph = 2 * math.pi * t / per
    bob = 4 * math.cos(2 * ph)
    sh = (x + 40, gy - 96 - bob); hip = (x - 52, gy - 84 - bob)
    def arm(p, near):
        s_ = math.sin(ph + p); lift = 14 * max(0.0, math.cos(ph + p))
        hand = (sh[0] + 26 * s_ + 6, gy - 10 - lift)
        el = ((sh[0] + hand[0]) / 2 + 8, (sh[1] + hand[1]) / 2)
        col = top if near else dark(top, 0.85)
        A.limb([sh, el, hand], 26, col); A.ell(hand[0] + 6, hand[1] + 2, 15, 12, sk if near else dark(sk, 0.9))
    def leg(p, near):
        s_ = math.sin(ph + p); lift = 10 * max(0.0, math.cos(ph + p))
        knee = (hip[0] + 22 * s_ + 4, gy - 14 - lift)
        foot = (knee[0] - 56, gy - 22 - lift * 0.5)
        col = top if near else dark(top, 0.85)
        A.limb([hip, knee, foot], 32, col)
        A.ell(foot[0] - 8, foot[1], 16, 12, col if st.get("footed", True) else (sk if near else dark(sk, 0.9)))
    arm(math.pi, False); leg(0.0, False)
    A.ell(x - 6, gy - 96 - bob, 76, 46, top)                              # body (horizontal)
    A.ell(x - 70, gy - 86 - bob, 34, 30, top)                             # nappy bump
    leg(math.pi, True)
    hr = st["head"] * 0.72
    hs = dict(st); hs["head"] = hr; hs["side_hair"] = "none"
    hx, hy = x + 108, gy - 160 - bob
    side_head(ctx, A, hx, hy, hs, exp)
    bh = st.get("bhair", "curl")
    if bh == "tuft":
        A.poly([(hx - hr * 0.4, hy - hr * 0.85), (hx - hr * 0.2, hy - hr * 1.25), (hx, hy - hr * 0.95), (hx + hr * 0.2, hy - hr * 1.2), (hx + hr * 0.35, hy - hr * 0.9)], st["hair"], smooth=True)
    elif bh == "curl":
        ctx.set_source_rgb(*st["olc"]); ctx.set_line_width(st["ol"] + 4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        def path(): ctx.move_to(hx, hy - hr * 0.95); ctx.curve_to(hx - 6, hy - hr * 1.35, hx + 26, hy - hr * 1.35, hx + 18, hy - hr * 1.12); ctx.curve_to(hx + 12, hy - hr * 1.02, hx + 2, hy - hr * 1.1, hx + 6, hy - hr * 1.18)
        path(); ctx.stroke(); ctx.set_source_rgb(*st["hair"]); ctx.set_line_width(8); path(); ctx.stroke()
    elif bh == "bow":
        bc = hexc(st.get("bow", "#ff6fb0"))
        for sg in (-1, 1):
            A.poly([(hx, hy - hr * 0.95), (hx + sg * hr * 0.35, hy - hr * 1.15), (hx + sg * hr * 0.35, hy - hr * 0.75)], bc)
        A.ell(hx, hy - hr * 0.95, hr * 0.12, hr * 0.12, bc)
    arm(0.0, True)
