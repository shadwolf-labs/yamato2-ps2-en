# Decisions taken while working unattended (game 2)

Game 1's decisions (../Game 1/docs/DECISIONS.md) carry over unless listed here. Each says how to reverse it.

1. **KAME.INF filler space used for grown archives.** The disc is full; KAME.INF is filler never read by the
   program. Reverse: none possible without shrinking text; ask the user to confirm (see PLAN).
2. **Proposed English title "Counterattack of the Dark Nebula Empire"** (暗黒星団帝国の逆襲), used in the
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
