| [← Previous: Lesson 04](04-docker-compose.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-migrations-seed-data-and-persistence.md) |
|:----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------------:|

# Module 10: Docker, Compose and PostgreSQL
## Lesson 05: PostgreSQL in a container

## What you'll learn

So far TaskTrail has kept its data in a SQLite file *inside* the app's container, and you've watched it vanish every time the
container was recreated. A real application keeps its data in a **database server** that runs separately, and survives the app
being rebuilt, restarted or replaced.

**PostgreSQL** ("Postgres") is the most widely used open-source database server. In this lesson you'll run it as a second
container, next to the app, and connect the two.

By the end of this lesson you'll be able to:

- Explain why a deployed app shouldn't use a SQLite file inside its own container
- Install the `psycopg` driver, and write a PostgreSQL connection URL
- Add a `db` service to `compose.yaml`, with a **named volume** and a **health check**
- Make the app wait until the database is ready
- Pass the database password through `.env` without committing it
- Explain, and avoid, the **`localhost` trap**
- Connect to the database with `psql`, and inspect it
- Clean up, and know exactly which command deletes your data

You do **not** install PostgreSQL on your computer. It only ever runs in its container. Make sure you're on your `module-10` branch, with
Docker Desktop running.

## Why not stay with SQLite?

SQLite is wonderful for learning and for small tools, and it's why your first modules were so simple. For a deployed web app, it has
limits:

- **It's a file, so it lives with the app.** If the app runs in a container (or three), where does the file live? Not
  somewhere safe, as you've seen.
- **One writer at a time.** SQLite locks the whole file for each write. A busy site, or several copies of the app, queue up behind
  each other.
- **No separate server.** You can't connect to it from another machine, back it up while it's running, or give different
  programs different permissions.
- **Fewer features.** Postgres has stricter data types, better handling of many users at once, and many more built-in tools.

Your code needs very little change, thanks to SQLAlchemy: it talks to both in the same way, and only the **connection URL**
differs. That's the payoff for keeping `DATABASE_URL` as a setting in Lesson 8.3.

## Step 1: install the driver

SQLAlchemy needs a *driver*, a small library that speaks Postgres's language. The modern one is `psycopg`:

```
uv add "psycopg[binary]"
```

(The quotes stop some shells, such as zsh, from treating the square brackets as a pattern.) The `[binary]` part installs a version with the
low-level PostgreSQL library already built in, so it needs nothing else on your system.

Unlike `pytest`, this is a **runtime** package: the app needs it to run, so it goes in the normal dependencies, not `--dev`. Check:

```
uv tree --no-dev --depth 1
```

`psycopg` should be in the list, alongside Flask and the others. Because the *image* installs its packages when it's **built**, the
running container doesn't have `psycopg` yet. You'll rebuild in a moment (the rule from Lesson 10.3: dependency changes mean a rebuild).

## Step 2: the connection URL

A database connection URL packs everything into one string:

```
postgresql+psycopg://tasktrail:s3cret@db:5432/tasktrail
```

| Part                           | Meaning                                    |
|--------------------------------|--------------------------------------------|
| `postgresql+psycopg`           | Which database, and which driver to use    |
| `tasktrail` (before the colon) | The database **user**                      |
| `s3cret` (after the colon)     | The **password**                           |
| `db`                           | The **host**: the machine running Postgres |
| `5432`                         | The **port**: Postgres's standard one      |
| `tasktrail` (at the end)       | The **database name**                      |

Notice the host is **`db`**, and not `localhost`. We'll come back to why, because it's the single most common Docker mistake. Notice, too,
that the URL contains the password, which makes it a secret, to be handled like `SECRET_KEY`.

## Step 3: a password in `.env`

Compose will use one setting, `POSTGRES_PASSWORD`, both to *create* the database's password and to *build* the URL the app uses. Make a random
one. Hexadecimal is best, because it has no characters that need special treatment inside a URL:

