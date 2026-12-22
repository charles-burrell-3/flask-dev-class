| [← Previous: Lesson 02](02-the-application-factory.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-review.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 08: Application Architecture
## Lesson 03: Configuration and secrets

## What you'll learn

Look at `create_app()` in `src/tasktrail/__init__.py`. It has this line:

```python
app.config["SECRET_KEY"] = "dev-only-not-a-real-secret"
```

That string is in your code, and your repo is **public**. Anyone can read it. It's harmless today
because it's only a placeholder, but the habit isn't harmless. The day you paste a *real* secret into
a Python file, it's published to the world, and Git remembers it forever.

The professional rule is simple: **code goes in Git; settings and secrets don't.** The code asks the
environment for them. In this lesson you'll:

- Move every setting into a `config.py` with one class per situation (development, testing, production)
- Read secrets from **environment variables**
- Keep them in a `.env` file that Git never sees, plus a `.env.example` that Git *does* see
- Generate a real random `SECRET_KEY`
- Search your Git history for leaked secrets, and learn what to do if you find one

## What you'll install

One small package, which reads a `.env` file into your environment:

```
uv add python-dotenv
```

It changes `pyproject.toml` and `uv.lock`. Commit both with the rest of this lesson.

## Environment variables, briefly

An **environment variable** is a named value that your operating system hands to every program it
starts. Python reads them with `os.environ`:

```python
import os

os.environ.get("SECRET_KEY")              # the value, or None if it isn't set
os.environ.get("DATABASE_URL", "sqlite:///tasktrail.db")   # with a fallback
```

Docker and your hosting platform both set settings this way, so when you deploy (Modules 10-12),
your code needs no change. You change the environment instead.

Typing variables into the terminal every time would be tedious, so we use a **`.env` file**: a plain
text file with one `NAME=value` per line. The `python-dotenv` package reads it when the app starts
and puts those lines into the environment for you.

## Step 1: make a `config.py`

Create `src/tasktrail/config.py`:

```python
import os

from dotenv import load_dotenv

# Read the .env file (if there is one) into the environment.
# Variables that are already set in the environment win over the file.
load_dotenv()


class Config:
    """Settings shared by every environment."""

    APP_NAME = "TaskTrail"
    SECRET_KEY = os.environ.get("SECRET_KEY")
    SESSION_COOKIE_SAMESITE = "Lax"
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///tasktrail.db")


class DevelopmentConfig(Config):
    """For working on your own computer."""

    DEBUG = True


class TestingConfig(Config):
    """For automated tests (Module 9): a fixed key and a throwaway database."""

    TESTING = True
    SECRET_KEY = "testing-only-not-a-secret"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    """For the real, deployed app."""

    DEBUG = False
    SESSION_COOKIE_SECURE = True


configs = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
```

What's going on:

- **`Config`** holds what every environment shares. The others **inherit** from it (the
  `(Config)` in brackets), so they get all its settings, and then add or replace a few.
- **`SECRET_KEY = os.environ.get("SECRET_KEY")`** has *no fallback*. If it's not in the environment,
  it's `None`, and we'll make the app refuse to start (see below). A silent default secret is
  exactly the bug we're getting rid of.
- **`TestingConfig`** uses a fixed key (fine, since it never protects real data), an in-memory
  database that vanishes when the test ends, and turns off CSRF checks so tests can submit forms
  easily. You'll use it in Module 9.
- **`ProductionConfig`** turns debug off and sets `SESSION_COOKIE_SECURE`, which tells the browser
  to send the login cookie only over HTTPS. (That's why we don't use it on your laptop: plain
  `http://localhost` would lose your login.)
- **`configs`** is a dictionary that turns a name into a class. We'll use it in a moment.

Only the UPPERCASE names count as settings. Flask ignores lowercase ones, so it ignores the
`configs` dictionary.

## Step 2: pick a config in the factory

Open `src/tasktrail/__init__.py`. Change the imports, `create_app`, and the start of it. The
rest of the file stays as it was:

```python
import os

import click
from flask import Flask, render_template

from .blueprints import auth, main, projects, tasks
from .config import configs
from .extensions import csrf, login_manager, migrate
from .models import db
from .seed import seed


def create_app(config_name=None):
    config_name = config_name or os.environ.get("TASKTRAIL_ENV", "development")
    if config_name not in configs:
        raise ValueError(
            f"Unknown config {config_name!r}. Choose one of: {', '.join(configs)}"
        )

    app = Flask(__name__)
    app.config.from_object(configs[config_name])

    if not app.config["SECRET_KEY"]:
        raise RuntimeError(
            "SECRET_KEY is not set. Copy .env.example to .env and fill it in."
        )

    # Attach the extensions to *this* app
    db.init_app(app)
    migrate.init_app(app, db, render_as_batch=True)
    csrf.init_app(app)
    login_manager.init_app(app)

    # Plug in the blueprints
    app.register_blueprint(main.bp)
    app.register_blueprint(projects.bp)
    app.register_blueprint(tasks.bp)
    app.register_blueprint(auth.bp)

    register_cli(app)
    register_error_handlers(app)

    return app
```

Everything below `create_app` (`register_cli`, `register_error_handlers`) is unchanged. What's different:

- **The five `app.config[...] = ...` lines are gone.** `from_object` copies every UPPERCASE
  attribute from the chosen class into `app.config`.
- **`create_app(config_name=None)`** now takes an optional name. A test can say
  `create_app("testing")`. With no name, it uses the environment variable `TASKTRAIL_ENV`,
  and if that isn't set, `"development"`.
- **A typo gets a helpful error**, like `Unknown config 'prodution'`, instead of a mystery.
- **The `SECRET_KEY` check** means that a missing key stops the app at startup, with a message
  telling you what to do, rather than failing strangely on your first login. Failing early and
  loudly is a good habit with settings.

If you try to run the app now, you'll hit that check. We haven't made a key yet.

## Step 3: create your `.env`

First, make **sure Git ignores `.env`**, *before* you create it. Open `.gitignore` and check that it has a line:

```
.env
```

Add it if it's missing. Then confirm Git agrees, after you've created the file in the next step.

Now generate a real random key. Python's `secrets` module is made for exactly this:

```
uv run python -c "import secrets; print(secrets.token_hex(32))"
```

It prints 64 random characters, something like `9f2c...`. Copy it. (Yours will be different, and
you shouldn't copy anyone else's.) Create a file called `.env` in the project's **root folder**, next to
`pyproject.toml`, with this in it:

```
SECRET_KEY=paste-your-64-characters-here
```

No quotes, and no spaces around the `=`.

Now check that Git can't see it:

```
git check-ignore -v .env
git status
```

`git check-ignore` should print the `.gitignore` line that matches. `git status` should **not** list
`.env` as a new file. If it does, stop and fix `.gitignore` before going on.

## Step 4: create `.env.example`

Anyone who clones your repo (including you, on a new laptop) needs to know *which* settings the
app wants, without seeing your *values*. That's what `.env.example` is for: a copy with the secrets
left out, which **is** committed. Create it, next to `.env`:

```
# Copy this file to .env and fill in the values.
# Never commit your real .env file.

# A long random string. Generate one with:
#   uv run python -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY=

# Which settings to use: development, testing or production
TASKTRAIL_ENV=development

# Where the database lives. Leave this out to use the default (SQLite).
# DATABASE_URL=sqlite:///tasktrail.db
```

Look it over: it contains no real secret, only names, comments and empty values. That's what makes
it safe in a public repo.

## Step 5: try it

Run the app:

```
make run
```

Visit `http://localhost:8000` and log in. Everything should work as before.

Because the key changed, any cookie from before is no longer valid, so you've been logged out. That
is expected, and you've just seen what rotating a key does: it invalidates every existing login.

Now test the safety net. Stop the server, and temporarily rename your `.env`:

**macOS (Terminal):**

```bash
mv .env .env.bak
make run
```

**Windows (PowerShell):**

```powershell
Rename-Item .env .env.bak
make run
```

You should see the `SECRET_KEY is not set` error, and the app refuses to start. That's the
behaviour we want. Rename it back (`mv .env.bak .env` or `Rename-Item .env.bak .env`).

Finally, check your configs in the shell:

```
uv run flask --app tasktrail shell
```

```python
>>> len(app.config["SECRET_KEY"])
64
>>> app.config["DEBUG"]
True
>>> from tasktrail import create_app
>>> test_app = create_app("testing")
>>> test_app.config["SQLALCHEMY_DATABASE_URI"]
'sqlite:///:memory:'
>>> test_app.config["WTF_CSRF_ENABLED"]
False
>>> create_app("prodution")
ValueError: Unknown config 'prodution'. Choose one of: development, testing, production
```

(Never print your real `SECRET_KEY` in a shell session you're recording or sharing. We checked
only its length.)

## Did you ever commit a secret?

Your old placeholder is in the Git history. It was a placeholder and not a real secret, so it's
harmless, but this is a good moment to learn how to look. Git can search every commit for a piece
of text:

```
git log -p -S"dev-only-not-a-real-secret" --oneline
```

`-S` means "show commits where this text was added or removed". You'll see the commit where you
introduced it, and the one where you took it out. Use the same command, with a different search
text, to look for anything you're worried about, such as a password or a key.

**If a real secret ever reaches your repo, deleting it in a new commit is not enough**, because it
stays in the history, and your repo is public. Treat it as stolen:

1. **Rotate it**: create a new secret, and put it in `.env` (or the platform's settings). With a
   `SECRET_KEY`, that means generating a new one. With a password, change it at its source.
2. **Then** clean up the code. The old value is only safe once it no longer works.

Rotation is the *fix*. Rewriting history is cleanup at best, and a copy might already exist
somewhere.

And if you *accidentally add `.env`* to Git before you notice, `git rm --cached .env` stops Git
tracking it, but the damage is the same: rotate whatever was in it.

## Commit

Check what you're about to commit. `.env` must not be in the list, but `.env.example` must:

```
git status
git add .
git status
git commit -m "Move settings into config classes and read secrets from .env"
```

Looking at `git status` before and after `git add .` is a cheap habit, and it protects you from a
mistake that's expensive to undo.

## Try it

1. Do the lesson end to end, and commit.
2. Confirm `git status` doesn't list `.env`, and does list `.env.example`.
3. Run the rename test, and watch the app refuse to start without a key.
4. Change `TASKTRAIL_ENV=development` to `TASKTRAIL_ENV=nonsense` in `.env`. Run the app, read the error,
   and put it back.
5. Generate a second key, and put it in `.env`. What happens to your login? Why?
6. Add a new setting of your own, such as `ITEMS_PER_PAGE = 10`, to `Config`, and read it in
   the shell.
7. Run the `git log -S` search, and find the commit where the placeholder was added.

## If something goes wrong

| What you see                                                                 | What it probably means                                                   | What to do                                                                                              |
|------------------------------------------------------------------------------|--------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| `RuntimeError: SECRET_KEY is not set...`                                     | There's no `.env`, or it has no `SECRET_KEY`                             | Create `.env` in the project root with `SECRET_KEY=...` (Step 3)                                        |
| The error persists even though `.env` has a key                              | `.env` is in the wrong folder, or the line has a typo                    | It belongs next to `pyproject.toml`. Check the line is `SECRET_KEY=abc...`: no spaces, no quotes        |
| `ModuleNotFoundError: No module named 'dotenv'`                              | The package isn't installed                                              | `uv add python-dotenv`. (The *import* is `dotenv`, the *package* is `python-dotenv`)                    |
| `ValueError: Unknown config '...'`                                           | `TASKTRAIL_ENV` has a typo                                               | Use `development`, `testing` or `production`, or remove the line                                        |
| `git status` lists `.env`                                                    | `.gitignore` doesn't cover it                                            | Add `.env` to `.gitignore`. If it's already staged, `git rm --cached .env`                              |
| `.env.example` isn't in `git status`                                         | It's being ignored by a pattern like `.env*`                             | Make `.gitignore` say exactly `.env`, so it matches only that file                                      |
| You're logged out and your login won't stick (only with production settings) | `SESSION_COOKIE_SECURE` needs HTTPS, and you're on `http://localhost`    | Use `TASKTRAIL_ENV=development` on your computer                                                        |
| `KeyError` when you read a setting                                           | The name isn't UPPERCASE, or isn't on the config class                   | Settings must be UPPERCASE class attributes                                                             |
| Changing `.env` seems to do nothing                                          | Another value is already set in your terminal's environment, and it wins | Close the terminal and open a new one, or unset the variable                                            |
| `sqlite3.OperationalError: no such table` after selecting `testing`          | The in-memory database starts empty each time                            | Expected. Tests create their own tables (Module 9)                                                      |
| The `uv run python -c` line fails in PowerShell                              | Quote problems                                                           | Keep the outer quotes double, and the inner call as written; or paste it into a `.py` file and run that |

## Check yourself

- Why must secrets never be committed, especially in a public repo?
- What's an environment variable? How does Python read one?
- What does `load_dotenv()` do? Which wins when a variable is in both the file and the environment?
- What's the difference between `.env` and `.env.example`? Which is committed?
- Why does `SECRET_KEY` have no default value?
- What does `from_object` copy into `app.config`?
- What happens to logged-in users when you change `SECRET_KEY`?
- If a real secret reaches your public repo, what's the *first* thing you do, and why isn't deleting it enough?

## What's next

Everything is in place, and Lesson 8.4 wraps up Module 8. You'll check that the app still behaves
exactly as before, run through a short review of the whole refactor, open a pull request, and merge
it into `main`.

| [← Previous: Lesson 02](02-the-application-factory.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-review.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
