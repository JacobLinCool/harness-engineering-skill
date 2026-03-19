# Migration Playbook

Use this playbook when the target repository already has documentation that may be partially useful, stale, or actively misleading.

## Table of Contents

- [Step 1: inventory repository truth](#step-1-inventory-repository-truth)
- [Step 2: inventory repository docs](#step-2-inventory-repository-docs)
- [Step 3: classify every doc](#step-3-classify-every-doc)
- [Step 4: rebuild the knowledge store](#step-4-rebuild-the-knowledge-store)
- [Step 5: retire stale documentation aggressively](#step-5-retire-stale-documentation-aggressively)
- [Step 6: record debt and validate](#step-6-record-debt-and-validate)

## Step 1: inventory repository truth

Read the sources that define the live system:

- entrypoints and runtime wiring
- package manifests and toolchain config
- API schemas
- migrations or database schema files
- tests that define current behavior
- deployment or operational config

Do not trust legacy docs until they are proven consistent with these sources.

## Step 2: inventory repository docs

Find the docs that influence engineering work:

- root Markdown files
- `docs/` trees
- architecture or ADR folders
- onboarding docs
- runbooks
- product or design specs

For each doc, capture:

- current path
- intended responsibility
- whether it still reflects current implementation
- which newer source already supersedes it, if any

## Step 3: classify every doc

Assign exactly one class:

- `keep-and-move`
- `rewrite`
- `replace`
- `delete`

Use these definitions:

- `keep-and-move`: contents are still true and only need relocation or relinking
- `rewrite`: topic still matters, but enough details are wrong that the body must be rewritten
- `replace`: responsibility is valid, but the current document shape or information architecture is unsalvageable
- `delete`: topic is obsolete, duplicated, or misleading

When in doubt, prefer `rewrite` or `replace` over carrying forward suspicious text.

## Step 4: rebuild the knowledge store

1. Materialize the always-required structure.
2. Move or rewrite surviving docs into the contract layout.
3. Add conditional docs only when justified by the live repo.
4. Rebuild indexes and `AGENTS.md` links around current sources of truth.

Prefer merging overlapping docs into one clearer document rather than preserving multiple weak ones.

## Step 5: retire stale documentation aggressively

Delete stale docs from active navigation immediately.

Do not:

- keep misleading docs linked from `AGENTS.md`
- preserve old paths "just in case"
- leave duplicate versions of the same responsibility without a strong reason
- retain compatibility pointers to obsolete docs when the new doc already exists

If a deleted document contained one still-useful fact, move that fact into the correct living doc instead of keeping the old file around.

## Step 6: record debt and validate

Update:

- `docs/QUALITY_SCORE.md`
- `docs/exec-plans/tech-debt-tracker.md`

Then run:

```bash
python3 <skill-dir>/scripts/validate_harness_docs.py <target-repo>
```

Treat validator findings as migration blockers, not as optional cleanup.