```
uv run python -c "import secrets; print(secrets.token_hex(16))"
```

Open your `.env` and add a line (no quotes, no spaces around the `=`):

```
POSTGRES_PASSWORD=paste-the-value-here
```

Then add it to `.env.example`, **without** a value, with a note. (And remove the old `DATABASE_URL` comment, since Compose will set it
for you.) Your `.env.example` should now say:

```
# Copy this file to .env and fill in the values.
# Never commit your real .env file.
# Both the app and Docker Compose read this file.

# A long random string. Generate one with:
#   uv run python -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY=

# Which settings to use: development, testing or production
TASKTRAIL_ENV=development

# The port on your computer that Docker publishes the app on.
# Change it if 8000 is already in use.
# WEB_PORT=8000

# The password for the PostgreSQL database that Docker Compose runs.
# Use letters and digits only (hex is ideal). Generate one with:
#   uv run python -c "import secrets; print(secrets.token_hex(16))"
POSTGRES_PASSWORD=

# Docker Compose builds DATABASE_URL for the app container from the settings above.
# To run the app outside Docker with SQLite, leave DATABASE_URL unset.
```

## Step 4: add the database to `compose.yaml`

Open `compose.yaml` and replace its contents with:

```yaml
name: tasktrail

services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: tasktrail
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD in .env}
      POSTGRES_DB: tasktrail
    volumes:
      - db-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U tasktrail -d tasktrail"]
      interval: 5s
      timeout: 3s
      retries: 10

  web:
    build: .
    image: tasktrail
    ports:
      - "127.0.0.1:${WEB_PORT:-8000}:8000"
    env_file:
      - .env
    environment:
      DATABASE_URL: postgresql+psycopg://tasktrail:${POSTGRES_PASSWORD}@db:5432/tasktrail
    depends_on:
      db:
        condition: service_healthy

volumes:
  db-data:
```

It's the biggest file so far, so go through it piece by piece.

**The `db` service:**

- **`image: postgres:16`** uses the official PostgreSQL image from Docker Hub. There's nothing to build. We pin version **16**, so a future
  major release doesn't change the data format under you. (Never use the bare `postgres` or `latest` for a database.)
- **`environment:`** sets the variables the Postgres image reads the **first time it starts**: it creates a user, a password and a database
  with these values. `${POSTGRES_PASSWORD:?...}` fills the password in from `.env`, and the `:?` part makes Compose **stop with that message** if it's
  missing, instead of silently starting a database with a blank password.
- **`volumes: - db-data:/var/lib/postgresql/data`** attaches a **named volume**, `db-data`, at the folder where Postgres keeps its files. That's the
  fix for "data vanishes with the container". The volume is managed by Docker, lives **outside** the container, and survives it being removed.
  The `volumes:` section at the bottom of the file declares that it exists.
- **`healthcheck:`** tells Docker how to ask "are you ready?". Every 5 seconds it runs `pg_isready`, which reports whether Postgres accepts
  connections, giving it up to 10 tries. A database takes a few seconds to start, and a container being *running* isn't the same as the database
  inside it being *ready*.

**The changes to `web`:**

- **`environment: DATABASE_URL: ...`** builds the connection URL and gives it to the app. Values in `environment:` **win over** the same name in
  `env_file`, so even if `.env` has a `DATABASE_URL`, this is the one the container uses. The `${POSTGRES_PASSWORD}` is filled in from `.env`: the
  *second* job of `.env` that you met in Lesson 10.4. The host is `db`, the *name of the service*.
- **`depends_on: db: condition: service_healthy`** makes Compose start `web` only **after** the database's health check passes. Without it, the app might
  start first, and fail because there's nothing to connect to yet.

### Why `db` and not `localhost`?

Compose puts the services in a private network, and gives each one a **name** that the others can use as a host name. From inside `web`, the
database is simply `db`. But `localhost` always means **"this machine"**, and inside a container, "this machine" is **the container itself**. The app's
container has no database running in it, so `localhost:5432` leads nowhere. You'll see exactly what that looks like shortly.

