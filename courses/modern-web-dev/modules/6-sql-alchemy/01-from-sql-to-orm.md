| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-defining-models.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------:|

# Module 06: SQLAlchemy and Migrations
## Lesson 01: From SQL to ORM

## What you'll learn

In Module 5 you talked to a database in its own language, SQL, by typing into the
`sqlite3` shell. TaskTrail is written in Python, though, so it needs a way to talk
to the database from *inside* the app. You could do that by building SQL strings in
Python and passing them to the database. That works, but it's tedious, easy to get
wrong, and risky: gluing user input into SQL text is how a famous kind of attack
called *SQL injection* happens.

An **ORM** (object-relational mapper) solves this. You describe your tables as
Python classes, and the ORM turns your Python code into SQL, runs it, and turns the
rows that come back into Python objects. In this lesson you'll install one and
connect it to your app. You won't define any tables yet, because that's Lesson 6.2.

By the end of this lesson you'll be able to:

- Explain what an ORM is and what it saves you
- Name the three main parts of SQLAlchemy: the **engine**, the **session** and the
  **model**
- Install Flask-SQLAlchemy and Flask-Migrate
- Point your app at a SQLite database file
- Run a first statement through the session, in `flask shell`

Make sure you're on your `module-06` branch (`git branch` shows it with a `*`).

## What an ORM does for you

Compare the two ways of asking for one project. In SQL, you wrote:

```sql
SELECT * FROM projects WHERE id = 1;
```

With SQLAlchemy, you'll write something like this, in Python:

```python
project = db.session.get(Project, 1)
print(project.name)
```

You get back a Python **object**, with `.name` and `.description` attributes, instead
of a row of values. And changing it is just changing the object:

```python
project.name = "Learn Flask properly"
db.session.commit()
```

Behind the scenes, SQLAlchemy wrote and ran an `UPDATE ... WHERE id = 1` for you. The
mapping goes like this:

| In the database      | In Python                               |
|----------------------|-----------------------------------------|
| A table (`projects`) | A class (`Project`)                     |
| A row                | An object (one `Project`)               |
| A column (`name`)    | An attribute (`project.name`)           |
| A foreign key        | A link between objects (`task.project`) |

It's not magic, and it doesn't replace SQL. It writes the *routine* SQL for you, so
you can spend your time on the interesting parts. And because you've written SQL by
hand, you'll always be able to see what it's doing.

## The three parts

SQLAlchemy has a few moving parts. You'll meet them all in this module, but three
matter right now:

- The **engine** is the connection to the database. You make one, and it lives for
  as long as your app does. Flask-SQLAlchemy creates it for you.
- The **session** is a *unit of work*. You use it to ask for rows and to make
  changes. Nothing is saved until you call `commit()`, and if something goes wrong
  you call `rollback()` to undo. It's the same idea as `BEGIN`, `COMMIT` and
  `ROLLBACK` from Lesson 5.3.
- A **model** is a Python class that stands for one table. You'll write your first
  ones in the next lesson.

```
your code  →  session  →  engine  →  tasktrail.db
(objects)     (unit of      (the        (the file on
              work)         connection)  your disk)
```

You'll write nearly all your code against the session and the models. The engine
mostly sits quietly in the middle.

## Step 1: install the libraries

You need two new packages: **Flask-SQLAlchemy**, which connects SQLAlchemy to Flask
(and brings SQLAlchemy itself along), and **Flask-Migrate**, which you'll use in
Lesson 6.6 to change your tables safely. Install both now, so you don't have to stop
and install again later:

```
uv add flask-sqlalchemy flask-migrate
```

Remember that `uv add` installs the packages **and** records them in
`pyproject.toml`, so a new copy of your project can get them with `uv sync`. Then
update the `check` target in your `Makefile`:

```make
check:
	uv run verify_env.py --stage 6
```

(The line under the target starts with a **tab**, not spaces.) Run the checks:

```
make check
```

Stage 6 includes everything from earlier modules, plus SQLAlchemy, Flask-SQLAlchemy
and Flask-Migrate. If any line fails, follow the hint next to it.

## Step 2: create the `db` object

Create a new file, `src/tasktrail/models.py`. For now it only sets up the shared
database object. You'll add the models to it in Lesson 6.2.

