"""WatchLumo character rig v1: jointed 2D characters (shoulder/elbow/hip/knee), front + side views.
draw(spec, pose, view="front"|"side", px=600) -> (RGBA image, foot_x, foot_y). Units: 1000 = full height."""
import math
from PIL import Image, ImageDraw, ImageFilter
INK = (28, 22, 26)
def _rot(p, c, a):
    s, co = math.sin(a), math.cos(a); x, y = p[0] - c[0], p[1] - c[1]; return (c[0] + x * co - y * s, c[1] + x * s + y * co)
def shade(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
DEFAULT = dict(height=1.0, head=1.0, skin=(240, 196, 160), hair="short", hairc=(70, 45, 30), top=(205, 60, 50), top2=None, hoodie=True, pants=(52, 58, 80), shoes=(235, 235, 235),
               glasses=False, female=False, beard=False, cap=None, build=1.0, age="kid")
POSE = dict(lsh=8, lel=6, rsh=8, rel=6, lhip=3, lkn=0, rhip=3, rkn=0, lean=0, head_tilt=0, look=0.0, eyes="open", mouth="smile", brows="neutral", blush=False, torso_twist=0, hold=None, sit=False)
class Pen:
    def __init__(s, d, k, ox, oy): s.d, s.k, s.ox, s.oy = d, k, ox, oy
    def P(s, p): return (s.ox + p[0] * s.k, s.oy + p[1] * s.k)
    def lw(s, v): return max(1, int(v * s.k))
    def capsule(s, a, b, wa, wb, fill, ol=7):
        """Limb segment from a to b, widths wa/wb, with an ink outline."""
        for w_add, col in ((ol * 2, INK), (0, fill)):
            ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang); ra, rb = (wa + w_add) / 2, (wb + w_add) / 2
            pts = [(a[0] + nx * ra, a[1] + ny * ra), (b[0] + nx * rb, b[1] + ny * rb), (b[0] - nx * rb, b[1] - ny * rb), (a[0] - nx * ra, a[1] - ny * ra)]
            s.d.polygon([s.P(p) for p in pts], fill=col)
            for c, r in ((a, ra), (b, rb)): s.d.ellipse([s.P((c[0] - r, c[1] - r)), s.P((c[0] + r, c[1] + r))], fill=col)
    def ell(s, c, rx, ry, fill, ol=7, out=INK):
        if ol: s.d.ellipse([s.P((c[0] - rx - ol, c[1] - ry - ol)), s.P((c[0] + rx + ol, c[1] + ry + ol))], fill=out)
        s.d.ellipse([s.P((c[0] - rx, c[1] - ry)), s.P((c[0] + rx, c[1] + ry))], fill=fill)
    def poly(s, pts, fill, ol=7):
        if ol: s.d.polygon([s.P(p) for p in pts], fill=fill, outline=INK, width=s.lw(ol))
        else: s.d.polygon([s.P(p) for p in pts], fill=fill)
    def rrect(s, x0, y0, x1, y1, r, fill, ol=7): s.d.rounded_rectangle([s.P((x0, y0)), s.P((x1, y1))], radius=s.lw(r), fill=fill, outline=INK, width=s.lw(ol))
    def line(s, pts, col=INK, w=6): s.d.line([s.P(p) for p in pts], fill=col, width=s.lw(w), joint="curve")
    def arc(s, box, a0, a1, col=INK, w=6): s.d.arc([s.P(box[:2]), s.P(box[2:])], a0, a1, fill=col, width=s.lw(w))
def limb(start, ang1, len1, ang2, len2):
    """Two-segment limb. Angles in degrees from straight down; positive swings toward +x."""
    a1 = math.radians(ang1); j = (start[0] + math.sin(a1) * len1, start[1] + math.cos(a1) * len1)
    a2 = math.radians(ang1 + ang2); e = (j[0] + math.sin(a2) * len2, j[1] + math.cos(a2) * len2); return j, e
def hand(pen, at, ang, col, side_view=False):
    a = math.radians(ang); c = (at[0] + math.sin(a) * 18, at[1] + math.cos(a) * 18); pen.ell(c, 27, 30, col, ol=6)
    if not side_view: pen.ell((c[0] + (14 if ang >= 0 else -14), c[1] - 8), 9, 12, col, ol=0)
def shoe(pen, at, facing, col):
    pen.ell((at[0] + 18 * facing, at[1] + 6), 42, 22, col, ol=6)
