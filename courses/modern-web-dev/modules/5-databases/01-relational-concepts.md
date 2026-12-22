| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-sql-basics-on-sqlite.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|

# Module 05: SQL Fundamentals
## Lesson 01: Relational concepts

## What you'll learn

Before we write any SQL, let's get the ideas straight. This lesson has no
commands to run, just concepts, and a drawing exercise at the end. The ideas
here are the foundation for the whole module, and for the models you'll write
in Module 6, so take your time.

By the end of this lesson you'll be able to:

- Say why TaskTrail needs a database
- Describe tables, rows, columns, primary keys and foreign keys
- Tell one-to-many from many-to-many relationships
- Choose sensible data types for SQLite
- Draw an entity-relationship diagram for TaskTrail

There's nothing to install in this lesson.

## Why a database?

Remember the limitations list at the end of Lesson 4.4? Our Python lists
lost their data on restart, were shared by every visitor, and couldn't cope
with two requests at once. A database fixes all of those, and gives us more:

- **Persistence.** Data is written to disk, so it survives restarts.
- **Safety.** Changes either complete fully or not at all, so a crash halfway
  through can't leave your data half-updated.
- **Rules.** The database can refuse bad data, such as a task with no
  title, no matter which program tries to save it.
- **Questions.** You can ask things like "which tasks are overdue, across
  all my projects, newest first?" and get the answer in one step.
- **Many users at once.** It's built to handle lots of simultaneous
  requests without them stepping on each other.

The kind of database we'll use is called **relational**, because it stores
data in tables that are related to each other. It's the most common kind in
the world, and it's what Flask apps like TaskTrail use.

## A table is a spreadsheet with rules

Picture a spreadsheet. A **table** works the same way: it has named
**columns** across the top, and **rows** going down. Here's a table of
projects:

| id | name              | description                        |
|----|-------------------|------------------------------------|
| 1  | Learn Flask       | Work through the course            |
| 2  | Plan the holidays | Everything for the end of the year |
| 3  | Empty project     | A project with no tasks yet        |

Each row is one **record**: one project. Each column is one **attribute**
that every record has. But unlike a spreadsheet, a table has strict rules:

- Every row has exactly the same columns.
- Every column has a **data type**, such as whole number or text, and every
  value in it must fit.
- You can add rules of your own, such as "this column can never be empty",
  or "no two rows can have the same value here". Those are called
  **constraints**, and you'll meet them in Lesson 5.3.

A database is a collection of tables. TaskTrail will have a handful.

## Primary keys: telling rows apart

Imagine two projects both called "Homework". If a task says "this belongs to
Homework", which one does it mean? Names can repeat, and they can change. So
every table needs a column that identifies each row for certain.

That's the **primary key**. Its rules are strict:

- It's **unique**: no two rows share a value.
- It's **never empty**.
- It **never changes**, and is never reused for a different row.

By convention it's a whole number called `id`, and the database hands them out
automatically (1, 2, 3, and so on). In the table above, `id` is the primary
key. Notice that you can rename "Learn Flask" to something else, and its
identity, `1`, stays the same.

## Foreign keys: connecting tables

Now tasks. Each task belongs to one project. How do we record that? You
might be tempted to write the project's name in the task:

| id | title           | project     |
|----|-----------------|-------------|
| 1  | Finish Module 2 | Learn Flask |
| 2  | Learn Jinja     | Learn Flask |

It works, until you rename the project. Now you'd have to update every task,
and if you miss one, your data disagrees with itself. Instead, store the
project's **id**:

| id | title           | project_id |
|----|-----------------|------------|
| 1  | Finish Module 2 | 1          |
| 2  | Learn Jinja     | 1          |
| 3  | Buy gifts       | 2          |

The `project_id` column is a **foreign key**: a column whose values point to
the primary key of another table. Now the project's name lives in exactly one
place. Rename it there, and every task follows automatically. The principle
is: **store each fact once, and point to it from everywhere else.**

A foreign key is also a rule. The database can refuse a task whose
`project_id` doesn't match any real project, so you can't have a task
belonging to nothing.

## Relationships

Tables relate to each other in three ways. You'll meet all of them in
TaskTrail.

**One-to-many.** One project has many tasks, but each task belongs to only
one project. This is by far the most common relationship. The rule for
modelling it is simple: **the foreign key goes on the "many" side.** The task
has a `project_id`. The project does *not* have a list of task ids, because a
single cell can only hold one value.

TaskTrail has two of these: a user has many projects, and a project has many
tasks.

**One-to-one.** One row in a table matches exactly one row in another, such as
a user and their profile. It's rare, and we won't need it.

**Many-to-many.** Here, a row on each side can match many rows on the other
side. A task can have several tags ("urgent", "home"), and a tag can be on
many tasks. You can't model this with a single foreign key. Where would it
go? Put `tag_id` on the task and each task could only have one tag. Put
`task_id` on the tag and each tag could only be on one task.

