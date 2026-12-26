"""Sound design for krak.py -> /tmp/krak_fx.wav. Storm on the island, distant booms, the map flight, the planet. No music."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
END = 53.15
ev(0.0, "venus wind", .05, 0, 23.4); ev(0.0, "peri waves", .05, 0, 23.4)                          # the storm on Rodrigues
ev(0.0, "boom distant", .1); ev(0.05, "woosh 21", .05)                                            # the wave in the hook
ev(4.9, "woosh 13", .05); ev(7.4, "woosh 11", .07); ev(7.65, "clicky button 1", .04)             # pull back: a tiny island
ev(10.0, "woosh 12", .06)
for t0 in (11.88, 12.44): ev(t0, "boom distant", .16); ev(t0 + .02, "rock 5 low", .03)            # Boom. Boom.
ev(11.95, "distand bird", .04)
ev(14.2, "woosh 14", .06); ev(15.6, "woosh 15", .05)                                              # push in, then over to the station
ev(16.4, "paper handled 1", .05); ev(17.9, "paper rough handling 1", .03); ev(18.6, "paper handled 2", .04)   # the chief writes it down
ev(20.05, "woosh 16", .06); ev(20.5, "measuring tape extend 1", .05)                              # the spyglass
ev(23.3, "woosh 22", .1); ev(23.75, "clicky button 1", .04); ev(24.95, "clicky button 2", .04)    # up through the storm to the map
ev(23.5, "peri space hum", .025, 0, 18.3)
ev(25.3, "boom distant", .14); ev(25.35, "punch soft thud 2", .05); ev(25.4, "metal spinning 1", .015, 0, 1.6)   # Krakatoa: 4 hours
ev(27.1, "woosh 17", .07); ev(27.5, "clicky button 1", .04)
ev(29.6, "boom distant", .08); ev(31.41, "punch soft thud 1", .05); ev(29.8, "wood hit 1", .03)  # the ship
ev(32.2, "woosh 18", .07); ev(32.5, "clicky button 2", .04)
ev(34.5, "metal spinning 10", .03, 0, .7); ev(37.0, "punch soft thud 2", .05); ev(37.05, "metal spinning 11", .025, 0, .5)   # dB bars
ev(38.8, "woosh 19", .07)
for i in range(18): ev(38.9 + i * .13, "clicky button %d" % (1 + i % 3), .018)                    # 50+ places pop up
ev(41.75, "woosh 23", .09); ev(41.9, "boom distant", .06)
for k in range(3): ev(42.0 + k * 1.15, "woosh 2%d" % (k), .05); ev(42.05 + k * 1.15, "ding 2", .025)   # laps around the planet
ev(45.6, "woosh 20", .09); ev(45.8, "peri waves", .04, 0, 7.4); ev(45.9, "distand bird", .03)
for k in range(4): ev(46.0 + k * 1.55, "boom distant", .025)                                       # quieter each time it passes
ev(48.5, "woosh 13", .04)
ev(50.0, "woosh 14", .06)
for t0 in (50.65, 52.2): ev(t0, "measuring tape contract 1", .03)                                 # the barograph pen twitches
ev(52.4, "woosh 11", .06); ev(52.6, "venus wind", .04, 0, .55)
if __name__ == "__main__":
    hyb.mix_sfx(E, END, "/tmp/krak_fx.wav"); print("fx ok", len(E))