def face(pen, cx, cy, R, sp, po, view, facing):
    look = po["look"] * R * 0.18; eyes, mouth = po["eyes"], po["mouth"]
    ex = [cx - R * 0.36 + look, cx + R * 0.36 + look] if view == "front" else [cx + facing * R * 0.38]
    ey = cy - R * 0.02
    for x in ex:
        if eyes == "closed" or eyes == "blink": pen.arc((x - 22, ey - 8, x + 22, ey + 18), 200, 340, w=7)
        elif eyes == "happy": pen.arc((x - 22, ey - 6, x + 22, ey + 24), 200, 340, w=8)
        elif eyes == "wide": pen.ell((x, ey), 26, 30, (255, 255, 255), ol=6); pen.ell((x + look * 0.3, ey + 2), 9, 10, INK, ol=0)
        else: pen.ell((x, ey), 13, 16, INK, ol=0); pen.ell((x + 5, ey - 6), 5, 5, (255, 255, 255), ol=0)
    by = ey - 48; bl = dict(neutral=0, worried=1, angry=-1, raised=2)[po["brows"]]
    for i, x in enumerate(ex):
        sgn = (-1 if i == 0 else 1) if view == "front" else facing
        pen.line([(x - 22, by + (bl * 6 * sgn if bl in (1, -1) else -8 * (bl == 2))), (x + 22, by - (bl * 6 * sgn if bl in (1, -1) else 8 * (bl == 2)))], w=7)
    mx = cx + look if view == "front" else cx + facing * R * 0.5; my = cy + R * 0.42
    if mouth == "smile": pen.arc((mx - 34, my - 26, mx + 34, my + 14), 20, 160, w=7)
    elif mouth == "grin": pen.d.chord([pen.P((mx - 46, my - 30)), pen.P((mx + 46, my + 26))], 0, 180, fill=(60, 20, 24), outline=INK, width=pen.lw(6)); pen.d.rectangle([pen.P((mx - 36, my - 4)), pen.P((mx + 36, my + 6))], fill=(250, 250, 245))
    elif mouth == "o": pen.ell((mx, my), 16, 20, (90, 30, 34), ol=6)
    elif mouth == "frown": pen.arc((mx - 30, my, mx + 30, my + 34), 200, 340, w=7)
    elif mouth == "sad": pen.arc((mx - 26, my + 2, mx + 26, my + 30), 200, 340, w=6)
    else: pen.line([(mx - 22, my), (mx + 22, my)], w=7)
    if view == "front": pen.ell((cx + look, cy + R * 0.16), 10, 12, shade(sp["skin"], 0.82), ol=0)
    else: pen.poly([(cx + facing * R * 0.93, cy + R * 0.02), (cx + facing * R * 1.08, cy + R * 0.2), (cx + facing * R * 0.92, cy + R * 0.26)], sp["skin"], ol=6)
    if po["blush"]:
        for x in ex: pen.ell((x + (0 if view == "side" else (-12 if x < cx else 12)), ey + 34), 16, 9, (240, 140, 140), ol=0)
    if sp["glasses"]:
        for x in ex: pen.d.ellipse([pen.P((x - 30, ey - 28)), pen.P((x + 30, ey + 28))], outline=INK, width=pen.lw(6))
        if view == "front": pen.line([(ex[0] + 30, ey), (ex[1] - 30, ey)], w=6)
def hair(pen, cx, cy, R, sp, view, facing, back=False):
    c = sp["hairc"]; st = sp["hair"]
    if st == "bald": return
    if back:
        if st == "long": pen.rrect(cx - R * 1.02, cy - R * 0.3, cx + R * 1.02, cy + R * 1.35, int(R * 0.5), c)
        if st == "bun": pen.ell((cx - facing * R * 0.55 if view == "side" else cx, cy - R * 1.02), R * 0.36, R * 0.32, c)
        return
    if view == "front":
        pen.d.chord([pen.P((cx - R * 1.02, cy - R * 1.08)), pen.P((cx + R * 1.02, cy + R * 0.55))], 180, 360, fill=c, outline=INK, width=pen.lw(7))
        if st in ("short", "messy"):
            for k in range(5): x = cx - R * 0.7 + k * R * 0.35; pen.poly([(x - R * 0.2, cy - R * 0.32), (x + R * 0.05, cy - R * 0.1 - (k % 2) * R * 0.08), (x + R * 0.18, cy - R * 0.36)], c, ol=0)
    else:
        pen.d.chord([pen.P((cx - R * 1.04, cy - R * 1.08)), pen.P((cx + R * 1.02, cy + R * 0.6))], 180 if facing > 0 else 170, 370 if facing > 0 else 360, fill=c, outline=INK, width=pen.lw(7))
        pen.ell((cx - facing * R * 0.55, cy - R * 0.15), R * 0.5, R * 0.55, c, ol=0)
        pen.poly([(cx + facing * R * 0.2, cy - R * 0.95), (cx + facing * R * 0.95, cy - R * 0.45), (cx + facing * R * 0.55, cy - R * 0.3), (cx + facing * R * 0.25, cy - R * 0.42)], c, ol=0)
    if sp["cap"]:
        pen.d.chord([pen.P((cx - R * 1.05, cy - R * 1.12)), pen.P((cx + R * 1.05, cy + R * 0.3))], 180, 360, fill=sp["cap"], outline=INK, width=pen.lw(7))
        bx = cx + (facing * R * 0.6 if view == "side" else 0); pen.ell((bx + (facing * R * 0.5 if view == "side" else 0), cy - R * 0.38), R * (0.6 if view == "side" else 0.9), R * 0.14, sp["cap"])
