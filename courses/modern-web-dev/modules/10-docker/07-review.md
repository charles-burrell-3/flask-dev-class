| [← Previous: Lesson 06](06-migrations-seed-data-and-persistence.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 10: Docker, Compose and PostgreSQL
## Lesson 07: Review and checkpoint

## What you'll learn

TaskTrail now runs as a small system: an app container and a PostgreSQL container, started together by Docker Compose. It all works on *your* computer.
But you've been building it for several lessons, with leftovers from experiments, a `.env` you edited by hand, and a volume full of data you created along the way. Does
it work for **someone else**, starting from nothing?

This lesson answers that. You'll:

- Run the full set of checks, and tidy the README so it covers Docker
- Prove the project works from a **fresh clone**, using only the README
- Review the Docker files for the mistakes that matter most: secrets, ports, and data loss
- Review, merge and tag your work as **`checkpoint-10`**

There's nothing new to install. Make sure you're on your `module-10` branch, with Docker Desktop running, and Lesson 10.6 committed.

## Step 1: run the checks

First, update your `Makefile`. Find your `check` target, and change the stage number to 10:

```makefile
check:
	uv run python verify_env.py --stage 10
```

(Keep whatever form your target already has. Only the number changes.) Then run it:

```
make check
```

Stage 10 checks that the Docker command-line tool is installed, that the Docker engine is running, that Docker Compose is available, and that `psycopg`
can be imported. It also includes every earlier stage. If a line fails, follow the hint beside it.

Then re-run the checks from Module 9, because adding `psycopg` and the Docker files shouldn't have broken anything:

```
make test
make lint
make coverage
```

All three should still pass.

## Step 2: write the README for a stranger

A project nobody can start is a project nobody can use, and the README is the only help a newcomer has. Open `README.md`. After Modules 8 to 10, it needs two ways to
run TaskTrail, and a clear statement of what you need first. Check that it has all of the following, in your own words. You can use this as a template:

````markdown
## Requirements

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker Compose)
- `make` and `git`
- To run without Docker, or to run the tests: `uv` and Python 3.13

## Run TaskTrail with Docker (recommended)

1. Clone the repository and open the folder.
2. Copy the example settings file:
   `cp .env.example .env` (macOS) or `Copy-Item .env.example .env` (Windows PowerShell)
3. Open `.env` and fill in the two secrets. Generate each with:
   `uv run python -c "import secrets; print(secrets.token_hex(32))"`
   - `SECRET_KEY` (use the 32-byte value)
   - `POSTGRES_PASSWORD` (any letters and digits)
4. Start everything: `docker compose up -d --build`
5. Create the tables and load the sample data:
   `make docker-upgrade` then `make docker-seed`
6. Open http://localhost:8000 and log in as `ada@example.com` with `ada-password-1`.

### Everyday Docker commands

| Command | What it does |
| --- | --- |
| `make up` / `make down` | Start (and rebuild) / stop the containers |
| `make logs` | Follow the app's log |
| `make psql` | Open a database shell |
| `make docker-stop` | Stop the containers, keeping them |
| `make docker-clean` | Remove containers and images, **keeping** the database |
| `make docker-clean-all` | Remove everything, **including the database** |
| `make docker-reset-data` | Wipe the database, then migrate and seed it again |

## Run without Docker (SQLite)

1. `uv sync`
2. Copy `.env.example` to `.env`, and fill in `SECRET_KEY`
3. `make upgrade`, `make seed`, `make run`

## Tests and code quality

`make test`, `make coverage` (must reach 80%), `make lint`. Run `make hooks` once after cloning to turn on the pre-commit checks.
````

Two things to notice in the template. It tells people to generate secrets, instead of supplying them. And it says plainly which commands **delete data**, because
that's the mistake a newcomer makes. Adjust the commands to match your own project, and keep the list of Make targets the same as in your `Makefile`.

## Step 3: the fresh-clone test

This is the heart of the lesson. As in earlier modules, you'll make a brand-new copy beside your own, and set it up using **only the README**. This time there's an
extra twist you need to deal with first.

### The twist: two copies share one Docker project

Compose names a project after the `name:` line in `compose.yaml`, and yours says `name: tasktrail`. So **your original folder and the fresh copy are the same Docker
project**. They would share the same containers, the same network, and the same database volume. A fresh copy that quietly reused *your* database would prove nothing,
since it would work even if your setup instructions were wrong. So, before cloning, clear out your original's containers and volume:

```
make docker-clean-all
```

(This deletes your development database. That's fine, since `make docker-reset-data` rebuilds it, and it's the whole point of the test.) Check that nothing is left:

