| [← Previous: Lesson 05](05-many-to-many-tags.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-wiring-crud-to-the-database.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------:|

# Module 06: SQLAlchemy and Migrations
## Lesson 06: Migrations with Flask-Migrate

## What you'll learn

So far, whenever you changed a model, you had to delete the database and rebuild
it with `make seed`. `create_all()` only builds tables that don't exist yet, and it
never changes one that does. That's fine for practice data, but a real app has
real data in it: people's projects and tasks, which you can't just throw away
every time you add a column.

A **migration** is the answer. It's a small script that describes *one change* to
the structure of the database, such as "create these tables" or "add this column",
along with how to undo it. Your database ends up with a numbered history of changes,
a bit like the commit history in Git, and any copy of the app can bring its database
up to date by running the ones it hasn't had yet.

By the end of this lesson you'll be able to:

- Explain why you never edit a database's structure by hand
- Set up Flask-Migrate, and create the first migration
- Read a generated migration, and check it before you apply it
- Apply a migration (`upgrade`) and undo one (`downgrade`)
- Add a column to a table that already has rows
- Read the error when a migration can't be applied, and repair it

Flask-Migrate is already installed from Lesson 6.1, so there's nothing new to
install. Make sure you're on your `module-06-part2` branch.

## How migrations work

Flask-Migrate is a thin wrapper around a tool called **Alembic**, which does the real
work. The idea is:

1. You change a model in Python, for example by adding a column.
2. You ask Alembic to **compare** your models with the database, and write a
   migration script for the difference. This is called *autogenerating*.
3. **You read the script**, to check it's what you meant.
4. You **apply** it, and the database changes.

The scripts live in a folder called `migrations/` in your project, and **you commit
them to Git**, so they're part of your project's history. When someone else gets
your code, or when you deploy it, one command brings their database up to date.

The database keeps track of where it's up to, in a one-row table called
`alembic_version`, which holds the id of the latest migration it has had.

## Step 1: set up Flask-Migrate

In `src/tasktrail/__init__.py`, add the import at the top, with the other third-party
imports:

```python
from flask_migrate import Migrate
```

Then add this line right after `db.init_app(app)`:

```python
migrate = Migrate(app, db, render_as_batch=True)
```

The `render_as_batch=True` part is there because of SQLite. SQLite can't do many of
the changes that other databases can, such as dropping a column or changing a
constraint on a table that already exists. Alembic's **batch mode** gets around that
by quietly building a new table with the new structure, copying the rows across,
and swapping it in. You don't have to do anything. It's the reason we named every
constraint in Lesson 6.2, because batch mode needs to be able to refer to them.

Now create the migrations folder:

```
uv run flask --app tasktrail db init
```

You'll find a new `migrations/` folder in your project, containing `alembic.ini`,
`env.py`, a `versions/` folder (empty for now), and a few other files. They're the
machinery. You'll mostly only ever look at what goes into `versions/`.

Add a `Makefile` target for the command you'll use most, to apply migrations:

```make
upgrade:
	uv run flask --app tasktrail db upgrade
```

## Step 2: the first migration

Your current database was built by `create_all()`, so Alembic doesn't know anything
about it. We'll **start fresh**, so that the history begins at the beginning. Delete
the file:

**macOS (Terminal):**

```bash
rm instance/tasktrail.db
```

**Windows (PowerShell):**

```powershell
Remove-Item instance\tasktrail.db
```

Now ask Alembic to compare your models with the (non-existent) database, and write
the migration:

```
uv run flask --app tasktrail db migrate -m "Create projects, tasks and tags"
```

The `-m` is a short message, like a commit message. You'll see some lines like these:

```
INFO  [alembic.autogenerate.compare] Detected added table 'projects'
INFO  [alembic.autogenerate.compare] Detected added table 'tags'
INFO  [alembic.autogenerate.compare] Detected added table 'tasks'
INFO  [alembic.autogenerate.compare] Detected added table 'task_tags'
  Generating .../migrations/versions/3f2a1b9c7d10_create_projects_tasks_and_tags.py ...  done
```

(The first part of that filename, `3f2a1b9c7d10`, is the migration's **revision id**,
a random one. Yours will be different.)

**Don't apply it yet. Read it.** Open the new file in `migrations/versions/`. It
looks something like this (trimmed):

```python
"""Create projects, tasks and tags

Revision ID: 3f2a1b9c7d10
Revises:
Create Date: 2026-12-01 16:10:22.481516

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '3f2a1b9c7d10'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('projects',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('name', sa.String(length=80), nullable=False),
    sa.Column('description', sa.Text(), nullable=True),
    sa.Column('created_at', sa.DateTime(), server_default=sa.text('(CURRENT_TIMESTAMP)'), nullable=False),
    sa.CheckConstraint('length(name) BETWEEN 1 AND 80', name=op.f('ck_projects_name_length')),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_projects'))
    )
    # ... and the same for tags, tasks and task_tags


def downgrade():
    op.drop_table('task_tags')
    op.drop_table('tasks')
    op.drop_table('tags')
    op.drop_table('projects')
```

It's ordinary Python, and now you can read all of it:

- **`revision`** is this migration's id, and **`down_revision`** is the one before
  it. This is the first one, so it's `None`. Later migrations point back at the
  previous one, which is what makes them a chain.
- **`upgrade()`** says what to do to move *forward*: create the four tables. Each
  `sa.Column(...)` is one of your model columns, and `nullable=False` is your
  `Mapped[str]` in a different notation. It's the same SQL you've seen all along.
- **`downgrade()`** says how to move *back*: drop the tables again, in the
  opposite order, children before parents.

Autogenerate is clever, but it isn't perfect. It can miss things (such as a column
being *renamed*, which it sees as one dropped and one added), so **always read the
script before you apply it**. Does `upgrade()` do what you meant, and only that?

