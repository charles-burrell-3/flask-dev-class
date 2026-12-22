| [← Previous: Lesson 05](05-many-to-many-and-indexes.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 05: SQL Fundamentals
## Lesson 06: Review and wrap-up

## What you'll learn

You've designed a database and written a stack of SQL to build, change and query
it. This last lesson is about finishing properly. You'll make sure every script
runs cleanly from scratch, check that your design diagram matches your tables,
review your own pull request, and merge it.

This module doesn't get a `checkpoint` tag. There's no app code to snapshot, and
your scripts are the deliverable.

By the end of this lesson you'll be able to:

- Run the module's checks
- Rebuild your whole practice database from scratch with one command
- Check your ER diagram against the real tables
- Review your own pull request against a SQL checklist
- Merge it and tidy up

## Run the checks

Update the `check` target in your Makefile so it covers this module:

```make
check:
	uv run verify_env.py --stage 5
```

(As always, the command line under a Makefile target starts with a **tab**, not
spaces.) Then run:

```
make check
```

Stage 5 includes everything from earlier modules, plus a check that the `sqlite3`
command-line tool is available. If any line fails, follow the hint next to it.

## Rebuild everything from scratch

A good set of scripts can be run on a clean machine and give the same result every
time. Prove yours can. Delete the practice database, and rebuild it:

**macOS (Terminal):**

```bash
rm -f practice.db
sqlite3 practice.db ".read sql/04-tags.sql"
```

**Windows (PowerShell):**

```powershell
Remove-Item practice.db -ErrorAction SilentlyContinue
sqlite3 practice.db ".read sql/04-tags.sql"
```

You should see your results scroll past, and **no errors**. That one command runs
`00-build.sql` (the tables and sample data) and then everything in your tags
script.

Now run each of the other scripts the same way, one at a time:

```
sqlite3 practice.db ".read sql/01-create-and-query.sql"
sqlite3 practice.db ".read sql/02-update-delete-constraints.sql"
sqlite3 practice.db ".read sql/03-joins.sql"
```

Each one should finish without an error, even though you've just run another
one on the same database. That's the job of the `DROP TABLE IF EXISTS` lines at
the top of the build script. Scripts that you can run again and again are called
**repeatable**, and it's a habit worth keeping.

> **A note on `02`.** If you didn't replace Part 1 of
> `02-update-delete-constraints.sql` with `.read sql/00-build.sql`, do it now. Two
> copies of the build code will drift apart, and `00-build.sql` is the one that
> knows about the tags tables.

If a script fails, read the first error message. It names the line or the
statement. Fix it, delete `practice.db`, and try again.

## Check your diagram against the real tables

Your ER diagram in `docs/er-diagram.md` was drawn in Lesson 5.1, before you had
tables. Now that they exist, check that the two agree. SQLite can show you what
you really built:

```
sqlite3 practice.db ".tables"
sqlite3 practice.db ".schema tags"
```

`.tables` lists the tables. You should see `projects`, `tags`, `task_tags`,
`tasks` and `users`. `.schema` prints the `CREATE TABLE` statement for any table.

Now compare, table by table:

- Does the diagram have all five tables?
- Does every relationship line match a real foreign key?
- Is the `task_tags` join table in the diagram, with its two links?
- Do the column names and types match what's in `00-build.sql`?
- Is each `||--o{` the right way round? "One user owns many projects" is
  `users ||--o{ projects`.

If anything's out of step, **fix the diagram**. (Later in the course the code will
be the source of truth, but for now the scripts are.) A diagram that disagrees with
the database is worse than no diagram, because someone will believe it.

## A checklist for SQL

Here are the rules from this module in one place. Keep it, and apply it whenever
you design a table or write a query:

- Every table has a **primary key**.
- Every one-to-many relationship is a **foreign key** on the "many" side. Every
  many-to-many relationship gets a **join table**.
- Put rules in the **database**, not only in your app: `NOT NULL`, `UNIQUE`,
  `CHECK`, `DEFAULT`, `FOREIGN KEY`. The app can have bugs, and the constraints
  are the last line of defence.
- **Turn on foreign keys** (`PRAGMA foreign_keys = ON;`) on every SQLite connection.
- Run `UPDATE` and `DELETE` with a **`WHERE`** every time. Check it with a
  `SELECT` first.
- Group related changes in a **transaction**, so they succeed or fail together.
- Use `LEFT JOIN` when rows without a match must still appear. Count a column from
  the right-hand table.
- Use `WHERE` for conditions on rows and `HAVING` for conditions on groups.
- Every query that touches a user's data is **filtered by that user**, going
  through `projects.user_id` or `tags.user_id`.
- **Index** the columns you filter and join on often, such as foreign keys, and
  don't index everything.
- **Don't repeat yourself.** Scripts share `00-build.sql`, rather than copies.

## Update your README

Add a short section about this module's work. The README is for someone who's
just found your project, so tell them what's in `sql/` and how to use it. For
example:

