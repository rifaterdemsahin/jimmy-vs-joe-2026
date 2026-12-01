# SPEC + EXECUTION PLAN — "Jimmy Carr on AI, Social Media, Addiction & Passion" Cartoon Explainer

> **Executor:** Antigravity (Gemini 3.8 Flash)
> **Author / owner:** rifaterdemsahin
> **Repo:** `/Users/rifaterdemsahin/projects/jimmy-vs-joe-2026`
> **Date:** 2026-12-01
> **Mode:** Spec-driven. Execute phases in order. Do not skip a phase's **Acceptance checks**. If a check fails, fix and re-run the check before moving on. Commit after each phase.

---

## 0. GOAL (one sentence)

Produce **one 1920x1080, 30.00 fps, −14 LUFS MP4 cartoon explainer (75–110 s)** at `explainer/viral-explainer-skill/out/final-explainer.mp4` that presents **verbatim, timestamp-verified quotes by Jimmy Carr** on **AI, social media, addiction and passion** from *Joe Rogan Experience #2571 – Jimmy Carr*, built with the `cartoon-explainer-videos` template — plus a **complete quote catalog** (`data/quotes.json` + `data/quotes.md`) of every qualifying quote found in the episode.

### Definition of Done (all must be true)
1. `data/transcript/` holds the full-episode transcript (timestamped).
2. `data/quotes.json` validates against the schema in §4 and contains **every** Jimmy Carr quote on the 4 topics (not only the ones used in the video). Each has a YouTube deep link with `&t=<seconds>s`.
3. Every quote used in the video has `"speaker_verified": true` and `"wording_verified": true`.
4. 4–5 character-free comic-ink backgrounds generated **by Antigravity image generation** exist in `explainer/viral-explainer-skill/example/bg/` at exactly 1920x1080.
5. `preflight/` stills exist for every scene and were visually inspected (written notes in `docs/qa/preflight-notes.md`).
6. `out/final-explainer.mp4` exists, `ffprobe` reports 1920x1080, 30/1 fps, H.264 + AAC 48 kHz, duration 75–110 s, integrated loudness −14 ± 1 LUFS.
7. Everything committed on branch `feat/jimmy-carr-quotes-explainer`.

### Non-goals (do NOT do these)
- ❌ No voice cloning of Jimmy Carr or Joe Rogan. No re-use of the original podcast audio/video in the final MP4.
- ❌ No photoreal likeness or caricature of real people. Puppets are the template's generic SVG puppet style.
- ❌ No paraphrasing presented as a quote. No invented quotes. If wording cannot be verified, the quote is excluded from the video.
- ❌ No Fly.io deploy, no changes to the template's `public/` studio pages (optional Phase 9 only if everything else is done).
- ❌ No paid APIs. ElevenLabs is NOT used; use `tts_free.py` (edge-tts).

---

## 1. INPUTS

| Input | Value |
|---|---|
| Source video | `https://www.youtube.com/watch?v=WdWVlQgkVe4` |
| Title / channel | *Joe Rogan Experience #2571 – Jimmy Carr* / PowerfulJRE |
| Duration | 2:50:35 (10,235 s) — long; plan runtimes accordingly |
| Upload date | 2026-10-28 |
| Template repo | `https://github.com/rifaterdemsahin/cartoon-explainer-videos` |
| Governing skill | `explainer/viral-explainer-skill/SKILL.md` (read it fully before Phase 5) |
| Helper transcription script (optional) | `/Users/rifaterdemsahin/.claude/skills/video-transcribe/transcribe_video.py` |

### Tools already installed on this Mac (verify in Phase 1)
`yt-dlp` (2026.11.23), `ffmpeg` (`/opt/homebrew/bin/ffmpeg`), `whisper` CLI (`/opt/homebrew/bin/whisper`), `python3`, `node`, `gh`, Google Chrome.

---

## 2. TARGET REPO LAYOUT (after completion)

