"""Block repeat topics (rule 85). Run BEFORE pitching or writing any script:
    python3 engine/topic_check.py "emu war" "emus" "1932"
Give the topic's key words (name, place, thing). Searches every line of HISTORY.md, including the 'Earlier:' list.
Any match = the topic was already made -> pick another. Exit code 1 on a match, 0 when clear."""
import re, sys, pathlib

hist = (pathlib.Path(__file__).resolve().parent.parent / "HISTORY.md").read_text(encoding="utf-8").splitlines()
hits = []
for kw in sys.argv[1:]:
    pat = re.compile(r"\b" + re.escape(kw.lower()), re.I)
    for n, line in enumerate(hist, 1):
        if pat.search(line): hits.append((kw, n, line.strip()[:160]))
if not sys.argv[1:]:
    print(__doc__); sys.exit(2)
if hits:
    print("ALREADY MADE - do not use this topic:")
    for kw, n, line in hits: print(f"  [{kw}] HISTORY.md:{n}: {line}")
    sys.exit(1)
print("clear: no match in HISTORY.md")