```
## Database design

TaskTrail's data model is described in `docs/er-diagram.md`.

The `sql/` folder has practice scripts that build a small TaskTrail database in
SQLite. To build it and run the tag queries:

    sqlite3 practice.db ".read sql/04-tags.sql"
```

Also check your `.gitignore` has `*.db`, `*.sqlite3` and `practice.db`, and `big.db`
if you ran the optional index demo. A database file is data, not source code, and
you don't want it in your repository.

## Commit, push and open the pull request

Check what's changed. The only things in the list should be your Makefile, README,
`.gitignore`, `docs/` and `sql/`:

```
git status
```

If a `.db` file appears in the list, **stop**. It means `.gitignore` isn't
catching it, so fix `.gitignore` first. Then commit and push your branch:

```
git add .
git commit -m "Tidy up and update README for Module 5"
git push -u origin module-05
```

(If `git status` already shows nothing to commit, skip the `add` and `commit`
lines.) Then open the pull request:

```
gh pr create --fill
gh pr view --web
```

## Review your own pull request

Open the **Files changed** tab, and read every line as though a colleague had sent
it to you. For a quick overview of its size first:

```
git diff --stat main...HEAD
```

Then check, file by file:

- **`docs/er-diagram.md`:** Does it match the tables you built? Is it readable on
  GitHub? (GitHub draws Mermaid diagrams, so you can look at the rendered diagram
  by viewing the file on the **Files changed** tab and choosing **Display the rich
  diff**.)
- **`sql/00-build.sql`:** Do the drops go in the right order, children before
  parents? Is `PRAGMA foreign_keys = ON;` there? Does every table have a primary key?
- **The other scripts:** Does each one start with a comment that says what it's
  for, and run from a clean database? Are there any `DELETE` or `UPDATE`
  statements with no `WHERE` that you didn't mean to leave in?
- **No database files:** Is there a `.db` or `.sqlite3` file in the diff? There
  shouldn't be.
- **No leftovers:** Are there half-finished experiments or commented-out queries
  you don't need?
- **Commit messages:** Would they make sense to a stranger in six months?
- **Secrets:** Your repository is public, so look carefully. The sample data
  here is invented, including the placeholder `password_hash` values, so there's
  nothing sensitive. But make that a habit with every pull request.

If you find a problem, fix it on your branch, commit, and push. The pull request
updates by itself. When you're satisfied, click **Merge pull request**, and
confirm.

## Tidy up

Bring the merged work back to your computer:

```
git switch main
git pull
git branch -d module-05
```

(GitHub will have deleted the remote branch, if you turned that option on in
Module 1.) Run `make check` once more on `main`. It should still pass at stage 5.

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 5 work:

1. Open your ER diagram in `docs/` (or preview it in Mermaid Live) and walk
   through the tables, primary keys, foreign keys, and the many-to-many join
   table.
2. Delete your practice SQLite file and rebuild the database from scratch by
   running your `sql/` scripts in `sqlite3`.
3. Run a `JOIN` query and a `GROUP BY` aggregation query live in `sqlite3`,
   then run one statement that intentionally violates a constraint (`NOT NULL`,
   `CHECK`, or `FOREIGN KEY`) to show the database rejecting invalid data.
4. Explain in your own words why tasks and tags require a join table instead of
   storing tags in a single column.

## Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-5-review.txt` and write your own answers under each
question:

```text
# Module 5 Review

Lesson 01: Relational concepts
- Can you name three things a database gives you that our Python lists didn't?
  Answer:

- What are the three rules of a primary key?
  Answer:

- What is a foreign key, and why is it better to store a project's `id` on a task than the project's name?
  Answer:

- In a one-to-many relationship, which table gets the foreign key?
  Answer:

- Why can't a many-to-many relationship be done with a single foreign key? What do we use instead?
  Answer:

- How are dates and true/false values stored in SQLite?
  Answer:

- What's the difference between `NULL`, `0` and an empty text?
  Answer:


Lesson 02: SQL basics on SQLite
- What character ends a SQL statement, and what does the `...>` prompt mean?
  Answer:

- What's the difference between a SQL statement and a dot command?
  Answer:

- Why do we use `DROP TABLE IF EXISTS` at the top of a script?
  Answer:

- What does `INTEGER PRIMARY KEY` do when you insert a row without an `id`?
  Answer:

- Why does `WHERE due_date = NULL` return nothing? What should you write?
  Answer:

- Where do `NULL`s appear when you `ORDER BY` a column in SQLite?
  Answer:

- How do you put an apostrophe inside a piece of SQL text?
  Answer:

- Why is it risky to build SQL by pasting in text a user typed?
  Answer:


Lesson 03: Updates, deletes and constraints
- What happens to every row if you forget the `WHERE` in an `UPDATE` or `DELETE`? What's your three-step habit for avoiding it?
  Answer:

- What do `BEGIN`, `COMMIT` and `ROLLBACK` do?
  Answer:

- Name three kinds of constraint, and say what each enforces.
  Answer:

- Why keep constraints in the database when the Flask forms already validate?
  Answer:

- What does `ON DELETE CASCADE` do, and where did we choose not to use it? Why?
  Answer:

- What does `PRAGMA foreign_keys = ON;` do, and when must you run it?
  Answer:

- Why does an optional `NULL` value pass a `CHECK` constraint?
  Answer:

- Why did we give our `CHECK` constraints names?
  Answer:


Lesson 04: Joins and aggregation
- What does the `ON` clause of a join say, and which columns usually go in it?
  Answer:

- What's the difference between `INNER JOIN` and `LEFT JOIN`? What happens to a project with no tasks in each?
  Answer:

- How do you find rows that have **no** related rows?
  Answer:

- Why does `COUNT(*)` give `1` for an empty project after a `LEFT JOIN`, and how do you fix it?
  Answer:

- What's the difference between `WHERE` and `HAVING`?
  Answer:

- Why can't a task's owner be found without a join?
  Answer:

- Why does this matter for keeping one user's data away from another's?
  Answer:

- What order do the parts of a `SELECT` go in?
  Answer:


Lesson 05: Many-to-many and indexes
- Why can't a many-to-many relationship be stored as a single column?
  Answer:

- What does a join table contain, and what makes up its primary key?
  Answer:

- Why is `UNIQUE (user_id, name)` better than `UNIQUE (name)` for tags?
  Answer:

- What happens to the rows in `task_tags` when you delete a task? What about the tag itself?
  Answer:

- What's one thing the database can't stop you doing with `task_tags`, and so who has to?
  Answer:

- What's the difference between a `SCAN` and a `SEARCH`?
  Answer:

- Which columns get an index automatically, and which ones don't?
  Answer:

- What does an index cost you?
  Answer:

- Why does `task_tags` need an extra index on `tag_id`, even though it already has a primary key?
  Answer:
```

When you've answered every question, commit and push `docs/module-5-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-5-review.txt
git commit -m "Add Module 5 written review answers"
git push
```

Once it is on `main`, open `docs/module-5-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-5-review.txt`)
and send that link to your instructor.

## Check yourself and finish

You've finished Module 5 when you can tick off every line:

- [ ] `make check` passes at stage 5
- [ ] `rm practice.db` followed by `sqlite3 practice.db ".read sql/04-tags.sql"`
      builds the whole database with no errors
- [ ] Each script in `sql/` runs cleanly, in any order
- [ ] `docs/er-diagram.md` matches your tables, including `task_tags`
- [ ] No `.db` files are in your repository
- [ ] Your README describes `docs/` and `sql/`
- [ ] You reviewed and merged your pull request, and you're back on a clean `main`

### If something goes wrong

| What you see                                                         | What it probably means                                                   | What to do                                                                                               |
|----------------------------------------------------------------------|--------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| `[FAIL] Tool: sqlite3`                                               | The `sqlite3` command-line tool isn't installed, or isn't on your `PATH` | You installed it in Lesson 5.1. Re-run that install, and open a **new** terminal                         |
| `make check` still runs an earlier stage                             | The Makefile wasn't updated                                              | Change it to `--stage 5`, and check the line starts with a tab                                           |
| A script fails with `table ... already exists`                       | The script doesn't start from the build script                           | Make sure it starts with `.read sql/00-build.sql`, and that the drops are in it                          |
| A script fails with `FOREIGN KEY constraint failed` while rebuilding | The drops are in the wrong order, or an old database is in the way       | Drop `task_tags`, `tags`, `tasks`, `projects`, `users` in that order. Delete `practice.db` and try again |
| `Error: cannot open "sql/00-build.sql"`                              | You're in the wrong folder                                               | `cd` to your `tasktrail` folder first                                                                    |
| `git status` shows `practice.db`                                     | `.gitignore` doesn't list it                                             | Add `*.db` to `.gitignore`. If you already added the file, run `git rm --cached practice.db`             |
| `git push` is rejected                                               | You're on `main`, or the remote has changes                              | Check `git branch`. You should be on `module-05`                                                         |
| `gh pr create` says no commits                                       | The branch has nothing new, or you're on `main`                          | Check `git log --oneline main..HEAD`                                                                     |
| The Mermaid diagram shows as plain text on GitHub                    | The code block is missing the `mermaid` label, or there's a typo         | Check it begins with ```` ```mermaid ```` and `erDiagram` is on the next line                            |
| `git pull` says there's nothing to pull after merging                | You're still on your branch                                              | Run `git switch main` first                                                                              |

## What's next

You can now describe an app's data, build the tables, and ask questions of them in
SQL. But TaskTrail still keeps everything in a Python list that vanishes when the
app restarts. In Module 6 you'll fix that. You'll meet **SQLAlchemy**, which lets
you describe these same tables as Python classes, and does most of the SQL for you.
Because you've written it by hand, you'll know what it's doing underneath.

| [← Previous: Lesson 05](05-many-to-many-and-indexes.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
