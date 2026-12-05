# Technical notes - game 2 (SLPS-25161)

Same BEC engine as game 1: read ../Game 1/NOTES.md for the formats. Only what differs is here.

## Disc
- Redump "Uchuu Senkan Yamato - Ankoku Seidan Teikoku no Gyakushuu (Japan) (Shokai Genteiban)": CRC 0B5E8719,
  MD5 1f1587540760b0ef964c464fd199d6ee, SHA-1 15a9e55fe3edc446e224fb22fe3502ab1dcb2c0c (checked against the
  libretro Redump dat). The regular edition SLPS-25162 has other hashes.
- The disc is full (2,294,288 sectors). KAME.INF (sector 3412, 1.6 GB of filler, never named by the program)
  gives up sectors at its end for archives that grow (tools/ps2/isopatch.py `pad=`; tools/game.py PAD).
  Tested: archives are found by name, so moving them is safe.

## Program (SLPS_251.61)
- Loads at $100000, ends $65B700, gp = $654BF0. Ghidra export in out/ghidra/export.
- File table at $513010, 100-byte slots; archive number = slot: 0,1,2,11,20 = DATA00/01/02/11/20; 60-73 =
  DATAB00-13; 88/89 = DATAD04/05; 90 = DATAR01; 91 = DATAA01 (tools/game.py ARCH). It also lists DATAC and
  VOICE2 files (game 3's) that aren't on this disc.

## Font
- vrm/fonto00.fnt: DATA00 sector 6, 152 sectors, 1,729 glyphs, pixel levels 0-5. 0-293 as game 1;
  294-304 = 〈 〉 α β Ⅷ Ⅸ Ⅰ Ⅱ Ⅲ Ⅳ Ⅶ; kanji from 305.
- Glyph table: tools/glyphmap.py (game 1 matches, then tools/glyph_fixes.tsv). Some kanji exist twice; a
  wrong reading shows only in our Japanese dumps, never in the game. tools/glyphword.py WORD:INDEX finds the
  glyph number behind a word; tools/glyphctx.py N shows messages using glyph N.
- English letters: 107 cells (55 empty placeholders + 52 unused kanji), tools/enfont.py.

## Scripts and files
- Scene player dat/scena.dat: DATA00 sector 3060, 16 sectors, 735 entries, scene variable 0x8B
  (tools/jump.py). Boot script dat/system.dat: title entry at +0x1C0 = "dat/title2.dat".
- Story groups: b00-b13 (DATAB00-13), a01 training (DATAA01), d04/d05 memory missions (DATAD04/05), r00_*
  (DATAR01). bNN_m = dialogue log. Scene suffixes h/f/s/b/m.
- Speakers: 0B 00 82 00 = text index, 0B 00 87 00 = name index, table from "28 02 vv 00 table".
- A stale reference at DATA00 +0x5D8EC names dat/omake.dat at sector 674 (the real one is at 1671); it
  covers title2.dat and is ignored (tools/game.py STALE).
- Some Japanese lines start left of the screen edge (negative x, e.g. b00_m:c100): entext.py writes positions
  as 32-bit words.

## Movies and voices
- Movies: REM_08-12, REM_15, SCEN_G-K, SCEN_OPB (opening, burned-in staff credits), SCEN_Y02.
- Voices: VOICE (A01, E00-E03, F00, R01), VOICE1 (B00-B13, D04, D05, N01).
