import re, json, wave, sys
from pocketsphinx import Decoder
job, txtf = sys.argv[1], sys.argv[2]
text = open(txtf).read().replace("\n", " ")
PR = {"iq":"AY K Y UW","brother's":"B R AH DH ER Z","nobody's":"N OW B AA D IY Z","you've":"Y UW V","skull's":"S K AH L Z","heart's":"HH AA R T S","would've":"W UH D AH V","sam's":"S AE M Z","maths":"M AE TH S","grandma":"G R AE N M AA","facetime":"F EY S T AY M","grandad":"G R AE N D AE D","it's":"IH T S","cornflakes":"K AO R N F L EY K S","i've":"AY V","mum's":"M AH M Z","you.ve":"Y UW V","koepcke":"K EH P K AH","lumberjacks":"L AH M B ER JH AE K S","juliane":"JH UW L IY AA N","collarbone":"K AA L ER B OW N","she.s":"SH IY Z","mom.s":"M AA M Z","that.s":"DH AE T S","he.s":"HH IY Z","sullivan":"S AH L IH V AH N","you.re":"Y UH R","didn.t":"D IH D AH N T","there.s":"DH EH R Z","doesn.t":"D AH Z AH N T","don.t":"D OW N T","isn.t":"IH Z AH N T","weren.t":"W ER AH N T","they.ve":"DH EY V","can.t":"K AE N T","you.ll":"Y UW L","let.s":"L EH T S","it.s":"IH T S","café":"K AE F EY","cafe":"K AE F EY","toothache":"T UW TH EY K","streetlights":"S T R IY T L AY T S","maya's":"M AY AH Z","maya.s":"M AY AH Z","seafloor":"S IY F L AO R","sci":"S AY","supermoon":"S UW P ER M UW N"}
disp=[]; toks=[]
for w in text.split():
    for part in re.split(r"(?<=[a-z])-(?=[a-z])", w):
        tk = re.sub(r"[^a-z']", "", part.lower()).strip("'")
        if not tk: continue
        disp.append((part.replace("...", "").replace('"',''), len(toks))); toks.append(tk)
d = Decoder(samprate=16000, bestpath=False)
for t in set(toks):
    if d.lookup_word(t) is None:
        if t not in PR: print("MISSING", t); continue
        d.add_word(t, PR[t], True)
d.set_align_text(" ".join(toks))
w = wave.open(f"{job}/vo16.wav"); raw = w.readframes(w.getnframes())
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
d.set_alignment(); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
al = [(s.start / 100, (s.start + s.duration) / 100) for s in d.get_alignment() if s.name != "<sil>"]
assert len(al) == len(toks), (len(al), len(toks))
words = [(w, al[i][0], al[i][1]) for w, i in disp]
json.dump(words, open(f"{job}/words.json", "w"))
print(" ".join(f"{w}@{a:.1f}" for w, a, b in words))
