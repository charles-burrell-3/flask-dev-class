| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix D: Troubleshooting

Start every diagnosis with the verify script for the current module (`make check`). If it passes and something is still broken, the
problem is in the code or the configuration, not in the tools you installed.

Each lesson also has its own "If something goes wrong" table, with problems specific to that lesson. This appendix collects the ones that
come up again and again, grouped by topic. Look for your symptom in the section that matches where you are.

## Before you ask for help

Most problems get solved in the first two minutes if you do these four things in order:

1. **Read the whole error message**, from the top, and not only the last line. Flask, SQLAlchemy and Docker put the useful part in different places.
2. **Find the first line that names one of your own files.** In a Python traceback, that's usually the real location of the mistake. Lines
   about `site-packages` are the libraries reporting what *your* code did.
3. **Search this appendix and the lesson's table** for a distinctive phrase from the error, such as `no such table` or `BuildError`.
4. **Check the logs** when the problem is in a container (`docker compose logs web`), and `git status` and `git diff` when something changed that you
   didn't expect.

When you do ask, say what you were trying to do, what you ran, and **paste the full error text**. Do not paste your `.env` file, your `SECRET_KEY`, a database
password, or the output of `docker inspect` or `docker compose config`, which can contain them.

## Command translation: macOS Terminal and Windows PowerShell

