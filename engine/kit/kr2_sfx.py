"""Sound for kr2.py -> /tmp/kr2_fx.wav. A whoosh on every cut, booms, thuds, pops on labels. No music."""
import sys
sys.path.insert(0, '/home/claude/v3'); sys.path.insert(0, '/home/claude/kit')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
END = 53.15
CUTS = [1.69, 3.19, 4.90, 5.97, 7.32, 9.80, 10.96, 11.88, 12.44, 12.99, 14.18, 15.55, 16.39, 17.88, 20.03, 21.18, 22.96, 24.78, 25.85,
        27.01, 28.27, 30.38, 32.12, 34.42, 36.95, 38.80, 40.71, 41.78, 44.34, 45.75, 46.51, 48.50, 49.76, 51.12, 52.41]
for i, t in enumerate(CUTS):
    if t not in (11.88, 12.44): ev(t - .06, "woosh %d" % (11 + i % 15), .05)
ev(0.0, "venus wind", .05, 0, 24.7); ev(0.0, "peri waves", .05, 0, 24.7)                          # the storm on Rodrigues
ev(0.0, "boom distant", .16); ev(0.02, "rock 5 low", .05); ev(0.05, "woosh 21", .06); ev(.85, "boom distant", .14); ev(.87, "punch soft thud 2", .05)   # Krakatoa blows apart, twice
for k in range(3): ev(1.95 + k * .15, "clothing movement 1", .03)                                   # people turn
ev(3.2, "measuring tape extend 1", .05)                                                             # the line across the map
ev(5.3, "clicky button 1", .04)                                                                     # YOU
for k in range(5): ev(5.98 + k * .09, "paper handled %d" % (1 + k % 3), .04)                        # calendar pages fly back to 1883
ev(6.5, "ding 2", .03)
ev(7.8, "clicky button 2", .04); ev(8.9, "peri waves", .03, 0, 1.0)                                # a speck of island
ev(10.05, "punch soft thud 2", .05); ev(10.5, "punch soft thud 1", .04)                            # thunder
ev(11.1, "tube expanding 2", .02)
for t0 in (11.88, 12.44): ev(t0, "boom distant", .18); ev(t0 + .02, "rock 5 low", .04); ev(t0 + .03, "punch soft thud 2", .04)   # Boom. Boom.
ev(11.9, "water sounds 13", .05); ev(12.47, "distand bird", .05)
ev(13.1, "boom distant", .05)                                                                       # far out at sea
ev(14.3, "boom distant", .07); ev(14.35, "clothes ruffle 2", .05)                                  # not finished with you
ev(16.45, "paper handled 1", .05); ev(17.0, "paper rough handling 1", .03); ev(17.5, "paper handled 2", .04)   # the chief writes
ev(18.0, "boom distant", .06); ev(18.55, "boom distant", .05); ev(19.1, "boom distant", .05)         # heavy guns
ev(20.15, "measuring tape extend 1", .05)                                                           # spyglass up
ev(21.5, "punch soft thud 1", .04)                                                                  # no ship
ev(23.0, "measuring tape contract 1", .05); ev(23.2, "slide whistle 2", .02)                       # rewind
ev(24.8, "boom distant", .16); ev(24.85, "rock 5 low", .05); ev(24.9, "punch soft thud 2", .07)    # Krakatoa erupts
ev(25.9, "metal spinning 1", .02, 0, .9); ev(26.8, "ding 2", .03)                                   # the clock spins back
ev(27.1, "peri waves", .05, 0, 3.2); ev(27.3, "wood hit 1", .03)                                   # the ship
ev(28.4, "measuring tape extend 1", .05)                                                            # 64 km
ev(30.5, "boom distant", .1); ev(31.41, "punch soft thud 1", .08); ev(31.42, "rock 5 low", .04)    # eardrums burst
ev(32.2, "clicky button 2", .04)                                                                    # Batavia
ev(35.05, "metal clang 1", .06); ev(35.06, "punch soft thud 2", .06); ev(35.1, "metal spinning 10", .03, 0, .7)   # gauge slams over
ev(36.95, "plastic grinding 2", .05, 0, 1.8)                                                        # jackhammer rattle
for k in range(8): ev(37.0 + k * .2, "rock 1 low", .02)
ev(37.75, "clicky button 1", .04)
for i in range(18): ev(38.9 + i * .1, "clicky button %d" % (1 + i % 3), .018)                      # 50+ places pop up
ev(40.75, "woosh 24", .07)
ev(41.9, "peri space hum", .03, 0, 3.8)
for k in range(3): ev(42.0 + k * 1.15, "woosh 2%d" % k, .05); ev(42.05 + k * 1.15, "ding 2", .025)  # laps around the planet
ev(45.8, "peri waves", .04, 0, 7.3); ev(45.9, "distand bird", .03)
for k in range(3): ev(46.6 + k * .6, "woosh 1%d" % (5 + k), .025)                                  # it sweeps back over the island
ev(48.55, "switch press 1", .03)                                                                    # mute
for t0 in (50.65, 51.55): ev(t0, "measuring tape contract 1", .035)                                 # the pen twitches
ev(51.6, "ding 1", .03)
ev(52.45, "boom distant", .07); ev(52.5, "venus wind", .04, 0, .6)
if __name__ == "__main__":
    hyb.mix_sfx(E, END, "/tmp/kr2_fx.wav"); print("fx ok", len(E))
