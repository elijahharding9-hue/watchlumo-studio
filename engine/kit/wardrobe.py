"""Wardrobe: job uniforms (police, paramedic, builder, firefighter, doctor, nurse, chef, security)
and a random casual-wear generator. Works on the man and woman bodies (front view)."""
import math, random, sys
sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import hexc, dark, curve

H = hexc
NAVY, BLACK, WHITE = H("#1f2a44"), H("#22232b"), H("#f4f4f2")
HIVIS_Y, HIVIS_O, SILVER = H("#d8f23a"), H("#ff8a1f"), H("#d9dde3")

def _text(ctx, txt, x, y, size, col=(1, 1, 1), maxw=None):
    ctx.select_font_face("Poppins", 0, 1); ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    if maxw and e[2] > maxw:
        ctx.set_font_size(size * maxw / e[2]); e = ctx.text_extents(txt)
    ctx.move_to(x - e[2] / 2 - e[0], y + e[3] / 2); ctx.set_source_rgb(*col); ctx.show_text(txt); ctx.new_path()

def _stripe(A, cx, y, half, col=SILVER, h=12):
    A.poly([(cx - half, y), (cx + half, y), (cx + half, y + h), (cx - half, y + h)], col)

# ---------- torso overlays (drawn after the body, before the head) ----------
def vest(colour, label=None, label_col=(0.1, 0.1, 0.1), stripes=True):
    def f(ctx, A, st, cx, bt, tb, hip_y, g):
        w = 70 if st.get("woutfit") is not None or st.get("lashes") else 74
        A.poly([(cx - w + 6, bt + 30), (cx - 26, bt + 6), (cx - 6, bt + 40), (cx + 6, bt + 40), (cx + 26, bt + 6), (cx + w - 6, bt + 30),
                (cx + w - 2, tb + bt), (cx - w + 2, tb + bt)], colour)
        if stripes:
            for yy in (tb * 0.5, tb * 0.74):
                _stripe(A, cx, bt + yy, w - 4)
        if label:
            _text(ctx, label, cx, bt + tb * 0.4, 22, label_col, maxw=2 * w - 44)
    return f

def white_coat(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 24, bt + 2), (cx + 24, bt + 2), (cx + 26, hip_y), (cx - 26, hip_y)], H("#7fb2e5"))    # shirt between the coat panels
    A.poly([(cx - 7, bt + 24), (cx + 7, bt + 24), (cx + 11, bt + tb * 0.7), (cx, bt + tb * 0.78), (cx - 11, bt + tb * 0.7)], H("#2e3a66"))
    for sg in (-1, 1):   # long open coat panels down past the hips
        A.poly([(cx + sg * 8, bt + 30), (cx + sg * 30, bt + 2), (cx + sg * 70, bt + 14), (cx + sg * 80, bt + 50), (cx + sg * 76, hip_y + 150), (cx + sg * 12, hip_y + 150)], WHITE)
    A.poly([(cx - 14, bt + 60), (cx - 6, bt + 60), (cx - 6, bt + 90), (cx - 14, bt + 90)], H("#2e6fe0"))  # pen
    # stethoscope round the neck
    ctx.set_source_rgb(*BLACK); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx - 30, bt + 6); ctx.curve_to(cx - 40, bt + 70, cx + 10, bt + 100, cx + 22, bt + 120); ctx.stroke()
    ctx.move_to(cx + 30, bt + 6); ctx.curve_to(cx + 36, bt + 50, cx + 30, bt + 90, cx + 22, bt + 120); ctx.stroke()
    A.ell(cx + 22, bt + 128, 12, 12, SILVER)

def scrubs(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 22, bt + 2), (cx, bt + 34), (cx + 22, bt + 2)], dark(st["top"], 0.8))      # V-neck
    A.poly([(cx + 26, bt + 60), (cx + 52, bt + 60), (cx + 52, bt + 90), (cx + 26, bt + 90)], dark(st["top"], 0.85))  # chest pocket
    ctx.set_source_rgb(*H("#e23b3b")); ctx.set_line_width(4)                                  # lanyard + card
    ctx.move_to(cx - 26, bt + 4); ctx.line_to(cx - 8, bt + 110); ctx.move_to(cx + 22, bt + 4); ctx.line_to(cx - 2, bt + 110); ctx.stroke()
    A.poly([(cx - 22, bt + 108), (cx + 14, bt + 108), (cx + 14, bt + 150), (cx - 22, bt + 150)], WHITE)

