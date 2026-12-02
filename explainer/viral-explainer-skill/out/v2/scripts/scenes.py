"""15-scene HyperFrames storyboard for v2 (Chart-Paper / Dark-Cockpit + SVG Puppets)."""
import pathlib as _pl
from puppets_svg import svg_puppet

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

# 01 ── Hook (light, SVG puppets + Name badge)
S.append(dict(
    id="s01", dark=False, rule=0, kick="🎯 JRE TWENTY FIVE SEVENTY ONE · AI & ATTENTION",
    html=f"""
<div class="h">Four brutal truths <em>Jimmy Carr</em> dropped on AI &amp; focus.</div>
<div class="puppet-duo">
  <div class="p-joe">{svg_puppet("joe")}</div>
  <div class="p-jimmy">{svg_puppet("jimmy")}</div>
</div>
<div class="card c-hook" style="left:1230px;top:360px;width:594px">
  <div class="mono tl" style="font-size:28px">WHY THIS MATTERS NOW</div>
  <h3 style="margin-top:14px">Don't just laugh &amp; scroll.</h3>
  <p>In twenty twenty six, attention and core engineering skills decide who keeps up.</p>
</div>
<div class="presenter">
  <div class="p-badges">
    <div class="p-badge">ARCH<br>CC</div>
    <div class="p-badge">DEV<br>CC</div>
  </div>
  <div>
    <div class="p-name">Rifat Erdem Sahin</div>
    <div class="p-role">CLAUDE CERTIFIED · ARCHITECT · DEVELOPER</div>
  </div>
</div>
""",
    anims=[
        (".p-joe", "pop", 0.08, None),
        (".p-jimmy", "pop", 0.14, None),
        (".c-hook", "riseX", "w:warnings", None),
        (".presenter", "rise", 0.22, None),
    ],
))

# 02 ── Creator Intro (light, me.jpg + employer chips + GitHub Top 1%)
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
    <div class="ichip c3">🛠️ Now I help people build &amp; fix AI systems</div>
  </div>
</div>
<div class="mission">So you can <strong>build with AI</strong>, and fix it when it breaks.</div>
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

# 03 ── Core Message (dark cockpit)
S.append(dict(
    id="s03", dark=True, rule=0, kick="🧭 THE CORE MESSAGE",
    html="""
<div class="h">AI is moving fast — <strong>the bar is rising</strong>.</div>
<div class="card c-bad" style="left:96px;top:370px;width:820px;border-color:rgba(229,71,14,.5)">
  <div class="mono org" style="font-size:28px">PASSIVE TRAP</div>
  <h3 style="margin-top:16px">Consume &amp; Outsource</h3>
  <p>Let feeds steal your focus and hand over every skill you need to understand.</p>
</div>
<div class="card c-good" style="left:996px;top:370px;width:828px;border-color:rgba(11,181,164,.6)">
  <div class="mono tl" style="font-size:28px">2026 ADVANTAGE</div>
  <h3 style="margin-top:16px">Build &amp; Fix AI</h3>
  <p>Use AI for leverage, keep your core engineering judgment, and learn to fix it.</p>
</div>
""",
    anims=[
        (".h", "rise", 0.03, None),
        (".c-bad", "riseX", 0.25, None),
        (".c-good", "riseX", "w:fix", None),
    ],
))

# 04 ── Rule 1 Banner (dark, rule=1)
S.append(dict(
    id="s04", dark=True, rule=1, kick="🛡️ RULE ONE · CORE SKILLS",
    html="""
<div class="rule-banner">
  <div class="rn">RULE 1</div>
  <div class="rt">Protect Your Core Skills</div>
</div>
<div class="card c-covers" style="left:96px;top:330px;width:1728px">
  <div class="mono tl" style="font-size:28px">JIMMY CARR · 02:02:12</div>
  <h3 style="margin-top:16px">"AI is basically a covers band, right? … The Beatles aren't worried about the Bootleg Beatles."</h3>
  <p>AI remixes existing patterns. Your edge is original taste, architecture, and knowing how the engine works underneath.</p>
</div>
""",
    anims=[
        (".rule-banner", "rise", 0.03, None),
        (".c-covers", "rise", "w:covers", None),
    ],
))

