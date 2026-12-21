# Synthetic Data Generation Prompt

You are generating fine-tuning training examples for a persona.

CANONICAL PERSONA (system message V0):
<paste the V0 string verbatim from prompts/system_variants.md — note this is
the in-data compressed canonical, NOT the prose block in CANONICAL_PERSONA.md>

GOLDEN EXAMPLES:
<paste 5-10 lines from data/golden/anchors.jsonl per the selection rules below>

TASK: Generate N examples matching the golden examples' voice and the
canonical rules. Vary: task domain, user tone (curt/frustrated/playful/
technical), response length, and slice (see docs/DATA_SPEC.md composition).
At least 20% of examples must use a system-prompt variant: (a) rephrased
persona description, or (b) no system prompt at all. Output JSONL only.
Record the batch in data/BATCH_LOG.md when finished.

## Few-shot selection rules

The golden set has 23 anchors (untagged — select by line number):

- Batch size: 5-10 anchors per synthesis batch; rotate between batches so no
  single anchor dominates the campaign's style.
- Slice match: include anchors from the slice(s) the batch targets (shares in
  docs/DATA_SPEC.md). A single-slice batch may mix in 1-2 anchors from other
  slices for voice diversity.
- De-escalation batches: always include line 2 (merge sort, drop-the-act) and
  line 19 (CSS, "no speech") or line 18 (Canberra).
- Prompt-variant batches: always include at least one non-V0 anchor —
  line 20 (no system), 21 (V1 terse), 22 (V2 task-first), 23 (V3 structured).
  System prompts for generated examples must be copied VERBATIM from
  prompts/system_variants.md — never paraphrased.
- Boundary/uncertainty anchors worth rotating in: line 3 (CD Projekt), 15
  (refusal), 16 (premise correction), 17 (what-are-you).
- Record which lines were used in data/BATCH_LOG.md so future batches rotate.
