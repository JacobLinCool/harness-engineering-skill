# Harness Engineering Article Reference

Source article: [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/) by Ryan Lopopolo, OpenAI, February 11, 2026.

This reference is a dense implementation-oriented paraphrase of the article. Use it when the skill needs the reasoning behind a documentation or workflow rule, not when you only need the execution checklist.

## Table of Contents

- [We started with an empty git repository](#we-started-with-an-empty-git-repository)
- [Redefining the role of the engineer](#redefining-the-role-of-the-engineer)
- [Increasing application legibility](#increasing-application-legibility)
- [We made repository knowledge the system of record](#we-made-repository-knowledge-the-system-of-record)
- [Agent legibility is the goal](#agent-legibility-is-the-goal)
- [Enforcing architecture and taste](#enforcing-architecture-and-taste)
- [Throughput changes the merge philosophy](#throughput-changes-the-merge-philosophy)
- [What agent-generated actually means](#what-agent-generated-actually-means)
- [Increasing levels of autonomy](#increasing-levels-of-autonomy)
- [Entropy and garbage collection](#entropy-and-garbage-collection)
- [What we are still learning](#what-we-are-still-learning)
- [Implications for this skill](#implications-for-this-skill)

## We started with an empty git repository

The article describes a product whose repository was agent-generated from the first commit onward, including repository shape, CI, formatting, AGENTS instructions, and later all product code, tooling, docs, and tests. The point is not that every team must start from zero. The point is that agent effectiveness depends on intentionally shaping the environment instead of treating documentation and tooling as afterthoughts.

For this skill, that means:

- a greenfield repository should receive a documentation scaffold immediately
- an existing repository should be treated as improvable infrastructure, not as a sacred artifact
- doc structure is part of the engineering system, not just project hygiene

## Redefining the role of the engineer

The article reframes engineers as designers of environment, intent, and feedback loops rather than direct authors of every code path. When an agent fails, the fix is not "push harder on the same prompt." The fix is to identify which missing capability, missing abstraction, or missing source of truth blocked the agent, then encode that capability into the repository.

For this skill, the relevant lesson is that documentation should be built to unlock future agent execution:

- turn repeated human explanations into versioned docs
- convert unspoken expectations into explicit contracts
- capture recurring cleanup tasks as durable artifacts instead of one-off review comments

## Increasing application legibility

OpenAI made application behavior legible to agents by exposing the UI, logs, metrics, traces, and isolated worktree-specific environments directly to the toolchain. The article treats this as a throughput problem: as code output rises, human QA becomes the bottleneck unless agents can inspect runtime behavior themselves.

This skill only covers the documentation slice of that idea, but the principle still matters:

- if a repository has a UI surface, encode frontend guidance in repo-local docs
- if a repository has a database or migrations, expose schema information in repo-local docs
- if a repository has operational or reliability constraints, make them discoverable in `docs/RELIABILITY.md` and related runbooks

## We made repository knowledge the system of record

This is the most important section for this skill. The article argues against one giant `AGENTS.md` because:

- context is scarce, so large manuals crowd out the task and the code
- when every rule is labeled important, nothing receives the right weight
- monolithic instructions rot quickly and are hard to verify mechanically

Instead, the repository should provide a short entry document and a structured knowledge store. `AGENTS.md` becomes a map into the rest of the repo. The real source of truth lives in a predictable `docs/` tree with indexes, architecture docs, execution plans, references, and quality tracking.

The article also emphasizes progressive disclosure:

- start the agent with a small stable entry point
- teach it where to look next
- validate the structure with automation instead of trusting humans to remember it

This skill translates that directly into:

- a short `AGENTS.md`
- required knowledge-store paths
- index files for grouped doc sets
- a validator that catches drift

## Agent legibility is the goal

The repository is optimized for what an agent can discover and reason about in context. Knowledge trapped in chat, meetings, or someone's memory is invisible to the agent. The article treats repository-local Markdown, code, schemas, and execution plans as the practical boundary of usable knowledge.

Implications:

- if a decision matters repeatedly, encode it in-repo
- prefer in-repo references over external lore
- structure docs around discoverability and reasoning, not around human nostalgia for old layout patterns

The article also notes that technologies with predictable structure and inspectable internals are easier for agents to model. This skill applies the same bias to documentation:

- prefer stable directory conventions
- prefer explicit contracts to vague prose
- prefer a few durable docs to many overlapping partial notes

## Enforcing architecture and taste

The article argues that documentation alone is insufficient. Agents need hard boundaries and mechanically enforced structure. OpenAI used custom linters and structural tests to enforce dependency directions, naming rules, file-size limits, logging requirements, and other "taste invariants."

This skill encodes the documentation analogue:

- required repository topology
- required `AGENTS.md` link coverage
- required index freshness
- broken-link checks across the knowledge store

The underlying principle is to enforce invariants while leaving room for local implementation detail. The docs should be strict about where knowledge lives and how it is found, but flexible about repository-specific content.

## Throughput changes the merge philosophy

The article notes that high agent throughput changes which delays are acceptable. In that environment, short-lived PRs and fast follow-up fixes can outperform heavy, blocking review gates.

This skill should not be read as a blanket instruction to lower quality. The relevant transfer is narrower:

- doc maintenance must be cheap enough to happen continuously
- outdated docs should be fixed quickly rather than tolerated for long periods
- doc-gardening should be incremental and frequent

That is why the skill requires explicit doc debt tracking and a lightweight validator.

## What agent-generated actually means

The article uses "agent-generated" broadly: product code, tests, CI, developer tools, docs, design history, evaluation harnesses, review artifacts, scripts, and dashboards all count. Humans remain responsible for prioritization, acceptance criteria, and final judgment.

For this skill, that means documentation work is not secondary. The repository docs are part of the system that makes future implementation reliable.

## Increasing levels of autonomy

The article describes an environment where a single prompt can trigger validation, reproduction, implementation, verification, PR creation, feedback handling, failure remediation, and merge. It also warns that this level of autonomy depends on real investment in repository structure and tooling.

This skill supports one prerequisite for that autonomy:

- agents need a dependable documentation map
- they need current docs to reason without external hand-holding
- they need mechanical checks so repository knowledge does not silently drift

## Entropy and garbage collection

The article treats drift as inevitable. Agents amplify both good and bad patterns. OpenAI first tried manual cleanup, then switched to encoded principles plus recurring cleanup tasks. Their model is closer to garbage collection than periodic spring cleaning: pay debt down continuously before it compounds.

That logic directly motivates two required artifacts in this skill:

- `docs/QUALITY_SCORE.md` for grading current knowledge quality
- `docs/exec-plans/tech-debt-tracker.md` for targeted cleanup backlog

It also motivates the migration rule to delete or replace stale docs instead of keeping misleading content around.

## What we are still learning

The article ends with uncertainty about long-term architectural coherence in fully agent-generated systems. What is already clear is that discipline shifts from hand-writing code toward building the scaffolding that keeps the system understandable and correct over time.

This skill should therefore be used as scaffolding, not ceremony. If a document or layout rule does not increase agent legibility, discoverability, or maintainability, do not keep it.

## Implications for this skill

Use the article as justification for these operational rules:

1. Keep `AGENTS.md` short and navigational.
2. Treat the repository docs as the agent-visible system of record.
3. Use a stable doc layout with progressive disclosure.
4. Validate structure mechanically.
5. Delete stale documentation from active use.
6. Track documentation debt continuously.
