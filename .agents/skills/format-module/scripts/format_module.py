#!/usr/bin/env python3
"""Format a course module's overview TOC, lesson navigation tables, Markdown tables,
and refresh the main course overview TOC.

Usage:
    .venv/bin/python3 .agents/skills/format-module/scripts/format_module.py <module_dir> [--check]

Examples:
    .venv/bin/python3 .agents/skills/format-module/scripts/format_module.py courses/modern-web-dev/modules/10-docker
    .venv/bin/python3 .agents/skills/format-module/scripts/format_module.py 10-docker --check
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

MAIN_OVERVIEW_REL = "../0-course-overview-sheet.md"
SEP_CELL_RE = re.compile(r":?-{1,}:?")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
LESSON_HEADING_RE = re.compile(r"^#{1,2}\s+Lesson\s+(\d+(?:\.\d+)?)\s*:\s*(.+?)\s*$")
MODULE_REVIEW_HEADING_RE = re.compile(r"^#{1,2}\s+Module\s+(\d+)\s*:\s*(.+?)\s*$")
MD_LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")
ANY_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
GIT_TAG_CREATE_RE = re.compile(r"^\s*git\s+tag\s+(?!-d\b)(?:-a\s+)?([A-Za-z0-9][A-Za-z0-9._-]*)\b")
GIT_ANNOTATED_TAG_RE = re.compile(r"^\s*git\s+tag\s+-a\s+([A-Za-z0-9][A-Za-z0-9._-]*)\s+-m\s+[\"'].+[\"']")


def is_sep_row(line: str) -> bool:
    s = line.strip()
    if not s.startswith("|") or not s.endswith("|"):
        return False
    parts = [p.strip() for p in s[1:-1].split("|")]
    return len(parts) > 0 and all(SEP_CELL_RE.fullmatch(p) for p in parts)


def split_cells(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def pipe_positions(line: str) -> list[int]:
    return [m.start() for m in re.finditer(r"(?<!\\)\|", line)]


def is_nav_table(lines: list[str]) -> bool:
    if len(lines) != 2:
        return False
    return (
        lines[0].strip().startswith("|")
        and is_sep_row(lines[1])
        and "Module Overview" in lines[0]
        and "Course Overview" in lines[0]
    )


def format_table(raw_lines: list[str], context: str) -> list[str]:
    header = split_cells(raw_lines[0])
    sep = split_cells(raw_lines[1])
    ncols = len(sep)
    if len(header) != ncols:
        raise ValueError(f"{context}: header has {len(header)} cols, separator has {ncols}: {raw_lines[0]}")

    body_rows: list[list[str]] = []
    for line in raw_lines[2:]:
        cells = split_cells(line)
        if len(cells) != ncols:
            raise ValueError(f"{context}: row has {len(cells)} cols, expected {ncols}: {line}")
        body_rows.append(cells)

    aligns: list[str] = []
    for s in sep:
        left = s.startswith(":")
        right = s.endswith(":")
        if left and right:
            aligns.append("center")
        elif left:
            aligns.append("left")
        elif right:
            aligns.append("right")
        else:
            aligns.append("none")

    all_rows = [header] + body_rows
    widths = [max(max(len(r[c]) for r in all_rows), 1) for c in range(ncols)]

    def fmt_row(row: list[str]) -> str:
        out = []
        for c, cell in enumerate(row):
            w = widths[c]
            a = aligns[c]
            if a == "center":
                out.append(" " + cell.center(w) + " ")
            elif a == "right":
                out.append(" " + cell.rjust(w) + " ")
            else:
                out.append(" " + cell.ljust(w) + " ")
        return "|" + "|".join(out) + "|"

    sep_out = []
    for c in range(ncols):
        s_len = widths[c] + 2
        a = aligns[c]
        if a == "center":
            sep_out.append(":" + "-" * (s_len - 2) + ":")
        elif a == "left":
            sep_out.append(":" + "-" * (s_len - 1))
        elif a == "right":
            sep_out.append("-" * (s_len - 1) + ":")
        else:
            sep_out.append("-" * s_len)

    result = [fmt_row(header), "|" + "|".join(sep_out) + "|"]
    for row in body_rows:
        result.append(fmt_row(row))
    return result


def reformat_tables_in_text(text: str, context: str) -> str:
    ends_nl = text.endswith("\n")
    lines = text.splitlines()
    out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    i = 0

    while i < len(lines):
        line = lines[i]
        m = FENCE_RE.match(line)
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
            out.append(line)
            i += 1
            continue

        if not in_fence and i + 1 < len(lines) and line.strip().startswith("|") and is_sep_row(lines[i + 1]):
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                j += 1
            out.extend(format_table(lines[i:j], context))
            i = j
        else:
            out.append(line)
            i += 1

    return "\n".join(out) + ("\n" if ends_nl else "")


def resolve_module_dir(arg: str) -> Path:
    p = Path(arg)
    if p.is_dir():
        return p.resolve()
    course_matches = sorted(m for m in Path("courses").glob(f"*/modules/{arg}") if m.is_dir())
    if len(course_matches) == 1:
        return course_matches[0].resolve()
    if len(course_matches) > 1:
        opts = ", ".join(m.as_posix() for m in course_matches)
        raise ValueError(f"Ambiguous module name '{arg}'; specify full path: {opts}")
    alt = Path("modules") / arg
    if alt.is_dir():
        return alt.resolve()
    raise FileNotFoundError(f"Module directory not found: {arg}")


def find_overview(mod_dir: Path) -> Path:
    for name in ("00-overview.md", "00-setup.md"):
        candidate = mod_dir / name
        if candidate.is_file():
            return candidate
    matches = sorted(mod_dir.glob("00-*.md"))
    if matches:
        return matches[0]
    raise FileNotFoundError(f"No 00-*.md overview file found in {mod_dir}")


def lesson_sort_key(path: Path) -> tuple[int, str]:
    m = re.match(r"^(\d+)-", path.name)
    return (int(m.group(1)) if m else 9999, path.name)


def parse_lesson_meta(path: Path) -> tuple[str, str]:
    file_m = re.match(r"^(\d+)-", path.name)
    file_num = f"{int(file_m.group(1)):02d}" if file_m else "00"

    lines = path.read_text(encoding="utf-8").splitlines()
    for line in lines:
        s = line.strip()
        m = LESSON_HEADING_RE.match(s)
        if m:
            raw_num, title = m.group(1), m.group(2)
            lesson_int = int(raw_num.split(".")[-1])
            return f"{lesson_int:02d}", title
    for line in lines:
        s = line.strip()
        rm = MODULE_REVIEW_HEADING_RE.match(s)
        if rm:
            return file_num, rm.group(2)
        hm = re.match(r"^#{1,2}\s+(.+?)\s*$", s)
        if hm:
            return file_num, hm.group(1)
    raise ValueError(f"Could not find lesson heading in {path}")


def lesson_num_key(num: str) -> tuple[int, int]:
    parts = num.split(".")
    return (int(parts[0]), int(parts[1]))


def update_overview_toc(
    overview_text: str,
    lessons: list[tuple[Path, str, str]],
) -> tuple[str, list[str]]:
    """Generate or update the `## The lessons` TOC table in an overview file.

    Returns (updated_text, newly_added_lesson_nums).
    """
    by_num = {num: (path.name, title) for path, num, title in lessons}
    ends_nl = overview_text.endswith("\n")
    lines = overview_text.splitlines()
    added_nums: list[str] = []

    # Locate existing `## The lessons` section
    sec_idx = None
    for idx, line in enumerate(lines):
        if line.strip().lower() == "## the lessons":
            sec_idx = idx
            break

    if sec_idx is not None:
        # Find the first table inside this section (before the next `## ` heading)
        tbl_start = None
        tbl_end = None
        k = sec_idx + 1
        while k < len(lines) and not lines[k].startswith("## "):
            if k + 1 < len(lines) and lines[k].strip().startswith("|") and is_sep_row(lines[k + 1]):
                tbl_start = k
                tbl_end = k + 2
                while tbl_end < len(lines) and lines[tbl_end].strip().startswith("|"):
                    tbl_end += 1
                break
            k += 1

        if tbl_start is not None and tbl_end is not None:
            header_cells = split_cells(lines[tbl_start])
            sep_cells = split_cells(lines[tbl_start + 1])
            existing_rows: list[list[str]] = []
            seen_nums: set[str] = set()

            for row_line in lines[tbl_start + 2 : tbl_end]:
                cells = split_cells(row_line)
                if len(cells) >= 2:
                    raw_num = cells[0].strip()
                    if re.fullmatch(r"\d+\.\d+", raw_num):
                        num = f"{int(raw_num.split('.')[1]):02d}"
                        cells[0] = num
                    elif re.fullmatch(r"\d+", raw_num):
                        num = f"{int(raw_num):02d}"
                        cells[0] = num
                    else:
                        num = raw_num
                    seen_nums.add(num)
                    topic_raw = cells[1].strip()
                    m = MD_LINK_RE.match(topic_raw)
                    topic_label = m.group(1) if m else topic_raw
                    if num in by_num:
                        fname, _ = by_num[num]
                        cells[1] = f"[{topic_label}]({fname})"
                existing_rows.append(cells)

            for path, num, title in lessons:
                if num not in seen_nums:
                    new_row = [num, f"[{title}]({path.name})"]
                    if len(header_cells) >= 3:
                        new_row.append("Nothing")
                    while len(new_row) < len(header_cells):
                        new_row.append("")
                    existing_rows.append(new_row)
                    added_nums.append(num)

            existing_rows.sort(
                key=lambda r: (
                    (0, int(r[0]))
                    if re.fullmatch(r"\d+", r[0])
                    else lesson_num_key(r[0])
                    if re.fullmatch(r"\d+\.\d+", r[0])
                    else (9999, 9999)
                )
            )
            rebuilt = [
                "| " + " | ".join(header_cells) + " |",
                "| " + " | ".join(sep_cells) + " |",
            ] + ["| " + " | ".join(r) + " |" for r in existing_rows]

            new_lines = lines[:tbl_start] + rebuilt + lines[tbl_end:]
            return "\n".join(new_lines) + ("\n" if ends_nl else ""), added_nums

    # Otherwise create a new `## The lessons` section
    section_lines = [
        "## The lessons",
        "",
        "| Lesson | Topic | You'll install |",
        "|--------|-------|----------------|",
    ]
    for path, num, title in lessons:
        section_lines.append(f"| {num} | [{title}]({path.name}) | Nothing |")
        added_nums.append(num)

    # Insert before `## Before you start` if present, else append at end
    insert_idx = None
    for idx, line in enumerate(lines):
        if line.strip().lower() == "## before you start":
            insert_idx = idx
            break

    if insert_idx is not None:
        # Ensure blank line before and after section
        prefix = lines[:insert_idx]
        while prefix and prefix[-1] == "":
            prefix.pop()
        new_lines = prefix + [""] + section_lines + [""] + lines[insert_idx:]
    else:
        prefix = lines[:]
        while prefix and prefix[-1] == "":
            prefix.pop()
        new_lines = prefix + [""] + section_lines

    return "\n".join(new_lines) + ("\n" if ends_nl else ""), added_nums


def build_nav_table(
    overview_name: str,
    prev_lesson: tuple[Path, str, str] | None,
    next_lesson: tuple[Path, str, str] | None,
) -> list[str]:
    cells: list[str] = []
    if prev_lesson is not None:
        cells.append(f"[← Previous: Lesson {prev_lesson[1]}]({prev_lesson[0].name})")
    cells.append(f"[Module Overview]({overview_name})")
    cells.append(f"[Course Overview]({MAIN_OVERVIEW_REL})")
    if next_lesson is not None:
        cells.append(f"[Next: Lesson {next_lesson[1]} →]({next_lesson[0].name})")

    if len(cells) == 4:
        align = [":---", ":---:", ":---:", "---:"]
    elif len(cells) == 3:
        align = [":---", ":---:", "---:"]
    else:
        align = [":---", "---:"]
    raw = [
        "| " + " | ".join(cells) + " |",
        "| " + " | ".join(align) + " |",
    ]
    return format_table(raw, "nav")


def update_lesson_nav(text: str, nav_lines: list[str]) -> str:
    lines = text.splitlines()

    # Strip existing top nav table if present
    start = 0
    while start < len(lines) and lines[start].strip() == "":
        start += 1
    if start + 1 < len(lines) and is_nav_table(lines[start : start + 2]):
        start += 2
        while start < len(lines) and lines[start].strip() == "":
            start += 1

    # Strip existing bottom nav table if present
    end = len(lines)
    while end > start and lines[end - 1].strip() == "":
        end -= 1
    if end - 2 >= start and is_nav_table(lines[end - 2 : end]):
        end -= 2
        while end > start and lines[end - 1].strip() == "":
            end -= 1

    body = lines[start:end]
    result = nav_lines + [""] + body + [""] + nav_lines
    return "\n".join(result) + "\n"


def extract_check_yourself_questions(path: Path) -> list[str]:
    """Extract bullet questions from the `Check yourself` section of a lesson file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    in_sec = False
    items: list[str] = []
    cur: str | None = None

    for line in lines:
        fm = FENCE_RE.match(line)
        if fm:
            tok = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
            elif tok[0] == fence_char and len(tok) >= fence_len and line.strip() == tok:
                in_fence = False
                fence_char = ""
                fence_len = 0
            continue
        if in_fence:
            continue

        hm = re.match(r"^(#{1,4})\s+(.+?)\s*$", line)
        if hm:
            if in_sec:
                if cur is not None:
                    items.append(cur)
                    cur = None
                in_sec = False
            if hm.group(2).lower().startswith("check yourself"):
                in_sec = True
            continue

        if in_sec:
            if line.strip().startswith("|") and "Course Overview" in line:
                if cur is not None:
                    items.append(cur)
                    cur = None
                in_sec = False
                continue
            bm = re.match(r"^\s*[-*]\s+(.+)$", line)
            if bm:
                if cur is not None:
                    items.append(cur)
                cur = bm.group(1).strip()
            elif cur is not None and line.strip() and re.match(r"^\s+", line):
                cur += " " + line.strip()
            elif not line.strip() and cur is not None:
                items.append(cur)
                cur = None

    if cur is not None:
        items.append(cur)
    return items


