# Decisions taken while working unattended (game 2)

Game 1's decisions (../Game 1/docs/DECISIONS.md) carry over unless listed here. Each says how to reverse it.

1. **KAME.INF filler space used for grown archives.** The disc is full; KAME.INF is filler never read by the
   program. Approved by the user 2026-12-04.
2. **Proposed English title "Counterattack of the Dark Nebula Empire"** (暗黒星団帝国の逆襲), approved by the user 2026-12-04; used in the
   carry-over and memory-card messages. Reverse: replace the phrase in script/en/menus.json and mceed.json.
3. **Game 1's English reused for identical Japanese** (tools/reuse_game1.py -> script/en/game1.json, 1,358
   messages). Reverse: delete game1.json and translate those messages fresh.
4. **Story translated by seven helper agents** following docs/translation_brief.md, one chapter set each,
   then checked with fit.py and todo.py. Reverse: retranslate the chapter files.
5. **New names** (glossary "Names new in game 2" and the table of terms chosen): romanized from the katakana
   or taken from the film's usual English. Reverse: edit GLOSSARY.md and search-replace in script/en.
6. **Memory-mission Hijikata is "Admiral Hijikata"** (his rank there), "Mr. Hijikata" for 土方さん.
7. **Menu icons ▶, {L}{1} etc. left as the game's own glyphs** (not translated). Reverse: none needed.
8. **Glyph-table fixes** (tools/glyph_fixes.tsv) from context; affect only our dumps, not the game.
9. **Title-screen words** (title2.py): 前作データ = "Carry Over" (as game 1's carry-over messages), おまけ =
   "Extras", 訓練 = "Training"; the after-clearing screen's subtitle (game 3's 二重銀河の崩壊) = "Collapse of the
   Double Galaxy". Reverse: edit MENU / SCREENS in tools/title2.py.
10. **Battle "Missile"** fills the four letter cells of ミサイル: "M|is|si|le", stretched to fill each cell
   (picwords option `fill`); the sheets have no room for a whole word. Reverse: script/pictures/battle.tsv.
