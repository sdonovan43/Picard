# Backlog

Ranked, unversioned. Grammar follows SnD docs/ROADMAP.md §5: closed items are
struck through, never deleted; notes carry triage evidence. Open items mirror
to GitHub Issues when possible; this table stays canonical.
Epics: E1 Data foundation · E2 Synthesis · E3 Training · E4 Evaluation · E5 Deployment (ROADMAP.md phases).

| # | Item | Epic | Size | Notes |
|---|---|---|---|---|
| 1 | ~~Confirm project spelling: Picard~~ **Done 2026-12-21** | - | - | ADR 0004 accepted |
| 2 | ~~Confirm repo visibility~~ **Done 2026-12-21** | - | - | Public, ADR 0005 accepted |
| 3 | ~~Expand golden anchor set to 20-30 hand-written examples~~ **Done 2026-12-21** | E1 | - | 23 anchors, data/golden/anchors.jsonl; all DATA_SPEC slices + all 4 system-prompt variants covered |
| 4 | ~~Define system-prompt variant pool~~ **Done 2026-12-21** | E1 | - | canonical / rephrased x3 / absent |
| 5 | ~~Select 5-10 golden few-shot examples per synthesis batch~~ **Done 2026-12-21** | E1 | - | batch-001 used golden few-shots |
| 6 | ~~Generate first synthetic batch~~ **Done 2026-12-21** | E2 | - | batch-001: 200 selected from 367 survivors + makeup run; logged in data/BATCH_LOG.md |
| 7 | ~~Apply CONTRIBUTING.md filter checklist to batch 1~~ **Done 2026-12-21** | E2 | - | Structural checks + provenance slice tagging |
| 8 | ~~Split held-out eval examples~~ **Done 2026-12-21** | E2 | - | batch_001_eval_filtered.jsonl, 20 examples |
| 9 | ~~Convert golden+filtered data to Qwen chat-template JSONL~~ **Done 2026-12-21** | E3 | - | data/train/picard_v0_train.jsonl, 203 rows (23 anchors + 180 batch-001); verified on disk |
| 10 | First LoRA smoke run in Unsloth Studio (rank 16, alpha 16, 2 epochs, 203-row corpus) | E3 | M | Runbook committed: scripts/train_lora.md; alpha corrected 32 -> 16 for corpus size; record eval loss curve; in flight 2026-12-27 - runs 1-4 blocked, see P-R3/P-R4 |
| 11 | Batch 002 synthesis toward the 500-example gate | E2 | L | ROADMAP Phase 2 exit criterion; batch-001 holds 200 of 500 minimum; gates full training per phase-gate principle |
| 12 | Second LoRA run (rank 32, 3 epochs) | E3 | M | Compare eval loss vs run #10; only after smoke run reviewed |
| 13 | Dual-axis eval: persona consistency (judge-scored) + task accuracy | E4 | L | ROADMAP Phase 4 exit criterion |
| 14 | Forgetting check: math / code / refusal probes vs base model | E4 | M | Guard against catastrophic forgetting |
| 15 | De-escalation stress test: 10 adversarial "drop the act" turns | E4 | S | Persona must survive pressure without breaking voice |
| 16 | Drift test: 20+ turn conversations, persona survival at depth | E4 | M | |
| 17 | ~~Icebox: adapter merge / quantization for local deployment~~ | E5 | - | Icebox - no action |
| 18 | ~~Icebox: second persona variant (compare datasets, same pipeline)~~ | E5 | - | Icebox - no action |

## RAID-lite (inherited from SnD grammar)

| ID | Type | Item | Impact | Mitigation |
|---|---|---|---|---|
| P-R1 | Risk | Single-GPU inference queue (Unsloth, 1 slot) | Training and DM server contend for VRAM | Smoke run is small (r=16); schedule around SnD server use |
| P-R2 | Risk | Synthetic-data voice drift | Model learns narrator-writer voice, not Picard's | Golden anchors as voice bar; dual-axis eval is the gate |
| P-D1 | Debt | Only 200 of 500 minimum synthesized | Phase 3 gate not fully met for full training | Batch 002 (item #11); smoke run proceeds anyway by design |
| P-R3 | Risk | Triton/torch.compile segfault on Windows (0xC0000005 in libtriton.pyd while compiling decoder blocks) | Smoke run dies before first step | UNSLOTH_COMPILE_DISABLE=1 (verified in unsloth 2026.12.16 source); stale Triton cache moved aside; retry compile later; accept slower steps |
| P-R4 | Risk | Host RAM exhaustion blocks model load (run 4: 0.29 GiB usable at block-swap fit; suspected stale python from earlier runs) | Training cannot start even with P-R3 worked around | tasklist check, kill stray processes, verify ~25 GiB free, re-run |