def chef_jacket(ctx, A, st, cx, bt, tb, hip_y, g):
    for k in range(3):
        for sg in (-1, 1):
            A.ell(cx + sg * 22, bt + 50 + k * 50, 7, 7, H("#cfcfcf"))
    A.poly([(cx - 34, bt + 2), (cx + 34, bt + 2), (cx + 30, bt + 20), (cx - 30, bt + 20)], WHITE)
    A.poly([(cx - 60, hip_y - 40), (cx + 60, hip_y - 40), (cx + 66, hip_y + 130), (cx - 66, hip_y + 130)], H("#e9e9e9"))   # apron

def fire_coat(ctx, A, st, cx, bt, tb, hip_y, g):
    for yy in (tb * 0.55, tb * 0.85):
        _stripe(A, cx, bt + yy, 70, HIVIS_Y, 16)
    A.poly([(cx - 8, bt + 2), (cx + 8, bt + 2), (cx + 8, tb + bt), (cx - 8, tb + bt)], dark(st["top"], 0.8))

def police_kit(ctx, A, st, cx, bt, tb, hip_y, g):
    vest(BLACK, "POLICE", (1, 1, 1), stripes=False)(ctx, A, st, cx, bt, tb, hip_y, g)
    A.poly([(cx + 26, bt + 40), (cx + 44, bt + 34), (cx + 46, bt + 70), (cx + 28, bt + 74)], BLACK)          # radio
    A.ell(cx - 38, bt + 52, 12, 14, H("#f2c94c"))                                                        # badge
    A.poly([(cx - 62, hip_y - 14), (cx + 62, hip_y - 14), (cx + 62, hip_y + 4), (cx - 62, hip_y + 4)], BLACK)   # duty belt

# ---------- hats (drawn over the hair) ----------
def back_hat(ctx, A, st, hx, hy, hr):
    """Hats seen from behind: same silhouettes without the face-side details."""
    role = st.get("role"); P = lambda a, b: (hx + hr * a, hy + hr * b)
    if role == "police":
        A.poly([P(-1.0, -0.42), P(-0.92, -0.98), P(0, -1.18), P(0.92, -0.98), P(1.0, -0.42)], BLACK, smooth=True)
        A.poly([P(-1.0, -0.56), P(1.0, -0.56), P(1.0, -0.4), P(-1.0, -0.4)], H("#e9e9e9"))
    elif role in ("builder", "firefighter"):
        hard_hat(H("#ffd23f"))(ctx, A, st, hx, hy, hr) if role == "builder" else fire_helmet(ctx, A, st, hx, hy, hr)
    elif role == "chef":
        chef_hat(ctx, A, st, hx, hy, hr)
    elif role == "delivery":
        A.poly([P(-0.98, -0.4), P(-0.9, -0.96), P(0, -1.16), P(0.9, -0.96), P(0.98, -0.4)], H("#8a5a2b"), smooth=True)
        A.ell(hx, hy - hr * 0.5, hr * 0.2, hr * 0.1, dark(H("#8a5a2b"), 0.7))     # strap gap
    elif role == "scientist":
        A.poly([P(-1.0, -0.62), P(1.0, -0.62), P(1.0, -0.48), P(-1.0, -0.48)], H("#22232b"))

def peaked_cap(col, band=None):
    def f(ctx, A, st, hx, hy, hr):
        P = lambda a, b: (hx + hr * a, hy + hr * b)
        A.poly([P(-1.0, -0.42), P(-0.92, -0.98), P(0, -1.18), P(0.92, -0.98), P(1.0, -0.42)], col, smooth=True)
        if band:
            A.poly([P(-1.0, -0.56), P(1.0, -0.56), P(1.0, -0.4), P(-1.0, -0.4)], band)
        A.poly([P(-0.8, -0.42), P(0.8, -0.42), P(0.7, -0.22), P(-0.7, -0.22)], BLACK, smooth=True)
        A.ell(hx, hy - hr * 0.72, hr * 0.12, hr * 0.12, H("#f2c94c"))
    return f

def hard_hat(col):
    def f(ctx, A, st, hx, hy, hr):
        P = lambda a, b: (hx + hr * a, hy + hr * b)
        A.poly([P(-0.96, -0.4), P(-0.86, -0.95), P(0, -1.2), P(0.86, -0.95), P(0.96, -0.4)], col, smooth=True)
        A.poly([P(-1.16, -0.44), P(1.16, -0.44), P(1.12, -0.3), P(-1.12, -0.3)], dark(col, 0.85), smooth=True)
        A.poly([P(-0.08, -1.18), P(0.08, -1.18), P(0.08, -0.46), P(-0.08, -0.46)], dark(col, 0.88))
    return f

