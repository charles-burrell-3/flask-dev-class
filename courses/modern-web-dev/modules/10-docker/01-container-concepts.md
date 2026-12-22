| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-a-dockerfile-for-tasktrail.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------------:|

# Module 10: Docker, Compose and PostgreSQL
## Lesson 01: Container concepts

## What you'll learn

Every developer eventually says it: *"But it works on my machine!"* Your machine has a particular Python,
particular packages and particular settings, and the machine you're deploying to has different ones.
Docker removes the difference by shipping **the whole environment together with the app**.

In this lesson you'll install Docker Desktop and run a few containers, without touching TaskTrail at all.
(The next lesson packages the app.) Playing with small, simple containers first makes everything after
this much easier to follow.

By the end of this lesson you'll be able to:

- Explain **image**, **container**, **registry**, **layer** and **volume**
- Install Docker Desktop, and check that it works
- Run a container, open a web page it serves, then stop and remove it
- List images and containers, and read a container's logs
- Show that a container is **disposable**: what happens inside stays inside

You don't need your `module-10` branch for this lesson, because there's no code to commit. (Create it now,
though, as the overview says, so it's ready for Lesson 10.2.)

## The big ideas

Docker has a handful of words. Learn them now, and the rest of the module reads easily.

- An **image** is a frozen, read-only package: an operating system's files (a very small one), plus the
  software you need, plus your app. Think of it as a **recipe**, or a **snapshot**. You don't run an image. You
  start containers *from* it.
- A **container** is a running instance of an image. Think of it as a **meal made from the recipe**. You can
  start many containers from one image, and each one is separate. A container is also a *process* on your
  computer, and not a whole second computer. That's why containers start in a second, where a virtual
  machine takes minutes.
- A **registry** is a place that stores images. **Docker Hub** is the big public one. When you ask for an
  image you don't have, Docker **pulls** it from there.
- **Layers.** An image is built as a stack of layers, one for each step in its recipe. Docker remembers
  each layer, so if you change only the top step, it rebuilds only that one. This is why your Dockerfile
  in Lesson 10.2 puts things in a particular order.
- A **volume** is storage that lives *outside* a container, and survives it. You'll need one for the
  database in Lesson 10.5.

And the most important fact: **containers are disposable.** Anything written *inside* a container is
gone when the container is removed. You'll see that for yourself in Step 5.

## Step 1: install Docker Desktop

**Docker Desktop** is the app that runs Docker on a Mac or Windows PC. It includes the `docker`
command, Docker Compose (Lesson 10.4), and an engine that runs your containers.

**macOS (Terminal):**

```bash
brew install --cask docker-desktop
```

(Older Homebrew releases call this cask `docker`. If the command says it can't find
`docker-desktop`, run `brew info docker-desktop` to check the current name.)

**Windows (PowerShell, as Administrator):**

```powershell
choco install docker-desktop -y
```

(Open PowerShell with **Run as administrator**, as you did for Chocolatey in Module 0.) If the installer asks you to
**restart**, do so.

## Step 2: launch it, and wait

Installing isn't enough. Docker Desktop is a program that has to be **running** for the `docker` command
to work.

1. Open **Docker Desktop**: from **Applications** on a Mac, or the **Start menu** on Windows.
2. Accept the terms if you're asked, and approve any password or permission prompt. On Windows it may ask
   to set up or update **WSL 2**, a Linux layer that Docker uses behind the scenes. Say yes, and restart if it asks. You'll
   never need to open it. You'll keep using PowerShell.
3. You can skip signing in, if it offers.
4. **Wait** until Docker Desktop shows that the engine is running. On a Mac, the whale icon in the menu bar stops
   animating. On Windows, the whale in the system tray does the same, and the window says **Engine running** at
   the bottom left. The first start can take a couple of minutes.

(Docker's licence terms for Docker Desktop depend on who you are and what it's used for. Personal use and
learning are covered by the free tier. If you're using it for your employer, check Docker's current terms.)

Now open a **new** terminal window, and check:

```
docker --version
docker compose version
docker info
```

You should see two version numbers, and then a long block of information from `docker info`. If `docker info`
says it **can't connect to the Docker daemon**, Docker Desktop isn't running yet. Go back to the end of Step 2, and wait.

## Step 3: your first container

```
docker run hello-world
```

You should see something like:

```
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
...
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.
...
```

That one command did four things, and they explain Docker:

1. Docker **looked for the image** `hello-world` on your computer, and didn't find it (`Unable to find image ... locally`).
2. It **pulled** the image from the registry, Docker Hub. This is the one step that needs the internet.
3. It **created a container** from the image, and started it.
4. The program inside printed its message, and **finished**. The container stopped.

Run the same command again:

```
docker run hello-world
```

This time there's no "Unable to find image", and no download. The image is already on your computer, so it
starts at once. That's the registry and the local copy, in action.

## Step 4: look around

Docker has commands to list what you've got. Try each:

```
docker images
```

This lists the **images** on your computer, with `hello-world` among them. Now the containers:

```
docker ps
```

`docker ps` lists *running* containers, and right now there are none, because `hello-world` already finished. To
include the stopped ones, add `-a` (for "all"):

```
docker ps -a
```

You'll see two entries for `hello-world`, one for each time you ran it, with a status such as `Exited (0)`.
(An exit code of `0` means "finished without errors".) Each has a randomly generated name, like
`quirky_ride`. Stopped containers pile up, so let's tidy. Use a name or an ID from the list:

```
docker rm quirky_ride
```

(Put your own container's name in.) To remove **all** stopped containers at once:

```
docker container prune
```

Docker asks you to confirm. Type `y`. Check `docker ps -a` again. It should be empty.

## Step 5: a container that stays running

`hello-world` says hello and quits. Real services, like a web server, keep running. Start one:

```
docker run -d --name web -p 8080:80 nginx
```

`nginx` is a popular web server. Each part of that command matters, and you'll see them again in this
module:

| Part         | What it means                                                                                                 |
|--------------|---------------------------------------------------------------------------------------------------------------|
| `docker run` | Create a container from an image, and start it                                                                |
| `-d`         | **Detached**: run in the background, and give me my terminal back                                             |
| `--name web` | Call the container `web`, instead of a random name                                                            |
| `-p 8080:80` | **Publish a port**: send traffic arriving at port **8080 on my computer** to port **80 inside the container** |
| `nginx`      | The image to use                                                                                              |

The port mapping is the idea to hold on to. The container has its own private network, and nothing outside
can reach it unless you publish a port. The format is always `-p <your computer>:<the container>`, and
nginx listens on 80 inside. We use 8080 on your side, because you'll want 8000 for TaskTrail later.

The first time, Docker **pulls** `nginx`. Watch the output: you'll see several lines, each finishing with
`Pull complete`. Those are the **layers**.

Now open <http://localhost:8080> in your browser. You should see **Welcome to nginx!** A web server you
never installed is answering from inside a container.

(On Windows, you may see a firewall prompt about Docker. Allow access for private networks.)

Look at it from Docker's side:

```
docker ps
```

Now `web` is listed, with a `PORTS` column that reads something like `0.0.0.0:8080->80/tcp`. That's the mapping, written out.
Reload the page in your browser once or twice, and then read the container's log:

```
docker logs web
```

Each of your page loads appears as a line in the log, with the address it came from, the page requested and
the response. That's `docker logs`: it shows what the program inside is printing. You'll use it constantly
from now on, because **the log is the first place to look when something's wrong**.

Now stop it, and remove it:

```
docker stop web
docker rm web
```

Reload <http://localhost:8080>. The page no longer loads, because nothing's listening any more. The *image* is
still on your computer (`docker images` will show `nginx`), so you could start the container again in a second.

## Step 6: containers are disposable

Now the most important lesson of the module. Start a container that gives you a **shell**, so you can type
commands inside it. We'll use `alpine`, a tiny Linux image:

```
docker run -it --rm alpine sh
```

The new flags: `-it` connects your keyboard to the container (**i**nteractive, with a **t**erminal), and `--rm`
means "remove this container automatically when it exits". The prompt changes to something like `/ #`, which
means you're now *inside the container*. Make a file, and read it back:

```
echo "remember me" > /note.txt
cat /note.txt
exit
```

It printed `remember me`, and then `exit` left the container, which stopped and, because of `--rm`, was
removed. Now start a **new** container from the same image, and look for the file:

```
docker run --rm alpine ls /note.txt
```

You'll get an error like `ls: /note.txt: No such file or directory`. The file is gone. The second container
was made fresh from the image, and the image never had that file.

This is why **containers are disposable**, and it has a big consequence for TaskTrail: if the app's database
file lived inside a container, you'd lose all your data every time you recreated it. That's why the database
will go in a **volume** (Lesson 10.5), and why we'll move to a database server.

## Clean up

You can leave images on your computer, but it's good to know how to look and tidy:

```
docker ps -a
docker images
docker image rm hello-world
```

Nothing here is in danger, since you can always pull an image again. Docker Desktop also shows the same
information in its window, under **Containers** and **Images**, if you prefer clicking.

## Try it

1. Do the lesson end to end.
2. Run `docker run hello-world` a third time. What's different about the output the second time, compared
   with the first?
3. Start nginx again with a *different* port: `-p 9090:80`. Open <http://localhost:9090>. Then try to start a
   *second* nginx on the same port 9090 at the same time. Read the error. What's the cure?
4. Start nginx *without* `--name`. What name did Docker give it? Stop and remove it using that name.
5. Use `docker run -d --name web -p 8080:80 nginx`, then run `docker exec -it web sh`. That gives you a shell *inside*
   the running container. Look around with `ls /usr/share/nginx/html`, then `exit`. (You'll use `exec` for real in
   Lesson 10.3.) Stop and remove the container.
6. In your own words, in two sentences: what's the difference between an image and a container?

## If something goes wrong

| What you see                                                                                      | What it probably means                               | What to do                                                                                                                                      |
|---------------------------------------------------------------------------------------------------|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `docker: command not found` (or "is not recognized")                                              | The install didn't finish, or the terminal is old    | Open a **new** terminal. On Windows, restart. If it's still missing, reinstall                                                                  |
| `Cannot connect to the Docker daemon` / `error during connect` / `pipe/dockerDesktopLinuxEngine`  | Docker Desktop isn't running                         | Launch Docker Desktop, and wait for "Engine running". Then try again                                                                            |
| `brew: Error: Cask 'docker-desktop' is unavailable`                                               | The cask has a different name in your Homebrew       | `brew update`, then `brew info docker-desktop`. Older releases use `docker`                                                                     |
| `choco` says you need administrator rights                                                        | PowerShell isn't elevated                            | Reopen PowerShell with **Run as administrator**                                                                                                 |
| Docker Desktop says **WSL 2** or **virtualization** is missing                                    | Virtualization is off, or WSL isn't installed        | Accept the prompt to install WSL 2, and restart. If it still complains, turn on virtualization in your computer's firmware (BIOS/UEFI) settings |
| Docker Desktop is stuck on "Starting"                                                             | A slow first launch, or a stuck engine               | Wait a few minutes. Then use **Restart** in the Docker Desktop menu, or restart your computer                                                   |
| `Unable to find image ... locally`, then it downloads                                             | That's normal                                        | Nothing to fix. It's the first-time pull                                                                                                        |
| `error pulling image` / `TLS handshake timeout` / `no such host`                                  | No internet, or a network or VPN blocking Docker Hub | Check your connection. Try without the VPN. Try again, since pulls can fail briefly                                                             |
| `toomanyrequests` on pull                                                                         | Docker Hub's limit for anonymous downloads           | Wait a while, or sign in to Docker Desktop with a free account                                                                                  |
| `port is already allocated` / `address already in use`                                            | Something is already using port 8080                 | Stop the other thing, or use another port, such as `-p 9090:80`                                                                                 |
| `The container name "/web" is already in use`                                                     | A container called `web` exists, even a stopped one  | `docker rm web` (or `docker rm -f web` if it's running), then run it again                                                                      |
| The page at `localhost:8080` doesn't load                                                         | The container isn't running, or the port is wrong    | `docker ps` should show `8080->80`. If the container isn't listed, run `docker ps -a` and `docker logs web`                                     |
| `WARNING: The requested image's platform (linux/amd64) does not match...` on an Apple silicon Mac | The image was built for another processor            | A warning only, and it still runs. Ignore it for now                                                                                            |
| `no space left on device`                                                                         | Docker's storage is full                             | `docker system prune` (it asks first), or raise the disk limit in Docker Desktop's settings                                                     |
| `docker ps` shows nothing, but you expected a container                                           | It exited                                            | `docker ps -a`, then `docker logs <name>` to see why                                                                                            |

## Check yourself

- What's the difference between an image and a container? Which one do you *run*?
- What's a registry? What did Docker do when you ran `hello-world` for the first time?
- What does `-p 8080:80` mean? Which number is on your computer, and which is inside the container?
- What do `-d`, `--name` and `--rm` do?
- What's the difference between `docker ps` and `docker ps -a`?
- Why is `docker logs` the first thing to try when a container misbehaves?
- What happened to `/note.txt`, and what does that tell you about where a database should live?
- Why is a container usually much quicker to start than a virtual machine?

## What's next

You can run other people's containers. Now it's time to build one of your own. In **Lesson 10.2** you'll write
a **Dockerfile**: a short recipe that tells Docker how to build an image of TaskTrail, starting from a
Python image, installing your dependencies with `uv`, and copying in your code. You'll build it, run it, and see
TaskTrail answering on port 8000 from inside a container.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-a-dockerfile-for-tasktrail.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------------:|
