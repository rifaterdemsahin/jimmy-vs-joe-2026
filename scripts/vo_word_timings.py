#!/usr/bin/env python3
"""Phase 6c: Run Whisper small.en (word_timestamps=True) on audio/vo.wav
(or reuse existing vo_words.json unless --retranscribe is passed), and write
audio/cues.json mapping each selected quote ID to {start, end, appearAt, highlightWords}
and each scene S1..S6 to {start, end}.
"""
import argparse
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "explainer" / "viral-explainer-skill"
AUDIO_DIR = SKILL_DIR / "audio"
VO_WAV = AUDIO_DIR / "vo.wav"
ENV_JSON = AUDIO_DIR / "vo_envelope.json"
VO_WORDS_JSON = AUDIO_DIR / "vo_words.json"
CUES_JSON = AUDIO_DIR / "cues.json"
QUOTES_JSON = ROOT / "data" / "quotes.json"
SELECTION_JSON = ROOT / "data" / "selection.json"


def norm_word(w: str) -> str:
    return re.sub(r"[^a-z0-9]", "", w.lower())


def find_subsequence(vo_words, target_tokens, min_start=0.0):
    """Find best matching span of target_tokens in vo_words starting at >= min_start."""
    target_norm = [norm_word(t) for t in target_tokens if norm_word(t)]
    if not target_norm:
        return None
    n = len(vo_words)
    m = len(target_norm)

    best_score = -1e9
    best_span = None
    for i in range(n):
        if vo_words[i]["start"] < min_start - 0.35:
            continue
        for length in range(max(1, m - 2), min(n - i, m + 3) + 1):
            window_norm = [norm_word(vo_words[i + k]["word"]) for k in range(length)]
            score = 0.0
            if window_norm and window_norm[0] == target_norm[0]:
                score += 6.0
            if window_norm and window_norm[-1] == target_norm[-1]:
                score += 6.0

            ti = 0
            matched = 0
            for wn in window_norm:
                if not wn:
                    continue
                for look in range(ti, min(len(target_norm), ti + 3)):
                    if wn == target_norm[look]:
                        matched += 1
                        ti = look + 1
                        break
            score += matched * 2.0 - abs(length - m) * 0.8
            if score > best_score:
                best_score = score
                best_span = (i, i + length - 1)

    if best_span is None:
        raise RuntimeError(f"Could not align tokens: {target_tokens}")
    return best_span


