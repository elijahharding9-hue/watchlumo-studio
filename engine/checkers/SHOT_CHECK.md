# SHOT CHECK v2 (WatchLumo shot director)

Runs twice per video:
1. **Before building (shot plan):** the beat list with times, place, framing, camera move, who is acting and how. Cheap to fix here.
2. **After building (contact sheet + autocheck):** the fresh-eyes frame review uses this same playbook as its checklist.

Output: per-beat verdict (KEEP / FIX + the exact fix), a 1-10 "stops the scroll in the first second" score, a 1-10 polish score.

## Rules
1. **Frame 1 shows the claim on mute.** The single strongest image of the video, readable in under a second. What our own first frames taught us (13 posted Shorts, first frame vs share who stayed):
   - Best: ONE big, bright, friendly character or creature filling the frame with a clear expression, plus a 1-3 word label with a number ("3 HEARTS"). Also strong: a choice laid out in the frame (two envelopes, A vs B, with the amounts) and the absurd claim happening mid-action (a baby mid-fall above a man).
   - Weak: dark horror frames; busy frames (money everywhere, confetti); tiny or dim figures; abstract set-ups (stick figures "age 5 / now"); an app screen with no face; a closed door or an unfinished drawing that only sets up the premise.
   - Bright, high-contrast palette (even in the grown-up look, frame 1 must pop on a phone), at most three key things, one face, the title label, and the visual-language element (rings / circle / card) obvious. Something moves in the first half-second. The last frame matches frame 1 (loop).
2. **One idea = one place, but never a still picture.** Stay in one place for the whole idea (often 3-6 s); inside it, something must change every 1.5-2.5 s: a camera move, a character action or expression change, a prop, a card or label popping in. No near-frozen picture for 2 s (autocheck HOLD).
3. **Shot size has a job.**
   - Wide: establish a new place, show scale or consequences. Short (about 1-1.5 s), then move in.
   - Medium: action, two people interacting.
   - Close-up: emotion, realisation, the reaction to a reveal. The bigger the face, the shorter the shot can be.
   - Insert close-up: the key prop or number (card reader, clock, chart, phone). Use one for every fact or number.
   - Never two of the same framing back to back in different places.
4. **A reaction after every reveal.** Within about half a second of the reveal word, show a face reacting (or push in on one).
5. **Camera moves are motivated.** Push in on realisation or tension; pull out to reveal scale or consequences; pan or track to follow action or an eyeline; whip or fly between places. A zoom never replaces acting: if the pose and face don't tell the beat, fix the acting.
6. **The picture matches the words at that moment** (word-match pass against words.json).
7. **Staging reads instantly.** Clear silhouettes; no limbs crossing faces or landing on other heads; characters look at what matters (eyes and 3/4 turn toward the speaker or reveal); screen direction stays consistent (a thought travels from the thinker toward the listener).
8. **Visual language is consistent and always on.** Every time a thought is heard: rings. Every time we show what someone thinks: a card above that person (never above someone else). Hearing radius: the ground circle. The countdown pill. Learn it once, see it every time.
9. **Dual narrative.** The visuals add information the voice doesn't say (the PIN filling in, the clock, the chart filling, faces in the background reacting). If the picture only repeats the words, it's weaker.
10. **Text.** Labels only for the key word or number, at least 46 px, inside the safe zone (x<930, y<1480). Captions in short chunks (4 words or fewer), box at most about 75% of the width, never over faces.
11. **Grown-up look (LEARNINGS 65).** Teen/adult proportions, real skin colours, muted palette, motivated light, no kiddy props or slapstick. Realistic reactions.
12. **Faces.** Every 5-6 s or so a face with a readable emotion (faceless graphic stretches are fine if they move, under about 6 s). No face cut by the frame edge; no caption, label or card over a face.
13. **Variety of acting.** No pose + expression held over 3.5 s; no default "stomach ache" pose on repeat; poses come from the beat (frozen, hands in pocket, arms folded, hand on chest, pointing at a real thing).

