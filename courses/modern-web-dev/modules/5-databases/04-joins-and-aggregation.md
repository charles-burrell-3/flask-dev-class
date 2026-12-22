| [← Previous: Lesson 03](03-updates-deletes-and-constraints.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-many-to-many-and-indexes.md) |
|:---------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|

# Module 05: SQL Fundamentals
## Lesson 04: Joins and aggregation

## What you'll learn

Here's the problem with the tables we've built. A task only knows its
project's `id`, as a bare number. If you want to show "Learn Jinja, in the
project Learn Flask, owned by ada", the answer is spread across three tables.

A **join** is how SQL puts it back together. It's the whole reason to split data
into related tables, because you can store each fact once and still ask questions
that span them. And **aggregation** lets you summarise lots of rows into a few:
counts, totals, averages. Together they make up most of the SQL you'll ever
write.

By the end of this lesson you'll be able to:

- Combine tables with `INNER JOIN` and `LEFT JOIN`
- Chain a join across three tables
- Explain why a project with no tasks vanishes from one kind of join and
  appears in the other
- Use table aliases to keep queries readable
- Summarise rows with `COUNT`, `MIN`, `MAX` and `AVG`
- Group rows with `GROUP BY`, and filter groups with `HAVING`

There's nothing new to install. Make sure you're on your `module-05` branch.

## Tidy up first: one build script

In Lesson 5.3 you wrote the tables and sample data at the top of
`sql/02-update-delete-constraints.sql`. This lesson's script needs the same
starting point, and copying it into every script would be a recipe for mistakes.
So give it its own file.

1. Create `sql/00-build.sql`.
2. Open `sql/02-update-delete-constraints.sql`, and copy everything from the
   `.headers on` line down to the last `INSERT INTO tasks ...;` statement of
   Part 1 (stop before the `-- ===== Part 2` heading).
3. Paste it into `sql/00-build.sql` and save.

Now any script can start with one line, `.read sql/00-build.sql`, and get a
freshly built database. (If you like, you can replace Part 1 of the `02` script
with that same line, too. It's a good habit: **don't repeat yourself**.)

Now create the script for this lesson, `sql/03-joins.sql`, and start it like
this:

```sql
-- TaskTrail practice database, part 3: joins and aggregation.

.read sql/00-build.sql

-- A little more data, so the queries have something to chew on.
INSERT INTO projects (name, description, user_id) VALUES
    ('Garden', 'Spring planting', 2);

INSERT INTO tasks (title, notes, status, priority, due_date, project_id) VALUES
    ('Order seeds', NULL, 'todo', 1, '2026-12-05', 4),
    ('Build planter', 'Cedar boards', 'in_progress', 2, '2026-12-12', 4),
    ('Buy gloves', NULL, 'done', 3, '2026-11-20', 4);
```

That gives you 2 users, 4 projects and 9 tasks. The "Empty project" (id 3) still
has no tasks, which is just what we want for demonstrating joins.

Open the shell with `sqlite3 practice.db`, and run `.read sql/03-joins.sql`.
Check it with `SELECT COUNT(*) FROM tasks;`, which should say `9`.

## Joining two tables

Here's the simplest question we couldn't answer before: show each task with its
project's **name**.

```sql
SELECT tasks.title, projects.name
FROM tasks
INNER JOIN projects ON tasks.project_id = projects.id;
```

Read it slowly:

- `FROM tasks` is the starting table.
- `INNER JOIN projects` brings in the second table.
- `ON tasks.project_id = projects.id` is the **join condition**. It says
  which rows go together: a task goes with the project whose `id` matches its
  `project_id`. This is the foreign key doing its job.
- Columns are written as `table.column`, so there's no confusion between
  `tasks.id` and `projects.id` (both tables have an `id`, and both have a name-like
  column).

The result has one row for each task, with the project's name beside it. Picture
what SQL does: for every task, it finds the matching project, and glues the two
rows together side by side.

The pattern for the `ON` clause is nearly always **the parent's primary key equals
the child's foreign key**: `projects.id = tasks.project_id`. Once you can see
which table is the parent and which is the child, joins become mechanical.