```python
import sqlite3

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """The base class that every model will inherit from."""


db = SQLAlchemy(model_class=Base)


@event.listens_for(Engine, "connect")
def turn_on_sqlite_foreign_keys(dbapi_connection, connection_record):
    """SQLite ignores foreign keys unless you ask, every time you connect."""
    if isinstance(dbapi_connection, sqlite3.Connection):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.close()
```

Let's read it:

- `Base` is the parent class for all our models. SQLAlchemy keeps track of every
  class that inherits from it, which is how it knows which tables exist. It has no
  body of its own, so the docstring is all it needs.
- `db = SQLAlchemy(model_class=Base)` creates the object that you'll import
  everywhere you need the database. It holds the engine, the session, and a few
  helpers. At this point it isn't attached to any app yet.
- The function at the bottom fixes something you'll remember from Lesson 5.3.
  SQLite **doesn't enforce foreign keys** unless you run
  `PRAGMA foreign_keys = ON` on every connection, and forgetting it means broken
  references go unnoticed. The `@event.listens_for(Engine, "connect")` line says
  "run this function every time a new connection is opened". The `isinstance`
  check makes sure it only does that for SQLite. In Module 10 we'll switch to
  PostgreSQL, which doesn't understand `PRAGMA`, and the same code will keep
  working.

## Step 3: connect it to the app

Open `src/tasktrail/__init__.py`. First, import the object with the other imports
from your own package at the top (they begin with a dot):

```python
from .models import db
```

Then, just after the line `csrf = CSRFProtect(app)`, add:

```python
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasktrail.db"
db.init_app(app)
```

Two lines, and a lot going on:

- `SQLALCHEMY_DATABASE_URI` is the **address** of the database, written as a URL.
  The start, `sqlite://`, says which kind of database it is. After it comes the
  location. With a *relative* name like `tasktrail.db`, Flask-SQLAlchemy puts the
  file in your app's **instance folder**, which is a folder named `instance` beside
  your `src` folder. Flask uses this folder for files that belong to *this copy* of
  the app and aren't part of your source code, which makes it the right home for a
  database.
- `db.init_app(app)` attaches the `db` object to your app, and creates the engine
  with this address. The two-step pattern (make `db` first, attach it to an app
  later) means `models.py` can create `db` without needing the app, and the app can
  import `db` without a circular import.

Later, in Module 10, the address will change to a PostgreSQL one, something like
`postgresql+psycopg://user:password@host/dbname`. Everything else in your code
stays the same. That's one of the big benefits of an ORM.

## Step 4: keep the database out of Git

The database file is data, not source code, and you don't want it in a public
repository. The new `instance/` folder is where it'll live. Add this line to your
`.gitignore`:

```
instance/
```

Check that it works once the file exists, at the end of this lesson, with
`git status`. You shouldn't see `instance/` in the list.

## Step 5: try it in `flask shell`

Time to talk to the database. Flask has a built-in way to open a Python prompt with
your app loaded:

```
uv run flask --app tasktrail shell
```

You'll see a banner, then a `>>>` prompt. At it, type these lines one at a time:

```python
>>> from sqlalchemy import text
>>> from tasktrail.models import db
>>> db.session.execute(text("SELECT sqlite_version()")).scalar()
'3.45.1'
```

(Your version number will differ.) That's a statement travelling all the way down:
your code, to the session, to the engine, to SQLite and back. Look at the pieces:

- `text("...")` marks a string as raw SQL that you've written yourself.
- `db.session.execute(...)` sends it to the database.
- `.scalar()` says "give me the single value in the first row".

Now check the foreign key switch from Step 2 is working:

```python
>>> db.session.execute(text("PRAGMA foreign_keys")).scalar()
1
```

`1` means *on*. If you see `0`, the listener in `models.py` isn't running, so check
Step 2. Last, look at where the database address points:

```python
>>> db.engine.url
sqlite:////home/you/tasktrail/instance/tasktrail.db
```

That's the full path to the file. Leave the shell with `exit()`.

You won't often write raw SQL like this again. From the next lesson you'll use the
models and let SQLAlchemy write it. It's good to know the way down is always open,
though, for the odd query that's easier to write by hand.

## Step 6: look at the file

The first connection created the database. Let's check it from the `sqlite3` shell
you know from Module 5:

```
sqlite3 instance/tasktrail.db ".tables"
```

It prints nothing, because there are no tables yet. That's right. In SQLite, a
database file with nothing in it is perfectly valid, and the file may even be
empty (0 bytes) until the first table is made. You'll fill it in the next lessons.

