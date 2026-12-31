"""New-look compositor (matches the reference's finish): plate + cast with a warm sunlight rim on the window side, slightly
softened linework, depth of field by distance, bloom on the windows/lights, warm grade and a soft vignette."""
import math
import numpy as np, cv2
import cairocffi as cairo
import nolie15b as N
from rhstyle import PW, PH


def _shift(a, dx):
    out = np.zeros_like(a)
    if dx > 0: out[:, :-dx] = a[:, dx:]
    elif dx < 0: out[:, -dx:] = a[:, :dx]
    else: out[:] = a
    return out


def comp3(pl, t, cam, actors, focus=3.0, dof=2.4, rim=(1.0, .86, .62), rim_side=1, rim_k=.6, soft=.6, bloom=.3, warm=(1.03, 1.0, .95),
          ov=None, drift=3.0):
    """rim: RGB colour of the sunlight rim; rim_side: +1 = light from screen right; focus: depth (m) that stays sharp"""
    cx, cy, z = cam[:3]; rot = cam[3] if len(cam) > 3 else 0.0
    dx, dy = N.drift(t, drift); A, k = N.cam_m(pl, cx + dx, cy + dy, z, rot)
    bg = cv2.warpAffine(pl.bg, A, (PW, PH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    zz = cv2.warpAffine(pl.z, A, (PW, PH), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    if dof > 0:                                                                # set softens with distance beyond the focus
        b1 = cv2.GaussianBlur(bg, (0, 0), dof * .5); b2 = cv2.GaussianBlur(bg, (0, 0), dof)
        w = np.clip((zz - focus) / (focus * 2.5), 0, 1)[..., None]
        bg = np.where(w < .5, bg * (1 - w * 2) + b1 * (w * 2), b1 * (2 - w * 2) + b2 * (w * 2 - 1))
    img = bg
    rimc = np.array(rim[::-1], np.float32)                                     # BGR
    warmc = np.array(warm[::-1], np.float32)
    for a in sorted(actors, key=lambda a: -a["d"]):
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); c = cairo.Context(S)
        if not a.get("screen"):
            c.translate(PW / 2, PH / 2); c.rotate(rot); c.scale(k, k); c.translate(-(cx + dx), -(cy + dy))
        if a.get("reflect"):                                                   # mirror image on the glossy floor
            fx_, fy_ = a["reflect"]; c.save(); c.push_group(); c.translate(0, 2 * fy_); c.scale(1, -1); a["draw"](c, t); c.pop_group_to_source()
            c.paint_with_alpha(a.get("ralpha", .16)); c.restore()
        a["draw"](c, t)
        L = np.ndarray((PH, PW, 4), np.uint8, S.get_data()).astype(np.float32) / 255
        al = L[..., 3]
        ys = np.where(al.max(axis=1) > .5)[0]
        if len(ys) == 0: continue
        hpx = ys[-1] - ys[0]
        if a.get("rim", True) and hpx > 30 and not a.get("screen"):                                    # sunlight catching the window-side edge
            n = max(2, int(hpx * .012))
            edge = np.clip(al - _shift(al, rim_side * n), 0, 1)
            edge = cv2.GaussianBlur(edge, (0, 0), max(1.0, n * .5)) * al
            L[..., :3] = L[..., :3] + edge[..., None] * rimc * rim_k * (1 - L[..., :3] * .5)
        L[..., :3] *= warmc * pl.tint
        m = cv2.GaussianBlur((zz > a.get("mask_d", a["d"]) - .45).astype(np.float32), (0, 0), 1.2)[..., None]
        L *= m
        sg = soft * max(.5, min(1.4, hpx / 500))
        if dof > 0 and a["d"] > focus:                                         # far kids go soft with the set
            sg = max(sg, dof * min(1, (a["d"] - focus) / (focus * 2.5)))
        if a.get("blur"): sg = max(sg, dof)
        if sg > .3: L = cv2.GaussianBlur(L, (0, 0), sg)
        if a.get("mblur"):                                                     # horizontal motion blur for fast passes
            n = int(a["mblur"]) | 1; ker = np.ones((1, n), np.float32) / n; L = cv2.filter2D(L, -1, ker)
        img = L[..., :3] * 255 + img * (1 - L[..., 3:4])
    if ov is not None:
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); c = cairo.Context(S); ov(c, t)
        O = np.ndarray((PH, PW, 4), np.uint8, S.get_data()).astype(np.float32) / 255
        img = O[..., :3] * 255 + img * (1 - O[..., 3:4])
    img = img.clip(0, 255)
    if bloom > 0:                                                              # soft glow off the bright windows and lights
        small = cv2.resize(img, (PW // 4, PH // 4), interpolation=cv2.INTER_AREA)
        lum = small.max(axis=2, keepdims=True); br = small * np.clip((lum - 205) / 50, 0, 1)
        g = cv2.GaussianBlur(br, (0, 0), 10) + cv2.GaussianBlur(br, (0, 0), 28) * .6
        img = img + cv2.resize(g, (PW, PH)) * bloom
    return img.clip(0, 255).astype(np.uint8)


_V = {}
def finish(img, vig=.22, lift=6, sat=1.04, gain=1.0, warm=(1.0, 1.0, 1.0)):
    """light filmic finish: exposure + warm balance, lifted blacks, a touch of saturation, soft vignette"""
    if gain != 1.0 or warm != (1.0, 1.0, 1.0):
        f0 = img.astype(np.float32) * gain * np.array(warm[::-1], np.float32)
        f0 = np.where(f0 > 215, 215 + (f0 - 215) * .45, f0)                      # soft shoulder so whites don't clip hard
        img = f0.clip(0, 255).astype(np.uint8)
    if vig not in _V:
        yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(np.float32)
        h, w = img.shape[:2]
        _V[vig] = np.clip(1 - vig * (((xx - w / 2) / (w / 2)) ** 2 * .55 + ((yy - h / 2) / (h / 2)) ** 2 * .45), 0, 1)[..., None]
    f = img.astype(np.float32)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255)
    f = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    f = lift + f * (255 - lift) / 255
    return (f * _V[vig]).clip(0, 255).astype(np.uint8)


class SeqPlate:
    """one frame of a rendered camera move (sets/<name>/bg_####.png, z_####.png, cams.json), shaped like a Plate"""
    _J = {}

    def __init__(s, name, i, tint=(1.0, 1.0, 1.0), light=.9, root="/home/claude/sets"):
        if name not in SeqPlate._J: SeqPlate._J[name] = __import__("json").load(open(f"{root}/{name}/cams.json"))
        j = SeqPlate._J[name]; s.W, s.H = j["W"], j["H"]; cm = j["cams"][i]
        s.inv = np.array(cm["inv"]); s.f = cm["lens"] / j["sensor"] * s.W
        bg = cv2.imread(f"{root}/{name}/bg_{i:04d}.png"); s.bg = cv2.resize(bg, (s.W, s.H), interpolation=cv2.INTER_CUBIC)
        v = cv2.imread(f"{root}/{name}/z_{i:04d}.png", -1)[:, :, 0].astype(np.float32) / 65535
        d = np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4) * j.get("zmax", 60.0); d[d < 1e-3] = 1e4
        s.z = cv2.resize(d.astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_NEAREST)
        s.tint = np.array(tint, np.float32); s.light = light

    def proj(s, x, y, z=0.0):
        X, Y, Z, _ = s.inv @ np.array([x, y, z, 1.0]); return s.W / 2 + s.f * X / -Z, s.H / 2 - s.f * Y / -Z, -Z
