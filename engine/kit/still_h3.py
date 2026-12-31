"""The hallway shot in the new look: hallway3 set, rh2 cast, look3 finish. Side by side with the reference."""
import sys, os
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nolie_full as F0
from rh2 import person2
from look3 import comp3, finish
from rhstyle import PW, PH

HERO = dict(top="#2f66e6", hair="spiky", strings="#7fe3f0", bph=2.0)


def actor2(pl, x, y, o, h=1.62):
    px, py, d = pl.proj(x, y, 0.0); _, ty, _ = pl.proj(x, y, h); sc = (py - ty) / 420.0
    oo = dict(o); oo.setdefault("light", pl.light)
    return dict(d=d, blur=False, draw=lambda c, tt: person2(c, px, py, sc, tt, oo))


KIDS = [  # a row of kids along the windows (like his), a few by the lockers, more down the far end
    (1.0, 3.5, dict(top="#d9a07a", hair="curly", hair_col="#3a2a22", turn=-.3, look=(-.15, 0), mouth="smile", outfit="sweater", pants="#5a6a8a"), 1.55),
    (1.38, 4.1, dict(top="#c9a3cf", hair="bob", hair_col="#e8c25a", turn=-.4, look=(-.25, 0), mouth="talk", amt=.5, backpack="#e85a5a"), 1.55),
    (1.12, 4.9, dict(top="#7fb0d8", hair="tuft", turn=-.2, pants="#3a4050"), 1.5),
    (1.45, 5.7, dict(top="#e8b33a", hair="buzz", turn=-.1, arms="phone", look=(.1, .3), mouth="flat"), 1.66),
    (1.2, 6.7, dict(top="#a7d3b0", hair="swoop", back=True, backpack="#3b3b4f"), 1.6),
    (1.5, 7.7, dict(top="#e87ca0", hair="bun", turn=-.3, mouth="smile"), 1.52),
    (1.25, 8.9, dict(top="#5aa04a", hair="cap", cap_col="#3b6fd1", turn=-.4), 1.62),
    (1.5, 10.3, dict(top="#d9603a", hair="curly", turn=-.2), 1.58),
    (1.2, 11.8, dict(top="#9fb8d8", hair="bob", back=True), 1.55),
    (-1.3, 3.2, dict(top="#3b6fd1", hair="beanie", cap_col="#e85a5a", arms="carry", book="#3bb07a", turn=.4, look=(.3, 0)), 1.64),
    (-1.15, 5.4, dict(top="#9fb8d8", hair="bob", turn=.3, mouth="talk", amt=.5, outfit="sweater", pants="#2a2a3a"), 1.55),
    (-1.35, 7.4, dict(top="#b5452f", hair="swoop", outfit="jacket", turn=.5), 1.68),
    (-1.1, 9.6, dict(top="#4fb0a5", hair="tuft", backpack="#e8b33a", back=True), 1.5),
    (.1, 12.5, dict(top="#e8b33a", hair="cap", cap_col="#e85a5a", walk=.8), 1.6),
    (-.6, 15.0, dict(top="#7a8fe0", hair="bob", walk=.8, turn=.2), 1.56),
    (.7, 16.5, dict(top="#e87ca0", hair="buzz", back=True), 1.62),
    (-.2, 19.0, dict(top="#5aa04a", hair="spiky", walk=.8), 1.6),
    (.72, 3.9, dict(top="#e07a36", hair="swoop", hair_col="#6b3d24", turn=-.2, mouth="talk", amt=.4, backpack="#3b6fd1"), 1.58),
    (1.62, 4.7, dict(top="#7a8fe0", hair="bun", hair_col="#2a2030", turn=-.5, look=(-.3, 0)), 1.5),
    (.85, 5.5, dict(top="#c9443f", hair="buzz", back=True), 1.62),
    (1.65, 6.2, dict(top="#e8d6b8", hair="curly", hair_col="#d9a53a", turn=-.3, outfit="sweater", pants="#4a3a5a"), 1.56),
    (.9, 7.3, dict(top="#4fb0a5", hair="cap", cap_col="#e8b33a", turn=-.1), 1.6),
]


def still(t=1.0):
    pl = F0.NPlate("hallway3", tint=(1.0, 1.0, 1.0), light=.9)
    cast = [actor2(pl, x, y, o, h) for (x, y, o, h) in KIDS]
    cast += [actor2(pl, -.32, 2.05, dict(top="#7fae8f", hair="swoop", back=True, backpack="#3b3b4f"), 1.64),
             actor2(pl, -.78, .78, dict(top="#6b4a32", hair="cap", backpack="#4fb0a5", outfit="sweater", pants="#b39a6a", stripe="#8a8aa0",
                                          arms="watch", turn=.35, look=(.2, .2), mouth="flat"), 1.6),
             actor2(pl, .32, .72, dict(HERO, walk=.9, mouth="smile", turn=.05, arms="carry"), 1.62)]
    return comp3(pl, t, (pl.W / 2, pl.H / 2 + 20, 1.0), cast, focus=1.6, dof=2.2)


if __name__ == "__main__":
    pan = finish(still(float(sys.argv[1]) if len(sys.argv) > 1 else 1.0), gain=1.1, warm=(1.04, 1.0, .93), sat=1.08)
    cv2.imwrite("/tmp/still_h3.png", pan)
    ref = cv2.imread("/tmp/cmpref/rf_3.png"); ref = cv2.resize(ref, (1080, 864))
    ours = cv2.resize(pan, (1080, 860)); ours = np.vstack([ours, np.zeros((4, 1080, 3), np.uint8)])
    def lab(im, txt):
        bar = np.zeros((60, im.shape[1], 3), np.uint8); cv2.putText(bar, txt, (14, 44), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2); return np.vstack([bar, im])
    cv2.imwrite("/home/claude/nolie/New style still - his vs ours.png", np.hstack([lab(ref, "HIS"), np.zeros((924, 16, 3), np.uint8), lab(ours, "OURS (NEW)")]))
    print("ok")
