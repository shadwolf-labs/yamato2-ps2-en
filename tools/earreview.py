#!/usr/bin/env python3
"""Review page for the lines nobody has checked by ear: movie moments (script/movies.json) and battle radio
clips (script/battlevoices.tsv) where the speech-to-text was unsure, garbled, or where a line was left out.

Makes work/review/: each movie concerned as an .mp4 (picture + sound), each battle clip as a .wav, and
index.html: one card per item with a play button, the question in plain words, our English, what the computer
heard, and answer buttons + notes (kept in the browser; "Copy my answers" puts them on the clipboard).
Game data: work/ stays out of git. Same layout as the PS1 Game 2 movie review (Yamato PSX/Game 2).

  python -X utf8 tools/earreview.py          then open work/review/index.html in a browser
"""
import html
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "ps2"))
import pss  # noqa: E402

OUT = os.path.join(ROOT, "work", "review")
FFMPEG = shutil.which("ffmpeg") or "ffmpeg"

ROUND = "2"

# (movie, from s, to s, question[, what the computer heard]). Round 2 (2026-12-06): the round-1 fixes to
# confirm, and movie SCEN_I re-heard on a voice-only track.
MOVIES = [
    ("REM_11", 5, 41, "Fixed from your answer: after Hijikata's \"Kodai!\", Kodai shouts \"Hijikata!\" at 0:23 and "
                      "again at 0:38 as the Andromeda blows up. Do both shouts and Hijikata's lines line up with "
                      "the voices?",
     ["0:07 ヤマト、生きていたら聞いてくれ。我々は負けた。", "0:12 だがヤマトは死ぬな!", "0:14 生きて、生きて最後まで、戦え!",
      "0:18 地球の運命は君たちの肩にかかっているのだ!", "0:22 古代!", "0:23 土方さん! (Kodai)", "0:37 土方さん! (Kodai)"]),
    ("REM_12", 13, 41, "Fixed from your answer: the countdown now shows one number at a time (9 ... 1, Fire!, "
                       "Warp!), and at 0:35 \"Turn about! Evasive action!\". Does each number appear as it is said?"),
    ("SCEN_G", 46, 76, "Fixed from your answer: the Commander shouts \"Chief of Staff!\" as he is shot; the "
                       "wounded Chief of Staff now says \"Commander, never mind me... Go, see to it...\" (長官、"
                       "私のことより、あれを... : \"that\" = their plan, no Yuki). Does that fit?",
     ["0:53 参謀長! (Chief of Staff!)", "0:57 長官、私のことより、あれを... (Commander, never mind me... that...)"]),
    ("SCEN_I", 0, 18, "New: the two pilot lines you said were missing. At 0:04 \"隊長、お先に!\" (Leader, I'm "
                      "going in first!) and at 0:06 \"この野郎!\" (You bastard!). Right words, right times?",
     ["0:04 隊長、お先に!", "0:06 この野郎!"]),
    ("SCEN_I", 18, 26, "Still open: a voice at about 0:20-0:22 (after \"Follow Sakamoto and Shiina!\"). The "
                       "computer only produced nonsense here. Is something said? If so, what (or roughly)?",
     ["0:20 (nonsense: \"thanks for watching\", a known speech-to-text glitch on noise)"]),
    ("SCEN_I", 33, 49, "Still open: voices at about 0:35-0:40, 0:42-0:44 and 0:45 during the attack. The "
                       "line at 0:41 is gone (your answer: that was an explosion). The computer heard only "
                       "nonsense here. Is anything said? If so, what (or roughly)?",
     ["0:35-0:40 (nonsense)", "0:42-0:44 (nonsense)", "earlier pass: \"ajoo, mou ichido!\" (maybe 隊長、もう一度! "
      "\"Leader, once more!\"?)"]),
]