def build_written_review_section(
    mod_dir: Path,
    review_text: str,
    lessons: list[tuple[Path, str, str]],
) -> list[str] | None:
    """Build the `Written review` section containing all `Check yourself` questions."""
    m = re.match(r"^(\d+)[_-]", mod_dir.name)
    if not m:
        return None
    mod_num = m.group(1)

    grouped: list[tuple[str, str, list[str]]] = []
    for path, num, title in lessons:
        if path.name.endswith("-review.md"):
            continue
        qs = extract_check_yourself_questions(path)
        if qs:
            grouped.append((num, title, qs))
    if not grouped:
        return None

    # Match the review file's section heading level (`###` if sections use `### `, else `##`)
    sec_prefix = "##"
    for line in review_text.splitlines():
        s = line.strip()
        if re.match(r"^###\s+(written review|check yourself|live demo|what you built)\b", s, re.IGNORECASE):
            sec_prefix = "###"
            break
        if re.match(r"^##\s+(written review|check yourself|live demo|what you built)\b", s, re.IGNORECASE):
            sec_prefix = "##"
            break

    review_file = f"docs/module-{mod_num}-review.txt"
    tpl: list[str] = [f"# Module {mod_num} Review"]
    for num, title, qs in grouped:
        tpl.append("")
        tpl.append(f"Lesson {num}: {title}")
        for q in qs:
            tpl.append(f"- {q}")
            tpl.append("  Answer:")
            tpl.append("")
    while tpl and tpl[-1] == "":
        tpl.pop()

    section = [
        f"{sec_prefix} Written review",
        "",
        f"Create the `docs/` folder if you don't already have one, then copy the template",
        f"below into `{review_file}` and write your own answers under each",
        "question:",
        "",
        "```text",
        *tpl,
        "```",
        "",
        f"When you've answered every question, commit and push `{review_file}`",
        "to GitHub (include it in your module pull request, or open a short pull request",
        "if you've already merged):",
        "",
        "```",
        f"git add {review_file}",
        f'git commit -m "Add Module {mod_num} written review answers"',
        "git push",
        "```",
        "",
        f"Once it is on `main`, open `{review_file}` on GitHub (for",
        f"example, `https://github.com/<your-username>/tasktrail/blob/main/{review_file}`)",
        "and send that link to your instructor.",
    ]
    return section


