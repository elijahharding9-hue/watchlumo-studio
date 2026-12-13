"""Contact sheet / video of every look walking or running, using side.py."""
import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo, subprocess
from side import draw
from styles import hexc

def sheet(cast, mode, path, cols=None, t=2.0, cw=360, h=900, scale=0.62, ground=1250):
    n = len(cast); out = cairo.ImageSurface(cairo.FORMAT_RGB24, n * cw, h); c = cairo.Context(out)
    c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, (lab, body, st) in enumerate(cast):
        c.save(); c.translate(i * cw + cw * 0.42, h - 70); c.scale(scale, scale); c.translate(0, -ground)
        draw(c, body, st, 0, t + i * 0.13, mode); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(22)
        e = c.text_extents(lab); c.move_to(i * cw + cw / 2 - e[2] / 2, h - 22); c.show_text(lab)
    out.write_to_png(path)

def video(cast, mode, path, dur=4.0, fps=30, cw=360, h=900, scale=0.62, ground=1250):
    W = len(cast) * cw; W += W % 2
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{h}", "-r", str(fps), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(int(dur * fps)):
        t = f / fps
        out = cairo.ImageSurface(cairo.FORMAT_RGB24, W, h); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
        c.set_source_rgb(*hexc("#c9c3b8")); c.rectangle(0, h - 70 - 30, W, 30); c.fill()
        for i, (lab, body, st) in enumerate(cast):
            c.save(); c.translate(i * cw + cw * 0.42, h - 70); c.scale(scale, scale); c.translate(0, -ground)
            draw(c, body, st, 0, t + i * 0.13, mode); c.restore()
            c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(22)
            e = c.text_extents(lab); c.move_to(i * cw + cw / 2 - e[2] / 2, h - 22); c.show_text(lab)
        out.flush(); p.stdin.write(bytes(out.get_data()))
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    from lineup import KIDS
    cast = [(lab, "kid", st) for lab, st in KIDS]
    sheet(cast, "walk", "/tmp/kids_walk.png")
    sheet(cast, "run", "/tmp/kids_run.png")
