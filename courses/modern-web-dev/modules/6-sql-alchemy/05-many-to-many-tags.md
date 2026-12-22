| [← Previous: Lesson 04](04-relationships.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-migrations-with-flask-migrate.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------:|

# Module 06: SQLAlchemy and Migrations
## Lesson 05: Many-to-many tags

## What you'll learn

In Lesson 5.5 you built tags by hand. A task can have several tags, and a tag can be
on several tasks, so you needed a **join table**, `task_tags`, with a row for every
pairing. Now you'll build the same thing in SQLAlchemy, and you'll see that the join
table nearly disappears from your code. You'll write `task.tags.append(tag)`, and
SQLAlchemy inserts the `task_tags` row for you.

By the end of this lesson you'll be able to:

- Define an association table, and a `Tag` model
- Connect `Task` and `Tag` with `relationship(secondary=...)`
- Attach and detach tags by changing a list
- Find tasks by tag, and tasks with no tags
- Compare the SQL SQLAlchemy writes with the SQL you wrote in Module 5
- Add tags to the seed script

There's nothing new to install. You should be on the `module-06-part2` branch you
made at the end of Lesson 6.4. (Check with `git branch`.)

## The association table

First the part that has no model. The join table holds nothing except the two ids,
so it doesn't need to be a class, just a **table object**. In `src/tasktrail/models.py`,
add `Column` and `Table` to the imports from `sqlalchemy`:

```python
from sqlalchemy import (
    CheckConstraint,
    Column,
    ForeignKey,
    MetaData,
    String,
    Table,
    Text,
    event,
    func,
)
```

Then add this **between** the `Project` class and the `Task` class. It has to come
before `Task`, because `Task` will refer to it:

```python
task_tags = Table(
    "task_tags",
    Base.metadata,
    Column("task_id", ForeignKey("tasks.id", ondelete="CASCADE"), primary_key=True),
    Column("tag_id", ForeignKey("tags.id", ondelete="CASCADE"), primary_key=True),
)
```

Compare it with the table you wrote in Lesson 5.5:

```sql
CREATE TABLE task_tags (
    task_id INTEGER NOT NULL REFERENCES tasks (id) ON DELETE CASCADE,
    tag_id  INTEGER NOT NULL REFERENCES tags (id)  ON DELETE CASCADE,
    PRIMARY KEY (task_id, tag_id)
);
```

It's the same table. Two columns, both foreign keys that cascade, and **both marked
`primary_key=True`**, which makes them a *composite* primary key. A task can't be
given the same tag twice, because the pair would repeat. (The column types are
worked out from the columns the foreign keys point at, so you don't need to say
`Integer`.) `Base.metadata` is the catalogue of tables that SQLAlchemy keeps, and
passing it in is how this table gets onto the list.

## The `Tag` model

Add this to the bottom of `models.py`. (The user-ownership part from Module 5 comes
back in Module 7, when users exist.)

```python
class Tag(db.Model):
    __tablename__ = "tags"
    __table_args__ = (
        CheckConstraint("length(name) BETWEEN 1 AND 30", name="name_length"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30), unique=True)

    tasks: Mapped[list["Task"]] = relationship(
        secondary=task_tags, back_populates="tags"
    )

    def __repr__(self):
        return f"<Tag {self.id}: {self.name}>"
```

The new part is `unique=True`, which is the `UNIQUE` constraint from Module 5. For
now, tag names are unique across the whole table. In Module 7 users get their own
tags, and then it'll become unique *per user*, which makes for a good migration
exercise.

The important line is the relationship. **`secondary=task_tags`** says "these two
models are connected through *this table*". You don't name the two columns, because
SQLAlchemy reads the foreign keys to work out which is which.

Now the other side. In the `Task` model, add this below the `project` relationship:

```python
    tags: Mapped[list["Tag"]] = relationship(
        secondary=task_tags, back_populates="tasks", order_by="Tag.name"
    )
```

It has the same shape as the one-to-many relationships from last lesson, with the
`back_populates` pairing, and `secondary` as the only new ingredient. And it
gets sorted by tag name whenever you read it.

## Build it, and check it

Your tables have changed (there are two new ones), and `create_all()` won't alter
the old ones, so rebuild everything with the seed command:

```
make seed
```

Now look at the result from outside, with `sqlite3`:

```
sqlite3 instance/tasktrail.db ".tables"
sqlite3 instance/tasktrail.db ".schema task_tags"
```

You should see `projects`, `tags`, `task_tags` and `tasks`, and a `task_tags` table
that looks very much like your own from Lesson 5.5, with some constraint names added.

## Attaching and detaching tags

The seed doesn't have any tags yet (we'll fix that in a moment), so make some in the
shell:

```
uv run flask --app tasktrail shell
```

```python
>>> from sqlalchemy import select
>>> from tasktrail.models import db, Project, Task, Tag
>>> urgent = Tag(name="urgent")
>>> task = db.session.get(Task, 2)
>>> task.tags.append(urgent)
>>> db.session.commit()
```

