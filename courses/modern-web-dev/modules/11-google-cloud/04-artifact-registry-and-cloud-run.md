| [← Previous: Lesson 03](03-iam-and-service-accounts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-cloud-sql-and-secret-manager.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|

# Module 11: Google Cloud foundations
## Lesson 04: Artifact Registry and Cloud Run

## What you'll learn

Two boxes from the diagram, in one lesson, because they work as a pair. **Artifact Registry** is where your container image is *stored*, and **Cloud Run** is where it *runs*. Between them they take the image you built in
Module 10 and turn it into a website with a web address.

By the end of this lesson you'll be able to:

- Explain what **Artifact Registry** is, and read an image path like `us-central1-docker.pkg.dev/my-project/tasktrail/web:v1`
- Explain what **Cloud Run** is, and what a **service**, a **revision** and an **instance** are
- Explain why Cloud Run can **scale to zero**, what that means for speed and for cost, and why the app must be **stateless**
- Say how Cloud Run decides which **port** to talk to, and why TaskTrail needs a setting for it
- Explain what "allow public access" really does, in terms of IAM
- Set sensible **limits** so a mistake can't run up a bill
- Know what Terraform will create for these two services in Module 12
- (Optional) Push your own TaskTrail image to Artifact Registry and run it on Cloud Run, then break it on purpose, fix it, and delete everything

Make sure you're on your `module-11` branch.

## Part 1: Artifact Registry

### What it is

In Module 10 your TaskTrail image lived on your laptop. A cloud service can't reach into your laptop, so the image has to be somewhere both of you can get at. That's what a **registry** is: a store for container images.
You used one already. `docker pull nginx` fetched an image from Docker Hub, a public registry.

**Artifact Registry** is Google Cloud's registry, and it lives *inside your project*. It's private by default, it's controlled by IAM (the roles from Lesson 11.3), and it sits right next to Cloud Build and Cloud Run, so images
move between them without leaving Google's network. It can also hold other package types, but we'll only store Docker images.

### Repositories and image paths

Inside Artifact Registry, you create **repositories**, and each has a **format** (ours is `docker`) and a **location** (a region, from Lesson 11.2). Images live in repositories. The full name of an image has a fixed shape:

```
REGION-docker.pkg.dev / PROJECT_ID / REPOSITORY / IMAGE : TAG
```

For example: `us-central1-docker.pkg.dev/my-project-123/tasktrail/web:v1`. Read it from left to right:

| Piece                   | Example                      | Meaning                                                  |
|-------------------------|------------------------------|----------------------------------------------------------|
| `REGION-docker.pkg.dev` | `us-central1-docker.pkg.dev` | The registry's address. It includes the region you chose |
| `PROJECT_ID`            | `my-project-123`             | Your project                                             |
| `REPOSITORY`            | `tasktrail`                  | The repository you created                               |
| `IMAGE`                 | `web`                        | The name of the image inside it                          |
| `TAG`                   | `v1`                         | A label for one version of the image                     |

That's the same idea as `nginx:latest` from Docker Hub, with the address spelled out in full.

### Tags: a warning

A **tag** is a movable label. `latest` is just a tag, and it can point at a different image tomorrow. That's convenient and risky. If a deploy says "use `latest`", you can't tell later *which* build was running. In Module 13 the build
will tag each image with the **Git commit** it came from, so every running version can be traced to the code that made it. Remember this: *tags for people, commit IDs for machines.*

### Who can push and pull

- **Pushing** an image needs a role such as **Artifact Registry Writer**. That's the build account's job (Lesson 11.3).
- **Pulling** an image needs a role such as **Artifact Registry Reader**. Cloud Run pulls the image when it starts a container. Within one project this normally works without extra steps. Google's documentation covers the permission if you ever need to pull from another project.

Your own laptop can push too, once Docker is told how to sign in to the registry. You'll see how in the optional exercise.

### Cost

Artifact Registry charges for the **storage** your images use, and for data leaving the region. Images are small compared with the database, and Google has a free allowance, but check the current pricing page. Old images are never deleted for you, so storage
creeps up if you leave them. Repositories can have **cleanup policies** that delete old images automatically, and we'll set one in Module 12.

## Part 2: Cloud Run

### What it is

**Cloud Run** runs a container for you and gives it a web address. You don't rent a server, install an operating system, patch it or keep it running. You say *"run this image"*, and Google works out where. It's the most hands-off
way to run something like TaskTrail.

Three words you'll hear all the time:

| Word         | Meaning                                                                                                                                                                        |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Service**  | The thing you deploy: "TaskTrail". It has a name, a region and a web address, and it holds the settings                                                                        |
| **Revision** | One version of a service. Every time you change the image or a setting, Cloud Run makes a **new revision** and sends traffic to it. Old revisions are kept, so you can go back |
| **Instance** | One running copy of a container. A service can have none, one or many instances, depending on how much traffic there is                                                        |

The relationship is: **a service has many revisions over time, and the live revision has zero or more instances running.**

### Scaling, including to zero

Cloud Run watches traffic and **starts and stops instances** to match it. More visitors, more instances. Fewer visitors, fewer. With no visitors, by default, **none at all**: it *scales to zero*.

That has two sides:

- **Good for cost.** An idle service isn't running, so you're not paying for it. Check Google's Cloud Run pricing page for how usage is measured, and for the free allowance.
- **Slower first request.** When nothing is running, the next visitor has to wait while Cloud Run starts a container. This is called a **cold start**, and for a small Flask app it's usually a second or two. You can avoid it by asking for a **minimum number of instances**, but a running
  instance costs money all the time, so we won't.

You can also set a **maximum number of instances**. It's a cheap, powerful safety setting. It caps how many copies can run, which caps your cost if something goes wrong (a traffic spike, or a bug that makes a request loop), and it limits how many connections can hit your database at once.
For the course we'll use a very low maximum.

### Statelessness

Because instances come and go, **anything written to an instance's own disk disappears** when it stops. Each instance is a fresh copy of the image. Two instances running side by side don't share files.

You've already met this: it's the Lesson 10.1 lesson about disposable containers. It's why TaskTrail's data must live in **Cloud SQL** and not in a SQLite file inside the container. And it's why the app needs `SECRET_KEY` from the environment, not from a file, so
that *every* instance signs sessions with the same key. If instances had different keys, a user's login could work on one and fail on another.

### The port

A web server inside a container listens on a **port**. Cloud Run needs to know which one. It passes the port to your container in an environment variable called `PORT`, and its default is **8080**. The container must listen on that port,
on all network interfaces (`0.0.0.0`, not just `localhost`).

TaskTrail doesn't read `PORT`. Its Dockerfile starts Flask on port **8000**, with `--host 0.0.0.0`. The host part is already right. For the port you have two choices: change the app to read `PORT`, or tell Cloud Run to use **8000**. We'll do the second. It's one
setting (`--port 8000` on the command line, a `container_port` in Terraform), and it leaves your Dockerfile alone. If you forget it, Cloud Run starts the container, can't reach it on 8080, and **the revision never becomes healthy**. You saw the same shape of problem in Lesson 10.3 with a wrong port mapping.

### Settings that come from outside

A service's configuration is part of the revision:

- **Environment variables**, like `TASKTRAIL_ENV=production`
- **Secrets**, taken from Secret Manager and handed to the app as environment variables (Lesson 11.5)
- **Connections**, such as a Cloud SQL instance (Lesson 11.5)
- **The service account** it runs as, which is `tasktrail-run` (Lesson 11.3)
- **Limits**: memory, CPU, minimum and maximum instances, and request time-outs

It's your `.env` file and your `compose.yaml` again, moved into the service.

### A public website

By default, a Cloud Run service is **private**. Nobody can call it unless they hold an identity with the **Cloud Run Invoker** role. Visitors to a website aren't signed in to Google, so a website needs to be public. "Allow public access" is simply an IAM binding: it gives the
Invoker role to **`allUsers`** (from Lesson 11.3).

Notice how small that is. `allUsers` gets the right to **call** the service and nothing else. They can't read your secrets, see your settings or change anything, because those are separate permissions on separate resources. Your *own* login, the one inside TaskTrail, is a different thing
again, and that's what protects each user's data. IAM controls whether the *request is allowed through the door*. Flask-Login decides *who is inside*.

Two cautions:

- **Public means public.** Anyone on the internet can send requests, including bots that scan new addresses. That's normal for a website, and it's the reason Modules 7 and 8 mattered.
- **Your organisation may forbid it.** Some company projects have a policy that blocks `allUsers`. If that happens you'll see an error mentioning an organisation policy. A personal project normally doesn't have this.

### The address

Cloud Run gives each service a secure address, something like `https://tasktrail-abc123xyz-uc.a.run.app`, and handles the certificate for you. Because TaskTrail's production settings turn on `SESSION_COOKIE_SECURE`, which only sends the login cookie over HTTPS,
this works as it should.

### A note about the web server

TaskTrail still starts with Flask's built-in development server, as in Module 10. That's fine for learning and for this lesson's demonstration, but it's **not meant for real traffic**. In Module 13 you'll switch to **Gunicorn**, a production server. For now, treat
what you deploy in this module as a test.

## What Terraform will create

In Module 12, these two services come out of a few small blocks of Terraform:

| Piece           | What Terraform will say                                                                                                                   |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| The repository  | One Artifact Registry repository, format Docker, in your region, with a cleanup policy                                                    |
| The service     | One Cloud Run service, running the `tasktrail` image as the `tasktrail-run` account, on port 8000, with a low maximum number of instances |
| The environment | `TASKTRAIL_ENV=production`, plus the secrets and the database connection from Lesson 11.5                                                 |
| Public access   | A binding giving `allUsers` the Invoker role                                                                                              |
| The APIs        | `artifactregistry.googleapis.com` and `run.googleapis.com`, switched on                                                                   |

You now know what each of those lines will mean.

## Optional: try it yourself

This is the optional hands-on for the lesson. Nothing later depends on it, but it's the best way to see a revision appear. You'll push your TaskTrail image from Module 10 to Artifact Registry, run it on Cloud Run,
break it on purpose, fix it, and delete everything afterwards.

**What it costs.** Storing one small image and running one service that scales to zero and is capped at one instance should cost very little, and may fall within Google's free allowances. Check the Artifact Registry and Cloud Run pricing pages first, and look at **Billing → Reports** a day later. The clean-up
at the end removes it all. Don't skip it.

**What it doesn't do.** The app won't have a database yet, so the home page should load but anything that needs the database will fail. That's expected. Lesson 11.5 is where the database arrives.

Before you start, you need your **project ID** and **region** from Lesson 11.2, and Docker Desktop running. Check:

```
gcloud config list
docker images tasktrail
```

If the `tasktrail` image isn't listed, rebuild it with `make docker-build`.

### 1. Switch on the two APIs

```
gcloud services enable artifactregistry.googleapis.com run.googleapis.com
```

Switching on an API is free. Add both to the table in `docs/gcp-setup.md`, as "enabled by hand while trying things out". Terraform will manage them in Module 12.

### 2. Create a repository

Replace `YOUR_REGION` with your region:

```
gcloud artifacts repositories create tasktrail \
  --repository-format=docker \
  --location=YOUR_REGION \
  --description="TaskTrail course images"
```

(PowerShell: a backtick `` ` `` at the end of each line instead of `\`, or write it on one line.) Check it exists:

```
gcloud artifacts repositories list
```

### 3. Let Docker sign in to the registry

```
gcloud auth configure-docker YOUR_REGION-docker.pkg.dev
```

It adds a small helper to Docker's settings, so that `docker push` uses your `gcloud` sign-in. It asks before changing anything. Say yes. There's no password to copy and nothing to store.

### 4. Build for the right processor

Cloud Run runs ordinary 64-bit Intel/AMD Linux (`linux/amd64`) containers. If you're on an **Apple silicon** Mac, Docker builds for your own `arm64` processor by default, and an image built that way **won't start on Cloud Run**. Build for the right target explicitly.
It's harmless on an Intel machine, so everyone can use the same command:

```
docker build --platform linux/amd64 -t YOUR_REGION-docker.pkg.dev/YOUR_PROJECT_ID/tasktrail/web:v1 .
```

Use your own region and project ID. The image name is the full path you learned above.

**A shortcut: a Makefile target.** That command is long, and you'll type it again in later modules. Add this to your `Makefile`, with a real Tab before each command line, not spaces:

```makefile
TAG ?= v1
IMAGE = $(REGION)-docker.pkg.dev/$(PROJECT)/tasktrail/web:$(TAG)

docker-build-amd64:
	$(if $(REGION),,$(error Set REGION and PROJECT, for example: make docker-build-amd64 REGION=us-central1 PROJECT=my-project-id))
	$(if $(PROJECT),,$(error Set REGION and PROJECT, for example: make docker-build-amd64 REGION=us-central1 PROJECT=my-project-id))
	docker build --platform linux/amd64 -t $(IMAGE) .
```

Run it by giving your own values on the command line:

```
make docker-build-amd64 REGION=YOUR_REGION PROJECT=YOUR_PROJECT_ID
```

What it does:

- **`--platform linux/amd64`** builds for the processor Cloud Run uses, whatever your own computer is.
- **`$(IMAGE)`** puts together the full image path from the pieces you learned above. `TAG` defaults to `v1`, and you can change it with `TAG=v2`.
- **The two `$(if ...)` lines** stop the build with a clear message if you forget `REGION` or `PROJECT`, instead of building an image with a broken name.
- **Why the values aren't written into the file:** your repository is public, and your project ID identifies your account (Lesson 11.2). Passing them on the command line keeps them out of the `Makefile`.

This target only *builds*. You still push with the `docker push` command in the next step. The image it makes has the same name you'd get from the longer command, so the rest of the lesson works unchanged.

### 5. Push it

```
docker push YOUR_REGION-docker.pkg.dev/YOUR_PROJECT_ID/tasktrail/web:v1
```

Then look at what's in the registry:

```
gcloud artifacts docker images list YOUR_REGION-docker.pkg.dev/YOUR_PROJECT_ID/tasktrail
```

You should see `web`, with its size and the time it was created. You can also see it in the console, under **Artifact Registry**.

### 6. Make a throwaway key

TaskTrail refuses to start in production without a `SECRET_KEY` (Lesson 8.3). For this test, make a one-off value that you'll never use again:

```
uv run python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output. It's only for this demonstration, and the clean-up will delete the service that holds it.

> **Why this is only OK for a demonstration.** Putting a secret on the command line leaves it in your shell history, and it's stored in the service's settings in plain view of anyone who can read them. For real, the key goes in **Secret Manager** and the service reads it from there. That's Lesson 11.5.

### 7. Deploy

Replace the region, project ID and key:

```
gcloud run deploy tasktrail \
  --image=YOUR_REGION-docker.pkg.dev/YOUR_PROJECT_ID/tasktrail/web:v1 \
  --region=YOUR_REGION \
  --port=8000 \
  --allow-unauthenticated \
  --max-instances=1 \
  --set-env-vars=TASKTRAIL_ENV=production,SECRET_KEY=PASTE_YOUR_THROWAWAY_KEY
```

What each setting does:

| Flag                      | Why                                                                                            |
|---------------------------|------------------------------------------------------------------------------------------------|
| `--port=8000`             | Cloud Run talks to port 8000 instead of the default 8080                                       |
| `--allow-unauthenticated` | Makes the service public: the `allUsers` binding from this lesson                              |
| `--max-instances=1`       | The safety cap                                                                                 |
| `--set-env-vars`          | `TASKTRAIL_ENV=production` picks the production settings, and `SECRET_KEY` satisfies the check |

`gcloud` may ask to confirm the region, or whether to allow unauthenticated access, so answer yes. A few moments later it prints a **Service URL**.

> **No `--service-account` flag?** Right. That means this test service runs as the project's *default* service account, which is the thing Lesson 11.3 told you not to rely on. It's acceptable for a throwaway test that you delete in a few minutes. The real service, in Module 12, will run as `tasktrail-run`.

Open the URL in your browser. The TaskTrail home page should appear, over `https`. If you want the address again later:

```
gcloud run services describe tasktrail --region=YOUR_REGION --format="value(status.url)"
```

Try registering an account. It should fail with an error, because the app has no database yet. Read what happened in the logs:

```
gcloud run services logs read tasktrail --region=YOUR_REGION --limit=30
```

The logs are the same ones you'd get from `docker logs`. This is the *read the logs first* habit again, on the cloud.

### 8. Break it on purpose

Redeploy with the wrong port, to see what a revision that never becomes healthy looks like:

```
gcloud run deploy tasktrail \
  --image=YOUR_REGION-docker.pkg.dev/YOUR_PROJECT_ID/tasktrail/web:v1 \
  --region=YOUR_REGION \
  --port=8080
```

(You don't need to repeat the other settings. Cloud Run keeps them from the previous revision.) After a while it fails, with a message saying the container didn't start and listen on the expected port, and it prints a link to the logs. Open your service URL again: **it still works**, because the
failed revision never received traffic. The old revision keeps running. That's the safety net of revisions.

See both revisions:

```
gcloud run revisions list --service=tasktrail --region=YOUR_REGION
```

Then fix it by redeploying with `--port=8000`:

```
gcloud run deploy tasktrail \
  --image=YOUR_REGION-docker.pkg.dev/YOUR_PROJECT_ID/tasktrail/web:v1 \
  --region=YOUR_REGION \
  --port=8000
```

Run the `revisions list` command again. You now have several revisions, and one is serving traffic.

### 9. Clean up everything

Delete the service, then the image and repository, then the local copy of the image:

```
gcloud run services delete tasktrail --region=YOUR_REGION
gcloud artifacts repositories delete tasktrail --location=YOUR_REGION
docker rmi YOUR_REGION-docker.pkg.dev/YOUR_PROJECT_ID/tasktrail/web:v1
```

Answer yes to the confirmations. Deleting the repository deletes the images in it. Then check that they're gone:

```
gcloud run services list
gcloud artifacts repositories list
```

Both should show nothing. The throwaway `SECRET_KEY` went with the service, so there's nothing left to rotate.

Leave the two APIs enabled. They're free, and Terraform will want them. Your `tasktrail` image from Module 10 is untouched. Only the extra tag you added is removed.

## Write it down

Add to `docs/architecture.md` (from Lesson 11.1) a short section called **Image and service settings**, with the decisions from this lesson:

```markdown
## Image and service settings

- Images live in Artifact Registry, repository `tasktrail`, in my region
- Cloud Run listens on port 8000, so the service sets the port explicitly
- Public access: `allUsers` gets the Invoker role on this one service
- Maximum instances: 1 for the course, to limit cost
- Instances are stateless, so data lives in Cloud SQL and secrets come from the environment
- Images will be tagged with the Git commit, not `latest`
```

If you did the optional exercise, add a line saying what you saw when the wrong port failed.

Commit it:

```
git add docs
git commit -m "Record image and Cloud Run service decisions"
git push
```

## If something goes wrong

| What you see                                                                                | Likely cause                                                       | What to do                                                                                                                      |
|---------------------------------------------------------------------------------------------|--------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| `API [artifactregistry.googleapis.com] not enabled`                                         | The API isn't switched on                                          | `gcloud services enable artifactregistry.googleapis.com run.googleapis.com`                                                     |
| `docker push` says `denied` or `unauthorized`                                               | Docker isn't signed in to the registry                             | Run `gcloud auth configure-docker YOUR_REGION-docker.pkg.dev` again. Check the region matches the one in the image name         |
| `name unknown: Repository "tasktrail" not found`                                            | The repository doesn't exist, or the region or project ID is wrong | `gcloud artifacts repositories list`, and check the image path spelling                                                         |
| The image path looks wrong                                                                  | A piece is missing                                                 | It must be `REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG`. Compare yours piece by piece                                |
| `exec format error` in the logs, or the revision won't start                                | The image was built for `arm64` (Apple silicon)                    | Rebuild with `make docker-build-amd64 ...` (or `--platform linux/amd64`), push again, and redeploy                              |
| `Makefile:...: *** missing separator`                                                       | The recipe lines start with spaces instead of a Tab                | Replace the leading spaces with one real Tab                                                                                    |
| `*** Set REGION and PROJECT ...`                                                            | You ran the target without the two values                          | Add `REGION=... PROJECT=...` to the command                                                                                     |
| `Container failed to start and listen on the port defined by the PORT environment variable` | The port is wrong, or the server only listens on `localhost`       | Redeploy with `--port=8000`. Check the Dockerfile still has `--host 0.0.0.0`                                                    |
| The revision starts, then stops straight away                                               | The app crashed on startup                                         | `gcloud run services logs read tasktrail --region=YOUR_REGION`. A `SECRET_KEY is not set` message means the variable is missing |
| `Permission denied` on `run deploy`                                                         | You aren't signed in as the project's owner                        | `gcloud auth list`, `gcloud config list`                                                                                        |
| The page loads, but registering or logging in fails                                         | There's no database yet                                            | Expected. Lesson 11.5 adds one                                                                                                  |
| `403 Forbidden` when opening the URL                                                        | The service isn't public                                           | Redeploy with `--allow-unauthenticated`. If an organisation policy blocks it, you'll see an error saying so                     |
| The first request is slow                                                                   | A cold start                                                       | Normal when the service has scaled to zero. Don't pay for a minimum instance just for this                                      |
| I can't see the service in the console                                                      | The wrong project or region is selected                            | Check the project selector at the top of the console                                                                            |
| `gcloud run services delete` says the service isn't found                                   | It's already deleted, or the wrong region                          | `gcloud run services list --region=YOUR_REGION`                                                                                 |
| I'm worried I left something running                                                        | A forgotten service or repository                                  | `gcloud run services list` and `gcloud artifacts repositories list` should both be empty                                        |

## Check yourself

- What does Artifact Registry store, and why can't Cloud Run just use the image on your laptop?
- Read this path: `europe-west1-docker.pkg.dev/my-proj/tasktrail/web:v3`. What's each part?
- Why shouldn't a production deploy depend on the `latest` tag?
- What's the difference between a service, a revision and an instance?
- What happens to a file written to an instance's disk when the instance stops? What does that mean for the database?
- What is scaling to zero, and what are its two trade-offs?
- Why does TaskTrail need `--port=8000`? What happens if you forget it?
- What does "allow public access" really change in IAM? What can `allUsers` do, and what *can't* they do?
- Why does a failed revision not take your site down?
- Why do you cap the maximum number of instances?
- Why is it fine to put a throwaway `SECRET_KEY` on the command line today, but never for the real service?

## What's next

The app has somewhere to run, but nothing to remember with. In **Lesson 11.5** you'll meet **Cloud SQL**, Google's managed PostgreSQL, and **Secret Manager**, and see how the Cloud Run service reaches the database through the `/cloudsql` socket
without the database being exposed to the world. You'll also decide the instance size and cost, and learn why a small paid instance is a better plan than the free trial.

| [← Previous: Lesson 03](03-iam-and-service-accounts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-cloud-sql-and-secret-manager.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|