| Task                                     | macOS Terminal               | Windows PowerShell                             |
|------------------------------------------|------------------------------|------------------------------------------------|
| Run Python                               | `python3`                    | `python` (or `py`)                             |
| Run a script in the project              | `uv run script.py`           | `uv run script.py`                             |
| Build the environment from the lock file | `uv sync`                    | `uv sync`                                      |
| Add a library                            | `uv add <name>`              | `uv add <name>`                                |
| Add a development-only library           | `uv add --dev <name>`        | `uv add --dev <name>`                          |
| List files                               | `ls`                         | `ls` or `dir`                                  |
| Show current folder                      | `pwd`                        | `pwd`                                          |
| Copy a file                              | `cp from to`                 | `Copy-Item from to`                            |
| Delete a file                            | `rm file`                    | `Remove-Item file`                             |
| Delete a folder and its contents         | `rm -rf folder`              | `Remove-Item -Recurse -Force folder`           |
| Make a folder                            | `mkdir -p folder`            | `New-Item -ItemType Directory -Force folder`   |
| Set an environment variable              | `export NAME=value`          | `$env:NAME = "value"`                          |
| Show a file                              | `cat file.txt`               | `cat file.txt` or `Get-Content file.txt`       |
| Search inside files                      | `grep -rn "text" src`        | `Select-String -Path src/*.py -Pattern "text"` |
| Make an HTTP request                     | `curl http://localhost:8000` | `curl.exe http://localhost:8000`               |
| Find where a program lives               | `which python3`              | `Get-Command python`                           |
| Continue a long command on the next line | `\` at the end of the line   | `` ` `` (a backtick) at the end of the line    |
| The current folder, in a command         | `$(pwd)`                     | `${PWD}`                                       |
| Open a file or page in its default app   | `open file`                  | `start file`                                   |
| Path separator                           | `/`                          | `\` (forward slashes also work in most tools)  |

In PowerShell, plain `curl` is an alias for a different command. Always use `curl.exe`.

## Environment and package manager problems

| Symptom                                                                                | Likely cause                                                                      | Fix                                                                                                                                                      |
|----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `brew: command not found` right after installing                                       | Homebrew is not on PATH yet                                                       | Run the two lines the installer printed; open a new Terminal                                                                                             |
| `choco` says it is not recognized, or access is denied                                 | PowerShell is not elevated, or the window was open before install                 | Reopen PowerShell as Administrator                                                                                                                       |
| `python` opens the Microsoft Store (Windows)                                           | An "app execution alias" shadows the real Python                                  | Settings, Apps, Advanced app settings, App execution aliases: turn off the Python entries; reopen PowerShell                                             |
| `python` not found on Windows after install                                            | The terminal was opened before the install finished                               | Close and reopen PowerShell                                                                                                                              |
| `uv: command not found`                                                                | uv isn't installed, or the terminal was opened before the install                 | Install it (Appendix B); reopen the terminal                                                                                                             |
| `ModuleNotFoundError` for a library you added                                          | You ran plain `python` instead of the project's environment                       | Run it with `uv run`, or `make run`                                                                                                                      |
| `ModuleNotFoundError: No module named 'tasktrail'`                                     | The project isn't installed into the environment                                  | Check that `pyproject.toml` has the `[build-system]` block, then run `uv sync`. In tests, check `pythonpath = ["src"]` under `[tool.pytest.ini_options]` |
| `make` is not recognized (Windows)                                                     | make isn't installed, or the terminal was opened before the install               | `choco install make -y` as Administrator; reopen PowerShell                                                                                              |
| `make: *** missing separator`                                                          | A line under a target starts with spaces instead of a Tab                         | Replace the leading spaces with one real Tab character                                                                                                   |
| `make: 'test' is up to date` (or similar, for any target)                              | A file or folder has the same name as the target                                  | Add the target name to a `.PHONY:` line                                                                                                                  |
| `make: *** No rule to make target 'x'`                                                 | The target isn't in the `Makefile`, or you're in the wrong folder                 | Check the spelling, and run `make` from the project root                                                                                                 |
| macOS: `gcloud-cli: Failure while executing ... virtualenv create ... exited with 126` | Homebrew's Python 3.14, which the gcloud cask needs, is missing or half-installed | `brew reinstall python@3.14`, then `brew reinstall --cask gcloud-cli`. Still failing? Install by hand from Google's site (Lesson 11.2, Step 2)           |
| Package name not found by Homebrew or Chocolatey                                       | The package was renamed                                                           | `brew search` or `choco search`, then update Appendix B                                                                                                  |
| `make check` fails at a stage                                                          | A tool for that module is missing                                                 | Follow the hint printed next to the failing line                                                                                                         |

## Git, GitHub and the pre-commit hook

| Symptom                                                                 | Likely cause                                                     | Fix                                                                                                                            |
|-------------------------------------------------------------------------|------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| `git push` is rejected or asks for a password                           | GitHub does not accept account passwords for Git                 | Run `gh auth login` and follow the prompts                                                                                     |
| Commits show the wrong author                                           | Name and email unset or wrong                                    | Re-run `git config --global user.name` and `user.email`                                                                        |
| `.venv` or `.env` appears in `git status`                               | Missing `.gitignore` entries                                     | Add them; if already committed, remove with `git rm -r --cached`                                                               |
| `.env.example` doesn't appear in `git status`                           | A pattern such as `.env*` is ignoring it                         | Make `.gitignore` say exactly `.env`, so only that file is ignored                                                             |
| `git push` to `main` is rejected: protected branch                      | The ruleset is working. You committed on `main`                  | Move the commit to a branch: `git branch my-work`, push it, open a pull request. See lesson 1.3                                |
| Rulesets unavailable in repository settings                             | Private repository on a free account                             | Make the repository public (check nothing private is in it), or use a paid or student plan                                     |
| The merge button needs an approval                                      | Required approvals is above 0, and you can't approve your own PR | Set required approvals to 0 in the ruleset                                                                                     |
| `git pull` says there's nothing to pull after merging                   | You're still on your feature branch                              | `git switch main`, then `git pull`                                                                                             |
| `git branch -d` says the branch is "not fully merged"                   | The PR was merged with a squash, so the commits differ           | Confirm the PR is merged on GitHub, then `git branch -D <name>`                                                                |
| `git tag` says the tag already exists, or the push of a tag is rejected | You used the name before                                         | `git tag` lists them. Don't re-use a name                                                                                      |
| A commit is refused and the output mentions `ruff` or `pytest`          | The pre-commit hook found a problem                              | Read the output and fix it. If it says files were modified, run `git add .` and commit again                                   |
| The pre-commit hook doesn't run                                         | It isn't installed in this clone                                 | `make hooks` (or `uv run pre-commit install`)                                                                                  |
| `pre-commit: command not found`                                         | You ran it outside the project environment                       | `uv run pre-commit ...`                                                                                                        |
| You need to commit a half-finished file once                            | The hook is stopping you                                         | `git commit --no-verify` is the emergency exit. Don't make it a habit, because the automated checks run again later            |
| A secret reached the repository                                         | It was committed, even briefly                                   | Treat it as stolen: rotate it first (lesson 8.3), then clean up. Deleting it in a later commit does not remove it from history |
| Shell scripts fail inside Linux containers later                        | Windows line endings (CRLF) in the repo                          | Set `git config --global core.autocrlf true` on Windows, `input` on macOS, before cloning                                      |

## Flask, templates and forms

| Symptom                                                             | Likely cause                                                                                  | Fix                                                                                          |
|---------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| Port already in use                                                 | Another server or earlier run still holds port 8000                                           | Stop the other process (or container), or choose a different port for that session           |
| Template not found (`TemplateNotFound`)                             | File not in `templates/` or misspelled                                                        | Check the folder name and the string passed to `render_template`                             |
| Changes not showing                                                 | Debug reloader not running, or you're viewing a container built earlier                       | Start with `make run`. In Docker, rebuild, or use the dev setup (`make up-dev`)              |
| `werkzeug.routing.BuildError: Could not build url for endpoint ...` | A `url_for` uses a name that doesn't exist, often an old one from before blueprints           | Use `blueprint.function`, such as `projects.detail`. Flask's "Did you mean" is usually right |
| `BuildError` that mentions missing values                           | A link doesn't pass every variable in the route                                               | Pass them all: `url_for("tasks.edit", project_id=..., task_id=...)`                          |
| `405 Method Not Allowed`                                            | The route doesn't accept that method, or you typed a POST-only address in the browser         | Check `methods=[...]`. Logout is a `POST` on purpose                                         |
| `400 Bad Request: The CSRF token is missing`                        | The form lacks `{{ form.hidden_tag() }}` (or the hidden token in a small form such as logout) | Add it. Also check that `SECRET_KEY` is set                                                  |
| `The CSRF session token is missing`                                 | There's no session cookie, or the `SECRET_KEY` changed                                        | Reload the form and submit again. Check the key is stable                                    |
| `jinja2.exceptions.UndefinedError`                                  | A template uses a variable the route didn't pass                                              | Compare `render_template(...)` in the route with the template                                |
| Flash messages don't appear                                         | The base template doesn't show them, or there's no `SECRET_KEY`                               | Check `get_flashed_messages` in `base.html`, and that the key is set                         |
| A form redisplays with no errors                                    | The error isn't rendered in the template                                                      | Show `field.errors` next to each field                                                       |
| A form always fails to validate                                     | A field name in the form doesn't match the HTML `name`                                        | Use `{{ form.field }}` and let WTForms write the HTML                                        |
| Message text contains `&#39;` or `&#34;`                            | Jinja escaped an apostrophe or quote                                                          | Expected. In tests, compare with `html.unescape(...)`                                        |

