| [← Previous: Lesson 01](01-container-concepts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-run-debug-and-inspect.md) |
|:--------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|

# Module 10: Docker, Compose and PostgreSQL
## Lesson 02: A Dockerfile for TaskTrail

## What you'll learn

In Lesson 10.1 you ran images that other people built. Now you'll build your own. A **Dockerfile** is a short
text file of instructions, a recipe, that tells Docker how to build an image of TaskTrail: start from a
Python image, install your dependencies, copy in your code, and say how to start the app.

By the end of this lesson you'll be able to:

- Write a `Dockerfile` for TaskTrail, and explain each instruction
- Order the instructions so Docker's **layer cache** makes rebuilds fast
- Write a `.dockerignore`, so secrets and clutter never get into the image
- Build an image, run it, and see TaskTrail answer on port 8000 from inside a container
- Run migrations and load sample data *inside* the running container
- Explain why the app must listen on `0.0.0.0`, and why it runs as a non-root user

Make sure you're on your `module-10` branch, with Docker Desktop running (`docker info` should work).

## Before you write anything

Three small facts, which the Dockerfile needs.

**1. Which Python?** The image must use the same Python as your project. Check:

```
uv run python --version
```

Note the first two numbers, for example `3.13`. The lesson uses `3.13`, so substitute yours.

**2. Which `uv`?** You'll install `uv` inside the image, and pinning its version means the build behaves the
same next month as it does today:

```
uv --version
```

It prints something like `uv 0.9.4`. Note the number after `uv`.

**3. Is your lock file committed?** The image installs *exactly* the versions in `uv.lock`, so it must exist:

```
git ls-files uv.lock pyproject.toml
```

Both names should be listed. If `uv.lock` is missing, run `uv lock`, and commit it.

**4. Are all your *runtime* packages real dependencies?** The image installs only the packages your app needs to
*run*, and leaves out the development tools (`pytest`, `ruff` and so on). If a package that the app imports
at startup was added as a *dev* dependency by mistake, it'll be missing in the container, even though everything
works on your laptop. Check exactly what the image will get:

```
uv tree --no-dev --depth 1
```

You should see all of: `email-validator`, `flask`, `flask-login`, `flask-migrate`, `flask-sqlalchemy`, `flask-wtf`
and **`python-dotenv`**. If one is missing from this list, it was added with `--dev`. Fix it, for example:

```
uv remove --dev python-dotenv
uv add python-dotenv
```

and commit `pyproject.toml` and `uv.lock`.

## The Dockerfile

Create a file called `Dockerfile` (with a capital D, and **no extension**) in the project root, next to
`pyproject.toml`:

```dockerfile
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    UV_LINK_MODE=copy \
    PATH="/app/.venv/bin:$PATH"

RUN pip install --no-cache-dir uv==0.9.4

WORKDIR /app

# 1. Install the dependencies (changes rarely)
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

# 2. Copy in the application (changes often)
COPY src ./src
COPY migrations ./migrations

# 3. Run as an ordinary user, not as root
RUN useradd --create-home appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

CMD ["flask", "--app", "tasktrail", "run", "--host", "0.0.0.0", "--port", "8000"]
```

Change `3.13` and `0.9.4` to *your* numbers from above. Now, line by line.

