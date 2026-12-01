# Cartoon Explainer Videos — Viral Explainer Studio

A self-contained **1920x1080 • 30.00 fps** animated 2D business & economics explainer video workspace powered by [`viral-explainer-skill`](./viral-explainer-skill/SKILL.md), paired with a web studio offering dedicated **Prerequisites**, **Render & Live SVG Stage**, and **Reusable Prompt Template** pages — deployed live on **Fly.io**.

- **Live Fly.io App:** https://cartoon-explainer-videos.fly.dev
- **Prerequisites Page:** https://cartoon-explainer-videos.fly.dev/prerequisites
- **Render & Video Page:** https://cartoon-explainer-videos.fly.dev/render
- **Template & Prompt Studio:** https://cartoon-explainer-videos.fly.dev/template

---

## Project Structure

```text
cartoon-explainer-videos/
├── viral-explainer-skill/           # Complete 5-layer $0 30fps SVG explainer engine
│   ├── SKILL.md                     # Architectural rules, color palette & QA checklist
│   ├── SETUP.md                     # 6-step local quickstart guide
│   ├── prompts/backgrounds.md       # 3 character-free comic-ink room prompt templates
│   ├── assets/fonts/                # Self-hosted Montserrat & Inter variable fonts
│   ├── example/
│   │   ├── script.txt               # Costco FY2025 narration script (~150 wpm)
│   │   └── bg/                      # 3 character-free comic-ink 16:9 PNG rooms
│   ├── src/
│   │   ├── index.html               # 1920x1080 SVG stage + radial gradients & defs
│   │   ├── puppet.js                # Modular 2D SVG puppet rig (rotating sleeves, blinks, props)
│   │   ├── mapdata.js               # Compiled Natural Earth 50m vector coastlines
│   │   ├── build_mapdata.py         # Recompile Natural Earth 50m map for any region worldwide
│   │   ├── scenes.js                # Deterministic 7-scene timeline driven by window.renderFrame(t)
│   │   ├── tts_free.py              # $0 neural voiceover (edge-tts) + 30fps lip-sync envelope
│   │   ├── tts_elevenlabs.py        # Optional ElevenLabs voiceover generator
│   │   ├── render.py                # Headless Chromium -> FFmpeg BT.709 H.264 renderer
│   │   └── mix_audio.py             # Ambient bed + UI SFX + Two-Pass Linear Loudnorm (-14 LUFS)
│   ├── preflight/                   # 12 exported 1080p visual QA stills
│   ├── audio/                       # Generated voiceover & vo_envelope.json
│   └── out/final-explainer.mp4      # Rendered 1920x1080 30.00 fps YouTube-ready MP4
├── public/                          # Studio Web UI (editorial comic-ink parchment theme)
│   ├── index.html                   # Overview & 5-layer architecture hub
│   ├── prerequisites.html           # Live system check, interactive setup checklist & OS commands
│   ├── render.html                  # MP4 player, 7 scene chapters, live SVG scrubber & QA gallery
│   ├── template.html                # Interactive prompt generator to reuse this style on new topics
│   ├── styles.css                   # Self-hosted fonts & editorial design tokens
│   └── nav.js                       # Shared navigation, header/footer & copy-to-clipboard UI
├── scripts/verify-build.js          # Build integrity verifier
├── server.js                        # Zero-dependency Node.js server with HTTP 206 video streaming
├── Dockerfile                       # Lightweight node:22-alpine production image
├── .dockerignore                    # Keeps Docker image small by excluding intermediate WAV/silent stems
├── fly.toml                         # Fly.io app config, HTTPS routing & /api/health check
└── package.json                     # Start, dev & build verification scripts
```

---

## Web Studio Pages

| Route | Purpose |
| :--- | :--- |
| `/` | Studio overview, 5-layer pipeline breakdown, and featured rendered video player. |
| `/prerequisites` | Live `/api/status` environment check, persistent 6-step setup checklist, macOS/Linux/Agent/Fly install tabs, and cost matrix. |
| `/render` | Full HTML5 MP4 player with 7 chapter jump buttons, interactive live 30fps SVG stage scrubber (`window.renderFrame(t)`), clickable 12-still preflight QA gallery, and copyable render commands. |
| `/template` | Interactive **Prompt Builder** with 5 presets (Costco reference, IKEA, NVIDIA, Printer Ink, Blank Custom). Generates a ready-to-paste **Master Coding-Agent Prompt**, **3 Comic-Ink Room Background Prompts**, and a **Starter Script + 7-Scene Blueprint** — plus 1-click `.md` pack download, clickable color palette swatches, and puppet rig cheat sheet. |

---

## Local Prerequisites & Setup

1. **Install FFmpeg and Python 3.12+**
   ```bash
   # macOS
   brew install ffmpeg python@3.12

   # Ubuntu / Debian
   sudo apt update && sudo apt install -y ffmpeg python3 python3-venv python3-pip
   ```

