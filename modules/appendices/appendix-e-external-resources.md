| [← Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------:|

# Appendix E: External Resources Reference

A taxonomic directory of the external websites, documentation, tools, libraries,
and CDN links referenced across the course. Resources are grouped by category,
with the module(s) where each is introduced or used.

## Course Community & Support

| Resource       | Link                                                 | Used in         | Notes                                                 |
|----------------|------------------------------------------------------|-----------------|-------------------------------------------------------|
| Course Discord | [discord.gg/3H8EXZNKn](https://discord.gg/3H8EXZNKn) | Course Overview | Ask questions, share errors, and help fellow learners |

## Package Managers & Developer Environment

| Resource                 | Link                                                                                        | Used in               | Notes                                                                                                        |
|--------------------------|---------------------------------------------------------------------------------------------|-----------------------|--------------------------------------------------------------------------------------------------------------|
| Homebrew                 | [brew.sh](https://brew.sh/)                                                                 | Module 0, Appendix B  | macOS package manager ([install script](https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)) |
| Chocolatey               | [chocolatey.org](https://chocolatey.org/)                                                   | Module 0, Appendix B  | Windows package manager ([install script](https://community.chocolatey.org/install.ps1))                     |
| Python 3                 | [docs.python.org/3](https://docs.python.org/3/)                                             | Module 0 onward       | Core language and standard library documentation ([python.org](https://www.python.org/))                     |
| uv                       | [docs.astral.sh/uv](https://docs.astral.sh/uv/)                                             | Module 0 onward       | Python environment and dependency manager (`pyproject.toml` and `uv.lock`)                                   |
| Visual Studio Code       | [code.visualstudio.com](https://code.visualstudio.com/)                                     | Module 0 onward       | Primary code editor                                                                                          |
| VS Code Python Extension | [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-python.python) | Module 0              | Microsoft Python language support for VS Code                                                                |
| GNU Make                 | [gnu.org/software/make](https://www.gnu.org/software/make/manual/make.html)                 | Module 0 onward       | Task runner for project shortcuts in `Makefile`                                                              |
| Rich                     | [rich.readthedocs.io](https://rich.readthedocs.io/)                                         | Module 0              | Terminal formatting library used in Lesson 0.6's `uv` practice project                                       |
| WSL 2                    | [learn.microsoft.com/windows/wsl](https://learn.microsoft.com/en-us/windows/wsl/)           | Module 10, Appendix B | Windows Subsystem for Linux layer used internally by Docker Desktop                                          |

## Version Control & Collaboration

| Resource          | Link                                                                                                                                                      | Used in         | Notes                                                                                                                      |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|----------------------------------------------------------------------------------------------------------------------------|
| Git               | [git-scm.com/doc](https://git-scm.com/doc)                                                                                                                | Module 1 onward | Distributed version control system                                                                                         |
| GitHub            | [github.com](https://github.com/)                                                                                                                         | Module 1 onward | Remote repository hosting and pull request workflow                                                                        |
| GitHub Rulesets   | [docs.github.com (Rulesets)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) | Module 1        | Protecting `main` so changes go through pull requests                                                                      |
| GitHub CLI (`gh`) | [github.com/cli/cli](https://github.com/cli/cli)                                                                                                          | Module 1 onward | Command-line tool for authentication, pull requests, and repository management ([cli.github.com](https://cli.github.com/)) |
| Keep a Changelog  | [keepachangelog.com](https://keepachangelog.com/)                                                                                                         | Module 1 onward | Convention for structuring human-readable `CHANGELOG.md` release summaries                                                 |

## Web Framework & Core Python Libraries

| Resource        | Link                                                                          | Used in         | Notes                                                                                     |
|-----------------|-------------------------------------------------------------------------------|-----------------|-------------------------------------------------------------------------------------------|
| Flask           | [flask.palletsprojects.com](https://flask.palletsprojects.com/)               | Module 2 onward | Python web framework powering TaskTrail                                                   |
| Werkzeug        | [werkzeug.palletsprojects.com](https://werkzeug.palletsprojects.com/)         | Modules 2, 7    | WSGI toolkit installed with Flask; handles routing, password hashing, and session signing |
| Jinja           | [jinja.palletsprojects.com](https://jinja.palletsprojects.com/)               | Module 3 onward | HTML templating engine installed with Flask                                               |
| Click           | [click.palletsprojects.com](https://click.palletsprojects.com/)               | Module 2 onward | CLI toolkit installed with Flask                                                          |
| Flask-WTF       | [flask-wtf.readthedocs.io](https://flask-wtf.readthedocs.io/)                 | Module 4 onward | Form classes, validation integration, and CSRF protection                                 |
| WTForms         | [wtforms.readthedocs.io](https://wtforms.readthedocs.io/)                     | Module 4 onward | Form fields and validators installed with Flask-WTF                                       |
| email-validator | [pypi.org/project/email-validator](https://pypi.org/project/email-validator/) | Module 7        | Email syntax validation required by WTForms' `Email()` validator                          |
| python-dotenv   | [pypi.org/project/python-dotenv](https://pypi.org/project/python-dotenv/)     | Module 8 onward | Loads local environment variables from `.env` files                                       |
| Gunicorn        | [gunicorn.org](https://gunicorn.org/)                                         | Modules 10, 12  | Production WSGI HTTP server installed inside the deployment container                     |

## Frontend, UI & Diagramming

| Resource                      | Link                                                                                                                         | Used in         | Notes                                                                                                                                         |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| MDN Web Docs                  | [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web)                                                        | Modules 2, 3, 4 | Authoritative reference for HTTP, HTML, CSS, and browser developer tools                                                                      |
| Bootstrap 5.3 Docs            | [getbootstrap.com/docs/5.3](https://getbootstrap.com/docs/5.3/)                                                              | Module 3 onward | Responsive grid, cards, forms, alerts, and utility classes                                                                                    |
| Bootstrap 5.3 CSS (CDN)       | [cdn.jsdelivr.net/.../bootstrap.min.css](https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css)            | Module 3 onward | Stylesheet linked in `base.html`                                                                                                              |
| Bootstrap 5.3 JS Bundle (CDN) | [cdn.jsdelivr.net/.../bootstrap.bundle.min.js](https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js) | Module 3 onward | JavaScript bundle for dismissible alerts, dropdowns, and navbar collapse                                                                      |
| Mermaid Live Editor           | [mermaid.live](https://mermaid.live/)                                                                                        | Module 5        | Online editor for previewing entity-relationship diagrams ([ER diagram syntax](https://mermaid.js.org/syntax/entityRelationshipDiagram.html)) |

## Databases, ORMs & Migrations

| Resource              | Link                                                                                  | Used in              | Notes                                                                                          |
|-----------------------|---------------------------------------------------------------------------------------|----------------------|------------------------------------------------------------------------------------------------|
| SQLite                | [sqlite.org/docs.html](https://www.sqlite.org/docs.html)                              | Modules 5, 6, 9      | Single-file relational database used for SQL practice, local development, and fast tests       |
| DB Browser for SQLite | [sqlitebrowser.org](https://sqlitebrowser.org/)                                       | Module 5, Appendix B | Optional graphical tool for inspecting `.db` files                                             |
| SQLAlchemy 2.0        | [docs.sqlalchemy.org/en/20](https://docs.sqlalchemy.org/en/20/)                       | Module 6 onward      | Python ORM (`Mapped`, `mapped_column`, `select()`); this course uses the 2.0 style exclusively |
| Flask-SQLAlchemy      | [flask-sqlalchemy.palletsprojects.com](https://flask-sqlalchemy.palletsprojects.com/) | Module 6 onward      | Integrates SQLAlchemy sessions and configuration with Flask                                    |
| Flask-Migrate         | [flask-migrate.readthedocs.io](https://flask-migrate.readthedocs.io/)                 | Module 6 onward      | Adds `flask db` migration commands to Flask                                                    |
| Alembic               | [alembic.sqlalchemy.org](https://alembic.sqlalchemy.org/)                             | Module 6 onward      | Database schema migration engine installed with Flask-Migrate                                  |
| PostgreSQL            | [postgresql.org/docs](https://www.postgresql.org/docs/)                               | Module 10 onward     | Production relational database run inside a Docker container                                   |
| Psycopg 3             | [psycopg.org/psycopg3/docs](https://www.psycopg.org/psycopg3/docs/)                   | Module 10 onward     | PostgreSQL database driver for Python (`psycopg[binary]`)                                      |

## Authentication & Web Security

| Resource                 | Link                                                              | Used in         | Notes                                                                                        |
|--------------------------|-------------------------------------------------------------------|-----------------|----------------------------------------------------------------------------------------------|
| Flask-Login              | [flask-login.readthedocs.io](https://flask-login.readthedocs.io/) | Module 7 onward | User session management, `current_user`, and `@login_required`                               |
| OWASP Cheat Sheet Series | [cheatsheetseries.owasp.org](https://cheatsheetseries.owasp.org/) | Modules 4, 7    | Reference guidance on CSRF, password storage, session cookies, open redirects, XSS, and IDOR |

## Testing, Coverage & Code Quality

| Resource   | Link                                                            | Used in         | Notes                                                              |
|------------|-----------------------------------------------------------------|-----------------|--------------------------------------------------------------------|
| pytest     | [docs.pytest.org](https://docs.pytest.org/)                     | Module 9 onward | Automated test runner and fixture framework                        |
| pytest-cov | [pytest-cov.readthedocs.io](https://pytest-cov.readthedocs.io/) | Module 9 onward | Code coverage measurement and minimum-threshold gates for `pytest` |
| Ruff       | [docs.astral.sh/ruff](https://docs.astral.sh/ruff/)             | Module 9 onward | Fast Python linter and auto-fixer                                  |
| pre-commit | [pre-commit.com](https://pre-commit.com/)                       | Module 9 onward | Runs linting and test hooks automatically before every Git commit  |

## Containers, Infrastructure & Deployment

| Resource                          | Link                                                                                                                                               | Used in               | Notes                                                                                                   |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|---------------------------------------------------------------------------------------------------------|
| Docker Documentation              | [docs.docker.com](https://docs.docker.com/)                                                                                                        | Module 10 onward      | Docker Desktop, `Dockerfile` reference, images, containers, and volumes                                 |
| Docker Desktop                    | [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/)                                                              | Module 10 onward      | Local Docker runtime and GUI for macOS and Windows                                                      |
| Docker Compose                    | [docs.docker.com/compose](https://docs.docker.com/compose/)                                                                                        | Module 10 onward      | Multi-container application configuration with `compose.yaml`                                           |
| Docker Hub                        | [hub.docker.com](https://hub.docker.com/)                                                                                                          | Module 10 onward      | Default container image registry (`python`, `postgres`, `nginx`, `hello-world`)                         |
| nginx                             | [nginx.org/en/docs](https://nginx.org/en/docs/)                                                                                                    | Module 10             | Web server used in Lesson 10.1's container exercises ([official image](https://hub.docker.com/_/nginx)) |
| Terraform                         | [developer.hashicorp.com/terraform/docs](https://developer.hashicorp.com/terraform/docs)                                                           | Module 11, Appendix B | Infrastructure-as-code tool for provisioning cloud resources                                            |
| OpenTofu                          | [opentofu.org/docs](https://opentofu.org/docs/)                                                                                                    | Module 11, Appendix B | Open-source fork of Terraform mentioned as an alternative                                               |
| Google Cloud Locations            | [cloud.google.com/about/locations](https://cloud.google.com/about/locations)                                                                       | Module 11, Appendix F | Interactive map of Google Cloud regions, zones, and products                                            |
| Compute Engine Regions & Zones    | [cloud.google.com/compute/docs/regions-zones](https://cloud.google.com/compute/docs/regions-zones)                                                 | Module 11, Appendix F | Authoritative table of GCP region codes and zones                                                       |
| Google Cloud Region Picker        | [cloud.withgoogle.com/region-picker](https://cloud.withgoogle.com/region-picker/)                                                                  | Module 11, Appendix F | Choose a GCP region by latency, price, and carbon footprint                                             |
| Cloud Run Locations               | [cloud.google.com/run/docs/locations](https://cloud.google.com/run/docs/locations)                                                                 | Module 11, Appendix F | Regions supported by Cloud Run and Tier 1 vs. Tier 2 pricing                                            |
| Cloud SQL (PostgreSQL) Locations  | [cloud.google.com/sql/docs/postgres/locations](https://cloud.google.com/sql/docs/postgres/locations)                                               | Module 11, Appendix F | Regions supporting managed PostgreSQL instances                                                         |
| Artifact Registry Locations       | [cloud.google.com/artifact-registry/docs/repositories/repo-locations](https://cloud.google.com/artifact-registry/docs/repositories/repo-locations) | Module 11, Appendix F | Docker image repository locations in Google Cloud                                                       |
| GCP Region Carbon Footprint       | [cloud.google.com/sustainability/region-carbon](https://cloud.google.com/sustainability/region-carbon)                                             | Module 11, Appendix F | Carbon-free energy percentage and CO₂ intensity per GCP region                                          |
| `gcloud compute regions` CLI Docs | [cloud.google.com/sdk/gcloud/reference/compute/regions](https://cloud.google.com/sdk/gcloud/reference/compute/regions)                             | Module 11, Appendix F | CLI reference for listing and describing GCP regions                                                    |

| [← Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------:|
