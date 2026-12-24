"""Narrator-only Part 1: sentence clips from one Daniel take, placed with breathing room -> vo.wav + words.json [word, start, end, kind]."""
import json, subprocess, numpy as np, wave
SR = 48000; J = "/home/claude/watchlumo-studio/jobs/2027-01-01-0800-pod-n2"
a = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "/home/claude/pod/n2_clean.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32)
w = [x for x in json.load(open(J + "/words.json")) if not x[0].startswith("[")]
def speech_end(t0, t1):
    seg = a[int(t0 * SR):int(t1 * SR)]; hop = 480; n = len(seg) // hop
    db = 20 * np.log10(np.sqrt((seg[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9); idx = np.where(db > -50)[0]
    return t0 + (idx[-1] + 1) * .01 if len(idx) else t1
CL = [((0, 3), 2.4), ((4, 8), 4.6), ((9, 13), 7.5), ((14, 17), 9.3), ((18, 22), 13.2), ((23, 24), 15.4), ((25, 26), 16.5), ((27, 33), 18.2),
      ((34, 46), 20.5), ((47, 56), 25.3), ((57, 66), 28.5), ((67, 74), 32.15), ((75, 77), 34.65), ((78, 83), 36.3), ((84, 86), 38.3), ((87, 91), 39.55)]
END = 46.0; out = np.zeros(int(END * SR), np.float32); words = []; marks = []
for (i0, i1), at in CL:
    ws = w[i0:i1 + 1]; st = max(0, ws[0][1] - .03); nxt = w[i1 + 1][1] if i1 + 1 < len(w) else len(a) / SR
    en = min(speech_end(ws[-1][1], nxt) + .14, nxt - .02) if i1 + 1 < len(w) else speech_end(ws[-1][1], nxt) + .2
    clip = a[int(st * SR):int(en * SR)].copy(); f = int(.015 * SR); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
    k = int(at * SR); out[k:k + len(clip)] += clip
    for t, a0, a1 in ws: words.append([t, round(at + a0 - st, 3), round(at + a1 - st, 3)])
    marks.append((at, round(at + en - st, 2)))
for i in range(1, len(marks)):
    assert marks[i][0] > marks[i - 1][1], ("overlap", marks[i - 1], marks[i])
ww = wave.open("vo.wav", "wb"); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); ww.close()
json.dump(words, open("words.json", "w")); print(marks); print(" ".join(f"{x[0]}@{x[1]:.2f}" for x in words))
