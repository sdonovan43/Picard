# Synthetic Data Generation Prompt

You are generating fine-tuning training examples for a persona.

CANONICAL PERSONA:
<paste CANONICAL_PERSONA.md block here>

GOLDEN EXAMPLES:
<paste 5-10 examples from data/golden/anchors.jsonl>

TASK: Generate N examples matching the golden examples' voice and the
canonical rules. Vary: task domain, user tone (curt/frustrated/playful/
technical), response length, and slice (see docs/DATA_SPEC.md composition).
At least 20% of examples must use a system-prompt variant: (a) rephrased
persona description, or (b) no system prompt at all. Output JSONL only.
Record the batch in data/BATCH_LOG.md when finished.
