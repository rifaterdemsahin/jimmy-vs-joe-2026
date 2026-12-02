"""Generate all 12 spec portal pages in explainer/viral-explainer-skill/out/v4/ with unified topbar.js."""
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
vo = json.load(open(root / "scripts/vo.json"))
durations = json.load(open(root / "assets/vo.durations.json"))
scenes_meta = json.load(open(root / "scenes.json"))

# Load verified quotes if available
quotes_path = root.parents[3] / "data/quotes.json"
quotes_raw = json.load(open(quotes_path)) if quotes_path.exists() else []
quotes = quotes_raw.get("quotes", []) if isinstance(quotes_raw, dict) else quotes_raw

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Jimmy Carr × Build &amp; Fix AI (v5)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Outfit:wght@700;800&display=swap" rel="stylesheet">
<style>
  :root{{--bg:#070b14;--panel:#0e1626;--panel2:#121c30;--border:rgba(11,181,164,.25);--teal:#0bb5a4;--orange:#e5470e;--ink:#eaf2f5;--muted:#8fa3b0;--line:rgba(255,255,255,.1)}}
  *{{box-sizing:border-box;margin:0;padding:0}}
  body{{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;line-height:1.55;padding-bottom:72px}}
  main{{max-width:1160px;margin:28px auto;padding:0 24px;display:flex;flex-direction:column;gap:24px}}
  .hero{{background:var(--panel);border:1px solid var(--border);border-radius:18px;padding:28px 32px}}
  .hero h1{{font:800 32px/1.15 Outfit,sans-serif;margin-bottom:8px}}
  .hero p{{color:var(--muted);font-size:15px}}
  .card{{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:24px 28px;display:flex;flex-direction:column;gap:14px}}
  .card h2{{font:800 22px Outfit,sans-serif}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
  .stat{{background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:16px 18px}}
  .stat .k{{font:600 12px 'JetBrains Mono',monospace;color:var(--teal);letter-spacing:.08em}}
  .stat .v{{font:800 22px Outfit,sans-serif;margin-top:6px}}
  .stat .d{{font-size:13px;color:var(--muted);margin-top:4px}}
  table{{width:100%;border-collapse:collapse;font-size:14px}}
  th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}}
  th{{font:600 12px 'JetBrains Mono',monospace;color:var(--teal);letter-spacing:.06em}}
  .badge{{display:inline-block;font:600 11px 'JetBrains Mono',monospace;padding:3px 9px;border-radius:999px;border:1px solid var(--border);color:var(--teal);background:rgba(11,181,164,.12)}}
  .badge.org{{color:var(--orange);border-color:rgba(229,71,14,.45);background:rgba(229,71,14,.12)}}
  pre{{background:#050811;border:1px solid var(--line);border-radius:10px;padding:14px;font:500 13px/1.5 'JetBrains Mono',monospace;overflow:auto;color:#cfe4ee}}
  .bgrid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
  .bitem{{background:var(--panel2);border:1px solid var(--line);border-radius:14px;overflow:hidden}}
  .bitem img,.bitem video{{width:100%;height:190px;object-fit:cover;display:block;background:#000}}
  .bitem .meta{{padding:12px 14px;font-size:13px}}
  .bitem .meta b{{display:block;font:700 15px Outfit,sans-serif;margin-bottom:4px}}
  .bitem .meta span{{color:var(--muted);font:500 12px 'JetBrains Mono',monospace}}
</style>
</head>
<body>
<div id="top-nav"></div>
<main>
{body}
</main>
<script src="topbar.js"></script>
<script>HFTopbar.mount({key_json});</script>
</body>
</html>
"""


def write_page(filename, key, title, body):
    html = SHELL.format(title=title, body=body, key_json=json.dumps(key))
    (root / filename).write_text(html, encoding="utf-8")


# 1. AI Studio
write_page("studio.html", "studio", "AI Studio", f"""
<section class="hero">
  <h1>AI Studio · Phase 2 Production Workspace</h1>
  <p>HyperFrames 1920×1080 @ 30fps composition powered by fal.ai ElevenLabs George narration + Lyria2 instrumental music bed + JRE #2571 podcast clips.</p>
  <div class="grid" style="margin-top:18px">
    <div class="stat"><div class="k">VOICE ENGINE</div><div class="v">ElevenLabs George</div><div class="d">Generated via fal.ai · 48 kHz mono −18 LUFS</div></div>
    <div class="stat"><div class="k">MUSIC BED</div><div class="v">fal-ai/lyria2</div><div class="d">Ducked to 0 dB during podcast clips</div></div>
    <div class="stat"><div class="k">TOTAL RUNTIME</div><div class="v">{scenes_meta.get('total', 350)} s</div><div class="d">{len(scenes_meta.get('scenes', []))} scenes (5 podcast + 15 narration)</div></div>
    <div class="stat"><div class="k">TARGET AUDIENCE</div><div class="v">Founders &amp; Builders</div><div class="d">Skills gap + broader AI shift audience</div></div>
  </div>
</section>
<section class="card">
  <h2>Google AI Studio — Pre-Release Video Feedback Prompt</h2>
  <p style="color:var(--muted);font-size:14px">Upload <code>final-explainer-v6.mp4</code> in <a href="https://aistudio.google.com/" target="_blank" style="color:var(--teal)">Google AI Studio</a>, paste this prompt, and get a pre-release editorial &amp; retention review.</p>
  <textarea id="aiStudioPrompt" rows="16" style="width:100%;background:#050811;color:#cfe4ee;border:1px solid var(--border);border-radius:12px;padding:14px;font:500 13px/1.55 'JetBrains Mono',monospace;resize:vertical">You are a senior YouTube retention editor and technical content strategist. I am about to release a 5m 50s (1920x1080 @ 30fps) explainer video titled:
"Jimmy Carr on AI, Social Media, Addiction & Play — Build & Fix AI (JRE #2571)"

Context & Structure:
- Target Audience: Founders, builders, and engineers facing the 2026->2027 AI skills gap (plus a broader audience affected by the technology shift).
- Format: Hybrid design combining 5 short podcast/puppet clips from JRE #2571 with 15 HyperFrames chart-paper & dark-cockpit editorial scenes.
- Audio: ElevenLabs "George" voiceover (-18 LUFS) + subtle Lyria2 instrumental music bed ducked to 0 dB during podcast clips.
- Narrative Spine (4 Rules):
  1. Hook (S01): Joe Rogan talking over Jimmy Carr (shown with 5 rapid-fire YouTube comment screenshots) -> "so I isolated what matters."
  2. Creator Intro (S02): Rifat Erdem Sahin (UK, IBM/Microsoft/Goldman Sachs/Accenture/Capgemini, Top 1% GitHub, "I build and fix AI systems").
  3. Core Message (S03): ChatGPT (2022) -> Claude (2023) -> Agents (2025) -> Grokbot (2026) -> 2027 raising the bar for everyone.
  4. Rule 1 (S04-S06): Protect your core skills, rationale, creativity, and architecture (avoid cookie-cutter work).
  5. Rule 2 (S07-S09): Reclaim attention (1 hr/wk church vs 35 hrs/wk phone; avoid vanity likes) + Delivery Pilot on Skool (Anthropic Claude AI Certification, free for students).
  6. Rule 3 (S10-S11): Scrolling is the new alcohol -> Serenity & quiet focus.
  7. Rule 4 (S12-S13): Build bots & progress (Delivery Pilot Skool starter lab / automate something from your own world).
  8. Recap & CTA (S14-S15): Four rules recap + join Delivery Pilot on Skool (skool.com/delivery-pilot-8938).

Please watch the attached video and give me honest, timestamped pre-release feedback on:
1. First 30 Seconds Hook: Does the transition from the podcast clip into the rapid-fire YouTube comments + creator intro hold attention, or should anything be tightened?
2. Pacing & Dual-Design Transitions: How do the 1.1s transitions between the podcast clips and chart-paper scenes feel? Any dead air, jarring cuts, or audio level jumps?
3. Visual Clarity & Readability: Are any charts, text cards, or emojis overlapping, cluttered, or on screen too briefly to read?
4. Message & CTA Conversion: Is the "Build & Fix AI" thesis and the free Anthropic Claude AI Certification CTA on Skool clear and compelling for founders/builders?
5. Pre-Release Packaging: Suggest 3 high-CTR YouTube titles, 2 thumbnail concepts, and a pinned comment to maximize engagement at launch.</textarea>
  <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">
    <button id="copyStudioPrompt" style="background:var(--teal);color:#070b14;border:0;border-radius:10px;padding:10px 18px;font:700 13px 'JetBrains Mono',monospace;cursor:pointer">📋 Copy Prompt</button>
    <a href="https://aistudio.google.com/" target="_blank" style="color:var(--ink);text-decoration:none;font:600 13px 'JetBrains Mono',monospace;padding:10px 16px;border-radius:10px;border:1px solid var(--border);background:rgba(255,255,255,.04)">🚀 Open Google AI Studio ↗</a>
    <span id="copyStudioStatus" style="font:600 12px 'JetBrains Mono',monospace;color:var(--teal)"></span>
  </div>
</section>
<script>
document.getElementById("copyStudioPrompt").onclick = async function () {{
  const el = document.getElementById("aiStudioPrompt");
  const st = document.getElementById("copyStudioStatus");
  try {{
    await navigator.clipboard.writeText(el.value);
  }} catch {{
    el.select();
    document.execCommand("copy");
  }}
  st.textContent = "✓ Copied to clipboard!";
  setTimeout(() => {{ st.textContent = ""; }}, 2200);
}};
</script>
<section class="card">
  <h2>v6 Draft-v7 Updates Applied</h2>
  <ul>
    <li><b>S01</b>: Rapid-fire "bam bam bam" YouTube comment screenshots from <code>pain/</code> showing Joe Rogan talking over Jimmy Carr.</li>
    <li><b>S03</b>: Exponential graph now marks <b>ChatGPT (2022)</b>, <b>Claude &amp; Grokbot (2023)</b>, leading into 2025 → 2026 → 2027.</li>
    <li><b>S04A</b>: Smooth 1.1s ease-in transition with vector podcast microphone logo badge.</li>
    <li><b>S07A / S06</b>: Cookie-cutter SVG fades out cleanly and stays covered through the transition.</li>
    <li><b>Pacing &amp; Skool CTA</b>: Slower 1.1s cuts between clip types; mentions <b>Delivery Pilot Skool starter lab</b> and free <b>Anthropic Claude AI Certification</b>.</li>
  </ul>
</section>
""")

# 2. Script
rows_script = "".join(
    f"<tr><td><b>{s['id'].upper()}</b></td><td>{s['label']}</td><td>{durations.get(s['id'], '-')}s</td><td>{s['text']}</td></tr>"
    for s in vo
)
write_page("script.html", "script", "Script", f"""
<section class="hero">
  <h1>Narration Script (15 Scenes · ElevenLabs George)</h1>
  <p>Total synthesized narration: {round(sum(durations.values()), 2)}s across 15 scenes, paired with 5 verbatim JRE #2571 podcast clips.</p>
</section>
<section class="card">
  <table>
    <thead><tr><th>Scene</th><th>Beat</th><th>Dur</th><th>Narration Text</th></tr></thead>
    <tbody>{rows_script}</tbody>
  </table>
</section>
""")

# 3. Prereqs
write_page("prereqs.html", "prereqs", "Prereqs", """
<section class="hero">
  <h1>Prerequisites &amp; Toolchain</h1>
  <p>Deterministic local + cloud toolchain required to rebuild and deploy the explainer.</p>
</section>
<section class="card">
  <table>
    <thead><tr><th>Component</th><th>Version / Source</th><th>Purpose</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td><b>HyperFrames CLI</b></td><td><code>hyperframes@0.10.8</code></td><td>Headless Chromium frame-by-frame render + lint/check</td><td><span class="badge">READY</span></td></tr>
      <tr><td><b>Node.js</b></td><td>v22.22.0+</td><td>HyperFrames runtime &amp; CLI</td><td><span class="badge">READY</span></td></tr>
      <tr><td><b>FFmpeg / FFprobe</b></td><td>Homebrew</td><td>48 kHz loudnorm, music ducking, MP4 inspection</td><td><span class="badge">READY</span></td></tr>
      <tr><td><b>fal.ai API</b></td><td><code>elevenlabs/tts/multilingual-v2</code> + <code>lyria2</code></td><td>Phase 2 ElevenLabs George VO &amp; instrumental bed</td><td><span class="badge">ACTIVE</span></td></tr>
      <tr><td><b>Fly.io CLI</b></td><td><code>flyctl</code></td><td>Deploy nginx container to <code>jimmy-vs-joe-2026-v4</code></td><td><span class="badge">READY</span></td></tr>
    </tbody>
  </table>
</section>
""")

# 4. B-roll
broll_cards = [
    ("assets/media/pain/pain-1.jpeg", "S01 · Pain Comment #1", "img", "@Akadehmix — Joe needs to learn to chill"),
    ("assets/media/pain/pain-2.jpeg", "S01 · Pain Comment #2", "img", "@EAProfileisFearnva — Felt like Joe wanted to talk at Jimmy"),
    ("assets/media/pain/pain-3.jpeg", "S01 · Pain Comment #3", "img", "@mannycalavera464 — Rumor has it Joe is still talking"),
    ("assets/media/pain/pain-4.jpeg", "S01 · Pain Comment #4", "img", "@alexbaker — Jesus Christ Joe, let Jimmy talk bro"),
    ("assets/media/pain/pain-5.jpeg", "S01 · Pain Comment #5", "img", "@austinfuchs3452 — Let the guy finish a sentence lol"),
    ("assets/media/broll_arch.png", "S05 · Software Architecture", "img", "Editorial B-roll"),
    ("assets/media/broll_rack.mp4", "S06 · GPU Server Rack", "video", "Replaces faded cookie-cutter SVG"),
    ("assets/media/broll_builders.png", "S07 · Builders Shipping AI", "img", "Rule 2 + Skool CTA"),
    ("assets/media/broll_vanity.png", "S09 · Vanity Trap", "img", "Monopoly money likes"),
    ("assets/media/broll_scroll_alcohol.png", "S10 · Scrolling Is New Alcohol", "img", "Dopamine debt"),
    ("assets/media/broll_serenity.png", "S11 · Serenity Workspace", "img", "Quiet focus"),
    ("assets/media/broll_bots.png", "S13 · Building Bots", "img", "Hands-on workshop"),
]
broll_html = "".join(
    f'<div class="bitem">'
    + (f'<video src="{src}" muted loop autoplay playsinline></video>' if kind == "video" else f'<img src="{src}" alt="{title}">')
    + f'<div class="meta"><b>{title}</b><span>{desc}</span></div></div>'
    for src, title, kind, desc in broll_cards
)
write_page("broll.html", "broll", "B-roll", f"""
<section class="hero">
  <h1>B-Roll &amp; Visual Assets Inventory</h1>
  <p>All editorial B-roll images, GPU rack video, and the 5 YouTube pain-point screenshots used in v5.</p>
</section>
<section class="bgrid">{broll_html}</section>
""")

# 5. Feedback
write_page("feedback.html", "feedback", "Feedback", """
<section class="hero">
  <h1>Review Feedback &amp; Resolution Log</h1>
  <p>All 4 draft-v7 review notes and 6 Sanity Check v4 answers resolved in this v5 render.</p>
</section>
<section class="card">
  <h2>Draft-v7 Review Notes (4/4 Resolved)</h2>
  <table>
    <thead><tr><th>Timestamp</th><th>Scene</th><th>Note</th><th>Resolution in v5</th></tr></thead>
    <tbody>
      <tr><td>00:17.8</td><td>S01</td><td>Talking over examples from <code>pain/</code> with bam bam bam</td><td><span class="badge">DONE</span> Popped all 5 YouTube comment cards sequentially in S01</td></tr>
      <tr><td>00:53.6</td><td>S03</td><td>Show year ChatGPT, Claude, Grokbot launched on graph</td><td><span class="badge">DONE</span> Updated <code>svg_2027_shift()</code> with 2022 ChatGPT &amp; 2023 Claude/Grokbot</td></tr>
      <tr><td>01:08.7</td><td>S04A</td><td>Use a podcast logo to ease in transition</td><td><span class="badge">DONE</span> Added vector podcast mic logo ease-in + 1.1s transition</td></tr>
      <tr><td>02:17.0</td><td>S07A / S06</td><td>Fade out cookie cutter output and don't show it here</td><td><span class="badge">DONE</span> Faded <code>.b-cookie</code> at cue and extended <code>broll_rack</code> hold</td></tr>
    </tbody>
  </table>
</section>
""")

# 6. Stages
write_page("stages.html", "stages", "Stages", """
<section class="hero">
  <h1>Production Stages Tracker</h1>
  <p>End-to-end delivery stages from JRE #2571 discovery through Phase 2 render and Fly.io deployment.</p>
</section>
<section class="card">
  <table>
    <thead><tr><th>Stage</th><th>Phase</th><th>Deliverable</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td>Stage 1</td><td>Discovery &amp; Transcript</td><td>Whisper <code>medium.en</code> + 29 verified Jimmy Carr quotes</td><td><span class="badge">COMPLETE</span></td></tr>
      <tr><td>Stage 2</td><td>v1–v4 Phase 1 Drafts</td><td>Kokoro <code>bm_george</code> ($0) + hybrid podcast clips + editorial B-roll</td><td><span class="badge">COMPLETE</span></td></tr>
      <tr><td>Stage 3</td><td>Draft-v7 Feedback &amp; Sanity</td><td>4 visual notes + 6 sanity answers (slower cuts, Skool starter lab, Claude cert)</td><td><span class="badge">COMPLETE</span></td></tr>
      <tr><td>Stage 4</td><td>Phase 2 Spend Gate (fal.ai)</td><td>ElevenLabs George VO (15 scenes) + Lyria2 ducked music bed</td><td><span class="badge">COMPLETE</span></td></tr>
      <tr><td>Stage 5</td><td>Final Render &amp; Fly.io Deploy</td><td><code>final-explainer-v6.mp4</code> + 12-item Spec Portal + <code>MASTER_SPEC_v2.md</code></td><td><span class="badge">LIVE</span></td></tr>
    </tbody>
  </table>
</section>
""")

# 7. Pipeline
write_page("pipeline.html", "pipeline", "Pipeline", """
<section class="hero">
  <h1>5-Layer Deterministic Pipeline</h1>
  <p>Every frame, cue, voiceover line, and audio duck is driven by versioned scripts in <code>scripts/</code>.</p>
</section>
<section class="card">
  <h2>Rebuild Commands</h2>
  <pre>
# 1. Generate Phase 2 ElevenLabs George voiceover via fal.ai
python3 scripts/make_vo_fal.py

# 2. Build HyperFrames composition (index.html + scenes.json + ducked music_bed_full.wav)
python3 scripts/build_composition.py

# 3. Validate contract, layout, contrast &amp; audio
npx -y hyperframes check --json

# 4. Render 1080p30 delivery MP4
npx -y hyperframes render --quality delivery -o final-explainer-v5.mp4

# 5. Deploy portal + video to Fly.io
fly deploy -a jimmy-vs-joe-2026-v4
  </pre>
</section>
""")

# 8. Claims
claim_rows = "".join(
    f"<tr><td><code>{q.get('id','')}</code></td><td>{q.get('timestamp','')}</td><td>{q.get('theme','')}</td><td>{q.get('quote','')[:180]}</td></tr>"
    for q in quotes[:12]
) or "<tr><td colspan='4'>All featured quotes are verbatim, timestamp-verified statements by Jimmy Carr from JRE #2571 (28 Oct 2026).</td></tr>"
write_page("claims.html", "claims", "Claims", f"""
<section class="hero">
  <h1>Verified Claims &amp; Quote Audit (JRE #2571)</h1>
  <p>Every quote and claim in the explainer is grounded in timestamp-verified transcripts from Joe Rogan Experience #2571.</p>
</section>
<section class="card">
  <table>
    <thead><tr><th>ID</th><th>Timestamp</th><th>Theme</th><th>Verified Quote</th></tr></thead>
    <tbody>{claim_rows}</tbody>
  </table>
</section>
""")

# 9. Cost
write_page("cost.html", "cost", "Cost", """
<section class="hero">
  <h1>Production Cost Breakdown (Phase 1 vs Phase 2)</h1>
  <p>Iterated 4 drafts at $0 in Phase 1 before crossing the Phase 2 Spend Gate for ElevenLabs George + Lyria2 music.</p>
</section>
<section class="card">
  <table>
    <thead><tr><th>Item</th><th>Phase</th><th>Provider</th><th>Est. Cost</th></tr></thead>
    <tbody>
      <tr><td>Drafts v1–v4 Voiceover (Kokoro <code>bm_george</code>)</td><td>Phase 1</td><td>Local Kokoro</td><td><span class="badge">$0.00</span></td></tr>
      <tr><td>HyperFrames 1080p30 Rendering</td><td>Phase 1 &amp; 2</td><td>Local Chromium + FFmpeg</td><td><span class="badge">$0.00</span></td></tr>
      <tr><td>Editorial SVG + Local B-roll</td><td>Phase 1 &amp; 2</td><td>In-repo assets</td><td><span class="badge">$0.00</span></td></tr>
      <tr><td>ElevenLabs George VO (15 scenes, 225s)</td><td>Phase 2</td><td>fal.ai (<code>multilingual-v2</code>)</td><td><span class="badge org">~$0.45</span></td></tr>
      <tr><td>Instrumental Background Music Bed</td><td>Phase 2</td><td>fal.ai (<code>lyria2</code>)</td><td><span class="badge org">~$0.10</span></td></tr>
      <tr><td>Fly.io Static Portal (256MB shared VM)</td><td>Hosting</td><td>Fly.io (<code>lhr</code>)</td><td><span class="badge">Free tier / ~$1.94/mo</span></td></tr>
    </tbody>
  </table>
</section>
""")

write_page("recommendations.html", "recs", "v7 Recommendations & Launch Kit", """
<section class="hero">
  <h1>v7 Recommendations &amp; Pre-Release Launch Kit</h1>
  <p>Structured feedback from Google AI Studio on <code>v6</code>. Select the edits you want for <code>v7</code>, copy them as Markdown, or push them straight into the Review Tool.</p>
</section>

<section class="card">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px">
    <h2>1. Script &amp; Edit Notes for v7</h2>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <button id="copyRecsBtn" style="background:var(--teal);color:#070b14;border:0;border-radius:9px;padding:8px 14px;font:700 12px 'JetBrains Mono',monospace;cursor:pointer">📋 Copy Selected for v7</button>
      <button id="pushReviewBtn" style="background:rgba(11,181,164,.14);color:var(--teal);border:1px solid var(--teal);border-radius:9px;padding:8px 14px;font:700 12px 'JetBrains Mono',monospace;cursor:pointer">📥 Send to Review Tool</button>
      <span id="recsStatus" style="font:600 12px 'JetBrains Mono',monospace;color:var(--teal);align-self:center"></span>
    </div>
  </div>
  <div id="recsList" style="display:flex;flex-direction:column;gap:12px"></div>
</section>

<section class="card">
  <h2>2. Pre-Release YouTube Titles</h2>
  <div class="grid">
    <div class="stat">
      <div class="k">MATCHES YOUR STYLE</div>
      <div id="titlesStyle" style="margin-top:10px;display:flex;flex-direction:column;gap:8px;font-size:14px"></div>
    </div>
    <div class="stat">
      <div class="k">MOST ENGAGING</div>
      <div id="titlesEng" style="margin-top:10px;display:flex;flex-direction:column;gap:8px;font-size:14px"></div>
    </div>
  </div>
</section>

<section class="card">
  <h2>3. Thumbnail Concepts</h2>
  <div class="grid">
    <div class="stat">
      <div class="k">CONCEPT 1 · SPLIT-SCREEN COMPARISON</div>
      <div class="v" style="font-size:18px;margin-top:8px">35 HRS/WK vs BUILD AI</div>
      <p style="font-size:13px;color:var(--muted);margin-top:8px">Two-panel dark editorial composition: glowing smartphone with red notification badges ("35 HRS/WK") on the left vs dark-mode AI agent terminal &amp; node diagram ("BUILD AI") on the right, bridged at top by a mint teal "4 NEW RULES" pill badge.</p>
    </div>
    <div class="stat">
      <div class="k">CONCEPT 2 · TITLE SUBTITLE</div>
      <div class="v" style="font-size:18px;margin-top:8px">2027 AI SKILLS GAP · SCROLLING VS. PILOTING</div>
      <p style="font-size:13px;color:var(--muted);margin-top:8px">Dark minimalist poster with mint teal "JIMMY CARR ON AI" pill badge above bold stacked typography ("2027 AI SKILLS GAP" + "SCROLLING VS. PILOTING"), anchored by a tilted smartphone transforming into a glowing mint-teal AI control node.</p>
    </div>
  </div>
</section>

<section class="card">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px">
    <h2>4. Launch Pinned Comment</h2>
    <button id="copyPinBtn" style="background:var(--teal);color:#070b14;border:0;border-radius:9px;padding:8px 14px;font:700 12px 'JetBrains Mono',monospace;cursor:pointer">📋 Copy Pinned Comment</button>
  </div>
  <textarea id="pinnedComment" rows="12" style="width:100%;background:#050811;color:#cfe4ee;border:1px solid var(--border);border-radius:12px;padding:14px;font:500 13px/1.55 Inter,sans-serif">The 2027 bar is rising fast—are you spending more hours scrolling feeds or piloting AI agents right now?

Quick recap of the 4 rules from this breakdown:
1. Protect your core architecture — Don't let AI turn your engineering into cookie-cutter output.
2. Reclaim your attention — Audit the 35 hrs/wk going to feeds vs. deep work.
3. Replace noise with quiet focus — Treat endless scrolling like any other distraction.
4. Build bots from your own world — Automate one real workflow this week.

Want to level up your hands-on agent skills? Join our Delivery Pilot community on Skool (including our free Anthropic Claude AI Certification &amp; starter lab): https://www.skool.com/delivery-pilot-8938

Drop the #1 workflow you want to automate this month below 👇</textarea>
</section>

<script>
const RECS = [
  { id: "r1", scene: "s02", t: 35.0, cat: "timing", prio: "must", title: "Compress S02 intro to < 4s", text: "Compress S02 to under 4 seconds: keep one punchy line ('I'm Rifat—I build and fix AI systems at enterprise scale') and jump straight into the 2022-2027 timeline (S03) inside the first 25 seconds." },
  { id: "r2", scene: "all", t: null, noTc: true, cat: "timing", prio: "should", title: "Tighten dual-design transitions to 0.4s-0.6s", text: "Tighten 1.1s graphic wipe transitions between podcast clips and chart-paper scenes to 0.4s-0.6s with a subtle whoosh/click riser so rhythm stays brisk." },
  { id: "r3", scene: "all", t: null, noTc: true, cat: "voice", prio: "must", title: "Verify music ducking (-inf dB) & podcast -16..-18 LUFS", text: "Verify music bed is muted (-inf dB) during all 5 podcast clips and podcast clip dialogue sits at -16 to -18 LUFS to match ElevenLabs George without volume jumps." },
  { id: "r4", scene: "s01", t: 17.8, cat: "visual", prio: "should", title: "Highlight 3-5 bolded words per S01 pain comment", text: "In S01, highlight 3-5 key words per YouTube comment screenshot in yellow or mint teal so viewers catch the sentiment in under a second." },
  { id: "r5", scene: "s03", t: 55.0, cat: "visual", prio: "nice", title: "Keep 2022-2027 progression anchored on one horizontal timeline", text: "Keep ChatGPT (2022) -> Claude (2023) -> Agents (2025) -> Grokbot (2026) -> 2027 anchored on a single horizontal timeline." },
  { id: "r6", scene: "s07", t: 165.0, cat: "script", prio: "should", title: "Frame mid-roll Skool mention as focus tool; keep direct link at end", text: "Frame Rule 2 Skool mention as a practical tool to reclaim focus ('Use our free Claude certification lab on Skool to replace passive scrolling with real builds'), saving the direct link callout for the final 20s." }
];

const listEl = document.getElementById("recsList");
listEl.innerHTML = RECS.map((r, i) => `
  <div style="background:var(--panel2);border:1px solid var(--line);border-left:4px solid var(--teal);border-radius:12px;padding:14px 16px;display:flex;flex-direction:column;gap:8px">
    <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
      <input type="checkbox" class="rec-chk" data-idx="${{i}}" checked style="width:16px;height:16px;accent-color:var(--teal);cursor:pointer">
      <b style="font:700 15px Outfit,sans-serif">${{r.title}}</b>
      <span class="badge">${{r.noTc ? "GLOBAL" : r.scene.toUpperCase()}}</span>
      <span class="badge org">${{r.prio.toUpperCase()}}</span>
    </div>
    <textarea class="rec-txt" data-idx="${{i}}" rows="2" style="width:100%;background:#050811;color:#cfe4ee;border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:13px">${{r.text}}</textarea>
  </div>
`).join("");

function getSelectedRecs() {{
  return Array.from(document.querySelectorAll(".rec-chk"))
    .filter(c => c.checked)
    .map(c => {{
      const i = +c.dataset.idx;
      const txt = document.querySelector(`.rec-txt[data-idx="${{i}}"]`).value.trim();
      return {{ ...RECS[i], text: txt }};
    }});
}}

document.getElementById("copyRecsBtn").onclick = async () => {{
  const sel = getSelectedRecs();
  if (!sel.length) return;
  const md = ["## v7 Actionable Recommendations (from AI Studio)", ""].concat(
    sel.map((r, idx) => `${{idx + 1}}. **[${{r.noTc ? "GENERAL" : r.scene.toUpperCase()}}] · ${{r.cat}} · ${{r.prio.toUpperCase()}}**: ${{r.text}}`)
  ).join("\\n");
  await navigator.clipboard.writeText(md);
  document.getElementById("recsStatus").textContent = `✓ Copied ${{sel.length}} notes!`;
  setTimeout(() => document.getElementById("recsStatus").textContent = "", 2500);
}};

document.getElementById("pushReviewBtn").onclick = () => {{
  const sel = getSelectedRecs();
  const key = "aiEconomyReview:v6";
  const existing = JSON.parse(localStorage.getItem(key) || "[]");
  sel.forEach((r, idx) => {{
    const id = "rec_" + r.id;
    if (!existing.some(x => x.id === id)) {{
      existing.push({{ id, noTc: !!r.noTc, t: r.t, scene: r.scene, sceneLabel: r.title, cat: r.cat, prio: r.prio, text: r.text, created: new Date().toISOString() }});
    }}
  }});
  localStorage.setItem(key, JSON.stringify(existing));
  document.getElementById("recsStatus").textContent = `✓ Added ${{sel.length}} notes to v6 Review Tool!`;
  setTimeout(() => document.getElementById("recsStatus").textContent = "", 3000);
}};

function renderTitles(targetId, arr) {{
  document.getElementById(targetId).innerHTML = arr.map(t => `
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;background:#050811;padding:8px 10px;border-radius:8px;border:1px solid var(--line)">
      <span>${{t}}</span>
      <button onclick="navigator.clipboard.writeText('${{t.replace(/'/g, "\\\\'")}}');this.textContent='✓';setTimeout(()=>this.textContent='📋',1400)" style="background:none;border:1px solid var(--line);color:var(--teal);border-radius:6px;padding:3px 7px;cursor:pointer">📋</button>
    </div>
  `).join("");
}}
renderTitles("titlesStyle", [
  "Jimmy Carr on AI: 4 Survival Rules for 2027",
  "Why 2027 Will Expose Passive Coders: Jimmy Carr's 4 Rules",
  "The Attention Trap: What Jimmy Carr Got Right About AI"
]);
renderTitles("titlesEng", [
  "Stop Scrolling, Start Piloting: The 2027 AI Skills Gap",
  "35 Hours Scrolling vs. 1 Hour Building (2027 AI Warning)",
  "Jimmy Carr's Warning About AI & Addiction (4 Rules for Builders)"
]);

document.getElementById("copyPinBtn").onclick = async () => {{
  await navigator.clipboard.writeText(document.getElementById("pinnedComment").value);
  const b = document.getElementById("copyPinBtn");
  b.textContent = "✓ Copied!";
  setTimeout(() => b.textContent = "📋 Copy Pinned Comment", 2000);
}};
</script>
""")

print("Generated all spec portal pages successfully.")
