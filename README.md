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
| `data/golden/` | Hand-written anchor examples |
| `data/synthetic/` | Filtered batches tracked; raw stays local |
| `data/eval/` | Held-out evaluation split |
| `data/BATCH_LOG.md` | Provenance: every batch's generator + prompt version |
| `prompts/` | Synthesis prompts |
| `scripts/` | Validator, prompt builder, synthesis, filtering |
| `BACKLOG.md` / `ROADMAP.md` | What's next, in what order |

## Status
Phase 2 (synthesis) — batch 001 complete: 200 filtered examples, all slice quotas met; eval split carved. Next: chat-template conversion + first LoRA run.

## Conventions
Conventional Commits · SemVer tags · keep-a-changelog · ADRs in `docs/adr/`