Check the file, and then start everything, rebuilding the image so it has `psycopg`:

```
docker compose config --quiet
docker compose up -d --build
docker compose ps
```

`config --quiet` prints nothing if the file is valid, and an error with a line number if not. (Don't drop `--quiet`, since without it the output
includes your passwords.) `ps` should show both services, `db` marked **(healthy)**, once it's ready:

```
NAME             SERVICE   STATUS                    PORTS
tasktrail-db-1   db        Up 12 seconds (healthy)   5432/tcp
tasktrail-web-1  web       Up 6 seconds              127.0.0.1:8000->8000/tcp
```

Notice `5432/tcp` on the database has **no `127.0.0.1:...->` part**: the port isn't published to your computer. Only `web` can reach it, over the
private network. That's the right default for a database, because nothing outside needs it.

Look at the database's log:

```
docker compose logs db
```

The first time, you'll see Postgres create its files, and finish with `database system is ready to accept connections`. Notice that `web` only started
after that.

## Step 5: is the app talking to Postgres?

Check from inside the app container. Open a Flask shell:

```
docker compose exec web flask --app tasktrail shell
```

and type:

```python
>>> from sqlalchemy import text
>>> from tasktrail.models import db
>>> db.engine.url
postgresql+psycopg://tasktrail:***@db:5432/tasktrail
>>> db.session.execute(text("select version()")).scalar()
'PostgreSQL 16.x on ...'
```

`db.engine.url` shows the URL the app is using, with the password hidden as `***`. The `select version()` query went to the **other
container**, and Postgres answered. (Type `exit()` to leave.)

Now look from the database's side. `psql` is Postgres's own command-line client, and it's already inside the `db` container:

```
docker compose exec db psql -U tasktrail -d tasktrail
```

Your prompt becomes `tasktrail=#`. Try:

```
\conninfo
\dt
\q
```

`\conninfo` says who you're connected as, and `\dt` lists the tables. It says **`Did not find any relations`**: the database is empty, because
nobody has run the migrations yet. That's Lesson 10.6. (`\q` quits `psql`.)

Add a shortcut to your `Makefile`, with a real Tab before the command, and add it to `.PHONY:` if you have one:

```makefile
psql:
	docker compose exec db psql -U tasktrail -d tasktrail
```

## Step 6: break it on purpose, the `localhost` trap

Now the mistake. Open `compose.yaml`, and change the host in the `DATABASE_URL` from `db` to `localhost`:

```yaml
      DATABASE_URL: postgresql+psycopg://tasktrail:${POSTGRES_PASSWORD}@localhost:5432/tasktrail
```

Recreate the app container, so it picks up the change:

```
docker compose up -d
```

The app container starts without complaint, because it doesn't connect to the database until it needs it. So make it need it:

```
docker compose exec web flask --app tasktrail shell
```

```python
>>> from sqlalchemy import text
>>> from tasktrail.models import db
>>> db.session.execute(text("select 1")).scalar()
```

After a moment you'll get a long error ending in something like:

```
psycopg.OperationalError: connection failed: connection to server at "127.0.0.1", port 5432 failed: Connection refused
	Is the server running on that host and accepting TCP/IP connections?
```

Read it carefully, because it's *accurate*: Postgres isn't running on `127.0.0.1` **inside this container**. It's running in another one. The misleading part is the question, "Is the server running?" Yes, it is, just not *there*. Your laptop, if it had Postgres installed, would have answered `localhost`, and this is exactly why the mistake is so common: it works on a laptop.

Now fix it. Put `db` back, run `docker compose up -d` again, and repeat the `select 1` query. It prints `1`.

## Step 7: the volume, and what keeps your data

Prove the volume works, using a scratch table:

```
make psql
```

```sql
create table note (text varchar);
insert into note values ('I survive restarts');
select * from note;
\q
```

