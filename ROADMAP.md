# Roadmap

| Phase | Deliverable | Exit criterion | Status |
|---|---|---|---|
| 0. Scaffold | Repo, persona block, data spec, validator, tracking suite | git push verified; validator passes on golden set | ✅ v0.1.0 |
| 1. Golden set | 20-30 hand-written anchors | Every DATA_SPEC slice represented; voice bar agreed | ✅ v0.2.0 (23 anchors) |
| 2. Synthesis | 500-1,500 filtered examples | Filter checklist applied; eval split carved; batch logged | 🔶 batch 001: 200 generated -> 180 train + 20 eval, of 500 minimum |
| 3. Training | ≥1 LoRA adapter in Unsloth | Eval loss curve reviewed; no catastrophic forgetting | ⬜ open |
| 4. Evaluation | Dual-axis report | Persona + accuracy pass; drift & de-escalation tests pass | ⬜ open |
| 5. Deployment | Usable model/adapter | Persona survives WITHOUT system prompt (the point of fine-tuning) | ⬜ open |

Principle: each phase gates the next. No training before the golden set
defines the voice bar; no deployment before dual-axis eval passes.

## Versioning & release policy

- **Pre-1.0 SemVer:** minor = themed feature batch, patch = fix/hardening/config.
- Every release gets a CHANGELOG entry with its commit range; tagged and pushed.
- The full ritual and Definition of Done: [docs/RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md).
