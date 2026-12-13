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

## Title screen (tools/title2.py; checked in PCSX2 2026-12-04, captures/title/run3)
- dat/title2.dat + vrm/taitoru2.vrm (normal) and dat/title3.dat + vrm/taitoru3.vrm (after clearing; its
  subtitle is game 3's 二重銀河の崩壊). Same packets in another order: edits match packets by (TBP, UV).
- Atlases: vrm entries 0/1/2/4 = GS 0x1AC0/0x1B40/0x1BC0/0x1CC0 (packed 4-bit 256x256, as game 1); entry 3
  = 0x1C40 (lightning); entry 15 = 0x2740, a true 4-bit 256x166 picture holding the subtitle as two halves:
  uv (2,2)-(252,80) at screen x 70-320 and (4,86)-(254,164) at x 320-570, y 158-236, three layers.
- Menu items (solid layer / glow layer, centred on 0): はじめから 1ac0 (2,142) / 1b40 (130,130); つづきから
  1ac0 (2,166) / 1b40 (130,158); オプション 1ac0 (20,190) / 1b40 (130,188); 前作データ 1b40 (1,149) /
  (1,175); おまけ 3 pieces 1ac0 (122,168),(238,2),(122,144) / 1b40 (2,86),(50,86),(28,86); 訓練 1b40
  (112,84),(112,60) / 1ac0 (196,206),(226,206). Unused on screen: 総設定, 原作 (1b40), 松本零士 and
  バンダイビジュアル (1bc0). Sampling reads one texel past a rect: keep new rects 2+ px from other pictures.
- Copyright line y 395-413: (c) 1ac0 (192,236) at x 161 and 279, 東北新社 1bc0 (94,236), BANDAI 1bc0
  (2,200), 2005 1bc0 (102,200). Options screen header オプション: 1cc0 (110,62)-(202,78).
- ヤマト logo: 1ac0 pieces drawn at x 260-522, y 41-179. Free picture space left (after 1.1): 1cc0 x 84..254
  rows 163..170 only; 1bc0 x 124..166 rows 216..234. English series line: 1cc0 (84,145) 170x16, drawn x 306-476 y 24.

## Movie player and subtitles (tools/moviesubs.py, ported 2026-12-05)
- Path table at $63F520 (0x40 per entry): 0 SCEN_OPB, 1-5 SCEN_G-K, 6-10 REM_08-12, 11 REM_15, 12 SCEN_Y02,
  13-20 game 3's movies (SCEN_OPC, SCEN_L-R: not on this disc). Movie number DAT_0064fb4c, frame packet A
  DAT_0064fb60 (+0x1C300 = B).
- FUN_0017b280 plays a movie (game 1 FUN_001618d0), FUN_0017b8e0 the player (game 1 FUN_00161f30). Hooks:
  `jal 0x17c720` at $17B92C (start), `jal 0x17b8a8` at $17BBFC (frame DMA kick).
- Game data ends at $65B700 (heap start in the start-up code $10006C/$100074, newlib sbrk pointer $64418C);
  our block goes at $65B740. Heap end in dumps during the opening movie and a scene: $1E00000 (limit
  $1F00000): ~1 MB margin, as in game 1 (captures/mem1).
- Movie sound: 48 kHz stereo PCM (as game 1); 13 movies, 16 minutes (work/audio/movies).

## Battle radio subtitles (tools/battlesubs.py, ported 2026-12-05)
- Voice files: file table slot 25 = F00, 26-29 = E00-E03 (as game 1). Voice start FUN_0017a200 (game 1
  $1609C8), called from the script command 0x63 at $17A364 and $17A44C. Voice globals: busy -0x5258(gp),
  sector -0x50B4(gp) = $64FB3C, file -0x50B0(gp) = $64FB40 (gp = $654BF0): watch:64fb3c in tools/run.py.
- One main loop ($1739D8: `lw v0, -0x5368(gp)` = frame packet pointer, before the END tag); game 1 had three.
- Message objects: pool $21AD60, 128 x 0x140 bytes, same fields as game 1; the battle help line is slot 1
  (x 0x2E0, y 0x1840; flags 3 when shown, 1 while a dialogue box is up). Letter cache add/release
  $14C838/$14CAE0; upload list $1ACA40.
- Every clip of E00-E03 (2,252) appears as (sector, count) in dat/sbattle.dat's voice tables; a clip starts
  with one zero frame at the start of its sector. 2,172 clips are byte-identical to game 1's.
- Checked in PCSX2 (training battle, test line poked at BSTATE+24): shown in the help line, the help text
  comes back. Not yet seen with a real voice clip (the training's first step locks the command menu).

## Story captions and ground-combat pages (2026-12-05)
- uen/trp_b*.vrm: plain 4-bit 256x128, palette 0 white .. 13 black, 14 background. Scenes draw one 506-px
  caption at x 66-572, y 310-370 from texels (2,2)-(258,62) + (0,66)-(252,126), plus a shadow copy 2 px
  up-left (tools/trpcaps.py). trp_b02a and uen/area_b*.vrm carry the game's own English line.
- uen/hmm*.vrm (ground combat, game 2 only): packed 4-bit sheets 256x256 in pairs, drawn at x 62-316 and
  316-570, y 95-349 (overlays at x 58-566). Grid pages: text 14 brightest .. 4, background 2, grid 3/6/12/13
  every 10 px; overlays: 0 brightest .. 13, 14 see-through (tools/hmmpages.py). Scenes: b01_27-31_b
  (controls), b07_62_b (Caution), maps hmm02_0 (b07_02_b, black when jumped to directly) and hmm03_0
  (b10_05_b).

## Battle Formation menu (fixed 2026-12-12)
- The 7 battle-file lines once listed as "no pointer" ARE shown: the main menu's Formation tab (ウィング隊形 ...
  / 楔形陣形 ..., 補給 / 撤退と回収, "can't fire the Wave-Motion Gun in this formation", Unit 3-5). Each has a
  lone table word (or a pair) shortly before it, offset from a block base already used by 20+ messages
  (spa01: words at +0x3CB470/74, +0x3CCF50, +0x402D50, base 0x372170). tools/catalog.lone_words finds them.
- Checked by memory dump (captures/form12/battle.ee): every word + the block's address gives the English.
  In memory the block sits 0x70 bytes off from a straight copy of the file: don't compute addresses from a
  Japanese match, find the English records instead.
- Not yet seen on screen: no automated route to a space battle with ships (below).
- Short labels: game 1's HARD_SHORT fix ported (build.py; entext {_}): in battle files dat/sp[abcd]NN.dat,
  English of up to 24 characters without a line break gets its spaces as blank glyph-0 records, so the Comm
  Report sender line keeps them. Memory check (captures/b5/sat.ee): "Unit_1", "Unit_1,_ship_2,_sunk!!",
  "Flagship" (_ = blank record). Not seen on screen.

## Battle flow and test jumps (2026-12-12)
- dat/sbattle.dat stage counter = script variable 0x8B, set to 0 on New Game ("0b 00 8b 00, 0"; 0x14 = game 3's
  c-chapters; two more counters 0f:0b/0f:10 set beside it). Script = table +0xD1C [counter], map = table
  +0x1024 [counter], i.e. +0x1028 [counter-1]: script b02 goes with spb02, b01 with hm0start (ground).
  After the save screen the flow reloads 0x8B (from 0x0F, at +0x144/+0x164): patching the New Game values
  (all three, and 0f:0e) still came back with counter 1, so jump.py swaps table slots instead.
- jump.py stage:N / newgame:N now pair script N+1 with map N (the old stage:N used script N: wrong mission
  for the map). Both reach the battle (stage:1 / newgame:1 = spb02 "Destroy the pursuing fleet!!",
  newgame:12 = spd04 Saturn), but no ships appear and the main menu (Square) never opens, even after a real
  New Game. In game 3 "Organize Fleet" shows a proposal screen first; in game 2 it goes straight to the save.
  The flow runs dat/default.dat (a default fleet?) at +0x444 under conditions at +0x3F8/+0x404 (var 0x85 vs
  0x8B, var 3 bit 31) that the jumps may miss: the next thing to look at. Training is not on the title menu
  of a fresh game. A real save before a battle would avoid all this.

## Picture sweep (tools/sweep.py) and Game Over layers
- psm 0 "32-bit" entries hold one of: a true 32-bit picture, a packed 4-bit one (2W x 4H, vrm.unswizzle4) or
  an 8-bit swizzled one (2W x 2H, vrm.swz8_index, 256-colour palette): pick the reading with least noise.
- gameover.vrm / hefego.vrm: sharp "-作戦失敗-" on the 4-bit sheet 0x2040 rows 114-154 (2-px strips at
  x -124..124, y -20..20); glow on the 8-bit 0x1BC0 uv (2,2)-(252,56) at x -132..118, y -27..27. Glow pixel =
  sheet pixel + (8, -105); original glow = Gaussian blur r 3 x 1.8 of the sharp line (tools/goglow.py).
  hgameove.dat (ground combat) uses hefego.vrm, whose 0x2040 sheet is identical at those spots.
- hmenyu00.vrm (ground-combat HUD, loaded by hmenu_tl and hm0-7): オプション (1bc0 163,19-255,37), 援護中
  (1bc0 77,191-134,209), 次へ (1cc0 216,0-256,18) are cut by no packet in the disc files: drawn by code.

## Narration subtitles (tools/narrsubs.py, 2026-12-13; game 1 NOTES.md has the design)
- Voices start only from script command 0x63 (two callers of $17A200: $17A364, $17A44C). Voice-start word
  $64FB3C (sector) / $64FB40 (file): run.py watch:64fb3c (a clip at sector 0, e.g. N01 0, is not reported).
- N01.STR (file 93): 67 clips, table in each b/d scene file (b00_00_s has it); 37 played. F00.STR (file 25):
  13 clips; 0-10 cast messages (omake.dat, clip from var 0x81), 11 title2.dat, 12 title3.dat (var 0x0B, not set
  by the title script; was 11 on every boot seen).
- Text objects: alloc $14C7D0 (game 1 $1481E8), memset $19D854 ($182B54). The draw code ($10B348 in game 1)
  reads the owner (+0x130) only for flags 4/8; game 2's scenes have no system help line, so the template's
  owner is a real script thread, $1D17B0 (owner of b00_01's dialogue objects).
- Title and the first story scene have no text objects of their own (pool empty in captures/narr dumps).

