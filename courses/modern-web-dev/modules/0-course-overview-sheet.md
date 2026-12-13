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

- **[Module 0: Getting Set Up](0_setup/00-setup.md)**
  - [Lesson 0.1: Welcome to the course](0_setup/01-welcome.md)
  - [Lesson 0.2: The terminal, just enough](0_setup/02-terminal.md)
  - [Lesson 0.3: Why use a package manager](0_setup/03-package_manager.md)
  - [Lesson 0.4: Installing Homebrew or Chocolatey](0_setup/04-install_package_manager.md)
  - [Lesson 0.5: Installing Python 3 and VS Code](0_setup/05-python_vs_code.md)
  - [Lesson 0.6: Meet uv](0_setup/06-uv.md)
  - [Lesson 0.7: Your first Python file](0_setup/07-python.md)
  - [Lesson 0.8: Simple shell scripts](0_setup/08-shell.md)
  - [Lesson 0.9: Automating with make](0_setup/09-make.md)
  - [Lesson 0.10: Verify your setup](0_setup/10-verify.md)
- **[Module 1: Git and GitHub](1_git/00-overview.md)**
  - [Lesson 1.1: Git, your project's time machine](1_git/01-git_basics.md)
  - [Lesson 1.2: GitHub, sharing and backing up your work](1_git/02-github.md)
  - [Lesson 1.3: Protecting `main` and working through pull requests](1_git/03-rulesets.md)
  - [Lesson 1.4: Undoing mistakes and exploring history](1_git/04-reversions.md)
  - [Lesson 1.5: Keeping a changelog](1_git/05-changelog.md)
  - [Lesson 1.6: Review and checkpoint](1_git/06-review.md)
- **[Module 2: Your First Flask App](2_flask/00-overview.md)**
  - [Lesson 2.1: How the web works](2_flask/01-web.md)
  - [Lesson 2.2: Your first Flask app](2_flask/02-flask.md)
  - [Lesson 2.3: Routing in depth](2_flask/03-routing.md)
  - [Lesson 2.4: Requests and responses](2_flask/04-request_response.md)
  - [Lesson 2.5: Project structure, configuration and a README](2_flask/05-project_structure.md)
  - [Lesson 2.6: Reading errors and debugging](2_flask/06-errors_debugging.md)
  - [Lesson 2.7: Review and checkpoint](2_flask/07-review.md)
- **[Module 3: Jinja Templates, HTML/CSS and Bootstrap](3_html_jinja_bootstrap/00-overview.md)**
  - [Lesson 3.1: Jinja basics](3_html_jinja_bootstrap/01-jinja_basics.md)
  - [Lesson 3.2: Template inheritance](3_html_jinja_bootstrap/02-templates.md)
  - [Lesson 3.3: HTML and CSS essentials](3_html_jinja_bootstrap/03-html_css.md)
  - [Lesson 3.4: Styling with Bootstrap](3_html_jinja_bootstrap/04-bootstrap.md)
  - [Lesson 3.5: Flash messages and error pages](3_html_jinja_bootstrap/05-flash_error.md)
  - [Lesson 3.6: Build the TaskTrail interface](3_html_jinja_bootstrap/06-interface.md)
  - [Lesson 3.7: Review and checkpoint](3_html_jinja_bootstrap/07-review.md)
- **[Module 4: Forms and Validation](4_forms_validation/00-overview.md)**
  - [Lesson 4.1: HTML forms and POST](4_forms_validation/01-html_forms_and_post.md)
  - [Lesson 4.2: Flask-WTF forms](4_forms_validation/02-wtf_forms.md)
  - [Lesson 4.3: Validation](4_forms_validation/03-validation.md)
  - [Lesson 4.4: Post/Redirect/Get, flash messages and saving data](4_forms_validation/04-post_redirect_get_and_flash.md)
  - [Lesson 4.5: Edit and delete flows](4_forms_validation/05-edit_and_delete.md)
  - [Lesson 4.6: Review and checkpoint](4_forms_validation/06-review.md)
- **[Module 5: SQL Fundamentals](5_databases/00-overview.md)**
  - [Lesson 5.1: Relational concepts](5_databases/01-relational_concepts.md)
  - [Lesson 5.2: SQL basics on SQLite](5_databases/02-sql.md)
  - [Lesson 5.3: Updates, deletes and constraints](5_databases/03-updates_deletes_and_constraints.md)
  - [Lesson 5.4: Joins and aggregation](5_databases/04-joins_and_aggregation.md)
  - [Lesson 5.5: Many-to-many and indexes](5_databases/05-many_to_many_and_indexes.md)
  - [Lesson 5.6: Review and wrap-up](5_databases/06-review.md)
- **[Module 6: SQLAlchemy and Migrations](6_sql_alchemy/00-overview.md)**
  - [Lesson 6.1: From SQL to ORM](6_sql_alchemy/01-from_sql_to_orm.md)
  - [Lesson 6.2: Defining models](6_sql_alchemy/02-defining_models.md)
  - [Lesson 6.3: Creating and querying](6_sql_alchemy/03-creating_and_querying.md)
  - [Lesson 6.4: Relationships](6_sql_alchemy/04-relationships.md)
  - [Lesson 6.5: Many-to-many tags](6_sql_alchemy/05-many_to_many_tags.md)
  - [Lesson 6.6: Migrations with Flask-Migrate](6_sql_alchemy/06-migrations.md)
  - [Lesson 6.7: Wiring CRUD to the database](6_sql_alchemy/07-wiring.md)
  - [Lesson 6.8: Review and checkpoint](6_sql_alchemy/08-review.md)
- **[Module 7: Authentication and Access Control](7_authentication_access_control/00-overview.md)**
  - [Lesson 7.1: Sessions and cookies](7_authentication_access_control/01-sessions_and_cookies.md)
  - [Lesson 7.2: Password hashing and the `User` model](7_authentication_access_control/02-password_hashing_and_the_user-model.md)
  - [Lesson 7.3: Registration and login](7_authentication_access_control/03-registration_and_login.md)
  - [Lesson 7.4: Protecting routes](7_authentication_access_control/04-protecting_routes.md)
  - [Lesson 7.5: Ownership and data scoping](7_authentication_access_control/05-ownership_and_data_scoping.md)
  - [Lesson 7.6: Review and checkpoint](7_authentication_access_control/06-review.md)
- **[Module 8: Application Architecture](8_application_architecture/00-overview.md)**
  - [Lesson 8.1: Blueprints](8_application_architecture/01-blueprints.md)
  - [Lesson 8.2: The application factory](8_application_architecture/02-application_factory.md)
  - [Lesson 8.3: Configuration and secrets](8_application_architecture/03-configuration_and_secrets.md)
  - [Lesson 8.4: Review and wrap-up](8_application_architecture/04-review.md)
- **[Module 9: Testing with pytest](9_pytest/00-overview.md)**
  - [Lesson 9.1: pytest basics](9_pytest/01-pytest_basics.md)
  - [Lesson 9.2: Code coverage](9_pytest/02-code_coverage.md)
  - [Lesson 9.3: The test client and fixtures](9_pytest/03-test_client_and_fixtures.md)
  - [Lesson 9.4: Testing registration and login](9_pytest/04-testing_registration_and_login.md)
  - [Lesson 9.5: Testing CRUD and ownership](9_pytest/05-testing_crud_and_ownership.md)
  - [Lesson 9.6: Linting with ruff](9_pytest/06-linting_with_ruff.md)
  - [Lesson 9.7: Review and checkpoint](9_pytest/07-review.md)
- **[Module 10: Docker, Compose and PostgreSQL](10_docker/00-overview.md)**
  - [Lesson 10.1: Container concepts](10_docker/01-container_concepts.md)
  - [Lesson 10.2: A Dockerfile for TaskTrail](10_docker/02-dockerfile.md)
  - [Lesson 10.3: Run, debug and inspect](10_docker/03-run_debug_and-inspect.md)
  - [Lesson 10.4: Docker Compose](10_docker/04-docker_compose.md)
  - [Lesson 10.5: PostgreSQL in a container](10_docker/05-postgresql.md)
  - [Lesson 10.6: Migrations, seed data and persistence](10_docker/06-migrations_and_persistence.md)
  - [Lesson 10.7: Review and checkpoint](10_docker/07-review.md)
- **[Module 11: Google Cloud foundations](11_google_cloud/00-overview.md)**
  - [Lesson 11.1: The big picture](11_google_cloud/01-big_picture.md)
  - [Lesson 11.2: Projects, billing and APIs](11_google_cloud/02-billing_and_apis.md)
  - [Lesson 11.3: IAM and service accounts](11_google_cloud/03-iam_and_service_accounts.md)
  - [Lesson 11.4: Artifact Registry and Cloud Run](11_google_cloud/04-artifact_registry_and_cloud_run.md)
  - [Lesson 11.5: Cloud SQL and Secret Manager](11_google_cloud/05-cloud_sql_and_secret_manager.md)
  - [Lesson 11.6: Cloud Build and GitHub](11_google_cloud/06-cloud_build_and_github.md)
  - [Lesson 11.7: Setup checklist and handoff](11_google_cloud/07-review.md)
- **Appendices**
  - [Appendix A: TaskTrail Specification](appendices/appendix-a-tasktrail-spec.md)
  - [Appendix B: Install Reference](appendices/appendix-b-install-reference.md)
  - [Appendix C: The Staged Verify Script](appendices/appendix-c-verify-script.md)
  - [Appendix D: Troubleshooting](appendices/appendix-d-troubleshooting.md)
  - [Appendix E: External Resources Reference](appendices/appendix-e-external-resources.md)
  - [Appendix F: Google Cloud (`gcloud`) US Regions Reference](appendices/appendix-f-gcp-us-regions.md)
