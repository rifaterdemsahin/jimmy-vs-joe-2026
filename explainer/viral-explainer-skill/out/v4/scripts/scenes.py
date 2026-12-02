"""20-scene HyperFrames v4 storyboard implementing all 14 v3 review notes."""
import pathlib as _pl
from brolls_svg import (
    svg_hook_isolation,
    svg_2027_shift,
    svg_covers_and_skills,
    svg_cookie_cutter,
)

_ROOT = _pl.Path(__file__).resolve().parent.parent
_PHOTO = "assets/me.jpg" if (_ROOT / "assets/me.jpg").exists() else None
_AVATAR = (
    f'<div class="avatar photo" style="background-image:url({_PHOTO})"></div>'
    if _PHOTO
    else '<div class="avatar"><span>RES</span></div>'
)
_GH_SVG = (
    '<svg width="32" height="32" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.57.11.78-.25.78-.55 '
    '0-.27-.01-1.17-.02-2.12-3.2.7-3.88-1.36-3.88-1.36-.52-1.33-1.28-1.68-1.28-1.68-1.05-.72.08-.71.08-.71 '
    '1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.71 1.26 3.37.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 '
    '0-1.26.45-2.29 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.18 1.18a11.1 11.1 0 0 1 5.8 0c2.2-1.49 '
    '3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.8 1.19 1.83 1.19 3.09 0 4.42-2.69 5.4-5.25 5.68.41.36.78 '
    '1.06.78 2.14 0 1.54-.01 2.79-.01 3.17 0 .31.21.67.79.55A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/>'
    "</svg>"
)

S = []

# 01a ── Original v1 Hook Clip (podcast table + puppets + audio)
S.append(dict(
    id="s01a", dark=True, rule=0, kick="", clip_video="assets/media/v1_s1.mp4", clip_dur=9.65,
    html='<div class="jre-bar">🎙️ JOE ROGAN EXPERIENCE <em>#2571</em> · JIMMY CARR</div>',
    anims=[],
))

# 01 ── Rifat Hook (Note 1: NO puppets when Rifat presents; Draft-v7 Note 1: pain/ YouTube comments bam-bam-bam)
S.append(dict(
    id="s01", dark=False, rule=0, kick="🎯 JRE #2571 · SIMPLIFIED FOR THE NEW ECONOMY",
    html="""
<div class="h">Joe Rogan talked over Jimmy — so I isolated <em>what matters</em>.</div>
<div class="pain-stack">
  <div class="pain-item p1" style="left:24px;top:18px;width:650px"><img src="assets/media/pain/pain-1.jpeg" style="transform:rotate(-1.5deg)" alt="Comment 1"></div>
  <div class="pain-item p2" style="left:110px;top:110px;width:670px"><img src="assets/media/pain/pain-2.jpeg" style="transform:rotate(1.2deg)" alt="Comment 2"></div>
  <div class="pain-item p3" style="left:36px;top:202px;width:660px"><img src="assets/media/pain/pain-3.jpeg" style="transform:rotate(-1deg)" alt="Comment 3"></div>
  <div class="pain-item p4" style="left:118px;top:294px;width:670px"><img src="assets/media/pain/pain-4.jpeg" style="transform:rotate(1.4deg)" alt="Comment 4"></div>
  <div class="pain-item p5" style="left:44px;top:384px;width:680px"><img src="assets/media/pain/pain-5.jpeg" style="transform:rotate(-0.8deg)" alt="Comment 5"></div>
</div>
<div class="card c-hook" style="left:966px;top:310px;width:858px;height:520px">
  <div class="mono tl" style="font-size:28px">ADAPT TO THE NEW ECONOMY</div>
  <h3 style="margin-top:16px">Simplify the noise.</h3>
  <p>We distilled Jimmy Carr's warnings on artificial intelligence, attention, and focus so you can adapt to this new economy.</p>
</div>
<div class="jre-bar">🎙️ JOE ROGAN SHOW <em>#2571</em></div>
""",
    anims=[
        (".p1", "pop", 0.04, None),
        (".p2", "pop", 0.11, None),
        (".p3", "pop", 0.18, None),
        (".p4", "pop", 0.25, None),
        (".p5", "pop", 0.32, None),
        (".c-hook", "riseX", "w:adapt", None),
    ],
))

