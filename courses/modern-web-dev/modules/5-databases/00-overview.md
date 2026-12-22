# Module 05: SQL Fundamentals

## Welcome to Module 5

At the end of Module 4, TaskTrail could create, edit and delete projects and
tasks, but every change vanished when the app restarted. To fix that we need
a **database**: a program, or in our case a file, that stores data safely and
lets you ask it questions.

Databases speak a language called **SQL** (pronounced "sequel" or "S-Q-L",
and both are fine). It's been around since the 1970s and it's still one of
the most useful skills in programming. In the next module you'll use a
library called SQLAlchemy that writes SQL *for* you. Before that, you're
going to write it yourself, by hand. That might seem like a detour, but it's
the opposite: people who've written SQL themselves find the library
straightforward, and people who haven't find it mysterious.

So this module is a little different from the last few. You won't be
touching the Flask app at all. You'll be working in a terminal with a tiny
database, exploring it, breaking it on purpose, and fixing it.

## What you'll be able to do

By the end of this module you'll be able to:

- Explain tables, rows, keys, relationships and data types
- Draw a database design for TaskTrail
- Create tables, and add, read, change and delete rows with SQL
- Protect your data with constraints, and read the errors when you break them
- Combine tables with joins, and summarize them with `GROUP BY`
- Model a many-to-many relationship (tasks and tags)

## The lessons

| Lesson | Topic                                                                                  | You'll install                     |
|--------|----------------------------------------------------------------------------------------|------------------------------------|
| 01     | [Relational concepts, and drawing TaskTrail's design](01-relational-concepts.md)       | Nothing                            |
| 02     | [SQL basics: creating tables, inserting and querying rows](02-sql-basics-on-sqlite.md) | The `sqlite3` shell (Windows only) |
| 03     | [Updates, deletes and constraints](03-updates-deletes-and-constraints.md)              | Nothing                            |
| 04     | [Joins and aggregation](04-joins-and-aggregation.md)                                   | Nothing                            |
| 05     | [Many-to-many relationships and indexes](05-many-to-many-and-indexes.md)               | Nothing                            |
| 06     | [Review and wrap-up](06-review.md)                                                     | Nothing                            |

Work through them in order. Each lesson ends with a "Check yourself". If you
can't answer those, go back before moving on, since SQL builds on itself
more than most topics.

## No database server needed

You might expect to install a big database program. You won't. We'll use
**SQLite**, which stores an entire database in a single file on your
computer, and needs no server running in the background. macOS already
includes it, and Windows takes a one-line install in Lesson 5.2. Later in the
course, in Module 10, you'll switch to PostgreSQL inside a Docker
container, the way many real production systems run. Almost everything you
learn here carries straight over.

## Before you start

You should have finished Module 4 and merged it. Check that your tools are in
order and `main` is up to date:

```
make check
git switch main
git pull
git status
```

Everything should pass, and `git status` should be clean. Then start this
module's branch:

```
git switch -c module-05
```

You'll keep this module's work in two new folders in your project: `docs/`
for your design diagram, and `sql/` for your SQL scripts. At the end, in
Lesson 5.6, you'll open a pull request for them. This module doesn't get a
`checkpoint` tag, because there's no app code to snapshot. Your SQL scripts
are the deliverable.

As always, commands under **macOS (Terminal)** and **Windows
(PowerShell)** are for those systems, and unlabelled commands work on both.
If you get stuck, read the "If something goes wrong" table, check Appendix D,
search the exact error, then ask in the course community.

## What you'll have at the end

- A design diagram for TaskTrail's database, in `docs/`
- Three or more SQL scripts in `sql/` that build and query a small TaskTrail
  database
- A feel for what a database does, so SQLAlchemy won't seem like magic
- A pull request, merged into `main`

## A tip for the whole module

Keep your database tiny. A project with three tasks is enough to show
every idea in this module. A handful of rows you can see all at once is far
easier to reason about than a thousand you can't. And keep every statement
you run in a script file, not just typed at the prompt, so you can run it
again from scratch whenever you like.