```text
jimmy-vs-joe-2026/
├── README.md                       # updated: what this is + how to rebuild
├── docs/
│   ├── plans/2026-12-01-jimmy-carr-quotes-explainer.md   # this file
│   └── qa/preflight-notes.md       # Phase 7 visual QA notes
├── data/
│   ├── source/                     # downloaded audio + auto-captions (gitignored, large)
│   ├── transcript/
│   │   ├── episode.vtt             # YouTube auto-captions (if available)
│   │   ├── episode.txt             # plain text with [HH:MM:SS] every segment
│   │   └── clips/<quote_id>.json   # whisper re-transcription of each candidate clip
│   ├── frames/<quote_id>.jpg       # frame grabbed at each candidate quote (speaker check)
│   ├── candidates.json             # Phase 3 output (raw, unverified)
│   ├── quotes.json                 # Phase 4 output (verified catalog — SOURCE OF TRUTH)
│   ├── quotes.md                   # human-readable catalog grouped by topic
│   └── selection.json              # which quotes go into the video, in order
├── scripts/
│   ├── fetch_source.sh
│   ├── build_transcript.py
│   ├── find_candidates.py
│   ├── verify_clips.py
│   ├── validate_quotes.py
│   └── vo_word_timings.py
└── explainer/                      # vendored copy of cartoon-explainer-videos (no .git)
    └── viral-explainer-skill/
        ├── example/script.txt      # REWRITTEN narration
        ├── example/bg/*.png        # NEW Antigravity-generated backgrounds
        ├── src/scenes.js           # REWRITTEN scenes
        ├── src/render.py           # PREFLIGHT_SHOTS + DEFAULT_DURATION updated
        ├── src/mix_audio.py        # SFX_EVENTS updated
        ├── audio/vo.wav, vo_envelope.json, vo_words.json
        ├── preflight/*.png
        └── out/final-explainer.mp4
```

`.gitignore` must include: `data/source/`, `explainer/.venv/`, `explainer/viral-explainer-skill/out/*.wav`, `explainer/viral-explainer-skill/out/video_silent.mp4`, `explainer/viral-explainer-skill/audio/*.mp3`.

---

## 3. PHASES

### PHASE 1 — Setup & vendor the template

```bash
cd /Users/rifaterdemsahin/projects/jimmy-vs-joe-2026
git checkout -b feat/jimmy-carr-quotes-explainer
git clone --depth 1 https://github.com/rifaterdemsahin/cartoon-explainer-videos explainer
rm -rf explainer/.git
mkdir -p data/source data/transcript/clips data/frames docs/qa scripts
cd explainer
python3 -m venv .venv
.venv/bin/pip install -q playwright edge-tts openai-whisper jsonschema
.venv/bin/playwright install chromium
```

Remove Costco-specific artifacts so nothing stale leaks into the new video:
```bash
rm -f viral-explainer-skill/preflight/*.png viral-explainer-skill/out/*.mp4 viral-explainer-skill/audio/*
rm -f viral-explainer-skill/example/bg/*.png
```
Keep `src/puppet.js`, `src/index.html`, `src/render.py`, `src/tts_free.py`, `src/mix_audio.py`, `assets/fonts/` unchanged except where §PHASE 6 says.

Write the `.gitignore` entries from §2.

**Acceptance checks**
- `yt-dlp --version && ffmpeg -version | head -1 && explainer/.venv/bin/python -c "import playwright, edge_tts, whisper, jsonschema; print('ok')"` prints versions and `ok`.
- `ls explainer/viral-explainer-skill/src` shows `index.html puppet.js scenes.js render.py tts_free.py mix_audio.py ...`.
- Commit: `chore: vendor cartoon-explainer-videos template`.

---

### PHASE 2 — Download source & full transcript

**Strategy (the episode is 2h50m; full Whisper on CPU is slow):**
1. **Discovery transcript** = YouTube auto-captions (fast, seconds).
2. **Verbatim wording** = Whisper `medium.en` re-run *only on candidate clips* in Phase 4.
3. Fallback if no auto-captions: full Whisper `small.en` run in background (expect 30–90 min).

`scripts/fetch_source.sh`:
```bash
#!/usr/bin/env bash
set -euo pipefail
URL="https://www.youtube.com/watch?v=WdWVlQgkVe4"
OUT=data/source
yt-dlp --skip-download --write-auto-subs --sub-langs "en.*,en" --sub-format vtt \
  -o "$OUT/episode.%(ext)s" "$URL"
yt-dlp -x --audio-format mp3 --audio-quality 5 -o "$OUT/episode.%(ext)s" "$URL"
# low-res video only for speaker-check frame grabs (Phase 4)
yt-dlp -f "bv*[height<=480][ext=mp4]" -o "$OUT/episode_480p.%(ext)s" "$URL"
```

