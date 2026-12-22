# Module 12: Terraform

## Welcome to Module 12

In Module 11 you learned what every box on the diagram is, and you did the handful of things a machine can't do for you: the account, the billing, the project, the GitHub consent screen. Now you hand the rest to a tool.

**Terraform** lets you describe infrastructure in text files, and then builds it. Instead of clicking through a console, you write *"I want a database like this, a service like that, and these two accounts"*, and Terraform works out what has to be created, and creates it. Run it again and it only changes what's different. Run `terraform destroy` and it
removes everything it made.

That sounds like a convenience, and it is. But the real gains are more important:

- **Repeatable.** The same files make the same setup, today or in six months, for you or for a stranger.
- **Reviewable.** Your infrastructure is text in Git. It goes through a pull request like your code does, and you can read what changed.
- **Reversible.** One command removes it all, which is how you keep this course's cloud bill small.
- **Honest.** Before Terraform touches anything it shows you a **plan**: exactly what it will create, change or destroy. Reading that plan carefully is the most valuable habit in this module.

By the end, a single `terraform apply` will build every blue box from the diagram in Lesson 11.1, and a single `terraform destroy` will take them away.

## Before you start: the practical bits

- **This module creates things that cost money.** Mostly it's **Cloud SQL**, which bills for every hour it exists. Lesson 12.5 is the first lesson that creates it, and says so before you do. Lesson 12.7 is a full cost drill that ends with everything destroyed.
- **The habit is: apply, look, destroy.** Unless a lesson says otherwise, finish each sitting by destroying what you built, so nothing bills while you sleep. Module 13 will build it all again, in one command, when you're ready to deploy.
- **Your budget alert from Lesson 11.2 is your safety net.** Check that its email address is one you read.
- **Everything you need from Module 11 has to be in place.** The checklist in Lesson 11.7 must pass. If `make check` (stage 11) doesn't pass, fix that first.
- **You'll be working with secrets.** Terraform will generate the database password and store it in Secret Manager, which means it also lands in Terraform's **state file**. Lesson 12.2 sets up the safeguards before there's anything worth protecting.

## Start the module

Merge your Module 11 pull request first if you haven't (Lesson 11.7), then start on a new branch from an up-to-date `main`:

```
git switch main
git pull
git switch -c module-12
```

## What you'll be able to do

By the end of this module you'll be able to:

- Explain **infrastructure as code**, and what *declarative* means
- Install Terraform, and use its everyday cycle: `init`, `fmt`, `validate`, `plan`, `apply` and `destroy`
- Read a **plan** line by line, and say what each `+`, `~` and `-` means before you approve it
- Write **resources**, **variables**, **locals**, **outputs** and **data sources** in HCL, Terraform's language
- Explain **state**, why it's sensitive, and keep it in a private bucket instead of on your laptop
- Configure the **Google provider** and enable APIs from code
- Create the service accounts and role bindings from your IAM plan
- Create an Artifact Registry repository, a Cloud SQL instance, a database and a user, and secrets with their access rules
- Create a Cloud Run service and a Cloud Build trigger that refer to what you built
- Keep state, variable files and secrets out of Git
- Spot **drift**, where reality has changed behind Terraform's back
- Destroy everything, and **prove** nothing is left running

## The lessons

| Lesson | Topic                                                                                                                            | You'll install |
|--------|----------------------------------------------------------------------------------------------------------------------------------|----------------|
| 01     | [Infrastructure as code, and your first plan (a free, local practice run)](01-infrastructure-as-code-and-your-first-plan.md)     | Terraform      |
| 02     | [The Google provider, state in your bucket, and enabling APIs](02-the-google-provider-state-in-your-bucket-and-enabling-apis.md) | Nothing        |
| 03     | Variables, outputs and a tidy layout                                                                                             | Nothing        |
| 04     | Identities and the registry: service accounts, roles and Artifact Registry                                                       | Nothing        |
| 05     | The database and the secrets: Cloud SQL, passwords and Secret Manager                                                            | Nothing        |
| 06     | The service and the pipeline: Cloud Run and the Cloud Build trigger                                                              | Nothing        |
| 07     | Plan, apply and destroy: the full cycle, drift, and the cost drill                                                               | Nothing        |
| 08     | Review and checkpoint                                                                                                            | Nothing        |

