#!/usr/bin/env python3
"""Antigravity SessionStart hook for the course workspace.

Runs once when a new conversation session starts:
- Checks course structure (modules, lessons, appendices)
- Runs fast non-destructive checks for appendix formatting and external resource coverage
- Displays a concise status banner to the user via `metadata.user_markdown`
- Keeps `systemMessage` empty when everything is clean (zero extra model tokens)
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def run_check(python_bin: Path, script: Path, args: list[str], cwd: Path) -> tuple[bool, str]:
    if not script.is_file():
        return True, ""
    proc = subprocess.run(
        [str(python_bin), str(script), *args],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=10,
    )
    output = (proc.stdout + proc.stderr).strip()
    return proc.returncode == 0, output


def main() -> int:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}

    # Working directory for hooks.json is `.agents/`; repo root is its parent.
    agents_dir = Path(__file__).resolve().parent.parent
    repo_root = agents_dir.parent
    if payload.get("workspacePaths"):
        candidate = Path(payload["workspacePaths"][0])
        if candidate.is_dir():
            repo_root = candidate

    python_bin = Path(sys.executable)
    courses_dir = repo_root / "courses"
    if courses_dir.is_dir():
        course_dirs = sorted(p for p in courses_dir.glob("*") if p.is_dir() and (p / "modules").is_dir())
    else:
        course_dirs = [repo_root] if (repo_root / "modules").is_dir() else []

    mod_count = 0
    lesson_count = 0
    app_count = 0
    for cdir in course_dirs:
        mdir = cdir / "modules"
        mods = sorted(
            p for p in mdir.iterdir() if p.is_dir() and p.name[0].isdigit() and ("_" in p.name or "-" in p.name)
        )
        mod_count += len(mods)
        lesson_count += sum(
            len([p for p in m.glob("[0-9][0-9]-*.md") if not p.name.startswith("00-")])
            for m in mods
        )
        adir = cdir / "appendices"
        if not adir.is_dir():
            adir = mdir / "appendices"
        if adir.is_dir():
            app_count += len(list(adir.glob("*.md")))

    warnings: list[str] = []

    app_ok, app_out = run_check(
        python_bin,
        repo_root / ".agents/skills/format-appendices/scripts/format_appendices.py",
        ["--check"],
        repo_root,
    )
    if not app_ok:
        first_line = app_out.splitlines()[0] if app_out else "Appendices need formatting"
        warnings.append(f"`format-appendices`: {first_line}")

    ext_ok, ext_out = run_check(
        python_bin,
        repo_root / ".agents/skills/update-external-resources/scripts/audit_external_resources.py",
        ["--check"],
        repo_root,
    )
    if not ext_ok:
        first_line = ext_out.splitlines()[0] if ext_out else "Appendix E has untracked external resources"
        warnings.append(f"`update-external-resources`: {first_line}")

    model_name = payload.get("modelName", "default")
    status_line = (
        "All checks passing"
        if not warnings
        else "Attention needed: " + "; ".join(warnings)
    )

    user_md = (
        f"**Course Workspace Ready** — {len(course_dirs)} course(s), {mod_count} modules, "
        f"{lesson_count} lessons, {app_count} appendices | Model: `{model_name}`\n"
        f"- **Status:** {status_line}\n"
        f"- **Workspace skills:** `format-module`, `format-appendices`, `update-external-resources`"
    )

    # Only send context to the model if something actually needs attention.
    sys_msg = ""
    if warnings:
        sys_msg = "Course startup check warnings: " + "; ".join(warnings)

    response = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": sys_msg,
                    "metadata": {
                        "user_markdown": user_md,
                    },
                }
            }
        ]
    }
    print(json.dumps(response))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
