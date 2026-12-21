# ADR 0001: Standing instructions as source of truth; LoRA trained from generated data

- Status: Accepted (2026-12-21)
- Context: Persona must be iterable, reversible, and survive contexts where system prompts are stripped.
- Decision: Canonical persona block (CANONICAL_PERSONA.md) is the source of truth. Fine-tuning data is generated FROM it, including prompt variants (rephrased, absent), so weights carry the persona independently.
- Consequences: Tone changes cost a file edit, not a retrain. Synthetic data must be regenerated when the persona changes (BATCH_LOG records which prompt version produced each batch).
- Alternatives rejected: fine-tune-only (untunable without retraining); instructions-only (drift at depth, harness-dependent).
