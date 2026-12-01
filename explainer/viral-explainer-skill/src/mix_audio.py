#!/usr/bin/env python3
"""100% Self-Contained $0 Audio Mixer & Two-Pass Linear Loudnorm Master.
- Uses audio/vo.wav (run src/tts_free.py or src/tts_elevenlabs.py first)
- Uses optional assets/audio/bed.wav, OR synthesizes a gentle non-looping warm ambient pad at $0
- Synthesizes subtle, crisp, pitch-varied UI pop/swipe/click/sub SFX aligned to scene beats
- Masters via verified two-pass LINEAR loudnorm (-14.0 LUFS, -1.5 dBTP) at 48 kHz stereo
- Muxes cleanly with out/video_silent.mp4 -> out/final-explainer.mp4 (BT.709 H.264 + AAC)
"""
import json
import math
import pathlib
import random
import re
import struct
import subprocess
import sys
import wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "audio"
OUT_DIR = ROOT / "out"
CUSTOM_AUDIO = ROOT / "assets" / "audio"

VO_WAV = AUDIO_DIR / "vo.wav"
VIDEO_SILENT = OUT_DIR / "video_silent.mp4"
FINAL_MP4 = OUT_DIR / "final-explainer.mp4"

SR = 48000
DEFAULT_DURATION = 105.140

# Scene-aligned UI/editorial SFX cues: (time_sec, kind, gain_scale, pitch_hz)
# Soft "pop" at each quote-card appearAt, "swipe" at each scene change, "sub" at DECODED reveal
SFX_EVENTS = [
    (0.25,  "pop",   0.17, 540),   # S1 Hook title reveal
    (0.85,  "click", 0.14, 720),   # S1 Subtitle pill
    (9.65,  "swipe", 0.15, 480),   # S2 AI scene change
    (15.77, "pop",   0.17, 560),   # ai_04 quote card appearAt
    (23.73, "pop",   0.17, 590),   # ai_08 quote card appearAt
    (30.53, "swipe", 0.15, 465),   # S3 Social Media scene change
    (36.97, "pop",   0.17, 530),   # social_03 quote card appearAt
    (48.37, "pop",   0.17, 575),   # social_05 quote card appearAt
    (55.08, "swipe", 0.15, 450),   # S4 Addiction scene change
    (60.55, "pop",   0.17, 515),   # addiction_05 quote card appearAt
    (66.31, "pop",   0.17, 550),   # addiction_07 quote card appearAt
    (77.25, "swipe", 0.15, 495),   # S5 Passion scene change
    (81.31, "pop",   0.17, 585),   # passion_04 quote card appearAt
    (91.11, "pop",   0.17, 615),   # passion_06 quote card appearAt
    (97.05, "swipe", 0.16, 470),   # S6 Decoded scene change
    (97.17, "sub",   0.26,  62),   # DECODED reveal sub-bass
]


def run(cmd, capture=False):
    if capture:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        return res.stdout, res.stderr
    subprocess.run(cmd, check=True)
    return "", ""


def probe_duration(path: pathlib.Path) -> float:
    out, _ = run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture=True,
    )
    return float(out.strip())


def measure_lufs(wav_path: pathlib.Path):
    _, err = run(
        [
            "ffmpeg", "-hide_banner", "-i", str(wav_path),
            "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11:print_format=json",
            "-f", "null", "-",
        ],
        capture=True,
    )
    m = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", err, flags=re.S)
    if not m:
        raise RuntimeError(f"Could not parse loudnorm stats:\n{err[-600:]}")
    return json.loads(m[-1])


def write_stereo_wav(path: pathlib.Path, left, right):
    n = min(len(left), len(right))
    buf = bytearray(n * 4)
    for i in range(n):
        lv = max(-32767, min(32767, int(left[i] * 32767.0)))
        rv = max(-32767, min(32767, int(right[i] * 32767.0)))
        struct.pack_into("<hh", buf, i * 4, lv, rv)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(buf)


