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

- **[Module 0: Getting Set Up](0-setup/00-setup.md)**
  - [Lesson 0.1: Welcome to the course](0-setup/01-welcome.md)
  - [Lesson 0.2: The terminal, just enough](0-setup/02-terminal.md)
  - [Lesson 0.3: Why use a package manager](0-setup/03-package-manager.md)
  - [Lesson 0.4: Installing Homebrew or Chocolatey](0-setup/04-install-package-manager.md)
  - [Lesson 0.5: Installing Python 3 and VS Code](0-setup/05-python-vs-code.md)
  - [Lesson 0.6: Meet uv](0-setup/06-uv.md)
  - [Lesson 0.7: Your first Python file](0-setup/07-python.md)
  - [Lesson 0.8: Simple shell scripts](0-setup/08-shell.md)
  - [Lesson 0.9: Automating with make](0-setup/09-make.md)
  - [Lesson 0.10: Verify your setup](0-setup/10-verify.md)
- **[Module 1: Git and GitHub](1-git/00-overview.md)**
  - [Lesson 1.1: Git, your project's time machine](1-git/01-git-basics.md)
  - [Lesson 1.2: GitHub, sharing and backing up your work](1-git/02-github.md)
  - [Lesson 1.3: Protecting `main` and working through pull requests](1-git/03-rulesets.md)
  - [Lesson 1.4: Undoing mistakes and exploring history](1-git/04-reversions.md)
  - [Lesson 1.5: Keeping a changelog](1-git/05-changelog.md)
  - [Lesson 1.6: Review and checkpoint](1-git/06-review.md)
- **[Module 2: Your First Flask App](2-flask/00-overview.md)**
  - [Lesson 2.1: How the web works](2-flask/01-web.md)
  - [Lesson 2.2: Your first Flask app](2-flask/02-flask.md)
  - [Lesson 2.3: Routing in depth](2-flask/03-routing.md)
  - [Lesson 2.4: Requests and responses](2-flask/04-request-response.md)
  - [Lesson 2.5: Project structure, configuration and a README](2-flask/05-project-structure.md)
  - [Lesson 2.6: Reading errors and debugging](2-flask/06-errors-debugging.md)
  - [Lesson 2.7: Review and checkpoint](2-flask/07-review.md)
- **[Module 3: Jinja Templates, HTML/CSS and Bootstrap](3-html-jinja-bootstrap/00-overview.md)**
  - [Lesson 3.1: Jinja basics](3-html-jinja-bootstrap/01-jinja-basics.md)
  - [Lesson 3.2: Template inheritance](3-html-jinja-bootstrap/02-templates.md)
  - [Lesson 3.3: HTML and CSS essentials](3-html-jinja-bootstrap/03-html-css.md)
  - [Lesson 3.4: Styling with Bootstrap](3-html-jinja-bootstrap/04-bootstrap.md)
  - [Lesson 3.5: Flash messages and error pages](3-html-jinja-bootstrap/05-flash-error.md)
  - [Lesson 3.6: Build the TaskTrail interface](3-html-jinja-bootstrap/06-interface.md)
  - [Lesson 3.7: Review and checkpoint](3-html-jinja-bootstrap/07-review.md)
- **[Module 4: Forms and Validation](4-forms-validation/00-overview.md)**
  - [Lesson 4.1: HTML forms and POST](4-forms-validation/01-html-forms-and-post.md)
  - [Lesson 4.2: Flask-WTF forms](4-forms-validation/02-wtf-forms.md)
  - [Lesson 4.3: Validation](4-forms-validation/03-validation.md)
  - [Lesson 4.4: Post/Redirect/Get, flash messages and saving data](4-forms-validation/04-post-redirect-get-and-flash.md)
  - [Lesson 4.5: Edit and delete flows](4-forms-validation/05-edit-and-delete.md)
  - [Lesson 4.6: Review and checkpoint](4-forms-validation/06-review.md)
- **[Module 5: SQL Fundamentals](5-databases/00-overview.md)**
  - [Lesson 5.1: Relational concepts](5-databases/01-relational-concepts.md)
  - [Lesson 5.2: SQL basics on SQLite](5-databases/02-sql.md)
  - [Lesson 5.3: Updates, deletes and constraints](5-databases/03-updates-deletes-and-constraints.md)
  - [Lesson 5.4: Joins and aggregation](5-databases/04-joins-and-aggregation.md)
  - [Lesson 5.5: Many-to-many and indexes](5-databases/05-many-to-many-and-indexes.md)
  - [Lesson 5.6: Review and wrap-up](5-databases/06-review.md)
- **[Module 6: SQLAlchemy and Migrations](6-sql-alchemy/00-overview.md)**
  - [Lesson 6.1: From SQL to ORM](6-sql-alchemy/01-from-sql-to-orm.md)
  - [Lesson 6.2: Defining models](6-sql-alchemy/02-defining-models.md)
  - [Lesson 6.3: Creating and querying](6-sql-alchemy/03-creating-and-querying.md)
  - [Lesson 6.4: Relationships](6-sql-alchemy/04-relationships.md)
  - [Lesson 6.5: Many-to-many tags](6-sql-alchemy/05-many-to-many-tags.md)
  - [Lesson 6.6: Migrations with Flask-Migrate](6-sql-alchemy/06-migrations.md)
  - [Lesson 6.7: Wiring CRUD to the database](6-sql-alchemy/07-wiring.md)
  - [Lesson 6.8: Review and checkpoint](6-sql-alchemy/08-review.md)
- **[Module 7: Authentication and Access Control](7-authentication-access-control/00-overview.md)**
  - [Lesson 7.1: Sessions and cookies](7-authentication-access-control/01-sessions-and-cookies.md)
  - [Lesson 7.2: Password hashing and the `User` model](7-authentication-access-control/02-password-hashing-and-the-user-model.md)
  - [Lesson 7.3: Registration and login](7-authentication-access-control/03-registration-and-login.md)
  - [Lesson 7.4: Protecting routes](7-authentication-access-control/04-protecting-routes.md)
  - [Lesson 7.5: Ownership and data scoping](7-authentication-access-control/05-ownership-and-data-scoping.md)
  - [Lesson 7.6: Review and checkpoint](7-authentication-access-control/06-review.md)
- **[Module 8: Application Architecture](8-application-architecture/00-overview.md)**
  - [Lesson 8.1: Blueprints](8-application-architecture/01-blueprints.md)
  - [Lesson 8.2: The application factory](8-application-architecture/02-application-factory.md)
  - [Lesson 8.3: Configuration and secrets](8-application-architecture/03-configuration-and-secrets.md)
  - [Lesson 8.4: Review and wrap-up](8-application-architecture/04-review.md)
- **[Module 9: Testing with pytest](9-pytest/00-overview.md)**
  - [Lesson 9.1: pytest basics](9-pytest/01-pytest-basics.md)
  - [Lesson 9.2: Code coverage](9-pytest/02-code-coverage.md)
  - [Lesson 9.3: The test client and fixtures](9-pytest/03-test-client-and-fixtures.md)
  - [Lesson 9.4: Testing registration and login](9-pytest/04-testing-registration-and-login.md)
  - [Lesson 9.5: Testing CRUD and ownership](9-pytest/05-testing-crud-and-ownership.md)
  - [Lesson 9.6: Linting with ruff](9-pytest/06-linting-with-ruff.md)
  - [Lesson 9.7: Review and checkpoint](9-pytest/07-review.md)
- **[Module 10: Docker, Compose and PostgreSQL](10-docker/00-overview.md)**
  - [Lesson 10.1: Container concepts](10-docker/01-container-concepts.md)
  - [Lesson 10.2: A Dockerfile for TaskTrail](10-docker/02-dockerfile.md)
  - [Lesson 10.3: Run, debug and inspect](10-docker/03-run-debug-and-inspect.md)
  - [Lesson 10.4: Docker Compose](10-docker/04-docker-compose.md)
  - [Lesson 10.5: PostgreSQL in a container](10-docker/05-postgresql.md)
  - [Lesson 10.6: Migrations, seed data and persistence](10-docker/06-migrations-and-persistence.md)
  - [Lesson 10.7: Review and checkpoint](10-docker/07-review.md)
- **[Module 11: Google Cloud foundations](11-google-cloud/00-overview.md)**
  - [Lesson 11.1: The big picture](11-google-cloud/01-big-picture.md)
  - [Lesson 11.2: Projects, billing and APIs](11-google-cloud/02-billing-and-apis.md)
  - [Lesson 11.3: IAM and service accounts](11-google-cloud/03-iam-and-service-accounts.md)
  - [Lesson 11.4: Artifact Registry and Cloud Run](11-google-cloud/04-artifact-registry-and-cloud-run.md)
  - [Lesson 11.5: Cloud SQL and Secret Manager](11-google-cloud/05-cloud-sql-and-secret-manager.md)
  - [Lesson 11.6: Cloud Build and GitHub](11-google-cloud/06-cloud-build-and-github.md)
  - [Lesson 11.7: Setup checklist and handoff](11-google-cloud/07-review.md)
- **[Module 12: Terraform](12-terraform/00-overview.md)**
  - [Lesson 12.1: Infrastructure as code, and your first plan](12-terraform/01-infrastructure-as-code-and-your-first-plan.md)
  - [Lesson 12.2: The Google provider, state in your bucket, and enabling APIs](12-terraform/02-the-google-provider-state-and-apis.md)
- **Appendices**
  - [Appendix A: TaskTrail Specification](../appendices/appendix-a-tasktrail-spec.md)
  - [Appendix B: Install Reference](../appendices/appendix-b-install-reference.md)
  - [Appendix C: The Staged Verify Script](../appendices/appendix-c-verify-script.md)
  - [Appendix D: Troubleshooting](../appendices/appendix-d-troubleshooting.md)
  - [Appendix E: External Resources Reference](../appendices/appendix-e-external-resources.md)
  - [Appendix F: Google Cloud (`gcloud`) US Regions Reference](../appendices/appendix-f-gcp-us-regions.md)
  - [Appendix F: Cloud service map](../appendices/appendix-g-cloud-service-map.md)
  - [Appendix E: Instructor Guide](../appendices/appendix-h-instructor-guide.md)
