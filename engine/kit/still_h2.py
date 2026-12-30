"""One still in the new style (rh2 cast + dense hallway2), side by side with the reference shot."""
import sys, os, math
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nolie15b as N
import nolie_full as F0
from rh2 import person2
from rhstyle import PW, PH, W, H, PY, furniture

HERO = dict(top="#f08a2c", hair="spiky", strings="#7fe3f0", bph=2.0)


def actor2(pl, x, y, o, h=1.62, blur=False):
    px, py, d = pl.proj(x, y, 0.0); _, ty, _ = pl.proj(x, y, h); sc = (py - ty) / 420.0
    oo = dict(o); oo.setdefault("light", pl.light)
    return dict(d=d, blur=blur, draw=lambda c, tt: person2(c, px, py, sc, tt, oo))


def still(t=1.0):
    pl = F0.NPlate("hallway2", tint=(.95, .98, 1.02), light=.9)
    cast = [actor2(pl, .05, 1.85, dict(HERO, walk=.9, mouth="smile", look=(0, 0), turn=.05, arms="carry")),
            actor2(pl, -1.15, 1.95, dict(top="#6b4a32", hair="cap", backpack="#4fb0a5", outfit="sweater", pants="#b39a6a", stripe="#8a8aa0", arms="watch", turn=.35, look=(.2, .2), mouth="flat")),
            actor2(pl, -.55, 3.1, dict(top="#7fae8f", hair="swoop", back=True, backpack="#3b3b4f"), h=1.66),
            actor2(pl, 1.15, 4.2, dict(top="#e87ca0", hair="bob", backpack="#7a8fe0", outfit="sweater", pants="#2a2a3a", turn=-.3, look=(-.2, 0), mouth="smile"), h=1.55),
            actor2(pl, 1.55, 5.0, dict(top="#d9a07a", hair="curly", turn=-.5, look=(-.25, 0), mouth="talk", amt=.6), h=1.6),
            actor2(pl, -1.35, 5.6, dict(top="#3b6fd1", hair="beanie", cap_col="#e85a5a", arms="book", look=(.2, 0)), h=1.64),
            actor2(pl, -.85, 6.4, dict(top="#a7d3b0", hair="tuft", backpack="#e85a5a", turn=.4, look=(.3, 0), mouth="talk", amt=.5), h=1.5),
            actor2(pl, .55, 7.4, dict(top="#9fb8d8", hair="bun", back=True, backpack="#e8b33a", walk=.8), h=1.58),
            actor2(pl, 1.35, 8.6, dict(top="#b5452f", hair="swoop", outfit="jacket", turn=-.4, walk=.8), h=1.68),
            actor2(pl, -1.2, 9.5, dict(top="#5aa04a", hair="bob", backpack="#e85a5a", walk=.8, turn=.4), h=1.56),
            actor2(pl, .1, 10.8, dict(top="#e8b33a", hair="cap", cap_col="#3b6fd1", back=True), h=1.6),
            actor2(pl, 1.3, 12.0, dict(top="#c9a3cf", hair="tuft", back=True), h=1.5),
            actor2(pl, -1.3, 13.2, dict(top="#4fb0a5", hair="curly", turn=.4, walk=.8), h=1.6)]
    return N.comp(pl, t, (790, 720, 1.08), cast)


if __name__ == "__main__":
    pan = still(float(sys.argv[1]) if len(sys.argv) > 1 else 1.0)
    pan = N.panel_fx_fast(np.ascontiguousarray(pan), .08, .25)
    pan = cv2.convertScaleAbs(pan, alpha=1.06, beta=-6)
    cv2.imwrite("/tmp/still_h2.png", pan)
    ref = cv2.imread("/tmp/cmpref/rf_3.png"); ref = cv2.resize(ref, (1080, 864))
    ours = cv2.resize(pan, (1080, 860)); ours = np.vstack([ours, np.zeros((4, 1080, 3), np.uint8)])
    def lab(im, txt):
        bar = np.zeros((60, im.shape[1], 3), np.uint8); cv2.putText(bar, txt, (14, 44), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2); return np.vstack([bar, im])
    cv2.imwrite("/home/claude/nolie/New style still - his vs ours.png", np.hstack([lab(ref, "HIS"), np.zeros((924, 16, 3), np.uint8), lab(ours, "OURS (NEW)")]))
    print("ok")
