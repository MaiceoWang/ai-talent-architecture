"""Synthetic portfolio example. Flags evidence for human review only."""

import json
from pathlib import Path

REQUIRED = {
    "public": {"device", "public_new"},
    "private": {"aesthetic", "private_new"},
}


def review(experiences):
    matches, notes = {"public": [], "private": []}, []
    for row in experiences:
        tags = set(row["tags"])
        evidence = row["evidence"].strip()
        if not evidence:
            notes.append("缺少原文依据")
            continue
        if "sales" not in tags:
            continue
        found = False
        for track, required in REQUIRED.items():
            if required <= tags:
                matches[track].append(evidence)
                found = True
        if not found:
            notes.append(evidence)
    tracks = {key: value for key, value in matches.items() if value}
    return {
        "status": "confirmed" if tracks else ("needs_review" if notes else "outside_demo"),
        "tracks": tracks,
        "needs_review": notes,
    }


def main():
    samples = json.loads(Path(__file__).with_name("sample_experience.json").read_text(encoding="utf-8"))
    results = [{"sample_id": sample["sample_id"], **review(sample["experience"])} for sample in samples]
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
