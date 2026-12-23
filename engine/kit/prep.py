"""prep.py <job slot> <work name> <tempo>: cut pauses, speed, align against script_plain.txt. Makes vo.wav, vo16.wav, words.json."""
import re, json, wave, sys, subprocess, numpy as np
from pocketsphinx import Decoder
slot, name, tempo = sys.argv[1:4]; J = f"/home/claude/watchlumo-studio/jobs/{slot}"; O = f"/home/claude/{name}"
import os as _os
_src = "/home/claude/y3026/al.py" if _os.path.exists("/home/claude/y3026/al.py") else "/home/claude/watchlumo-studio/engine/align.py"
PR = dict(re.findall(r'"([a-z\'-]+)": ?"([A-Z ]+)"', open(_src).read()))
PR.update({"yanking":"Y AE NG K IH NG","wiggle":"W IH G AH L","quicksand":"K W IH K S AE N D","humpback":"HH AH M P B AE K","kayaker":"K AY AE K ER","superhero":"S UW P ER HH IH R OW","superpower":"S UW P ER P AW ER"})
PR.update(json.loads(sys.argv[4]) if len(sys.argv) > 4 else {})
import os; LP = tuple(map(float, os.environ.get('PAUSE', '.16,.28').split(','))); sr = 48000; a = np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",J+"/raw.mp3","-ac","1","-ar",str(sr),"-f","f32le","-"]), np.float32)
hop = 480; n = len(a)//hop; db = 20*np.log10(np.sqrt((a[:n*hop].reshape(n,hop)**2).mean(1))+1e-9); q = db < -40; seg = []; i = 0
while i < n:
    if q[i]:
        j = i
        while j < n and q[j]: j += 1
        seg.append((i, j)); i = j
    else: i += 1
out = []; pos = 0
for i, j in seg:
    d = (j-i)*.01
    if i == 0: keep = .02
    elif j >= n: keep = .10
    elif d > .25: keep = min(d, LP[0] if d < .5 else LP[1])
    else: continue
    s, e = i*hop, j*hop; k = int(keep*sr)
    if i == 0: out.append(a[e-k:e])
    else:
        out += [a[pos:s], a[s:s+k//2] if j < n else a[s:s+k]]
        if j < n: out.append(a[e-(k-k//2):e])
    pos = e
out.append(a[pos:]); b = np.concatenate(out); b.tofile(O+"/cut.f32")
subprocess.run(f"cd {O} && ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i cut.f32 -af atempo={tempo} vo.wav && ffmpeg -v error -y -i vo.wav -ar 16000 -ac 1 -c:a pcm_s16le vo16.wav", shell=True, check=True)
disp, toks = [], []
for w in open(J+"/script_plain.txt").read().split():
    for p in re.split(r"(?<=[a-z])-(?=[a-z])", w):
        tk = re.sub(r"[^a-z']", "", p.lower()).strip("'")
        if tk: disp.append((p.replace("...", ""), len(toks))); toks.append(tk)
d = Decoder(samprate=16000, bestpath=False); bad = []
for t in set(toks):
    if d.lookup_word(t) is None:
        if t in PR: d.add_word(t, PR[t], True)
        else: bad.append(t)
if bad: sys.exit(f"MISSING {bad}")
d.set_align_text(" ".join(toks)); w = wave.open(O+"/vo16.wav"); raw = w.readframes(w.getnframes())
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt(); d.set_alignment(); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
al = [(s.start/100, (s.start+s.duration)/100) for s in d.get_alignment() if s.name != "<sil>"]; assert len(al) == len(toks)
W = [(w, *al[i]) for w, i in disp]; json.dump(W, open(O+"/words.json", "w")); print("len", w.getnframes()/16000); print(" ".join(f"{i}:{x}@{s:.2f}" for i, (x, s, e) in enumerate(W)))
