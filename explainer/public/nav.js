(function () {
  function showToast(msg) {
    let el = document.getElementById('studio-toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'studio-toast';
      el.className = 'toast';
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(el._timer);
    el._timer = setTimeout(() => el.classList.remove('show'), 2200);
  }

  async function copyText(text, label) {
    try {
      await navigator.clipboard.writeText(text);
      showToast(label ? `Copied: ${label}` : 'Copied to clipboard!');
    } catch {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      ta.remove();
      showToast(label ? `Copied: ${label}` : 'Copied to clipboard!');
    }
  }

  function wireCopyButtons() {
    document.querySelectorAll('[data-copy-target]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const id = btn.getAttribute('data-copy-target');
        const target = document.getElementById(id);
        if (!target) return;
        const val = target.value !== undefined ? target.value : target.textContent;
        copyText(val.trim(), btn.getAttribute('data-copy-label') || 'Snippet');
      });
    });

    document.querySelectorAll('[data-copy-text]').forEach((btn) => {
      btn.addEventListener('click', () => {
        copyText(btn.getAttribute('data-copy-text'), btn.getAttribute('data-copy-label') || 'Text');
      });
    });
  }

  function renderHeader(activeKey) {
    const mount = document.getElementById('site-header');
    if (!mount) return;
    const links = [
      { key: 'home', href: '/', label: 'Overview' },
      { key: 'prerequisites', href: '/prerequisites', label: 'Prerequisites' },
      { key: 'render', href: '/render', label: 'Render & Video' },
      { key: 'template', href: '/template', label: 'Template & Prompts' },
    ];
    mount.innerHTML = `
      <header class="site-header">
        <div class="header-inner">
          <a class="brand" href="/">
            <span class="brand-mark" aria-hidden="true">
              <svg width="28" height="28" viewBox="0 0 60 60">
                <circle cx="30" cy="30" r="24" fill="#FFFFFF" stroke="#1B1E23" stroke-width="5"/>
                <ellipse cx="22" cy="27" rx="3.4" ry="5.2" fill="#1B1E23"/>
                <ellipse cx="38" cy="27" rx="3.4" ry="5.2" fill="#1B1E23"/>
                <circle cx="20.8" cy="25.2" r="1.2" fill="#FFFFFF"/>
                <circle cx="36.8" cy="25.2" r="1.2" fill="#FFFFFF"/>
                <path d="M 21 38 Q 30 45 39 38" fill="none" stroke="#1B1E23" stroke-width="4" stroke-linecap="round"/>
              </svg>
            </span>
            <span>
              <span class="brand-text">VIRAL EXPLAINER STUDIO</span>
              <span class="brand-sub">$0 30fps SVG Cartoon Pipeline</span>
            </span>
          </a>
          <nav class="nav-links" aria-label="Primary Navigation">
            ${links
              .map(
                (l) =>
                  `<a class="nav-link ${l.key === activeKey ? 'active' : ''}" href="${l.href}">${l.label}</a>`
              )
              .join('')}
          </nav>
        </div>
      </header>`;
  }

  function renderFooter() {
    const mount = document.getElementById('site-footer');
    if (!mount) return;
    mount.innerHTML = `
      <footer class="site-footer">
        <div class="footer-inner">
          <span class="source-pill">ENGINE: viral-explainer-skill • 1920x1080 • 30.00 fps • -14.0 LUFS</span>
          <div class="nav-links">
            <a class="nav-link" href="/prerequisites">Prerequisites</a>
            <a class="nav-link" href="/render">Render</a>
            <a class="nav-link" href="/template">Template</a>
          </div>
        </div>
      </footer>`;
  }

  window.StudioUI = {
    showToast,
    copyText,
    wireCopyButtons,
    renderHeader,
    renderFooter,
  };
})();
