# Changelog

All notable changes documented here. Format based on keepachangelog.com.
This project adheres to Semantic Versioning.

## [Unreleased]

- .gitignore: `data/synthetic/` now tracks assembled prompts and `*_filtered.jsonl` batches; raw generation output stays local. Fixes the batch 001 prompt being silently untracked in 0506f90.

- P2 started: `scripts/build_synth_prompt.py` assembles synthesis prompts (V0 pulled from golden anchor line 1, cross-checked against the variant pool; placeholders filled by regex, gated); batch 001 prompt assembled at `data/synthetic/batch_001_prompt.md` (9 anchors, quota 60/40/40/30/20/10 of 200). BATCH_LOG.md gains an Anchors column; batch-001 row opened as PENDING.
### Added
- System-prompt variant pool (canonical / rephrased x3 / absent) in
  prompts/system_variants.md
- Two top-up anchors covering variants V2 and V3; golden set complete at 23
- Few-shot selection rules in prompts/synthesize.md; persona placeholder now
  points at the in-data V0 canonical string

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
