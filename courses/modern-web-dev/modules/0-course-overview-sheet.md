# Modern Web Application and Deployment

**Course overview and instructor welcome**

## Purpose of this course

This is a self-paced course that takes you from an empty folder to a real web application that is tested, packaged in a container, and running online. You don't just read about modern web development. You build one project from start to finish, in small steps, and you can stop and pick it up again whenever you like.

## What you will build

**TaskTrail** is a multi-user task tracker. Each person signs up, logs in, and manages their own projects and tasks, with tags to organize them. Users only ever see their own data. It's small enough to finish, and it has the same moving parts as the apps you'll meet at work: accounts, a database, forms, security, tests and deployment.

## What you will learn

- **Python 3 and Flask:** routes, templates (Jinja) and forms
- **Databases:** SQL, then SQLAlchemy and migrations
- **Security basics:** password hashing, sessions, protecting routes and keeping data private
- **Application structure:** blueprints, the application factory, configuration and secrets
- **Testing:** automated tests that prove the app still works
- **Git and GitHub:** version control from the first lesson, with branches and pull requests
- **Docker:** running the same app anywhere
- **Terraform:** describing infrastructure as code
- **Deployment:** putting TaskTrail on the internet

## How the course works

The course is divided into modules, and each module into short lessons. Every lesson follows the same pattern: what you'll learn, the steps, an "If something goes wrong" table, a "Check yourself" list, and a note on what's next. You work at your own pace, on macOS (Terminal) or Windows (PowerShell).

## Your instructor
<img src="../../../shared/images/cafe_dumonde.jpeg" alt="Alt text" width="300" />

**Charles Burrell** is a US Navy veteran with a degree in Informatics from the University of Washington. Over 20 years he has worked at more than half a dozen companies, and he built this course to share what he has learned along the way.

## Getting help

Stuck? Please ask. Everyone gets stuck, and a good question is the fastest way out.

- **Email:** deltafront@gmail.com
- **Discord:** https://discord.gg/3H8EXZNKn (discuss issues and ask for help)

### Discord ground rules

1. **Paste the full error.** Copy the whole message from your terminal, not just the last line, so we can see what happened.
2. **Be helpful.** Answer what you can, and be kind. You were a beginner once, too.

## Table of Contents

- **[Module 00: Getting Set Up](0-setup/00-setup.md)**
  - [Lesson 01: Welcome to the course](0-setup/01-welcome-to-the-course.md)
  - [Lesson 02: The terminal, just enough](0-setup/02-the-terminal-just-enough.md)
  - [Lesson 03: Why use a package manager](0-setup/03-why-use-a-package-manager.md)
  - [Lesson 04: Installing Homebrew or Chocolatey](0-setup/04-installing-homebrew-or-chocolatey.md)
  - [Lesson 05: Installing Python 3 and VS Code](0-setup/05-installing-python-3-and-vs-code.md)
  - [Lesson 06: Meet uv](0-setup/06-meet-uv.md)
  - [Lesson 07: Your first Python file](0-setup/07-your-first-python-file.md)
  - [Lesson 08: Simple shell scripts](0-setup/08-simple-shell-scripts.md)
  - [Lesson 09: Automating with make](0-setup/09-automating-with-make.md)
  - [Lesson 10: Verify your setup](0-setup/10-verify-your-setup.md)
