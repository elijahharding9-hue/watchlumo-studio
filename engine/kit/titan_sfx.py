"""Sound design for titan.py -> /tmp/titan_fx.wav. Wind, the gas sea lapping, slow methane rain, wings. No music."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
END = 55.95
ev(0.0, "venus wind", .05, 0, END); ev(0.0, "peri waves", .035, 0, END)
for t0 in (0.15, 1.35, 2.55): ev(t0, "clothes ruffle 1", .05)                                   # wing flaps in the hook
ev(0.0, "woosh 21", .06)
ev(3.4, "woosh 13", .05); ev(4.25, "body get up 1", .05); ev(4.3, "el ooh", .02)
ev(6.3, "ding 2", .04); ev(6.85, "woosh 11", .08); ev(9.45, "clicky button 1", .04); ev(9.5, "water moving through 1", .05)
ev(11.25, "woosh 12", .07); ev(11.77, "glass ding 2", .04)
for i in range(8): ev(11.8 + i * .5, "glass clink 1", .012)
ev(13.5, "clicky button 1", .04)
ev(16.1, "clicky button 2", .05); ev(17.4, "air duster 1", .05); ev(18.4, "tube expanding 2", .04)
ev(19.15, "switch press 1", .05); ev(19.25, "ventilation hum", .02, 0, 1.6); ev(20.0, "clicky button 1", .05); ev(20.1, "balloon let out air", .03)
ev(21.25, "woosh 14", .08); ev(23.65, "ding 1", .05); ev(24.2, "clicky button 1", .04)
ev(26.15, "woosh 15", .06); ev(26.5, "water sounds 1", .05, 0, 6.5)
for i in range(16): ev(26.7 + i * .38, "water sounds 1%d" % (i % 9), .018)
ev(27.65, "clicky button 1", .04); ev(28.4, "clicky button 2", .04); ev(29.65, "ding 2", .04); ev(31.2, "clicky button 1", .04)
ev(32.85, "woosh 16", .07); ev(33.6, "clothing movement 1", .06); ev(33.85, "velcro 1", .07); ev(34.0, "zipper 1", .04)
ev(34.7, "clicky button 1", .04); ev(35.7, "clicky button 1", .04); ev(36.95, "clothes ruffle 2", .07); ev(38.38, "woosh 22", .1)
for i in range(7): ev(39.35 + i * .33, "footstep dirt %d" % (1 + i % 5), .06)
for t0 in (40.45, 40.85, 41.25): ev(t0, "clothes ruffle 1", .08); ev(t0 + .02, "woosh 17", .04)
ev(42.0, "woosh 23", .1); ev(42.1, "el ooh", .02)
for t0 in (43.1, 44.4, 45.7, 47.0, 48.3, 49.6, 50.9, 52.2, 53.5, 54.8): ev(t0, "clothes ruffle 1", .035)
ev(45.6, "bubbles 2", .04); ev(46.4, "peri space hum", .03, 0, 1.2)
ev(47.25, "metal spinning 1", .03, 0, 4.2); ev(47.8, "ding 1", .04)
ev(22.75, "clothing movement 1", .05)                                                         # your hand reaching up
ev(27.62, "clicky button 2", .03); ev(31.4, "water sounds 13", .06); ev(31.42, "bubbles 1", .03)  # the drop splashes in your palm
ev(34.35, "footstep dirt 2", .06); ev(36.55, "rock 1 low", .04)                               # the floating pebble
ev(36.3, "woosh 18", .06); ev(36.6, "venus wind", .04, 0, .9)                                   # gusts of thick air
ev(37.12, "glass ding 2", .05)                                                                 # glint along the wings
for t0 in (37.15, 37.55): ev(t0, "clothes ruffle 2", .06)
ev(47.3, "woosh 19", .05); ev(49.95, "tube expanding 2", .03); ev(50.0, "ventilation hum", .02, 0, 1.1)   # drone flies in, scans
ev(51.0, "woosh 24", .07); ev(52.7, "clicky button 1", .04); ev(53.6, "ding 2", .04); ev(55.4, "woosh 25", .05)
if __name__ == "__main__":
    hyb.mix_sfx(E, END, "/tmp/titan_fx.wav"); print("fx ok", len(E))
