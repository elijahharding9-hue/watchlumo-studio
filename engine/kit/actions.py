"""Action poses. Each arm: (shoulder angle, forearm angle, in_front_of_body, prop). Angles from straight down, + = out/up."""
import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import kid, STYLES, hexc

POSES = {
    "Wave":            (dict(R=(120, 165, False)), "happy", {}),
    "Point":           (dict(R=(88, 90, False)), "idle", {}),
    "Hands on hips":   (dict(L=(42, -55, False), R=(42, -55, False)), "idle", {}),
    "Arms crossed":    (dict(L=(0, -104, True), R=(2, -108, True)), "sad", {}),
    "Shrug":           (dict(L=(30, 128, False), R=(30, 128, False)), "unsure", {}),
    "Phone call":      (dict(R=(100, -137, False, "phone_ear")), "idle", {"look": (-6, 0)}),
    "Texting":         (dict(L=(35, -83, True), R=(35, -83, True, "phone_text")), "idle", {"look": (0, 8)}),
    "Hands up":        (dict(L=(130, 175, False), R=(130, 175, False)), "shocked", {}),
    "Cheer":           (dict(L=(150, 165, False), R=(150, 165, False)), "happy", {}),
}

if __name__ == "__main__":
    st0 = STYLES["A  Bold cartoon"]
    names = list(POSES)
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, len(names) * 360, 860); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, n in enumerate(names):
        pose, exp, extra = POSES[n]; st = dict(st0); st.update(extra)
        c.save(); c.translate(i * 360 + 180, 790); c.scale(0.72, 0.72); c.translate(-300, -850); kid(c, st, exp, "front", pose); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(26)
        e = c.text_extents(n); c.move_to(i * 360 + 180 - e[2] / 2, 840); c.show_text(n)
    out.write_to_png("/home/claude/Actions 1.png")
