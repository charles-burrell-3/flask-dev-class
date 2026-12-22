| [← Previous: Lesson 03](03-run-debug-and-inspect.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-postgresql-in-a-container.md) |
|:-----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|

# Module 10: Docker, Compose and PostgreSQL
## Lesson 04: Docker Compose

## What you'll learn

In the last two lessons you started TaskTrail with a long command:

```
docker run -d --name tasktrail-web -p 8000:8000 --env-file .env tasktrail
```

It works, but it's easy to mistype, easy to forget, and about to get worse, because TaskTrail is going to need
a *second* container for its database. **Docker Compose** fixes this by describing your containers in one file, so
that a single command starts, stops and rebuilds everything.

By the end of this lesson you'll be able to:

- Write a `compose.yaml` that builds and runs TaskTrail
- Start, stop, rebuild and inspect it with `docker compose` commands
- Understand how `.env` is used for settings, and keep `.env.example` up to date
- Run migrations and the seed command through Compose
- Use a second file, `compose.dev.yaml`, for development with live code edits
- Clean up everything this lesson created

Make sure you're on your `module-10` branch, with Docker Desktop running. Docker Compose comes with Docker
Desktop, and you checked it in Lesson 10.1. Note that the command has a **space**: `docker compose`, and not
`docker-compose`, which is the old, separate tool.

## Before you start

Stop any TaskTrail containers left over from earlier lessons, so port 8000 is free:

```
docker ps
```

If `tasktrail-web`, `tasktrail-dev` or anything else is listed, remove it with `docker rm -f <name>`. You also need the
image from Lesson 10.2 only as a starting point: Compose will build its own.

## The Compose file

Create a file called `compose.yaml` in the project root, next to the `Dockerfile`:

```yaml
name: tasktrail

services:
  web:
    build: .
    image: tasktrail
    ports:
      - "127.0.0.1:${WEB_PORT:-8000}:8000"
    env_file:
      - .env
```

It's written in **YAML**, a format where *indentation is the structure*. Use **spaces, never Tabs**, and keep each level
two spaces further in. Here's what it says:

