| [← Previous: Lesson 04](04-joins-and-aggregation.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:-----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 05: SQL Fundamentals
## Lesson 05: Many-to-many and indexes

## What you'll learn

So far every relationship has been **one-to-many**: one user has many projects,
one project has many tasks. Each task points at exactly one project, so a single
`project_id` column on the task is enough.

Tags are different. A task can have several tags (*Learn Jinja* might be both
`learning` and `urgent`), and a tag can be on several tasks. You can't fit that
into one column on either side. The answer is a third table that sits in the
middle, and you'll build it in this lesson.

Then we'll look at something that has nothing to do with the *shape* of your data
and everything to do with how fast you can get at it: **indexes**.

By the end of this lesson you'll be able to:

- Explain why a many-to-many relationship needs a **join table**
- Create `tags` and `task_tags` tables with the right keys and constraints
- Query across both joins: the tags on a task, and the tasks with a tag
- Find tasks that have **no** tags
- Count and list tags per task and tasks per tag
- Explain what an index is, what it costs, and when to add one
- Use `EXPLAIN QUERY PLAN` to see whether SQLite is scanning or searching

There's nothing new to install. Make sure you're on your `module-05` branch.

## Why a tags column won't work

Before building the right thing, it's worth seeing why the obvious things fail.

**Idea 1: a `tags` column on tasks, holding `'urgent,learning'`.** Now every
question about tags needs string-chopping. "Which tasks are tagged `urgent`?"
becomes a text search that also matches `not-urgent`. Renaming a tag means
editing every task that has it. The database can't check that a tag even exists.

**Idea 2: a `task_id` column on tags.** Then each tag row belongs to one task, so
`urgent` on three tasks would be three separate `urgent` rows. Same problem again.

The fix is the one you met in Lesson 5.1: keep **tags** in their own table, one
row per tag, and put the *connections* in a table of their own, with one row per
"this task has this tag".

```mermaid
erDiagram
    users ||--o{ projects : owns
    users ||--o{ tags : owns
    projects ||--o{ tasks : contains
    tasks ||--o{ task_tags : "has"
    tags ||--o{ task_tags : "is on"
```

The new table, `task_tags`, is called a **join table** (or link table, or
association table). It has two foreign keys and nothing else. Add this to your
`docs/er-diagram.md` if you like: it's a good habit to keep the diagram in step
with the database.

## Set up

First, two small tidy-ups so this lesson's script starts from the right place.

**1. Move the Garden data into the build script.** Open `sql/03-joins.sql` and
cut the whole block that starts with the `-- A little more data` comment. That's
the `INSERT INTO projects` for Garden and the `INSERT INTO tasks` for its three
tasks. Paste it at the very bottom of `sql/00-build.sql`. Your joins script
still works, because it reads the build script, and now every later script gets
the same nine tasks without repeating them.

**2. Make the build script drop the new tables.** Near the top of
`sql/00-build.sql`, in the `DROP TABLE IF EXISTS` section, add these two lines
*before* the existing ones:

```sql
DROP TABLE IF EXISTS task_tags;
DROP TABLE IF EXISTS tags;
```

Order matters here. A table can only be dropped once nothing depends on it, so
`task_tags` (which points at the others) goes first, then `tags`, and then the
`tasks`, `projects` and `users` lines you already have.

Now create this lesson's script, `sql/04-tags.sql`, and start it like this:

```sql
-- TaskTrail practice database, part 4: tags (many-to-many) and indexes.

.read sql/00-build.sql
```

Run the whole thing from your `tasktrail` folder with:

```
sqlite3 practice.db ".read sql/04-tags.sql"
```

You'll keep adding to this file as you go through the lesson.

## Creating the tables

Add this under the `.read` line:

```sql
CREATE TABLE tags (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    user_id INTEGER NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT name_length CHECK (length(name) BETWEEN 1 AND 30),
    UNIQUE (user_id, name)
);

CREATE TABLE task_tags (
    task_id INTEGER NOT NULL REFERENCES tasks (id) ON DELETE CASCADE,
    tag_id  INTEGER NOT NULL REFERENCES tags (id)  ON DELETE CASCADE,
    PRIMARY KEY (task_id, tag_id)
);
```

There are a few new ideas packed into those few lines.

**Tags belong to a user.** `tags.user_id` means each person has their own set of
tags. ada's `urgent` and grace's `urgent` are two different rows, which is what
keeps one user's data away from another's. The line `UNIQUE (user_id, name)`
says "no two tags with the same name *for the same user*". It's a unique rule
over a **pair** of columns, not each column on its own.

**The join table has a composite primary key.** `PRIMARY KEY (task_id, tag_id)`
makes the *pair* the identity of a row. That single line does two jobs. A task
can't get the same tag twice (the pair would repeat), and you don't need a
separate `id` column that nothing would ever use.

**Both foreign keys cascade.** Delete a task and its tag links go with it. Delete
a tag and every link to it goes too. In both cases the task or tag you *didn't*
delete is left alone. Only the links disappear. You'll see this in a moment.

## Adding the sample data

Add this below the tables:

```sql
INSERT INTO tags (name, user_id) VALUES
    ('urgent',   1),   -- id 1, ada
    ('home',     1),   -- id 2, ada
    ('learning', 1),   -- id 3, ada
    ('someday',  1),   -- id 4, ada (not used on anything yet)
    ('garden',   2),   -- id 5, grace
    ('urgent',   2);   -- id 6, grace

INSERT INTO task_tags (task_id, tag_id) VALUES
    (1, 3),           -- Finish Module 2    -> learning
    (2, 3), (2, 1),   -- Learn Jinja        -> learning, urgent
    (3, 3),           -- Try Bootstrap      -> learning
    (4, 2), (4, 1),   -- Buy gifts          -> home, urgent
    (5, 2),           -- Book travel        -> home
    (7, 5), (7, 6),   -- Order seeds        -> garden, urgent
    (8, 5),           -- Build planter      -> garden
    (9, 5);           -- Buy gloves         -> garden
```

Task 6, *Write thank-you notes*, has no tags, on purpose. Tag 4, `someday`, is on
no tasks, also on purpose. Both will come in handy.

Notice the two `urgent` tags. They have the same name, but they're different
rows (ids 1 and 6) for different users. The `UNIQUE (user_id, name)` rule allows
that.

Run the script, then check:

```sql
SELECT COUNT(*) FROM task_tags;   -- 11
SELECT COUNT(*) FROM tags;        -- 6
```

## Querying across a join table

You already know how to chain joins from Lesson 5.4. A many-to-many query is the
same idea: you pass *through* the join table to get from one side to the other.

**The tags on one task:**

```sql
SELECT g.name
FROM task_tags AS tt
JOIN tags  AS g ON tt.tag_id  = g.id
JOIN tasks AS t ON tt.task_id = t.id
WHERE t.title = 'Learn Jinja'
ORDER BY g.name;
```

You get `learning` and `urgent`. Read it as a path: start at the links, hop to the
tag to get its name, and hop to the task to filter on its title. (The tags table
is aliased `g` because `t` is already taken by tasks.)

**The tasks with a tag:**

```sql
SELECT t.title
FROM tasks AS t
JOIN task_tags AS tt ON tt.task_id = t.id
JOIN tags      AS g  ON g.id = tt.tag_id
WHERE g.name = 'urgent'
ORDER BY t.title;
```

This returns three tasks: *Buy gifts*, *Learn Jinja* and *Order seeds*. But hold
on. *Order seeds* is grace's task, and it matched because **grace's** `urgent`
tag has the same name. If this were ada looking at her own page, that would be
a data leak. The query needs to be scoped to the user:

```sql
SELECT t.title
FROM tasks AS t
JOIN task_tags AS tt ON tt.task_id = t.id
JOIN tags      AS g  ON g.id = tt.tag_id
JOIN users     AS u  ON u.id = g.user_id
WHERE g.name = 'urgent'
  AND u.username = 'ada'
ORDER BY t.title;
```

Now you get just *Buy gifts* and *Learn Jinja*. Keep this lesson in mind in
Module 7, when your app does this for real: **every query that touches a user's
data must be filtered by that user.**

**Tasks with no tags.** This is the `LEFT JOIN ... IS NULL` pattern from Lesson 5.4
again:

```sql
SELECT t.title
FROM tasks AS t
LEFT JOIN task_tags AS tt ON tt.task_id = t.id
WHERE tt.tag_id IS NULL;
```

You get *Write thank-you notes*. Tasks that have a tag match at least one link
row; this one matches none, so its link columns come back `NULL`.

**Tasks per tag, including tags nobody uses:**

```sql
SELECT u.username, g.name, COUNT(tt.task_id) AS n
FROM tags AS g
JOIN users AS u ON u.id = g.user_id
LEFT JOIN task_tags AS tt ON tt.tag_id = g.id
GROUP BY g.id, u.username, g.name
ORDER BY n DESC, u.username, g.name;
```

You should see:

| username | name     | n |
|----------|----------|---|
| ada      | learning | 3 |
| grace    | garden   | 3 |
| ada      | home     | 2 |
| ada      | urgent   | 2 |
| grace    | urgent   | 1 |
| ada      | someday  | 0 |

`someday` shows up with a count of `0` because of the `LEFT JOIN` and counting a
column from the right-hand table. This is the same trick you used for the empty
project last lesson.

**Every task with its tags in one line.** SQLite has an aggregate for this,
`group_concat`:

```sql
SELECT t.title, group_concat(g.name, ', ') AS tags
FROM tasks AS t
LEFT JOIN task_tags AS tt ON tt.task_id = t.id
LEFT JOIN tags      AS g  ON g.id = tt.tag_id
GROUP BY t.id, t.title
ORDER BY t.id;
```

It gives nine rows, each with a comma-separated list such as `urgent, learning`,
and `NULL` for the untagged task. Two notes: the order *inside* each list isn't
guaranteed, so don't rely on it, and PostgreSQL (Module 10) calls this function
`string_agg`. That's exactly what a task list page wants, though: one row per
task, with its tags beside it.

## Breaking it on purpose

Constraints are only convincing once you've watched them say no. Try each of these
at the `sqlite3` prompt. Remember `PRAGMA foreign_keys = ON;` is in the build
script, so foreign keys are being enforced.

```sql
INSERT INTO task_tags (task_id, tag_id) VALUES (2, 3);
```
`UNIQUE constraint failed: task_tags.task_id, task_tags.tag_id`. Learn Jinja
already has `learning`, and the pair can't repeat.

```sql
INSERT INTO task_tags (task_id, tag_id) VALUES (2, 99);
INSERT INTO task_tags (task_id, tag_id) VALUES (99, 1);
```
Both give `FOREIGN KEY constraint failed`. There's no tag 99 and no task 99.

```sql
INSERT INTO tags (name, user_id) VALUES ('urgent', 1);
```
`UNIQUE constraint failed: tags.user_id, tags.name`. ada already has `urgent`.

```sql
INSERT INTO tags (name, user_id) VALUES ('urgent', 3);
```
`FOREIGN KEY constraint failed`, because there's no user 3.

**Now watch the cascades.** Wrap these in a transaction so you can undo them
(remember `BEGIN` and `ROLLBACK` from Lesson 5.3):

```sql
BEGIN;
DELETE FROM tasks WHERE id = 2;
SELECT COUNT(*) FROM task_tags;   -- 9, down from 11
ROLLBACK;

BEGIN;
DELETE FROM tags WHERE id = 3;
SELECT COUNT(*) FROM task_tags;   -- 8, down from 11
ROLLBACK;

SELECT COUNT(*) FROM task_tags;   -- 11 again
```

Deleting *Learn Jinja* removed its two links. Deleting the `learning` tag removed
three. After each `ROLLBACK` everything is back, and the *other* side of each link
never went anywhere. Deleting a tag doesn't delete the tasks that carried it.

One gap to know about: nothing in these tables stops you linking **ada's task to
grace's tag**. Try `INSERT INTO task_tags (task_id, tag_id) VALUES (1, 5);` and it
succeeds. The database only knows that both rows exist. Making sure a task only
gets its owner's tags is a job for your application code, and you'll do it in
Module 7.

## Indexes

Everything above was fast, because there are nine tasks. Real tables have
thousands or millions of rows, and that's where a question comes up that you
haven't needed to ask yet: how does the database *find* the rows you want?

### The book-index analogy

Suppose you want every mention of "Flask" in a 500-page book. You can read every
page from the front. Or you can turn to the **index** at the back, find "Flask",
and jump straight to pages 12, 87 and 203.

A database does the same thing. Without help, `WHERE project_id = 2` means
looking at **every row** in `tasks` and checking it. That's called a **scan**,
and it takes longer the bigger the table gets. An **index** is a separate,
sorted structure the database keeps up to date, so it can jump straight to the
matching rows. That's called a **search**.

### Seeing it with EXPLAIN QUERY PLAN

SQLite will tell you which one it's going to do. Add this to your script:

```sql
EXPLAIN QUERY PLAN
SELECT * FROM tasks WHERE project_id = 2;
```

The output includes a line like:

```
SCAN tasks
```

It means "I'll read the whole table". Now create an index and ask again:

```sql
CREATE INDEX idx_tasks_project_id ON tasks (project_id);

EXPLAIN QUERY PLAN
SELECT * FROM tasks WHERE project_id = 2;
```

This time you should see something like:

```
SEARCH tasks USING INDEX idx_tasks_project_id (project_id=?)
```

`SCAN` has become `SEARCH ... USING INDEX`. (The exact wording and the extra
columns vary a little between SQLite versions, but `SCAN` and `SEARCH` are the
words to look for.) Your query and your results haven't changed at all. Only
the way the database finds the rows has.

### What you get for free, and what you don't

You've already got some indexes without asking. SQLite builds one automatically
for every **primary key** and every **`UNIQUE`** constraint, because it needs one
to check those rules quickly. That's why looking up a task by `id` is always fast.

What you **don't** get automatically is an index on a **foreign key** column. In
SQLite, and in most databases, `tasks.project_id` has no index unless you create
one. And "all the tasks in this project" is *the* most common question in the
whole app, so it's a good one to index.

The composite key on `task_tags` is a subtler case. Its automatic index is sorted
by `task_id` first, then `tag_id`. So "tags for this task" is quick, but "tasks
for this tag" can't use it. See for yourself:

```sql
EXPLAIN QUERY PLAN SELECT * FROM task_tags WHERE task_id = 3;
EXPLAIN QUERY PLAN SELECT * FROM task_tags WHERE tag_id = 3;
```

The first says `SEARCH ... USING COVERING INDEX sqlite_autoindex_task_tags_1`.
The second says `SCAN task_tags`. The fix is to add a second index for the other
direction:

```sql
CREATE INDEX idx_task_tags_tag_id ON task_tags (tag_id);
```

Run the second `EXPLAIN` again and it becomes a `SEARCH`.

### Indexes aren't free

If indexes make reads faster, why not index everything? Because each index:

- takes up **space**, as it's a whole extra sorted copy of that column
- slows **writes** down, since every `INSERT`, `UPDATE` and `DELETE` has to
  update the index too
- does nothing for columns you never search or join on

So the rule of thumb is: **index the columns you filter or join on often**,
especially foreign keys, and don't index the rest. In TaskTrail, that means
`tasks.project_id`, `projects.user_id`, `tags.user_id` and `task_tags.tag_id`.
(`tags` already has an automatic index on `(user_id, name)` from its `UNIQUE`
rule, so that last-but-one is covered. Take a moment to see why.)

You don't need to hunt down every index by hand. In Module 6, SQLAlchemy lets you
declare `index=True` on a column and creates the index for you.

## Optional: feel the difference

With nine rows you can't *feel* an index. If you want to, here's a way to see one
make a real difference. This part is optional. Skip to "Try it" if you're short of
time.

Create `sql/05-index-demo.sql`:

```sql
-- Optional: see an index make a real difference.
-- Uses a separate, throwaway database so practice.db stays small.

.open big.db
.timer on

DROP TABLE IF EXISTS big_tasks;
CREATE TABLE big_tasks (
    id         INTEGER PRIMARY KEY,
    title      TEXT NOT NULL,
    project_id INTEGER NOT NULL
);

-- Make 500,000 rows. The recursive query counts from 1 to 500000.
WITH RECURSIVE n(i) AS (
    SELECT 1
    UNION ALL
    SELECT i + 1 FROM n WHERE i < 500000
)
INSERT INTO big_tasks (title, project_id)
SELECT 'Bulk task ' || i, 1 + (i % 1000)
FROM n;

-- Without an index: the database reads every row.
SELECT COUNT(*) FROM big_tasks WHERE project_id = 500;

CREATE INDEX idx_big_project ON big_tasks (project_id);

-- With an index: the database jumps straight there.
SELECT COUNT(*) FROM big_tasks WHERE project_id = 500;
```

Run it:

```
sqlite3 ":memory:" ".read sql/05-index-demo.sql"
```

(The `.open big.db` line switches to a file called `big.db`, so the `:memory:`
placeholder is just there so the shell has something to start with.)

`.timer on` prints how long each statement took. Both queries return `500`.
Compare the two "Run Time" lines. The first, without the index, should be many
times slower than the second. The exact numbers depend on your computer, but it's
typically somewhere between 100 and 1,000 times faster. And this is only half a
million rows.

Add `big.db` to `.gitignore` when you're done (it's a big file you never want to
commit), then delete it: `rm big.db` on macOS, `del big.db` in PowerShell.

