# SPEC DIGEST — Chart-Paper Explainer Style (`MASTER_SPEC.md`)

One-page QA checklist distilled from `rifaterdemsahin/local-ai-setup-plan/video/MASTER_SPEC.md` (this wins if anything in the project brief disagrees with it).

## 1. Format & Core Message
- **Video format:** 16:9, `1920×1080`, `30 fps`, **4–18 min** long-form.
- **Spine:** One thesis argued with real numbers, scene by scene (`1 scene = 1 voice line = 1 picture of 1 idea`).
- **Core message (§1, §6.10):** **AI is moving fast and raising what's expected of everyone's skills: we need to build with AI and learn to fix it.** Must appear in Scene 2, throughout the rules, in the recap, and in the CTA.
- **Engine:** HyperFrames (HTML + CSS + GSAP on a paused, seekable timeline → MP4).
- **Honesty:** Sources live in `SPEC.md §Sources` and the YouTube description — **never on screen** (no `VERIFY`/source lower-thirds on screen). Source caveats stay in narration.

## 2. Design System & Tokens (§7)
- **Light "chart paper"** (`~70%` of scenes, max ~4 light in a row): `--paper: #F3F0E8` + 96 px grid lines (`rgba(14,22,38,.055)` 2 px).
- **Dark "cockpit"** (reframe Scene 2, principle, hero case, close): `#0A1020` + 96 px grid (`rgba(11,181,164,.09)`).
- **Ink & Grey:** `--ink: #0E1626` (text, structural lines), `--grey: #5F6A7D` (labels, source lines).
- **Colour grammar (strict meaning, never decoration):**
  - `--orange: #E5470E` (`#C2410C` on white for 4.5:1 contrast) = decline, cost, loser, warning.
  - `--teal: #08897C` on paper / `#0BB5A4` on dark = growth, winner, answer.
  - Card: `#FFFFFF`, 3 px `rgba(14,22,38,.12)` border, 28 px radius, shadow `0 24px 60px rgba(14,22,38,.09)`.
- **Typography (bundled in HyperFrames):**
  - Headline `.h`: **Outfit 800**, 84 px, top 120 px, max-width 1700 px (`<em>` = orange, `<strong>` = teal; 1 emphasised phrase).
  - Kicker `.kick`: **JetBrains Mono 600**, **28 px**, +14% tracking, caps, top 64 px.
  - Big numbers `.num` / `.big`: **Archivo Black**, 90–300 px.
  - Body `.sub` / card `p`: **Inter 500**, 32–36 px.
  - Labels `.mono`: **JetBrains Mono 600** caps, **≥ 28 px** (only name-badge small text ≥ 18 px).
  - **Floor:** Nothing below **28 px**. Cut words, never shrink type.
- **Grid & Margins:** 96 px outer margins (`x: 96–1824`, `y: 64–1040`). Keep `y > 960` free in rule scenes for `.tracker`. Hero ≥ 40% of frame.
- **Emoji (§7.5):** ~1 per headline / rule banner / card label / chip / recap row; **never** inside numbers/count-ups, never several in a row.

## 3. Banned Visuals (§19)
- Neon, glow, lens flares, particles.
- Purple/blue gradients, glass cards.
- Everything appearing at once; text that moves while it's read.
- KPI grids of decorative numbers; logos docked in corners (only Scene 1 name badge & CTA Skool logo, both inside cards).
- Profanity; on-screen `VERIFY`/source lower-thirds; finished diagrams dropped in one go.

## 4. Motion Vocabulary & Cue Timing (§8)
- **Timeline maths:** `VO_LEAD = 0.4 s`, `GAP = 1.0 s`, `OVERLAP = 0.7 s` (wipe), `END_HOLD = 3.0 s`.
- **Allowed moves only:** `clipPath` wipe (0.7 s), scene push `1.00 → 1.03` (linear), headline rise (`40 px + fade`, 0.8 s at +0.5 s), `rise` / `riseX`, `pop` (scale 0→1 + fade from 0), `fade`, `grow` / `growX`, `draw`, `count`, `to`, `ride`, `drain`.
- **Cue timing:** Reveal on the word that names the thing (`w:word`), **never in the last 10%** of a line. No number on screen before its reveal animation.

## 5. Script & Retention Structure (§6)
- **Line length:** `1 scene = 1 voice line ≈ 35–60 words ≈ 14–25 s` (~150 wpm, ~3:1 condensation). No profanity. Numbers written as words in `vo.json` ("four or five"), shown as figures on screen.
- **Retention arc:**
  1. **Hook (Scene 1):** bold line + headline number within ~12 s + bottom-right **🪪 Name badge** (*Rifat Erdem Sahin*, Claude Certified Architect + Developer badges) from second 1.
  2. **Creator Intro (Scene 2/right after hook):** **👋 Intro card** (`assets/me.jpg`, employer chips + **GitHub Top 1% chip**, UK base, mission, "views are my own", `Şahin` in TTS).
  3. **Core-Message Scene:** old deal is dead, state core message, promise N rules.
  4. **Signposted Rules** (`"Rule one: …"`) + bottom-left **rule tracker** (`1 · 2 · 3 · 4`) + **Rule 2 Skool banner** (`skool.com/delivery-pilot-8938`).
  5. **Pattern interrupts** every ~60 s or 3+ data scenes + **open loops** bridging sections.
  6. **Recap (second-last scene):** centred recap of rules (build/fix clauses) + core message + comment question.
  7. **Outro CTA (last scene):** reused `cockpit-dusk.mp4` + **Skool logo** on white rounded pill (`Delivery Pilot on Skool`, free for students, "link in the description", "see you in the cockpit").

## 6. Voiceover, Audio & B-Roll Ladder (§9–10)
- **Phase 1 VO:** **Kokoro** (`bm_george`, speed 1.0), `VO_VOL = 0.63`, **no music** (judge the story). Mean loudness **≈ −22 dB** (`volumedetect` / `ebur128`), peak ≈ −5 dB, no clipping, no unscheduled gaps.
- **Phase 2 VO (after Spend Gate):** ElevenLabs `George` via fal with exact word timings + 1 CassetteAI track (`VO_VOL 0.68` + music `0.76` ≈ −22 dB).
- **B-roll ladder (cheapest honest rung first):** (1) Own footage → (2) Canva Pro 16:9 composed export → (3) Free no-watermark stock (Pexels/Pixabay/Mixkit/Coverr) → (4) CC product photos + local Flux restyle → (5) Reused clips (`cockpit-dusk.mp4`) → (6) Paid AI video (last resort, Phase 2 only). Never fake a product UI.

## 7. QA Gates (§15)
- `plugin-cli.mjs check`: **0 errors**.
- Contact sheets + snapshots at 90% and cue points: check overflow, clipping, `< 28 px` text, colour misuse, banned effects.
- Audio: `ebur128` + `volumedetect` near −22 dB, zero clipping, no long gaps.
- Re-transcribe render and diff against script; audit every cue offset; build `/sanity.html` (0 FAIL) + `AGENT_FEEDBACK.md`.