# (clip, question). Battle radio clips new to game 2 (work/audio/bvnew). First the 7 with NO English yet.
CLIPS = [
    ("E00_228", "NO ENGLISH YET. Heard as \"hikou kaishi!\" (makes no sense). It sits between \"Engines full speed "
                "ahead!\" and \"Engines stop!\". What is said? (a guess: 前進開始 \"Forward!\"?)"),
    ("E00_253", "NO ENGLISH YET. Very short; heard as \"tesuto!\" (nonsense). It sits between \"Engines stop!\" "
                "and the turn orders. What is said? (a guess: 停止! \"Stop!\"?)"),
    ("E03_274", "NO ENGLISH YET. A mine report (its neighbours say \"Mine spotted!\"); the computer heard only noise. "
                "What is said, or is it just a sound?"),
    ("E03_278", "NO ENGLISH YET. A mine report; the computer heard only noise. What is said, or is it just a sound?"),
    ("E03_287", "NO ENGLISH YET. A mine report; the computer heard only noise. What is said, or is it just a sound?"),
    ("E03_289", "NO ENGLISH YET. A mine report; heard as \"soshite kore ga mittsu-me desu\" (\"and this is the "
                "third\"). Is it 3つ目 (\"That's the third!\") or \"Mines here too\"? What is said?"),
    ("E03_293", "NO ENGLISH YET. A mine report; heard as \"anata wa watashi wo kirai ni sesshoku...\" - very likely "
                "機雷に接触しました \"We've touched a mine!\" (said twice?). Right?"),
    ("E00_049", "Check: does our English match the voice?"),
    ("E00_073", "Check: does our English match the voice?"),
    ("E00_105", "Check: does our English match the voice?"),
    ("E00_121", "Check: does our English match the voice?"),
    ("E00_137", "Check: does our English match the voice?"),
    ("E00_153", "Check: does our English match the voice?"),
    ("E00_207", "Check: does our English match the voice?"),
    ("E00_232", "Check: does our English match the voice?"),
    ("E00_258", "Check: does our English match the voice?"),
    ("E00_259", "Check: does our English match the voice?"),
    ("E00_280", "Check: does our English match the voice?"),
    ("E00_284", "Check: does our English match the voice?"),
    ("E00_285", "Check: does our English match the voice?"),
    ("E00_306", "Check: does our English match the voice?"),
    ("E00_310", "Check: does our English match the voice?"),
    ("E00_333", "Check: does our English match the voice?"),
    ("E00_355", "Check: does our English match the voice?"),
    ("E00_381", "Check: does our English match the voice?"),
    ("E02_001", "Check: does our English match the voice?"),
    ("E02_016", "Check: does our English match the voice?"),
    ("E02_030", "Check: does our English match the voice?"),
    ("E02_044", "Check: does our English match the voice?"),
    ("E02_058", "Check: does our English match the voice?"),
    ("E02_072", "Check: does our English match the voice?"),
    ("E02_093", "Check: does our English match the voice?"),
    ("E02_114", "Check: does our English match the voice?"),
    ("E02_128", "Check: does our English match the voice?"),
    ("E02_149", "Check: does our English match the voice?"),
    ("E02_163", "Check: does our English match the voice?"),
    ("E02_184", "Check: does our English match the voice?"),
    ("E02_205", "Check: does our English match the voice?"),
    ("E03_169", "Check: does our English match the voice?"),
    ("E03_275", "Check: does our English match the voice?"),
    ("E03_276", "Check: does our English match the voice?"),
    ("E03_277", "Check: does our English match the voice?"),
    ("E03_279", "Check: does our English match the voice?"),
    ("E03_280", "Check: does our English match the voice?"),
    ("E03_281", "Check: does our English match the voice?"),
    ("E03_282", "Check: does our English match the voice?"),
    ("E03_283", "Check: does our English match the voice?"),
    ("E03_284", "Check: does our English match the voice?"),
    ("E03_285", "Check: does our English match the voice?"),
    ("E03_286", "Check: does our English match the voice?"),
    ("E03_288", "Check: does our English match the voice?"),
    ("E03_290", "Check: does our English match the voice?"),
    ("E03_291", "Check: does our English match the voice?"),
    ("E03_292", "Check: does our English match the voice?"),
    ("E03_294", "Check: does our English match the voice?"),
    ("E03_295", "Check: does our English match the voice?"),
]