# 02 ── Creator Intro (Note 3: head lower in circle; Note 4: mission lower)
S.append(dict(
    id="s02", dark=False, rule=0, kick="👋 QUICK INTRO",
    html=f"""
<div class="intro-card">
  {_AVATAR}
  <div class="intro-text">
    <div class="hi">Hi, I'm <span class="tl">Rifat</span> <span class="wave">👋</span></div>
    <div class="fullname">Rifat Erdem Şahin · 📍 United Kingdom</div>
    <div class="worked mono">I'VE WORKED FOR</div>
    <div class="cos">
      <div class="co k1">IBM</div><div class="co k2">Microsoft</div><div class="co k3">Goldman Sachs</div>
      <div class="co k4">Accenture</div><div class="co k5">Capgemini</div><div class="co more">+ more</div>
      <div class="co gh">{_GH_SVG}<span>Top 1% of GitHub committers</span></div>
    </div>
    <div class="ichip c3">🛠️ I build and fix AI systems</div>
  </div>
</div>
<div class="mission">So you can <strong>adapt to new ways of working</strong>.</div>
<div class="own-views mono">VIEWS ARE MY OWN</div>
""",
    anims=[
        (".intro-card", "rise", 0.02, None),
        (".avatar", "pop", 0.06, None),
        (".fullname", "fade", 0.12, 0.5),
        (".k1", "pop", 0.25, None), (".k2", "pop", 0.29, None), (".k3", "pop", 0.33, None),
        (".k4", "pop", 0.37, None), (".k5", "pop", 0.41, None), (".more", "pop", 0.45, None),
        (".gh", "pop", "w:GitHub", None),
        (".c3", "riseX", 0.72, None),
        (".mission", "rise", 0.80, None),
        (".own-views", "fade", 0.65, 0.5),
    ],
))

# 03 ── Core Message (Note 5: 2026 turning into 2027; Note 6: B-roll graphic)
S.append(dict(
    id="s03", dark=True, rule=0, kick="🧭 2026 → 2027 · THE CORE MESSAGE",
    html=f"""
<div class="h">2026 into 2027 — <strong>the bar is rising</strong>.</div>
<div class="broll-frame b-2027" style="left:96px;top:330px;width:820px;height:480px">
  {svg_2027_shift()}
</div>
<div class="card c-good" style="left:966px;top:330px;width:858px;height:480px;border-color:rgba(11,181,164,.6)">
  <div class="mono tl" style="font-size:28px">BUILD &amp; FIX AI</div>
  <h3 style="margin-top:16px">Don't just consume.</h3>
  <p>As 2026 turns into 2027, build with AI, understand how it breaks, and learn to fix it.</p>
</div>
""",
    anims=[
        (".b-2027", "pop", 0.12, None),
        (".c-good", "riseX", "w:fix", None),
    ],
))