# 05 ── Rule 1 Receipt + SVG Puppet (light, rule=1)
S.append(dict(
    id="s05", dark=False, rule=1, kick="🧾 RULE 1 · THE BOUNDARY",
    html=f"""
<div class="h">Use AI for admin, <em>never</em> your craft.</div>
<div class="puppet-stage">{svg_puppet("jimmy")}</div>
<div class="quote-card warn">
  <div class="q-mark">VERBATIM RECEIPT · 02:22:56</div>
  <div class="q-body">“I don't mind AI for admin kind of stuff, but … don't outsource any skill you're not comfortable losing.”</div>
  <div class="q-attr">— Jimmy Carr · 02:22:56</div>
</div>
""",
    anims=[
        (".h", "rise", 0.03, None),
        (".puppet-stage", "pop", 0.12, None),
        (".quote-card", "riseX", "w:outsource", None),
    ],
))

# 06 ── Rule 1 Pattern Interrupt: Stat Comparison (light, rule=1)
S.append(dict(
    id="s06", dark=False, rule=1, kick="⚡ RULE 1 · PATTERN INTERRUPT",
    html="""
<div class="h">Don't be <em>cookie-cutter</em>. Be <strong>non-fungible</strong>.</div>
<div class="card c-left" style="left:96px;top:340px;width:820px;border-left:14px solid #E5470E">
  <div class="mono org" style="font-size:28px">EASILY REPLACED</div>
  <div class="num org" style="margin-top:16px">100%</div>
  <p>Cookie-cutter tickets with zero system context get automated first.</p>
</div>
<div class="card c-right" style="left:996px;top:340px;width:828px;border-left:14px solid #08897C">
  <div class="mono tl" style="font-size:28px">NON-FUNGIBLE ENGINEER · 02:03:32</div>
  <div class="num tl" style="margin-top:16px">1 OF 1</div>
  <p>Engineers who diagnose failures and fix messy AI systems stay indispensable.</p>
</div>
""",
    anims=[
        (".h", "rise", 0.03, None),
        (".c-left", "riseX", 0.28, None),
        (".c-right", "riseX", "w:non-fungible", None),
    ],
))

# 07 ── Rule 2 Banner + Skool Banner (dark, rule=2)
S.append(dict(
    id="s07", dark=True, rule=2, kick="📱 RULE TWO · ATTENTION",
    html="""
<div class="rule-banner">
  <div class="rn">RULE 2</div>
  <div class="rt">Reclaim Your Attention</div>
</div>
<div class="sub" style="top:290px;max-width:1680px">AI rewards builders who ship real projects — practical agency beats passive scrolling every time.</div>
<div class="skool-ban">
  <div>
    <div class="sb-title">🎓 Delivery Pilot on Skool — Practical AI Engineering</div>
    <div class="sb-sub">Build real workflows and learn to fix AI systems · Free for students</div>
  </div>
  <div class="sb-pill">skool.com/delivery-pilot-8938</div>
</div>
""",
    anims=[
        (".rule-banner", "rise", 0.03, None),
        (".sub", "fade", 0.25, 0.5),
        (".skool-ban", "rise", "w:Skool", None),
    ],
))