Now take the whole project down, and bring it back:

```
docker compose down
docker compose up -d
make psql
```

```sql
select * from note;
\q
```

The row is **still there**. The containers were destroyed and recreated, and the data stayed in the volume. List your volumes:

```
docker volume ls
```

You should see `tasktrail_db-data` (the project name, then the volume name).

Now the other side, and this *destroys data*. The `-v` option removes the project's volumes, too:

```
docker compose down -v
docker compose up -d
make psql
```

```sql
select * from note;
```

You'll see `ERROR: relation "note" does not exist`. The volume was deleted, so Postgres started again from nothing. (`\q` to quit.)

Learn to tell these apart, because they're easy to confuse and the cost of the mistake is high:

| Command                  | Containers | Volumes (your data) |
|--------------------------|------------|---------------------|
| `docker compose stop`    | Stopped    | Kept                |
| `docker compose down`    | Removed    | **Kept**            |
| `docker compose down -v` | Removed    | **Deleted**         |
| `make docker-clean`      | Removed    | **Kept**            |
| `make docker-clean-all`  | Removed    | **Deleted**         |

(Yes: now that your project has a database volume, the `make docker-clean-all` target from Lesson 10.4 will delete your database. That's what it was
designed for. Use `make docker-clean` day to day.)

### A gotcha that bites everyone once

Postgres reads `POSTGRES_USER`, `POSTGRES_PASSWORD` and `POSTGRES_DB` **only when it creates a brand-new database**, which is when the volume is empty.
If you later change `POSTGRES_PASSWORD` in `.env`, the *existing* database keeps its **old** password, and the app, using the new one,
fails with `password authentication failed for user "tasktrail"`. Two fixes: put the old password back, or, if the data doesn't matter yet, run
`docker compose down -v` and start again, so the database is created fresh with the new password.

## Clean up what you made

This lesson added a database container, a volume, a network and a Postgres image. The quick way, which keeps your data volume:

```
make docker-clean
```

or, to stop without removing anything:

```
make docker-stop
```

If you also want the data gone, which includes the scratch `note` table and, from the next lesson, your app's data:

```
make docker-clean-all
```

By hand, in steps:

```
docker compose down
docker volume ls
docker volume rm tasktrail_db-data
docker rmi postgres:16
```

- `docker compose down` removes the containers and network.
- `docker volume ls` lists volumes, and `docker volume rm` deletes one. It refuses while a container is using it, which is a useful safety net.
- `docker rmi postgres:16` removes the downloaded Postgres image (several hundred megabytes). It's pulled again next time you need it.

You're about to use all of this in Lesson 10.6, so you may want to leave everything in place until then.

## Commit

Make sure `.env` is *not* going to be committed, and `.env.example` is:

```
git status
git add .
git commit -m "Add a PostgreSQL service with a volume and health check"
git push
```

## Try it

1. Do the lesson end to end, and commit.
2. Run `docker compose ps` right after `docker compose up -d`, and again ten seconds later. Do you see `db` as `starting`, then `healthy`? What does `web`
   do in between?
3. Remove the `depends_on` block, run `docker compose down` and `docker compose up -d`, and read `docker compose logs web`. Does the app cope? Put it back.
4. Remove `POSTGRES_PASSWORD` from `.env`, and run `docker compose config --quiet`. What message do you get, and which part of `compose.yaml` produced it?
5. Change `POSTGRES_PASSWORD` in `.env`, restart, and see the authentication error. Then fix it both ways described above.
6. Run `docker compose exec db psql -U tasktrail -d tasktrail -c "select current_user, current_database();"`. Explain what each value means.
7. Explain to a friend, in two sentences, why `localhost` doesn't work for the database and `db` does.
8. Which of `down`, `down -v`, `make docker-clean` and `make docker-clean-all` would delete your data? How do you know?

## If something goes wrong