| Line               | Meaning                                                                                            |
|--------------------|----------------------------------------------------------------------------------------------------|
| `name: tasktrail`  | The name of this whole set of containers (a "project"). Without it, Compose uses the folder's name |
| `services:`        | The list of containers that make up the app. Each entry is a **service**                           |
| `web:`             | One service, called `web`. (You'll add `db` in Lesson 10.5)                                        |
| `build: .`         | Build its image from the `Dockerfile` in this folder                                               |
| `image: tasktrail` | Name the built image `tasktrail`, as you did with `-t`                                             |
| `ports:`           | The `-p` option. Notice the list format, with a dash for each item                                 |
| `env_file: - .env` | The `--env-file .env` option: give the container the values in `.env`                              |

Two details are worth a closer look.

**The port line.** `"127.0.0.1:${WEB_PORT:-8000}:8000"` is the `-p 127.0.0.1:8000:8000` you used in Lesson 10.3, with
two upgrades. `127.0.0.1` publishes the port only to **your own computer**, which is the safe choice for something
running on a laptop. And `${WEB_PORT:-8000}` means "use the value of the setting `WEB_PORT`, and if it isn't set, use
`8000`". That means anyone whose port 8000 is busy can change it in their `.env`, without editing the file. Always
quote a port mapping in YAML, since `8000:8000` unquoted can be misread as a number.

**Two jobs for `.env`.** Compose reads your `.env` file in *two different ways*, and it helps to keep them apart:

1. `env_file: - .env` passes **every line** into the container as environment variables, which is what your `config.py`
   reads.
2. Compose *also* automatically reads `.env` for itself, to fill in `${...}` placeholders **inside `compose.yaml`**,
   such as `${WEB_PORT}` above.

You'll use the second one properly in Lesson 10.5, for a database password.

## Start it

```
docker compose up --build
```

`up` creates and starts the services, and `--build` rebuilds the image first, if anything changed. You'll see Compose
build the image (every step `CACHED`, if you haven't changed anything since 10.2), create a network and a container, and
then the log of the web service, with each line prefixed by `web-1  |`. (The container's name is the project, the service
and a number: `tasktrail-web-1`.)

Open <http://localhost:8000>. TaskTrail is up, from a file instead of a long command.

`Ctrl+C` stops it. But the normal way is to run it in the background:

```
docker compose up -d
```

`-d` is *detached*, as before. Now the everyday commands. Each acts on the whole project, and most take an optional
service name:

| Command                      | What it does                                            |
|------------------------------|---------------------------------------------------------|
| `docker compose ps`          | List this project's containers and their ports          |
| `docker compose logs -f web` | Follow the web service's log (`Ctrl+C` stops following) |
| `docker compose exec web sh` | Open a shell inside the running web container           |
| `docker compose build`       | Rebuild the image, without starting anything            |
| `docker compose down`        | Stop and **remove** the containers and the network      |

Try `ps` and `logs` now. Notice you never needed to remember a container's name. You just say `web`.

## Run the migrations and seed

The container has an empty database, as before, so use `exec`, with the service name:

```
docker compose exec web flask --app tasktrail db upgrade
docker compose exec web flask --app tasktrail seed
```

Log in at <http://localhost:8000> as `ada@example.com` with `ada-password-1`.

There's a sibling to `exec`, called `run`:

```
docker compose run --rm web flask --app tasktrail routes
```

`exec` runs a command **inside the container that's already running**. `run` starts a **brand-new, one-off container**
for the command, then removes it (thanks to `--rm`). Use `run` for tasks that don't need the live app: printing the routes,
for example. Don't use it for migrations at the moment. A new container has its own new SQLite database, so it would
migrate a database that vanishes. (That problem disappears when the database becomes a separate service.)

## Down, and what disappears

```
docker compose down
docker compose up -d
```

Visit the app, and try to log in as ada. She's gone again: `down` removed the container, and its database went with it. You
saw that in Lesson 10.2. Soon the database will have a home of its own, and a volume that outlives the containers.

## Update `.env.example`

Your `.env.example` lists the names of every setting, for people who clone your project. You've added one, so
update it. Open `.env.example`, and make it say:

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

# Where the database lives. Leave this out to use the default (SQLite).
# DATABASE_URL=sqlite:///tasktrail.db
```

Two rules for the values in `.env`: leave out the quotes, and put no spaces around the `=`. (Compose is forgiving about
quotes, but `docker run --env-file` is not, and Python's `dotenv` has its own opinions. Plain values work for all
three.)

## Check what Compose thinks the file says

Compose can print the file as it understands it, after filling in every placeholder:

```
docker compose config
```

Look at the `ports:` section: it shows `127.0.0.1` with `8000` filled in. This is the quickest way to find a typo in YAML,
because it reports errors, with line numbers. One caution: it also prints the values from your `env_file`, so
**don't paste its output anywhere public**, because it includes your `SECRET_KEY`.

## A development file

In Lesson 10.3 you ran a development container with your code bind-mounted, and Flask in debug mode. You can describe
that as a second Compose file, containing **only the differences**. Create `compose.dev.yaml`:

```yaml
services:
  web:
    command: flask --app tasktrail run --debug --host 0.0.0.0 --port 8000
    volumes:
      - ./src/tasktrail:/app/src/tasktrail:ro
```

Use both files together, by giving them in order. Later files are layered on top of earlier ones:

```
docker compose -f compose.yaml -f compose.dev.yaml up --build
```

`command:` replaces the image's `CMD`, as in Lesson 10.3, and `volumes:` adds the read-only bind mount. Everything else (the
build, the port, the env file) comes from `compose.yaml`. Run `docker compose exec web flask --app tasktrail db upgrade` and
the seed again, edit a template, and watch the browser change without a rebuild. Then stop it with `Ctrl+C` and
`docker compose down`.

Why a separate file, rather than one with a switch? Because `compose.yaml` should describe how TaskTrail runs **for real**, and
`compose.dev.yaml` is a convenience that only you, at your desk, want.

## Tidy the `Makefile`

Compose replaces several of your old targets. Open your `Makefile` and **delete** these: `docker-run`, `docker-dev`, `docker-logs` and
`docker-shell`. They all depended on a container name that Compose now chooses. Keep `docker-build` if you like. Then add
these, with a real Tab before each command:

```makefile
up:
	docker compose up --build

up-dev:
	docker compose -f compose.yaml -f compose.dev.yaml up --build

down:
	docker compose down

logs:
	docker compose logs -f web

shell:
	docker compose exec web sh
```

(Add them to `.PHONY:` if you have one.) Now `make up` starts the app, and `make down` stops it. (If you already have
`down`, `logs` or `shell` targets from somewhere else, keep only one of each.)

### Targets for stopping and cleaning up

Remembering the right clean-up commands is tedious, and forgetting them leaves containers and images eating your disk. So
let `make` do it. Add these three targets as well. Put the `#` comment lines *outside* the recipes, on their own lines, exactly
as shown, and keep a real Tab before every command line:

```makefile
# Stop the app's containers, but keep them (and their data) so they can be started again
docker-stop:
	docker compose -f compose.yaml -f compose.dev.yaml stop

# Remove this project's containers and network, and the tasktrail image.
# Keeps any database volumes, so your data is safe.
docker-clean:
	docker compose -f compose.yaml -f compose.dev.yaml down --remove-orphans
	-docker container prune -f --filter "label=com.docker.compose.project=tasktrail"
	-docker rm -f tasktrail-web tasktrail-dev broken-cmd broken-env broken-port
	-docker rmi tasktrail
	docker image prune -f

# Everything docker-clean does, PLUS deleting the database volume (all your data)
# and Docker's build cache. There is no undo.
docker-clean-all:
	docker compose -f compose.yaml -f compose.dev.yaml down --remove-orphans --volumes
	-docker container prune -f --filter "label=com.docker.compose.project=tasktrail"
	-docker rm -f tasktrail-web tasktrail-dev broken-cmd broken-env broken-port
	-docker rmi tasktrail
	docker image prune -f
	docker builder prune -f
```

Add all three to `.PHONY:` if you have one. What each does:

| Command                 | What it does                                                                                             | Safe for your data?                                                           |
|-------------------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| `make docker-stop`      | **Stops** the containers, without removing them. `docker compose start` brings them back as they were    | Yes                                                                           |
| `make docker-clean`     | **Removes** the containers and network, then the `tasktrail` image and any dangling images from rebuilds | Yes: volumes are kept                                                         |
| `make docker-clean-all` | Does all of that, **and** deletes the project's volumes and Docker's build cache                         | **No.** Once Lesson 10.5 adds the database volume, this deletes your database |

A few things in those recipes are worth understanding:

- **A leading `-`** tells `make` "carry on even if this command fails". It's needed because some commands fail harmlessly: `docker rmi`
  complains if the image is already gone, and `docker rm -f` complains about each container name that doesn't exist.
  Without the `-`, the first harmless complaint would stop the whole clean-up. You'll see `No such container` lines in the
  output. They're expected.
- **`docker compose ... down --remove-orphans`** also removes containers from the project that are no longer in the
  Compose file. We name both files, so Compose knows about everything the dev setup started.
- **`docker container prune -f --filter "label=..."`** removes *stopped* containers that Compose labelled as belonging to
  `tasktrail`, and nothing else. `-f` skips the "are you sure?" question, and the filter is what keeps it from touching other
  projects' containers. (This works the same on macOS and Windows, which is why it isn't a shell trick.)
- **The `docker rm -f` line** names the containers from Lessons 10.1 to 10.3 (`tasktrail-web`, `tasktrail-dev` and the three `broken-...`
  ones), in case any are still around.
- **`docker image prune -f`** deletes the unnamed `<none>` images left behind each time you rebuild. `docker builder prune -f` clears the
  build cache, so the next build runs every step.

Try them in this order, checking after each with `docker ps -a` and `docker images`:

```
make up
make docker-stop
make docker-clean
make docker-clean-all
```

`make up` needs to rebuild the image after `docker-clean`, which is what a clean-up costs you: a minute or two next time.

Finally, keep the Compose files out of the image. Add to `.dockerignore`:

```
compose*.yaml
Dockerfile
```

The image doesn't need to contain the instructions for building it, or for running it.

## Clean up what you made

This lesson created a network, one or more containers, and the image `tasktrail`. **The quick way** is the target you just added:

```
make docker-clean
```

That removes the containers, the network, the `tasktrail` image and the dangling images in one go. Read on if you want to do the
same by hand, or to see what each step does. Compose can remove its containers and network for you:

```
docker compose down
```

If you also used the dev file, run the same with both files, so Compose knows about everything it started:

```
docker compose -f compose.yaml -f compose.dev.yaml down
```

Check that nothing's left running:

```
docker compose ps
docker ps -a
```

To remove containers from this project that `down` missed (for example, from the one-off `run` commands, which `--rm`
should already have removed):

**macOS (Terminal):**

```bash
docker rm -f $(docker ps -aq --filter label=com.docker.compose.project=tasktrail)
```

**Windows (PowerShell):**

```powershell
docker ps -aq --filter label=com.docker.compose.project=tasktrail | ForEach-Object { docker rm -f $_ }
```

(On macOS, if nothing matches, you'll see a usage message, which is harmless.)

Lesson 10.5 reuses the image, so you can keep it. To remove the image and the dangling copies left by rebuilds:

```
docker rmi tasktrail
docker image prune
```

(If `docker rmi` says the image is in use, a container still exists. Run `docker ps -a` and remove it first.)

## Commit

```
git status
git add .
git commit -m "Add a Compose file for the app, a dev override and make targets"
git push
```

Check that `.env` is **not** in the list of files to be committed, and that `.env.example` is.

## Try it

1. Do the lesson end to end, and commit.
2. Set `WEB_PORT=9000` in your `.env`, run `make up`, and open <http://localhost:9000>. Run `docker compose ps` to see the
   mapping. Then remove the line.
3. Break the YAML on purpose: change the indentation of `ports:` by one space, and run `docker compose config`. Read the error.
   Fix it.
4. Remove the `env_file` lines, run `make up`, and read the log. What do you see, and which lesson taught you to expect it?
5. With the app running, run `docker compose exec web sh`, and then `ls /app/src/tasktrail`. Are you in the container Compose
   started? Check with `docker ps`.
6. Change a template with the dev file running. Then change it with the *normal* file running. What's different?
7. Explain, in your own words: what's the difference between `docker compose exec` and `docker compose run`?
8. Why is `compose.dev.yaml` separate from `compose.yaml`?
9. Run `make up`, then `make docker-stop`, then `docker ps -a`. Is the container still there? Run `docker compose start`, and check
   the app answers. Then run `make docker-clean`, and look again. What's different?
10. Find the line in `docker-clean` that makes it safe to run when nothing exists. What happens if you delete the `-` in front of
    `docker rmi tasktrail`, and run it twice?

## If something goes wrong

| What you see                                                                       | What it probably means                                                 | What to do                                                                                                                 |
|------------------------------------------------------------------------------------|------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| `docker: 'compose' is not a docker command`                                        | An old Docker, or the old `docker-compose` tool                        | Update Docker Desktop, and use `docker compose` with a space                                                               |
| `no configuration file provided: not found`                                        | You're in the wrong folder, or the file is misnamed                    | Run from the project root. The file must be `compose.yaml`                                                                 |
| `yaml: line N: did not find expected key` or `mapping values are not allowed here` | Indentation or a missing colon                                         | Use spaces (never Tabs), keep each level two spaces deeper, and check line N                                               |
| `services.web.ports contains an invalid type`                                      | The `ports` items aren't a list, or aren't quoted                      | Each item starts with `- ` and is in quotes                                                                                |
| `the attribute 'version' is obsolete`                                              | You added `version:` at the top                                        | Delete that line. Modern Compose doesn't need it                                                                           |
| `port is already allocated`                                                        | Port 8000 is in use                                                    | Stop the other container or your local `make run`, or set `WEB_PORT` in `.env`                                             |
| `variable is not set. Defaulting to a blank string`                                | A `${...}` placeholder has no value and no default                     | Add it to `.env`, or give it a default with `${NAME:-value}`                                                               |
| `env file .../.env not found`                                                      | You haven't created `.env`                                             | Copy `.env.example` to `.env` and fill in `SECRET_KEY`                                                                     |
| `RuntimeError: SECRET_KEY is not set` in the logs                                  | `.env` has no `SECRET_KEY`, or the `env_file` lines are missing        | Check both                                                                                                                 |
| The page won't load, but `docker compose ps` says `Up`                             | The port mapping or the host address is wrong                          | Check the `PORTS` column, and that you're using the same port in the browser                                               |
| It's reachable only from your computer                                             | That's the `127.0.0.1` in the port line                                | Intended. Remove `127.0.0.1:` only if you really want other machines to connect                                            |
| Edits to templates don't show                                                      | You're using `compose.yaml` alone                                      | Use `make up-dev`. Normal mode needs a rebuild (`make up` runs one)                                                        |
| `no such table`                                                                    | The new container's database is empty                                  | `docker compose exec web flask --app tasktrail db upgrade`                                                                 |
| `docker compose exec` says `service "web" is not running`                          | The stack is down, or crashed                                          | `docker compose ps`, then `docker compose logs web`                                                                        |
| `make: *** missing separator`                                                      | The Makefile line uses spaces                                          | Use a real Tab                                                                                                             |
| `make docker-clean` prints `No such container` or `No such image` lines            | Those commands tried to remove things that were already gone           | Harmless. The leading `-` means `make` carries on                                                                          |
| `make docker-clean` stops with `env file ... .env not found`                       | `docker compose down` needs to read `compose.yaml`, which names `.env` | Create `.env` (copy `.env.example`), then run it again                                                                     |
| `make docker-clean` stops with an `Error 1` from a line without a leading `-`      | A command that should be allowed to fail is missing its `-`            | Add `-` (after the Tab) to `docker container prune`, `docker rm -f` and `docker rmi` lines                                 |
| You ran `make docker-clean-all` and your data is gone                              | It deletes the database volume, by design                              | There's no undo. Re-create it with `docker compose up` and the migrations and seed commands. Use `docker-clean` day to day |
| `docker rmi tasktrail` fails in the clean-up with `image is being used`            | A container using it wasn't removed                                    | Run `docker ps -a`, `docker rm -f <name>`, then `make docker-clean` again                                                  |
| `docker rmi tasktrail` says it's in use                                            | A container from this project still exists                             | `docker compose down`, then check `docker ps -a`                                                                           |
| Compose output (`config`) appears in a chat or a post                              | It contained your `SECRET_KEY`                                         | Remove it. If it was public, generate a new key (Lesson 8.3)                                                               |

## Check yourself

- What problem does Docker Compose solve? What's a *service*?
- What does each line of your `compose.yaml` do? Which line replaces `-p`, and which replaces `--env-file`?
- Why is YAML indentation important? What goes wrong with Tabs?
- What does `${WEB_PORT:-8000}` mean?
- What are the two jobs that `.env` does for Compose?
- What's the difference between `up`, `up -d` and `down`?
- When do you use `docker compose exec`, and when `docker compose run`?
- What gets lost on `docker compose down`, with SQLite? What will fix that in the next lesson?
- Why have a separate `compose.dev.yaml`? How do you use both files together?
- Why must you take care when sharing the output of `docker compose config`?
- What's the difference between `make docker-stop`, `make docker-clean` and `make docker-clean-all`? Which one can destroy data?
- Why do some lines in the clean-up targets start with `-`?

## What's next

Compose runs one service happily, and now it's time to add the second. In **Lesson 10.5** you'll add a **PostgreSQL**
service, with a volume so its data survives, a health check so the app waits for it, and the connection setting that
points TaskTrail at it. You'll install the `psycopg` driver, and you'll trip over the most famous Docker mistake on
purpose: using `localhost` for a database that lives in another container.

| [← Previous: Lesson 03](03-run-debug-and-inspect.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-postgresql-in-a-container.md) |
|:-----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|
