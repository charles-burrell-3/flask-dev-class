#!/usr/bin/env python3
"""Git pre-commit hook runner for course Markdown repositories.

On each commit, for staged Markdown files (or all files with --all):
  1. Auto-completes mechanical TODOs:
     - `#TODO - convert ... to a table` followed by a Pandoc multiline table
     - `## Table of Contents ... TODO ...` heading markers
  2. Updates affected module TOCs, lesson/appendix navigation tables, and
     main course overview TOCs (`0-course-overview-sheet.md`).
  3. Reformats all Markdown tables in staged `.md` files.
  4. Re-stages any files modified by steps 1-3 (unless `--no-stage`).
  5. Blocks the commit if any open-ended `TODO` markers remain in staged files
     (ignoring lowercase TaskTrail task status `'todo'` / `` `todo` ``).

Usage:
    .venv/bin/python3 scripts/pre_commit.py [--all] [--no-stage]
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / ".agents/skills/format-module/scripts"))
import format_module as fm  # noqa: E402

TABLE_TODO_RE = re.compile(r"\s*#?\s*TODO\b[^\n]*convert[^\n]*table[^\n]*$", re.IGNORECASE)
TOC_TODO_RE = re.compile(r"^(##\s+Table of Contents)\s+#?\s*TODO\b.*$", re.IGNORECASE)
REMAINING_TODO_RE = re.compile(r"(?:#\s*TODO\b|\bTODO\b)")
PANDOC_RULE_RE = re.compile(r"^\s*-{5,}\s*$")
PANDOC_COL_RULE_RE = re.compile(r"^(\s*)(-{3,})(\s+)(-{3,})\s*$")


def convert_pandoc_multiline_table(lines: list[str], start_idx: int) -> tuple[list[str], int] | None:
    """Convert a 2-column Pandoc multiline dashed table starting at start_idx to GFM."""
    n = len(lines)
    i = start_idx
    while i < n and not lines[i].strip():
        i += 1
    if i >= n or not PANDOC_RULE_RE.match(lines[i]):
        return None
    if i + 2 >= n:
        return None

    header_line = lines[i + 1]
    col_rule = PANDOC_COL_RULE_RE.match(lines[i + 2])
    if not col_rule:
        return None

    col1_start = len(col_rule.group(1))
    col1_end = col1_start + len(col_rule.group(2))
    col2_start = col1_end + len(col_rule.group(3))

    h1 = header_line[col1_start:col2_start].strip()
    h2 = header_line[col2_start:].strip()

    rows: list[tuple[str, str]] = []
    cur1: list[str] = []
    cur2: list[str] = []
    j = i + 3
    found_end = False

    while j < n:
        line = lines[j]
        if PANDOC_RULE_RE.match(line):
            found_end = True
            j += 1
            break
        if not line.strip():
            if cur1 or cur2:
                rows.append((" ".join(cur1).strip(), " ".join(cur2).strip()))
                cur1, cur2 = [], []
        else:
            p1 = line[col1_start:col2_start].strip() if len(line) > col1_start else ""
            p2 = line[col2_start:].strip() if len(line) > col2_start else ""
            if p1:
                cur1.append(p1)
            if p2:
                cur2.append(p2)
        j += 1

    if not found_end:
        return None
    if cur1 or cur2:
        rows.append((" ".join(cur1).strip(), " ".join(cur2).strip()))

    raw_gfm = [
        f"| {h1} | {h2} |",
        "| --- | --- |",
        *[f"| {c1} | {c2} |" for c1, c2 in rows],
    ]
    return fm.format_table(raw_gfm, "pandoc-table"), j


def complete_mechanical_todos(text: str) -> str:
    """Resolve mechanical TODOs (Pandoc table conversions & TOC TODO markers)."""
    ends_nl = text.endswith("\n")
    lines = text.splitlines()
    out: list[str] = []
    i = 0

    while i < len(lines):
        line = lines[i]
        # 1. `## Table of Contents #TODO ...`
        tm = TOC_TODO_RE.match(line)
        if tm:
            out.append(tm.group(1))
            i += 1
            continue

        # 2. `... #TODO - convert the below to a table` followed by Pandoc table
        if TABLE_TODO_RE.search(line):
            converted = convert_pandoc_multiline_table(lines, i + 1)
            if converted is not None:
                gfm_lines, next_idx = converted
                cleaned_line = TABLE_TODO_RE.sub("", line).rstrip()
                if cleaned_line:
                    out.append(cleaned_line)
                    out.append("")
                out.extend(gfm_lines)
                i = next_idx
                continue

        out.append(line)
        i += 1

    return "\n".join(out) + ("\n" if ends_nl else "")


def get_staged_md_files(repo_root: Path) -> list[Path]:
    proc = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        check=True,
    )
    files: list[Path] = []
    for rel in proc.stdout.splitlines():
        if rel.endswith(".md"):
            p = (repo_root / rel).resolve()
            if p.is_file():
                files.append(p)
    return sorted(files)


def get_all_md_files(repo_root: Path) -> list[Path]:
    files: list[Path] = []
    for p in repo_root.rglob("*.md"):
        parts = set(p.relative_to(repo_root).parts)
        if parts & {".git", "venv", ".venv", "dist", "__pycache__"}:
            continue
        files.append(p.resolve())
    return sorted(files)


def find_remaining_todos(paths: list[Path], repo_root: Path) -> list[str]:
    hits: list[str] = []
    for p in paths:
        lines = p.read_text(encoding="utf-8").splitlines()
        in_fence = False
        fence_char = ""
        fence_len = 0
        for lineno, line in enumerate(lines, 1):
            m = fm.FENCE_RE.match(line)
            if m:
                tok = m.group(1)
                if not in_fence:
                    in_fence = True
                    fence_char = tok[0]
                    fence_len = len(tok)
                elif tok[0] == fence_char and len(tok) >= fence_len and line.strip() == tok:
                    in_fence = False
                    fence_char = ""
                    fence_len = 0
                continue
            if not in_fence and REMAINING_TODO_RE.search(line):
                rel = p.relative_to(repo_root).as_posix()
                hits.append(f"{rel}:{lineno}: {line.strip()}")
    return hits


def run_skill_script(script: Path, args: list[str], repo_root: Path) -> int:
    proc = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
    )
    if proc.stdout.strip():
        print(proc.stdout.strip())
    if proc.stderr.strip():
        print(proc.stderr.strip(), file=sys.stderr)
    return proc.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-commit formatter, mechanical TODO resolver, and TOC updater.")
    parser.add_argument("--all", action="store_true", help="Run across all Markdown files instead of only staged files")
    parser.add_argument("--no-stage", action="store_true", help="Do not run `git add` on modified files")
    args = parser.parse_args()

    md_files = get_all_md_files(REPO_ROOT) if args.all else get_staged_md_files(REPO_ROOT)
    if not md_files:
        return 0

    modified: set[Path] = set()

    # Step 1: Complete mechanical TODOs and reformat tables on targeted files
    for p in md_files:
        orig = p.read_text(encoding="utf-8")
        upd = complete_mechanical_todos(orig)
        upd = fm.reformat_tables_in_text(upd, p.name)
        if upd != orig:
            p.write_text(upd, encoding="utf-8")
            modified.add(p)

    # Step 2: Identify affected modules and courses to refresh TOCs & nav tables
    affected_modules: set[Path] = set()
    affected_appendix_courses: set[str] = set()

    for p in md_files:
        rel = p.relative_to(REPO_ROOT)
        parts = rel.parts
        # courses/<course>/modules/<mod>/<file>.md
        if len(parts) >= 5 and parts[0] == "courses" and parts[2] == "modules":
            mod_dir = (REPO_ROOT / parts[0] / parts[1] / parts[2] / parts[3]).resolve()
            if mod_dir.is_dir() and re.match(r"^\d+[_-]", mod_dir.name):
                affected_modules.add(mod_dir)
        # courses/<course>/appendices/<file>.md
        elif len(parts) >= 4 and parts[0] == "courses" and parts[2] == "appendices":
            affected_appendix_courses.add(parts[1])

    format_mod_script = REPO_ROOT / ".agents/skills/format-module/scripts/format_module.py"
    format_app_script = REPO_ROOT / ".agents/skills/format-appendices/scripts/format_appendices.py"

    skill_rc = 0
    for mod_dir in sorted(affected_modules):
        # Snapshot files in module + main overview before running
        course_overview = mod_dir.parent / "0-course-overview-sheet.md"
        tracked_before = {f: f.read_text(encoding="utf-8") for f in list(mod_dir.glob("*.md")) + ([course_overview] if course_overview.is_file() else [])}
        rc = run_skill_script(format_mod_script, [str(mod_dir)], REPO_ROOT)
        skill_rc |= rc
        for f, before in tracked_before.items():
            if f.is_file() and f.read_text(encoding="utf-8") != before:
                modified.add(f)

    for course in sorted(affected_appendix_courses):
        app_dir = REPO_ROOT / "courses" / course / "appendices"
        course_overview = REPO_ROOT / "courses" / course / "modules" / "0-course-overview-sheet.md"
        tracked_before = {f: f.read_text(encoding="utf-8") for f in list(app_dir.glob("*.md")) + ([course_overview] if course_overview.is_file() else [])}
        rc = run_skill_script(format_app_script, ["--course", course], REPO_ROOT)
        skill_rc |= rc
        for f, before in tracked_before.items():
            if f.is_file() and f.read_text(encoding="utf-8") != before:
                modified.add(f)

    # Step 3: Re-stage modified files so they are included in this commit
    if modified and not args.no_stage and not args.all:
        rel_paths = sorted(str(p.relative_to(REPO_ROOT)) for p in modified)
        subprocess.run(["git", "add", *rel_paths], cwd=str(REPO_ROOT), check=True)
        print(f"Pre-commit updated and re-staged {len(rel_paths)} file(s): {', '.join(rel_paths)}")

    # Step 4: Block commit if any open-ended TODO markers remain
    remaining_todos = find_remaining_todos(md_files, REPO_ROOT)
    if remaining_todos:
        print(
            "\nERROR: Unresolved TODO marker(s) found in staged Markdown files.\n"
            "Complete and remove them before committing (or bypass once with `git commit --no-verify`):",
            file=sys.stderr,
        )
        for hit in remaining_todos:
            print(f"  - {hit}", file=sys.stderr)
        return 1

    if skill_rc != 0:
        print(
            "\nERROR: Module/appendix checks reported issues above. Resolve them before committing.",
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