# (title, question, ours, Japanese). No sound: names chosen for pictures (DECISIONS 11).
TEXTS = [
    ("Commodore Sargrass", "サーグラス准将, on a \"story so far\" page (never in the dialogue). OK?",
     ["Commodore Sargrass"], ["サーグラス准将 (saagurasu junshou)"]),
    ("Holy Leader Scaldart", "The enemy ruler's title and name. OK?", ["Holy Leader Scaldart"],
     ["聖総統スカルダート (sei-soutou sukarudaato)"]),
    ("The Black Fleet", "黒色艦隊, the enemy fleet. OK?", ["the Black Fleet"], ["黒色艦隊 (kokushoku kantai)"]),
    ("Sada", "Scaldart's aide in the enemy camp (サーダ), in the voice-cast list of the extras (voiced by "
     "Yumi Nakatani). Spelled \"Sada\". OK?", ["Sada"], ["サーダ (saada)"]),
]


def srt(path):
    if not os.path.exists(path):
        return []
    out = []
    for block in open(path, encoding="utf8").read().strip().split("\n\n"):
        lines = block.strip().split("\n")
        if len(lines) >= 3 and "-->" in lines[1]:
            a, b = [x.strip().replace(",", ".") for x in lines[1].split("-->")]
            ta = sum(float(p) * m for p, m in zip(a.split(":"), (3600, 60, 1)))
            tb = sum(float(p) * m for p, m in zip(b.split(":"), (3600, 60, 1)))
            out.append((ta, tb, " ".join(lines[2:])))
    return out


def heard_clip(clip):
    """What Whisper heard for a battle clip (work/audio/bvnew/CLIP.txt: "[a --> b]  text" lines)."""
    f = os.path.join(ROOT, "work", "audio", "bvnew", clip + ".txt")
    if not os.path.exists(f):
        return []
    return [" ".join(l.split("]", 1)[-1].split()) for l in open(f, encoding="utf8") if l.strip()]


def mmss(x):
    return "%d:%02d" % divmod(int(x), 60)


def make_mp4(movie):
    mp4 = os.path.join(OUT, movie + ".mp4")
    if os.path.exists(mp4):
        return
    video, _, _ = pss.split(open(os.path.join(ROOT, "work", "disc", "MOVIE", movie + ".PSS"), "rb").read())
    m2v = os.path.join(OUT, movie + ".m2v")
    open(m2v, "wb").write(video)
    subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-f", "mpegvideo", "-i", m2v,
                    "-i", os.path.join(ROOT, "work", "audio", "movies", movie + ".wav"),
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", mp4], check=True)
    os.remove(m2v)


def main():
    os.makedirs(OUT, exist_ok=True)
    subs = json.load(open(os.path.join(ROOT, "script", "movies.json"), encoding="utf8"))
    en_rows = {}
    if CLIPS:
        en_rows = {r.split("\t")[0]: r.rstrip("\n").split("\t")[3] for r in
                   open(os.path.join(ROOT, "script", "battlevoices.tsv"), encoding="utf8") if not r.startswith("#")}
    cards, cues = [], {}
    for movie in sorted({m for m, *_ in MOVIES}):
        make_mp4(movie)
        cues[movie] = {"en": [[a, b, t] for a, b, t in subs.get(movie, []) if isinstance(a, (int, float))],
                       "ja": [[a, b, t] for a, b, t in srt(os.path.join(ROOT, "work", "audio", "v3", movie + ".srt"))]}
    n = 0
    for movie, a, b, q, *extra in MOVIES:
        n += 1
        ours = ["%s %s" % (mmss(x), t) for x, y, t in cues[movie]["en"] if y > a and x < b]
        heard = extra[0] if extra else ["%s %s" % (mmss(x), t) for x, y, t in cues[movie]["ja"] if y > a and x < b]
        cards.append(dict(n=n, kind="movie", src=movie + ".mp4", movie=movie, a=a, b=b, q=q, ours=ours, heard=heard,
                          title="Movie %s" % movie, when="%s - %s" % (mmss(a), mmss(b))))
    for clip, q in CLIPS:
        n += 1
        shutil.copyfile(os.path.join(ROOT, "work", "audio", "bvnew", clip + ".wav"), os.path.join(OUT, clip + ".wav"))
        en = en_rows.get(clip)
        cards.append(dict(n=n, kind="clip", src=clip + ".wav", movie="", a=0, b=0, q=q,
                          ours=[en] if en else [], heard=heard_clip(clip),
                          title="Battle radio clip %s" % clip, when=""))
    for title, q, ours, heard in TEXTS:
        n += 1
        cards.append(dict(n=n, kind="text", src="", movie="", a=0, b=0, q=q, ours=ours, heard=heard,
                          title=title, when=""))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf8").write(page(cards, cues))
    print(len(cards), "items ->", os.path.join(OUT, "index.html"))


