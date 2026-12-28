"""Sound design for baum.py (no music). python3 bm_sfx.py -> /tmp/bm_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.0, "peri winter wind", .12, 0, 5.3); ev(0.0, "woosh 22", .16); ev(0.35, "woosh 24", .16); ev(1.0, "venus wind", .14, 0, 4.3)
for i in range(12): ev(0.9 + .35 * i, "clicky button 3", .03)
ev(5.25, "woosh 13", .14); ev(5.5, "slap 1", .1); ev(6.25, "woosh 15", .14); ev(6.5, "slap 2", .1)
ev(7.1, "woosh 21", .12); ev(7.3, "peri space hum", .08, 0, 3.5); ev(9.3, "measuring tape extend 1", .06); ev(9.7, "ding 1", .08)
ev(10.85, "woosh 17", .12); ev(7.05, "woosh 25", .1); ev(0.0, "venus wind", .1, 0, 1.0); ev(11.6, "glass ding 2", .06); ev(11.1, "ventilation hum", .06, 0, 1.2); ev(12.25, "woosh 18", .12); ev(13.5, "clothing movement 1", .1)
ev(14.4, "woosh 23", .18); ev(1.45, "woosh 25", .16); ev(3.85, "woosh 13", .12); for_i = [ev(3.95 + .16 * i, "balloon bounce 1", .03) for i in range(8)]; ev(2.75, "woosh 18", .14); ev(14.6, "venus wind", .14, 0, 3.8); ev(15.3, "woosh 12", .12); ev(16.75, "woosh 18", .12); for_ = None
for i in range(8): ev(15.45 + .16 * i, "clicky button 2", .05)
ev(17.55, "boom distant", .7); ev(17.55, "punch soft thud 1", .45); ev(16.5, "ding 1", .09); ev(17.6, "woosh 25", .16); ev(18.4, "woosh 19", .12); ev(14.0, "footstep dirt 2", .1); ev(18.6, "metal spinning 1", .05)
ev(19.85, "woosh 14", .14); ev(20.3, "woosh 19", .08); ev(21.6, "woosh 21", .14); ev(21.75, "peri winter wind", .16, 0, 1.5); ev(20.0, "boom distant", .22); ev(20.05, "ding 2", .1); ev(20.1, "peri winter wind", .14, 0, 3.1); ev(23.2, "woosh 16", .14)
ev(23.5, "punch soft thud 1", .14); ev(23.6, "distand bird", .06, 0, 1.2); ev(24.9, "ding 1", .08); ev(26.2, "clicky button 1", .06); ev(26.5, "woosh 21", .1); ev(27.3, "woosh 23", .16); ev(27.8, "woosh 20", .14)
ev(29.15, "woosh 13", .12); ev(29.3, "clothes ruffle 1", .1); ev(30.3, "land in dirt 1", .2); ev(29.4, "clothes ruffle 2", .08); ev(30.35, "footstep dirt 2", .12)
ev(30.85, "woosh 15", .12); ev(31.0, "ding 1", .07); ev(31.45, "clicky button 1", .08); ev(31.85, "ding 2", .09); ev(32.4, "measuring tape extend 1", .06); ev(33.55, "woosh 22", .14); ev(33.8, "peri winter wind", .05, 0, 1.3)
hyb.mix_sfx(E, 35.5, "/tmp/bm_fx.wav"); print("fx ok", len(E))