def fire_helmet(ctx, A, st, hx, hy, hr):
    P = lambda a, b: (hx + hr * a, hy + hr * b); col = H("#d62f2f")
    A.poly([P(-1.0, -0.36), P(-0.9, -0.98), P(0, -1.22), P(0.9, -0.98), P(1.0, -0.36)], col, smooth=True)
    A.poly([P(-1.24, -0.42), P(1.24, -0.42), P(1.3, -0.24), P(-1.3, -0.24)], dark(col, 0.85), smooth=True)
    A.ell(hx, hy - hr * 0.72, hr * 0.22, hr * 0.2, H("#f2c94c"))

def chef_hat(ctx, A, st, hx, hy, hr):
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    A.poly([P(-0.8, -0.5), P(0.8, -0.5), P(0.8, -0.86), P(-0.8, -0.86)], WHITE)
    for dx in (-0.55, 0, 0.55):
        A.ell(hx + hr * dx, hy - hr * 1.12, hr * 0.42, hr * 0.38, WHITE)
    A.poly([P(-0.8, -0.86), P(0.8, -0.86), P(0.8, -0.98), P(-0.8, -0.98)], WHITE, ol=False)

# ---------- roles ----------
ROLES = {
    "police":      dict(top=NAVY, pants=BLACK, shoe=BLACK, sole=BLACK, over_torso=police_kit, over_head=peaked_cap(BLACK, H("#e9e9e9"))),
    "paramedic":   dict(top=H("#2f6b4f"), pants=H("#2f6b4f"), shoe=BLACK, sole=BLACK, over_torso=vest(HIVIS_Y, "PARAMEDIC", (0.1, 0.25, 0.2))),
    "builder":     dict(top=H("#5b6f8a"), pants=H("#3a4f7a"), shoe=H("#6b4a2e"), sole=BLACK, over_torso=vest(HIVIS_O), over_head=hard_hat(H("#ffd23f"))),
    "firefighter": dict(top=H("#2b2b30"), pants=H("#2b2b30"), shoe=BLACK, sole=BLACK, over_torso=fire_coat, over_head=fire_helmet),
    "doctor":      dict(top=WHITE, pants=H("#2e3a66"), shoe=BLACK, sole=BLACK, over_torso=white_coat),
    "nurse":       dict(top=H("#3f7fd6"), pants=H("#3f7fd6"), shoe=WHITE, sole=H("#bbbbbb"), over_torso=scrubs, outfit_hint="tee"),
    "chef":        dict(top=WHITE, pants=H("#2b2b30"), shoe=BLACK, sole=BLACK, over_torso=chef_jacket, over_head=chef_hat),
    "security":    dict(top=BLACK, pants=BLACK, shoe=BLACK, sole=BLACK, over_torso=vest(HIVIS_Y, "SECURITY")),
}


# ---------- more jobs ----------
def lanyard(col="#2e6fe0"):
    def f(ctx, A, st, cx, bt, tb, hip_y, g):
        ctx.set_source_rgb(*H(col)); ctx.set_line_width(4)
        ctx.move_to(cx - 24, bt + 4); ctx.line_to(cx - 6, bt + 110); ctx.move_to(cx + 22, bt + 4); ctx.line_to(cx, bt + 110); ctx.stroke(); ctx.new_path()
        A.poly([(cx - 20, bt + 108), (cx + 16, bt + 108), (cx + 16, bt + 150), (cx - 20, bt + 150)], WHITE)
    return f

def shop_apron(col, badge="#ffd23f"):
    def f(ctx, A, st, cx, bt, tb, hip_y, g):
        A.poly([(cx - 40, bt + 40), (cx + 40, bt + 40), (cx + 58, hip_y + 110), (cx - 58, hip_y + 110)], H(col))
        for sg in (-1, 1):
            A.limb([(cx + sg * 36, bt + 44), (cx + sg * 26, bt + 4)], 8, H(col))
        A.poly([(cx + 8, bt + 60), (cx + 34, bt + 60), (cx + 34, bt + 76), (cx + 8, bt + 76)], H(badge))
    return f

def suit(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 24, bt + 2), (cx + 24, bt + 2), (cx + 6, bt + tb * 0.62), (cx - 6, bt + tb * 0.62)], WHITE)
    A.poly([(cx - 7, bt + 18), (cx + 7, bt + 18), (cx + 10, bt + tb * 0.55), (cx, bt + tb * 0.62), (cx - 10, bt + tb * 0.55)], H(st.get("tie_col", "#c0392b")))
    for sg in (-1, 1):
        A.poly([(cx + sg * 26, bt + 2), (cx + sg * 6, bt + tb * 0.62), (cx + sg * 40, bt + 40)], dark(st["top"], 0.8))
    A.ell(cx, bt + tb * 0.72, 5, 5, dark(st["top"], 0.6))

