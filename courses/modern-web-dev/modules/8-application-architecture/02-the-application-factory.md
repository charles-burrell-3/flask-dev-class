| [← Previous: Lesson 01](01-blueprints.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-configuration-and-secrets.md) |
|:------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|

# Module 08: Application Architecture
## Lesson 02: The application factory

## What you'll learn

Right now `src/tasktrail/__init__.py` builds the app the instant Python imports it. There is
one global `app`, created once, with settings baked in. That works until you want to do either of
these:

- **Run tests.** Each test should get a *fresh* app with its own throwaway database, not the one you
  use for development.
- **Run with different settings.** Development, testing and production need different secret keys,
  databases and debug behaviour.

The fix is the **application factory**: instead of an `app` that already exists, you write a
function, `create_app()`, that builds a new app each time it's called. The recipe stays the same, but
now you control *when* it runs.

By the end of this lesson you'll be able to:

- Wrap your app setup in a `create_app()` function
- Create extensions *without* an app, and attach them later with `init_app`
- Explain why extensions live in their own file (and what a circular import is)
- Prove the factory gives you separate, independent apps

Nothing new to install. Stay on your `module-08` branch, with a clean working tree (`git status`).

## The idea in one picture

Today:

```python
app = Flask(__name__)       # runs when the file is imported
app.config[...] = ...
db.init_app(app)
```

After this lesson:

```python
def create_app():
    app = Flask(__name__)   # runs only when you call create_app()
    app.config[...] = ...
    db.init_app(app)
    return app
```

It's the same code, indented inside a function, and returned at the end. The one wrinkle is the extensions.

## Extensions without an app

You've already met this pattern. In `models.py`, you wrote `db = SQLAlchemy(...)` with *no* app, and
later called `db.init_app(app)`. That's exactly how every Flask extension is meant to work:

1. **Create** the extension object at the top of a file, with no app. It's an empty shell.
2. **Attach** it to a particular app inside the factory with `init_app(app)`.

The `db` object stays in `models.py`, since your models need it. Let's give the other extensions
a home too. Create `src/tasktrail/extensions.py`:

```python
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect

from .models import User, db

csrf = CSRFProtect()
migrate = Migrate()

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "Please log in to see that page."
login_manager.login_message_category = "info"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
```

Everything here is something you already had in `__init__.py`, minus the app. `CSRFProtect()`,
`Migrate()` and `LoginManager()` are created empty. Settings that don't depend on a specific app
(like the login message) can be set right away. The `user_loader` goes here too, because it belongs
with the login manager.

### Why a separate file?

You could leave these in `__init__.py`, but think about what happens when a blueprint needs one. For
example, a route might need `csrf`, or `db`. If a blueprint says `from .. import db`, and
`__init__.py` is itself importing that blueprint, then each file is waiting on the other. Python
stops with `ImportError: cannot import name ... (most likely due to a circular import)`.

The cure is a rule of thumb you can keep for life: **the things everyone imports (extensions, models)
live in files that import nothing from the app.** Here, `extensions.py` imports only `models.py`, and
`models.py` imports no part of TaskTrail. So the arrows only point one way, and there's no loop.

## Write the factory

