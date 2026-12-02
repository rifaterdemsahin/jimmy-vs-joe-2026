"""Generate one voiceover WAV per scene from scripts/vo.json using local Kokoro bm_george (Phase 1 free).

Writes assets/vo-NN.wav (48 kHz mono, loudness-normalised) and assets/vo.durations.json.
"""
import json, os, pathlib, subprocess, sys, tempfile

root = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]
only = args[args.index("--only") + 1] if "--only" in args else None
VOICE = "bm_george"
CLI = "/Users/rifaterdemsahin/.gemini/antigravity-cli/skills/hyperframes/scripts/plugin-cli.mjs"
PY = os.path.expanduser("~/.venvs/kokoro/bin/python")


def to_wav(src, dst):
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", "48000",
         "-af", "loudnorm=I=-18:TP=-2:LRA=7", str(dst)],
        check=True,
    )


def dur(path):
    return float(
        subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    )


durf = root / "assets/vo.durations.json"
durations = json.load(open(durf)) if durf.exists() else {}
tmp = pathlib.Path(tempfile.mkdtemp())
env = dict(os.environ, HYPERFRAMES_PYTHON=PY)

for s in json.load(open(root / "scripts/vo.json")):
    if only and s["id"] != only:
        continue
    nn = s["id"][1:]
    wav = root / "assets" / f"vo-{nn}.wav"
    raw = tmp / f"{nn}.wav"
    subprocess.run(
        ["node", CLI, "tts", s["text"], "-v", VOICE, "-o", str(raw), "--json"],
        cwd=root, env=env, capture_output=True, check=True,
    )
    to_wav(raw, wav)
    durations[s["id"]] = round(dur(wav), 2)
    print(s["id"], durations[s["id"]], flush=True)

json.dump(durations, open(durf, "w"), indent=1)
(root / "assets/vo.engine.json").write_text(json.dumps({"engine": "kokoro", "voice": VOICE}))
print("total_vo_s", round(sum(durations.values()), 2))