# 04a ── Original v1 AI Clip (Note 7 + Draft-v7 Note 3: podcast logo ease-in transition)
S.append(dict(
    id="s04a", dark=True, rule=0, kick="", clip_video="assets/media/v1_s2.mp4", clip_dur=20.88,
    html="""
<div class="podcast-ease">
  <svg width="88" height="88" viewBox="0 0 88 88" fill="none" xmlns="http://www.w3.org/2000/svg">
    <circle cx="44" cy="44" r="40" stroke="#0BB5A4" stroke-width="5" fill="#0A1020"/>
    <rect x="34" y="22" width="20" height="30" rx="10" fill="#0BB5A4"/>
    <path d="M26 44a18 18 0 0 0 36 0" stroke="#EAF2F5" stroke-width="4.5" stroke-linecap="round"/>
    <line x1="44" y1="62" x2="44" y2="70" stroke="#EAF2F5" stroke-width="4.5" stroke-linecap="round"/>
  </svg>
  <div class="pe-label">JRE #2571 · PODCAST CLIP</div>
  <div class="pe-sub">JIMMY CARR ON AI</div>
</div>
<div class="jre-bar">🎙️ JRE <em>#2571</em> · JIMMY CARR ON AI</div>
""",
    anims=[
        (".podcast-ease", "pop", 0.0, None),
        (".podcast-ease", "to", 0.09, {"opacity": 0, "duration": 0.65, "ease": "power2.out"}),
    ],
))

# 04 ── Rule 1 Banner + Bootleg vs Core Craft B-Roll (Notes 8 & 9)
S.append(dict(
    id="s04", dark=True, rule=1, kick="🛡️ RULE ONE · CORE SKILLS",
    html=f"""
<div class="rule-banner">
  <div class="rn">RULE 1</div>
  <div class="rt">Protect Your Core Skills</div>
</div>
<div class="broll-frame b-cov" style="left:96px;top:310px;width:820px;height:480px">
  {svg_covers_and_skills()}
</div>
<div class="card c-covers" style="left:966px;top:310px;width:858px;height:480px">
  <div class="mono tl" style="font-size:28px">BOOTLEG VS ORIGINAL CRAFT</div>
  <h3 style="margin-top:16px">Preserve skills you can't lose.</h3>
  <p>AI remixes patterns like a covers band. Keep your original judgment, taste, and system instinct.</p>
</div>
""",
    anims=[
        (".b-cov", "pop", "w:covers", None),
        (".c-covers", "riseX", 0.35, None),
    ],
))

# 05 ── Rule 1: Rationale, Creativity & Software Architecture B-roll
S.append(dict(
    id="s05", dark=False, rule=1, kick="🏗️ RULE 1 · HUMAN AMBITION & ARCHITECTURE",
    html="""
<div class="h">AI does admin. <strong>Humans think &amp; architect</strong>.</div>
<div class="card c-rat" style="left:96px;top:330px;width:820px;border-left:14px solid #08897C">
  <div class="mono tl" style="font-size:28px">PRESERVE WHAT MATTERS</div>
  <h3 style="margin-top:14px">Rationale &amp; Creativity</h3>
  <p>Let AI handle boilerplate admin while humans become more ambitious — owning software architecture, trade-offs, and creative direction.</p>
</div>
<div class="broll-frame b-arch" style="left:966px;top:330px;width:858px;height:520px">
  <img src="assets/media/broll_arch.png" alt="Software architecture">
</div>
""",
    anims=[
        (".c-rat", "riseX", "w:rationalebased", None),
        (".b-arch", "pop", "w:architecture", None),
    ],
))

# 06 ── Rule 1 Pattern Interrupt: Cookie-cutter visual -> replaced by GPU rack footage (Note 10)
S.append(dict(
    id="s06", dark=False, rule=1, kick="⚡ RULE 1 · PATTERN INTERRUPT",
    html=f"""
<div class="h">Don't be <em>cookie-cutter</em>. Be <strong>non-fungible</strong>.</div>
<div class="card c-left" style="left:96px;top:340px;width:820px;border-left:14px solid #E5470E">
  <div class="mono org" style="font-size:28px">EASILY REPLACED</div>
  <div class="num org" style="margin-top:12px">100%</div>
  <p>Cookie-cutter tickets with zero system context get automated first.</p>
</div>
<div class="broll-frame b-cookie" style="left:966px;top:340px;width:858px;height:500px">
  {svg_cookie_cutter()}
</div>
""",
    media={"kind": "frame", "src": "assets/media/broll_rack.mp4", "rect": [966, 340, 858, 500], "start_at": "w:non-fungible"},
    anims=[
        (".c-left", "riseX", 0.12, None),
        (".b-cookie", "pop", 0.22, None),
        (".b-cookie", "to", "w:non-fungible", {"opacity": 0, "duration": 0.45, "ease": "power2.out"}),
    ],
))

