# Review log (game 2)

Feedback from the user's viewings: date, scenes (at most two per viewing), what to fix, status.


## 2026-12-06, round 1: movie ear check (work/review, tools/earreview.py ROUND 1)
- REM_11: Kodai shouts "Hijikata-san!" after Hijikata's "Kodai!" (0:23, 0:38). Fixed: "Hijikata!" (user: "Mr."
  doesn't fit the yell; DECISIONS 21).
- REM_12: 0:35 is the evade order (反転開始! 回避運動!). Fixed: "Turn about! Evasive action!". Countdown on one
  screen: user's rule, numbers one at a time (DECISIONS 22). Fixed (REM_12, SCEN_H); seen in PCSX2.
- SCEN_G: the shot man is the Chief of Staff; no "Yuki" in his line. Fixed: "Commander, never mind me... Go, see
  to it..." (長官、私のことより、あれを...).
- SCEN_I: pilots speak, at least two lines untranslated. Fixed: 0:04 "Leader, I'm going in first!" (隊長、お先に!),
  0:06 "You bastard!" (この野郎!). 0:41 "Shiina, you back up Sakamoto!" was a hallucination (explosion): removed.
  Other voices (0:20, 0:35-0:45) still unknown: in round 2.
- SCEN_J, SCEN_K: good as is.
- Round 2 page made: the fixes above to confirm, SCEN_I's remaining voices, 56 battle radio clips new to game 2
  (7 with no English yet), 4 names.

## 2026-12-06, round 2 answers
- REM_11: the 0:38 "Hijikata!" had no voice: removed. REM_12, SCEN_G, SCEN_I 0:00-0:18: right.
- SCEN_I 0:18-0:26 and 0:33-0:49: nothing said (explosions): no subtitles there.
- Names: not answered (kept as they are).
- Battle clips (all 56): the user hears clear Japanese but can't translate: all to be re-heard with several
  speech tools (large-v2, large-v3, Kotoba-Whisper v2.0 downloaded to Purfview's _models). First run stopped
  by Claude Code for low memory (4 of 56 clips done); restarted at the user's go-ahead 2026-12-07, one model at a time.
  Result: large-v2 and large-v3 agree with our English on all 49 "new" clips (no change needed); the 7 clips
  with no English were added (E00_228 Begin flight!, E00_253 Stop!, E03_274/278/287/293 We've touched a mine,
  E03_289 Mine spotted!). Kotoba-Whisper crashed (segfault) on GPU and CPU, not used.
