# Yamato PS2 (game 2) translation - project guide

English fan translation of the Japanese PS2 game *Uchuu Senkan Yamato: Ankoku Seidan Teikoku no Gyakushuu*
(Bandai/BEC 2005, SLPS-25161, first-press edition), second of the PS2 trilogy (adapts *Be Forever Yamato*).
Translation only, not a port: it stays a PS2 game, released as an xdelta patch. Done exactly the way game 1
was (../Game 1: read its CLAUDE.md, NOTES.md and docs/ for every rule and method; don't edit that folder).
Game 3 (../Game 3) comes later: keep tools reusable; don't touch that folder yet.

## The user
- Not a programmer. Plain English, explain any jargon. Short reports; say clearly what you need from them.
- Decisions: the options, what each means for the game, and a recommendation with reasons.
- When they must do something: one step at a time, wait for them to confirm.
- Never claim something works without proof (screenshots, test runs, memory checks); say what is a guess.
- Ask before anything that can't be undone (deleting, pushing to GitHub, publishing).

## Ground rules
- Never modify, move or rename the .iso. Work on copies; every test disc is a new file (reuse test_j.iso).
- Only translation-related changes. Must work on a real PS2 (burned disc and usual loaders): no
  emulator-only tricks; respect PS2 memory, timing and disc-reading limits.
- Wording: Star Blazers dub where a scene matches; Dessler; "Cosmo DNA"; "Only N days remain"; names and terms
  from docs/GLOSSARY.md (start: game 1's glossary). Subtitle all speech, not songs; no theme-song title card.
  Don't move subtitles; black box behind ours if they overlap the game's captions.
- "Translation by shadwolf-labs" on the title screen. Reviews: at most two scenes per viewing, a group's pending
  fixes reviewed together, jumps/states for each scene, feedback in REVIEW_LOG.md.
- PCSX2 automation stays invisible: hidden desktop "yamato2_capture", screenshots of the emulator window only,
  never take focus. Use only the private copy in captures\pcsx2 (PINE port 28126). Never touch
  D:\pcsx2-v2.0.2-windows-x64-Qt, the user's PCSX2 settings in Documents, game 1's PCSX2 copy, nor the
  Headhunter or PS1 project folders (copy, don't edit).
- Git: user shadwolf-labs, 344594856+shadwolf-labs@users.noreply.github.com. Commit after each working step.
  Never commit game data or anything extracted from it (work/, extracted/, captures/, out/, test discs, xlsx).
- Release: xdelta patch against the Redump image (Shokai Genteiban), repo name to confirm with the user
  (proposed shadwolf-labs/yamato2-ps2-en), v1.0.

## Every task
- At the end of every task, update docs/progress.md (finished, learned, didn't work, next step) without being asked.
- Working unattended: don't stop to ask. Take the option most consistent with docs/PLAN.md, the user's
  decisions (game 1's carry over unless they say otherwise) and game 1's DECISIONS.md, log it in
  docs/DECISIONS.md with how to reverse it, note anything only the user can decide in docs/progress.md,
  and move on (work around a blocker or switch to another task rather than halting).

## Folder layout
- `NOTES.md` technical findings (formats, addresses: game 2's differ from game 1's). Read first.
  `docs/PLAN.md` milestones + open decisions; `docs/progress.md`; `docs/DECISIONS.md`; `docs/GLOSSARY.md`;
  `REVIEW_LOG.md`.
- `tools/` our tools (Python 3), copied from game 1. `tools/game.py` names this game's disc and archive
  numbers. `tools/ps2/` game-independent PS2 tools, `tools/capture/` hidden desktop, `tools/re/` Ghidra
  scripts, `tools/from_ps1/` PS1 tools kept for reference/reuse.
  Key: `tools/run.py` scripted invisible PCSX2 runs; `tools/textscan.py` all messages; `tools/glyphmap.py` font table.
- Not in git: `work/` (disc files, audio, memory dumps), `captures/` (PCSX2 copy, screenshots, states), `out/`
  (Ghidra), `devtools/` (Ghidra + JDK, use game 1's copy: ../Game 1/devtools), test discs.
- Python: `python -X utf8 -I tools/X.py`; tools that need Pillow or numpy run without `-I`.
