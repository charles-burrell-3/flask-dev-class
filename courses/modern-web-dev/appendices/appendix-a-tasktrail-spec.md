| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix A: TaskTrail Specification

TaskTrail is a multi-user web app where people organize work into projects,
break projects into tasks, and tag and filter those tasks. Each user sees
only their own data. This spec is the single source of truth for every
module.

## Data model

| Model                         | Key fields                                                                         | Relationships                             |
|-------------------------------|------------------------------------------------------------------------------------|-------------------------------------------|
| User                          | id, email (unique), username, password_hash, created_at                            | Has many Projects and Tags                |
| Project                       | id, name, description, created_at, user_id                                         | Belongs to User; has many Tasks           |
| Task                          | id, title, notes, status, priority, due_date, created_at, completed_at, project_id | Belongs to Project; many-to-many with Tag |
| Tag                           | id, name, user_id                                                                  | Belongs to User; many-to-many with Task   |
| task_tags (association table) | task_id, tag_id (together the primary key)                                         | Links Task and Tag                        |

A task has no `user_id` of its own. Its owner is reached through its
project, so the owner is stored in one place only.

### Rules the database enforces

| Table     | Rules                                                                                                                                                                                                                                     |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| users     | `email` unique and required; `username` 1 to 30 characters; `password_hash` required (never the password itself)                                                                                                                          |
| projects  | `name` 1 to 80 characters; `description` optional, up to 500 characters; `user_id` required, deleting a user deletes their projects                                                                                                       |
| tasks     | `title` 1 to 100 characters; `status` is `todo`, `in_progress` or `done` (default `todo`); `priority` is 1 to 3 (default 2); `due_date`, `notes` and `completed_at` optional; `project_id` required, deleting a project deletes its tasks |
| tags      | `name` 1 to 30 characters; the pair (`user_id`, `name`) is unique, so two users may each have an `urgent` tag; deleting a user deletes their tags                                                                                         |
| task_tags | The pair (`task_id`, `tag_id`) is the primary key, so a task cannot get the same tag twice; deleting either side deletes the link                                                                                                         |

SQLite only enforces foreign keys when `PRAGMA foreign_keys = ON` is run on
every connection. The app does this in `models.py`.

One rule the database cannot enforce: a task must only receive tags that
belong to its owner. The application enforces it (lesson 7.5).

### Names used in the code

| Where         | Name                          | Notes                                                         |
|---------------|-------------------------------|---------------------------------------------------------------|
| Model         | `Task.due_date`               | A real `date`. The forms call the same field `due`            |
| Model         | `Task.completed_at`           | Set when a task becomes `done`, cleared when it leaves `done` |
| Models        | `created_at`                  | Filled in by the database (`CURRENT_TIMESTAMP`, UTC)          |
| Status values | `todo`, `in_progress`, `done` | Used identically in forms, templates and the database         |

## Routes

| Area         | Routes                                                                                                     | Notes                                                                                                                                                                                |
|--------------|------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Public       | `/`, `/about`, `/register`, `/login`                                                                       | Landing page explains the app                                                                                                                                                        |
| Logout       | `/logout`                                                                                                  | `POST` only, with a CSRF token                                                                                                                                                       |
| Projects     | `/projects`, `/projects/new`, `/projects/<id>`, `/projects/<id>/edit`, `/projects/<id>/delete`             | List, create, detail, edit, delete                                                                                                                                                   |
| Tasks        | `/projects/<id>/tasks/new`, `/projects/<id>/tasks/<task_id>/edit`, `/projects/<id>/tasks/<task_id>/delete` | Tasks are always reached through their project                                                                                                                                       |
| Final sprint | `/projects/<id>/tasks/<task_id>/toggle`, `/tags`, `/dashboard`                                             | Toggle (`POST`) marks done or not done; tags page creates, renames and deletes tags, with a tag picker on the task form; dashboard shows overdue, due this week and counts by status |

Every `delete` route answers `GET` with a confirmation page and `POST` with
the deletion. Every form is protected against CSRF.

Every route except the public ones and `/logout` requires a login. Any route
that touches another user's project, task or tag returns a 404, the same
response as for something that does not exist.

The tag model, relationships and association table exist from Module 6, and
tags can be attached in code from Module 7, but there are no tag pages until
the final sprint.

## Make targets

| Target         | Added in | What it does                                                                                                |
|----------------|----------|-------------------------------------------------------------------------------------------------------------|
| `make run`     | Module 2 | Starts the app on port 8000                                                                                 |
| `make check`   | Module 0 | Runs the verify script for the current module's stage. Each module updates the stage number in the Makefile |
| `make upgrade` | Module 6 | Applies any database migrations that have not been applied                                                  |
| `make seed`    | Module 6 | Replaces the data with the sample users and projects                                                        |

Later modules add their own targets, and the README lists them all.

## What must work at each checkpoint

