# Checkpoint 2 Quiz (Modules 5–9)

**Covers:** Module 5 (SQL Fundamentals), Module 6 (SQLAlchemy and Migrations), Module 7 (Authentication and Access Control), Module 8 (Application Architecture), Module 9 (Testing with pytest)

- **Format:** 15 Multiple Choice (2 pts each = 30 pts) + 10 Short Answer (3 pts each = 30 pts)
- **Total:** 60 points
- **Suggested time:** 35–45 minutes

---

## Part 1: Multiple Choice (30 points — 2 points each)

Choose the single best answer for each question.

### Module 5: SQL Fundamentals

**1.** In SQLite, you create a `tasks` table with `FOREIGN KEY (project_id) REFERENCES projects(id)`, then accidentally insert a task with `project_id = 999` (which does not exist) and SQLite allows it. Why?
- A. SQLite does not support foreign keys at all.
- B. SQLite has foreign key enforcement off by default for each connection until you run `PRAGMA foreign_keys = ON;`.
- C. `FOREIGN KEY` constraints only apply to `UPDATE`, not `INSERT`.
- D. Foreign keys only work when the column is named `id`.

**2.** What is the difference between `INNER JOIN` and `LEFT JOIN` when joining `projects` (left) to `tasks` (right)?
- A. `INNER JOIN` keeps only projects that have at least one matching task; `LEFT JOIN` keeps all projects, filling task columns with `NULL` when a project has no tasks.
- B. `LEFT JOIN` is faster because it skips the `ON` clause.
- C. `INNER JOIN` returns duplicate projects; `LEFT JOIN` automatically deduplicates them.
- D. `LEFT JOIN` deletes tasks that don't belong to a project.

**3.** Why does `SELECT * FROM tasks WHERE due_date = NULL;` return zero rows even when several tasks have no due date?
- A. SQLite stores missing dates as `"none"`, not `NULL`.
- B. In SQL, `NULL` represents an unknown value, so `= NULL` is never true; you must write `WHERE due_date IS NULL`.
- C. `WHERE` cannot filter date columns.
- D. You must use `HAVING` instead of `WHERE` to check for `NULL`.

### Module 6: SQLAlchemy and Migrations

**4.** Which of the following follows the **SQLAlchemy 2.0** query style used throughout this course?
- A. `Project.query.filter_by(user_id=1).all()`
- B. `db.session.scalars(select(Project).where(Project.user_id == 1)).all()`
- C. `db.Column(db.Integer, primary_key=True)`
- D. `Project.objects.filter(user_id=1)`

**5.** What is the **N+1 query problem**, and how do you fix it in SQLAlchemy?
- A. Running 1 query to load N projects, then N separate lazy queries to load each project's tasks; fix it by eager-loading with `.options(selectinload(Project.tasks))`.
- B. Creating N+1 migrations in `migrations/versions/`; fix it by deleting `migrations/`.
- C. Inserting a row with `id = N + 1`; fix it with `INTEGER PRIMARY KEY`.
- D. Turning SQL echo on in `__init__.py`; fix it by setting `SQLALCHEMY_ECHO = False`.

**6.** Why do we use **Flask-Migrate (Alembic)** migrations instead of calling `db.create_all()` whenever a model changes?
- A. `db.create_all()` deletes all existing rows every time it runs.
- B. `db.create_all()` never alters existing tables; migrations evolve the schema step by step while preserving existing data and keeping schema history in Git.
- C. `db.create_all()` only works with PostgreSQL, not SQLite.
- D. Flask-Migrate automatically writes your SQLAlchemy model classes for you.

### Module 7: Authentication and Access Control

**7.** Flask stores session data in a signed browser cookie. Which statement about that cookie is **true**?
- A. It is encrypted, so the user cannot read its contents.
- B. The user *can* decode and read its contents, but cannot tamper with it without knowing `SECRET_KEY`.
- C. Anyone can modify the user ID in the cookie unless `SQLALCHEMY_ECHO` is disabled.
- D. It is stored in SQLite's `sessions` table by default.

**8.** Why must `@login_required` be placed **directly under** `@app.route(...)` (and not above it)?
- A. Python raises a `SyntaxError` if `@login_required` is first.
- B. If `@app.route` is below `@login_required`, Flask registers the unwrapped function and `@login_required` silently does nothing.
- C. `@login_required` must register the URL before Flask sees it.
- D. Flask-Login only checks cookies when `@app.route` is on line 1 of the file.

**9.** Logged in as `grace`, a user manually types `/projects/4` (a project owned by `ada`) into the address bar. What HTTP status code should TaskTrail return, and why?
- A. `200 OK` with an empty task list, so the page still looks nice.
- B. `302 Found` redirecting to `/login`, even though `grace` is already logged in.
- C. `404 Not Found`, so the app refuses access without leaking whether project `4` exists for another user.
- D. `500 Internal Server Error`, so the error shows up in the logs.

