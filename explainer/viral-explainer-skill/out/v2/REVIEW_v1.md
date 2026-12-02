# v1 Review — `final-explainer.mp4` vs. `MASTER_SPEC.md`

**Target file reviewed (read-only):** `explainer/viral-explainer-skill/out/final-explainer.mp4`
**Technical summary:** `1920×1080`, `30 fps`, H.264/AAC `48 kHz` stereo, `105.133 s` (`1m45s`), `33.29 MB`, `I = -14.0 LUFS`, `LRA = 2.9 LU`, `mean_volume = -17.4 dB`, `max_volume = -1.8 dB`.
**Evidence sources:** `ffprobe`, `ebur128`, `volumedetect`, `silencedetect`, `qa/sheet_2s_01.png`–`03.png`, `qa/sheet_sc_01.png`, and `qa/v1_transcript.json`.

---

## 1. 5-Line Verdict

1. **What works:** Technical delivery is clean — crisp `1920×1080` `30 fps` video, zero clipping (`Peak -1.8 dBFS`), legible large serif/sans quote typography, and verified verbatim quotes with exact timestamps (`— Jimmy Carr · HH:MM:SS`).
2. **What hurts retention most (structure):** At `1:45` (`105.133 s`), v1 is far shorter than the `4–18 min` target and lacks the entire retention spine: no Creator Intro, no Core Message, no signposted Rules or Rule Tracker, no Pattern Interrupts, and no Skool CTA / Outro Kit.
3. **What hurts retention most (visual monotony):** For `87 s` (`00:09.65–00:97.05`, `f2s_006`–`f2s_049`), every content scene repeats the exact same split layout (static left SVG puppet + right parchment quote card) with zero charts, stat cards, receipts, or B-roll.
4. **Design system mismatch:** Built with custom Playwright SVG puppets and AI-illustrated backgrounds using yellow/red/green/purple-blue accents rather than the HyperFrames HTML/GSAP **chart-paper (`#F3F0E8`) / dark-cockpit (`#0A1020`)** system and strict **orange = decline / teal = growth** color rule.
5. **Audio & pacing mismatch:** Loudness (`-14.0 LUFS` / `-17.4 dB` mean) is ~8 dB hotter than Phase 1 spec (`≈ -22 dB` Kokoro VO, no music bed), with a `0.98 s` dead-air gap at `00:29.35–00:30.33` and hard cuts (`sc_001`–`sc_004`) instead of `0.7 s` `clipPath` wipes.

---

## 2. Issue Table

