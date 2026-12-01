// Modular 2D SVG Puppet Rig — Pixel-matched to editorial comic-ink explainer style 
// Coordinates centered on shoulder-line origin (0, 0):
//   Snug neck: y = -18..+8 
//   Head center: (0, -96), radius: 86 (chin at y=-10)
//   Torso: y = 0..226
//   Left shoulder: (-76, 30), Right shoulder: (+76, 30) — sleeves rotate INSIDE arm <g>!

(function () {
  const INK = "#1B1E23";
  const SW = 6.5; // chunky editorial ink outline clean editorial style

  function clamp(v, lo, hi) {
    return Math.max(lo, Math.min(hi, v));
  }

  // Deterministic natural blink cycle: 3-4 frames at 30fps
  function blinkAmount(t, period = 2.9, phase = 0.7) {
    const u = ((t + phase) % period + period) % period;
    const dur = 0.13;
    if (u > dur) return 0;
    return Math.sin((u / dur) * Math.PI);
  }

  // Hair paths relative to head center (0, -96)
  function renderHairBack(style) {
    if (style === "blondePonytail") {
      return `
        <g>
          <path d="M -56 -156 C -106 -172, -142 -124, -140 -70 C -124 -100, -98 -128, -64 -130 Z"
                fill="#F0C84C" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M -70 -148 C -100 -152, -124 -122, -126 -92"
                fill="none" stroke="#FAE28C" stroke-width="5" stroke-linecap="round" opacity="0.8"/>
          <circle cx="-58" cy="-152" r="13" fill="#E6B635" stroke="${INK}" stroke-width="${SW}"/>
        </g>`;
    }
    if (style === "darkBun") {
      return `
        <g>
          <circle cx="0" cy="-198" r="34" fill="#2E1E16" stroke="${INK}" stroke-width="${SW}"/>
          <path d="M -16 -212 C -6 -222, 12 -220, 18 -208"
                fill="none" stroke="#4D3529" stroke-width="5" stroke-linecap="round" opacity="0.65"/>
        </g>`;
    }
    return "";
  }

  function renderHairFront(style) {
    if (style === "blondePonytail") {
      return `
        <g>
          <path d="M -84 -110 C -80 -168, -36 -187, 4 -186 C 48 -185, 82 -160, 84 -110
                   C 62 -136, 34 -149, -4 -148 C -38 -147, -66 -134, -84 -110 Z"
                fill="#F0C84C" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M -42 -168 C -12 -176, 24 -174, 50 -158"
                fill="none" stroke="#FAE28C" stroke-width="6" stroke-linecap="round" opacity="0.75"/>
        </g>`;
    }
    if (style === "brownShort") {
      return `
        <g>
          <path d="M -84 -106 C -84 -164, -44 -188, 2 -188 C 46 -188, 84 -162, 84 -106
                   C 68 -128, 42 -146, 0 -147 C -40 -148, -66 -130, -84 -106 Z"
                fill="#5B3824" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M -40 -170 C -12 -178, 22 -176, 46 -162"
                fill="none" stroke="#7A4F36" stroke-width="5" stroke-linecap="round" opacity="0.65"/>
        </g>`;
    }
    if (style === "darkBun") {
      return `
        <g>
          <path d="M -86 -100 C -86 -162, -46 -186, 0 -186 C 46 -186, 86 -162, 86 -100
                   C 64 -132, 36 -148, 0 -148 C -36 -148, -64 -132, -86 -100 Z"
                fill="#2E1E16" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
        </g>`;
    }
    if (style === "greyExec") {
      return `
        <g>
          <path d="M -85 -102 C -85 -162, -44 -188, 2 -188 C 48 -188, 85 -160, 85 -102
                   C 64 -130, 36 -146, 0 -147 C -36 -148, -64 -132, -85 -102 Z"
                fill="#9CA6B4" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M -48 -162 C -16 -174, 22 -172, 52 -156"
                fill="none" stroke="#C4CDD9" stroke-width="7" stroke-linecap="round" opacity="0.85"/>
          <path d="M -68 -126 C -32 -146, 32 -146, 68 -126"
                fill="none" stroke="#7A8494" stroke-width="3.5" stroke-linecap="round" opacity="0.7"/>
        </g>`;
    }
    return "";
  }

  function getOutfitColors(outfit) {
    const map = {
      purpleTee: { main: "#8E4EC6", shade: "#773BAE", sleeve: "#8E4EC6", isSuit: false },
      coralTee: { main: "#EE6442", shade: "#D64E2E", sleeve: "#EE6442", isSuit: false },
      tealTee: { main: "#2E86AB", shade: "#226E8F", sleeve: "#2E86AB", isSuit: false },
      redApron: { main: "#FFFFFF", shade: "#E2E8F0", sleeve: "#FFFFFF", isSuit: false },
      navySuit: { main: "#1F3B61", shade: "#152A47", sleeve: "#1F3B61", isSuit: true },
    };
    return map[outfit] || map.coralTee;
  }

  // Torso ONLY (no static detached sleeve flaps — sleeves now live inside rotating arms!)
  function renderTorso(outfit) {
    const pal = getOutfitColors(outfit);

    if (outfit === "purpleTee" || outfit === "coralTee" || outfit === "tealTee") {
      return `
        <g>
          <path d="M -66 4 L 66 4 Q 80 6, 82 28 L 88 218 Q 88 230, 74 230 L -74 230 Q -88 230, -88 218 L -82 28 Q -80 6, -66 4 Z"
                fill="${pal.main}" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M 58 14 L 72 224 L 80 224 Q 84 224, 84 214 L 74 16 Z"
                fill="${pal.shade}" opacity="0.45"/>
          <path d="M -24 4 Q 0 18, 24 4" fill="none" stroke="${INK}" stroke-width="${SW - 1}" stroke-linecap="round"/>
        </g>`;
    }

    if (outfit === "redApron") {
      return `
        <g>
          <path d="M -70 4 L 70 4 Q 84 6, 86 28 L 90 226 Q 90 238, 76 238 L -76 238 Q -90 238, -90 226 L -86 28 Q -84 6, -70 4 Z"
                fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <!-- Apron shoulder straps -->
          <line x1="-40" y1="6" x2="-52" y2="66" stroke="${INK}" stroke-width="${SW}" stroke-linecap="round"/>
          <line x1="40" y1="6" x2="52" y2="66" stroke="${INK}" stroke-width="${SW}" stroke-linecap="round"/>
          <!-- Red apron bib -->
          <path d="M -56 64 L 56 64 L 68 236 L -68 236 Z"
                fill="#DF3B40" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M 42 70 L 54 232 L 64 232 L 52 70 Z" fill="#C42B30" opacity="0.45"/>
          <rect x="14" y="92" width="32" height="16" rx="3" fill="#FFD43B" stroke="${INK}" stroke-width="3.5"/>
          <path d="M -24 4 L 0 24 L 24 4" fill="none" stroke="${INK}" stroke-width="4.5" stroke-linejoin="round"/>
        </g>`;
    }

    if (outfit === "navySuit") {
      return `
        <g>
          <path d="M -78 4 L 78 4 Q 94 8, 98 32 L 106 208 L -106 208 L -98 32 Q -94 8, -78 4 Z"
                fill="#1F3B61" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M 74 14 L 92 204 L 102 204 L 92 30 Z" fill="#152A47" opacity="0.5"/>
          <polygon points="-30,4 30,4 20,176 -20,176" fill="#FFFFFF" stroke="${INK}" stroke-width="4.5" stroke-linejoin="round"/>
          <polygon points="-10,16 10,16 15,162 0,182 -15,162" fill="#E3B634" stroke="${INK}" stroke-width="4.5" stroke-linejoin="round"/>
          <polygon points="-12,8 12,8 9,24 -9,24" fill="#D4A424" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>
          <path d="M -30 4 L -56 72 L -32 88 L -46 104 L -16 170"
                fill="none" stroke="${INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
          <path d="M 30 4 L 56 72 L 32 88 L 46 104 L 16 170"
                fill="none" stroke="${INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
        </g>`;
    }
    return "";
  }

  // Articulated 2-segment capsule arm + ROTATING SLEEVE + white circular hand + hand-locked prop!
  function renderArm(side, cfg, outfit) {
    const sx = side === "L" ? -78 : 78;
    const sy = 30;
    const upperAngle = cfg.upper ?? (side === "L" ? 12 : -12);
    const elbowAngle = cfg.elbow ?? (side === "L" ? -8 : 8);
    const upperLen = cfg.upperLen ?? 86;
    const foreLen = cfg.foreLen ?? 80;
    const pal = getOutfitColors(outfit);
    const armFill = pal.isSuit ? "#1F3B61" : "#FFFFFF";
    const wristBand = cfg.wristBand || "";
    const propSvg = cfg.propSvg || "";
    const propAngle = cfg.propAngle ?? -(upperAngle + elbowAngle);

    // Short sleeve cap attached directly INSIDE this rotating upper-arm group!
    // Never leaves a detached static armpit flap when the arm lifts!
    const sleeveSvg = !pal.isSuit
      ? `
        <path d="M -25 -18 Q 0 -24, 25 -18 L 28 32 L -28 32 Z"
              fill="${pal.sleeve}" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>`
      : "";

    return `
      <g transform="translate(${sx}, ${sy}) rotate(${upperAngle.toFixed(2)})">
        <!-- Upper arm capsule -->
        <rect x="-19" y="-12" width="38" height="${upperLen + 22}" rx="19"
              fill="${armFill}" stroke="${INK}" stroke-width="${SW}"/>
        <!-- Rotating short sleeve cleanly covering top of shoulder/upper arm -->
        ${sleeveSvg}
        <!-- Forearm pivoted at elbow -->
        <g transform="translate(0, ${upperLen}) rotate(${elbowAngle.toFixed(2)})">
          <rect x="-18" y="-12" width="36" height="${foreLen + 22}" rx="18"
                fill="${armFill}" stroke="${INK}" stroke-width="${SW}"/>
          ${wristBand ? `<rect x="-18" y="${foreLen - 16}" width="36" height="12" rx="4" fill="${wristBand}" stroke="${INK}" stroke-width="3.5"/>` : ""}
          <!-- Circular white hand + hand-locked prop -->
          <g transform="translate(0, ${foreLen + 10})">
            ${propSvg ? `<g transform="rotate(${propAngle.toFixed(2)})">${propSvg}</g>` : ""}
            <circle cx="0" cy="0" r="23" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
          </g>
        </g>
      </g>`;
  }

  function renderEyes(opts) {
    const {
      eyeStyle = "normal",
      blink = 0,
      gazeX = 0,
      gazeY = 0,
      browL = 0,
      browR = 0,
      browTiltL = 0,
      browTiltR = 0,
    } = opts;

    const lx = -29 + gazeX;
    const rx = 29 + gazeX;
    const ey = -102 + gazeY;

    let eyesMarkup = "";
    if (blink > 0.45) {
      eyesMarkup = `
        <path d="M ${lx - 13} ${ey + 2} Q ${lx} ${ey + 9} ${lx + 13} ${ey + 2}"
              fill="none" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>
        <path d="M ${rx - 13} ${ey + 2} Q ${rx} ${ey + 9} ${rx + 13} ${ey + 2}"
              fill="none" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>`;
    } else if (eyeStyle === "skeptical") {
      const clipId = `skep_${Math.round(Math.abs(lx * 19 + ey * 13))}_${Math.round(Math.random() * 99999)}`;
      eyesMarkup = `
        <defs>
          <clipPath id="${clipId}">
            <rect x="-80" y="${ey - 2}" width="160" height="40"/>
          </clipPath>
        </defs>
        <g clip-path="url(#${clipId})">
          <ellipse cx="${lx}" cy="${ey + 1}" rx="12" ry="15" fill="${INK}"/>
          <ellipse cx="${rx}" cy="${ey + 1}" rx="12" ry="15" fill="${INK}"/>
        </g>
        <line x1="${lx - 16}" y1="${ey - 2}" x2="${lx + 15}" y2="${ey - 2}" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>
        <line x1="${rx - 15}" y1="${ey - 2}" x2="${rx + 16}" y2="${ey - 2}" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>`;
    } else {
      const ry = 16.5 * (1 - blink * 0.7);
      eyesMarkup = `
        <ellipse cx="${lx}" cy="${ey}" rx="11" ry="${ry.toFixed(1)}" fill="${INK}"/>
        <circle cx="${lx - 3.6}" cy="${ey - 5.5}" r="3.6" fill="#FFFFFF"/>
        <ellipse cx="${rx}" cy="${ey}" rx="11" ry="${ry.toFixed(1)}" fill="${INK}"/>
        <circle cx="${rx - 3.6}" cy="${ey - 5.5}" r="3.6" fill="#FFFFFF"/>`;
    }

    const bly = -132 + browL;
    const bry = -132 + browR;
    const browsMarkup = `
      <g transform="translate(${lx}, ${bly}) rotate(${browTiltL})">
        <path d="M -15 4 Q 0 -7 15 4" fill="none" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>
      </g>
      <g transform="translate(${rx}, ${bry}) rotate(${browTiltR})">
        <path d="M -15 4 Q 0 -7 15 4" fill="none" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>
      </g>`;

    return eyesMarkup + browsMarkup;
  }

  function renderMouth(mouthStyle, talkOpen = 0) {
    const my = -62;
    if (mouthStyle === "talking") {
      const o = clamp(talkOpen, 0, 1);
      if (o < 0.14) {
        return `<path d="M -17 ${my + 2} Q 0 ${my + 15} 17 ${my + 2}"
                      fill="none" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>`;
      }
      const w = 16 + o * 8;
      const h = 8 + o * 17;
      return `
        <path d="M ${-w.toFixed(1)} ${my} L ${w.toFixed(1)} ${my}
                 Q ${(w * 0.85).toFixed(1)} ${(my + h).toFixed(1)} 0 ${(my + h).toFixed(1)}
                 Q ${(-w * 0.85).toFixed(1)} ${(my + h).toFixed(1)} ${-w.toFixed(1)} ${my} Z"
              fill="${INK}"/>`;
    }
    if (mouthStyle === "happyOpen") {
      return `
        <path d="M -23 ${my - 2} L 23 ${my - 2}
                 Q 19 ${my + 22} 0 ${my + 22}
                 Q -19 ${my + 22} -23 ${my - 2} Z"
              fill="${INK}"/>`;
    }
    return `<path d="M -18 ${my + 1} Q 0 ${my + 16} 18 ${my + 1}"
                  fill="none" stroke="${INK}" stroke-width="5.5" stroke-linecap="round"/>`;
  }

  function renderPuppet(opts) {
    const {
      x = 0,
      y = 0,
      scale = 1,
      hair = "brownShort",
      outfit = "coralTee",
      eyeStyle = "normal",
      mouth = "smile",
      talkOpen = 0,
      t = 0,
      blinkPeriod = 2.9,
      blinkPhase = 0.7,
      headTilt = 0,
      bobAmp = 2.5,
      bobSpeed = 2.0,
      bobPhase = 0,
      gazeX = 0,
      gazeY = 0,
      browL = 0,
      browR = 0,
      browTiltL = 0,
      browTiltR = 0,
      armL = {},
      armR = {},
      legs = false, // false | true (standing white) | 'seatedSuit' (navy pants + brown shoes) | 'seatedLap' 
      armLayer = "front",
    } = opts;

    const breathe = Math.sin(t * bobSpeed + bobPhase) * bobAmp;
    const headBob = Math.sin(t * bobSpeed + bobPhase - 0.5) * (bobAmp * 0.7);
    const blink = blinkAmount(t, blinkPeriod, blinkPhase);

    let legsSvg = "";
    if (legs === true) {
      legsSvg = `
        <g>
          <rect x="-54" y="206" width="40" height="128" rx="20" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
          <rect x="14" y="206" width="40" height="128" rx="20" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
          <ellipse cx="-38" cy="336" rx="29" ry="14" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
          <ellipse cx="38" cy="336" rx="29" ry="14" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
        </g>`;
    } else if (legs === "seatedSuit") {
      // Proper seated office trousers + crisp rounded brown shoes clean editorial style!
      legsSvg = `
        <g>
          <rect x="-56" y="198" width="44" height="122" rx="18" fill="#1F3B61" stroke="${INK}" stroke-width="${SW}"/>
          <rect x="12" y="198" width="44" height="122" rx="18" fill="#1F3B61" stroke="${INK}" stroke-width="${SW}"/>
          <!-- Rounded brown dress shoes resting on carpet floor -->
          <path d="M -78 326 Q -78 304, -36 304 Q -10 304, -10 326 Z" fill="#5A3926" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
          <path d="M 10 326 Q 10 304, 36 304 Q 78 304, 78 326 Z" fill="#5A3926" stroke="${INK}" stroke-width="${SW}" stroke-linejoin="round"/>
        </g>`;
    } else if (legs === "seatedLap") {
      // Seated white knees/thighs at bottom edge clean editorial style bar stools!
      legsSvg = `
        <g>
          <rect x="-74" y="204" width="148" height="44" rx="22" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
          <circle cx="80" cy="236" r="24" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
        </g>`;
    }

    const armLSvg = renderArm("L", armL, outfit);
    const armRSvg = renderArm("R", armR, outfit);

    return `
      <g transform="translate(${x.toFixed(1)}, ${(y + breathe).toFixed(1)}) scale(${scale.toFixed(3)})">
        ${legsSvg}
        ${armLayer === "backL" ? armLSvg : ""}
        ${armLayer === "backR" ? armRSvg : ""}
        ${renderTorso(outfit)}
        ${armLayer !== "backL" ? armLSvg : ""}
        ${armLayer !== "backR" ? armRSvg : ""}
        <!-- Snug collar-fitted neck  -->
        <rect x="-15" y="-18" width="30" height="26" rx="8" fill="#FFFFFF" stroke="${INK}" stroke-width="${SW}"/>
        <!-- Head group -->
        <g transform="translate(0, ${headBob.toFixed(1)}) rotate(${headTilt.toFixed(2)}, 0, -24)">
          ${renderHairBack(hair)}
          <!-- Main white circular head with subtle lower-right crescent face shading -->
          <circle cx="0" cy="-96" r="86" fill="url(#puppetHeadGrad)" stroke="${INK}" stroke-width="${SW}"/>
          <!-- Crisp lower-right crescent inner shading clean editorial style -->
          <path d="M 52 -154 A 82 82 0 0 1 -48 -24 A 94 94 0 0 0 52 -154 Z" fill="#DCE2EA" opacity="0.58"/>
          <circle cx="0" cy="-96" r="86" fill="none" stroke="${INK}" stroke-width="${SW}"/>
          ${renderHairFront(hair)}
          ${renderEyes({ eyeStyle, blink, gazeX, gazeY, browL, browR, browTiltL, browTiltR })}
          ${renderMouth(mouth, talkOpen)}
        </g>
      </g>`;
  }

  const Props = {
    sodaCup(scale = 1) {
      return `
        <g transform="scale(${scale})">
          <path d="M 4 -64 L 10 -94 L 28 -98" fill="none" stroke="#E04848" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
          <polygon points="-24,-54 24,-54 18,22 -18,22" fill="#FFFFFF" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
          <polygon points="-22,-32 22,-32 20,-4 -20,-4" fill="#E03E42" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"/>
          <rect x="-28" y="-64" width="56" height="13" rx="6" fill="#F1F5F9" stroke="${INK}" stroke-width="4.5"/>
        </g>`;
    },
    hotDogPlate(scale = 1) {
      return `
        <g transform="scale(${scale})">
          <ellipse cx="0" cy="14" rx="76" ry="22" fill="#FFFFFF" stroke="${INK}" stroke-width="5.5"/>
          <ellipse cx="0" cy="14" rx="58" ry="13" fill="#EEF2F6"/>
          <path d="M -54 2 C -54 -22, 54 -22, 54 2 C 54 18, -54 18, -54 2 Z"
                fill="#E7A95A" stroke="${INK}" stroke-width="5"/>
          <rect x="-66" y="-14" width="132" height="22" rx="11" fill="#C44D34" stroke="${INK}" stroke-width="5"/>
          <path d="M -52 4 C -36 22, 36 22, 52 4 C 34 10, -34 10, -52 4 Z"
                fill="#F0BC70" stroke="${INK}" stroke-width="4.5" stroke-linejoin="round"/>
          <path d="M -48 -4 Q -36 -12, -24 -3 T 0 -3 T 24 -3 T 48 -4"
                fill="none" stroke="#FFD43B" stroke-width="5.5" stroke-linecap="round"/>
        </g>`;
    },
    hotDogHeld(scale = 1) {
      return `
        <g transform="translate(8, -16) rotate(-14) scale(${scale})">
          <path d="M -46 4 C -46 -16, 46 -16, 46 4 C 46 18, -46 18, -46 4 Z"
                fill="#E7A95A" stroke="${INK}" stroke-width="5"/>
          <rect x="-56" y="-11" width="112" height="18" rx="9" fill="#C44D34" stroke="${INK}" stroke-width="4.5"/>
          <path d="M -40 -2 Q -28 -9, -16 -1 T 8 -1 T 38 -2"
                fill="none" stroke="#FFD43B" stroke-width="5" stroke-linecap="round"/>
        </g>`;
    },
    clipboard(circleProgress = 1) {
      const dashLen = 320;
      const offset = (1 - clamp(circleProgress, 0, 1)) * dashLen;
      return `
        <g transform="translate(0, -108)">
          <rect x="-74" y="-108" width="148" height="204" rx="14" fill="#A67647" stroke="${INK}" stroke-width="6"/>
          <rect x="-32" y="-120" width="64" height="28" rx="8" fill="#B8C2CC" stroke="${INK}" stroke-width="5.5"/>
          <rect x="-58" y="-86" width="116" height="166" rx="6" fill="#FFFFFF" stroke="${INK}" stroke-width="4.5"/>
          <text x="0" y="-56" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="18" fill="${INK}">FOOD</text>
          <text x="0" y="-36" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="18" fill="${INK}">COURT</text>
          <line x1="-42" y1="-22" x2="42" y2="-22" stroke="${INK}" stroke-width="3.5" stroke-linecap="round"/>
          <path d="M -46 -2 L -39 6 L -26 -8" fill="none" stroke="#27A563" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
          <line x1="-18" y1="0" x2="42" y2="0" stroke="#CBD5E1" stroke-width="6" stroke-linecap="round"/>
          <line x1="-42" y1="22" x2="36" y2="22" stroke="#CBD5E1" stroke-width="6" stroke-linecap="round"/>
          <rect x="-46" y="40" width="92" height="24" rx="5" fill="#FFF3BF"/>
          <text x="0" y="57" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="14" fill="${INK}">$1.50 FIXED</text>
          ${circleProgress > 0.01 ? `
          <ellipse cx="0" cy="52" rx="52" ry="19" fill="none" stroke="#E03E42" stroke-width="5.2"
                   stroke-linecap="round" stroke-dasharray="${dashLen}" stroke-dashoffset="${offset.toFixed(1)}"/>` : ""}
        </g>`;
    },
    annualReportBook() {
      return `
        <g transform="translate(0, -96)">
          <rect x="-64" y="-84" width="136" height="168" rx="8" fill="#173D73" stroke="${INK}" stroke-width="5.5"/>
          <rect x="58" y="-76" width="10" height="152" rx="2" fill="#F8FAFC" stroke="${INK}" stroke-width="3"/>
          <rect x="-68" y="-88" width="128" height="168" rx="8" fill="#235AA6" stroke="${INK}" stroke-width="5.5"/>
          <line x1="-50" y1="-84" x2="-50" y2="76" stroke="#173D73" stroke-width="4"/>
          <text x="4" y="-30" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="19" fill="#FFFFFF">ANNUAL</text>
          <text x="4" y="-6" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="19" fill="#FFFFFF">REPORT</text>
          <rect x="-32" y="10" width="72" height="26" rx="6" fill="#FFD43B" stroke="${INK}" stroke-width="3.5"/>
          <text x="4" y="29" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="16" fill="${INK}">FY 2025</text>
        </g>`;
    },
    membershipCard(scale = 1) {
      return `
        <g transform="translate(0, -76) scale(${scale})">
          <rect x="-86" y="-56" width="172" height="112" rx="14" fill="#FFFFFF" stroke="${INK}" stroke-width="5.5"/>
          <rect x="-83" y="-53" width="166" height="24" rx="10" fill="#D9383A"/>
          <rect x="-83" y="-35" width="166" height="10" fill="#1F5CA9"/>
          <text x="-66" y="-36" font-family="Montserrat" font-weight="900" font-size="14" fill="#FFFFFF">MEMBER CARD</text>
          <rect x="-70" y="-12" width="44" height="48" rx="6" fill="#E8EFF7" stroke="${INK}" stroke-width="3.5"/>
          <circle cx="-48" cy="4" r="10" fill="#FFFFFF" stroke="${INK}" stroke-width="3"/>
          <path d="M -62 32 C -62 18, -34 18, -34 32" fill="#2E86AB" stroke="${INK}" stroke-width="3"/>
          <rect x="-12" y="-12" width="84" height="48" rx="10" fill="#FFD43B" stroke="${INK}" stroke-width="4"/>
          <text x="30" y="21" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="${INK}">$65</text>
        </g>`;
    },
  };

  window.PuppetRig = {
    renderPuppet,
    Props,
    blinkAmount,
  };
})();