## Exercises

Write these in `sql/04-tags.sql` under the lesson's setup. Try each one before
you look at the answers.

1. List every tag that belongs to ada, alphabetically.
2. List the titles of all tasks tagged `home`, with each task's project name.
3. List the titles of the tasks that have **both** the `urgent` and `learning`
   tags for ada. (Hint: join `task_tags` twice, or use `GROUP BY` with `HAVING
   COUNT(*) = 2`.)
4. How many tags does each *task* have? Include the task with none, showing `0`.
5. Which of ada's tags are not used on any task?
6. Add the `home` tag (id 2) to *Try Bootstrap* (task 3), then confirm it with a
   query.

### Answers

**1.**
```sql
SELECT g.name
FROM tags AS g
JOIN users AS u ON u.id = g.user_id
WHERE u.username = 'ada'
ORDER BY g.name;
```
`home`, `learning`, `someday`, `urgent`.

**2.**
```sql
SELECT t.title, p.name AS project
FROM tasks AS t
JOIN projects  AS p  ON t.project_id = p.id
JOIN task_tags AS tt ON tt.task_id = t.id
JOIN tags      AS g  ON g.id = tt.tag_id
WHERE g.name = 'home'
ORDER BY t.title;
```
*Book travel* and *Buy gifts*, both in "Plan the holidays".