Read the echo. There are **two** inserts, and you only asked for one thing:

```
INSERT INTO tags (name) VALUES (?)
INSERT INTO task_tags (task_id, tag_id) VALUES (?, ?)
```

You never touched `task_tags`. SQLAlchemy noticed the new tag, inserted it, and then
inserted the row that links the two, in the right order. That's the `INSERT INTO
task_tags` you typed by hand in Module 5. And because the pair is the primary key, the
database would refuse a second identical one.

Look at both directions:

```python
>>> task.tags
[<Tag 1: urgent>]
>>> urgent.tasks
[<Task 2: Learn Jinja>]
```

Attach the same tag to a second task. Notice that you **look up** the existing tag
instead of creating another one with the same name:

```python
>>> db.session.get(Task, 4).tags.append(urgent)
>>> db.session.commit()
>>> urgent.tasks
[<Task 2: Learn Jinja>, <Task 4: Buy gifts>]
```

To detach, remove it from the list:

```python
>>> task.tags.remove(urgent)
>>> db.session.commit()
```

The echo shows `DELETE FROM task_tags WHERE task_id = ? AND tag_id = ?`. Only the
**link** went. The tag itself, and the task, are untouched. Deleting a task or a tag
*does* remove its links, though, and the database's `ON DELETE CASCADE` backs that up
for any deletion.

### Don't add a tag twice

Appending a tag that a task already has isn't something you want to try, because the
list would then hold it twice, and the primary key on `task_tags` exists to stop that.
Check first:

```python
>>> if urgent not in task.tags:
...     task.tags.append(urgent)
```

It's a good habit, and it's what a form handler will need to do later.

## Finding things by tag

Reading `task.tags` or `tag.tasks` is the easy case. Sometimes you want to *search*:
every task that has a certain tag, without loading the tag first. There are two ways,
and you should know both.

**With a join.** It's the same idea as the SQL from Lesson 5.5, and SQLAlchemy writes
both joins for you, going through the association table:

```python
>>> stmt = (
...     select(Task)
...     .join(Task.tags)
...     .where(Tag.name == "urgent")
...     .order_by(Task.title)
... )
>>> db.session.scalars(stmt).all()
```

`.join(Task.tags)` says "join along this relationship". Check the echo: you'll see
`FROM tasks JOIN task_tags ON ... JOIN tags ON ...`, exactly the shape you wrote by
hand.

**With `any()`.** It reads as "tasks that have *any* tag matching this":

```python
>>> stmt = select(Task).where(Task.tags.any(Tag.name == "urgent"))
```

In SQL this becomes `WHERE EXISTS (SELECT 1 FROM task_tags, tags WHERE ...)`. It's
handy, because it doesn't produce duplicate rows when you combine several conditions,
and because it lets you ask the opposite question, **tasks with no tags at all**:

```python
>>> stmt = select(Task).where(~Task.tags.any())
```

The `~` means "not". It's the `LEFT JOIN ... IS NULL` question from Lesson 5.5, in
one short line. And "tasks tagged both `urgent` and `learning`" is just two `any()`
conditions in two `.where(...)` calls.

One note on loading. Reading `task.tags` for each task in a loop is the **N+1**
problem again, one query per task. The cure is the same as last lesson:
`select(Task).options(selectinload(Task.tags))`.

## Add tags to the seed

Update `src/tasktrail/seed.py` so that every `make seed` includes tags. Replace the
file with this:

```python
from datetime import date

from .models import Project, Tag, Task, db
from .sample_data import PROJECTS

# Which tags each sample task gets, by title.
TAGS_BY_TASK = {
    "Finish Module 2": ["learning"],
    "Learn Jinja": ["learning", "urgent"],
    "Try Bootstrap": ["learning"],
    "Buy gifts": ["home", "urgent"],
    "Book travel": ["home"],
}


def seed():
    """Throw away the database, and fill it with the sample data."""
    db.drop_all()
    db.create_all()

    # "someday" isn't used by any task, which is useful for testing.
    tags = {name: Tag(name=name) for name in ("urgent", "home", "learning", "someday")}
    db.session.add_all(tags.values())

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
                    tags=[tags[name] for name in TAGS_BY_TASK.get(t["title"], [])],
                )
                for t in item["tasks"]
            ],
        )
        db.session.add(project)

    db.session.commit()
