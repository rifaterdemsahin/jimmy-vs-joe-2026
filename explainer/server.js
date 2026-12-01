#!/usr/bin/env node
'use strict';

const http = require('http');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const IS_FLY = Boolean(process.env.FLY_APP_NAME);
const PORT = IS_FLY
  ? parseInt(process.env.PORT || '8080', 10)
  : parseInt(process.env.STUDIO_PORT || '30840', 10);
const HOST = IS_FLY ? '0.0.0.0' : (process.env.STUDIO_HOST || undefined);

const ROOT_DIR = __dirname;
const PUBLIC_DIR = path.join(ROOT_DIR, 'public');
const SKILL_DIR = path.join(ROOT_DIR, 'viral-explainer-skill');

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.gif': 'image/gif',
  '.ico': 'image/x-icon',
  '.mp4': 'video/mp4',
  '.webm': 'video/webm',
  '.wav': 'audio/wav',
  '.mp3': 'audio/mpeg',
  '.ttf': 'font/ttf',
  '.woff2': 'font/woff2',
  '.woff': 'font/woff',
  '.txt': 'text/plain; charset=utf-8',
  '.md': 'text/markdown; charset=utf-8',
};

function safeCmd(cmd, args) {
  try {
    const out = execFileSync(cmd, args, {
      encoding: 'utf8',
      timeout: 2500,
      stdio: ['ignore', 'pipe', 'pipe'],
    }).trim();
    return { available: true, version: out.split('\n')[0].slice(0, 120) };
  } catch {
    return { available: false, version: null };
  }
}

function getPythonCheck() {
  const venvPy = path.join(ROOT_DIR, '.venv', 'bin', 'python');
  const pyBin = fs.existsSync(venvPy) ? venvPy : 'python3';
  const pyVer = safeCmd(pyBin, ['--version']);
  const pw = safeCmd(pyBin, ['-c', 'import playwright; print("installed")']);
  const tts = safeCmd(pyBin, ['-c', 'import edge_tts; print("installed")']);
  return {
    binary: fs.existsSync(venvPy) ? '.venv/bin/python' : 'python3',
    python: pyVer,
    playwright: pw,
    edgeTts: tts,
  };
}

function getArtifactStatus() {
  const mp4Path = path.join(SKILL_DIR, 'out', 'final-explainer.mp4');
  const envPath = path.join(SKILL_DIR, 'audio', 'vo_envelope.json');
  const preflightDir = path.join(SKILL_DIR, 'preflight');

  let video = { exists: false, sizeBytes: 0, sizeMB: '0.00', url: '/skill/out/final-explainer.mp4' };
  if (fs.existsSync(mp4Path)) {
    const st = fs.statSync(mp4Path);
    video = {
      exists: true,
      sizeBytes: st.size,
      sizeMB: (st.size / (1024 * 1024)).toFixed(2),
      mtime: st.mtime.toISOString(),
      url: '/skill/out/final-explainer.mp4',
    };
  }

  let envelope = { exists: false, duration: 56.0, fps: 30, frames: 0 };
  if (fs.existsSync(envPath)) {
    try {
      const data = JSON.parse(fs.readFileSync(envPath, 'utf8'));
      envelope = {
        exists: true,
        duration: data.duration || 56.0,
        fps: data.fps || 30,
        frames: data.frames || (data.rms ? data.rms.length : 0),
      };
    } catch {
      // ignore parse errors
    }
  }

  let preflight = [];
  if (fs.existsSync(preflightDir)) {
    preflight = fs
      .readdirSync(preflightDir)
      .filter((f) => f.endsWith('.png'))
      .sort()
      .map((filename) => {
        const m = filename.match(/^(.+)_t(\d+\.\d+)s\.png$/);
        return {
          filename,
          label: m ? m[1].replace(/_/g, ' ') : filename.replace('.png', ''),
          timestamp: m ? parseFloat(m[2]) : 0,
          url: `/skill/preflight/${encodeURIComponent(filename)}`,
        };
      });
  }

  return { video, envelope, preflight };
}

function sendJson(res, statusCode, obj) {
  const body = JSON.stringify(obj, null, 2);
  res.writeHead(statusCode, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-cache',
  });
  res.end(body);
}

