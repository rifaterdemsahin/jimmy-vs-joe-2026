# Jimmy Carr on AI, Social Media, Addiction & Passion — Cartoon Explainer (`JRE #2571`)

> Unofficial fan explainer. All featured quotes are verbatim, timestamp-verified statements by Jimmy Carr from [Joe Rogan Experience #2571 - Jimmy Carr](https://www.youtube.com/watch?v=WdWVlQgkVe4) (28 Oct 2026). Zero voice cloning, zero podcast audio/video reuse, and generic 2D SVG puppets only.

## Overview

- **Final Rendered Video:** `explainer/viral-explainer-skill/out/final-explainer.mp4` (`1920x1080`, `30.00 fps`, `H.264 + 48 kHz AAC`, `-14 LUFS`, `105.14 s`)
- **Verified Quote Catalog:** [`data/quotes.md`](data/quotes.md) and [`data/quotes.json`](data/quotes.json) (32 total candidates audited with Whisper `medium.en` + video frame speaker checks; 29 verified Jimmy Carr quotes; 8 featured in the video)
- **Visual Preflight QA:** [`docs/qa/preflight-notes.md`](docs/qa/preflight-notes.md) + 12 stills in `explainer/viral-explainer-skill/preflight/`
- **Execution Plan:** [`docs/plans/2026-12-01-jimmy-carr-quotes-explainer.md`](docs/plans/2026-12-01-jimmy-carr-quotes-explainer.md)

## How to Rebuild End-to-End (Phases 2 → 8)

```bash
# Phase 2: Download source auto-captions, audio & 480p video, then build episode transcript
./scripts/fetch_source.sh
python3 scripts/build_transcript.py

# Phase 3: Scan keyword windows & generate candidate quotes
python3 scripts/find_candidates.py

# Phase 4: Re-transcribe candidate clips with Whisper medium.en, grab speaker frames & validate catalog
explainer/.venv/bin/python scripts/verify_clips.py --extract
explainer/.venv/bin/python scripts/verify_clips.py --build-md
explainer/.venv/bin/python scripts/validate_quotes.py --check-script

# Phase 6c: Synthesize en-GB-RyanNeural voiceover & align word-level cues
explainer/.venv/bin/python explainer/viral-explainer-skill/src/tts_free.py --voice en-GB-RyanNeural
explainer/.venv/bin/python scripts/vo_word_timings.py

# Phase 7: Mandatory 12-still visual preflight QA
explainer/.venv/bin/python explainer/viral-explainer-skill/src/render.py --preflight

# Phase 8: Full 1080p30 render + two-pass linear loudnorm (-14.0 LUFS) master
DUR=$(python3 -c "import json;print(round(json.load(open('explainer/viral-explainer-skill/audio/vo_envelope.json'))['duration']+1.0,2))")
explainer/.venv/bin/python explainer/viral-explainer-skill/src/render.py --full --duration "$DUR"
explainer/.venv/bin/python explainer/viral-explainer-skill/src/mix_audio.py
```

## Disclaimer

Unofficial fan explainer created for educational and commentary purposes. All spoken audio is synthesized documentary narration (`en-GB-RyanNeural`), and all characters are generic modular 2D SVG puppets. Watch the full original episode on YouTube: <https://www.youtube.com/watch?v=WdWVlQgkVe4>.