Work through them in order. The module ends with the tag **`checkpoint-12`**.

### Where the money goes

Only some lessons create anything that bills. Here's the map:

| Lesson | What gets created                                   | Cost                                                  |
|--------|-----------------------------------------------------|-------------------------------------------------------|
| 12.1   | Files on your laptop                                | None                                                  |
| 12.2   | APIs switched on, and a state file in your bucket   | Negligible                                            |
| 12.3   | Nothing new                                         | None                                                  |
| 12.4   | Service accounts, role bindings, an empty registry  | Negligible                                            |
| 12.5   | **A Cloud SQL instance**, and secrets               | **The main cost.** Destroy it when you stop           |
| 12.6   | A Cloud Run service (scales to zero), and a trigger | Small                                                 |
| 12.7   | Everything, then nothing                            | Whatever 12.5 and 12.6 cost for as long as they exist |
| 12.8   | Nothing new                                         | None                                                  |

I haven't put prices in this table, because Google changes them. You looked up the Cloud SQL figure in Lesson 11.5, and you wrote it down. Keep that number in front of you.

## How the module is built

Each lesson ends in the same shape: **write a little, plan, read the plan, apply, look at the result in the console, commit.** You'll build up one set of Terraform files across the module, a few resources at a time, so you're never reading more than a screenful of new code.

Some honest notes on the choices:

- **One folder, no modules.** Terraform has a feature called *modules* for reusing groups of resources. TaskTrail's setup is small and used once, so we'll write plain files in one folder, split by topic. Lesson 12.8 mentions modules so you recognise them.
- **Terraform, not OpenTofu.** OpenTofu is an open-source fork with nearly identical commands. Everything here should work in either, but we use Terraform because that's what Google's examples use.
- **The real application image comes later.** A Cloud Run service must be created with *some* image. Terraform will start it on Google's sample "hello" container, and the real TaskTrail image arrives in Module 13, from Cloud Build. Lesson 12.6 explains how to stop Terraform from fighting with the pipeline over which image is running.
- **No migrations yet.** The database will exist but be empty. Running `flask db upgrade` against it is Module 13's job.

## Ideas to carry through the module

1. **Describe the end result, not the steps.** You don't write "create a database". You write "there is a database named this, of this kind", and Terraform works out the steps. That's *declarative*.
2. **Plan before apply, every time.** The plan is your one chance to catch a mistake cheaply. A `-` or a `-/+` (destroy and replace) next to something that holds data deserves a pause.
3. **State is Terraform's memory, and it's sensitive.** It records what exists, and it contains secret values in plain text. It never goes in Git, and it lives in a private bucket.
4. **Secrets are generated and stored, never typed into files.** Terraform makes the password and puts it straight into Secret Manager. You never see it, and it's in no file you commit.
5. **Small steps, and commit after each one.** If a step goes wrong, you can see exactly which change did it.
6. **If you didn't write it in code, it's drift.** Anything changed by hand in the console will show up in the next plan. Either put it in the code or let Terraform put it back.
7. **`destroy` is the cost lever.** Knowing it works, and checking that it worked, is part of running cloud infrastructure responsibly.

## What you'll have at the end

- A Terraform configuration in your repository that builds the whole Google Cloud setup from the diagram
- State stored in your private bucket, with state files and variable files ignored by Git
- A repeatable `apply` and `destroy`, and the evidence that you've done both
- Service accounts, roles, a registry, a database, secrets, a Cloud Run service and a build trigger, all from code
- A plan-reading habit
- A merged pull request, and the tag `checkpoint-12`

## What this changes in the rest of the course

| Module | Topic                                                                                                                                                            |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 13     | Deployment: apply the infrastructure, deploy the real image with Cloud Build, migrate the database, and put a production web server (Gunicorn) in front of Flask |
| 14     | Final sprint: the last features (task toggle, tags and a dashboard)                                                                                              |
| 15     | Capstone: an admin role with full read and write access to every user, project and task, shipped through your own pipeline, ending in demo day                   |
| 16     | Wrap-up: tearing everything down, reviewing the whole course, and where to go next                                                                               |

The first lesson of Module 13 begins with `terraform apply` and ends with TaskTrail answering at a public address.
