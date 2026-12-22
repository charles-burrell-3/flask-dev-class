| [← Previous: Lesson 06](06-cloud-build-and-github.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 11: Google Cloud foundations
## Lesson 07: Setup checklist and handoff

## What you'll learn

You've learned every box in the picture and done the manual steps one at a time. This lesson closes the module. You'll create the **last manual piece**, a private storage bucket for Terraform's **state**, then check that everything is in place, keep a private record of the
values Terraform will need, and mark the module with **`checkpoint-11`**.

By the end of this lesson you'll be able to:

- Explain what Terraform's **state** is, why it's kept in a **bucket**, and why that bucket must be private
- Create a bucket with the right settings: **uniform access, no public access, versioning on**
- Run a **checklist** that proves each piece of manual setup works
- Keep real values (project ID, region, names) in a file that **never reaches Git**
- Update `make check` to the new stage, which checks `gcloud`
- Open, review and merge your pull request, and tag **`checkpoint-11`**

Make sure you're on your `module-11` branch, with `gcloud` signed in and your project and region set.

## Step 1: Terraform's state, and where it lives

When Terraform builds something, it writes down what it built in a file called the **state**. Next time you run it, Terraform compares your code with the state and works out what has to change. Without the state, Terraform wouldn't know that a database already
exists, and it might try to create a second one.

By default the state is a file on your own computer, which is a poor home for it:

- **Lose the file and Terraform forgets everything it built**, while the resources keep running and keep billing
- **It can't be shared** with a teammate, or used by a build service
- **Two people running Terraform at once** can corrupt it, unless something *locks* it
- **It contains secrets.** Terraform will generate the database password and store the secrets in Module 12, so their values end up in the state. Lesson 11.5 warned you about this.

The answer is a **remote backend**: keep the state in a **Cloud Storage bucket** in your project. A bucket is a container for files. Terraform's Google Cloud Storage backend stores the state there, and it supports locking.

### What makes it a *good* bucket

| Setting                         | Why                                                                                                  |
|---------------------------------|------------------------------------------------------------------------------------------------------|
| **A unique name**               | Bucket names are unique across all of Google Cloud, like project IDs                                 |
| **Your region**                 | Keep it with everything else                                                                         |
| **Uniform bucket-level access** | Access is controlled by IAM only, so there's one place to look and no per-file permissions to forget |
| **Public access prevention**    | Makes it impossible for the bucket to be made public by accident                                     |
| **Versioning on**               | Keeps old copies of the state when it's overwritten, so a bad run can be undone                      |
| **Nobody else has access**      | Anyone who can read the state can read your secrets                                                  |

A bucket like this costs almost nothing, because the state file is tiny. Versioning keeps old copies, which add up slowly, and you can set a rule to delete old versions later. Check Google's Cloud Storage pricing page for the current figures.

### Create it

Choose a name. Include your project ID, so it's likely to be unique, and say what it's for: `YOUR_PROJECT_ID-tfstate`. Then, replacing the placeholders:

```
gcloud storage buckets create gs://YOUR_PROJECT_ID-tfstate \
  --location=YOUR_REGION \
  --uniform-bucket-level-access \
  --public-access-prevention
```

(PowerShell: a backtick `` ` `` at the end of each line instead of `\`, or write it on one line.) If `gcloud` asks to enable the Cloud Storage API, say yes. It's free.

Turn on versioning:

```
gcloud storage buckets update gs://YOUR_PROJECT_ID-tfstate --versioning
```

Check the settings:

```
gcloud storage buckets describe gs://YOUR_PROJECT_ID-tfstate
```

In the output, look for your location, uniform bucket-level access being **enabled**, public access prevention being **enforced**, and versioning being **enabled**. The exact field names vary, so read through it rather than hunting for one word.

### A note for Module 12

Terraform's backend settings name the bucket. Your repository is public, and the bucket name contains your project ID, so we'll avoid writing it into a committed file. Terraform lets you supply it when you start it (with `terraform init -backend-config=...`), so it stays on your machine. You'll see this in
Module 12.

## Step 2: the checklist

Everything Terraform will rely on should be in place. Work down this table. Each row has a command and what you should see. Replace `YOUR_PROJECT_ID` and `YOUR_REGION` as before.

| # | What                                       | Command                                                                              | You should see                                                                                                                                                          |
|---|--------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 | `gcloud` signed in, project and region set | `gcloud config list`                                                                 | Your account, your project, and your `run/region`                                                                                                                       |
| 2 | Billing linked                             | `gcloud billing projects describe YOUR_PROJECT_ID`                                   | `billingEnabled: true`                                                                                                                                                  |
| 3 | Budget alert exists                        | `gcloud billing budgets list --billing-account=YOUR_BILLING_ACCOUNT_ID`              | Your budget, with its thresholds                                                                                                                                        |
| 4 | Bootstrap APIs on                          | `gcloud services list --enabled`                                                     | `serviceusage.googleapis.com`, `cloudresourcemanager.googleapis.com`, and (from Lesson 11.6) `cloudbuild.googleapis.com` and `secretmanager.googleapis.com` in the list |
| 5 | Terraform's credentials                    | See below                                                                            | A success message                                                                                                                                                       |
| 6 | GitHub connection complete                 | `gcloud builds connections describe tasktrail-github --region=YOUR_REGION`           | `installationState` showing `COMPLETE`                                                                                                                                  |
| 7 | Repository linked                          | `gcloud builds repositories list --connection=tasktrail-github --region=YOUR_REGION` | Your repository                                                                                                                                                         |
| 8 | State bucket ready                         | `gcloud storage buckets describe gs://YOUR_PROJECT_ID-tfstate`                       | Versioning on, public access prevented                                                                                                                                  |
| 9 | Nothing left running                       | `gcloud run services list` and `gcloud sql instances list`                           | Both empty. (Add `--region=YOUR_REGION` to the first if it asks.)                                                                                                       |

**Row 5** checks the second sign-in from Lesson 11.2. Asking for a token proves the credentials work, but the token itself is a secret, so hide it:

macOS:

```
gcloud auth application-default print-access-token > /dev/null && echo "Terraform credentials OK"
```

Windows (PowerShell):

```
gcloud auth application-default print-access-token | Out-Null; if ($LASTEXITCODE -eq 0) { "Terraform credentials OK" }
```

If row 5 fails, run `gcloud auth application-default login` again, then `gcloud auth application-default set-quota-project YOUR_PROJECT_ID`.

Every row has to pass. If one doesn't, go back to the lesson that created it. The table in the module overview shows which lesson that is.

## Step 3: a private record of your real values

Terraform in Module 12 will need your real project ID, region, bucket name and repository name. Your repository is public, so those can't live in a committed file. But you also don't want to hunt for them again in a month.

Make a **private** note that Git ignores. First add this line to your `.gitignore`:

```
*.local.md
```

Then create `gcp-handoff.local.md` in the project root:

```markdown
# My real values (private, never committed)

- Project ID: ...
- Project number: ...
- Region: ...
- State bucket: gs://...-tfstate
- GitHub connection: tasktrail-github
- Linked repository (full name):
  projects/.../locations/.../connections/tasktrail-github/repositories/...
- Budget amount and thresholds: ...
```

Fill in every `...` from your setup. Don't put in your billing account ID or any password or token, since you don't need them for Terraform, and the fewer secrets in files, the better.

Prove Git is ignoring it. This should print nothing about the file:

```
git status --short
```

If `gcp-handoff.local.md` shows up as a new file, the `.gitignore` line is wrong. Fix it before going on.

## Step 4: finish the committed record

Your public `docs/gcp-setup.md` is the *shareable* version of the same story. Check that it now has:

- Every manual step, with its date and why it can't be automated: billing account, project, budget, `gcloud` and sign-ins, the bootstrap APIs, the GitHub connection, and the state bucket
- Your region and the reason for it
- The decisions from this module in `docs/architecture.md`, `docs/iam-plan.md` and `docs/data-and-secrets.md`

Add a row for the bucket:

```markdown
| YYYY-MM-DD | Created the state bucket (uniform access, public access prevented, versioning on) | Terraform needs somewhere to keep its state before it can create anything |
```

Use `<project ID>` and `<bucket>` placeholders, not real names, in committed files.

Add a short **"What Terraform will create"** section, drawn from the tables in Lessons 11.3 to 11.6:

```markdown
## What Terraform will create (Module 12)

- APIs: Artifact Registry, Cloud Run, Cloud SQL Admin, Secret Manager
- Service accounts: tasktrail-run, tasktrail-build, with roles from `iam-plan.md`
- An Artifact Registry repository
- A Cloud SQL instance, a database and a user
- Two secrets, with their access rules
- A Cloud Run service, public, on port 8000
- A Cloud Build trigger on pushes to `main`
```

## Step 5: update `make check`

Find your `check` target and change the stage number to 11:

```makefile
check:
	uv run python verify_env.py --stage 11
```

You also need the new version of the check script, because stage 11 is new. Replace your `verify_env.py` with the one in **Appendix C**, which includes it. Then run it:

```
make check
```

Stage 11 checks that **`gcloud` is installed**, that **an account is signed in**, and that **a default project is set**. It still runs every earlier stage first, so all the earlier checks should still pass. (Terraform's own check moves to stage 12, because
you'll install Terraform at the start of Module 12.)

Then run the code checks from the earlier modules. Nothing in this module changes TaskTrail's code, but it's good to know that:

```
make test
make coverage
make lint
```

All three should pass, as they did at the end of Module 10.

## Commit, push and open the pull request

```
git status
git add .
git commit -m "Finish Google Cloud setup records and update the check script"
git push
gh pr create --fill
gh pr view --web
```

(If `git status` shows nothing to commit, skip the `add` and `commit` lines. Your pre-commit hooks run on the commit.)

## Review your own pull request

Open the **Files changed** tab. This module changes documents and the `Makefile`, not the application, so you're mostly reading for **things that must not be there**:

```
git diff --stat main...HEAD
```

Check:

- **No secrets:** no passwords, keys, tokens, billing account IDs, or credentials files. Search the diff for the words `password`, `token` and `secret` and read each hit.
- **No private identifiers you meant to keep out:** your real project ID, project number, bucket name and email. Use placeholders in committed files. (Your project ID isn't a secret, but this course keeps it out of a public repository.)
- **`gcp-handoff.local.md` isn't in the diff,** and `*.local.md` is in `.gitignore`
- **`docs/architecture.md`** has the diagram and your own explanation
- **`docs/iam-plan.md`:** the roles match Lesson 11.3, and there are no basic roles for software
- **`docs/data-and-secrets.md`:** the edition is Enterprise, the machine is shared-core, and it has your cost estimate
- **`docs/gcp-setup.md`:** every manual step is listed with a reason
- **`Makefile`:** `check` says `--stage 11`, and the Docker targets (including `docker-build-amd64`) are still there
- **Commit messages** would make sense to a stranger

If you find problems, fix them on your branch, commit and push. The pull request updates by itself.

## Update `CHANGELOG.md`

Before merging, review your Module 11 commits with
`git log checkpoint-10..HEAD --oneline` and add a `## [checkpoint-11]` section at the
top of `CHANGELOG.md` summarizing the relevant changes (Google Cloud project setup
docs, architecture and IAM plans, data and secrets plan, GitHub Cloud Build
connection, Terraform state bucket, `*.local.md` ignore rule, and stage 11 `make check`).
Commit and push `CHANGELOG.md` to `module-11`:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-11"
git push
```

When you're satisfied, click **Merge pull request** and confirm.

## Tag it

Bring the merged work back to your computer and create and push an annotated tag:

```
git switch main
git pull
git tag -a checkpoint-11 -m "Module 11: Google Cloud setup, IAM plan, data/secrets plan, GitHub connection, and Terraform state bucket"
git push origin checkpoint-11
git branch -d module-11
```

(If Git says the branch "is not fully merged" after a squash merge, confirm on GitHub that the pull request was merged, then use `git branch -D module-11`.)

Then run `make check` once on `main`, to be sure it all works from there.

## Compare with the reference

Open the reference repository's `checkpoint-11` branch (the link is on the course page), and compare it with yours. You don't need to match it. Look at:

- How does its `docs/gcp-setup.md` explain each manual step?
- What does its IAM plan give each service account, and why?
- Which Cloud SQL settings did it choose, and what cost did it estimate?
- How does it keep real values out of the repository?

If you get stuck in a later module, you can start from the reference checkpoint.

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 11 work:

1. Run `make check` (passing at stage 11), `gcloud config list`, and
   `gcloud services list --enabled` to show your active Google Cloud project,
   chosen US region, and enabled APIs.
2. Show your Terraform state bucket in Cloud Storage (confirming uniform
   access, public access prevention, and object versioning are enabled) and
   verify no billable Cloud Run services or Cloud SQL instances are running yet.
3. Walk through `docs/architecture.md`, `docs/iam-plan.md`,
   `docs/data-and-secrets.md`, and `docs/gcp-setup.md`, and run
   `git ls-files "*local.md"` to prove `gcp-handoff.local.md` and real secrets
   are not tracked in Git.
4. Explain in your own words why the Terraform state bucket and GitHub Cloud
   Build connection are created manually before Module 12, and why service
   accounts use least-privilege roles instead of basic roles.

## Optional: try it yourself

1. **Prove the bucket is private.** In the console, open **Cloud Storage**, choose your state bucket, and look at its **Permissions** tab. Only your own account should have access. Note what **public access prevention** says.
2. **See versioning work.** Put a small test file in the bucket, replace it with a changed one, and list the versions:

   ```
   echo first > test.txt
   gcloud storage cp test.txt gs://YOUR_PROJECT_ID-tfstate/test.txt
   echo second > test.txt
   gcloud storage cp test.txt gs://YOUR_PROJECT_ID-tfstate/test.txt
   gcloud storage ls --all-versions gs://YOUR_PROJECT_ID-tfstate/
   ```

   You should see two versions of `test.txt`. (This works in PowerShell as written.) Clean up afterwards:

   ```
   gcloud storage rm --all-versions gs://YOUR_PROJECT_ID-tfstate/test.txt
   ```

   macOS: `rm test.txt`. Windows: `Remove-Item test.txt`.

3. **Estimate your month.** Using the pricing pages, add up what a month of the planned setup would cost: the Cloud SQL instance, Cloud Run at low traffic, storage and secrets. Write the total and your budget alert side by side in your private notes. If the estimate is
   higher than your budget, decide which one to change *before* Module 12, not after.

## If something goes wrong

| What you see                                                          | Likely cause                                          | What to do                                                                                                                                                                     |
|-----------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `The bucket you tried to create already exists` or is `not available` | Bucket names are unique across all of Google Cloud    | Add a few more characters, such as a random suffix, to the name                                                                                                                |
| `Invalid bucket name`                                                 | It breaks the naming rules                            | Use lowercase letters, digits and hyphens. Start and end with a letter or digit                                                                                                |
| `API [storage.googleapis.com] not enabled`                            | The Cloud Storage API is off                          | Say yes if asked, or `gcloud services enable storage.googleapis.com`                                                                                                           |
| `PERMISSION_DENIED` creating the bucket                               | Wrong account or project                              | `gcloud auth list` and `gcloud config list`                                                                                                                                    |
| Row 5 of the checklist fails                                          | The second sign-in is missing or expired              | `gcloud auth application-default login`, then `set-quota-project`                                                                                                              |
| `installationState` isn't `COMPLETE`                                  | The GitHub step isn't finished                        | See Lesson 11.6, Steps 3 and 5                                                                                                                                                 |
| Row 9 shows a service or database                                     | Something from an optional exercise was left behind   | Delete it: `gcloud run services delete NAME --region=YOUR_REGION`, or `gcloud sql instances delete NAME`, then check again                                                     |
| `gcp-handoff.local.md` appears in `git status`                        | `.gitignore` is missing the pattern, or it's misspelt | Add `*.local.md` on its own line. If it was already committed, tell me in Discord before you push                                                                              |
| `make check` fails at stage 11 on `gcloud`                            | `gcloud` isn't on the path, or no one is signed in    | `gcloud --version`, `gcloud auth list`, `gcloud config get-value project`                                                                                                      |
| `make check` says stage 12 or Terraform is missing                    | An old copy of the script                             | Replace `verify_env.py` with the one from Appendix C. Terraform isn't checked until stage 12                                                                                   |
| `make check` fails on earlier stages                                  | Something changed since Module 10                     | Fix it as you did before. The messages say what to install                                                                                                                     |
| I committed a real project ID or bucket name                          | It's now in your public history                       | It isn't a password, so don't panic. Remove it from the files and commit. Decide whether it matters to you. If you ever commit a real secret, treat it as leaked and rotate it |
| `git branch -d module-11` refuses                                     | The pull request was squash-merged                    | Confirm on GitHub that it merged, then `git branch -D module-11`                                                                                                               |

## Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-11-review.txt` and write your own answers under each
question:

```text
# Module 11 Review

Lesson 01: The big picture
- What's the name for the "folder" that holds all your Google Cloud resources, permissions and billing?
  Answer:

- Which two journeys does the diagram show, and where do they meet?
  Answer:

- How does the app reach the database? What decides whether it's allowed to?
  Answer:

- What does the runtime service account allow the app to do? What *can't* it do, and why is that a good thing?
  Answer:

- Why are the database password and `SECRET_KEY` in Secret Manager instead of the image?
  Answer:

- If a build fails, do your users see an outage? Why or why not?
  Answer:

- Which row of the Compose translation table did you find most surprising?
  Answer:

- Which parts will you set up by hand in this module, and why can't Terraform do them?
  Answer:


Lesson 02: Projects, billing and APIs
- What are the three names a project has? Which one can never be changed?
  Answer:

- What does a billing account do? Can a project be linked to more than one at a time?
  Answer:

- Why do you enable `serviceusage.googleapis.com` and `cloudresourcemanager.googleapis.com` by hand, when Terraform could enable other APIs for you?
  Answer:

- Does a budget alert stop your spending? What does it actually do, and what *does* protect you from a surprise bill?
  Answer:

- Why did you sign in twice (`gcloud auth login` and `gcloud auth application-default login`)? Which tool uses which?
  Answer:

- Which things must you *not* write into `docs/gcp-setup.md`, and why? (Think about who can read your repository.)
  Answer:

- Why does the region matter more for a database than for most other things? Can you change it later?
  Answer:

- What are the factors for choosing a region, and why should Cloud Run, Cloud SQL and Artifact Registry share one?
  Answer:

- Where do you find the list of available regions, and why isn't there just one list?
  Answer:

- Why use a project just for this course?
  Answer:

- How would you remove everything you've made in this lesson?
  Answer:


Lesson 03: IAM and service accounts
- What are the three parts of an IAM rule? Give an example in a sentence.
  Answer:

- What's the difference between a permission and a role?
  Answer:

- Why is Editor the wrong role for TaskTrail's running app?
  Answer:

- What does `allUsers` mean, and where in TaskTrail will you meet it?
  Answer:

- What's the safe way for a running service to prove who it is? What's the unsafe way, and why is it unsafe?
  Answer:

- Why do you use two service accounts, one to run the app and one to build it?
  Answer:

- What does the Service Account User role let the build account do, and why is it needed to deploy?
  Answer:

- Why grant the Secret Accessor role on each secret instead of on the project?
  Answer:

- In `Permission 'run.services.create' denied`, what do the three parts of the permission name tell you?
  Answer:

- What should you check *before* assuming a `PERMISSION_DENIED` error needs a new role?
  Answer:


Lesson 04: Artifact Registry and Cloud Run
- What does Artifact Registry store, and why can't Cloud Run just use the image on your laptop?
  Answer:

- Read this path: `europe-west1-docker.pkg.dev/my-proj/tasktrail/web:v3`. What's each part?
  Answer:

- Why shouldn't a production deploy depend on the `latest` tag?
  Answer:

- What's the difference between a service, a revision and an instance?
  Answer:

- What happens to a file written to an instance's disk when the instance stops? What does that mean for the database?
  Answer:

- What is scaling to zero, and what are its two trade-offs?
  Answer:

- Why does TaskTrail need `--port=8000`? What happens if you forget it?
  Answer:

- What does "allow public access" really change in IAM? What can `allUsers` do, and what *can't* they do?
  Answer:

- Why does a failed revision not take your site down?
  Answer:

- Why do you cap the maximum number of instances?
  Answer:

- Why is it fine to put a throwaway `SECRET_KEY` on the command line today, but never for the real service?
  Answer:


Lesson 05: Cloud SQL and Secret Manager
- What are the three layers in Cloud SQL, and which one is the "server"?
  Answer:

- Why does a database cost money even when nobody is using it, when Cloud Run doesn't?
  Answer:

- What is the edition trap, and how do you avoid it?
  Answer:

- Which three things make the `/cloudsql` socket connection work?
  Answer:

- How does TaskTrail's `DATABASE_URL` change between Compose and Cloud Run? What about the code?
  Answer:

- Why is the database *user* different from the service account? What does each one decide?
  Answer:

- What's the difference between a secret and a version? How do you rotate a secret?
  Answer:

- Why pin a secret version instead of using `latest`?
  Answer:

- When does Cloud Run read a secret, and what happens if it can't?
  Answer:

- Which of TaskTrail's settings are secrets, and which aren't? Why is `TASKTRAIL_ENV` left out of Secret Manager?
  Answer:

- Why is Terraform's state file sensitive?
  Answer:

- Name two ways to stop paying for a database you aren't using, and what each one costs you.
  Answer:


Lesson 06: Cloud Build and GitHub
- What does Cloud Build do that you did by hand in Lesson 11.4? Why is it better for a team?
  Answer:

- What is a build config? What do `steps`, `args` and a substitution like `${SHORT_SHA}` mean?
  Answer:

- What's a trigger? What are the parts of TaskTrail's trigger?
  Answer:

- What does "continuous deployment" mean for TaskTrail, and why does that make pull-request review more important?
  Answer:

- Why does the trigger run as `tasktrail-build` instead of a default account? What are two things a build running as your own account needs?
  Answer:

- What does the Cloud Build GitHub App let Google do? Which repositories did you allow?
  Answer:

- Why can't Terraform click the GitHub consent screen? What would it need instead, and why does the course avoid that?
  Answer:

- What do you hand to Terraform in Module 12 from this lesson?
  Answer:

- How would you revoke the access you've granted?
  Answer:

- Which two parts of the diagram's left-hand side did you set up by hand today, and which will Terraform create?
  Answer:
```

When you've answered every question, commit and push `docs/module-11-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-11-review.txt
git commit -m "Add Module 11 written review answers"
git push
```

Once it is on `main`, open `docs/module-11-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-11-review.txt`)
and send that link to your instructor.

## Check yourself

- What is Terraform's state, and why is it a problem if you lose it?
- Why keep the state in a bucket instead of on your laptop? Name three reasons.
- Why must that bucket be private? What could someone find in it?
- What do uniform access, public access prevention and versioning each protect against?
- Which items on the checklist did you have to do by hand, and which lesson did each come from?
- Why does the credentials check hide the token's output?
- Why keep real project values in a `*.local.md` file instead of the committed docs?
- What did stage 11 of the check script add? Why does Terraform's check wait until stage 12?
- Looking at the diagram from Lesson 11.1, point to each box and say whether it exists today, and who creates it.
- What's the first thing you'll do in Module 12?

## What's next

The preparation is done. In **Module 12** you'll install **Terraform** and write the code that builds the boxes in the diagram: the service accounts, the registry, the database, the secrets, the Cloud Run service and the build trigger. You'll plan, apply, look at the result in the console, and then **destroy** it
all again with a single command, which is how you keep the bill small.

| [← Previous: Lesson 06](06-cloud-build-and-github.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