| Instruction                                          | What it does                                                                                                                                                               |
|------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FROM python:3.13-slim`                              | Start from an official Python image. `slim` is a small version of Linux with Python on it. **Every Dockerfile starts with `FROM`**, since images are built on other images |
| `ENV ...`                                            | Sets environment variables inside the image. See below                                                                                                                     |
| `RUN pip install ... uv==0.9.4`                      | Runs a command *while building*, and saves the result as a layer. Here it installs `uv`                                                                                    |
| `WORKDIR /app`                                       | Makes `/app` the current folder for everything after, creating it if needed                                                                                                |
| `COPY pyproject.toml uv.lock ./`                     | Copies files from your project into the image                                                                                                                              |
| `RUN uv sync --locked --no-dev --no-install-project` | Installs the dependencies from the lock file                                                                                                                               |
| `COPY src ./src` and `COPY migrations ./migrations`  | Copies in your application code and your migrations                                                                                                                        |
| `RUN useradd ...` and `USER appuser`                 | Creates an ordinary user, and switches to it for everything after                                                                                                          |
| `EXPOSE 8000`                                        | Documents that the app listens on 8000. (It *doesn't* publish the port. That's `-p`, when you run it)                                                                      |
| `CMD [...]`                                          | The command that runs when a container **starts**, as opposed to when the image is built                                                                                   |

The `ENV` line sets five things:

- `PYTHONDONTWRITEBYTECODE=1` stops Python writing `.pyc` cache files, which are clutter in a container.
- `PYTHONUNBUFFERED=1` makes Python print straight away, so the output appears in `docker logs` at once, and not after a delay.
- `PYTHONPATH=/app/src` lets Python find the `tasktrail` package in `src`, which is how `--app tasktrail` finds it.
- `UV_LINK_MODE=copy` stops `uv` complaining that it can't use hard links inside Docker.
- `PATH="/app/.venv/bin:$PATH"` puts the virtual environment that `uv sync` creates first on the search path, so `flask`
  runs without needing `uv run`.

And the `uv sync` flags: `--locked` means "install exactly what the lock file says, and fail if it's out of date",
`--no-dev` skips `pytest`, `ruff` and the other tools you only need on your own computer, and `--no-install-project`
means "install only the *dependencies* for now". Your own code isn't copied in yet.

### Why this order? The layer cache

Remember from Lesson 10.1 that an image is a stack of layers, and that Docker remembers them. Each instruction
makes a layer, and when you rebuild, Docker reuses every layer **up to the first one that changed**, and rebuilds
everything after it.

Now think about how you work. You change your *code* many times a day, and your *dependencies* rarely. So the
dependency install is placed **first**, with only `pyproject.toml` and `uv.lock` copied before it. Change a template, and
Docker reuses the slow dependency layer, and only re-copies your code. If we'd written `COPY . .` first, every code
change would reinstall every package. You'll watch this happen in a moment.

### Why `0.0.0.0`?

On your laptop, `flask run` listens on `127.0.0.1`, which means "only connections from this computer". Inside a
container, that would mean "only connections from *inside the container*", and the port you publish with `-p` would
reach nothing. `--host 0.0.0.0` means "listen on every network address", so Docker's port mapping can get in.
(You'll break this on purpose in the *Try it* section.)

### Why a non-root user?

By default, a container's programs run as `root`, the all-powerful user. If someone found a flaw in your app, they'd have
the run of the container. Running as an ordinary `appuser` limits the damage, and costs two lines. The `chown`
gives that user the right to write inside `/app`, which TaskTrail needs, since for now SQLite stores its database
there.

## The `.dockerignore`

When Docker builds, it sends your project folder to the engine, and `COPY` can take anything from it. A
`.dockerignore` lists what must **never** be sent. It matters for three reasons: **secrets** (your `.env`), **speed** (a
huge `.venv` slows every build), and **cleanliness** (the image shouldn't contain your Git history). Create
`.dockerignore`, next to the Dockerfile:

```
# Secrets: never in an image
.env
.env.*

# Version control and editor files
.git
.gitignore
.vscode

# Local environments and caches
.venv
__pycache__
*.pyc
.pytest_cache
.ruff_cache
.coverage
htmlcov

# Local databases
*.db
instance

