#!/usr/bin/env python3
"""Audit course markdown files for external URLs and installed tools/packages
missing from `modules/appendices/appendix-e-external-resources.md`.

Usage:
    .venv/bin/python3 .agents/skills/update-external-resources/scripts/audit_external_resources.py [--check]
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

DEFAULT_MODULES_DIR = Path("modules")
DEFAULT_APPENDIX = Path("modules/appendices/appendix-e-external-resources.md")

URL_RE = re.compile(r"https?://[^\s)\]>\"'`]+")
UV_ADD_RE = re.compile(r"^\s*uv\s+add\s+(.+)$")
BREW_INSTALL_RE = re.compile(r"^\s*brew\s+install\s+(.+)$")
CHOCO_INSTALL_RE = re.compile(r"^\s*choco\s+install\s+(.+)$")

IGNORED_HOSTS = {
    "localhost",
    "127.0.0.1",
    "0.0.0.0",
    "example.com",
    "yoursite",
}

IGNORED_HOST_SUFFIXES = (
    ".example",
    ".example.com",
    ".example.net",
    ".example.org",
    ".local",
    ".invalid",
    ".test",
)

IGNORED_PATH_SUBSTRINGS = (
    "your-username",
    "/USERNAME/",
    "abc123xyz",
    "...",
    "<",
    ">",
)

# Map install package aliases to canonical search terms in Appendix E
PACKAGE_ALIASES = {
    "visual-studio-code": "visual studio code",
    "vscode": "visual studio code",
    "db-browser-for-sqlite": "db browser for sqlite",
    "sqlitebrowser": "db browser for sqlite",
    "docker-desktop": "docker",
    "docker": "docker",
    "hashicorp/tap/terraform": "terraform",
    "gh": "github cli",
    "sqlite": "sqlite",
    "python": "python 3",
    "make": "gnu make",
    "psycopg": "psycopg",
}


def normalize_url(raw: str) -> str:
    return raw.rstrip(".,;:!?").rstrip("/")


def is_placeholder_url(url: str) -> bool:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if not host:
        return True
    if host in IGNORED_HOSTS or host.startswith("172.") or host.startswith("192.168.") or host.startswith("10."):
        return True
    if any(host.endswith(suffix) for suffix in IGNORED_HOST_SUFFIXES):
        return True
    if any(sub in url for sub in IGNORED_PATH_SUBSTRINGS):
        return True
    return False


def module_label_from_path(rel_path: Path) -> str:
    parts = rel_path.parts
    if not parts:
        return str(rel_path)
    top = parts[0]
    m = re.match(r"^(\d+)[_-]", top)
    if m:
        return f"Module {m.group(1)}"
    if top == "appendices":
        return rel_path.stem
    return "Course Overview"


def extract_packages_from_tokens(arg_str: str) -> list[str]:
    pkgs: list[str] = []
    for tok in arg_str.split():
        cleaned = tok.strip("\"'")
        if not cleaned or cleaned.startswith("-") or cleaned.startswith("<") or cleaned.startswith("#"):
            continue
        # Strip extras like psycopg[binary] or version pins like flask>=3.0
        base = re.split(r"[\[\]=<>!~]", cleaned, maxsplit=1)[0].strip()
        if not base or "<" in base or ">" in base:
            continue
        pkgs.append(base.lower())
    return pkgs


def scan_course(modules_dir: Path, appendix_path: Path) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    urls: dict[str, list[str]] = defaultdict(list)
    packages: dict[str, list[str]] = defaultdict(list)
    appendix_resolved = appendix_path.resolve()

    scan_roots = [modules_dir]
    sibling_appendices = modules_dir.parent / "appendices"
    if sibling_appendices.is_dir():
        scan_roots.append(sibling_appendices)

    for root in scan_roots:
        for md_path in sorted(root.rglob("*.md")):
            if md_path.resolve() == appendix_resolved:
                continue
            rel = md_path.relative_to(modules_dir.parent) if root == sibling_appendices else md_path.relative_to(modules_dir)
            mod_label = module_label_from_path(rel)
            text = md_path.read_text(encoding="utf-8")

            for lineno, line in enumerate(text.splitlines(), 1):
                loc = f"{rel.as_posix()}:{lineno} ({mod_label})"

                for m in URL_RE.finditer(line):
                    u = normalize_url(m.group(0))
                    if not is_placeholder_url(u):
                        urls[u].append(loc)

                for pattern in (UV_ADD_RE, BREW_INSTALL_RE, CHOCO_INSTALL_RE):
                    pm = pattern.match(line)
                    if pm:
                        for pkg in extract_packages_from_tokens(pm.group(1)):
                            packages[pkg].append(loc)

    return urls, packages


def find_external_resources_appendix(course_dir: Path) -> Path | None:
    for candidate_dir in (course_dir / "appendices", course_dir / "modules" / "appendices"):
        if candidate_dir.is_dir():
            matches = sorted(candidate_dir.glob("appendix-*-external-resources.md"))
            if matches:
                return matches[0].resolve()
    return None


def discover_course_targets(
    course: str | None,
    modules_dir_arg: str | None,
    appendix_arg: str | None,
) -> list[tuple[str, Path, Path]]:
    if modules_dir_arg or appendix_arg:
        mdir = Path(modules_dir_arg or "modules").resolve()
        ap = Path(appendix_arg).resolve() if appendix_arg else find_external_resources_appendix(mdir.parent)
        if ap is None:
            ap = (mdir / "appendices/appendix-e-external-resources.md").resolve()
        label = mdir.parent.name if mdir.parent.parent.name == "courses" else mdir.name
        return [(label, mdir, ap)]

    if course:
        cdir = (Path("courses") / course).resolve()
        mdir = (cdir / "modules").resolve()
        ap = find_external_resources_appendix(cdir) or (cdir / "appendices/appendix-a-external-resources.md").resolve()
        return [(course, mdir, ap)]

    targets: list[tuple[str, Path, Path]] = []
    for cdir in sorted(p for p in Path("courses").glob("*") if p.is_dir()):
        mdir = (cdir / "modules").resolve()
        ap = find_external_resources_appendix(cdir)
        if mdir.is_dir() and ap is not None:
            targets.append((cdir.name, mdir, ap))
    if targets:
        return targets

    mdir = DEFAULT_MODULES_DIR.resolve()
    return [(mdir.name, mdir, DEFAULT_APPENDIX.resolve())]


def audit_single_course(label: str, modules_dir: Path, appendix_path: Path, check_only: bool) -> int:
    if not appendix_path.is_file():
        print(f"[{label}] ERROR: Appendix file not found: {appendix_path}", file=sys.stderr)
        return 1

    appendix_text = appendix_path.read_text(encoding="utf-8")
    appendix_lower = appendix_text.lower()
    appendix_urls = {normalize_url(m.group(0)).lower() for m in URL_RE.finditer(appendix_text)}

    found_urls, found_packages = scan_course(modules_dir, appendix_path)

    missing_urls: list[tuple[str, list[str]]] = []
    for url, locs in sorted(found_urls.items()):
        if url.lower() not in appendix_urls:
            missing_urls.append((url, locs))

    missing_packages: list[tuple[str, list[str]]] = []
    for pkg, locs in sorted(found_packages.items()):
        needle = PACKAGE_ALIASES.get(pkg, pkg)
        if needle not in appendix_lower:
            missing_packages.append((pkg, locs))

    if not missing_urls and not missing_packages:
        print(
            f"OK [{label}]: {appendix_path.name} covers all {len(found_urls)} external URL(s) "
            f"and {len(found_packages)} installed tool/package reference(s)."
        )
        return 0

    if missing_urls:
        print(f"[{label}] Missing external URLs ({len(missing_urls)}):")
        for url, locs in missing_urls:
            sample = ", ".join(locs[:3])
            extra = f" (+{len(locs) - 3} more)" if len(locs) > 3 else ""
            print(f"  - {url}  [{sample}{extra}]")

    if missing_packages:
        print(f"[{label}] Missing installed tools/packages ({len(missing_packages)}):")
        for pkg, locs in missing_packages:
            sample = ", ".join(locs[:3])
            extra = f" (+{len(locs) - 3} more)" if len(locs) > 3 else ""
            print(f"  - {pkg}  [{sample}{extra}]")

    return 1 if check_only else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Find external URLs and installed tools/packages missing from Appendix E."
    )
    parser.add_argument(
        "--course",
        default=None,
        help="Optional course folder name under courses/ (e.g. modern-web-dev)",
    )
    parser.add_argument(
        "--modules-dir",
        default=None,
        help="Optional explicit path to a modules directory",
    )
    parser.add_argument(
        "--appendix",
        default=None,
        help="Optional explicit path to the external resources appendix",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if any untracked external URLs or installed packages are found",
    )
    args = parser.parse_args()

    targets = discover_course_targets(args.course, args.modules_dir, args.appendix)
    rc = 0
    for label, mdir, ap in targets:
        rc |= audit_single_course(label, mdir, ap, args.check)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
