# Checkpoint 1 Answer Key (Modules 0–4)

**Total:** 60 points (Part 1: 30 pts | Part 2: 30 pts)

---

## Part 1: Multiple Choice (30 points — 2 points each)

| #   | Module   | Answer | Explanation / Reference                                                                                |
|-----|----------|--------|--------------------------------------------------------------------------------------------------------|
| 1   | Module 0 | **B**  | `uv` manages the project `.venv` and records exact dependencies in `pyproject.toml` / `uv.lock` (0.6)  |
| 2   | Module 0 | **B**  | `Makefile` documents and standardizes routine project commands as short targets (0.9)                  |
| 3   | Module 0 | **B**  | `make` requires a literal tab character, not spaces, before recipe lines (0.9)                         |
| 4   | Module 1 | **B**  | `.venv/` is reproducible via `uv sync`; `.env` holds secrets that must never enter Git (1.1)           |
| 5   | Module 1 | **C**  | `git revert` creates a new commit that safely undoes an earlier commit without rewriting history (1.4) |
| 6   | Module 1 | **A**  | Rulesets block direct commits to `main`; `git tag -a -m` attaches a summary to the tag (1.3, 1.5)      |
| 7   | Module 2 | **C**  | The `<int:...>` converter only matches integers; non-integers fail to match and return `404` (2.3)     |
| 8   | Module 2 | **B**  | `url_for` builds URLs dynamically from endpoint names so route path changes don't break links (2.3)    |
| 9   | Module 2 | **B**  | Read tracebacks from the bottom (exception type/message) upward to the first line in your code (2.6)   |
| 10  | Module 3 | **B**  | Template inheritance keeps shared layout in `base.html` and overrides blocks in child pages (3.2)      |
| 11  | Module 3 | **C**  | Jinja auto-escapes HTML special characters in `.html` templates, preventing XSS (3.1, 3.6)             |
| 12  | Module 3 | **A**  | `flash()` stores messages in Flask's cookie-based session, which requires `SECRET_KEY` to sign (3.5)   |
| 13  | Module 4 | **C**  | The browser sends form fields as `name=value` pairs, which Flask reads via `request.form` (4.1)        |
| 14  | Module 4 | **A**  | `hidden_tag()` embeds a CSRF token verified by `CSRFProtect` to block forged cross-site POSTs (4.2)    |
| 15  | Module 4 | **B**  | Redirecting after POST means a browser refresh repeats the safe `GET` instead of re-POSTing (4.4)      |

---

## Part 2: Short Answer Rubric (30 points — 3 points each)

**16.** *(Module 0 — Lessons 0.3, 0.6)*
- **Homebrew / Chocolatey** install system-wide tools and applications on your computer (e.g., Python, VS Code, Git, `uv`, `make`).
- **`uv add`** installs Python libraries isolated inside a single project's `.venv` (e.g., `flask`, `flask-wtf`).

**17.** *(Module 0 — Lesson 0.6; Module 2 — Lesson 2.5)*
- Command: `uv sync`
- Files in Git: `pyproject.toml` and `uv.lock`

**18.** *(Module 1 — Lesson 1.3)*
- Requiring a pull request forces every change to go through a branch and gives you a deliberate pause to review your own diff on the **Files changed** tab before merging. An empty bypass list prevents accidentally pushing directly to `main` out of habit (matching professional team workflows).

**19.** *(Module 1 — Lesson 1.5)*
- `git log` records every individual commit (including small fixes, reverts, and work in progress), which is great for debugging.
- `CHANGELOG.md` is a curated, human-readable summary grouped by tag (`checkpoint-01`, etc.) so teammates or future-you can quickly see what changed between milestones.

**20.** *(Module 2 — Lesson 2.4)*
- `/echo?name=Ada` returns `"Hello, Ada!"`; `/echo` returns `"Hello, stranger!"`.
- `request.args.get("name", "stranger")` returns a safe default when the query parameter is missing, whereas `request.args["name"]` raises a `KeyError` (causing a `400`/`500` error).

**21.** *(Module 2 — Lessons 2.1, 2.3)*
- `200 OK`: Request succeeded (e.g., loading `/` or `/projects`).
- `302 Found`: Temporary redirect to another URL (e.g., redirecting after a form submission or from an old route).
- `404 Not Found`: No matching route or resource exists (e.g., `/projects/999` or an unknown path).

**22.** *(Module 3 — Lesson 3.4)*
- CSS rules loaded later override earlier ones of equal specificity. Linking `style.css` *after* Bootstrap lets your custom styles override Bootstrap's defaults when needed.

**23.** *(Module 3 — Lessons 3.1, 3.6; Module 4 — Lesson 4.6)*
- `|safe` disables Jinja's auto-escaping and tells the browser to render raw HTML/JavaScript. Applying it to user-supplied text opens the app to **Cross-Site Scripting (XSS)** attacks.

**24.** *(Module 4 — Lessons 4.2, 4.3, 4.4)*
1. **GET `/projects/new`:** `form.validate_on_submit()` returns `False` (not a POST), so Flask renders the empty `project_form.html`.
2. **POST with blank `name`:** `form.validate_on_submit()` runs validators, fails `DataRequired`, populates `form.name.errors`, does **not** call `add_project()` or redirect, and re-renders `project_form.html` showing the validation error next to the field (preserving any other typed values).

**25.** *(Module 4 — Lesson 4.4)*
- Keeping all data read/write logic in `store.py` isolates storage behind clean functions. When switching from in-memory Python lists to a real SQLAlchemy database in Module 6, you rewrite `store.py` without having to rewrite every route and template from scratch.
