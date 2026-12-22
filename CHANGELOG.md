# Changelog

All notable changes documented here. Format based on keepachangelog.com.
This project adheres to Semantic Versioning.

## [Unreleased]

## [0.3.1] - 2026-12-21

Release process — policy and docs only, no code changes. Range `9281383..f1580ab` plus this commit.

### Added
- `docs/RELEASE_PROCESS.md` — version-level policy (minor = themed batch,
  patch = fix/process), the ship ritual, Definition of Done, and what was
  deliberately not ported from SnD
- ROADMAP.md: "Versioning & release policy" section

### Changed
- Promoted prior [Unreleased] items into this release: `scripts/train_lora.md`
  P3 smoke-run runbook (config rationale, health checks, probe criteria);
  `scripts/synth_client.py` now tracked; stray root `BATCH_LOG.md` removed in
  favor of `data/BATCH_LOG.md`

## [0.3.0] - 2026-12-21

### Added
- Batch 001 synthesis: 200 filtered examples (180 train / 20 eval) from local Qwen
  via Unsloth Studio API, meeting the DATA_SPEC quota 60/40/40/30/20/10 exactly
- Makeup generation run: 131 additional valid examples (multi_turn 52, persona_light 30,
  boundary 30, de_escalation 19) appended to the raw pool
- `scripts/makeup_batch.py` — batch makeup generator (API key read from STUDIO_API_KEY env)
- `scripts/filter_batch.py` — structural checks, slice classification with provenance-based
  tagging for appended lines, exact-quota selection, variant floor (40 non-V0)
- Held-out eval split: `data/eval/batch_001_eval_filtered.jsonl` (20 examples)
- System-prompt variant pool (canonical / rephrased x3 / absent) in
  prompts/system_variants.md
- Two top-up anchors covering variants V2 and V3; golden set complete at 23
- Few-shot selection rules in prompts/synthesize.md; persona placeholder now
  points at the in-data V0 canonical string
### Changed
- .gitignore: `data/synthetic/` now tracks assembled prompts and `*_filtered.jsonl`
  batches; raw generation output stays local

## [0.2.0] - 2026-12-21
### Added
- Golden anchor set expanded from 3 to 21 hand-written entries, covering all six
  DATA_SPEC slices (Phase 1 tranche 1)
### Changed
- Validator accepts anchors without a system prompt (DATA_SPEC slice 6); when present,
  the system message must be first and unique
- Validator prints the exception type for bare assertions instead of an empty message
### Fixed
- Trailing newline missing from data/golden/anchors.jsonl

## [0.1.0] - 2026-12-21
### Added
- Project scaffold: README, canonical persona block, data specification
- Golden anchor examples (3 starter entries), synthesis prompt, JSONL validator
- Tracking suite: ADRs 0001-0005, decision index, backlog, roadmap, changelog,
  contributing (data-quality contract), LICENSE, batch log
