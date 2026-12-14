"""Step 4: final polish for every frame (all OpenCV on uint8, fast).
- characters drawn on their own layer get a soft drop shadow + a thin warm rim light, so they pop off the set
- ambient occlusion where walls meet the floor
- colour grade: gentle S-curve contrast, a bit more saturation, slightly warm highlights / cool shadows
- soft bloom on bright things (lamps, sun, screens)"""
import numpy as np, cv2, cairocffi as cairo

W, H = 1080, 1920

def _lut():
    x = np.arange(256, dtype=np.float32) / 255.0
    s = x + 0.10 * np.sin(2 * np.pi * x) * (-0.5)          # gentle S-curve
    s = np.clip(0.5 + (s - 0.5) * 1.06, 0, 1)
    b = np.clip(s * 0.985 + 0.012 * (1 - x), 0, 1)           # cool shadows
    r = np.clip(s * 1.0 + 0.018 * x, 0, 1)                    # warm highlights
    return [np.uint8(v * 255) for v in (b, s, r)]
_B, _G, _R = _lut()

def grade(img, sat=1.12):
    bgr = img[:, :, :3]
    b, g, r = cv2.split(bgr)
    bgr = cv2.merge((cv2.LUT(b, _B), cv2.LUT(g, _G), cv2.LUT(r, _R)))
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = cv2.convertScaleAbs(hsv[:, :, 1], alpha=sat)
    bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    out = img.copy(); out[:, :, :3] = bgr; return out

def bloom(img, thresh=225, amount=0.22):
    small = cv2.resize(img[:, :, :3], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    lum = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    mask = cv2.threshold(lum, thresh, 255, cv2.THRESH_TOZERO)[1]
    glow = cv2.bitwise_and(small, small, mask=mask)
    glow = cv2.GaussianBlur(glow, (0, 0), 9)
    glow = cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR)
    out = img.copy(); out[:, :, :3] = cv2.addWeighted(img[:, :, :3], 1.0, glow, amount, 0); return out

def floor_ao(c, gy, depth=90, a=0.18):
    """Darken where the wall meets the floor (draw on the set before characters)."""
    g = cairo.LinearGradient(0, gy - depth, 0, gy + depth * 0.6)
    g.add_color_stop_rgba(0, 0.05, 0.04, 0.12, 0); g.add_color_stop_rgba(0.62, 0.05, 0.04, 0.12, a); g.add_color_stop_rgba(1, 0.05, 0.04, 0.12, 0)
    c.rectangle(0, gy - depth, W, depth * 1.6); c.set_source(g); c.fill()

def new_layer():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def composite_chars(base_bgra, layer_surf, shadow_dx=10, shadow_dy=16, shadow_a=0.28, rim=(255, 236, 200), rim_a=0.35):
    """Composite a characters layer onto the frame with a soft drop shadow and a thin rim light."""
    layer_surf.flush()
    lay = np.ndarray((H, W, 4), np.uint8, buffer=layer_surf.get_data())
    alpha = lay[:, :, 3]
    if not alpha.any(): return base_bgra
    # soft shadow (quarter-res blur)
    sa = cv2.resize(alpha, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    sa = cv2.GaussianBlur(sa, (0, 0), 3)
    sa = cv2.resize(sa, (W, H), interpolation=cv2.INTER_LINEAR)
    M = np.float32([[1, 0, shadow_dx], [0, 1, shadow_dy]]); sa = cv2.warpAffine(sa, M, (W, H))
    k = (sa.astype(np.float32) * (shadow_a / 255.0))[:, :, None]
    out = base_bgra.copy()
    out[:, :, :3] = (out[:, :, :3].astype(np.float32) * (1 - k)).astype(np.uint8)
    # premultiplied "over"
    a = alpha.astype(np.float32)[:, :, None] / 255.0
    out[:, :, :3] = (lay[:, :, :3].astype(np.float32) + out[:, :, :3].astype(np.float32) * (1 - a)).astype(np.uint8)
    # rim light on the upper-left edges
    edge = cv2.subtract(alpha, cv2.warpAffine(alpha, np.float32([[1, 0, -5], [0, 1, -6]]), (W, H)))
    edge = cv2.GaussianBlur(edge, (0, 0), 1.2).astype(np.float32)[:, :, None] * (rim_a / 255.0)
    rimc = np.array(rim[::-1], np.float32)[None, None, :]
    out[:, :, :3] = np.clip(out[:, :, :3].astype(np.float32) * (1 - edge) + rimc * edge, 0, 255).astype(np.uint8)
    return out

def finish(img):
    return grade(bloom(img))
