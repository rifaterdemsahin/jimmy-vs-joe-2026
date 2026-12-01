#!/usr/bin/env python3
"""$0 Free Documentary Voiceover Generator (edge-tts with macOS say & silent fallback).
Reads example/script.txt (or --script PATH), writes:
  audio/vo.wav          (48 kHz stereo PCM WAV)
  audio/vo_envelope.json (30 fps normalized RMS amplitude envelope for puppet lip-sync)
"""
import argparse
import asyncio
import json
import math
import pathlib
import platform
import shutil
import struct
import subprocess
import wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "audio"
DEFAULT_SCRIPT = ROOT / "example" / "script.txt"
DEFAULT_VOICE = "en-US-AndrewNeural"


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


async def synth_edge_tts(text: str, out_mp3: pathlib.Path, voice: str):
    import edge_tts  # type: ignore

    comm = edge_tts.Communicate(text, voice=voice, rate="-2%")
    await comm.save(str(out_mp3))


def convert_to_48k_stereo(src: pathlib.Path, dst: pathlib.Path):
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(src),
            "-af", "aresample=48000,highpass=f=70,pan=stereo|c0=c0|c1=c0",
            "-c:a", "pcm_s16le", str(dst),
        ],
        check=True,
    )


def main():
    ap = argparse.ArgumentParser(description="$0 free documentary voiceover generator.")
    ap.add_argument("--script", type=pathlib.Path, default=DEFAULT_SCRIPT)
    ap.add_argument("--voice", default=DEFAULT_VOICE, help="edge-tts neural voice name")
    args = ap.parse_args()

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    text = args.script.read_text(encoding="utf-8").strip()
    vo_wav = AUDIO_DIR / "vo.wav"
    raw_mp3 = AUDIO_DIR / "vo_raw.mp3"

    backend = "edge-tts"
    try:
        asyncio.run(synth_edge_tts(text, raw_mp3, args.voice))
        convert_to_48k_stereo(raw_mp3, vo_wav)
    except Exception as exc:
        print(f"edge-tts unavailable ({exc}); checking local fallback...")
        if platform.system() == "Darwin" and shutil.which("say"):
            backend = "macos-say"
            aiff = AUDIO_DIR / "vo_raw.aiff"
            subprocess.run(["say", "-r", "165", "-o", str(aiff), text], check=True)
            convert_to_48k_stereo(aiff, vo_wav)
            aiff.unlink(missing_ok=True)
        else:
            backend = "silent-timing-stub"
            est_sec = max(10.0, len(text.split()) / 2.6)
            subprocess.run(
                [
                    "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                    "-f", "lavfi", "-t", f"{est_sec:.2f}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-c:a", "pcm_s16le", str(vo_wav),
                ],
                check=True,
            )

    env = compute_envelope(vo_wav, fps=30)
    (AUDIO_DIR / "vo_envelope.json").write_text(json.dumps(env), encoding="utf-8")
    print(f"VO READY ({backend}): {vo_wav} | dur={env['duration']}s | envelope={env['frames']} frames")


if __name__ == "__main__":
    main()