# 07a ── Original v1 Social Media Clip (Note 11: transition coming in)
S.append(dict(
    id="s07a", dark=True, rule=0, kick="", clip_video="assets/media/v1_s3.mp4", clip_dur=24.55,
    html='<div class="jre-bar">🎙️ JRE <em>#2571</em> · JIMMY CARR ON SOCIAL MEDIA</div>',
    anims=[],
))

# 07 ── Rule 2 Banner + Skool Banner + Builders B-Roll
S.append(dict(
    id="s07", dark=True, rule=2, kick="📱 RULE TWO · ATTENTION",
    html="""
<div class="rule-banner">
  <div class="rn">RULE 2</div>
  <div class="rt">Reclaim Your Attention</div>
</div>
<div class="broll-frame b-build" style="left:96px;top:290px;width:820px;height:430px">
  <img src="assets/media/broll_builders.png" alt="Developers building AI">
</div>
<div class="card c-agency" style="left:966px;top:290px;width:858px;height:430px">
  <div class="mono tl" style="font-size:28px">PRACTICAL AGENCY</div>
  <h3 style="margin-top:14px">Ship real projects.</h3>
  <p>AI rewards builders who write, test, and fix real workflows — not passive feed scrollers.</p>
</div>
<div class="skool-ban" style="bottom:112px">
  <div>
    <div class="sb-title">🎓 Delivery Pilot on Skool — Anthropic Claude AI Certification</div>
    <div class="sb-sub">Hands-on AI engineering · Free for students</div>
  </div>
  <div class="sb-pill">skool.com/delivery-pilot-8938</div>
</div>
""",
    anims=[
        (".b-build", "pop", 0.18, None),
        (".c-agency", "riseX", 0.28, None),
        (".skool-ban", "rise", "w:Skool", None),
    ],
))

# 08 ── Rule 2 Bar Chart (Notes 12 & 13: visual explanation of Carr's math)
S.append(dict(
    id="s08", dark=False, rule=2, kick="📊 RULE 2 · THE SCREEN TIME MATH",
    html="""
<div class="h">⛪ Church asked <strong>1 hr/wk</strong>. Your phone takes <em>35</em>.</div>
<div class="bars" style="left:140px;top:390px;height:490px;gap:140px">
  <div class="col col1">
    <div class="v num tl">1 hr</div>
    <div class="b" style="height:24px;background:#08897C"></div>
    <div class="lbl">⛪ CHURCH / WEEK</div>
  </div>
  <div class="col col2">
    <div class="v num org">35 hrs</div>
    <div class="b" style="height:300px;background:#E5470E"></div>
    <div class="lbl">📱 PHONE / WEEK (4–5 HRS/DAY)</div>
  </div>
</div>
<div class="card c-quote" style="left:1020px;top:360px;width:804px">
  <div class="mono tl" style="font-size:28px">REINVEST THAT TIME</div>
  <h3 style="margin-top:14px">Build instead of scroll.</h3>
  <p>Reclaiming four to five hours a day gives you an entire extra workweek to master AI engineering.</p>
</div>
""",
    anims=[
        (".col1", "grow", 0.20, None),
        (".col2", "grow", "w:thirty", None),
        (".c-quote", "riseX", 0.40, None),
    ],
))