| timecode | scene | spec rule | problem | severity (P0/P1/P2) | proposed fix |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `00:00–01:45` | All (`S1–S6`) | Format & Duration (`4–18 min`, `~20–35` scenes) | Total runtime is `105.133 s` (`1m45s`) across only 6 scenes; S2–S5 cram 2 quotes/ideas into each scene (`f2s_006`–`f2s_049`). | **P0** | Expand into `~14–16` single-idea scenes (`~4–5 min` target) with one idea and one `35–60` word (`14–25 s`) VO line per scene. |
| `00:00–01:45` | All (`S1–S6`) | Engine & Design Tokens (`#F3F0E8` chart paper / `#0A1020` cockpit, orange vs teal) | Uses custom SVG puppets + AI backgrounds with yellow `#FFD43B`, red `#E04848`, green `#27A563` (`sheet_2s_01.png`–`03.png`) instead of chart-paper/cockpit tokens and strict orange (`#E5470E`) = decline / teal (`#08897C`) = growth. | **P0** | Rebuild in HyperFrames HTML/CSS/GSAP using `--bg: #F3F0E8` for data/evidence scenes, `--dark: #0A1020` for turning points/close, and orange/teal semantic coding. |
| `00:09–01:37` | `S1–S6` | Retention Structure (Hook → Creator Intro → Core Message → Signposted Rules + Tracker → Pattern Interrupts → Recap → Skool CTA → Outro) | Missing Creator Intro (`assets/me.jpg` + proof chips), missing Core Message (*AI moving fast, rising bar, build with it & learn to fix it*), missing Rule Banners + `.tracker`, and missing Skool CTA + Outro Kit. | **P0** | Insert Creator Intro + Core Message in Scene 2–3, frame insights as 3–4 Signposted Rules with `.tracker`, add Pattern Interrupts every 2–3 scenes, and close with Recap + Skool CTA + Outro Kit. |
| `00:00–00:09` | `S1` (`f2s_001`–`005`) | Banned Visuals (§19: no on-screen `VERIFY`/source lower-thirds) & Typography (`>= 28 px`) | Displays `SOURCE: JRE #2571 (YouTube, 28 Oct 2026)` pill at `22 px` (`< 28 px` floor) and omits the **🪪 Name badge** (*Rifat Erdem Sahin*, Claude Certified Architect + Developer). | **P1** | Remove the `SOURCE` lower-third (mention JRE #2571 verbally/in description) and add the `🪪` Name badge in the hook/intro. |
| `00:30–00:55` | `S3` (`f2s_016`–`028`) | Banned Visuals (no purple gradients, no glow) | `bg_phone_room.png` uses a purple-blue palette with glowing rectangular phone-screen aura (`sheet_2s_01.png` row 4, `sheet_2s_02.png` row 1). | **P1** | Replace illustrated background with chart-paper stat card / bar chart comparing `1 hr/wk` vs `4–5 hrs/day` (`28–35 hrs/wk`) in teal vs orange. |
| `00:09–01:37` | `S2–S5` (`f2s_006`–`049`) | Visual Grammar & B-Roll Ladder (`1` visual per scene, charts/stat cards/receipts, ~1 emoji per heading) | Four consecutive scenes (`87 s`) use the identical puppet + parchment quote-card layout with zero charts, zero stat cards, zero receipts, and zero heading emojis. | **P1** | Diversify components per scene: Bar Chart (`1 hr` vs `35 hrs/wk`), Stat Card (`-∞` / compounding attention), Receipt card (verbatim quote + timestamp), Rule Banners, and free/own B-roll. |
| `00:00–01:45` | All (`S1–S6`) | VO Levels & Phase 1 Audio (`≈ -22 dB`, Kokoro `bm_george`, no music in Phase 1) | `mean_volume: -17.4 dB`, `I: -14.0 LUFS` (`~8 dB` hotter than Phase 1 target) and includes ambient chord bed + SFX during draft stage. | **P1** | Use Kokoro `bm_george` at `VO_VOL = 0.63` (`≈ -22 dB` mean) with zero music/SFX in Phase 1; measure every VO clip before timing scenes. |
| `00:29–00:30` | `S2 → S3` (`sc_002`) | Pacing & Gap Spec (`0.7 s` wipe, `0.3–0.6 s` breathing room) | `silencedetect` logs `0.979875 s` silence (`29.35–30.33 s`) alongside a hard cut (`sheet_sc_01.png` `sc_002`). | **P2** | Replace hard cuts with `0.7 s` `clipPath` left-to-right wipes and tighten inter-scene pause to `0.4–0.5 s` driven by measured audio durations. |
| `00:54`, `01:30`, `01:36` | `S3, S5` (`f2s_028`, `046`, `049`) | Text Legibility (no moving/overlapping text while reading) | Mid-scene quote card crossfades briefly show two overlapping quote blocks simultaneously (`sheet_2s_02.png` row 2 col 3; `sheet_2s_03.png` row 2 cols 1 & 4). | **P2** | Put each quote in its own dedicated scene so text enters cleanly once, stays rock-steady while read, and exits cleanly via scene wipe. |
| `01:09–01:36` | `S4, S5` (`v1_transcript.json`) | Accuracy & Caveats + ASR Clarity | At `01:09.84–01:12.56`, Whisper drops `"we're"` (`"Boredom is a problem now massively overstimulated"`). At `01:29.76–01:36.24`, `"We don't stop playing..."` is presented without noting Carr is quoting George Bernard Shaw. | **P2** | Re-generate clean Kokoro VO with natural phrasing and add brief verbal/card attribution caveat for the Shaw quote. |

---

## 3. Retention Read (Where Viewers Drop Off & Why)

1. **`00:00–00:09` (`S1` Hook, `f2s_001`–`005`):** Opens with a generic puppet stage and a `SOURCE` lower-third instead of an immediate curiosity gap + personal stakes + **🪪 Name badge**. Viewers don't know *who* is speaking or *why* Jimmy Carr's podcast remarks matter to someone building with AI in 2026.
2. **`00:30–00:55` (`S3` Social Media, `f2s_016`–`028`):** By the third consecutive puppet + parchment card scene, visual novelty is exhausted. Having two quotes swapped mid-scene (`00:37` and `00:48`) creates a flat, repetitive rhythm where viewers tune out.
3. **`00:55–01:37` (`S4–S5` Addiction & Passion, `f2s_029`–`049`):** `87 seconds` without a pattern interrupt, rule tracker, or concrete data visual causes mid-video fatigue. There is no sense of progress toward a takeaway ("Rule 2 of 3").
4. **`01:37–01:45` (`S6` Decoded, `f2s_050`–`053`):** Ends abruptly in `8 s` with a generic tagline and a `22 px` fan disclaimer — zero practical next step, zero tie-back to the core AI-skills message, and no Skool community CTA / Outro Kit.

---

## 4. Top 10 Fixes (In Priority Order)

1. **Rebuild on HyperFrames HTML/GSAP with `MASTER_SPEC` Design Tokens (`P0`):** Switch from SVG puppets + illustrated rooms to `--bg: #F3F0E8` chart paper and `--dark: #0A1020` cockpit, with `Outfit` / `JetBrains Mono` / `Archivo Black` / `Inter`, all text `>= 28 px`, and strict orange (`#E5470E`) vs teal (`#08897C`) coding.
2. **Establish the Full Retention Spine (`P0`):** Structure v2 as: Hook (`S1`) → Creator Intro + Core Message (`S2–S3`) → 4 Signposted Rules (`S4–S13`, with `.tracker`) → Pattern Interrupts → Recap (`S14`) → Skool CTA (`S15`) → Outro Kit (`S16`).
3. **Anchor the Core Message Throughout (`P0`):** Connect every Carr insight to the core thesis: *"AI is moving fast and raising what's expected of everyone's skills — we need to build with AI and learn to fix it"* (e.g., don't outsource core skills to AI, reclaim `4–5 hrs/day` of phone attention to build, replace passive scrolling with active play/building).
4. **Enforce One Idea / One Scene / `35–60` Words (`P0`):** Split the crammed 2-quote scenes (`S2–S5`) into dedicated single-idea scenes so no quote cards overlap mid-scene (`f2s_028`, `046`, `049`) and every VO line lands cleanly in `14–25 s`.
5. **Replace Repetitive Quote Cards with Varied Spec Components (`P1`):** Use Bar Charts (`1 hr/wk` church vs `35 hrs/wk` phone), Stat Cards, Receipt cards (for verbatim Carr timestamps), and Rule Banners with ~1 emoji per heading.
6. **Add Creator Intro (`me.jpg` + Proof Chips) & Name Badge (`P1`):** Introduce Rifat Erdem Sahin (*Claude Certified Architect + Developer*, GitHub Top 1%) right after the hook so viewers trust the practitioner lens.
7. **Remove Banned Visuals (`P1`):** Strip the `SOURCE` lower-third in `S1`, eliminate the purple-blue glow in `S3` (`bg_phone_room.png`), and ban all neon/glow/particles.
8. **Include Rule 2 Skool Banner & Delivery Pilot Outro Kit (`P1`):** Add the Rule 2 Skool banner and close on `#0A1020` dark cockpit with `cockpit-dusk.mp4` + Skool CTA + Outro card.
9. **Switch Phase 1 Audio to Kokoro `bm_george` at `≈ -22 dB` (`P1`):** Generate clean dry VO (`VO_VOL = 0.63`, no music/SFX in Phase 1), measure every clip's exact duration, and fix the dropped `"we're"` + Shaw attribution caveat.
10. **Replace Hard Cuts with `0.7 s` `clipPath` Wipes & Tighter Gaps (`P2`):** Eliminate the `0.98 s` silence gap (`29.35–30.33 s`) and animate clean left-to-right `clipPath` transitions driven by measured VO end times.