`scripts/build_transcript.py` (requirements):
- Parse the `.vtt` from `data/source/`, **de-duplicate the rolling auto-caption lines** (YouTube auto-subs repeat each line 2–3 times), merge into segments of ~10–20 s.
- Write `data/transcript/episode.vtt` (copy) and `data/transcript/episode.txt` with one segment per line: `[HH:MM:SS] text`.
- If no `.vtt` exists: run
  `whisper data/source/episode.mp3 --model small.en --language en --output_format all --output_dir data/transcript` (run in background, poll), then build `episode.txt` from the produced `.json` segments.

**Acceptance checks**
- `data/transcript/episode.txt` exists, last timestamp ≥ `02:45:00`, and has no line repeated 3+ times consecutively.
- `grep -ci "jimmy\|comedy\|phone" data/transcript/episode.txt` > 0 (sanity).
- Commit: `feat: episode transcript` (do not commit `data/source/`).

---

### PHASE 3 — Find candidate quotes (all 4 topics)

Topics and seed keywords (match case-insensitively, whole-word or stem):

| topic id | keywords (seed — expand by reading context) |
|---|---|
| `ai` | AI, artificial intelligence, ChatGPT, GPT, Claude, Gemini, Grok, robot, algorithm(s), automation, machine(s), AGI, superintelligence, deepfake, tech, jobs |
| `social_media` | social media, Instagram, TikTok, Twitter, X, YouTube, Facebook, phone(s), screen(s), scroll(ing), likes, followers, feed, online, internet, cancel(led), outrage |
| `addiction` | addict(ion/ed), sober/sobriety, drink(ing), alcohol, drugs, gambling, porn, dopamine, habit, vice, compulsion, rehab, AA, quit |
| `passion` | passion, love what you do, purpose, meaning, work ethic, discipline, craft, obsess(ion), calling, joy, comedy as job, gigs, touring, practice, write/writing jokes, happiness |

`scripts/find_candidates.py` requirements:
1. Keyword pass over `episode.txt` → hit windows of **±45 s**; merge overlapping windows.
2. **Then read every window yourself (the LLM)** and also skim the **whole transcript in 10-minute chunks** to catch on-topic quotes that use none of the keywords (e.g. a joke about "the little rectangle in your pocket"). The keyword pass is a recall aid, not the filter.
3. For each candidate, record: approximate start/end (s), topic(s), the auto-caption text, your best guess of speaker (`jimmy` / `joe` / `unclear`), a one-line context note.
4. A "quote" = a self-contained statement/joke/insight by **Jimmy Carr**, 1–3 sentences, that stands alone when read out of context. Prefer opinions, aphorisms, punchlines. Exclude Rogan's lines (they may be recorded with `speaker: "joe"` for context but `include: false`).
5. Write `data/candidates.json` (array, same fields as §4 but `*_verified: false`).

**Acceptance checks**
- ≥ 1 candidate per topic (expect ~5–20 per topic in a 3-hour conversation). If a topic has 0, re-read the transcript chunks for that topic and record in `docs/qa/preflight-notes.md` that the topic genuinely does not appear — then the video drops that topic scene (adjust Phase 5).
- Every candidate `start` is within `[0, 10235]`.
- Commit: `feat: candidate quotes`.

---

### PHASE 4 — Verify wording + speaker (build the catalog)

For **each** candidate in `data/candidates.json`, `scripts/verify_clips.py` does:

1. **Cut clip:** `ffmpeg -ss <start-5> -to <end+5> -i data/source/episode.mp3 -ac 1 -ar 16000 /tmp/jvj_<id>.wav`
2. **Re-transcribe verbatim:** `whisper /tmp/jvj_<id>.wav --model medium.en --language en --word_timestamps True --output_format json --output_dir data/transcript/clips` → rename to `<id>.json`. Offset clip timestamps back to episode time.
3. **Frame grab for speaker check:** at the quote midpoint
   `ffmpeg -ss <mid> -i data/source/episode_480p.mp4 -frames:v 1 data/frames/<id>.jpg`
   (also grab `<mid-3>` and `<mid+3>` as `<id>_a.jpg`, `<id>_b.jpg`).