# 09 ── Rule 2 Vanity Trap B-Roll
S.append(dict(
    id="s09", dark=False, rule=2, kick="🎲 RULE 2 · AVOID THE VANITY TRAP",
    html="""
<div class="h">Likes are <em>Monopoly money</em>. Avoid the trap.</div>
<div class="broll-frame b-vanity" style="left:96px;top:320px;width:820px;height:540px">
  <img src="assets/media/broll_vanity.png" alt="Avoid vanity likes trap">
</div>
<div class="quote-card warn" style="left:966px;top:320px;width:858px">
  <div class="q-mark">WHAT TO AVOID</div>
  <div class="q-body">Vanity likes feel productive, yet they compile zero code.</div>
  <div class="q-caveat">Trade empty clicks for shipped repositories, real users, and skills you own.</div>
</div>
""",
    anims=[
        (".b-vanity", "pop", 0.12, None),
        (".quote-card", "riseX", "w:vanity", None),
    ],
))

# 10a ── Original v1 Addiction Clip (transition coming in)
S.append(dict(
    id="s10a", dark=True, rule=0, kick="", clip_video="assets/media/v1_s4.mp4", clip_dur=22.17,
    html='<div class="jre-bar">🎙️ JRE <em>#2571</em> · JIMMY CARR ON ADDICTION</div>',
    anims=[],
))

# 10 ── Rule 3 Banner + Scrolling Is the New Alcohol B-Roll
S.append(dict(
    id="s10", dark=True, rule=3, kick="🧠 RULE THREE · SILENCE",
    html="""
<div class="rule-banner">
  <div class="rn">RULE 3</div>
  <div class="rt">Scrolling Is the New Alcohol</div>
</div>
<div class="broll-frame b-scroll" style="left:96px;top:310px;width:820px;height:520px">
  <img src="assets/media/broll_scroll_alcohol.png" alt="Scrolling drains tomorrow's patience">
</div>
<div class="card c-borrow" style="left:966px;top:310px;width:858px;border-color:rgba(229,71,14,.55)">
  <div class="mono org" style="font-size:28px">DOPAMINE DEBT</div>
  <h3 style="margin-top:16px">Borrowing tomorrow's focus.</h3>
  <p>Endless scrolling drains tomorrow's patience for hard engineering and debugging today.</p>
</div>
""",
    anims=[
        (".b-scroll", "pop", 0.15, None),
        (".c-borrow", "riseX", "w:alcohol", None),
    ],
))

# 11 ── Rule 3 Serenity Hero + Meditation B-Roll
S.append(dict(
    id="s11", dark=False, rule=3, kick="🧘 RULE 3 · QUIET MIND",
    html="""
<div class="h">The answers live in the <strong>silence</strong>.</div>
<div class="serenity-hero">
  <div class="mono tl" style="font-size:28px">THE CURE IN ONE WORD</div>
  <div class="serenity-word">SERENITY</div>
  <p style="font:500 32px/1.35 Inter,sans-serif;color:#4A5568">Step away from overstimulation, take a quiet breath, and let your brain solve the hard problem.</p>
</div>
<div class="broll-frame b-med" style="left:966px;top:330px;width:858px;height:520px">
  <img src="assets/media/broll_serenity.png" alt="Calm serene workspace">
</div>
""",
    anims=[
        (".serenity-hero", "riseX", "w:serenity", None),
        (".b-med", "pop", "w:silence", None),
    ],
))

# 12a ── Original v1 Passion/Play Clip (transition coming in)
S.append(dict(
    id="s12a", dark=True, rule=0, kick="", clip_video="assets/media/v1_s5.mp4", clip_dur=19.80,
    html='<div class="jre-bar">🎙️ JRE <em>#2571</em> · JIMMY CARR ON PLAY</div>',
    anims=[],
))

