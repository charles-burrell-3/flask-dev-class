| [← Previous: Lesson 02](02-defining-models.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-relationships.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------:|

# Module 06: SQLAlchemy and Migrations
## Lesson 03: Creating and querying

## What you'll learn

You have tables, and they're empty. In this lesson you'll fill them, read the data
back, change it and delete it, all through the session. You'll also turn on the
**SQL echo**, so you can watch every statement SQLAlchemy writes on your behalf, and
check it against the SQL you wrote by hand in Module 5.

Then you'll write a **seed script**: a command that resets the database and loads
TaskTrail's sample data, so you (and everyone else on the course) can start from
identical rows whenever you like.

By the end of this lesson you'll be able to:

- Add, change and delete rows with `db.session`, and save them with `commit()`
- Read rows with `select()`, `where()` and `order_by()`
- Choose between `.all()`, `.first()`, `.one_or_none()` and `db.session.get()`
- Explain what `flush()`, `commit()` and `rollback()` each do
- Read the SQL echo
- Recover from a database error, and say why you must `rollback()` first
- Reset your database and load the sample data with one command

There's nothing new to install. Make sure you're on your `module-06` branch, and
that your models from Lesson 6.2 are in place.

> **Where the pages stand.** In this lesson you work in the shell and in a script.
> The TaskTrail *pages* keep using the in-memory lists, exactly as they do now. We
> switch them over all at once in Lesson 6.7, when creating, editing and deleting
> are ready too. A half-switched app, where some pages read the database and others
> write to a list, would just be confusing.

## Turn on the SQL echo

In `src/tasktrail/__init__.py`, add one line next to the other database setting:

```python
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasktrail.db"
app.config["SQLALCHEMY_ECHO"] = True
db.init_app(app)
```

(Keep it *above* `db.init_app(app)`.) From now on, every statement that SQLAlchemy
sends to the database is printed to your terminal. You'll see them in the shell, and
in the terminal where `flask run` is going. It's noisy, and that's the point. Leave
it on for the rest of this module, and switch it off, by deleting the line or setting
it to `False`, when you've finished.

## Your first rows

Start from a clean database. If you have a `tasktrail.db` from last lesson, it's
fine to keep it, as long as it has the two tables. Open the shell:

```
uv run flask --app tasktrail shell
```

```python
>>> from sqlalchemy import select
>>> from tasktrail.models import db, Project, Task
>>> db.create_all()
>>> project = Project(name="Garden", description="Spring planting")
>>> project
<Project None: Garden>
```

You made a Python object. **Nothing has gone to the database yet**, and its `id` is
`None`, because the database hands out ids when a row is inserted. To insert it:

```python
>>> db.session.add(project)
>>> db.session.commit()
```

You'll see the echo print something like this:

```
INFO sqlalchemy.engine.Engine BEGIN (implicit)
INFO sqlalchemy.engine.Engine INSERT INTO projects (name, description) VALUES (?, ?)
INFO sqlalchemy.engine.Engine [generated in 0.00021s] ('Garden', 'Spring planting')
INFO sqlalchemy.engine.Engine COMMIT
```

Read it like the SQL you know:

- **`BEGIN`** starts a transaction. The session does this for you automatically.
- **`INSERT INTO projects (name, description) VALUES (?, ?)`** is the statement.
  Notice `created_at` isn't in it, because the *database* fills that in.
- The **`?` marks** are placeholders. The real values, `('Garden', 'Spring planting')`,
  travel separately, on the next line. The database never treats them as SQL, so
  there's nothing for an attacker to inject. This is why you never need to glue
  strings together when you use an ORM.
- **`COMMIT`** makes it permanent.

Now look at the project again:

```python
>>> project.id
1
```

After the commit, the object has its id. (You'll probably see another `SELECT` in
the echo as it fetches it.) `add` puts a new object into the session's waiting list,
and `commit` sends everything on the list, and saves it, all at once.

### Three words: flush, commit, rollback

| Call                    | What it does                                                                                                               |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------|
| `db.session.flush()`    | Sends the pending changes to the database, **but doesn't save them for good**. Rows get their ids, and you can still undo. |
| `db.session.commit()`   | Flushes, then makes everything permanent.                                                                                  |
| `db.session.rollback()` | Throws away everything since the last commit.                                                                              |

You'll use `commit` and `rollback` all the time. `flush` is mostly for when you need
an object's id *before* you're ready to commit, as in the seed script below.

## Adding more

Add some tasks to the project. A task has to say which project it belongs to, so we
give it the project's id:

```python
>>> db.session.add(Task(title="Order seeds", project_id=project.id, priority=1))
>>> db.session.add(Task(title="Build planter", project_id=project.id))
>>> db.session.commit()
```

You only gave one of them a priority, and no one gave a status. Yet the second task
got priority `2`, and both are `todo`. That's the **Python-side defaults** from the
model at work. You can add several objects with `add_all([...])`, too.

## Reading rows with `select()`

To read, you build a statement with `select()`, and give it to the session. The
simplest one is every row:

```python
>>> db.session.scalars(select(Task)).all()
[<Task 1: Order seeds>, <Task 2: Build planter>]
```

The echo shows `SELECT tasks.id, tasks.title, ... FROM tasks`. Now narrow it down,
and sort it. You build the statement by chaining, and each piece matches a piece of
SQL:

```python
>>> stmt = (
...     select(Task)
...     .where(Task.status == "todo")
...     .order_by(Task.priority, Task.title)
... )
>>> db.session.scalars(stmt).all()
[<Task 1: Order seeds>, <Task 2: Build planter>]
```

| Python                                 | SQL                        |
|----------------------------------------|----------------------------|
| `select(Task)`                         | `SELECT ... FROM tasks`    |
| `.where(Task.status == "todo")`        | `WHERE status = 'todo'`    |
| `.where(...).where(...)`               | `WHERE ... AND ...`        |
| `.order_by(Task.priority, Task.title)` | `ORDER BY priority, title` |
| `.order_by(Task.title.desc())`         | `ORDER BY title DESC`      |
| `.limit(5)`                            | `LIMIT 5`                  |

A few more conditions you'll want. They're ordinary Python operators, aimed at the
*class attributes* (`Task.priority`, not `task.priority`):

| Python                              | SQL                          |
|-------------------------------------|------------------------------|
| `Task.priority <= 2`                | `priority <= 2`              |
| `Task.title.like("Buy%")`           | `title LIKE 'Buy%'`          |
| `Task.status.in_(["todo", "done"])` | `status IN ('todo', 'done')` |
| `Task.due_date.is_(None)`           | `due_date IS NULL`           |
| `Task.due_date.is_not(None)`        | `due_date IS NOT NULL`       |

Notice the last two. As in Lesson 5.2, you can't write `== None` in SQL, and
SQLAlchemy asks you to be explicit too, with `.is_(None)`. Two conditions that must
*both* hold are just two `.where(...)` calls. For "either", import `or_` from
`sqlalchemy` and write `.where(or_(cond1, cond2))`.

### What kind of result do you want?

`db.session.scalars(stmt)` returns a result you haven't unpacked yet. You finish with
one of these:

| Call             | You get               | If there's nothing                                  |
|------------------|-----------------------|-----------------------------------------------------|
| `.all()`         | A list of every match | An empty list `[]`                                  |
| `.first()`       | The first match       | `None`                                              |
| `.one_or_none()` | The single match      | `None`. Raises an error if there's *more than one*  |
| `.one()`         | The single match      | Raises an error if there are none, or more than one |

And one more way, for the most common job of all, finding a row by its primary key:

```python
>>> db.session.get(Project, 1)
<Project 1: Garden>
>>> db.session.get(Project, 99)      # returns None
```

In a *route*, you'll want a 404 page when the thing doesn't exist, as you did in
Module 4. Flask-SQLAlchemy has a shortcut, `db.get_or_404(Project, project_id)`,
which does the lookup, and stops the request with a 404 when it finds nothing. You'll
use it in Lesson 6.7.

### Counting

To count rows, use a function from SQL, the same `COUNT` as in Lesson 5.4:

```python
>>> from sqlalchemy import func
>>> db.session.scalar(select(func.count()).select_from(Task))
2
```

(`scalar`, without the *s*, returns one single value, here the number.)

## Changing and deleting

To change a row, change the object, and commit:

```python
>>> task = db.session.get(Task, 1)
>>> task.status = "in_progress"
>>> db.session.commit()
```

The echo shows `UPDATE tasks SET status=? WHERE tasks.id = ?`. SQLAlchemy noticed that
only `status` changed, so that's all it updated. And with a `WHERE` on the primary
key, you can't update every row by mistake.

To delete a row:

```python
>>> db.session.delete(task)
>>> db.session.commit()
```

That's `DELETE FROM tasks WHERE tasks.id = ?`. Compare each of these with Lesson 5.3.
It's the same SQL, and you didn't have to write it.

## When the database says no

In Module 5 you watched constraints refuse bad data. They still do. Try it:

```python
>>> db.session.add(Task(title="", project_id=1))
>>> db.session.commit()
```

You'll get a long traceback. Read the **last line**:

```
sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: ck_tasks_title_length
```

It's your `CHECK (length(title) BETWEEN 1 AND 100)` rule from the model, and the name
you gave it appears in the message. Now, the important part. Try to do anything else
in the shell:

```python
>>> db.session.scalars(select(Task)).all()
```

and you'll get an error saying `PendingRollbackError`, or "This Session's transaction
has been rolled back due to a previous exception". When a database operation fails,
the session's transaction is broken, and it refuses to carry on until you say so:

```python
>>> db.session.rollback()
>>> db.session.scalars(select(Task)).all()      # works again
```

**After any database error, call `rollback()`.** In a web app, you'll do it in an
`except` block, so one bad request can't leave a broken session behind. (Flask-
SQLAlchemy also cleans the session up at the end of every request.)