## Step 3: apply it

```
make upgrade
```

You'll see `Running upgrade -> 3f2a1b9c7d10, Create projects, tasks and tags`. The
tables now exist. Look at them from outside:

```
sqlite3 instance/tasktrail.db ".tables"
sqlite3 instance/tasktrail.db "SELECT * FROM alembic_version;"
```

`.tables` shows your four tables, plus **`alembic_version`**, and the query shows
one row, the revision id. The database knows where it's up to. Alembic has some
commands to ask, too:

```
uv run flask --app tasktrail db current
uv run flask --app tasktrail db history
```

`current` says which revision the database is at, and `history` lists the whole chain.

## Step 4: the seed script needs a change

Our seed script from Lesson 6.3 deletes every table and rebuilds them with
`create_all()`. That bypasses migrations, and would leave `alembic_version` pointing
at tables that have just been replaced. From now on, the **migrations own the
structure**, and the seed script should only handle the *data*.

Update `src/tasktrail/seed.py`. Add `delete` to the imports at the top:

```python
from sqlalchemy import delete
```

Then change the first lines of the `seed` function, so that it empties the tables
instead of dropping them. The new beginning looks like this:

```python
def seed():
    """Empty the tables, and fill them with the sample data."""
    db.session.execute(delete(Project))  # the database cascades to tasks and links
    db.session.execute(delete(Tag))
```

(Delete the `db.drop_all()` and `db.create_all()` lines, and leave the rest of the
function as it was.) Deleting every project also removes its tasks, and their tag
links, because of the `ON DELETE CASCADE` rules in the tables, which are switched
on by the `PRAGMA` from Lesson 6.1. Tags are deleted separately, as they don't
belong to a project.

While you're there, change the message in `__init__.py` to match:

```python
    click.echo("Sample data reloaded.")
```

Load the data:

```
make seed
```

Notice what this means for your routine. **`make upgrade` builds or updates the
structure. `make seed` loads the sample data.** They're two separate jobs. If you
ever see `no such table`, you've forgotten to run the first one.

## Step 5: a second migration

Real change, now. Suppose we want to record **when a task was finished**. That
needs a new column, `completed_at`, on tasks. In `models.py`, add this line to the
`Task` model, below `due_date`:

```python
    completed_at: Mapped[datetime | None]
```

It's optional (`| None`), because a task that isn't done doesn't have one. Check
what's in the database first, so you can prove nothing gets lost:

```
sqlite3 instance/tasktrail.db "SELECT COUNT(*) FROM tasks;"
```

