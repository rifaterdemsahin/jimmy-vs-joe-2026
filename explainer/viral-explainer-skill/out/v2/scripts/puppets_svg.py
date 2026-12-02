"""Static inline SVG puppet generator (adapted from src/puppet.js for HyperFrames HTML)."""

INK = "#1B1E23"


def svg_puppet(role="jimmy", cls="puppet-svg"):
    """Return a clean static inline SVG puppet matching MASTER_SPEC chart-paper colors."""
    is_jimmy = role == "jimmy"
    # Jimmy: navy/slate suit + teal tie; Joe: dark charcoal/orange tee + bald head
    hair_back = ""
    if is_jimmy:
        hair_front = (
            f'<path d="M -85 -102 C -85 -162, -44 -188, 2 -188 C 48 -188, 85 -160, 85 -102 '
            f'C 64 -130, 36 -146, 0 -147 C -36 -148, -64 -132, -85 -102 Z" '
            f'fill="#2F3744" stroke="{INK}" stroke-width="6.5" stroke-linejoin="round"/>'
            f'<path d="M -48 -162 C -16 -174, 22 -172, 52 -156" fill="none" stroke="#536074" stroke-width="6" stroke-linecap="round"/>'
        )
        torso = (
            f'<path d="M -82 26 C -80 6, -54 -4, 0 -4 C 54 -4, 80 6, 82 26 L 94 224 L -94 224 Z" '
            f'fill="#1F3B61" stroke="{INK}" stroke-width="6.5" stroke-linejoin="round"/>'
            f'<polygon points="-24,0 24,0 0,72" fill="#F3F0E8" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<polygon points="-8,14 8,14 12,135 0,152 -12,135" fill="#08897C" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
        )
        arm_fill = "#1F3B61"
        smile = f'<path d="M -28 -52 Q 0 -32 30 -52" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>'
        brows = (
            f'<path d="M -46 -124 Q -24 -134 -8 -124" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M 8 -124 Q 24 -134 46 -124" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
        )
    else:
        hair_front = (
            f'<path d="M -46 -158 C -16 -172, 22 -170, 48 -154" fill="none" stroke="#F8D2BA" stroke-width="6" stroke-linecap="round" opacity="0.8"/>'
        )
        torso = (
            f'<path d="M -86 26 C -84 6, -56 -4, 0 -4 C 56 -4, 84 6, 86 26 L 98 224 L -98 224 Z" '
            f'fill="#E5470E" stroke="{INK}" stroke-width="6.5" stroke-linejoin="round"/>'
            f'<path d="M -30 -2 Q 0 22 30 -2" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
        )
        arm_fill = "#E5470E"
        smile = f'<path d="M -22 -48 Q 0 -40 24 -48" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>'
        brows = (
            f'<path d="M -46 -120 L -10 -116" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="M 10 -116 L 46 -120" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>'
        )

    return f'''<svg class="{cls}" viewBox="-170 -220 340 480" width="380" height="520" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="0" cy="236" rx="110" ry="16" fill="rgba(14,22,38,0.14)"/>
  {hair_back}
  <g class="p-torso">
    {torso}
    <g class="p-arm-l">
      <path d="M -78 28 C -118 66, -124 128, -96 168" fill="none" stroke="{arm_fill}" stroke-width="34" stroke-linecap="round"/>
      <path d="M -78 28 C -118 66, -124 128, -96 168" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>
      <circle cx="-94" cy="176" r="20" fill="#F4C2A0" stroke="{INK}" stroke-width="6"/>
    </g>
    <g class="p-arm-r">
      <path d="M 78 28 C 122 52, 134 100, 112 132" fill="none" stroke="{arm_fill}" stroke-width="34" stroke-linecap="round"/>
      <path d="M 78 28 C 122 52, 134 100, 112 132" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>
      <circle cx="110" cy="140" r="20" fill="#F4C2A0" stroke="{INK}" stroke-width="6"/>
    </g>
  </g>
  <g class="p-head">
    <rect x="-22" y="-22" width="44" height="30" rx="12" fill="#E6AE88" stroke="{INK}" stroke-width="6"/>
    <circle cx="-86" cy="-92" r="18" fill="#E6AE88" stroke="{INK}" stroke-width="6"/>
    <circle cx="86" cy="-92" r="18" fill="#E6AE88" stroke="{INK}" stroke-width="6"/>
    <circle cx="0" cy="-96" r="86" fill="#F4C2A0" stroke="{INK}" stroke-width="6.5"/>
    {hair_front}
    {brows}
    <circle cx="-28" cy="-96" r="11" fill="#fff" stroke="{INK}" stroke-width="5"/>
    <circle cx="28" cy="-96" r="11" fill="#fff" stroke="{INK}" stroke-width="5"/>
    <circle cx="-26" cy="-96" r="5" fill="{INK}"/>
    <circle cx="30" cy="-96" r="5" fill="{INK}"/>
    <path d="M -4 -86 Q 8 -70 -4 -64" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>
    {smile}
  </g>
</svg>'''
