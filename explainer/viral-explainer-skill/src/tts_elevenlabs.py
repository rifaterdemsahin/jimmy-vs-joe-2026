#!/usr/bin/env python3
"""Optional ElevenLabs Voiceover Generator (requires ELEVENLABS_API_KEY env var).
Reads example/script.txt (or --script PATH), writes:
  audio/vo.wav             (48 kHz stereo PCM WAV)
  audio/vo_alignment.json  (character-level timestamps)
  audio/vo_envelope.json   (30 fps RMS amplitude envelope for puppet lip-sync)
"""
import argparse
import base64
import json
import math
import os
import pathlib
import struct
import subprocess
import sys
import urllib.request
import wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "audio"
DEFAULT_SCRIPT = ROOT / "example" / "script.txt"
DEFAULT_VOICE_ID = "cjVigY5qzO86Huf0OWal"  # Calm American male documentary voice
DEFAULT_MODEL_ID = "eleven_multilingual_v2"


def compute_envelope(wav_path: pathlib.Path, fps: int = 30):
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        nch = wf.getnchannels()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    dur = nframes / float(sr)
    samples = struct.unpack(f"<{len(raw) // 2}h", raw)
    mono = [samples[i] / 32768.0 for i in range(0, len(samples), nch)]
    step = sr / float(fps)
    rms_list = []
    for f in range(int(math.ceil(dur * fps))):
        s0, s1 = int(f * step), min(len(mono), int((f + 1) * step))
        seg = mono[s0:s1]
        rms_list.append(math.sqrt(sum(x * x for x in seg) / len(seg)) if seg else 0.0)
    p95 = sorted(rms_list)[int(len(rms_list) * 0.95)] if rms_list else 0.1
    scale = max(p95, 1e-4)
    norm = [round(min(1.0, r / scale), 4) for r in rms_list]
    return {"fps": fps, "duration": round(dur, 4), "frames": len(norm), "rms": norm}


def main():
    ap = argparse.ArgumentParser(description="Optional ElevenLabs documentary VO generator.")
    ap.add_argument("--script", type=pathlib.Path, default=DEFAULT_SCRIPT)
    ap.add_argument("--voice-id", default=DEFAULT_VOICE_ID)
    ap.add_argument("--model-id", default=DEFAULT_MODEL_ID)
    args = ap.parse_args()

    env_var = "ELEVENLABS_API_KEY"
    el_cred = os.getenv(env_var, "").strip()
    if not el_cred:
        print(f"Set {env_var} first, or use the $0 generator: python3 src/tts_free.py", file=sys.stderr)
        sys.exit(1)

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    text = args.script.read_text(encoding="utf-8").strip()

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{args.voice_id}/with-timestamps?output_format=mp3_44100_192"
    payload = json.dumps({
        "text": text,
        "model_id": args.model_id,
        "voice_settings": {
            "stability": 0.56,
            "similarity_boost": 0.78,
            "style": 0.12,
            "use_speaker_boost": True,
        },
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "xi-api-key": el_cred,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        body = json.loads(resp.read().decode("utf-8"))

    raw_mp3 = AUDIO_DIR / "vo_raw.mp3"
    raw_mp3.write_bytes(base64.b64decode(body["audio_base64"]))
    align = body.get("alignment") or body.get("normalized_alignment") or {}
    (AUDIO_DIR / "vo_alignment.json").write_text(json.dumps(align, indent=2), encoding="utf-8")

    vo_wav = AUDIO_DIR / "vo.wav"
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(raw_mp3),
            "-af", "aresample=48000,highpass=f=70,pan=stereo|c0=c0|c1=c0",
            "-c:a", "pcm_s16le", str(vo_wav),
        ],
        check=True,
    )

    env = compute_envelope(vo_wav, fps=30)
    (AUDIO_DIR / "vo_envelope.json").write_text(json.dumps(env), encoding="utf-8")
    print(f"VO READY (ElevenLabs): {vo_wav} | dur={env['duration']}s | chars={len(text)}")


if __name__ == "__main__":
    main()
