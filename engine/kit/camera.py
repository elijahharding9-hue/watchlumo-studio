"""Camera angles for any character drawing: from above (high angle) and from below (low angle).
Works on a rendered RGBA image with a perspective warp, so it applies to every body, view and outfit."""
import numpy as np, cv2

def angle(img, mode, strength=0.42):
    """img: HxWx4 uint8 (transparent background). mode: 'above' | 'below' | 'eye'. Returns warped RGBA, same size."""
    if mode == "eye":
        return img
    h, w = img.shape[:2]
    ys, xs = np.nonzero(img[:, :, 3])
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    cx = (x0 + x1) / 2; bw = (x1 - x0) / 2
    src = np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    if mode == "above":      # head nearer the camera: wide top, narrow feet, body shortened
        top, bot = 1.0 + strength * 0.35, 1.0 - strength
        ny0, ny1 = y0 + (y1 - y0) * 0.02, y0 + (y1 - y0) * (1 - strength * 0.32)
    else:                    # below: feet nearer the camera, head small and far away
        top, bot = 1.0 - strength, 1.0 + strength * 0.35
        ny0, ny1 = y0 + (y1 - y0) * strength * 0.3, y1
    dst = np.float32([[cx - bw * top, ny0], [cx + bw * top, ny0], [cx + bw * bot, ny1], [cx - bw * bot, ny1]])
    M = cv2.getPerspectiveTransform(src, dst)
    return cv2.warpPerspective(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))

def surface_to_np(surf):
    import cairocffi as cairo
    surf.flush(); a = np.ndarray((surf.get_height(), surf.get_width(), 4), np.uint8, buffer=surf.get_data()).copy()
    return a      # BGRA premultiplied

def np_to_surface(a):
    import cairocffi as cairo
    h, w = a.shape[:2]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    np.ndarray((h, w, 4), np.uint8, buffer=s.get_data())[:] = a; s.mark_dirty()
    return s

if __name__ == "__main__":
    import sys; sys.path.insert(0, "/home/claude/kit")
    import cairocffi as cairo
    from styles import kid, STYLES, hexc
    st = STYLES["A  Bold cartoon"]
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1500, 960); c = cairo.Context(out)
    # backgrounds that sell the angle: floor seen from above, sky seen from below
    for i, (mode, bg) in enumerate((("above", "#c9b79a"), ("eye", "#7fd3ff"), ("below", "#9fd8ff"))):
        c.save(); c.rectangle(i * 500, 0, 500, 900); c.clip(); c.set_source_rgb(*hexc(bg)); c.paint()
        if mode == "above":   # floorboards converging
            c.set_source_rgb(*hexc("#b19f82")); c.set_line_width(4)
            for k in range(-6, 8):
                c.move_to(i * 500 + 250 + k * 120, 0); c.line_to(i * 500 + 250 + k * 60, 900); c.stroke()
        if mode == "below":   # sky + a ceiling-ish horizon at the bottom
            c.set_source_rgb(*hexc("#ffffff")); c.arc(i * 500 + 120, 160, 50, 0, 6.3); c.fill(); c.arc(i * 500 + 180, 150, 60, 0, 6.3); c.fill()
        s2 = dict(st); s2["look"] = {"above": (0, -7), "below": (0, 7), "eye": (0, 0)}[mode]   # eyes follow the camera
        one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 900); kid(cairo.Context(one), s2, "idle")
        w = angle(surface_to_np(one), mode)
        c.set_source_surface(np_to_surface(w), i * 500 - 50, -10); c.paint(); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(32)
        lab = {"above": "From above", "eye": "Normal", "below": "From below"}[mode]
        c.set_source_rgb(1, 1, 1); c.rectangle(i * 500, 900, 500, 60); c.fill(); c.set_source_rgb(0.1, 0.1, 0.15)
        e = c.text_extents(lab); c.move_to(i * 500 + 250 - e[2] / 2, 942); c.show_text(lab)
    out.write_to_png("/home/claude/Camera Angles.png")
