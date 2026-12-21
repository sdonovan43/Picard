# Backlog

Priority order. Status: [ ] open · [~] in progress · [x] done · [!] blocked

## P0 — Decisions blocking other work
- [x] Confirm project spelling: Picard (ADR 0004, accepted 2026-12-21)
- [x] Confirm repo visibility: public (ADR 0005, accepted 2026-12-21)
- [ ] File P3/P4 issues on GitHub (blocked: gh unauthenticated — run gh auth login or file by hand)

## P1 — Data foundation
- [x] Expand golden anchor set from 3 to 20-30 hand-written examples (data/golden/anchors.jsonl)
- [x] Define system-prompt variant pool (canonical / rephrased ×3 / absent)
- [x] Select 5-10 golden few-shot examples per synthesis batch

## P2 — Synthesis & filtering
- [x] Generate first synthetic batch (~200 examples) per DATA_SPEC.md composition (batch-001: 200 selected from 367 survivors + 131-example makeup run)
- [x] Apply CONTRIBUTING.md filter checklist to batch 1; log in data/BATCH_LOG.md (structural checks + provenance slice tagging)
- [x] Split held-out 10% into data/eval/ (batch_001_eval_filtered.jsonl, 20 examples)

## P3 — Training
- [ ] Convert golden+filtered data to Qwen chat-template JSONL
- [ ] First LoRA run in Unsloth Studio (rank 16, alpha 32, 2 epochs) — runbook + result log in scripts/train_lora.md
- [ ] Second run (rank 32, 3 epochs) — compare eval loss

## P4 — Evaluation & hardening
- [ ] Dual-axis eval: persona consistency (judge-model scored) + task accuracy (generic benchmarks)
- [ ] Forgetting check: math / code / refusal probes vs base model
- [ ] De-escalation stress test: 10 adversarial "drop the act" turns
- [ ] Drift test: 20+ turn conversations, persona survival at depth

## Icebox
- [ ] Adapter merge / quantization for local deployment
- [ ] Second persona variant (compare datasets, same pipeline)