One more, to see the foreign key switch from Lesson 6.1 earn its keep:

```python
>>> db.session.add(Task(title="Orphan", project_id=999))
>>> db.session.commit()
```

`FOREIGN KEY constraint failed`. There's no project 999. Without the `PRAGMA` from
`models.py`, SQLite would have accepted it silently. Roll back again, and exit the
shell with `exit()`.

## The seed script

Typing rows into the shell is good for learning, but you'll want TaskTrail to start
with the same sample data every time, and so will everyone else. That's a **seed
script**. Yours will read the `PROJECTS` list from `sample_data.py`, which is data you
already have, and load it into the database.

Create `src/tasktrail/seed.py`:

```python
from datetime import date

from .models import Project, Task, db
from .sample_data import PROJECTS


def seed():
    """Throw away the database, and fill it with the sample data."""
    db.drop_all()
    db.create_all()

    for item in PROJECTS:
        project = Project(name=item["name"], description=item["description"])
        db.session.add(project)
        db.session.flush()  # sends the INSERT, so project.id has a value

        for t in item["tasks"]:
            due = date.fromisoformat(t["due"]) if t.get("due") else None
            db.session.add(
                Task(
                    title=t["title"],
                    status=t["status"],
                    priority=t["priority"],
                    due_date=due,
                    project_id=project.id,
                )
            )

    db.session.commit()
```

