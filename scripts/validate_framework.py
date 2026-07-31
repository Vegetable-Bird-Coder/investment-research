#!/usr/bin/env python3
"""Validate the portable investment-research repository structure."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / ".agents" / "skills"

CUSTOM_SKILLS = {
    "investment-research-core": [
        "agents/openai.yaml",
        "references/source-policy.md",
        "references/evidence-standard.md",
        "references/output-contract.md",
        "scripts/validate_evidence.py",
    ],
    "private-market-due-diligence": [
        "agents/openai.yaml",
        "references/workstreams.md",
        "references/data-room-and-interviews.md",
        "references/valuation-and-decision.md",
    ],
    "a-share-company-research": [
        "agents/openai.yaml",
        "references/source-and-normalization.md",
        "references/valuation-and-thesis.md",
    ],
}

UPSTREAM_SKILLS = {
    "dd-checklist": "eb0c1ea962d4c6cee07f4920e36b1aa7a025d320",
    "ic-memo": "eb0c1ea962d4c6cee07f4920e36b1aa7a025d320",
    "unit-economics": "eb0c1ea962d4c6cee07f4920e36b1aa7a025d320",
    "thesis-tracker": "eb0c1ea962d4c6cee07f4920e36b1aa7a025d320",
    "database-lookup": "ab2f84ab10597c59fac186ecda6d5edd5dcc8b92",
}

REQUIRED_PROJECT_FILES = [
    "AGENTS.md",
    "Agent.md",
    ".gitignore",
    "governance/skill-registry.yaml",
    "governance/THIRD_PARTY_NOTICES.md",
    "governance/skill-selection-2026-07-31.md",
    "templates/private-market-intake.md",
    "templates/evidence-ledger.jsonl.example",
    "templates/investment-memo.md",
    "templates/public-equity-thesis.md",
    "research/README.md",
    "tests/test_validate_evidence.py",
]


def error(message: str, errors: list[str]) -> None:
    errors.append(message)
    print(f"ERROR: {message}")


def read_text(path: Path, errors: list[str]) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        error(f"cannot read {path.relative_to(ROOT)}: {exc}", errors)
        return ""


def frontmatter(text: str) -> str | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    return text[4:end]


def yaml_scalar(block: str, key: str) -> str | None:
    match = re.search(
        rf"(?m)^\s*{re.escape(key)}:\s*(?:\"([^\"]*)\"|'([^']*)'|(.+?))\s*$",
        block,
    )
    if not match:
        return None
    return next(group for group in match.groups() if group is not None).strip()


def validate_skill(skill_dir: Path, errors: list[str]) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        error(f"missing {skill_md.relative_to(ROOT)}", errors)
        return

    text = read_text(skill_md, errors)
    header = frontmatter(text)
    if header is None:
        error(f"invalid frontmatter in {skill_md.relative_to(ROOT)}", errors)
        return

    name = yaml_scalar(header, "name")
    description = yaml_scalar(header, "description")
    if name != skill_dir.name:
        error(
            f"{skill_md.relative_to(ROOT)} name={name!r} does not match directory",
            errors,
        )
    if not description or len(description) < 40:
        error(f"{skill_md.relative_to(ROOT)} has an inadequate description", errors)


def validate_custom_skill(name: str, files: list[str], errors: list[str]) -> None:
    skill_dir = SKILLS_ROOT / name
    validate_skill(skill_dir, errors)

    for relative in files:
        if not (skill_dir / relative).is_file():
            error(f"missing .agents/skills/{name}/{relative}", errors)

    skill_text = read_text(skill_dir / "SKILL.md", errors)
    if "TODO" in skill_text:
        error(f".agents/skills/{name}/SKILL.md still contains TODO", errors)

    resource_paths = re.findall(
        r"`((?:\.\./)*references/[^`]+|(?:\.\./)+templates/[^`]+)`",
        skill_text,
    )
    for relative in resource_paths:
        target = (skill_dir / relative).resolve()
        try:
            target.relative_to(ROOT)
        except ValueError:
            error(f".agents/skills/{name}/SKILL.md path escapes repository: {relative}", errors)
            continue
        if not target.is_file():
            error(
                f".agents/skills/{name}/SKILL.md has broken resource path: {relative}",
                errors,
            )

    ui_path = skill_dir / "agents" / "openai.yaml"
    ui_text = read_text(ui_path, errors)
    if f"${name}" not in ui_text:
        error(f"{ui_path.relative_to(ROOT)} default_prompt must mention ${name}", errors)

    short_description = yaml_scalar(ui_text, "short_description")
    if not short_description or not 25 <= len(short_description) <= 64:
        error(
            f"{ui_path.relative_to(ROOT)} short_description must be 25-64 characters",
            errors,
        )


def main() -> int:
    errors: list[str] = []

    for relative in REQUIRED_PROJECT_FILES:
        if not (ROOT / relative).is_file():
            error(f"missing {relative}", errors)

    if not SKILLS_ROOT.is_dir():
        error("missing .agents/skills", errors)
    else:
        for skill_dir in sorted(SKILLS_ROOT.iterdir()):
            if skill_dir.is_dir():
                validate_skill(skill_dir, errors)

    for name, files in CUSTOM_SKILLS.items():
        validate_custom_skill(name, files, errors)

    registry = read_text(ROOT / "governance" / "skill-registry.yaml", errors)
    for name, commit in UPSTREAM_SKILLS.items():
        if not (SKILLS_ROOT / name / "SKILL.md").is_file():
            error(f"missing upstream skill {name}", errors)
        if f"name: {name}" not in registry:
            error(f"registry missing skill {name}", errors)
        if commit not in registry:
            error(f"registry missing pinned commit for {name}", errors)

    if (SKILLS_ROOT / "china-stock-analysis").exists():
        error("legacy china-stock-analysis must not be installed in the project", errors)

    if errors:
        print(f"FAILED: {len(errors)} framework error(s)")
        return 1

    skill_count = sum(
        1 for path in SKILLS_ROOT.iterdir() if (path / "SKILL.md").is_file()
    )
    print(f"OK: framework structure valid; {skill_count} project skills discovered")
    return 0


if __name__ == "__main__":
    sys.exit(main())
