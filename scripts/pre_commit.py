#!/usr/bin/env python3
"""Git pre-commit hook runner for course Markdown repositories.

On each commit, for staged Markdown files (or all files with --all):
  1. Auto-completes mechanical TODOs:
     - `#TODO - convert ... to a table` followed by a Pandoc multiline table
     - `## Table of Contents ... TODO ...` heading markers
  2. Normalizes headings in affected modules to:
     - `# Module {number}: {Module title}` (2-digit zero-padded)
     - `## Lesson {number}: {Lesson title}` (2-digit zero-padded)
  3. Renames lesson files in affected modules to `{xx}-{lesson-title-in-kebab-case}.md`
     (keeping `{xx}-review.md` for review lessons) and updates all cross-file links.
  4. Applies expected module/appendix formatting: updates affected module TOCs,
     lesson/appendix navigation tables, `Written review` templates, Markdown table
     alignment, and main course overview TOCs (`0-course-overview-sheet.md`).
  5. Re-stages any files modified or renamed by steps 1-4 (unless `--no-stage`).
  6. Blocks the commit if any open-ended `TODO` markers remain in staged files
     (ignoring lowercase TaskTrail task status `'todo'` / `` `todo` ``) or if
     module/appendix verification checks fail.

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


def slugify_lesson_title(title: str) -> str:
    s = title.lower()
    s = s.replace("`", "")
    s = re.sub(r"['\u2018\u2019]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def extract_module_title(ov_path: Path) -> str:
    for line in ov_path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("# "):
            t = s[2:].strip()
            t = re.sub(r"^Module\s+\d+\s*:\s*", "", t, flags=re.IGNORECASE)
            t = re.sub(r"\s*(?:---|—)\s*Overview$", "", t, flags=re.IGNORECASE)
            return t.strip()
    raise ValueError(f"No H1 heading found in {ov_path}")


def extract_lesson_title(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    # First pass: look for an explicit `Lesson ...:` or `Lesson ... —` heading
    for line in lines:
        s = line.strip()
        if s.startswith("|"):
            continue
        m = re.match(r"^#{1,2}\s+Lesson\s+\d+(?:\.\d+)?\s*(?::|---|—|–|-)\s*(.+?)\s*$", s)
        if m:
            title = re.sub(r"^Lesson\s+\d+(?:\.\d+)?\s*(?::|---|—|–|-)\s*", "", m.group(1).strip())
            return re.sub(r"\s*---\s*", " — ", title)
    if path.name.endswith("-review.md"):
        return "Review"
    for line in lines:
        s = line.strip()
        if s.startswith("|"):
            continue
        hm = re.match(r"^#{1,2}\s+(.+?)\s*$", s)
        if hm:
            return re.sub(r"\s*---\s*", " — ", hm.group(1).strip())
    raise ValueError(f"No lesson heading found in {path}")


def normalize_overview_heading(ov_path: Path, mnum: str, mtitle: str) -> bool:
    orig = ov_path.read_text(encoding="utf-8")
    ends_nl = orig.endswith("\n")
    lines = orig.splitlines()
    new_h1 = f"# Module {mnum}: {mtitle}"
    for i, line in enumerate(lines):
        if line.strip().startswith("# "):
            if line.strip() == new_h1:
                return False
            lines[i] = new_h1
            ov_path.write_text("\n".join(lines) + ("\n" if ends_nl else ""), encoding="utf-8")
            return True
    return False


def normalize_lesson_headings(lp: Path, mnum: str, mtitle: str, lnum: str, ltitle: str) -> bool:
    orig = lp.read_text(encoding="utf-8")
    ends_nl = orig.endswith("\n")
    lines = orig.splitlines()

    idx = 0
    while idx < len(lines) and lines[idx].strip() == "":
        idx += 1
    if idx + 1 < len(lines) and fm.is_nav_table(lines[idx : idx + 2]):
        idx += 2
        while idx < len(lines) and lines[idx].strip() == "":
            idx += 1

    new_h1 = f"# Module {mnum}: {mtitle}"
    new_h2 = f"## Lesson {lnum}: {ltitle}"

    replace_end = idx
    if idx < len(lines) and re.match(r"^#\s+Module\s+\d+\s*:", lines[idx].strip()):
        replace_end = idx + 1
        k = replace_end
        while k < len(lines) and lines[k].strip() == "":
            k += 1
        if k < len(lines) and re.match(r"^#{1,2}\s+Lesson\s+\d+(?:\.\d+)?\s*:", lines[k].strip()):
            replace_end = k + 1
    elif idx < len(lines) and re.match(r"^#{1,2}\s+", lines[idx].strip()):
        replace_end = idx + 1
    else:
        return False

    new_lines = lines[:idx] + [new_h1, new_h2] + lines[replace_end:]
    updated = "\n".join(new_lines) + ("\n" if ends_nl else "")
    if updated != orig:
        lp.write_text(updated, encoding="utf-8")
        return True
    return False


def normalize_and_rename_modules(
    affected_modules: set[Path],
    repo_root: Path,
) -> tuple[set[Path], set[Path], dict[Path, Path]]:
    """Normalize headings and rename lesson files in affected modules.

    Returns (modified_paths, removed_paths, rename_map_old_to_new).
    """
    modified: set[Path] = set()
    removed: set[Path] = set()
    rename_map: dict[Path, Path] = {}
    renames_by_mod: dict[tuple[str, str], list[tuple[str, str]]] = {}

    for mod_dir in sorted(affected_modules):
        m_match = re.match(r"^(\d+)[_-]", mod_dir.name)
        if not m_match:
            continue
        mnum = f"{int(m_match.group(1)):02d}"
        try:
            ov = fm.find_overview(mod_dir)
        except FileNotFoundError:
            continue

        mtitle = extract_module_title(ov)
        if normalize_overview_heading(ov, mnum, mtitle):
            modified.add(ov)

        lessons = sorted(
            (p for p in mod_dir.glob("[0-9][0-9]-*.md") if not p.name.startswith("00-")),
            key=fm.lesson_sort_key,
        )
        mod_renames: list[tuple[str, str]] = []
        pending_renames: list[tuple[Path, Path]] = []

        for idx, lp in enumerate(lessons, 1):
            lnum = f"{idx:02d}"
            ltitle = extract_lesson_title(lp)
            if normalize_lesson_headings(lp, mnum, mtitle, lnum, ltitle):
                modified.add(lp)
            new_name = f"{lnum}-review.md" if lp.name.endswith("-review.md") else f"{lnum}-{slugify_lesson_title(ltitle)}.md"
            if new_name != lp.name:
                new_p = mod_dir / new_name
                mod_renames.append((lp.name, new_name))
                pending_renames.append((lp, new_p))

        # Two-phase rename within this module to prevent collisions
        tmp_pairs: list[tuple[Path, Path, Path]] = []
        for old_p, new_p in pending_renames:
            tmp_p = old_p.with_name(f".__tmp_rename__{old_p.name}")
            old_p.rename(tmp_p)
            tmp_pairs.append((old_p, tmp_p, new_p))
        for old_p, tmp_p, new_p in tmp_pairs:
            tmp_p.rename(new_p)
            rename_map[old_p] = new_p
            removed.add(old_p)
            modified.discard(old_p)
            modified.add(new_p)

        if mod_renames:
            course_name = mod_dir.parent.parent.name
            renames_by_mod[(course_name, mod_dir.name)] = mod_renames

    # Update cross-file links across all Markdown files in the repo for any renames
    if renames_by_mod:
        for md_path in get_all_md_files(repo_root):
            orig = md_path.read_text(encoding="utf-8")
            text = orig
            try:
                rel = md_path.relative_to(repo_root / "courses")
                parts = rel.parts
            except ValueError:
                parts = ()

            if len(parts) >= 4 and parts[1] == "modules":
                key = (parts[0], parts[2])
                if key in renames_by_mod:
                    for old_n, new_n in renames_by_mod[key]:
                        text = re.sub(
                            r"(\]\()" + re.escape(old_n) + r"(#|\))",
                            lambda m, nn=new_n: m.group(1) + nn + m.group(2),
                            text,
                        )

            for (course_name, mod_dir_name), pairs in renames_by_mod.items():
                for old_n, new_n in pairs:
                    if len(parts) >= 1 and parts[0] == course_name:
                        pat = re.escape(f"{mod_dir_name}/{old_n}")
                        text = re.sub(
                            pat + r"(?=[#)\s`\"'])",
                            f"{mod_dir_name}/{new_n}",
                            text,
                        )
                    else:
                        pat = re.escape(f"{course_name}/modules/{mod_dir_name}/{old_n}")
                        text = re.sub(
                            pat + r"(?=[#)\s`\"'])",
                            f"{course_name}/modules/{mod_dir_name}/{new_n}",
                            text,
                        )

            if text != orig:
                md_path.write_text(text, encoding="utf-8")
                modified.add(md_path)

    return modified, removed, rename_map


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
    removed: set[Path] = set()

    # Step 1: Complete mechanical TODOs and reformat tables on targeted files
    for p in md_files:
        orig = p.read_text(encoding="utf-8")
        upd = complete_mechanical_todos(orig)
        upd = fm.reformat_tables_in_text(upd, p.name)
        if upd != orig:
            p.write_text(upd, encoding="utf-8")
            modified.add(p)

    # Step 2: Identify affected modules and courses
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

    # Step 3: Normalize module/lesson headings, rename lesson files to kebab-case, and update links
    if affected_modules:
        norm_mod, norm_rem, rename_map = normalize_and_rename_modules(affected_modules, REPO_ROOT)
        modified |= norm_mod
        removed |= norm_rem
        if rename_map:
            md_files = [rename_map.get(p, p) for p in md_files]
            for old_p, new_p in rename_map.items():
                print(
                    f"Pre-commit renamed: {old_p.relative_to(REPO_ROOT).as_posix()} -> "
                    f"{new_p.relative_to(REPO_ROOT).as_posix()}"
                )

    # Step 4: Apply expected module/appendix formatting (TOCs, nav tables, table alignment)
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

    # Step 5: Re-stage modified and renamed files so they are included in this commit
    if (modified or removed) and not args.no_stage and not args.all:
        if removed:
            rem_paths = sorted(str(p.relative_to(REPO_ROOT)) for p in removed)
            subprocess.run(["git", "rm", "--cached", "--ignore-unmatch", *rem_paths], cwd=str(REPO_ROOT), check=True)
        if modified:
            rel_paths = sorted(str(p.relative_to(REPO_ROOT)) for p in modified if p.is_file())
            if rel_paths:
                subprocess.run(["git", "add", *rel_paths], cwd=str(REPO_ROOT), check=True)
                print(f"Pre-commit updated and re-staged {len(rel_paths)} file(s): {', '.join(rel_paths)}")

    # Step 6: Block commit if any open-ended TODO markers remain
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
