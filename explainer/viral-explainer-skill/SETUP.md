# Setup Guide — Viral Explainer Skill

Build crisp 1080p 30 fps animated business explainers locally with **$0 video generation** — using either **Claude Code (paid)** or **OpenCode + free open-weight coding models (`$0` end-to-end)**.

## 6-Step Quickstart

### Step 1 — Install the free render and voice tools
```bash
pip install playwright edge-tts && playwright install chromium
```
Make sure `ffmpeg` is installed and on your `PATH` (on macOS: `brew install ffmpeg`; on Ubuntu/Debian: `sudo apt install ffmpeg`).

*Why:* gives your computer a headless browser to render crisp 30 fps code animations, a free voice generator, and FFmpeg to encode the final MP4.

### Step 2 — Plug the skill into Claude Code (paid) or OpenCode + DeepSeek V4.1 (100% `$0` free)
- **Paid path (Claude Code):**
  ```bash
  cp -r viral-explainer-skill ~/.claude/skills/viral-explainer-skill
  ```
- **100% `$0` Free path (OpenCode + built-in free `DeepSeek V4.1 Flash`, zero API key):**
  ```bash
  brew install opencode
  cd viral-explainer-skill
  opencode -m opencode/deepseek-v4.1-flash-free
  ```
  Then point OpenCode directly at `SKILL.md` (or connect any free open-weight coding model like `DeepSeek V4.1` or `GLM 5.3` via OpenCode or FreeLLMAPI). Because `src/puppet.js`, `src/mapdata.js`, `src/render.py`, `src/tts_free.py`, and `src/mix_audio.py` are already prebuilt, free coding models only need to wire your facts into `src/scenes.js` and `example/script.txt`.

*Why:* loads the prebuilt puppet rig, warm cream data-card templates, real Natural Earth map generator, and animation rules automatically so either Claude or a free open-weight model only has to wire your facts into scenes.

### Step 3 — Generate three character-free comic-ink room backgrounds
Paste the three prompts from `prompts/backgrounds.md` into any free image generator — or test right away with the three sample backgrounds already included in `example/bg/`.

*Why:* you only need three matching illustrated rooms for an entire video, and the code layers counters and desks right in front of the characters.

### Step 4 — Give your coding agent your topic and verified facts
Open Claude Code or OpenCode inside your working copy of `viral-explainer-skill` and prompt:
```text
Read SKILL.md and build a 60-second animated explainer on [your topic] using these verified facts: [paste facts].
```
To generate a `$0` voiceover + mouth-sync envelope from `example/script.txt`:
```bash
python3 src/tts_free.py
```
*(Optional: if you prefer ElevenLabs, export `ELEVENLABS_API_KEY` and run `python3 src/tts_elevenlabs.py`.)*

*Why:* the agent writes the narration, generates the free voiceover with mouth-sync timing, and wires every puppet gesture and chart number in code so nothing morphs or hallucinates.

### Step 5 — Run the two-second visual preflight check
```bash
python3 src/render.py --preflight
```
Open EVERY PNG inside `preflight/` and inspect it carefully (especially when using free open-weight models) to catch bad map pins, misaligned arms, overlapping labels, or mismatched counters before rendering a full minute of video.

*Why:* exports key frames from every scene in two seconds so you catch visual issues before committing to a full 30 fps render.

### Step 6 — Render the full 30 fps video and mix the audio
```bash
python3 src/render.py --full && python3 src/mix_audio.py
```
Your finished 1920x1080 30 fps MP4 (BT.709 H.264 + 48 kHz AAC mastered to `-14 LUFS`) is saved to `out/final-explainer.mp4`.

*Why:* renders every frame at 1080p30, mixes the voice, subtle background bed, and UI clicks to YouTube loudness, and saves the finished MP4 so you can watch it yourself before uploading.

## Updating the Vector Map for Any Country or Region
Run `python3 src/build_mapdata.py` (downloads public Natural Earth 50m GeoJSON and compiles clean SVG paths into `src/mapdata.js`). Edit `LON_CENTER`, `LAT_CENTER`, `SCALE`, and pin lat/lon coordinates in `src/build_mapdata.py` to target any region worldwide.
