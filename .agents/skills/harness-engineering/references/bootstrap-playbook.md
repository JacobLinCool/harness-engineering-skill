# Bootstrap Playbook

Use this playbook when the repository is new or too under-documented for migration to be worth the overhead.

## Table of Contents

- [Step 1: inspect the real surface](#step-1-inspect-the-real-surface)
- [Step 2: materialize the base knowledge store](#step-2-materialize-the-base-knowledge-store)
- [Step 3: add only matching optional templates](#step-3-add-only-matching-optional-templates)
- [Step 4: replace placeholders with repository truth](#step-4-replace-placeholders-with-repository-truth)
- [Step 5: seed maintenance artifacts](#step-5-seed-maintenance-artifacts)
- [Step 6: validate and tighten](#step-6-validate-and-tighten)

## Step 1: inspect the real surface

Before copying templates, inspect:

- primary runtime entrypoints
- languages and package managers
- app or service domains
- UI surfaces
- API surfaces
- schema or migration ownership
- whether product specs or design docs are already justified

The template set must follow the repository, not the other way around.

## Step 2: materialize the base knowledge store

Copy everything from `assets/templates/always/` into the target repo.

Expected outcome:

- base topology exists
- `AGENTS.md` already points to the base docs
- execution-plan directories exist
- the repo has dedicated places for plans, quality, reliability, security, and references

## Step 3: add only matching optional templates

Copy optional template groups one by one:

- `conditional/design-docs/`
- `conditional/product-specs/`
- `conditional/design-surface/`
- `conditional/frontend-surface/`
- `conditional/product-sense/`
- `conditional/data-surface/`

After copying each one:

- fill it with real repository facts
- add its link to `AGENTS.md`

Do not copy optional templates preemptively.

## Step 4: replace placeholders with repository truth

Rewrite every copied document so it reflects:

- actual domains and modules
- real commands and workflows
- real reliability and security expectations
- real product and frontend surfaces
- real known gaps

Delete placeholder bullets that are not true for the target repository.

## Step 5: seed maintenance artifacts

Treat setup as incomplete until both files are updated:

- `docs/QUALITY_SCORE.md`
- `docs/exec-plans/tech-debt-tracker.md`

Use them to record:

- missing docs that still need writing
- weak spots in existing docs
- follow-up plan items for agent legibility

## Step 6: validate and tighten

Run:

```bash
python3 <skill-dir>/scripts/validate_harness_docs.py <target-repo>
```

Fix every reported issue.

Common fixes:

- add missing `AGENTS.md` links
- repair relative links
- update an index to include a new sibling doc
- remove placeholder text that implies unsupported surfaces