def overalls(ctx, A, st, cx, bt, tb, hip_y, g):
    col = st["pants"]
    A.poly([(cx - 44, bt + 70), (cx + 44, bt + 70), (cx + 60, hip_y + 8), (cx - 60, hip_y + 8)], col)
    for sg in (-1, 1):
        A.limb([(cx + sg * 36, bt + 74), (cx + sg * 40, bt + 4)], 12, col)
        A.ell(cx + sg * 36, bt + 80, 6, 6, H("#f2c94c"))
    A.poly([(cx - 22, bt + 100), (cx + 22, bt + 100), (cx + 22, bt + 136), (cx - 22, bt + 136)], dark(col, 0.85))

def waistcoat(ctx, A, st, cx, bt, tb, hip_y, g):
    for sg in (-1, 1):
        A.poly([(cx + sg * 6, bt + 30), (cx + sg * 34, bt + 6), (cx + sg * 64, bt + 40), (cx + sg * 62, hip_y + 4), (cx + sg * 4, hip_y + 4)], H("#22232b"))
    for k in range(3):
        A.ell(cx + 10, bt + 70 + k * 40, 4, 4, H("#cfcfcf"))
    for sg in (-1, 1):                                   # bow tie
        A.poly([(cx, bt + 14), (cx + sg * 22, bt + 4), (cx + sg * 22, bt + 26)], H("#22232b"))
    A.poly([(cx - 58, hip_y - 6), (cx + 58, hip_y - 6), (cx + 50, hip_y + 120), (cx - 50, hip_y + 120)], H("#22232b"))

def checked_shirt(ctx, A, st, cx, bt, tb, hip_y, g):
    ctx.save(); ctx.rectangle(cx - 70, bt + 10, 140, tb - 10); ctx.clip()
    ctx.set_source_rgba(*dark(st["top"], 0.6), 0.55)
    for k in range(-4, 5):
        ctx.rectangle(cx + k * 30 - 5, bt, 10, tb); ctx.rectangle(cx - 80, bt + 30 + (k + 4) * 30, 160, 10)
    ctx.fill(); ctx.restore()
    for sg in (-1, 1):
        A.poly([(cx + sg * 34, bt - 2), (cx + sg * 4, bt + 26), (cx + sg * 30, bt + 26)], st["top"])

def lab_coat(ctx, A, st, cx, bt, tb, hip_y, g):
    white_coat(ctx, A, st, cx, bt, tb, hip_y, g)

def cleaner(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 54, bt + 30), (cx - 22, bt + 4), (cx + 22, bt + 4), (cx + 54, bt + 30), (cx + 56, hip_y + 60), (cx - 56, hip_y + 60)], H("#2bb5a5"))
    _text(ctx, "CLEANING", cx, bt + tb * 0.45, 18, WHITE, maxw=90)

def school(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 26, bt), (cx + 26, bt), (cx + 8, bt + 40), (cx - 8, bt + 40)], WHITE)
    A.poly([(cx - 7, bt + 14), (cx + 7, bt + 14), (cx + 10, bt + tb * 0.6), (cx, bt + tb * 0.68), (cx - 10, bt + tb * 0.6)], H("#c0392b"))
    ctx.save(); ctx.rectangle(cx - 12, bt + 14, 24, tb); ctx.clip()
    ctx.set_source_rgb(*H("#ffd23f"))
    for k in range(6):
        ctx.move_to(cx - 14, bt + 30 + k * 20); ctx.line_to(cx + 14, bt + 18 + k * 20); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    A.ell(cx - 36, bt + 50, 13, 13, H("#ffd23f"))      # school badge

def baseball_cap(col):
    def f(ctx, A, st, hx, hy, hr):
        P = lambda a, b: (hx + hr * a, hy + hr * b)
        A.poly([P(-0.98, -0.4), P(-0.9, -0.96), P(0, -1.16), P(0.9, -0.96), P(0.98, -0.4)], H(col), smooth=True)
        A.poly([P(-0.7, -0.46), P(0.7, -0.46), P(0.8, -0.26), P(-0.8, -0.26)], dark(H(col), 0.8), smooth=True)
        A.ell(hx, hy - hr * 1.12, hr * 0.08, hr * 0.06, dark(H(col), 0.8))
    return f

def goggles(ctx, A, st, hx, hy, hr):
    P = lambda a, b: (hx + hr * a, hy + hr * b)
    A.poly([P(-1.0, -0.62), P(1.0, -0.62), P(1.0, -0.48), P(-1.0, -0.48)], H("#22232b"))
    for sg in (-1, 1):
        A.ell(hx + sg * hr * 0.36, hy - hr * 0.56, hr * 0.26, hr * 0.17, H("#bfe6ff"))

