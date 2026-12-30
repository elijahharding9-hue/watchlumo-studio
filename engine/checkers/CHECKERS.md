# WatchLumo checkers (built 23 Dec 2026, owner: "make them systems... train them all night")

Two reviewer systems that are NOT the writer/builder, so the work never grades itself:
- **SCRIPT_CHECK.md** - scores a script (title + first line hook, second beat, curiosity chain, relatable moments, facts, escalation/play-along, payoff, loop, pace, rules), rewrites the weak lines, and a second fresh reviewer re-scores. Loop until it stops improving (max 3).
- **SHOT_CHECK.md** - checks the shot plan BEFORE building (frame 1, one idea per place with motion inside, shot sizes, reaction after every reveal, motivated camera, visual language, staging), and is the checklist for the fresh-eyes frame review AFTER building.

## Where they sit in every build
1. Script draft -> SCRIPT CHECK loop (agent, general-purpose, reads SCRIPT_CHECK.md) -> owner sees only the final script + title.
2. Owner OKs script -> voice -> shot plan (BEATS list) -> SHOT CHECK on the plan (agent) -> fix plan -> build.
3. autocheck.py (0 issues) -> motion_check.py on the render (fix FIRST3_SLOW / LONG_STILL) -> contact sheet -> fresh-eyes reviewer with SHOT_CHECK.md as the checklist (2-3 rounds) -> render.
4. Before posting: record the checker's predicted STAYED % and AVG VIEW % for the video in predictions.json (with the post date).