```
docker ps -a
docker volume ls
```

### Make the copy

Push your branch, then clone it beside your own folder:

```
git push -u origin module-10
git clone --branch module-10 $(git remote get-url origin) ../tasktrail-fresh
cd ../tasktrail-fresh
```

(If `$(...)` doesn't work in your shell, copy the repository's address from GitHub.) From now on, **do only what the README says**. If you catch yourself doing something that isn't in
the README, that's a gap, so write it down and add it later.

1. Create the settings file, and fill in the two secrets, as the README says. Check that `.env` isn't tracked: `git status` should not list it.
2. Start everything: `docker compose up -d --build`. The first build downloads the base image and installs everything, so it takes a minute or two.
3. Check the state: `docker compose ps`. You should see `db` as `(healthy)`, and `web` as `Up`.
4. `make docker-upgrade`, then `make docker-seed`.
5. Open <http://localhost:8000>, and log in as `ada@example.com` with `ada-password-1`. Her projects should be there.
6. Create a project. Stop and restart with `docker compose down` and `docker compose up -d`, and check it survived.
7. Check that the tests pass in a clean checkout, too:

   ```
   uv sync
   make test
   make lint
   ```

If any step fails, that's a bug in your project's setup. Common ones: a file that isn't committed (a migration, `compose.yaml`, `.dockerignore`), a dependency that isn't recorded
in `pyproject.toml` and `uv.lock`, a setting that isn't in `.env.example`, or a README step that's missing or out of order. Fix it in your **original** folder, commit, push, and run
`git pull` in the copy. Then run the failed step again.

### Clean up the copy, properly

This is the step people skip. The fresh copy created containers, a network, an image and a **volume**. If you delete the folder first, they stay behind, still using disk
space, with nothing left to manage them. So remove the Docker resources **first**, from inside the copy:

```
make docker-clean-all
```

Then check:

```
docker ps -a
docker volume ls
docker images
```

None of them should list `tasktrail` things. Now delete the folder:

**macOS (Terminal):**

```bash
cd ..
rm -rf tasktrail-fresh
cd tasktrail
```

**Windows (PowerShell):**

```powershell
cd ..
Remove-Item -Recurse -Force tasktrail-fresh
cd tasktrail
```

