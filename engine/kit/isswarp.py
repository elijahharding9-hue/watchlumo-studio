"""Time-warp for re-voicing issjump: maps new-voice time -> original animation time, anchored at every phrase start."""
import json
PHR = ["You jump off the space station...", "and you never hit the ground.", "You're four hundred kilometres up,", "and Earth is pulling you down", "the whole time.",
       "But you're also flying sideways", "at twenty eight thousand", "kilometres an hour.", "So you fall...", "and keep missing the planet.", "Every ninety minutes,",
       "you go all the way round.", "Sixteen sunrises a day.", "Your tether's gone.", "The station's shrinking.", "Your breath fogs the visor.", "In two thousand and eight,",
       "an astronaut lost a tool bag", "like this.", "People watched it through binoculars", "for months.", "But here's the crazy part.", "Push off toward Earth...",
       "and one lap later,", "the station floats right back to you.", "So... do you grab it,", "or jump again?"]
def build(old_words, new_words, end_old):
    a = json.load(open(old_words)); b = json.load(open(new_words)); assert len(a) == len(b), (len(a), len(b))
    idx, k = [], 0
    for ph in PHR: idx.append(k); k += len(ph.split())
    assert k == len(a), (k, len(a))
    anc = [(0.0, 0.0)] + [(b[i][1], a[i][1]) for i in idx[1:]]
    end_new = round(b[-1][2] + (end_old - a[-1][2]), 2); anc.append((end_new, end_old))
    return anc, end_new
def fwd(anc, t):                      # new -> old
    for (n0, o0), (n1, o1) in zip(anc, anc[1:]):
        if t <= n1: return o0 + (o1 - o0) * (t - n0) / max(1e-6, n1 - n0)
    return anc[-1][1]
def inv(anc, t):                      # old -> new
    for (n0, o0), (n1, o1) in zip(anc, anc[1:]):
        if t <= o1: return n0 + (n1 - n0) * (t - o0) / max(1e-6, o1 - o0)
    return anc[-1][0]
if __name__ == "__main__":
    anc, e = build("/home/claude/issjump/words.json", "/home/claude/issliam/words.json", 37.0)
    print("END_NEW", e)
    for (n0, o0), (n1, o1) in zip(anc, anc[1:]): print("%.2f-%.2f -> %.2f-%.2f  ratio %.2f" % (n0, n1, o0, o1, (n1 - n0) / max(1e-6, o1 - o0)))
