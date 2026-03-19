# Harness Engineering Skill

An agent skill for turning a repository into an agent-first knowledge store.

It operationalizes the ideas from OpenAI's [Harness engineering](https://openai.com/index/harness-engineering/) article: keep `AGENTS.md` short, move durable knowledge into a structured `docs/` system of record, retire stale docs aggressively, and validate the documentation topology mechanically.

## What This Skill Does

`harness-engineering` supports two workflows:

- Bootstrap a new repository with a harness-style documentation scaffold.
- Migrate an existing repository by auditing current docs against the real codebase, rewriting or replacing what is still needed, and deleting stale docs from active navigation.

The skill ships with:

- a task-oriented [SKILL.md](.agents/skills/harness-engineering/SKILL.md)
- detailed implementation references in [.agents/skills/harness-engineering/references](.agents/skills/harness-engineering/references)
- reusable doc templates in [.agents/skills/harness-engineering/assets/templates](.agents/skills/harness-engineering/assets/templates)
- a stdlib-only validator in [.agents/skills/harness-engineering/scripts/validate_harness_docs.py](.agents/skills/harness-engineering/scripts/validate_harness_docs.py)

## Install

This repo is compatible with the [`skills` CLI](https://skills.sh/docs/cli).

### Install From GitHub

If you have access to the repository on GitHub:

```bash
npx skills add JacobLinCool/harness-engineering-skill --skill harness-engineering
```

For a global install:

```bash
npx skills add JacobLinCool/harness-engineering-skill --skill harness-engineering -g -y
```

To preview what the package exposes before installing:

```bash
npx skills add JacobLinCool/harness-engineering-skill --list
```

### Install From A Local Checkout

From this repository root:

```bash
npx skills add . --skill harness-engineering
```

Preview locally first:

```bash
npx skills add . --list
```

## Use

After installation, invoke the skill explicitly:

```text
Use $harness-engineering to bootstrap this repository into an agent-first knowledge store.
```

Or:

```text
Use $harness-engineering to migrate this repository's stale docs into a harness-engineering layout.
```

The skill will:

- inspect the real repository surface first
- choose bootstrap or migration flow
- materialize required docs and only the conditional docs that actually apply
- update `docs/QUALITY_SCORE.md` and `docs/exec-plans/tech-debt-tracker.md`
- run the bundled validator before claiming success

## Knowledge Store Contract

The target repository is expected to end up with these always-required artifacts:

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

Additional docs such as `docs/FRONTEND.md`, `docs/DESIGN.md`, `docs/PRODUCT_SENSE.md`, `docs/design-docs/`, `docs/product-specs/`, and `docs/generated/db-schema.md` are created only when the repository actually needs them.

## Validate

Run the bundled validator against any target repository:

```bash
python3 .agents/skills/harness-engineering/scripts/validate_harness_docs.py /path/to/repo
```

It checks:

- required topology
- broken local Markdown links
- stale directory indexes
- `AGENTS.md` map drift

## Repository Layout

```text
.agents/skills/harness-engineering/
├── SKILL.md
├── agents/openai.yaml
├── assets/templates/
├── references/
└── scripts/validate_harness_docs.py
```

Start here if you want to inspect or extend the skill:

- [SKILL.md](.agents/skills/harness-engineering/SKILL.md)
- [references/knowledge-store-contract.md](.agents/skills/harness-engineering/references/knowledge-store-contract.md)
- [references/bootstrap-playbook.md](.agents/skills/harness-engineering/references/bootstrap-playbook.md)
- [references/migration-playbook.md](.agents/skills/harness-engineering/references/migration-playbook.md)

## Sources

- [Skills documentation](https://skills.sh/docs)
- [Skills CLI reference](https://skills.sh/docs/cli)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)
