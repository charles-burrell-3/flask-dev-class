| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix E: Instructor Guide

> Note: the course is now written for self-paced study. This appendix is
> for anyone running a cohort around it, and still needs revising for that.

## Before the course starts

Build and test these yourself on both a Mac and a Windows machine.

- [ ] Reference repository with every branch listed below
- [ ] The starter repository: `.gitignore`, `README.md` template,
      `verify_env.py`, `pyproject.toml` with the `[build-system]` block
- [ ] A run-through of Module 0 on a clean Mac and a clean Windows machine,
      noting any package that has been renamed
- [ ] Seed script that loads identical sample users, projects, tasks and
      tags
- [ ] Broken projects for the deliberate-breakage labs (Modules 2, 5, 6, 10
      and 11)
- [ ] The hosting platform chosen, and Module 12 completed for it
- [ ] Module 0 sign-off sheet printed

## Reference repository

| Branch           | State of the app                                                               |
|------------------|--------------------------------------------------------------------------------|
| `starter`        | Verify script, `.gitignore`, README template                                   |
| `checkpoint-01`  | Student repo after Module 1: `.gitignore`, merged pull request, tag            |
| `checkpoint-02`  | Flask app in `src/tasktrail`, `tests/` beside `src`, README with all six parts |
| `checkpoint-03`  | Base template, Bootstrap, pages from sample data                               |
| `checkpoint-04`  | Validated forms on in-memory data                                              |
| `checkpoint-06a` | Models and relationships, before migrations                                    |
| `checkpoint-06`  | Database-backed CRUD with at least two migrations                              |
| `checkpoint-07`  | Registration, login, per-user data                                             |
| `checkpoint-09`  | Blueprints, app factory, config, passing tests                                 |
| `checkpoint-10a` | Working Dockerfile                                                             |
| `checkpoint-10`  | Compose with PostgreSQL, tested from a fresh clone                             |
| `checkpoint-11`  | Terraform for the local stack                                                  |
| `checkpoint-12`  | Deployed                                                                       |
| `final`          | Full spec                                                                      |

## Module 0 sign-off sheet

The instructor initials each line. No one starts Module 1 until all lines
are initialed.

- [ ] Homebrew or Chocolatey installed and answering `--version`
- [ ] `make check` (stage 0) passes, run in front of an
      instructor
- [ ] Student can run a script with `uv run` and a target with `make`
- [ ] Student can name which terminal they are using

## Assessment cadence

| When               | What                                          | Purpose                                                        |
|--------------------|-----------------------------------------------|----------------------------------------------------------------|
| Every session      | Green check and exit ticket                   | Catch environment drift and misunderstandings                  |
| End of each module | Checkpoint compared with the reference branch | Confirm the app is where it should be; trigger catch-up if not |
| Module 0           | Sign-off                                      | Nobody continues with a broken setup                           |
| After Module 4     | Short code walkthrough with an instructor     | Check routes, templates and forms before the dense modules     |
| Modules 10 and 11  | Fresh-clone test with a partner               | Prove the work reproduces on another machine                   |
| Final              | Demo day and the rubric in Appendix A         | Final grade                                                    |

## Running just-in-time installs well

- Start each module with the install step, and have students run the
  stage's verify script before the demo begins.
- Never let a student continue past a failed install. Pair them with a
  neighbor or an instructor immediately.
- Remind students to reopen the terminal after installing a program, so the
  new command is on their PATH.
- Have students commit `pyproject.toml` and `uv.lock` after every `uv add`,
  so the repo always matches the environment.

## Dense areas to protect

- **Module 6 (SQLAlchemy):** schedule a catch-up window after relationships.
- **Module 7, ownership lesson:** the most valuable security lesson in the
  course. Do not let it be squeezed.
- **Module 10 (Docker):** the Docker Desktop install is the single biggest
  source of setup trouble. Have an instructor available for the first
  launch.
- **Module 13:** the tightest module for time. If the cohort is behind, cut
  the dashboard and keep the ownership tests.

## Planned structure for Modules 13 to 16

These are the instructor's decisions so far. Lesson lists for Modules 13 to 16
are still to be written, and the names below are working titles.

| Module | Topic                                                                                                                                                        | Ends with       |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| 13     | Deployment: apply the infrastructure, a production server, migrate Cloud SQL, deploy the real image through Cloud Build                                      | `checkpoint-13` |
| 14     | Final sprint: task toggle, tags with filtering, the dashboard                                                                                                | `checkpoint-14` |
| 15     | Capstone: the admin role. Spec and threat model, data model and first-admin command, the authorization layer, admin pages, tests, shipping it, then demo day | `final`         |
| 16     | Wrap-up: teardown and cost check, whole-course review, next steps (including the AWS and Azure map in Appendix F), feedback                                  | None            |

**The capstone's idea.** Everything so far taught students to *refuse* access to
other people's data. The admin role is the one place that rule has an exception,
so it exercises authorization, migrations, tests, deployment and security
thinking together. Expect the hard part to be the guard rails (the last-admin
rule, the role never being settable from a form) and not the pages.

**Demo day** moves from the old final-sprint draft to the end of Module 15: a
short oral walkthrough scored against the rubric in Appendix A, plus fresh-clone
checks on a sample of repositories.

**The final cloud teardown** moves to Module 16, so that students destroy their
resources only after they've been scored. Leave time for it. Unused cloud
resources cost money.

## Open items

- [ ] Hosting platform, and the matching Terraform provider
- [ ] Hours for each module
- [ ] In-person or remote delivery, and instructor-to-student ratio
- [ ] Docker Desktop licensing check for the delivering organization
- [ ] Whether to teach OpenTofu alongside Terraform

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
