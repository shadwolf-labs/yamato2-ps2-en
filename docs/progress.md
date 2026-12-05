# Progress (game 2)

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

**Next**
- Movie subtitles and opening credits; battle radio subtitles; other small pictures (tuzuku, white, e_title,
  doiefe, trp_b, area_b, hikitugi, ranku, kuria).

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