Let's read it:

- `drop_all()` and `create_all()` delete every table and build them again. It's a
  **destructive** reset, which is fine for a development database, and is also what
  makes the script repeatable. Run it twice, and you get the same result twice.
- The `flush()` is there because each task needs `project.id`, and that doesn't exist
  until the project has been inserted. Flushing sends the `INSERT` without committing
  it. If anything fails halfway, nothing is saved.
- Dates in `sample_data.py` are text like `"2026-12-01"`. The model wants real
  `date` objects, so `date.fromisoformat(...)` converts them. We pass `None` if
  a task has no due date.
- There's one `commit()`, at the very end. All the projects and all the tasks are
  saved together, or not at all.

Now make it a command. In `src/tasktrail/__init__.py`, add `import click` at the top
(Flask already depends on it, so it's installed), and import the function with the
other imports from your package:

```python
from .seed import seed
```

Then, below the `db.init_app(app)` line, add:

```python
@app.cli.command("seed")
def seed_command():
    """Reset the database and load the sample data."""
    seed()
    click.echo("Database reset, and sample data loaded.")
```

`@app.cli.command("seed")` adds a new command to the `flask` tool, and runs it inside
your app's context. Try it:

```
uv run flask --app tasktrail seed
```

You'll see a flood of echo lines (`DROP TABLE`, `CREATE TABLE`, lots of `INSERT`s),
and then the message. It's also worth having in the Makefile. Add a target:

```make
seed:
	uv run flask --app tasktrail seed
```

(Tab, not spaces.) Now `make seed` does it. If your Makefile has a `.PHONY` line,
add `seed` to it.

## Check it with the `sqlite3` shell

You've used the ORM to write the data. Now confirm it from the outside, with your
Module 5 skills:

```
sqlite3 instance/tasktrail.db "SELECT COUNT(*) FROM projects;"
sqlite3 instance/tasktrail.db "SELECT COUNT(*) FROM tasks;"
```

You should get `3` projects, and as many tasks as are in your `sample_data.py` (five,
if you haven't added any). Then a join, to see them together:

```
sqlite3 -header -column instance/tasktrail.db "SELECT p.name, COUNT(t.id) AS tasks FROM projects AS p LEFT JOIN tasks AS t ON t.project_id = p.id GROUP BY p.id;"
```

You should see "Empty project" with `0` tasks.

## Try it

1. Turn on the echo, and add the seed command.
2. Run `make seed` twice. Check that the counts are the same after each run.
3. In the shell, write these queries, and read the SQL in the echo for each:
   - Every task whose status is `done`
   - Every task with a due date, ordered by date
   - Every task that has *no* due date
   - The two highest-priority tasks (hint: `order_by` and `limit`)
   - The number of tasks in each status (this one's harder: look up `group_by`)
4. Change the status of one task, and check the `UPDATE` in the echo. Then delete
   one, and look at the `DELETE`.
5. Break each of these on purpose, and read the last line of the error: an empty
   title, a priority of 4, a status of `"finished"`, a missing project. Which rule
   caught each one? Don't forget `rollback()`.
6. Delete the project with the most tasks (use `db.session.delete(project)`), commit,
   and then run the `SELECT COUNT(*) FROM tasks;` in `sqlite3`. Did its tasks go too?
   (They should, thanks to `ON DELETE CASCADE` and the `PRAGMA`.) Run `make seed` to
   get the data back.
7. Commit your work:

   ```
   git add .
   git commit -m "Add seed command and turn on SQL echo"
   ```

### Answers to the harder queries

```python
>>> from sqlalchemy import func
>>> db.session.scalars(select(Task).where(Task.due_date.is_not(None)).order_by(Task.due_date)).all()
>>> db.session.scalars(select(Task).where(Task.due_date.is_(None))).all()
>>> db.session.scalars(select(Task).order_by(Task.priority, Task.title).limit(2)).all()
>>> db.session.execute(select(Task.status, func.count()).group_by(Task.status)).all()
[('done', 2), ('in_progress', 1), ('todo', 2)]
```

The last one uses `execute` and not `scalars`, because each row has *two* values (a
status and a count), and `scalars` only gives you the first column. The counts
depend on your data.

## If something goes wrong

| What you see                                                                              | What it probably means                                  | What to do                                                                               |
|-------------------------------------------------------------------------------------------|---------------------------------------------------------|------------------------------------------------------------------------------------------|
| `PendingRollbackError`, or "transaction has been rolled back due to a previous exception" | An earlier statement failed, and the session is waiting | Run `db.session.rollback()`, then carry on                                               |
| `sqlalchemy.exc.IntegrityError: ... CHECK constraint failed: ...`                         | You tried to save a value that breaks a rule            | Read the name after `failed:` to see which rule. Fix the value, and `rollback()`         |
| `sqlalchemy.exc.IntegrityError: ... NOT NULL constraint failed: tasks.project_id`         | You forgot `project_id`                                 | Give the task a project id                                                               |
| `sqlalchemy.exc.IntegrityError: ... FOREIGN KEY constraint failed`                        | The project you named doesn't exist                     | Check the id, with `db.session.get(Project, id)`                                         |
| `sqlalchemy.exc.OperationalError: no such table: projects`                                | The tables haven't been created                         | Run `db.create_all()`, or `make seed`                                                    |
| Nothing prints when you run `select(Task)`                                                | You built a statement but didn't run it                 | Pass it to `db.session.scalars(...)`, and finish with `.all()`                           |
| You see `<sqlalchemy.engine.result.ScalarResult object ...>`                              | You didn't call `.all()` or `.first()` on the result    | Add `.all()`                                                                             |
| A changed value isn't saved when you re-open the shell                                    | You didn't commit                                       | Run `db.session.commit()`                                                                |
| `sqlalchemy.exc.MultipleResultsFound`                                                     | `.one()` or `.one_or_none()` matched more than one row  | Make the `where` more specific, or use `.first()`                                        |
| `TypeError: Boolean value of this clause is not defined`                                  | You used Python's `and`, `or` or `not` in a `where`     | Use `.where(a).where(b)`, `or_(a, b)`, or `~`                                            |
| `ValueError: Invalid isoformat string` while seeding                                      | A date in `sample_data.py` isn't `YYYY-MM-DD`           | Check the dates in `sample_data.py`                                                      |
| `KeyError: 'description'` while seeding                                                   | A project in `sample_data.py` is missing a key          | Check each project has `name`, `description` and `tasks`                                 |
| `Error: No such command 'seed'`                                                           | The command isn't registered                            | Check the `@app.cli.command("seed")` block is in `__init__.py`, below `app = Flask(...)` |
| `ImportError: cannot import name 'seed'`                                                  | A typo, or the file is in the wrong place               | Check `src/tasktrail/seed.py` defines `def seed():`                                      |
| The echo output is overwhelming                                                           | It prints every statement                               | Keep it on while you learn, and read only the line you need. You can turn it off later   |

## Check yourself

- What does `db.session.add(...)` do, and when is the row actually saved?
- What's the difference between `flush()` and `commit()`?
- Why do the `?` placeholders in the echo matter?
- How do you write "status is `todo` *and* priority is at most 2"?
- What's the difference between `.all()`, `.first()` and `.one_or_none()`?
- What do you do after a database error, and why?
- Why does the seed script `flush()` after adding each project?
- Why is a seed script worth having?

## What's next

You can now create, read, change and delete rows. But a task still only knows its
project as a bare number, `project_id`, just as in Module 5. In Lesson 6.4 you'll add
**relationships**, so that `project.tasks` gives you a project's tasks and
`task.project` gives you a task's project, with no join to write. You'll also meet
the "N+1 query problem", which the SQL echo makes very easy to spot.

| [← Previous: Lesson 02](02-defining-models.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-relationships.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------:|
