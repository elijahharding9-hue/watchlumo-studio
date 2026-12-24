"""Place the narrator and 'him' clips on one timeline -> vo.wav (48k mono) + words.json [word, start, end, speaker]."""
import json, subprocess, numpy as np, wave
J = "/home/claude/watchlumo-studio/jobs/2027-01-01-0800-pod-"
def load(n):
    a = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", J + n + "/raw.mp3", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"]), np.float32)
    w = [x for x in json.load(open(J + n + "/words.json")) if not x[0].startswith("[")]
    return a, w
NA, NW = load("narr"); HA, HW = load("him")
def speech_end(a, t0, t1):
    seg = a[int(t0 * 48000):int(t1 * 48000)]; hop = 480; n = len(seg) // hop
    db = 20 * np.log10(np.sqrt((seg[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9); idx = np.where(db > -42)[0]
    return t0 + (idx[-1] + 1) * .01 if len(idx) else t1
# (speaker, src_start, src_limit, first_word, last_word, place_at)
CLIPS = [("narr", 0.0, 7.05, "You've", "house.", 1.30), ("him", 0.0, 1.3, "Where", "I?", 9.75),
         ("narr", 7.05, 13.6, "You", "humans.", 11.05), ("him", 1.5, 7.5, "What", "here...", 17.7),
         ("him", 7.6, 10.1, "It", "be.", 23.75), ("narr", 13.6, 16.3, "Then", "says:", 26.55), ("him", 10.25, 12.96, "Slept", "years?!", 29.35)]
END = 33.6; out = np.zeros(int(END * 48000), np.float32); words = []; marks = []
for sp, s0, s1, fw, lw, at in CLIPS:
    a, w = (NA, NW) if sp == "narr" else (HA, HW)
    ws = [x for x in w if x[1] >= s0 - .01 and x[1] < s1]; st = max(0, ws[0][1] - .03); en = speech_end(a, ws[-1][1], min(s1, len(a) / 48000)) + .05
    clip = a[int(st * 48000):int(en * 48000)].copy(); fade = int(.01 * 48000); clip[:fade] *= np.linspace(0, 1, fade); clip[-fade:] *= np.linspace(1, 0, fade)
    i0 = int(at * 48000); out[i0:i0 + len(clip)] += clip
    for t, a0, a1 in ws: words.append([t, round(at + a0 - st, 3), round(at + a1 - st, 3), sp])
    marks.append((sp, round(at, 2), round(at + en - st, 2)))
assert words[0][0] == "You've"
w = wave.open("vo.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
json.dump(words, open("words.json", "w")); print(marks); print(len(words), "words")
