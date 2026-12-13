# Progress (game 2)

## 2026-12-13 (release 1.3, asked by the user)
- User checked the narration lines in PCSX2 (play copy captures/pcsx2_play: sound and controller on, PINE off; made
  from captures/pcsx2, settings as game 1's play copy) and approved. tools/release.py 1.3: patch 114.3 MB; applied to the
  Redump image it gives the translated disc exactly (CRC32 29D8406F, MD5 6631f1247966443ea9f15eb859e7a272); test_j.iso
  is that disc. README 1.3. Pushed and published as v1.3 on GitHub.
- Next: the cast messages and the after-clearing title narration are still not seen on screen (need a cleared save).

## 2026-12-13 (narration subtitles and dialogue logs, from game 1's report docs/prompt_for_game2_3_narration.md there)
- Found: voice clips the game plays with no text on screen. Voices start only through script command 0x63 (the
  program calls the voice start $17A200 from nowhere else). Every play command of N01 (file 93) and F00 (file 25)
  in every scene file scanned (a one-off scan, same method as game 1's narr_usage.py): N01 has 67
  clips, 37 played; F00's 13 clips play on the title screens and in Extras.
- Transcribed (Whisper large-v2, CPU: the graphics card was busy with another session): F00 0-10 = cast messages
  (Extras), F00 11 = title-screen narration (seen playing live: captures/narr/title, value 0x90e), F00 12 = the
  after-clearing title's narration; N01 0, 2, 4 = chapter 0 prologue (N01 2 seen playing over an empty
  starfield, captures/narr/ng2); N01 50-53, 59-61 = the memory-mission narration, already shown as the English
  story cards uen/story20-26 (no line, as in game 1); the other 27 played N01 clips: Whisper hears only its stock
  phrases (no speech; steady loud sound: probably effects).
- Done: tools/narrsubs.py ported (game 2 addresses: object alloc $14C7D0, memset
  $19D854, voice busy -0x5258(gp), owner $1D17B0), hooked into battlesubs.py / moviesubs.py as in game 1 (the
  name-clash check included). tools/narr_make.py -> script/narration.json: 16 clips, 69 lines (title/Extras at
  y 8, story at y 80). Program block assembles.
- Dialogue logs: tools/logmap.py got game 1's second pass: 144 more rows linked (1,685 of 1,813), none changed
  (checked against the old map); every log row with Japanese now has English (the last one, b06_m "うむ......").
- First build and voice check were stopped for low memory (other sessions ran Whisper); redone at the user's go-ahead.
- Checked in PCSX2 on test_j.iso: title screen (F00 11, lines at the very top, a clear gap above "SPACE
  BATTLESHIP YAMATO": captures/narr/t2/sheet.jpg, t3/tops.png); chapter 0 opening after New Game (N01 0 and 2
  over the starfield: captures/narr/c0/sheet0-1.jpg); b00_03_s by a jump disc (N01 4 under the Skip All bar:
  captures/narr/c3/sheet.jpg). The movie after the title narration (REM_15) already had subtitles for the
  same words: the title lines now use the movie's wording.
- Voice check (Whisper + voice separation + voice detection) of the 27 doubtful N01 clips: no speech in any
  (empty, or Whisper's stock phrases / a 0.4-0.6 s loop): not subtitled.
- Not seen on screen: the cast messages (Extras is not on a fresh game's title menu; same code and position as
  the title line), the after-clearing title (F00 12). test_j.iso rebuilt normally, isocheck OK.
- Next: the user's review of the lines (script/narration.json; English in tools/narr_make.py); then ask about a
  1.3 release.

## 2026-12-12 (final 1.2 disc rebuilt, asked by the user)
- Finished: python -X utf8 tools/release.py 1.2 rebuilt the final translated disc as test_j.iso (CRC32 2C90B87C,
  MD5 b1a6a6c53c424c47ca72f7196d3f4f0e: identical to the published 1.2) and the patch in work/release (114.3 MB).
- Next: unchanged (the user's look at the Formation tab in play).

## 2026-12-12 (cleanup after 1.2, asked by the user)
- Deleted (~7.8 GB): test_j.iso (rebuild: python -X utf8 tools/build.py test_j.iso), work/build, work/release
  (patch is on GitHub), every captures folder except pcsx2, all PCSX2 save states (made from test discs), scratch files.
  Kept: the original .iso, work/disc, work/audio, captures/pcsx2.

## 2026-12-12 (release 1.2, asked by the user)
- Finished: tools/release.py 1.2: patch 114.3 MB; applied to the Redump image it gives the translated disc exactly
  (CRC32 2C90B87C, MD5 b1a6a6c53c424c47ca72f7196d3f4f0e). Release disc boots to the English title
  (captures/rel12/title.png). README 1.2. Pushed and published as v1.2 on GitHub.
- Still not seen on screen: the Formation tab and the Comm Report sender line (memory checks only).
- Next: the user's look at the Formation tab in play; games 1 and 3 have the same gap.

## 2026-12-12 (battle menu aligned with games 1-3, user's list)
- Finished: 補給 / 撤退と回収 = "Resupply\nRecall" (user, for overflow); the Wave-Motion Gun warning says "can't be
  used"; game 1's short-label space fix ported (build.py HARD_SHORT/SHORT_SPACES, entext {_}) for dat/sp[abcd]NN.dat.
  Memory check in a battle (captures/b5/sat.ee): "Resupply / Recall", the new warning, "Unit_1", "Flagship",
  "Unit_1,_ship_2,_sunk!!" (_ = blank letter record). test_j.iso rebuilt normally, isocheck OK.
- Didn't work: a screenshot of the Comm Report and the Formation menu. Every jumped battle (stage:1, newgame:1,
  newgame:12 Saturn) loads the map and mission banner but has no ships, so the main menu never opens and no
  Comm Report comes. jump.py's script/map pairing was one off (fixed: script N+1 with map N), that wasn't it.
  Details and the next lead (dat/default.dat, the fleet setup in sbattle.dat) in NOTES.md.
- For the user: a memory-card save just before any space battle (copied into the project, not taken from
  their PCSX2 folder) would give the screenshot at once.

## 2026-12-12 (battle Formation menu, user's report from game 3)
- Finished: the battle main menu's Formation tab was still Japanese (user's game 3 screenshot, ../Game 3/issue;
  game 2 has the same battle files). The 7 lines per battle file we thought were never shown (formation names,
  Resupply / Retreat & Recall, "can't fire the Wave-Motion Gun in this formation", Unit 3-5) had pointers the
  catalogue missed (lone table words). tools/catalog.py lone_words finds them: 126 messages (7 x 18 files)
  placed, nothing else changed, 0 messages left without a pointer. English was already in the script (game 1's).
- Checked: memory dump in a battle (captures/form12): the menu's pointers give "Wing / Multi / Tandem / Solid",
  "Wedge / Wall / Line / Hexagon", "Resupply / Retreat&Recall", "The Wave-Motion Gun can't be fired in the current
  formation.", Unit 1-5. Not yet seen on screen (no automated way into a battle with ships, NOTES.md).
- Learned: jump.py stage:N pairs each script with the wrong map (one off), hence the shipless battles; new test
  option newgame:N (NOTES.md "Battle flow and test jumps").
- Same gap in games 1 and 3 (both list these 7 lines as unplaced): game 3's catalog.py needs the same pass.
- test_j.iso rebuilt normally (no jump).
- Next: the user decides whether to release 1.2 (and fix games 1/3); a look at the Formation tab in their play.

## 2026-12-08 (release 1.1, asked by the user)
- Finished: "SPACE BATTLESHIP YAMATO" in English above the ヤマト logo on the title screen (both title screens),
  as game 1 has it (the user's game 1 request had not been carried over; DECISIONS 23). Seen in PCSX2 on the
  release disc (captures/rel11/title.png); README screenshot replaced. Release 1.1 (tools/release.py 1.1):
  patch 113.1 MB, applied to the Redump image it gives the translated disc exactly (CRC32 26C668AE, MD5
  e092241835aa9e3079ecaa099bb6a6d4). Pushed and published as v1.1 on GitHub.
- Learned: the title sheets are almost full; the line had to be squeezed (12 px at 88 %). Free space left: NOTES.md.
- Not seen: the after-clearing title screen (title3), which gets the same edit (atlas preview checked only).
- Next: unchanged (fixes the user finds in play; the SLPS-25162 patch if they get that image).
- Cleanup afterwards (~6.1 GB): test_j.iso, work/build, work/release (patch is on GitHub), captures t11/rel11.
  Kept: the original .iso, work/disc, work/audio, captures/pcsx2.

## 2026-12-07 (cleanup after release, approved by the user)
- Deleted (~7.8 GB): test_j.iso (rebuild: python -X utf8 tools/build.py test_j.iso), work/build, work/release
  (patch is on GitHub), work/review, every captures folder except pcsx2, the Kotoba-Whisper model, scratch files.
  Kept: the original .iso, work/disc, work/audio, captures/pcsx2, the large-v2/v3 models.

## 2026-12-07 (release 1.0, asked by the user)
- Finished: tools/release.py + tools/vcdiff.py (copied from game 3, title and Redump MD5 changed) built the release
  disc without test switches and made the patch work/release/...(Shokai Genteiban) [English 1.0].xdelta, 113.1 MB;
  applied to the Redump image it gives the translated disc exactly (CRC32 5EFB4D23, MD5
  c1b3b3c5c889c9c8a3fc4ef46271e820). Release disc boots in PCSX2 (captures/rel10: logo, opening with English
  credits). README.md with three screenshots. Pushed to shadwolf-labs/yamato2-ps2-en, release v1.0.
- Not covered: the regular edition SLPS-25162 (needs that disc image); README says the patch is for SLPS-25161.
- Next: a 1.1 if the user finds anything in play; the SLPS-25162 patch if they get that image.

## 2026-12-07 (battle radio clips re-heard, asked by the user)
- Finished: all 56 battle radio clips new to game 2 run through two speech models (large-v2, large-v3; clips padded
  with 0.5 s of silence). Both agree with our English on the 49 already subtitled: no change. The 7 with no
  English are now in script/battlevoices.tsv: E00_228 飛行開始! "Begin flight!"; E00_253 停止だ! "Stop!" (large-v3
  heard テスト!, but its neighbours E00_252/254 are stop orders); E03_274/278/287/293 機雷に接触しました "We've touched
  a mine"; E03_289 機雷を発見! "Mine spotted!". test_j.iso rebuilt, isocheck OK.
- Also fixed: REM_12 "All right! It worked!" and "Charge!" had been swallowed by a comment in ff7edae; restored
  (110 movie subtitles).
- Learned: Kotoba-Whisper v2.0 (faster-whisper format) segfaults in Purfview's faster-whisper-xxl on GPU and CPU.
  Running the three models together ran the PC out of memory: run one model at a time.
- Next: hear the battle radio with real voices in a playthrough (the 7 new lines included).

## 2026-12-06 (ear-check page)
**Finished**
- tools/earreview.py set up for game 2 (same page as game 1): work/review/index.html, 7 movie moments
  (REM_11, REM_12, SCEN_G, SCEN_I x2, SCEN_J, SCEN_K) with the clip, the question, our English and what the
  computer heard, answer buttons and "Copy my answers". Clips checked: picture and sound present.

- Item 1 answered by the user: REM_11 (Battle of Saturn) ends with Hijikata's "...Kodai!" then Kodai shouting
  "Hijikata-san!" (heard by the computer as "kijigasasutaa"), twice (0:23, 0:38). Re-heard with large-v3 at
  float32 (the default float16 fails on this GPU: cuBLAS NOT_SUPPORTED) for better timings; subtitles now
  "The fate of Earth rests on your shoulders." / "Kodai!" / "Hijikata!" x2 (user: "Mr." doesn't fit the yell; DECISIONS 21). test_j.iso rebuilt, isocheck OK;
  not yet seen playing in PCSX2 (REM_11 plays in memory mission d04).

- Item 2 answered by the user: REM_12 at 0:35 is the evade order, now "Turn about! Evasive action!"
  (反転開始! 回避運動!). User's rule: countdowns one number at a time (DECISIONS 22): REM_12 and SCEN_H split
  (REM_12's numbers found on a voice-only track, -ff_voc mdx_kim2: a steady 1 s count). Seen in PCSX2 with
  the opening swapped for REM_12 (captures/m10/r12/sheet_a.png, sheet_b.png): 9 to 1, Fire!, Warp!, the evade
  line. test_j.iso rebuilt normally afterwards, isocheck OK.
- b07 "7...1...9...2..." and b08 "...15... 20... ...25" (story text boxes, one message each): left whole,
  user confirmed.

- Items 3-7 answered (REVIEW_LOG.md round 1); SCEN_G and SCEN_I fixed; test_j.iso rebuilt, isocheck OK.
- Disk cleanup (user's request): deleted work/build, jump_files (both remade by each build), work/frames
  (credit-roll measuring, done), work/g1voice, captures/m3, boot, font (~2.8 GB). The build still works.
- Found: 7 battle radio clips new to game 2 have no English (E00_228, E00_253, E03_274/278/287/289/293).
- Review round 2 (tools/earreview.py ROUND 2, work/review/index.html): 6 movie items, 56 battle clips, 4 names.
- Learned: the graphics card is shared with other sessions; Whisper on the explosion-heavy SCEN_I loops.
  Cut the speech out of the voice-only track (-ff_voc mdx_kim2 --ff_dump) and run it on the CPU
  (--device cpu --compute_type int8 --vad_filter False): that found the missing pilot lines.

**Next** the user's round 2 answers; then play-through, SLPS-25162 patch, release (ask first).

## 2026-12-05 (picture sweep, asked by the user)
**Finished**
- Every texture of every picture file (.vrm/.pac) drawn after translation and looked at (tools/sweep.py;
  captures/sweep 45 pages, captures/sweep_new 18 pages for 8-bit pictures the first pass misread as noise).
- Fixed the Japanese still drawn: Game Over glow line (space and ground combat), the ground-combat Game Over
  line itself, ground-combat HUD words OPTIONS / Covering / NEXT (DECISIONS 20). Preview
  captures/sweep_fix; test_j.iso rebuilt, isocheck OK, all six changed pictures found on the disc and no old
  Japanese copy left. Not seen on screen: Game Over needs a lost battle, the HUD words are drawn by code.

**Learned**
- Many "32-bit" entries are 8-bit swizzled pictures (2W x 2H) rather than packed 4-bit ones: sweep.py picks
  the reading with the least pixel noise.
- Japanese kept on purpose: scenery (sake bottles, wall signs, Okita's plaque), logos, copyright (DECISIONS 20).

**Next** unchanged: play-through + ear check, SLPS-25162 patch, release (ask first). In the play-through,
look at the Game Over screens and the ground-combat HUD.

## 2026-12-05 (overnight, unattended)
**Finished** (all on the test disc; "seen" = checked in PCSX2 screenshots)
- Title screen: English subtitle, menu words, OPTIONS, "Translation by shadwolf-labs" (seen).
- Picture words (227): fleet, results, factory, save/load/carry-over (seen), game over, battle HUD ("Missile",
  seen), star maps, extras (scene titles and voice cast). Skip box "Go to Save Screen" no longer wraps (seen).
- Training manual pages (10, seen), mission-order banners (18, seen in training), narration cards for the
  memory missions (7, seen), reinforcement cards (99, seen r00_002), "story so far" recap pages (23, preview
  only: they show on the load screen once a save exists).

**Learned**
- Game 2's banners are one line cut into three strips drawn side by side (tools/banners2.py notes).
- 92 of the 99 reinforcement pages are byte-identical to game 1's: their English was reused.

**Didn't work / open**
- Reinforcement cards: where the card's two halves meet (middle of the body text), a letter can lose a few
  pixels (e.g. "Yukikaze" in r00_002). Copying edge pixels did not help; game 1 uses the same code. Minor;
  for the user's review.
- Names to confirm (DECISIONS.md 11): Commodore Sargrass, Holy Leader Scaldart, Sada, the Black Fleet.

**Finished later the same night (movies)**
- Movie subtitles: 94 lines over 12 movies (script/movies.json from tools/movies_src.py), drawn by the
  game like game 1 (no re-encoding). Seen in PCSX2 on the opening; the game returns to the title after.
- Trailer (SCEN_Y02) title caption in the top bar. The opening theme song is not subtitled (rule).
- Opening staff crawl (SCEN_OPB): English scrolls in the black bar with the Japanese (seen).
- Ending staff roll (SCEN_K, 2 min after the last scene): every line in English, one black box per block
  of lines so the pictures beside the cast stay visible; synced in PCSX2 (picture is 3 frames ahead of our
  counter: measured and corrected), last still frame in English too (captures/m9/kroll2/sheet.png).

**Learned (movies)**
- SCEN_K is 640x360 (letterboxed), not 640x480. Its roll moves 1.511 px a frame from frame 4200 and stops
  at 10641 (decoded-movie frames).
- Test switch: YM_MOVIESWAP=SCEN_K YM_SUBTEST=SCEN_K=SCEN_OPB makes the opening play another movie with its
  subtitles (test discs only).

**For the user to check by ear** (transcripts marked `# ?` in tools/movies_src.py): REM_11 last line;
SCEN_G "Chief of Staff!" and "Commander, never mind me... Yuki..."; SCEN_I repeated line; SCEN_J second
line; SCEN_K first line. Two garbled lines (REM_12 at 35.8 s, part of SCEN_I) were left out. Ending-roll
staff readings new to game 2 (Cel Painting, Cel Special Effects, Backgrounds) are guesses from the kanji.

**Finished later (pictures, battle radio)**
- Battle radio subtitles ported (925 clips: 876 from game 1 by identical audio, 49 new ones transcribed);
  addresses found by matching game 1's code; the subtitle shows in the battle help line (test line seen in
  PCSX2, help text comes back). Every key checked against game 2's battle voice tables.
- Story captions uen/trp_b* (7: Miyoz, Galiades, Kazan, midway base, Grotas, prison camp, Gorba) in
  English; Kazan's seen in PCSX2.
- Ground-combat help pages (7 pages: controls and the mansion "Caution" page) in English; seen in PCSX2.
- Ground-combat floor maps (mansion, sewer): "You are here" and the mansion's address; seen in PCSX2.
- Carry-over screen (Carry Over on the title menu, game 1's clear data): heading, game 1's subtitle,
  column words; three long game 1 chapter titles shortened to fit its list; seen in PCSX2.
- Full build (no jump) passes the disc check and boots: title, carry-over question, chapter title seen;
  memory heap ends at $1E21000 (limit $1F00000).

**Didn't work / open**
- Battle radio: not yet seen with a real voice in a real battle (jumps land in story scenes first; the
  training only uses its own voice file). Worth a look in the user's playthrough.
- Jumping straight into some mid-chapter scenes (b07_01_h, b07_02_b, b10_05_b) stalls on a black or still
  screen on the test disc. The untranslated game jumped the same way stalls identically
  (captures/m8/jaj): a limit of the jump tool, not the translation.
- Place cards uen/area_b* kept (they already have the game's English line), as in game 1.

- Fixed: the FORMAT heading (memory card screens) looked doubled ("FFORMATT"): its three layers were drawn
  at different letter sizes and the glow layer was still Japanese. Now one size, glow in English; same fix
  for the CARRY OVER heading (seen in PCSX2, captures/scr/fmt).
- Battle jumps (jump.py stage:N) ported to game 2's tables (+0xD1C scripts, +0x1028 maps). They start the
  chapter (story in English, seen for chapters 1 and 3), but after the save screen the chapter starts
  again: no battle reached this way yet.
- Still Japanese, as in game 1: 4 battle-file lines with no pointer found (formation names ウィング隊形...,
  補給 / 撤退と回収, "can't use the Wave-Motion Gun in this formation"). Possibly never shown; worth
  noting if they appear in the playthrough.

**Next**
- Full build and a play-through check of a story chapter; the user's ear check of the uncertain lines;
  the regular-edition patch (needs the SLPS-25162 image); release patch (ask first).

## 2026-12-04
**Finished**
- Project set up from game 1 (rules, tools, private PCSX2 copy on port 28126, hidden desktop).
- Disc mapped; font table built and corrected; English letters added to the font.
- Whole script in English (4,525 messages): game 1's English reused where the Japanese is identical; the
  story chapters b00-b13 and memory missions d04/d05 translated by seven helpers; battle text, battle and
  fleet menus, results, star maps, memory card, ground-combat menus translated by me. fit.py: story clean.
- Full English test disc (test_j.iso, jumping to b02_00_h) builds, passes isocheck and plays: Kazan's
  speech scene shows correct English (captures/m7/kazan_sheet.png).

**Learned**
- The disc is full; KAME.INF filler gives room (NOTES.md).
- A stale omake.dat reference covers title2.dat: ignored (tools/game.py STALE).
- Some Japanese text starts off-screen (negative x).
- The kanji table had look-alike errors (帰/滞, 工/正, 仕/仟, 四/圏 ...); fixed from helpers' reports.

**Didn't work / open**
- Many menu lines are wider than the Japanese (fit.py warnings: star-map names, ground-combat room names,
  hmenu_he help lines with ↓): need checking on screen, shorten where they overflow.
- Log rows: 1,457 of 1,813 matched to scenes; 25 squeezed a lot.

**Next**
- Check menus, save list, star map, ground-combat screens and the r00 reinforcement scenes in PCSX2.
- Title screen, picture captions, movie subtitles, battle radio subtitles (PLAN milestones 5-8).
- User answered all five decisions (PLAN.md). Still needed from the user: the regular edition
  (SLPS-25162) disc image, to make and test its patch.
