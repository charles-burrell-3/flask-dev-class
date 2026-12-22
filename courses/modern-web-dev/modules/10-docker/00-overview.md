# Module 10: Docker, Compose and PostgreSQL

## Welcome to Module 10

TaskTrail is tested, tidy, and runs well on your laptop. But "it runs on my laptop" is a famously
short step from "it's broken everywhere else". Your app depends on a particular Python version, a
particular set of packages, a `.env` file, and a SQLite database that happens to be in the right folder.
A friend, a teammate, or a server in the cloud has none of that.

**Docker** solves this by packaging your app *and everything it needs* into a single unit called a
**container**, which runs the same way on any machine that has Docker. Think of it as shipping the whole
workshop, not just the finished table.

In this module you'll package TaskTrail, and then give it a proper database:

- Learn what **images** and **containers** are, by running a few
- Write a **Dockerfile** that builds an image of TaskTrail
- Run, inspect and debug containers when things go wrong (they will, and that's part of the plan)
- Use **Docker Compose** to run several containers together from one file
- Replace SQLite with **PostgreSQL**, the database most real applications use, running in its own container
- Prove the whole thing works from a **fresh clone**

By the end, one command, `docker compose up`, starts TaskTrail and its database together. That's the
shape of thing you'll deploy in the last modules.

## What you'll be able to do

By the end of this module you'll be able to:

- Explain images, containers, layers, registries and volumes in your own words
- Install Docker Desktop, and check that it works
- Write a `Dockerfile` for a Flask app that uses `uv`, with a `.dockerignore`
- Build an image, run a container, map a port, and stop and remove it
- Read container logs, and open a shell inside a running container
- Describe a multi-container app in a `compose.yaml` file
- Keep secrets *out* of images and out of Git
- Run PostgreSQL in a container, with data that survives restarts
- Point TaskTrail at either database using one setting, `DATABASE_URL`
- Run migrations and load sample data inside a container
- Rebuild the whole thing from a fresh clone, using only the README

## The lessons

| Lesson | Topic                                                                               | You'll install                    |
|--------|-------------------------------------------------------------------------------------|-----------------------------------|
| 01     | [Container concepts](01-container-concepts.md)                                      | Docker Desktop                    |
| 02     | [A Dockerfile for TaskTrail](02-a-dockerfile-for-tasktrail.md)                      | Nothing                           |
| 03     | [Run, debug and inspect](03-run-debug-and-inspect.md)                               | Nothing                           |
| 04     | [Docker Compose](04-docker-compose.md)                                              | Nothing                           |
| 05     | [PostgreSQL in a container](05-postgresql-in-a-container.md)                        | `psycopg` (the PostgreSQL driver) |
| 06     | [Migrations, seed data and persistence](06-migrations-seed-data-and-persistence.md) | Nothing                           |
| 07     | [Review and checkpoint](07-review.md)                                               | Nothing                           |

Work through them in order. There are two tags in this module: **`checkpoint-10a`** after Lesson 10.2,
when your image builds and runs, and **`checkpoint-10`** at the end.

## Before you start

**Docker Desktop is the biggest download in the course**, and the first launch is the most likely moment
for something to go wrong. Before Lesson 10.1:

- Have a few gigabytes of free disk space. Images take room.
- Be ready to approve an administrator or password prompt, and possibly to restart your computer.
- Be connected to the internet, since images are downloaded.
- Know that on Windows, Docker Desktop uses a built-in Linux layer called WSL 2. You'll never need to
  open it, but it may ask to install or update itself on first launch.

If the first launch is slow, or asks you questions, that's normal. Lesson 10.1 walks through it, and
the "If something goes wrong" table covers the usual snags.

Then start the module on a new branch, from an up-to-date `main`:

```
git switch main
git pull
git switch -c module-10
```

## How the module fits what you've built

You did two things in Module 8 that pay off now:

- **`create_app()` and `--app tasktrail`**: the container will start your app with the same command you
  use on your laptop.
- **Settings from the environment**: the container doesn't have your `.env` file (and shouldn't). It gets its
  settings from environment variables, which is exactly what `config.py` already reads. The same code will
  run against SQLite on your laptop and PostgreSQL in a container, just by changing `DATABASE_URL`.

And one thing from Module 9: your tests still run on your laptop, against an in-memory SQLite database, so
they stay fast. The container is for *running* TaskTrail the way it will run for real.

## Ideas to carry through the module

1. **Images are recipes, containers are meals.** One image can start many containers. Throw a container
   away, and the image is still there.
2. **Containers are disposable.** Anything a container writes inside itself disappears with it. Data that
   matters lives in a **volume**, outside the container.
3. **Secrets never go in an image.** Anyone who gets the image gets the secret. Pass settings in when the
   container *starts*, not when it's built.
4. **Inside a container, `localhost` means the container itself.** You'll trip over this on purpose, in
   Lesson 10.5, because it's the most common Docker mistake there is.
5. **Read the logs first.** When something won't start, the answer is nearly always in
   `docker compose logs`. Make that your first move, before you blame Docker.

## What you'll have at the end

- A `Dockerfile` and a `.dockerignore` for TaskTrail
- A `compose.yaml` that runs the app and a PostgreSQL database together
- An updated `.env.example` that names every setting the containers need
- TaskTrail running on PostgreSQL, with data that survives `docker compose down` and `up`
- `make` commands for the common Docker tasks
- A README that someone else can follow from a fresh clone
- A merged pull request, and the tags `checkpoint-10a` and `checkpoint-10`