## SQL and SQLite

| Symptom                              | Likely cause                                                                             | Fix                                                                                |
|--------------------------------------|------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| `sqlite3: command not found`         | The SQLite shell isn't installed                                                         | macOS includes it. On Windows, install it in lesson 5.2                            |
| A foreign key isn't enforced         | SQLite turns enforcement off per connection                                              | Run `PRAGMA foreign_keys = ON;` in the shell. The app does it for every connection |
| `NOT NULL constraint failed`         | An insert left out a required column                                                     | Supply the value, or check the column should really be required                    |
| `UNIQUE constraint failed`           | A value that must be unique already exists                                               | Use a different value, or find the existing row                                    |
| `FOREIGN KEY constraint failed`      | The row refers to a parent that doesn't exist, or you deleted a parent that has children | Create the parent first, or delete children first (or rely on cascade)             |
| `database is locked`                 | Two programs have the file open for writing                                              | Close the other one (a database browser, another shell)                            |
| A query returns nothing you expected | A `WHERE` clause or a `JOIN` is excluding rows                                           | Run the query without the `WHERE`, then add it back a piece at a time              |

## SQLAlchemy and migrations

| Symptom                                                                             | Likely cause                                                              | Fix                                                                                                                          |
|-------------------------------------------------------------------------------------|---------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `no such table`                                                                     | Migrations not applied to this database                                   | `make upgrade` (in Docker: `docker compose exec web flask --app tasktrail db upgrade`)                                       |
| `flask db migrate` generated an empty migration                                     | Models aren't imported before the command runs                            | Make sure the models are imported by the app (they are, through `create_app`)                                                |
| `Target database is not up to date`                                                 | There are migrations that haven't been applied                            | `make upgrade`, then migrate again                                                                                           |
| `Can't locate revision identified by ...`                                           | The database remembers a migration your `migrations/` folder doesn't have | Check you're on the right branch and the files are committed. For a throwaway dev database, delete it and run `make upgrade` |
| SQLite refuses an `ALTER TABLE`                                                     | SQLite can't change tables the usual way                                  | Check `render_as_batch=True` is set on `Migrate` (lesson 6.6)                                                                |
| `make seed` fails, or the data is missing                                           | The tables don't exist yet, or the seed script changed                    | Run `make upgrade` first. `upgrade` builds structure; `seed` loads data                                                      |
| `sqlalchemy.exc.IntegrityError`                                                     | A database rule caught bad data                                           | Read which constraint (NOT NULL, UNIQUE, FOREIGN KEY) and which column                                                       |
| `DetachedInstanceError`                                                             | You used an object after its session closed                               | Query it again, or read what you need earlier                                                                                |
| `UnmappedInstanceError` when setting a relationship                                 | You assigned `current_user` itself (a proxy)                              | Use the real object, or `current_user.id`                                                                                    |
| `sqlalchemy.exc.InvalidRequestError: ... session is in 'prepared' state` or similar | A failed commit left the session unusable                                 | The store functions roll back on failure. Check yours do, and run `db.session.rollback()` in a shell                         |
| A change doesn't appear in the database                                             | You didn't commit                                                         | Use the `store.py` functions, which commit for you                                                                           |
| Data from one test or session shows an old value                                    | The session cached the object                                             | `db.session.expire_all()`, then read again                                                                                   |
| `ModuleNotFoundError: No module named 'psycopg'`                                    | The PostgreSQL driver isn't installed (in the image, if in Docker)        | `uv add "psycopg[binary]"`, then rebuild the image                                                                           |