The solution is a third table in the middle, called a **link table** or
**association table**. Each row says "this task has that tag":

| task_id | tag_id |
|---------|--------|
| 1       | 1      |
| 1       | 2      |
| 2       | 1      |

Task 1 has tags 1 and 2, and tag 1 is on tasks 1 and 2. Two one-to-many
relationships, joined back to back, make one many-to-many. We'll build
exactly this in Lesson 5.5.

## Data types in SQLite

Every column has a type. SQLite keeps things simple, with these main ones:

| Type      | What it stores                     | Example             |
|-----------|------------------------------------|---------------------|
| `INTEGER` | Whole numbers                      | `3`, `-12`          |
| `TEXT`    | Text of any length                 | `'Learn Flask'`     |
| `REAL`    | Numbers with decimals              | `3.14`              |
| `BLOB`    | Raw bytes, such as a file          | (we won't use this) |
| `NULL`    | Not really a type: a missing value |                     |

A few things to know:

- **Dates are stored as `TEXT`**, in the form `'2026-12-08'` (year, month, day).
  SQLite has no separate date type. This format is a good one to use, because
  it sorts correctly as text, with the earliest date first. It's also the
  format our Python `store.py` has been using. That wasn't an accident.
- **Booleans are stored as `INTEGER`**: `0` for false and `1` for true.
- **`NULL` means "no value" or "unknown".** It's not the same as an empty
  text `''`, and it's not the same as `0`. A task with no due date has a
  `NULL` due date. A lot of SQL bugs come from forgetting that `NULL` is
  special, and we'll look at it again in Lesson 5.2.
- SQLite is relaxed about types, and will let you store text in an `INTEGER`
  column without complaint. Other databases, like PostgreSQL, are strict.
  Habitually choose the correct type, and your code will move easily from one
  to the other.

## Exercise: design TaskTrail's database

Now it's your turn. TaskTrail is a multi-user app where people organize
**projects**, break them into **tasks**, and label tasks with **tags**. Each
user sees only their own data. Here's what each thing needs to store:

- A **user** has an email address (which must be unique), a username, a
  password (stored as a "hash", which you'll learn about in Module 7), and
  the date they signed up.
- A **project** has a name, a description and a created date, and belongs to
  a user.
- A **task** has a title, some notes, a status (`todo`, `in_progress` or
  `done`), a priority from 1 to 3, a due date (optional), a created date and a
  completed date (optional), and belongs to a project.
- A **tag** has a name, and belongs to a user. A task can have many tags, and
  a tag can be on many tasks.

**Your job:** work out the tables, their columns, the primary and foreign
keys, and the relationships between tables. Do this in two stages.

**Stage 1: sketch it on paper.** Draw a box for each table. Inside, list its
columns. Mark the primary key and each foreign key, and draw a line between
tables that are related. Ask yourself for every line: is this one-to-many or
many-to-many? Where does the foreign key go? Take your time, and expect to
cross things out. Don't peek at the answer below.

**Stage 2: write it down as a diagram you can keep.** A paper sketch is
fine for thinking, but we want a version that lives in your repository and
can change along with your project. We'll use **Mermaid**, a way of writing
diagrams as text. GitHub draws Mermaid diagrams automatically, right on the
page.

Create a folder called `docs` in your project, and a file inside it named
`er-diagram.md`. Start with this skeleton:

````
# TaskTrail database design

```mermaid
erDiagram
    USERS ||--o{ PROJECTS : owns
```
````

(The four backticks above are just so this page can show you the three inside
them. In your file, you write the three-backtick version, with
`mermaid` after the opening ones.)

This is an **entity-relationship diagram**, an "ER diagram". Each table is
an *entity*, and each line is a *relationship*. The line `USERS ||--o{ PROJECTS : owns` says "a user owns projects". The odd symbols are
called **crow's foot notation**, and they say how many on each side:

| Symbol         | Meaning      |
|----------------|--------------|
| `\|\|`         | Exactly one  |
| `o\|`          | Zero or one  |
| `}o` or `o{`   | Zero or many |
| `}\|` or `\|{` | One or many  |

So `USERS ||--o{ PROJECTS` means "exactly one user, zero or many projects".
Read it left to right. The word after the colon is a label for the line.

To describe a table's columns, add a block under the relationships:

````
    PROJECTS {
        integer id PK
        text name
        integer user_id FK
    }
````

Each line is a type, a column name, and optionally `PK` (primary key), `FK`
(foreign key) or `UK` (unique). Fill in your whole design: every table, every
column, every relationship.

To **see** the diagram, you need GitHub to draw it. Save your file, then:

```
git add docs
git commit -m "Add the TaskTrail database design"
git push -u origin module-05
gh browse docs/er-diagram.md --branch module-05
```

The last command opens the file in your browser, where the diagram appears.
(If you'd rather not wait for GitHub, you can paste your Mermaid text into
the free online editor at [mermaid.live](https://mermaid.live) to see it as
you go.)

If the diagram shows an error instead of a picture, there's a typo in your
Mermaid text. Check the spelling of `erDiagram`, make sure each table block
has matching braces, and make sure you've put the symbols between the table
names.

## Check your design

Once you've finished your own, compare it with this one. Don't expect a perfect
match. There's more than one good design, but check that yours handles the same
ideas.

````
```mermaid
erDiagram
    USERS ||--o{ PROJECTS : owns
    USERS ||--o{ TAGS : owns
    PROJECTS ||--o{ TASKS : contains
    TASKS ||--o{ TASK_TAGS : has
    TAGS ||--o{ TASK_TAGS : labels

    USERS {
        integer id PK
        text email UK
        text username
        text password_hash
        text created_at
    }
    PROJECTS {
        integer id PK
        text name
        text description
        text created_at
        integer user_id FK
    }
    TASKS {
        integer id PK
        text title
        text notes
        text status
        integer priority
        text due_date
        text created_at
        text completed_at
        integer project_id FK
    }
    TAGS {
        integer id PK
        text name
        integer user_id FK
    }
    TASK_TAGS {
        integer task_id PK, FK
        integer tag_id PK, FK
    }
```
````

Here's what to check in yours:

- **Five tables**, not four. The fifth, `task_tags`, is the link table that
  makes the many-to-many relationship between tasks and tags work. If you drew
  a line straight between `tasks` and `tags`, that's the right idea, just
  drawn at a higher level. In a real database it becomes this extra table.
- **Foreign keys on the "many" side.** `projects` has `user_id`, `tasks` has
  `project_id`, and `tags` has `user_id`. None of the "one" sides stores a list.
- **The link table's key.** `task_tags` has no `id` of its own. Its primary key
  is the *pair* `(task_id, tag_id)`, which also guarantees that a tag can't be
  attached to the same task twice. A key made from several columns is called a
  **composite key**.
- **Dates as text, booleans as integers.** (There are no booleans here yet.
  The `status` column is text holding one of three words.)
- **Optional fields.** `due_date` and `completed_at` are allowed to be empty
  (`NULL`). The diagram doesn't show that yet, but we'll deal with it in
  Lesson 5.3.
- **Where's the user on a task?** There isn't a `user_id` on `tasks`. A task
  belongs to a project, and a project belongs to a user, so we can always find
  a task's owner by following the chain. Storing it twice would break our
  "store each fact once" principle. This chain will matter a lot in Module 7,
  when we make sure users only see their own data.

A good habit: before you code anything that stores data, **draw it first**.
It takes ten minutes, and it's far cheaper to fix a diagram than a database
full of data.

## Try it

1. Do the sketch on paper first, then write it in Mermaid.
2. View it on GitHub with `gh browse`. Is everything in the picture?
3. Compare with the answer above, and fix anything you missed.
4. Think of one more thing TaskTrail might want to store, such as a task's
   comments, or a project's due date. Where would it go in your diagram, and
   what kind of relationship would it be?
5. Make sure your final diagram is committed:

   ```
   git add docs
   git commit -m "Refine the database design"
   ```

## If something goes wrong

| What you see                                        | What it probably means                              | What to do                                                                                                                |
|-----------------------------------------------------|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| GitHub shows an error instead of a diagram          | A typo in the Mermaid text                          | Check `erDiagram` is spelled right, braces are matched, and each relationship line has names on both sides of the symbols |
| The diagram doesn't show at all, just the text      | The code block isn't marked as Mermaid              | Check the opening fence is three backticks followed by `mermaid`, and the closing fence is three backticks                |
| `gh browse` says it can't open the page             | The branch hasn't been pushed, or the path is wrong | Run `git push -u origin module-05`, and check the file is at `docs/er-diagram.md`                                         |
| `git push` is rejected                              | You're on `main`, which is protected                | Run `git branch` and make sure you're on `module-05`                                                                      |
| `gh browse` opens a browser you didn't expect       | It uses your default browser                        | That's fine. Copy the address if you need to                                                                              |
| Your many-to-many line has a symbol on one end only | A symbol is missing                                 | Use `}o--o{` for many-to-many, with a symbol on each side                                                                 |
| You're not sure where a foreign key goes            | The relationship might be many-to-many              | Ask: can the "other" side have many too? If yes, you need a link table. If not, the key goes on the "many" side           |

## Check yourself

- Can you name three things a database gives you that our Python lists
  didn't?
- What are the three rules of a primary key?
- What is a foreign key, and why is it better to store a project's `id` on a
  task than the project's name?
- In a one-to-many relationship, which table gets the foreign key?
- Why can't a many-to-many relationship be done with a single foreign
  key? What do we use instead?
- How are dates and true/false values stored in SQLite?
- What's the difference between `NULL`, `0` and an empty text?

## What's next

You've designed a database, so it's time to build one. In Lesson 5.2 you'll
open the `sqlite3` shell, create a couple of the tables from your design,
fill them with data, and ask your first questions in SQL.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-sql-basics-on-sqlite.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|
