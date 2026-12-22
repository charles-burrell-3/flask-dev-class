# Module 11: Google Cloud foundations

## Welcome to Module 11

TaskTrail runs on your laptop, in containers, against a real PostgreSQL database. The next step is the one that makes it *yours to share*: putting it on the internet, on
**Google Cloud**, where anyone with the address can use it.

You could click your way through Google Cloud's web console and have something running in an hour. But a setup made by clicking is a setup nobody can repeat, review or undo,
and that's the problem **Terraform** (the next module) solves. Terraform will build almost everything for you from a file you can read and keep in Git.

So this module has two jobs:

1. **Teach you what the pieces are.** Before you describe a Cloud SQL database or a Cloud Run service in Terraform, you need to know what they are, what they cost, and how they
   fit together. That's the *concepts* half.
2. **Do the few things that can't be automated.** A tool can't create your Google account, add your credit card, or click "Authorize" on GitHub. Terraform also needs a project, a login and a
   place to keep its notes before it can start. That's the *manual setup* half, and it's short.

Almost everything else, including the database, the container registry, the secrets, the service and the build pipeline, you'll leave for Terraform to create in Module 12. This
module is where you learn what you're asking it for.

## Before you start: the practical bits

Google Cloud isn't free to use the way your laptop is. Read this section carefully, because it's the one that protects your wallet.

- **You need a Google account and a payment method.** A project can't use most services without a **billing account** attached, and that needs a card. Google has offered credit to new accounts, and
  some services have free allowances, but terms change. Check the current offer on Google's site rather than relying on this course.
- **Some of what we'll build costs money while it exists.** The main one is **Cloud SQL**, the managed PostgreSQL database, which is billed for as long as the instance is running, whether anyone is
  using it or not. Cloud Run, Secret Manager and Artifact Registry are cheap at this scale and some have free allowances, but check the current pricing pages. Lesson 11.2 sets up a **budget
  alert** before anything is created, and Module 12 ends with `terraform destroy`, which removes everything again.
- **Cloud SQL's free trial isn't the answer.** It exists, but it is restricted (a single instance, in a new project, for 30 days, not intended for real use, and it stops when the trial ends). We'll
  explain why in Lesson 11.5 and plan around a small paid instance instead, switched off when you're not using it.
- **Treat the project as disposable.** We'll use a dedicated project just for this course, so you can delete the whole project at the end, and be sure nothing is left running.

## What you'll be able to do

By the end of this module you'll be able to:

- Draw, and explain, the architecture of TaskTrail on Google Cloud, and trace a request and a deployment through it
- Explain what a Google Cloud **project**, a **billing account** and an **API** are, and enable APIs
- Explain **IAM**: principals, roles, permissions, and why services get their own **service accounts** with only the access they need
- Describe **Artifact Registry**, **Cloud Run**, **Cloud SQL**, **Secret Manager** and **Cloud Build**, what each does, and how they connect
- Explain how a Cloud Run container reaches a Cloud SQL database, without the database being open to the internet
- Explain how secrets are stored and handed to a running service, and why they never go in the image or in Git
- Explain how a push to GitHub can build and deploy the app automatically (a Cloud Build **trigger**)
- Create a Google Cloud project, set a budget alert, and install and sign in to the `gcloud` command-line tool
- Connect Cloud Build to your GitHub repository, the one step Terraform can't do for you
- Prepare a place for Terraform to keep its state, and list everything that is set up before Terraform runs
- Try each service safely by hand, on a small scale, and clean up after yourself (optional)

## The lessons

