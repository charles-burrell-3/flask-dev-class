# Lesson 6.8: Review and checkpoint

## What you'll learn

TaskTrail now remembers everything. This last lesson is about finishing properly.
You'll tidy up, prove the project works from a **fresh copy**, test the app from top
to bottom, update the README, review your own pull request, and tag `checkpoint-06`.

The fresh-copy test is the important new step. Your project works on *your*
computer, but that's easy: your database is already built and full of data. The real
question is whether someone who has just downloaded your code can get it running. If
your migrations and seed script are right, they can, with three commands.

By the end of this lesson you'll be able to:

- Clean up the debugging aids from this module
- Prove that a fresh copy of your project builds and runs
- Walk through the app, and try to break it
- Document the setup steps in your README
- Review your own pull request against a database checklist
- Merge it and tag `checkpoint-06`

There's nothing new to install. Make sure you're on your `module-06-part2` branch.

## Run the checks

```
make check
```

Everything should pass at stage 6, which includes SQLAlchemy, Flask-SQLAlchemy and
Flask-Migrate. If any line fails, follow the hint next to it.

## Tidy up

1. **Turn off the SQL echo.** In `src/tasktrail/__init__.py`, delete the line
   `app.config["SQLALCHEMY_ECHO"] = True`, or change it to `False`. It was a
   learning aid, and it makes the terminal very noisy. (When you're hunting a slow
   page later, you can turn it back on.)

2. **Debug `print` lines.** Search for any left over:

   ```bash
   grep -n "print(" src/tasktrail/*.py
   ```

   (On Windows, use `Select-String` with the pattern `print\(`, as in Lesson 4.6.)
3. **Unused imports.** Open `__init__.py` and read the import block. Is `date` still
   used? `abort`? `jsonify`? Remove anything that isn't.
4. **Experiments.** Make sure there's no leftover `colour` column in `models.py`,
   and no stray migration for it in `migrations/versions/`. You should have exactly
   **two** migration files: the first one, and `completed_at`.

Restart the app, and click through every page to make sure the cleanup didn't break
anything.

## The fresh-copy test

Now for the real test. Push your branch, so that it's on GitHub:

```
git push -u origin module-06-part2
```

Then pretend to be someone who's just found your project. Make a **brand-new copy**
beside your own, from GitHub, on your branch:

```
git clone --branch module-06-part2 $(git remote get-url origin) ../tasktrail-fresh
cd ../tasktrail-fresh
```

(That `$(...)` part fetches your repository's address. It works in both Terminal and
PowerShell. If it doesn't, copy the address from your repository's page on GitHub
instead.) This copy has your code and nothing else: no `.venv`, no `instance/`
folder, no database. Now bring it to life, using only what's in the README and the
Makefile:

```
uv sync
make upgrade
make seed
make run
```

Stop your *other* copy of the app first if it's still running, since both want
port 8000. (And if your Makefile has a different name for the run target, use that.)
Open <http://localhost:8000/projects>. You should see your three sample projects, with
tasks and progress bars, built from nothing.

If a step fails, **that's a bug in your project's setup**, and a good one to find now:

- `uv sync` fails: something's missing from `pyproject.toml` (check Lesson 6.1's
  `uv add`).
- `make upgrade` fails: a migration is broken, or isn't committed. Check
  `git status` back in your first copy, as `migrations/versions/` must be tracked.
- `make seed` says `no such table`: the upgrade didn't run.
- The app starts but is empty: you forgot `make seed`.

Fix the problem in your **original** project, commit, push, and try the fresh copy
again (`git pull` inside it). When it works, tidy up. Stop the app, go back to your
project, and delete the copy:

**macOS (Terminal):**

```bash
cd ../tasktrail
rm -rf ../tasktrail-fresh
```

**Windows (PowerShell):**

```powershell
cd ..\tasktrail
Remove-Item -Recurse -Force ..\tasktrail-fresh
```

(Use your own project folder's name in place of `tasktrail` if it's different.)

## Walk through your app

Start the app, with `make seed` first so you begin with the standard data, and use it
the way a stranger would:

1. Create a project. Add tasks with different statuses and priorities.
2. Edit a project and a task. Mark a task done, and check its strike-through.
3. Delete a task, and then a project. Watch the confirmation pages.
4. **Stop the app and start it again.** Is everything still there?
5. Look at it on a phone-width window.

Now try to **break it**. A database adds some new ways to go wrong:

