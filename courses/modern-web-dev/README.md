# Modern Web Application and Deployment

[![Discord](https://img.shields.io/badge/Discord-Join%20Course%20Community-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/3H8EXZNKn)
![Modules](https://img.shields.io/badge/Modules-0--11%20Available-2EA44F?style=for-the-badge)
![Platforms](https://img.shields.io/badge/Platforms-macOS%20%7C%20Windows-lightgrey?style=for-the-badge)

![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Ruff](https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![uv](https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)

A self-paced, hands-on course that takes you from an empty folder to a tested, containerized, multi-user web application (**TaskTrail**) ready for deployment. You build one real project from start to finish in small, guided steps on macOS (Terminal) or Windows (PowerShell).

Start here: **[Course Overview & Full Table of Contents](modules/0-course-overview-sheet.md)**

## Course Modules (So Far)

| Module                                                             | Title                                   | Summary                                                                                                                                                                                                                         |
|--------------------------------------------------------------------|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Module 0](modules/0_setup/00-setup.md)                            | Getting Set Up                          | Orient to the course, learn terminal basics, install a package manager (Homebrew or Chocolatey), Python 3, VS Code, `uv`, and `make`, and verify your setup with `verify_env.py`.                                               |
| [Module 1](modules/1_git/00-overview.md)                           | Git and GitHub                          | Install Git and `gh`, publish your repository to GitHub, protect `main` with a branch ruleset, practice branches, pull requests, and safe reverts, maintain `CHANGELOG.md`, and push annotated checkpoint tags.                 |
| [Module 2](modules/2_flask/00-overview.md)                         | Your First Flask App                    | Learn how HTTP requests and responses work, install Flask, build initial routes, organize the `src/tasktrail` layout with a README, and practice reading tracebacks and debugging errors.                                       |
| [Module 3](modules/3_html_jinja_bootstrap/00-overview.md)          | Jinja Templates, HTML/CSS and Bootstrap | Replace plain-text responses with Jinja templates, shared layouts, HTML/CSS fundamentals, responsive Bootstrap 5.3 components, flash messages, and custom error pages.                                                          |
| [Module 4](modules/4_forms_validation/00-overview.md)              | Forms and Validation                    | Build create, edit, and delete flows for projects and tasks using HTML forms, Flask-WTF, CSRF protection, input validation, and the Post/Redirect/Get pattern.                                                                  |
| [Module 5](modules/5_databases/00-overview.md)                     | SQL Fundamentals                        | Design TaskTrail's relational schema (ER diagram) and write SQL by hand in SQLite: tables, constraints, `UPDATE`/`DELETE`, `JOIN`s, `GROUP BY`, many-to-many join tables, and indexes.                                          |
| [Module 6](modules/6_sql_alchemy/00-overview.md)                   | SQLAlchemy and Migrations               | Move TaskTrail from in-memory lists to persistent SQLite storage using SQLAlchemy 2.0 models, one-to-many and many-to-many relationships, Flask-Migrate schema migrations, and a seed script.                                   |
| [Module 7](modules/7_authentication_access_control/00-overview.md) | Authentication and Access Control       | Implement sessions and cookies, salted password hashing, a `User` model, registration/login/logout with Flask-Login, route protection, and strict per-user ownership scoping to prevent IDOR and open redirects.                |
| [Module 8](modules/8_application_architecture/00-overview.md)      | Application Architecture                | Refactor TaskTrail into modular Flask blueprints (`main`, `auth`, `projects`, `tasks`), adopt the `create_app()` application factory, and move configuration and secrets out of code into environment variables and `.env`.     |
| [Module 9](modules/9_pytest/00-overview.md)                        | Testing with pytest                     | Build an automated `pytest` suite with isolated in-memory database fixtures, test auth/CRUD/ownership flows, enforce an 80% code coverage gate with `pytest-cov`, lint with `ruff`, and automate checks via `pre-commit` hooks. |
| [Module 10](modules/10_docker/00-overview.md)                      | Docker, Compose and PostgreSQL          | Package TaskTrail with a `Dockerfile` and `.dockerignore`, run and debug containers, orchestrate the app and PostgreSQL together with Docker Compose and persistent volumes, and verify everything from a fresh clone.          |
| [Module 11](modules/11_google_cloud/00-overview.md)                | Google Cloud Deployment                 | Set up a Google Cloud project with billing and APIs, configure IAM and service accounts, push container images to Artifact Registry, and deploy TaskTrail to Cloud Run.                                                         |

*Upcoming:* Remaining Module 11 lessons and Module 12.

## Reference Appendices

- [Appendix A: TaskTrail Specification](modules/appendices/appendix-a-tasktrail-spec.md)
- [Appendix B: Install Reference](modules/appendices/appendix-b-install-reference.md)
- [Appendix C: The Staged Verify Script](modules/appendices/appendix-c-verify-script.md)
- [Appendix D: Troubleshooting Guide](modules/appendices/appendix-d-troubleshooting.md)
- [Appendix E: External Resources Reference](modules/appendices/appendix-e-external-resources.md)
- [Appendix F: Google Cloud (`gcloud`) US Regions Reference](modules/appendices/appendix-f-gcp-us-regions.md)

## Instructor & Contact Information

**Charles Burrell** is a US Navy veteran with a degree in Informatics from the University of Washington. Over 20 years he has worked at more than half a dozen companies, and he built this course to share what he has learned along the way.

- **Email:** [deltafront@gmail.com](mailto:deltafront@gmail.com)
- **Discord:** [https://discord.gg/3H8EXZNKn](https://discord.gg/3H8EXZNKn) (discuss issues and ask for help)