def update_review_written_section(
    mod_dir: Path,
    review_text: str,
    lessons: list[tuple[Path, str, str]],
) -> str:
    """Insert or replace the `Written review` section in a module's `*-review.md` file."""
    section = build_written_review_section(mod_dir, review_text, lessons)
    if section is None:
        return review_text

    ends_nl = review_text.endswith("\n")
    lines = review_text.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0

    existing_start: int | None = None
    existing_level: int = 2
    existing_end: int | None = None
    insert_before: int | None = None

    for idx, line in enumerate(lines):
        fm = FENCE_RE.match(line)
        if fm:
            tok = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
            elif tok[0] == fence_char and len(tok) >= fence_len and line.strip() == tok:
                in_fence = False
                fence_char = ""
                fence_len = 0
            continue
        if in_fence:
            continue

        hm = re.match(r"^(#{2,3})\s+(.+?)\s*$", line)
        if hm:
            lvl = len(hm.group(1))
            title_low = hm.group(2).lower()
            if existing_start is not None and existing_end is None and lvl <= existing_level:
                existing_end = idx
            if title_low == "written review":
                existing_start = idx
                existing_level = lvl
            if insert_before is None and title_low.startswith("check yourself"):
                insert_before = idx
        elif existing_start is not None and existing_end is None:
            if line.strip().startswith("|") and "Course Overview" in line:
                existing_end = idx

    if existing_start is not None:
        end_idx = existing_end if existing_end is not None else len(lines)
        prefix = lines[:existing_start]
        while prefix and prefix[-1] == "":
            prefix.pop()
        suffix = lines[end_idx:]
        while suffix and suffix[0] == "":
            suffix.pop(0)
        new_lines = prefix + [""] + section + ([""] + suffix if suffix else [])
        return "\n".join(new_lines) + ("\n" if ends_nl else "")

    if insert_before is None:
        # Fallback: insert before `What's next` or bottom nav table
        for idx, line in enumerate(lines):
            if re.match(r"^#{2,3}\s+what's next\b", line.strip(), re.IGNORECASE):
                insert_before = idx
                break
        if insert_before is None:
            insert_before = len(lines) - 2 if len(lines) >= 2 and is_nav_table(lines[-2:]) else len(lines)

    prefix = lines[:insert_before]
    while prefix and prefix[-1] == "":
        prefix.pop()
    suffix = lines[insert_before:]
    while suffix and suffix[0] == "":
        suffix.pop(0)
    new_lines = prefix + [""] + section + ([""] + suffix if suffix else [])
    return "\n".join(new_lines) + ("\n" if ends_nl else "")


