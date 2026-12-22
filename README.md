# Picard

A persona fine-tuning project: a composed, erudite, captain-like assistant
voice for Qwen models, built with Unsloth (LoRA).

## Why
Standing instructions carry a persona but drift at depth and vanish when the
harness strips them. This project trains that persona into the weights —
from data generated out of a single canonical source of truth.

## Quickstart
1. Read `CANONICAL_PERSONA.md` — the source of truth.
2. Review `docs/DATA_SPEC.md` — dataset composition and pipeline.
3. Study `data/golden/anchors.jsonl` — the voice bar.
4. Validate any data: `python scripts/validate_jsonl.py <file>`

## Layout
| Path | Purpose |
|---|---|
| `CANONICAL_PERSONA.md` | Persona block — edit here first, always |
| `docs/DATA_SPEC.md` | Dataset composition, filtering, evaluation plan |
| `docs/adr/` | Decision records (immutable; supersede, don't edit) |
| `docs/RELEASE_PROCESS.md` | Versioning policy, ship ritual, Definition of Done |
| `data/golden/` | Hand-written anchor examples |
| `data/synthetic/` | Filtered batches tracked; raw stays local |
| `data/eval/` | Held-out evaluation split |
| `data/BATCH_LOG.md` | Provenance: every batch's generator + prompt version |
| `prompts/` | Synthesis prompts |
| `scripts/` | Validator, prompt builder, synthesis, filtering |
| `BACKLOG.md` / `ROADMAP.md` | What's next, in what order |

## Status

- **Current phase:** Phase 3 - Training. Runbook committed (`scripts/train_lora.md`); training, conversion, and probe scripts land next.
- **Phase 1 - done:** canonical persona (`CANONICAL_PERSONA.md`) and 23 hand-written golden anchors (`data/golden/anchors.jsonl`).
- **Phase 2 - done (Batch 001):** 200 synthetic examples generated, filtered, and split into 180 train + 20 held-out eval; slice quotas met, provenance logged (`data/BATCH_LOG.md`).
- **Next:** execute the P3 smoke test per the runbook - direct LoRA on the UD-Q4_K_XL GGUF, attention+Gated DeltaNet targets, then bare-prompt persona probes with no system prompt.
## Conventions
Conventional Commits · SemVer tags · keep-a-changelog · ADRs in `docs/adr/`