| Branch           | Requirements                                                                                                                                                                                                                                                                                                                               |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| (Module 0)       | Verified environment: stage 0 verify script passes, `make check` works, notes written. No Git yet                                                                                                                                                                                                                                          |
| `checkpoint-01`  | Public repo on GitHub with a `.gitignore`; an active ruleset protecting `main` (pull request required, no bypass); a merged, self-reviewed pull request; a tag; stage 1 verify script passes                                                                                                                                               |
| `checkpoint-02`  | Flask app in `src/tasktrail` runs on port 8000, with `tests/` beside `src`; several routes respond; README has name, author, contact, description, installation and `make` targets                                                                                                                                                         |
| `checkpoint-03`  | Base template with navbar and flash area; project and task pages from sample data; Bootstrap styling                                                                                                                                                                                                                                       |
| `checkpoint-04`  | Validated create, edit and delete forms for projects and tasks on in-memory data, protected by CSRF tokens                                                                                                                                                                                                                                 |
| (Module 5)       | No tag. `docs/er-diagram.md` and the `sql/` scripts (build, queries, constraints, joins, tags and indexes) merged through a pull request; stage 5 verify script passes                                                                                                                                                                     |
| `checkpoint-06a` | Project and Task models with a relationship, a seed command, SQL echo; tables built with `create_all()`; the pages still use in-memory data                                                                                                                                                                                                |
| `checkpoint-06`  | SQLite database; Project, Task and Tag models with relationships; full create, edit and delete for projects and tasks against the database; two migrations; seed command; README with getting-started steps                                                                                                                                |
| `checkpoint-07`  | User model and a third migration; registration, login and logout; hashed passwords; `login_required` on every private route; safe `next` redirect; every query scoped to the current user; `docs/security-holes.md`; sample accounts in the README                                                                                         |
| `checkpoint-09`  | App factory, blueprints, configuration from environment variables, pytest suite covering auth, one CRUD flow and an ownership check, with at least 80% code coverage enforced, and ruff reporting no problems                                                                                                                              |
| `checkpoint-10`  | Dockerfile, Compose file with app and PostgreSQL, migrations run in the container, `.dockerignore`, `.env.example`                                                                                                                                                                                                                         |
| `checkpoint-11`  | Google Cloud foundations ready for Terraform: project, billing and budget alert, `gcloud` signed in, bootstrap APIs, Cloud Build GitHub connection and linked repository, private state bucket; `docs/architecture.md` with diagram, `docs/iam-plan.md`, `docs/data-and-secrets.md` and `docs/gcp-setup.md`; stage 11 verify script passes |
| `checkpoint-12`  | Terraform configuration that provisions the Google Cloud stack (APIs, service accounts, Artifact Registry, Cloud SQL, secrets, Cloud Run, Cloud Build trigger) with state in the private bucket; state and variable files ignored by Git                                                                                                   |
| `checkpoint-13`  | Live on Cloud Run behind a production server, database migrated, secrets held in Secret Manager, deployed by a Cloud Build trigger on merge to `main`                                                                                                                                                                                      |
| `checkpoint-14`  | Final sprint features complete and deployed: the task toggle, tags with filtering by tag, status and priority, title search, overdue highlighting, the dashboard, custom 404 and 500 pages, and a README with local, Docker and Terraform setup                                                                                            |
| `final`          | The admin capstone complete and deployed: everything in the capstone requirements below, with passing tests (coverage still at least 80%), a polished README, and the demo given                                                                                                                                                           |

## Final sprint requirements

- Tags on tasks, with filtering by tag, status and priority
- One-click task toggle: mark a task done or not done from the task list, with the completed time set and cleared to match
- Search tasks by title
- Overdue highlighting and the dashboard page
- Ownership tests: user A cannot read or change user B's data
- Custom 404 and 500 pages
- README with setup instructions for local, Docker and Terraform use

Stretch goals: pagination, CSV export, the task toggle without a page reload
(HTMX), a GitHub Actions workflow that runs the tests.

## Capstone requirements: the admin role

Until now every user sees only their own data. The capstone adds one
exception, an **administrator**, and the work is mostly about making that
exception safe.

**What an admin can do**

- See a list of every user
- Read, create, edit and delete any user's projects, tasks and tags
- Edit any user, including promoting a user to admin and demoting an admin

**What must stay true**

- A regular user is unchanged. Anything of another user's still answers `404`.
- Admin-only pages answer `404` to regular users, and send anonymous visitors
  to the login page. Nothing reveals that the pages exist.
- The role can **never** be set from a form a user can reach. Registration
  and every other form ignore an `is_admin` value if one is posted.
- The first admin is created from the command line, by a command whose
  password is typed at a prompt. No admin password is ever committed or left
  in a file or in the command history.
- The **last remaining admin** can't be demoted or deleted, so the system
  can never be left with nobody in charge.
- A page being shown to an admin for someone else's data says so, clearly.
- Every admin action that changes data is written to the application log with
  the admin's id, what was changed and when.
- Every admin route is covered by tests, and the ownership tests from Module 9
  still pass unchanged.

**What must ship**

- A migration for the new column, applied to Cloud SQL by the pipeline
- The first production admin created by a documented method that keeps the
  password out of Git
- The change merged to `main`, built by the Cloud Build trigger, and checked
  with the smoke test from Module 13

Stretch goals: a separate audit-log table, an admin dashboard with totals, and
blocking (rather than deleting) a user.

## Grading rubric (100 points)

| Category                                                                  | Points |
|---------------------------------------------------------------------------|--------|
| Required features work on the live site                                   | 25     |
| Data model and SQLAlchemy usage (relationships, migrations)               | 15     |
| Authentication and access control                                         | 15     |
| Tests (passing, meaningful coverage of key routes)                        | 10     |
| Docker setup (builds and runs from a fresh clone)                         | 10     |
| Terraform configuration (plans and applies cleanly, no secrets committed) | 5      |
| Git hygiene (regular commits, clear messages, no secrets committed)       | 10     |
| Code quality and README                                                   | 5      |
| Oral walkthrough                                                          | 5      |

Docker and Terraform lines are graded by cloning the student's repository
into an empty folder and following only its README.

The admin role (Module 15) is graded under *Required features work on the live
site* and *Authentication and access control*. The point totals stay the same.

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
