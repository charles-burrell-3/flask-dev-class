| [← Previous: Lesson 01](01-relational-concepts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-updates-deletes-and-constraints.md) |
|:---------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------------:|

# Module 05: SQL Fundamentals
## Lesson 02: SQL basics on SQLite

## What you'll learn

Time to talk to a database. In this lesson you'll install the `sqlite3`
shell (if you need to), build two of TaskTrail's tables, fill them with a
little data, and ask your first questions in SQL.

By the end of this lesson you'll be able to:

- Open a SQLite database from the command line
- Create tables with `CREATE TABLE`
- Add rows with `INSERT`
- Read rows with `SELECT`, filtered with `WHERE` and sorted with `ORDER BY`
- Handle `NULL` correctly
- Keep your SQL in a script that you can re-run from scratch

## Install the `sqlite3` shell

**macOS (Terminal):** it's already there. Check with:

```bash
sqlite3 --version
```

**Windows (PowerShell, as Administrator):**

```powershell
choco install sqlite -y
```

Then close PowerShell, open a **new** window (a normal one this time), and
check:

```powershell
sqlite3 --version
```

Either way, you should see a version number and a date. Then run this
lesson's stage of the verify script:

```
uv run verify_env.py --stage 5
```

You should see `[PASS] sqlite3 shell installed`. (If you want to look at your
database in a point-and-click window as well, there's an optional graphical
tool: `brew install --cask db-browser-for-sqlite` on macOS, or
`choco install sqlitebrowser -y` as Administrator on Windows. You don't need
it for this course.)

## Keep database files out of Git

You're about to create a database file. These files hold data, not code,
and they change constantly, so they don't belong in your repository. Open
your `.gitignore` and add these two lines at the bottom:

```
*.db
*.sqlite3
```

Commit that now:

```
git add .gitignore
git commit -m "Ignore database files"
```

## Meet the shell

Make sure you're in your `tasktrail` folder, then start the shell and tell it
to use a database file called `practice.db`:

```
sqlite3 practice.db
```

If the file doesn't exist, SQLite creates it. Your prompt changes to
`sqlite>`. You're now talking to SQLite directly. You can type two kinds of
thing here:

- **SQL statements**, such as `SELECT ...`. They always end with a
  **semicolon** (`;`).
- **Dot commands**, such as `.tables`. They start with a full stop, and have
  **no** semicolon. They control the shell itself.

Try a few dot commands now:

| Command        | What it does                                 |
|----------------|----------------------------------------------|
| `.help`        | Lists all the dot commands                   |
| `.tables`      | Lists the tables in the database (none yet)  |
| `.schema`      | Shows the statements that created the tables |
| `.headers on`  | Shows column names above query results       |
| `.mode column` | Lines results up in neat columns             |
| `.quit`        | Leaves the shell                             |

Turn on `.headers on` and `.mode column` , because they make results far easier to read:

```
.headers on
.mode column
```

One thing catches nearly everyone: if you press `Enter` on a SQL statement
and forget the semicolon, the prompt changes to `...>`. That's SQLite saying
"I'm still waiting for the end of the statement." Just type `;` and press
`Enter`. If you're really tangled, type `;` and then carry on. To leave the
shell, type `.quit` (or press `Ctrl` + `D` on macOS, or `Ctrl` + `Z` then
`Enter` on Windows).

A few quick facts about SQL itself:

- Keywords aren't case-sensitive: `select` works the same as `SELECT`. By
  convention we write keywords in **capitals**, which makes SQL easier to
  read.
