# Modern Web Development with Python: Course Materials

[![Developed with Claude](https://img.shields.io/badge/Developed%20with-Claude-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai)

This folder holds the instructor and student materials for a bootcamp course in
modern web development. Students build one application, TaskTrail, from first
route to deployed, containerized product. Every file is plain markdown written
to convert cleanly to PDF.

*Note: This course was developed with the assistance of [Claude](https://claude.ai).*

## Files, in reading order

| File                                  | Contents                                                             |
|---------------------------------------|----------------------------------------------------------------------|
| `00-course-overview.md`               | Goals, principles, module map, install timeline                      |
| `01-module-00-setup.md`               | Terminal, package managers, Python, uv, VS Code, shell scripts, make |
| `02-module-01-git-github.md`          | Git, GitHub, protected `main`, pull requests, undoing mistakes       |
| `03-module-02-flask-fundamentals.md`  | Your first Flask app: routes, requests, project layout               |
| `04-module-03-jinja-and-bootstrap.md` | Templates, inheritance, Bootstrap                                    |
| `05-module-04-forms.md`               | Forms, validation, Flask-WTF                                         |
| `06-module-05-sql.md`                 | Relational concepts and SQL on SQLite                                |
| `07-module-06-sqlalchemy.md`          | Models, relationships, migrations                                    |
| `08-module-07-authentication.md`      | Sessions, login, access control                                      |
| `09-module-08-architecture.md`        | Blueprints, app factory, configuration                               |
| `10-module-09-testing.md`             | pytest and the Flask test client                                     |
| `11-module-10-docker.md`              | Docker, Compose, PostgreSQL                                          |
| `12-module-11-terraform.md`           | Infrastructure as code with Terraform                                |
| `13-module-12-deployment.md`          | Production server and hosting platform                               |
| `14-module-13-final-sprint.md`        | Remaining features, quality pass, demo                               |
| `appendix-a-tasktrail-spec.md`        | Product spec, data model, rubric                                     |
| `appendix-b-install-reference.md`     | Every install command, by module                                     |
| `appendix-c-verify-script.md`         | The staged `verify_env.py` script                                    |
| `appendix-d-troubleshooting.md`       | Common failures and fixes                                            |
| `appendix-e-instructor-guide.md`      | Reference repo, assessment, open items                               |
| `appendix-f-cloud-service-map.md`     | Google Cloud services and their AWS and Azure equivalents            |

## Decisions these files assume

- **Python:** Python 3, the current stable release from the package manager.
  The verify script enforces a floor (3.10) that you can change in one place.
- **Shell:** Terminal on macOS and PowerShell on Windows. Every command is
  shown for both. WSL is not used by students.
- **Package managers:** Homebrew (macOS) and Chocolatey (Windows) install
  every application.
- **Just-in-time installs:** A tool is installed in the module that first
  needs it, and only then. Module 0 installs the minimum to start, and Git arrives in Module 1.
- **Docker:** All machines can run Docker. There is no fallback plan.
- **Local port:** 8000 everywhere, including Docker. This avoids the macOS
  AirPlay conflict on port 5000.
- **Hosting platform:** Google Cloud (Cloud Run, Cloud SQL, Secret Manager,
  Artifact Registry and Cloud Build), built with Terraform. Appendix F maps
  each service to its AWS and Azure equivalent.
- **Hours:** Not allocated yet, by request.

## Conventions

- Commands appear twice: once for macOS Terminal, once for Windows
  PowerShell. If a block is not labelled, it works on both.
- Text in angle brackets, such as `<your-username>`, is a placeholder.
- Each lesson lists: install now (if anything), goals, teach and demo, lab,
  and deliverable.
- "Deliberate breakage" labs give students a broken project to repair.

## Converting to PDF

Install Pandoc and a LaTeX engine once, using the course's own package
managers.

macOS Terminal:

```bash
brew install pandoc
brew install --cask basictex
```

Windows PowerShell:

```powershell
choco install pandoc miktex -y
```

Restart the terminal, then convert one file:

```
pandoc 03-module-02-flask-fundamentals.md -o module-02.pdf --pdf-engine=xelatex --toc
```

Convert the whole set into one PDF.

macOS Terminal:

```bash
pandoc *.md -o course.pdf --pdf-engine=xelatex --toc
```

Windows PowerShell:

```powershell
pandoc (Get-ChildItem *.md).Name -o course.pdf --pdf-engine=xelatex --toc
```

Code lines are kept short so they wrap cleanly. Look over the first PDF
before converting everything, and adjust margins with
`-V geometry:margin=1in` if needed.
