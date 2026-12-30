"""Sound for nolie15b (v2 tester, no music)."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.0, "walking foley", .10, 0, 2.2); ev(0.0, "ambience - air conditioner", .04, 0, 3.3); ev(3.35, "ambience - air conditioner", .035, 0, 3.95)
for t in (2.2, 3.35, 5.45, 9.2, 11.55, 11.95, 14.15, 16.75, 18.15): ev(t - .05, "woosh 22", .11)
ev(7.2, "woosh 22", .16)                                                     # the purple wipe
for t in (3.55, 5.5, 12.0, 12.9, 13.45, 14.5): ev(t, "clicky button 3", .07)
ev(5.95, "slap 1", .09); ev(6.1, "el ooh", .05)
for t in (9.32, 10.04, 11.25): ev(t, "punch soft thud 1", .1)
ev(13.1, "ding 1", .1); ev(7.3, "ambience - car sedan idling", .04, 0, 4.65)
ev(11.6, "clothing movement 1", .07); ev(18.5, "clothing movement 1", .08); ev(19.6, "el snicker", .03)
hyb.mix_sfx(E, 20.3, "/tmp/nl_fx2.wav"); print("fx ok", len(E))
