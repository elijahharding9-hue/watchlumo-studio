"""Score a blind round against the real numbers: Spearman rank correlation + biggest misses."""
import json, sys
import numpy as np
R = sys.argv[1]
S = json.load(open(R)); K = json.load(open("data/blind_key.json")); T = {d["id"]: d for d in json.load(open("data/truth.json"))}
def rank(a): o = np.argsort(np.argsort(a)); return o.astype(float)
def sp(a, b): return float(np.corrcoef(rank(np.array(a)), rank(np.array(b)))[0, 1])
vids = sorted(S); hook = [S[v]["hook"] for v in vids]; hold = [S[v]["hold"] for v in vids]
st = [T[K[v]]["stayed"] for v in vids]; hr = [T[K[v]]["hold_resid"] for v in vids]; av = [T[K[v]]["avg_view"] for v in vids]
views = [T[K[v]]["views"] for v in vids]
print(f"{R}: hook vs stayed rho={sp(hook, st):+.2f} | hold vs length-adj avg view rho={sp(hold, hr):+.2f} | hold vs raw avg view rho={sp(hold, av):+.2f} | hook+hold vs views rho={sp(np.array(hook)+np.array(hold), views):+.2f}")
# misses: rank difference
rh, rs = rank(np.array(hook)), rank(np.array(st)); rd, rr = rank(np.array(hold)), rank(np.array(hr))
print("HOOK misses (pred rank vs real rank, 32=best):")
for i in np.argsort(-np.abs(rh - rs))[:7]:
    v = vids[i]; t = T[K[v]]; print(f"  {v} pred {int(rh[i]):2d} real {int(rs[i]):2d}  stayed {t['stayed']}  {t['title'][:55]} | {S[v].get('why_hook','')}")
print("HOLD misses:")
for i in np.argsort(-np.abs(rd - rr))[:7]:
    v = vids[i]; t = T[K[v]]; print(f"  {v} pred {int(rd[i]):2d} real {int(rr[i]):2d}  resid {t['hold_resid']:+.1f} avg {t['avg_view']:.0f}% {t['seconds']}s  {t['title'][:50]} | {S[v].get('why_hold','')}")