14. **One continuous world (LEARNINGS 47-49).** The camera travels between places: fly, pan, track or zoom through a door/window/screen, so the viewer always knows where the new place is. No hard cut from one set to another unrelated set ("just cuts to sets" was the owner's complaint). On the contact sheet: if two neighbouring stills show different places with no travel frame between them, flag it.
15. **Cast follows the idea, not one kid.** Each place can have its own people (owner on Phone v1: "it don't have to be the boy the whole time... it can be any character"). One "you" standing in every scene for 15+ s is a flag; let other people do the action the line describes.
16. **Movement looks natural.** Walks and runs read as real gaits (side view, feet planted, arms swinging opposite the legs); no gliding, no robotic arm sway, no character sliding into place. Owner flagged weird walks twice (Say Yes, the 3D tests).

## Calibration log
- 23 Dec 04:30, RECALL TEST against the owner's real complaints on 3 rejected first cuts (Read Aloud v1, Say Yes v1, Phone v1; blind reviewer, contact sheets + scripts): it caught Read Aloud's "same scene for 5 seconds" exactly, and found real extra problems in all three (scenes not matching words, punchlines not drawn, 15 s in one room). It MISSED "just cuts to sets" (Say Yes), "it doesn't have to be the boy the whole time" (Phone) and the weird walk, because the rulebook had no rule for them. Added rules 14-16. Retest (fresh reviewer, rules only): now FAILs Say Yes on rule 14 (hard cuts bedroom -> kitchen -> street -> dining room) and Phone on rule 15 (the kid alone on screen 13.5-48.5 s), matching the owner. Walk quality can't be judged from stills: check it on a 3-5 s clip of every walk/run before the render.
- Frame-1 round 1 (v1 rule, blind): rho +0.14 vs real stayed-to-watch.
- Frame-1 round 2 (v2 rule, all video names removed, fresh reviewer): rho +0.64. In-sample (the rule was written from these 13 frames), so the real test is the forward check on new videos. The reviewer over-rated creepy/horror and busy money frames and under-rated the big friendly octopus face (the channel's best hook, 70.9%). Rule 1 rewritten from that (v2).
- HOLD (average view %) could not be predicted from scripts alone (blind rho about 0), so pacing and pictures carry it: rules 2-5 and 9 matter most for rewatch. Each new video's contact sheet + its retention afterwards are added to the data so these rules can be tested as data comes in.

- 2026-12-26 (daily check): Whale avg view 83.8% vs predicted 86: within 15, a HIT. Length-adjusted residual -3.8 (slightly below the curve). motion_check flagged FIRST3_SLOW (3.5), LOW_MOTION (median 2.76) and OPENING_SAME_PLACE (5.5 s); a small negative residual fits the motion rule (one more weak data point in its favour, not yet a test).

- 2026-12-27 (daily check): Santa avg view 108.6% vs predicted 87: MISS by +21.6 (length-adjusted residual +21.7, one of the highest we have). The prediction came from the script alone (blind script checker), which has no hold skill. The render was the fastest-cut we have measured: motion_check on media/santa.mp4 gave first-3 s motion 13.1, median 4.17, 17 places, opening place 1.8 s, 4.9 cuts per 10 s, NO flags. Dog (flags OPENING_SAME_PLACE 9.5 s, FIRST3_SLOW 4.0, LOW_MOTION 2.64) came in at 87.4% vs 83 predicted (HIT, residual +3.9) and Whale (same three flags) at residual -3.8, so the three renders line up with the motion rule: no flags = far higher hold. Lesson: avg-view predictions should be re-made from motion_check once the render exists, not left at the script guess. First miss of this kind; no rule change yet. Note: Santa also had very few likes (2 on 1.1K views), so heavy rewatching did not mean people liked it.
- 2026-12-27 (daily check): Dog avg view 87.4% vs predicted 83: HIT.

## MEASURED PACING (motion_check.py, trained 23 Dec 2026 on 14 posted Shorts)
Run `python3 engine/checkers/motion_check.py <final.mp4>` on every render before the fresh-eyes review.
- Hold (avg view %, after adjusting for length and for stayed %) went UP with motion in the first 3 seconds (rho +0.66; in 99% of bootstrap resamples it stayed positive) and with overall motion (+0.50), and DOWN with the longest near-still stretch (-0.40). Brightness helped a little (+0.42, weak).
- Targets from our best-hold videos ($1M vs Penny, Falling Baby, $1 Every Time, 10x Bigger, Tickle): first-3 s motion >= 5, median motion >= 3, no near-still stretch longer than ~1.7 s.
- A flag is a reason to look, not an automatic fail: a calm shot is fine when the line is calm, but the first 3 seconds should never be calm.
- 23 Dec: "Everyone Near You Hears Your Thoughts" (grown-up look) flags FIRST3_SLOW (3.4) and LOW_MOTION (median 1.5, our hold winners are 3-6). The grown-up look is calmer; keep its tone but add motion inside shots (camera drift, people moving in the background, props in motion). Forward test: if its avg view comes in low, this rule is confirmed.
- PLACES (added 04:10, tested against the owner's real complaints): motion_check.py also measures how long each place lasts. The first versions the owner rejected had an opening place of 5.5-6.8 s (Read Aloud v1: "the start is just the same scene for 5 seconds"; Say Yes v1) or one place held 18 s (Phone v1: "watched not even 10 seconds"). His approved rebuilds: opening place <= 4.8 s, longest <= 7 s. It flags all 3 rejected versions and none of the approved ones. Longest place vs hold: rho -0.45 (n=14). Rule: open on a place for no more than ~4.5 s; a place held over ~10 s needs a reason (one idea, with motion inside).

## Candidate rules (untested)
Not rules. Promote one only when our own numbers agree on 2+ videos. Remove after 30 days if our data never supports it.
- 2026-12-24: **No branding in frame 1.** Leading with a logo or a pitch reportedly cut view rates by 44% (Billion Dollar Boy, cited by eMarketer). To test here: never open on a channel logo, Lumo intro card or "WatchLumo presents" frame; frame 1 is the claim itself. Check our stayed % on any video that opens with a channel mark. Source: eMarketer, 13 Nov 2026, https://www.emarketer.com/content/exclusive-data--tiktok-retention-improves-practical--experience-driven-videos-hold-attention
- 2026-12-27: **Replayable 'watch it again' visuals push avg view over 100%.** Dash Social Q2 2026 Shorts data: the overall benchmark for average percentage viewed was 84.6%; wellness Shorts (routines, demos) hit 116% from replays and looping, beauty 98.6%. Over 100% comes from content people re-watch to catch a detail. To test here: shots that pack a detail too fast to take in on one watch (a fast count, a quick sequence, Santa's '90 houses in one blink') should show higher length-adjusted avg view than calm shots. Our first case: Santa 108.6% (fast cuts, fast numbers). Source: eMarketer / Dash Social, 21 Aug 2026, https://www.emarketer.com/content/emarketer-exclusive-data-shows-wellness-brands-dominate-youtube-shorts-engagement
