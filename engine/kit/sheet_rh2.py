"""Character test sheet for rh2: his hero crop next to ours in several poses on a plain background."""
import sys, math
import numpy as np, cv2
import cairocffi as cairo
from rh2 import person2

W, H = 2800, 1000
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
c.set_source_rgb(.93, .9, .84); c.paint()
c.set_source_rgb(.82, .78, .72); c.rectangle(0, 820, W, 180); c.fill()
t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
S = 1.55
cast = [
    (640, dict(top="#2f6fe8", walk=.9, arms="carry", mouth="smile", strings="#62d6ea", bph=2.0)),
    (990, dict(top="#6b4a32", hair="cap", backpack="#4fb0a5", arms="watch", turn=.35, look=(.2, .2), mouth="flat", outfit="sweater", pants="#b39a6a", stripe="#8a8aa0")),
    (1360, dict(top="#f08a2c", hair="spiky", strings="#7fe3f0", arms="shrug", mouth="talk", amt=.7, brow="worry")),
    (1730, dict(top="#7fae8f", hair="swoop", back=True, backpack="#3b3b4f")),
    (2080, dict(top="#e87ca0", hair="bob", walk=.9, turn=.5, look=(.3, 0), outfit="sweater", pants="#2a2a3a")),
    (2440, dict(top="#3b6fd1", hair="beanie", cap_col="#e85a5a", arms="phone", look=(.25, .3), mouth="flat")),
]
for (x, o) in cast:
    person2(c, x, 900, S, t, o)
buf = np.ascontiguousarray(np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, :3])
ref = cv2.imread("/tmp/cmpref/rf_3.png")[120:576, 220:480]
ref = cv2.resize(ref, (int(260 * 1000 / 456 * .98), 980))
buf[10:10 + ref.shape[0], 10:10 + ref.shape[1]] = ref
cv2.putText(buf, "HIS", (20, 60), cv2.FONT_HERSHEY_DUPLEX, 1.6, (255, 255, 255), 3)
cv2.imwrite("/tmp/sheet_rh2.png", buf)
print("ok")
