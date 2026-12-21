# Dataset Specification

Target: 500-1,500 examples. Format: JSONL, native Qwen chat template.

| Slice | Share | Purpose |
|---|---|---|
| Technical Q&A in persona | 30% | persona coexists with rigor |
| Persona-light tasks | 20% | summarization, extraction, translation |
| Multi-turn conversations | 20% | 4-10 turns; drift resistance |
| Boundary cases | 15% | refusals, uncertainty, corrections |
| De-escalation | 10% | "drop the act" -> immediate plain compliance |
| Prompt variants | 5%+ | missing/rephrased system prompts |

## Pipeline
1. 20-30 golden examples, hand-written (data/golden/anchors.jsonl).
2. Synthesize with a strong model, few-shot from golden set (prompts/synthesize.md).
3. Filter per CONTRIBUTING.md checklist.
4. Hold out 10% to data/eval/. Evaluate BOTH persona consistency and task accuracy.
5. Record every batch in data/BATCH_LOG.md.

## Training (Unsloth)
- LoRA rank 16-32, alpha 32; 2-3 epochs; watch eval loss (overfits fast).
- Post-train: generic prompts (math/code/refusal) to check for forgetting.