function serveFile(req, res, filePath) {
  if (!fs.existsSync(filePath)) {
    res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('404 Not Found');
    return;
  }

  const stat = fs.statSync(filePath);
  if (stat.isDirectory()) {
    const idx = path.join(filePath, 'index.html');
    if (fs.existsSync(idx)) {
      return serveFile(req, res, idx);
    }
    res.writeHead(403, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('403 Forbidden');
    return;
  }

  const ext = path.extname(filePath).toLowerCase();
  const contentType = MIME_TYPES[ext] || 'application/octet-stream';
  const total = stat.size;
  const range = req.headers.range;

  // Support HTTP Byte-Range requests for smooth MP4 / WAV scrubbing
  if (range) {
    const match = /^bytes=(\d*)-(\d*)$/.exec(range);
    if (!match) {
      res.writeHead(416, { 'Content-Range': `bytes */${total}` });
      res.end();
      return;
    }
    const start = match[1] ? parseInt(match[1], 10) : 0;
    const end = match[2] ? Math.min(parseInt(match[2], 10), total - 1) : total - 1;
    if (start >= total || start > end) {
      res.writeHead(416, { 'Content-Range': `bytes */${total}` });
      res.end();
      return;
    }
    const chunkSize = end - start + 1;
    res.writeHead(206, {
      'Content-Range': `bytes ${start}-${end}/${total}`,
      'Accept-Ranges': 'bytes',
      'Content-Length': chunkSize,
      'Content-Type': contentType,
      'Cache-Control': ext === '.mp4' ? 'public, max-age=3600' : 'no-cache',
    });
    if (req.method === 'HEAD') {
      res.end();
      return;
    }
    fs.createReadStream(filePath, { start, end }).pipe(res);
    return;
  }

  const headers = {
    'Content-Type': contentType,
    'Content-Length': total,
    'Accept-Ranges': 'bytes',
    'Cache-Control': ['.png', '.ttf', '.woff2', '.mp4'].includes(ext)
      ? 'public, max-age=3600'
      : 'no-cache',
  };
  res.writeHead(200, headers);
  if (req.method === 'HEAD') {
    res.end();
    return;
  }
  fs.createReadStream(filePath).pipe(res);
}

function safeResolve(baseDir, relPath) {
  const cleaned = decodeURIComponent(relPath).replace(/^\/+/, '');
  const resolved = path.resolve(baseDir, cleaned);
  if (!resolved.startsWith(baseDir + path.sep) && resolved !== baseDir) {
    return null;
  }
  return resolved;
}

const PAGE_ROUTES = {
  '/': 'index.html',
  '/index.html': 'index.html',
  '/prerequisites': 'prerequisites.html',
  '/prerequisites.html': 'prerequisites.html',
  '/render': 'render.html',
  '/render.html': 'render.html',
  '/template': 'template.html',
  '/template.html': 'template.html',
};

const server = http.createServer((req, res) => {
  const urlObj = new URL(req.url, `http://${req.headers.host || 'localhost'}`);
  const pathname = urlObj.pathname;

  if (pathname === '/api/health') {
    return sendJson(res, 200, {
      status: 'ok',
      app: 'cartoon-explainer-videos',
      port: PORT,
      environment: process.env.FLY_APP_NAME ? 'fly.io' : 'local',
      flyRegion: process.env.FLY_REGION || null,
      timestamp: new Date().toISOString(),
    });
  }

  if (pathname === '/api/status') {
    const py = getPythonCheck();
    const artifacts = getArtifactStatus();
    return sendJson(res, 200, {
      environment: process.env.FLY_APP_NAME ? 'fly.io' : 'local',
      flyApp: process.env.FLY_APP_NAME || null,
      flyRegion: process.env.FLY_REGION || null,
      tools: {
        node: { available: true, version: process.version },
        python: py.python,
        playwright: py.playwright,
        edgeTts: py.edgeTts,
        ffmpeg: safeCmd('ffmpeg', ['-version']),
        ffprobe: safeCmd('ffprobe', ['-version']),
        flyctl: safeCmd('fly', ['version']),
      },
      artifacts,
    });
  }

  if (pathname === '/api/skill-files') {
    const readSafe = (p) => (fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : '');
    return sendJson(res, 200, {
      skillMd: readSafe(path.join(SKILL_DIR, 'SKILL.md')),
      setupMd: readSafe(path.join(SKILL_DIR, 'SETUP.md')),
      backgroundsMd: readSafe(path.join(SKILL_DIR, 'prompts', 'backgrounds.md')),
      exampleScript: readSafe(path.join(SKILL_DIR, 'example', 'script.txt')),
    });
  }

  if (PAGE_ROUTES[pathname]) {
    return serveFile(req, res, path.join(PUBLIC_DIR, PAGE_ROUTES[pathname]));
  }

  if (pathname.startsWith('/skill/')) {
    const target = safeResolve(SKILL_DIR, pathname.slice('/skill/'.length));
    if (!target) {
      res.writeHead(403, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('403 Forbidden');
      return;
    }
    return serveFile(req, res, target);
  }

  const publicTarget = safeResolve(PUBLIC_DIR, pathname);
  if (!publicTarget) {
    res.writeHead(403, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('403 Forbidden');
    return;
  }
  return serveFile(req, res, publicTarget);
});

const onListen = () => {
  console.log(`Viral Explainer Studio running at http://localhost:${PORT} (host=${HOST || 'dual-stack'})`);
};
if (HOST) {
  server.listen(PORT, HOST, onListen);
} else {
  server.listen(PORT, onListen);
}
