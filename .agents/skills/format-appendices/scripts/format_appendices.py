#!/usr/bin/env python3
"""Format appendix files under `modules/appendices/` with back-links to the main
course overview, reformat their Markdown tables, and refresh the main overview TOC.

Usage:
    .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py [appendix_file ...] [--check]

Examples:
    .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py
    .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py appendix-d-troubleshooting.md
    .venv/bin/python3 .agents/skills/format-appendices/scripts/format_appendices.py --check
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

MAIN_OVERVIEW_REL = "../modules/0-course-overview-sheet.md"
SEP_CELL_RE = re.compile(r":?-{1,}:?")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
LESSON_HEADING_RE = re.compile(r"^#{1,2}\s+Lesson\s+(\d+(?:\.\d+)?)\s*:\s*(.+?)\s*$")
MODULE_REVIEW_HEADING_RE = re.compile(r"^#{1,2}\s+Module\s+(\d+)\s*:\s*(.+?)\s*$")
ANY_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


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


def is_appendix_nav_table(lines: list[str]) -> bool:
    if len(lines) != 2:
        return False
    return (
        lines[0].strip().startswith("|")
        and is_sep_row(lines[1])
        and "Course Overview" in lines[0]
        and "0-course-overview-sheet.md" in lines[0]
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


def build_appendix_nav_table() -> list[str]:
    raw = [
        f"| [← Course Overview]({MAIN_OVERVIEW_REL}) |",
        "| :---: |",
    ]
    return format_table(raw, "appendix-nav")


def update_appendix_nav(text: str, nav_lines: list[str]) -> str:
    lines = text.splitlines()

    # Strip existing top nav table if present
    start = 0
    while start < len(lines) and lines[start].strip() == "":
        start += 1
    if start + 1 < len(lines) and is_appendix_nav_table(lines[start : start + 2]):
        start += 2
        while start < len(lines) and lines[start].strip() == "":
            start += 1

    # Strip existing bottom nav table if present
    end = len(lines)
    while end > start and lines[end - 1].strip() == "":
        end -= 1
    if end - 2 >= start and is_appendix_nav_table(lines[end - 2 : end]):
        end -= 2
        while end > start and lines[end - 1].strip() == "":
            end -= 1

    body = lines[start:end]
    result = nav_lines + [""] + body + [""] + nav_lines
    return "\n".join(result) + "\n"


def first_heading_title(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    raise ValueError(f"No Markdown heading found in {path}")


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
    mod_m = re.match(r"^(\d+)[_-]", path.parent.name)
    mod_num = str(int(mod_m.group(1))) if mod_m else "0"
    file_m = re.match(r"^(\d+)-", path.name)
    file_num = str(int(file_m.group(1))) if file_m else "0"

    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        m = LESSON_HEADING_RE.match(s)
        if m:
            raw_num, title = m.group(1), m.group(2)
            num = raw_num if "." in raw_num else f"{mod_num}.{int(raw_num)}"
            return num, title
        rm = MODULE_REVIEW_HEADING_RE.match(s)
        if rm:
            return f"{mod_num}.{file_num}", rm.group(2)
        hm = re.match(r"^#{1,2}\s+(.+?)\s*$", s)
        if hm:
            return f"{mod_num}.{file_num}", hm.group(1)
    raise ValueError(f"Could not find lesson heading in {path}")


def build_main_toc_lines(modules_root: Path) -> list[str]:
    toc: list[str] = ["## Table of Contents", ""]

    mod_dirs = sorted(
        (p for p in modules_root.iterdir() if p.is_dir() and re.match(r"^\d+[_-]", p.name)),
        key=lambda p: (int(re.split(r"[_-]", p.name, maxsplit=1)[0]), p.name),
    )
    for mod in mod_dirs:
        try:
            ov = find_overview(mod)
        except FileNotFoundError:
            continue
        ov_title = first_heading_title(ov)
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


def resolve_targets(args_files: list[str], appendices_dir: Path) -> list[Path]:
    if not args_files:
        if not appendices_dir.is_dir():
            raise FileNotFoundError(f"Appendices directory not found: {appendices_dir}")
        return sorted(appendices_dir.glob("*.md"))

    targets: list[Path] = []
    for raw in args_files:
        p = Path(raw)
        if p.is_file():
            targets.append(p.resolve())
        elif (appendices_dir / raw).is_file():
            targets.append((appendices_dir / raw).resolve())
        else:
            raise FileNotFoundError(f"Appendix file not found: {raw}")
    return targets


def verify_appendices(
    targets: list[Path],
    modules_root: Path,
    main_overview: Path,
) -> list[str]:
    errors: list[str] = []

    for ap in targets:
        lines = ap.read_text(encoding="utf-8").splitlines()
        if len(lines) < 4 or not is_appendix_nav_table(lines[:2]):
            errors.append(f"{ap.name}: missing top navigation table")
            continue
        if lines[:2] != lines[-2:]:
            errors.append(f"{ap.name}: top and bottom navigation tables do not match")

        links = ANY_LINK_RE.findall(lines[0])
        if links != [MAIN_OVERVIEW_REL]:
            errors.append(f"{ap.name}: expected nav link [{MAIN_OVERVIEW_REL}], got {links}")
        else:
            resolved = (ap.parent / links[0]).resolve()
            if not resolved.is_file():
                errors.append(f"{ap.name}: broken nav link -> {links[0]}")

        # Verify table pipe alignment across the entire file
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
                        errors.append(f"{ap.name}:{k + 1}: misaligned table row")
                i = j
            else:
                i += 1

    if main_overview.is_file():
        ov_text = main_overview.read_text(encoding="utf-8")
        for ap in targets:
            rel = Path(os.path.relpath(ap, modules_root)).as_posix()
            if f"({rel})" not in ov_text:
                errors.append(f"{main_overview.name}: missing TOC link to {rel}")
        for target in ANY_LINK_RE.findall(ov_text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if not (modules_root / target).resolve().is_file():
                errors.append(f"{main_overview.name}: broken link -> {target}")

    return errors


def discover_appendices_dirs(course: str | None, explicit_dir: str | None) -> list[Path]:
    if explicit_dir:
        return [Path(explicit_dir).resolve()]
    if course:
        return [(Path("courses") / course / "appendices").resolve()]
    found = sorted(p.resolve() for p in Path("courses").glob("*/appendices") if p.is_dir())
    if found:
        return found
    return [Path("appendices").resolve()]


def process_appendices_dir(appendices_dir: Path, raw_files: list[str], check_only: bool) -> int:
    targets = resolve_targets(raw_files, appendices_dir)
    if not targets:
        print(f"No appendix files found in {appendices_dir}", file=sys.stderr)
        return 1

    course_root = targets[0].parent.parent
    modules_root = (course_root / "modules").resolve()
    course_label = course_root.name
    main_overview = (modules_root / "0-course-overview-sheet.md").resolve()
    nav = build_appendix_nav_table()
    changed_files: list[str] = []

    for ap in targets:
        orig = ap.read_text(encoding="utf-8")
        updated = update_appendix_nav(orig, nav)
        updated = reformat_tables_in_text(updated, ap.name)
        if updated != orig:
            changed_files.append(ap.name)
            if not check_only:
                ap.write_text(updated, encoding="utf-8")

    if main_overview.is_file():
        main_orig = main_overview.read_text(encoding="utf-8")
        main_updated = update_main_overview_toc(modules_root, main_overview)
        if main_updated != main_orig:
            changed_files.append(main_overview.name)
            if not check_only:
                main_overview.write_text(main_updated, encoding="utf-8")

    errors = verify_appendices(targets, modules_root, main_overview)
    if check_only:
        if changed_files:
            print(f"[{course_label}] Would modify {len(changed_files)} file(s): {', '.join(changed_files)}")
        if errors:
            for err in errors:
                print(f"[{course_label}] ERROR: {err}", file=sys.stderr)
        if changed_files or errors:
            return 1
        print(f"OK [{course_label}]: {len(targets)} appendix file(s) and main overview TOC passed all checks.")
        return 0

    print(f"Formatted [{course_label}] {len(targets)} appendix file(s): {len(changed_files)} file(s) updated.")
    if errors:
        for err in errors:
            print(f"[{course_label}] ERROR: {err}", file=sys.stderr)
        return 1
    print(f"Verified [{course_label}] {len(targets)} appendix file(s) and main overview TOC: 0 errors.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Add Course Overview nav tables to appendices, reformat tables, and refresh the main TOC."
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Optional specific appendix file(s) to format (defaults to all *.md in each course's modules/appendices/)",
    )
    parser.add_argument(
        "--course",
        default=None,
        help="Optional course folder name under courses/ (e.g. modern-web-dev)",
    )
    parser.add_argument(
        "--appendices-dir",
        default=None,
        help="Optional explicit path to an appendices directory",
    )
    parser.add_argument("--check", action="store_true", help="Verify only; exit non-zero if changes or errors exist")
    args = parser.parse_args()

    # If explicit file paths were provided without --appendices-dir/--course, group by parent dir
    if args.files and not args.appendices_dir and not args.course and all(Path(f).is_file() for f in args.files):
        by_dir: dict[Path, list[str]] = {}
        for f in args.files:
            p = Path(f).resolve()
            by_dir.setdefault(p.parent, []).append(str(p))
        rc = 0
        for d, flist in sorted(by_dir.items()):
            rc |= process_appendices_dir(d, flist, args.check)
        return rc

    dirs = discover_appendices_dirs(args.course, args.appendices_dir)
    rc = 0
    for d in dirs:
        rc |= process_appendices_dir(d, args.files, args.check)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