```

Each task gets its tags in the same way a project gets its tasks, as a list passed
in when it's created. Tasks that aren't in `TAGS_BY_TASK` (such as one you added
yourself) get an empty list. Run `make seed`, then check it with the join from
Lesson 5.5:

```
sqlite3 -header -column instance/tasktrail.db "SELECT t.title, group_concat(g.name, ', ') AS tags FROM tasks AS t LEFT JOIN task_tags AS tt ON tt.task_id = t.id LEFT JOIN tags AS g ON g.id = tt.tag_id GROUP BY t.id;"
```

You should see each task with its tags, such as `Learn Jinja` with `learning, urgent`
(the order inside the list isn't guaranteed). That's SQL you wrote by hand, reading
data the ORM wrote.

## One gap, again

As in Lesson 5.5, nothing in the database stops one user's tag being attached to
another user's task. There are no users yet, so it can't happen. In Module 7 you'll
add them, and then *your code* will have to make sure a task only gets its owner's
tags. Keep it in mind.

## Try it

1. Add the association table, the `Tag` model, and the two `relationship` lines.
2. Run `make seed`, and check `.tables` and `.schema task_tags` in `sqlite3`.
3. In the shell, attach a tag to a task, and find both inserts in the echo.
4. Check `urgent.tasks` and `task.tags`, then detach the tag, and look for the
   `DELETE`.
5. Write each of these as a query, and read the SQL for each:
   - Every task tagged `home`
   - Every task tagged `learning` *and* `urgent`
   - Every task with no tags
   - Every tag that isn't used on any task (hint: `~Tag.tasks.any()`)
6. Delete a task that has tags, and check `task_tags` in `sqlite3`. Are its links
   gone? Then delete a tag, and check again.
7. Write a function in the shell that returns an existing tag by name, or makes a
   new one if there isn't one:

   ```python
   def get_or_create_tag(name):
       tag = db.session.scalars(select(Tag).where(Tag.name == name)).first()
       if tag is None:
           tag = Tag(name=name)
       return tag
   ```

   Try it with a name that exists, and one that doesn't. You'll need exactly this
   when tags can be typed into a form.
8. Break something on purpose: try to add a second `Tag(name="urgent")` and commit.
   Which rule stops you? (Don't forget `rollback()`.)
9. Commit your work:

   ```
   git add .
   git commit -m "Add Tag model and task-tag relationship"
   ```

## If something goes wrong

| What you see                                                                      | What it probably means                                             | What to do                                                                            |
|-----------------------------------------------------------------------------------|--------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| `NameError: name 'task_tags' is not defined`                                      | The table is defined *after* `Task`                                | Move the `task_tags = Table(...)` block above `class Task`                            |
| `NameError: name 'Table' is not defined` (or `Column`)                            | A missing import                                                   | Add `Column` and `Table` to the import from `sqlalchemy`                              |
| `OperationalError: no such table: tags` (or `task_tags`)                          | The database was built before these tables existed                 | Run `make seed`                                                                       |
| `InvalidRequestError: Table 'task_tags' is already defined for this MetaData`     | The table is defined twice                                         | Check there's only one `task_tags = Table(...)`                                       |
| `ArgumentError: ... back_populates ... doesn't exist`                             | The two `back_populates` names don't match                         | `Task.tags` has `back_populates="tasks"`, and `Tag.tasks` has `back_populates="tags"` |
| `InvalidRequestError: When initializing mapper ... failed to locate a name 'Tag'` | The class name in the quotes doesn't match                         | Check `"Tag"` and that `class Tag(db.Model)` exists                                   |
| `IntegrityError: UNIQUE constraint failed: tags.name`                             | A tag with that name already exists                                | Look the tag up, and reuse it. See `get_or_create_tag`                                |
| `IntegrityError: UNIQUE constraint failed: task_tags.task_id, task_tags.tag_id`   | The same tag was attached to the same task twice                   | Check `if tag not in task.tags` before appending                                      |
| `IntegrityError: CHECK constraint failed: ck_tags_name_length`                    | The tag name is empty, or longer than 30 characters                | Use a name of 1 to 30 characters                                                      |
| `PendingRollbackError` after an error                                             | The session is waiting                                             | `db.session.rollback()`                                                               |
| `KeyError: 'urgent'` while seeding                                                | `TAGS_BY_TASK` uses a tag name that isn't in the `tags` dictionary | Check the names match exactly                                                         |
| `AttributeError: 'Task' object has no attribute 'tags'`                           | The relationship is missing, or the shell has old code             | Check the `tags` line is inside `Task`, then exit and re-open the shell               |
| The tags show in `sqlite3` but `task.tags` is empty                               | The shell loaded the task before you committed                     | Run `db.session.refresh(task)`, or restart the shell                                  |

## Check yourself

- Why does a many-to-many relationship need a third table?
- Why is `task_tags` a plain `Table`, and not a model class?
- What does `secondary=task_tags` tell SQLAlchemy?
- What does `task.tags.append(tag)` do to the database?
- What's removed when you run `task.tags.remove(tag)`? What stays?
- What happens to a task's links when you delete the task?
- Which two ways can you find tasks by tag, and what's different about them?
- Why can't SQLAlchemy stop a task from being given another user's tag?

## What's next

Your models are complete, but there's a problem that's been waiting. Every time you
changed a model, you had to delete the database and start again with `make seed`.
That's fine for practice data, but a real app has real data in it, and you can't
throw it away. In Lesson 6.6 you'll learn **migrations**, which change a database's
structure step by step, without losing a single row.

| [← Previous: Lesson 04](04-relationships.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-migrations-with-flask-migrate.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------:|