Then generate the migration, and read it:

```
uv run flask --app tasktrail db migrate -m "Add completed_at to tasks"
```

The new file should look like this, with a different revision id and a
`down_revision` that points back to your first one:

```python
def upgrade():
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.add_column(sa.Column('completed_at', sa.DateTime(), nullable=True))


def downgrade():
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.drop_column('completed_at')
```

`batch_alter_table` is batch mode, working for you. The `upgrade` adds the column,
and the `downgrade` removes it. Apply it:

```
make upgrade
```

and check that your rows are still there:

```
sqlite3 -header -column instance/tasktrail.db "SELECT id, title, completed_at FROM tasks;"
```

All your tasks are still there, with an empty `completed_at`. You changed the
structure of a table full of data, and lost none of it. That's a migration doing its
job.

## Step 6: going back

Every migration should be reversible. Undo the last one:

```
uv run flask --app tasktrail db downgrade
```

The column disappears (check `.schema tasks`, or run `db current`). Your tasks are
all still there, apart from that one column. Then go forward again with
`make upgrade`. In practice you'll use `downgrade` mostly while you're developing,
for example when you realise a migration was wrong before anyone else has it.

## Step 7: break it on purpose

Let's see what a failed migration looks like. Imagine you want every task to have a
colour, and that it should be **required**. In `models.py`, add this to `Task`:

```python
    colour: Mapped[str]
```

Generate the migration, and apply it:

```
uv run flask --app tasktrail db migrate -m "Add colour to tasks"
make upgrade
```

It fails, with an error that ends in one of these:

```
sqlite3.OperationalError: Cannot add a NOT NULL column with default value NULL
sqlite3.IntegrityError: NOT NULL constraint failed: _alembic_tmp_tasks.colour
```

(The exact wording depends on how Alembic carried the change out. Both mean the same.)
Read it as the database would. You asked for a column that **can't be empty**, but the
table already has rows, and they'd all be empty in the new column. The database
doesn't know what to put there, so it refuses. This is a classic migration problem,
and you'd run into it on a real project sooner or later.

The fix is to say what existing rows should get. A **default** does that. Because
the migration file hasn't been applied, you can throw it away. Delete the failed
file, `migrations/versions/..._add_colour_to_tasks.py`, then change the model:

```python
    colour: Mapped[str] = mapped_column(String(20), server_default="grey")
```

A `server_default` (from Lesson 6.2) is stored in the table's definition, so the
database can use it to fill in the existing rows. Generate the migration again,
read it, and apply it. Look at it:

```
sqlite3 -header -column instance/tasktrail.db "SELECT id, title, colour FROM tasks;"
```

Every task is `grey`.

That was only an experiment. Put things back by undoing it: run
`uv run flask --app tasktrail db downgrade`, delete the migration file for the colour
column, and remove the `colour` line from the model. Check that `db current` shows
your `completed_at` migration as the latest, and that `flask db migrate` now says
`No changes in schema detected`.

## The rules for migrations

These are the habits that keep migrations from biting you:

- **Never change the structure by hand**, in `sqlite3` or anywhere else. If you do,
  the database and the migrations disagree, and nobody else's copy has your change.
  Every structural change is a model change plus a migration.