2. **Create a Python virtual environment and install Playwright + edge-tts**
   ```bash
   python3.12 -m venv .venv
   .venv/bin/pip install playwright edge-tts
   .venv/bin/playwright install chromium
   ```
   *(On macOS, `render.py` also automatically falls back to `/Applications/Google Chrome.app` if Playwright's bundled headless shell is not downloaded.)*

3. **Verify Node.js (>= 20)**
   ```bash
   node -v
   ```

---

## How the Explainer Video Was Created

The bundled video (**Costco's $1.50 Hot Dog Business Model**) was generated end-to-end for **$0** using the 4-step `viral-explainer-skill` pipeline:

1. **Generate Voiceover & 30fps Lip-Sync Envelope (`$0` neural `edge-tts`):**
   ```bash
   .venv/bin/python viral-explainer-skill/src/tts_free.py
   ```
   Produces `audio/vo.wav` (48 kHz stereo) and `audio/vo_envelope.json` (30fps normalized RMS mouth-open envelope).

2. **Run Mandatory Visual Preflight QA (~6 seconds):**
   ```bash
   .venv/bin/python viral-explainer-skill/src/render.py --preflight
   ```
   Exports 12 key 1920x1080 PNG stills into `viral-explainer-skill/preflight/`. Inspect every PNG to verify zero detached sleeves, zero clipped props, 1:1 waffle counter sync, and strictly inland map labels.

3. **Render Full 1080p 30.00 fps Video:**
   ```bash
   .venv/bin/python viral-explainer-skill/src/render.py --full --duration 59.2
   ```
   Pipes deterministic Chromium frames directly to FFmpeg (`BT.709`, `libx264`, `CRF 17`, `yuv420p`) into `out/video_silent.mp4`.

4. **Mix Audio & Master to YouTube `-14.0 LUFS`:**
   ```bash
   .venv/bin/python viral-explainer-skill/src/mix_audio.py
   ```
   Synthesizes the calm documentary chord bed and scene-aligned UI SFX, runs verified two-pass linear `loudnorm` (`-14.0 LUFS`, `-1.5 dBTP`), and muxes the final video to `viral-explainer-skill/out/final-explainer.mp4`.

---

## Reusing This Style for a New Video

1. Open the **Template & Prompt Studio** (`/template` locally at `http://localhost:30840/template` or live on Fly.io).
2. Enter your new topic, verified primary numbers, 3 room settings, map region/pins, and closing `DECODED:` punchline (or click a starter preset).
3. Copy the **3 Comic-Ink Room Background Prompts** into any free 16:9 image generator and save the 3 character-free PNGs into `viral-explainer-skill/example/bg/`.
4. Copy the **Master Coding-Agent Prompt** (or download the full `.md` bundle) and run it with **Claude Code**, **Antigravity**, or **$0 OpenCode + DeepSeek V4.1 Flash** inside this repo.
5. Run the 4 render commands above (`tts_free.py` -> `--preflight` -> `--full` -> `mix_audio.py`).

---

## Running the Web Studio Locally

The studio server uses Node.js built-in modules only (zero `npm install` needed) and defaults to port **30840** (above 30,000 to avoid local port collisions):

```bash
npm run build
npm start
# Open http://localhost:30840 in Google Chrome
```

---

## Deploying to Fly.io

This project ships with a production `Dockerfile`, `.dockerignore`, and `fly.toml` configured for a lightweight 256 MB `node:22-alpine` machine with HTTPS, HTTP `206 Partial Content` byte-range video streaming, and automatic health checks (`/api/health`).

### Step-by-Step Fly.io Deployment Process

1. **Install and authenticate `flyctl`:**
   ```bash
   brew install flyctl
   fly auth login
   fly auth whoami
   ```

2. **Verify the local build and rendered video exist before deploying:**
   ```bash
   npm run build
   ```
   Confirms all web pages, `viral-explainer-skill` assets, preflight stills, and `viral-explainer-skill/out/final-explainer.mp4` are present and valid.

3. **Review `.dockerignore` and `Dockerfile`:**
   - `.dockerignore` excludes `.venv/`, `.git/`, and huge intermediate audio/video stems (`video_silent.mp4`, `stem_*.wav`, `master_mix.wav`, `vo.wav`), while **including** `viral-explainer-skill/out/final-explainer.mp4`, `audio/vo_envelope.json`, `preflight/*.png`, `assets/fonts/`, `example/bg/`, and `src/`.
   - `Dockerfile` uses `node:22-alpine`, sets `PORT=8080` and `HOST=0.0.0.0`, and runs `node server.js`.

4. **Create the Fly.io app (first deployment only):**
   ```bash
   fly apps create cartoon-explainer-videos --org personal
   ```
   *(If the app name is already taken globally on Fly.io, update `app = '...'` in `fly.toml` to a unique name first.)*

5. **Deploy with remote Docker build (`fly deploy`):**
   ```bash
   fly deploy --remote-only
   ```
   Fly.io uploads the build context, builds the container image on a Fly remote builder, boots the machine in region `lhr`, and verifies `GET /api/health` returns HTTP `200`.

6. **Verify the live deployment:**
   ```bash
   fly status
   curl -I https://cartoon-explainer-videos.fly.dev/
   curl -I https://cartoon-explainer-videos.fly.dev/prerequisites
   curl -I https://cartoon-explainer-videos.fly.dev/render
   curl -I https://cartoon-explainer-videos.fly.dev/template
   curl -s https://cartoon-explainer-videos.fly.dev/api/health
   ```

7. **View logs or redeploy after rendering a new video:**
   ```bash
   fly logs
   fly deploy --remote-only
   ```