HIGHLIGHT_TARGETS = {
    "ai_04": ["covers", "band", "Bootleg", "Beatles"],
    "ai_08": ["outsource", "any", "skill", "losing"],
    "social_03": ["religion", "four", "five", "hours"],
    "social_05": ["famous", "Monopoly", "real", "thing"],
    "addiction_05": ["borrowing", "happiness", "tomorrow"],
    "addiction_07": ["unappreciated", "serenity", "silence", "avoiding"],
    "passion_04": ["spectator", "participant"],
    "passion_06": ["grow", "old", "stop", "playing"],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retranscribe", action="store_true", help="Force re-running Whisper even if vo_words.json exists")
    args = ap.parse_args()

    env = json.loads(ENV_JSON.read_text(encoding="utf-8"))
    vo_dur = float(env["duration"])
    total_dur = round(vo_dur + 1.0, 2)

    if VO_WORDS_JSON.exists() and not args.retranscribe:
        vo_words = json.loads(VO_WORDS_JSON.read_text(encoding="utf-8"))
        print(f"Loaded {len(vo_words)} words from {VO_WORDS_JSON}")
    else:
        import whisper

        print(f"Transcribing {VO_WAV} with Whisper small.en (word_timestamps=True)...", flush=True)
        model = whisper.load_model("small.en")
        res = model.transcribe(str(VO_WAV), language="en", word_timestamps=True, fp16=False)
        vo_words = []
        for seg in res.get("segments", []):
            for w in seg.get("words", []):
                txt = w["word"].strip()
                if txt:
                    vo_words.append({
                        "word": txt,
                        "start": round(float(w["start"]), 3),
                        "end": round(float(w["end"]), 3),
                    })
        VO_WORDS_JSON.write_text(json.dumps(vo_words, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {len(vo_words)} words to {VO_WORDS_JSON}")

    quotes_by_id = {q["id"]: q for q in json.loads(QUOTES_JSON.read_text(encoding="utf-8"))["quotes"]}
    sel = json.loads(SELECTION_JSON.read_text(encoding="utf-8"))

    quote_cues = {}
    cursor_t = 0.0
    for qid in sel["selected_quote_ids"]:
        q = quotes_by_id[qid]
        tokens = [t for t in q["quote"].replace("…", " ").split() if norm_word(t)]
        i0, i1 = find_subsequence(vo_words, tokens, min_start=cursor_t)
        q_start = round(vo_words[i0]["start"], 2)
        q_end = round(vo_words[i1]["end"], 2)
        cursor_t = q_end

        # Match highlight target words cleanly in sequential order inside [i0..i1]
        hl_targets = HIGHLIGHT_TARGETS.get(qid, [])
        hl_list = []
        search_from = i0
        for ht in hl_targets:
            ht_n = norm_word(ht)
            found_t = None
            for k in range(search_from, i1 + 1):
                if norm_word(vo_words[k]["word"]) == ht_n:
                    found_t = round(vo_words[k]["start"], 2)
                    search_from = k + 1
                    break
            if found_t is None:
                for k in range(i0, i1 + 1):
                    if norm_word(vo_words[k]["word"]) == ht_n:
                        found_t = round(vo_words[k]["start"], 2)
                        break
            if found_t is None:
                found_t = round(q_start + 0.5, 2)
            hl_list.append({"word": ht, "at": found_t})

        quote_cues[qid] = {
            "id": qid,
            "quote": q["quote"],
            "timestamp": q["timestamp"],
            "attribution": f"— Jimmy Carr · {q['timestamp']}",
            "start": q_start,
            "end": q_end,
            "appearAt": round(max(0.0, q_start - 0.15), 2),
            "highlightWords": hl_list,
        }
        print(f"  Quote {qid}: {q_start:.2f}s -> {q_end:.2f}s | highlights={[(h['word'], h['at']) for h in hl_list]}")

    # Locate scene transition markers from narrator bridge phrases, never cutting into preceding quote
    scene_markers = [
        ("S2", ["First", "artificial", "intelligence"], None),
        ("S3", ["Next", "social", "media"], "ai_08"),
        ("S4", ["Chasing", "cheap", "dopamine"], "social_05"),
        ("S5", ["The", "antidote", "is", "passion"], "addiction_07"),
        ("S6", ["Decoded", "dont", "outsource"], "passion_06"),
    ]

    s_starts = {"S1": 0.0}
    sc_cursor = 2.0
    for s_name, phrase, prev_qid in scene_markers:
        i0, _ = find_subsequence(vo_words, phrase, min_start=sc_cursor)
        w_start = vo_words[i0]["start"]
        prev_end = quote_cues[prev_qid]["end"] + 0.45 if prev_qid else 0.0
        # If Whisper merged silence into first word's start, midpoint between prev_end and first word's end works cleanly
        if w_start < prev_end:
            st = round(min(vo_words[i0]["end"] - 0.25, max(prev_end, (prev_end + vo_words[i0]["end"]) * 0.5)), 2)
        else:
            st = round(max(prev_end, w_start - 0.15), 2)
        s_starts[s_name] = st
        sc_cursor = st + 3.0

    scenes_out = {
        "S1": {"start": s_starts["S1"], "end": s_starts["S2"]},
        "S2": {"start": s_starts["S2"], "end": s_starts["S3"]},
        "S3": {"start": s_starts["S3"], "end": s_starts["S4"]},
        "S4": {"start": s_starts["S4"], "end": s_starts["S5"]},
        "S5": {"start": s_starts["S5"], "end": s_starts["S6"]},
        "S6": {"start": s_starts["S6"], "end": total_dur},
    }
    for k, v in scenes_out.items():
        print(f"  Scene {k}: {v['start']:.2f}s -> {v['end']:.2f}s")

    cues_payload = {
        "vo_duration": round(vo_dur, 2),
        "total_duration": total_dur,
        "scenes": scenes_out,
        "quotes": quote_cues,
    }
    CUES_JSON.write_text(json.dumps(cues_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {CUES_JSON} (total_duration={total_dur}s)")


if __name__ == "__main__":
    main()
