"""Crisp editorial inline SVG B-roll visuals for v4 (exact MASTER_SPEC palette)."""


def svg_hook_isolation():
    """Editorial podcast-mic & signal-isolation graphic for s01 (no characters when Rifat presents)."""
    return '''<svg viewBox="0 0 820 480" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <rect width="820" height="480" fill="#0A1020"/>
  <g opacity="0.14" stroke="#0BB5A4" stroke-width="2">
    <line x1="0" y1="120" x2="820" y2="120"/><line x1="0" y1="240" x2="820" y2="240"/><line x1="0" y1="360" x2="820" y2="360"/>
    <line x1="205" y1="0" x2="205" y2="480"/><line x1="410" y1="0" x2="410" y2="480"/><line x1="615" y1="0" x2="615" y2="480"/>
  </g>
  <!-- Noisy overlapping waves (orange) -->
  <path d="M 50 180 Q 120 90 190 180 T 330 180 T 470 180" fill="none" stroke="#E5470E" stroke-width="8" opacity="0.55" stroke-linecap="round"/>
  <path d="M 50 210 Q 130 300 210 210 T 370 210 T 500 210" fill="none" stroke="#E5470E" stroke-width="6" opacity="0.4" stroke-linecap="round"/>
  <!-- Isolated clean signal (teal) -->
  <path d="M 320 240 L 760 240" stroke="#0BB5A4" stroke-width="10" stroke-linecap="round"/>
  <circle cx="410" cy="240" r="56" fill="#0A1020" stroke="#0BB5A4" stroke-width="8"/>
  <rect x="394" y="212" width="32" height="44" rx="16" fill="#0BB5A4"/>
  <path d="M 384 244 A 26 26 0 0 0 436 244" fill="none" stroke="#EAF2F5" stroke-width="5" stroke-linecap="round"/>
  <line x1="410" y1="270" x2="410" y2="284" stroke="#EAF2F5" stroke-width="5" stroke-linecap="round"/>
  <polygon points="750,224 786,240 750,256" fill="#0BB5A4"/>
</svg>'''


def svg_2027_shift():
    """Exponential 2022 (ChatGPT) -> 2023 (Claude) -> 2025 (Agents) -> 2026 (Grokbot) -> 2027 skill-bar graphic for s03."""
    return '''<svg viewBox="0 0 820 480" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <rect width="820" height="480" fill="#0A1020"/>
  <g opacity="0.14" stroke="#0BB5A4" stroke-width="2">
    <line x1="0" y1="120" x2="820" y2="120"/><line x1="0" y1="240" x2="820" y2="240"/><line x1="0" y1="360" x2="820" y2="360"/>
    <line x1="205" y1="0" x2="205" y2="480"/><line x1="410" y1="0" x2="410" y2="480"/><line x1="615" y1="0" x2="615" y2="480"/>
  </g>
  <line x1="60" y1="390" x2="770" y2="390" stroke="#9FB3BD" stroke-width="4"/>
  <!-- Bars: 2022, 2023, 2025, 2026, 2027 -->
  <rect x="76" y="346" width="84" height="44" rx="10" fill="#9FB3BD" opacity="0.6"/>
  <rect x="206" y="316" width="84" height="74" rx="10" fill="#9FB3BD" opacity="0.8"/>
  <rect x="336" y="266" width="84" height="124" rx="10" fill="#E5470E" opacity="0.8"/>
  <rect x="466" y="196" width="84" height="194" rx="10" fill="#E5470E"/>
  <rect x="616" y="88" width="104" height="302" rx="12" fill="#0BB5A4"/>
  <!-- Exponential curve -->
  <path d="M 118 334 C 220 315, 360 250, 508 175 T 668 68" fill="none" stroke="#EAF2F5" stroke-width="7" stroke-linecap="round"/>
  <polygon points="652,58 690,54 674,88" fill="#0BB5A4"/>
  <!-- Launch milestone badges -->
  <circle cx="118" cy="334" r="9" fill="#EAF2F5" stroke="#0BB5A4" stroke-width="4"/>
  <rect x="52" y="274" width="132" height="38" rx="10" fill="#121C30" stroke="#0BB5A4" stroke-width="2"/>
  <text x="118" y="299" fill="#EAF2F5" font-family="JetBrains Mono,monospace" font-size="20" text-anchor="middle" font-weight="700">ChatGPT</text>
  <circle cx="248" cy="300" r="9" fill="#EAF2F5" stroke="#0BB5A4" stroke-width="4"/>
  <rect x="188" y="240" width="120" height="38" rx="10" fill="#121C30" stroke="#0BB5A4" stroke-width="2"/>
  <text x="248" y="265" fill="#EAF2F5" font-family="JetBrains Mono,monospace" font-size="20" text-anchor="middle" font-weight="700">Claude</text>
  <circle cx="378" cy="242" r="9" fill="#EAF2F5" stroke="#E5470E" stroke-width="4"/>
  <rect x="318" y="182" width="120" height="38" rx="10" fill="#121C30" stroke="#E5470E" stroke-width="2"/>
  <text x="378" y="207" fill="#EAF2F5" font-family="JetBrains Mono,monospace" font-size="20" text-anchor="middle" font-weight="700">Agents</text>
  <circle cx="508" cy="175" r="9" fill="#EAF2F5" stroke="#E5470E" stroke-width="4"/>
  <rect x="444" y="114" width="128" height="38" rx="10" fill="#121C30" stroke="#E5470E" stroke-width="2"/>
  <text x="508" y="139" fill="#EAF2F5" font-family="JetBrains Mono,monospace" font-size="20" text-anchor="middle" font-weight="700">Grokbot</text>
  <!-- Year labels -->
  <text x="118" y="435" fill="#9FB3BD" font-family="JetBrains Mono,monospace" font-size="24" text-anchor="middle" font-weight="700">2022</text>
  <text x="248" y="435" fill="#9FB3BD" font-family="JetBrains Mono,monospace" font-size="24" text-anchor="middle" font-weight="700">2023</text>
  <text x="378" y="435" fill="#E5470E" font-family="JetBrains Mono,monospace" font-size="24" text-anchor="middle" font-weight="700">2025</text>
  <text x="508" y="435" fill="#E5470E" font-family="JetBrains Mono,monospace" font-size="24" text-anchor="middle" font-weight="700">2026</text>
  <text x="668" y="435" fill="#0BB5A4" font-family="JetBrains Mono,monospace" font-size="26" text-anchor="middle" font-weight="700">2027</text>
</svg>'''


