# Uchuu Senkan Yamato: Ankoku Seidan Teikoku no Gyakushuu (PlayStation 2) — English Translation

An English fan translation of *Uchuu Senkan Yamato: Ankoku Seidan Teikoku no Gyakushuu* (宇宙戦艦ヤマト 暗黒星団帝国の逆襲,
"Space Battleship Yamato: Counterattack of the Dark Nebula Empire", Bandai / BEC, 2005, SLPS-25161) for the Sony
PlayStation 2, by **shadwolf-labs**. The second game of the PS2 trilogy, adapting the film *Be Forever Yamato*.

**Current version: 1.3** (13 December 2026). Download it from [Releases](../../releases/latest).

## Screenshots

![Title screen](screenshots/title.png)
![In-game dialogue](screenshots/dialogue.png)
![A movie with English subtitles](screenshots/movie_subtitles.png)

## Translated

- All story dialogue and the dialogue history screen
- Narration the game speaks with no text on screen (the title screen, the opening of chapter 0) and the
  voice cast's messages in the extras: English lines at the top of the screen, timed to the voice
- Menus, battle and system text: fleet organization, battle menus and help lines, comm reports, ground combat,
  mission briefings, save/load and carry-over screens, the extras
- Pictures with Japanese text, redrawn in English: the title screen ("Counterattack of the Dark Nebula Empire",
  with "Space Battleship Yamato" above the logo),
  scene captions and character introductions, "story so far" recap pages, reinforcement cards, mission banners,
  training manual pages, memory-mission narration cards, ground-combat help pages and floor maps, Game Over screens
- English subtitles for every voiced story movie and for the battle radio voices (songs are not subtitled)
- English staff credits over the opening movie
- "Translation by shadwolf-labs" on the title screen

Names follow the Japanese original (Kodai, Sada, Sasha, the Holy Leader Scaldart ...); Dessler and the
"Cosmo DNA" follow the Star Blazers dub. The same choices as the shadwolf-labs translations of the other PS2 games.

## Patching

The patch applies to the Redump image of the first-press limited edition (Shokai Genteiban, SLPS-25161):

| Your copy (Redump) | Patch |
|---|---|
| `Uchuu Senkan Yamato - Ankoku Seidan Teikoku no Gyakushuu (Japan) (Shokai Genteiban).iso` | `Uchuu.Senkan.Yamato.-.Ankoku.Seidan.Teikoku.no.Gyakushuu.Japan.Shokai.Genteiban.English.1.3.xdelta` |

Apply it with [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher) or another xdelta patcher. The
patch refuses a file that is not the right image.

Checksums of the `.iso` before patching (Redump):

| Size | CRC32 | MD5 | SHA-1 |
|---|---|---|---|
| 4,698,701,824 | 0B5E8719 | 1f1587540760b0ef964c464fd199d6ee | 15a9e55fe3edc446e224fb22fe3502ab1dcb2c0c |

After patching: see the release's `README.txt` for the checksums of the patched `.iso`.

The regular edition (SLPS-25162) is a different image and is not supported by this patch.

The patched game is meant to run on a real PlayStation 2 (burned disc or the usual loaders); it was tested in
PCSX2.

## Known limitations

- Some Japanese is left on purpose, as in the other games: the 宇宙戦艦ヤマト logo, the copyright line, drawn
  sound effects, and signs painted into the 3D scenery.

Reports are welcome in [Issues](../../issues).

## Building from source

The tools in [`tools/`](tools/) rebuild the translation from your own copy of the game (Python 3, Pillow,
numpy). No game data is included in this repository. Put the Redump `.iso` in the project folder, extract the
disc files to `work/disc` (`tools/ps2/disc_extract.py`), then `python -X utf8 tools/release.py VERSION` builds
the translated disc and makes the patch in `work/release/`. [`NOTES.md`](NOTES.md) lists this game's formats and
addresses.

## Credits

Translation and hacking: shadwolf-labs.
Fonts: DejaVu (see `tools/from_ps1/fonts/LICENSE_DEJAVU`).
*Uchuu Senkan Yamato* © Tohokushinsha / Bandai Visual / Bandai 2005. This is an unofficial fan project, not
affiliated with the rights holders. Please own the original game.

## Version history

- **1.3** (2026-12-13): English for the narration voiced with no text on screen (title screen, chapter 0
  opening) and for the voice cast's messages in the extras; dialogue history: more rows use the scene's own English.
- **1.2** (2026-12-12): the battle menu's Formation tab in English (formation names, Resupply / Recall,
  the Wave-Motion Gun formation warning, unit labels); spaces kept in short battle labels (Comm Report sender line).
- **1.1** (2026-12-08): "Space Battleship Yamato" in English on the title screen, above the logo.
- **1.0** (2026-12-07): first release.
