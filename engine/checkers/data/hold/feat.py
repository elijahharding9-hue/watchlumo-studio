import json, subprocess, numpy as np, sys, cv2
T = {d["title"][:22]: d for d in json.load(open("/home/claude/checkers/data/truth.json"))}
MAP = {"What If Every Door Took": "Every Door.mp4", "What If Every Lie You T": "What If Every Lie Glowed Red.mp4",
       "Why One Octopus Heart S": "Octopus Three Hearts.mp4", "What If You Got $1 Ever": "Bro - 1 Dollar Every Time.mp4",
       "What If You Were the La": "Last Person on Earth - Part 1.mp4", "My Girlfriend Let The D": "3AM - She Let The Dog Out.mp4",
       "You've Never Seen Anyth": "You've Never Seen Anything With Your Eyes.mp4", "Why Can't You Tickle Yo": "Tickle Yourself.mp4",
       "Are You Even The Same P": "Are You Even The Same Person You Were At 5.mp4", "What If You Could See H": "What If You Could See How Many Days Everyone Has Left.mp4",
       "$1 Million Now or a Pen": "1 Million or a Penny.mp4", "What If Everything You ": None, "He Got Hit By A Falling": "He Got Hit By A Falling Baby Twice.mp4"}
rows = []
for d in json.load(open("/home/claude/checkers/data/truth.json")):
    k = d["title"][:23]; f = MAP.get(k)
    if k.startswith("What If Everything You Drew"[:23]): f = "Everything You Draw Comes Alive.mp4"
    if d["title"].startswith("What If Everything You Ordered"): f = "Everything Arrives 10x Bigger.mp4"
    if not f: continue
    p = "/home/claude/" + f
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vf", "fps=10,scale=90:160,format=gray", "-f", "rawvideo", "-"])
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(np.int16)
    diff = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    cuts = (diff > 28).sum()
    motion = np.median(diff); still = (diff < 0.6).mean()
    # longest stretch with little change (seconds)
    run = best = 0
    for x in diff:
        run = run + 1 if x < 1.0 else 0; best = max(best, run)
    first3 = diff[:30].mean(); bright = fr.mean()
    rows.append(dict(title=d["title"][:40], file=f, dur=round(dur, 1), truth_s=d["seconds"], stayed=d["stayed"], avg=d["avg_view"], hold_resid=d["hold_resid"],
                     hold_resid2=d.get("hold_resid2"), cuts_per_10s=round(cuts / dur * 10, 2), motion=round(float(motion), 2), still_frac=round(float(still), 3),
                     longest_still_s=round(best / 10, 1), first3_motion=round(float(first3), 2), bright=round(float(bright), 1)))
    print(rows[-1], flush=True)
json.dump(rows, open("hold_feats.json", "w"), indent=1)
