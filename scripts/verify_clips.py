#!/usr/bin/env python3
"""Phase 4: Cut candidate audio clips, transcribe verbatim with Whisper medium.en
(loading the model once for speed), offset word timestamps back to episode time,
and grab midpoint + ±3s video frames for visual speaker verification.

Usage:
  explainer/.venv/bin/python scripts/verify_clips.py --extract
  explainer/.venv/bin/python scripts/verify_clips.py --build-catalog
"""
import argparse
import json
import math
import pathlib
import subprocess
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
CANDIDATES_JSON = ROOT / "data" / "candidates.json"
CLIPS_DIR = ROOT / "data" / "transcript" / "clips"
FRAMES_DIR = ROOT / "data" / "frames"
MP3_PATH = ROOT / "data" / "source" / "episode.mp3"
MP4_PATH = ROOT / "data" / "source" / "episode_480p.mp4"
QUOTES_JSON = ROOT / "data" / "quotes.json"
QUOTES_MD = ROOT / "data" / "quotes.md"


def sec_to_hms(sec: float) -> str:
    s_i = int(sec)
    return f"{s_i // 3600:02d}:{(s_i % 3600) // 60:02d}:{s_i % 60:02d}"


def run_extract():
    import whisper

    CLIPS_DIR.mkdir(parents=True, exist_ok=True)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    candidates = json.loads(CANDIDATES_JSON.read_text(encoding="utf-8"))

    print("Loading Whisper medium.en model...", flush=True)
    t0 = time.time()
    model = whisper.load_model("medium.en")
    print(f"Model loaded in {time.time() - t0:.1f}s", flush=True)

    for idx, c in enumerate(candidates, 1):
        cid = c["id"]
        start_s = float(c["start_s"])
        end_s = float(c["end_s"])
        clip_start = max(0.0, start_s - 5.0)
        clip_end = min(10235.0, end_s + 5.0)
        mid = (start_s + end_s) / 2.0

        # 1. Grab frames (<id>.jpg, <id>_a.jpg, <id>_b.jpg)
        for suffix, ts in [("", mid), ("_a", max(0.0, mid - 3.0)), ("_b", min(10235.0, mid + 3.0))]:
            out_jpg = FRAMES_DIR / f"{cid}{suffix}.jpg"
            if not out_jpg.exists():
                subprocess.run(
                    [
                        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                        "-ss", f"{ts:.2f}",
                        "-i", str(MP4_PATH),
                        "-frames:v", "1",
                        str(out_jpg),
                    ],
                    check=True,
                )

        # 2. Cut clip & re-transcribe with Whisper medium.en
        out_json = CLIPS_DIR / f"{cid}.json"
        if out_json.exists():
            print(f"[{idx}/{len(candidates)}] {cid}: clip JSON already exists, skipping", flush=True)
            continue

        tmp_wav = pathlib.Path(f"/tmp/jvj_{cid}.wav")
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-ss", f"{clip_start:.2f}",
                "-to", f"{clip_end:.2f}",
                "-i", str(MP3_PATH),
                "-ac", "1", "-ar", "16000",
                str(tmp_wav),
            ],
            check=True,
        )

        tc = time.time()
        res = model.transcribe(
            str(tmp_wav),
            language="en",
            word_timestamps=True,
            fp16=False,
        )
        tmp_wav.unlink(missing_ok=True)

        # Offset timestamps back to episode time
        segments_out = []
        for seg in res.get("segments", []):
            words_out = []
            for w in seg.get("words", []):
                words_out.append({
                    "word": w["word"],
                    "start": round(float(w["start"]) + clip_start, 2),
                    "end": round(float(w["end"]) + clip_start, 2),
                    "probability": round(float(w.get("probability", 1.0)), 3),
                })
            segments_out.append({
                "id": seg["id"],
                "start": round(float(seg["start"]) + clip_start, 2),
                "end": round(float(seg["end"]) + clip_start, 2),
                "text": seg["text"].strip(),
                "words": words_out,
            })

        payload = {
            "id": cid,
            "clip_start_s": round(clip_start, 2),
            "clip_end_s": round(clip_end, 2),
            "text": res.get("text", "").strip(),
            "segments": segments_out,
        }
        out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[{idx}/{len(candidates)}] {cid} ({time.time() - tc:.1f}s): {payload['text'][:90]}...", flush=True)


def build_markdown(quotes_data):
    quotes = quotes_data["quotes"]
    topic_titles = [
        ("ai", "AI"),
        ("social_media", "Social Media"),
        ("addiction", "Addiction"),
        ("passion", "Passion"),
    ]
    lines = [
        "# Jimmy Carr Quotes Catalog — JRE #2571",
        "",
        f"Source: [{quotes_data['source']['title']}]({quotes_data['source']['url']})",
        "",
    ]

    for tid, title in topic_titles:
        lines.append(f"## {title}")
        lines.append("")
        t_quotes = [
            q for q in quotes
            if tid in q["topics"]
            and q["include"]
            and q["wording_verified"]
            and q["speaker_verified"]
        ]
        if not t_quotes:
            lines.append("_No verified quotes._")
            lines.append("")
            continue
        for q in t_quotes:
            lines.append(f'> "{q["quote"]}"')
            lines.append(f'— Jimmy Carr, JRE #2571 [{q["timestamp"]}]({q["youtube_url"]})  ✅ verified (`{q["id"]}`)')
            lines.append("")

    unverified = [
        q for q in quotes
        if not (q["include"] and q["wording_verified"] and q["speaker_verified"])
    ]
    lines.append("## Needs human review")
    lines.append("")
    if not unverified:
        lines.append("_None._")
    else:
        for q in unverified:
            reason = q.get("notes", "Excluded or unverified")
            spk = q["speaker"].capitalize()
            lines.append(f'> "{q["quote"]}"')
            lines.append(f'— {spk}, JRE #2571 [{q["timestamp"]}]({q["youtube_url"]})  ⚠️ `{q["id"]}` — {reason}')
            lines.append("")

    QUOTES_MD.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {QUOTES_MD}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--extract", action="store_true", help="Cut clips, run Whisper medium.en, grab frames")
    ap.add_argument("--build-md", action="store_true", help="Regenerate data/quotes.md from data/quotes.json")
    args = ap.parse_args()

    if args.extract:
        run_extract()
    elif args.build_md:
        data = json.loads(QUOTES_JSON.read_text(encoding="utf-8"))
        build_markdown(data)
    else:
        ap.error("Specify --extract or --build-md")


if __name__ == "__main__":
    main()
