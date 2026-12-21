
## Batch 001 — Makeup run (2026-12-21)

**Generation:** 131 additional examples appended to `batch_001_raw.jsonl`
- multi_turn: 19 + 33 = 52 (205s + 515s)
- persona_light: 30 (207s)
- boundary: 30 (177s)
- de_escalation: 19 (78s)

**Filtering:** Provenance-based slice tagging (lines 247-378 by position)
- Survivors: 367 → selected 200 (180 train + 20 eval)
- All slice targets met exactly: 60/40/40/30/20/10
- Variant floor: 40/40 (30 promoted)

**Output:** `batch_001_filtered.jsonl` (180 train), `batch_001_eval_filtered.jsonl` (20 eval)