# Not needed to run the app
tests
docs
```

The first two lines are the important ones. Whatever is in your image can be read by anyone who gets the image, so
a `.env` inside it would hand over your `SECRET_KEY`. Settings reach the container when it **starts**, not
when it's built. (`tests` is left out because the image only *runs* the app, and `--no-dev` means `pytest`
isn't installed there anyway.)

Our Dockerfile copies only `src` and `migrations` by name, so the `.dockerignore` is a second safety net. If someone changes
the Dockerfile to `COPY . .` one day, your secrets still stay out.

## Build it

```
docker build -t tasktrail .
```

`-t tasktrail` **tags** (names) the image `tasktrail`, and the `.` at the end means "build using the files in
this folder". Watch the output. You'll see numbered steps, one for each instruction:

```
 => [1/7] FROM docker.io/library/python:3.13-slim
 => [2/7] RUN pip install --no-cache-dir uv==0.9.4
 => [3/7] WORKDIR /app
 => [4/7] COPY pyproject.toml uv.lock ./
 => [5/7] RUN uv sync --locked --no-dev --no-install-project
 ...
 => naming to docker.io/library/tasktrail
```

(The exact format depends on your Docker version.) The first build downloads the base image and installs
everything, so it takes a minute or two. Now see what you made:

```
docker images tasktrail
docker history tasktrail
```

`docker images` shows the image and its size, and `docker history` lists its **layers**, one for each instruction,
with the size each one added. Notice that the dependency layer is by far the biggest.

### Watch the cache work

Build again, changing nothing:

```
docker build -t tasktrail .
```

It finishes in a second or two, and each step says `CACHED`. Now make a small change to your *code*. Edit any
template, for example by adding a space in `home.html`. Build again:

```
docker build -t tasktrail .
```

This time the early steps (including the slow `uv sync`) say `CACHED`, and only the steps from `COPY src` onward
run. That's the payoff for the order of the instructions. If you're curious, try the opposite: add a package's
worth of change to `pyproject.toml`, and the install runs again.

## Run it

TaskTrail needs a `SECRET_KEY`, and the container doesn't have your `.env` file, so give it the *values* when
you start it. `--env-file .env` reads your local file, and passes each line to the container as an environment
variable:

```
docker run --rm --name tasktrail-web -p 8000:8000 --env-file .env tasktrail
```

(Stop any copy of TaskTrail running on your laptop first, since the port must be free.) New things here: `--rm`
and `--name` you know, and `-p 8000:8000` publishes port 8000 on your computer to port 8000 in the container, the same on both
sides this time. You'll see Flask's startup text, including:

```
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:8000
 * Running on http://172.17.0.2:8000
```

and a warning that this is a development server. (That's right. Gunicorn arrives in Module 12.) Open
<http://localhost:8000>. **TaskTrail's home page, served from a container.** Try the Login page too.

Now try to register an account. You'll get an error page, and the terminal will print something ending in `no such
table`. The container has its own, brand-new, empty SQLite database, and your laptop's database
isn't in it. (Your laptop's `tasktrail.db` is in `.dockerignore` for exactly this reason.) You need to build the
tables, and the way to do that is to run a command *inside* the running container.

## Run commands inside the container

Leave the app running, and open a **second terminal** window. Use `docker exec` to run a command inside the
container you named:

```
docker exec tasktrail-web flask --app tasktrail db upgrade
docker exec tasktrail-web flask --app tasktrail seed
```

The first applies your migrations, and the second loads the sample data, the same two commands as `make upgrade` and
`make seed`, but inside the container. (You'll see why your `migrations` folder had to be copied into the image.)
Then check who you're running as:

```
docker exec tasktrail-web whoami
```

It prints `appuser`, not `root`. Now go back to <http://localhost:8000>, and log in as `ada@example.com` with
`ada-password-1`. Her projects are there.

### And now, throw it away

Go back to the first terminal, and press `Ctrl+C`. The container stops, and because of `--rm`, it's removed. Start a new
one with the same `docker run` command, and visit the app. Try to log in as ada. **She no longer exists.** The tables are
gone, too. Everything you did lived inside that one container, and it vanished with it.

That's the lesson from 10.1 happening to *your* app, and it's the reason Lesson 10.5 gives the database its own
container and a volume. For now, it's a feature: you can throw the container away and start fresh at any time.

## Two `make` targets

Typing those commands gets old. Add these to your `Makefile`, with a real Tab before each command:

```makefile
docker-build:
	docker build -t tasktrail .