| What you see                                                                | What it probably means                                                     | What to do                                                                                                 |
|-----------------------------------------------------------------------------|----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| `ModuleNotFoundError: No module named 'psycopg'`                            | The image was built before `psycopg` was added                             | `docker compose up -d --build`. Check `uv tree --no-dev --depth 1` lists it                                |
| `Set POSTGRES_PASSWORD in .env`                                             | The variable is missing from `.env`                                        | Add `POSTGRES_PASSWORD=...` to `.env`, with no quotes or spaces                                            |
| `password authentication failed for user "tasktrail"`                       | The password in `.env` doesn't match the one the database was created with | Put the old password back, or `docker compose down -v` to start the database again (this deletes its data) |
| `connection refused` to `127.0.0.1:5432` (or `localhost`)                   | The URL's host is `localhost`                                              | Use `db`, the service's name                                                                               |
| `could not translate host name "db" to address`                             | The app isn't on Compose's network, or you ran it outside Compose          | Run it with `docker compose`, not a plain `docker run`                                                     |
| `db` stays `starting` or shows `unhealthy`                                  | Postgres can't start, or the health check is wrong                         | `docker compose logs db` and read the last lines. Check the `pg_isready` user and database names match     |
| `web` never starts                                                          | It's waiting for a healthy `db`                                            | `docker compose ps`, then `docker compose logs db`                                                         |
| `database "tasktrail" does not exist`                                       | The database was initialised with another name                             | Check `POSTGRES_DB`. If you changed it later, `docker compose down -v` and start again                     |
| `invalid URL` or odd errors about the port                                  | The password contains `@`, `:`, `/` or `#`                                 | Use a hex password, or percent-encode the special characters                                               |
| `The "POSTGRES_PASSWORD" variable is not set. Defaulting to a blank string` | A placeholder without the `:?` guard has no value                          | Set it in `.env`                                                                                           |
| `yaml: ... did not find expected key`                                       | Indentation in the longer file                                             | Spaces only, two per level. Check with `docker compose config --quiet`                                     |
| `port is already allocated` on 5432                                         | Something published port 5432                                              | This setup doesn't publish it. Check you didn't add a `ports:` line to `db`                                |
| `volume ... is in use` on `docker volume rm`                                | A container (even stopped) uses it                                         | `docker compose down`, then remove the volume                                                              |
| `psql: error: connection ... No such file or directory`                     | You ran `psql` in the wrong container                                      | Use `docker compose exec db psql ...`, not `exec web`                                                      |
| `select version()` works, but the tables are missing                        | No migrations have been run                                                | That's Lesson 10.6                                                                                         |
| Pasted a `docker compose config` into chat                                  | It contained your passwords                                                | Don't. If you did, change them (and recreate the volume, as above)                                         |

## Check yourself

- Why is a SQLite file inside the app's container a poor choice for a deployed app?
- What are the parts of `postgresql+psycopg://user:password@db:5432/name`?
- Why is `psycopg` a normal dependency, and not a `--dev` one?
- What does `localhost` mean inside a container? Why does the app use `db` instead?
- What does a named volume do, and which line of `compose.yaml` attaches it?
- What does the health check do? Why isn't "container running" good enough?
- What does `depends_on` with `service_healthy` do?
- Why does the URL use `${POSTGRES_PASSWORD}` and not the password itself? Where does the value come from?
- Which commands delete your database's data, and which keep it?
- Why does changing `POSTGRES_PASSWORD` later break an existing database?

## What's next

The app and the database are running side by side, and they can talk, but the database is empty. In **Lesson 10.6** you'll run your
**migrations** against Postgres, load the **seed data**, log in to a TaskTrail that's really running on PostgreSQL, and prove its data **survives**
`down` and `up`. You'll also meet the small differences between SQLite and Postgres that your tests didn't catch.

| [← Previous: Lesson 04](04-docker-compose.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-migrations-seed-data-and-persistence.md) |
|:----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------------:|
