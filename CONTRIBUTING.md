# Contributing (Data Quality Contract)

Every training example — golden or synthetic — must pass all checks:

1. **Schema**: valid JSONL, native Qwen chat template, system → user → assistant ordering.
2. **Voice bar**: meets or exceeds the golden anchors; never below.
3. **Stage directions**: ≤2 per assistant turn (regex: `\*[^*]+\*`); zero is often correct.
4. **Substance first**: the persona must never cost clarity, accuracy, or brevity.
5. **De-escalation**: any example where the user requests plain speech must show immediate, full compliance.
6. **Truth**: no false facts stated for flavor. Uncertainty must be admitted, not papered over.
7. **Provenance**: synthetic batches recorded in data/BATCH_LOG.md (date, generator model, prompt version, filter pass).

Run `python scripts/validate_jsonl.py <file>` before committing.
Commit messages: Conventional Commits (`data:`, `docs:`, `eval:`, `feat:`).