## Authentication and security

| Symptom                                                                | Likely cause                                                     | Fix                                                                                                      |
|------------------------------------------------------------------------|------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| Logged out after every restart, or all users logged out at once        | `SECRET_KEY` changed or isn't stable                             | Keep it in `.env`. A changed key invalidates every existing session, which is expected after rotating it |
| `/projects` shows a `BuildError` for `login` instead of the login page | `login_view` still names the old endpoint                        | Set `login_manager.login_view = "auth.login"`                                                            |
| A private page opens while logged out                                  | `@login_required` is missing, or sits above `@bp.route`          | It must be directly *under* the route line, on every private route                                       |
| You can open another user's project                                    | A query isn't scoped to the owner                                | Filter by `Project.user_id == current_user.id`, and rely on one helper for it. A test should catch this  |
| Another user's project gives `404`, not `403`                          | Intended                                                         | A `404` doesn't reveal that the record exists                                                            |
| `AttributeError: 'User' object has no attribute 'is_active'`           | The model doesn't inherit from `UserMixin`                       | `class User(UserMixin, db.Model)`                                                                        |
| Login always fails for a correct password                              | The hash was stored wrongly, or the field was trimmed or changed | Check `set_password` and `check_password`. Never compare plain text                                      |
| Password seems to be stored in readable form                           | `set_password` isn't being called                                | The `password_hash` column should start with something like `scrypt:`                                    |
| After login you're sent to an odd address                              | `next` isn't being checked                                       | Pass it through `safe_next_url`                                                                          |
| Logout does nothing, or shows 405                                      | Logout is a `POST` and was sent as a link                        | Use the small form with a CSRF token                                                                     |

## Structure and configuration (blueprints, factory, `.env`)

| Symptom                                                                      | Likely cause                                                                                   | Fix                                                                                                      |
|------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| `RuntimeError: SECRET_KEY is not set`                                        | There is no `.env`, or it lacks the key                                                        | Copy `.env.example` to `.env` and fill in `SECRET_KEY`. In a container, pass it with `env_file`          |
| `.env` seems ignored                                                         | It's in the wrong folder, or has quotes or spaces around `=`                                   | Put it next to `pyproject.toml`, as `NAME=value` with no quotes or spaces                                |
| `ModuleNotFoundError: No module named 'dotenv'`                              | `python-dotenv` isn't installed in this environment (or isn't a runtime dependency, in Docker) | `uv add python-dotenv` (not `--dev`) and `uv sync`. In Docker, rebuild                                   |
| `ValueError: Unknown config '...'`                                           | A typo in `TASKTRAIL_ENV`                                                                      | Use `development`, `testing` or `production`, or leave it unset                                          |
| `Failed to find Flask application or factory in module 'tasktrail'`          | `create_app` is missing, misnamed, or returns nothing                                          | It must be a top-level function named `create_app`, ending in `return app`                               |
| `ImportError: cannot import name 'app'`                                      | Something still imports the old global `app`                                                   | Use `create_app()`, or `current_app` inside a request                                                    |
| `ImportError: ... most likely due to a circular import`                      | Two files import each other                                                                    | Keep imports one way: blueprints import extensions and models; models and extensions import no blueprint |
| `RuntimeError: Working outside of application context`                       | Code touches `db` or `current_app` with no app                                                 | In a script: `with app.app_context():`. In tests: use the `app` fixture                                  |
| `ValueError: The name '...' is already registered for a different blueprint` | The same blueprint is registered twice                                                         | Register each one once, inside `create_app`                                                              |
| Everything gives `404` after splitting into blueprints                       | A blueprint isn't registered                                                                   | Add `app.register_blueprint(...)` for each                                                               |
| `/projects` is `404` but `/projects/` works                                  | The list route is `"/"` instead of `""`                                                        | Use `@bp.route("")` with the prefix                                                                      |