def first_heading_title(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    raise ValueError(f"No Markdown heading found in {path}")


def build_main_toc_lines(modules_root: Path) -> list[str]:
    """Build the `## Table of Contents` lines for all modules, lessons, and appendices."""
    toc: list[str] = ["## Table of Contents", ""]

    mod_dirs = sorted(
        (p for p in modules_root.iterdir() if p.is_dir() and re.match(r"^\d+[_-]", p.name)),
        key=lambda p: (int(re.split(r"[_-]", p.name, maxsplit=1)[0]), p.name),
    )
    for mod in mod_dirs:
        try:
            ov = find_overview(mod)
            ov_title = first_heading_title(ov)
        except (FileNotFoundError, ValueError):
            continue
        ov_rel = ov.relative_to(modules_root).as_posix()
        toc.append(f"- **[{ov_title}]({ov_rel})**")

        lesson_paths = sorted(
            (p for p in mod.glob("[0-9][0-9]-*.md") if not p.name.startswith("00-")),
            key=lesson_sort_key,
        )
        for lp in lesson_paths:
            num, title = parse_lesson_meta(lp)
            lp_rel = lp.relative_to(modules_root).as_posix()
            toc.append(f"  - [Lesson {num}: {title}]({lp_rel})")

    appendices_dir = modules_root.parent / "appendices"
    if not appendices_dir.is_dir():
        appendices_dir = modules_root / "appendices"
    if appendices_dir.is_dir():
        app_files = sorted(appendices_dir.glob("*.md"))
        if app_files:
            toc.append("- **Appendices**")
            for ap in app_files:
                ap_title = first_heading_title(ap)
                ap_rel = Path(os.path.relpath(ap, modules_root)).as_posix()
                toc.append(f"  - [{ap_title}]({ap_rel})")

    return toc


def update_main_overview_toc(modules_root: Path, main_overview: Path) -> str:
    """Replace or append `## Table of Contents` in `0-course-overview-sheet.md`."""
    orig = main_overview.read_text(encoding="utf-8")
    lines = orig.splitlines()
    toc_lines = build_main_toc_lines(modules_root)

    sec_idx = None
    for idx, line in enumerate(lines):
        if line.strip().lower() == "## table of contents":
            sec_idx = idx
            break

    if sec_idx is not None:
        end_idx = sec_idx + 1
        while end_idx < len(lines) and not lines[end_idx].startswith("## "):
            end_idx += 1
        prefix = lines[:sec_idx]
        while prefix and prefix[-1] == "":
            prefix.pop()
        suffix = lines[end_idx:]
        if suffix:
            new_lines = prefix + [""] + toc_lines + [""] + suffix
        else:
            new_lines = prefix + [""] + toc_lines
    else:
        prefix = lines[:]
        while prefix and prefix[-1] == "":
            prefix.pop()
        new_lines = prefix + [""] + toc_lines

    updated = "\n".join(new_lines) + "\n"
    return reformat_tables_in_text(updated, main_overview.name)


def verify_main_overview(modules_root: Path, main_overview: Path) -> list[str]:
    errors: list[str] = []
    text = main_overview.read_text(encoding="utf-8")
    for target in ANY_LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        resolved = (modules_root / target).resolve()
        if not resolved.is_file():
            errors.append(f"{main_overview.name}: broken link -> {target}")
    return errors


def verify_module(
    mod_dir: Path,
    overview_path: Path,
    lessons: list[tuple[Path, str, str]],
) -> list[str]:
    errors: list[str] = []

    # 1. Overview checks
    ov_text = overview_path.read_text(encoding="utf-8")
    for path, num, _ in lessons:
        if f"({path.name})" not in ov_text:
            errors.append(f"{overview_path.name}: missing link to {path.name} (Lesson {num})")

    for target in ANY_LINK_RE.findall(ov_text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        resolved = (mod_dir / target).resolve()
        if not resolved.is_file():
            errors.append(f"{overview_path.name}: broken link -> {target}")

    # 2. Lesson nav checks
    for idx, (path, _, _) in enumerate(lessons):
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) < 4 or not is_nav_table(lines[:2]):
            errors.append(f"{path.name}: missing top navigation table")
            continue
        if lines[:2] != lines[-2:]:
            errors.append(f"{path.name}: top and bottom navigation tables do not match")
        links = ANY_LINK_RE.findall(lines[0])
        expected_links = 4 if (0 < idx < len(lessons) - 1) else (2 if len(lessons) == 1 else 3)
        if len(links) != expected_links:
            errors.append(f"{path.name}: expected {expected_links} nav links, got {len(links)}")
        for target in links:
            resolved = (mod_dir / target).resolve()
            if not resolved.is_file():
                errors.append(f"{path.name}: broken nav link -> {target}")

    # 3. Table alignment checks across all .md files in module
    for md_path in sorted(mod_dir.glob("*.md")):
        lines = md_path.read_text(encoding="utf-8").splitlines()
        in_fence = False
        fence_char = ""
        fence_len = 0
        i = 0
        while i < len(lines):
            line = lines[i]
            m = FENCE_RE.match(line)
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
                i += 1
                continue
            if not in_fence and i + 1 < len(lines) and line.strip().startswith("|") and is_sep_row(lines[i + 1]):
                j = i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    j += 1
                expected = pipe_positions(lines[i])
                for k in range(i + 1, j):
                    if pipe_positions(lines[k]) != expected:
                        errors.append(f"{md_path.name}:{k + 1}: misaligned table row")
                i = j
            else:
                i += 1

    # 4. Tag & CHANGELOG.md compliance checks for lessons that create a Git tag
    for path, _, _ in lessons:
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        in_fence = False
        fence_char = ""
        fence_len = 0
        created_tags: list[tuple[int, str, bool]] = []
        for lineno, line in enumerate(lines, 1):
            m = FENCE_RE.match(line)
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
            if in_fence:
                tm = GIT_TAG_CREATE_RE.match(line)
                if tm:
                    tag_name = tm.group(1)
                    # Ignore generic illustrative example tags in non-review teaching lessons
                    is_example_tag = not path.name.endswith("-review.md") and not (
                        tag_name.startswith("checkpoint-") or tag_name.startswith("module-")
                    )
                    if not is_example_tag:
                        is_annotated = bool(GIT_ANNOTATED_TAG_RE.match(line))
                        created_tags.append((lineno, tag_name, is_annotated))

        if created_tags:
            if "CHANGELOG.md" not in text:
                tag_list = ", ".join(t for _, t, _ in created_tags)
                errors.append(
                    f"{path.name}: creates Git tag(s) ({tag_list}) without updating/pushing CHANGELOG.md"
                )
            for lineno, tag_name, is_annotated in created_tags:
                if not is_annotated:
                    errors.append(
                        f"{path.name}:{lineno}: tag `{tag_name}` should be an annotated tag "
                        f"(`git tag -a {tag_name} -m \"<summary>\"`)"
                    )
                if f"git push origin {tag_name}" not in text:
                    errors.append(
                        f"{path.name}:{lineno}: missing `git push origin {tag_name}` for tag `{tag_name}`"
                    )

    # 5. Written review template, Live demo, and duplicate Check yourself checks for `*-review.md`
    stop_words = {
        "a", "an", "and", "are", "as", "at", "be", "between", "but", "by", "can", "do", "does",
        "for", "from", "have", "how", "if", "in", "is", "it", "its", "of", "on", "or", "should",
        "that", "the", "their", "them", "there", "these", "they", "this", "to", "use", "used",
        "what", "what's", "when", "where", "which", "who", "why", "with", "would", "you", "your",
    }

    def sig_words(text_item: str) -> set[str]:
        tokens = re.findall(r"[a-z0-9_]+", text_item.lower())
        return {t for t in tokens if len(t) > 1 and t not in stop_words}

    mod_num_m = re.match(r"^(\d+)[_-]", mod_dir.name)
    if mod_num_m:
        mod_num = mod_num_m.group(1)
        mod_num_int = int(mod_num)
        expected_doc = f"docs/module-{mod_num}-review.txt"
        lesson_written_qs: list[tuple[str, set[str]]] = []
        for lpath, _, _ in lessons:
            if not lpath.name.endswith("-review.md"):
                for q in extract_check_yourself_questions(lpath):
                    lesson_written_qs.append((q, sig_words(q)))

        for path, _, _ in lessons:
            if path.name.endswith("-review.md"):
                rtext = path.read_text(encoding="utf-8")
                if lesson_written_qs and expected_doc not in rtext:
                    errors.append(
                        f"{path.name}: missing Written review template referencing `{expected_doc}`"
                    )
                if mod_num_int >= 2 and not re.search(r"^#{2,3}\s+live demo\b", rtext, re.IGNORECASE | re.MULTILINE):
                    errors.append(
                        f"{path.name}: missing `Live demo` section (required for Module 2+ reviews)"
                    )
                if "and you should be able to answer these" in rtext.lower():
                    errors.append(
                        f"{path.name}: contains redundant 'And you should be able to answer these' recap block "
                        "(remove questions already covered in `Written review`)"
                    )
                for q in extract_check_yourself_questions(path):
                    if re.match(r"^\[[ xX]\]\s+", q):
                        continue
                    q_words = sig_words(q)
                    if not q_words:
                        continue
                    for wq, wq_words in lesson_written_qs:
                        if not wq_words:
                            continue
                        overlap = len(q_words & wq_words)
                        ratio = overlap / min(len(q_words), len(wq_words))
                        if q.strip().lower() == wq.strip().lower() or (overlap >= 3 and ratio >= 0.5):
                            errors.append(
                                f"{path.name}: redundant Check yourself question already in Written review: {q!r}"
                            )
                            break

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Update overview TOC, lesson nav tables, and Markdown table formatting for a module."
    )
    parser.add_argument("module_dir", help="Path or name of module directory (e.g. courses/modern-web-dev/modules/10-docker or 10-docker)")
    parser.add_argument("--check", action="store_true", help="Verify only; exit non-zero if changes or errors exist")
    args = parser.parse_args()

    mod_dir = resolve_module_dir(args.module_dir)
    overview_path = find_overview(mod_dir)
    lesson_paths = sorted(
        (p for p in mod_dir.glob("[0-9][0-9]-*.md") if not p.name.startswith("00-")),
        key=lesson_sort_key,
    )
    if not lesson_paths:
        print(f"No lesson files found in {mod_dir}", file=sys.stderr)
        return 1

    lessons = [(p, *parse_lesson_meta(p)) for p in lesson_paths]

    changed_files: list[str] = []

    # Step 1: Overview TOC + table reformat
    ov_orig = overview_path.read_text(encoding="utf-8")
    ov_updated, newly_added = update_overview_toc(ov_orig, lessons)
    ov_updated = reformat_tables_in_text(ov_updated, overview_path.name)
    if ov_updated != ov_orig:
        changed_files.append(overview_path.name)
        if not args.check:
            overview_path.write_text(ov_updated, encoding="utf-8")

    # Step 2: Lesson nav tables, written review template (for `*-review.md`), and table reformat
    for idx, (path, _, _) in enumerate(lessons):
        prev_l = lessons[idx - 1] if idx > 0 else None
        next_l = lessons[idx + 1] if idx < len(lessons) - 1 else None
        nav = build_nav_table(overview_path.name, prev_l, next_l)
        orig = path.read_text(encoding="utf-8")
        updated = orig
        if path.name.endswith("-review.md"):
            updated = update_review_written_section(mod_dir, updated, lessons)
        updated = update_lesson_nav(updated, nav)
        updated = reformat_tables_in_text(updated, path.name)
        if updated != orig:
            changed_files.append(path.name)
            if not args.check:
                path.write_text(updated, encoding="utf-8")

    # Step 3: Reformat tables in any other .md files in the module
    handled = {overview_path} | set(lesson_paths)
    for other in sorted(mod_dir.glob("*.md")):
        if other in handled:
            continue
        orig = other.read_text(encoding="utf-8")
        updated = reformat_tables_in_text(orig, other.name)
        if updated != orig:
            changed_files.append(other.name)
            if not args.check:
                other.write_text(updated, encoding="utf-8")

    # Step 4: Refresh the main course overview TOC (`modules/0-course-overview-sheet.md`)
    modules_root = mod_dir.parent
    main_overview = (mod_dir / MAIN_OVERVIEW_REL).resolve()
    if main_overview.is_file():
        main_orig = main_overview.read_text(encoding="utf-8")
        main_updated = update_main_overview_toc(modules_root, main_overview)
        if main_updated != main_orig:
            changed_files.append(main_overview.name)
            if not args.check:
                main_overview.write_text(main_updated, encoding="utf-8")

    if args.check:
        errors = verify_module(mod_dir, overview_path, lessons)
        if main_overview.is_file():
            errors.extend(verify_main_overview(modules_root, main_overview))
        if changed_files:
            print(f"Would modify {len(changed_files)} file(s): {', '.join(changed_files)}")
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
        if changed_files or errors:
            return 1
        print(f"OK: {mod_dir.name} ({len(lessons)} lessons) and main overview TOC passed all checks.")
        return 0

    errors = verify_module(mod_dir, overview_path, lessons)
    if main_overview.is_file():
        errors.extend(verify_main_overview(modules_root, main_overview))
    print(f"Formatted {mod_dir.name}: {len(lessons)} lessons, {len(changed_files)} file(s) updated.")
    if newly_added:
        print(
            "NOTE: Newly added TOC row(s) defaulted 'You'll install' to 'Nothing' for lesson(s): "
            + ", ".join(newly_added)
            + ". Review and update if any tools/packages are installed."
        )
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"Verified {mod_dir.name} and main overview TOC: 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
