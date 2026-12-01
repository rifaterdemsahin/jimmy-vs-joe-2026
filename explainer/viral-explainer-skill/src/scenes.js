// All 7 Deterministic 30.00fps Scenes — Costco FY2025 Proof Film 
// Driven purely by window.renderFrame(t) where t is seconds in [0, 56.00]
(function () {
  const INK = "#1B1E23";
  const YELLOW = "#FFD43B";
  const RED = "#E04848";
  const GREEN = "#27A563";
  const ORANGE = "#E67E22";
  const TEAL = "#2A92A8";

  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
  const lerp = (a, b, u) => a + (b - a) * u;
  const invLerp = (a, b, v) => clamp((v - a) / (b - a || 1e-6), 0, 1);
  const easeOutCubic = (x) => 1 - Math.pow(1 - clamp(x, 0, 1), 3);
  const easeInOutCubic = (x) => {
    const t = clamp(x, 0, 1);
    return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  };
  const easeOutBack = (x) => {
    const t = clamp(x, 0, 1);
    const c1 = 1.70158;
    const c3 = c1 + 1;
    return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
  };
  const easeOutBounceSoft = (x) => {
    const t = clamp(x, 0, 1);
    if (t < 0.65) {
      const p = t / 0.65;
      return p * p;
    }
    const p = (t - 0.65) / 0.35;
    return 1 - Math.sin(p * Math.PI) * 0.14;
  };

  function getVoiceEnergy(t) {
    const env = window.VO_ENVELOPE;
    if (!env || !env.rms || !env.rms.length) return 0;
    const f = Math.floor(t * (env.fps || 30));
    let sum = 0;
    let cnt = 0;
    for (let k = -1; k <= 1; k++) {
      const idx = clamp(f + k, 0, env.rms.length - 1);
      sum += env.rms[idx];
      cnt++;
    }
    return sum / cnt;
  }

  function renderSourcePill(text) {
    const w = Math.max(360, text.length * 13.8 + 46);
    return `
      <g transform="translate(42, 994)">
        <rect x="0" y="0" width="${w.toFixed(0)}" height="48" rx="11" fill="#3A3D40" opacity="0.96"/>
        <text x="22" y="31" font-family="Inter, sans-serif" font-weight="700" font-size="22" fill="#FFFFFF" letter-spacing="0.2">${text}</text>
      </g>`;
  }

  function renderCalloutPill(opts) {
    const {
      x, y, w, h, lines, fill = YELLOW, textColor = INK,
      fontSize = 30, scale = 1, opacity = 1, rotate = 0, pointerDown = false
    } = opts;
    if (opacity <= 0.01 || scale <= 0.01) return "";
    const lineH = fontSize * 1.18;
    const totalH = lines.length * lineH;
    const startY = -totalH / 2 + fontSize * 0.85;
    const textHtml = lines
      .map(
        (ln, i) =>
          `<text x="0" y="${(startY + i * lineH).toFixed(1)}" text-anchor="middle"
                 font-family="Montserrat" font-weight="900" font-size="${fontSize}" fill="${textColor}">${ln}</text>`
      )
      .join("");
    const ptr = pointerDown
      ? `<polygon points="-16,${h / 2 - 2} 16,${h / 2 - 2} 0,${h / 2 + 20}" fill="${fill}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
         <line x1="-13" y1="${h / 2 - 2}" x2="13" y2="${h / 2 - 2}" stroke="${fill}" stroke-width="6.5"/>`
      : "";

    return `
      <g transform="translate(${x}, ${y}) rotate(${rotate}) scale(${scale.toFixed(3)})" opacity="${opacity.toFixed(3)}">
        <rect x="${-w / 2 + 4}" y="${-h / 2 + 6}" width="${w}" height="${h}" rx="15" fill="rgba(0,0,0,0.16)"/>
        <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="15" fill="${fill}" stroke="${INK}" stroke-width="5"/>
        ${ptr}
        ${textHtml}
      </g>`;
  }

  // =========================================================================
  // SCENE 1 (0.00s - 10.45s): COSTCO FOOD COURT HOOK
  // =========================================================================
  function renderScene1(t) {
    const { renderPuppet, Props } = window.PuppetRig;
    const lt = clamp(t, 0, 10.45);
    const vo = getVoiceEnergy(t);

    // Smooth continuous camera push-in (1.00 -> 1.12) keeping all props inside generous safe margins
    const camP = easeInOutCubic(invLerp(0.0, 10.45, lt));
    const bgScale = lerp(1.0, 1.085, camP);
    const bgTx = lerp(0, 14, camP);
    const bgTy = lerp(0, -10, camP);

    const fgScale = lerp(1.0, 1.12, camP);
    const fgTx = lerp(0, 22, camP);
    const fgTy = lerp(0, -18, camP);

    // Cashier arm slides hot dog tray + soda cup across counter (1.45s -> 3.15s)
    const slideP = easeInOutCubic(invLerp(1.45, 3.15, lt));
    const slideBackP = easeInOutCubic(invLerp(3.30, 4.40, lt));
    const trayX = lerp(1345, 1070, slideP);
    const cupX = lerp(1450, 1188, slideP);

    // Cashier right arm waves cleanly UPWARD inside x < 1560 (ZERO clipping with $1.50 COMBO sign!)
    const cashierArmLUpper = lerp(34, 72, slideP) - slideBackP * 44 + Math.sin(lt * 3.0) * 4;
    const cashierArmLElbow = lerp(-20, -32, slideP) + slideBackP * 24;
    const waveP = easeOutCubic(invLerp(6.2, 7.5, lt));
    const cashierArmRUpper = lerp(-14, -52, waveP) + Math.sin(lt * 2.4) * 3;
    const cashierArmRElbow = lerp(10, -82, waveP) + (lt > 6.8 ? Math.sin(lt * 5.2) * 9 : 0);

    // Coral customer (x=618): bends right arm UPWARD cleanly in open space well BEFORE counter (x=840)!
    const raiseCupP = easeInOutCubic(invLerp(3.15, 4.15, lt)) - easeInOutCubic(invLerp(6.8, 7.8, lt)) * 0.15;
    const custRArmRUpper = lerp(-10, -48, raiseCupP) + Math.sin(lt * 3.2) * 3;
    const custRArmRElbow = lerp(8, -104, raiseCupP);

    // Purple customer (x=402): bends left forearm UPWARD cleanly beside head (hotdog stays at x >= 155px!)
    const raiseDogP = easeInOutCubic(invLerp(4.80, 5.80, lt));
    const custLArmLUpper = lerp(10, 54, raiseDogP) + Math.sin(lt * 2.9 + 1) * 3;
    const custLArmLElbow = lerp(-8, 96, raiseDogP);

    // Massive stroked Hook Title pops in at 0.38s 
    const titleP = invLerp(0.38, 0.72, lt);
    const titleScale = titleP > 0 ? easeOutBack(titleP) : 0;
    const titleOp = clamp(titleP * 2.2, 0, 1);

    // Counter $1.50 sign pops on "one dollar fifty" (3.35s)
    const priceP = easeOutBack(invLerp(3.35, 3.72, lt));

    // "245M+ COMBOS / YEAR" pill pops cleanly on "245 million combos a year" (7.90s)
    const comboP = invLerp(7.88, 8.26, lt);
    const comboScale = comboP > 0 ? easeOutBack(comboP) : 0;
    const comboOp = clamp(comboP * 2.5, 0, 1);

    return `
      <!-- Background layer -->
      <g transform="translate(${(960 + bgTx).toFixed(1)}, ${(540 + bgTy).toFixed(1)}) scale(${bgScale.toFixed(4)}) translate(-960, -540)">
        <image href="../example/bg/bg_foodcourt.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
        <rect x="0" y="0" width="1920" height="1080" fill="url(#warmOverlay)" opacity="0.16"/>
      </g>

      <!-- Foreground character & counter world -->
      <g transform="translate(${(960 + fgTx).toFixed(1)}, ${(540 + fgTy).toFixed(1)}) scale(${fgScale.toFixed(4)}) translate(-960, -540)">
        <!-- Cashier behind counter -->
        ${renderPuppet({
          x: 1368,
          y: 598,
          scale: 1.02,
          hair: "darkBun",
          outfit: "redApron",
          mouth: lt < 7.0 ? "happyOpen" : "talking",
          talkOpen: vo * 0.75,
          t: lt,
          blinkPeriod: 2.75,
          blinkPhase: 0.9,
          headTilt: Math.sin(lt * 1.7) * 3.2,
          gazeX: lerp(-4, -9, slideP),
          browL: -3,
          browR: -3,
          armL: { upper: cashierArmLUpper, elbow: cashierArmLElbow },
          armR: { upper: cashierArmRUpper, elbow: cashierArmRElbow },
        })}

        <!-- SVG FOREGROUND FOOD-COURT COUNTER (drawn ON TOP of cashier torso!) -->
        <g>
          <ellipse cx="1355" cy="1068" rx="510" ry="22" fill="rgba(0,0,0,0.18)"/>
          <rect x="854" y="726" width="996" height="360" fill="#8C5E3C" stroke="${INK}" stroke-width="6.5"/>
          <rect x="892" y="766" width="204" height="240" rx="6" fill="#7D5233" stroke="#664026" stroke-width="4"/>
          <rect x="1126" y="766" width="204" height="240" rx="6" fill="#7D5233" stroke="#664026" stroke-width="4"/>
          <rect x="1360" y="766" width="204" height="240" rx="6" fill="#7D5233" stroke="#664026" stroke-width="4"/>
          <rect x="1594" y="766" width="204" height="240" rx="6" fill="#7D5233" stroke="#664026" stroke-width="4"/>
          <path d="M 836 726 L 860 686 L 1834 686 L 1858 726 Z" fill="#633F26" stroke="${INK}" stroke-width="6.5" stroke-linejoin="round"/>
          <rect x="836" y="720" width="1022" height="24" rx="5" fill="#4E311D" stroke="${INK}" stroke-width="6.5"/>
          <!-- Brass footrail -->
          <line x1="870" y1="1040" x2="1820" y2="1040" stroke="${INK}" stroke-width="18" stroke-linecap="round"/>
          <line x1="870" y1="1040" x2="1820" y2="1040" stroke="#D9AE38" stroke-width="9" stroke-linecap="round"/>
          <line x1="1120" y1="1040" x2="1120" y2="1080" stroke="${INK}" stroke-width="14"/>
          <line x1="1120" y1="1040" x2="1120" y2="1080" stroke="#D9AE38" stroke-width="6"/>
          <line x1="1555" y1="1040" x2="1555" y2="1080" stroke="${INK}" stroke-width="14"/>
          <line x1="1555" y1="1040" x2="1555" y2="1080" stroke="#D9AE38" stroke-width="6"/>

          <!-- Countertop props: sliding hot dog plate + red Costco soda cup -->
          <g transform="translate(${trayX.toFixed(1)}, 684)">
            ${Props.hotDogPlate(1.04)}
          </g>
          <g transform="translate(${cupX.toFixed(1)}, 672)">
            ${Props.sodaCup(1.04)}
          </g>

          <!-- Countertop $1.50 menu standee (shifted right to x=1716, completely clear of cashier arm!) -->
          <g transform="translate(1716, 686) scale(${(0.85 + 0.15 * priceP).toFixed(3)})">
            <rect x="-80" y="-114" width="160" height="102" rx="12" fill="#FFFFFF" stroke="${INK}" stroke-width="5.5"/>
            <rect x="-72" y="-106" width="144" height="33" rx="6" fill="#E03E42"/>
            <text x="0" y="-83" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="18" fill="#FFFFFF">COMBO</text>
            <text x="0" y="-28" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="42" fill="${INK}">$1.50</text>
            <rect x="-12" y="-12" width="24" height="18" fill="#64748B" stroke="${INK}" stroke-width="4.5"/>
            <ellipse cx="0" cy="6" rx="44" ry="8" fill="#475569" stroke="${INK}" stroke-width="4.5"/>
          </g>
        </g>

        <!-- Customer 1 (Left foreground — Blonde ponytail, purple tee, seated lap, safe x>=135px!) -->
        ${renderPuppet({
          x: 382,
          y: 802,
          scale: 1.03,
          hair: "blondePonytail",
          outfit: "purpleTee",
          mouth: lt > 4.9 ? "happyOpen" : "smile",
          legs: "seatedLap",
          t: lt,
          blinkPeriod: 3.15,
          blinkPhase: 1.6,
          headTilt: Math.sin(lt * 1.9 + 0.5) * 3.8,
          gazeX: 7,
          gazeY: -2,
          armL: {
            upper: custLArmLUpper,
            elbow: custLArmLElbow,
            wristBand: "#27A563",
            propSvg: raiseDogP > 0.15 ? Props.hotDogHeld(0.92) : "",
          },
          armR: { upper: -10, elbow: 8 },
        })}

        <!-- Customer 2 (Mid-left foreground — Brown hair, coral tee, cup raised cleanly BEFORE counter!) -->
        ${renderPuppet({
          x: 618,
          y: 806,
          scale: 1.03,
          hair: "brownShort",
          outfit: "coralTee",
          mouth: lt > 2.2 ? "happyOpen" : "smile",
          legs: "seatedLap",
          t: lt,
          blinkPeriod: 2.65,
          blinkPhase: 0.3,
          headTilt: Math.sin(lt * 2.1 + 2.1) * 4.2,
          gazeX: 6,
          gazeY: -3,
          browL: raiseCupP > 0.3 ? -5 : 0,
          browR: raiseCupP > 0.3 ? -5 : 0,
          armL: { upper: 10, elbow: -8 },
          armR: {
            upper: custRArmRUpper,
            elbow: custRArmRElbow,
            wristBand: "#27A563",
            propSvg: raiseCupP > 0.12 ? Props.sodaCup(0.88) : "",
          },
        })}

        <!-- Floating 245M+ COMBOS / YEAR pill (pops cleanly on spoken cue!) -->
        ${renderCalloutPill({
          x: 1015,
          y: 452,
          w: 404,
          h: 84,
          lines: ["245M+ COMBOS / YEAR"],
          fill: YELLOW,
          fontSize: 29,
          scale: comboScale,
          opacity: comboOp,
        })}
      </g>

      <!-- Massive Stroked Hook Title Overlay  -->
      <g transform="translate(960, 146) scale(${titleScale.toFixed(3)})" opacity="${titleOp.toFixed(3)}" filter="url(#titleDropShadow)">
        <text x="0" y="0" text-anchor="middle"
              font-family="Montserrat" font-weight="900" font-size="108"
              fill="#FFFFFF" stroke="${INK}" stroke-width="26" stroke-linejoin="round" paint-order="stroke fill"
              letter-spacing="1.4">THE $1.50 HOT DOG:</text>
        <text x="0" y="106" text-anchor="middle"
              font-family="Montserrat" font-weight="900" font-size="102"
              fill="#FFFFFF" stroke="${INK}" stroke-width="26" stroke-linejoin="round" paint-order="stroke fill"
              letter-spacing="1.2">UNCHANGED SINCE 1985</text>
      </g>
    `;
  }

  // =========================================================================
  // SCENE 2 (10.45s - 19.60s): CORPORATE OFFICE EXECUTIVE + ROLLING CHAIR
  // Pixel-clean editorial style (black rolling leather chair + brown shoes + centered top yellow banner!)
  // =========================================================================
  function renderScene2(t) {
    const { renderPuppet, Props } = window.PuppetRig;
    const lt = clamp(t - 10.45, 0, 9.15);
    const vo = getVoiceEnergy(t);

    // Smooth camera push-in (1.00 -> 1.22)
    const camP = easeInOutCubic(invLerp(0.0, 9.15, lt));
    const bgScale = lerp(1.0, 1.16, camP);
    const fgScale = lerp(1.0, 1.22, camP);
    const fgTy = lerp(0, 18, camP);

    // Left arm raises clipboard with FOOD COURT / $1.50 FIXED
    const clipLift = easeOutCubic(invLerp(0.35, 1.25, lt));
    const clipDrop = easeInOutCubic(invLerp(4.10, 5.10, lt)) * 0.20;
    const clipAmt = clipLift - clipDrop;
    const redCircleP = easeInOutCubic(invLerp(1.65, 2.75, lt));

    // Right arm lifts blue ANNUAL REPORT book on "Open Costco's 2025 SEC filing" (lt=3.75s)
    const bookLift = easeOutCubic(invLerp(3.75, 4.75, lt));

    const armLUpper = lerp(18, 118, clipAmt) + Math.sin(lt * 2.2) * 3;
    const armLElbow = lerp(-12, 32, clipAmt);
    const armRUpper = lerp(-8, -104, bookLift) + Math.sin(lt * 2.5 + 1) * 3;
    const armRElbow = lerp(46, -28, bookLift);

    const browRaise = easeOutCubic(invLerp(3.8, 4.4, lt));
    const browL = -4 - browRaise * 5;
    const browR = -12 - browRaise * 6;

    // Single non-spoiling on-cue top yellow banner 
    const banner1P = invLerp(4.05, 4.45, lt); // "Costco's 2025 SEC filing" (t=14.50s)
    const switchP = invLerp(7.05, 7.35, lt);  // "the real model jumps off the page" (t=17.50s)
    const bannerText = switchP > 0.5 ? "THE REAL BUSINESS MODEL" : "COSTCO FY2025 SEC FILING";
    const bannerBounce = switchP > 0 && switchP < 1 ? 1 + Math.sin(switchP * Math.PI) * 0.08 : 1;

    return `
      <!-- Office background with parallax -->
      <g transform="translate(960, 540) scale(${bgScale.toFixed(4)}) translate(-960, -540)">
        <image href="../example/bg/bg_office.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
      </g>

      <!-- Foreground office chair, executive & wooden conference desk -->
      <g transform="translate(960, ${(540 + fgTy).toFixed(1)}) scale(${fgScale.toFixed(4)}) translate(-960, -540)">
        <!-- BLACK ROLLING EXECUTIVE OFFICE CHAIR  -->
        <g transform="translate(960, 594)">
          <!-- Chair floor wheel casters & 5-star base beneath desk -->
          <rect x="-12" y="210" width="24" height="128" fill="#475569" stroke="${INK}" stroke-width="5"/>
          <path d="M -12 318 L -116 350 L -110 364 L 0 336 L 110 364 L 116 350 L 12 318 Z"
                fill="#334155" stroke="${INK}" stroke-width="5.5" stroke-linejoin="round"/>
          <!-- Small dark rolling caster wheels -->
          <circle cx="-112" cy="364" r="14" fill="#1E293B" stroke="${INK}" stroke-width="5"/>
          <circle cx="0" cy="354" r="14" fill="#1E293B" stroke="${INK}" stroke-width="5"/>
          <circle cx="112" cy="364" r="14" fill="#1E293B" stroke="${INK}" stroke-width="5"/>
          <!-- Tall padded black leather executive chair backrest rising behind executive head/shoulders -->
          <rect x="-152" y="-242" width="304" height="398" rx="48" fill="#2A2F38" stroke="${INK}" stroke-width="6.5"/>
          <!-- Inner cushioned backrest stitching detail -->
          <rect x="-122" y="-212" width="244" height="330" rx="34" fill="#353B46" stroke="#1E222A" stroke-width="4"/>
          <line x1="-112" y1="-58" x2="112" y2="-58" stroke="#22262E" stroke-width="4" opacity="0.7"/>
        </g>

        <!-- Executive puppet seated in rolling chair with brown shoes on carpet floor! -->
        ${renderPuppet({
          x: 960,
          y: 594,
          scale: 1.10,
          hair: "greyExec",
          outfit: "navySuit",
          eyeStyle: "skeptical",
          mouth: "talking",
          talkOpen: vo * 0.92,
          legs: "seatedSuit",
          t: lt,
          blinkPeriod: 3.1,
          blinkPhase: 1.4,
          headTilt: Math.sin(lt * 1.8) * 3.5 + lerp(-2.5, 2.5, bookLift),
          gazeX: lerp(-5, 6, bookLift),
          browL,
          browR,
          browTiltL: -8,
          browTiltR: 12,
          armL: {
            upper: armLUpper,
            elbow: armLElbow,
            propSvg: Props.clipboard(redCircleP),
          },
          armR: {
            upper: armRUpper,
            elbow: armRElbow,
            propSvg: bookLift > 0.08 ? Props.annualReportBook() : "",
          },
        })}

        <!-- SVG FOREGROUND EXECUTIVE CONFERENCE DESK (clean walnut wood, zero redundant nameplate!) -->
        <g>
          <ellipse cx="960" cy="988" rx="540" ry="24" fill="rgba(0,0,0,0.20)"/>
          <rect x="520" y="810" width="58" height="176" fill="#72482B" stroke="${INK}" stroke-width="6.5"/>
          <rect x="492" y="964" width="114" height="24" rx="6" fill="#5B3820" stroke="${INK}" stroke-width="6.5"/>
          <rect x="1342" y="810" width="58" height="176" fill="#72482B" stroke="${INK}" stroke-width="6.5"/>
          <rect x="1314" y="964" width="114" height="24" rx="6" fill="#5B3820" stroke="${INK}" stroke-width="6.5"/>
          <rect x="435" y="754" width="1050" height="70" rx="4" fill="#9E6D44" stroke="${INK}" stroke-width="6.5"/>
          <path d="M 410 754 L 444 714 L 1476 714 L 1510 754 Z" fill="#825433" stroke="${INK}" stroke-width="6.5" stroke-linejoin="round"/>

          <!-- Neat green cash stack sitting on left edge of desk  -->
          <g transform="translate(565, 694)">
            ${[0, 1, 2, 3].map((i) => `
              <rect x="-72" y="${-i * 15}" width="144" height="16" rx="3" fill="#559E63" stroke="${INK}" stroke-width="4.2"/>
              <rect x="-15" y="${-i * 15}" width="30" height="16" fill="#F8FAFC" stroke="${INK}" stroke-width="3.8"/>
            `).join("")}
          </g>
        </g>

        <!-- Single Centered Bold Yellow Banner clean editorial style (zero early $269.9B spoiler!) -->
        ${renderCalloutPill({
          x: 960,
          y: 196,
          w: 610,
          h: 88,
          lines: [bannerText],
          fill: YELLOW,
          fontSize: 34,
          scale: (banner1P > 0 ? easeOutBack(banner1P) : 0) * bannerBounce,
          opacity: clamp(banner1P * 2.5, 0, 1),
        })}
      </g>

      ${renderSourcePill("SOURCE: Costco FY2025 Form 10-K")}
    `;
  }

  // =========================================================================
  // SCENE 3 (19.60s - 26.35s): TILTED 2025 ANNUAL REPORT + EARLY & HERO HIGHLIGHT SWEEPS
  // =========================================================================
  function renderScene3(t) {
    const lt = clamp(t - 19.60, 0, 6.75);

    const slideUpP = easeOutCubic(invLerp(0.0, 0.72, lt));
    const docY = lerp(740, 0, slideUpP);
    const camZoom = lerp(1.0, 1.055, easeInOutCubic(invLerp(0.3, 6.75, lt)));
    const docTilt = lerp(-2.7, -1.8, easeInOutCubic(invLerp(0.0, 6.75, lt)));

    // Line 1 EARLY HIGHLIGHT SWEEP right on "269.9 billion dollars in net sales" (t=20.10..21.85s -> lt=0.50..2.25s!)
    // Eliminates the 3.8s static opening hold before 24.0s!
    const salesHlP = easeInOutCubic(invLerp(0.50, 2.05, lt));
    const salesLineP = easeOutCubic(invLerp(1.35, 2.55, lt));

    // Main HERO #FFD43B highlighter sweep on "5.3 billion in membership fees alone" (lt=4.10..5.45s!)
    const mainHlP = easeInOutCubic(invLerp(4.10, 5.45, lt));

    // Tilted bottom stamp badge pops at lt=5.55s
    const stampP = invLerp(5.55, 5.95, lt);
    const stampScale = stampP > 0 ? easeOutBack(stampP) : 0;

    return `
      <rect x="0" y="0" width="1920" height="1080" fill="url(#creamVignette)"/>

      <g transform="translate(960, ${(570 + docY).toFixed(1)}) scale(${camZoom.toFixed(4)}) rotate(${docTilt.toFixed(2)})">
        <rect x="-486" y="-500" width="994" height="1140" rx="14" fill="rgba(27,30,35,0.10)"/>
        <rect x="-496" y="-512" width="992" height="1140" rx="12" fill="#FFFFFF" stroke="${INK}" stroke-width="5.5"/>

        <text x="-418" y="-386" font-family="Montserrat" font-weight="900" font-size="52" fill="${INK}" letter-spacing="0.5">COSTCO ANNUAL REPORT,</text>
        <text x="-418" y="-324" font-family="Montserrat" font-weight="900" font-size="52" fill="${INK}">2025</text>
        <rect x="-418" y="-294" width="235" height="10" rx="5" fill="${INK}"/>

        <rect x="-418" y="-238" width="760" height="22" rx="11" fill="#DDD8CB"/>
        <rect x="-418" y="-188" width="620" height="22" rx="11" fill="#DDD8CB"/>

        <!-- Row 1: Total Net Sales ($269.9B) — active soft-gold highlight sweep at 20.1s! -->
        <g transform="translate(-418, -118)">
          <rect x="-14" y="-38" width="${(830 * salesHlP).toFixed(1)}" height="58" rx="6" fill="#FCE8A6"/>
          <rect x="336" y="13" width="${(320 * salesLineP).toFixed(1)}" height="6" rx="3" fill="${INK}" opacity="0.85"/>
          <text x="0" y="2" font-family="Montserrat" font-weight="900" font-size="34" fill="${INK}">TOTAL NET SALES: $269.9 BILLION</text>
        </g>

        <!-- Row 2: HERO HIGHLIGHTED LINE — Vivid #FFD43B highlighter sweep at 23.7s! -->
        <g transform="translate(-418, -16)">
          <rect x="-14" y="-44" width="${(846 * mainHlP).toFixed(1)}" height="112" rx="6" fill="${YELLOW}"/>
          <text x="0" y="2" font-family="Montserrat" font-weight="900" font-size="35" fill="${INK}">MEMBERSHIP FEES: $5.3 BILLION</text>
          <text x="0" y="48" font-family="Montserrat" font-weight="900" font-size="31" fill="${INK}">COLLECTED UPFRONT EVERY YEAR</text>
        </g>

        <rect x="-418" y="136" width="580" height="22" rx="11" fill="#DDD8CB"/>
        <rect x="-418" y="188" width="710" height="22" rx="11" fill="#DDD8CB"/>
        <rect x="-418" y="240" width="510" height="22" rx="11" fill="#DDD8CB"/>

        ${renderCalloutPill({
          x: 120,
          y: 306,
          w: 520,
          h: 78,
          lines: ["HIGH-MARGIN FEE ENGINE"],
          fill: YELLOW,
          fontSize: 28,
          rotate: 2.2,
          scale: stampScale,
          opacity: clamp(stampP * 2.5, 0, 1),
        })}
      </g>

      ${renderSourcePill("SOURCE: Costco FY2025 Form 10-K")}
    `;
  }

  // =========================================================================
  // SCENE 4 (26.35s - 36.55s): CASH-STACK PROFIT SPLIT (EXACT ADDITIVE LOGIC + CHUNKY TYPOGRAPHY!)
  // =========================================================================
  function renderMiniIcon(kind, cx, cy) {
    const r = 38;
    let glyph = "";
    if (kind === "card") {
      glyph = `
        <rect x="${cx - 21}" y="${cy - 14}" width="42" height="28" rx="4" fill="#FFFFFF" stroke="${INK}" stroke-width="3.2"/>
        <rect x="${cx - 21}" y="${cy - 9}" width="42" height="8" fill="${GREEN}"/>
        <line x1="${cx - 13}" y1="${cy + 7}" x2="${cx + 9}" y2="${cy + 7}" stroke="${INK}" stroke-width="3.2" stroke-linecap="round"/>`;
    } else if (kind === "person") {
      glyph = `
        <circle cx="${cx}" cy="${cy - 9}" r="9" fill="#FFFFFF" stroke="${INK}" stroke-width="3.2"/>
        <path d="M ${cx - 15} ${cy + 18} C ${cx - 15} ${cy + 2}, ${cx + 15} ${cy + 2}, ${cx + 15} ${cy + 18} Z" fill="${GREEN}" stroke="${INK}" stroke-width="3.2"/>`;
    } else if (kind === "cart") {
      glyph = `
        <path d="M ${cx - 20} ${cy - 13} L ${cx - 12} ${cy - 13} L ${cx - 6} ${cy + 8} L ${cx + 15} ${cy + 8} L ${cx + 20} ${cy - 7} L ${cx - 9} ${cy - 7}"
              fill="none" stroke="${INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="${cx - 4}" cy="${cy + 17}" r="4" fill="${ORANGE}" stroke="${INK}" stroke-width="2.8"/>
        <circle cx="${cx + 13}" cy="${cy + 17}" r="4" fill="${ORANGE}" stroke="${INK}" stroke-width="2.8"/>`;
    } else if (kind === "box") {
      glyph = `
        <rect x="${cx - 17}" y="${cy - 14}" width="34" height="28" rx="3" fill="#E6A962" stroke="${INK}" stroke-width="3.2"/>
        <line x1="${cx - 17}" y1="${cy - 3}" x2="${cx + 17}" y2="${cy - 3}" stroke="${INK}" stroke-width="2.8"/>
        <line x1="${cx}" y1="${cy - 14}" x2="${cx}" y2="${cy - 3}" stroke="${INK}" stroke-width="2.8"/>`;
    } else if (kind === "renew") {
      glyph = `
        <path d="M ${cx - 14} ${cy - 2} A 14 14 0 1 1 ${cx + 9} ${cy + 11}" fill="none" stroke="${TEAL}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="${cx - 21},${cy - 4} ${cx - 13},${cy - 13} ${cx - 7},${cy - 1}" fill="${TEAL}"/>
        <path d="M ${cx - 7} ${cy + 1} L ${cx - 1} ${cy + 7} L ${cx + 10} ${cy - 7}" fill="none" stroke="${INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>`;
    }
    return `
      <g>
        <circle cx="${cx}" cy="${cy}" r="${r}" fill="#F8F6F0" stroke="${INK}" stroke-width="3.8"/>
        ${glyph}
      </g>`;
  }

  function renderScene4(t) {
    const lt = clamp(t - 26.35, 0, 10.20);
    const camZoom = lerp(1.0, 1.03, easeInOutCubic(invLerp(0, 10.20, lt)));

    const numBills = 8;
    const billsMarkup = Array.from({ length: numBills }, (_, i) => {
      const p = easeOutBack(invLerp(i * 0.075, i * 0.075 + 0.24, lt));
      const y = 785 - i * 24 - (1 - p) * 40;
      const op = clamp(invLerp(i * 0.075, i * 0.075 + 0.12, lt), 0, 1);
      return `
        <g opacity="${op.toFixed(3)}">
          <rect x="442" y="${y.toFixed(1)}" width="296" height="25" rx="4" fill="#58A266" stroke="${INK}" stroke-width="4.5"/>
          <rect x="570" y="${y.toFixed(1)}" width="40" height="25" fill="#F8FAFC" stroke="${INK}" stroke-width="4"/>
        </g>`;
    }).join("");

    const iconP = easeOutBack(invLerp(0.08, 0.45, lt));
    const topBadgeP = invLerp(0.95, 1.38, lt);
    const botBadgeP = invLerp(0.45, 0.85, lt);
    const haloScale = 1 + Math.sin(lt * 2.8) * 0.035;

    // 2 TRUE ADDITIVE PROFIT BRANCHES ($5.3B + $2.8B = $8.1B) on solid chunky black arrows
    // + 1 DOTTED SECONDARY DRIVER BRANCH (92.3% US & CANADA RENEWAL) clean editorial style hierarchy!
    // ZERO off-script $1.50 hot dog bar!
    const rows = [
      {
        y: 264,
        start: 1.95,
        pulseAt: 6.75, // pulses right on "while memberships drove the rest"!
        chip: "$5.3B",
        chipColor: GREEN,
        label: "MEMBERSHIP FEES",
        labelSize: 40,
        dotted: false,
        icons: ["card", "person"],
        path: "M 740 644 C 858 644, 820 264, 938 264",
      },
      {
        y: 496,
        start: 3.75, // exact cue: "All merchandise combined made 2.8 billion"
        chip: "$2.8B",
        chipColor: ORANGE,
        label: "ALL MERCHANDISE",
        labelSize: 40,
        dotted: false,
        icons: ["cart", "box"],
        path: "M 740 676 C 856 676, 832 496, 938 496",
      },
      {
        y: 742,
        start: 8.10, // exact cue: "with 92.3 percent renewal"
        chip: "92.3%",
        chipColor: TEAL,
        label: "US & CANADA RENEWAL",
        labelSize: 29,
        dotted: true,
        icons: ["renew", "person"],
        path: "M 740 714 C 846 714, 838 742, 938 742",
      },
    ];

    const arrowsAndRows = rows
      .map((row) => {
        const arrowP = easeInOutCubic(invLerp(row.start - 0.18, row.start + 0.34, lt));
        const cardP = invLerp(row.start + 0.05, row.start + 0.44, lt);
        const cardScale = cardP > 0 ? easeOutBack(cardP) : 0;
        const cardOp = clamp(cardP * 2.5, 0, 1);
        const slideX = (1 - easeOutCubic(cardP)) * 42;

        let pulseBoost = 0;
        if (row.pulseAt && lt > row.pulseAt) {
          const pu = invLerp(row.pulseAt, row.pulseAt + 0.75, lt);
          pulseBoost = Math.sin(pu * Math.PI) * 0.048;
        }

        const dashLen = 680;
        const dashOff = (1 - arrowP) * dashLen;
        const tipOp = arrowP > 0.82 ? invLerp(0.82, 1.0, arrowP) : 0;
        const arrowColor = row.dotted ? "#64748B" : INK;

        const iconSvg = row.icons
          .map((ic, idx) => renderMiniIcon(ic, 1786 - idx * 88, row.y))
          .join("");

        return `
          <!-- Curved bezier connector arrow (SOLID for additive profit split, DOTTED for retention driver!) -->
          ${arrowP > 0.01 ? (row.dotted ? `
          <path d="${row.path}" fill="none" stroke="${arrowColor}" stroke-width="6.5" stroke-linecap="round"
                stroke-dasharray="2 16" opacity="${arrowP.toFixed(3)}"/>
          <path d="M 918 ${row.y - 14} L 940 ${row.y} L 918 ${row.y + 14}"
                fill="none" stroke="${arrowColor}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"
                opacity="${tipOp.toFixed(3)}"/>` : `
          <path d="${row.path}" fill="none" stroke="${arrowColor}" stroke-width="6.5" stroke-linecap="round"
                stroke-dasharray="${dashLen}" stroke-dashoffset="${dashOff.toFixed(1)}"/>
          <path d="M 918 ${row.y - 14} L 940 ${row.y} L 918 ${row.y + 14}"
                fill="none" stroke="${arrowColor}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"
                opacity="${tipOp.toFixed(3)}"/>`) : ""}

          <!-- Ultra-chunky white horizontal pill card clean editorial style typography weight! -->
          <g transform="translate(${(1395 + slideX).toFixed(1)}, ${row.y}) scale(${(cardScale + pulseBoost).toFixed(3)}) translate(-1395, ${-row.y})"
             opacity="${cardOp.toFixed(3)}">
            <rect x="950" y="${row.y - 72}" width="900" height="156" rx="24" fill="rgba(27,30,35,0.12)"/>
            <rect x="946" y="${row.y - 78}" width="900" height="156" rx="24"
                  fill="${pulseBoost > 0.01 ? "#FFFDF2" : "#FFFFFF"}" stroke="${INK}" stroke-width="5.2"/>
            <!-- Chunky colored numeric badge chip -->
            <rect x="968" y="${row.y - 54}" width="212" height="108" rx="18"
                  fill="${row.chipColor}" stroke="${INK}" stroke-width="4.5"/>
            <text x="1074" y="${row.y + 19}" text-anchor="middle"
                  font-family="Montserrat" font-weight="900" font-size="${row.chip.length > 4 ? 48 : 54}" fill="#FFFFFF">${row.chip}</text>
            <!-- Chunky bold uppercase label  -->
            <text x="1202" y="${row.y + 14}"
                  font-family="Montserrat" font-weight="900" font-size="${row.labelSize}" fill="${INK}" letter-spacing="0.2">${row.label}</text>
            ${iconSvg}
          </g>`;
      })
      .join("");

    return `
      <rect x="0" y="0" width="1920" height="1080" fill="url(#creamVignette)"/>

      <g transform="translate(960, 540) scale(${camZoom.toFixed(4)}) translate(-960, -540)">
        <ellipse cx="590" cy="705" rx="${(228 * haloScale).toFixed(1)}" ry="${(162 * haloScale).toFixed(1)}"
                 fill="${YELLOW}" opacity="0.46"/>

        <!-- Left Costco Membership / Club Tile -->
        <g transform="translate(226, 495) scale(${iconP.toFixed(3)})">
          <rect x="-108" y="-112" width="216" height="224" rx="24" fill="rgba(27,30,35,0.10)" transform="translate(4,6)"/>
          <rect x="-108" y="-112" width="216" height="224" rx="24" fill="#FFFFFF" stroke="${INK}" stroke-width="5"/>
          <rect x="-72" y="-68" width="144" height="90" rx="10" fill="#F8FAFC" stroke="${INK}" stroke-width="4.2"/>
          <rect x="-70" y="-66" width="140" height="22" rx="7" fill="#D9383A"/>
          <rect x="-70" y="-46" width="140" height="10" fill="#1F5CA9"/>
          <rect x="-46" y="-22" width="92" height="35" rx="6" fill="${YELLOW}" stroke="${INK}" stroke-width="3.2"/>
          <text x="0" y="4" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="25" fill="${INK}">$65</text>
          <text x="0" y="56" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="19" fill="${INK}">CLUB MODEL</text>
          <text x="0" y="158" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="32" fill="${INK}">COSTCO FY2025</text>
          <text x="0" y="198" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="32" fill="${INK}">PROFIT SPLIT</text>
        </g>

        ${billsMarkup}

        ${renderCalloutPill({
          x: 590,
          y: 522,
          w: 410,
          h: 128,
          lines: ["FY2025 NET INCOME", "≈ $8.1 BILLION"],
          fill: YELLOW,
          fontSize: 34,
          scale: topBadgeP > 0 ? easeOutBack(topBadgeP) : 0,
          opacity: clamp(topBadgeP * 2.5, 0, 1),
          pointerDown: true,
        })}

        ${renderCalloutPill({
          x: 590,
          y: 882,
          w: 346,
          h: 70,
          lines: ["$269.9B SALES"],
          fill: YELLOW,
          fontSize: 31,
          scale: botBadgeP > 0 ? easeOutBack(botBadgeP) : 0,
          opacity: clamp(botBadgeP * 2.5, 0, 1),
        })}

        ${arrowsAndRows}
      </g>

      ${renderSourcePill("SOURCE: Costco FY2025 Form 10-K")}
    `;
  }

  // =========================================================================
  // SCENE 5 (36.55s - 43.10s): 100-SQUARE WAFFLE GRID — 1:1 LOCKED COUNTER + CHUNKY BANNER!
  // =========================================================================
  function renderScene5(t) {
    const lt = clamp(t - 36.55, 0, 6.55);
    const camZoom = lerp(1.0, 1.036, easeInOutCubic(invLerp(0, 6.55, lt)));
    const titleP = easeOutCubic(invLerp(0.0, 0.45, lt));

    const cols = 20;
    const rows = 5;
    const size = 56;
    const gap = 14;
    const totalW = cols * size + (cols - 1) * gap;
    const startX = (1920 - totalW) / 2;
    const startY = 248;

    const goldCountTarget = 65;
    const goldStart = 3.65;
    const goldDur = 1.75;

    let filledSquareCount = 0;
    let gridMarkup = "";
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const idx = r * cols + c;
        const x = startX + c * (size + gap);
        const y = startY + r * (size + gap);

        const appearT = 0.10 + (idx / 100) * 1.70;
        const appearP = invLerp(appearT, appearT + 0.22, lt);
        if (appearP <= 0.01) continue;
        let sc = easeOutBack(appearP);

        let isGold = false;
        if (idx < goldCountTarget) {
          const fillT = goldStart + (idx / goldCountTarget) * goldDur;
          const fillP = invLerp(fillT, fillT + 0.14, lt);
          if (fillP > 0) {
            isGold = true;
            filledSquareCount++;
            sc *= 1 + Math.sin(fillP * Math.PI) * 0.18;
          }
        }

        const cx = x + size / 2;
        const cy = y + size / 2;
        gridMarkup += `
          <rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${size}" height="${size}" rx="9"
                fill="${isGold ? "#EAB308" : "#FFFFFF"}" stroke="${INK}" stroke-width="4"
                transform="translate(${cx.toFixed(1)}, ${cy.toFixed(1)}) scale(${sc.toFixed(3)}) translate(${(-cx).toFixed(1)}, ${(-cy).toFixed(1)})"/>`;
      }
    }

    // 1:1 EXACT LOCK: Banner counter reads strictly from filledSquareCount (ZERO easing desync!)
    const bannerP = invLerp(3.95, 4.35, lt);
    const bannerScale = bannerP > 0 ? easeOutBack(bannerP) : 0;
    const bannerOp = clamp(bannerP * 2.5, 0, 1);
    const displayCents = filledSquareCount;

    return `
      <rect x="0" y="0" width="1920" height="1080" fill="url(#creamVignette)"/>

      <g transform="translate(960, 540) scale(${camZoom.toFixed(4)}) translate(-960, -540)">
        <text x="960" y="138" text-anchor="middle"
              font-family="Montserrat" font-weight="900" font-size="54" fill="${INK}"
              opacity="${titleP.toFixed(3)}" letter-spacing="0.6">EVERY $1 OF COSTCO PROFIT, AS 100 CENTS</text>

        ${gridMarkup}

        <!-- Ultra-chunky Yellow Summary Banner  -->
        <g transform="translate(960, 804) scale(${bannerScale.toFixed(3)})" opacity="${bannerOp.toFixed(3)}">
          <rect x="-610" y="-128" width="1220" height="256" rx="24" fill="rgba(27,30,35,0.15)" transform="translate(0, 10)"/>
          <rect x="-610" y="-128" width="1220" height="256" rx="24" fill="${YELLOW}" stroke="${INK}" stroke-width="6"/>
          <text x="-546" y="-18" font-family="Montserrat" font-weight="900" font-size="74" fill="${INK}">MEMBERSHIP FEES ≈ ${displayCents}¢</text>
          <text x="-546" y="78" font-family="Montserrat" font-weight="900" font-size="74" fill="${INK}">OF EVERY $1</text>
        </g>
      </g>

      ${renderSourcePill("SOURCE: Costco FY2025 Form 10-K")}
    `;
  }

  // =========================================================================
  // SCENE 6 (43.10s - 50.90s): WAREHOUSE SHOPPER + REAL NATURAL EARTH 50m MAP!
  // =========================================================================
  function renderMapPin(x, y, label, dropP, pulseAge, labelDx = 0, labelDy = 46) {
    if (dropP <= 0.01) return "";
    const dropY = (1 - easeOutBounceSoft(dropP)) * -150;
    const op = clamp(dropP * 3, 0, 1);
    const labelP = easeOutBack(invLerp(0.45, 1.0, dropP));
    const ringP = pulseAge > 0 ? (pulseAge % 1.4) / 1.4 : 0;

    return `
      <g transform="translate(${x.toFixed(1)}, ${y.toFixed(1)})" opacity="${op.toFixed(3)}">
        ${pulseAge > 0 ? `
        <circle cx="0" cy="0" r="${(10 + ringP * 40).toFixed(1)}" fill="none" stroke="${RED}" stroke-width="3.8" opacity="${((1 - ringP) * 0.78).toFixed(3)}"/>` : ""}
        <ellipse cx="0" cy="4" rx="13" ry="5.5" fill="rgba(27,30,35,0.30)"/>
        <g transform="translate(0, ${dropY.toFixed(1)})">
          <path d="M 0 0 C -13 -19, -22 -34, -22 -47 A 22 22 0 1 1 22 -47 C 22 -34, 13 -19, 0 0 Z"
                fill="${RED}" stroke="${INK}" stroke-width="4.5" stroke-linejoin="round"/>
          <circle cx="0" cy="-47" r="8.5" fill="#FFFFFF" stroke="${INK}" stroke-width="3"/>
        </g>
        <!-- Crisp white bordered city label pill positioned strictly inland (ZERO ocean/lake overlap!) -->
        <g transform="translate(${labelDx}, ${labelDy}) scale(${labelP.toFixed(3)})">
          <rect x="-98" y="-22" width="196" height="44" rx="10" fill="rgba(27,30,35,0.18)" transform="translate(3,4)"/>
          <rect x="-98" y="-22" width="196" height="44" rx="10" fill="#FFFFFF" stroke="${INK}" stroke-width="4"/>
          <text x="0" y="8" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="23" fill="${INK}">${label}</text>
        </g>
      </g>`;
  }

  function renderScene6(t) {
    const { renderPuppet, Props } = window.PuppetRig;
    const { paths, pins } = window.USMapData;
    const lt = clamp(t - 43.10, 0, 7.80);

    const splitP = easeInOutCubic(invLerp(2.40, 3.25, lt));
    const dividerX = lerp(1930, 790, splitP);

    const leftCenterX = lerp(960, 395, splitP);
    const leftZoom = lerp(1.0, 1.09, easeInOutCubic(invLerp(0, 7.80, lt)));

    const cardRaise = easeOutCubic(invLerp(0.08, 0.80, lt));
    const cardWave = Math.sin(lt * 2.8) * 4;

    const earlyBadgeOp = clamp(invLerp(0.45, 0.85, lt), 0, 1) * (1 - clamp(invLerp(2.25, 2.75, lt), 0, 1));
    const earlyBadgeSc = easeOutBack(invLerp(0.45, 0.85, lt));

    // Gentle cartographic map zoom into the Contiguous US (1.02 -> 1.15)
    const mapZoom = lerp(1.02, 1.15, easeInOutCubic(invLerp(2.8, 7.8, lt)));
    const mapBannerP = invLerp(3.95, 4.35, lt);

    const tracyDrop = invLerp(5.42, 6.02, lt);
    const tracyPulse = Math.max(0, lt - 5.90);

    const morrisDrop = invLerp(6.52, 7.12, lt);
    const morrisPulse = Math.max(0, lt - 6.98);

    const [tx, ty] = pins.tracy.xy;
    const [mx, my] = pins.morris.xy;
    const midX = (tx + mx) / 2;
    const midY = Math.min(ty, my) - 92;
    const routeP = easeInOutCubic(invLerp(6.25, 7.05, lt));

    return `
      <defs>
        <clipPath id="clipLeftS6">
          <rect x="0" y="0" width="${Math.max(0, dividerX).toFixed(1)}" height="1080"/>
        </clipPath>
        <clipPath id="clipRightS6">
          <rect x="${dividerX.toFixed(1)}" y="0" width="${Math.max(0, 1920 - dividerX).toFixed(1)}" height="1080"/>
        </clipPath>
      </defs>

      <!-- LEFT PANEL: Warehouse aisle + smiling shopper raising $65 card (rotating teal sleeve — ZERO flap!) -->
      <g clip-path="url(#clipLeftS6)">
        <g transform="translate(${leftCenterX.toFixed(1)}, 540) scale(${leftZoom.toFixed(4)}) translate(-960, -540)">
          <image href="../example/bg/bg_warehouse.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
        </g>

        ${renderPuppet({
          x: leftCenterX - 36,
          y: 598,
          scale: lerp(1.12, 1.02, splitP),
          hair: "brownShort",
          outfit: "tealTee",
          mouth: "happyOpen",
          t: lt,
          blinkPeriod: 2.8,
          blinkPhase: 0.6,
          headTilt: Math.sin(lt * 2.0) * 4.0,
          gazeX: splitP > 0.3 ? 6 : 0,
          browL: -5,
          browR: -5,
          legs: true,
          armL: { upper: 12, elbow: -8 },
          armR: {
            upper: lerp(-20, -114, cardRaise) + cardWave,
            elbow: lerp(10, -28, cardRaise),
            propSvg: Props.membershipCard(1.16),
          },
        })}

        ${earlyBadgeOp > 0.01 ? renderCalloutPill({
          x: 1485,
          y: 224,
          w: 420,
          h: 88,
          lines: ["$65 / YEAR MEMBERSHIP"],
          fill: YELLOW,
          fontSize: 29,
          scale: earlyBadgeSc,
          opacity: earlyBadgeOp,
        }) : ""}
      </g>

      <!-- RIGHT PANEL: REAL Natural Earth 50m Cartographic Map  -->
      ${splitP > 0.005 ? `
      <g clip-path="url(#clipRightS6)">
        <!-- Soft sky-blue radial ocean vignette clean editorial style! -->
        <rect x="${dividerX.toFixed(1)}" y="0" width="${(1920 - dividerX).toFixed(1)}" height="1080" fill="url(#oceanVignette)"/>

        <!-- Natural Earth 50m North America vector map centered cleanly in right panel -->
        <g transform="translate(1375, 575) scale(${mapZoom.toFixed(4)}) translate(-520, -550)">
          <!-- Canada in sage green (#B9D9A4) -->
          <path d="${paths.canada}" fill="#B9D9A4" stroke="${INK}" stroke-width="2.8" stroke-linejoin="round"/>
          <!-- Mexico in warm terracotta/coral  -->
          <path d="${paths.mexico}" fill="#F0B08A" stroke="${INK}" stroke-width="2.8" stroke-linejoin="round"/>
          <!-- Caribbean & Central America -->
          <path d="${paths.caribbean}" fill="#E9C98E" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>
          <!-- Contiguous United States in warm golden tan (#E5C185) -->
          <path d="${paths.us}" fill="#E5C185" stroke="${INK}" stroke-width="3.2" stroke-linejoin="round"/>
          <!-- Subtle crisp Natural Earth 48-state border lines -->
          <path d="${paths.usStates}" fill="none" stroke="${INK}" stroke-width="1.2" opacity="0.28" stroke-linejoin="round"/>
          <!-- Subtly highlighted California & Illinois plant states -->
          <path d="${paths.california}" fill="#F2D285" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="${paths.illinois}" fill="#F2D285" stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"/>
          <!-- Exact Natural Earth 50m Great Lakes water cutouts -->
          <path d="${paths.lakes}" fill="#AED8EE" stroke="${INK}" stroke-width="2.2" stroke-linejoin="round"/>

          <!-- Dashed logistics arc connecting Tracy, CA & Morris, IL -->
          ${routeP > 0.01 ? `
          <path d="M ${tx.toFixed(1)} ${ty.toFixed(1)} Q ${midX.toFixed(1)} ${midY.toFixed(1)} ${mx.toFixed(1)} ${my.toFixed(1)}"
                fill="none" stroke="${INK}" stroke-width="4.2" stroke-dasharray="13 10" stroke-linecap="round"
                opacity="${routeP.toFixed(3)}"/>` : ""}

          <!-- Red Dropping Pins with Inland Labels (ZERO ocean or lake overlap!) -->
          ${renderMapPin(tx, ty, "TRACY, CA", tracyDrop, tracyPulse, 82, 48)}
          ${renderMapPin(mx, my, "MORRIS, IL", morrisDrop, morrisPulse, 6, 48)}
        </g>

        <!-- Top Yellow Map Banner -->
        ${renderCalloutPill({
          x: 1355,
          y: 120,
          w: 650,
          h: 84,
          lines: ["SELF-OWNED HOT DOG PLANTS"],
          fill: YELLOW,
          fontSize: 33,
          scale: mapBannerP > 0 ? easeOutBack(mapBannerP) : 0,
          opacity: clamp(mapBannerP * 2.5, 0, 1),
        })}
      </g>

      <line x1="${dividerX.toFixed(1)}" y1="0" x2="${dividerX.toFixed(1)}" y2="1080" stroke="${INK}" stroke-width="8"/>` : ""}

      ${renderSourcePill("SOURCE: Costco Public Supply-Chain Disclosures")}
    `;
  }

  // =========================================================================
  // SCENE 7 (50.90s - 56.00s): DARK DECODED: THESIS CARD 
  // =========================================================================
  function renderScene7(t) {
    const lt = clamp(t - 50.90, 0, 5.10);
    const camZoom = lerp(1.0, 1.055, easeInOutCubic(invLerp(0, 5.10, lt)));

    const pillP = invLerp(0.15, 0.50, lt);
    const pillSc = pillP > 0 ? easeOutBack(pillP) : 0;
    const pillOp = clamp(pillP * 2.8, 0, 1);

    const lines = [
      { text: "COSTCO DOESN'T", start: 1.00, y: 506, color: "#FFFFFF" },
      { text: "SELL GROCERIES.", start: 1.78, y: 604, color: "#FFFFFF" },
      { text: "IT SELLS A", start: 2.88, y: 716, color: YELLOW },
      { text: "MEMBERSHIP CARD.", start: 3.38, y: 814, color: YELLOW },
    ];

    const linesMarkup = lines
      .map((ln) => {
        const p = invLerp(ln.start, ln.start + 0.30, lt);
        if (p <= 0.01) return "";
        const dy = (1 - easeOutCubic(p)) * 22;
        const op = clamp(p * 1.8, 0, 1);
        return `
          <text x="960" y="${(ln.y + dy).toFixed(1)}" text-anchor="middle"
                font-family="Montserrat" font-weight="900" font-size="80"
                fill="${ln.color}" opacity="${op.toFixed(3)}" letter-spacing="1.2">${ln.text}</text>`;
      })
      .join("");

    return `
      <rect x="0" y="0" width="1920" height="1080" fill="url(#darkVignette)"/>

      <g transform="translate(960, 540) scale(${camZoom.toFixed(4)}) translate(-960, -540)">
        <g transform="translate(960, 326) scale(${pillSc.toFixed(3)})" opacity="${pillOp.toFixed(3)}">
          <rect x="-252" y="-56" width="504" height="112" rx="18" fill="${YELLOW}" stroke="#FFFFFF" stroke-width="7"/>
          <text x="0" y="21" text-anchor="middle"
                font-family="Montserrat" font-weight="900" font-size="60" fill="${INK}" letter-spacing="2">DECODED:</text>
        </g>
        ${linesMarkup}
      </g>
    `;
  }

  window.renderFrame = function (t) {
    const stage = document.getElementById("stage");
    let content = "";
    if (t < 10.45) {
      content = renderScene1(t);
    } else if (t < 19.60) {
      content = renderScene2(t);
    } else if (t < 26.35) {
      content = renderScene3(t);
    } else if (t < 36.55) {
      content = renderScene4(t);
    } else if (t < 43.10) {
      content = renderScene5(t);
    } else if (t < 50.90) {
      content = renderScene6(t);
    } else {
      content = renderScene7(t);
    }
    stage.innerHTML = content;
  };
})();
