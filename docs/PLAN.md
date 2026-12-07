# Plan (game 2) - same milestones as game 1

| # | Milestone | State |
|---|---|---|
| 1 | Tools set up, disc read, font table, English letters in the font | done |
| 2 | First English scene on screen (proof) | done (captures/m3, m7) |
| 3 | Whole script translated (story, battles, menus, memory card) | done |
| 4 | Check scenes, menus, save list, log rows, r00 reinforcement scenes in PCSX2 | done |
| 5 | Title screen: English subtitle + "Translation by shadwolf-labs" (title2/title3.dat) | done |
| 6 | Picture words: name captions (e.g. Kazan's), banners, cards, recaps, tutorial pages | done |
| 7 | Movie subtitles (moviesubs.py addresses to re-find) + English for the opening credits | done |
| 8 | Battle radio subtitles (battlesubs.py addresses) | done |
| 9 | Voice check, memory check of battle files | done |
| 10 | User reviews (two scenes per viewing), fixes | done (review rounds 1-2, battle clips re-heard) |
| 11 | xdelta patch v1.0, GitHub release (ask first) | done: v1.0 (first-press edition) |

## User decisions (2026-12-04)
1. English title: **"Counterattack of the Dark Nebula Empire"**.
2. New names in docs/GLOSSARY.md: **approved as they are**.
3. KAME.INF filler space: **approved** ("do what you need to do to make it work").
4. Patch: **support every edition**. Redump lists two, both 4,698,701,824 bytes:
   - first-press (Shokai Genteiban) SLPS-25161: CRC 0B5E8719 (our copy)
   - regular SLPS-25162: CRC AB5E708A, MD5 e73431f3b0ee95e63d6e666a5567fcc9
   One xdelta per edition. The regular edition's patch needs that disc image to build and test: waiting on
   the user (milestone 11).
5. Repo: **shadwolf-labs/yamato2-ps2-en** (push only when the user says so).
