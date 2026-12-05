# Translation brief (story text) - for helpers and for reference

Game: *Uchuu Senkan Yamato: Ankoku Seidan Teikoku no Gyakushuu* (PS2, 2005), second of the PS2 trilogy; its
story retells the 1980 film *Be Forever Yamato* (the Dark Nebula Empire occupies Earth with a heavy nucleon
bomb; the Yamato, hidden at the asteroid Icarus, flies to the enemy's home system; Sasha / Mio). Game 1's
translation (../Game 1/script/en/*.json) is the approved model for style. Work folder: this project
(`C:\Users\Tim\Downloads\claude\Yamato PS2\Game 2`).

**Only write your own `script\en\<chapter>.json` file(s).** No git, no emulators, no disc builds, don't edit
tools or other files, and don't touch ../Game 1.

## What to translate
- List the messages still to do: `python -X utf8 -I tools\todo.py b02` (KEY, TAB, Japanese; " / " = a line
  break in the Japanese, which you don't need to keep).
- Read them in scene order with speakers: `python -X utf8 -I tools\scene_text.py b02` (KEY, [speaker] when
  known, Japanese, English if already done). Lines marked "= KEY" belong to another file: skip them.
  The speaker comes from the scene script; when it is missing, work it out from the context.
- Speaker-name messages ("古代：") are already translated (script/en/names.json, game1.json): don't redo them.

## Output format
`script\en\<chapter>.json`, UTF-8, a JSON object: `"_scene": "one-line summary of the chapter"`, then
`"KEY": "English"` for every key that todo.py lists for your chapter. If the file exists already (b00.json),
keep its entries and add yours. Escape `"` inside strings as `\"`. Lines wrap by themselves: don't add `\n`.

## Fit (checked by `python -X utf8 -I tools\fit.py script\en\b02.json`; run it and fix every problem)
- The dialogue box shows at most **5 lines** of about 38-42 letters (after the speaker's name on line 1).
  Rephrase rather than overflow. Most lines are far shorter: keep the English about as long as the Japanese.
- Only plain ASCII: A-Z a-z 0-9 space . , ' " ! ? - : ; ( ) & % / * + = and so on. No curly quotes, no em
  dash, no ellipsis character (write "..."), no accents (Barzel, not Barzél). Game button icons such as
  {Circle} {Cross} {Triangle} {Square} {L} {R} may be kept where the Japanese has them.

## Style (as game 1)
- ‼ = "!!", ⁉ = "!?", …… / … = "...", ── / 一一 = "--" or rephrase; 『X』 ship names = italics are impossible:
  write the name plainly (the Yukikaze, the Andromeda). Keep stammers and trailing dots where they carry tone.
- Natural, concise, period-appropriate English; keep each character's voice: Kodai earnest and commanding,
  Shima steady, Sado gruff ("*hic*"), Tokugawa fatherly, Sanada calm and technical, Kazan cold and arrogant,
  Alphon courteous, Sasha/Mio youthful and gentle, enemy officers stiff and formal.
- **Analyzer's lines (and anything the game writes in katakana for a robot or computer) in ALL CAPS.**
- There is no Star Blazers dub of *Be Forever*: translate the Japanese faithfully; where a line is a famous
  film line, a natural, recognisable rendering is fine.
- Forms of address follow the Japanese: -さん = "Mr." (Mr. Sanada, Mr. Tokugawa); -君 = plain name; 先生 for
  Sado = "Dr. Sado"; 艦長 = "Captain"; 兄さん = "brother"; 総統 = "Leader"; 閣下 = "Your Excellency"
  (聖総統閣下 = "His Holiness"); 司令 = "Commander"; 長官 = "Commander" (EDF); 隊長 = "Chief"/"Captain"/
  "Lieutenant" by context. 少尉 = Lieutenant (Alphon). Japanese name order with given name first only when the
  Japanese gives the full name (Susumu Kodai, Mio Sanada).
- Units: 宇宙キロ etc. as "space km" only if needed; numbers in figures ("15,000"); 第一艦橋 "First Bridge".

## Names and terms
Use docs\GLOSSARY.md (game 1's names plus "Names new in game 2"). Main ones: Susumu Kodai, Yuki Mori, Shima,
Sanada, Tokugawa, Aihara, Nambu, Ota, Dr. Sado, Analyzer, Mii-kun (the cat), Mamoru Kodai, Starsha, Sasha,
Mio (Mio Sanada), Tochiro (Toshiro Oyama), Yamazaki, Commander Yamanami, Kitano, Yamamoto, Sakamoto, Shiina,
Konoma, Azuma, Roger, Munakata, Captain Hijikata, Admiral Barzel, Dessler (Leader Dessler), Taran; enemy:
Dark Nebula Empire, the Holy Leader, Kazan (Supreme Commander), Alphon, Miyoz, Commodore Grotas, Gunon,
Gorba, the Pleiades, the Galiades, Dezarium. Terms: heavy nucleon bomb, Icarus (Base), the dark nebula,
Wave-Motion Gun, Diffusion Wave-Motion Gun, Wave-Motion Engine, warp, supercharger, HWVD, Cosmo Tiger,
Space Cavalry, the EDF (Earth Defense Force), Earth Occupation Forces, partisans, Cosmo DNA, the Comet Empire,
instant matter transporter, Andromeda, Yukikaze. Countdown captions: "Only N days remain".
A name not in the glossary: romanize simply from the katakana, and list it in your report.

## When done
Run fit.py until it reports 0 problems, and `tools\todo.py <chapter>` until it lists nothing for your
chapters. Report briefly: messages translated, new names you had to romanize, any lines you were unsure of
(key, Japanese, your choice), anything odd in the Japanese (a misread kanji in the dump is possible: the
font table was built automatically; guess from context and mention it).