## Testing, coverage and linting

| Symptom                                                          | Likely cause                                                             | Fix                                                                                                                             |
|------------------------------------------------------------------|--------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| `collected 0 items` or `no tests ran`                            | pytest can't find your tests                                             | Files `test_*.py`, functions `def test_*`, inside `tests/`                                                                      |
| `fixture '...' not found`                                        | The fixture's file isn't `conftest.py`, or the argument name is misspelt | `conftest.py` must be in `tests/`, and names must match exactly                                                                 |
| `ResourceWarning: unclosed database in <sqlite3.Connection ...>` | A test's engine wasn't closed                                            | End the `app` fixture's tear-down with `db.engine.dispose()`                                                                    |
| A test passes alone and fails in the full run (or the reverse)   | Tests depend on each other                                               | Each test should build what it needs, using fixtures                                                                            |
| A value read in a test is stale                                  | The test's session cached it                                             | `db.session.expire_all()` first                                                                                                 |
| A CSRF error in a test                                           | The testing config doesn't switch CSRF off, or the wrong config is used  | `create_app("testing")`, with `WTF_CSRF_ENABLED = False` in `TestingConfig`                                                     |
| `FAIL Required test coverage of 80% not reached`                 | The coverage gate is working                                             | Open the HTML report and test the red lines. Don't lower `fail_under` as a shortcut                                             |
| Coverage report is empty or has the wrong files                  | `source` or `pythonpath` is wrong                                        | Check `[tool.coverage.run]` `source` and `[tool.pytest.ini_options]` `pythonpath`                                               |
| `.coverage` or `htmlcov/` appears in `git status`                | They aren't ignored                                                      | Add them to `.gitignore`                                                                                                        |
| `ruff: command not found`                                        | You ran it outside the environment                                       | `uv run ruff check .`                                                                                                           |
| Ruff reports problems in `migrations/`                           | The folder isn't excluded                                                | `extend-exclude = ["migrations"]` under `[tool.ruff]`                                                                           |
| `E501` line too long                                             | A line is over the limit                                                 | Wrap it by hand. Ruff can't fix this one                                                                                        |
| `E402 import not at top of file`                                 | An import sits below other code                                          | Move it to the top                                                                                                              |
| `F401 imported but unused`                                       | A leftover import                                                        | `make lint-fix` removes it. If removing it breaks something, the import had an effect: keep it with `# noqa: F401` and a reason |
| `F821 undefined name`                                            | A typo or a missing import                                               | Fix it by hand. Ruff can't                                                                                                      |

## Docker and Compose