11. **Name spellings chosen for pictures**: Sada (佐渡's cast entry), Holy Leader Scaldart, Commodore Sargrass
   (サーグラス准将, recap page arasuc04; not in the dialogue), the Black Fleet (黒色艦隊), heavy nucleon bomb.
   Reverse: edit script/pictures/*.tsv / *.json and GLOSSARY.md.
12. **Mission banners** reworded to match the fleet screen's victory conditions; "space jammers" for
   空間干渉装置 (as in battle). Reverse: TEXT in tools/banners2.py.
13. **Picture text kept in script/pictures/** (story.json, recaps.json, engu.tsv) instead of inside the
   tools as in game 1, so game 3 can reuse the tools. Reverse: none needed.
14. **Drawn sound effects left in Japanese** (katakana effect lettering in scene pictures, e.g. uen/doiefe0h.vrm
   エッ, ポ, クイン): as in game 1, they are part of the artwork. Reverse: add entries to a picture table.

## 15. Battle radio subtitles: game 1's English, by identical clip (2026-12-05, unattended)
Game 2's battle voice files E00-E03 keep 2,172 of game 1's clips byte for byte; their English is taken from
game 1's script/battlevoices.tsv (work/bv_port.py) and placed at game 2's positions (every one checked
against the voice tables in game 2's dat/sbattle.dat). Same rule as game 1: orders and chatter are
subtitled, radio reports are not (they open the Comm Report window with text). 80 clips are new in game 2:
49 orders/item/mine lines got English (Whisper transcripts, work/audio/bvnew; to check by ear), E01's new
report clips none, and 7 unclear clips none (E00_228, E00_253, E03_274/278/287/289/293).
Reverse: delete rows from script/battlevoices.tsv, or build with YM_BATTLESUBS=0 (no battle subtitles).

## 16. Story captions uen/trp_b*.vrm in English (2026-12-05, unattended)
Unlike game 1's location captions, seven of game 2's (enemy commanders, ships, bases, "25 minutes later")
have no English line, so they are redrawn in English (tools/trpcaps.py; game 1's crew-caption style).
trp_b02a ("Asteroid Belt") and the place cards uen/area_b*.vrm already carry the game's own English line:
kept, as in game 1. Wording: 第二特務艦隊司令 "Second Special Fleet Commander", ウラリア式制圧自動惑星
"Uralia-type automated subjugation planet", 25分後―捕虜収容施設内部 "25 minutes later: inside the prison camp".
Seen in PCSX2: Kazan's caption (b02_00_h). Reverse: remove ("trpcaps", ...) from STEPS in tools/build.py.

## 17. Ground-combat help pages in English (2026-12-05, unattended)
uen/hmm00_0-5 (controls) and hmm02_1 (Caution, Alphon's mansion) redrawn by tools/hmmpages.py: the Japanese
is removed and the grid rebuilt under it; English in DejaVu Sans Bold, headings Bold Oblique. Button marks
kept as symbols (L2, R1, △, □) like the Japanese. Seen in PCSX2 (b01_28_b, b01_30_b).
Reverse: remove ("hmmpages", ...) from STEPS in tools/build.py.

## 18. Carry-over screen (2026-12-05, unattended)
dat/prevdata.dat's pictures (vrm/kuriab00, kuriac00; loaded at GS 0x21C0 so picwords missed them) by
tools/prevdata.py: heading 前作データ = "CARRY OVER" (decision 9), game 1's subtitle = "Reminiscences of
Iscandar" under the kept 宇宙戦艦ヤマト logo, column words and Start/End tags as on the load screen.
Three game 1 chapter titles shortened to fit this list (script/en/game1.json): "Ruins of the Mother Planet",
"Destroy Fifth Planet Astal", "Rainbow Cluster Air Battle". Help line セーブしたいデータを選択 (literally "the
data you want to save") = "Select the save data to carry over." Seen in PCSX2 (captures/scr/carry2).
Reverse: remove ("prevdata", ...) from STEPS in tools/build.py; restore the three titles / the help line.

## 19. Ground-combat floor maps (2026-12-05, unattended)
uen/hmm02_0 (mansion) and hmm03_0 (sewer), tools/hmmpages.py MAPS: 現在地 = "You are here" (red, on the
pointer line); the mansion's address = "Earth Federation Government, Far East District / Interior
Minister's Residence / Metropolis Ward 42, B-13" (glossary: 内務長官 = the Interior Minister). 2F/1F/B1/
Sewer/EXIT were already English. Jumping to the map scenes stalls, so they were checked by making b01_30_b
load each map (test switch YM_HMMSWAP): captures/m8/map7, map8. Reverse: empty MAPS.

## 20. Picture sweep leftovers (2026-12-05)
A full sweep of every texture of every .vrm/.pac after the build's picture steps (tools/sweep.py, contact
sheets in captures/sweep, captures/sweep_new) found Japanese still drawn in three places; fixed:
- Game Over glow: the soft "-作戦失敗-" line behind the sharp one (8-bit picture 0x1BC0 of gameover.vrm and
  hefego.vrm) is redrawn from the English sharp line (tools/goglow.py). Reverse: remove ("goglow", ...) from STEPS.
- Ground-combat Game Over (dat/hgameove.dat, vrm/hefego.vrm): sharp line and the four single pieces, same
  English as the space Game Over (script/pictures/hgameove.tsv). Reverse: delete that file.
- Ground-combat HUD sheet hmenyu00.vrm: オプション = "OPTIONS", 援護中 = "Covering", △次へ = "△ NEXT"
  (script/pictures/hmenu_go.tsv). No packet on the disc cuts these: the program draws them itself, so not
  seen on screen yet. Reverse: delete that file.
Kept as scenery (painted into 3D rooms, like game 1's kept props): the sake bottles/crates 大酒 (em01400),
wall signs 第一 安全 "Safety First" and 南部重工業 "Nanbu Heavy Industries" (em01200/em01300), the 沖田十三
name on Okita's plaque (em02100/em02500; its English lines are already the game's), the 宇宙戦艦ヤマト logos,
the title screen's unused 総設定/原作 pieces and the copyright line, doiefe sound effects (14). Reverse:
add specs for them (they are ordinary 8-bit textures: a tool like goglow.py would be needed).

21. **Kodai's dying-moment shouts in REM_11 are plain "Hijikata!"** (2026-12-06, user's choice): he says
"Hijikata-san!" as the Andromeda blows up, and "Mr." doesn't fit a desperate yell. Only these two movie
shouts; elsewhere -さん stays "Mr." (decision 6, GLOSSARY). Reverse: tools/movies_src.py REM_11, rerun it, rebuild.

22. **Spoken countdowns show one number at a time** (2026-12-06, user's rule, for every game): never a whole
"9, 8, 7..." in one subtitle; each number appears as it is said. Done for REM_12 (9...1, Fire!) and SCEN_H
(4...1). The only other number runs on the disc are story text boxes (b07 "7...1...9...2..." code read off a note,
b08 "...15... 20... ...25 of them!!" missile count): one Japanese message each, shown whole the same way in
Japanese; left as they are (user confirmed 2026-12-06). Reverse: tools/movies_src.py, rerun it, rebuild.

23. **English series title on the title screen** (2026-12-08, user's request, as game 1): "SPACE BATTLESHIP
YAMATO" in a small line centred above the ヤマト logo (x 391, y 24); the Japanese logo stays. Room for it: the
right "(c)" and "BANDAI" of the copyright line are now one piece (original pixels, in the unused
バンダイビジュアル spot), so the right "(c)" packet draws the line. The free picture band is 170 px wide, so the
line is DejaVu Sans Bold 12 px squeezed to 88 % (game 1: 13 px). Released as 1.1. Reverse/move: SERIES block in
tools/title2.py (SERIES_X/SERIES_Y; drop the block to remove it).

24. **Battle Formation menu wording** (2026-12-12, user's choices, aligned with games 1-3): 補給 / 撤退と回収 =
"Resupply / Recall" (user: "Retreat & Recall" risks overflowing); 現在のフォーメーションでは波動砲を使用することが
できません = "The Wave-Motion Gun can't be used / in the current formation." ("used" = 使用, as the help line "The
Wave-Motion Gun can be used."). Short battle labels get hard spaces (game 1's HARD_SHORT, NOTES.md). Reverse:
script/en/game1.json spa01:3ccf60, battle2.json spa01:402d60; HARD_SHORT = 0 in tools/build.py.

25. **Narration and cast messages subtitled at the top of the screen** (2026-12-13, unattended, as game 1's
user choice): title-screen narrations (F00 11, 12) and Extras cast messages (F00 0-10) at y 8, the chapter 0
prologue narration (N01 0, 2, 4) at y 80. Memory-mission narration not subtitled (story cards show it). Cast
names as the Extras cast list. Reverse: edit EN in tools/narr_make.py and rerun it, or build with
YM_NARRSUBS=0 (no narration lines).
26. **Dialogue-log second matching pass** (2026-12-13, from game 1): 144 log rows now take the scene line's
English instead of their own row translation. Reverse: remove the second pass in tools/logmap.py, rerun it.