# 08 ── Rule 2 Bar Chart: 1 hr/wk vs 28-35 hrs/wk (light, rule=2)
S.append(dict(
    id="s08", dark=False, rule=2, kick="📊 RULE 2 · THE SCREEN TIME MATH",
    html="""
<div class="h">Church asked <strong>1 hr/wk</strong>. Your phone takes <em>35</em>.</div>
<div class="bars" style="left:160px;top:320px;height:560px;gap:140px">
  <div class="col col1">
    <div class="v num tl">1 hr</div>
    <div class="b" style="height:28px;background:#08897C"></div>
    <div class="lbl">CHURCH / WEEK</div>
  </div>
  <div class="col col2">
    <div class="v num org">35 hrs</div>
    <div class="b" style="height:400px;background:#E5470E"></div>
    <div class="lbl">PHONE / WEEK (4–5 HRS/DAY)</div>
  </div>
</div>
<div class="card c-quote" style="left:1020px;top:360px;width:804px">
  <div class="mono org" style="font-size:28px">JIMMY CARR · 01:20:42</div>
  <p style="font-size:36px;color:#0E1626;margin-top:16px">“The phone now is religion, right? And the church used to ask for one hour a week. The phone is asking for four or five hours a day.”</p>
</div>
""",
    anims=[
        (".h", "rise", 0.03, None),
        (".col1", "grow", 0.35, None),
        (".col2", "grow", "w:thirty", None),
        (".c-quote", "riseX", 0.20, None),
    ],
))

# 09 ── Rule 2 Receipt + SVG Puppet (light, rule=2)
S.append(dict(
    id="s09", dark=False, rule=2, kick="🎲 RULE 2 · FAKE VS REAL",
    html=f"""
<div class="h">Likes don't ship code. <em>Monopoly money</em>.</div>
<div class="puppet-stage">{svg_puppet("jimmy")}</div>
<div class="quote-card warn">
  <div class="q-mark">VERBATIM RECEIPT · 01:21:23</div>
  <div class="q-body">“Being famous on Instagram is like being rich in Monopoly, right? You want the real thing.”</div>
  <div class="q-attr">— Jimmy Carr · 01:21:23</div>
  <div class="q-caveat">Trade vanity metrics for shipped repositories, real users, and skills you own.</div>
</div>
""",
    anims=[
        (".h", "rise", 0.03, None),
        (".puppet-stage", "pop", 0.12, None),
        (".quote-card", "riseX", "w:Monopoly", None),
    ],
))

# 10 ── Rule 3 Banner (dark, rule=3)
S.append(dict(
    id="s10", dark=True, rule=3, kick="🧠 RULE THREE · SILENCE",
    html="""
<div class="rule-banner">
  <div class="rn">RULE 3</div>
  <div class="rt">Protect Your Silence</div>
</div>
<div class="card c-borrow" style="left:96px;top:330px;width:1728px;border-color:rgba(229,71,14,.55)">
  <div class="mono org" style="font-size:28px">JIMMY CARR · 01:15:36</div>
  <h3 style="margin-top:16px">“Alcohol is borrowing happiness from tomorrow.”</h3>
  <p>Cheap dopamine works the same way — endless scrolling drains tomorrow's patience for hard debugging today.</p>
</div>
""",
    anims=[
        (".rule-banner", "rise", 0.03, None),
        (".c-borrow", "rise", "w:tomorrow", None),
    ],
))

# 11 ── Rule 3 Receipt + SVG Puppet (light, rule=3)
S.append(dict(
    id="s11", dark=False, rule=3, kick="🔇 RULE 3 · UNAPPRECIATED SERENITY",
    html=f"""
<div class="h">Answers live in the <strong>silence</strong> you avoid.</div>
<div class="puppet-stage">{svg_puppet("jimmy")}</div>
<div class="quote-card">
  <div class="q-mark">VERBATIM RECEIPT · 02:39:34</div>
  <div class="q-body">“Boredom is unappreciated serenity. … Boredom is a problem now, massively overstimulated. And the answers you're looking for are in the silence you're avoiding.”</div>
  <div class="q-attr">— Jimmy Carr · 02:39:34</div>
</div>
""",
    anims=[
        (".h", "rise", 0.03, None),
        (".puppet-stage", "pop", 0.12, None),
        (".quote-card", "riseX", "w:silence", None),
    ],
))

