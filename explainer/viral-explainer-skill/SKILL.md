---
name: viral-explainer
description: Build crisp 30 fps animated editorial business & economics explainer videos for $0 video generation using modular 2D SVG puppets, 3 character-free comic-ink room backgrounds, warm parchment data cards, real Natural Earth vector maps, and deterministic Playwright + FFmpeg rendering. Works with Claude Code or 100% free open-weight coding models (OpenCode + DeepSeek V4.1 Flash / GLM 5.3).
---

# Viral Explainer Skill

Create clean, broadcast-grade 2D animated business and economics explainer videos at **1920x1080, 30.00 fps** for **$0 video generation** — with zero AI character morphing, zero static slideshow feel, and 100% deterministic typography and chart timing.

## Supported Coding Agents (Paid or 100% `$0` Free)
- **Paid path (Claude Code):** Copy this folder to `~/.claude/skills/viral-explainer-skill` and prompt Claude directly.
- **100% `$0` Free path (OpenCode + built-in free `DeepSeek V4.1 Flash`, zero API key):** Open this folder in OpenCode (`opencode -m opencode/deepseek-v4.1-flash-free`) and point it at `SKILL.md` — or connect any free open-weight coding model (`DeepSeek V4.1`, `GLM 5.3`) via OpenCode or FreeLLMAPI.
- **Why free open-weight models work cleanly here:** `src/puppet.js`, `src/mapdata.js`, `src/render.py`, `src/tts_free.py`, and `src/mix_audio.py` are already prebuilt. The coding model only needs to wire your verified facts into `example/script.txt` and `src/scenes.js`. Always run `python3 src/render.py --preflight` and inspect every exported frame carefully before the full render.

## Architecture: The 5-Layer Pipeline

1. **Layer 1 — Verified Primary Facts First:**
   - Gather concrete, verifiable public numbers (SEC Form 10-K filings, official annual reports, public supply-chain disclosures) before scripting.
   - Keep narration calm, crisp, and analytical (~145–160 wpm, short declarative sentences, exact numbers spoken on cue).

2. **Layer 2 — 3 Character-Free Illustrated 2D Room Backgrounds (`$0`):**
   - Generate just 3 clean comic-ink 2D empty room scenes using `prompts/backgrounds.md` (no people, no text, no logos; thick `#1B1E23` line art matching puppet strokes).
   - Place them in `example/bg/` (or update the paths in `src/scenes.js`).
   - Draw foreground counters and executive desks in SVG **on top of** puppet torsos so characters stand and sit behind surfaces cleanly.

3. **Layer 3 — Modular 2D SVG Puppet Rig (`src/puppet.js`):**
   - Pure white circular head (`#FFFFFF`) with subtle lower-right crescent face shading (`#DCE2EA`) and chunky `#1B1E23` outline (`6.5px`).
   - Snug `12px` collar-fitted neck (avoid tall stick necks).
   - Expressive eyes: vertical black ovals with upper-left white glint, staggered 3-frame blink cycles every ~2.6–3.4s, optional half-closed skeptical horizontal eyelids, independent animated eyebrows, and VO-amplitude-driven mouth shapes (`vo_envelope.json`).
   - **Rotating sleeves inside each upper-arm `<g>` transform** so raising arms never leaves detached armpit flaps.
   - Hand-locked vector props (food trays, drinks, clipboards with animated red circles, annual report binders, membership cards) moving in exact forward kinematics.

4. **Layer 4 — Warm Parchment Data Cards, Natural Earth Maps & Dark Thesis Card (`src/scenes.js`, `src/mapdata.js`):**
   - **Warm parchment canvas:** radial `#F7F3EA` -> `#DFD6C2` vignette, bold `Montserrat` (`900`) headlines, `#1B1E23` `5px` rounded borders, bottom-left `#3A3D40` `SOURCE:` citation pill.
   - **Exact Editorial Palette:**
     - Charcoal ink & borders: `#1B1E23`
     - Hero yellow callouts & highlighter: `#FFD43B`
     - Money/revenue green: `#27A563` / `#58A266`
     - Secondary segment orange: `#E67E22`
     - Alert/accent red: `#E04848`
     - Retention/metric teal: `#2A92A8`
     - Dark closing thesis backdrop: `#262930` -> `#111316` with white-bordered yellow `DECODED:` pill.
   - **Strict Visual Rules:**
     - Only connect **additive** dollar slices with solid black arrows; visually separate rates or secondary drivers with dotted grey arrows.
     - Always lock animated numeric counters **1:1** to the exact rendered chart element count (`displayCents = filledSquareCount`).
     - Always compile real simplified **Natural Earth `50m`** vector coastlines (`src/build_mapdata.py`) for maps — never hand-draw low-vertex map polygons.
     - Keep every scene alive with eased camera push-ins (`1.0x -> 1.15x`), subtle parallax, blinks, gestures, highlight sweeps, and crisp spring reveals.

5. **Layer 5 — Deterministic Voiceover, Preflight QA, 30 fps Render & YouTube Audio Master:**
   - Generate voiceover + 30 fps lip-sync envelope (`audio/vo.wav`, `audio/vo_envelope.json`) via `$0` `python3 src/tts_free.py` (or optional `python3 src/tts_elevenlabs.py` with `ELEVENLABS_API_KEY`).
   - **Mandatory 2-second visual preflight BEFORE full render:**
     ```bash
     python3 src/render.py --preflight
     ```
     Inspect EVERY exported PNG in `preflight/` to catch overlapping arms, clipped props, misplaced map labels, or out-of-sync counters before running the full render.
   - **Full 1080p30 Render & Two-Pass Linear Loudnorm Master:**
     ```bash
     python3 src/render.py --full && python3 src/mix_audio.py
     ```
     Outputs YouTube-ready BT.709 H.264 + 48 kHz AAC (`-14.0 LUFS`, `-1.5 dBTP`, verified linear loudnorm) to `out/final-explainer.mp4`.

## Quality Checklist Before Publishing Any Explainer
- Zero detached sleeves, zero lollipop necks, zero prop-to-counter or prop-to-edge clipping.
- Every spoken number appears on screen right on the spoken cue (never spoiled scenes early).
- Every chart arrow matches additive math; every animated counter matches visible filled units 1:1.
- Map pins sit on accurate lat/lon land coordinates with inland labels that never cross oceans or lakes.
- Final MP4 plays smoothly at 30.00 fps with clear voice ~24 LU above ambient bed and clean `-14 LUFS` loudness.