### Module 8: Application Architecture

**10.** What is the main reason we refactor TaskTrail from a single global `app = Flask(__name__)` into a `create_app(config_name)` **application factory**?
- A. Flask refuses to run blueprints without `create_app()`.
- B. A factory lets you create independent app instances on demand with different configurations (such as `"development"` vs. `"testing"` with an in-memory database) and avoids circular imports.
- C. `create_app()` automatically generates a random `SECRET_KEY` and writes it to `.env`.
- D. A factory makes routes execute twice as fast in the browser.

**11.** After moving `project_detail` into a blueprint named `projects`, how must `url_for("project_detail", project_id=1)` be updated?
- A. `url_for("/projects/project_detail", project_id=1)`
- B. `url_for("projects.project_detail", project_id=1)`
- C. `url_for("blueprint_projects", project_id=1)`
- D. No change is needed; Flask ignores blueprint names in `url_for`.

**12.** You accidentally push a real `SECRET_KEY` to your public GitHub repository. What should you do **first**?
- A. Delete the line in a new commit and consider the secret safe.
- B. Treat the key as compromised and **rotate (replace) it immediately**, because it remains visible in Git history and may already have been scraped.
- C. Add `.env` to `.gitignore`, which automatically erases it from GitHub's history.
- D. Rename the variable from `SECRET_KEY` to `APP_KEY`.

### Module 9: Testing with pytest

**13.** Why is `assert response.status_code == 200` by itself usually **not** a strong enough test assertion?
- A. Because `pytest` ignores assertions on integers.
- B. Because a broken page, a login redirect followed to `/login`, or a form with validation errors can still return `200`; you should also assert on the page content or database state.
- C. Because Flask's test client always returns `200` even for `404` routes.
- D. Because `200` means a redirect, not success.

**14.** Why does TaskTrail's `app` test fixture in `tests/conftest.py` explicitly assert that the database URI is `sqlite:///:memory:`?
- A. To make `ruff` pass with zero warnings.
- B. As a safety guard ensuring tests can never accidentally run against and wipe your real development database.
- C. Because `pytest` cannot open files on disk.
- D. Because SQLAlchemy only supports `yield` fixtures with in-memory SQLite.

**15.** In `.pre-commit-config.yaml`, why do we configure `ruff` to run **before** `pytest`?
- A. Because `pytest` cannot run unless `ruff` generates a `.coverage` file first.
- B. Because `ruff` finishes in milliseconds and catches syntax/import/style issues immediately before spending time running the test suite.
- C. Because `pre-commit` executes hooks in alphabetical order only.
- D. Because `ruff` installs missing test dependencies automatically.

---

## Part 2: Short Answer & Code Reading (30 points — 3 points each)

Write concise, clear answers in your own words.

### Module 5: SQL Fundamentals

**16.** Why can't a many-to-many relationship (tasks and tags) be modeled with a single foreign key column? Describe the table we use instead and what makes up its primary key.

**17.** Explain the difference between `WHERE` and `HAVING` in a `SELECT` query that uses `GROUP BY`.

### Module 6: SQLAlchemy and Migrations

**18.** Explain what `cascade="all, delete-orphan"` does on `Project.tasks`, and what an "orphan" task means.

**19.** You add a new non-nullable column (`user_id: Mapped[int]`) to a table that already contains rows, and `flask db upgrade` fails with `Cannot add a NOT NULL column with default value NULL`. Why did that happen, and how do you safely migrate existing rows?

### Module 7: Authentication and Access Control

**20.** Explain why passwords are stored using a **salted, slow** hash (like Werkzeug's `scrypt`) rather than plain text or a fast hash like SHA-256.

**21.** What is an **open redirect** vulnerability on `/login?next=...`, and what must `safe_next_url()` check before redirecting?

### Module 8: Application Architecture

**22.** What is the difference between `.env` and `.env.example`? Which one is committed to Git, and why?

**23.** When `load_dotenv()` runs and a variable (such as `SECRET_KEY`) is defined in *both* the shell environment and `.env`, which one wins by default, and why is that useful in production?

### Module 9: Testing with pytest

**24.** Look at this ownership test snippet:
```python
def test_other_user_cannot_delete_project(client_ada, client_grace, project_id):
    resp = client_grace.post(f"/projects/{project_id}/delete")
    assert resp.status_code == 404
    db.session.expire_all()
    assert db.session.get(Project, project_id) is not None
```
Answer two questions:
1. Why do we check that `db.session.get(Project, project_id) is not None` in addition to `resp.status_code == 404`?
2. What does `db.session.expire_all()` do right before that database check?

**25.** What does code coverage measure, what can it *not* prove about your tests, and why is lowering `fail_under = 80` to make a failing build pass the wrong fix?
