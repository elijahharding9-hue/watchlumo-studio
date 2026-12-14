"""Sheet of everyone from the front and the back."""
import sys; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from styles import kid, hexc, STYLES
from man import man
from woman import mom
from young import young_kid
from lineup import KIDS
from women_lineup import WOMEN
from men_lineup import MEN
from old_lineup import GRAN, GRAMP
from young import KIDS as YK
from wardrobe import dress_as, random_casual
from man import MAN
from woman import MOM

def row(items, path, cw=230, h=560):
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, cw * len(items) * 2, h); c = cairo.Context(out); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, (fn, st, sc) in enumerate(items):
        for j, view in enumerate(("front", "back")):
            x = (i * 2 + j) * cw + cw / 2
            c.save(); c.translate(x, h - 20); c.scale(sc, sc)
            if fn is young_kid:
                c.translate(-300, -850); young_kid(c, st, "idle", (300, 850)) if view == "front" else _young_back(c, st)
            else:
                c.translate(-300, -(960 if fn in (man, mom) else 850)); fn(c, st, "idle", view)
            c.restore()
    out.write_to_png(path)

def _young_back(c, st):
    from young import SCALE
    c.save(); c.translate(300, 850); c.scale(SCALE, SCALE); c.translate(-300, -850); kid(c, st, "idle", "back"); c.restore()

if __name__ == "__main__":
    S = 0.5
    row([(kid, s, S * 0.95) for _, s in KIDS[:4]] + [(young_kid, s, S * 0.95) for _, s in YK[:2]], "/tmp/b1.png")
    row([(mom, s, S) for _, s in WOMEN[:6]], "/tmp/b2.png")
    row([(man, s, S) for _, s in MEN[:6]], "/tmp/b3.png")
    jobs = [("police", "man"), ("paramedic", "woman"), ("builder", "man"), ("firefighter", "woman"), ("chef", "man"), ("doctor", "woman")]
    row([(man if b == "man" else mom, dress_as(random_casual(b, seed=40 + i, base=MAN if b == "man" else MOM), r, b), S) for i, (r, b) in enumerate(jobs)], "/tmp/b4.png")
    row([(mom, GRAN, S), (man, GRAMP, S)], "/tmp/b5.png")
