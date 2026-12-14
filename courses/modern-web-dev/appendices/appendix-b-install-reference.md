| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix B: Install Reference

Every application is installed with Homebrew (macOS) or Chocolatey
(Windows), in the module that first needs it. Python libraries are
added to the project with `uv add`.

Package names change from time to time. Before each cohort, an instructor
should run `brew info <name>` and `choco info <name>` for every package
below and update this file if anything has moved.

## Opening the right terminal

- **macOS:** open Terminal. Commands below use `bash`/`zsh` syntax.
- **Windows:** open PowerShell **as Administrator** for Chocolatey installs
  (right-click, "Run as administrator"). Use a normal PowerShell window for
  everything else.

## Module 0: package manager and core tools

### Homebrew (macOS)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

The installer may ask for your password and may install Apple's Command
Line Tools first. At the end it prints two lines to add Homebrew to your
PATH. Run them, then confirm:

```bash
brew --version
```

### Chocolatey (Windows, elevated PowerShell)

```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = `
  [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
iex ((New-Object System.Net.WebClient).DownloadString(
  'https://community.chocolatey.org/install.ps1'))
```

Close and reopen PowerShell as Administrator, then confirm:

```powershell
choco --version
```

### Python 3, uv, make, VS Code

macOS Terminal:

```bash
brew install python uv
brew install --cask visual-studio-code
```

`make` already comes with macOS once Apple's Command Line Tools are
installed. Check with `make --version`.

Windows PowerShell (Administrator):

```powershell
choco install python uv make vscode -y
```

Close and reopen the terminal, then confirm:

macOS Terminal:

```bash
python3 --version
uv --version
make --version
```

Windows PowerShell:

```powershell
python --version
uv --version
make --version
```

## Module 1: Git and the GitHub CLI

macOS Terminal:

```bash
brew install git gh
```

Windows PowerShell (Administrator):

```powershell
choco install git gh -y
```

Close and reopen the terminal, then confirm:

```
git --version
gh --version
```

Then set your identity and log in to GitHub:

```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
gh auth login
```

On macOS also run `git config --global core.autocrlf input`. On Windows run
`git config --global core.autocrlf true`.

## Module 2 onward: Python libraries

Add libraries from inside your project folder. `uv add` installs the
library into the project's `.venv`, and records it in `pyproject.toml` and
`uv.lock`. Commit all three changes; there is no `requirements.txt`.

| Module | Lesson | Command                                 | What it's for                                                       |
|--------|--------|-----------------------------------------|---------------------------------------------------------------------|
| 2      | 2.2    | `uv add flask`                          | The web framework (brings Werkzeug, Jinja and Click with it)        |
| 4      | 4.2    | `uv add flask-wtf`                      | Forms, validation and CSRF protection (brings WTForms)              |
| 6      | 6.1    | `uv add flask-sqlalchemy flask-migrate` | The ORM (brings SQLAlchemy) and migrations (brings Alembic)         |
| 7      | 7.3    | `uv add flask-login email-validator`    | Logins, and the email check that WTForms' `Email()` validator needs |
| 8      | 8.3    | `uv add python-dotenv`                  | Loading settings from a `.env` file                                 |
| 9      | 9.1    | `uv add --dev pytest`                   | Testing (a development-only dependency)                             |
| 9      | 9.2    | `uv add --dev pytest-cov`               | Code coverage reports (also development-only)                       |
| 9      | 9.2    | `uv add --dev pre-commit`               | Runs checks before every commit (also development-only)             |
| 9      | 9.6    | `uv add --dev ruff`                     | The linter and auto-fixer (also development-only)                   |
| 10     | 10.5   | `uv add "psycopg[binary]"`              | The PostgreSQL driver                                               |

Lesson numbers for Modules 8 to 10 follow the current plan, and may move if
those modules are reorganized.

Some packages come along with others, so you never install them yourself:
Werkzeug (password hashing and the session signing) arrives with Flask,
SQLAlchemy with Flask-SQLAlchemy, and Alembic with Flask-Migrate.

Lesson 0.6 also has you add a small library (`rich`) to a throwaway practice
project, only to watch `uv` update its files. That project is not TaskTrail.

On a fresh clone, run `uv sync` to rebuild the environment from
`uv.lock`.

## Module 5: SQLite tools

Installed in lesson 5.2, when students first open the `sqlite3` shell.

macOS already includes the `sqlite3` shell. Check with `sqlite3 --version`.

Windows PowerShell (Administrator):

```powershell
choco install sqlite -y
```

Optional graphical browser for the database file.

macOS Terminal:

```bash
brew install --cask db-browser-for-sqlite
```

Windows PowerShell (Administrator):

```powershell
choco install sqlitebrowser -y
```

## Module 10: Docker Desktop

macOS Terminal:

```bash
brew install --cask docker-desktop
```

Older Homebrew releases call this cask `docker`. Confirm the current name
with `brew info docker-desktop`.

Windows PowerShell (Administrator):

```powershell
choco install docker-desktop -y
```

Restart if the installer asks. Then, on both systems, **launch Docker
Desktop from the Start menu or Applications folder and wait until it shows
that the engine is running**. The first launch asks for permissions and
may ask to enable virtualization features. Confirm:

```
docker --version
docker compose version
docker run hello-world
```

Docker Desktop uses WSL 2 internally on Windows. Students never need to open
a WSL shell: they keep using PowerShell.

Instructors should check Docker's current licensing terms for the
organization running the course.

## Module 11: Google Cloud CLI (`gcloud`)

Installed in Lesson 11.2. (Terraform moves to Module 12 and keeps its
instructions below, which still carry the old module number until the
renumbering is done.)

macOS Terminal:

```bash
brew update && brew install --cask gcloud-cli
```

Google documents this cask as community-maintained. Update the tool with
`gcloud components update`, not with Homebrew.

The cask depends on Homebrew's `python@3.14` and, as its last step, builds a
private Python environment for `gcloud` with it. If that Python is missing or
broken, the install fails with `virtualenv create ... exited with 126` and
`python@3.14/libexec/bin/python: No such file or directory`. The remedy is
`brew reinstall python@3.14`, then `brew reinstall --cask gcloud-cli`. If that
still fails, install by hand from Google's site (archive, then `install.sh`), which can install a suitable Python itself. The steps are in Lesson 11.2.

Windows PowerShell (Administrator):

```powershell
choco install gcloudsdk -y
```

The Chocolatey package name comes from memory and has not been checked against
the current Chocolatey listing, so confirm it with `choco search gcloud`. If it
is missing, use Google's interactive Windows installer from the Google Cloud CLI
install page instead.

Close and reopen the terminal, then confirm:

```
gcloud --version
```

## Module 12: Terraform (Lesson 12.1)

Homebrew's main repository no longer carries Terraform, so macOS students
add HashiCorp's tap first.

macOS Terminal:

```bash
brew tap hashicorp/tap
brew install hashicorp/tap/terraform
```

Windows PowerShell (Administrator):

```powershell
choco install terraform -y
```

HashiCorp's install page notes that it does not maintain the Chocolatey
package. If you need a newer version than Chocolatey has, use the manual
download on HashiCorp's site.

Close the terminal and open a new one, then confirm:

```
terraform version
```

Terraform's license changed in 2023. An open-source fork, OpenTofu
(`brew install opentofu`, `choco install opentofu`), uses nearly the same
commands. The course uses Terraform; mention OpenTofu as an alternative.

## Module 13: deployment tools

Gunicorn arrives with `uv add` in Module 13. No other installs are
planned: `gcloud` (Lesson 11.2) and Terraform (Lesson 12.1) are already in
place.

| System  | Command                           |
|---------|-----------------------------------|
| macOS   | `brew install <PLATFORM-CLI>`     |
| Windows | `choco install <PLATFORM-CLI> -y` |

Gunicorn is never run on student machines. It runs inside the Docker
container, because it does not run natively on Windows. The Dockerfile
installs it into the image, so students do not run `uv add gunicorn` locally.

## Everyday package manager commands

| Task           | Homebrew                | Chocolatey (Administrator)  |
|----------------|-------------------------|-----------------------------|
| Search         | `brew search <name>`    | `choco search <name>`       |
| Details        | `brew info <name>`      | `choco info <name>`         |
| Install        | `brew install <name>`   | `choco install <name> -y`   |
| List installed | `brew list`             | `choco list`                |
| Upgrade one    | `brew upgrade <name>`   | `choco upgrade <name> -y`   |
| Upgrade all    | `brew upgrade`          | `choco upgrade all -y`      |
| Remove         | `brew uninstall <name>` | `choco uninstall <name> -y` |

Tell students not to run "upgrade all" during the course. A surprise Python
or Docker upgrade mid-module costs more lab time than it saves.

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