def synth_ambient_bed(out_wav: pathlib.Path, duration: float):
    """Synthesize a calm, minimal, non-looping documentary chord bed (empty 1-3kHz speech range)."""
    n = int(round(duration * SR))
    chords = [
        (130.81, 196.00, 246.94, 293.66),  # Cmaj9
        (110.00, 164.81, 220.00, 261.63),  # Am7
        (174.61, 220.00, 261.63, 329.63),  # Fmaj7
        (146.83, 220.00, 261.63, 329.63),  # Dm9
        (130.81, 196.00, 246.94, 329.63),  # Cmaj7
        (98.00,  146.83, 196.00, 246.94),  # G6
        (130.81, 196.00, 246.94, 293.66),  # Cmaj9
    ]
    seg_len = duration / len(chords)
    left = [0.0] * n
    right = [0.0] * n
    for i in range(n):
        t = i / float(SR)
        ci = min(len(chords) - 1, int(t / seg_len))
        local_u = (t - ci * seg_len) / seg_len
        # Smooth chord crossfade envelope + subtle slow breath
        chord_env = math.sin(min(1.0, local_u * 8.0) * math.pi * 0.5) * math.sin(min(1.0, (1.0 - local_u) * 8.0) * math.pi * 0.5)
        breath = 0.85 + 0.15 * math.sin(2.0 * math.pi * 0.16 * t)
        fade_in = min(1.0, t / 0.8)
        fade_out = min(1.0, max(0.0, (duration - t) / 2.4))
        g = 0.085 * chord_env * breath * fade_in * fade_out
        freqs = chords[ci]
        sl = (
            0.55 * math.sin(2.0 * math.pi * freqs[0] * t)
            + 0.25 * math.sin(2.0 * math.pi * freqs[1] * t + 0.3)
            + 0.12 * math.sin(2.0 * math.pi * freqs[2] * t + 1.1)
            + 0.08 * math.sin(2.0 * math.pi * freqs[3] * t + 2.0)
        )
        sr_v = (
            0.55 * math.sin(2.0 * math.pi * (freqs[0] * 1.001) * t + 0.2)
            + 0.25 * math.sin(2.0 * math.pi * (freqs[1] * 0.999) * t + 0.7)
            + 0.12 * math.sin(2.0 * math.pi * (freqs[2] * 1.002) * t + 1.5)
            + 0.08 * math.sin(2.0 * math.pi * (freqs[3] * 0.998) * t + 2.4)
        )
        left[i] = sl * g
        right[i] = sr_v * g
    write_stereo_wav(out_wav, left, right)


def synth_sfx_stem(out_wav: pathlib.Path, duration: float):
    """Synthesize subtle tactile editorial UI SFX + uncorrelated ultra-quiet air bed."""
    n = int(round(duration * SR))
    rng = random.Random(2025)
    # Ultra-quiet uncorrelated air floor (-76 dBFS) so silence spans never degenerate
    left = [(rng.random() * 2.0 - 1.0) * 0.00012 for _ in range(n)]
    right = [(rng.random() * 2.0 - 1.0) * 0.00012 for _ in range(n)]

    for ts, kind, amp, freq in SFX_EVENTS:
        if ts >= duration:
            continue
        start = int(round(ts * SR))
        if kind == "pop":
            dur_s = 0.14
            m = int(dur_s * SR)
            for k in range(m):
                if start + k >= n:
                    break
                u = k / float(SR)
                env = math.exp(-u * 34.0) * min(1.0, u / 0.004)
                f = freq * (1.0 + 0.35 * math.exp(-u * 45.0))
                val = math.sin(2.0 * math.pi * f * u) * env * amp * 0.38
                left[start + k] += val
                right[start + k] += val * 0.96
        elif kind == "click":
            dur_s = 0.09
            m = int(dur_s * SR)
            for k in range(m):
                if start + k >= n:
                    break
                u = k / float(SR)
                env = math.exp(-u * 60.0) * min(1.0, u / 0.002)
                val = math.sin(2.0 * math.pi * freq * u) * env * amp * 0.32
                left[start + k] += val * 0.95
                right[start + k] += val
        elif kind in ("whoosh", "swipe"):
            dur_s = 0.34 if kind == "whoosh" else 0.28
            m = int(dur_s * SR)
            lp = 0.0
            for k in range(m):
                if start + k >= n:
                    break
                u = k / float(SR)
                p = u / dur_s
                env = math.sin(p * math.pi) ** 1.6
                noise = rng.random() * 2.0 - 1.0
                alpha = 0.04 + 0.09 * math.sin(p * math.pi)
                lp = lp + alpha * (noise - lp)
                tone = 0.25 * math.sin(2.0 * math.pi * (freq * (0.85 + 0.3 * p)) * u)
                val = (lp * 0.8 + tone * 0.2) * env * amp * 0.42
                left[start + k] += val
                right[start + k] += val * 0.94
        elif kind in ("thud", "sub"):
            dur_s = 0.42 if kind == "thud" else 0.95
            decay = 11.0 if kind == "thud" else 4.2
            m = int(dur_s * SR)
            for k in range(m):
                if start + k >= n:
                    break
                u = k / float(SR)
                env = math.exp(-u * decay) * min(1.0, u / 0.008)
                f = freq * (1.0 + 0.4 * math.exp(-u * 25.0))
                val = math.sin(2.0 * math.pi * f * u) * env * amp * 0.48
                left[start + k] += val
                right[start + k] += val

    write_stereo_wav(out_wav, left, right)


