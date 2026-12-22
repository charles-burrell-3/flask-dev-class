| [← Previous: Lesson 05](05-cloud-sql-and-secret-manager.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 11: Google Cloud foundations
## Lesson 06: Cloud Build and GitHub

## What you'll learn

This is the last box in the diagram, and the second **manual setup** step of the module. It's the whole left-hand side: the path that turns a merged pull request into a new version of TaskTrail running on Cloud Run, without you touching your laptop.

The lesson has two parts. First you'll learn how **Cloud Build** and its **triggers** work. Then you'll do the one thing a script can't do for you: **give Google Cloud permission to read your GitHub repository.**

By the end of this lesson you'll be able to:

- Explain what **Cloud Build** does, and what a **build config** (`cloudbuild.yaml`) is
- Explain what a **trigger** is, and what "deploy on merge to `main`" means
- Explain why the trigger will run as your own **build service account**, and why builds need a **logging setting**
- Explain what the **Cloud Build GitHub connection** is, and why a script can't create it
- Create the connection and link your repository, then check it from the command line
- Know exactly what access you've granted to GitHub, and how to take it back
- Know what Terraform will create in Module 12, and what it will rely on from today

Make sure you're on your `module-11` branch. You'll need to be signed in to **GitHub** in your browser, as the owner of your `tasktrail` repository.

## Part 1: how it works

### Cloud Build

**Cloud Build** is a service that runs a list of steps, on Google's machines, when you ask it to. Each step is a container. A typical use is exactly what you've been doing by hand: *build an image, push it to a registry, deploy it.* A build uses
your repository's code as its starting point, so the build is the same for everybody, wherever they are.

Compare this with what you did in Lesson 11.4:

| By hand (Lesson 11.4)                                               | Cloud Build                                                                                                           |
|---------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| `docker build` on your laptop                                       | A build step, on Google's machine                                                                                     |
| `docker push` from your laptop                                      | A build step                                                                                                          |
| `gcloud run deploy` from your laptop                                | A build step                                                                                                          |
| You remember to do all three, in order, and for the right processor | It does the same steps every time, on a standard Intel/AMD machine, so the `arm64` problem from Lesson 11.4 goes away |

### The build config

The steps are written in a file in your repository, usually called **`cloudbuild.yaml`**. Here is a sketch of what TaskTrail's will look like. It is an **illustration, not something to add to your project yet**. You'll write and test the real one in Module 13.

```yaml
steps:
  # 1. Build the image, tagged with the Git commit
  - name: gcr.io/cloud-builders/docker
    args: ["build", "-t", "${_IMAGE}:${SHORT_SHA}", "."]

  # 2. Push it to Artifact Registry
  - name: gcr.io/cloud-builders/docker
    args: ["push", "${_IMAGE}:${SHORT_SHA}"]

  # 3. Deploy a new Cloud Run revision using that image
  - name: gcr.io/cloud-builders/gcloud
    args: ["run", "deploy", "tasktrail", "--image", "${_IMAGE}:${SHORT_SHA}", "--region", "${_REGION}"]

options:
  logging: CLOUD_LOGGING_ONLY
```

Read it as a recipe:

- **`steps`** run in order. Each has a **`name`**, the container image to run (these are Google's ready-made "builders"), and **`args`**, the arguments to give it.
- **`${SHORT_SHA}`** is a **substitution**: a value Cloud Build fills in. For a build started by a trigger, it's the short form of the Git commit being built. This is how every image gets tagged with its commit (the idea from Lesson 11.4).
- **`${_IMAGE}` and `${_REGION}`** are **your own** substitutions. Names you invent must start with an underscore. They're set on the trigger, so that the file doesn't hard-code your project or region.
- **`options.logging`** says where the build's logs go. You'll see why it's needed shortly.

I wrote this sketch from my knowledge of Cloud Build's configuration format, and I haven't run it. Google's own example in its Cloud Run guide deploys a ready-made image with the `gcr.io/cloud-builders/gcloud` step, which is the same builder used above. Module 13 will build it up one step at a time and run it.

### Triggers

A **trigger** is a rule that starts a build automatically. It has a few parts:

| Part                | What it says                                                             | TaskTrail's choice                                         |
|---------------------|--------------------------------------------------------------------------|------------------------------------------------------------|
| **Event**           | What should start a build: a push to a branch, a pull request, a new tag | A **push to `main`**                                       |
| **Repository**      | Which repository to watch                                                | Your `tasktrail` repository, through the GitHub connection |
| **Build config**    | Which file describes the steps                                           | `cloudbuild.yaml` in the repository                        |
| **Substitutions**   | Values for the `_` variables                                             | The image path and region                                  |
| **Service account** | The identity the build runs as                                           | `tasktrail-build` (Lesson 11.3)                            |
| **Region**          | Where the trigger and its builds live                                    | Your region                                                |

In plain words, the rule is: **"When something is pushed to `main`, build it and deploy it."**

Think about what that means for how you work. Your `main` branch is protected: the only way to change it is a pull request. So *merging a pull request is how you deploy.* That's called **continuous deployment**. It's convenient and it's powerful, and it makes reviewing matter, because
whatever lands on `main` goes live. In Module 13 you'll decide what the build should check, such as running the tests, before it deploys.

### Running as your own service account

You may remember from Lesson 11.3 that Google's recommendation is to give builds **your own service account** rather than a default one. In some projects it's not optional: Google's documentation says that where a project isn't using the legacy default account, creating a trigger without your
own service account fails with an error like *"BYOSA is required"* (BYOSA is short for *bring your own service account*). TaskTrail's plan already does this.

The documentation also says what the build account needs. For logging, it needs the **Logs Writer** role. For the person (or automation) who *creates* the trigger, the **Service Account User** role is needed on the build account. And Google's guide to deploying to Cloud Run lists **Cloud Run Admin** and **Service Account User** among the roles used for deploying, while warning that
Service Account User given project-wide is broad. We give ours only on `tasktrail-run`. In Module 12 we'll start from the smallest roles that could work and add only what an error says is missing.

### The logging setting

When a build runs as your own service account, Google requires its logs to go to a place in **your** project, and not to a log store Google owns. The simplest choice is Cloud Logging, set in the build config with `logging: CLOUD_LOGGING_ONLY`, as in the sketch above. That's why that line is there. Forget it and a build can fail
before it starts, with a message about logging.

### The connection: why it's manual

For Cloud Build to see your repository, GitHub has to agree. The agreement works like this:

1. You install the **Cloud Build GitHub App** on your GitHub account. You choose which repositories it can see.
2. GitHub gives Google Cloud a **token** that proves the agreement.
3. Cloud Build stores that token in **Secret Manager**, in your project.
4. You **link** the repository, and from then on triggers can use it.

Step 1 is a consent screen on GitHub's website, signed in as *you*. It's meant to be clicked by a person, so a script (including Terraform) can't do it for you. Google's documentation says the app must be installed first when using Terraform. After that, Terraform *could* create the connection
itself, but it would need a GitHub **personal access token** from you, and Cloud Build only accepts the older "classic" kind of token. A classic token is powerful and long-lived, and creating one is one more secret for you to look after.

So the course takes the simpler and safer route: **you create the connection and link the repository once, in the console.** Terraform then creates the **trigger** and *refers* to the repository you linked. No personal access token ever needs to exist.

## Part 2: the manual setup

This takes about ten minutes. It costs nothing by itself.

### Step 1: switch on the APIs

```
gcloud services enable cloudbuild.googleapis.com secretmanager.googleapis.com
```

Cloud Build needs the first one, and it stores the GitHub token in Secret Manager, which needs the second. (If you did the optional exercise in Lesson 11.5, the second is already on.) Add both to your list in `docs/gcp-setup.md`.

Switching on Cloud Build also makes Google create its **service agent**, the Google-managed account from Lesson 11.3.

### Step 2: sign in to GitHub

Open GitHub in your browser and sign in as the owner of your `tasktrail` repository. Google's documentation says that when you first connect, you need **admin-level permissions on the repository**. As the owner of your own repository, you have them.

For this course, using your own GitHub account is fine. For a team, Google recommends using a **robot account, or an account shared by your team** instead of a personal one, so the connection doesn't break when a person leaves.

### Step 3: create the connection

Using the Google Cloud console:

1. Open **Cloud Build** (use the search bar), and find **Repositories**. In the console you'll see tabs for **1st gen** and **2nd gen**. Select **2nd gen**.
2. Choose **Create host connection**, and select **GitHub** as the provider.
3. Pick the **region**. A connection is regional and can't be global. **Use the same region you chose in Lesson 11.2**, so everything stays together.
4. Give it a name: `tasktrail-github`.
5. Leave the optional encryption setting alone.
6. Choose **Connect**. You're sent to GitHub.
7. GitHub asks you to authorize and install the **Cloud Build** app. When it asks which repositories to allow, choose **Only select repositories** and select **just your `tasktrail` repository**. Don't give it your whole account.
8. Confirm. You're sent back to the Google Cloud console.

Take a moment over step 7. You are giving a Google service the right to read your code and to hear about your pushes. Choosing only the one repository keeps that as small as it can be. This is least privilege again, on GitHub's side this time.

### Step 4: link the repository

Still on **Repositories → 2nd gen**:

1. Choose **Link repositories**.
2. In the panel, pick your **connection** (`tasktrail-github`) and your **repository** (`tasktrail`).
3. Choose **Link**.

### Step 5: check it from the command line

Replace `YOUR_REGION` with your region:

```
gcloud builds connections list --region=YOUR_REGION
gcloud builds connections describe tasktrail-github --region=YOUR_REGION
```

In the output of `describe`, look for **`installationState`**. Google's documentation says that if its stage is **`COMPLETE`**, the installation succeeded. If it says pending or shows an action URI, you haven't finished the GitHub step.

Then list the linked repositories:

```
gcloud builds repositories list --connection=tasktrail-github --region=YOUR_REGION
```

You should see your repository. The name shown is the one Terraform will refer to. Copy the **full resource name**, which looks like this:

```
projects/YOUR_PROJECT_ID/locations/YOUR_REGION/connections/tasktrail-github/repositories/REPOSITORY_NAME
```

You'll need it in Module 12.

### Step 6: write it down

Add to `docs/gcp-setup.md`:

- To the **Done by hand** table: *Enabled `cloudbuild.googleapis.com` and `secretmanager.googleapis.com`*, and *Installed the Cloud Build GitHub App, created the connection `tasktrail-github`, and linked the `tasktrail` repository*, with the reason: *"GitHub's consent screen can't be automated."*
- To the **Choices** section: the connection name and the region.

The connection name and your repository's name aren't secrets, and your repository is public anyway. **Don't** copy anything from the secret that Cloud Build stored. You can see it in Secret Manager, but its value must stay there.

Commit it:

```
git add docs
git commit -m "Record the Cloud Build GitHub connection"
git push
```

## What Terraform will create

In Module 12, Terraform builds on what you've just done:

| Piece              | What Terraform will do                                                                                                                         |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| The connection     | **Nothing.** It exists already, because you made it by hand                                                                                    |
| The build account  | Create `tasktrail-build` and give it its roles                                                                                                 |
| The trigger        | Create a trigger on your linked repository, for pushes to `main`, running as `tasktrail-build`, with your `_IMAGE` and `_REGION` substitutions |
| The token's access | Make sure the Cloud Build service agent can read the connection's secret, if it doesn't already                                                |
| The APIs           | Leave `cloudbuild.googleapis.com` managed, now that it's on                                                                                    |

The only thing the trigger needs from you is the repository's full resource name from Step 5.

## Optional: try it yourself

This is the optional hands-on for the lesson. It's read-only and creates nothing that costs money.

1. **Look at the build history.** In the console, open **Cloud Build → History**. It's empty, because nothing has been built. From the command line:

   ```
   gcloud builds list --region=YOUR_REGION
   ```

   The history will fill with real builds in Module 13, and you'll read their logs with `gcloud builds log BUILD_ID --region=YOUR_REGION`.
2. **Look at the triggers page.** Open **Cloud Build → Triggers**. There are none. Choose to start creating one, and look at the fields: the event, the repository, the config file, the substitutions and the service account. Match each to the table in this lesson. **Cancel without saving.**
3. **Read the build config again.** Take the sketch above, and write down in your own words what each of the three steps does, which identity runs it, and which permission it needs.
4. **Look at GitHub's side.** In GitHub, open **Settings → Applications → Installed GitHub Apps** (or **Integrations**) and find **Cloud Build**. Open **Configure** and look at which repositories it can access. You'll use this page if you ever want to take the access back.

**Nothing to clean up.** If you want to *remove* the connection later, see the next section.

## Taking the access back

You should know how to undo what you did here, and the answer is in two places:

1. **On GitHub:** *Settings → Applications → Installed GitHub Apps*, find **Cloud Build**, and choose to uninstall it (or reduce its repositories). Google's documentation says you can revoke access by uninstalling or deleting the app.
2. **In Google Cloud:** delete the connection:

   ```
   gcloud builds connections delete tasktrail-github --region=YOUR_REGION
   ```

If you delete the connection, Terraform's trigger in Module 12 would have nothing to point at, so you'd have to repeat Steps 3 to 5 first.

## If something goes wrong

| What you see                                            | Likely cause                                                                      | What to do                                                                                                  |
|---------------------------------------------------------|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| `API [cloudbuild.googleapis.com] not enabled`           | The API isn't switched on                                                         | `gcloud services enable cloudbuild.googleapis.com secretmanager.googleapis.com`                             |
| I can't find **Repositories** in the console            | The menu moved, or the wrong project is selected                                  | Use the search bar and type "Cloud Build". Check the project selector at the top                            |
| I only see **1st gen** options                          | The tab isn't selected                                                            | Choose the **2nd gen** tab                                                                                  |
| "You must specify a region"                             | A connection can't be global                                                      | Pick the region from Lesson 11.2                                                                            |
| GitHub says I don't have permission                     | You aren't an admin of the repository, or you're signed in as another GitHub user | Sign in as the repository's owner. Check you're not in the wrong account                                    |
| My repository isn't in the list when linking            | The app wasn't given access to it                                                 | On GitHub, open the Cloud Build app's **Configure** page and add the repository. Then return and link again |
| `installationState` isn't `COMPLETE`                    | The GitHub step wasn't finished                                                   | Open the action link in `describe`'s output, or repeat Step 3                                               |
| The popup to GitHub was blocked                         | The browser blocked it                                                            | Allow popups for the console, and try again                                                                 |
| I chose "All repositories" by mistake                   | The app can see everything                                                        | On GitHub, open the app's **Configure** page and change it to **Only select repositories**                  |
| `gcloud builds repositories list` shows nothing         | The repository wasn't linked                                                      | Do Step 4                                                                                                   |
| `PERMISSION_DENIED` on `gcloud builds ...`              | Wrong account or project                                                          | `gcloud auth list` and `gcloud config list`                                                                 |
| Later: *"BYOSA is required when creating triggers"*     | The trigger has no service account                                                | Give the trigger `tasktrail-build`                                                                          |
| Later: a build fails with a message about logging       | The build config has no logging option                                            | Add `options: logging: CLOUD_LOGGING_ONLY`                                                                  |
| Later: `build.service_account must be specified`        | A manual build was submitted without a service account                            | Use a trigger, or pass the service account when submitting                                                  |
| I created a GitHub personal access token "just in case" | Not needed for this course's route                                                | Delete it on GitHub (*Settings → Developer settings*) unless you know why you want it                       |

## Check yourself

- What does Cloud Build do that you did by hand in Lesson 11.4? Why is it better for a team?
- What is a build config? What do `steps`, `args` and a substitution like `${SHORT_SHA}` mean?
- What's a trigger? What are the parts of TaskTrail's trigger?
- What does "continuous deployment" mean for TaskTrail, and why does that make pull-request review more important?
- Why does the trigger run as `tasktrail-build` instead of a default account? What are two things a build running as your own account needs?
- What does the Cloud Build GitHub App let Google do? Which repositories did you allow?
- Why can't Terraform click the GitHub consent screen? What would it need instead, and why does the course avoid that?
- What do you hand to Terraform in Module 12 from this lesson?
- How would you revoke the access you've granted?
- Which two parts of the diagram's left-hand side did you set up by hand today, and which will Terraform create?

## What's next

You've seen every box in the picture, and you've done the manual steps. **Lesson 11.7** pulls it together: you'll create the **storage bucket** that Terraform will use to keep its state, go through a **checklist** to confirm every piece of manual setup is in place, update **`make check`**, and write the handoff record. Then you'll open the pull request and tag **`checkpoint-11`**.

| [← Previous: Lesson 05](05-cloud-sql-and-secret-manager.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