def draw(spec, pose=None, view="front", px=600, facing=1, parts="all"):
    sp = dict(DEFAULT); sp.update(spec or {}); po = dict(POSE); po.update(pose or {})
    H = 1000 * sp["height"]; R = 118 * sp["head"] * (1.0 if sp["age"] == "kid" else 0.92); bw = 150 * sp["build"] * (1.15 if sp["age"] == "adult" else 1.0)
    leg = H * (0.36 if sp["age"] == "kid" else 0.42); torso = H * (0.3 if sp["age"] == "kid" else 0.33)
    ss = 2; k = px / 1000 * ss; W_ = int(1700 * k); Hh = int(1400 * sp["height"] * k)
    img = Image.new("RGBA", (W_, Hh)); d = ImageDraw.Draw(img); foot_y = 1320 * sp["height"]; pen = Pen(d, k, W_ / 2, 0)
    hip_y = foot_y - leg - 20; sh_y = hip_y - torso; lean = math.radians(po["lean"])
    def L(p): return _rot(p, (0, hip_y), lean * facing if view == "side" else lean)
    top = sp["top"]; top_d = shade(top, 0.8); sk = sp["skin"]; pants = sp["pants"]; pants_d = shade(pants, 0.8)
    if po["sit"]: hip_y = foot_y - leg * 0.55; sh_y = hip_y - torso
    # ---------------- legs
    def leg_at(side, x_hip, hip_a, kn_a, col, behind):
        thigh, shin = leg * 0.5, leg * 0.5
        if view == "side": ha, ka = hip_a * facing, -abs(kn_a) * facing
        else: ha, ka = hip_a * side, kn_a * side
        if po["sit"] and view == "side": ha, ka = 85 * facing, -85 * facing
        hp = L((x_hip, hip_y)); kn, ft = limb(hp, ha, thigh, ka, shin)
        pen.capsule(hp, kn, 74, 64, col); pen.capsule(kn, ft, 64, 56, col); shoe(pen, ft, facing if view == "side" else side * 0.3, sp["shoes"]); return ft
    # ---------------- arms
    def arm_at(side, x_sh, sh_a, el_a, col, item=None):
        upper, fore = 175 * sp["height"] ** 0.5, 165 * sp["height"] ** 0.5
        if view == "side": sa, ea = sh_a * facing, abs(el_a) * facing
        else: sa, ea = sh_a * side, el_a * side
        sp_ = L((x_sh, sh_y + 30)); el, hd = limb(sp_, sa, upper, ea, fore)
        pen.capsule(sp_, el, 58, 52, col); pen.capsule(el, hd, 52, 46, col); hand(pen, hd, sa + ea, sk, view == "side")
        if item == "phone": pen.rrect(hd[0] - 22, hd[1] - 30, hd[0] + 22, hd[1] + 40, 8, (30, 30, 36), ol=5)
        if item == "mug": pen.rrect(hd[0] - 30, hd[1] - 20, hd[0] + 30, hd[1] + 44, 8, (245, 245, 240), ol=5)
        return hd
    if view == "side" and parts == "arm":
        f = facing; arm_at(1, f * 14, po["lsh"], po["lel"], top, po["hold"])
        out = img.resize((W_ // ss, Hh // ss), Image.LANCZOS); return out, W_ // ss // 2, int(foot_y * k / ss)
    if view == "side":
        f = facing; back_sh = -f * 14; front_sh = f * 14
        if parts == "body": po = dict(po)
        arm_at(-1, back_sh, po["rsh"], po["rel"], top_d)                     # far arm
        leg_at(-1, -f * 10, po["rhip"], po["rkn"], pants_d, True)             # far leg
        leg_at(1, f * 10, po["lhip"], po["lkn"], pants, False)                # near leg
        tp = [L(p) for p in ((-bw * 0.42, sh_y), (bw * 0.42, sh_y), (bw * 0.46, hip_y + 10), (-bw * 0.46, hip_y + 10))]
        pen.poly(tp, top);
        if sp["hoodie"]: pen.ell(L((-f * bw * 0.32, sh_y + 10)), 36, 46, top_d, ol=6)
        hx, hy = L((f * 10, sh_y - R * 0.95))
        hair(pen, hx, hy, R, sp, view, f, back=True); pen.ell((hx, hy), R, R * 1.0, sk); face(pen, hx, hy, R, sp, po, view, f); hair(pen, hx, hy, R, sp, view, f)
        pen.ell((hx - f * R * 0.15, hy + R * 0.05), R * 0.16, R * 0.22, shade(sk, 0.9), ol=5)              # ear
        if parts == "all": arm_at(1, front_sh, po["lsh"], po["lel"], top, po["hold"])           # near arm
    else:
        hair_back_pos = L((0, sh_y - R * 0.95))
        hair(pen, *hair_back_pos, R, sp, view, 1, back=True)
        leg_at(-1, -bw * 0.22, po["rhip"], po["rkn"], pants, False); leg_at(1, bw * 0.22, po["lhip"], po["lkn"], pants, False)
        tp = [L(p) for p in ((-bw * 0.5, sh_y), (bw * 0.5, sh_y), (bw * 0.54, hip_y + 10), (-bw * 0.54, hip_y + 10))]
        pen.poly(tp, top)
        if sp["hoodie"]:
            pen.line([L((-bw * 0.15, sh_y + 5)), L((-bw * 0.17, sh_y + 110))], (250, 250, 250), 6); pen.line([L((bw * 0.15, sh_y + 5)), L((bw * 0.17, sh_y + 110))], (250, 250, 250), 6)
            pen.poly([L((-bw * 0.3, hip_y - 80)), L((bw * 0.3, hip_y - 80)), L((bw * 0.36, hip_y)), L((-bw * 0.36, hip_y))], top_d, ol=5)
        if sp["top2"]: pen.poly([L((-bw * 0.18, sh_y)), L((bw * 0.18, sh_y)), L((0, sh_y + 90))], sp["top2"], ol=5)
        hx, hy = L((0, sh_y - R * 0.95))
        for sx in (-1, 1): pen.ell((hx + sx * R * 0.98, hy + R * 0.05), R * 0.16, R * 0.22, sk, ol=6)
        pen.ell((hx, hy), R, R * 1.0, sk); face(pen, hx, hy, R, sp, po, view, 1); hair(pen, hx, hy, R, sp, view, 1)
        if sp["beard"]: pen.d.chord([pen.P((hx - R * 0.8, hy + R * 0.1)), pen.P((hx + R * 0.8, hy + R * 1.05))], 0, 180, fill=sp["hairc"], outline=INK, width=pen.lw(6))
        arm_at(-1, -bw * 0.55, po["rsh"], po["rel"], top, None); arm_at(1, bw * 0.55, po["lsh"], po["lel"], top, po["hold"])
    out = img.resize((W_ // ss, Hh // ss), Image.LANCZOS); return out, W_ // ss // 2, int(foot_y * k / ss)
def walk(t, speed=1.0):
    """Side-view walk cycle pose."""
    p = math.sin(t * 8 * speed); q = math.cos(t * 8 * speed)
    return dict(lhip=20 * p, lkn=max(0, -40 * q) + 5, rhip=-20 * p, rkn=max(0, 40 * q) + 5, lsh=-26 * p, lel=-25, rsh=26 * p, rel=-25, lean=4)
def run(t):
    p = math.sin(t * 14); q = math.cos(t * 14)
    return dict(lhip=45 * p, lkn=max(0, -80 * q) + 15, rhip=-45 * p, rkn=max(0, 80 * q) + 15, lsh=-50 * p, lel=-80, rsh=50 * p, rel=-80, lean=12, mouth="o", eyes="wide")

def chair(d, x, y, s, col=(150, 100, 60)):
    """Simple side-view chair; (x, y) = seat front, s = scale (px per unit)."""
    w = 2 * s
    d.rectangle([x - 300 * s, y - 20 * s, x + 20 * s, y + 20 * s], fill=col, outline=INK, width=int(w * 3))
    d.rectangle([x - 300 * s, y - 380 * s, x - 260 * s, y + 340 * s], fill=col, outline=INK, width=int(w * 3))
    d.rectangle([x - 20 * s, y, x + 20 * s, y + 340 * s], fill=col, outline=INK, width=int(w * 3))
