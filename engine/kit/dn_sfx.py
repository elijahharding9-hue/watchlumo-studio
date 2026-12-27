"""Sound design for the 66 million years ago Short (dino.py). No music. python3 dn_sfx.py -> /tmp/dn_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.0, "ambience - woods near suburbs", .09, 0, 18.6); ev(0.02, "woosh 14", .14); ev(0.1, "punch soft thud 1", .2); ev(0.4, "tube expanding 2", .1)
ev(4.1, "sheets rustling", .2); ev(5.75, "woosh 12", .12); ev(6.0, "distand bird", .1, 0, 4.0)
for i in range(4): ev(8.3 + .7 * i, "tube expanding 2", .16)
ev(10.4, "woosh 22", .22); ev(10.6, "punch soft thud 2", .4); ev(11.0, "plastic grinding 2", .14)
for i, tt in enumerate((11.3, 12.4)): ev(tt, "punch soft thud %d" % (1 + i), .3)
ev(13.75, "woosh 23", .2); ev(14.2, "ambience - air conditioner", .06, 0, 2.6); ev(14.5, "ding 1", .12); ev(16.8, "woosh 24", .2)
for i in range(4): ev(16.95 + .4 * i, "tube expanding 2", .14)
ev(18.65, "woosh 13", .14); ev(18.8, "swoosh 1", .16); ev(19.5, "beep 2", .12); ev(19.9, "beep 3", .12)
ev(20.3, "swoosh 1", .14)
for i in range(6): ev(20.5 + .12 * i, "clicky button %d" % (1 + i % 3), .1)
ev(22.9, "ding 2", .14); ev(24.6, "woosh 16", .18); ev(25.8, "ding 1", .12); ev(27.1, "woosh 15", .16); ev(27.4, "glass ding 2", .1)
ev(28.55, "woosh 21", .2); ev(28.7, "ambience - woods near suburbs", .07, 0, 4.6); ev(29.3, "tube expanding 2", .18); ev(29.4, "orange hit soft 10", .2)
ev(31.3, "woosh 12", .14); ev(33.4, "clothes ruffle 1", .16); ev(33.6, "balloon bounce 1", .1); ev(33.9, "balloon bounce 2", .1); ev(34.2, "balloon bounce 3", .1)
ev(35.3, "balloon bounce 2", .14); ev(35.95, "sheets rustling", .2); ev(36.0, "ambience - woods near suburbs", .05, 0, 3.0); ev(38.5, "woosh 13", .12)
if __name__ == "__main__":
    hyb.mix_sfx(E, 39.1, "/tmp/dn_fx.wav"); print("fx ok", len(E))