def svg_covers_and_skills():
    """Bootleg covers band vs original craft + core engineering gears for s04."""
    return '''<svg viewBox="0 0 820 480" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <rect width="820" height="480" fill="#0A1020"/>
  <!-- Left: Bootleg copy records (orange) -->
  <circle cx="210" cy="230" r="120" fill="none" stroke="#E5470E" stroke-width="14" stroke-dasharray="28 16" opacity="0.7"/>
  <circle cx="210" cy="230" r="76" fill="none" stroke="#E5470E" stroke-width="8" opacity="0.5"/>
  <circle cx="210" cy="230" r="24" fill="#E5470E"/>
  <text x="210" y="405" fill="#E5470E" font-family="JetBrains Mono,monospace" font-size="28" text-anchor="middle" font-weight="700">BOOTLEG COPY</text>
  <!-- Divider -->
  <line x1="410" y1="60" x2="410" y2="420" stroke="#9FB3BD" stroke-width="3" stroke-dasharray="10 10" opacity="0.4"/>
  <!-- Right: Core Skills / Original Craft (teal) -->
  <circle cx="610" cy="215" r="88" fill="none" stroke="#0BB5A4" stroke-width="16"/>
  <circle cx="610" cy="215" r="34" fill="#0BB5A4"/>
  <path d="M 610 102 L 610 132 M 610 298 L 610 328 M 497 215 L 527 215 M 693 215 L 723 215 M 530 135 L 552 157 M 668 273 L 690 295 M 690 135 L 668 157 M 552 273 L 530 295" stroke="#0BB5A4" stroke-width="16" stroke-linecap="round"/>
  <text x="610" y="405" fill="#0BB5A4" font-family="JetBrains Mono,monospace" font-size="28" text-anchor="middle" font-weight="700">CORE CRAFT</text>
</svg>'''


def svg_cookie_cutter():
    """Cookie-cutter identical stamped squares visual for s06 (before GPU rack reveal)."""
    return '''<svg viewBox="0 0 858 500" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <rect width="858" height="500" fill="#F3F0E8"/>
  <g fill="#E5470E" opacity="0.22" stroke="#E5470E" stroke-width="4">
    <rect x="64" y="64" width="140" height="140" rx="18"/>
    <rect x="244" y="64" width="140" height="140" rx="18"/>
    <rect x="424" y="64" width="140" height="140" rx="18"/>
    <rect x="604" y="64" width="140" height="140" rx="18"/>
    <rect x="64" y="244" width="140" height="140" rx="18"/>
    <rect x="244" y="244" width="140" height="140" rx="18"/>
    <rect x="424" y="244" width="140" height="140" rx="18"/>
    <rect x="604" y="244" width="140" height="140" rx="18"/>
  </g>
  <rect x="244" y="244" width="140" height="140" rx="18" fill="#E5470E"/>
  <text x="429" y="452" fill="#E5470E" font-family="JetBrains Mono,monospace" font-size="28" text-anchor="middle" font-weight="700">IDENTICAL COOKIE-CUTTER OUTPUT</text>
</svg>'''
