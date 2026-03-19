#!/usr/bin/env python3
"""Validate a harness-engineering knowledge store."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

REQUIRED_FILES = {
    Path("AGENTS.md"),
    Path("ARCHITECTURE.md"),
    Path("docs/PLANS.md"),
    Path("docs/QUALITY_SCORE.md"),
    Path("docs/RELIABILITY.md"),
    Path("docs/SECURITY.md"),
    Path("docs/exec-plans/tech-debt-tracker.md"),
    Path("docs/references/index.md"),
}

REQUIRED_DIRS = {
    Path("docs/exec-plans/active"),
    Path("docs/exec-plans/completed"),
    Path("docs/references"),
}

REQUIRED_AGENTS_LINKS = {
    Path("ARCHITECTURE.md"),
    Path("docs/PLANS.md"),
    Path("docs/QUALITY_SCORE.md"),
    Path("docs/RELIABILITY.md"),
    Path("docs/SECURITY.md"),
    Path("docs/exec-plans/tech-debt-tracker.md"),
    Path("docs/references/index.md"),
}

OPTIONAL_AGENTS_LINKS = {
    Path("docs/design-docs/index.md"),
    Path("docs/product-specs/index.md"),
    Path("docs/DESIGN.md"),
    Path("docs/FRONTEND.md"),
    Path("docs/PRODUCT_SENSE.md"),
    Path("docs/generated/db-schema.md"),
}

INDEX_FILES = (
    Path("docs/references/index.md"),
    Path("docs/design-docs/index.md"),
    Path("docs/product-specs/index.md"),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate required topology, local links, index freshness, and AGENTS mapping.",
    )
    parser.add_argument("repo", help="Path to the target repository.")
    return parser.parse_args()


def is_external_link(target: str) -> bool:
    parsed = urlparse(target)
    return parsed.scheme not in ("", "file") and not target.startswith("#")


def strip_anchor(target: str) -> str:
    return target.split("#", 1)[0]


def find_local_links(markdown_path: Path, repo_root: Path) -> list[tuple[str, Path | None]]:
    text = markdown_path.read_text(encoding="utf-8")
    resolved = []
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip()
        if not target or target.startswith("#") or is_external_link(target):
            continue
        candidate = unquote(strip_anchor(target))
        if not candidate:
            continue
        resolved_path = (markdown_path.parent / candidate).resolve()
        try:
            resolved_path.relative_to(repo_root)
        except ValueError:
            resolved.append((target, None))
            continue
        resolved.append((target, resolved_path))
    return resolved


def relpath(path: Path, root: Path) -> Path:
    return Path(path.resolve().relative_to(root.resolve()))


def collect_markdown_files(repo_root: Path) -> list[Path]:
    files = []
    for candidate in repo_root.rglob("*.md"):
        if ".git" in candidate.parts:
            continue
        if candidate.is_file():
            files.append(candidate)
    return sorted(files)


def check_required_topology(repo_root: Path) -> list[str]:
    findings = []
    for file_path in sorted(REQUIRED_FILES):
        absolute = repo_root / file_path
        if not absolute.is_file():
            findings.append(f"Missing required file: {file_path}")
    for dir_path in sorted(REQUIRED_DIRS):
        absolute = repo_root / dir_path
        if not absolute.is_dir():
            findings.append(f"Missing required directory: {dir_path}")
    return findings


def check_broken_links(repo_root: Path, markdown_files: list[Path]) -> list[str]:
    findings = []
    for markdown_path in markdown_files:
        for raw_target, resolved_path in find_local_links(markdown_path, repo_root):
            if resolved_path is None:
                findings.append(
                    f"{relpath(markdown_path, repo_root)} links outside repo boundary: {raw_target}",
                )
                continue
            if not resolved_path.exists():
                findings.append(
                    f"{relpath(markdown_path, repo_root)} has broken link: {raw_target}",
                )
    return findings


def check_index_coverage(repo_root: Path) -> list[str]:
    findings = []
    for index_rel in INDEX_FILES:
        index_abs = repo_root / index_rel
        if not index_abs.is_file():
            continue

        sibling_docs = {
            child.name
            for child in index_abs.parent.glob("*.md")
            if child.is_file() and child.name != index_abs.name
        }

        linked_siblings = set()
        for _, resolved_path in find_local_links(index_abs, repo_root):
            if resolved_path is None or not resolved_path.exists() or not resolved_path.is_file():
                continue
            if resolved_path.parent == index_abs.parent and resolved_path.suffix == ".md":
                linked_siblings.add(resolved_path.name)

        missing_from_index = sorted(sibling_docs - linked_siblings)
        for doc_name in missing_from_index:
            findings.append(
                f"{index_rel} is missing a link to sibling document: {doc_name}",
            )
    return findings


def check_agents_mapping(repo_root: Path) -> list[str]:
    agents_path = repo_root / "AGENTS.md"
    if not agents_path.is_file():
        return []

    linked_paths = set()
    for _, resolved_path in find_local_links(agents_path, repo_root):
        if resolved_path is None or not resolved_path.exists():
            continue
        linked_paths.add(relpath(resolved_path, repo_root))

    findings = []
    for required in sorted(REQUIRED_AGENTS_LINKS):
        if required not in linked_paths:
            findings.append(f"AGENTS.md is missing required map entry: {required}")

    for optional in sorted(OPTIONAL_AGENTS_LINKS):
        if (repo_root / optional).exists() and optional not in linked_paths:
            findings.append(f"AGENTS.md is missing conditional map entry: {optional}")

    return findings


def main() -> int:
    args = parse_args()
    repo_root = Path(args.repo).expanduser().resolve()
    if not repo_root.exists():
        print(f"Repository does not exist: {repo_root}", file=sys.stderr)
        return 2
    if not repo_root.is_dir():
        print(f"Repository path is not a directory: {repo_root}", file=sys.stderr)
        return 2

    markdown_files = collect_markdown_files(repo_root)
    findings = []
    findings.extend(check_required_topology(repo_root))
    findings.extend(check_broken_links(repo_root, markdown_files))
    findings.extend(check_index_coverage(repo_root))
    findings.extend(check_agents_mapping(repo_root))

    if findings:
        print(f"FAIL: {len(findings)} issue(s) found in {repo_root}")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print(f"PASS: harness docs look consistent in {repo_root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
