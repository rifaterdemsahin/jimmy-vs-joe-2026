#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');

const ROOT = __dirname ? path.resolve(__dirname, '..') : process.cwd();

const requiredFiles = [
  'server.js',
  'package.json',
  'Dockerfile',
  'fly.toml',
  'README.md',
  'public/styles.css',
  'public/nav.js',
  'public/index.html',
  'public/prerequisites.html',
  'public/render.html',
  'public/template.html',
  'viral-explainer-skill/SKILL.md',
  'viral-explainer-skill/SETUP.md',
  'viral-explainer-skill/prompts/backgrounds.md',
  'viral-explainer-skill/src/index.html',
  'viral-explainer-skill/src/puppet.js',
  'viral-explainer-skill/src/mapdata.js',
  'viral-explainer-skill/src/scenes.js',
  'viral-explainer-skill/src/render.py',
  'viral-explainer-skill/src/tts_free.py',
  'viral-explainer-skill/src/mix_audio.py',
  'viral-explainer-skill/out/final-explainer.mp4',
];

let missing = [];
for (const rel of requiredFiles) {
  const abs = path.join(ROOT, rel);
  if (!fs.existsSync(abs)) {
    missing.push(rel);
  }
}

if (missing.length) {
  console.error('BUILD VERIFY FAILED — Missing required files:\n - ' + missing.join('\n - '));
  process.exit(1);
}

const mp4Size = fs.statSync(path.join(ROOT, 'viral-explainer-skill/out/final-explainer.mp4')).size;
if (mp4Size < 500000) {
  console.error(`BUILD VERIFY FAILED — final-explainer.mp4 is unexpectedly small (${mp4Size} bytes)`);
  process.exit(1);
}

const preflightDir = path.join(ROOT, 'viral-explainer-skill/preflight');
const stills = fs.existsSync(preflightDir)
  ? fs.readdirSync(preflightDir).filter((f) => f.endsWith('.png'))
  : [];

console.log(`BUILD VERIFY OK: ${requiredFiles.length} core files present, video=${(mp4Size / (1024 * 1024)).toFixed(2)} MB, preflight stills=${stills.length}`);