def bag_strap(ctx, A, st, cx, bt, tb, hip_y, g):
    ctx.set_source_rgb(*H("#5a3a22")); ctx.set_line_width(10); ctx.move_to(cx - 50, bt + 8); ctx.line_to(cx + 56, hip_y - 10); ctx.stroke(); ctx.new_path()
    A.poly([(cx + 30, hip_y - 40), (cx + 96, hip_y - 40), (cx + 96, hip_y + 30), (cx + 30, hip_y + 30)], H("#7a4a24"))

ROLES.update({
    "teacher":     dict(top=H("#8a5a8f"), top2=H("#f4ead8"), pants=H("#3a4150"), shoe=H("#3b2a1a"), sole=BLACK, over_torso=lanyard(), out="jacket", glasses=True),
    "shop worker": dict(top=H("#2b7bd6"), pants=H("#22232b"), shoe=BLACK, sole=WHITE, over_torso=shop_apron("#2fbf71"), out="tee"),
    "delivery":    dict(top=H("#8a5a2b"), pants=H("#3a3020"), shoe=BLACK, sole=BLACK, over_torso=bag_strap, over_head=baseball_cap("#8a5a2b"), out="tee"),
    "office":      dict(top=H("#2a3142"), pants=H("#2a3142"), shoe=BLACK, sole=BLACK, over_torso=suit),
    "mechanic":    dict(top=H("#d9dde3"), pants=H("#2e5aa8"), shoe=BLACK, sole=BLACK, over_torso=overalls, out="tee"),
    "cleaner":     dict(top=H("#9fd8d0"), pants=H("#2e3a66"), shoe=WHITE, sole=H("#bbbbbb"), over_torso=cleaner),
    "waiter":      dict(top=WHITE, pants=H("#22232b"), shoe=BLACK, sole=BLACK, over_torso=waistcoat),
    "farmer":      dict(top=H("#c0392b"), pants=H("#4a5a3a"), shoe=H("#2f6b4f"), sole=BLACK, over_torso=checked_shirt, over_head=None, cap="#6b6f5a"),
    "scientist":   dict(top=WHITE, pants=H("#3a4150"), shoe=BLACK, sole=BLACK, over_torso=lab_coat, over_head=goggles),
})
KID_ROLES = {
    "school uniform": dict(top=H("#1f2a5a"), pants=H("#3a3f4a"), shoe=BLACK, sole=BLACK, over_torso=school, out="jumper"),
}

def dress_as(st, role, body):
    d = dict(st); d["role"] = role; r = dict(ROLES.get(role) or KID_ROLES[role])
    hint = r.pop("outfit_hint", None) or r.pop("out", None)
    if r.get("over_head", 1) is None: r.pop("over_head"); d.pop("over_head", None)
    d.update(r)
    if body == "man":
        d["moutfit"] = hint or "jumper"; d["stubble"] = st.get("stubble", False)
    elif body in ("kid", "young"):
        d["outfit"] = "tee" if hint == "tee" else "jumper_kid"
    else:
        d["woutfit"] = hint or "jumper"; d["necklace"] = False
    if role in ("police", "builder", "firefighter", "chef") and d.get("whair") in ("long", "curly"):
        d["whair"] = "bun"   # hair tied up under a hat
    return d

# ---------- back views ----------
def back_torso(ctx, A, st, cx, bt, tb, hip_y, g):
    role = st.get("role")
    labels = {"police": ("POLICE", BLACK, (1, 1, 1)), "paramedic": ("PARAMEDIC", HIVIS_Y, (0.1, 0.25, 0.2)), "security": ("SECURITY", HIVIS_Y, (0.1, 0.1, 0.1)),
              "builder": (None, HIVIS_O, None), "cleaner": ("CLEANING", H("#2bb5a5"), (1, 1, 1))}
    if role in labels:
        txt, col, tcol = labels[role]
        A.poly([(cx - 70, bt + 14), (cx + 70, bt + 14), (cx + 72, bt + tb), (cx - 72, bt + tb)], col)
        if role in ("paramedic", "security", "builder"):
            for yy in (tb * 0.62, tb * 0.82):
                _stripe(A, cx, bt + yy, 68)
        if txt:
            _text(ctx, txt, cx, bt + tb * 0.36, 30, tcol, maxw=120)
    elif role == "firefighter":
        for yy in (tb * 0.55, tb * 0.85):
            _stripe(A, cx, bt + yy, 70, HIVIS_Y, 16)
        _text(ctx, "FIRE", cx, bt + tb * 0.3, 30, HIVIS_Y)
    elif role in ("doctor", "scientist"):
        A.poly([(cx - 72, bt + 10), (cx + 72, bt + 10), (cx + 78, hip_y + 150), (cx - 78, hip_y + 150)], WHITE)
        ctx.set_source_rgb(*OLC_); ctx.set_line_width(4); ctx.move_to(cx, hip_y + 40); ctx.line_to(cx, hip_y + 150); ctx.stroke(); ctx.new_path()
    elif role in ("chef", "shop worker", "waiter"):
        col = {"chef": H("#e9e9e9"), "shop worker": H("#2fbf71"), "waiter": H("#22232b")}[role]
        A.limb([(cx - 60, hip_y - 20), (cx + 60, hip_y - 20)], 10, col)                              # apron strings tied at the back
        A.ell(cx, hip_y - 20, 12, 9, col)
        if role != "chef":
            for sg in (-1, 1):
                A.limb([(cx + sg * 40, bt + 4), (cx, bt + 70)], 8, col)
    elif role == "mechanic":
        A.poly([(cx - 60, bt + 90), (cx + 60, bt + 90), (cx + 62, hip_y + 8), (cx - 62, hip_y + 8)], st["pants"])
        for sg in (-1, 1):
            A.limb([(cx + sg * 40, bt + 4), (cx, bt + 92)], 12, st["pants"])
    elif role == "delivery":
        A.poly([(cx - 20, hip_y - 60), (cx + 60, hip_y - 60), (cx + 60, hip_y + 20), (cx - 20, hip_y + 20)], H("#7a4a24"))