- **Always read the generated script** before you apply it.
- **Commit the migration** with the model change that caused it, in the same commit.
- **Never edit a migration that's been applied**, and certainly not one that's been
  shared. If it was wrong, write a new migration that fixes it. (Our "throw away the
  failed file" above was only safe because it had never been applied anywhere.)
- **One logical change per migration**, with a clear message.
- **A new `NOT NULL` column on a table with rows needs a default**, or a plan for
  filling it in.
- **Whoever gets new code runs `make upgrade`**. After a `git pull` that includes new
  migrations, your own database is behind until you do.

## Commit

Your migrations are part of the project. Check what's changed, and commit everything,
including the `migrations/` folder:

```
git status
git add .
git commit -m "Add Flask-Migrate with initial and completed_at migrations"
```

## Try it

1. Set up Flask-Migrate and run `db init`.
2. Delete the database, create the first migration, read it, and apply it with
   `make upgrade`.
3. Check `.tables` and the `alembic_version` table in `sqlite3`.
4. Update the seed script, and run `make seed`.
5. Add `completed_at`, create the migration, read it, apply it, and check that your
   rows survived.
6. Run `db downgrade`, then `make upgrade`. Check `db current` at each step.
7. Do the `colour` experiment. Read the error, repair it, apply it, and undo it.
8. Run `db history`. Can you explain every line?
9. Commit your work, including `migrations/`.

## If something goes wrong

| What you see                                                                                               | What it probably means                                                                | What to do                                                                                           |
|------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| `Error: No such command 'db'`                                                                              | Flask-Migrate isn't set up                                                            | Check the `Migrate(app, db, ...)` line in `__init__.py`, after `db.init_app(app)`                    |
| `Error: Directory migrations already exists and is not empty`                                              | You ran `db init` twice                                                               | You don't need to run it again. Go straight to `db migrate`                                          |
| `Target database is not up to date` when running `db migrate`                                              | There are migrations you haven't applied                                              | Run `make upgrade` first, then `db migrate`                                                          |
| The generated migration has an empty `upgrade()` (just `pass`)                                             | The database already matches your models, for example because `create_all()` built it | Delete the migration file and `instance/tasktrail.db`, then run `db migrate` again                   |
| `No changes in schema detected`                                                                            | Your model change wasn't picked up, or it's already migrated                          | Check you saved `models.py`, and that the column is inside the class                                 |
| `Can't locate revision identified by '...'`                                                                | The database mentions a migration that isn't in `versions/`                           | You deleted an applied migration. Delete `instance/tasktrail.db`, run `make upgrade` and `make seed` |
| `sqlalchemy.exc.OperationalError: table projects already exists` while upgrading                           | The tables were already built by `create_all()` or the old seed                       | Delete `instance/tasktrail.db` and run `make upgrade` again                                          |
| `OperationalError: no such table: projects` when you run `make seed`                                       | The structure hasn't been built                                                       | Run `make upgrade` first                                                                             |
| `Cannot add a NOT NULL column with default value NULL` (or `NOT NULL constraint failed: _alembic_tmp_...`) | A new required column, on a table that has rows                                       | Add a `server_default`, or make the column optional with `\| None`                                   |
| `ValueError: Constraint must have a name`                                                                  | A constraint in a model has no name, and batch mode can't refer to it                 | Name it, as you did with `CheckConstraint(..., name=...)`, or check `naming_convention` in `Base`    |
| `alembic.util.exc.CommandError: Can't proceed with --autogenerate option; environment variable ...`        | `flask db` can't find your app                                                        | Run it as `uv run flask --app tasktrail db ...` from the project folder                              |
| `db downgrade` says `Relative revision -1 didn't produce 1 migrations`                                     | The database is already at the beginning                                              | Check `db current`. There's nothing to undo                                                          |
| The migration lists `drop_table` for something you want to keep                                            | The model for that table is missing or not imported                                   | Check the model still exists, and that `models.py` is imported by the app                            |
| `migrations/` appears in `.gitignore`, or doesn't show in `git status`                                     | It's being ignored                                                                    | Remove it from `.gitignore`. Migrations must be committed                                            |

## Check yourself

- Why can't you just keep using `create_all()` once an app has real data?
- What's in a migration file, and what are `upgrade()` and `downgrade()` for?
- Why must you read an autogenerated migration before you apply it?
- What's the `alembic_version` table for?
- Why does SQLite need batch mode?
- Why can't you add a `NOT NULL` column to a table with rows, and what are the ways
  round it?
- Why should you never edit a migration after it's been applied and shared?
- After you `git pull` and it brings in a new migration, what do you have to do?
- What's the division of work between `make upgrade` and `make seed`?

## What's next

The database is ready, and its structure is under proper control. In Lesson 6.7 you
come to the main event: rewiring TaskTrail so that **every page reads from and writes
to the database**. You'll change `store.py` underneath the pages, switch the templates
and routes from dictionaries to objects, and finish with a test that proves it: stop
the app, start it again, and your data is still there.

| [← Previous: Lesson 05](05-many-to-many-tags.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-wiring-crud-to-the-database.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------:|
