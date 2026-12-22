# Module 06: SQLAlchemy and Migrations

## Welcome to Module 6

This is the module where TaskTrail finally remembers things. Right now, every
project and task lives in a Python list, and it all vanishes when the app
restarts. By the end of this module, everything you create will be saved in a
real database, and will still be there tomorrow.

You already know the hard part. In Module 5 you designed the tables and wrote
the SQL by hand. Now you'll meet **SQLAlchemy**, a library that lets you describe
those same tables as Python classes, and then does most of the SQL for you. This
kind of library is called an **ORM**, or *object-relational mapper*, because it
maps database rows onto Python objects.

You'll also learn what to do when your design *changes*. Real apps never get their
tables right the first time. **Migrations** are how you change a database's
structure safely, step by step, without losing the data that's already in it.

This is the densest module in the course, so give yourself time. There's a natural
pause point after Lesson 6.4, with a checkpoint tag you can come back to.

## What you'll be able to do

By the end of this module you'll be able to:

- Explain what an ORM is, and what it saves you from writing
- Describe tables as Python classes, with typed columns and constraints
- Create, read, update and delete rows through a session
- Read the SQL that SQLAlchemy writes on your behalf
- Model one-to-many and many-to-many relationships
- Create, read, apply and undo migrations
- Connect every create, read, update and delete page in TaskTrail to the database

## The lessons

| Lesson | Topic                                                                    | You'll install                     |
|--------|--------------------------------------------------------------------------|------------------------------------|
| 01     | [From SQL to ORM: connecting Flask to a database](01-from-sql-to-orm.md) | Flask-SQLAlchemy and Flask-Migrate |
| 02     | [Defining models](02-defining-models.md)                                 | Nothing                            |
| 03     | [Creating and querying](03-creating-and-querying.md)                     | Nothing                            |
| 04     | [Relationships (one-to-many)](04-relationships.md)                       | Nothing                            |
| 05     | [Many-to-many: tags](05-many-to-many-tags.md)                            | Nothing                            |
| 06     | [Migrations with Flask-Migrate](06-migrations-with-flask-migrate.md)     | Nothing                            |
| 07     | [Wiring CRUD to the database](07-wiring-crud-to-the-database.md)         | Nothing                            |
| 08     | [Review and checkpoint](08-review.md)                                    | Nothing                            |

Work through them in order. You'll tag `checkpoint-06a` at the end of Lesson 6.4
(as a place to rejoin if you fall behind) and `checkpoint-06` at the end of
Lesson 6.8.

## One way of writing SQLAlchemy, not two

SQLAlchemy has changed a lot over the years, and there are **two styles** in use.
The old one (version 1.x) writes queries like `Project.query.filter_by(...)`.
The current one (version 2.0) uses typed model classes and queries built with
`select()`. Plenty of blog posts, answers and tutorials online still show the old
style, and it still works, so it's easy to end up mixing the two.

In this course we use **the 2.0 style only**: `Mapped`, `mapped_column` and
`select()`. If you search online and find code that says `Model.query`, or
`db.Column(db.Integer, ...)`, it's the older style. Don't copy it in. Look for a
version of the answer written for SQLAlchemy 2.0.

## What changes in the app, and what doesn't

You're replacing *where the data lives*. You're not rewriting the pages. Back in
Module 4 you put every piece of code that touches data into one file,
`store.py`, for just this reason. Most of this module's changes land in these
places:

| File                            | What happens to it                                                                                                  |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------|
| `models.py` (new)               | Describes the tables as Python classes                                                                              |
| `store.py`                      | Its functions are rewritten to use the database instead of lists                                                    |
| `sample_data.py`                | Becomes the source for a one-off *seed* script, then is retired                                                     |
| `__init__.py` and the templates | Small changes, since projects and tasks become objects (`project.name`) instead of dictionaries (`project["name"]`) |

The user accounts you designed in Module 5 aren't built yet. They arrive in
Module 7, and adding `user_id` to the projects that already exist will be a nice,
realistic second migration.

## Before you start

You should have finished Module 5 and merged it. Check that your tools are in
order and `main` is up to date:

```
make check
git switch main
git pull
git status
```

Everything should pass, and `git status` should be clean. Then start this module's
branch:

```
git switch -c module-06
```

As always, commands under **macOS (Terminal)** and **Windows (PowerShell)** are for
those systems, and unlabelled commands work on both. If you get stuck, read the
"If something goes wrong" table, check Appendix D, search the exact error, then ask
in the course community.

## What you'll have at the end

- A `models.py` with `Project`, `Task` and `Tag` models, with relationships
- A SQLite database for TaskTrail, built by migrations, plus a seed script that
  fills it with sample data
- A TaskTrail that saves everything you create, and still has it after a restart
- At least two migrations, in a `migrations/` folder
- Two tags on GitHub: `checkpoint-06a` and `checkpoint-06`

## A tip for the whole module

Turn the **SQL echo** on in Lesson 6.3 and leave it on. It prints every statement
SQLAlchemy sends to the database, and since you've written SQL by hand, you can
read all of it. It's the quickest way to take the magic out of the ORM, and the
quickest way to find out why something's slow or wrong.

And when something goes wrong, trust your Module 5 habits: keep your data tiny,
look at the actual rows with the `sqlite3` shell, and read the error message from
the bottom up. The last line of a Python traceback is the one that tells you what
happened.
