| [← Previous: Lesson 01](01-from-sql-to-orm.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-creating-and-querying.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|

# Module 06: SQLAlchemy and Migrations
## Lesson 02: Defining models

## What you'll learn

In Module 5 you described TaskTrail's tables in SQL, with `CREATE TABLE`. Now you'll
describe them again, in Python. Each table becomes a **model**: a class whose
attributes are the columns. SQLAlchemy can read those classes and build the tables
from them.

It may feel like doing the same job twice, and for this one lesson it is, which is
useful. You'll see your SQL and your Python side by side, so you can check you
understand both.

By the end of this lesson you'll be able to:

- Write a model class with typed columns, using `Mapped` and `mapped_column`
- Say whether a column can be empty, just by reading its type
- Choose between a Python-side default and a database-side default
- Add constraints (`unique`, `CHECK`) to a model
- Ask SQLAlchemy to build the tables, and look at the SQL it wrote
- Compare the result with the tables you wrote by hand in Module 5

There's nothing new to install. Make sure you're on your `module-06` branch.

## A first model

Open `src/tasktrail/models.py`. Here's the `Project` model. Don't type it in yet.
Read it first, and compare it with the `CREATE TABLE projects` from Lesson 5.3:

```python
class Project(db.Model):
    __tablename__ = "projects"
    __table_args__ = (
        CheckConstraint("length(name) BETWEEN 1 AND 80", name="name_length"),
        CheckConstraint("length(description) <= 500", name="description_length"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    description: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
```

Taking it a piece at a time:

- **`class Project(db.Model)`** makes this class a model. Inheriting from `db.Model`
  is how SQLAlchemy discovers it.
- **`__tablename__`** is the name of the table. (Without it SQLAlchemy invents one
  from the class name. Being explicit means there are no surprises.)
- **`id: Mapped[int] = mapped_column(primary_key=True)`** is one column. The part
  after the colon, `Mapped[int]`, is a **type annotation**. It says "this attribute
  holds an integer". `mapped_column(...)` adds the database details, such as "this
  is the primary key". An integer primary key is auto-numbered by SQLite, just like
  `INTEGER PRIMARY KEY` was in Module 5.
- **`name: Mapped[str] = mapped_column(String(80))`** is a text column, with a
  maximum length of 80.
- **`description: Mapped[str | None]`** is a text column that **may be empty**. The
  `| None` is the important part. We'll look at it next.
- **`__table_args__`** is where table-level rules go, here two `CHECK` constraints
  with names, just as in your SQL.

### `Mapped[str]` or `Mapped[str | None]`?

This is the single most useful thing to remember about models. In the 2.0 style, the
type tells SQLAlchemy whether the column allows `NULL`:

| You write            | The column is | In SQL        |
|----------------------|---------------|---------------|
| `Mapped[str]`        | required      | `NOT NULL`    |
| `Mapped[str \ None]` | optional      | allows `NULL` |

So `name` is required, and `description` is optional. It reads like English, and
Python's type checkers and your editor understand it too. Compare it with Module 5,
where you had to remember to write `NOT NULL` on every line.

### Column types

You'll mostly need these:

| Python type | In a model                                                           | SQL type   |
|-------------|----------------------------------------------------------------------|------------|
| `int`       | `Mapped[int]`                                                        | `INTEGER`  |
| `str`       | `Mapped[str]` (any length), or `mapped_column(String(80))` (limited) | `VARCHAR`  |
| long text   | `mapped_column(Text)`                                                | `TEXT`     |
| `bool`      | `Mapped[bool]`                                                       | `BOOLEAN`  |
| `float`     | `Mapped[float]`                                                      | `FLOAT`    |
| `date`      | `Mapped[date]`                                                       | `DATE`     |
| `datetime`  | `Mapped[datetime]`                                                   | `DATETIME` |

SQLite is relaxed about types, and treats a `VARCHAR(80)` just like `TEXT`. (That's
why we add `CHECK` constraints to enforce the length.) Stricter databases like
PostgreSQL will enforce the `80` for you. Writing the right type now means your
models are ready for that.

## Defaults: Python-side or database-side

A default value is what a column gets when you don't give one. There are two kinds,
and they work differently:

- A **Python-side default**, `mapped_column(default="todo")`. SQLAlchemy fills in the
  value *itself*, before it sends the `INSERT`. It only happens when you create rows
  through the models.
- A **server-side default**, `mapped_column(server_default=func.now())`. The default
  is written into the table's definition, and the *database* fills it in. It works
  for any `INSERT`, even one typed by hand in `sqlite3`.

`func.now()` means "call the database's own `now` function". That's how
`created_at` gets filled in with the moment the row was created, without any of your
code doing it. As a rule, use a server-side default for things the *database* knows
(like the current time), and a Python-side default for ordinary values.

## The `Task` model

Now the second table. Compare it with `CREATE TABLE tasks` from Lesson 5.3:

```python
class Task(db.Model):
    __tablename__ = "tasks"
    __table_args__ = (
        CheckConstraint("length(title) BETWEEN 1 AND 100", name="title_length"),
        CheckConstraint(
            "status IN ('todo', 'in_progress', 'done')", name="valid_status"
        ),
        CheckConstraint("priority BETWEEN 1 AND 3", name="valid_priority"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    notes: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), default="todo")
    priority: Mapped[int] = mapped_column(default=2)
    due_date: Mapped[date | None]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id", ondelete="CASCADE")
    )
```

A few things to notice:

- **`status` is a plain string with a `CHECK`.** SQLAlchemy does have an `Enum`
  type, but a string plus a named constraint is what you wrote in Module 5, and it
  keeps the values (`'in_progress'`) identical to the ones your forms and templates
  already use.
- **`due_date: Mapped[date | None]`** has no `mapped_column(...)` at all. When you
  have nothing extra to say, the annotation alone is enough: SQLAlchemy sees
  "optional date" and builds a nullable `DATE` column. In Module 5 we stored dates
  as text. Here, SQLAlchemy gives you real Python `date` objects in your code, and
  stores `'2026-12-01'`-style text in SQLite. That's the same format as before.
- **`project_id`** is the foreign key. `ForeignKey("projects.id", ondelete="CASCADE")`
  says "this must match a row in `projects`, and if that project is deleted, delete
  its tasks too". It's exactly the `REFERENCES projects (id) ON DELETE CASCADE` you
  wrote by hand. Notice the string `"projects.id"` uses the **table** name and column
  name, not the class name.
- We've added `created_at` to both tables. It wasn't in Module 5's design, but it's
  nearly always useful, and it shows server-side defaults at work.
- There are no `user_id` columns yet. Users arrive in Module 7.

You might wonder why `Project` doesn't yet know about its tasks, and `Task` doesn't
know about its project. They don't, because those links, such as `project.tasks`,
come in Lesson 6.4. For now, a task just stores the project's id, the same as in SQL.

## Step 1: write the models

Update `src/tasktrail/models.py`. Replace its whole contents with this version. It
keeps everything from Lesson 6.1, and adds the imports, one small change to
`Base`, and the two models:

```python
import sqlite3
from datetime import date, datetime

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    MetaData,
    String,
    Text,
    event,
    func,
)
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """The base class that every model will inherit from."""

    # Give every constraint a predictable name. Lesson 6.6 (migrations) needs
    # this, because SQLite can only change a named constraint.
    metadata = MetaData(
        naming_convention={
            "ix": "ix_%(column_0_label)s",
            "uq": "uq_%(table_name)s_%(column_0_name)s",
            "ck": "ck_%(table_name)s_%(constraint_name)s",
            "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
            "pk": "pk_%(table_name)s",
        }
    )


db = SQLAlchemy(model_class=Base)


@event.listens_for(Engine, "connect")
def turn_on_sqlite_foreign_keys(dbapi_connection, connection_record):
    """SQLite ignores foreign keys unless you ask, every time you connect."""
    if isinstance(dbapi_connection, sqlite3.Connection):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.close()


class Project(db.Model):
    __tablename__ = "projects"
    __table_args__ = (
        CheckConstraint("length(name) BETWEEN 1 AND 80", name="name_length"),
        CheckConstraint("length(description) <= 500", name="description_length"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    description: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    def __repr__(self):
        return f"<Project {self.id}: {self.name}>"


class Task(db.Model):
    __tablename__ = "tasks"
    __table_args__ = (
        CheckConstraint("length(title) BETWEEN 1 AND 100", name="title_length"),
        CheckConstraint(
            "status IN ('todo', 'in_progress', 'done')", name="valid_status"
        ),
        CheckConstraint("priority BETWEEN 1 AND 3", name="valid_priority"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    notes: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), default="todo")
    priority: Mapped[int] = mapped_column(default=2)
    due_date: Mapped[date | None]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id", ondelete="CASCADE")
    )

    def __repr__(self):
        return f"<Task {self.id}: {self.title}>"
```

Two small extras:

- **`naming_convention`** gives every constraint and key a predictable name, such as
  `ck_tasks_valid_status`. It's one of those things that looks like needless fuss
  now and saves a lot of trouble in Lesson 6.6, so we set it up before any tables
  exist.
- **`__repr__`** says how an object should print. Without it, a task prints as
  `<Task object at 0x10f2c...>`. With it, you get `<Task 2: Learn Jinja>`, which is
  much easier to read in the shell.

The `CheckConstraint` text is plain SQL, inside a string. SQLAlchemy doesn't
translate it, it just passes it along.

## Step 2: see the SQL it writes

Before building anything, ask SQLAlchemy what it *would* run. Open the shell:

```
uv run flask --app tasktrail shell
```

```python
>>> from sqlalchemy.schema import CreateTable
>>> from tasktrail.models import db, Project, Task
>>> print(CreateTable(Task.__table__).compile(db.engine))
```

You'll see something like this (spacing and quotes can vary a little):

```sql
CREATE TABLE tasks (
	id INTEGER NOT NULL,
	title VARCHAR(100) NOT NULL,
	notes TEXT,
	status VARCHAR(20) NOT NULL,
	priority INTEGER NOT NULL,
	due_date DATE,
	created_at DATETIME DEFAULT (CURRENT_TIMESTAMP) NOT NULL,
	project_id INTEGER NOT NULL,
	CONSTRAINT pk_tasks PRIMARY KEY (id),
	CONSTRAINT ck_tasks_title_length CHECK (length(title) BETWEEN 1 AND 100),
	CONSTRAINT ck_tasks_valid_status CHECK (status IN ('todo', 'in_progress', 'done')),
	CONSTRAINT ck_tasks_valid_priority CHECK (priority BETWEEN 1 AND 3),
	CONSTRAINT fk_tasks_project_id_projects FOREIGN KEY(project_id) REFERENCES projects (id) ON DELETE CASCADE
)
```

That's your own Module 5 table, with a few differences you can now explain. Check:

- Which columns are `NOT NULL`, and why? (The ones annotated `Mapped[x]`.)
- Why does `status` have no `DEFAULT` clause, while `created_at` does? (`status` has
  a Python-side default, and `created_at` has a server-side one.)
- Where did `ck_tasks_valid_status` come from? (The naming convention, joining the
  table name and the name you gave it.)

## Step 3: build the tables

Still in the shell, ask SQLAlchemy to create every table it knows about:

```python
>>> db.create_all()
```

`create_all()` looks at every model, and creates any table that doesn't exist yet.
If a table already exists, it **leaves it alone**. That last part matters. It never
changes a table that exists, so it can't update a table after you edit a model.
That's what migrations are for, and you'll switch to them in Lesson 6.6. Until then,
`create_all()` is a handy shortcut, and when we change a model we'll simply start
over. Leave the shell with `exit()`.

Now look at the real thing from outside, with the tool you know:

```
sqlite3 instance/tasktrail.db ".tables"
sqlite3 instance/tasktrail.db ".schema tasks"
```

You should see `projects` and `tasks`, and the same `CREATE TABLE` you printed
above. Compare it, line by line, with Lesson 5.3.

## Step 4: starting over

You'll sometimes want to throw the database away and rebuild it, for example after
changing a model. For now, the simplest way is to delete the file, and run
`create_all()` again:

**macOS (Terminal):**

```bash
rm instance/tasktrail.db
uv run flask --app tasktrail shell
```

**Windows (PowerShell):**

```powershell
Remove-Item instance\tasktrail.db
uv run flask --app tasktrail shell
```

and then `db.create_all()` again at the prompt. (There's also `db.drop_all()`, which
removes the tables. Deleting the file does the same job, and it also clears out
anything that was left over.) Because your sample data will come from a script in
the next lesson, throwing the database away costs you nothing yet.

## Try it

1. Write the `Project` and `Task` models, and the updated `Base`.
2. Print the `CREATE TABLE` statement for `Project`, and compare it with
   Lesson 5.3.
3. Run `db.create_all()`, then check `.tables` and `.schema projects` in `sqlite3`.
4. Call `db.create_all()` a second time. What happens? Why?
5. Change a model: add `colour: Mapped[str | None]` to `Project`. Run
   `db.create_all()` again, then check `.schema projects`. Is the new column there?
   (It won't be. Why not?) Remove the line, and start over with a fresh database.
6. Try making `title` optional by changing `Mapped[str]` to `Mapped[str | None]`,
   and print the `CREATE TABLE` again. Which word disappears?
7. Commit your work:

   ```
   git add .
   git commit -m "Add Project and Task models"
   ```

## If something goes wrong

| What you see                                                                                                                 | What it probably means                                                                        | What to do                                                                                              |
|------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| `sqlalchemy.exc.ArgumentError: Type annotation for "Task.title" can't be correctly interpreted` (or `MappedAnnotationError`) | An attribute is missing its `Mapped[...]` annotation, or uses the old `db.Column(...)` style  | Write `title: Mapped[str] = mapped_column(...)`, with the colon and `Mapped`                            |
| `NameError: name 'Mapped' is not defined` (or `String`, `Text`, `func`, `date`)                                              | A missing import                                                                              | Check the import block from Step 1 is complete                                                          |
| `sqlalchemy.exc.NoReferencedTableError: Foreign key ... could not find table 'projects'`                                     | The `ForeignKey` string doesn't match a table name                                            | Use the **table** name and column, `"projects.id"`, not the class name `Project`                        |
| `sqlalchemy.exc.InvalidRequestError: Table 'projects' is already defined for this MetaData`                                  | `models.py` is imported under two different names                                             | Import it only as `from .models import ...` or `from tasktrail.models import ...`                       |
| `sqlalchemy.exc.ArgumentError: Mapper ... could not assemble any primary key columns`                                        | A model has no `primary_key=True` column                                                      | Add `id: Mapped[int] = mapped_column(primary_key=True)`                                                 |
| `RuntimeError: Working outside of application context`                                                                       | You ran `db.create_all()` in plain Python                                                     | Use `uv run flask --app tasktrail shell`                                                                |
| `db.create_all()` runs, but a new column isn't in the table                                                                  | `create_all()` never alters an existing table                                                 | Delete `instance/tasktrail.db` and run it again. Lesson 6.6 shows the proper way                        |
| `.tables` shows nothing                                                                                                      | `create_all()` wasn't run, or ran against a different file                                    | Run it in the shell, and check `db.engine.url` points at `instance/tasktrail.db`                        |
| `sqlalchemy.exc.OperationalError: ... already exists`                                                                        | Tables were created outside SQLAlchemy, for example by running a Module 5 script on this file | Delete `instance/tasktrail.db` and start again. Keep `practice.db` and `instance/tasktrail.db` separate |
| `TypeError: unsupported operand type(s) for \|: 'type' and 'NoneType'`                                                       | An older Python version that can't read `str \| None`                                         | Run `uv run python --version`. You need Python 3.10 or newer                                            |
| The printed SQL looks different from the lesson                                                                              | SQLAlchemy and SQLite versions vary a little                                                  | Look for the same columns, `NOT NULL`s and constraints. Spacing and quoting don't matter                |

## Check yourself

- What does `Mapped[str | None]` mean, compared with `Mapped[str]`?
- What's the difference between `default=` and `server_default=`? When would the
  difference matter?
- Why does `ForeignKey("projects.id")` use a string with the table name?
- What does `create_all()` do, and what *won't* it do?
- Why do we give every constraint a name?
- Why is `status` a string with a `CHECK`, and not an `Enum`?
- Which things in your Module 5 SQL appear again in the models, and which are new?

## What's next

You have tables, and they're empty. In Lesson 6.3 you'll put data into them through
the session, ask for it back with `select()`, and turn on the SQL echo, so you can
watch every statement SQLAlchemy sends. Then you'll write a seed script to load
TaskTrail's sample data, and make the project pages read from the database.

| [← Previous: Lesson 01](01-from-sql-to-orm.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-creating-and-querying.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|
