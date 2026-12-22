| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-projects-billing-and-apis.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------------------:|

# Module 11: Google Cloud foundations
## Lesson 01: The big picture

## What you'll learn

Before you create anything on Google Cloud, you need a picture of where everything is going. This lesson is that picture. There's no installing and no
cloud account yet. It's one diagram, and a guided tour of it.

By the end of this lesson you'll be able to:

- Name each piece of TaskTrail's setup on Google Cloud, and say in one sentence what it does
- Trace a **request** from a user's browser to the database and back
- Trace a **deployment** from a `git push` to a new version running
- Explain why the running app has its own **service account**, and why secrets live in **Secret Manager** instead of in the image
- Match every piece to the thing you already know from your laptop setup (Docker Compose)
- Say which pieces you'll set up by hand in this module, and which Terraform will create in the next one

Start the module on its branch first, if you haven't (the commands are in the module overview):

```
git switch main
git pull
git switch -c module-11
```

## Why a diagram first

Cloud setups are made of many small services, and each one has its own page, its own words and its own settings. If you learn them one at a time without
a map, they're a pile of unrelated names. If you learn them with a map, each new service is just "the box that does *this* in the picture."

So we'll start with the whole thing, and then spend the rest of the module zooming into one box at a time.

## The picture

Here's TaskTrail on Google Cloud. Take a minute with it before you read on. Follow the arrows with your finger.

![TaskTrail's architecture on Google Cloud: a user's browser reaches a Cloud Run service, which talks to Cloud SQL and Secret Manager. A git push to GitHub triggers Cloud Build, which pushes an image to Artifact Registry and deploys it to Cloud Run.](../../images/architecture.png)

A few things to notice straight away:

- **There are two separate journeys.** One goes down the **right-hand side**: a user visits your site (arrows 1, 2 and 3). The other goes down the **left-hand side**: you ship a new version
  (arrows A, B, C and D). They only meet at one box, **Cloud Run**.
- **Everything inside the blue dashed line lives in one Google Cloud *project*.** GitHub and your users are outside it.
- **The app reaches the database through a built-in connection, not by typing an internet address and a password into a connection string.** Arrow 2 goes through Cloud Run's own plumbing, and IAM decides whether it's allowed. You'll see how in Lesson 11.5.
- **The app runs *as* a service account.** That's what the box around the Cloud Run service means. It has exactly the access it needs, and nothing else.

## The pieces

Here are all of them. The last column says which lesson covers each in depth.

| Piece                 | What it is, in plain words                                                                                       | You'll meet it in |
|-----------------------|------------------------------------------------------------------------------------------------------------------|-------------------|
| **Project**           | The container for everything else: your resources, your permissions and your bill all hang off a project         | 11.2              |
| **APIs**              | Every Google Cloud service has to be switched on in your project before you can use it                           | 11.2              |
| **Service account**   | An identity for *software* rather than a person. It's what the running app logs in as                            | 11.3              |
| **IAM**               | The system that decides who (or what) may do what. A **role** is a bundle of permissions you give to an identity | 11.3              |
| **Artifact Registry** | A private shelf for your container images, like Docker Hub, but yours                                            | 11.4              |
| **Cloud Run**         | Runs a container for you and gives it a web address. You don't manage any servers                                | 11.4              |
| **Cloud SQL**         | A PostgreSQL database that Google runs for you                                                                   | 11.5              |
| **Secret Manager**    | A locked store for passwords and keys, with access controlled by IAM                                             | 11.5              |
| **Cloud Build**       | Builds your image, pushes it and deploys it, on Google's machines, not yours                                     | 11.6              |
| **Trigger**           | The rule that says "when something is pushed to this branch, start a build"                                      | 11.6              |

Don't try to memorise this table. You'll be using each of these within a few lessons, and the diagram is here to come back to.

## Follow a request

Say someone opens your TaskTrail address and logs in. Here's what happens, by the numbers on the diagram:

1. **HTTPS request.** Their browser contacts your Cloud Run service. Cloud Run gives every service a secure (`https://`) address for free, so you don't have to set up certificates.
   If nobody has visited for a while, Cloud Run may have no container running, and it starts one. That's why the very first request after a quiet spell can be a little slow.
2. **Unix socket (`/cloudsql`).** Your Flask app needs its data, so it opens a connection to the database. It doesn't dial an address on the internet. Cloud Run provides a **socket**, a
   special file at `/cloudsql/...` inside the container, and the connection goes through that to Cloud SQL. Google checks that your service account is allowed to connect, and the
   connection is encrypted. We'll look at exactly how this is set up in Lesson 11.5.
3. **Secrets read at startup.** When a container starts, Cloud Run reads the secrets your app needs, `SECRET_KEY` and the database password, from Secret Manager, and hands them to the app
   as environment variables. They're the same two settings you've been keeping in `.env`.

Then Flask does what it has always done: checks the login, queries the database, renders a template, and sends the page back along the same path.

There's one question to hold on to: *who gave the app permission to do steps 2 and 3?* The answer is the **runtime service account**, and it's the next section.

## The app's own identity