def page(cards, cues):
    esc = html.escape
    parts = []
    first_clip = first_text = True
    for c in cards:
        if c["kind"] == "clip" and first_clip:
            first_clip = False
            parts.append('<h1 class="sec">Part 2: battle radio voices</h1><p>Short clips the crew and enemies say during '
                         'battles. Our English shows in the battle\'s help line at the bottom of the screen while the '
                         'voice plays.</p>')
        if c["kind"] == "text" and first_text:
            first_text = False
            parts.append('<h1 class="sec">Part 3: names to confirm</h1><p>Nothing to play: just read and answer.</p>')
        if c["kind"] == "movie":
            player = ('<video id="v{n}" src="{src}" data-movie="{movie}" controls preload="metadata"></video>'
                      '<div class="row"><button class="play" data-n="{n}" data-a="{a}" data-b="{b}">&#9654; Play this bit'
                      '</button><button class="jp" data-n="{n}">Show computer\'s Japanese instead</button></div>')
        elif c["kind"] == "clip":
            player = '<audio id="v{n}" src="{src}" controls preload="metadata"></audio>'
        else:
            player = ''
        parts.append(("""
<section class="card" id="c{n}">
  <h2>{n}. {title} <span class="when">{when}</span></h2>
  <p class="q">{q}</p>
  """ + player + """
  <div class="cols">
    <div><h3>Our English now</h3><ul>{ours}</ul></div>
    <div><h3>What the computer heard</h3><ul class="ja">{heard}</ul></div>
  </div>
  <fieldset><legend>Your answer</legend>
    <label><input type="radio" name="a{n}" value="Our English is right"> Our English is right</label>
    <label><input type="radio" name="a{n}" value="Needs a change"> Needs a change</label>
    <label><input type="radio" name="a{n}" value="Can't tell"> Can't tell</label>
    <textarea name="t{n}" placeholder="What do you hear? What should it say? (optional)"></textarea>
  </fieldset>
</section>""").format(n=c["n"], title=esc(c["title"]), when=c["when"], q=esc(c["q"]), src=c["src"],
                      movie=c["movie"], a=c["a"], b=c["b"],
                      ours="".join("<li>%s</li>" % esc(t).replace("\n", "<br>") for t in c["ours"])
                      or "<li><i>(no subtitle)</i></li>",
                      heard="".join("<li>%s</li>" % esc(t) for t in c["heard"]) or "<li><i>(nothing)</i></li>"))
    return """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Yamato PS2 game 2: review round """ + ROUND + """</title>
<style>
:root{--bg:#f6f6f4;--fg:#1b1b1b;--card:#fff;--muted:#666;--line:#ddd;--accent:#1f5fae}
@media (prefers-color-scheme:dark){:root{--bg:#141414;--fg:#e8e8e8;--card:#1f1f1f;--muted:#aaa;--line:#333;--accent:#7db2ff}}
body{background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif;margin:0 auto;max-width:900px;padding:16px}
h1{font-size:1.5em}h1.sec{margin-top:40px}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px;margin:18px 0}
h2{margin:0 0 6px;font-size:1.15em}.when{color:var(--muted);font-weight:normal}.q{margin:6px 0 10px}
video{width:100%;max-width:640px;background:#000;border-radius:6px;display:block}audio{width:100%;max-width:640px}
.row{margin:8px 0;display:flex;gap:8px;flex-wrap:wrap}
button{font:inherit;padding:6px 14px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
button.play{background:var(--accent);color:#fff;border-color:var(--accent)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media (max-width:640px){.cols{grid-template-columns:1fr}}
h3{font-size:.9em;color:var(--muted);margin:6px 0}ul{margin:0;padding-left:18px}.ja{font-size:.95em}
fieldset{border:1px solid var(--line);border-radius:8px;margin-top:10px}label{margin-right:14px;white-space:nowrap}
textarea{width:100%;box-sizing:border-box;margin-top:8px;min-height:3em;font:inherit;background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:6px}
#bar{position:sticky;top:0;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--line);display:flex;gap:10px;align-items:center;flex-wrap:wrap;z-index:2}
#msg{color:var(--muted)}
</style></head><body>
<h1>Yamato PS2 game 2: review round """ + ROUND + """</h1>
<p>The Japanese in these spots was written down by speech-to-text software, which was unsure, heard nonsense, or
we left a line out. For each item: press <b>Play this bit</b> (movies: it plays just that moment with our English
subtitles, then stops) or the play button (battle clips), then pick an answer. Write what you hear or what it
should say in the box if you like. Your answers stay in this browser while you work. When done, press
<b>Copy my answers</b> and paste them into the chat.</p>
<div id="bar"><button id="copy">Copy my answers</button><span id="msg"></span></div>
<h1 class="sec">Part 1: movies</h1>
""" + "".join(parts) + """
<script>
const ROUND = """ + json.dumps(ROUND) + """;
const CUES = """ + json.dumps(cues, ensure_ascii=False) + """;
document.querySelectorAll("video").forEach(v => {
  const c = CUES[v.dataset.movie];
  for (const [kind, label] of [["en", "Our English"], ["ja", "What the computer heard"]]) {
    const t = v.addTextTrack("subtitles", label, kind);
    for (const [a, b, text] of c[kind]) t.addCue(new VTTCue(a, b, text));
    t.mode = kind === "en" ? "showing" : "hidden";
  }
});
const KEY = "yamato2-ps2-ear-review-" + ROUND;
let saved = {};
try { saved = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) {}
function store() { try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {} }
document.querySelectorAll("input[type=radio], textarea").forEach(el => {
  const k = el.name;
  if (el.type === "radio") { if (saved[k] === el.value) el.checked = true; el.addEventListener("change", () => { saved[k] = el.value; store(); }); }
  else { if (saved[k]) el.value = saved[k]; el.addEventListener("input", () => { saved[k] = el.value; store(); }); }
});
document.querySelectorAll("video, audio").forEach(m => m.addEventListener("play", () => {
  document.querySelectorAll("video, audio").forEach(o => { if (o !== m) o.pause(); });
}));
document.querySelectorAll("button.play").forEach(b => b.addEventListener("click", () => {
  const v = document.getElementById("v" + b.dataset.n), a = +b.dataset.a, e = +b.dataset.b;
  v.currentTime = Math.max(0, a); v.play();
  const stop = () => { if (v.currentTime >= e) { v.pause(); v.removeEventListener("timeupdate", stop); } };
  v.addEventListener("timeupdate", stop);
}));
document.querySelectorAll("button.jp").forEach(b => b.addEventListener("click", () => {
  const t = document.getElementById("v" + b.dataset.n).textTracks;
  const jp = t[1].mode !== "showing";
  t[0].mode = jp ? "hidden" : "showing"; t[1].mode = jp ? "showing" : "hidden";
  b.textContent = jp ? "Show our English instead" : "Show computer's Japanese instead";
}));
document.getElementById("copy").addEventListener("click", async () => {
  const lines = [];
  document.querySelectorAll(".card").forEach(c => {
    const n = c.id.slice(1), h = c.querySelector("h2").textContent.trim();
    const a = saved["a" + n] || "(no answer)", t = (saved["t" + n] || "").trim();
    lines.push(h + ": " + a + (t ? " - " + t : ""));
  });
  const text = "Game 2 review round " + ROUND + " answers\\n" + lines.join("\\n");
  try { await navigator.clipboard.writeText(text); document.getElementById("msg").textContent = "Copied - paste it into the chat."; }
  catch (e) { const w = window.open("", "_blank"); if (w) { w.document.body.innerText = text; } document.getElementById("msg").textContent = "Couldn't copy automatically: the answers opened in a new tab to copy by hand."; }
});
</script></body></html>"""


if __name__ == "__main__":
    main()
