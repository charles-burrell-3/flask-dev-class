| [← Previous: Lesson 01](01-infrastructure-as-code-and-your-first-plan.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 12: Terraform
## Lesson 02: The Google provider, state in your bucket, and enabling APIs

## What you'll learn

In Lesson 12.1 you practised on files in a folder. Now the real work begins. You'll start the actual Terraform configuration for TaskTrail, connect it to your Google Cloud project, store its **state** in the private bucket you made in Lesson 11.7, and use code to **switch on the APIs** the rest of the module needs.

This is the first lesson that talks to Google Cloud. It creates nothing that costs money: enabling an API is free, and the state file is a few kilobytes.

By the end of this lesson you'll be able to:

- Lay out an `infra` folder with separate files for separate jobs
- Configure the **Google provider** with your project and region, without writing either into a file that goes to Git
- Pin the **provider version** and the Terraform version
- Explain why a **backend** can't use variables, and pass the bucket name in with a **partial configuration**
- Move Terraform's **state** into your private bucket, and find it there
- Enable APIs with `google_project_service`, using `for_each`
- Explain why `disable_on_destroy = false` is the right choice here
- Run your first `plan` and `apply` against Google Cloud, and read the plan

Make sure you're on your `module-12` branch, you've finished Lesson 12.1, and your Module 11 checklist passes. Keep your private `gcp-handoff.local.md` file open: it holds your project ID, region and bucket name.

## Step 1: Check you're ready

You need three things from Module 11. Check them now, because Terraform's error messages for a missing one can be confusing.

**1. The Terraform credentials work.** This is the second sign-in from Lesson 11.2, the one Terraform uses. The command prints nothing secret:

macOS Terminal:

```bash
gcloud auth application-default print-access-token > /dev/null && echo "Terraform credentials OK"
```

Windows PowerShell:

```powershell
gcloud auth application-default print-access-token | Out-Null; if ($LASTEXITCODE -eq 0) { "Terraform credentials OK" }
```

If it doesn't print `Terraform credentials OK`, run `gcloud auth application-default login`, then `gcloud auth application-default set-quota-project YOUR_PROJECT_ID`.

**2. The state bucket exists.** Replace `YOUR_PROJECT_ID`:

```
gcloud storage buckets describe gs://YOUR_PROJECT_ID-tfstate
```

You should see the bucket, with versioning on. If not, go back to Lesson 11.7.

**3. The two bootstrap APIs are on.** These are the ones Terraform needs in order to enable everything else:

```
gcloud services list --enabled --filter="config.name:(serviceusage.googleapis.com cloudresourcemanager.googleapis.com)"
```

You should see both listed.

## Step 2: Lay out the folder

Terraform reads **every `.tf` file in a folder** as one configuration, so the file names are only for your benefit. The convention is one file per topic, which keeps each file short. Create the folder and the files:

macOS Terminal:

```bash
mkdir -p infra
cd infra
touch versions.tf provider.tf variables.tf apis.tf
```

Windows PowerShell:

```powershell
mkdir infra
cd infra
New-Item versions.tf, provider.tf, variables.tf, apis.tf -ItemType File
```

| File           | What goes in it                                                    |
|----------------|--------------------------------------------------------------------|
| `versions.tf`  | Which Terraform and provider versions, and where the state is kept |
| `provider.tf`  | How to connect to Google Cloud                                     |
| `variables.tf` | The values you supply (your project and region)                    |
| `apis.tf`      | The APIs to switch on                                              |

From now on, **every Terraform command in this module is run from inside `infra`**. The lessons will remind you.

## Step 3: Keep real values out of Git

Your repository is public, and a project ID is something you keep out of it. So no file you commit will contain your real project ID, region or bucket name. Real values go in two files that Git ignores, and **example files with placeholders** show what they look like.

Open `.gitignore` in the repository root and add one line under the Terraform entries from Lesson 12.1:

```
*.local.hcl
```

(`*.tfvars` is already ignored. Now so is any `.local.hcl` file.)

Now create the two **real** files, which stay on your machine. In `infra`, create `terraform.tfvars`:

```hcl
project_id = "YOUR_PROJECT_ID"
region     = "YOUR_REGION"
```

and `backend.local.hcl`:

```hcl
bucket = "YOUR_PROJECT_ID-tfstate"
```

Replace the placeholders with the real values from `gcp-handoff.local.md`.

Then create the two **example** files, which you do commit. `terraform.tfvars.example`:

```hcl
project_id = "<your project ID>"
region     = "<your region, for example us-central1>"
```

and `backend.local.hcl.example`:

```hcl
bucket = "<your project ID>-tfstate"
```

Check that Git agrees. From the repository root:

```
git status
```

You should see `.gitignore` as modified, and the two `.example` files (and later the `.tf` files) as new. You should **not** see `terraform.tfvars` or `backend.local.hcl`. If you do, the `.gitignore` lines are wrong, so fix them before going on.

## Step 4: `versions.tf`: versions and the backend

Open `infra/versions.tf` and write:

```hcl
terraform {
  required_version = ">= 1.5"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 8.0"
    }
  }

  backend "gcs" {
    prefix = "tasktrail"
  }
}
```

Three ideas here.

**`required_version`** says which Terraform versions this configuration is written for. `>= 1.5` means 1.5 or newer. If someone with an older Terraform tries to use it, they get a clear error instead of a confusing one.

**`required_providers`** is just like the `local` provider in Lesson 12.1, but for Google. `hashicorp/google` is the official provider. The constraint `~> 8.0` means "8.0 or any later 8.x, but never 9". When this lesson was written, version 8 was the current major release (it came out in September 2026). Pinning the major version protects you from a future version 9 changing something under you. If you're reading this much later and version 9 exists, keep `~> 8.0`. That is the whole point of pinning.

**The `backend` block** says where the state lives. `"gcs"` means Google Cloud Storage. A **prefix** is a folder-like path inside the bucket, so the state will be stored under `tasktrail/`. Notice what's *missing*: the `bucket`. You've put that in `backend.local.hcl`, and the next paragraph explains why.

### Why the bucket isn't in the file

Almost anywhere in Terraform you can write `var.something` to use a variable. **A backend block is the exception.** Terraform needs to know where the state is *before* it reads variables, so a backend can't use them. Your choices are to write the bucket name directly into the file, which would put your project ID in a public repository, or to leave it out and supply it when you run `terraform init`. Leaving a block incomplete and filling it in later is called a **partial configuration**, and it's what you've done. You'll supply the missing value in Step 7.

> HashiCorp's backend docs add a warning worth knowing: anything passed with `-backend-config` is saved inside the `.terraform` folder (and in saved plan files). A bucket name isn't a secret, and `.terraform` is ignored by Git, so that's fine here. But it's one more reason never to put a password in a backend setting. For sensitive credentials, use environment variables.

## Step 5: `variables.tf` and `provider.tf`

In `infra/variables.tf`, declare the two values you supply:

```hcl
variable "project_id" {
  description = "The Google Cloud project ID that everything is built in"
  type        = string
}

variable "region" {
  description = "The region for regional resources, chosen in Lesson 11.2"
  type        = string
}
```

A **variable** is an input to your configuration. It has a name, a **type**, and an optional description. There's **no default** on either of these, on purpose: if you forget to supply one, Terraform stops and asks, instead of quietly using a value that might be the wrong project. You supplied them in `terraform.tfvars`, which Terraform loads automatically (a file called exactly `terraform.tfvars` is read without any extra flag). You'll learn more about variables in the next lesson.

In `infra/provider.tf`, connect to Google Cloud:

```hcl
provider "google" {
  project = var.project_id
  region  = var.region

  user_project_override = true
  billing_project       = var.project_id
}
```

`project` and `region` are the **defaults** for every Google resource you write. When a resource doesn't say which project it belongs to, it uses this one. That means that you write your project ID in exactly one place.

The last two lines deal with a quirk of signing in as yourself. When Terraform uses your personal credentials (the `application-default login` from Lesson 11.2), Google can attribute the API calls to the wrong project for quota and billing, and some calls fail with a confusing message. Setting `user_project_override = true` and `billing_project` makes Terraform send every call as coming from **your project**. The provider's own getting-started guide suggests `user_project_override` for exactly this kind of quota and billing problem with `gcloud`-generated credentials. Your account needs permission to use the project's quota, and you have it, because you own the project. (If you later run Terraform as a service account, as a pipeline would, you'd configure this differently.)

## Step 6: `apis.tf`: switch on the APIs

Open `infra/apis.tf`:

```hcl
locals {
  required_apis = [
    "cloudresourcemanager.googleapis.com",
    "serviceusage.googleapis.com",
    "iam.googleapis.com",
    "artifactregistry.googleapis.com",
    "run.googleapis.com",
    "sqladmin.googleapis.com",
    "secretmanager.googleapis.com",
    "cloudbuild.googleapis.com",
  ]
}

resource "google_project_service" "apis" {
  for_each = toset(local.required_apis)

  service            = each.value
  disable_on_destroy = false
}
```

Let's take it a piece at a time.

**`locals`** is a block for naming a value that you use inside this configuration. It isn't an input, because nobody supplies it. Here it's just a tidy list of the APIs. You refer to it as `local.required_apis`.

**The list** is the eight APIs TaskTrail needs. They match the services you met in Module 11:

| API                                       | Used for                                                                                |
|-------------------------------------------|-----------------------------------------------------------------------------------------|
| `cloudresourcemanager` and `serviceusage` | The two bootstrap APIs from Lesson 11.2. Terraform needs them to manage everything else |
| `iam`                                     | Service accounts and roles (Lesson 12.4)                                                |
| `artifactregistry`                        | The image registry (Lesson 12.4)                                                        |
| `run`                                     | Cloud Run (Lesson 12.6)                                                                 |
| `sqladmin`                                | Cloud SQL (Lesson 12.5)                                                                 |
| `secretmanager`                           | Secrets (Lesson 12.5), and the GitHub token the build connection uses                   |
| `cloudbuild`                              | The build and the trigger (Lesson 12.6)                                                 |

You switched on the first two by hand. Listing them here too **doesn't break anything**: the provider's documentation says `apply` succeeds on services that are already enabled, and simply adds them to the state. It means the code now describes *everything* the project needs. If later lessons need another API, Terraform's error will name it, and you add it to this list.

**`resource "google_project_service" "apis"`** is one resource that says "this API is enabled in this project". The resource only works on public Google APIs, and it needs the Service Usage API itself to do its job, which is why that one is on the list. There's no `project =` line, so it uses the provider's default, your project.

**`for_each`** is how you create **many** resources from **one** block. It takes a collection and makes one copy per item:

- `toset(...)` turns the list into a **set** (a collection with no repeats and no order). `for_each` needs a set or a map.
- `each.value` is the current item. So the block makes eight copies, one for each API, and `service` is set to that API's name in each.

Terraform tracks each copy separately, named by its item: `google_project_service.apis["run.googleapis.com"]`, and so on. If you delete one line from the list, only that one is removed. If you add a line, only that one is added. This is much better than copying the block eight times.

### Why `disable_on_destroy = false`?

By default, when Terraform **destroys** an API resource it *disables the API*. The provider's documentation recommends `false` for most configurations, and it's the right call here, for three reasons:

- **You'll destroy often.** The habit from the overview is *apply, look, destroy*. You don't want to wait for eight APIs to switch off and on again every time.
- **Disabling can fail**, when other enabled services depend on the one you're disabling, and it can break things you made by hand.
- **Enabling an API costs nothing.** Leaving them on saves time and costs you no money.

With `false`, destroying removes the API from Terraform's *state* but leaves it switched on in Google Cloud.

## Step 7: `init`, with the backend

You're in the `infra` folder. Tidy and check your files:

```
terraform fmt
```

Now run `init`, passing in the file that holds your bucket name:

```
terraform init -backend-config=backend.local.hcl
```

This time `init` does more than in Lesson 12.1. It will:

1. Read the `gcs` backend, and fill in the missing `bucket` from your file
2. Connect to your bucket
3. Download the Google provider (a bigger download than `local`)

You should see:

```
Initializing the backend...

Successfully configured the backend "gcs"! Terraform will automatically
use this backend unless the backend configuration changes.

Initializing provider plugins...
- Finding hashicorp/google versions matching "~> 8.0"...
- Installing hashicorp/google v8.x.x...
...
Terraform has been successfully initialized!
```

If you ran `init` on files in an earlier lesson and Terraform offers to **copy existing state** to the new backend, answer `no` for now, then ask for help. You shouldn't have any, because you deleted the practice folder in Lesson 12.1.

Now validate:

```
terraform validate
```

You should see `Success! The configuration is valid.`

You'll need that `-backend-config=backend.local.hcl` part again whenever you run `terraform init` in a fresh folder, or after changing backend settings. It's easy to forget, so the next lesson turns it into a `make` target.

## Step 8: Plan, and read it carefully

```
terraform plan
```

The first thing Terraform does is **ask the real project what's there**. Then it prints one block per API. Here's the beginning of one (yours will have your project ID):

```
  # google_project_service.apis["run.googleapis.com"] will be created
  + resource "google_project_service" "apis" {
      + disable_on_destroy = false
      + id                 = (known after apply)
      + project            = "your-project-id"
      + service            = "run.googleapis.com"
    }

...

Plan: 8 to add, 0 to change, 0 to destroy.
```

Read it the way Lesson 12.1 taught you:

1. **The summary line.** `8 to add, 0 to change, 0 to destroy`. That's what you expect: eight APIs, nothing else.
2. **The project.** Look at `project = "..."` in each block. **Check that it's your project.** A typo in `terraform.tfvars` would send this to the wrong place, and this is where you'd catch it.
3. **`disable_on_destroy = false`** on every one.
4. **Every line is `+`.** Nothing is being changed or destroyed.

Notice that some of these APIs are already switched on in Google Cloud, but Terraform still says "will be created". That's because Terraform's *state* is empty. It means "added to what I manage", and it doesn't mean "newly switched on in Google Cloud".

## Step 9: Apply

```
terraform apply
```

Check the plan again, type `yes`, and wait. Enabling an API can take a little while, from a few seconds to a minute or more each, and Terraform enables several at once. You'll see lines like `Still creating... [10s elapsed]`, then:

```
Apply complete! Resources: 8 added, 0 changed, 0 destroyed.
```

**Check it with a different tool.** This is the habit from the module overview: after every apply, look at the result in Google Cloud itself.

```
gcloud services list --enabled --format="value(config.name)"
```

All eight should appear, among others that Google enables by default.

> **If an API fails with an error such as "Error waiting for Enable Service" or a 403 straight after enabling another**, wait a minute and run `terraform apply` again. Google's changes take a moment to spread, and Terraform will carry on from where it stopped.

## Step 10: Find your state in the bucket

Your state file is no longer on your laptop. Look in the bucket (replace `YOUR_PROJECT_ID`):

```
gcloud storage ls gs://YOUR_PROJECT_ID-tfstate/tasktrail/
```

You should see an object ending in `.tfstate`. The default workspace in Terraform is named `default`, so expect `default.tfstate`. The prefix `tasktrail/` is the "folder" from your backend block.

Because you turned on versioning in Lesson 11.7, Google keeps the older copies too. Run this and you'll see each version that has been saved:

```
gcloud storage ls --all-versions gs://YOUR_PROJECT_ID-tfstate/tasktrail/
```

That's your safety net. If a bad apply ever damages the state, an older version can be restored.

Check that nothing came back onto your laptop:

macOS Terminal:

```bash
ls
```

Windows PowerShell:

```powershell
dir
```

You should see your `.tf` files, the `.terraform` folder, `.terraform.lock.hcl` and your two local files, but **no `terraform.tfstate`**. The state now lives only in the bucket.

Ask Terraform what it's managing:

```
terraform state list
```

You should see eight `google_project_service.apis[...]` lines. And, as in Lesson 12.1, run `terraform plan` again:

```
terraform plan
```

It should say `No changes. Your infrastructure matches the configuration.` Same idempotence as before, now against a real cloud.

### What about locking?

HashiCorp's documentation says the `gcs` backend supports **state locking**. While one `plan` or `apply` is running, Terraform locks the state, so a second person (or a second terminal) can't change it at the same time. You won't see this working unless something goes wrong. If you ever get an `Error acquiring the state lock`, it means another run is active, or an earlier run crashed. See the table at the end of the lesson, and never delete a lock until you're sure nothing else is running.

## Step 11: Commit

Run `terraform fmt` again if you changed anything, then go to the repository root and look at what Git sees:

```
cd ..
git status
```

You should see:

- `.gitignore` (modified)
- `infra/versions.tf`, `infra/provider.tf`, `infra/variables.tf`, `infra/apis.tf`
- `infra/terraform.tfvars.example` and `infra/backend.local.hcl.example`
- `infra/.terraform.lock.hcl`

And you should **not** see `terraform.tfvars`, `backend.local.hcl`, the `.terraform` folder or anything ending in `.tfstate`. **Read that list before every commit in this module.** Then:

```
git add .gitignore infra
git commit -m "Add Terraform configuration: Google provider, GCS backend, APIs"
```

Before you add a folder wholesale like this, always run `git status` first. `git add infra` adds everything in it that isn't ignored. Here the ignore rules are what protect you, which is why you set them up before writing the files.

## Nothing to clean up

Unlike Lesson 12.1, you don't destroy anything at the end of this lesson. The APIs cost nothing, and they stay on either way. The state file in the bucket is a few kilobytes.

If you're curious, you can run `terraform destroy` and read what it plans. It will remove the eight entries from the state and leave every API enabled, because of `disable_on_destroy = false`. If you do, run `terraform apply` afterwards to put the entries back. It's safe, and it shows that `destroy` only removes what Terraform created and does exactly what the settings say.

## If something goes wrong

| What you see                                                                                      | Likely cause                                                                                | Fix                                                                                                                                                                      |
|---------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Error: No value for required variable`                                                           | `terraform.tfvars` is missing, misnamed, or you're not in `infra`                           | Check you're in `infra`, and that the file is called exactly `terraform.tfvars`                                                                                          |
| `Error: Variables not allowed` in the backend block                                               | You wrote `var.something` inside `backend "gcs"`                                            | Backends can't use variables. Put the value in `backend.local.hcl` and pass `-backend-config`                                                                            |
| `Backend initialization required`                                                                 | You ran `plan` or `apply` before `init`, or the backend settings changed                    | `terraform init -backend-config=backend.local.hcl`                                                                                                                       |
| `Failed to get existing workspaces: querying Cloud Storage failed: storage: bucket doesn't exist` | The bucket name in `backend.local.hcl` is wrong, or the bucket isn't there                  | Compare the name with `gcloud storage buckets describe gs://...`, and check the spelling                                                                                 |
| `Error 403` on the bucket                                                                         | Wrong account signed in, expired Terraform sign-in, or an IAM change that hasn't spread yet | Run the credentials check from Step 1. Then wait a few minutes and try again. IAM changes can take time                                                                  |
| `could not find default credentials`                                                              | The Terraform sign-in (application default) is missing                                      | `gcloud auth application-default login`, then `gcloud auth application-default set-quota-project YOUR_PROJECT_ID`                                                        |
| `Service Usage API has not been used in project ... or it is disabled`                            | The `serviceusage` API isn't on, or the call is being counted against the wrong project     | Do the check in Step 1 item 3. Make sure `user_project_override` and `billing_project` are in `provider.tf`. Then wait a minute and try again                            |
| `Cloud Resource Manager API has not been used`                                                    | The same problem with the other bootstrap API                                               | Enable it as in Lesson 11.2, wait a minute, and try again                                                                                                                |
| `no available releases match the given constraints`                                               | The provider version in `versions.tf` is mistyped, or you can't reach the registry          | Check `~> 8.0` is spelled exactly, and your internet connection                                                                                                          |
| `Error acquiring the state lock`                                                                  | Another Terraform command is running (maybe in another terminal), or one crashed            | Wait and try again. Only if you're certain nothing else is running, use the lock ID in the message with `terraform force-unlock LOCK_ID`                                 |
| The plan shows a project ID you don't recognise                                                   | A typo in `terraform.tfvars`                                                                | **Don't apply.** Fix the file and plan again                                                                                                                             |
| `Error waiting for Enable Service`                                                                | Google took too long, or a dependency wasn't ready                                          | Wait a minute and run `terraform apply` again                                                                                                                            |
| `git status` shows `terraform.tfvars`, `backend.local.hcl` or a `.tfstate` file                   | The `.gitignore` lines are missing or mistyped                                              | Fix them (Step 3 of Lesson 12.1, and Step 3 of this lesson). If you've already committed one, stop and ask for help, because it can't simply be deleted from Git history |
| `Error: Unsupported argument`                                                                     | A typo in an argument name                                                                  | Read the file and line in the message                                                                                                                                    |

## Check yourself

1. Why does the `backend` block not contain the bucket name? How does Terraform get it?
2. What does `~> 8.0` mean in `required_providers`? Why pin the version?
3. What do `project` and `region` in the provider block do for every resource you write later?
4. What does `for_each = toset(local.required_apis)` do? What does `each.value` refer to?
5. Why `disable_on_destroy = false`? Give two reasons.
6. Enabling an API costs nothing. Does that mean this lesson can't cost money?
7. After this apply, where is the state file? How can you find older versions of it?
8. Which two files hold your real values, and which two are safe to commit?
9. Your plan shows a project ID you don't recognise. What do you do?
10. Why is it a good habit to look at the result with `gcloud` after each apply?

<details>
<summary>Answers</summary>

1. Terraform needs to know where the state is before it can read variables, so a backend can't use them. You leave the bucket out of the block and pass it with `terraform init -backend-config=backend.local.hcl`, which is called a partial configuration.
2. "Version 8.0 or any newer 8.x, but not 9." Pinning protects you from a future major version changing things you rely on.
3. They're the defaults, so a resource that doesn't say which project or region it belongs to uses these. Your project ID is written in one place.
4. It creates one copy of the resource for each item in the set, one per API. `each.value` is the current item, an API name.
5. For example: you'll destroy often and don't want to wait for APIs to switch off and on; disabling can fail when other services depend on the API, and can break things; enabling costs nothing, so leaving them on is free.
6. No. This lesson doesn't create anything that costs money, but the lessons that follow do, and Cloud SQL is the main one. (Lesson 12.5 says so before you create it.)
7. In your private bucket, under `tasktrail/`, normally as `default.tfstate`. Versioning keeps older copies, and `gcloud storage ls --all-versions` lists them.
8. `terraform.tfvars` and `backend.local.hcl` hold your real values. `terraform.tfvars.example` and `backend.local.hcl.example` are the safe ones to commit.
9. Don't apply. Fix `terraform.tfvars` and run the plan again.
10. Because `apply` saying "complete" only means Terraform thinks it worked. Checking with a different tool proves it did.

</details>

## What's next

In Lesson 12.3 you'll tidy the foundations before building on them. You'll learn more about **variables**, with types and validation rules, add **outputs** that print useful facts, and add `make` targets so that `init`, `plan`, `apply` and `destroy` are each one short command, with the backend setting and variables already taken care of. Then in Lesson 12.4 you'll create your first real resources: the service accounts and the registry.

| [← Previous: Lesson 01](01-infrastructure-as-code-and-your-first-plan.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
