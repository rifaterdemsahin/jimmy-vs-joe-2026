#!/usr/bin/env python3
"""Parse VTT auto-captions from data/source/, deduplicate rolling lines,
merge into ~10-20s segments, and write data/transcript/episode.vtt and episode.txt.
Fallback to Whisper small.en if no VTT exists.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE_DIR = ROOT / "data" / "source"
TRANSCRIPT_DIR = ROOT / "data" / "transcript"


def ts_to_sec(ts: str) -> float:
    parts = ts.strip().split(":")
    if len(parts) == 3:
        h, m, s = parts
        return int(h) * 3600 + int(m) * 60 + float(s)
    elif len(parts) == 2:
        m, s = parts
        return int(m) * 60 + float(s)
    return float(parts[0])


def sec_to_hms(sec: float) -> str:
    sec_i = int(sec)
    h = sec_i // 3600
    m = (sec_i % 3600) // 60
    s = sec_i % 60
    return f"{h:02d}:{m:02d}:{s:02d}"


def clean_vtt_line(line: str) -> str:
    # Remove inline timestamp/c tags like <00:00:01.200><c>word</c>
    line = re.sub(r"<[^>]+>", "", line)
    line = line.replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<").replace("&nbsp;", " ")
    line = re.sub(r"\s+", " ", line).strip()
    return line


def parse_vtt(vtt_path: pathlib.Path):
    raw = vtt_path.read_text(encoding="utf-8", errors="replace")
    blocks = re.split(r"\n\s*\n", raw)
    cues = []
    header_re = re.compile(r"(\d{2}:\d{2}:\d{2}\.\d{3}|\d{2}:\d{2}\.\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}\.\d{3}|\d{2}:\d{2}\.\d{3})")

    for blk in blocks:
        lines = [ln.strip() for ln in blk.strip().splitlines() if ln.strip()]
        if not lines:
            continue
        m = None
        idx = 0
        for i, ln in enumerate(lines):
            m = header_re.search(ln)
            if m:
                idx = i
                break
        if not m:
            continue
        start_s = ts_to_sec(m.group(1))
        end_s = ts_to_sec(m.group(2))
        if end_s - start_s < 0.05:
            # 10ms rollup transition cue in YT auto-subs, skip or keep if unique
            pass
        text_lines = []
        for ln in lines[idx + 1:]:
            cl = clean_vtt_line(ln)
            if cl:
                text_lines.append(cl)
        if text_lines:
            cues.append((start_s, end_s, text_lines))

    # Deduplicate rolling YouTube auto-captions line by line
    deduped = []
    seen_recent = []
    for start_s, end_s, tlines in cues:
        for tl in tlines:
            # Skip exact match with any of the last 4 emitted lines
            if tl in seen_recent[-4:]:
                continue
            # Also check if previous line is a prefix of current line (progressive word reveal)
            if deduped and tl.startswith(deduped[-1][1]) and (start_s - deduped[-1][0]) < 5.0:
                deduped[-1] = (deduped[-1][0], tl)
                seen_recent[-1] = tl
                continue
            # Also check overlap suffix/prefix between consecutive lines
            if deduped:
                prev_words = deduped[-1][1].split()
                curr_words = tl.split()
                max_ov = min(len(prev_words), len(curr_words))
                ov_len = 0
                for k in range(max_ov, 1, -1):
                    if prev_words[-k:] == curr_words[:k]:
                        ov_len = k
                        break
                if ov_len > 0:
                    rem = " ".join(curr_words[ov_len:]).strip()
                    if not rem:
                        seen_recent.append(tl)
                        continue
                    deduped.append((start_s, rem))
                    seen_recent.append(tl)
                    continue
            deduped.append((start_s, tl))
            seen_recent.append(tl)

    # Merge into ~12-18s segments
    segments = []
    cur_start = None
    cur_texts = []
    for s, txt in deduped:
        if cur_start is None:
            cur_start = s
            cur_texts = [txt]
        elif (s - cur_start) >= 14.0:
            merged = re.sub(r"\s+", " ", " ".join(cur_texts)).strip()
            if merged:
                segments.append((cur_start, merged))
            cur_start = s
            cur_texts = [txt]
        else:
            cur_texts.append(txt)
    if cur_start is not None and cur_texts:
        merged = re.sub(r"\s+", " ", " ".join(cur_texts)).strip()
        if merged:
            segments.append((cur_start, merged))

    return segments


def main():
    TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)
    vtts = sorted(SOURCE_DIR.glob("episode*.vtt"))
    if vtts:
        src_vtt = vtts[0]
        dst_vtt = TRANSCRIPT_DIR / "episode.vtt"
        shutil.copyfile(src_vtt, dst_vtt)
        segments = parse_vtt(src_vtt)
    else:
        mp3 = SOURCE_DIR / "episode.mp3"
        if not mp3.exists():
            print("ERROR: Neither episode*.vtt nor episode.mp3 found in data/source/", file=sys.stderr)
            sys.exit(1)
        print("No VTT found; running Whisper small.en fallback...")
        subprocess.run([
            "whisper", str(mp3),
            "--model", "small.en",
            "--language", "en",
            "--output_format", "all",
            "--output_dir", str(TRANSCRIPT_DIR),
        ], check=True)
        jpath = TRANSCRIPT_DIR / "episode.json"
        data = json.loads(jpath.read_text(encoding="utf-8"))
        segments = []
        cur_start = None
        cur_texts = []
        for seg in data.get("segments", []):
            s = float(seg["start"])
            t = seg["text"].strip()
            if not t:
                continue
            if cur_start is None:
                cur_start = s
                cur_texts = [t]
            elif (s - cur_start) >= 14.0:
                segments.append((cur_start, " ".join(cur_texts)))
                cur_start = s
                cur_texts = [t]
            else:
                cur_texts.append(t)
        if cur_start is not None and cur_texts:
            segments.append((cur_start, " ".join(cur_texts)))

    # Ensure no 3+ consecutive identical lines
    out_lines = []
    prev_txt = None
    rep_count = 0
    for s, txt in segments:
        if txt == prev_txt:
            rep_count += 1
            if rep_count >= 2:
                continue
        else:
            prev_txt = txt
            rep_count = 0
        out_lines.append(f"[{sec_to_hms(s)}] {txt}")

    out_txt = TRANSCRIPT_DIR / "episode.txt"
    out_txt.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(out_lines)} segments to {out_txt} (last: {out_lines[-1][:12] if out_lines else 'none'})")


if __name__ == "__main__":
    main()
