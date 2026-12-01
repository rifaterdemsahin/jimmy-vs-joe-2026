#!/usr/bin/env bash
set -euo pipefail
URL="https://www.youtube.com/watch?v=WdWVlQgkVe4"
OUT=data/source
yt-dlp --skip-download --write-auto-subs --sub-langs "en.*,en" --sub-format vtt \
  -o "$OUT/episode.%(ext)s" "$URL"
yt-dlp -x --audio-format mp3 --audio-quality 5 -o "$OUT/episode.%(ext)s" "$URL"
# low-res video only for speaker-check frame grabs (Phase 4)
yt-dlp -f "bv*[height<=480][ext=mp4]" -o "$OUT/episode_480p.%(ext)s" "$URL"
