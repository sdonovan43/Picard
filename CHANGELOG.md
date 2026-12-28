# Changelog

All notable changes to **Picard — the captain-persona fine-tune** are documented
here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow Semantic Versioning (pre-1.0: **minor** = themed capability
batch, **patch** = fix / process increment). Policy of record:
[docs/RELEASE_PROCESS.md](docs/RELEASE_PROCESS.md).

Each release lists its commit range so any entry can be traced back to source.
Current release: **v0.3.3** (2026-12-21).

## [Unreleased]

### Added (smoke-run bring-up, 2026-12-27)

- **Smoke-run tooling tracked:** `scripts/train_smoke.py` (packed-GGUF
  LoRA trainer: auto layer offload, packing to 2048, assistant-only loss
  via `SFTConfig assistant_only_loss=True`), `scripts/convert_train_data.py`,
  `scripts/probe_persona.py`, and `data/train/` (203 train / 20 eval rows -
  the repo carries what trained the model)
- **Runbook reality-check** (`scripts/train_lora.md`): memory map for
  24 GB VRAM + ~27 GiB host RAM, ~10 min streaming weight load, Triton
  segfault workaround `UNSLOTH_COMPILE_DISABLE=1` (risk P-R3)
- **Runbook findings update:** run 4 blocked by host RAM exhaustion
  (0.29 GiB usable at block-swap fit; suspected stale processes) - risk P-R4
- **Removed:** unfilled Dependabot starter template (`.github/dependabot2.yml`)
  - wrong filename, empty ecosystem, dead config (commit b0e4748)

### Backlog (planned)