## How they keep getting better (the loop)
- **Daily check (scheduled task, NOT in the owner's chat):** pull per-video stats (vidIQ channel_analytics by video, or Windsor youtube) for videos posted 2-3 days ago; compare with predictions.json; append to data/truth.json; for every big miss (off by more than ~5 points stayed or ~15 points avg view) write one line in the Calibration log on why, and change a rule only when the same pattern shows up twice. Re-run eval.py on the blind set after any rule change so a fix doesn't break what already works.
- **Weekly (Sunday research task):** add what's breaking out on Shorts/TikTok that week as candidate rules (marked "untested" until our own data agrees).
- **Owner feedback:** every fix the owner asks for becomes a SHOT CHECK rule or test case.

## Training results so far (23 Dec 2026 night)
- Data: 33 posted Shorts with scripts + real numbers (data/truth.json), 13 first frames (data/f1).
- Script HOOK prediction vs real stayed-to-watch (rank correlation, blind reviewer): v1 generic internet rules -0.09 -> v3 channel-learned rules +0.65 (names removed). HOLD from script alone stayed near 0: hold is mostly pictures and pacing, so it belongs to SHOT CHECK.
- Frame 1 prediction vs real stayed: v1 +0.14 -> v2 +0.64 (in-sample).
- HOLD from the finished video (motion_check.py, 14 videos): motion in the first 3 s predicts length-adjusted avg view at rho +0.66 (bootstrap: positive 99% of the time); overall motion +0.50; longest still stretch -0.40. So hold is checked on the render, not the script.
- Forward predictions for the 16 videos scheduled 23-31 Dec are in data/predictions.json (made before any of them posted).
- HOLDOUT (11 Shorts the rules never saw, titles only): hook rho +0.05, so on its own the hook score is NOT a reliable forecast across topics. Its strength is choosing the best of several titles/first lines for the same video. Stayed predictions are now shrunk halfway to the channel average.
- Honest caveat: these are in-sample; the forward test (16 scheduled videos scored before posting, data/forward_predictions.json) is the real test.

## Files
- SCRIPT_CHECK.md, SHOT_CHECK.md - the rulebooks (with calibration logs)
- motion_check.py - measured pacing check on any mp4
- eval.py - scores a blind round against the real numbers (python3 eval.py data/roundN_scores.json)
- data/truth.json - every measured video: script, length, views, stayed %, avg view %, length-adjusted residuals
- data/blind_scripts.md + blind_key.json - the blind test set; data/f1/ - first-frame test set
- data/forward_scripts.md, forward_index.json, forward_predictions.json - predictions made before posting

## Daily check task prompt (to create once the owner confirms the time)
You are the WatchLumo DAILY CHECKER TRAINER. Read-only on the channel: never build, voice, schedule, post or reply. Attach elijahharding9-hue/watchlumo-studio (add_repo, access push) and pull main. Read engine/checkers/CHECKERS.md, SCRIPT_CHECK.md, SHOT_CHECK.md and engine/checkers/data/forward_index.json + forward_predictions.json + predictions.json.
1. Get per-video YouTube stats for the last 35 days: vidIQ vidiq_channel_analytics (channel UCzejUhr-YNqRjNcxZeXGPuA, dimensions video, metrics views, engagedViews, averageViewPercentage, averageViewDuration, likes, shares, subscribersGained; 5 credits) if vidiq_balance >= 10, else Windsor youtube get_data last_28d. Map IDs to titles with vidiq_user_videos or HISTORY.md.
2. For every video posted 2+ days ago that has a prediction and isn't in data/truth.json yet: stayed % = engagedViews/views; add it (with its script from jobs/) to data/truth.json; recompute the length-adjusted residuals.
3. Compare prediction vs real. For misses bigger than 5 points stayed or 15 points avg view, write one dated line in the right Calibration log (SCRIPT_CHECK.md or SHOT_CHECK.md) saying what the rule got wrong. Change a rule only when the same miss pattern appears twice; after a change, run python3 engine/checkers/eval.py on the blind set with a fresh reviewer to make sure the hook correlation did not drop.
4. Commit and push. Send one short PushNotification: how many predictions were right, the biggest surprise, any rule changed.

## Forward test
- 2026-12-24 (daily check): 0 of 17 forward predictions have real numbers yet. The first one (Whale, posted 23 Dec 18:30) is checked from 25 Dec. The rank correlation will be recorded here once 6+ have numbers.
- 2026-12-25 (daily check): still 0 of 20 forward predictions with real numbers. Whale (posted 23 Dec 18:30) is the only one due, but Windsor's YouTube data has no rows at all for 23-25 Dec yet (YouTube Analytics lags about 2-3 days), so it carries over to the next run. Latest video in the data: 22 Dec. Dog + Santa (24 Dec) become due on 26-27 Dec.
- 2026-12-26 (daily check): 1 of 21 forward predictions now has real numbers: Whale (posted 23 Dec) stayed 51.8 vs 55.0 predicted, avg view 83.8 vs 86 predicted; both within tolerance. Windsor data runs only to 23 Dec, so Dog + Santa (24 Dec) carry over. Rank correlation needs 6+; not computed yet. Note (Metricool 2026 study, 799K videos): views keep arriving for days after posting, so view counts at 2-3 days are early; our ratios (stayed %, avg view %) are read then and may still drift a little.
- 2026-12-27 (daily check): 3 forward predictions now have real numbers. Dog (24 Dec): stayed 59.6 vs 54.2 predicted (MISS, +5.4), avg view 87.4 vs 83 (hit). Santa (24 Dec): stayed 54.7 vs 53.2 (hit), avg view 108.6 vs 87 (MISS, +21.6). Running total: stayed within 5 points on 2 of 3; avg view within 15 on 2 of 3. Windsor data runs to 24 Dec, so Crabs + Mind (25 Dec) and later carry over. Rank correlation needs 6+; not computed yet.
- 2026-12-28 (daily check): 4 forward predictions now have real numbers. Crabs (25 Dec): stayed 62.6 vs 55.2 predicted (MISS, +7.4), avg view 89.2 vs 76 (hit). Running total: stayed within 5 points on 2 of 4 (both misses were under-predictions of true animal/place titles, so SCRIPT_CHECK item 1 got a new rule; blind re-test round 4 hook rho +0.76 vs +0.65 before, kept); avg view within 15 on 3 of 4. Mind (25 Dec 18:30) shows 0 views in Windsor (lag), carried over; Windsor data runs to 25 Dec. Rank correlation needs 6+; not computed yet. Caveat on round 4: the rulebook's calibration log names some posted titles, so the blind test is not perfectly clean.
- 2026-12-29 (daily check): 6 forward predictions now have real numbers (new: Moon Leaving stayed 46.0 vs 55.8 MISS -9.8, avg view 76.7 vs 78.5 hit; Off Switch stayed 52.8 vs 53.5 hit, avg view 86.7 vs 76.5 hit). FIRST FORWARD TEST SCORE (n=6, Spearman): predicted vs actual STAYED rho -0.26; predicted vs actual AVG VIEW rho +0.14. Honest read: so far the checker cannot rank videos by stayed % on new videos (worse than chance in direction, though n=6 is far too small to be sure: p=0.62). Mean stayed error 4.7 points vs 4.4 for just guessing 54 every time, so it is not beating the flat guess yet. Stayed within 5 points: 3 of 6; avg view within 15: 5 of 6 (mean error 8.9). Its 3 stayed misses split both ways: two true animal/place titles under-rated (Dog, Crabs; rule added 28 Dec) and one familiar-fact title over-rated (Moon Leaving). The predictions here were all made before the 28 Dec rule change, so the next batch (spiders onward) is the first fair test of it. Mind (25 Dec 18:30) still has 0 views in Windsor after 4 days; it may never have gone public. Spiders (27 Dec 18:30) not in the data yet.
- 2026-12-30 (daily check): 7 forward predictions now have real numbers (new: Spiders stayed 55.2 vs 54.5 hit, avg view 69.3 vs 80 hit). Forward score (n=7, Spearman): predicted vs actual STAYED rho -0.18 (was -0.26); AVG VIEW rho +0.14 (unchanged). Stayed within 5 points: 4 of 7 (mean error 4.1 vs 3.9 for a flat guess of 54, so still not beating the flat guess); avg view within 15: 6 of 7 (mean error 9.2). Honest read: the checker gets the level about right but still cannot rank new videos. Cold Star + Say Yes (28 Dec) are next once Windsor catches up (data runs to 27 Dec); Mind (25 Dec) still 0 views.
