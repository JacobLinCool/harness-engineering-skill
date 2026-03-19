# Knowledge Store Contract

Use this contract to decide which files the target repository must contain, which ones are conditional, and how navigation should work.

## Table of Contents

- [Core principles](#core-principles)
- [Always-required topology](#always-required-topology)
- [Conditional topology](#conditional-topology)
- [Navigation rules](#navigation-rules)
- [Freshness rules](#freshness-rules)
- [Validation targets](#validation-targets)

## Core principles

- Keep durable knowledge in repository-local Markdown.
- Keep `AGENTS.md` short and use it only as a map to deeper docs.
- Prefer one living source of truth per responsibility.
- Delete stale or duplicate docs from active navigation.
- Add conditional docs only when the repository actually needs them.

## Always-required topology

Every harness-style repository should have:

```text
AGENTS.md
ARCHITECTURE.md
docs/
├── PLANS.md
├── QUALITY_SCORE.md
├── RELIABILITY.md
├── SECURITY.md
├── exec-plans/
│   ├── active/
│   ├── completed/
│   └── tech-debt-tracker.md
└── references/
    └── index.md
```

Responsibilities:

- `AGENTS.md`: entrypoint and table of contents for agents
- `ARCHITECTURE.md`: top-level domain map, boundaries, and layering
- `docs/PLANS.md`: how work is planned, where plans live, and active/completed plan conventions
- `docs/QUALITY_SCORE.md`: current quality grades, gaps, and upgrade targets
- `docs/RELIABILITY.md`: service expectations, failure modes, and operational constraints
- `docs/SECURITY.md`: trust boundaries, sensitive data rules, and security review expectations
- `docs/exec-plans/`: versioned active/completed plans plus a durable tech-debt queue
- `docs/references/index.md`: catalog of repo-local reference material

## Conditional topology

Create these only when the repository surface justifies them:

```text
docs/
├── DESIGN.md
├── FRONTEND.md
├── PRODUCT_SENSE.md
├── design-docs/
│   ├── index.md
│   └── core-beliefs.md
├── product-specs/
│   └── index.md
└── generated/
    └── db-schema.md
```

Use these conditions:

- `docs/design-docs/`: long-lived design rationale, architectural decisions, or UX rationale that will accumulate over time
- `docs/product-specs/`: feature specs, workflows, or user-facing behavior definitions
- `docs/DESIGN.md`: visual language, interaction patterns, or design-system guidance
- `docs/FRONTEND.md`: browser/app UI structure, state boundaries, and validation guidance
- `docs/PRODUCT_SENSE.md`: product goals, prioritization heuristics, tradeoffs, or decision principles
- `docs/generated/db-schema.md`: generated or maintained schema summary when the repo owns relational data models, migrations, or other durable database structure

If the repository does not have the underlying surface, omit the file or directory entirely.

## Navigation rules

- `AGENTS.md` must link to every always-required doc.
- If a conditional doc or index exists, `AGENTS.md` must link to it.
- Grouped doc directories must have an `index.md`.
- Each `index.md` must link to every sibling Markdown file in the same directory, except itself.
- Links in the knowledge store should be relative and local whenever possible.

## Freshness rules

- Rewrite docs when the topic is still needed but the contents are materially wrong.
- Replace docs from scratch when the current structure is too compromised to salvage.
- Delete docs that are obsolete, misleading, or duplicated elsewhere.
- Update `docs/QUALITY_SCORE.md` and `docs/exec-plans/tech-debt-tracker.md` every time a bootstrap or migration leaves known gaps behind.

## Validation targets

The bundled validator treats these as failure conditions:

- missing always-required files or directories
- broken local Markdown links
- index files that fail to cover sibling docs
- `AGENTS.md` missing links to existing required or conditional docs
