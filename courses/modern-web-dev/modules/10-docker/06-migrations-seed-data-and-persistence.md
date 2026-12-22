| [← Previous: Lesson 05](05-postgresql-in-a-container.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 10: Docker, Compose and PostgreSQL
## Lesson 06: Migrations, seed data and persistence

## What you'll learn

The app and a PostgreSQL database are running side by side, but the database is empty: no tables, no users. In this lesson
you'll fill it, and prove that TaskTrail really works on Postgres.

You wrote your migrations while using SQLite. This is the first time they run on a different database, so it's also the first time
you'll find out which of your assumptions were really *SQLite's* assumptions. A few always turn up.

By the end of this lesson you'll be able to:

- Run migrations and the seed command against PostgreSQL, through Compose
- Use `docker compose run` for one-off tasks, now that the database is a separate service
- Look at the real tables and rows with `psql`
- Prove that data **survives** `down` and `up`, and that `down -v` is what destroys it
- Reset the database on purpose, in one command
- Name the differences between SQLite and PostgreSQL that can surprise you
- Smoke-test the whole app on Postgres

Make sure you're on your `module-10` branch, with Docker Desktop running, and the stack from Lesson 10.5 in place. Bring it up if needed:

```
docker compose up -d --build
docker compose ps
```

You should see `db` as `(healthy)` and `web` as `Up`.

## Step 1: run the migrations on Postgres

In Lesson 10.4 there was a catch: `docker compose run` started a *new* container with its *own* SQLite database, so migrating through it
was pointless. Now the database is a separate service, and a new container connects to **the same one**. So `run` works properly:

```
docker compose run --rm web flask --app tasktrail db upgrade
```

`run` starts a one-off container from the `web` service (with the same settings and `DATABASE_URL`), runs the command, and, thanks to
`--rm`, throws the container away. It also starts the `db` service first, if it isn't already running, and waits for it to be healthy.

Look at the output. Near the top you should see:

```
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade  -> 3f2a1c9d0e11, create tables
INFO  [alembic.runtime.migration] Running upgrade 3f2a1c9d0e11 -> ..., add tags
...
```

(Your migration names and ids will differ.) Notice **`PostgresqlImpl`**: Alembic noticed that this time the database is Postgres, and generated
the right SQL for it. Your migrations were written once and run on both. One line is worth reading twice: `Will assume transactional DDL`.
Postgres can undo a *failed* migration completely, since it wraps schema changes in a transaction. (SQLite can't do that as cleanly, which is
one reason migrations feel safer on Postgres.)

Now see what was built:

```
make psql
```

```
\dt
```

You should see your tables: `alembic_version`, `projects`, `tag`-style tables, `task_tags`, `tasks` and `users`, with names matching your models. Then:

```
\d users
\q
```

`\d users` describes one table: its columns, types, constraints and foreign keys, which are the rules you wrote in Module 6, now enforced by a
real database server.

If a migration fails, don't panic. Postgres is stricter than SQLite, and the error message is usually clear. Read the section on differences, below, and the
troubleshooting table at the end.

## Step 2: load the sample data

```
docker compose run --rm web flask --app tasktrail seed
```

It prints `Sample data reloaded.` Now look at what's really in the database. Open `psql` again:

```
make psql
```

and try some SQL (the same SQL as Module 5, and it works as is):

```sql
select id, email, username from users;
select id, name, user_id from projects order by id;
select count(*) from tasks;
\q
```

You should see ada and grace, their projects with the right `user_id`, and a number of tasks. Everything you built in Modules 5 and 6 is
sitting in a real database server, in its own container.

## Step 3: use the app on Postgres

Open <http://localhost:8000>, and log in as `ada@example.com` with `ada-password-1`. Her projects are there. Now **create something new**: a project
called `Postgres test`, with one task in it. Then go back to `psql`:

```
make psql
```

```sql
select id, name, user_id from projects order by id;
\q
```

Your new project is in the table, and its `user_id` is ada's. The page you clicked and the row you can read are the same thing.

## Step 4: prove it survives

Now the point of the volume. Take **everything** down, and bring it back:

```
docker compose down
docker compose up -d
```

Reload the app, log in as ada again. **`Postgres test` is still there.** The containers were destroyed and recreated, and you didn't run the
migrations or the seed again. The data lived in the `db-data` volume the whole time. Compare with Lesson 10.2, when ada vanished.

(If the page shows an error for a moment, the app container started before you reloaded. Wait a few seconds and try again.)

### And the other way

This time delete the volume, too. **This destroys the database**:

```
docker compose down -v
docker compose up -d
```

Reload the app and log in as ada. It fails, and the log says something like `relation "users" does not exist`. The volume is gone, so Postgres started a
brand-new, empty database with no tables. Check the log:

```
docker compose logs web
```

Look for `UndefinedTable` or `relation "users" does not exist`. This is the "no such table" error you know from SQLite, in Postgres's words.

## Step 5: a reset button

You'll want to wipe and rebuild the database often while you develop, so make it a single command. Add these targets to your `Makefile`, with a real Tab
before each command line, and add them to `.PHONY:` if you have one:

```makefile
docker-upgrade:
	docker compose run --rm web flask --app tasktrail db upgrade

docker-seed:
	docker compose run --rm web flask --app tasktrail seed

docker-reset-data:
	docker compose down -v
	docker compose up -d --build
	docker compose run --rm web flask --app tasktrail db upgrade
	docker compose run --rm web flask --app tasktrail seed
```

The three commands, from the top:

| Command                  | What it does                                                                                   | Destroys data?          |
|--------------------------|------------------------------------------------------------------------------------------------|-------------------------|
| `make docker-upgrade`    | Applies any migrations that haven't run yet                                                    | No                      |
| `make docker-seed`       | Wipes the app's sample data and reloads it (the seed command deletes users and recreates them) | **Yes**, the app's data |
| `make docker-reset-data` | Deletes the volume, restarts everything, then runs the migrations and the seed                 | **Yes**, everything     |

Try the reset now:

```
make docker-reset-data
```

When it finishes, log in as ada. She's back, along with the sample data, and `Postgres test` is gone. You have a fresh database, from nothing, in one
command. Notice what the two halves of the setup do: **`upgrade` builds the structure, `seed` loads the data**, exactly as it did on your laptop.

### Should the app migrate itself on startup?

You might wonder why we don't make the container run `db upgrade` automatically every time it starts. It's tempting, and plenty of projects do it, but it
has a catch: when you run *several* copies of the app (as a deployment often does), they all start at once and race to run the same migration. A schema
change is something to do **once, on purpose**. So we keep it an explicit step. Module 12 shows where that step lives in a real deployment.

## What's different about PostgreSQL

Your tests ran on SQLite, and your first modules ran on SQLite. The migrations just ran on Postgres, so now you know they work. But some differences don't
make a migration fail. They change how the app *behaves*, or they bite later. Know these:

- **Postgres enforces text lengths.** `String(80)` in SQLite is advice, since it will happily store 500 characters. In Postgres, it's a rule, and a longer value is
  rejected with `value too long for type character varying(80)`. Your forms limit lengths already, which is exactly why validation matters.
- **Postgres is strict about types.** Putting the text `"abc"` into an integer column, or an integer where a boolean belongs, is an error. SQLite is relaxed
  about that.
- **Row order isn't guaranteed.** Without an `ORDER BY`, SQLite tends to give rows back in the order you inserted them. Postgres makes **no promise**, and after updates,
  rows can come back in a different order. If a list on a page must appear in a certain order, say so in the query with `order_by`. (This is a good bug
  to look for in your own lists.)
- **Ids keep counting.** In SQLite, when a table is emptied, the next id can start again at 1. In Postgres, ids come from a **sequence** that keeps climbing. After you
  re-seed, ada's id is no longer 1, and her projects have higher numbers. Never write code, or a test, that assumes a particular id.
- **Text comparisons are case-sensitive.** `where name like 'garden%'` finds `garden`, but not `Garden`, in Postgres. SQLite treats basic English letters
  case-insensitively. A search feature would need `ilike`, or lower-casing both sides.
- **Foreign keys are always enforced.** Your SQLite code needed the `PRAGMA foreign_keys=ON` trick. Postgres has no switch to forget. (Your connection code
  only applies the pragma to SQLite, which is why it didn't break here.)
- **Defaults written for SQLite may not work.** A migration that says `server_default="0"` for a boolean works in SQLite and fails in Postgres, which wants `false`.
  If a migration of yours fails with a message about a default expression and a type, this is probably why. Use `sa.false()`, or `sa.text("false")`, and,
  if you edit an old migration, do it on a branch, and only because it's still unreleased.

Your **tests** still run on in-memory SQLite, and they should: it keeps them fast. But now you know that a green test run on SQLite doesn't *prove* the app behaves on
Postgres. That's why you smoke-test it by hand in the next step. Teams that want more certainty run their test suite against Postgres too, usually in an
automated build. (Module 12 touches on that.)

## Step 6: a smoke test on Postgres

Run through the whole app once, by hand, as a quick check that nothing behaves differently. Start from a fresh `make docker-reset-data`, then:

1. Log in as `ada@example.com` with `ada-password-1`. You see her projects.
2. Create a project, and a few tasks in it, with different priorities and statuses. **Check the order** the tasks appear in, and that it's sensible.
3. Edit a task, and mark it done. Check the completed time appears.
4. Add a tag to a task, if your app has tags by now. Add the *same* tag name again (in a different case), and see what happens.
5. Delete the project, and check its tasks went with it. In `psql`: `select count(*) from tasks;`.
6. Log out. Register a brand-new user, and check they see **no** projects.
7. As that new user, change a project address in the browser to one of ada's. You should get your 404 page.
8. Try to break a form: a 200-character project name (the form should stop you politely, and never reach the database).

If something misbehaves, check `docker compose logs web`, and compare with `psql`. Compare, too, with what the same step does on your laptop using `make run` (which uses
SQLite). A difference between the two is exactly what this step is for.

## Clean up what you made

You've made a database full of sample data, so decide what to keep:

- **Keep working, keep the data:** nothing to do. Use `docker compose stop` (or `make docker-stop`), and `docker compose start` later.
- **Remove the containers, keep the data:** `docker compose down` or `make docker-clean`. The volume survives.
- **Remove everything, including the data:** `make docker-clean-all`. The next time, `make docker-reset-data` rebuilds a fresh, seeded database.

To see what's left on your computer afterwards:

```
docker ps -a
docker volume ls
docker images
```

You can remove the Postgres image (`docker rmi postgres:16`) if you want the space. It's downloaded again, automatically, the next time.

## Commit

```
git status
git add .
git commit -m "Add make targets to migrate, seed and reset the Postgres database"
git push
```

## Try it

1. Do the lesson end to end, and commit.
2. Run `make docker-upgrade` twice. What does the second run print, and why?
3. In `psql`, run `select * from alembic_version;`. What do you see? What does it have to do with the migration files in `migrations/versions`?
4. Re-seed with `make docker-seed`, and run `select id, email from users;`. Are the ids the same as before? Explain the difference from SQLite.
5. Find a list in your app with no `order_by`. Add one, so its order never depends on the database.
6. In `psql`, try to insert a project with a 200-character name: `insert into projects (name, user_id) values (repeat('x', 200), 1);`. What happens? (Adjust the column names to match
   your table.) Where would the same insert *succeed*?
7. Run `docker compose down`, then `docker compose up -d`, and prove your data survived. Then explain in one sentence which command would have destroyed it.
8. Explain to a friend why we don't make the container migrate the database automatically on startup.

## If something goes wrong

| What you see                                                                | What it probably means                                                 | What to do                                                                                                                   |
|-----------------------------------------------------------------------------|------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `relation "users" does not exist` / `UndefinedTable`                        | The migrations haven't run on this database                            | `make docker-upgrade`                                                                                                        |
| `Target database is not up to date`                                         | Migrations are pending                                                 | `make docker-upgrade`                                                                                                        |
| `relation "..." already exists` during `upgrade`                            | A migration half-ran, or the tables came from somewhere else           | For a throwaway dev database: `make docker-reset-data`                                                                       |
| `column "..." is of type boolean but default expression is of type integer` | A migration uses a SQLite-style default such as `0`                    | Use `sa.false()` or `sa.text("false")` in that migration, then reset the database and run it again                           |
| `value too long for type character varying(N)`                              | A string is longer than its column allows. Postgres enforces it        | Shorten the value, or check the form validates the length                                                                    |
| `column "..." cannot be cast automatically to type ...`                     | A migration changes a column's type, and Postgres needs to be told how | Add `postgresql_using="column::newtype"` to the `alter_column` call                                                          |
| `invalid input syntax for type integer`                                     | Text was supplied where a number belongs                               | Fix the value, or the code that builds it                                                                                    |
| `password authentication failed for user "tasktrail"`                       | `.env`'s password differs from the one the database was created with   | Put the old password back, or `make docker-reset-data` (deletes the data)                                                    |
| `docker compose run` seems to hang                                          | It's waiting for `db` to become healthy                                | In another terminal: `docker compose ps` and `docker compose logs db`                                                        |
| `no such service: web`                                                      | You're not in the project folder, or `compose.yaml` is wrong           | Run from the project root; check `docker compose config --quiet`                                                             |
| `make docker-reset-data` fails halfway                                      | A step failed (often the `upgrade`)                                    | Read which command failed, run the remaining steps by hand, and check `docker compose logs web`                              |
| You can log in, but the lists are in a strange order                        | There's no `order_by` in the query                                     | Add `.order_by(...)` to it                                                                                                   |
| A test hard-codes an id and fails after re-seeding                          | Ids keep counting in Postgres                                          | Use the object's real `id`, never a literal                                                                                  |
| The login works on SQLite and fails on Postgres                             | Usually a case-sensitivity difference on the email                     | Lower-case the email when you store and compare it. (The form's `clean_email` filter does this, so check it's on both forms) |
| Data survived when you expected it to vanish                                | You used `down`, which keeps volumes                                   | `down -v` (or `make docker-clean-all`) deletes them                                                                          |
| Data vanished when you expected it to survive                               | You used `down -v`, or `make docker-clean-all`, or `docker-reset-data` | There's no undo. Re-seed with `make docker-reset-data`                                                                       |
| `make: *** missing separator`                                               | A Makefile line starts with spaces                                     | Use a real Tab                                                                                                               |
| `psql: error: connection to server on socket ... failed`                    | You ran `psql` on your computer, or in the wrong container             | Use `make psql` (which runs it inside `db`)                                                                                  |

## Check yourself

- Why does `docker compose run` work properly for migrations now, when it didn't in Lesson 10.4?
- What does `Context impl PostgresqlImpl` tell you? Why do the same migrations work on both databases?
- What do `upgrade` and `seed` each do? Which one builds structure, and which loads data?
- Which commands destroy your data, and which keep it? How can you tell?
- Why doesn't the container run the migrations automatically when it starts?
- Name three ways PostgreSQL behaves differently from SQLite. Which one could break a page without any error message?
- Why must you never write code that assumes a particular id?
- Why do your tests still use SQLite? What's the downside, and what does the smoke test make up for?
- What does `make docker-reset-data` do, step by step?

## What's next

You now have a complete, working setup: the app, a database, migrations, seed data and persistence, all started with Docker Compose. In **Lesson 10.7**, the last of the
module, you'll prove it works from a **fresh clone**, using only your README. Then you'll review and merge your pull request, and tag **`checkpoint-10`**.

| [← Previous: Lesson 05](05-postgresql-in-a-container.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
