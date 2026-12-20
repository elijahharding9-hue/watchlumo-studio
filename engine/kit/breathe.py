"""Add silences after chosen words (index: seconds) and shift the word times. Writes loop/{wa,wb}.json and loop/vo.wav."""
import json, wave, numpy as np, subprocess
A = {84: .5, 165: .3, 275: .9, 361: .5}; B = {13: .2, 66: .8, 154: 1.2, 158: .5, 189: 1.0, 260: 1.6, 300: .7, 345: .5, 382: .9, 384: 1.1, 435: .6, 466: .8, 520: .6, 534: .7, 538: .7, 589: .7, 599: .5}
out = []; SR = 48000
def rd(p): return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]), np.int16)
for n, P in (("a", A), ("b", B)):
    W = json.load(open(f"/home/claude/loop{n}/words.json")); x = rd(f"/home/claude/loop{n}/vo.wav"); pos = 0; sh = 0; N = []; parts = []
    for i, (w, s, e) in enumerate(W):
        N.append([w, s + sh, e + sh])
        if i in P:
            nx = W[i + 1][1] if i + 1 < len(W) else len(x) / SR; lo, hi = int((e - .02) * SR), int((nx + .02) * SR); h = 480        # cut at the quietest moment between the words
            seg = [np.abs(x[j:j + h].astype(float)).mean() for j in range(lo, max(lo + h, hi - h), h // 2)]; c = lo + int(np.argmin(seg)) * (h // 2) + h // 2
            f = np.linspace(1, 0, 240); a = x[pos:c].astype(float).copy(); a[-240:] *= f; a[:240] *= f[::-1] if pos else 1; parts += [a, np.zeros(int(P[i] * SR))]; pos = c; sh += P[i]
    a = x[pos:].astype(float).copy(); a[:240] *= np.linspace(0, 1, 240); parts.append(a); y = np.concatenate(parts); json.dump(N, open(f"/home/claude/loop/w{n}.json", "w")); out.append(y); print(n, len(y) / SR, "added", sh)
gap = .65; y = np.concatenate([out[0], np.zeros(int(gap * SR)), out[1], np.zeros(int(2.7 * SR))]).astype(np.int16); json.dump(dict(gap=len(out[0]) / SR + gap, end=(len(out[0]) + len(out[1])) / SR + gap + 2.6), open("/home/claude/loop/t.json", "w"))
w = wave.open("/home/claude/loop/vo.wav", "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()
