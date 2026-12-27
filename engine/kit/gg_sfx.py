"""Sound design for the Googled Short (googled.py). Real recordings, quiet whooshes, no music. python3 gg_sfx.py -> /tmp/gg_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.0, "ambience - air conditioner", .05, 0, 22.6)
ev(0.03, "woosh 14", .13); ev(0.1, "metal cup on metal tray 1", .1); ev(3.0, "clothes ruffle 1", .16)
ev(3.5, "swoosh 1", .17); ev(3.6, "beep 1", .12)
for tt in (4.2, 4.5): ev(tt, "beep 2", .08)
ev(4.6, "mouse click 1", .26); ev(4.65, "swoosh 1", .14); ev(4.9, "oven ding 2", .2)
ev(5.75, "metal sliding 1", .14); ev(5.8, "ding 2", .14); ev(7.65, "el ooh", .1); ev(7.7, "clothes ruffle 2", .15)
for i in range(8): ev(8.75 + .11 * i, "clicky button %d" % (1 + i % 3), .08)
ev(9.75, "tube expanding 2", .2); ev(9.8, "balloon bounce 2", .14); ev(10.95, "el snicker", .1)
for i in range(10): ev(12.9 + .12 * i, "clicky button %d" % (1 + i % 3), .07)
ev(15.9, "clothes ruffle 1", .14); ev(16.6, "plastic grinding 2", .28); ev(16.62, "glass ding 2", .1)
for i in range(10): ev(18.0 + .13 * i, "clicky button %d" % (1 + i % 3), .07)
ev(19.0, "metal sliding 2", .15); ev(19.1, "orange hit soft 10", .14); ev(21.1, "metal cup on metal tray 1", .14)
ev(22.55, "woosh 22", .22); ev(23.0, "distand bird", .06, 0, 2.0); ev(23.0, "ambience - woods near suburbs", .06, 0, 7.6)
for i in range(8): ev(23.4 + .45 * i, "beep %d" % (1 + i % 3), .06)
ev(24.9, "ding 1", .16); ev(27.45, "balloon bounce 1", .12); ev(28.84, "orange hit soft 10", .26)
ev(29.4, "woosh 23", .2); ev(30.7, "woosh 12", .12); ev(31.3, "metal cup on metal tray 1", .1); ev(32.2, "plastic grinding 2", .16)
ev(33.6, "woosh 24", .22); ev(34.25, "clothes ruffle 2", .14); ev(34.72, "balloon bounce 3", .15)
ev(35.3, "swoosh 1", .15)
for i in range(7): ev(35.5 + .085 * i, "clicky button %d" % (1 + i % 3), .08)
for i in range(7): ev(36.55 + .08 * i, "clicky button 1", .06)
ev(37.15, "swoosh 1", .14); ev(37.5, "woosh 13", .12)
if __name__ == "__main__":
    hyb.mix_sfx(E, 38.0, "/tmp/gg_fx.wav"); print("fx ok", len(E))
