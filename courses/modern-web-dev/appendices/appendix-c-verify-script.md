| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix C: The Staged Verify Script

`verify_env.py` checks only what the course has installed so far. Students
run it at the start of each module with the module number as the stage:

```
uv run verify_env.py --stage 5
```

You can also run `make check`, which does the same thing for the stage set in
the project's Makefile. Each module's first lesson has students change the
number in the `check` target (`uv run verify_env.py --stage N`), so the stage
always equals the module number. Checks for later modules are skipped, which
keeps the output free of failures for tools students have not met yet.

There is no stage 3, because Module 3 installs nothing, and no stage 13 or
14 yet, because those modules' tools are decided later.

## Which checks run at which stage

| Stage | Checks added                                                                                                    |
|-------|-----------------------------------------------------------------------------------------------------------------|
| 0     | Python 3 version, package manager (Homebrew or Chocolatey), uv, make, VS Code                                   |
| 1     | Git installed, Git name and email set, GitHub CLI installed and logged in, an active ruleset on this repository |
| 2     | Running inside the project environment, Flask and the `tasktrail` package importable                            |
| 4     | Flask-WTF importable                                                                                            |
| 5     | sqlite3 shell installed (macOS includes it; Windows installs it in lesson 5.2)                                  |
| 6     | SQLAlchemy 2.0 or newer, Flask-SQLAlchemy, Flask-Migrate importable                                             |
| 7     | Flask-Login and email-validator importable                                                                      |
| 8     | python-dotenv importable                                                                                        |
| 9     | pytest, pytest-cov and pre-commit importable, ruff runnable                                                     |
| 10    | Docker CLI, Docker engine running, Docker Compose, psycopg importable                                           |
| 11    | Google Cloud CLI (`gcloud`) installed, an account signed in, and a default project set                          |
| 12    | Terraform installed                                                                                             |

A stage runs every check at or below it. Stage 11 therefore re-runs all the
earlier checks.

## The script

Save this as `verify_env.py` in the starter repository.