### Aliases: shorter names

Typing `projects.name` and `tasks.project_id` gets tedious. An **alias** is a short
nickname for a table, given with `AS`:

```sql
SELECT t.title, p.name AS project
FROM tasks AS t
INNER JOIN projects AS p ON t.project_id = p.id
ORDER BY p.name, t.title;
```

Now `t` means `tasks` and `p` means `projects`, everywhere in this query. We also
gave the `name` column a nicer heading, `project`. Aliases are what you'll see in
nearly all real SQL, so get comfortable reading them.

(You'll also see plain `JOIN`. It's just short for `INNER JOIN`.)

### Joining three tables

A join's result is itself a table, so you can join another onto it. To also show
each task's **owner**, join `users` through the project:

```sql
SELECT t.title, p.name AS project, u.username AS owner
FROM tasks AS t
JOIN projects AS p ON t.project_id = p.id
JOIN users AS u ON p.user_id = u.id
ORDER BY u.username, p.name, t.title;
```

Follow the chain: a task points to a project, and the project points to a user.
Each `JOIN ... ON` links one step. This is exactly the "ownership chain" we talked
about in Lesson 5.1. A task has no `user_id` of its own, so the only way to find
its owner is to walk up through its project.

And that gives you a powerful idea, which will matter a great deal in Module 7.
To show **only one user's tasks**, you just add a condition on the last table in
the chain:

```sql
SELECT t.title, t.status
FROM tasks AS t
JOIN projects AS p ON t.project_id = p.id
JOIN users AS u ON p.user_id = u.id
WHERE u.username = 'grace';
```

That's how TaskTrail will make sure people only see their own data: every query
for tasks gets filtered by the owner.

## INNER JOIN drops the unmatched

Run this and look carefully at the result:

```sql
SELECT p.name, t.title
FROM projects AS p
INNER JOIN tasks AS t ON t.project_id = p.id
ORDER BY p.id, t.id;
```

You get nine rows, for "Learn Flask", "Plan the holidays" and "Garden". Where's
"Empty project"? It's **missing**. An `INNER JOIN` only keeps rows that have a
match on both sides. A project with no tasks has nothing to be glued to, so it
disappears.

That's often what you want, but not always. If you're building a page that lists
all the projects, one of them silently vanishing would be a bug.

## LEFT JOIN keeps everything on the left

A **`LEFT JOIN`** keeps *every* row from the left table (the one after `FROM`),
whether or not it has a match. Where there's no match, the columns from the right
table are filled in with `NULL`:

```sql
SELECT p.name, t.title
FROM projects AS p
LEFT JOIN tasks AS t ON t.project_id = p.id
ORDER BY p.id, t.id;
```

Now you get ten rows. Nine are as before, and a tenth reads "Empty project" with
`NULL` in the title column.

That `NULL` gives us a neat trick for a question you'll ask often: **which rows
have *nothing* related to them?** After a `LEFT JOIN`, those are the rows where
the right side came back empty:

```sql
SELECT p.name
FROM projects AS p
LEFT JOIN tasks AS t ON t.project_id = p.id
WHERE t.id IS NULL;
```

It lists only "Empty project". (We test `t.id`, the right table's primary key,
because a real row can never have a `NULL` id. Remember to use `IS NULL`, never
`= NULL`.)

A rule of thumb:

| Join         | Keeps                                        | Use it when                                               |
|--------------|----------------------------------------------|-----------------------------------------------------------|
| `INNER JOIN` | Only rows with a match on both sides         | You only care about things that are related               |
| `LEFT JOIN`  | All rows from the left table, matched or not | You want everything from one table, plus any related data |

## Aggregation: many rows in, one row out

So far every query has returned a row per thing. **Aggregate functions** collapse
many rows into one answer:

| Function                     | Gives you                                              |
|------------------------------|--------------------------------------------------------|
| `COUNT(*)`                   | The number of rows                                     |
| `COUNT(column)`              | The number of rows where that column is **not** `NULL` |
| `MIN(column)`, `MAX(column)` | The smallest and largest value                         |
| `SUM(column)`                | The total                                              |
| `AVG(column)`                | The average                                            |

Try them on the whole tasks table:

```sql
SELECT COUNT(*) AS tasks,
       COUNT(due_date) AS with_due_date,
       MIN(priority) AS highest,
       MAX(priority) AS lowest,
       ROUND(AVG(priority), 1) AS average
FROM tasks;
```

You should get `9`, `8`, `1`, `3` and `1.8`. Notice that `COUNT(*)` says 9 but
`COUNT(due_date)` says 8: one task has no due date, and `COUNT(column)` skips
`NULL`s. That difference is worth remembering.

### GROUP BY: one answer per group

Totals are useful, but usually you want a figure **per something**: tasks per
status, tasks per project. That's what `GROUP BY` does. It sorts rows into groups
that share a value, and applies the aggregate to each group:

```sql
SELECT status, COUNT(*) AS how_many
FROM tasks
GROUP BY status
ORDER BY status;
```

You get one row for each status: `done` 3, `in_progress` 2 and `todo` 4. Every
column in the `SELECT` should either be one you grouped by, or be wrapped in an
aggregate function.

Combine grouping with a join to count tasks **per project**:

```sql
SELECT p.name, COUNT(t.id) AS task_count
FROM projects AS p
LEFT JOIN tasks AS t ON t.project_id = p.id
GROUP BY p.id, p.name
ORDER BY task_count DESC, p.name;
```

Look closely, because there are two important details:

- We used a **`LEFT JOIN`** so "Empty project" still appears.
- We counted **`COUNT(t.id)`**, not `COUNT(*)`. For "Empty project", the join
  produces one row with a `NULL` task. `COUNT(*)` would count that row and report
  `1`, which is wrong. `COUNT(t.id)` skips the `NULL` and correctly reports `0`.
  Try swapping them and see for yourself.

We grouped by both `p.id` and `p.name`. Strictly, SQLite lets you group by just
the id, but other databases (and tidy habits) prefer that everything you select
is either grouped or aggregated.

### HAVING: filtering groups

`WHERE` filters **rows**, before they're grouped. To filter **groups**, using
the result of an aggregate, you need `HAVING`:

```sql
SELECT u.username, COUNT(t.id) AS task_count
FROM users AS u
LEFT JOIN projects AS p ON p.user_id = u.id
LEFT JOIN tasks AS t ON t.project_id = p.id
GROUP BY u.id, u.username
HAVING COUNT(t.id) > 5;
```

That lists only the users with more than five tasks (just `ada`, with 6). You
can't write `WHERE COUNT(t.id) > 5`, because at the point `WHERE` runs, the
counting hasn't happened yet.

### The order of a query

A full `SELECT` has its parts in a fixed order. You've now seen them all:

| Order | Clause        | What it does                         |
|-------|---------------|--------------------------------------|
| 1     | `SELECT`      | The columns and calculations to show |
| 2     | `FROM`        | The starting table                   |
| 3     | `JOIN ... ON` | Brings in other tables               |
| 4     | `WHERE`       | Filters individual rows              |
| 5     | `GROUP BY`    | Groups the rows                      |
| 6     | `HAVING`      | Filters the groups                   |
| 7     | `ORDER BY`    | Sorts the result                     |
| 8     | `LIMIT`       | Keeps only the first few rows        |

Write them in that order, and a long query stays readable. A good habit is to
put each clause on its own line.

## Your turn: write these queries

Add each of these to `sql/03-joins.sql`, with a `--` comment saying what it does.
Write them yourself before you read the answers.

1. Every task's title, with its project's name, sorted by project name and then
   title.
2. Every task's title, project name and the owner's username, sorted by
   username, then project, then title.
3. The titles and statuses of **grace's** tasks only.
4. The names of projects that have **no** tasks.
5. The number of tasks in each project, **including** projects with none, with
   the biggest first and ties sorted by name.
