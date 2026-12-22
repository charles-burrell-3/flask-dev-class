| [← Previous: Lesson 02](02-a-dockerfile-for-tasktrail.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-docker-compose.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------:|

# Module 10: Docker, Compose and PostgreSQL
## Lesson 03: Run, debug and inspect

## What you'll learn

Building an image is the easy half. The harder half is what you do when a container **won't start**, or starts and
**misbehaves**, and you can't just open an editor and look around, because the problem is inside a sealed box.

Docker gives you a small set of tools for that, and you'll use them for the rest of the module. In this lesson you'll:

- Read a container's **logs**, and follow them live
- Open a **shell** inside a running container, and inspect it
- **Break** containers on purpose in three different ways, and diagnose each from the clues
- Use a **bind mount**, so edits to your code show up inside a container without rebuilding
- Know when you *do* have to rebuild
- Clean up everything this lesson created

Make sure you're on your `module-10` branch, with Docker Desktop running. You need the `tasktrail` image from
Lesson 10.2. Check:

```
docker images tasktrail
```

If it's not listed (for example, because you cleaned up), rebuild it with `make docker-build`.

## Step 1: run it in the background

In Lesson 10.2 the app ran in your terminal, and the logs scrolled past in front of you. A real container usually
runs **detached** (`-d`, as in Lesson 10.1), in the background, so you need ways to look *in* on it:

```
docker run -d --name tasktrail-web -p 8000:8000 --env-file .env tasktrail
```

Docker prints a long ID, and gives you your terminal back. The app is running. Check:

```
docker ps
```

You should see `tasktrail-web`, with `Up` in the status, and `0.0.0.0:8000->8000/tcp` under `PORTS`. Open
<http://localhost:8000> to confirm it answers.

## Step 2: read the logs

```
docker logs tasktrail-web
```

This prints everything the app has written to its output: Flask's startup text, and a line for each page you've
loaded, like `"GET / HTTP/1.1" 200 -`. Everything the app prints (and everything that goes wrong) ends up here, which
is why **the log is the first place to look**.

A few useful options:

```
docker logs --tail 20 tasktrail-web
docker logs -t tasktrail-web
docker logs -f tasktrail-web
```

- `--tail 20` shows only the last 20 lines. That's handy when the log is long.
- `-t` adds a timestamp to each line.
- `-f` **follows** the log: new lines appear as they're written. Reload the page in your browser, and watch
  a new line arrive. Press `Ctrl+C` to stop following. That stops *you watching*. It doesn't stop the container.

(If you ever find the app seems to print nothing, remember that `PYTHONUNBUFFERED=1` in your Dockerfile exists
so that output arrives in the log straight away.)

## Step 3: look at the container from outside

A few commands show you the container's state without going inside:

```
docker ps
docker stats --no-stream
docker inspect tasktrail-web --format '{{.State.Status}}'
```

- `docker ps` lists running containers, with their ports.
- `docker stats --no-stream` prints one snapshot of how much CPU and memory each container is using.
- `docker inspect` dumps *everything* Docker knows about a container, as a large block of JSON. The `--format` option
  pulls out one piece: here, the status, which should say `running`.

Try plain `docker inspect tasktrail-web` once, and scroll through it. You'll find the image, the port mapping, the
mounts... and, under `Env`, **every environment variable the container was started with, including your
`SECRET_KEY`.** That's a reminder that a container's settings are readable by anyone who can run `docker inspect`
on your machine, so never paste its output into a chat, an issue or a forum post without removing the secrets.

## Step 4: get a shell inside

To look around from the inside, run a shell *in the running container* with `docker exec`:

```
docker exec -it tasktrail-web sh
```

(`-it` is "interactive, with a terminal", as in Lesson 10.1.) Your prompt changes, since you're now inside. Look
around:

```
pwd
ls
whoami
ls src/tasktrail
python --version
flask --app tasktrail routes
printenv TASKTRAIL_ENV
```

You'll see the layout you built in the Dockerfile: `/app` with `src`, `migrations` and `.venv`, running as `appuser`,
with your routes listed. Notice `printenv TASKTRAIL_ENV` prints one variable. Plain `env` would print them all,
including the secret. Type `exit` to leave. The container keeps running.

Anything you change in there only changes *this* container, as you learned in Lesson 10.1. A shell is for **looking**.
Changes to the app belong in your project, followed by a rebuild.

You can also run a single command without a shell. You did that in Lesson 10.2:

```
docker exec tasktrail-web flask --app tasktrail db upgrade
```

Do the migration and the seed now, so there's data to look at:

```
docker exec tasktrail-web flask --app tasktrail db upgrade
docker exec tasktrail-web flask --app tasktrail seed
```

## Step 5: break it on purpose

You'll meet these three failures eventually, and it's much better to meet them now, calmly, when you know exactly
what you did wrong. For each one, the pattern is the same:

1. Start the container *detached*, so you don't see the error directly, as you wouldn't on a server.
2. Run `docker ps`, and notice what's missing or wrong.
3. Run `docker ps -a`, and look at the status.
4. Run `docker logs <name>`, and find the line that tells you why.
5. **Write down** what failed, the log line that showed it, and how you'd fix it.

### Failure 1: a wrong command

Override the container's start command with one that names an app that doesn't exist. (Anything you put *after the image
name* replaces the `CMD` from the Dockerfile.)

```
docker run -d --name broken-cmd --env-file .env tasktrail flask --app nosuchapp run --host 0.0.0.0 --port 8000
docker ps
docker ps -a
docker logs broken-cmd
```

`docker ps` shows nothing for `broken-cmd`: it isn't running. `docker ps -a` shows it with a status like
`Exited (1)`, where the non-zero number means it **failed**. The log tells you why, with something like
`Error: Could not import 'nosuchapp'`. That's the whole diagnosis: a stopped container, an exit code, and an
error in the log.

### Failure 2: missing settings

Start a container without giving it your `.env` values:

```
docker run -d --name broken-env -p 8001:8000 tasktrail
docker ps -a
docker logs broken-env
```

(We use port 8001 so it doesn't clash with `tasktrail-web`.) It exits at once, and the log shows your own message from
Lesson 8.3: `RuntimeError: SECRET_KEY is not set`. This is the app being *deliberately* strict, so a missing secret stops
it from starting, instead of running insecurely. Notice how fast the log answered the question: this is why
the check was worth writing.

### Failure 3: the wrong port

This time the container starts perfectly, and is still unreachable:

```
docker run -d --name broken-port --env-file .env -p 8002:5000 tasktrail
docker ps
docker logs broken-port
```

`docker ps` says `Up`. Open <http://localhost:8002>, and the page doesn't load. Where's the clue? Compare two things:
the `PORTS` column says `0.0.0.0:8002->5000/tcp` (traffic to your 8002 goes to port **5000** inside), and the log says Flask is
listening on port **8000**. The two don't match: nothing is listening on 5000. Nothing crashed, so there's nothing in the log
that looks like an error. The bug is in *how you connected them*. Remember the format, `-p <your computer>:<the container>`,
and check the second number matches the port the app listens on.

### Write it down

Create `docs/docker-debugging.md`, and for each of the three failures, write a few lines:

```markdown
# Docker debugging notes

## Failure 1: wrong command
- **What failed:** the container exited straight away.
- **The log line:** ...
- **The fix:** ...
```

Fill in the other two in the same way, in your own words. Keeping notes like this is a habit that pays off, because
a year from now you'll meet the same error, and a three-line note beats an hour of searching.

## Step 6: let a stopped container teach you

One more tool. You can't `docker exec` into a container that has stopped, so what if the log isn't enough? Start a
**fresh** container from the same image, with a shell in place of the app:

```
docker run --rm -it --env-file .env tasktrail sh
```

Now you're in a container with the same files and settings as the one that failed, and you can try the failing command by
hand, and read its error directly:

```
flask --app tasktrail routes
exit
```

This is often the quickest way to work out *why* a container won't start. The `--rm` cleans the container up
when you leave.

## Step 7: a bind mount, to see your edits straight away

Every time you changed a template in Lesson 10.2, you had to rebuild the image to see it. That's slow for day-to-day
work. A **bind mount** attaches a folder from your computer *into* the container, so the container sees your
files as they are right now. Edit a file in your editor, and the container sees the change at once.

First, remove the old app container (the port's in use):

```
docker rm -f tasktrail-web
```

Now start a development container. **Pick the command for your system** (it differs in how it writes the current
folder):

**macOS (Terminal):**

```bash
docker run --rm --name tasktrail-dev -p 127.0.0.1:8000:8000 --env-file .env \
  -v "$(pwd)/src/tasktrail:/app/src/tasktrail:ro" \
  tasktrail flask --app tasktrail run --debug --host 0.0.0.0 --port 8000
```

**Windows (PowerShell):**

```powershell
docker run --rm --name tasktrail-dev -p 127.0.0.1:8000:8000 --env-file .env `
  -v "${PWD}/src/tasktrail:/app/src/tasktrail:ro" `
  tasktrail flask --app tasktrail run --debug --host 0.0.0.0 --port 8000
```

(The `\` on macOS and the backtick on Windows just continue the command onto the next line.) Four new things:

- **`-v "<folder on your computer>:<folder in the container>:ro"`** is the bind mount. Your `src/tasktrail` folder
  now appears at `/app/src/tasktrail`, *on top of* the copy baked into the image. `:ro` means **read-only**: the
  container can read your code but can't change it.
- **`--debug`** turns on Flask's debug mode: it restarts when Python files change, and reloads templates on every request.
- **`-p 127.0.0.1:8000:8000`** adds `127.0.0.1` in front, which means "publish this port only to **my own computer**", and not to
  everyone on my network. That matters, because debug mode includes an interactive debugger, and you must never expose that to
  other machines.
- The command after the image name **replaces** the image's normal `CMD`, to add `--debug`.

This container has a fresh empty database, so load it from another terminal:

```
docker exec tasktrail-dev flask --app tasktrail db upgrade
docker exec tasktrail-dev flask --app tasktrail seed
```

Open <http://localhost:8000>. Now the experiment. In your editor, change some text in `src/tasktrail/templates/home.html`,
**save**, and reload the browser. **The change appears, with no rebuild.** Now cause a mistake: put `{{ nonsense(` in the
template, save, and reload. Flask's debug page appears, with the error and the line. Fix it, and reload again.

Now press `Ctrl+C` in the terminal to stop the container. (It removes itself, thanks to `--rm`.)

### What a bind mount doesn't do

A bind mount only changes your *code*. It doesn't change what's installed in the image. If you add a package with
`uv add`, the container doesn't have it, and the app fails with `ModuleNotFoundError`, **until you rebuild**:

```
make docker-build
```

The same goes for changes to the `Dockerfile`, to `pyproject.toml`, and to `uv.lock`. A useful rule of thumb: **code
changes → bind mount, instant. Dependency or Dockerfile changes → rebuild.**

(And remember that this is a *development* convenience. The image you'll deploy has the code baked in, with no bind mount
and no debug mode.)

## Three more `make` targets

Add these to your `Makefile`, with a real Tab before each command, and to `.PHONY:` if you have one:

```makefile
docker-logs:
	docker logs -f tasktrail-web

docker-shell:
	docker exec -it tasktrail-web sh
```

For the bind-mount development container, add `docker-dev`. Use the form for your system (a Makefile line can't use the
macOS and Windows differences, so write the one you need, and, if you work on both, use the path form `$(CURDIR)`, which
make fills in for you):

```makefile
docker-dev:
	docker run --rm --name tasktrail-dev -p 127.0.0.1:8000:8000 --env-file .env -v "$(CURDIR)/src/tasktrail:/app/src/tasktrail:ro" tasktrail flask --app tasktrail run --debug --host 0.0.0.0 --port 8000
```

`$(CURDIR)` is a built-in `make` variable for the current folder, so the same line works on macOS and Windows. It
must all be on **one line** after the Tab.

## Clean up what you made

This lesson created several containers, and no new images. Remove the containers. First, look:

```
docker ps -a
```

You may see `tasktrail-web`, `broken-cmd`, `broken-env` and `broken-port`. (`tasktrail-dev` removed itself, and so did the
`--rm` shell containers.) Remove them all by name:

```
docker rm -f tasktrail-web broken-cmd broken-env broken-port
```

`-f` stops a running one and removes it in the same step. If one of the names doesn't exist, Docker says
`No such container` for that name, and carries on with the rest, which is harmless.

To remove **any** container that was started from the `tasktrail` image, whatever its name:

**macOS (Terminal):**

```bash
docker rm -f $(docker ps -aq --filter ancestor=tasktrail)
```

**Windows (PowerShell):**

```powershell
docker ps -aq --filter ancestor=tasktrail | ForEach-Object { docker rm -f $_ }
```

Then check that nothing's left:

```
docker ps -a
```

The `tasktrail` image is still there, and that's deliberate, because Lesson 10.4 uses it. If you're finished for the day
and want the space back, remove it with `docker rmi tasktrail`, and rebuild it later with `make docker-build`.

## Commit

```
git status
git add .
git commit -m "Add Docker debugging notes and make targets for logs, shell and dev"
git push
```

## Try it

1. Do the lesson end to end, and commit your debugging notes.
2. Follow the logs with `docker logs -f`, while you click around the app. Which log line appears when you log in? When you
   visit a page that doesn't exist? What status number does a `404` show?
3. Make a *fourth* failure up for yourself, and diagnose it. For example, run the container with a typo in the image name,
   or with `-e TASKTRAIL_ENV=nonsense` as well as `--env-file .env`. (Hint: you wrote the error message in Lesson 8.3.)
4. With the bind-mount container running, edit a Python file, such as a flash message in `auth.py`. Does the app restart
   itself? What does the log say?
5. Try the bind-mount command *without* `:ro`. What's the difference? Why do you think we used read-only?
6. Run `docker inspect tasktrail-web --format '{{.Config.Env}}'` while it's running. What do you see, and why is that a
   reason to be careful with the output?
7. In one sentence each: when do you use `docker logs`, `docker exec`, and `docker run ... sh`?

## If something goes wrong

| What you see                                                             | What it probably means                                                  | What to do                                                                                                      |
|--------------------------------------------------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| `docker logs` prints nothing                                             | The app hasn't printed anything, or the container just started          | Wait a moment and try again. Check the container is the right one with `docker ps -a`                           |
| `docker exec` says `container ... is not running`                        | The container exited                                                    | `docker ps -a`, then `docker logs <name>` to see why. Use `docker run --rm -it ... sh` to investigate           |
| `docker exec` says `No such container`                                   | A typo in the name, or it was removed                                   | `docker ps -a` to see the real names                                                                            |
| `exec: "bash": executable file not found`                                | The image has no `bash`                                                 | Use `sh`, as in the lesson                                                                                      |
| `the input device is not a TTY`                                          | `-it` was used where there's no real terminal (some editors or scripts) | Use a normal terminal window, or drop `-t`                                                                      |
| The `Exited (1)` container says nothing useful in the logs               | The error happened before the app printed anything                      | `docker run --rm -it --env-file .env tasktrail sh`, and run the command by hand                                 |
| `port is already allocated`                                              | Another container, or your own `make run`, is using the port            | `docker ps` to find it, then `docker rm -f <name>`, or use a different host port                                |
| The container is `Up`, but the page won't load                           | A port mismatch, or `--host` isn't `0.0.0.0`                            | Compare the `PORTS` column with the port in the log. The second number in `-p` must match                       |
| The bind-mounted edit doesn't show up                                    | The path in `-v` is wrong, so you mounted nothing (or an empty folder)  | Check the path is the real `src/tasktrail`. In the container: `docker exec tasktrail-dev ls /app/src/tasktrail` |
| `mounts denied` / `path ... is not shared from the host`                 | Docker Desktop isn't allowed to read that folder                        | In Docker Desktop's settings, under **Resources → File sharing**, add your projects folder                      |
| `invalid reference format` on Windows                                    | A line-continuation problem, or a stray space                           | Use the PowerShell form with backticks at the end of each line, with nothing after them                         |
| `unable to open database file` in dev mode                               | The app can't write its database                                        | Mount only `src/tasktrail` (as in the lesson), not all of `src`, and keep `:ro` on that folder only             |
| The debug page shows, and you can't leave                                | An unfixed error in a template or Python file                           | Fix the file, save, and reload. If the reloader is stuck, `Ctrl+C` and start the container again                |
| `ModuleNotFoundError` after `uv add`                                     | The image doesn't have the new package                                  | Rebuild with `make docker-build`, and run again                                                                 |
| `docker rm -f` prints `No such container` for some names                 | They weren't created, or already removed                                | Nothing to fix                                                                                                  |
| `docker rmi tasktrail` says the image is in use                          | A container still uses it                                               | Remove the containers first, as in the clean-up section                                                         |
| `make docker-dev` runs the wrong folder or fails to find `src/tasktrail` | The path or the variable is wrong                                       | Run it from the project root, and check the `$(CURDIR)` spelling                                                |

## Check yourself

- What's the first thing you do when a container won't start? What does `docker ps -a` tell you that `docker ps` doesn't?
- What does the exit code in `Exited (1)` mean? What would `Exited (0)` mean?
- What do `docker logs --tail 20` and `docker logs -f` do?
- What's the difference between `docker exec -it <name> sh` and `docker run --rm -it <image> sh`? When can you use each?
- Why is the container with the wrong port still `Up`, and where was the clue?
- What does a bind mount do? What does `:ro` mean?
- Why did we publish the debug container with `127.0.0.1:8000:8000`?
- When does a bind mount *not* help, and what do you have to do instead?
- Why must you be careful with the output of `docker inspect`?

## What's next

You can build, run, debug and inspect a single container. But TaskTrail is about to become *two*: the app and a database.
Typing a long `docker run` command for each one is a recipe for mistakes. In **Lesson 10.4** you'll describe the app in one
file, `compose.yaml`, with **Docker Compose**, start everything with a single command, and move the settings into
`.env` and `.env.example`.

| [← Previous: Lesson 02](02-a-dockerfile-for-tasktrail.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-docker-compose.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------:|
