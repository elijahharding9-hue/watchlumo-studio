"""Sound design for watercloud.py (no music). python3 wc_sfx.py -> /tmp/wc_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.0, "peri space hum", .1, 0, 6.2); ev(0.0, "woosh 22", .2); ev(0.05, "water moving through 11", .12); ev(1.3, "woosh 12", .1)
ev(1.75, "woosh 16", .14); ev(4.58, "woosh 18", .14); ev(13.0, "woosh 20", .1)
for tt_ in (2.72, 3.05, 3.4): ev(tt_, "clicky button 2", .1)
ev(17.38, "metal clang 1", .07)
for tt_ in (18.35, 18.6, 18.85, 19.05): ev(tt_, "bubbles 2", .08)
ev(3.75, "ding 1", .1); ev(1.9, "metal sliding 1", .06); ev(26.25, "woosh 17", .14); ev(26.5, "tube expanding 2", .05); ev(28.4, "glass ding 2", .1); ev(28.95, "ding 2", .08); ev(5.25, "water moving through 1", .12); ev(5.4, "glass ding 2", .1)
ev(6.05, "woosh 23", .18); ev(6.3, "water sounds 1", .1); ev(6.4, "peri waves", .1, 0, 1.1)
ev(7.42, "woosh 13", .14); ev(7.6, "distand bird", .08, 0, .9); ev(8.38, "woosh 15", .14)
ev(9.3, "water sounds 13", .08); ev(9.95, "water sounds 12", .12); ev(9.98, "woosh 21", .16)
for i in range(14): ev(10.15 + .16 * i, "bubbles %d" % (1 + i % 4), .05)
ev(11.65, "ding 2", .1); ev(12.0, "woosh 16", .14); ev(12.9, "peri space hum", .1, 0, 6.0)
ev(14.4, "metal clang 1", .08); ev(15.05, "woosh 19", .14); ev(15.6, "ding 1", .1)
for i in range(10): ev(15.5 + .19 * i, "balloon bounce %d" % (1 + i % 3), .05)
ev(16.9, "metal sliding 1", .1); ev(17.55, "woosh 22", .16); ev(17.9, "water moving through 10", .1)
ev(19.15, "blowing bubbles 1", .1); ev(19.8, "woosh 12", .16); ev(20.0, "metal sliding 2", .1); ev(20.1, "peri winter wind", .1, 0, 1.0)
ev(21.05, "woosh 17", .14); ev(21.2, "tube expanding 2", .1); ev(22.05, "ding 2", .1)
ev(23.22, "woosh 23", .16); ev(23.6, "ventilation hum", .06, 0, 1.0); ev(24.45, "woosh 24", .18); ev(24.8, "peri space hum", .1, 0, 9.5)
ev(25.0, "glass ding 2", .08)
ev(30.25, "woosh 21", .16); ev(30.95, "ding 1", .08); ev(32.2, "venus wind", .08, 0, 2.0); ev(34.3, "woosh 14", .14)
ev(34.9, "clicky button 1", .1); ev(36.35, "swoosh 1", .1); ev(37.05, "woosh 22", .18); ev(37.36, "water sounds 12", .1)
if __name__ == "__main__":
    hyb.mix_sfx(E, 37.7, "/tmp/wc_fx.wav"); print("fx ok", len(E))