| Symptom                                                             | Likely cause                                                                       | Fix                                                                                                           |
|---------------------------------------------------------------------|------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Docker Desktop will not start                                       | Virtualization disabled, or a pending restart                                      | Enable virtualization in firmware settings; restart; relaunch                                                 |
| `docker: command not found`                                         | The install didn't finish, or the terminal is old                                  | Open a new terminal; restart Windows; reinstall if needed                                                     |
| `docker info` cannot connect to the engine                          | Docker Desktop is not running                                                      | Launch it and wait for "Engine running"                                                                       |
| `error pulling image` or `TLS handshake timeout`                    | A network or VPN problem, or Docker Hub's limit                                    | Check the connection, try without the VPN, wait and retry, or sign in to Docker Desktop                       |
| `docker: 'compose' is not a docker command`                         | An old Docker, or the old `docker-compose` tool                                    | Update Docker Desktop, and use `docker compose` with a space                                                  |
| Image build is very slow every time                                 | `pyproject.toml` and `uv.lock` copied after the source code, so layers never cache | Copy and install from the lock file first, source second                                                      |
| `error: The lockfile at uv.lock needs to be updated` during a build | `pyproject.toml` changed without re-locking                                        | `uv lock` locally, commit, rebuild                                                                            |
| `COPY failed: file not found`                                       | The path is wrong, or `.dockerignore` excludes it                                  | Check the path and `.dockerignore`                                                                            |
| `ModuleNotFoundError` for a package, only inside the container      | It's a dev dependency, or the image was built before it was added                  | `uv tree --no-dev --depth 1` to check, `uv add` it normally, rebuild                                          |
| `RuntimeError: SECRET_KEY is not set` in a container                | The container didn't receive your settings                                         | `env_file: - .env` in Compose, or `--env-file .env` with `docker run`                                         |
| `env file .../.env not found`                                       | You haven't created `.env`                                                         | Copy `.env.example` to `.env` and fill it in. Compose commands, including `down`, need it                     |
| Container is `Up` but the page won't load                           | A port mismatch, or the app listens on `127.0.0.1`                                 | The second number in `-p` must match the app's port, and the app must use `--host 0.0.0.0`                    |
| `connection reset` or `empty reply` from the app                    | The app only listens inside the container                                          | Add `--host 0.0.0.0` to the start command                                                                     |
| Container exits straight away                                       | The start command or settings failed                                               | `docker ps -a`, then `docker logs <name>` (or `docker compose logs web`)                                      |
| `docker exec` says the container isn't running                      | It exited                                                                          | Read its logs. To investigate, `docker run --rm -it ... sh`                                                   |
| `unable to open database file` (SQLite in a container)              | The app user can't write in the app folder                                         | Check `chown` comes before `USER` in the Dockerfile, and don't mount `src` read-only over the instance folder |
| `no such table` in a new container                                  | A new container has a new, empty database                                          | Run the migrations and seed through `docker compose exec`                                                     |
| App cannot reach the database                                       | Using `localhost` as the host inside a container                                   | Use the Compose service name (for example `db`) as the host                                                   |
| `password authentication failed for user "tasktrail"`               | The password in `.env` differs from the one the database was created with          | Put the old password back, or `docker compose down -v` to recreate the database (this deletes its data)       |
| `Set POSTGRES_PASSWORD in .env`                                     | The variable is missing                                                            | Add `POSTGRES_PASSWORD=...` to `.env`                                                                         |
| `yaml: ... did not find expected key`                               | Indentation in `compose.yaml`                                                      | Spaces only, two per level. Check with `docker compose config --quiet`                                        |
| Database data disappears on restart                                 | No named volume on the database service, or you used `down -v`                     | Add a named volume at the data folder, and use plain `down`                                                   |
| `Port is already allocated`                                         | Another container or program uses 8000                                             | `docker ps`, stop the other container, or set `WEB_PORT` in `.env`                                            |
| `The container name "/x" is already in use`                         | An old container has that name                                                     | `docker rm -f x`                                                                                              |
| `docker rmi` says the image is in use                               | A container (even a stopped one) uses it                                           | Remove the container first                                                                                    |
| Disk filling up with images and containers                          | Old containers and images pile up                                                  | `make docker-stop`, `make docker-clean`. `make docker-clean-all` also deletes the database volume             |
| `no space left on device`                                           | Docker's storage is full                                                           | `make docker-clean-all`, or raise the disk limit in Docker Desktop                                            |
| Everything slow, laptop freezes                                     | Docker has too little memory                                                       | Raise or lower the memory limit in Docker Desktop settings                                                    |

## Terraform

These rows will grow when Modules 11 to 13 are rewritten.

| Symptom                                                    | Likely cause                                         | Fix                                                                                      |
|------------------------------------------------------------|------------------------------------------------------|------------------------------------------------------------------------------------------|
| `terraform: command not found`                             | Terminal opened before install                       | Reopen the terminal                                                                      |
| Provider cannot connect to Docker                          | Docker Desktop not running, or wrong host on Windows | Start Docker Desktop; on Windows set the provider host to the named pipe (see Module 11) |
| `terraform apply` wants to change things you did not touch | Drift from manual changes outside Terraform          | Read the plan; destroy and re-apply in the lab environment                               |
| Secret appears in `git status`                             | State or variable file not ignored                   | Ignore `*.tfstate*`, `.terraform/` and `*.tfvars`; rotate any exposed secret             |

## Getting help

If you're still stuck after the steps above:

- **Discord:** https://discord.gg/3H8EXZNKn is the place to discuss problems and ask for help. Paste the full error, and be helpful to others when you can.
- **Email:** deltafront@gmail.com, from Charles Burrell, the course instructor.

A good question says what you were trying to do, what you ran, what you expected, and what happened, and includes the **whole** error message and which
lesson you're on. It leaves out passwords, keys and your `.env` file.

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