- **[Module 01: Git and GitHub](1-git/00-overview.md)**
  - [Lesson 01: Git, your project's time machine](1-git/01-git-your-projects-time-machine.md)
  - [Lesson 02: GitHub, sharing and backing up your work](1-git/02-github-sharing-and-backing-up-your-work.md)
  - [Lesson 03: Protecting `main` and working through pull requests](1-git/03-protecting-main-and-working-through-pull-requests.md)
  - [Lesson 04: Undoing mistakes and exploring history](1-git/04-undoing-mistakes-and-exploring-history.md)
  - [Lesson 05: Keeping a changelog](1-git/05-keeping-a-changelog.md)
  - [Lesson 06: Review and checkpoint](1-git/06-review.md)
- **[Module 02: Your First Flask App](2-flask/00-overview.md)**
  - [Lesson 01: How the web works](2-flask/01-how-the-web-works.md)
  - [Lesson 02: Your first Flask app](2-flask/02-your-first-flask-app.md)
  - [Lesson 03: Routing in depth](2-flask/03-routing-in-depth.md)
  - [Lesson 04: Requests and responses](2-flask/04-requests-and-responses.md)
  - [Lesson 05: Project structure, configuration and a README](2-flask/05-project-structure-configuration-and-a-readme.md)
  - [Lesson 06: Reading errors and debugging](2-flask/06-reading-errors-and-debugging.md)
  - [Lesson 07: Review and checkpoint](2-flask/07-review.md)
- **[Module 03: Jinja Templates, HTML/CSS and Bootstrap](3-html-jinja-bootstrap/00-overview.md)**
  - [Lesson 01: Jinja basics](3-html-jinja-bootstrap/01-jinja-basics.md)
  - [Lesson 02: Template inheritance](3-html-jinja-bootstrap/02-template-inheritance.md)
  - [Lesson 03: HTML and CSS essentials](3-html-jinja-bootstrap/03-html-and-css-essentials.md)
  - [Lesson 04: Styling with Bootstrap](3-html-jinja-bootstrap/04-styling-with-bootstrap.md)
  - [Lesson 05: Flash messages and error pages](3-html-jinja-bootstrap/05-flash-messages-and-error-pages.md)
  - [Lesson 06: Build the TaskTrail interface](3-html-jinja-bootstrap/06-build-the-tasktrail-interface.md)
  - [Lesson 07: Review and checkpoint](3-html-jinja-bootstrap/07-review.md)
- **[Module 04: Forms and Validation](4-forms-validation/00-overview.md)**
  - [Lesson 01: HTML forms and POST](4-forms-validation/01-html-forms-and-post.md)
  - [Lesson 02: Flask-WTF forms](4-forms-validation/02-flask-wtf-forms.md)
  - [Lesson 03: Validation](4-forms-validation/03-validation.md)
  - [Lesson 04: Post/Redirect/Get, flash messages and saving data](4-forms-validation/04-post-redirect-get-flash-messages-and-saving-data.md)
  - [Lesson 05: Edit and delete flows](4-forms-validation/05-edit-and-delete-flows.md)
  - [Lesson 06: Review and checkpoint](4-forms-validation/06-review.md)
- **[Module 05: SQL Fundamentals](5-databases/00-overview.md)**
  - [Lesson 01: Relational concepts](5-databases/01-relational-concepts.md)
  - [Lesson 02: SQL basics on SQLite](5-databases/02-sql-basics-on-sqlite.md)
  - [Lesson 03: Updates, deletes and constraints](5-databases/03-updates-deletes-and-constraints.md)
  - [Lesson 04: Joins and aggregation](5-databases/04-joins-and-aggregation.md)
  - [Lesson 05: Many-to-many and indexes](5-databases/05-many-to-many-and-indexes.md)
  - [Lesson 06: Review and wrap-up](5-databases/06-review.md)
- **[Module 06: SQLAlchemy and Migrations](6-sql-alchemy/00-overview.md)**
  - [Lesson 01: From SQL to ORM](6-sql-alchemy/01-from-sql-to-orm.md)
  - [Lesson 02: Defining models](6-sql-alchemy/02-defining-models.md)
  - [Lesson 03: Creating and querying](6-sql-alchemy/03-creating-and-querying.md)
  - [Lesson 04: Relationships](6-sql-alchemy/04-relationships.md)
  - [Lesson 05: Many-to-many tags](6-sql-alchemy/05-many-to-many-tags.md)
  - [Lesson 06: Migrations with Flask-Migrate](6-sql-alchemy/06-migrations-with-flask-migrate.md)
  - [Lesson 07: Wiring CRUD to the database](6-sql-alchemy/07-wiring-crud-to-the-database.md)
  - [Lesson 08: Review and checkpoint](6-sql-alchemy/08-review.md)
- **[Module 07: Authentication and Access Control](7-authentication-access-control/00-overview.md)**
  - [Lesson 01: Sessions and cookies](7-authentication-access-control/01-sessions-and-cookies.md)
  - [Lesson 02: Password hashing and the `User` model](7-authentication-access-control/02-password-hashing-and-the-user-model.md)
  - [Lesson 03: Registration and login](7-authentication-access-control/03-registration-and-login.md)
  - [Lesson 04: Protecting routes](7-authentication-access-control/04-protecting-routes.md)
  - [Lesson 05: Ownership and data scoping](7-authentication-access-control/05-ownership-and-data-scoping.md)
  - [Lesson 06: Review and checkpoint](7-authentication-access-control/06-review.md)
- **[Module 08: Application Architecture](8-application-architecture/00-overview.md)**
  - [Lesson 01: Blueprints](8-application-architecture/01-blueprints.md)
  - [Lesson 02: The application factory](8-application-architecture/02-the-application-factory.md)
  - [Lesson 03: Configuration and secrets](8-application-architecture/03-configuration-and-secrets.md)
  - [Lesson 04: Review and wrap-up](8-application-architecture/04-review.md)
- **[Module 09: Testing with pytest](9-pytest/00-overview.md)**
  - [Lesson 01: pytest basics](9-pytest/01-pytest-basics.md)
  - [Lesson 02: Code coverage](9-pytest/02-code-coverage.md)
  - [Lesson 03: The test client and fixtures](9-pytest/03-the-test-client-and-fixtures.md)
  - [Lesson 04: Testing registration and login](9-pytest/04-testing-registration-and-login.md)
  - [Lesson 05: Testing CRUD and ownership](9-pytest/05-testing-crud-and-ownership.md)
  - [Lesson 06: Linting with ruff](9-pytest/06-linting-with-ruff.md)
  - [Lesson 07: Review and checkpoint](9-pytest/07-review.md)
- **[Module 10: Docker, Compose and PostgreSQL](10-docker/00-overview.md)**
  - [Lesson 01: Container concepts](10-docker/01-container-concepts.md)
  - [Lesson 02: A Dockerfile for TaskTrail](10-docker/02-a-dockerfile-for-tasktrail.md)
  - [Lesson 03: Run, debug and inspect](10-docker/03-run-debug-and-inspect.md)
  - [Lesson 04: Docker Compose](10-docker/04-docker-compose.md)
  - [Lesson 05: PostgreSQL in a container](10-docker/05-postgresql-in-a-container.md)
  - [Lesson 06: Migrations, seed data and persistence](10-docker/06-migrations-seed-data-and-persistence.md)
  - [Lesson 07: Review and checkpoint](10-docker/07-review.md)
- **[Module 11: Google Cloud foundations](11-google-cloud/00-overview.md)**
  - [Lesson 01: The big picture](11-google-cloud/01-the-big-picture.md)
  - [Lesson 02: Projects, billing and APIs](11-google-cloud/02-projects-billing-and-apis.md)
  - [Lesson 03: IAM and service accounts](11-google-cloud/03-iam-and-service-accounts.md)
  - [Lesson 04: Artifact Registry and Cloud Run](11-google-cloud/04-artifact-registry-and-cloud-run.md)
  - [Lesson 05: Cloud SQL and Secret Manager](11-google-cloud/05-cloud-sql-and-secret-manager.md)
  - [Lesson 06: Cloud Build and GitHub](11-google-cloud/06-cloud-build-and-github.md)
  - [Lesson 07: Setup checklist and handoff](11-google-cloud/07-review.md)
- **[Module 12: Terraform](12-terraform/00-overview.md)**
  - [Lesson 01: Infrastructure as code, and your first plan](12-terraform/01-infrastructure-as-code-and-your-first-plan.md)
  - [Lesson 02: The Google provider, state in your bucket, and enabling APIs](12-terraform/02-the-google-provider-state-in-your-bucket-and-enabling-apis.md)
- **Appendices**
  - [Appendix A: TaskTrail Specification](../appendices/appendix-a-tasktrail-spec.md)
  - [Appendix B: Install Reference](../appendices/appendix-b-install-reference.md)
  - [Appendix C: The Staged Verify Script](../appendices/appendix-c-verify-script.md)
  - [Appendix D: Troubleshooting](../appendices/appendix-d-troubleshooting.md)
  - [Appendix E: External Resources Reference](../appendices/appendix-e-external-resources.md)
  - [Appendix F: Google Cloud (`gcloud`) US Regions Reference](../appendices/appendix-f-gcp-us-regions.md)
  - [Appendix F: Cloud service map](../appendices/appendix-g-cloud-service-map.md)
  - [Appendix E: Instructor Guide](../appendices/appendix-h-instructor-guide.md)
