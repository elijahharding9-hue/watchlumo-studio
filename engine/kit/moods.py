"""Step 5: lighting moods, applied on top of any finished frame (uint8 BGRA from cairo).
mood(img, kind, lights) -> new img. `lights` = [(x, y, radius)] for lamps/windows/screens that should glow in the dark."""
import sys; sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2

TINT = {   # (B, G, R) multipliers, brightness, saturation, vignette strength
    "day":    ((1.00, 1.00, 1.00), 1.00, 1.00, 0.00),
    "sunset": ((0.78, 0.90, 1.10), 0.96, 1.05, 0.25),
    "night":  ((1.05, 0.72, 0.55), 0.48, 0.70, 0.45),
    "cosy":   ((0.80, 0.94, 1.08), 0.90, 1.00, 0.35),
    "scary":  ((0.92, 0.95, 0.70), 0.42, 0.35, 0.75),
}

def mood(img, kind="day", lights=()):
    if kind == "day":
        return img
    tint, bright, sat, vig = TINT[kind]
    h, w = img.shape[:2]
    bgr = img[:, :, :3].copy()
    if sat != 1.0:
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
        hsv[:, :, 1] = cv2.convertScaleAbs(hsv[:, :, 1], alpha=sat)
        bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    out = cv2.merge([cv2.convertScaleAbs(ch, alpha=t * bright) for ch, t in zip(cv2.split(bgr), tint)])
    if kind == "scary":   # sickly green-teal cast
        out = cv2.addWeighted(out, 0.85, np.full_like(out, (60, 70, 20)), 0.15, 0)
    if vig:
        small = np.zeros((h // 4, w // 4), np.uint8)
        cv2.ellipse(small, (w // 8, h // 8), (int(w / 8 * 1.1), int(h / 8 * 1.0)), 0, 0, 360, 255, -1)
        small = cv2.GaussianBlur(small, (0, 0), w / 20)
        m = cv2.resize(small, (w, h)).astype(np.float32) / 255
        m = 1 - vig * (1 - m)
        out = (out.astype(np.float32) * m[:, :, None]).astype(np.uint8)
    if lights and kind in ("night", "cosy", "scary", "sunset"):   # glowing sources keep their light and spill warm light around
        glow = np.zeros((h // 4, w // 4), np.uint8)
        for (x, y, r) in lights:
            cv2.circle(glow, (int(x / 4), int(y / 4)), int(r / 4), 255, -1)
        glow = cv2.GaussianBlur(glow, (0, 0), max(4, w / 60))
        g = cv2.resize(glow, (w, h)).astype(np.float32) / 255
        warm = np.full_like(out, (150, 215, 255)) if kind != "scary" else np.full_like(out, (170, 230, 200))
        lit = cv2.addWeighted(bgr, 0.75, warm, 0.25, 0)
        out = (out.astype(np.float32) * (1 - g[:, :, None] * 0.85) + lit.astype(np.float32) * g[:, :, None] * 0.85).astype(np.uint8)
    res = img.copy(); res[:, :, :3] = out
    return res

if __name__ == "__main__":
    import cairocffi as cairo
    from pieces import wall, floor, window, sofa, floor_lamp, tv, plant, picture, drawers, wall_clock
    W, Hh = 720, 520
    def living_room(time):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, Hh); c = cairo.Context(s)
        wall(c, 0, 0, W, Hh - 90, "stripes", "#f3e3c8", "#ead6b4"); floor(c, 0, Hh - 90, W, Hh, "wood")
        window(c, 150, 170, 0.6, time, "#e85d8a"); picture(c, 560, 150, 0.6, "family"); wall_clock(c, 380, 90, 0.6, 9, 0)
        tv(c, 560, Hh - 70, 0.42, "on" if time != "day" else "off", wall_mount=True); drawers(c, 560, Hh - 70, 0.6, n=2, w=380, h=120)
        sofa(c, 260, Hh - 60, 0.55); floor_lamp(c, 60, Hh - 60, 0.55, on=time != "day"); plant(c, 690, Hh - 60, 0.5)
        s.flush(); return np.ndarray((Hh, W, 4), np.uint8, buffer=s.get_data()).copy()
    lights = [(60, Hh - 60 - 0.55 * 400, 110), (150, 170, 90), (560, Hh - 70 - 0.42 * 400, 80)]
    panels = []
    for kind, time in (("day", "day"), ("sunset", "sunset"), ("night", "night"), ("cosy", "night"), ("scary", "night")):
        img = mood(living_room(time), kind, lights if kind != "day" else ())
        lab = np.full((54, W, 3), 255, np.uint8)
        cv2.putText(lab, kind.upper(), (W // 2 - 60, 38), cv2.FONT_HERSHEY_DUPLEX, 1.1, (40, 30, 30), 2, cv2.LINE_AA)
        panels.append(np.vstack([lab, img[:, :, :3]]))
    top = np.hstack(panels[:3]); bot = np.hstack(panels[3:] + [np.full_like(panels[0], 255)])
    cv2.imwrite("/home/claude/Set Pieces 5 - Lighting Moods.png", np.vstack([top, bot]))