# 12 ── Rule 4 Banner (dark, rule=4)
S.append(dict(
    id="s12", dark=True, rule=4, kick="🎯 RULE FOUR · PARTICIPATE",
    html="""
<div class="rule-banner">
  <div class="rn">RULE 4</div>
  <div class="rt">Become a Participant</div>
</div>
<div class="card c-spec" style="left:96px;top:330px;width:820px;border-color:rgba(229,71,14,.5)">
  <div class="mono org" style="font-size:28px">SPECTATOR</div>
  <h3 style="margin-top:16px">Watch AI Demos</h3>
  <p>Bookmark threads all week without writing a single line of code.</p>
</div>
<div class="card c-part" style="left:996px;top:330px;width:828px;border-color:rgba(11,181,164,.6)">
  <div class="mono tl" style="font-size:28px">PARTICIPANT · 00:51:05</div>
  <h3 style="margin-top:16px">Open the Editor</h3>
  <p>“The opposite of being a spectator is not being a professional. It is being a participant.”</p>
</div>
""",
    anims=[
        (".rule-banner", "rise", 0.03, None),
        (".c-spec", "riseX", 0.28, None),
        (".c-part", "riseX", "w:participant", None),
    ],
))

# 13 ── Rule 4 Receipt + Shaw Caveat + SVG Puppet (light, rule=4)
S.append(dict(
    id="s13", dark=False, rule=4, kick="🕹️ RULE 4 · KEEP PLAYING",
    html=f"""
<div class="h">Treat AI like a workshop, <strong>keep playing</strong>.</div>
<div class="puppet-stage">{svg_puppet("jimmy")}</div>
<div class="quote-card">
  <div class="q-mark">VERBATIM RECEIPT · 01:07:34</div>
  <div class="q-body">“We don't stop playing because we grow old. We grow old because we stop playing.”</div>
  <div class="q-attr">— Jimmy Carr (quoting George Bernard Shaw) · 01:07:34</div>
  <div class="q-caveat">Playful experimentation keeps your engineering skills sharp as the bar rises.</div>
</div>
""",
    anims=[
        (".h", "rise", 0.03, None),
        (".puppet-stage", "pop", 0.12, None),
        (".quote-card", "riseX", "w:playing", None),
    ],
))

# 14 ── Recap (dark, rule=5)
S.append(dict(
    id="s14", dark=True, rule=5, kick="📋 FOUR-RULE RECAP",
    html="""
<div class="h center">Four rules to <strong>build &amp; fix AI</strong>.</div>
<div class="rules center">
  <div class="r r1"><span class="n">1</span>Protect the core skills you can't lose</div>
  <div class="r r2"><span class="n">2</span>Reclaim 4–5 hrs/day from the phone</div>
  <div class="r r3"><span class="n">3</span>Guard your silence for deep debugging</div>
  <div class="r r4"><span class="n">4</span>Stay a participant — build &amp; fix it</div>
</div>
""",
    anims=[
        (".h", "rise", "w:recap", None),
        (".r1", "riseX", 0.18, None),
        (".r2", "riseX", 0.36, None),
        (".r3", "riseX", 0.54, None),
        (".r4", "riseX", 0.72, None),
    ],
))

# 15 ── CTA / Outro Kit (dark cockpit-dusk.mp4 + logo-skool.png)
S.append(dict(
    id="s15", dark=True, rule=0, kick="", media={"kind": "bg"},
    html="""
<div class="bgshade light"></div>
<div class="cta c-cta">
  <div class="skl" style="display:inline-block;background:#FFFFFF;border-radius:22px;padding:16px 34px;margin-bottom:22px"><img src="assets/media/src/logo-skool.png" style="height:72px;display:block"></div>
  <div class="cta-kicker mono">🎓 DELIVERY PILOT ON SKOOL</div>
  <div class="cta-title">Build &amp; fix AI</div>
  <div class="cta-sub">Free for students · link in the description</div>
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
