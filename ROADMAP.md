# Roadmap

| Phase | Deliverable | Exit criterion |
|---|---|---|
| 0. Scaffold | Repo, persona block, data spec, validator, tracking suite | git push verified; validator passes on golden set |
| 1. Golden set | 20-30 hand-written anchors | Every DATA_SPEC slice represented; voice bar agreed |
| 2. Synthesis | 500-1,500 filtered examples | Filter checklist applied; eval split carved; batch logged |
| 3. Training | ≥1 LoRA adapter in Unsloth | Eval loss curve reviewed; no catastrophic forgetting |
| 4. Evaluation | Dual-axis report | Persona + accuracy pass; drift & de-escalation tests pass |
| 5. Deployment | Usable model/adapter | Persona survives WITHOUT system prompt (the point of fine-tuning) |

Principle: each phase gates the next. No training before the golden set
defines the voice bar; no deployment before dual-axis eval passes.
