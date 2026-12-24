"""Sentence clips, loudness-matched, room echo on 'him', breathing gaps -> vo.wav + words.json [word, start, end, speaker]."""
import json, subprocess, numpy as np, wave
J = "/home/claude/watchlumo-studio/jobs/2027-01-01-0800-pod-"
SR = 48000
def load(n):
    src = "/home/claude/pod/him_clean.wav" if n == "him" else J + n + "/raw.mp3"
    a = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32)
    return a, [x for x in json.load(open(J + n + "/words.json")) if not x[0].startswith("[")]
NA, NW = load("narr"); HA, HW = load("him")
def speech_end(a, t0, t1):
    seg = a[int(t0 * SR):int(t1 * SR)]; hop = 480; n = len(seg) // hop
    db = 20 * np.log10(np.sqrt((seg[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9); idx = np.where(db > -50)[0]
    return t0 + (idx[-1] + 1) * .01 if len(idx) else t1
rng = np.random.default_rng(1); L = int(.7 * SR); tt = np.arange(L) / SR
IR = rng.normal(0, 1, L) * np.exp(-tt / .22); IR[:int(.012 * SR)] = 0; IR /= np.sqrt((IR ** 2).sum())
def room(x, wet=.16):
    y = np.convolve(x, IR); out = np.zeros(len(y), np.float32); out[:len(x)] += x; out += wet * y; return out
# (speaker, first word index, last word index (inclusive), place at)
N = [(0, 3), (4, 8), (9, 13), (14, 17), (18, 23), (24, 36), (37, 42), (43, 45)]
Hs = [(0, 2), (3, 5), (6, 10), (11, 20), (21, 25), (26, 28), (29, 30), (31, 33)]
PLAN = [("narr", N[0], 2.40), ("narr", N[1], 4.60), ("narr", N[2], 7.50), ("narr", N[3], 9.30), ("him", Hs[0], 13.20),
        ("narr", N[4], 15.10), ("narr", N[5], 17.30), ("him", Hs[1], 22.60), ("him", Hs[2], 24.10), ("him", Hs[3], 26.20),
        ("him", Hs[4], 30.00), ("him", Hs[5], 31.70), ("narr", N[6], 33.90), ("narr", N[7], 35.90), ("him", Hs[6], 37.40), ("him", Hs[7], 38.70)]
END = 44.0; out = np.zeros(int(END * SR) + 2 * L, np.float32); words = []; marks = []
for sp, (i0, i1), at in PLAN:
    a, w = (NA, NW) if sp == "narr" else (HA, HW)
    ws = w[i0:i1 + 1]; st = max(0, ws[0][1] - .03); nxt = w[i1 + 1][1] if i1 + 1 < len(w) else len(a) / SR
    en = min(speech_end(a, ws[-1][1], nxt) + .14, nxt - .02) if i1 + 1 < len(w) else speech_end(a, ws[-1][1], nxt) + .14
    clip = a[int(st * SR):int(en * SR)].copy(); f = int(.015 * SR); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
    hop = 480; n = len(clip) // hop; r = np.sqrt((clip[:n * hop].reshape(n, hop) ** 2).mean(1)); act = r[r > .012]
    tgt = -20 if sp == "narr" else (-22.5 if (i0, i1) == (31, 33) else -21.0)                # same perceived loudness (his lines get room echo)
    clip *= 10 ** (tgt / 20) / (act.mean() + 1e-9)
    k = int(at * SR); out[k:k + len(clip)] += clip
    for t, a0, a1 in ws: words.append([t, round(at + a0 - st, 3), round(at + a1 - st, 3), sp])
    marks.append((sp, at, round(at + en - st, 2)))
out = out[:int(END * SR)]; pk = np.abs(out).max(); out *= min(1, .89 / pk)
w = wave.open("vo.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
json.dump(words, open("words.json", "w")); print(marks); print(len(words), "words;", " ".join(x[0] for x in words[:6]))
for i in range(1, len(marks)): 
    if marks[i][1] - marks[i - 1][2] < .3: print("TIGHT", marks[i - 1], marks[i])