Now replace the contents of `src/tasktrail/__init__.py` with this. (You're replacing the whole
file, but every piece in it is something you've already written.)

```python
import click
from flask import Flask, render_template

from .blueprints import auth, main, projects, tasks
from .extensions import csrf, login_manager, migrate
from .models import db
from .seed import seed


def create_app():
    app = Flask(__name__)

    app.config["APP_NAME"] = "TaskTrail"
    app.config["SECRET_KEY"] = "dev-only-not-a-real-secret"
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasktrail.db"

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


def register_cli(app):
    @app.cli.command("seed")
    def seed_command():
        """Reset the database and load the sample data."""
        seed()
        click.echo("Sample data reloaded.")


def register_error_handlers(app):
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def server_error(error):
        return render_template("500.html"), 500
```

Let's read it top to bottom:

- **`create_app()`** is the factory. Everything that used to happen at the top level now happens
  when it's called, and each call produces a separate `Flask` object.
- **Settings** are set on the new `app`, just as before. (We'll move them out in the next lesson.)
- **`init_app`** attaches each extension. `migrate.init_app(app, db, render_as_batch=True)` takes
  the `db` as its second argument, and the `render_as_batch` option you used before still goes here.
- **`register_cli` and `register_error_handlers`** are small helper functions, so `create_app` stays
  short and readable. They sit at the bottom of the file, and Python is happy to find them when
  `create_app` runs, since by then the whole file has loaded.
- **`return app`** is the most important line. Forget it, and you get `None`, and a confusing error.

There's no more `app = ...` at the top level of the package. Anything that said
`from tasktrail import app` will break, and you'll hunt for it below.

## Does Flask still find the app?

Your commands say `flask --app tasktrail ...`. Flask is clever here. If the package has no `app`
variable, it looks for a function named **`create_app`** (or `make_app`) and calls it for you. So
all your existing commands keep working, unchanged: `flask --app tasktrail run`, `routes`, `shell`, `db upgrade`
and `seed`. Let's find out.

```
uv run flask --app tasktrail routes --sort rule
```

Compare the output with your "before" snapshot from Lesson 8.1, or with the table you got at the end
of 8.1. It should be identical.

Then check your Makefile targets:

```
make run
```

Visit `http://localhost:8000`, log in and click around. Then stop the server with `Ctrl+C` and run:

```
make seed
make check
```

If you prefer to be explicit, you can write the factory out: `--app "tasktrail:create_app()"`. It does
the same, and you don't need it here.

## Hunt for leftover imports

Anything else that imported the global `app` needs fixing. Search for it. Use VS Code's **Find in
Files** for `import app` and `tasktrail import`, or:

**macOS (Terminal):**

```bash
grep -rnE "import app|tasktrail import|from tasktrail" src tests scripts 2>/dev/null
```

**Windows (PowerShell):**

```powershell
Select-String -Path (Get-ChildItem -Recurse -Include *.py -Path src,tests,scripts -ErrorAction SilentlyContinue) -Pattern "import app|tasktrail import|from tasktrail"
```

Imports of things *inside* the package, like `from .models import db`, are fine. What you're looking for is
one that grabs `app` itself. If you find one, and it is a script that needs an app, change it to:

```python
from tasktrail import create_app

app = create_app()
with app.app_context():
    ...  # your database code
```

Why `app_context()`? Anything that touches `db` or `current_app` has to run "inside" an app. Flask
sets this up for you during a web request, and in `flask shell` and CLI commands. In a plain script,
you have to ask for it with `with app.app_context():`. (Your `seed` command and your `flask shell`
already get one for free.)

## Prove it: two apps at once

Now for the payoff. Open a shell:

```
uv run flask --app tasktrail shell
```

```python
>>> from tasktrail import create_app
>>> first = create_app()
>>> second = create_app()
>>> first is second
False
>>> first.config["APP_NAME"]
'TaskTrail'
>>> second.config["APP_NAME"] = "Changed"
>>> first.config["APP_NAME"]
'TaskTrail'
```

Two apps, two sets of settings, and changing one doesn't touch the other. That's what the factory
gives you, and it's what makes it possible for each test (Module 9) to build its own clean app.

Now check that a fresh app really works end to end:

```python
>>> client = first.test_client()
>>> client.get("/").status_code
200
>>> client.get("/projects").status_code
302
```

The home page opens, and a private page redirects a logged-out visitor, just as the audit in 7.6
said it should. Run the full audit script from Lesson 7.6 against `first`, if you like. Use
`first.url_map` where it said `app.url_map`.

Finally, commit:

```
git add .
git commit -m "Wrap app setup in a create_app factory"
```

## Try it

1. Do the lesson end to end, and commit.
2. Run the `routes` comparison, `make run`, `make seed` and `make check`.
3. In `flask shell`, create two apps and prove they're separate.
4. Break something on purpose: delete the `return app` line, then run
   `uv run flask --app tasktrail routes`. Read the error, and put the line back.
5. Break another: comment out `login_manager.init_app(app)` and visit `/projects` logged out.
   Read the error, and put it back.
6. Add a custom setting inside `create_app`, such as `app.config["GREETING"] = "Hello"`,
   and read it back in the shell with `first.config["GREETING"]`.

## If something goes wrong

| What you see                                                                                                           | What it probably means                                                     | What to do                                                                                        |
|------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| `flask.cli.NoAppException: Failed to find Flask application or factory in module 'tasktrail'`                          | Flask can't find `create_app`                                              | Check the function is named exactly `create_app`, at the top level of `__init__.py`, not indented |
| `NoAppException: ... factory 'create_app' ... did not return a Flask object` (or similar)                              | The function returns nothing                                               | Add `return app` as the last line of `create_app`                                                 |
| `ImportError: cannot import name 'app' from 'tasktrail'`                                                               | Something still imports the old global `app`                               | Find it with the search above; use `create_app()`, or `current_app` inside a request              |
| `ImportError: ... most likely due to a circular import`                                                                | A file imports from `__init__.py`, or `extensions.py` imports a blueprint  | Keep imports one-way: blueprints import extensions and models; extensions import only models      |
| `RuntimeError: Working outside of application context.`                                                                | Code touches `db` or `current_app` with no app running                     | In a script, wrap it in `with app.app_context():`                                                 |
| `RuntimeError: The session is unavailable because no secret key was set.`                                              | `SECRET_KEY` isn't set on the app                                          | Check `app.config["SECRET_KEY"] = ...` is inside `create_app`, before it returns                  |
| `RuntimeError: ... SQLAlchemy ... was not registered on the app` or `Either 'SQLALCHEMY_DATABASE_URI' ... must be set` | `db.init_app(app)` is missing, or runs before the URI is set               | Set the config first, then call `db.init_app(app)`                                                |
| `BuildError ... 'auth.login'` for the login page                                                                       | `auth` blueprint isn't registered                                          | Add `app.register_blueprint(auth.bp)`                                                             |
| `AttributeError: 'Migrate' object has no attribute ...` or `flask db` commands vanish                                  | `migrate.init_app(...)` is missing or has wrong arguments                  | Use `migrate.init_app(app, db, render_as_batch=True)`                                             |
| Everyone gets logged out, or login does nothing                                                                        | `login_manager.init_app(app)` is missing, or the `user_loader` didn't load | Check the init line, and that `extensions.py` still has the `@login_manager.user_loader` function |
| `ValueError: The name 'main' is already registered for a different blueprint`                                          | You called `create_app` and registered blueprints somewhere else, too      | Register blueprints only in `create_app`                                                          |
| Forms fail with "The CSRF session token is missing"                                                                    | `csrf.init_app(app)` is missing                                            | Add it inside `create_app`                                                                        |

## Check yourself

- What is an application factory? What does `create_app` return?
- Why can't a test comfortably use a single global `app`?
- What's the difference between creating an extension and calling `init_app`?
- Why do extensions live in `extensions.py` and not `__init__.py`?
- What is a circular import? How did the file layout avoid one?
- How does `flask --app tasktrail` find your app without a variable called `app`?
- When do you need `with app.app_context():`?
- How did you prove two apps are independent?

## What's next

The factory still has settings written straight into it, including a secret key that's in your
code, and in your **public** repo. In Lesson 8.3 you'll move settings into configuration classes and a
`.env` file that Git never sees, and replace that placeholder key with a real, random one.

| [← Previous: Lesson 01](01-blueprints.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-configuration-and-secrets.md) |
|:------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|
