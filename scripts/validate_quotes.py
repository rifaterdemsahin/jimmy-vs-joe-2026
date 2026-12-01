#!/usr/bin/env python3
"""Validate data/quotes.json against the Phase 4 JSON Schema and selection/script rules."""
import argparse
import json
import pathlib
import sys
from jsonschema import validate

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUOTES_JSON = ROOT / "data" / "quotes.json"
SELECTION_JSON = ROOT / "data" / "selection.json"
SCRIPT_TXT = ROOT / "explainer" / "viral-explainer-skill" / "example" / "script.txt"

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "required": ["source", "quotes"],
    "properties": {
        "source": {
            "type": "object",
            "required": ["title", "url", "video_id", "duration_s"],
            "properties": {
                "title": {"const": "Joe Rogan Experience #2571 - Jimmy Carr"},
                "url": {"const": "https://www.youtube.com/watch?v=WdWVlQgkVe4"},
                "video_id": {"const": "WdWVlQgkVe4"},
                "duration_s": {"type": "number"},
            },
        },
        "quotes": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "id", "topics", "speaker", "quote", "start_s", "end_s",
                    "timestamp", "youtube_url", "context",
                    "wording_verified", "speaker_verified", "include",
                ],
                "properties": {
                    "id": {"type": "string", "pattern": "^(ai|social|addiction|passion)_[0-9]{2}$"},
                    "topics": {
                        "type": "array",
                        "minItems": 1,
                        "items": {"enum": ["ai", "social_media", "addiction", "passion"]},
                    },
                    "speaker": {"enum": ["jimmy", "joe", "unclear"]},
                    "quote": {"type": "string", "minLength": 10, "maxLength": 400},
                    "start_s": {"type": "number", "minimum": 0, "maximum": 10235},
                    "end_s": {"type": "number", "minimum": 0, "maximum": 10235},
                    "timestamp": {"type": "string", "pattern": "^[0-9]{2}:[0-5][0-9]:[0-5][0-9]$"},
                    "youtube_url": {
                        "type": "string",
                        "pattern": "^https://www\\.youtube\\.com/watch\\?v=WdWVlQgkVe4&t=[0-9]+s$",
                    },
                    "context": {"type": "string"},
                    "auto_caption_text": {"type": "string"},
                    "wording_verified": {"type": "boolean"},
                    "speaker_verified": {"type": "boolean"},
                    "include": {"type": "boolean"},
                    "notes": {"type": "string"},
                },
            },
        },
    },
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-script", action="store_true", help="Verify every selected quote appears byte-identically in script.txt")
    args = ap.parse_args()

    data = json.loads(QUOTES_JSON.read_text(encoding="utf-8"))
    validate(instance=data, schema=SCHEMA)

    by_id = {}
    for q in data["quotes"]:
        if not (q["end_s"] > q["start_s"]):
            print(f"FAIL: {q['id']} end_s ({q['end_s']}) <= start_s ({q['start_s']})", file=sys.stderr)
            sys.exit(1)
        if q["id"] in by_id:
            print(f"FAIL: duplicate quote id {q['id']}", file=sys.stderr)
            sys.exit(1)
        by_id[q["id"]] = q

    if SELECTION_JSON.exists():
        sel = json.loads(SELECTION_JSON.read_text(encoding="utf-8"))
        sel_ids = sel.get("selected_quote_ids", [])
        for qid in sel_ids:
            if qid not in by_id:
                print(f"FAIL: selected id {qid} not in quotes.json", file=sys.stderr)
                sys.exit(1)
            q = by_id[qid]
            if not (q["speaker"] == "jimmy" and q["wording_verified"] and q["speaker_verified"] and q["include"]):
                print(f"FAIL: selected quote {qid} is not fully verified Jimmy quote", file=sys.stderr)
                sys.exit(1)

        if args.check_script:
            script_text = SCRIPT_TXT.read_text(encoding="utf-8")
            for qid in sel_ids:
                qtext = by_id[qid]["quote"]
                if qtext not in script_text:
                    print(f"FAIL: quote {qid} not byte-identical in script.txt:\n  expected: {qtext}", file=sys.stderr)
                    sys.exit(1)
            print(f"Script check OK: all {len(sel_ids)} selected quotes are byte-identical in script.txt")

    print(f"Validation OK: {len(data['quotes'])} quotes in quotes.json")


if __name__ == "__main__":
    main()
