# INVENTORY — v1 Project Structure & Build Pipeline

## 1. How v1 Was Built
- **Engine:** Custom Playwright Chromium + SVG DOM renderer (`explainer/viral-explainer-skill/src/index.html` + `src/scenes.js` + `src/puppet.js`) piped frame-by-frame at `30 fps` into `ffmpeg` (`libx264`, `yuv420p`, BT.709, CRF 17), then mixed with `src/mix_audio.py` (two-pass linear `loudnorm` to `-14.0 LUFS`).
- **Not HyperFrames:** v1 does **not** use HyperFrames, GSAP, `composition.css`, or `vo.json`. It uses the vendored `cartoon-explainer-videos` (`viral-explainer-skill`) template with 2D SVG puppets and 5 AI-generated 1920×1080 PNG backgrounds.

## 2. File Locations (v1, read-only)
| Artifact | Path | Notes |
|---|---|---|
| Final v1 MP4 | `explainer/viral-explainer-skill/out/final-explainer.mp4` | 105.133 s, 1920×1080, 30 fps, H.264 + AAC 48 kHz |
| Silent video | `explainer/viral-explainer-skill/out/video_silent.mp4` | 3,154 frames @ 30 fps (gitignored) |
| Narration script | `explainer/viral-explainer-skill/example/script.txt` | 252 words, 6 paragraphs |
| Scene composition | `explainer/viral-explainer-skill/src/scenes.js` | 1,124 lines; `renderScene1`..`renderScene6` + `renderQuoteCard` |
| Puppet rig | `explainer/viral-explainer-skill/src/puppet.js` | 459 lines; `PuppetRig.renderPuppet` |
| HTML stage | `explainer/viral-explainer-skill/src/index.html` | 88 lines; SVG `#root` (`1920×1080`), Montserrat & Inter fonts |
| Renderer | `explainer/viral-explainer-skill/src/render.py` | Playwright headless Chromium → PNG pipe → FFmpeg |
| Voiceover | `explainer/viral-explainer-skill/src/tts_free.py` | `edge-tts` (`en-GB-RyanNeural`), outputs `audio/vo.wav` + `audio/vo_envelope.json` |
| Word timings | `scripts/vo_word_timings.py` | Whisper `small.en` on `audio/vo.wav` → `audio/vo_words.json` + `audio/cues.json` |
| Audio mixer | `explainer/viral-explainer-skill/src/mix_audio.py` | Voice + synth ambient chord bed + synth UI SFX → `-14.0 LUFS` linear loudnorm |
| Backgrounds | `explainer/viral-explainer-skill/example/bg/*.png` | 5 × 1920×1080 PNGs (`bg_studio`, `bg_ai_lab`, `bg_phone_room`, `bg_late_night`, `bg_comedy_stage`) |
| Quote catalog | `data/quotes.json`, `data/quotes.md`, `data/selection.json` | 32 audited quotes from JRE #2571 (29 verified, 8 featured) |

## 3. How Timing Is Worked Out in v1
1. `tts_free.py --voice en-GB-RyanNeural` synthesizes the entire `example/script.txt` into a single `audio/vo.wav` (`104.136 s`) and computes a 30 fps RMS amplitude envelope (`audio/vo_envelope.json`).
2. `scripts/vo_word_timings.py` runs Whisper `small.en` (`word_timestamps=True`) on `audio/vo.wav` to produce `audio/vo_words.json` (246 words).
3. `vo_word_timings.py` fuzzy-matches each quote and scene bridge phrase in `vo_words.json` to emit `audio/cues.json` (`scenes.S1..S6` start/end, `quotes.<id>.appearAt`, `highlightWords[]`).
4. `render.py` injects `VO_ENVELOPE` and `CUES` into `window` and calls `window.renderFrame(t)` for every frame `t = f / 30.0`.
5. `mix_audio.py` normalizes `vo.wav` to `-14.2 LUFS`, synthesizes a 7-chord ambient pad (`-38.5 LUFS`) and hardcoded `SFX_EVENTS`, sums them, and applies two-pass linear `loudnorm` (`-14.0 LUFS`, `-1.5 dBTP`).