4. **You (the LLM) open the frames** and decide who is speaking (JRE cuts to the speaker's camera; Jimmy Carr is the guest — dark hair, usually suit/dark shirt — Joe Rogan is the host). Combine with transcript context (who is answering whom).
5. Set fields:
   - `quote` = exact Whisper `medium.en` wording, trimmed to the self-contained span. Allowed edits: remove filler (`um`, `uh`, `like,` repeated words) marked with `…`; nothing else.
   - `wording_verified: true` only if `medium.en` text and auto-caption text agree on meaning and the trimmed span reads cleanly.
   - `speaker_verified: true` only if frames + context both point to Jimmy Carr.
   - `start_s` / `end_s` = word-level timestamps from the clip JSON (episode time, 1 decimal).
   - `youtube_url` = `https://www.youtube.com/watch?v=WdWVlQgkVe4&t=<floor(start_s)>s`
6. Write `data/quotes.json` (all verified + unverified, nothing deleted) and generate `data/quotes.md`:
   ```markdown
   ## AI
   > "<quote>"
   — Jimmy Carr, JRE #2571 [01:23:45](https://www.youtube.com/watch?v=WdWVlQgkVe4&t=5025s)  ✅ verified
   ```
   Unverified quotes are listed under a final `## Needs human review` section.

7. `scripts/validate_quotes.py` validates `data/quotes.json` against the schema in §4 (use `jsonschema`) and exits non-zero on failure.

**Acceptance checks**
- `explainer/.venv/bin/python scripts/validate_quotes.py` exits 0.
- Spot-check 3 random verified quotes: open `youtube_url` timestamps' clip JSON and confirm text match.
- ≥ 2 verified Jimmy quotes per topic that will be featured (if not, drop the topic scene and note why).
- Commit: `feat: verified quote catalog`.

---

### PHASE 5 — Select quotes & write the narration script

**Selection rules → `data/selection.json`:**
- 2 quotes per topic (max 3) — choose the most quotable, shortest (≤ 28 words each, ideally ≤ 20), funniest/most insightful, and topically unambiguous.
- Order: AI → Social Media → Addiction → Passion (the arc: *technology hooks us → we get addicted → the antidote is passion*).
- Pick 1 "thesis" line (can be a quote or a narrator line) for the dark **DECODED:** closing card.

**Scene blueprint (target 85–100 s total; ~150 wpm narration):**

| # | Scene | Time (approx) | Background | Content |
|---|---|---|---|---|
| S1 | Hook | 0–8 s | `bg_studio.png` | Two generic puppets at a podcast desk with mics. Title card: **"JIMMY CARR ON THE THINGS THAT OWN US"**, subtitle "AI · Social Media · Addiction · Passion". SOURCE pill: `SOURCE: JRE #2571 (YouTube, 28 Oct 2026)` |
| S2 | AI | 8–28 s | `bg_ai_lab.png` | Guest puppet gestures; 2 quote cards spring in on narration cue; teal accent `#2A92A8`. |
| S3 | Social media | 28–48 s | `bg_phone_room.png` | Puppet holding phone prop (reuse clipboard/card prop logic as hand-locked phone rect); quote cards; red accent `#E04848`. Optional "likes" counter animated 1:1 with visible heart icons. |
| S4 | Addiction | 48–68 s | `bg_late_night.png` | Dim palette, quote cards; orange `#E67E22`. Optional dotted-grey arrows chain: *trigger → hit → repeat* (dotted because not additive). |
| S5 | Passion | 68–88 s | `bg_comedy_stage.png` | Puppet on stage with mic stand; quote cards; green `#27A563`. |
| S6 | Decoded | 88–98 s | dark thesis `#262930 → #111316` | Yellow `DECODED:` pill + thesis line. Footer: *"Unofficial fan explainer. Quotes: Jimmy Carr on The Joe Rogan Experience #2571. Watch the full episode on YouTube."* |

**Quote card spec (new component in `scenes.js`):** parchment card (`#F7F3EA`), `#1B1E23` 5 px rounded border, large `“` glyph in topic accent colour, quote in Montserrat 800 ~54–64 px (auto-shrink to fit 1500 px width, max 4 lines), attribution line `— Jimmy Carr · 01:23:45` in Inter 600 ~30 px, yellow `#FFD43B` highlighter sweep over the 2–4 most important words timed to the narrator saying them.

**Narration (`explainer/viral-explainer-skill/example/script.txt`):**
- Narrator voice frames each quote then **reads it verbatim**: e.g. *"On AI, Jimmy Carr put it like this: '<verbatim quote>'."*
- Short declarative bridge sentences between topics. No claims about Jimmy Carr beyond what he said in the episode.
- Total word count = target seconds × 2.5 (≈ 210–250 words). Paragraph per scene.

**Acceptance checks**
- Every quote string in `script.txt` is **byte-identical** to `quote` in `data/quotes.json` (write a 5-line check in `validate_quotes.py --check-script`).
- `wc -w script.txt` between 190 and 270.
- Commit: `feat: quote selection and narration script`.

---

### PHASE 6 — Backgrounds (ANTIGRAVITY IMAGE GENERATION) + scenes code

#### 6a. Generate backgrounds with Antigravity's image generation tool
Generate **5 images**, 16:9, then normalise to exactly 1920x1080 PNG. Use the template's universal prompt (`prompts/backgrounds.md`) with these settings. **Every prompt must end with:** `zero people, zero characters, zero text, zero logos, zero screens showing words.`

Common prefix for all 5:
> Clean 2D flat cel-shaded editorial comic-ink illustration, 16:9 widescreen, straight-on eye-level camera, wide uncluttered foreground floor space so foreground SVG characters sit cleanly, crisp uniform #1B1E23 black ink outlines matching vector cartoon line weight, calm muted palette, flat cel shading with zero 3D photorealistic rendering,

| file | setting suffix |
|---|---|
| `bg_studio.png` | interior of a cosy dark wood-panelled podcast studio, empty long desk in the mid-ground with two boom-arm microphones, warm amber lamps, acoustic foam on back wall, red-ish dark curtain, |
| `bg_ai_lab.png` | interior of a minimal futuristic server room, rows of server racks with small cool-teal indicator lights, soft blue ambient glow, polished empty floor, |
| `bg_phone_room.png` | interior of a dim modern bedroom-lounge at night, a sofa against the back wall, many abstract glowing rectangles floating softly in the air like notification bubbles with no text, cool purple-blue light, |
| `bg_late_night.png` | interior of an empty late-night city bar corner and window with rain, neon glow in muted orange, bottles as simple shapes without labels, moody low-key lighting, |
| `bg_comedy_stage.png` | small comedy club stage, brick back wall, single spotlight pool on empty stage floor, a stool and microphone stand, dark audience area silhouettes of empty chairs only, |

Normalise each:
```bash
ffmpeg -y -i <generated> -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" explainer/viral-explainer-skill/example/bg/<file>.png
```
**Look at every image.** Regenerate if it contains people, faces, readable text, logos, or photoreal rendering. Max 3 attempts per image; record final prompt used in `explainer/viral-explainer-skill/prompts/backgrounds.md` (append a "Jimmy Carr quotes episode" section).

#### 6b. Rewrite `src/scenes.js`
- Keep the helper functions (`clamp`, `lerp`, easings, `getVoiceEnergy`, `renderSourcePill`, `renderCalloutPill`) and `window.renderFrame(t)` contract.
- Delete Costco scenes 1–7, `renderMapPin`, map usage, waffle/cash charts.
- Implement `renderScene1..6` per §Phase 5 blueprint + new `renderQuoteCard({text, attribution, accent, appearAt, highlightWords:[{word, at}]}, t)`.
- Scene boundaries and every card `appearAt` come from **`audio/vo_words.json`** (Phase 6c), **not hard-coded guesses**: a card appears 0.15 s before the narrator's first word of that quote; highlight sweeps fire on the word timestamp.
- Use `window.PuppetRig.renderPuppet(...)` for 2 puppets: **"Guest"** (dark hair, dark suit outfit) and **"Host"** (bald/short hair, black t-shirt outfit). Use only existing rig options in `src/puppet.js` (read it to see available `hair`, `outfit`, `mouthStyle`, arm `cfg`). Guest's mouth is driven by VO energy **only when the narrator reads a quote**; the Host listens (blinks, nods).
- Every scene: camera push-in 1.00 → 1.15 (eased), blinks, at least one gesture, crisp spring reveals (per SKILL.md).
- Update the header comment to the new total duration.

#### 6c. Voiceover + word timings
```bash
cd explainer
.venv/bin/python viral-explainer-skill/src/tts_free.py --voice en-GB-RyanNeural
.venv/bin/python ../scripts/vo_word_timings.py   # writes viral-explainer-skill/audio/vo_words.json
```
`scripts/vo_word_timings.py`: run Whisper (`small.en`, `word_timestamps=True`) on `audio/vo.wav`; output `[{"word": "...", "start": s, "end": s}]`. Then emit `audio/cues.json` mapping each `selection.json` quote id → `{start, end}` (first/last word match, fuzzy-matched) and each scene → `{start, end}`. `scenes.js` loads `cues.json` the same way it loads `vo_envelope.json` (inject as `window.CUES` from `index.html` / `render.py` exactly like `window.VO_ENVELOPE`).

#### 6d. Update render + mix configs
- `src/render.py`: `DEFAULT_DURATION` = `vo_envelope.json.duration + 1.0`; replace `PREFLIGHT_SHOTS` with **2 stills per scene** (`s1a_hook`, `s1b_title`, `s2a_ai_card1`, `s2b_ai_card2`, … `s6_decoded`) at times taken from `cues.json` (card fully revealed + 0.5 s).
- `src/mix_audio.py`: replace `SFX_EVENTS` with soft "pop" at each quote-card `appearAt`, "swipe" at each scene change, "sub" at DECODED reveal. Keep loudnorm settings untouched.

**Acceptance checks**
- `ls explainer/viral-explainer-skill/example/bg/*.png | wc -l` = 5 and `ffprobe` on each says 1920x1080.
- `grep -n "costco\|Costco\|waffle\|mapdata" explainer/viral-explainer-skill/src/scenes.js` returns nothing.
- `audio/vo.wav`, `audio/vo_envelope.json`, `audio/vo_words.json`, `audio/cues.json` exist; every selected quote id present in `cues.json`.
- Commit: `feat: backgrounds, scenes, voiceover, cues`.

---

### PHASE 7 — Preflight visual QA (MANDATORY before full render)

```bash
cd explainer && .venv/bin/python viral-explainer-skill/src/render.py --preflight
```
Open **every** PNG in `viral-explainer-skill/preflight/` and check against this list; write one line per still in `docs/qa/preflight-notes.md` (`PASS` / `FAIL: reason`):

- [ ] No detached sleeves, no lollipop necks, no prop clipping (SKILL.md QA list).
- [ ] Quote text fully inside the card, ≤ 4 lines, no overflow, readable at 1080p.
- [ ] Quote text on screen == `quotes.json` text exactly (spelling, punctuation).
- [ ] Attribution timestamp correct.
- [ ] Card visible exactly when narrator starts the quote (not earlier = no spoilers).
- [ ] Background has no people/text/logos; puppets stand in front of floor, behind foreground desk/counter.
- [ ] SOURCE pill visible in S1; fan disclaimer visible in S6.

Fix → re-run preflight → re-inspect until all PASS.

**Acceptance check:** `grep -c FAIL docs/qa/preflight-notes.md` on the *final* pass = 0. Commit: `test: preflight QA pass`.

---

### PHASE 8 — Full render + audio master

```bash
cd explainer
DUR=$(python3 -c "import json;print(round(json.load(open('viral-explainer-skill/audio/vo_envelope.json'))['duration']+1.0,2))")
.venv/bin/python viral-explainer-skill/src/render.py --full --duration $DUR
.venv/bin/python viral-explainer-skill/src/mix_audio.py
```

**Acceptance checks**
```bash
F=explainer/viral-explainer-skill/out/final-explainer.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate -show_entries format=duration -of compact $F
ffmpeg -hide_banner -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
```
Expect: `h264 1920x1080 30/1`, `aac 48000`, duration 75–110 s, `I: -14.x LUFS` (±1), true peak ≤ −1.0 dBTP.
Then extract 1 frame every 5 s (`ffmpeg -i $F -vf fps=1/5 /tmp/jvj_check_%03d.png`) and look at them for any rendering glitch (blank frame, missing background, overlapping cards).

Open the video for the owner: `open -a "Google Chrome" $F`
Commit: `feat: final rendered explainer` (commit the MP4 only if < 50 MB; else add to `.gitignore` and note path in README).

---

### PHASE 9 — README + hand-off (optional polish only after DoD)

- Update root `README.md`: goal, how to rebuild (Phases 2→8 commands), link to `data/quotes.md`, disclaimer.
- Optionally update `explainer/public/render.html` chapters to the 6 new scenes.
- Push branch and open PR with `gh pr create` — **only if the owner asked**; otherwise stop and report.

---

## 4. `data/quotes.json` SCHEMA

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "required": ["source", "quotes"],
  "properties": {
    "source": {
      "type": "object",
      "required": ["title", "url", "video_id", "duration_s"],
      "properties": {
        "title": {"const": "Joe Rogan Experience #2571 - Jimmy Carr"},
        "url": {"const": "https://www.youtube.com/watch?v=WdWVlQgkVe4"},
        "video_id": {"const": "WdWVlQgkVe4"},
        "duration_s": {"type": "number"}
      }
    },
    "quotes": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["id", "topics", "speaker", "quote", "start_s", "end_s", "timestamp", "youtube_url", "context", "wording_verified", "speaker_verified", "include"],
        "properties": {
          "id": {"type": "string", "pattern": "^(ai|social|addiction|passion)_[0-9]{2}$"},
          "topics": {"type": "array", "minItems": 1, "items": {"enum": ["ai", "social_media", "addiction", "passion"]}},
          "speaker": {"enum": ["jimmy", "joe", "unclear"]},
          "quote": {"type": "string", "minLength": 10, "maxLength": 400},
          "start_s": {"type": "number", "minimum": 0, "maximum": 10235},
          "end_s": {"type": "number", "minimum": 0, "maximum": 10235},
          "timestamp": {"type": "string", "pattern": "^[0-9]{2}:[0-5][0-9]:[0-5][0-9]$"},
          "youtube_url": {"type": "string", "pattern": "^https://www\\.youtube\\.com/watch\\?v=WdWVlQgkVe4&t=[0-9]+s$"},
          "context": {"type": "string"},
          "auto_caption_text": {"type": "string"},
          "wording_verified": {"type": "boolean"},
          "speaker_verified": {"type": "boolean"},
          "include": {"type": "boolean", "description": "true = Jimmy Carr quote that belongs in the catalog"},
          "notes": {"type": "string"}
        }
      }
    }
  }
}
```
Extra rule enforced by `validate_quotes.py`: `end_s > start_s`; any id in `data/selection.json` must have `speaker == "jimmy"`, `wording_verified`, `speaker_verified`, `include` all true.

---

## 5. GUARDRAILS FOR THE EXECUTOR

1. **Truth over coverage.** A shorter video with verified quotes beats a longer one with doubtful ones. Never "fix up" a quote to sound better.
2. **Attribution always visible**: every quote card shows `— Jimmy Carr · HH:MM:SS`.
3. **No real likeness / voice**: generic template puppets, narrator TTS voice (`en-GB-RyanNeural`), no podcast audio in the final mix.
4. **Deterministic**: all timing from `cues.json`; re-running Phases 6c→8 must reproduce the same video.
5. **Long jobs** (Whisper, full render): run in background, poll logs; don't restart a job that is still progressing.
6. **Stop and ask the owner** if: the video is unavailable/age-gated for yt-dlp; a topic has zero Jimmy quotes; image generation repeatedly produces people/text after 3 tries; LUFS cannot reach −14 ± 1.
7. **Commit after every phase** with the message given; never commit `data/source/` or `.venv/`.

---

## 6. FINAL REPORT (what the executor returns to the owner)

- Path + duration of `final-explainer.mp4` and the `ffprobe` / `ebur128` output lines.
- Count of quotes per topic in `data/quotes.json` (total / verified / used in video).
- The list of featured quotes with their YouTube timestamp links.
- Any dropped topics or unverified quotes and why.
- Branch name and commit list (`git log --oneline main..HEAD`).