OLC_ = H("#1d1b33")

# ---------- side views (profile, facing right) ----------
def side_torso(ctx, A, st, x, bt, tb, bk, fr, hip):
    role = st.get("role")
    if not role: return
    T = lambda a, b: (x + a, bt + b)
    def front_panel(col, x0=-6, top=6, bottom=None, w=None):
        A.poly([T(x0, top), T(fr + 2, top + 6), T(fr + 2, (bottom or tb)), T(x0, (bottom or tb))], col)
    if role in ("paramedic", "builder", "security"):
        col = HIVIS_O if role == "builder" else HIVIS_Y
        A.poly([T(-bk + 6, 30), T(-bk + 30, 6), T(fr - 18, 8), T(fr + 4, 34), T(fr + 4, tb), T(-bk + 4, tb)], col)
        for yy in (tb * 0.5, tb * 0.74):
            A.poly([T(-bk + 4, yy), T(fr + 4, yy), T(fr + 4, yy + 12), T(-bk + 4, yy + 12)], SILVER)
    elif role == "police":
        A.poly([T(-bk + 6, 30), T(-bk + 30, 6), T(fr - 18, 8), T(fr + 4, 34), T(fr + 4, tb), T(-bk + 4, tb)], BLACK)
        A.poly([T(fr - 10, 40), T(fr + 8, 36), T(fr + 10, 70), T(fr - 8, 74)], BLACK)
        A.poly([T(-bk + 4, tb - 14), T(fr + 4, tb - 14), T(fr + 4, tb + 4), T(-bk + 4, tb + 4)], BLACK)
    elif role == "firefighter":
        for yy in (tb * 0.55, tb * 0.85):
            A.poly([T(-bk + 2, yy), T(fr, yy), T(fr, yy + 16), T(-bk + 2, yy + 16)], HIVIS_Y)
    elif role in ("doctor", "scientist"):
        A.poly([T(-bk - 2, 10), T(fr - 4, 2), T(fr + 8, 40), T(fr + 12, tb + 150), T(-bk - 8, tb + 150)], WHITE)
        A.poly([T(fr - 14, 4), T(fr + 2, 8), T(fr + 2, tb), T(fr - 14, tb)], H("#7fb2e5"))
    elif role == "nurse":
        ctx.set_source_rgb(*H("#e23b3b")); ctx.set_line_width(4); ctx.move_to(x + fr - 20, bt + 4); ctx.line_to(x + fr - 4, bt + 100); ctx.stroke(); ctx.new_path()
        A.poly([T(fr - 14, 98), T(fr + 6, 98), T(fr + 6, 134), T(fr - 14, 134)], WHITE)
    elif role in ("chef", "shop worker", "waiter"):
        col = {"chef": H("#e9e9e9"), "shop worker": H("#2fbf71"), "waiter": H("#22232b")}[role]
        top_y = tb - 40 if role != "shop worker" else 40
        A.poly([T(fr - 10, top_y), T(fr + 6, top_y), T(fr + 14, tb + 120), T(fr - 18, tb + 120)], col)
        if role == "waiter":
            A.poly([T(-bk + 6, 20), T(fr - 6, 20), T(fr + 4, tb), T(-bk + 6, tb)], H("#22232b"))
    elif role == "teacher":
        ctx.set_source_rgb(*H("#2e6fe0")); ctx.set_line_width(4); ctx.move_to(x + fr - 20, bt + 4); ctx.line_to(x + fr - 4, bt + 100); ctx.stroke(); ctx.new_path()
        A.poly([T(fr - 14, 98), T(fr + 6, 98), T(fr + 6, 134), T(fr - 14, 134)], WHITE)
    elif role == "office":
        A.poly([T(fr - 14, 2), T(fr + 2, 6), T(fr + 2, tb * 0.6), T(fr - 10, tb * 0.6)], WHITE)
        A.poly([T(fr - 6, 16), T(fr + 6, 20), T(fr + 4, tb * 0.55), T(fr - 6, tb * 0.5)], H("#c0392b"))
    elif role == "mechanic":
        A.poly([T(-bk + 4, 70), T(fr + 2, 70), T(fr + 2, tb + 8), T(-bk + 4, tb + 8)], st["pants"])
        A.limb([T(-10, 74), T(-4, 4)], 12, st["pants"])
    elif role == "delivery":
        ctx.set_source_rgb(*H("#5a3a22")); ctx.set_line_width(10); ctx.move_to(x - 10, bt + 6); ctx.line_to(x - 40, bt + tb - 10); ctx.stroke(); ctx.new_path()
        A.poly([T(-bk - 40, tb - 40), T(-bk + 20, tb - 40), T(-bk + 20, tb + 30), T(-bk - 40, tb + 30)], H("#7a4a24"))
    elif role == "cleaner":
        A.poly([T(-bk + 4, 30), T(-bk + 26, 4), T(fr - 10, 4), T(fr + 4, 30), T(fr + 6, tb + 60), T(-bk + 2, tb + 60)], H("#2bb5a5"))
    elif role == "school uniform":
        A.poly([T(fr - 14, 0), T(fr + 2, 4), T(fr - 6, 30)], WHITE)
        A.poly([T(fr - 6, 14), T(fr + 4, 18), T(fr + 2, tb * 0.6), T(fr - 6, tb * 0.55)], H("#c0392b"))