**3.**
```sql
SELECT t.title
FROM tasks AS t
JOIN task_tags AS tt ON tt.task_id = t.id
JOIN tags      AS g  ON g.id = tt.tag_id
WHERE g.user_id = 1
  AND g.name IN ('urgent', 'learning')
GROUP BY t.id, t.title
HAVING COUNT(*) = 2;
```
Just *Learn Jinja*. The `WHERE` keeps only the two tags you care about, and the
`HAVING` keeps only tasks where both were found.

**4.**
```sql
SELECT t.title, COUNT(tt.tag_id) AS tag_count
FROM tasks AS t
LEFT JOIN task_tags AS tt ON tt.task_id = t.id
GROUP BY t.id, t.title
ORDER BY t.id;
```
Nine rows. *Learn Jinja*, *Buy gifts* and *Order seeds* have `2`, *Write
thank-you notes* has `0`, and the other five have `1`.

**5.**
```sql
SELECT g.name
FROM tags AS g
LEFT JOIN task_tags AS tt ON tt.tag_id = g.id
WHERE g.user_id = 1
  AND tt.task_id IS NULL;
```
Just `someday`.

**6.**
```sql
INSERT INTO task_tags (task_id, tag_id) VALUES (3, 2);

SELECT g.name
FROM task_tags AS tt
JOIN tags AS g ON g.id = tt.tag_id
WHERE tt.task_id = 3
ORDER BY g.name;
```
`home` and `learning`.