| Lesson | Topic                                                                              | You'll install              |
|--------|------------------------------------------------------------------------------------|-----------------------------|
| 01     | [The big picture: TaskTrail's architecture on Google Cloud](01-the-big-picture.md) | Nothing                     |
| 02     | [Projects, billing and APIs (manual setup)](02-projects-billing-and-apis.md)       | Google Cloud CLI (`gcloud`) |
| 03     | [IAM and service accounts](03-iam-and-service-accounts.md)                         | Nothing                     |
| 04     | [Artifact Registry and Cloud Run](04-artifact-registry-and-cloud-run.md)           | Nothing                     |
| 05     | [Cloud SQL and Secret Manager](05-cloud-sql-and-secret-manager.md)                 | Nothing                     |
| 06     | [Cloud Build and GitHub (manual setup)](06-cloud-build-and-github.md)              | Nothing                     |
| 07     | [The setup checklist, and the handoff to Terraform](07-review.md)                  | Nothing                     |

Work through them in order. This module ends with the tag **`checkpoint-11`**, which marks a project that's ready for Terraform to take over.

## Start the module

Merge your Module 10 pull request first if you haven't (Lesson 10.7), then start this module on a new branch, from an up-to-date `main`:

```
git switch main
git pull
git switch -c module-11
```

## How the module is organised

Each lesson has two parts: **what it is** (the idea, with a picture where one helps, and how it fits TaskTrail) and, where one is needed, **what you do by hand** (the manual
steps, in the console and with `gcloud`). Here's where the manual steps fall:

| Manual step                                                                      | Lesson | Why it can't be automated                                                                                    |
|----------------------------------------------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------|
| Create or choose a Google account, and add a payment method to a billing account | 11.2   | It's your identity and your money                                                                            |
| Create the project, and link billing                                             | 11.2   | Terraform needs a project to exist before it can run                                                         |
| Set a budget alert                                                               | 11.2   | You want it in place *before* anything costs money                                                           |
| Install `gcloud`, and sign in                                                    | 11.2   | The tools need credentials to start with                                                                     |
| Enable the handful of APIs Terraform needs to bootstrap itself                   | 11.2   | Terraform can't enable the API it needs in order to enable APIs                                              |
| Authorize Cloud Build to use your GitHub repository                              | 11.6   | It's an interactive consent on GitHub's website, and Google documents that the app must be installed by hand |
| Create a storage bucket for Terraform's state                                    | 11.7   | Terraform has to keep its notes somewhere before it can create anything                                      |

Everything else (the registry, the database, the secrets, the Cloud Run service, the service accounts, the build trigger) comes from Terraform.

### Optional hands-on steps

Reading about a service only goes so far, so most lessons also have an **Optional: try it yourself** section. These let you create a small version of the thing by hand, look at it
in the console, and then **delete it again**. They're optional because nothing later depends on them: Terraform builds the real versions in Module 12, whether you did them or not.
They follow three rules:

- **Each one is marked** with what it might cost, and which of Google's pricing pages to check.
- **Each one ends with clean-up commands**, so nothing is left running (and billing) by accident.
- **The expensive one is never required.** Creating a Cloud SQL instance by hand is described, with its price, but you only do it if you decide it's worth the cost.

What they cover:

| Lesson | Optional hands-on                                                                                                                             |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| 11.2   | A tour of the console: the project, billing, the API library, and the cost reports                                                            |
| 11.3   | Create a throwaway service account, give it a role, look at it in IAM, and delete it                                                          |
| 11.4   | Create an Artifact Registry repository, push the `tasktrail` image to it, run it on Cloud Run, open its address, and delete both              |
| 11.5   | Create a secret in Secret Manager, read it back with `gcloud`, and delete it. Look at the Cloud SQL creation page *without* creating anything |
| 11.6   | Look at a build in Cloud Build's history, and read a build config file, without setting up a trigger                                          |

## Ideas to carry through the module

1. **A project is a box.** Everything you create lives in one project, and deleting the project deletes everything in it. That makes experiments safe, and makes cleaning up one step.
2. **Nothing works until its API is enabled.** Each Google Cloud service has an API that's switched off by default. "API not enabled" is the most common first error.
3. **Every actor is a principal with a role.** People, and also the services themselves, act through identities. Giving each the *minimum* roles it needs is called **least privilege**.
4. **Services don't hold secrets, they ask for them.** The container gets its passwords from Secret Manager when it starts. They're never in the image, the repository, or the Terraform files.
5. **Cloud Run is disposable, just like your containers.** Anything it needs to keep lives somewhere else: in the database.
6. **A pipeline is just your commands, run by a robot.** Cloud Build runs the `docker build`, the push and the deploy that you could run by hand, every time you push to GitHub.

## What you'll have at the end

- A Google Cloud project, with billing linked and a **budget alert** in place
- `gcloud` installed and signed in, and a login that Terraform can use
- The project's bootstrap APIs enabled
- A Cloud Build connection to your GitHub repository
- A storage bucket ready for Terraform's state
- A written architecture diagram and setup record in `docs/`, so the setup can be repeated
- A merged pull request, and the tag `checkpoint-11`

## What this changes in the rest of the course

Deploying to Google Cloud settles the question of where TaskTrail will run, and it adds a module. The course now continues:

| Module | Topic                                                                            |
|--------|----------------------------------------------------------------------------------|
| 11     | Google Cloud foundations (this module)                                           |
| 12     | Infrastructure as code with Terraform: describing the Google Cloud setup in code |
| 13     | Deployment: building, pushing and releasing TaskTrail to Cloud Run               |
| 14     | Final sprint                                                                     |