# 12 ── Rule 4 Banner + Build Bots & Progress
S.append(dict(
    id="s12", dark=True, rule=4, kick="🤖 RULE FOUR · PARTICIPATE",
    html="""
<div class="rule-banner">
  <div class="rn">RULE 4</div>
  <div class="rt">Build the Bots &amp; Progress</div>
</div>
<div class="card c-spec" style="left:96px;top:330px;width:820px;height:440px;border-color:rgba(229,71,14,.5)">
  <div class="mono org" style="font-size:28px">SPECTATOR</div>
  <h3 style="margin-top:16px">Watch AI Demos</h3>
  <p>Bookmark threads all week without shipping a single agent or workflow.</p>
</div>
<div class="card c-part" style="left:996px;top:330px;width:828px;height:440px;border-color:rgba(11,181,164,.6)">
  <div class="mono tl" style="font-size:28px">PARTICIPANT</div>
  <h3 style="margin-top:16px">Build Bots Every Week</h3>
  <p>Try a Delivery Pilot Skool starter lab or automate something from your own world — break it, then fix it.</p>
</div>
""",
    anims=[
        (".c-spec", "riseX", 0.16, None),
        (".c-part", "riseX", "w:Delivery", None),
    ],
))

# 13 ── Rule 4 Play Is Building Bots + B-Roll + Shaw Caveat
S.append(dict(
    id="s13", dark=False, rule=4, kick="🕹️ RULE 4 · PLAY WITH THE BOTS",
    html="""
<div class="h">Our play is <strong>building the bots</strong>.</div>
<div class="broll-frame b-bots" style="left:96px;top:320px;width:820px;height:540px">
  <img src="assets/media/broll_bots.png" alt="Building bots and AI agents">
</div>
<div class="quote-card" style="left:966px;top:320px;width:858px">
  <div class="q-mark">HANDS-ON WORKSHOP</div>
  <div class="q-body">“We don't stop playing because we grow old. We grow old because we stop playing.”</div>
  <div class="q-attr">— George Bernard Shaw (via Jimmy Carr)</div>
  <div class="q-caveat">Treat AI like a workshop — build bots and keep your curiosity alive.</div>
</div>
""",
    anims=[
        (".b-bots", "pop", "w:bots", None),
        (".quote-card", "riseX", 0.25, None),
    ],
))

# 14 ── Recap with Emojis
S.append(dict(
    id="s14", dark=True, rule=5, kick="📋 FOUR-RULE RECAP",
    html="""
<div class="h center">Four rules to <strong>build &amp; fix AI</strong>.</div>
<div class="rules center">
  <div class="r r1"><span class="n">1</span>🛡️ Protect rationale &amp; core skills</div>
  <div class="r r2"><span class="n">2</span>📱 Reclaim 4–5 hrs/day from vanity feeds</div>
  <div class="r r3"><span class="n">3</span>🧘 Guard your serenity for deep work</div>
  <div class="r r4"><span class="n">4</span>🤖 Build bots &amp; stay a participant</div>
</div>
""",
    anims=[
        (".r1", "riseX", 0.16, None),
        (".r2", "riseX", 0.34, None),
        (".r3", "riseX", 0.52, None),
        (".r4", "riseX", 0.70, None),
    ],
))

# 15 ── CTA / Outro Kit
S.append(dict(
    id="s15", dark=True, rule=0, kick="", media={"kind": "bg"},
    html="""
<div class="bgshade light"></div>
<div class="cta c-cta">
  <div class="skl" style="display:inline-block;background:#FFFFFF;border-radius:22px;padding:16px 34px;margin-bottom:22px"><img src="assets/media/src/logo-skool.png" style="height:72px;display:block"></div>
  <div class="cta-kicker mono">🎓 DELIVERY PILOT ON SKOOL</div>
  <div class="cta-title">Build &amp; fix AI</div>
  <div class="cta-sub">Anthropic Claude AI Certification · Free for students · link in description</div>
  <div class="cta-row"><span class="cta-pill">JOIN ON SKOOL ↗</span></div>
  <div class="cta-link mono">skool.com/delivery-pilot-8938</div>
</div>
<div class="sub center bye" style="left:0;width:1920px;max-width:none;text-align:center;top:930px;color:#9FB3BD">✈️ See you in the cockpit.</div>
""",
    anims=[
        (".c-cta", "rise", 0.05, None),
        (".bye", "fade", "w:cockpit", 0.8),
    ],
))