Check Git is ignoring it:

```
git status
```

You should see changes to `pyproject.toml`, `uv.lock`, `Makefile`, `.gitignore`,
`src/tasktrail/__init__.py` and the new `src/tasktrail/models.py`, but nothing from
`instance/`.

## Try it

1. Install the packages, update the Makefile, create `models.py`, and connect it
   in `__init__.py`.
2. Run `make check`, and `uv run flask --app tasktrail run --debug --port 8000`.
   Visit the app and click around. Everything should work as before, since you
   haven't changed what the pages do.
3. In `flask shell`, run the three statements from Step 5.
4. In the shell, try `db.session.execute(text("SELECT 1 + 1")).scalar()`, then a
   statement with an error such as `text("SELEKT 1")`. Read the error, and notice
   the last line says what the *database* said (`syntax error`).
5. Look for the file with `ls instance` (macOS) or `dir instance` (PowerShell).
6. Commit your work:

   ```
   git add .
   git commit -m "Add Flask-SQLAlchemy and connect to SQLite"
   ```

## If something goes wrong

| What you see                                                                       | What it probably means                                              | What to do                                                                                                                   |
|------------------------------------------------------------------------------------|---------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `[FAIL] Package: flask-sqlalchemy` (or `flask-migrate`)                            | The package isn't installed in this project                         | `uv add flask-sqlalchemy flask-migrate`, then `make check` again                                                             |
| `ModuleNotFoundError: No module named 'flask_sqlalchemy'`                          | You ran Python outside the project environment                      | Run things with `uv run ...`, not plain `python`                                                                             |
| `make check` still runs an earlier stage                                           | The Makefile wasn't updated                                         | Change it to `--stage 6`, and check the line starts with a tab                                                               |
| `RuntimeError: Either 'SQLALCHEMY_DATABASE_URI' or 'SQLALCHEMY_BINDS' must be set` | The config line is missing, or comes *after* `db.init_app(app)`     | Put the `app.config[...]` line **before** `db.init_app(app)`                                                                 |
| `RuntimeError: Working outside of application context`                             | You used `db.session` from plain Python, not `flask shell`          | Use `uv run flask --app tasktrail shell`. It sets up the app for you                                                         |
| `ImportError: cannot import name 'db' from 'tasktrail.models'`                     | A typo, or `models.py` is in the wrong place                        | Check the file is `src/tasktrail/models.py` and defines `db = SQLAlchemy(...)`                                               |
| `ImportError: attempted relative import with no known parent package`              | You ran a file in `src/tasktrail` directly                          | Use `flask run` or `flask shell`. Don't run package files with `python file.py`                                              |
| `sqlalchemy.exc.ArgumentError: Could not parse SQLAlchemy URL`                     | A typo in the address                                               | It should be exactly `sqlite:///tasktrail.db` (three slashes)                                                                |
| `PRAGMA foreign_keys` prints `0`                                                   | The listener in `models.py` isn't registered                        | Check the `@event.listens_for(Engine, "connect")` line, and that `models.py` is imported (the `from .models import db` line) |
| `sqlite3: no such file` or `.tables` finds nothing                                 | The file isn't created until the first connection                   | Run a statement in `flask shell` first (Step 5), then try again                                                              |
| `instance/` shows in `git status`                                                  | `.gitignore` doesn't list it                                        | Add `instance/` on its own line, and run `git status` again                                                                  |
| `sqlalchemy.exc.OperationalError: unable to open database file`                    | The instance folder can't be created, or the address has a bad path | Check the address is `sqlite:///tasktrail.db`, and that you can write to the project folder                                  |

## Check yourself

- What does an ORM do, and what does it *not* do?
- What are the engine, the session and a model? Which one do you use most?
- Why isn't anything saved until you call `commit()`?
- Why do we create `db` in `models.py` and attach it to the app later, with
  `init_app`?
- What's the instance folder, and why does the database live there instead of in
  `src`?
- Why do we turn on `PRAGMA foreign_keys` ourselves? What would happen if we
  didn't?
- Which part of your code would have to change if you moved to PostgreSQL?
- Why do we write the 2.0 style only?

## What's next

You have a connection to a database, and the database is empty. In Lesson 6.2 you'll
describe TaskTrail's tables as Python classes, `Project` and `Task`, and compare
them with the SQL you wrote in Module 5. That'll be your first real model.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-defining-models.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------:|