```python
#!/usr/bin/env python3
"""Staged environment check.

Usage: uv run verify_env.py --stage 5
"""
import argparse
import importlib
import json
import platform
import shutil
import subprocess
import sys

MIN_PYTHON = (3, 10)  # change here if the floor moves

results = []


def check(name, ok, hint=""):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    if not ok:
        print(f"       fix: {hint}")


def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.returncode == 0, r.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return False, ""


def has_module(name):
    try:
        importlib.import_module(name)
        return True
    except ImportError:
        return False


def package_check(label, module, stage_hint):
    check(f"Package: {label}", has_module(module),
          f"uv add {stage_hint}, and run with uv run")


def stage_0():
    check(f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer",
          sys.version_info >= MIN_PYTHON,
          "Install Python with your package manager (lesson 0.5)")
    if platform.system() == "Windows":
        check("Chocolatey installed", shutil.which("choco") is not None,
              "Install Chocolatey (lesson 0.4), then open a new terminal")
    else:
        check("Homebrew installed", shutil.which("brew") is not None,
              "Install Homebrew (lesson 0.4), then open a new terminal")
    check("uv installed", shutil.which("uv") is not None,
          "Install uv with your package manager (lesson 0.6)")
    check("make installed", shutil.which("make") is not None,
          "Install make (lesson 0.9), then open a new terminal")
    check("VS Code on PATH", shutil.which("code") is not None,
          "Install VS Code (lesson 0.5); on a Mac, run the "
          "'Install code command in PATH' action")


def stage_1():
    ok, _ = run(["git", "--version"])
    check("Git installed", ok, "Install Git (lesson 1.1), then open a new terminal")
    for key in ("user.name", "user.email"):
        ok, val = run(["git", "config", "--get", key])
        check(f"Git {key} set", ok and bool(val),
              f'git config --global {key} "your value"')
    check("GitHub CLI installed", shutil.which("gh") is not None,
          "Install gh (lesson 1.2), then open a new terminal")
    ok, _ = run(["gh", "auth", "status"])
    check("Logged in to GitHub", ok, "Run: gh auth login (lesson 1.2)")
    ok, out = run(["gh", "api", "repos/{owner}/{repo}/rulesets"])
    active = False
    if ok:
        try:
            active = any(r.get("enforcement") == "active"
                         for r in json.loads(out))
        except (ValueError, AttributeError):
            active = False
    check("main is protected by an active ruleset", active,
          "Set up the ruleset in lesson 1.3 (run this from inside your "
          "tasktrail folder, with the repository pushed to GitHub)")


def stage_2():
    check("Running inside the project environment",
          sys.prefix != sys.base_prefix,
          "Run this with uv run (or make check)")
    package_check("flask", "flask", "flask")
    check("Package: tasktrail (your src package)", has_module("tasktrail"),
          "Check [build-system] in pyproject.toml, then run uv sync "
          "(lesson 2.2)")


def stage_4():
    package_check("flask-wtf", "flask_wtf", "flask-wtf")


def stage_5():
    ok, _ = run(["sqlite3", "--version"])
    check("sqlite3 shell installed", ok,
          "macOS includes it (check with sqlite3 --version). Windows: "
          "choco install sqlite -y in an Administrator PowerShell "
          "(lesson 5.2), then open a new terminal")


def stage_6():
    package_check("sqlalchemy", "sqlalchemy", "flask-sqlalchemy")
    try:
        import sqlalchemy
        major = int(sqlalchemy.__version__.split(".")[0])
    except (ImportError, ValueError):
        major = 0
    check("SQLAlchemy 2.0 or newer", major >= 2,
          "The course uses the 2.0 style. Run: uv lock --upgrade-package "
          "sqlalchemy, then uv sync")
    package_check("flask-sqlalchemy", "flask_sqlalchemy",
                  "flask-sqlalchemy")
    package_check("flask-migrate", "flask_migrate", "flask-migrate")


def stage_7():
    package_check("flask-login", "flask_login", "flask-login")
    package_check("email-validator", "email_validator", "email-validator")


def stage_8():
    package_check("python-dotenv", "dotenv", "python-dotenv")


def stage_9():
    package_check("pytest", "pytest", "--dev pytest")
    package_check("pytest-cov", "pytest_cov", "--dev pytest-cov")
    package_check("pre-commit", "pre_commit", "--dev pre-commit")
    ok, _ = run([sys.executable, "-m", "ruff", "--version"])
    check("Package: ruff", ok, "uv add --dev ruff, and run with uv run")


def stage_10():
    ok, _ = run(["docker", "--version"])
    check("Docker CLI installed", ok, "Install Docker Desktop")
    ok, _ = run(["docker", "info"])
    check("Docker engine running", ok,
          "Start Docker Desktop; wait until the engine is running")
    ok, _ = run(["docker", "compose", "version"])
    check("Docker Compose available", ok, "Update Docker Desktop")
    package_check("psycopg", "psycopg", '"psycopg[binary]"')


def stage_11():
    ok, _ = run(["gcloud", "--version"])
    check("Google Cloud CLI installed", ok,
          "Install gcloud (Lesson 11.2 and Appendix B)")
    ok, out = run(["gcloud", "auth", "list",
                   "--filter=status:ACTIVE", "--format=value(account)"])
    check("gcloud signed in", ok and bool(out.strip()),
          "Run: gcloud auth login")
    ok, out = run(["gcloud", "config", "get-value", "project"])
    check("gcloud default project set", ok and bool(out.strip())
          and "unset" not in out.lower(),
          "Run: gcloud config set project YOUR_PROJECT_ID")


def stage_12():
    ok, _ = run(["terraform", "version"])
    check("Terraform installed", ok,
          "Install Terraform with your package manager (Appendix B)")


STAGES = {0: stage_0, 1: stage_1, 2: stage_2, 4: stage_4, 5: stage_5,
          6: stage_6, 7: stage_7, 8: stage_8, 9: stage_9, 10: stage_10,
          11: stage_11, 12: stage_12}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", type=int, default=0,
                        help="course module number")
    args = parser.parse_args()
    for number in sorted(STAGES):
        if number <= args.stage:
            STAGES[number]()
    print(f"\n{sum(results)}/{len(results)} checks passed")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
```

## What the script cannot check

Two checks are always manual, and the lessons walk students through both:

- A successful `git push` of a branch to GitHub, which proves
  authentication works (lesson 1.3), and a **rejected** direct push to
  `main`, which proves the ruleset really blocks it (lesson 1.3).
- `docker run hello-world`, which proves Docker can download images over
  your network (Module 10).

The script also does not check that the project itself is healthy: that the
database is up to date (`make upgrade`), that the sample data is loaded
(`make seed`), or that private routes redirect when logged out. Lesson 6.8
and lesson 7.6 have students check those by hand, and Module 9 replaces the
last of them with automated tests.

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
