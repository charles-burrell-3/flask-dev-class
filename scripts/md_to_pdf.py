#!/usr/bin/env python3
"""Convert course, module, or individual lesson Markdown files into PDFs using Pandoc.

Usage:
    .venv/bin/python3 scripts/md_to_pdf.py lesson <path/to/file.md> [--out-dir dist/pdfs] [--engine auto] [--dry-run]
    .venv/bin/python3 scripts/md_to_pdf.py module <course> <module> [--combined] [--out-dir dist/pdfs] [--engine auto] [--dry-run]
    .venv/bin/python3 scripts/md_to_pdf.py course <course> [--out-dir dist/pdfs] [--engine auto] [--dry-run]
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PREFERRED_ENGINES = ("typst", "weasyprint", "xelatex", "pdflatex", "wkhtmltopdf")
SEP_CELL_RE = re.compile(r":?-{1,}:?")


def is_sep_row(line: str) -> bool:
    s = line.strip()
    if not s.startswith("|") or not s.endswith("|"):
        return False
    parts = [p.strip() for p in s[1:-1].split("|")]
    return len(parts) > 0 and all(SEP_CELL_RE.fullmatch(p) for p in parts)


def is_nav_table(lines: list[str]) -> bool:
    if len(lines) != 2:
        return False
    return (
        lines[0].strip().startswith("|")
        and is_sep_row(lines[1])
        and "Course Overview" in lines[0]
    )


def strip_nav_tables(text: str) -> str:
    """Remove top/bottom GitHub navigation tables so PDFs stay clean."""
    lines = text.splitlines()
    start = 0
    while start < len(lines) and lines[start].strip() == "":
        start += 1
    if start + 1 < len(lines) and is_nav_table(lines[start : start + 2]):
        start += 2
        while start < len(lines) and lines[start].strip() == "":
            start += 1

    end = len(lines)
    while end > start and lines[end - 1].strip() == "":
        end -= 1
    if end - 2 >= start and is_nav_table(lines[end - 2 : end]):
        end -= 2
        while end > start and lines[end - 1].strip() == "":
            end -= 1

    return "\n".join(lines[start:end]) + "\n"


def detect_engine(requested: str) -> str:
    if requested != "auto":
        if shutil.which(requested):
            return requested
        raise RuntimeError(
            f"Requested PDF engine '{requested}' was not found on PATH.\n"
            "Install pandoc + typst (macOS: `brew install pandoc typst`, "
            "Windows: `choco install pandoc typst -y`) or choose another engine with PDF_ENGINE=..."
        )
    for eng in PREFERRED_ENGINES:
        if shutil.which(eng):
            return eng
    raise RuntimeError(
        "No supported PDF engine found on PATH (checked: "
        + ", ".join(PREFERRED_ENGINES)
        + ").\nInstall pandoc + typst:\n"
        "  macOS:   brew install pandoc typst\n"
        "  Windows: choco install pandoc typst -y"
    )


def convert_markdown_files(
    sources: list[Path],
    output_pdf: Path,
    repo_root: Path,
    engine: str,
    dry_run: bool,
) -> None:
    if not sources:
        raise ValueError("No Markdown files provided for conversion.")

    # Build resource path so relative images (e.g. ../../images/architecture.png) resolve cleanly
    search_dirs: list[str] = []
    for src in sources:
        for d in (src.parent, src.parent.parent, repo_root):
            ds = str(d.resolve())
            if ds not in search_dirs:
                search_dirs.append(ds)
    resource_path = os.pathsep.join(search_dirs)

    if dry_run:
        src_list = ", ".join(str(s.relative_to(repo_root)) for s in sources)
        print(f"[dry-run] {src_list} -> {output_pdf.relative_to(repo_root)} (engine={engine})")
        return

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="md_to_pdf_") as tmp_dir:
        cleaned_paths: list[str] = []
        for idx, src in enumerate(sources):
            cleaned = strip_nav_tables(src.read_text(encoding="utf-8"))
            tmp_file = Path(tmp_dir) / f"{idx:04d}_{src.name}"
            tmp_file.write_text(cleaned, encoding="utf-8")
            cleaned_paths.append(str(tmp_file))

        cmd = [
            "pandoc",
            *cleaned_paths,
            "--from=gfm",
            f"--pdf-engine={engine}",
            f"--resource-path={resource_path}",
            "-V",
            "geometry:margin=0.85in",
            "-o",
            str(output_pdf),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise RuntimeError(
                f"pandoc failed converting {sources[0].name} -> {output_pdf}:\n{proc.stderr.strip()}"
            )
    print(f"Created {output_pdf.relative_to(repo_root)}")


def module_sort_key(path: Path) -> tuple[int, str]:
    m = re.match(r"^(\d+)[_-]", path.name)
    return (int(m.group(1)) if m else 9999, path.name)


def file_sort_key(path: Path) -> tuple[int, str]:
    m = re.match(r"^(\d+)-", path.name)
    return (int(m.group(1)) if m else 9999, path.name)


def resolve_course_dir(repo_root: Path, course: str) -> Path:
    p = Path(course)
    if p.is_dir():
        return p.resolve()
    alt = repo_root / "courses" / course
    if alt.is_dir():
        return alt.resolve()
    raise FileNotFoundError(f"Course directory not found: {course}")


def resolve_module_dir(repo_root: Path, course: str, module: str) -> Path:
    p = Path(module)
    if p.is_dir():
        return p.resolve()
    cdir = resolve_course_dir(repo_root, course)
    mdir = cdir / "modules" / module
    if mdir.is_dir():
        return mdir.resolve()
    raise FileNotFoundError(f"Module directory not found: {mdir}")


def collect_course_files(course_dir: Path) -> list[Path]:
    files: list[Path] = []
    modules_dir = course_dir / "modules"
    overview = modules_dir / "0-course-overview-sheet.md"
    if overview.is_file():
        files.append(overview)

    if modules_dir.is_dir():
        mod_dirs = sorted(
            (p for p in modules_dir.iterdir() if p.is_dir() and re.match(r"^\d+[_-]", p.name)),
            key=module_sort_key,
        )
        for mod in mod_dirs:
            files.extend(sorted(mod.glob("*.md"), key=file_sort_key))

    app_dir = course_dir / "appendices"
    if not app_dir.is_dir():
        app_dir = modules_dir / "appendices"
    if app_dir.is_dir():
        files.extend(sorted(app_dir.glob("*.md")))

    quizzes_dir = course_dir / "quizzes"
    if quizzes_dir.is_dir():
        files.extend(sorted(quizzes_dir.glob("*.md")))

    return files


def output_path_for(src: Path, repo_root: Path, out_dir: Path) -> Path:
    rel = src.resolve().relative_to(repo_root)
    parts = list(rel.parts)
    if parts and parts[0] == "courses":
        parts = parts[1:]
    return out_dir.joinpath(*parts).with_suffix(".pdf")


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert course Markdown files to PDF using Pandoc.")
    sub = parser.add_subparsers(dest="mode", required=True)

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--out-dir", default="dist/pdfs", help="Output directory (default: dist/pdfs)")
    common.add_argument("--engine", default="auto", help="Pandoc PDF engine (default: auto)")
    common.add_argument("--dry-run", action="store_true", help="Print planned conversions without running pandoc")

    p_lesson = sub.add_parser("lesson", parents=[common], help="Convert a single Markdown lesson file to PDF")
    p_lesson.add_argument("file", help="Path to a .md file")

    p_mod = sub.add_parser("module", parents=[common], help="Convert all Markdown files in a module to PDF")
    p_mod.add_argument("course", help="Course folder name under courses/ (e.g. modern-web-dev)")
    p_mod.add_argument("module", help="Module folder name under modules/ (e.g. 1-git)")
    p_mod.add_argument("--combined", action="store_true", help="Combine the module into a single PDF file")

    p_course = sub.add_parser("course", parents=[common], help="Convert an entire course to PDFs")
    p_course.add_argument("course", help="Course folder name under courses/ (e.g. modern-web-dev)")
    p_course.add_argument("--combined", action="store_true", help="Combine the entire course into a single PDF file")

    args = parser.parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    out_dir = (repo_root / args.out_dir).resolve()

    if not args.dry_run:
        if not shutil.which("pandoc"):
            print(
                "ERROR: `pandoc` was not found on PATH.\n"
                "Install pandoc + typst:\n"
                "  macOS:   brew install pandoc typst\n"
                "  Windows: choco install pandoc typst -y",
                file=sys.stderr,
            )
            return 1
        try:
            engine = detect_engine(args.engine)
        except RuntimeError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
    else:
        engine = args.engine

    try:
        if args.mode == "lesson":
            src = Path(args.file)
            if not src.is_file():
                src = repo_root / args.file
            if not src.is_file():
                raise FileNotFoundError(f"Lesson file not found: {args.file}")
            src = src.resolve()
            out_pdf = output_path_for(src, repo_root, out_dir)
            convert_markdown_files([src], out_pdf, repo_root, engine, args.dry_run)
            return 0

        if args.mode == "module":
            mdir = resolve_module_dir(repo_root, args.course, args.module)
            md_files = sorted(mdir.glob("*.md"), key=file_sort_key)
            if not md_files:
                raise FileNotFoundError(f"No .md files found in {mdir}")
            if args.combined:
                out_pdf = out_dir / args.course / f"{mdir.name}.pdf"
                convert_markdown_files(md_files, out_pdf, repo_root, engine, args.dry_run)
            else:
                for src in md_files:
                    out_pdf = output_path_for(src, repo_root, out_dir)
                    convert_markdown_files([src], out_pdf, repo_root, engine, args.dry_run)
            print(f"Done: processed {len(md_files)} file(s) from {mdir.name}.")
            return 0

        if args.mode == "course":
            cdir = resolve_course_dir(repo_root, args.course)
            md_files = collect_course_files(cdir)
            if not md_files:
                raise FileNotFoundError(f"No .md files found in {cdir}")
            if args.combined:
                out_pdf = out_dir / f"{cdir.name}.pdf"
                convert_markdown_files(md_files, out_pdf, repo_root, engine, args.dry_run)
            else:
                for src in md_files:
                    out_pdf = output_path_for(src, repo_root, out_dir)
                    convert_markdown_files([src], out_pdf, repo_root, engine, args.dry_run)
            print(f"Done: processed {len(md_files)} file(s) from course '{cdir.name}'.")
            return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