(Use your own project folder's name in the last line.) Back in your original folder, bring your development stack back:

```
make docker-reset-data
```

## Step 4: audit the Docker files

Docker mistakes tend to be quiet: nothing fails, but a secret is inside an image, or a port is open to your whole network, or your data is one command from gone. Spend ten minutes on these.

**Secrets**

- Is there a password, key or token written directly in the `Dockerfile` or `compose.yaml`? Search:

  ```
  git grep -n -i -E "password|secret|token|key" -- Dockerfile compose.yaml compose.dev.yaml
  ```

  Every match should be a *name* such as `POSTGRES_PASSWORD` or a `${...}` placeholder, never a value.
- Is `.env` in `.dockerignore` and in `.gitignore`?
- Is anything secret inside the image? List its files and its recorded environment:

  ```
  docker run --rm tasktrail ls -a /app
  docker history --no-trunc tasktrail
  ```

  There must be no `.env`, and no secret value in any `ENV` line of the history.

**Exposure**

- Does the database service publish a port? It shouldn't. Look for a `ports:` entry under `db`.
- Is the app's port published to `127.0.0.1` only? Check the `ports:` line under `web`.
- Is the container's user an ordinary user? `docker run --rm tasktrail whoami` should print `appuser`.

**Reproducibility**

- Are versions pinned? Look for the Python version in the `Dockerfile`, the `uv==` version, and `postgres:16`. None should say `latest`.
- Does the Dockerfile install from `uv.lock` with `--locked`?

**Safety of your data**

- Does the database have a named volume? Is your README clear about which commands delete it?
- Are the destructive Make targets (`docker-clean-all`, `docker-reset-data`) named so nobody runs them by accident?

Fix anything you find, in your original folder.

## Commit, push and open the pull request

```
git status
git add .
git commit -m "Update README for Docker, and check Compose from a fresh clone"
git push
gh pr create --fill
gh pr view --web
```

(If `git status` already shows nothing to commit, skip the `add` and `commit` lines. Your pre-commit hooks run on the commit.)

## Review your own pull request

Open the **Files changed** tab, and read it as though a colleague had sent it. For an overview first:

```
git diff --stat main...HEAD
```

Then check:

- **`Dockerfile`:** Is the base image pinned? Are dependencies copied and installed *before* the source? Is `--locked --no-dev` used? Does it end by switching to a non-root user,
  and start the app with `--host 0.0.0.0`? Is there a `COPY . .` that would pull in secrets?
- **`.dockerignore`:** Does it exclude `.env`, `.git`, `.venv`, local databases, `tests` and `docs`?
- **`compose.yaml`:** Is the database image pinned? Is there a named volume, a health check, and `depends_on` with `service_healthy`? Is the password a `${...}` placeholder? No `ports:` on `db`?
  `127.0.0.1` on `web`?
- **`compose.dev.yaml`:** Does it contain only the differences, with a read-only mount?
- **`.env.example`:** Does it name **every** setting the containers need (`SECRET_KEY`, `TASKTRAIL_ENV`, `POSTGRES_PASSWORD`, `WEB_PORT`), with no real values?
- **`pyproject.toml` and `uv.lock`:** Is `psycopg` a normal dependency, and not a `--dev` one?
- **`Makefile`:** Do the Docker targets exist? Does `check` say `--stage 10`? Do the destructive targets have clear names, and comments?
- **`README.md`:** Can a stranger follow it, from clone to login, without guessing?
- **`docs/docker-debugging.md`:** Are your three failures written up?
- **No secrets or data in the diff:** No `.env`, no `.db` file, no `backup.sql`, no real passwords or keys.
- **Commit messages:** Would they make sense to a stranger in six months?

If you find problems, fix them on your branch, commit and push. The pull request updates by itself.

## Update `CHANGELOG.md`

Before merging, review your commits since `checkpoint-10a` with
`git log checkpoint-10a..HEAD --oneline` and add a `## [checkpoint-10]` section at the
top of `CHANGELOG.md` summarizing the relevant changes (Docker Compose setup,
PostgreSQL service with health check and named volume, migrations and seed inside
containers, Docker `Makefile` targets, `docs/docker-debugging.md`, and fresh-clone
README). Commit and push `CHANGELOG.md` to `module-10`:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-10"
git push
```

When you're satisfied, click **Merge pull request**, and confirm.

## Tag it

Bring the merged work back to your computer, and create and push an annotated tag:

```
git switch main
git pull
git tag -a checkpoint-10 -m "Module 10: Docker, Docker Compose, PostgreSQL, and persistent volumes"
git push origin checkpoint-10
git branch -d module-10
```

(If Git says the branch "is not fully merged" after a squash merge, confirm on GitHub that the pull request was merged, then use `git branch -D module-10`. The earlier tag, `checkpoint-10a`, stays where it
is, as a label for the moment your image first built.) Run `make docker-reset-data` once on `main`, to be sure it all works from there.

## Compare with the reference

Open the reference repository's `checkpoint-10` branch (the link is on the course page), and compare it with yours. You don't need to match it. Look at:

- How does its `Dockerfile` order the steps, and what does it pin?
- What's in its `.dockerignore`, and in its `compose.yaml`?
- How does it run the migrations and the seed? Does it migrate automatically anywhere?
- What does its README say, and what would you steal for yours?
- How does it protect the database volume?

Treat differences as things to learn from. If you get stuck in a later module, you can start from the reference checkpoint.

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 10 work:

1. Start the full stack with `docker compose up -d --build`, run
   `docker compose ps` to show `web` running and `db` healthy, and log in as
   `ada` at `http://localhost:8000`.
2. Create a new project or task in the browser, run `docker compose down` and
   `docker compose up -d`, and refresh the browser to prove your data survived
   in the PostgreSQL named volume.
3. Inspect the running stack with `docker compose logs web` and a quick `psql`
   query inside the `db` container, then briefly walk through `Dockerfile`,
   `.dockerignore`, and `compose.yaml`.
4. Explain in your own words why `localhost` inside `web` doesn't reach
   PostgreSQL, why secrets never go in an image, and which commands keep vs.
   destroy your database volume.

## Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-10-review.txt` and write your own answers under each
question:

```text
# Module 10 Review

Lesson 01: Container concepts
- What's the difference between an image and a container? Which one do you *run*?
  Answer:

- What's a registry? What did Docker do when you ran `hello-world` for the first time?
  Answer:

- What does `-p 8080:80` mean? Which number is on your computer, and which is inside the container?
  Answer:

- What do `-d`, `--name` and `--rm` do?
  Answer:

- What's the difference between `docker ps` and `docker ps -a`?
  Answer:

- Why is `docker logs` the first thing to try when a container misbehaves?
  Answer:

- What happened to `/note.txt`, and what does that tell you about where a database should live?
  Answer:

- Why is a container usually much quicker to start than a virtual machine?
  Answer:


Lesson 02: A Dockerfile for TaskTrail
- What does a Dockerfile do? What does `FROM` mean?
  Answer:

- What's the difference between `RUN` and `CMD`?
  Answer:

- Why do `pyproject.toml` and `uv.lock` get copied *before* the source code?
  Answer:

- What does `.dockerignore` protect, and why must `.env` never be in an image?
  Answer:

- Why does the app need `--host 0.0.0.0` inside a container?
  Answer:

- What does `EXPOSE 8000` do, and what does it not do? What actually publishes a port?
  Answer:

- Why run as a non-root user?
  Answer:

- What did `docker exec` let you do, and what happened to ada when you recreated the container?
  Answer:

- Where does a container's environment get its `SECRET_KEY`, if not from the image?
  Answer:

- How do you remove a container, an image, and the dangling images left by rebuilds? Why must the container go first?
  Answer:


Lesson 03: Run, debug and inspect
- What's the first thing you do when a container won't start? What does `docker ps -a` tell you that `docker ps` doesn't?
  Answer:

- What does the exit code in `Exited (1)` mean? What would `Exited (0)` mean?
  Answer:

- What do `docker logs --tail 20` and `docker logs -f` do?
  Answer:

- What's the difference between `docker exec -it <name> sh` and `docker run --rm -it <image> sh`? When can you use each?
  Answer:

- Why is the container with the wrong port still `Up`, and where was the clue?
  Answer:

- What does a bind mount do? What does `:ro` mean?
  Answer:

- Why did we publish the debug container with `127.0.0.1:8000:8000`?
  Answer:

- When does a bind mount *not* help, and what do you have to do instead?
  Answer:

- Why must you be careful with the output of `docker inspect`?
  Answer:


Lesson 04: Docker Compose
- What problem does Docker Compose solve? What's a *service*?
  Answer:

- What does each line of your `compose.yaml` do? Which line replaces `-p`, and which replaces `--env-file`?
  Answer:

- Why is YAML indentation important? What goes wrong with Tabs?
  Answer:

- What does `${WEB_PORT:-8000}` mean?
  Answer:

- What are the two jobs that `.env` does for Compose?
  Answer:

- What's the difference between `up`, `up -d` and `down`?
  Answer:

- When do you use `docker compose exec`, and when `docker compose run`?
  Answer:

- What gets lost on `docker compose down`, with SQLite? What will fix that in the next lesson?
  Answer:

- Why have a separate `compose.dev.yaml`? How do you use both files together?
  Answer:

- Why must you take care when sharing the output of `docker compose config`?
  Answer:

- What's the difference between `make docker-stop`, `make docker-clean` and `make docker-clean-all`? Which one can destroy data?
  Answer:

- Why do some lines in the clean-up targets start with `-`?
  Answer:


Lesson 05: PostgreSQL in a container
- Why is a SQLite file inside the app's container a poor choice for a deployed app?
  Answer:

- What are the parts of `postgresql+psycopg://user:password@db:5432/name`?
  Answer:

- Why is `psycopg` a normal dependency, and not a `--dev` one?
  Answer:

- What does `localhost` mean inside a container? Why does the app use `db` instead?
  Answer:

- What does a named volume do, and which line of `compose.yaml` attaches it?
  Answer:

- What does the health check do? Why isn't "container running" good enough?
  Answer:

- What does `depends_on` with `service_healthy` do?
  Answer:

- Why does the URL use `${POSTGRES_PASSWORD}` and not the password itself? Where does the value come from?
  Answer:

- Which commands delete your database's data, and which keep it?
  Answer:

- Why does changing `POSTGRES_PASSWORD` later break an existing database?
  Answer:


Lesson 06: Migrations, seed data and persistence
- Why does `docker compose run` work properly for migrations now, when it didn't in Lesson 10.4?
  Answer:

- What does `Context impl PostgresqlImpl` tell you? Why do the same migrations work on both databases?
  Answer:

- What do `upgrade` and `seed` each do? Which one builds structure, and which loads data?
  Answer:

- Which commands destroy your data, and which keep it? How can you tell?
  Answer:

- Why doesn't the container run the migrations automatically when it starts?
  Answer:

- Name three ways PostgreSQL behaves differently from SQLite. Which one could break a page without any error message?
  Answer:

- Why must you never write code that assumes a particular id?
  Answer:

- Why do your tests still use SQLite? What's the downside, and what does the smoke test make up for?
  Answer:

- What does `make docker-reset-data` do, step by step?
  Answer:
```

When you've answered every question, commit and push `docs/module-10-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-10-review.txt
git commit -m "Add Module 10 written review answers"
git push
```

Once it is on `main`, open `docs/module-10-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-10-review.txt`)
and send that link to your instructor.

## Check yourself and finish

You've finished Module 10 when you can tick off every line:

- [ ] `make check` passes at stage 10
- [ ] `make test`, `make lint` and `make coverage` still pass
- [ ] `docker compose up -d --build` starts the app and PostgreSQL, and `db` becomes healthy
- [ ] The migrations and the seed run against PostgreSQL, and you can log in as `ada`
- [ ] Data survives `docker compose down` and `up`, and you know which commands delete it
- [ ] A **fresh clone** works from the README alone, and you cleaned up its containers, image and volume before deleting the folder
- [ ] No secret is in the Dockerfile, `compose.yaml`, the image, or Git
- [ ] The database port isn't published, and the app's port is bound to `127.0.0.1`
- [ ] `docs/docker-debugging.md` has your three failure write-ups
- [ ] `CHANGELOG.md` includes a `checkpoint-10` summary, committed and pushed
- [ ] You reviewed and merged your pull request, and the annotated tag `checkpoint-10` is on GitHub

## If something goes wrong

| What you see                                                     | What it probably means                                | What to do                                                                                                                           |
|------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| `make check` fails on Docker                                     | Docker Desktop isn't running, or isn't installed      | Start it and wait for "Engine running". See Lesson 10.1                                                                              |
| `make check` fails on `psycopg`                                  | It isn't installed in this environment                | `uv add "psycopg[binary]"`, then `uv sync`                                                                                           |
| The fresh copy shows *your* data                                 | It's sharing the original's Docker project and volume | Run `make docker-clean-all` in the original first, as in Step 3                                                                      |
| The fresh copy fails with `port is already allocated`            | The original stack is still running                   | `make docker-stop` (or `docker-clean`) in the original folder                                                                        |
| `env file .../.env not found` in the copy                        | `.env` wasn't created there                           | Copy `.env.example` to `.env`, and fill in both secrets                                                                              |
| `Set POSTGRES_PASSWORD in .env`                                  | The variable is empty or missing                      | Add it to `.env`, with no quotes or spaces                                                                                           |
| `RuntimeError: SECRET_KEY is not set` in the copy                | `.env` lacks the key                                  | Generate one, and put it in `.env`                                                                                                   |
| `COPY failed: file not found` in the copy                        | A file the Dockerfile needs isn't committed           | `git status` in the original, then commit and push the missing file                                                                  |
| `no such table` or `relation "users" does not exist` in the copy | The migrations haven't run                            | `make docker-upgrade`, then `make docker-seed`                                                                                       |
| `ModuleNotFoundError` in the copy's container                    | A dependency isn't recorded, or is a dev dependency   | `uv tree --no-dev --depth 1` in the original. Fix `pyproject.toml`, commit, rebuild                                                  |
| The copy's tests fail but the original's pass                    | A file or setting the tests need isn't committed      | Compare `git status` in the original, and commit what's missing                                                                      |
| The `git grep` check shows a real password                       | A secret is hard-coded                                | Move it to `.env` with a `${...}` placeholder, and **change that password**. If it was pushed, treat it as leaked                    |
| `docker volume ls` still lists `tasktrail_db-data` after cleanup | The copy's volume wasn't removed                      | `docker volume rm tasktrail_db-data` after `docker compose down`                                                                     |
| You deleted the copy's folder before cleaning up                 | The containers and volume are orphaned                | Run `docker ps -a` and `docker volume ls`, and remove them by name. `docker compose -p tasktrail down -v` also works from any folder |
| `git push origin checkpoint-10` is rejected                      | The tag already exists                                | `git tag` lists them. Don't re-use a name                                                                                            |
| `git pull` says there's nothing to pull after merging            | You're still on your branch                           | `git switch main` first                                                                                                              |
| `gh: command not found`                                          | The GitHub CLI isn't installed                        | Open the pull request on the GitHub website instead                                                                                  |

## What's next

TaskTrail can now be started on any computer with Docker, from a fresh clone, with one set of instructions. In **Module 11** you'll meet **Terraform**, a tool for describing
infrastructure *as code*, so it can be reviewed, repeated and undone, just as you've been doing with your application. You'll start on your own laptop, where mistakes cost nothing, by describing the
same containers you wrote in `compose.yaml`, learn to read a plan before running it, and keep state files and secrets out of Git. Those same skills carry straight over to the hosting platform in Module 12.

| [← Previous: Lesson 06](06-migrations-seed-data-and-persistence.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
