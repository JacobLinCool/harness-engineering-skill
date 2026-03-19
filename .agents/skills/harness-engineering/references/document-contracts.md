# Document Contracts

Use these contracts when filling templates or rewriting existing docs.

## Table of Contents

- [Top-level docs](#top-level-docs)
- [Core docs under docs/](#core-docs-under-docs)
- [Conditional docs](#conditional-docs)
- [Maintenance expectations](#maintenance-expectations)

## Top-level docs

### `AGENTS.md`

Must contain:

- a one-paragraph explanation that it is the agent entrypoint
- a short ordered reading path
- links to every required living source of truth
- links to any conditional docs that currently exist

Must not contain:

- full standards manuals
- stale compatibility notes
- duplicated architecture or product content already owned elsewhere

### `ARCHITECTURE.md`

Must contain:

- top-level domain or subsystem map
- important boundaries and dependency directions
- where cross-cutting concerns enter the system
- links to deeper docs when needed

Omit speculative architecture that is not implemented or planned clearly enough to guide work.

## Core docs under docs/

### `docs/PLANS.md`

Must contain:

- where active plans live
- where completed plans live
- how to track tech debt
- naming and lifecycle expectations for execution plans

### `docs/QUALITY_SCORE.md`

Must contain:

- graded areas or domains
- evidence or reasoning behind each grade
- next upgrades or gaps

This doc is the quality ledger for agent legibility, not a vanity scorecard.

### `docs/RELIABILITY.md`

Must contain:

- uptime or failure expectations when known
- important operational invariants
- recovery or debugging guidance references
- any service-level guardrails that affect implementation

### `docs/SECURITY.md`

Must contain:

- trust boundaries
- sensitive data handling rules
- auth or secret-management expectations
- review or escalation guidance for risky changes

### `docs/references/index.md`

Must contain:

- a catalog of reference material stored in `docs/references/`
- one-line intent per linked reference

If there are no additional reference files yet, say so explicitly and leave the index ready for future additions.

### `docs/exec-plans/tech-debt-tracker.md`

Must contain:

- concrete debt items
- enough context to understand why the debt matters
- a clear desired future state

Keep it actionable. Avoid dumping vague complaints.

## Conditional docs

### `docs/design-docs/index.md`

Create only when the repo needs a durable design history.

Must contain:

- links to every sibling design doc
- verification or freshness notes when useful

### `docs/design-docs/core-beliefs.md`

Create when the repository benefits from durable design principles or agent-first operating beliefs.

Must contain:

- stable principles that guide repeated design choices
- language tight enough to drive reviews and rewrites

### `docs/product-specs/index.md`

Create only when user-facing behavior is important enough to require specs.

Must contain:

- links to every sibling spec
- one-line summaries per spec

### `docs/DESIGN.md`

Create when the repo has visual or interaction design concerns.

Must contain:

- design-system rules or visual direction
- interaction principles
- links to deeper design docs if they exist

### `docs/FRONTEND.md`

Create when the repo has a UI surface.

Must contain:

- UI architecture map
- state and data-flow boundaries
- validation expectations for user journeys

### `docs/PRODUCT_SENSE.md`

Create when product tradeoffs should be encoded explicitly.

Must contain:

- target user or operator framing
- prioritization heuristics
- tradeoff rules that influence implementation choices

### `docs/generated/db-schema.md`

Create when the repo owns durable schema or migrations.

Must contain:

- current schema summary or generation instructions
- clear provenance when generated
- links to canonical schema sources

Do not create this file for repositories that do not own a meaningful data model.

## Maintenance expectations

- Rewrite or replace docs when the implementation changes materially.
- Update indexes whenever sibling docs are added or removed.
- Keep exactly one living source of truth per responsibility.
- Move historical discussion into plans or decision logs only when it remains useful and true.
