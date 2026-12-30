"""Sound for nolie15 (no music)."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.0, "walking foley", .10, 0, 2.2); ev(0.0, "ambience - air conditioner", .04, 0, 3.3)
for t in (2.2, 3.35, 7.3, 11.95, 14.15, 18.15): ev(t - .05, "woosh 22", .12)
for t in (3.55, 5.45, 12.0, 12.9, 13.45, 14.5, 16.75): ev(t, "clicky button 3", .07)
ev(6.0, "slap 1", .09); ev(5.95, "el ooh", .05)
for t in (9.32, 10.04, 11.25): ev(t, "punch soft thud 1", .1)
ev(13.1, "ding 1", .1); ev(8.0, "ambience - car sedan idling", .04, 0, 3.8)
ev(18.5, "clothing movement 1", .08); ev(19.6, "el snicker", .03)
hyb.mix_sfx(E, 20.3, "/tmp/nl_fx.wav"); print("fx ok", len(E))
