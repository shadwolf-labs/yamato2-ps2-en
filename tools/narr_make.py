#!/usr/bin/env python3
"""
Writes script/narration.json from the English below (game 2; ported from game 1, 2026-12-13): voice clips the
game plays with no text on screen. For each clip, its Japanese segments (times from the machine transcript
work/audio/narr/srt/*.srt, Whisper large-v2) with one or more English lines each. A segment with several lines
is shared out by line length. Clip keys (voice file, start sector) come from the clip tables
(work/audio/narr/N01.tsv, F00.tsv: clip, sector, sectors).

Which clips (every play command of N01 / F00 in every scene file; NOTES.md "Narration subtitles"):
- F00 0-10: cast messages (Extras, voice cast), 11: title screen (title2.dat), 12: title screen after
  clearing (title3.dat). All at the very top (TOP).
- N01 0, 2, 4: the prologue narration of chapter 0 (b00_00_s, b00_01_s, b00_03_s), under the top band (BAR).
- Not subtitled: N01 50-53, 59-61 (memory missions d04/d05: the scene shows the same narration as a full-page
  English story card, uen/story20-26); the other 27 played N01 clips have no speech (sound effects; Whisper with
  voice separation + voice detection hears nothing); the unplayed clips.

  python -X utf8 -I tools/narr_make.py
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "script", "narration.json")
FILES = {"F00": (25, "work/audio/narr/F00.tsv"), "N01": (93, "work/audio/narr/N01.tsv")}
GAP = 0.15          # seconds between two lines of one segment
TAIL = 0.4          # a segment's last line stays this much longer

TOP, BAR = 8, 80    # y: very top (title screen, extras) / below the top black band (story scenes)

VAST = ["The vast universe, stretching on forever...",
        "Amid the glitter of its countless stars, all manner of life goes on."]
STIR = "And at times, these stirrings of life disturb the peace of the universe."

# clip: (where, y, [(start, end, [English lines])])
EN = {
    "F00_011": ("title screen", TOP, [
        (0.0, 7.9, VAST),
        (9.8, 18.9, [STIR, "148,000 light-years from Earth, the war with the mysterious enemy"]),
        (19.0, 27.4, ["that attacked Iscandar, the Dark Nebula Empire,",       # as the movie REM_15's subtitles
                      "was brought to an end by the Yamato and Dessler."]),
        (28.4, 33.8, ["And now, Earth seemed to have regained", "its peaceful way of life once more."])]),
    "F00_012": ("title screen after clearing (title3)", TOP, [
        (0.0, 7.5, VAST),
        (8.8, 18.3, [STIR, "Now, some four million light-years from Earth,"]),
        (19.0, 28.2, ["the Yamato pressed on to the White Galaxy behind the dark nebula,",
                      "to find the home planet of the enemy, the Dark Nebula Empire."])]),
    "N01_000": ("chapter 0 opening (b00_00_s)", BAR, [
        (0.0, 8.0, VAST),
        (9.8, 14.8, [STIR])]),
    "N01_002": ("chapter 0, the object in space (b00_01_s)", BAR, [
        (1.2, 10.6, ["The year: 2202.", "Against the pitch-black backdrop of space,",
                     "it looked like nothing more than a small black speck on the move."]),
        (13.7, 21.1, ["But it was in fact a terrifying flying object,",
                      "bringing Earth a vast, ominous crisis such as had never been seen."])]),
    "N01_004": ("chapter 0, Kodai's patrol boat (b00_03_s)", BAR, [
        (0.8, 6.7, ["At this time, Susumu Kodai, captain of a patrol boat,", "was flying on toward Mars."])]),
    # cast messages (Extras); names as the Extras cast list (script/pictures/omake*.tsv)
    "F00_000": ("cast message: Nachi Nozawa (Alphon)", TOP, [
        (0.0, 10.8, ["This is Nachi Nozawa, Lieutenant Alphon.",
                     "I played this handsome role a long, long time ago...",
                     "a man with a sad destiny, you might say,", "tossed about by fate until he dies."]),
        (11.2, 22.5, ["He doesn't appear all that much, but back then I worked hard,",
                      "hoping that something of his weight would reach the viewers.",
                      "Doing the same thing now, more than 20 years later, is really hard."]),
        (23.2, 24.8, ["But please look forward to it."])]),
    "F00_001": ("cast message: Kazuo Hayashi (Nambu)", TOP, [
        (0.0, 4.9, ["I'm Kazuo Hayashi; I played Yasuo Nambu.", "I put everything I had into Nambu's voice."]),
        (5.9, 8.3, ["Everyone, come aboard the Yamato and fight alongside us!"])]),
    "F00_002": ("cast message: Keiko Han (Mio, Sasha)", TOP, [
        (0.0, 15.4, ["I'm Keiko Han, Mio Sanada and Sasha.",
                     "It was only a moment in the Yamato's long history,",
                     "but I was truly happy to play Mio Sanada.",
                     "Somehow, to me it feels like it was a very long time."])]),
    "F00_003": ("cast message: Toshio Furukawa (Sakamoto)", TOP, [
        (0.0, 10.5, ["Hello, Yamato fans! I'm Toshio Furukawa, Shigeru Sakamoto.",
                      "It's my first appearance in ages, so 'nostalgic' is the only word,",
                      "but in the game Sakamoto really shines. Please enjoy it!"])]),
    "F00_004": ("cast message: Hideyuki Tanaka (Shima)", TOP, [
        (0.0, 2.6, ["I'm Hideyuki Tanaka, Daisuke Shima."]),
        (3.5, 6.9, ["Everyone, enjoy the world of the Yamato to the full!"])]),
    "F00_005": ("cast message: Yoko Asagami (Yuki)", TOP, [
        (0.4, 3.7, ["Hello, I'm Yoko Asagami, Yuki Mori."]),
        (4.4, 10.2, ["It's the first Space Battleship Yamato game on the PS2,",
                     "and Yuki has lots of new lines too."]),
        (10.8, 14.5, ["I'll give it a try myself, so do your best to the very end, everyone!"])]),
    "F00_006": ("cast message: Yumi Nakatani (Sada)", TOP, [
        (0.0, 10.9, ["Hello, I'm Yumi Nakatani, the voice of Sada.",
                     "For some reason I often play wicked women,",
                     "but really I'm a very kind-hearted big sister... or rather, auntie.",
                     "Have fun!"])]),
    "F00_007": ("cast message: Banjo Ginga (Grotas, Scaldart)", TOP, [
        (0.0, 12.1, ["I'm Banjo Ginga. I played Grotas and Scaldart.",
                     "I never imagined I'd meet the Yamato in a form like this.",
                     "Did you enjoy it?",
                     "The Earth of 200 years from now is in your hands. Thank you!"])]),
    "F00_008": ("cast message: Koichi Yamadera (Kodai, Tochiro, Mii-kun)", TOP, [
        (0.0, 5.1, ["I'm Koichi Yamadera: Susumu Kodai, Toshiro Oyama and Mii-kun."]),
        (6.3, 10.2, ["I love Space Battleship Yamato too, so I'm truly glad to be in it."]),
        (10.7, 17.9, ["I'm sure many of you would rather hear the original, Kei Tomiyama,",
                      "but I did my best as a Yamato fan myself. How was it?"]),
        (18.1, 22.5, ["I hope you played with a warm heart. Please keep supporting us!"])]),
    "F00_009": ("cast message: Takeshi Aono (Sanada)", TOP, [
        (0.0, 3.4, ["I'm Takeshi Aono, the voice of Shiro Sanada."]),
        (4.1, 6.9, ["Well, everyone, did you enjoy Space Battleship Yamato?"]),
        (7.9, 14.2, ["Young people won't know this, but about 25 years ago",
                     "Space Battleship Yamato was a big hit."]),
        (15.4, 22.0, ["So anyone under 25 wasn't even born yet. Interesting, huh?"])]),
    "F00_010": ("cast message: Kentaro Ito (Yamamoto)", TOP, [
        (0.0, 4.7, ["Hi, I'm Kentaro Ito, Akira Yamamoto.",
                    "I'm so happy to have been in Space Battleship Yamato."]),
        (5.1, 9.0, ["It looks like a tough game, but don't give up till the end, everyone!"])]),
}


def starts(name):
    tag, path = FILES[name[:3]][0], os.path.join(ROOT, FILES[name[:3]][1])
    rows = list(csv.reader(open(path), delimiter="\t"))
    return tag, {int(r[0]): int(r[1]) for r in rows}


def main():
    out = {"_note": ("Narration subtitles (tools/narrsubs.py), written by tools/narr_make.py (edit there): "
                     "voice clips the game plays with no text on screen. clip -> {keys: [[voice file, start "
                     "sector]], y, cues: [[start s, end s, English (one line)]]}, times from the clip's start.")}
    for clip, (where, y, segs) in EN.items():
        f, st = starts(clip)
        cues = []
        for s0, s1, lines in segs:
            total = sum(len(l) for l in lines)
            span = s1 + TAIL - s0 - GAP * (len(lines) - 1)
            t = s0
            for line in lines:
                d = span * len(line) / total
                cues.append([round(t, 2), round(t + d, 2), line])
                t += d + GAP
        out[clip] = {"where": where, "keys": [[f, st[int(clip[4:])]]], "y": y, "cues": cues}
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out) - 1, "clips,", sum(len(v["cues"]) for k, v in out.items() if k != "_note"), "lines")


if __name__ == "__main__":
    main()
