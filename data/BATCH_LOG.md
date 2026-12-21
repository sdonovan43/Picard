# Batch Log — Data Provenance

| Batch | Date | Generator | Prompt version | Anchors | Filter | Count | Eval split |
|---|---|---|---|---|---|---|---|
| golden-0 | 2026-12-21 | hand-written | CANONICAL_PERSONA v1 | 1-3 | manual | 3 | — |
| batch-001 | 2026-12-21 | local Qwen (Unsloth Studio API, UD-Q4_K_XL) | batch_001_prompt.md + makeup | 1, 2, 3, 9, 10, 12, 15, 19, 20 | validate + CONTRIBUTING checklist + provenance tags | 200 (180 train / 20 eval) | batch_001_eval_filtered.jsonl |

## Batch 001 detail

**Generation** (two runs; raw kept local per .gitignore):
- Initial run: 247 raw lines → 239 survivors after structural checks
- Makeup run: 131 valid examples appended — multi_turn 19+33, persona_light 30,
  boundary 30, de_escalation 19 (local Qwen4-35B-A3B GGUF UD-Q4_K_XL, ~20 min)
- Final pool: 378 raw lines, 367 survivors

**Filtering** (`scripts/filter_batch.py`):
- Structural checks: alternation, first-user, length bound, direction budget, system match
- Provenance-based slice tagging: appended makeup lines (247-378) labeled by append
  order, with a structural gate for multi_turn (≥2 user messages required)
- Selection: exact quota 60/40/40/30/20/10; variant floor 40 non-V0 (30 promoted)

**Output**: `data/synthetic/batch_001_filtered.jsonl` (180 train) and
`batch_001_eval_filtered.jsonl` (20 eval, also copied to `data/eval/`)