6. The number of tasks in each status.
7. The usernames of users who have **more than five** tasks.
8. The overdue tasks, which are tasks that are **not done** and due **before
   `'2026-12-10'`**, with each task's title, due date and project name, earliest
   first. (A real app would use today's date. We use a fixed date so that your
   results stay the same, whenever you run the script.)

### Check your answers

**1.**
```sql
SELECT t.title, p.name AS project
FROM tasks AS t
JOIN projects AS p ON t.project_id = p.id
ORDER BY p.name, t.title;
```
Nine rows: Garden's tasks (*Build planter*, *Buy gloves*, *Order seeds*), then
Learn Flask's (*Finish Module 2*, *Learn Jinja*, *Try Bootstrap*), then Plan the
holidays' (*Book travel*, *Buy gifts*, *Write thank-you notes*).

**2.**
```sql
SELECT t.title, p.name AS project, u.username AS owner
FROM tasks AS t
JOIN projects AS p ON t.project_id = p.id
JOIN users AS u ON p.user_id = u.id
ORDER BY u.username, p.name, t.title;
```
Nine rows. The first six are `ada`'s (Learn Flask's three, then Plan the
holidays' three), and the last three are `grace`'s (Garden's).

**3.**
```sql
SELECT t.title, t.status
FROM tasks AS t
JOIN projects AS p ON t.project_id = p.id
JOIN users AS u ON p.user_id = u.id
WHERE u.username = 'grace'
ORDER BY t.title;
```
*Build planter* (`in_progress`), *Buy gloves* (`done`) and *Order seeds* (`todo`).

**4.**
```sql
SELECT p.name
FROM projects AS p
LEFT JOIN tasks AS t ON t.project_id = p.id
WHERE t.id IS NULL;
```
Just *Empty project*.

**5.**
```sql
SELECT p.name, COUNT(t.id) AS task_count
FROM projects AS p
LEFT JOIN tasks AS t ON t.project_id = p.id
GROUP BY p.id, p.name
ORDER BY task_count DESC, p.name;
```
*Garden* 3, *Learn Flask* 3, *Plan the holidays* 3, *Empty project* 0.

**6.**
```sql
SELECT status, COUNT(*) AS how_many
FROM tasks
GROUP BY status
ORDER BY status;
```
`done` 3, `in_progress` 2, `todo` 4.

**7.**
```sql
SELECT u.username, COUNT(t.id) AS task_count
FROM users AS u
LEFT JOIN projects AS p ON p.user_id = u.id
LEFT JOIN tasks AS t ON t.project_id = p.id
GROUP BY u.id, u.username
HAVING COUNT(t.id) > 5;
```
Just `ada`, with 6. (Without the `HAVING`, you'd also see `grace`, with 3.)

**8.**
```sql
SELECT t.title, t.due_date, p.name AS project
FROM tasks AS t
JOIN projects AS p ON t.project_id = p.id
WHERE t.status <> 'done'
  AND t.due_date < '2026-12-10'
ORDER BY t.due_date;
```
*Order seeds* (2026-12-05, Garden), then *Learn Jinja* (2026-12-08, Learn Flask).

If one of yours differs, work out why. Too many rows usually means a missing or
wrong `ON` clause. Too few usually means an `INNER JOIN` where you needed a
`LEFT JOIN`. A count that's off by one for an empty group usually means
`COUNT(*)` where you needed `COUNT(t.id)`.

## Run it from scratch

Check the whole script runs cleanly from nothing:

**macOS (Terminal):**

```bash
rm practice.db
sqlite3 practice.db ".read sql/03-joins.sql"
```

**Windows (PowerShell):**

```powershell
Remove-Item practice.db
sqlite3 practice.db ".read sql/03-joins.sql"
```

You should see the results of all your queries, and no errors.

## Try it

1. Build `00-build.sql` and `03-joins.sql`, and write all eight queries.
2. Check each result against the answers, and work out any difference.
3. Run Query 5 with `COUNT(*)` instead of `COUNT(t.id)`. What changes, and why?
4. Change Query 4 to use an `INNER JOIN`. What do you get, and why?
5. Write three queries of your own. For example: each project with its earliest
   due date (`MIN(t.due_date)`), the average priority per project, or all the tasks
   that belong to ada and aren't done.
6. Write the query you'd run to answer "which projects does grace own, with how
   many tasks each?". Notice how it's the same shape as Query 5, with one extra
   `WHERE`.
7. Commit your work:

   ```
   git add sql
   git commit -m "Add SQL scripts: build script, joins and aggregation"
   ```

## If something goes wrong

| What you see                                                                                         | What it probably means                                                                  | What to do                                                                                                                    |
|------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| `Error: ambiguous column name: id` (or `name`)                                                       | Both tables have a column with that name, and you didn't say which                      | Write it as `table.column`, such as `p.id` or `t.id`                                                                          |
| `Error: no such column: t.title`                                                                     | The alias isn't defined, or you've misspelt it                                          | Check `FROM tasks AS t`. Aliases are defined in `FROM` and `JOIN`                                                             |
| Hundreds of rows, or far more than expected                                                          | A missing `ON` clause makes every row pair with every other (9 tasks × 4 projects = 36) | Check each `JOIN` has an `ON` with the right keys. Test with `SELECT COUNT(*) FROM tasks, projects;` and you'll see 36        |
| A project is missing from the results                                                                | You used `INNER JOIN` where a project can have no matches                               | Use `LEFT JOIN` from the table that must keep all its rows                                                                    |
| A project with no tasks shows a count of `1`                                                         | You counted `COUNT(*)` after a `LEFT JOIN`                                              | Count a column from the right table: `COUNT(t.id)`                                                                            |
| `Error: misuse of aggregate: COUNT()`                                                                | You put an aggregate in `WHERE`                                                         | Move that condition to `HAVING`                                                                                               |
| Using an alias like `task_count` in `WHERE` or `HAVING` works in SQLite but fails in other databases | SQLite is lenient. PostgreSQL only lets you use a `SELECT` alias in `ORDER BY`          | For code that will move to PostgreSQL (Module 10), repeat the full expression in `HAVING`, and use aliases only in `ORDER BY` |
| Results for a non-grouped column look random                                                         | You selected a column that isn't grouped or aggregated                                  | Group by it, or wrap it in `MIN`/`MAX`, or remove it                                                                          |
| `.read sql/00-build.sql` fails with "cannot open"                                                    | Wrong folder, or the file is missing                                                    | Start `sqlite3` from your `tasktrail` folder, and check `sql/00-build.sql` exists                                             |
| `Error: table users already exists`                                                                  | `00-build.sql` is missing its `DROP TABLE IF EXISTS` lines                              | Check the whole of Part 1, including the `DROP` lines, was copied                                                             |
| The numbers differ from the answers                                                                  | The extra Garden project or tasks are missing, or a typo in the data                    | Check `SELECT COUNT(*) FROM tasks;` is `9` and `SELECT COUNT(*) FROM projects;` is `4`                                        |

## Check yourself

- What does the `ON` clause of a join say, and which columns usually go in it?
- What's the difference between `INNER JOIN` and `LEFT JOIN`? What happens to a
  project with no tasks in each?
- How do you find rows that have **no** related rows?
- Why does `COUNT(*)` give `1` for an empty project after a `LEFT JOIN`, and how
  do you fix it?
- What's the difference between `WHERE` and `HAVING`?
- Why can't a task's owner be found without a join?
- Why does this matter for keeping one user's data away from another's?
- What order do the parts of a `SELECT` go in?

## What's next

You can now ask nearly any question about projects, tasks and users. One
relationship is still missing from our practice database: **tags**. A task can
have many tags and a tag can be on many tasks, and as you saw in Lesson 5.1 that
needs a table in the middle. In Lesson 5.5 you'll build it, query across it with
two joins, and learn what an **index** is and why databases use them.

| [← Previous: Lesson 03](03-updates-deletes-and-constraints.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-many-to-many-and-indexes.md) |
|:---------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|
