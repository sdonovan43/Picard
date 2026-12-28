#!/usr/bin/env python
"""Regenerate data/train/picard_v0_{train,eval}.jsonl from committed sources.

Sources ({"messages": [...]} JSONL):
  data/golden/anchors.jsonl                     23 golden anchors
  data/synthetic/batch_001_filtered.jsonl       180 filtered batch-001 rows
  data/synthetic/batch_001_eval_filtered.jsonl  20 held-out eval rows

Writes only after all checks pass: row structure, role validity,
no duplicates within a split, zero train/eval overlap, expected counts.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANCHORS = ROOT / "data/golden/anchors.jsonl"
TRAIN_SRC = ROOT / "data/synthetic/batch_001_filtered.jsonl"
EVAL_SRC = ROOT / "data/synthetic/batch_001_eval_filtered.jsonl"
OUT_DIR = ROOT / "data/train"
OUT_TRAIN = OUT_DIR / "picard_v0_train.jsonl"
OUT_EVAL = OUT_DIR / "picard_v0_eval.jsonl"
EXPECTED_TRAIN, EXPECTED_EVAL = 203, 20

def die(msg):
    sys.exit(f"convert_train_data: {msg}")

def load(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as e:
                die(f"{path}:{n}: invalid JSON: {e}")
            msgs = row.get("messages")
            if not isinstance(msgs, list) or not msgs:
                die(f"{path}:{n}: missing or empty 'messages'")
            roles = [m.get("role") for m in msgs]
            if any(r not in ("system", "user", "assistant") for r in roles):
                die(f"{path}:{n}: bad role: {roles}")
            if roles[0] not in ("system", "user"):
                die(f"{path}:{n}: first role must be system/user, got {roles[0]}")
            rows.append(json.dumps({"messages": msgs}, ensure_ascii=False))
    return rows

def main():
    anchors, synth, ev = load(ANCHORS), load(TRAIN_SRC), load(EVAL_SRC)
    train = anchors + synth
    for name, rows in (("train", train), ("eval", ev)):
        if len(set(rows)) != len(rows):
            die(f"{name}: duplicate rows present")
    overlap = set(train) & set(ev)
    if overlap:
        die(f"train/eval overlap: {len(overlap)} rows")
    if len(train) != EXPECTED_TRAIN or len(ev) != EXPECTED_EVAL:
        die(f"count mismatch: train {len(train)} (want {EXPECTED_TRAIN}), "
            f"eval {len(ev)} (want {EXPECTED_EVAL})")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for path, rows in ((OUT_TRAIN, train), (OUT_EVAL, ev)):
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(rows) + "\n")
        print(f"wrote {path.relative_to(ROOT)}: {len(rows)} rows")

if __name__ == "__main__":
    main()
