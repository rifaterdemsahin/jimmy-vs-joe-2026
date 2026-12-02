// All 6 Deterministic 30.00fps Scenes — Jimmy Carr on AI, Social Media, Addiction & Passion (JRE #2571)
// Driven purely by window.renderFrame(t) where t is seconds in [0, 105.14]
(function () {
  const INK = "#1B1E23";
  const PARCHMENT = "#F7F3EA";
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

  // Default fallback cues matching audio/cues.json if rendered standalone in browser
  const DEFAULT_CUES = {
    vo_duration: 104.14,
    total_duration: 105.14,
    scenes: {
      S1: { start: 0.0, end: 9.65 },
      S2: { start: 9.65, end: 30.53 },
      S3: { start: 30.53, end: 55.08 },
      S4: { start: 55.08, end: 77.25 },
      S5: { start: 77.25, end: 97.05 },
      S6: { start: 97.05, end: 105.14 },
    },
    quotes: {
      ai_04: {
        id: "ai_04",
        quote: "AI is basically a covers band, right? … The Beatles aren't worried about the Bootleg Beatles.",
        attribution: "— Jimmy Carr · 02:02:12",
        start: 15.92,
        end: 21.36,
        appearAt: 15.77,
        highlightWords: [
          { word: "covers", at: 16.94 },
          { word: "band", at: 17.18 },
          { word: "Bootleg", at: 20.56 },
          { word: "Beatles", at: 20.94 },
        ],
      },
      ai_08: {
        id: "ai_08",
        quote: "I don't mind AI for admin kind of stuff, but … don't outsource any skill you're not comfortable losing.",
        attribution: "— Jimmy Carr · 02:22:56",
        start: 23.88,
        end: 29.26,
        appearAt: 23.73,
        highlightWords: [
          { word: "outsource", at: 26.92 },
          { word: "any", at: 27.32 },
          { word: "skill", at: 27.58 },
          { word: "losing", at: 28.74 },
        ],
      },
      social_03: {
        id: "social_03",
        quote: "The phone now is religion, right? And the church used to ask for one hour a week. The phone is asking for four or five hours a day.",
        attribution: "— Jimmy Carr · 01:20:42",
        start: 37.12,
        end: 45.7,
        appearAt: 36.97,
        highlightWords: [
          { word: "religion", at: 37.86 },
          { word: "four", at: 44.26 },
          { word: "five", at: 44.6 },
          { word: "hours", at: 44.98 },
        ],
      },
      social_05: {
        id: "social_05",
        quote: "Being famous on Instagram is like being rich in Monopoly, right? You want the real thing.",
        attribution: "— Jimmy Carr · 01:21:23",
        start: 48.52,
        end: 54.1,
        appearAt: 48.37,
        highlightWords: [
          { word: "famous", at: 48.7 },
          { word: "Monopoly", at: 51.0 },
          { word: "real", at: 53.48 },
          { word: "thing", at: 53.72 },
        ],
      },
      addiction_05: {
        id: "addiction_05",
        quote: "Alcohol is borrowing happiness from tomorrow.",
        attribution: "— Jimmy Carr · 01:15:36",
        start: 60.7,
        end: 63.38,
        appearAt: 60.55,
        highlightWords: [
          { word: "borrowing", at: 61.72 },
          { word: "happiness", at: 62.1 },
          { word: "tomorrow", at: 62.9 },
        ],
      },
      addiction_07: {
        id: "addiction_07",
        quote: "Boredom is unappreciated serenity. … Boredom is a problem now, massively overstimulated. And the answers you're looking for are in the silence you're avoiding.",
        attribution: "— Jimmy Carr · 02:39:34",
        start: 66.46,
        end: 76.28,
        appearAt: 66.31,
        highlightWords: [
          { word: "unappreciated", at: 67.22 },
          { word: "serenity", at: 68.18 },
          { word: "silence", at: 75.24 },
          { word: "avoiding", at: 75.88 },
        ],
      },
      passion_04: {
        id: "passion_04",
        quote: "The opposite of being a spectator is not being a professional. The opposite of being a spectator is being a participant.",
        attribution: "— Jimmy Carr · 00:51:05",
        start: 81.46,
        end: 88.52,
        appearAt: 81.31,
        highlightWords: [
          { word: "spectator", at: 82.68 },
          { word: "participant", at: 87.9 },
        ],
      },
      passion_06: {
        id: "passion_06",
        quote: "We don't stop playing because we grow old. We grow old because we stop playing.",
        attribution: "— Jimmy Carr · 01:07:34",
        start: 91.26,
        end: 96.24,
        appearAt: 91.11,
        highlightWords: [
          { word: "grow", at: 92.72 },
          { word: "old", at: 92.96 },
          { word: "stop", at: 95.52 },
          { word: "playing", at: 95.78 },
        ],
      },
    },
  };

  function getCues() {
    return window.CUES || DEFAULT_CUES;
  }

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

  // Guest's mouth is driven by VO energy ONLY when the narrator reads a quote!
  function isQuoteSpeaking(t, quoteIds) {
    const cues = getCues();
    for (const qid of quoteIds) {
      const q = cues.quotes[qid];
      if (q && t >= q.start && t <= q.end) {
        return true;
      }
    }
    return false;
  }

  function escapeXml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function normWord(w) {
    return String(w).toLowerCase().replace(/[^a-z0-9]/g, "");
  }

  function renderSourcePill(text) {
    const w = Math.max(420, text.length * 13.4 + 52);
    return `
      <g transform="translate(46, 996)">
        <rect x="0" y="0" width="${w.toFixed(0)}" height="48" rx="11" fill="#3A3D40" opacity="0.96"/>
        <text x="22" y="31" font-family="Inter, sans-serif" font-weight="700" font-size="22" fill="#FFFFFF" letter-spacing="0.2">${escapeXml(text)}</text>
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
                 font-family="Montserrat" font-weight="900" font-size="${fontSize}" fill="${textColor}">${escapeXml(ln)}</text>`
      )
      .join("");
    const ptr = pointerDown
      ? `<polygon points="-16,${h / 2 - 2} 16,${h / 2 - 2} 0,${h / 2 + 20}" fill="${fill}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
         <line x1="-13" y1="${h / 2 - 2}" x2="13" y2="${h / 2 - 2}" stroke="${fill}" stroke-width="6.5"/>`
      : "";

    return `
      <g transform="translate(${x}, ${y}) rotate(${rotate}) scale(${scale.toFixed(3)})" opacity="${opacity.toFixed(3)}">
        <rect x="${-w / 2 + 4}" y="${-h / 2 + 6}" width="${w}" height="${h}" rx="15" fill="rgba(0,0,0,0.18)"/>
        <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="15" fill="${fill}" stroke="${INK}" stroke-width="5"/>
        ${ptr}
        ${textHtml}
      </g>`;
  }

  // Hand-locked smartphone prop for Scene 3
  function renderPhoneProp(scale = 1, glowRed = true) {
    const screenFill = glowRed ? "#291826" : "#1E293B";
    const notifFill = glowRed ? RED : TEAL;
    return `
      <g transform="translate(8, -58) rotate(-12) scale(${scale})">
        <rect x="-38" y="-66" width="76" height="132" rx="14" fill="#2A2E35" stroke="${INK}" stroke-width="5.5"/>
        <rect x="-30" y="-52" width="60" height="98" rx="7" fill="${screenFill}" stroke="${INK}" stroke-width="3.5"/>
        <rect x="-22" y="-38" width="44" height="16" rx="4" fill="${notifFill}"/>
        <rect x="-22" y="-14" width="44" height="14" rx="4" fill="#64748B"/>
        <rect x="-22" y="8" width="32" height="14" rx="4" fill="${YELLOW}"/>
        <circle cx="0" cy="56" r="5" fill="#94A3B8"/>
      </g>`;
  }

  // =========================================================================
  // QUOTE CARD COMPONENT (Phase 5 spec)
  // Parchment (#F7F3EA), #1B1E23 5px rounded border, large “ glyph in topic accent,
  // Montserrat 800 ~54-64px auto-shrunk to fit card width & <= 4 lines,
  // attribution "— Jimmy Carr · HH:MM:SS" in Inter 600 ~30px,
  // yellow #FFD43B highlighter sweep timed to highlightWords[{word, at}].
  // =========================================================================
  const measureCanvas = document.createElement("canvas");
  const measureCtx = measureCanvas.getContext("2d");

  function measureWordPx(word, fontSize) {
    if (measureCtx) {
      measureCtx.font = `800 ${fontSize}px Montserrat, sans-serif`;
      const m = measureCtx.measureText(word);
      if (m && m.width > 0) return m.width;
    }
    let units = 0;
    for (const ch of word) {
      if ("ilI1.,':;!|".includes(ch)) units += 0.36;
      else if ("mwMW%".includes(ch)) units += 0.94;
      else if (ch >= "A" && ch <= "Z") units += 0.75;
      else units += 0.64;
    }
    return units * fontSize;
  }

  function layoutQuoteLines(text, maxLinePx) {
    const words = text.split(/\s+/).filter(Boolean);
    const candidateSizes = [58, 54, 50, 46, 42, 39];

    for (const fs of candidateSizes) {
      let spaceW = fs * 0.34;
      if (measureCtx) {
        measureCtx.font = `800 ${fs}px Montserrat, sans-serif`;
        spaceW = measureCtx.measureText(" ").width || spaceW;
      }
      const lines = [];
      let cur = [];
      let curW = 0;
      for (const w of words) {
        const ww = measureWordPx(w, fs);
        const nextW = cur.length === 0 ? ww : curW + spaceW + ww;
        if (cur.length > 0 && nextW > (maxLinePx - 24)) {
          lines.push(cur);
          cur = [{ word: w, width: ww }];
          curW = ww;
        } else {
          cur.push({ word: w, width: ww });
          curW = nextW;
        }
      }
      if (cur.length > 0) lines.push(cur);
      if (lines.length <= 4) {
        return { fontSize: fs, lines, spaceW };
      }
    }

    // Guaranteed <=4-line fallback at 37px
    const fs = 37;
    const spaceW = fs * 0.33;
    const lines = [];
    let cur = [];
    let curW = 0;
    for (const w of words) {
      const ww = measureWordPx(w, fs);
      const nextW = cur.length === 0 ? ww : curW + spaceW + ww;
      if (cur.length > 0 && nextW > maxLinePx && lines.length < 3) {
        lines.push(cur);
        cur = [{ word: w, width: ww }];
        curW = ww;
      } else {
        cur.push({ word: w, width: ww });
        curW = nextW;
      }
    }
    if (cur.length > 0) lines.push(cur);
    return { fontSize: fs, lines, spaceW };
  }

  function renderQuoteCard(opts, t) {
    const {
      text,
      attribution,
      accent = TEAL,
      appearAt = 0,
      exitAt = 999,
      highlightWords = [],
      x = 1230,
      y = 485,
      w = 1140,
    } = opts;

    if (t < appearAt || t >= exitAt) return "";

    const enterP = invLerp(appearAt, appearAt + 0.34, t);
    const exitP = invLerp(exitAt - 0.24, exitAt, t);
    const sc = easeOutBack(enterP) * (1 - exitP * 0.08);
    const op = clamp(enterP * 3.0, 0, 1) * (1 - easeInOutCubic(exitP));
    if (op <= 0.01) return "";

    const padLeft = 108;
    const padRight = 56;
    const maxTextW = w - padLeft - padRight;
    const { fontSize, lines, spaceW } = layoutQuoteLines(text, maxTextW);
    const lineH = Math.round(fontSize * 1.28);
    const topPad = 64;
    const attrGap = 54;
    const bottomPad = 42;
    const h = Math.max(300, topPad + lines.length * lineH + attrGap + bottomPad);

    const leftX = -w / 2 + padLeft;
    const firstBaselineY = -h / 2 + topPad + fontSize * 0.85;

    // Assign highlight targets sequentially to matching words so repeated words highlight cleanly
    const usedHl = new Array(highlightWords.length).fill(false);
    let hlRects = "";
    let textLinesSvg = "";

    lines.forEach((ln, lineIdx) => {
      const baseY = firstBaselineY + lineIdx * lineH;
      let cursorX = leftX;

      ln.forEach((tok) => {
        const wn = normWord(tok.word);
        let matchedAt = null;
        for (let hi = 0; hi < highlightWords.length; hi++) {
          if (!usedHl[hi] && normWord(highlightWords[hi].word) === wn) {
            usedHl[hi] = true;
            matchedAt = highlightWords[hi].at;
            break;
          }
        }
        if (matchedAt !== null && t >= matchedAt) {
          const sweep = easeOutCubic(invLerp(matchedAt, matchedAt + 0.24, t));
          const hlW = (tok.width + 14) * sweep;
          const hlH = fontSize * 1.08;
          hlRects += `<rect x="${(cursorX - 7).toFixed(1)}" y="${(baseY - fontSize * 0.84).toFixed(1)}" width="${hlW.toFixed(1)}" height="${hlH.toFixed(1)}" rx="7" fill="${YELLOW}"/>`;
        }
        cursorX += tok.width + spaceW;
      });

      const lineStr = ln.map((tok) => tok.word).join(" ");
      textLinesSvg += `<text x="${leftX.toFixed(1)}" y="${baseY.toFixed(1)}" font-family="Montserrat, sans-serif" font-weight="800" font-size="${fontSize}" fill="${INK}">${escapeXml(lineStr)}</text>`;
    });

    const attrY = -h / 2 + h - bottomPad;

    return `
      <g transform="translate(${x.toFixed(1)}, ${y.toFixed(1)}) scale(${sc.toFixed(3)})" opacity="${op.toFixed(3)}">
        <!-- Soft drop shadow -->
        <rect x="${(-w / 2 + 10).toFixed(1)}" y="${(-h / 2 + 12).toFixed(1)}" width="${w}" height="${h}" rx="22" fill="rgba(0,0,0,0.24)"/>
        <!-- Parchment card body -->
        <rect x="${(-w / 2).toFixed(1)}" y="${(-h / 2).toFixed(1)}" width="${w}" height="${h}" rx="22" fill="${PARCHMENT}" stroke="${INK}" stroke-width="5"/>
        <!-- Left accent bar -->
        <rect x="${(-w / 2 + 18).toFixed(1)}" y="${(-h / 2 + 26).toFixed(1)}" width="12" height="${(h - 52).toFixed(1)}" rx="6" fill="${accent}"/>
        <!-- Large opening quote glyph in topic accent colour -->
        <text x="${(-w / 2 + 44).toFixed(1)}" y="${(-h / 2 + 114).toFixed(1)}" font-family="Montserrat, sans-serif" font-weight="900" font-size="112" fill="${accent}">\u201C</text>
        <!-- Timed yellow #FFD43B highlighter sweeps -->
        ${hlRects}
        <!-- Exact verbatim quote lines -->
        ${textLinesSvg}
        <!-- Attribution line -->
        <text x="${leftX.toFixed(1)}" y="${attrY.toFixed(1)}" font-family="Inter, sans-serif" font-weight="600" font-size="30" fill="#3A3D40">${escapeXml(attribution)}</text>
      </g>`;
  }

  // Topic header badge at top-left of topic scenes
  function renderTopicBadge(label, accent, lt) {
    const p = invLerp(0.10, 0.45, lt);
    const sc = p > 0 ? easeOutBack(p) : 0;
    const op = clamp(p * 2.6, 0, 1);
    const w = Math.max(280, label.length * 19 + 68);
    return `
      <g transform="translate(${(56 + w / 2).toFixed(1)}, 86) scale(${sc.toFixed(3)})" opacity="${op.toFixed(3)}">
        <rect x="${(-w / 2 + 4).toFixed(1)}" y="-32" width="${w}" height="68" rx="14" fill="rgba(0,0,0,0.25)"/>
        <rect x="${(-w / 2).toFixed(1)}" y="-36" width="${w}" height="68" rx="14" fill="${accent}" stroke="${INK}" stroke-width="5"/>
        <text x="0" y="9" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="900" font-size="28" fill="#FFFFFF" letter-spacing="1.2">${escapeXml(label)}</text>
      </g>`;
  }

  // =========================================================================
  // SCENE 1: PODCAST STUDIO HOOK
  // Two generic puppets at a podcast desk with mics + title card + SOURCE pill
  // =========================================================================
  function renderScene1(t) {
    const { renderPuppet } = window.PuppetRig;
    const cues = getCues();
    const s1 = cues.scenes.S1;
    const dur = s1.end - s1.start;
    const lt = clamp(t - s1.start, 0, dur);

    // Camera push-in 1.00 -> 1.13
    const camP = easeInOutCubic(invLerp(0, dur, lt));
    const bgScale = lerp(1.0, 1.09, camP);
    const fgScale = lerp(1.0, 1.13, camP);
    const fgTy = lerp(0, -14, camP);

    // Title card reveal
    const titleP = invLerp(0.25, 0.65, lt);
    const titleSc = titleP > 0 ? easeOutBack(titleP) : 0;
    const titleOp = clamp(titleP * 2.5, 0, 1);

    const subP = invLerp(0.85, 1.25, lt);
    const subSc = subP > 0 ? easeOutBack(subP) : 0;
    const subOp = clamp(subP * 2.5, 0, 1);

    // Host (left, bald, dark t-shirt) nods & listens; Guest (right, dark hair, navySuit) gestures
    const guestGesture = easeInOutCubic(invLerp(1.6, 2.8, lt)) - easeInOutCubic(invLerp(5.8, 7.0, lt)) * 0.4;
    const hostNod = Math.sin(lt * 2.6) * 3.5;

    return `
      <!-- Background studio -->
      <g transform="translate(960, 540) scale(${bgScale.toFixed(4)}) translate(-960, -540)">
        <image href="../example/bg/bg_studio.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
        <rect x="0" y="0" width="1920" height="1080" fill="url(#warmOverlay)" opacity="0.18"/>
      </g>

      <!-- Foreground puppets + podcast desk drawn ON TOP of puppet torsos -->
      <g transform="translate(960, ${(540 + fgTy).toFixed(1)}) scale(${fgScale.toFixed(4)}) translate(-960, -540)">
        <!-- Host Puppet (Left — bald, purpleTee, listening & blinking) -->
        ${renderPuppet({
          x: 610,
          y: 645,
          scale: 1.04,
          hair: "none",
          outfit: "purpleTee",
          mouth: "smile",
          talkOpen: 0,
          t: lt,
          blinkPeriod: 3.1,
          blinkPhase: 0.5,
          headTilt: hostNod,
          gazeX: 9,
          gazeY: 0,
          browL: -2,
          browR: -2,
          armL: { upper: 18, elbow: -26 },
          armR: { upper: -24, elbow: 38 },
        })}

        <!-- Guest Puppet (Right — dark hair, navySuit, expressive welcome gesture) -->
        ${renderPuppet({
          x: 1310,
          y: 645,
          scale: 1.04,
          hair: "brownShort",
          outfit: "navySuit",
          mouth: "smile",
          talkOpen: 0,
          t: lt,
          blinkPeriod: 2.8,
          blinkPhase: 1.4,
          headTilt: Math.sin(lt * 1.9) * 3.2,
          gazeX: -9,
          gazeY: 0,
          browL: -4,
          browR: -6,
          armL: {
            upper: lerp(22, 62, guestGesture) + Math.sin(lt * 2.8) * 3,
            elbow: lerp(-18, -68, guestGesture),
          },
          armR: { upper: -18, elbow: 22 },
        })}

        <!-- Foreground SVG Podcast Desk + Two Tabletop Microphones -->
        <g>
          <rect x="250" y="758" width="1420" height="340" fill="#5D3D28" stroke="${INK}" stroke-width="6.5"/>
          <rect x="226" y="732" width="1468" height="34" rx="8" fill="#7B5236" stroke="${INK}" stroke-width="6.5"/>
          <rect x="296" y="800" width="620" height="220" rx="8" fill="#4E3220" stroke="${INK}" stroke-width="4.5"/>
          <rect x="1004" y="800" width="620" height="220" rx="8" fill="#4E3220" stroke="${INK}" stroke-width="4.5"/>

          <!-- Left Host Mic -->
          <g transform="translate(748, 732)">
            <ellipse cx="0" cy="4" rx="42" ry="10" fill="#2A2E35" stroke="${INK}" stroke-width="5"/>
            <rect x="-7" y="-86" width="14" height="90" fill="#3F4652" stroke="${INK}" stroke-width="5"/>
            <g transform="translate(-8, -98) rotate(-26)">
              <rect x="-18" y="-38" width="36" height="62" rx="16" fill="#1F242B" stroke="${INK}" stroke-width="5.5"/>
              <line x1="-14" y1="-16" x2="14" y2="-16" stroke="#64748B" stroke-width="3.5"/>
            </g>
          </g>

          <!-- Right Guest Mic -->
          <g transform="translate(1172, 732)">
            <ellipse cx="0" cy="4" rx="42" ry="10" fill="#2A2E35" stroke="${INK}" stroke-width="5"/>
            <rect x="-7" y="-86" width="14" height="90" fill="#3F4652" stroke="${INK}" stroke-width="5"/>
            <g transform="translate(8, -98) rotate(26)">
              <rect x="-18" y="-38" width="36" height="62" rx="16" fill="#1F242B" stroke="${INK}" stroke-width="5.5"/>
              <line x1="-14" y1="-16" x2="14" y2="-16" stroke="#64748B" stroke-width="3.5"/>
            </g>
          </g>
        </g>
      </g>

      <!-- Hook Title Card -->
      <g transform="translate(960, 134) scale(${titleSc.toFixed(3)})" opacity="${titleOp.toFixed(3)}" filter="url(#titleDropShadow)">
        <text x="0" y="0" text-anchor="middle"
              font-family="Montserrat, sans-serif" font-weight="900" font-size="82"
              fill="#FFFFFF" stroke="${INK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke fill"
              letter-spacing="1.2">JIMMY CARR ON</text>
        <text x="0" y="92" text-anchor="middle"
              font-family="Montserrat, sans-serif" font-weight="900" font-size="82"
              fill="${YELLOW}" stroke="${INK}" stroke-width="22" stroke-linejoin="round" paint-order="stroke fill"
              letter-spacing="1.2">THE THINGS THAT OWN US</text>
      </g>

      <!-- Subtitle Pill -->
      ${renderCalloutPill({
        x: 960,
        y: 306,
        w: 830,
        h: 68,
        lines: ["AI · Social Media · Addiction · Passion"],
        fill: PARCHMENT,
        textColor: INK,
        fontSize: 30,
        scale: subSc,
        opacity: subOp,
      })}

      <!-- Mandatory S1 SOURCE pill -->
      ${renderSourcePill("SOURCE: JRE #2571 (YouTube, 28 Oct 2026)")}
    `;
  }

  // =========================================================================
  // SCENE 2: ARTIFICIAL INTELLIGENCE (bg_ai_lab.png, Teal #2A92A8)
  // =========================================================================
  function renderScene2(t) {
    const { renderPuppet } = window.PuppetRig;
    const cues = getCues();
    const s = cues.scenes.S2;
    const dur = s.end - s.start;
    const lt = clamp(t - s.start, 0, dur);

    const q1 = cues.quotes.ai_04;
    const q2 = cues.quotes.ai_08;
    const speakingQuote = isQuoteSpeaking(t, ["ai_04", "ai_08"]);
    const vo = speakingQuote ? getVoiceEnergy(t) : 0;

    // Camera push-in 1.00 -> 1.13
    const camP = easeInOutCubic(invLerp(0, dur, lt));
    const bgScale = lerp(1.0, 1.11, camP);
    const fgScale = lerp(1.0, 1.14, camP);

    // Gestures timed to quote cards
    const g1 = easeInOutCubic(invLerp(q1.appearAt - 0.3, q1.appearAt + 0.6, t));
    const g2 = easeInOutCubic(invLerp(q2.appearAt - 0.3, q2.appearAt + 0.6, t));
    const armRUpper = lerp(-18, -68, g1) + g2 * 14 + Math.sin(lt * 2.4) * 3.5;
    const armRElbow = lerp(14, -56, g1) - g2 * 22;
    const armLUpper = lerp(14, 46, g2) + Math.sin(lt * 2.1 + 1) * 2.5;
    const armLElbow = lerp(-10, -48, g2);

    const q1Exit = q2.appearAt - 0.08;

    return `
      <!-- AI Server Lab Background -->
      <g transform="translate(960, 540) scale(${bgScale.toFixed(4)}) translate(-960, -540)">
        <image href="../example/bg/bg_ai_lab.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
      </g>

      <!-- Guest Puppet on Left Floor -->
      <g transform="translate(360, 580) scale(${fgScale.toFixed(4)}) translate(-360, -580)">
        ${renderPuppet({
          x: 340,
          y: 620,
          scale: 1.06,
          hair: "brownShort",
          outfit: "navySuit",
          mouth: speakingQuote ? "talking" : "smile",
          talkOpen: vo * 0.9,
          legs: "seatedSuit",
          t: lt,
          blinkPeriod: 2.85,
          blinkPhase: 0.6,
          headTilt: Math.sin(lt * 1.8) * 3.2,
          gazeX: 8,
          gazeY: -2,
          browL: speakingQuote ? -6 : -2,
          browR: speakingQuote ? -8 : -2,
          armL: { upper: armLUpper, elbow: armLElbow },
          armR: { upper: armRUpper, elbow: armRElbow },
        })}
      </g>

      ${renderTopicBadge("01 · ARTIFICIAL INTELLIGENCE", TEAL, lt)}

      <!-- Pre-quote framing card before q1 -->
      ${t < q1.appearAt ? renderCalloutPill({
        x: 1230,
        y: 480,
        w: 760,
        h: 112,
        lines: ["ORIGINAL ART vs. MACHINE COPIES"],
        fill: PARCHMENT,
        textColor: INK,
        fontSize: 34,
        scale: easeOutBack(invLerp(s.start + 0.6, s.start + 1.0, t)),
        opacity: clamp(invLerp(s.start + 0.6, s.start + 0.9, t) * 2.5, 0, 1) * (1 - invLerp(q1.appearAt - 0.3, q1.appearAt, t)),
      }) : ""}

      <!-- Quote Card 1 (ai_04) -->
      ${renderQuoteCard({
        text: q1.quote,
        attribution: q1.attribution,
        accent: TEAL,
        appearAt: q1.appearAt,
        exitAt: q1Exit,
        highlightWords: q1.highlightWords,
        x: 1235,
        y: 495,
        w: 1140,
      }, t)}

      <!-- Quote Card 2 (ai_08) -->
      ${renderQuoteCard({
        text: q2.quote,
        attribution: q2.attribution,
        accent: TEAL,
        appearAt: q2.appearAt,
        exitAt: s.end,
        highlightWords: q2.highlightWords,
        x: 1235,
        y: 495,
        w: 1140,
      }, t)}
    `;
  }

  // =========================================================================
  // SCENE 3: SOCIAL MEDIA (bg_phone_room.png, Red #E04848 + 1:1 Heart Counter)
  // =========================================================================
  function renderScene3(t) {
    const { renderPuppet } = window.PuppetRig;
    const cues = getCues();
    const s = cues.scenes.S3;
    const dur = s.end - s.start;
    const lt = clamp(t - s.start, 0, dur);

    const q1 = cues.quotes.social_03;
    const q2 = cues.quotes.social_05;
    const speakingQuote = isQuoteSpeaking(t, ["social_03", "social_05"]);
    const vo = speakingQuote ? getVoiceEnergy(t) : 0;

    // Camera push-in 1.00 -> 1.13
    const camP = easeInOutCubic(invLerp(0, dur, lt));
    const bgScale = lerp(1.0, 1.11, camP);
    const fgScale = lerp(1.0, 1.13, camP);

    // Left arm holds hand-locked smartphone prop up cleanly in safe space
    const phoneLift = easeOutCubic(invLerp(0.3, 1.3, lt));
    const armLUpper = lerp(18, 56, phoneLift) + Math.sin(lt * 2.3) * 2.5;
    const armLElbow = lerp(-12, 68, phoneLift);

    // Right arm gestures when speaking quotes
    const g1 = easeInOutCubic(invLerp(q1.appearAt - 0.2, q1.appearAt + 0.6, t));
    const armRUpper = lerp(-14, -54, g1) + Math.sin(lt * 2.6) * 3;
    const armRElbow = lerp(12, -52, g1);

    // 1:1 Likes counter locked strictly to visible filled heart icons (max 8 hearts)
    const totalHearts = 8;
    const heartProg = clamp(invLerp(s.start + 1.2, q2.end - 1.0, t), 0, 1);
    const filledHearts = Math.round(heartProg * totalHearts);
    let heartsSvg = "";
    for (let i = 0; i < totalHearts; i++) {
      const hx = -188 + i * 38;
      const isFilled = i < filledHearts;
      const fillCol = isFilled ? RED : "#E2DCD0";
      heartsSvg += `
        <g transform="translate(${hx}, 0) scale(0.95)">
          <path d="M 0 10 C -14 -2, -18 -14, -9 -18 C -3 -21, 0 -15, 0 -12 C 0 -15, 3 -21, 9 -18 C 18 -14, 14 -2, 0 10 Z"
                fill="${fillCol}" stroke="${INK}" stroke-width="3.2" stroke-linejoin="round"/>
        </g>`;
    }

    const q1Exit = q2.appearAt - 0.08;

    return `
      <!-- Night Phone Room Background -->
      <g transform="translate(960, 540) scale(${bgScale.toFixed(4)}) translate(-960, -540)">
        <image href="../example/bg/bg_phone_room.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
      </g>

      <!-- Guest Puppet holding smartphone prop -->
      <g transform="translate(360, 590) scale(${fgScale.toFixed(4)}) translate(-360, -590)">
        ${renderPuppet({
          x: 355,
          y: 620,
          scale: 1.05,
          hair: "brownShort",
          outfit: "navySuit",
          mouth: speakingQuote ? "talking" : "smile",
          talkOpen: vo * 0.9,
          legs: "seatedSuit",
          t: lt,
          blinkPeriod: 2.75,
          blinkPhase: 1.1,
          headTilt: Math.sin(lt * 2.0) * 3.0,
          gazeX: 7,
          gazeY: -1,
          browL: -4,
          browR: -6,
          armL: {
            upper: armLUpper,
            elbow: armLElbow,
            propSvg: renderPhoneProp(0.95, true),
          },
          armR: { upper: armRUpper, elbow: armRElbow },
        })}
      </g>

      ${renderTopicBadge("02 · SOCIAL MEDIA", RED, lt)}

      <!-- 1:1 Locked Likes Counter Strip (bottom-right under card) -->
      <g transform="translate(1235, 924)">
        <rect x="-250" y="-36" width="500" height="68" rx="16" fill="${PARCHMENT}" stroke="${INK}" stroke-width="4.5"/>
        <g transform="translate(-26, 2)">
          ${heartsSvg}
        </g>
        <text x="168" y="8" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="900" font-size="26" fill="${INK}">${filledHearts} LIKES</text>
      </g>

      <!-- Pre-quote framing pill -->
      ${t < q1.appearAt ? renderCalloutPill({
        x: 1235,
        y: 470,
        w: 720,
        h: 108,
        lines: ["THE DIGITAL RELIGION"],
        fill: PARCHMENT,
        textColor: INK,
        fontSize: 36,
        scale: easeOutBack(invLerp(s.start + 0.5, s.start + 0.9, t)),
        opacity: clamp(invLerp(s.start + 0.5, s.start + 0.8, t) * 2.5, 0, 1) * (1 - invLerp(q1.appearAt - 0.3, q1.appearAt, t)),
      }) : ""}

      <!-- Quote Card 1 (social_03) -->
      ${renderQuoteCard({
        text: q1.quote,
        attribution: q1.attribution,
        accent: RED,
        appearAt: q1.appearAt,
        exitAt: q1Exit,
        highlightWords: q1.highlightWords,
        x: 1235,
        y: 475,
        w: 1140,
      }, t)}

      <!-- Quote Card 2 (social_05) -->
      ${renderQuoteCard({
        text: q2.quote,
        attribution: q2.attribution,
        accent: RED,
        appearAt: q2.appearAt,
        exitAt: s.end,
        highlightWords: q2.highlightWords,
        x: 1235,
        y: 475,
        w: 1140,
      }, t)}
    `;
  }

  // =========================================================================
  // SCENE 4: ADDICTION (bg_late_night.png, Orange #E67E22 + Dotted-Grey Chain)
  // =========================================================================
  function renderScene4(t) {
    const { renderPuppet } = window.PuppetRig;
    const cues = getCues();
    const s = cues.scenes.S4;
    const dur = s.end - s.start;
    const lt = clamp(t - s.start, 0, dur);

    const q1 = cues.quotes.addiction_05;
    const q2 = cues.quotes.addiction_07;
    const speakingQuote = isQuoteSpeaking(t, ["addiction_05", "addiction_07"]);
    const vo = speakingQuote ? getVoiceEnergy(t) : 0;

    // Camera push-in 1.00 -> 1.13
    const camP = easeInOutCubic(invLerp(0, dur, lt));
    const bgScale = lerp(1.0, 1.11, camP);
    const fgScale = lerp(1.0, 1.13, camP);

    const g1 = easeInOutCubic(invLerp(q1.appearAt - 0.2, q1.appearAt + 0.5, t));
    const g2 = easeInOutCubic(invLerp(q2.appearAt - 0.2, q2.appearAt + 0.6, t));
    const armRUpper = lerp(-16, -58, g1) + g2 * 10 + Math.sin(lt * 2.0) * 2.8;
    const armRElbow = lerp(14, -46, g1) - g2 * 18;
    const armLUpper = lerp(16, 44, g2) + Math.sin(lt * 1.8 + 0.8) * 2.5;
    const armLElbow = lerp(-12, -38, g2);

    // Dotted-grey behavioral loop chain: TRIGGER -> HIT -> REPEAT (dotted because non-additive!)
    const chainP = easeOutCubic(invLerp(0.6, 1.6, lt));
    const q1Exit = q2.appearAt - 0.08;

    return `
      <!-- Late Night Rainy Bar Background -->
      <g transform="translate(960, 540) scale(${bgScale.toFixed(4)}) translate(-960, -540)">
        <image href="../example/bg/bg_late_night.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
      </g>

      <!-- Guest Puppet in foreground -->
      <g transform="translate(350, 590) scale(${fgScale.toFixed(4)}) translate(-350, -590)">
        ${renderPuppet({
          x: 345,
          y: 620,
          scale: 1.05,
          hair: "brownShort",
          outfit: "navySuit",
          eyeStyle: speakingQuote ? "normal" : "skeptical",
          mouth: speakingQuote ? "talking" : "smile",
          talkOpen: vo * 0.9,
          legs: "seatedSuit",
          t: lt,
          blinkPeriod: 3.0,
          blinkPhase: 0.4,
          headTilt: Math.sin(lt * 1.7) * 2.8,
          gazeX: 8,
          gazeY: 0,
          browL: -3,
          browR: -5,
          armL: { upper: armLUpper, elbow: armLElbow },
          armR: { upper: armRUpper, elbow: armRElbow },
        })}
      </g>

      ${renderTopicBadge("03 · ADDICTION & SILENCE", ORANGE, lt)}

      <!-- Dotted-grey non-additive behavioral chain at bottom-right -->
      <g transform="translate(1235, 928)" opacity="${chainP.toFixed(3)}">
        <!-- Pill 1: TRIGGER -->
        <rect x="-390" y="-30" width="196" height="58" rx="13" fill="${PARCHMENT}" stroke="${INK}" stroke-width="4.5"/>
        <text x="-292" y="7" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="800" font-size="23" fill="${INK}">TRIGGER</text>
        <!-- Dotted grey arrow 1 -->
        <line x1="-182" y1="-1" x2="-112" y2="-1" stroke="#94A3B8" stroke-width="5" stroke-dasharray="8 8" stroke-linecap="round"/>
        <polygon points="-116,-10 -98,-1 -116,8" fill="#94A3B8"/>
        <!-- Pill 2: HIT -->
        <rect x="-90" y="-30" width="180" height="58" rx="13" fill="${ORANGE}" stroke="${INK}" stroke-width="4.5"/>
        <text x="0" y="7" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="900" font-size="23" fill="#FFFFFF">CHEAP HIT</text>
        <!-- Dotted grey arrow 2 -->
        <line x1="102" y1="-1" x2="172" y2="-1" stroke="#94A3B8" stroke-width="5" stroke-dasharray="8 8" stroke-linecap="round"/>
        <polygon points="168,-10 186,-1 168,8" fill="#94A3B8"/>
        <!-- Pill 3: REPEAT -->
        <rect x="194" y="-30" width="196" height="58" rx="13" fill="${PARCHMENT}" stroke="${INK}" stroke-width="4.5"/>
        <text x="292" y="7" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="800" font-size="23" fill="${INK}">REPEAT</text>
      </g>

      <!-- Pre-quote framing pill -->
      ${t < q1.appearAt ? renderCalloutPill({
        x: 1235,
        y: 470,
        w: 760,
        h: 108,
        lines: ["BORROWING FROM TOMORROW"],
        fill: PARCHMENT,
        textColor: INK,
        fontSize: 34,
        scale: easeOutBack(invLerp(s.start + 0.5, s.start + 0.9, t)),
        opacity: clamp(invLerp(s.start + 0.5, s.start + 0.8, t) * 2.5, 0, 1) * (1 - invLerp(q1.appearAt - 0.3, q1.appearAt, t)),
      }) : ""}

      <!-- Quote Card 1 (addiction_05) -->
      ${renderQuoteCard({
        text: q1.quote,
        attribution: q1.attribution,
        accent: ORANGE,
        appearAt: q1.appearAt,
        exitAt: q1Exit,
        highlightWords: q1.highlightWords,
        x: 1235,
        y: 465,
        w: 1140,
      }, t)}

      <!-- Quote Card 2 (addiction_07) -->
      ${renderQuoteCard({
        text: q2.quote,
        attribution: q2.attribution,
        accent: ORANGE,
        appearAt: q2.appearAt,
        exitAt: s.end,
        highlightWords: q2.highlightWords,
        x: 1235,
        y: 465,
        w: 1140,
      }, t)}
    `;
  }

  // =========================================================================
  // SCENE 5: PASSION (bg_comedy_stage.png, Green #27A563)
  // =========================================================================
  function renderScene5(t) {
    const { renderPuppet } = window.PuppetRig;
    const cues = getCues();
    const s = cues.scenes.S5;
    const dur = s.end - s.start;
    const lt = clamp(t - s.start, 0, dur);

    const q1 = cues.quotes.passion_04;
    const q2 = cues.quotes.passion_06;
    const speakingQuote = isQuoteSpeaking(t, ["passion_04", "passion_06"]);
    const vo = speakingQuote ? getVoiceEnergy(t) : 0;

    // Camera push-in 1.00 -> 1.13
    const camP = easeInOutCubic(invLerp(0, dur, lt));
    const bgScale = lerp(1.0, 1.10, camP);
    const fgScale = lerp(1.0, 1.13, camP);

    const g1 = easeInOutCubic(invLerp(q1.appearAt - 0.2, q1.appearAt + 0.6, t));
    const g2 = easeInOutCubic(invLerp(q2.appearAt - 0.2, q2.appearAt + 0.6, t));
    const armRUpper = lerp(-12, -32, g1) + g2 * 12 + Math.sin(lt * 2.5) * 2.5;
    const armRElbow = lerp(10, -28, g1) - g2 * 10;
    const armLUpper = lerp(20, 62, g2) + Math.sin(lt * 2.2 + 1) * 3.0;
    const armLElbow = lerp(-12, 58, g2);

    const q1Exit = q2.appearAt - 0.08;

    return `
      <!-- Comedy Stage Background -->
      <g transform="translate(960, 540) scale(${bgScale.toFixed(4)}) translate(-960, -540)">
        <image href="../example/bg/bg_comedy_stage.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>
      </g>

      <!-- Guest Puppet on Comedy Stage with Foreground Stage Mic Stand -->
      <g transform="translate(360, 590) scale(${fgScale.toFixed(4)}) translate(-360, -590)">
        ${renderPuppet({
          x: 315,
          y: 610,
          scale: 1.05,
          hair: "brownShort",
          outfit: "navySuit",
          mouth: speakingQuote ? "talking" : "happyOpen",
          talkOpen: vo * 0.9,
          legs: "seatedSuit",
          t: lt,
          blinkPeriod: 2.8,
          blinkPhase: 0.8,
          headTilt: Math.sin(lt * 2.1) * 3.5,
          gazeX: 8,
          gazeY: -2,
          browL: -5,
          browR: -5,
          armL: { upper: armLUpper, elbow: armLElbow },
          armR: { upper: armRUpper, elbow: armRElbow },
        })}

        <!-- Foreground Stage Mic Stand cleanly beside Guest Puppet -->
        <g transform="translate(595, 945)">
          <ellipse cx="0" cy="0" rx="54" ry="13" fill="#2A2E35" stroke="${INK}" stroke-width="5.5"/>
          <rect x="-6" y="-365" width="12" height="365" fill="#475569" stroke="${INK}" stroke-width="5"/>
          <g transform="translate(-8, -372) rotate(-24)">
            <rect x="-14" y="-34" width="28" height="52" rx="13" fill="#1E293B" stroke="${INK}" stroke-width="5"/>
            <circle cx="0" cy="-34" r="17" fill="#64748B" stroke="${INK}" stroke-width="5"/>
          </g>
        </g>
      </g>

      ${renderTopicBadge("04 · PASSION & PLAY", GREEN, lt)}

      <!-- Pre-quote framing pill -->
      ${t < q1.appearAt ? renderCalloutPill({
        x: 1245,
        y: 485,
        w: 720,
        h: 108,
        lines: ["STEP OFF THE SIDELINES"],
        fill: PARCHMENT,
        textColor: INK,
        fontSize: 36,
        scale: easeOutBack(invLerp(s.start + 0.4, s.start + 0.8, t)),
        opacity: clamp(invLerp(s.start + 0.4, s.start + 0.7, t) * 2.5, 0, 1) * (1 - invLerp(q1.appearAt - 0.3, q1.appearAt, t)),
      }) : ""}

      <!-- Quote Card 1 (passion_04) -->
      ${renderQuoteCard({
        text: q1.quote,
        attribution: q1.attribution,
        accent: GREEN,
        appearAt: q1.appearAt,
        exitAt: q1Exit,
        highlightWords: q1.highlightWords,
        x: 1245,
        y: 495,
        w: 1120,
      }, t)}

      <!-- Quote Card 2 (passion_06) -->
      ${renderQuoteCard({
        text: q2.quote,
        attribution: q2.attribution,
        accent: GREEN,
        appearAt: q2.appearAt,
        exitAt: s.end,
        highlightWords: q2.highlightWords,
        x: 1245,
        y: 495,
        w: 1120,
      }, t)}
    `;
  }

  // =========================================================================
  // SCENE 6: DARK DECODED THESIS CARD + MANDATORY FAN DISCLAIMER
  // =========================================================================
  function renderScene6(t) {
    const cues = getCues();
    const s = cues.scenes.S6;
    const dur = Math.max(1.0, s.end - s.start);
    const lt = clamp(t - s.start, 0, dur);
    const camZoom = lerp(1.0, 1.06, easeInOutCubic(invLerp(0, dur, lt)));

    const pillP = invLerp(0.12, 0.48, lt);
    const pillSc = pillP > 0 ? easeOutBack(pillP) : 0;
    const pillOp = clamp(pillP * 2.8, 0, 1);

    const lines = [
      { text: "DON'T OUTSOURCE", start: 0.65, y: 446, color: "#FFFFFF" },
      { text: "YOUR ATTENTION.", start: 1.35, y: 542, color: "#FFFFFF" },
      { text: "STOP SCROLLING", start: 2.35, y: 658, color: YELLOW },
      { text: "AND START PLAYING.", start: 2.95, y: 754, color: YELLOW },
    ];

    const linesMarkup = lines
      .map((ln) => {
        const p = invLerp(ln.start, ln.start + 0.32, lt);
        if (p <= 0.01) return "";
        const dy = (1 - easeOutCubic(p)) * 22;
        const op = clamp(p * 1.9, 0, 1);
        return `
          <text x="960" y="${(ln.y + dy).toFixed(1)}" text-anchor="middle"
                font-family="Montserrat, sans-serif" font-weight="900" font-size="74"
                fill="${ln.color}" opacity="${op.toFixed(3)}" letter-spacing="1.2">${escapeXml(ln.text)}</text>`;
      })
      .join("");

    const footP = clamp(invLerp(0.4, 0.9, lt), 0, 1);

    return `
      <rect x="0" y="0" width="1920" height="1080" fill="url(#darkVignette)"/>

      <g transform="translate(960, 510) scale(${camZoom.toFixed(4)}) translate(-960, -510)">
        <g transform="translate(960, 268) scale(${pillSc.toFixed(3)})" opacity="${pillOp.toFixed(3)}">
          <rect x="-252" y="-56" width="504" height="112" rx="18" fill="${YELLOW}" stroke="#FFFFFF" stroke-width="7"/>
          <text x="0" y="21" text-anchor="middle"
                font-family="Montserrat, sans-serif" font-weight="900" font-size="60" fill="${INK}" letter-spacing="2">DECODED:</text>
        </g>
        ${linesMarkup}
      </g>

      <!-- Mandatory S6 Fan Disclaimer Footer -->
      <g opacity="${footP.toFixed(3)}">
        <rect x="180" y="968" width="1560" height="64" rx="14" fill="#1B1E23" stroke="#3A3D40" stroke-width="2.5" opacity="0.95"/>
        <text x="960" y="1008" text-anchor="middle"
              font-family="Inter, sans-serif" font-weight="600" font-size="22" fill="#E2E8F0">
          Unofficial fan explainer. Quotes: Jimmy Carr on The Joe Rogan Experience #2571. Watch the full episode on YouTube.
        </text>
      </g>
    `;
  }

  window.renderFrame = function (t) {
    const stage = document.getElementById("stage");
    const s = getCues().scenes;
    let content = "";
    if (t < s.S2.start) {
      content = renderScene1(t);
    } else if (t < s.S3.start) {
      content = renderScene2(t);
    } else if (t < s.S4.start) {
      content = renderScene3(t);
    } else if (t < s.S5.start) {
      content = renderScene4(t);
    } else if (t < s.S6.start) {
      content = renderScene5(t);
    } else {
      content = renderScene6(t);
    }
    stage.innerHTML = content;
  };
})();