- Text values go in **single quotes**: `'Learn Flask'`. (Double quotes are
  for names of columns and tables, so don't use them for text.)
- Whitespace and line breaks don't matter, so long statements are usually
  spread across several lines.
- Comments start with `--` and run to the end of the line.

## Work in a script from the start

You could type everything straight at the prompt, but then it's lost when you
close the shell, and you can't easily fix a mistake. So we'll write our SQL in
a **script file**, and run it. Create a folder called `sql` in your project,
and a file in it called `01-create-and-query.sql`. We'll build it up in
stages.

To run a script from inside the shell, use the `.read` dot command. This
works the same on macOS and Windows:

```
.read sql/01-create-and-query.sql
```

Keep two windows handy: your editor for the script, and a terminal with
`sqlite3` open. Edit, save, then `.read` again.

## Creating tables

Put this at the top of `sql/01-create-and-query.sql`:

```sql
-- TaskTrail practice database, part 1: create tables and query them.

DROP TABLE IF EXISTS tasks;
DROP TABLE IF EXISTS projects;

CREATE TABLE projects (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    description TEXT
);

CREATE TABLE tasks (
    id          INTEGER PRIMARY KEY,
    title       TEXT NOT NULL,
    notes       TEXT,
    status      TEXT NOT NULL,
    priority    INTEGER NOT NULL,
    due_date    TEXT,
    project_id  INTEGER NOT NULL
);
```

Let's go through it:

- `CREATE TABLE name ( ... );` makes a table. Inside the brackets is a
  comma-separated list of columns. Each is a name, a type, and any extras.
- `id INTEGER PRIMARY KEY` makes `id` the primary key. In SQLite, an
  `INTEGER PRIMARY KEY` column **fills itself in** with 1, 2, 3, and so on if
  you don't give it an initial starting value.
- `NOT NULL` means the column can never be empty. We've put it on the things
  every project and task must have. `description`, `notes` and `due_date`
  are left optional.
- `project_id` is the link back to the projects table, the foreign key from
  Lesson 5.1. We haven't told SQLite that yet. It's just a number column for
  now, and in Lesson 5.3 you'll add the rule that makes it a true foreign
  key.
- The two `DROP TABLE IF EXISTS` lines at the top delete the tables first if
  they're already there. That means you can run the script as many times as
  you like, and it always starts clean. We drop `tasks` before `projects`
  because tasks depend on projects. Later, that order will matter.

Run it. Start the shell (`sqlite3 practice.db`), turn on `.headers on` and
`.mode column`, then:

```
.read sql/01-create-and-query.sql
.tables
.schema
```

`.tables` should list `projects` and `tasks`, and `.schema` should show your
`CREATE TABLE` statements back to you.

## Inserting rows

Add this to the script, below the `CREATE TABLE` statements:

```sql
INSERT INTO projects (name, description) VALUES
    ('Learn Flask', 'Work through the course'),
    ('Plan the holidays', 'Everything for the end of the year'),
    ('Empty project', 'A project with no tasks yet');

INSERT INTO tasks (title, notes, status, priority, due_date, project_id) VALUES
    ('Finish Module 2', NULL, 'done', 1, '2026-12-01', 1),
    ('Learn Jinja', 'Templates and inheritance', 'in_progress', 1, '2026-12-08', 1),
    ('Try Bootstrap', NULL, 'todo', 2, '2026-12-15', 1),
    ('Buy gifts', 'Don''t forget the neighbours', 'todo', 2, '2026-12-20', 2),
    ('Book travel', NULL, 'done', 1, '2026-11-30', 2),
    ('Write thank-you notes', NULL, 'todo', 3, NULL, 2);
```

The pattern is `INSERT INTO table (columns) VALUES (values), (values);`. The
values must be in the same order as the column list. A few details:

- We left out `id` on purpose, so SQLite fills it in. The three projects get
  ids 1, 2 and 3, and the six tasks get ids 1 to 6, in order.
- Each task's `project_id` says which project it belongs to. The first three
  tasks are in project 1 ("Learn Flask"), and the last three are in project 2
  ("Plan the holidays"). Project 3 has no tasks, on purpose. We'll want that
  later.
- `NULL` (no quotes) means "no value". The last task has no due date.
- `'Don''t forget the neighbours'` shows how to put an apostrophe inside text:
  **double it**. Otherwise SQLite thinks the apostrophe is the end of the text.

A warning for later. Notice that we typed the values straight into the SQL. That's
fine for a practice script, but a real web app must **never** build SQL by pasting
in text that users typed. Attackers can exploit that (it's called *SQL
injection*). In Module 6, you'll see how libraries handle this safely.

Run the script again with `.read`. It deletes the tables and rebuilds them with
the data. Nothing prints, as inserting doesn't produce output. Check it worked:

```
SELECT * FROM projects;
SELECT * FROM tasks;
```

You should see your three projects and six tasks, with ids filled in. The `*`
means "all columns".

## Asking questions: SELECT

`SELECT` is the most important statement in SQL. Here's its shape:

```sql
SELECT columns
FROM table
WHERE condition
ORDER BY column;
```

Only `SELECT` and `FROM` are required. The rest are optional, but must come in
that order.

**Choosing columns.** Instead of `*`, name the columns you want:

```sql
SELECT title, status FROM tasks;
```

You can give a column a different heading with `AS`:

```sql
SELECT title AS task, priority AS importance FROM tasks;
```

**Filtering with WHERE.** `WHERE` keeps only the rows that match a condition:

```sql
SELECT title, status FROM tasks WHERE status = 'todo';
```

Note that SQL uses a single `=` for comparison. Here are the operators you'll
use most:

| Operator             | Meaning                | Example                             |
|----------------------|------------------------|-------------------------------------|
| `=`                  | Equal to               | `status = 'done'`                   |
| `<>`                 | Not equal to           | `status <> 'done'`                  |
| `<`, `<=`, `>`, `>=` | Comparisons            | `priority <= 2`                     |
| `AND`, `OR`, `NOT`   | Combine conditions     | `status = 'todo' AND priority = 1`  |
| `IN (...)`           | Matches any in a list  | `status IN ('todo', 'in_progress')` |
| `BETWEEN a AND b`    | In a range             | `priority BETWEEN 1 AND 2`          |
| `LIKE`               | Matches a text pattern | `title LIKE 'B%'`                   |

In a `LIKE` pattern, `%` means "any number of characters", so `'B%'` means
"starts with B", and `'%flask%'` means "contains flask". (`LIKE` ignores upper
and lower case for plain English letters.)

**Sorting with ORDER BY.** Without `ORDER BY`, SQL doesn't promise any
particular order, and you shouldn't rely on one. To sort:

```sql
SELECT title, due_date FROM tasks ORDER BY due_date;
```

Add `DESC` for descending (biggest first). You can sort by several columns,
and the later ones break ties:

```sql
SELECT title, priority, due_date FROM tasks ORDER BY priority, due_date DESC;
```

**Limiting results.** `LIMIT` keeps only the first few rows. It's handy with
`ORDER BY`:

```sql
SELECT title FROM tasks ORDER BY due_date DESC LIMIT 3;
```

**Removing duplicates, and counting.** Two more you'll want soon:

```sql
SELECT DISTINCT status FROM tasks;
SELECT COUNT(*) FROM tasks;
```

`DISTINCT` shows each different value once. `COUNT(*)` counts rows. In
Lesson 5.4 you'll use counting properly.

## The strange case of NULL

`NULL` means "unknown", and it behaves unlike any other value. Try this:

```sql
SELECT title FROM tasks WHERE due_date = NULL;
```

You get **nothing**, even though one task has no due date. That's because
`NULL = NULL` isn't true. It's *unknown*, since one unknown thing isn't
necessarily equal to another. To test for `NULL`, you must use `IS`:

```sql
SELECT title FROM tasks WHERE due_date IS NULL;
SELECT title FROM tasks WHERE due_date IS NOT NULL;
```

`NULL` also affects sorting. In SQLite, `NULL`s sort **first** when you sort
ascending. Run `SELECT title, due_date FROM tasks ORDER BY due_date;` and
you'll see the task with no date at the top. If you'd like undated tasks last,
you can write:

```sql
SELECT title, due_date FROM tasks ORDER BY due_date IS NULL, due_date;
```

(`due_date IS NULL` is `0` for tasks with a date and `1` for the one without,
so sorting by it first pushes the undated task to the bottom.)

## Your turn: write these queries

Write each of these as a query, and add it to your script (with a `--` comment
saying what it does). Try to write them yourself before you look at the
answers.

1. All the titles and statuses of tasks whose status is `todo`.
2. The titles of tasks with priority 1, in alphabetical order.
3. Every task's title and due date, earliest first, with tasks that have no
   due date **last**.
4. The tasks with no due date.
5. The tasks that are **not done**, ordered by priority and then due date.
6. The titles of tasks that start with the letter B.
7. Tasks that are not done and are due before `'2026-12-10'`.
8. The two most urgent tasks that are not done (lowest priority number first,
   then earliest due date).
9. The different statuses in use, each shown once.
10. How many tasks there are in total.

Remember: in a script, keep `.headers on` and `.mode column` as dot commands at
the very top (before the `DROP` lines) if you want the output formatted when you
`.read` it.

### Check your answers

Here are the expected results. Your column layout may differ a little, but the
rows should match. The queries below are one way to do each.

**1.** `SELECT title, status FROM tasks WHERE status = 'todo';` gives
*Try Bootstrap*, *Buy gifts*, *Write thank-you notes*.

**2.** `SELECT title FROM tasks WHERE priority = 1 ORDER BY title;` gives
*Book travel*, *Finish Module 2*, *Learn Jinja*.

**3.** `SELECT title, due_date FROM tasks ORDER BY due_date IS NULL, due_date;`
gives *Book travel* (2026-11-30), *Finish Module 2* (2026-12-01), *Learn
Jinja* (2026-12-08), *Try Bootstrap* (2026-12-15), *Buy gifts* (2026-12-20),
then *Write thank-you notes* (no date).

**4.** `SELECT title FROM tasks WHERE due_date IS NULL;` gives *Write thank-you
notes*.

**5.** `SELECT title, priority, due_date FROM tasks WHERE status <> 'done' ORDER BY priority, due_date;`
gives *Learn Jinja*, *Try Bootstrap*, *Buy gifts*, *Write thank-you notes*.

**6.** `SELECT title FROM tasks WHERE title LIKE 'B%';` gives *Buy gifts* and
*Book travel*.

**7.** `SELECT title, due_date FROM tasks WHERE status <> 'done' AND due_date < '2026-12-10';`
gives only *Learn Jinja*. (The undated task isn't included. A comparison with
`NULL` is never true.)

**8.** `SELECT title, priority, due_date FROM tasks WHERE status <> 'done' ORDER BY priority, due_date LIMIT 2;`
gives *Learn Jinja* and *Try Bootstrap*.

**9.** `SELECT DISTINCT status FROM tasks;` gives `done`, `in_progress` and
`todo`.

**10.** `SELECT COUNT(*) FROM tasks;` gives `6`.

If one of yours differs, work out *why*. Does it return too many rows, too few,
or in the wrong order? Reading a wrong result and finding the cause is the
most important skill in SQL.

## Run it from scratch

A script is only trustworthy if it works from a clean start. Quit the shell,
delete the database, and rebuild it in one go:

**macOS (Terminal):**

```bash
rm practice.db
sqlite3 practice.db ".read sql/01-create-and-query.sql"
```

**Windows (PowerShell):**

```powershell
Remove-Item practice.db
sqlite3 practice.db ".read sql/01-create-and-query.sql"
```

You should see the results of every query print in order, with no errors. If
the script stops partway with an error, SQLite names the line. Fix it and run it
again.

## Try it

1. Install the shell, and pass stage 5 of the verify script.
2. Build the tables and rows, and run all ten queries.
3. Invent three queries of your own. For instance: tasks with priority 1 or 2
   that are `todo`, or tasks whose notes mention "neighbours" (hint: `LIKE`),
   or tasks that have notes at all.
4. Run the script from scratch (delete `practice.db` first).
5. Check `git status`. `practice.db` should **not** appear, because of your
   `.gitignore`. Then commit your script:

   ```
   git add sql
   git commit -m "Add SQL script: create tables and queries"
   ```

## If something goes wrong

| What you see                                             | What it probably means                                                       | What to do                                                                                                |
|----------------------------------------------------------|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| `sqlite3: command not found` or "not recognized"         | Not installed, or the terminal was open during the install                   | Install it (see above), and open a **new** terminal                                                       |
| The prompt shows `...>`                                  | Your statement is missing its semicolon, or quote                            | Type `;` and press `Enter`. If you left a quote open, type `'` first                                      |
| `Parse error: near "...": syntax error`                  | A typo: a missing comma, bracket or keyword                                  | Look at the text near the point the error names. Missing commas between columns are the most common cause |
| `Error: no such table: tasks`                            | The tables weren't created, or you're connected to a different database file | Check you started with `sqlite3 practice.db` from your project folder, and ran `.read`                    |
| `Error: no such column: ...`                             | A misspelt column name, or double quotes used for text                       | Use single quotes around text, and check `.schema` for the column names                                   |
| `Error: in prepare, table tasks already exists`          | You ran `CREATE TABLE` twice                                                 | Keep the `DROP TABLE IF EXISTS` lines at the top of the script                                            |
| `Runtime error: NOT NULL constraint failed: tasks.title` | You tried to insert a row with no title                                      | Check your values are in the same order as your column list                                               |
| `INSERT` fails with "N values for M columns"             | The number of values doesn't match the column list                           | Count them. Every row must have the same number as the columns                                            |
| `.read` says it can't open the file                      | Wrong path, or the shell is started in another folder                        | Quit, `cd` to your `tasktrail` folder, and restart. The path is `sql/01-create-and-query.sql`             |
| Your query returns nothing when you expect rows          | Text doesn't match exactly (`'ToDo'` vs `'todo'`), or you tested `= NULL`    | Check the exact text in the data, and use `IS NULL` for empty values                                      |
| Results are unaligned, with no column names              | `.headers on` and `.mode column` aren't set                                  | Run both dot commands, or put them at the top of the script                                               |
| `practice.db` appears in `git status`                    | `.gitignore` is missing the lines                                            | Add `*.db`. If it's already tracked, ask for help before continuing                                       |

## Check yourself

- What character ends a SQL statement, and what does the `...>` prompt mean?
- What's the difference between a SQL statement and a dot command?
- Why do we use `DROP TABLE IF EXISTS` at the top of a script?
- What does `INTEGER PRIMARY KEY` do when you insert a row without an `id`?
- Why does `WHERE due_date = NULL` return nothing? What should you write?
- Where do `NULL`s appear when you `ORDER BY` a column in SQLite?
- How do you put an apostrophe inside a piece of SQL text?
- Why is it risky to build SQL by pasting in text a user typed?

## What's next

Right now our database trusts everything you tell it. A task could point at a
project that doesn't exist, have a priority of 99, or a status of "banana". In
Lesson 5.3 you'll learn to change and delete data safely, and to add
**constraints** so the database itself refuses bad data.

| [← Previous: Lesson 01](01-relational-concepts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-updates-deletes-and-constraints.md) |
|:---------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------------:|
