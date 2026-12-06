# WatchLumo week plan (owner-approved 5 Dec 2026). OVERRIDES CLAUDE.md where they differ.

Usage resets every **Saturday 9pm UK**. Last week it ran out on Wednesday. The plan exists so it lasts all 7 days.

## Rhythm
**UPDATE 6 Dec 2026: automation is OFF; the owner asks for each video in chat and posts himself or approves a vidIQ schedule. See HANDOFF.md.**
- **2 videos a day** (owner chose this on 5 Dec 2026). Automatic runs at **10:23** (post about **13:00**) and **15:23** (post about **18:00**) UK, YouTube + TikTok in one vidIQ draft. The owner still says yes to each post.
- **Saturday 9pm planning chat** (owner + Claude, live): stats check, pitch ideas, owner picks about 12, scripts written and OK'd, then put in `QUEUE.md`.
- **Saturday daytime**: no building. Post anything left in the queue.

## What each automatic run does
1. Skip step 1 (topic research) and step 1a's long analysis. Only refresh the LEARNINGS scoreboard if it hasn't been done today.
2. Take the TOP script in `QUEUE.md` marked `APPROVED`. Use it word for word (no rewrite). Then remove it from the queue.
3. If `QUEUE.md` has no approved script: write ONE short script (150-180 words, HOOK RULE below) for the `NEXT TOPIC` (or the next of the owner's picks), save it to QUEUE.md, send it to the owner with SendUserMessage ("Here's the script for today's video, OK to make it?"), and end the turn. Build it only if he says yes in that session. Do not write a second version unless he asks.
4. Build in the **Stickadox look** (`engine/sx.py`, copy `engine/strong.py`). **60-80 seconds (owner: keep them short)**, **35-45 shots**, reuse existing sets. Voice: **Daniel `8GmsjNWRZ3Rk8VmRpvBZ`** (owner, 6 Dec: "that voice is better" after hearing both on Bones; replaces Brady J), eleven_v4, ONE generation.
5. Checks, kept light: one contact sheet, ONE reviewer subagent pass, one round of fixes, then render. No second review loop.
6. Upload, draft (YouTube + TikTok, same time), send the mp4 + "Post it?".

## Usage brakes
If the owner says usage is past these lines (or a run hits a usage error), drop to **1 video a day** until the reset:
Sun 20% · Mon 35% · Tue 50% · Wed 65% · Thu 80% · Fri 90%.

## Rules that save usage
- One video = one fresh chat. Never build two videos or test a new style in one chat.
- No experiments (new styles, other channels) Sunday-Thursday.
- Never delete a video before 24 hours.

## Style (locked)
LOOK TRIAL (owner, 6 Dec 2026): the next few videos use the STICKMAN MARKER style (`engine/juliane.py`, LEARNINGS rule 28) instead of Look 2.0, to see how it performs. Compare views / stayed % against the Look 2.0 videos before deciding. Owner after Lightning 7 Times (6 Dec): "this style is better than the other style" - stickman is the preferred look; Look 2.0 only if he asks.
SAY "MOM", NEVER "MUM" (owner, 5 Dec). HOOK RULE (owner, 5 Dec): line 1 must grab instantly: the craziest image or claim, mid-action, no build-up and no "Not A. Not B. X." opener. Scripts about 150-180 words. NO "Day three / Day seven" markers (owner, 5 Dec: "out of nowhere day 3... so bad"): scenes flow straight into each other.
"What if YOU ___ [big number]?", day-by-day mini-scenes, a hero moment, a twist, and a CHOICE ending ("Would you keep it or take the cure? 👇") for comments. Best performers: 1,000,000x Stronger (TikTok 3,276 views, 133 likes; YouTube 60% stayed), Gravity Off 5 Seconds (TikTok 2,304).
