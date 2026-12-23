# Title scores: "Everyone near you hears your thoughts" (75 s, posts Thu 31 Dec 19:00 UK)
Checker: SCRIPT_CHECK v3, HOOK = TITLE + FIRST LINE. Scored 23 Dec 2026.
First line (the same for every title): "Whatever you just thought... everyone near you heard it."

Method: the hook score is used only to **rank titles for this one video**. The holdout test says that is where it works best, and that it is not a forecast across topics. Stayed % = 54 + 0.5 x (raw guess - 54). Our channel: mean 53.7, SD 5.2.
Evidence weights used: a big specific number in the title (+5 on 33 videos, robust in 98% of splits; +2.5 on all 44); a "What if" title (-2 to -3, holds in 81% of splits); a true claim beats a made-up what-if; an over-familiar idea needs a fresh, specific angle; nothing in the title should just repeat the first line.
Fit: display width counts the emoji as about 2 characters. Up to about 50 is safe on one line.

| Rank | Title | Hook (0-100) | Raw stayed | **Predicted stayed (shrunk)** | Width | One line? | True to video? |
|---|---|---|---|---|---|---|---|
| 1 | T3: You Have 6,000 Thoughts A Day. Today Everyone Hears Them 😳 | **78** | 59 | **56.5%** | ~59 | NO, the end gets cut ("...Everyone Hea…") | Yes, with two small notes (below) |
| 2 | T5: 10 Steps. 24 Hours. Everyone Hears Your Thoughts 😳 | **74** | 57 | **55.5%** | ~51 | YES (the only one that fits safely) | Yes, "10 Steps" limits "Everyone" |
| 3 | T2: Everyone Within 10 Steps Can Hear Your Thoughts For 24 Hours 😳 | **66** | 55 | **54.5%** | ~63 | NO, "For 24 Hours" gets cut | Yes, the most exact of the five |
| 4 | T4: For 24 Hours, Everyone Near You Hears Every Thought 😳 | **61** | 53 | **53.5%** | ~54 | Borderline (the emoji may drop) | Yes |
| 5 | T1: What If Everyone Near You Could Hear Your Thoughts? 😳 | **52** | 50 | **52.0%** | ~54 | Borderline (the emoji may drop) | Yes |

## Why, one line each
- **T3 (78):** It is the only title with a big number about scale (6,000) and the only one that makes a true claim. That turns "one thought overheard" into "all 6,000 of them", which raises the stakes and makes them personal and scary. It also adds a second hook that the first line doesn't repeat: the title gives the scale, then the line lands the gut-punch. It loses points for being two sentences, which take longer to read, and for running too long for one line.
- **T5 (74):** It opens with two specific numbers and reads like the rules of a game, which sets up "let's see how long you last". It is short and punchy and fits on one line. Its numbers are small and specific, though, not big scale ones, and they repeat what line two says straight after.
- **T2 (66):** This is the same information as T5, but it is wordy and runs to about 63 characters, so "24 Hours" gets cut in the feed. Line two then says almost the same words, so nothing in the first two seconds is new.
- **T4 (61):** Its only number is "24 hours", the most common time frame there is and not striking. The first line then repeats "everyone near you" almost word for word, so title and line one carry one hook, not two. The idea itself is a familiar trope and gets no fresh angle here.
- **T1 (52):** It is a "What if" question (penalised in our data), has no number, frames the idea as made-up, and repeats the first line word for word. This is the weakest pattern our data shows.

## Truth / clickbait check
- None of the five promises something the video doesn't deliver.
- **T3 notes:** (1) "6,000 thoughts a day" comes from one 2020 brain-scan study, which counted roughly 6,200 "thought transitions" a day. The script hedges it ("scientists think") but the title states it flat. That is acceptable because the video says the hedge out loud, but don't push it any further (no "Science Says"). (2) "Everyone Hears Them" stretches the rule a bit, since in the video only people within ten steps can hear. The first line says "everyone near you", so the spirit matches.
- T1, T2, T4 and T5 match the premise exactly.

## Pick
- **Winner: T3, trimmed so it fits on one line.** Suggested wording: **"6,000 Thoughts A Day. Today Everyone Hears Yours 😳"** (48 characters plus the emoji, about 50 wide). It keeps everything that made T3 win. The number now comes first, so it survives any cut, and "Yours" keeps it personal. Dropping "You Have" costs nothing; if anything, "you" in the opening line scored slightly negative in our data. If the owner wants T3 word for word, it still ranks first, but it will lose "Hears Them" in the feed.
- **Runner-up for the A/B test: T5** ("10 Steps. 24 Hours. Everyone Hears Your Thoughts 😳").
- Why this pair is a good test: it puts one big true scale number (T3) against small numbers presented as game rules (T5). Both are statements, so it is a clean test of the "big specific number" rule, the rule with the most evidence behind it. The result should go back into the calibration log.

## Confidence
Low to moderate. The predictions run from 52.0 to 56.5, which is less than one SD (5.2) of our real stayed numbers. Across topics, the holdout test was no better than chance (rho +0.05). The ranking is the useful part, not the exact numbers, and that is why an A/B test is worth running. Frame 1 also decides a lot of the stayed rate, and this file does not score it.