On your laptop, TaskTrail connects to the database because you put the password in `.env`. In the cloud there is a second question: **is this software allowed to ask?**

Google Cloud answers it with identity. Every running service has a **service account**, a kind of username for software. Permissions (**roles**) are given to that account, not to the code.
For TaskTrail we'll make one dedicated account and give it exactly two roles:

- **Cloud SQL Client**: allowed to connect to Cloud SQL databases
- **Secret Manager Secret Accessor**: allowed to read secret values

That's the "box around the Cloud Run service" in the diagram. It follows a rule you'll see all through security: **least privilege**, meaning the smallest set of permissions that gets the job done.
If someone ever broke into the app, they'd find an account that can reach the database and read two secrets, and nothing more. It couldn't delete your project, create servers or read your billing.

## Follow a deployment

Now the other journey. You merge a change and it needs to reach your users:

- **A. Webhook.** When you push to GitHub, GitHub tells Cloud Build. The **trigger** checks whether this push matches its rule (for example, "the `main` branch") and, if so, starts a build.
- **B. Push image.** Cloud Build builds a container image from your Dockerfile, the one you wrote in Module 10, and pushes it to **Artifact Registry**.
- **C. Deploy new revision.** Cloud Build tells Cloud Run to use the new image. Cloud Run calls each deployed version a **revision**, and it starts routing traffic to the new one.
- **D. Image pulled.** The dashed arrow. Cloud Run fetches the image from Artifact Registry when it starts a container.

Notice that **nothing here involves your laptop**, except the `git push` at the start. The build happens on Google's machines, using your repository, so everyone gets the same result.

Notice, too, that Cloud Build needs permission to do arrows B and C, just like the app needs permission to do arrows 2 and 3. There are two identities involved, which is something we'll
look at properly in Lesson 11.3.

## It's your Docker Compose setup, moved

None of this is as foreign as it looks. In Module 10 you built the same shape on your own computer. Here's the translation:

| On your laptop (Module 10)                          | On Google Cloud                                                                          |
|-----------------------------------------------------|------------------------------------------------------------------------------------------|
| The `web` service in `compose.yaml`                 | The **Cloud Run** service                                                                |
| The `db` service running `postgres:16`              | **Cloud SQL** for PostgreSQL                                                             |
| The `db-data` volume                                | The disk Cloud SQL manages for you                                                       |
| `.env` holding `SECRET_KEY` and `POSTGRES_PASSWORD` | **Secret Manager** (plus ordinary environment variables for settings that aren't secret) |
| `docker build` on your laptop                       | **Cloud Build**                                                                          |
| The image sitting on your laptop                    | **Artifact Registry**                                                                    |
| `docker compose up` after a rebuild                 | A new Cloud Run **revision**                                                             |
| `http://localhost:8000`                             | An `https://...run.app` address                                                          |
| `@db:5432` in `DATABASE_URL`                        | The `/cloudsql/...` socket                                                               |
| `docker compose logs`                               | **Cloud Logging**, which Cloud Run sends your app's output to automatically              |

That last row is good news for debugging: the habit you built in Lesson 10.3, *read the logs first*, still works.

The only change to TaskTrail itself is the `DATABASE_URL`. Your code, blueprints, `create_app()` and Dockerfile stay as they are. That's the payoff for keeping settings out of the code in Module 8.

## What's *not* in the picture

This diagram is deliberately small. Real systems usually have more, and you should know what we left out, so you don't think it's missing by accident:

- **A custom domain name** such as `tasktrail.example.com`. Cloud Run's own address is enough for the course.
- **A load balancer, a CDN or a firewall.** Cloud Run handles the basics for us.
- **A private network (VPC).** The default public-address setup, using the socket, is simpler and fine at this size.
- **Monitoring and alerts.** Logs are included, but we won't set up dashboards.
- **Running database migrations.** This is a real gap. Your app expects `flask db upgrade` to have been run against the database, and the diagram doesn't show who runs it. We'll answer that
  in Module 13, when we deploy.

## What you set up by hand, and what Terraform creates

Look at the colours in the diagram:

- **Yellow** is set up **by hand, in this module**. The **GitHub connection** is a consent screen on GitHub's website, so a script can't click it for you. The **project** itself, billing and
  the first few APIs also have to exist before Terraform can begin, although they aren't drawn as boxes.
- **Blue** is **created by Terraform in Module 12**. That's nearly everything: the registry, the database, the secrets, the Cloud Run service, the service accounts and the trigger.

So the plan for this module is *learn what each blue box is, and do the few yellow things.* The overview has the full list of manual steps.

## Try it

Do these on paper, or in a text file. Don't look back at the diagram unless you get stuck.

1. **Draw it from memory.** Sketch the ten pieces and the arrows between them. Don't worry about neatness. Then compare it with the picture and note what you forgot. The two
   journeys are the thing to get right.
2. **What breaks?** For each of these, say which arrow or box is affected, and what a user or you would notice:
   1. The database password in Secret Manager is wrong.
   2. The runtime service account is missing the Cloud SQL Client role.
   3. Someone pushes a change that has a typo in `Dockerfile`.
   4. Cloud Build can build the image but isn't allowed to deploy it.
   5. The Cloud Run service is told to listen on port 8080, but your container listens on 8000.
3. **Where would it go?** TaskTrail gets a new feature that sends email reminders. Where would its API key be kept, and which identity would need permission to read it?

The answers are just below, so cover them up and try first.

### Answers

**What breaks?**

| # | What goes wrong                   | Where                         | What you'd notice                                                                                                                                           |
|---|-----------------------------------|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 | Wrong database password           | Arrow 2 (and arrow 3's value) | The site loads, but pages that use the database fail with an authentication error in the logs                                                               |
| 2 | Missing **Cloud SQL Client** role | Arrow 2                       | The container starts, but connecting to the database is refused as a permissions error                                                                      |
| 3 | Typo in `Dockerfile`              | Arrow B                       | The build fails in Cloud Build. Nothing is deployed, so users still see the *previous* revision, which is the safe outcome                                  |
| 4 | Not allowed to deploy             | Arrow C                       | The build succeeds and the image reaches the registry, but no new revision appears. The old version keeps running                                           |
| 5 | Port mismatch                     | Arrow 1                       | Cloud Run starts the container but can't reach your app, so the new revision never becomes healthy. This is the cloud version of Lesson 10.3's "wrong port" |

**Where would it go?** In **Secret Manager**, as a new secret. The **runtime service account** would need permission to read it (the Secret Accessor role, on that secret). The
key never goes in the image, in Git or in `.env.example`.

## Save the diagram in your project

Your project should explain itself to the next person who opens it, who may be you in six months. Put the diagram and a few sentences about it into the repository.

First, copy the picture. It came with the course files, in the `images` folder next to this lesson. Create a `docs` folder if you don't already have one (you made it in Lesson 10.3), then copy the file in.
Replace the path below with where you keep the course files.

**macOS:**

```
mkdir -p docs
cp "<path to course>/12-module-11-google-cloud/images/architecture.png" docs/architecture.png
```

**Windows (PowerShell):**

```
New-Item -ItemType Directory -Force docs
Copy-Item "<path to course>\12-module-11-google-cloud\images\architecture.png" docs\architecture.png
```

Then create `docs/architecture.md`. Write it in your own words, because explaining it is how you learn it. Here's a skeleton:

```markdown
# TaskTrail architecture

![TaskTrail on Google Cloud](architecture.png)

## How a request flows

1. ...
2. ...
3. ...

## How a deployment flows

A. ...
B. ...
C. ...
D. ...

## The pieces

- **Cloud Run**: ...
- **Cloud SQL**: ...
- **Secret Manager**: ...
- **Artifact Registry**: ...
- **Cloud Build**: ...
- **Runtime service account**: ...

## Decisions

- Why the app has its own service account: ...
- Why secrets are not in the image: ...
```

Fill in every `...` with a sentence of your own. If a line is hard to write, that's a sign to reread the matching section above.

## Commit

```
git add docs
git commit -m "Add an architecture overview for the Google Cloud deployment"
git push -u origin module-11
```

## If something goes wrong

| What you see                                       | Likely cause                          | What to do                                                                                                                                          |
|----------------------------------------------------|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| The diagram doesn't appear in your Markdown viewer | The image path is wrong               | In `docs/architecture.md` the path is just `architecture.png`, because the file sits next to it. In this lesson file it's `images/architecture.png` |
| The image is too small to read                     | A small preview                       | Open `architecture.png` directly, or zoom in. It's drawn at a high resolution                                                                       |
| `cp` or `Copy-Item` says no such file              | The path to the course files is wrong | Find the `images` folder next to this lesson, and check the spelling and the quotes around the path                                                 |
| `fatal: A branch named 'module-11' already exists` | You started the branch earlier        | `git switch module-11`                                                                                                                              |
| `git push` says there's no upstream branch         | First push of this branch             | Use `git push -u origin module-11` as shown above                                                                                                   |
| Too many unfamiliar words                          | Normal at this stage                  | Use the pieces table as a glossary, and carry on. Each term gets its own lesson                                                                     |
| "Why not just use a virtual machine?"              | A fair question                       | You could, but you'd then manage the operating system, updates and scaling yourself. Cloud Run and Cloud SQL take that work away                    |

## Check yourself

- What's the name for the "folder" that holds all your Google Cloud resources, permissions and billing?
- Which two journeys does the diagram show, and where do they meet?
- How does the app reach the database? What decides whether it's allowed to?
- What does the runtime service account allow the app to do? What *can't* it do, and why is that a good thing?
- Why are the database password and `SECRET_KEY` in Secret Manager instead of the image?
- If a build fails, do your users see an outage? Why or why not?
- Which row of the Compose translation table did you find most surprising?
- Which parts will you set up by hand in this module, and why can't Terraform do them?

## What's next

In **Lesson 11.2** you start building. You'll create your Google Cloud **project**, link **billing**, and set a **budget alert** so a mistake can't turn into a surprise
bill. Then you'll install the **`gcloud`** command-line tool, sign in, and enable the handful of **APIs** that Terraform needs to get started.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-projects-billing-and-apis.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------------------:|
