# Picard Release Process

> **Delivery model:** solo agile, release-train cadence; each release = a
> themed batch of commits shipped the same day. A release is a themed batch,
> not a calendar slot. Docs-only work may ride with the next release rather
> than earn its own tag.

## Version levels (pre-1.0 SemVer)

`major.minor.patch` where **minor = themed feature batch**, **patch =
fix / hardening / config / process**. Major is reserved until 1.0 policy
is agreed (post first fine-tune validation).

| Bump | Use for | Precedent |
|---|---|---|
| minor (`v0.N.0`) | A capability tier shipped: scaffold, tooling, synthesis batch, training milestone | v0.1.0 scaffold · v0.3.0 batch 001 + eval split |
| patch (`v0.N.M`) | Fix / hardening / process increments within a phase | — (none yet) |

Boundaries are **tag-aligned**: every CHANGELOG version entry ends at an
annotated tag, so git history and the docs can never disagree.

## The ritual

1. **Decide the version level** using the table above.
2. **Update the living docs in one pass:**
   - `CHANGELOG.md` — Keep a Changelog entry under the new version heading,
     **with the commit range** (`<base>..<head>`)
   - `ROADMAP.md` — phase status column
   - `BACKLOG.md` — strike shipped rows (backlog stays canonical; issues follow it)
   - `data/BATCH_LOG.md` — for anything touching training data: provenance,
     counts, filter outcome. **No data ships without a batch-log entry.**
3. **Close the mirrored issues** for anything shipped, each with a one-line
   "shipped in vX.Y.Z" comment. Issues never drift ahead of BACKLOG.
4. **Commit, tag, push:**
   `git add <explicit paths>` (never `-A` — public repo, stray files stay
   visible in `git status`) → commit → `git tag -a vX.Y.Z -m "theme"` →
   `git push && git push --tags`.

## Definition of Done per release

- `python scripts/validate_jsonl.py` green on every JSONL the release ships
- Filtered data matches `docs/DATA_SPEC.md` quotas; batch provenance logged
- CHANGELOG + ROADMAP + BACKLOG updated in the same commit as the code/data
- Data provenance and license posture unchanged or improved: every shipped
  example has logged provenance and passes the `CONTRIBUTING.md` checks
- Issues closed with ship comments
- Tagged and pushed; `git log --oneline --decorate` shows the tag at HEAD

## Deliberately not ported from SnD (and why)

- **No releases register / generator** (`releases.json`, `make_release.py`) —
  at this cadence the CHANGELOG *is* the register. Revisit when releases
  outgrow one hand-written entry each.
- **No executive layer** — one engineer, one audience: the mirror.
- **No file-manifest policy** — `git log --stat <range>` is the manifest;
  the repo is small and every tracked file is meant to be seen.
