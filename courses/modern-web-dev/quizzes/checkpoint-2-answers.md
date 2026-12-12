# Checkpoint 2 Answer Key (Modules 5–9)

**Total:** 60 points (Part 1: 30 pts | Part 2: 30 pts)

---

## Part 1: Multiple Choice (30 points — 2 points each)

| #   | Module   | Answer | Explanation / Reference                                                                                               |
|-----|----------|--------|-----------------------------------------------------------------------------------------------------------------------|
| 1   | Module 5 | **B**  | SQLite disables foreign key checks per connection unless `PRAGMA foreign_keys = ON;` is executed (5.3)                |
| 2   | Module 5 | **A**  | `INNER JOIN` drops unmatched rows; `LEFT JOIN` keeps every left-table row with `NULL`s on the right (5.4)             |
| 3   | Module 5 | **B**  | `NULL` is unknown, so `= NULL` evaluates to unknown/false; use `IS NULL` / `IS NOT NULL` (5.2)                        |
| 4   | Module 6 | **B**  | SQLAlchemy 2.0 uses `select(...)` + `db.session.scalars(...)` (and `Mapped`/`mapped_column`), not `.query` (6.1, 6.3) |
| 5   | Module 6 | **A**  | Lazy loading in a loop triggers 1 query per parent (N+1); `selectinload` loads related rows in bulk (6.4)             |
| 6   | Module 6 | **B**  | `create_all()` only creates missing tables and never alters existing ones; migrations evolve schemas safely (6.6)     |
| 7   | Module 7 | **B**  | Flask's default session cookie is base64-encoded and HMAC-signed (readable, tamper-evident, not encrypted) (7.1)      |
| 8   | Module 7 | **B**  | `@app.route` registers whatever function is directly below it; placing `@login_required` above bypasses it (7.4)      |
| 9   | Module 7 | **C**  | Returning `404` blocks access (fixing IDOR) without revealing whether another user's record ID exists (7.5)           |
| 10  | Module 8 | **B**  | `create_app()` allows isolated instances per config (dev/test) and clean extension binding via `init_app` (8.2)       |
| 11  | Module 8 | **B**  | Blueprint endpoints are namespaced as `<blueprint_name>.<view_name>`, e.g. `projects.project_detail` (8.1)            |
| 12  | Module 8 | **B**  | Once pushed to a public repo, assume the secret is compromised and rotate it immediately (8.3)                        |
| 13  | Module 9 | **B**  | A `200` can still be a login page, error message, or wrong content; always verify meaningful behavior/state (9.3)     |
| 14  | Module 9 | **B**  | Asserting `sqlite:///:memory:` guarantees tests can never accidentally touch or wipe real local data (9.3)            |
| 15  | Module 9 | **B**  | `ruff` is near-instant and fails fast on syntax/import/lint issues before running the slower test suite (9.6)         |

---

## Part 2: Short Answer Rubric (30 points — 3 points each)

**16.** *(Module 5 — Lessons 5.1, 5.5)*
- A single foreign key column can only point to one row in the other table, so it cannot represent "many tasks per tag *and* many tags per task."
- We use a **join table** (`task_tags`) containing `(task_id, tag_id)`, with a **composite primary key** `(task_id, tag_id)` (preventing duplicate tag assignments on the same task) and foreign keys referencing `tasks(id)` and `tags(id)`.

**17.** *(Module 5 — Lesson 5.4)*
- `WHERE` filters individual rows **before** grouping (`GROUP BY`).
- `HAVING` filters grouped/aggregated results **after** `GROUP BY` (for example, `HAVING COUNT(t.id) > 2`).

**18.** *(Module 6 — Lesson 6.4)*
- `cascade="all, delete-orphan"` propagates session operations (like deleting a `Project` also deletes its `Task`s) and automatically deletes any `Task` removed from `project.tasks` that is no longer attached to any parent `Project` (an **orphan**).

**19.** *(Module 6 — Lesson 6.6; Module 7 — Lesson 7.2)*
- Existing rows in the table have no value for the new column, which violates the `NOT NULL` constraint.
- Safe migration approach: add the column as nullable (or with a `server_default`), backfill existing rows with a valid value (such as a placeholder user ID), and then alter the column to `NOT NULL` (using Alembic batch mode in SQLite).

**20.** *(Module 7 — Lesson 7.2)*
- Plain text exposes every user's password immediately if the database leaks.
- A **salt** (unique random value per user) ensures identical passwords produce different hashes and defeats precomputed rainbow tables.
- A **slow** algorithm (`scrypt`) makes brute-force guessing computationally expensive for attackers, whereas SHA-256 is designed to be fast and can be guessed billions of times per second.

**21.** *(Module 7 — Lesson 7.4)*
- An **open redirect** happens when an attacker crafts a link like `/login?next=https://evil.example/` so that after a legitimate login, TaskTrail redirects the user to a phishing site.
- `safe_next_url()` checks that the target is a safe **relative** path on the same site (no scheme like `http:`/`https:`, no netloc/host, and no protocol-relative `//evil.example` or backslash bypass like `/\evil.example`).

**22.** *(Module 8 — Lesson 8.3)*
- `.env` contains real local settings and secrets (such as `SECRET_KEY`); it is **never committed** (listed in `.gitignore`).
- `.env.example` lists the required variable names with placeholder values and **is committed** to Git so teammates (or a fresh clone) know every setting the app expects.

**23.** *(Module 8 — Lesson 8.3)*
- The **existing shell/OS environment variable** wins over `.env` by default (`load_dotenv()` does not overwrite already-set variables).
- This lets production/container environments inject real secrets via environment variables without needing or being overridden by a `.env` file.

**24.** *(Module 9 — Lesson 9.5)*
1. Checking the database proves the project was **not actually deleted** (a buggy route could delete the row and still return `404`, or raise an error after deleting).
2. `db.session.expire_all()` clears SQLAlchemy's in-memory identity map cache so `db.session.get(...)` actually re-queries the database instead of returning a stale cached object.

**25.** *(Module 9 — Lesson 9.2)*
- Coverage measures which lines (and branches) were **executed** during tests, not whether the tests have meaningful `assert`s or actually catch bugs.
- Lowering `fail_under = 80` hides untested code and erodes the safety net; the right fix is to write real tests covering the missing paths (or omit only genuinely non-behavior files like data/setup scripts).