## Try it

1. Do the two set-up tidy-ups, and write `sql/04-tags.sql` with the tables, data
   and every query from this lesson.
2. Run it with `sqlite3 practice.db ".read sql/04-tags.sql"`. It should run with
   no errors, although the queries that you *want* to fail should only be run by
   hand, at the prompt.
3. Try every item in "Breaking it on purpose", and match each error message to
   the rule that caused it.
4. Add the two extra indexes and compare the `EXPLAIN QUERY PLAN` output before
   and after.
5. Do the exercises, and check them against the answers.
6. Optional: run the index demo, and note the two times.
7. Add `big.db` to `.gitignore` if you ran the demo, and commit your work:

   ```
   git add sql .gitignore
   git commit -m "Add tags join table, queries and indexes"
   ```

## If something goes wrong

| What you see                                                                             | What it probably means                                                        | What to do                                                                                                                                               |
|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Error: table tags already exists`                                                       | You ran the `CREATE TABLE` lines without `00-build.sql` dropping the old ones | Check the two `DROP TABLE IF EXISTS` lines are at the **top** of the drop section in `00-build.sql`, and the script starts with `.read sql/00-build.sql` |
| `Error: cannot drop table tasks` or a foreign key error while dropping                   | The drops are in the wrong order                                              | Drop `task_tags` first, then `tags`, then `tasks`, `projects`, `users`                                                                                   |
| `Error: no such table: tags`                                                             | You ran a query before the `CREATE TABLE` ran                                 | Check the script order. Tables first, then the data, then queries                                                                                        |
| Inserts into `task_tags` never complain about missing rows                               | Foreign keys aren't being enforced                                            | Check `PRAGMA foreign_keys = ON;` is in `00-build.sql`. It only lasts for one connection, so it has to be run each time you start `sqlite3`              |
| `Error: UNIQUE constraint failed: tags.user_id, tags.name` while loading the sample data | A tag name is duplicated for the same user                                    | Check the `INSERT INTO tags` rows. Only `urgent` repeats, and it must be for two different users (1 and 6)                                               |
| Garden's tasks are in the data twice, or the task count is `12`                          | The Garden block is still in `03-joins.sql` as well as `00-build.sql`         | Delete it from `03-joins.sql`, as the build script now includes it                                                                                       |
| The "tasks tagged `urgent`" query returns *Order seeds* for ada                          | The query isn't scoped to the user                                            | Join `users` and add `u.username = 'ada'` (or `g.user_id = 1`)                                                                                           |
| A tag with no tasks is missing from the per-tag count                                    | You used `JOIN` instead of `LEFT JOIN` for `task_tags`                        | Use `LEFT JOIN`, and count `tt.task_id`, not `*`                                                                                                         |
| `EXPLAIN QUERY PLAN` still says `SCAN` after you created an index                        | The index is on a different column, or the query doesn't filter on it         | Check the `ON tasks (project_id)` column matches your `WHERE`                                                                                            |
| The `EXPLAIN` output looks different from the lesson                                     | SQLite's wording changes between versions                                     | Look for `SCAN` (read everything) versus `SEARCH ... USING INDEX`                                                                                        |
| `Error: no such function: string_agg`                                                    | `string_agg` is PostgreSQL's name                                             | In SQLite, use `group_concat(column, ', ')`                                                                                                              |
| `Error: index idx_tasks_project_id already exists`                                       | You ran `CREATE INDEX` twice on the same database                             | Rebuild with `.read sql/00-build.sql`, or use `CREATE INDEX IF NOT EXISTS`                                                                               |
| The index demo is very slow, or runs out of room                                         | A very slow disk, or `big.db` is left over from an earlier run                | Reduce `500000` to `100000`, delete `big.db`, and run it again                                                                                           |

## Check yourself

- Why can't a many-to-many relationship be stored as a single column?
- What does a join table contain, and what makes up its primary key?
- Why is `UNIQUE (user_id, name)` better than `UNIQUE (name)` for tags?
- What happens to the rows in `task_tags` when you delete a task? What about the
  tag itself?
- What's one thing the database can't stop you doing with `task_tags`, and so
  who has to?
- What's the difference between a `SCAN` and a `SEARCH`?
- Which columns get an index automatically, and which ones don't?
- What does an index cost you?
- Why does `task_tags` need an extra index on `tag_id`, even though it already
  has a primary key?

## What's next

You now know how to design, build and query a relational database. In Lesson 5.6
you'll tidy up: read through your `docs/` and `sql/` files, open a pull request
for your work, review it yourself, and merge it. Then, in Module 6, you'll stop
writing SQL by hand and have **SQLAlchemy** write it for you from Python classes,
with these same tables underneath.

| [← Previous: Lesson 04](04-joins-and-aggregation.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:-----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
