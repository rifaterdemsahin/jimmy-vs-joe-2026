(function () {
  const ITEMS = [
    { key: "studio",   label: "AI Studio", href: "studio.html" },
    { key: "script",   label: "Script",    href: "script.html" },
    { key: "prereqs",  label: "Prereqs",   href: "prereqs.html" },
    { key: "broll",    label: "B-roll",    href: "broll.html" },
    { key: "player",   label: "Player",    href: "review.html" },
    { key: "feedback", label: "Feedback",  href: "feedback.html" },
    { key: "recs",     label: "v7 Recs",   href: "recommendations.html" },
    { key: "comment",  label: "Comment",   href: "review.html#notes" },
    { key: "stages",   label: "Stages",    href: "stages.html" },
    { key: "pipeline", label: "Pipeline",  href: "pipeline.html" },
    { key: "claims",   label: "Claims",    href: "claims.html" },
    { key: "sanity",   label: "Sanity",    href: "sanity.html" },
    { key: "cost",     label: "Cost",      href: "cost.html" },
  ];

  const css = `
    .hf-topbar{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 20px;background:rgba(14,22,38,.96);border-bottom:1px solid rgba(11,181,164,.28);position:sticky;top:0;z-index:50;flex-wrap:wrap}
    .hf-topbar .hf-brand{font:800 15px Outfit,Inter,sans-serif;color:#eaf2f5;white-space:nowrap;display:flex;align-items:center;gap:8px}
    .hf-topbar .hf-badge{font:600 11px 'JetBrains Mono',monospace;background:rgba(11,181,164,.18);color:#0bb5a4;border:1px solid rgba(11,181,164,.4);padding:2px 8px;border-radius:999px}
    .hf-topbar nav{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
    .hf-topbar nav a{color:#eaf2f5;text-decoration:none;font:500 12px 'JetBrains Mono',monospace;padding:5px 10px;border-radius:7px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04);transition:border-color .15s,background .15s}
    .hf-topbar nav a:hover{border-color:#0bb5a4;background:rgba(11,181,164,.12)}
    .hf-topbar nav a.active{background:#0bb5a4;color:#070b14;border-color:#0bb5a4;font-weight:700}
  `;

  function mountTopbar(activeKey) {
    if (!document.getElementById("hf-topbar-style")) {
      const st = document.createElement("style");
      st.id = "hf-topbar-style";
      st.textContent = css;
      document.head.appendChild(st);
    }
    const mount = document.getElementById("top-nav");
    if (!mount) return;
    mount.innerHTML = `
      <header class="hf-topbar">
        <div class="hf-brand">
          <span>🎬 Jimmy Carr × Build &amp; Fix AI</span>
          <span class="hf-badge">v5 · Phase 2</span>
        </div>
        <nav aria-label="Spec Navigation">
          ${ITEMS.map(
            (it) =>
              `<a href="${it.href}" class="${it.key === activeKey ? "active" : ""}">${it.label}</a>`
          ).join("")}
        </nav>
      </header>
    `;
  }

  window.HFTopbar = { mount: mountTopbar, items: ITEMS };
})();