def main():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    if not VIDEO_SILENT.exists():
        print(f"Missing {VIDEO_SILENT}. Run: python3 src/render.py --full", file=sys.stderr)
        sys.exit(1)
    if not VO_WAV.exists():
        print(f"Missing {VO_WAV}. Run: python3 src/tts_free.py (or src/tts_elevenlabs.py)", file=sys.stderr)
        sys.exit(1)

    duration = probe_duration(VIDEO_SILENT)
    stem_voice = AUDIO_DIR / "stem_voice.wav"
    stem_music = AUDIO_DIR / "stem_music.wav"
    stem_sfx = AUDIO_DIR / "stem_sfx.wav"
    raw_mix = AUDIO_DIR / "raw_mix.wav"
    master_wav = AUDIO_DIR / "master_mix.wav"

    # 1. Voice stem aligned to -14.2 LUFS with transparent isolated-peak limiter (-2.4 dBFS)
    vo_stats = measure_lufs(VO_WAV)
    vo_gain_db = -14.2 - float(vo_stats["input_i"])
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(VO_WAV),
        "-af", f"volume={vo_gain_db:.2f}dB,alimiter=limit=-2.4dB:attack=2:release=40:level=false,apad=whole_dur={duration:.3f},atrim=0:{duration:.3f},asetpts=PTS-STARTPTS",
        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(stem_voice),
    ])

    # 2. Calm ambient music bed (~24 LU under voice = -38.5 LUFS, gentle low-pass 4.6 kHz)
    tmp_mus = AUDIO_DIR / "_tmp_music.wav"
    custom_bed = CUSTOM_AUDIO / "bed.wav"
    if custom_bed.exists():
        run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-t", f"{duration:.3f}", "-i", str(custom_bed),
            "-af", f"lowpass=f=4600,afade=t=in:st=0:d=0.45,afade=t=out:st={max(0.0, duration-2.4):.3f}:d=2.4,apad=whole_dur={duration:.3f},atrim=0:{duration:.3f}",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(tmp_mus),
        ])
    else:
        synth_ambient_bed(tmp_mus, duration)

    mus_stats = measure_lufs(tmp_mus)
    mus_gain_db = -38.5 - float(mus_stats["input_i"])
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(tmp_mus),
        "-af", f"lowpass=f=4600,volume={mus_gain_db:.2f}dB",
        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(stem_music),
    ])
    tmp_mus.unlink(missing_ok=True)

    # 3. Synthesize gentle UI SFX stem (filtered <= 5 kHz)
    tmp_sfx = AUDIO_DIR / "_tmp_sfx.wav"
    synth_sfx_stem(tmp_sfx, duration)
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(tmp_sfx),
        "-af", "lowpass=f=5000",
        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(stem_sfx),
    ])
    tmp_sfx.unlink(missing_ok=True)

    # 4. Sum lossless stereo mix & master via verified two-pass LINEAR loudnorm (-14.0 LUFS, -1.5 dBTP)
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(stem_voice), "-i", str(stem_music), "-i", str(stem_sfx),
        "-filter_complex", f"[0:a][1:a][2:a]amix=inputs=3:duration=first:normalize=0,atrim=0:{duration:.3f}[m]",
        "-map", "[m]",
        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(raw_mix),
    ])

    p1 = measure_lufs(raw_mix)
    ln_filter = (
        f"loudnorm=I=-14.0:TP=-1.5:LRA=11:"
        f"measured_I={p1['input_i']}:measured_TP={p1['input_tp']}:"
        f"measured_LRA={p1['input_lra']}:measured_thresh={p1['input_thresh']}:"
        f"offset={p1['target_offset']}:linear=true:print_format=json"
    )
    _, err2 = run(
        [
            "ffmpeg", "-hide_banner", "-y",
            "-i", str(raw_mix),
            "-af", ln_filter,
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", str(master_wav),
        ],
        capture=True,
    )
    m2 = re.findall(r"\{[^{}]*\"normalization_type\"[^{}]*\}", err2, flags=re.S)
    p2 = json.loads(m2[-1]) if m2 else {}
    print(
        f"Master stats: type={p2.get('normalization_type')} | "
        f"out_I={p2.get('output_i')} LUFS | out_TP={p2.get('output_tp')} dBTP"
    )

    # 5. Final YouTube-ready mux (BT.709 H.264 stream copy + 48 kHz 192k AAC + faststart)
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(VIDEO_SILENT),
        "-i", str(master_wav),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy",
        "-bsf:v", "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
        "-shortest", "-movflags", "+faststart",
        str(FINAL_MP4),
    ])
    print(f"FINAL VIDEO READY: {FINAL_MP4}")


if __name__ == "__main__":
    main()