docker-run:
	docker run --rm --name tasktrail-web -p 8000:8000 --env-file .env tasktrail
```

(Add them to `.PHONY:` if you have one.) You'll replace `docker-run` with something better when you reach Docker
Compose.

## Check the image holds no secrets

Make sure your `.env` didn't get in. List the files in the image, including hidden ones:

```
docker run --rm tasktrail ls -a /app
```

You should see `.venv`, `migrations`, `pyproject.toml`, `src` and `uv.lock`, and **no `.env`**. If `.env` is
there, stop, fix your `.dockerignore`, rebuild, and treat that `SECRET_KEY` as leaked, if the image was ever shared.
(Lesson 8.3 covers rotating it.)

## Clean up what you made

Containers and images use disk space, and old ones are easy to forget. When you've finished experimenting
with this lesson, remove what it created. (Nothing here touches your project: your `Dockerfile`, `.dockerignore`
and code stay exactly where they are. You can always rebuild the image with `make docker-build`, so cleaning up
is safe. It just means the next build starts from scratch and takes a minute or two.)

**1. See what exists.** Look at the containers, including stopped ones, and at the images:

```
docker ps -a
docker images
```

This lesson made one image, `tasktrail`, and one container, `tasktrail-web`. (The `docker run --rm ...` containers
removed themselves when they finished, thanks to `--rm`, so you may see none of those.)

**2. Stop and remove the containers.** If the app is still running in another terminal, stop it with `Ctrl+C`
there, or run:

```
docker stop tasktrail-web
docker rm tasktrail-web
```

If Docker says `No such container`, it's already gone, which is fine. To remove it even if it's running, in one step:

```
docker rm -f tasktrail-web
```

To catch **any** other container that was started from the `tasktrail` image, whatever its name:

**macOS (Terminal):**

```bash
docker rm -f $(docker ps -aq --filter ancestor=tasktrail)
```

**Windows (PowerShell):**

```powershell
docker ps -aq --filter ancestor=tasktrail | ForEach-Object { docker rm -f $_ }
```

If there are none, the macOS command prints a usage message, such as `"docker rm" requires at least 1 argument`. That's
harmless: it just means there was nothing to remove.

**3. Remove the image.** Containers must go first, because Docker won't delete an image that a container is using.
Then:

```
docker rmi tasktrail
```

**4. Remove the leftovers from rebuilding.** Every time you rebuilt after a change, the *previous* image lost its
name and became a "dangling" image, shown as `<none>`. Remove them all:

```
docker image prune
```

Docker asks you to confirm. Type `y`.

**5. Optional: free more space.** These aren't part of what you built, so only do them if you want the room:

```
docker rmi python:3.13-slim
docker builder prune
```

The first removes the Python base image, which will be downloaded again next time you build. The second clears
Docker's build cache, so the next build runs every step. Keep both if you're carrying straight on to Lesson 10.3,
since you'll rebuild soon.

**6. Check that it's clean.**

```
docker ps -a
docker images
docker system df
```

`docker ps -a` and `docker images` should no longer list `tasktrail` or `tasktrail-web`. `docker system df` shows how
much space Docker is using in total, so you can compare it with the figure before you cleaned up.

A word of caution about `docker container prune` and `docker system prune`: these remove **everything** that's
stopped or unused, not only what this lesson created. They're handy, but they'll also delete your stopped containers
from other projects, so name the things you want to remove, as above, unless you're sure.

## Update `CHANGELOG.md`, commit and tag

Before committing, review your commits since `checkpoint-09` with `git log checkpoint-09..HEAD --oneline` and
add a `## [checkpoint-10a]` section at the top of `CHANGELOG.md` summarizing the relevant changes (`Dockerfile`,
`.dockerignore`, and container build/run setup). Then commit everything, push `module-10`, and create and push
an annotated tag:

```
git status
git add .
git commit -m "Add a Dockerfile, .dockerignore, and checkpoint-10a changelog entry"
git push -u origin module-10
git tag -a checkpoint-10a -m "Module 10 (part 1): Dockerfile and .dockerignore for TaskTrail"
git push origin checkpoint-10a
```

Your pre-commit hooks run on the commit, as always. The tag marks the point where your image builds and
runs. (You'll finish the module on this same branch, and merge it in Lesson 10.7.)

## Try it

1. Do the lesson end to end, and commit and tag.
2. **Break the host.** In the Dockerfile's `CMD`, delete `"--host", "0.0.0.0",`. Rebuild, run, and visit
   <http://localhost:8000>. What happens in the browser? What does the log say it's listening on? Put it back.
3. **Break the cache.** Change the Dockerfile so it says `COPY . .` *before* the `uv sync` line (and copy the project
   in one go). Edit a template, and rebuild. What re-runs? Put it back.
4. Run `docker run --rm tasktrail whoami`. Then remove the `USER appuser` line, rebuild, and run it again. What's
   different? Put it back.
5. Remove `--env-file .env` from the run command. What error appears, and which lesson taught you to expect it?
6. Run `docker image ls tasktrail`. How big is the image? Look at `docker history tasktrail`. Which layer is the largest, and
   why?
7. In your own words: why is `COPY pyproject.toml uv.lock ./` separate from `COPY src ./src`?

## If something goes wrong

| What you see                                                                                                          | What it probably means                                                                                           | What to do                                                                                                                                                                                                                                                                                   |
|-----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Cannot connect to the Docker daemon`                                                                                 | Docker Desktop isn't running                                                                                     | Start it, and wait for "Engine running"                                                                                                                                                                                                                                                      |
| `failed to read dockerfile` / `no such file: Dockerfile`                                                              | The file is misnamed or in the wrong place                                                                       | It must be called exactly `Dockerfile`, with no extension, in the folder you build from                                                                                                                                                                                                      |
| `ERROR: No matching distribution found for uv==...`                                                                   | The version number is wrong                                                                                      | Use exactly what `uv --version` prints                                                                                                                                                                                                                                                       |
| `error: Unable to find lockfile at uv.lock`                                                                           | The lock file isn't in the build                                                                                 | Run `uv lock`, commit it, and check it isn't in `.dockerignore`                                                                                                                                                                                                                              |
| `error: The lockfile at uv.lock needs to be updated`                                                                  | `pyproject.toml` changed without re-locking                                                                      | Run `uv lock` (or `uv sync`) locally, and rebuild                                                                                                                                                                                                                                            |
| `Python ... does not satisfy requires-python`                                                                         | The base image's Python is too old                                                                               | Use the same minor version as `uv run python --version`                                                                                                                                                                                                                                      |
| `COPY failed: file not found` / `"/src": not found`                                                                   | The folder doesn't exist, or `.dockerignore` excludes it                                                         | Check the path in the Dockerfile and your project's folder names                                                                                                                                                                                                                             |
| `ModuleNotFoundError: No module named 'dotenv'` (or another package) when the container starts                        | The package isn't in the image: it was added as a **dev** dependency, or the image was built before it was added | Run `uv tree --no-dev --depth 1`. If the package is missing, `uv remove --dev <package>` then `uv add <package>`, commit, and rebuild. If it's listed, rebuild with `docker build --no-cache -t tasktrail .`. To see what the image really contains: `docker run --rm tasktrail uv pip list` |
| The same `ModuleNotFoundError`, but when you run on your laptop                                                       | You're running outside the project's environment                                                                 | Use `make run` or `uv run flask --app tasktrail run`, and run `uv sync` first                                                                                                                                                                                                                |
| `flask: executable file not found`                                                                                    | `PATH` doesn't include the virtual environment                                                                   | Check the `ENV PATH="/app/.venv/bin:$PATH"` line                                                                                                                                                                                                                                             |
| `Error: Could not locate a Flask application` or `ModuleNotFoundError: No module named 'tasktrail'`                   | Python can't find the package                                                                                    | Check `PYTHONPATH=/app/src` and `COPY src ./src`                                                                                                                                                                                                                                             |
| `RuntimeError: SECRET_KEY is not set`                                                                                 | The container didn't get your settings                                                                           | Run with `--env-file .env`, and check `.env` exists in the folder                                                                                                                                                                                                                            |
| The page won't load (`connection reset`, `empty reply`)                                                               | The app is listening on `127.0.0.1` inside                                                                       | Put `--host 0.0.0.0` back in `CMD`                                                                                                                                                                                                                                                           |
| `port is already allocated`                                                                                           | Something on your computer already uses 8000                                                                     | Stop your local `make run`, or an old container (`docker ps`)                                                                                                                                                                                                                                |
| `The container name "/tasktrail-web" is already in use`                                                               | An old container has that name                                                                                   | `docker rm -f tasktrail-web`                                                                                                                                                                                                                                                                 |
| `no such table: users`                                                                                                | The new container's database is empty                                                                            | Run `docker exec tasktrail-web flask --app tasktrail db upgrade`                                                                                                                                                                                                                             |
| `sqlite3.OperationalError: unable to open database file`                                                              | The app user can't write in `/app`                                                                               | Check the `chown -R appuser:appuser /app` line comes before `USER appuser`                                                                                                                                                                                                                   |
| `.env` appears in `ls -a /app`                                                                                        | `.dockerignore` isn't excluding it                                                                               | Fix `.dockerignore`, rebuild with `docker build --no-cache -t tasktrail .`, and rotate the key if it was shared                                                                                                                                                                              |
| Every build reinstalls the packages                                                                                   | The layer order is wrong, or `pyproject.toml` or `uv.lock` keeps changing                                        | Keep the two `COPY`s for dependencies first, and don't edit those files                                                                                                                                                                                                                      |
| `docker rmi tasktrail` says `conflict: unable to remove repository reference` or `image is being used by` a container | A container (even a stopped one) still uses the image                                                            | Remove it first: `docker rm -f tasktrail-web`, or the `ancestor=tasktrail` command from the clean-up section. Then try again                                                                                                                                                                 |
| `docker rm` says `No such container`                                                                                  | It was already removed (for example, by `--rm`)                                                                  | Nothing to do                                                                                                                                                                                                                                                                                |
| `docker exec` says `No such container`                                                                                | The app isn't running                                                                                            | Start it with `docker run ...` in the other terminal, and check `docker ps`                                                                                                                                                                                                                  |

## Check yourself

- What does a Dockerfile do? What does `FROM` mean?
- What's the difference between `RUN` and `CMD`?
- Why do `pyproject.toml` and `uv.lock` get copied *before* the source code?
- What does `.dockerignore` protect, and why must `.env` never be in an image?
- Why does the app need `--host 0.0.0.0` inside a container?
- What does `EXPOSE 8000` do, and what does it not do? What actually publishes a port?
- Why run as a non-root user?
- What did `docker exec` let you do, and what happened to ada when you recreated the container?
- Where does a container's environment get its `SECRET_KEY`, if not from the image?
- How do you remove a container, an image, and the dangling images left by rebuilds? Why must the container go first?

## What's next

Your image runs, but you ran it blind. What do you do when a container won't start, or starts and misbehaves?
In **Lesson 10.3** you'll learn to **read logs**, **open a shell** inside a container, and **bind-mount** your
code folder so edits show up without rebuilding. You'll also break the container on purpose, and diagnose it
from the logs.

| [← Previous: Lesson 01](01-container-concepts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-run-debug-and-inspect.md) |
|:--------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|
