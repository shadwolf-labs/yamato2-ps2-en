# Progress (game 2)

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
