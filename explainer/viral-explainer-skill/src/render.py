#!/usr/bin/env python3
"""Deterministic 30.00 fps Playwright Chromium -> FFmpeg H.264 BT.709 Renderer.
Usage:
  python3 src/render.py --preflight   # Render key 1920x1080 PNG stills from every scene (~2s)
  python3 src/render.py --full        # Render full 30.00 fps MP4 to out/video_silent.mp4
"""
import argparse
import json
import pathlib
import platform
import subprocess
import time

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML_PATH = ROOT / "src" / "index.html"
ENVELOPE_PATH = ROOT / "audio" / "vo_envelope.json"
PREFLIGHT_DIR = ROOT / "preflight"
OUT_DIR = ROOT / "out"

FPS = 30
DEFAULT_DURATION = 56.00

PREFLIGHT_SHOTS = [
    ("01a_s1_foodcourt_hook", 4.60),
    ("01b_s1_foodcourt_245m", 8.80),
    ("02a_s2_office_clipboard", 13.40),
    ("02b_s2_office_report", 18.20),
    ("03a_s3_early_sales_hl", 21.50),
    ("03b_s3_report_highlight", 25.80),
    ("04_s4_cash_breakdown", 35.60),
    ("05a_s5_waffle_midfill", 40.97),
    ("05b_s5_waffle_65c", 42.60),
    ("06a_s6_warehouse_card", 44.80),
    ("06b_s6_split_map_pins", 50.45),
    ("07_s7_decoded_dark", 55.20),
]


def load_envelope():
    if ENVELOPE_PATH.exists():
        return json.loads(ENVELOPE_PATH.read_text(encoding="utf-8"))
    return {"fps": FPS, "duration": DEFAULT_DURATION, "rms": []}


def find_fallback_browser():
    """Fallback browser discovery if Playwright's default headless shell is not downloaded."""
    candidates = []
    if platform.system() == "Darwin":
        cache_dir = pathlib.Path.home() / "Library" / "Caches" / "ms-playwright"
        if cache_dir.exists():
            candidates.extend(sorted(cache_dir.glob("chromium_headless_shell-*/**/chrome-headless-shell"), reverse=True))
        candidates.append(pathlib.Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"))
    elif platform.system() == "Linux":
        for p in ("/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome"):
            candidates.append(pathlib.Path(p))
    for c in candidates:
        if c.exists():
            return str(c)
    return None


def launch_browser(playwright):
    args = [
        "--use-mock-keychain",
        "--password-store=basic",
        "--allow-file-access-from-files",
        "--disable-gpu-sandbox",
        "--font-render-hinting=none",
    ]
    try:
        return playwright.chromium.launch(headless=True, args=args)
    except Exception:
        exe = find_fallback_browser()
        if not exe:
            raise
        return playwright.chromium.launch(headless=True, executable_path=exe, args=args)


def open_page(playwright):
    browser = launch_browser(playwright)
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        device_scale_factor=1,
    )
    page = context.new_page()
    page.goto(HTML_PATH.as_uri(), wait_until="load")
    page.evaluate("() => document.fonts.ready")
    env = load_envelope()
    page.evaluate("(env) => { window.VO_ENVELOPE = env; }", env)
    # Preload background images cleanly across room scenes
    for sample_t in (1.0, 12.0, 44.0):
        page.evaluate("(t) => window.renderFrame(t)", sample_t)
        page.evaluate(
            """() => Promise.all(
                Array.from(document.querySelectorAll('image')).map(img => new Promise(res => {
                    const href = img.getAttribute('href');
                    if (!href) return res();
                    const im = new Image();
                    im.onload = () => res();
                    im.onerror = () => res();
                    im.src = href;
                }))
            )"""
        )
    # Warmup compositor pass so first captured PNG never has a partial tile wrap
    page.evaluate("() => { window.renderFrame(0); return new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }")
    page.screenshot(type="png")
    return browser, page


def run_preflight():
    PREFLIGHT_DIR.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    with sync_playwright() as p:
        browser, page = open_page(p)
        for name, ts in PREFLIGHT_SHOTS:
            page.evaluate("(t) => window.renderFrame(t)", ts)
            out_png = PREFLIGHT_DIR / f"{name}_t{ts:05.2f}s.png"
            page.screenshot(path=str(out_png), type="png")
            print(f"PREFLIGHT saved: {out_png.name}")
        browser.close()
    dt = time.time() - t0
    print(f"Preflight complete ({len(PREFLIGHT_SHOTS)} stills in {dt:.2f}s)")


def run_full(duration: float):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = OUT_DIR / "video_silent.mp4"
    total_frames = int(round(duration * FPS))
    t0 = time.time()

    ff_cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-framerate", str(FPS),
        "-f", "image2pipe",
        "-vcodec", "png",
        "-i", "-",
        "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "17",
        "-pix_fmt", "yuv420p",
        "-bsf:v", "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None

    with sync_playwright() as p:
        browser, page = open_page(p)
        try:
            for f in range(total_frames):
                ts = f / float(FPS)
                page.evaluate("(t) => window.renderFrame(t)", ts)
                proc.stdin.write(page.screenshot(type="png"))
                if (f + 1) % 150 == 0 or f == total_frames - 1:
                    el = time.time() - t0
                    fps_eff = (f + 1) / max(el, 1e-3)
                    print(f"  rendered {f+1}/{total_frames} frames ({ts:5.2f}s) | {fps_eff:4.1f} fps | {el:5.1f}s", flush=True)
        finally:
            proc.stdin.close()
            browser.close()

    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg exited with code {rc}")
    print(f"FULL RENDER OK: {out_mp4} ({total_frames} frames @ {FPS}fps in {time.time() - t0:.1f}s)")


def main():
    ap = argparse.ArgumentParser(description="Deterministic 30fps Playwright + FFmpeg explainer renderer.")
    ap.add_argument("--preflight", action="store_true", help="Render 1920x1080 verification stills for every scene")
    ap.add_argument("--full", action="store_true", help="Render full 30fps video to out/video_silent.mp4")
    ap.add_argument("--duration", type=float, default=DEFAULT_DURATION, help="Video duration in seconds")
    args = ap.parse_args()
    if args.preflight:
        run_preflight()
    elif args.full:
        run_full(args.duration)
    else:
        ap.error("Specify --preflight or --full")


if __name__ == "__main__":
    main()