def side_hat(ctx, A, st, hx, hy, hr):
    role = st.get("role"); P = lambda a, b: (hx + hr * a, hy + hr * b)
    if role == "police":
        A.poly([P(-1.0, -0.4), P(-0.9, -0.98), P(0.1, -1.18), P(0.9, -0.95), P(1.0, -0.42)], BLACK, smooth=True)
        A.poly([P(-1.0, -0.56), P(1.0, -0.56), P(1.0, -0.42), P(-1.0, -0.42)], H("#e9e9e9"))
        A.poly([P(0.6, -0.44), P(1.35, -0.38), P(1.3, -0.26), P(0.6, -0.3)], BLACK, smooth=True)
    elif role in ("builder", "firefighter"):
        col = H("#ffd23f") if role == "builder" else H("#d62f2f")
        A.poly([P(-0.98, -0.36), P(-0.88, -0.98), P(0.1, -1.22), P(0.9, -0.96), P(1.0, -0.36)], col, smooth=True)
        A.poly([P(-1.2 if role == "firefighter" else -1.05, -0.42), P(1.25, -0.42), P(1.25, -0.28), P(-1.25 if role == "firefighter" else -1.05, -0.28)], dark(col, 0.85), smooth=True)
    elif role == "chef":
        A.poly([P(-0.8, -0.5), P(0.8, -0.5), P(0.8, -0.86), P(-0.8, -0.86)], WHITE)
        for dx in (-0.45, 0.2):
            A.ell(hx + hr * dx, hy - hr * 1.12, hr * 0.48, hr * 0.38, WHITE)
    elif role == "delivery":
        A.poly([P(-0.98, -0.4), P(-0.9, -0.96), P(0.1, -1.16), P(0.9, -0.96), P(0.98, -0.4)], H("#8a5a2b"), smooth=True)
        A.poly([P(0.6, -0.44), P(1.45, -0.4), P(1.4, -0.26), P(0.6, -0.3)], dark(H("#8a5a2b"), 0.8), smooth=True)
    elif role == "scientist":
        A.poly([P(-1.0, -0.62), P(1.0, -0.62), P(1.0, -0.48), P(-1.0, -0.48)], H("#22232b"))
        A.ell(hx + hr * 0.6, hy - hr * 0.56, hr * 0.26, hr * 0.17, H("#bfe6ff"))

