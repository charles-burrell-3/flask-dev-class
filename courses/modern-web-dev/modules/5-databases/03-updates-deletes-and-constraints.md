| [← Previous: Lesson 02](02-sql-basics-on-sqlite.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-joins-and-aggregation.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|

# Module 05: SQL Fundamentals
## Lesson 03: Updates, deletes and constraints

## What you'll learn

So far you've only added and read data. Real data changes: tasks get finished,
typos get fixed, projects get thrown away. In this lesson you'll learn to
change and remove rows, and to do it **safely**, because `UPDATE` and `DELETE`
are the two statements that can quietly wreck a database in a single
keystroke.

Then you'll teach your database to defend itself. Right now it will accept a
task with a priority of 99, a status of "banana", or a project that doesn't
exist. You'll add **constraints**, rules that the database enforces no matter
what program is talking to it. Finally you'll break each rule on purpose, so
you can recognise the error messages when you meet them for real.

By the end of this lesson you'll be able to:

- Change rows with `UPDATE`, and remove them with `DELETE`
- Explain why a missing `WHERE` is dangerous, and use a transaction as a
  safety net
- Use `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`, `PRIMARY KEY` and
  `FOREIGN KEY` constraints
- Turn on foreign key enforcement in SQLite, and explain why you must
- Read a constraint error and fix the statement that caused it

There's nothing new to install. Make sure you're on your `module-05` branch
(`git branch` shows which), and open the shell on your practice database:

```
sqlite3 practice.db
```

Then turn on the friendly output settings again, since they reset every time
you start the shell:

```
.headers on
.mode column
```

(If `practice.db` is missing, rebuild it with
`.read sql/01-create-and-query.sql`.)

## UPDATE: changing rows

`UPDATE` changes values in rows that already exist. Here's its shape:

```sql
UPDATE table
SET column = value, column = value
WHERE condition;
```

For example, to mark the task "Learn Jinja" as done:

```sql
UPDATE tasks SET status = 'done' WHERE title = 'Learn Jinja';
```

You can change several columns at once by separating them with commas, and the
new value can be worked out from the old one:

```sql
UPDATE tasks SET priority = priority + 1 WHERE id = 4;
```

After any change, SQLite can tell you how many rows it touched:

```sql
SELECT changes();
```

That's a useful sanity check. If you expected to change one row and
`changes()` says 6, you've just learned something important, and a lot sooner
than you would otherwise.

## DELETE: removing rows

`DELETE` removes rows:

```sql
DELETE FROM tasks WHERE id = 6;
```

There's no `SET` here, just a table and a `WHERE`. And there is **no recycle
bin**. Once a row is deleted and the change is saved, it's gone.

## The most dangerous mistake in SQL

Look at these two statements. They're each one line, and each is missing
something:

```sql
UPDATE tasks SET status = 'done';
DELETE FROM tasks;
```

Without a `WHERE`, the statement applies to **every row in the table**. The
first marks every task done. The second deletes every task. SQLite won't ask
"are you sure?". It just does it. This single mistake has caused real outages
at real companies, so build these habits right now:

1. **Write the `WHERE` first.** Type it before you type the `SET`.
2. **Look before you leap.** Turn the statement into a `SELECT` with the same
   `WHERE`, and check it returns exactly the rows you expect:

   ```sql
   SELECT * FROM tasks WHERE id = 4;
   UPDATE tasks SET priority = priority + 1 WHERE id = 4;
   ```

3. **Check afterwards.** Run `SELECT changes();`, and look at the rows again.
4. **Use a transaction** when you're not sure. Read on.

## Transactions: a safety net

A **transaction** groups statements together so they succeed or fail as one
unit. You start one with `BEGIN;`. Nothing you do afterwards is permanent
until you say so:

- `COMMIT;` saves everything since the `BEGIN`.
- `ROLLBACK;` throws everything away, as if it never happened.

Try it. This is a safe way to run a dangerous statement and look at the
damage:

```sql
BEGIN;
UPDATE tasks SET status = 'done';
SELECT title, status FROM tasks;
```

Every task now says `done`, which is exactly what the missing `WHERE` does.
But nothing is saved yet. Undo it:

```sql
ROLLBACK;
SELECT title, status FROM tasks;
```

Your tasks are back to how they were. That `BEGIN` ... `ROLLBACK` pattern is a
wonderful way to experiment, and we'll use it in this lesson's exercises. Real
applications use transactions too, so that a crash halfway through a series of
changes can't leave the database half-updated. It's the "safety" promise from
Lesson 5.1.

Two things to remember: if you quit the shell with a transaction still open,
the unsaved changes are discarded. And if you want to keep your changes, you
must `COMMIT;`.

## Constraints: rules the database enforces

A **constraint** is a rule attached to a table. If any statement would break
the rule, the database refuses it and reports an error, and nothing changes.
You've already used two: `PRIMARY KEY` and `NOT NULL`. Here's the full set
you'll use:

| Constraint          | What it enforces                                             |
|---------------------|--------------------------------------------------------------|
| `PRIMARY KEY`       | The column is unique and never empty, and identifies the row |
| `NOT NULL`          | The column must always have a value                          |
| `UNIQUE`            | No two rows may have the same value in this column           |
| `CHECK (condition)` | The condition must be true for every row                     |
| `DEFAULT value`     | If you don't supply a value, use this one                    |
| `FOREIGN KEY`       | The value must match a row in another table                  |

(`DEFAULT` isn't a rule exactly, since it doesn't refuse anything, but it
belongs here because it's declared the same way.)

You might ask why we need these when our Flask forms already validate input.
Because forms are only one way in. Tomorrow there might be an import script, a
second app, or a bug in your own code that skips validation. A constraint
protects the data from all of them, however the bad value tries to get in. Think
of it as two layers: the form gives people a friendly message, and the database
is the last line of defence. We'll even reuse the same limits we put on our
forms: a title of 1 to 100 characters, a priority of 1 to 3, and a status that
must be one of three words.

## Build a database that defends itself

SQLite can't add most constraints to a table that already exists, so we'll do
what our script already does: drop the tables and create them again, this time
with the rules built in. We'll also add the `users` table from our design in
Lesson 5.1, so that projects can have an owner.

Start a **new** script. Create `sql/02-update-delete-constraints.sql`, and put
this in it as **Part 1**:

```sql
-- TaskTrail practice database, part 2: constraints, updates and deletes.

.headers on
.mode column

-- SQLite only enforces foreign keys if you ask it to, every time you connect.
PRAGMA foreign_keys = ON;

-- ===== Part 1: build the tables, with rules =====

DROP TABLE IF EXISTS tasks;
DROP TABLE IF EXISTS projects;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id            INTEGER PRIMARY KEY,
    email         TEXT NOT NULL UNIQUE,
    username      TEXT NOT NULL,
    password_hash TEXT NOT NULL
);

CREATE TABLE projects (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    description TEXT,
    user_id     INTEGER NOT NULL REFERENCES users (id),
    CONSTRAINT name_length        CHECK (length(name) BETWEEN 1 AND 80),
    CONSTRAINT description_length CHECK (length(description) <= 500)
);

CREATE TABLE tasks (
    id         INTEGER PRIMARY KEY,
    title      TEXT NOT NULL,
    notes      TEXT,
    status     TEXT NOT NULL DEFAULT 'todo',
    priority   INTEGER NOT NULL DEFAULT 2,
    due_date   TEXT,
    project_id INTEGER NOT NULL REFERENCES projects (id) ON DELETE CASCADE,
    CONSTRAINT title_length   CHECK (length(title) BETWEEN 1 AND 100),
    CONSTRAINT valid_status   CHECK (status IN ('todo', 'in_progress', 'done')),
    CONSTRAINT valid_priority CHECK (priority BETWEEN 1 AND 3)
);

INSERT INTO users (email, username, password_hash) VALUES
    ('ada@example.com', 'ada', 'not-a-real-hash'),
    ('grace@example.com', 'grace', 'not-a-real-hash');

INSERT INTO projects (name, description, user_id) VALUES
    ('Learn Flask', 'Work through the course', 1),
    ('Plan the holidays', 'Everything for the end of the year', 1),
    ('Empty project', 'A project with no tasks yet', 2);

INSERT INTO tasks (title, notes, status, priority, due_date, project_id) VALUES
    ('Finish Module 2', NULL, 'done', 1, '2026-12-01', 1),
    ('Learn Jinja', 'Templates and inheritance', 'in_progress', 1, '2026-12-08', 1),
    ('Try Bootstrap', NULL, 'todo', 2, '2026-12-15', 1),
    ('Buy gifts', 'Don''t forget the neighbours', 'todo', 2, '2026-12-20', 2),
    ('Book travel', NULL, 'done', 1, '2026-11-30', 2),
    ('Write thank-you notes', NULL, 'todo', 3, NULL, 2);
```

(To keep the practice database small, we've left a few columns from the full
design, such as `created_at`, out of the tables. You'll add them back in
Module 6.)

Let's go through the new ideas:

- **`PRAGMA foreign_keys = ON;`** This is the most important line to
  remember, and it's a SQLite quirk. By default, SQLite *ignores* foreign
  key rules. You have to switch enforcement on **every time you connect** to
  a database. Without this line, the `REFERENCES` rules below do nothing at
  all. (Other databases such as PostgreSQL always enforce them. We'll prove
  below why SQLite's default is a trap.)
- **`UNIQUE`** on `email` means no two users can share an email address.
- **`REFERENCES users (id)`** declares a foreign key: `projects.user_id` must
  match an existing `users.id`. Read it as "points to".
- **`ON DELETE CASCADE`** on `tasks.project_id` says what to do when a project is
  deleted: delete its tasks too. Without it, SQLite would refuse to delete a
  project that still has tasks. For tasks inside a project, cascading is
  what we want, and it's exactly what our Flask app did in Lesson 4.5. For
  `projects.user_id` we left it out, so you **can't** delete a user who still
  owns projects. That's a deliberate safeguard.
- **`DEFAULT 'todo'` and `DEFAULT 2`** fill in a status and priority when an
  insert doesn't give them.
- **`CONSTRAINT name CHECK (...)`** gives a rule a name, which then appears
  in the error message when someone breaks it. It makes errors much easier
  to read. The rules mirror our forms: a name of 1 to 80 characters, a title
  of 1 to 100, a status from the list of three, and a priority of 1 to 3.
- The table order matters. We drop `tasks` first, then `projects`, then
  `users`, because each depends on the next. We create them in the opposite
  order, for the same reason.

Run it, from the shell:

```
.read sql/02-update-delete-constraints.sql
.tables
.schema
```

You should see `projects`, `tasks` and `users`. Then check the data:

```
SELECT * FROM users;
SELECT * FROM projects;
SELECT COUNT(*) FROM tasks;
```

You should see 2 users, 3 projects, and a task count of 6.

## Part 2: practise changing data

Now use `UPDATE` and `DELETE` safely. Add this to your script as **Part 2**.
Each exercise is wrapped in `BEGIN` and `ROLLBACK`, so the script can be
re-run without wrecking the data, and each one ends with a `SELECT` that shows
the effect. Here's the first, written out for you as a pattern:

```sql
-- ===== Part 2: updates and deletes (each one is rolled back) =====

-- Mark "Learn Jinja" as done.
BEGIN;
UPDATE tasks SET status = 'done' WHERE title = 'Learn Jinja';
SELECT changes() AS rows_changed;
SELECT id, title, status FROM tasks WHERE id = 2;
ROLLBACK;
```

Now write the rest yourself, using the same pattern (`BEGIN`, the change, a
check, then `ROLLBACK`). Add a `--` comment above each:

1. Move the "Buy gifts" task's due date to `'2026-12-22'`, and clear its
   notes (set them to `NULL`), in one statement.
2. Add one to the priority of every `todo` task in project 1.
3. Delete the "Write thank-you notes" task.
4. Delete the whole "Plan the holidays" project (id 2), then show how many
   tasks are left in the whole table. This tests the cascade.
5. Deliberately run `UPDATE tasks SET status = 'done';` with no `WHERE`, show
   every task's status, and roll it back. Then show them again, to prove the
   rollback worked.

### Check your answers

1. `UPDATE tasks SET due_date = '2026-12-22', notes = NULL WHERE title = 'Buy gifts';`
   reports `1` row changed, and the check `SELECT title, due_date, notes FROM tasks WHERE id = 4;`
   shows the new date and an empty notes cell.
2. `UPDATE tasks SET priority = priority + 1 WHERE project_id = 1 AND status = 'todo';`
   changes `1` row. Only "Try Bootstrap" matches, and its priority goes from 2
   to 3. (Think about what would happen if a task already had priority 3. The
   `CHECK` rule would refuse the change. That's the constraint doing its job.)
3. `DELETE FROM tasks WHERE title = 'Write thank-you notes';` changes `1` row.
   Check with `SELECT COUNT(*) FROM tasks;`, which now says `5`.
4. `DELETE FROM projects WHERE id = 2;` then `SELECT COUNT(*) FROM tasks;`
   gives `3`. The three tasks belonging to project 2 were deleted
   automatically, which is the cascade. Only project 1's tasks remain.
5. With no `WHERE`, every row shows `done`. After `ROLLBACK`, the statuses are
   back to `done`, `in_progress`, `todo`, `todo`, `done`, `todo`.

## Part 3: break every rule

Now for the fun part. Each statement below breaks one rule. For **each one**:

1. **Predict.** Read it, and decide which rule it breaks, and what the error
   will say. Write your prediction in a `--` comment.
2. **Run it.** Add it to the script as **Part 3** and see what happens.
3. **Fix it.** Write a corrected version underneath that works.

```sql
-- ===== Part 3: break every rule =====

-- V1
INSERT INTO tasks (title, status, priority, project_id)
VALUES (NULL, 'todo', 2, 1);

-- V2
INSERT INTO users (email, username, password_hash)
VALUES ('ada@example.com', 'ada2', 'not-a-real-hash');

-- V3
INSERT INTO tasks (title, status, priority, project_id)
VALUES ('Water the plants', 'todo', 5, 1);

-- V4
INSERT INTO tasks (title, status, priority, project_id)
VALUES ('Water the plants', 'banana', 2, 1);

-- V5
INSERT INTO tasks (title, status, priority, project_id)
VALUES ('Water the plants', 'todo', 2, 99);

-- V6
DELETE FROM users WHERE id = 1;

-- V7
INSERT INTO tasks (id, title, project_id)
VALUES (1, 'Water the plants', 1);
```

When a statement fails inside a script, SQLite prints the error and the line it
was on, then carries on with the next statement. A failed statement changes
nothing.

### Check your predictions

|        | The error                                 | Why                                            | A fix                                                |
|--------|-------------------------------------------|------------------------------------------------|------------------------------------------------------|
| **V1** | `NOT NULL constraint failed: tasks.title` | `title` can't be empty                         | Give it a title: `'Water the plants'`                |
| **V2** | `UNIQUE constraint failed: users.email`   | That email is already taken                    | Use a different email, such as `'linus@example.com'` |
| **V3** | `CHECK constraint failed: valid_priority` | Priority must be 1 to 3                        | Use `3` (or 1 or 2)                                  |
| **V4** | `CHECK constraint failed: valid_status`   | Status must be `todo`, `in_progress` or `done` | Use `'in_progress'`                                  |
| **V5** | `FOREIGN KEY constraint failed`           | There's no project 99                          | Use a real project: `3`                              |
| **V6** | `FOREIGN KEY constraint failed`           | User 1 still owns projects                     | Delete their projects first (see below)              |
| **V7** | `UNIQUE constraint failed: tasks.id`      | A task with id 1 already exists                | Leave out `id` and let SQLite choose one             |

(The wording of `CHECK` errors can vary slightly between SQLite versions, but
the constraint's name, such as `valid_priority`, is the part to look for. That's
why we named them.)

Notice how readable these errors are when you've named your constraints and
columns. Each tells you the table, the column or rule, and what kind of problem
it is. Get used to reading the last part of the message. It's usually enough to
find the bug.

V6 deserves a closer look. To remove a user, you first have to deal with their
projects. This works, and the cascade then removes their tasks:

```sql
BEGIN;
DELETE FROM projects WHERE user_id = 1;
DELETE FROM users WHERE id = 1;
SELECT COUNT(*) AS users_left FROM users;
SELECT COUNT(*) AS tasks_left FROM tasks;
ROLLBACK;
```

It reports `1` user left, and `0` tasks left, because every one of the six
tasks belonged to one of Ada's two projects.

Write a corrected version of each of V1 to V7 in your script below its
broken partner, so someone reading the script can see both. (Put the fixes
inside `BEGIN` ... `ROLLBACK` so the script stays repeatable.)

## Two surprises

Not every problem produces an error. Two things in SQLite catch people out.

**Surprise 1: a missing optional value passes a CHECK.** Run this:

```sql
BEGIN;
INSERT INTO projects (name, user_id) VALUES ('No description', 1);
SELECT id, name, description FROM projects WHERE name = 'No description';
ROLLBACK;
```

It succeeds, even though `description_length` says
`length(description) <= 500`. Why? The description is `NULL`, and
`length(NULL)` is `NULL`, and `NULL <= 500` isn't false, it's *unknown*. A
`CHECK` only rejects a row when the condition is **false**, so an unknown
result lets it through. That's the `NULL` rule from Lesson 5.2 again. Here it
works in our favour, since we want the description optional. But remember it
when you're writing a `CHECK` on a column that can be empty.

**Surprise 2: foreign keys can be switched off.** Run this:

```sql
PRAGMA foreign_keys = OFF;
BEGIN;
INSERT INTO tasks (title, project_id) VALUES ('Orphan', 99);
SELECT title, project_id FROM tasks WHERE project_id = 99;
ROLLBACK;
PRAGMA foreign_keys = ON;
```

The insert **succeeds**, and you get a task that belongs to a project that
doesn't exist. Nothing is wrong with the table, since the rule is still there.
SQLite just wasn't enforcing it. That's what a new connection does by default,
and it's exactly why `PRAGMA foreign_keys = ON;` is the first line of your
script. In Module 6, SQLAlchemy will turn it on for you, but now you know why.

Add both surprises to your script as **Part 4**, with a comment under each
saying what you learned.

## Run it from scratch

Check the whole script works from a clean start, like last time:

**macOS (Terminal):**

```bash
rm practice.db
sqlite3 practice.db ".read sql/02-update-delete-constraints.sql"
```

**Windows (PowerShell):**

```powershell
Remove-Item practice.db
sqlite3 practice.db ".read sql/02-update-delete-constraints.sql"
```

You should see the output of each part, and exactly the errors you predicted
for V1 to V7, and no others. (Errors you *deliberately* cause are fine.
Anything else is a real bug in your script.)

## Try it

1. Build the constrained tables and run Parts 1 to 4.
2. For each of V1 to V7, was your prediction right? If not, what did you
   misjudge?
3. Add one more constraint of your own and break it. For example, make
   `description` on projects `NOT NULL`, or limit `notes` to 1000 characters.
   Predict the error first.
4. Add a rule that a task's `due_date` can't be an empty string `''`. (Hint:
   `CHECK (due_date IS NULL OR due_date <> '')`.) Can you see why the
   `IS NULL OR` part is there?
5. Commit your work:

   ```
   git add sql
   git commit -m "Add SQL script: updates, deletes and constraints"
   ```

## If something goes wrong

| What you see                                                                 | What it probably means                                                  | What to do                                                                                                                       |
|------------------------------------------------------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Every statement succeeds, even the bad ones                                  | Foreign keys are off, or your constraints weren't in the `CREATE TABLE` | Check `PRAGMA foreign_keys = ON;` is near the top, and the tables were rebuilt with the new definitions (`.schema`)              |
| `Error: in prepare, near "CONSTRAINT"` or a syntax error in a `CREATE TABLE` | A missing comma, bracket or keyword                                     | Constraints at the bottom of a table are separated from the columns by commas. Check each line ends with a comma except the last |
| `Parse error: near "ON": syntax error`                                       | `ON DELETE CASCADE` is in the wrong place                               | It goes right after the `REFERENCES projects (id)` on the same column                                                            |
| `Error: table users already exists`                                          | `DROP TABLE IF EXISTS` lines are missing                                | Add the three `DROP` lines at the top, tasks first                                                                               |
| `FOREIGN KEY constraint failed` when **dropping** or rebuilding              | You dropped in the wrong order                                          | Drop `tasks`, then `projects`, then `users`                                                                                      |
| `FOREIGN KEY constraint failed` on an insert you expect to work              | The row it points to doesn't exist yet                                  | Insert users before projects, and projects before tasks                                                                          |
| `cannot start a transaction within a transaction`                            | An earlier `BEGIN` has no `COMMIT` or `ROLLBACK`                        | Run `ROLLBACK;` and re-run the script. Make sure each `BEGIN` has a matching end                                                 |
| `cannot rollback - no transaction is active`                                 | There was no `BEGIN`, or the transaction already ended                  | Check the `BEGIN` is in the script before the change                                                                             |
| You wrapped a statement in `BEGIN` but the change stuck                      | You typed `COMMIT` instead of `ROLLBACK`, or forgot both                | Rebuild from the script, since it's rerunnable. That's why we use scripts                                                        |
| `NOT NULL constraint failed` on an insert that looks fine                    | A column that has no `DEFAULT` was left out                             | Supply every `NOT NULL` column that has no default                                                                               |
| `UPDATE` changed every row                                                   | The `WHERE` was missing or wrong                                        | Rebuild from the script. Next time, use a `BEGIN` and check `changes()` first                                                    |
| `PRAGMA foreign_keys = OFF` seems to do nothing inside a transaction         | Changing this setting is ignored in a transaction                       | Run the `PRAGMA` before `BEGIN`, as in the example                                                                               |

## Check yourself

- What happens to every row if you forget the `WHERE` in an `UPDATE` or
  `DELETE`? What's your three-step habit for avoiding it?
- What do `BEGIN`, `COMMIT` and `ROLLBACK` do?
- Name three kinds of constraint, and say what each enforces.
- Why keep constraints in the database when the Flask forms already validate?
- What does `ON DELETE CASCADE` do, and where did we choose not to use it? Why?
- What does `PRAGMA foreign_keys = ON;` do, and when must you run it?
- Why does an optional `NULL` value pass a `CHECK` constraint?
- Why did we give our `CHECK` constraints names?

## What's next

Your database now protects itself, but you've only ever looked at one table at
a time. The point of a relational database is that you can ask questions that
span several. In Lesson 5.4 you'll learn **joins**, to combine tasks with their
projects (and their users), and **aggregation**, to count and summarize them.

| [← Previous: Lesson 02](02-sql-basics-on-sqlite.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-joins-and-aggregation.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|
