| [← Previous: Lesson 03](03-creating-and-querying.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-many-to-many-tags.md) |
|:-----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------:|

# Module 06: SQLAlchemy and Migrations
## Lesson 04: Relationships

## What you'll learn

At the moment, a task knows its project only as a bare number, `project_id`, exactly
as in Module 5. To show a project's tasks you'd have to run a second query yourself.
In SQL you solved this with a join. In SQLAlchemy you solve it with a
**relationship**: you tell the models how they're connected, and from then on a
project has a list of tasks and a task has a project, as ordinary Python attributes.

This lesson also covers two things that surprise nearly everyone the first time:
what happens to a project's tasks when you delete the project, and the **N+1 query
problem**, a performance trap that the SQL echo makes very easy to see. At the end
you'll merge your work and tag `checkpoint-06a`, a place to rejoin if you ever fall
behind.

By the end of this lesson you'll be able to:

- Connect two models with `relationship()` and `back_populates`
- Use `project.tasks` and `task.project`
- Add and remove related objects just by changing a list
- Explain cascades, and what `delete-orphan` means
- Spot the N+1 problem in the SQL echo, and fix it with `selectinload`
- Merge your work and tag `checkpoint-06a`

There's nothing new to install. Make sure you're on your `module-06` branch.

## Two lines per side

A relationship doesn't add a column to the table. The foreign key, `tasks.project_id`,
is already there, and it's still the only thing the database knows about. A
relationship is a *convenience layer on top*, in Python only.

Open `src/tasktrail/models.py`. First, add `relationship` to the import from
`sqlalchemy.orm`:

```python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
```

In the `Project` model, add this line below the `created_at` column:

```python
    tasks: Mapped[list["Task"]] = relationship(
        back_populates="project",
        cascade="all, delete-orphan",
        order_by="Task.id",
    )
```

And in the `Task` model, add this line below the `project_id` column:

```python
    project: Mapped["Project"] = relationship(back_populates="tasks")
```

Now let's read them:

- **`tasks: Mapped[list["Task"]]`** says "a project has a *list* of tasks". The
  annotation is what tells SQLAlchemy this is the "one" side of a one-to-many. On the
  other side, **`project: Mapped["Project"]`** says "a task has *one* project".
- The class names are in **quotes**, `"Task"` and `"Project"`, because each model is
  mentioned before the other is defined. SQLAlchemy resolves the names later.
- **`back_populates`** names the matching attribute on the *other* model. It's how
  the two sides know they're the same relationship, seen from opposite ends. Change
  one side, and the other updates too.
- **`order_by="Task.id"`** sorts a project's tasks by id whenever you read
  `project.tasks`. (Without it, the order is whatever the database feels like.)
- **`cascade="all, delete-orphan"`** is about what happens to tasks when something
  happens to their project. We'll come back to it in a moment.

Nothing about the database changes, so there's nothing to rebuild.

## Using relationships

Reset the data, and open the shell:

```
make seed
uv run flask --app tasktrail shell
```

```python
>>> from sqlalchemy import select
>>> from tasktrail.models import db, Project, Task
>>> project = db.session.get(Project, 1)
>>> project.tasks
[<Task 1: Finish Module 2>, <Task 2: Learn Jinja>, <Task 3: Try Bootstrap>]
```

Look at the echo. SQLAlchemy ran `SELECT ... FROM projects WHERE id = ?` for the
`get`, and then, only when you asked for `project.tasks`, a second query:
`SELECT ... FROM tasks WHERE ? = tasks.project_id ORDER BY tasks.id`. That's the
join from Lesson 5.4, written for you. It's called **lazy loading**: the tasks are
fetched the first time you ask for them, and not before.

And the other way round:

```python
>>> task = project.tasks[0]
>>> task.project
<Project 1: Learn Flask>
>>> task.project.name
'Learn Flask'
```

Walking from a task to its project's name, which in Module 5 took a join, is just
`task.project.name`.

### Adding by changing a list

Because the two sides stay in step, you can add a task by appending to the list:

```python
>>> new_task = Task(title="Write a README")
>>> project.tasks.append(new_task)
>>> new_task.project
<Project 1: Learn Flask>
>>> db.session.commit()
```

You never set `project_id` yourself. SQLAlchemy filled it in when it inserted the row
(check the `INSERT` in the echo). Notice that `new_task.project` was set the moment
you appended, **before** anything touched the database. That's `back_populates` at
work.

### Removing from a list

```python
>>> project.tasks.remove(new_task)
>>> db.session.commit()
```

Look at the echo. SQLAlchemy sent `DELETE FROM tasks WHERE id = ?`. It didn't set
`project_id` to `NULL`, which the column wouldn't allow anyway. The reason is the
`delete-orphan` part of the cascade, which we'll explain now.

## Cascades

A **cascade** says what should happen to related objects when you do something to the
one that owns them. We wrote `cascade="all, delete-orphan"`, which means two things:

- **`all`** means that what you do to a project spreads to its tasks. The one that
  matters most here is **delete**: delete a project, and its tasks are deleted too.
  (It also means that *adding* a project adds any new tasks in its list. That's why
  the seed script can be simpler now, as you'll see.)
- **`delete-orphan`** means that a task that's removed from its project's list, and
  so belongs to no project, is deleted rather than left homeless. A task can't live
  without a project, so that's the only sensible answer.

You've seen this idea before. It's the `ON DELETE CASCADE` in the table itself,
which Lesson 5.3 demonstrated. So there are now **two** cascades: one in the database,
and one in the ORM. They agree, and the database's is the safety net that works even
for a delete written by hand in `sqlite3`. Try the ORM's:

```python
>>> db.session.delete(project)
>>> db.session.commit()
```

In the echo, you'll see SQLAlchemy delete **each task one by one**
(`DELETE FROM tasks WHERE id = ?`, three times) and then the project. It loads the
tasks first, so it can delete them itself. Check the result from outside:

```
sqlite3 instance/tasktrail.db "SELECT COUNT(*) FROM tasks;"
```

Project 1's tasks have gone with it. Restore the sample data with `make seed`.

> **For later:** there's a setting, `passive_deletes=True`, that tells SQLAlchemy to
> leave the deleting of the tasks to the database's own cascade, which is faster for
> a project with thousands of tasks. We don't need it for TaskTrail, and it only
> works because we switched on `PRAGMA foreign_keys`. It's good to know it exists.

## A simpler seed script

Now that a project owns a list of tasks, the seed script can drop its `flush()`.
Replace the body of the `for` loop in `src/tasktrail/seed.py`, so the whole file
looks like this:

```python
from datetime import date

from .models import Project, Task, db
from .sample_data import PROJECTS


def seed():
    """Throw away the database, and fill it with the sample data."""
    db.drop_all()
    db.create_all()

    for item in PROJECTS:
        project = Project(
            name=item["name"],
            description=item["description"],
            tasks=[
                Task(
                    title=t["title"],
                    status=t["status"],
                    priority=t["priority"],
                    due_date=date.fromisoformat(t["due"]) if t.get("due") else None,
                )
                for t in item["tasks"]
            ],
        )
        db.session.add(project)

    db.session.commit()
```

You hand the project its tasks as a list when you create it. The `all` cascade means
that adding the project adds its tasks as well, and SQLAlchemy works out the order of
the inserts, project first. No ids to juggle. Run `make seed` again, and check that
the counts in `sqlite3` are the same as before.

## The N+1 problem

Here's the trap. Suppose you want to print every project with its number of tasks:

```python
>>> for p in db.session.scalars(select(Project)).all():
...     print(p.name, len(p.tasks))
```

You get the right answer, and a lot of echo. Count the statements: one
`SELECT ... FROM projects`, and then **one `SELECT ... FROM tasks` for every project**,
because each `p.tasks` was loaded lazily, when it was first used. For 3 projects
that's 4 queries. For 1,000 projects it's 1,001. That's the **N+1 problem**: one
query to get the list, plus N more, one per item. Each one is cheap, but a page that
runs a thousand of them is slow.

The fix is to tell SQLAlchemy up front that you'll need the tasks, so it can fetch
them all in one go. That's **eager loading**:

```python
>>> from sqlalchemy.orm import selectinload
>>> stmt = select(Project).options(selectinload(Project.tasks))
>>> for p in db.session.scalars(stmt).all():
...     print(p.name, len(p.tasks))
```

Now the echo shows just **two** queries: one for the projects, and one for *all*
their tasks together, written as `WHERE tasks.project_id IN (?, ?, ?)`. It's two
queries whether you have 3 projects or 3,000. (There's a second strategy,
`joinedload`, which fetches everything in a single `JOIN`. For lists of related rows,
`selectinload` is usually the better one, so that's the one we'll use.)

The rule of thumb: **lazy loading is fine for one object, and a trap inside a loop.**
When you're about to loop over a list and touch a relationship on each item, add
`selectinload`. We'll do exactly that for the project list page in Lesson 6.7, where
each project shows its task count and progress bar.

One more tip. `len(project.tasks)` loads *every task* just to count them. If you
only need the number, ask the database to count, as in Lesson 6.3, instead of
loading all the rows. For a handful of tasks it doesn't matter, but for thousands it
would.

## Try it

1. Add the two relationship lines, and the `relationship` import.
2. Run `make seed`, and in the shell, read `project.tasks` and `task.project`. Look
   at the echo, and find the lazy-loading query.
3. Add a task by appending to `project.tasks`, then commit. Check it in `sqlite3`.
4. Remove it again from the list, and commit. What did the echo say?
5. Delete a project in the shell, and count the tasks in `sqlite3`. Then run
   `make seed`.
6. Run the project loop with and without `selectinload`. Count the queries in each.
7. Break something on purpose: temporarily remove `delete-orphan` from the cascade,
   run `make seed`, and remove a task from a project's list and commit. What error
   do you get, and why? (Hint: read the last line.) Put `delete-orphan` back.
8. Update the seed script to the simpler version, and run it.
9. Commit your work:

   ```
   git add .
   git commit -m "Add Project.tasks and Task.project relationships"
   ```

## Merge your work, and tag `checkpoint-06a`

This is the halfway point of the module, so we'll merge what you have, and tag it.
Remember the loop from Module 1: push the branch, open a pull request, read your own
changes, and merge.

```
git push -u origin module-06
gh pr create --fill
gh pr view --web
```

Read the **Files changed** tab, the way you did in Module 5. This time, check:

- **`models.py`:** Does every `relationship` have a matching `back_populates` on the
  other side, with the names spelt the same? Does every model have a `__repr__`?
- **`seed.py`:** Does it only run when you ask it to? (It destroys data, so it
  must never run by accident, for example on import.)
- **`__init__.py`:** Is the SQL echo line still there? It's fine for now, but you'll
  want to remember it's on.
- **Secrets and data:** Is `instance/` ignored, so no `.db` file is in the diff?

Before merging, review your commits with `git log checkpoint-04..HEAD --oneline` and
add a `## [checkpoint-06a]` section at the top of `CHANGELOG.md` summarizing the
relevant changes (SQLAlchemy setup, `Project` and `Task` models, sessions, and
one-to-many relationships). Commit and push `CHANGELOG.md` to `module-06`:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-06a"
git push
```

Then merge the pull request, bring it back to your computer, and create and push an
annotated tag:

```
git switch main
git pull
git tag -a checkpoint-06a -m "Module 6 (part 1): SQLAlchemy models, sessions, and one-to-many relationships"
git push origin checkpoint-06a
git branch -d module-06
```

You'll carry on from here on a new branch, since the old one is finished:

```
git switch -c module-06-part2
```

(If you ever fall behind later in this module, you can restart from the reference
repository's `checkpoint-06a`.)

## If something goes wrong

| What you see                                                                                           | What it probably means                                              | What to do                                                                                                    |
|--------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| `InvalidRequestError: When initializing mapper ... expression 'Task' failed to locate a name`          | The class name in the quotes doesn't match, or `Task` isn't defined | Check the spelling and capitals in `"Task"`, and that `class Task(db.Model)` exists in `models.py`            |
| `ArgumentError: Mapper ... back_populates ... refers to attribute ... that doesn't exist` (or similar) | The two `back_populates` names don't match the attribute names      | `Project.tasks` should say `back_populates="project"`, and `Task.project` should say `back_populates="tasks"` |
| `AttributeError: 'NoneType' object has no attribute 'tasks'`                                           | `db.session.get(...)` found nothing, so you have `None`             | Check the id exists. Run `make seed`                                                                          |
| `IntegrityError: ... NOT NULL constraint failed: tasks.project_id`                                     | A task was removed from its project without `delete-orphan`         | Add `delete-orphan` to the cascade, or delete the task explicitly                                             |
| `project.tasks` is empty after `Task(project_id=1)`                                                    | The relationship was loaded *before* you added the task             | Run `db.session.refresh(project)`, or reload it                                                               |
| `DetachedInstanceError: Parent instance ... is not bound to a Session`                                 | You used a lazy relationship after the session closed               | Load what you need up front with `selectinload`, while the session is open                                    |
| The seed script fails with `FOREIGN KEY constraint failed`                                             | You set `project_id` by hand before the project had an id           | Use the `tasks=[...]` form from this lesson                                                                   |
| You see hundreds of `SELECT` lines                                                                     | The N+1 problem                                                     | Add `.options(selectinload(Project.tasks))` to the statement                                                  |
| `NameError: name 'selectinload' is not defined`                                                        | A missing import                                                    | `from sqlalchemy.orm import selectinload`                                                                     |
| `gh pr create` says no commits                                                                         | The branch has nothing new, or you're on `main`                     | Check `git log --oneline main..HEAD`                                                                          |
| `git tag` says the tag already exists                                                                  | You tagged it already                                               | `git tag` lists them. Don't re-use a name                                                                     |
| `git pull` says there's nothing to pull after merging                                                  | You're still on your branch                                         | Run `git switch main` first                                                                                   |

## Check yourself

- Does a `relationship` add a column to a table? What does it add?
- What does `back_populates` do, and why must both sides have it?
- Why are `"Task"` and `"Project"` written in quotes?
- What does `cascade="all, delete-orphan"` mean? What's an "orphan"?
- What's the difference between the ORM's cascade and `ON DELETE CASCADE`?
- What's lazy loading? When is it fine, and when is it a trap?
- What's the N+1 problem, and how do you spot it?
- What does `selectinload` do differently?

## What's next

Projects and tasks are connected. Now for **tags**, the many-to-many relationship you
built by hand in Lesson 5.5. In Lesson 6.5 you'll add a `Tag` model and an
**association table**, and see that `task.tags.append(tag)` produces exactly the
`task_tags` rows you inserted yourself.

| [← Previous: Lesson 03](03-creating-and-querying.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-many-to-many-tags.md) |
|:-----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------:|