# ---------- random casual generator ----------
SKINS = ["#f8d2b0", "#f2c6a0", "#e9b48c", "#d9a27a", "#c98d62", "#a86f4a", "#8d5a3b", "#6e4229"]
HAIRS = ["#1b1210", "#2a1d16", "#3b2416", "#5a3420", "#7a4a24", "#a0612e", "#c27a2c", "#e0a03a", "#c0471c", "#d9d9de"]
TOPS = ["#e85d8a", "#2b7bd6", "#3fa7ff", "#2fbf71", "#ffb020", "#ff7a1a", "#e23b3b", "#7b5cff", "#b46cf5", "#2bb5a5", "#ffd23f", "#3f8f5a", "#8a5a2b", "#f4f4f2", "#22232b"]
PANTS = ["#2e3a66", "#3a4150", "#222639", "#3d3d4f", "#4a6cf0", "#34503c", "#6b5a44", "#262b38"]
SHOES = ["#f2f2f2", "#22232b", "#ff3b5c", "#3a86ff", "#6b4a2e", "#ffd23f", "#2fbf71"]

def random_casual(body, seed=None, base=None):
    """A random everyday look for 'kid', 'woman' or 'man'. Same seed = same person (so a character stays consistent in a video)."""
    rnd = random.Random(seed)
    d = dict(base or {})
    d.update(skin=H(rnd.choice(SKINS)), hair=H(rnd.choice(HAIRS[:-1])), top=H(rnd.choice(TOPS)), top2=H(rnd.choice(["#ffffff", "#f4ead8", "#ffd23f", "#22232b"])),
             pants=H(rnd.choice(PANTS)), shoe=H(rnd.choice(SHOES)), sole=H(rnd.choice(["#ffffff", "#2a2a30"])))
    if body == "man":
        d.update(hstyle=rnd.choice(["short", "short", "bald", "slick", "curly", "buzz", "manbun"]), moutfit=rnd.choice(["jumper", "tee", "hoodie", "jacket", "shirt"]),
                 beard=rnd.choice([None, None, "stubble", "full", "tache"]), glasses=rnd.random() < 0.25)
        d["stubble"] = d["beard"] == "stubble"
        if d["beard"] == "stubble": d["beard"] = None
    elif body == "woman":
        d.update(whair=rnd.choice(["shoulder", "long", "curly", "ponytail", "bun", "pixie"]), woutfit=rnd.choice(["jumper", "tee", "jacket", "dress"]),
                 necklace=rnd.random() < 0.5, glasses=rnd.random() < 0.2)
    else:
        d.update(hstyle=rnd.choice(["messy", "curly", "long", "buzz", "spiky", "bun"]), outfit=rnd.choice(["hoodie", "tee", "jacket"]),
                 logo=rnd.choice([None, "#ffd23f", "#ffffff", "#ff4d6d"]))
    return d

if __name__ == "__main__":
    from man import man, MAN
    from woman import mom, MOM
    from styles import kid, STYLES
    from young import young_kid, YOUNG
    groups = [list(ROLES)[:8], list(ROLES)[8:]]
    for gi, roles in enumerate(groups):
        n = len(roles)
        out = cairo.ImageSurface(cairo.FORMAT_RGB24, n * 250, 2 * 520); c = cairo.Context(out); c.set_source_rgb(*H("#7fd3ff")); c.paint()
        for i, role in enumerate(roles):
            for r, (fn, base, body) in enumerate(((man, MAN, "man"), (mom, MOM, "woman"))):
                st = dress_as(random_casual(body, seed=i * 7 + r + gi * 50, base=base), role, body)
                one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 1000); oc = cairo.Context(one); fn(oc, st, "idle")
                c.save(); c.translate(i * 250 + 125 - 300 * 0.48, r * 520 + 10); c.scale(0.48, 0.48); c.set_source_surface(one, 0, 0); c.paint(); c.restore()
            c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(24)
            e = c.text_extents(role.title()); c.move_to(i * 250 + 125 - e[2] / 2, 1030); c.show_text(role.title())
        out.write_to_png(f"/home/claude/Uniforms {gi + 1}.png")
    # school uniform on older + younger kids
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * 260, 640); c = cairo.Context(out); c.set_source_rgb(*H("#7fd3ff")); c.paint()
    for i in range(4):
        young = i >= 2
        base = dict(STYLES["A  Bold cartoon"]); base.update(YOUNG if young else {})
        st = dress_as(random_casual("kid", seed=300 + i, base=base), "school uniform", "kid")
        if young:
            c.save(); c.translate(i * 260 + 130, 600); c.scale(0.66, 0.66); c.translate(-300, -850); young_kid(c, st, "idle", (300, 850)); c.restore()
        else:
            c.save(); c.translate(i * 260 + 130 - 300 * 0.66, 600 - 850 * 0.66); c.scale(0.66, 0.66); kid(c, st, "idle"); c.restore()
    out.write_to_png("/home/claude/School Uniform.png")
