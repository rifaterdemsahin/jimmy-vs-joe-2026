"""Generate one voiceover WAV per scene from scripts/vo.json using ElevenLabs George via fal.ai.

Writes assets/vo-NN.wav (48 kHz mono, loudness-normalised) and assets/vo.durations.json.
"""
import json, os, pathlib, subprocess, sys, tempfile, urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
FAL_KEY = os.environ.get("FAL_KEY", "")
if not FAL_KEY:
    raise RuntimeError("Set FAL_KEY environment variable before running make_vo_fal.py")
VOICE = "George"
ENDPOINT = "https://fal.run/fal-ai/elevenlabs/tts/multilingual-v2"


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


def synth_fal(text, out_mp3):
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps({
            "text": text,
            "voice": VOICE,
            "stability": 0.56,
            "similarity_boost": 0.78,
        }).encode(),
        headers={"Authorization": f"Key {FAL_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = json.loads(resp.read().decode())
    url = data["audio"]["url"]
    urllib.request.urlretrieve(url, out_mp3)


def main():
    args = sys.argv[1:]
    only = args[args.index("--only") + 1] if "--only" in args else None
    durf = root / "assets/vo.durations.json"
    durations = json.load(open(durf)) if durf.exists() else {}
    tmp = pathlib.Path(tempfile.mkdtemp())

    for s in json.load(open(root / "scripts/vo.json")):
        if only and s["id"] != only:
            continue
        nn = s["id"][1:]
        wav = root / "assets" / f"vo-{nn}.wav"
        raw = tmp / f"{nn}.mp3"
        synth_fal(s["text"], raw)
        to_wav(raw, wav)
        durations[s["id"]] = round(dur(wav), 2)
        print(s["id"], durations[s["id"]], flush=True)

    json.dump(durations, open(durf, "w"), indent=1)
    (root / "assets/vo.engine.json").write_text(json.dumps({"engine": "elevenlabs-fal", "voice": VOICE}))
    print("total_vo_s", round(sum(durations.values()), 2))


if __name__ == "__main__":
    main()