| Try this                                                              | What a good app does                                                                                                                                         |
|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| An 81-character project name                                          | Shows the form's length error, and saves nothing                                                                                                             |
| A name like `<script>alert(1)</script>`                               | Saves it as plain text, and shows it as plain text everywhere                                                                                                |
| Emoji and accents in names and titles                                 | Works fine, and still shows correctly after a restart                                                                                                        |
| A description of exactly 500 characters, then 501                     | 500 saves, and 501 shows an error                                                                                                                            |
| Two tabs: delete a project in one, then add a task to it in the other | A 404 page, not a crash                                                                                                                                      |
| Visit `/projects/99`, `/projects/-1` and `/projects/abc`              | A 404 page                                                                                                                                                   |
| Edit a task through the wrong project's address                       | A 404 page                                                                                                                                                   |
| Press the submit button twice, quickly                                | At most one extra item, and nothing broken. (A real fix needs a rule that the database can enforce, such as a unique name. We haven't got one for projects.) |
| `make seed` while the app is running, then refresh                    | The sample data is back, and the app copes                                                                                                                   |

If something breaks, such as an error page or a result that makes no sense, you've
found a bug. Fix the ones that are quick, and write down the rest.

## A checklist for database code

You've learned a lot of rules this module. Here they are in one place, to keep:

- The database's structure is changed **only through migrations**, never by hand.
- Every model change gets its own migration, which you **read before applying**, and
  commit with the change that caused it.
- A new `NOT NULL` column on a table with rows needs a **default**.
- The database enforces the rules that matter (`NOT NULL`, `UNIQUE`, `CHECK`, foreign
  keys), as well as your forms.
- Every commit goes through one place that **rolls back** on failure.
- Never trust a lookup to succeed: **`get_or_404`**, not a bare `get`.
- Look things up **inside their owner**, such as a task inside its project.
- Watch out for **N+1**. When you loop over a list and touch a relationship, load it
  with `selectinload`.
- Never build SQL by gluing strings together. Let SQLAlchemy use placeholders.
- Keep `store.py` free of Flask, and keep routes free of SQL.
- Never commit a database file. Do commit the migrations.

## Update your README

Your README should now explain how to get TaskTrail running from nothing, because
that's what the fresh-copy test just checked. Update (or add) these sections:

```
## Features

- Create, edit and delete projects and tasks
- Tasks have a status, a priority and an optional due date
- Tags, with a many-to-many link to tasks
- Data is saved in a SQLite database, and survives restarts
- Forms with validation and CSRF protection

## Getting started

1. Install the dependencies: `uv sync`
2. Build the database: `make upgrade`
3. Load the sample data: `make seed`
4. Run the app: `make run`, then open http://localhost:8000

## Make targets

| Target | What it does |
| --- | --- |
| `make run` | Starts the app |
| `make check` | Checks your tools are installed |
| `make upgrade` | Applies any new database migrations |
| `make seed` | Replaces the data with the sample data |

## Known limitations

- There are no user accounts yet, so everyone sees the same data
- Tags can't be added or removed from the pages yet
```

Use your own target names where they differ, and keep the author and contact details
at the top, from Module 1. A "Getting started" section that has been tested on a
fresh copy is worth more than any amount of description.

## Commit, push and open the pull request

Check what's changed, then commit and push:

```
git status
git add .
git commit -m "Tidy up and update README for Module 6"
git push
```

(If `git status` already shows nothing to commit, skip the `add` and `commit` lines.)
Then open the pull request. This one covers everything since `checkpoint-06a`:

```
gh pr create --fill
gh pr view --web
```

## Review your own pull request

Open the **Files changed** tab, and read every line as though a colleague sent it.
For a quick overview first:

```
git diff --stat main...HEAD
```

Then check, file by file:

- **`models.py`:** Does every relationship have a matching `back_populates`? Does
  every constraint have a name? Does every model have a `__repr__`?
- **`migrations/versions/`:** Are there exactly two files? Does each have a sensible
  message? Does each `downgrade()` undo its `upgrade()`? Did you leave any files
  you edited after applying?
- **`store.py`:** Does every commit go through `_save()`? Is there any Flask import?
- **`__init__.py`:** Is the SQL echo off? Are there any dictionary lookups, `print`
  lines, or unused imports left?
- **`seed.py`:** Does it only run when asked, through `flask seed`?
- **Templates:** Any `task.due` left over? Any `|safe`? (There shouldn't be.)
- **No data in the diff:** Is there a `.db` file anywhere? There shouldn't be.
  Is `instance/` ignored?
- **Commit messages:** Would they make sense to a stranger in six months?
- **Secrets:** Your repository is public. The only "secret" in the code is the
  made-up development `SECRET_KEY`, which is fine for now.

If you find problems, fix them on your branch, commit and push. The pull request
updates by itself. When you're satisfied, click **Merge pull request**, and confirm.

## Tag it

Bring the merged work back to your computer, and mark it:

```
git switch main
git pull
git tag checkpoint-06
git push origin checkpoint-06
git branch -d module-06-part2
```

(GitHub will have deleted the remote branch, if you turned that option on in
Module 1.) Run `make upgrade` once more on `main`, to be sure your own database is up
to date.

## Compare with the reference

Open the reference repository's `checkpoint-06` branch (the link is on the course
page) and compare it with yours. You don't need to match it. Look for:

- Do its models differ from yours, in column types or constraints?
- Does its `store.py` do anything differently, such as how it handles errors?
- Are its migrations the same shape as yours?
- Did it handle any of the "break it" cases better than you did?

Treat differences as things to learn from, not as mistakes. If you ever get stuck in
a later module, you can start from the reference checkpoint.

## Check yourself and finish

You've finished Module 6 when you can tick off every line:

- [ ] `make check` passes at stage 6
- [ ] A fresh copy of your project runs after `uv sync`, `make upgrade` and `make seed`
- [ ] You can create, edit and delete projects and tasks, and the data survives a restart
- [ ] The `Project`, `Task` and `Tag` models have relationships that work both ways
- [ ] `migrations/versions/` holds two migrations, and `flask db current` shows the latest
- [ ] The SQL echo is switched off, and no database file is in your repository
- [ ] Your README has the features, the getting-started steps and the limitations
- [ ] You reviewed and merged your pull request, and `checkpoint-06` is on GitHub

### If something goes wrong

| What you see                                            | What it probably means                                      | What to do                                                                                                                        |
|---------------------------------------------------------|-------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| `[FAIL] Package: flask-migrate` (or `flask-sqlalchemy`) | The package isn't installed in this environment             | `uv add flask-sqlalchemy flask-migrate`, then `make check` again                                                                  |
| `make check` still runs an earlier stage                | The Makefile wasn't updated                                 | Change it to `--stage 6`, and check the line starts with a tab                                                                    |
| `git clone ... $(git remote get-url origin)` fails      | Your shell doesn't understand `$(...)`                      | Copy the repository's address from GitHub, and paste it in                                                                        |
| The fresh copy fails at `make upgrade`                  | A migration isn't committed, or is broken                   | In your first copy, run `git status`, and check `migrations/versions/` is tracked. Commit, push, and `git pull` in the fresh copy |
| The fresh copy fails at `uv sync`                       | A dependency isn't recorded                                 | Run `uv add <package>` in your first copy, commit `pyproject.toml` and `uv.lock`, and pull                                        |
| The fresh copy starts but the pages are empty           | `make seed` wasn't run                                      | Run it                                                                                                                            |
| `Target database is not up to date`                     | There are migrations you haven't applied                    | Run `make upgrade`                                                                                                                |
| `Can't locate revision identified by '...'`             | The database mentions a migration that isn't in your folder | Delete `instance/tasktrail.db`, run `make upgrade` and `make seed`                                                                |
| `git push` is rejected                                  | You're on `main`, or the remote has changes                 | Check `git branch`. You should be on `module-06-part2`                                                                            |
| `gh pr create` says no commits                          | The branch has nothing new, or you're on `main`             | Check `git log --oneline main..HEAD`                                                                                              |
| `git tag` says the tag already exists                   | You tagged it before                                        | `git tag` lists them. Don't re-use a name                                                                                         |
| `git pull` says there's nothing to pull after merging   | You're still on your branch                                 | Run `git switch main` first                                                                                                       |

## What's next

TaskTrail stores everything, but **everyone shares the same data**. Anyone who opens
the app sees, and can change, every project. In Module 7 you'll fix that. You'll add
**users**, with registration, login and logout, and make sure each person can only see
their own projects and tasks. Adding `user_id` to the projects that already exist will
be your next migration, and the lookups "inside their owner" that you've been writing
since Module 4 will finally do what they were built for.
