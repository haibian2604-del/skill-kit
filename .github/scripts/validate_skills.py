#!/usr/bin/env python3
"""Validate every skill under skills/*/SKILL.md.

Standard library only (no PyYAML), so it runs on a stock GitHub runner.

Checks per skill:
  * SKILL.md exists and starts with a closed `---` frontmatter block
  * `name` is present, matches ^[a-z0-9-]+$, and equals the directory name
  * `description` is present, non-empty, <= 1024 chars (warning above 500)
  * the body is non-empty and contains a level-1 (`# `) heading
  * every relative Markdown link/image target exists on disk

Errors are printed to stderr as `<path>: error: <message>` and make the
script exit 1. Warnings are printed the same way but never fail the run.

Exit codes:
  0  no errors (or no skills to validate)
  1  at least one validation error
  2  unexpected I/O failure
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = REPO_ROOT / "skills"

NAME_RE = re.compile(r"^[a-z0-9-]+$")
HEADING_RE = re.compile(r"^#\s+\S", re.MULTILINE)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]*>|[^\s)]+)")
REF_DEF_RE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)", re.MULTILINE)
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")

MAX_DESCRIPTION_CHARS = 1024
WARN_DESCRIPTION_CHARS = 500
WARN_FRONTMATTER_CHARS = 1024


class Report:
    def __init__(self) -> None:
        self.errors = 0
        self.warnings = 0

    def error(self, path: Path, message: str) -> None:
        self.errors += 1
        print(f"{display(path)}: error: {message}", file=sys.stderr)

    def warning(self, path: Path, message: str) -> None:
        self.warnings += 1
        print(f"{display(path)}: warning: {message}", file=sys.stderr)


def display(path: Path) -> str:
    try:
        return path.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return str(path)


def split_frontmatter(text: str) -> tuple[list[str] | None, str, str | None]:
    """Return (frontmatter lines, body, problem).

    problem is None when the frontmatter is well formed.
    """
    if text.startswith("\ufeff"):
        text = text[1:]

    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, "file does not start with a `---` frontmatter block"

    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            body = "\n".join(lines[index + 1 :])
            return lines[1:index], body, None

    return None, text, "frontmatter is not closed with a `---` line"


def parse_frontmatter(lines: list[str]) -> tuple[dict[str, str], list[str]]:
    """Parse the small YAML subset used by SKILL.md frontmatter.

    Supports `key: value`, quoted values, folded/literal block scalars
    (`key: >` / `key: |`) and indented plain continuation lines.
    """
    fields: dict[str, str] = {}
    problems: list[str] = []
    current: str | None = None
    block_indent: int | None = None

    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue

        key_match = re.match(r"^([A-Za-z0-9_-]+):(?:[ \t]+(.*))?$", raw)
        if key_match and not raw.startswith((" ", "\t")):
            key, value = key_match.group(1), (key_match.group(2) or "").strip()
            current = key
            if value in (">", "|", ">-", "|-"):
                fields[key] = ""
                block_indent = None
            else:
                fields[key] = unquote_scalar(value)
                block_indent = None
            continue

        if current is not None:
            # Continuation of the previous value (block or plain multiline).
            stripped = raw.strip()
            if fields[current]:
                fields[current] = f"{fields[current]} {unquote_scalar(stripped)}"
            else:
                fields[current] = unquote_scalar(stripped)
            continue

        problems.append(f"malformed frontmatter line: {raw.strip()!r}")

    return fields, problems


def unquote_scalar(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def check_name(fields: dict[str, str], skill_dir: Path, report: Report, path: Path) -> None:
    name = fields.get("name", "").strip()
    if not name:
        report.error(path, "frontmatter is missing a non-empty `name`")
        return
    if not NAME_RE.fullmatch(name):
        report.error(
            path,
            f"`name` {name!r} must contain only lowercase letters, digits and hyphens",
        )
    if name != skill_dir.name:
        report.error(
            path,
            f"`name` {name!r} does not match directory name {skill_dir.name!r}",
        )


def check_description(fields: dict[str, str], report: Report, path: Path) -> None:
    description = fields.get("description", "").strip()
    if not description:
        report.error(path, "frontmatter is missing a non-empty `description`")
        return
    length = len(description)
    if length > MAX_DESCRIPTION_CHARS:
        report.error(
            path,
            f"`description` is {length} characters; the limit is "
            f"{MAX_DESCRIPTION_CHARS}",
        )
    elif length > WARN_DESCRIPTION_CHARS:
        report.warning(
            path,
            f"`description` is {length} characters; consider keeping it under "
            f"{WARN_DESCRIPTION_CHARS}",
        )


def check_body(body: str, report: Report, path: Path) -> None:
    if not body.strip():
        report.error(path, "body is empty")
        return
    if not HEADING_RE.search(body):
        report.error(path, "body has no level-1 (`# `) heading")


def markdown_targets(body: str) -> list[str]:
    targets = [match.group(1) for match in LINK_RE.finditer(body)]
    targets += [match.group(1) for match in REF_DEF_RE.finditer(body)]
    return targets


def check_links(body: str, skill_dir: Path, report: Report, path: Path) -> None:
    seen: set[str] = set()
    for raw_target in markdown_targets(body):
        target = raw_target.strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1].strip()
        if not target or target in seen:
            continue
        seen.add(target)

        if target.startswith("#") or target.startswith("/") or target.startswith("//"):
            continue
        if SCHEME_RE.match(target):
            continue

        # Drop title (e.g. `path "title"`) and anchor/query.
        target = target.split()[0]
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue

        resolved = (skill_dir / unquote(target)).resolve()
        if not resolved.exists():
            report.error(path, f"relative link target does not exist: {target}")


def validate_skill(skill_dir: Path, report: Report) -> None:
    path = skill_dir / "SKILL.md"
    if not path.is_file():
        report.error(path, "missing SKILL.md")
        return

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        report.error(path, f"not valid UTF-8: {exc}")
        return
    except OSError as exc:
        report.error(path, f"cannot read file: {exc}")
        return

    frontmatter_lines, body, problem = split_frontmatter(text)
    if problem:
        report.error(path, problem)
        # Without frontmatter there are no fields to check; still audit the body.
        check_body(body, report, path)
        check_links(body, skill_dir, report, path)
        return

    assert frontmatter_lines is not None
    fields, problems = parse_frontmatter(frontmatter_lines)
    for message in problems:
        report.error(path, message)

    frontmatter_length = sum(len(line) + 1 for line in frontmatter_lines)
    if frontmatter_length > WARN_FRONTMATTER_CHARS:
        report.warning(
            path,
            f"frontmatter is {frontmatter_length} characters; consider keeping "
            f"it under {WARN_FRONTMATTER_CHARS}",
        )

    check_name(fields, skill_dir, report, path)
    check_description(fields, report, path)
    check_body(body, report, path)
    check_links(body, skill_dir, report, path)


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("skills/ directory not found; nothing to validate.")
        return 0

    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    if not skill_dirs:
        print("skills/ is empty; nothing to validate.")
        return 0

    report = Report()
    for skill_dir in skill_dirs:
        validate_skill(skill_dir, report)

    checked = len(skill_dirs)
    if report.errors:
        print(
            f"Validated {checked} skill(s): {report.errors} error(s), "
            f"{report.warnings} warning(s).",
            file=sys.stderr,
        )
        return 1

    print(
        f"Validated {checked} skill(s): all checks passed "
        f"({report.warnings} warning(s))."
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # pragma: no cover - defensive
        print(f"validate_skills.py: unexpected failure: {exc}", file=sys.stderr)
        sys.exit(2)