> Canonical ordering lives in BACKLOG.md; nothing here runs ahead of it.
> Epic-issue mirror (E1-E5, label `epic`) is pending seeding - until
> it exists, BACKLOG is the sole mirror source.
- **E3 · Smoke run** (BACKLOG #10): LoRA r=16 / α=16, 2 epochs over 203 train
  rows; runbook `scripts/train_lora.md`; needs the serving model (~22.5 GiB)
  evicted first — risk P-R1
- **E2 · Batch 002** (BACKLOG #11): gated item — its shape is decided at the
  smoke-run review; target is the 500-filtered-example Phase-2 exit
  (currently 200, debt P-D1)
- **E3 · Second run** (BACKLOG #12): r=32 / 3 epochs; only after #10's loss
  curve is reviewed
- **E4 · Evaluation suite** (BACKLOG #13–16): dual-axis eval (persona judge +
  task accuracy), de-escalation and forgetting probes; #13 is the Phase-4 exit
- **E5 · Deployment**: icebox — reopens only after Phase 4 passes

## [0.3.3] - 2026-12-21

Fix-forward on v0.3.2 - three defects that commit introduced, caught by
reading the pushed file line by line. Docs only.
Commits: `5faedca..v0.3.3 (tag)`.

### Added
- **`.gitattributes`** - `* text=auto` plus `*.md text eol=lf`: endings
  pinned at the source so the CRLF warning cannot come back

### Fixed
- **Restored the E3 smoke-run bullet** in the Unreleased backlog - the
  v0.3.2 blockquote repair skipped one line too many and ate the bullet's
  first line, orphaning its continuation
- **Resolved the `REPLACEME` placeholder** in the v0.3.2 entry - the range
  substitution ran before the entry was inserted, so the placeholder
  shipped verbatim; the range is now the real v0.3.1 commit
- **Made the line-endings note true** - v0.3.2 claimed CRLF->LF that
  Windows text-mode writes silently undid; this commit converts at the
  byte level and pins the result via .gitattributes

## [0.3.2] - 2026-12-21

Changelog hardening - structure, traceability, live backlog. Docs only.
Commits: `9242ff5..v0.3.2 (tag)`.

### Added
- **Unreleased "Backlog (planned)" mirror** - open items E2-E5 with BACKLOG
  row numbers, risks (P-R1, P-D1), and epic cross-references

### Changed
- CHANGELOG rebuilt to the SnD standard: project preamble with SemVer policy
  and a "Current release" line; per-release theme line; commit ranges for
  all four releases resolved from git tags, not memory; bolded leads
  carrying what + why
- Unreleased blockquote corrected to match reality: epic issues are not yet
  seeded, so BACKLOG is stated as the sole mirror source
- Line endings normalized CRLF->LF so git stops warning

## [0.3.1] - 2026-12-21

Release process — policy and docs only, no code changes. Commits: `9281383..9242ff5`.

### Added
- **`docs/RELEASE_PROCESS.md`** — the contract for every future release:
  version-level policy, the ship ritual, Definition of Done, and an explicit
  list of what was deliberately *not* ported from SnD (release register,
  doc generators) and why
- **ROADMAP.md "Versioning & release policy"** section — the roadmap now
  states the cadence, so planning and release docs can't drift apart

### Changed
- **Promoted the P3 runbook into a release:** `scripts/train_lora.md` —
  LoRA config rationale (why smoke before real), pre-flight health checks,
  and eval-loss probe criteria
- **`scripts/synth_client.py` is now tracked** — the synthesis API client
  ships with the repo instead of living untracked beside it
- **Hygiene:** stray root `BATCH_LOG.md` removed in favor of
  `data/BATCH_LOG.md` — batch provenance has exactly one home

## [0.3.0] - 2026-12-21

Batch 001: the synthesis pipeline run end to end — 200 filtered examples,
DATA_SPEC quota met exactly. Commits: `9fc4903..9281383`.

### Added
- **Batch 001 synthesis:** 200 filtered examples (180 train / 20 eval) from
  local Qwen via the Unsloth Studio API, meeting the DATA_SPEC quota
  60/40/40/30/20/10 exactly — no slice over- or under-represented
- **Makeup generation run:** 131 additional valid examples (multi_turn 52,
  persona_light 30, boundary 30, de_escalation 19) appended to the raw pool
- **`scripts/makeup_batch.py`** — batch makeup generator (API key read from
  `STUDIO_API_KEY`, never in-tree)
- **`scripts/filter_batch.py`** — structural checks, slice classification
  with provenance-based tagging for appended lines, exact-quota selection,
  and the variant floor (≥40 non-V0)
- **Held-out eval split:** `data/eval/batch_001_eval_filtered.jsonl`
  (20 examples) — carved before training, never enters the train set
- **System-prompt variant pool** (canonical / rephrased x3 / absent) in
  `prompts/system_variants.md`
- **Two top-up anchors** covering variants V2 and V3 — golden set complete
  at 23
- **Few-shot selection rules** in `prompts/synthesize.md`; persona
  placeholder now points at the in-data V0 canonical string

### Changed
- **.gitignore:** `data/synthetic/` now tracks assembled prompts and
  `*_filtered.jsonl` batches; raw generation output stays local — the repo
  carries what trained the model, not every draft

## [0.2.0] - 2026-12-21

Phase 1 complete: the voice bar that gated Phase 2 — golden set expanded
and the validator hardened to match the spec. Commits: `5435734..9fc4903`.

### Added
- **Golden anchor set expanded 3 → 21** hand-written entries, covering all
  six DATA_SPEC slices (Phase 1 tranche 1)

### Changed
- **Validator accepts anchors without a system prompt** (DATA_SPEC slice 6);
  when present, the system message must be first and unique
- **Validator prints the exception type** for bare assertions instead of an
  empty failure message — a red run now says *why*

### Fixed
- Trailing newline missing from `data/golden/anchors.jsonl`

## [0.1.0] - 2026-12-21

Scaffold: persona, spec, tooling, and the full tracking suite — before any
data was generated. Commits: `c777f02..5435734`.

### Added
- **Project scaffold:** README, `CANONICAL_PERSONA.md` (the single source of
  truth the whole pipeline derives from), and the data specification
- **Golden anchor starter set** (3 entries), synthesis prompt, and
  `scripts/validate_jsonl.py` — the quality gate exists from day one
- **Tracking suite:** ADRs 0001–0005 + decision index, BACKLOG, ROADMAP,
  CHANGELOG, CONTRIBUTING.md (the data-quality contract), LICENSE, batch log

