| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-the-google-provider-state-in-your-bucket-and-enabling-apis.md) |
|:----------------------------------|:------------------------------------------------:|--------------------------------------------------------------------------------------:|

# Module 12: Terraform
## Lesson 01: Infrastructure as code, and your first plan

## What you'll learn

In Module 11 you learned what every box on the diagram is. Now you'll learn the tool that builds them for you. This first lesson is a **free practice run**: you'll install Terraform and use it to create nothing more exciting than a text file on your own laptop. No Google Cloud, no billing, nothing to clean up in a console. The point is to get comfortable with Terraform's rhythm *before* it touches anything that costs money.

By the end of this lesson you'll be able to:

- Explain **infrastructure as code**, and what **declarative** means
- Install Terraform and check that it works
- Write a small configuration in **HCL**, Terraform's language: a provider, and a resource
- Run the everyday cycle: `init`, `fmt`, `validate`, `plan`, `apply` and `destroy`
- Read a **plan**, and say what each `+`, `~`, `-` and `-/+` means
- See what the **state** is, and why it must never go into Git
- Watch Terraform notice **drift**, and repair it
- Add the Terraform entries to `.gitignore`

Make sure you're on your `module-12` branch (see the start of the module), and that Module 11 is merged.

## Step 1: What "infrastructure as code" means

**Infrastructure** is the stuff your app runs on: servers, databases, networks, accounts, permissions. In Module 11 you made some of it by hand, clicking in a web console and typing `gcloud` commands. That works, but it has problems:

- **You can't repeat it.** To build the same thing again, you have to remember every click.
- **You can't review it.** Nobody can read a pull request of your clicks.
- **You can't undo it cleanly.** You have to remember what you made, and delete each piece.
- **It drifts.** Over time, nobody is sure what's actually there.

**Infrastructure as code** (often shortened to **IaC**) means you write the setup down as text files, keep them in Git, and let a tool read them and make the real world match.

### Declarative, not step-by-step

There are two ways to tell someone how to get a cup of tea.

- **Step by step (imperative):** "Boil the kettle. Put a tea bag in a cup. Pour the water. Wait three minutes."
- **Describe the result (declarative):** "I'd like a cup of tea."

Terraform is **declarative**. You never write "create a database". You write "there is a database, with this name and this setting", and Terraform works out the steps. The big benefit is that if the database already exists, Terraform does nothing, and if it exists but a setting differs, Terraform changes only that setting. You can run the same files over and over, and the result is the same.

### What Terraform is made of

| Word              | What it means                                                                                                                |
|-------------------|------------------------------------------------------------------------------------------------------------------------------|
| **Configuration** | Your `.tf` files: a description of what should exist                                                                         |
| **Provider**      | A plugin that knows how to talk to one platform. There's one for Google Cloud, one for AWS, one for Azure, and hundreds more |
| **Resource**      | One thing that should exist: a service account, a database, a file                                                           |
| **State**         | Terraform's record of what it has built                                                                                      |
| **Plan**          | A preview of exactly what Terraform *would* do to get from what exists to what you described                                 |
| **Apply**         | Doing it                                                                                                                     |

The same Terraform works on every cloud. Only the provider and the resource names change. If you looked at Appendix F, you'll remember that the *ideas* are the same everywhere, and this is why learning Terraform pays off beyond this course.

## Step 2: Install Terraform

Terraform is a single program, and you install it with the package manager you already use.

macOS Terminal. Homebrew's main list no longer includes Terraform, so you add HashiCorp's own list (a "tap") first:

```bash
brew tap hashicorp/tap
brew install hashicorp/tap/terraform
```

Windows PowerShell, opened **as Administrator**:

```powershell
choco install terraform -y
```

HashiCorp's install page notes that it doesn't maintain the Chocolatey package. It's convenient, and it's usually current, but if you ever need the very latest version, HashiCorp's site has a manual download.

Now **close the terminal and open a new one**, so it finds the new program. Then check:

```
terraform version
```

You should see a line like `Terraform v1.x.x`, and your operating system. The exact number doesn't matter for this module.

> **A note on OpenTofu.** In 2023 Terraform's license changed, and an open-source copy called **OpenTofu** appeared. Its commands are nearly identical (`tofu plan`, `tofu apply`). This course uses Terraform, but if your workplace uses OpenTofu, almost everything you learn here carries across.

## Step 3: Make a practice folder, and protect your repository

Terraform files live in your repository, in a folder called `infra`. For now you'll use a scratch folder inside it that you'll delete at the end of this lesson.

macOS Terminal:

```bash
mkdir -p infra/practice
```

Windows PowerShell:

```powershell
mkdir infra/practice
```

Before you create anything, take care of something important. Terraform produces files that must **never** be committed:

- **State files** (`terraform.tfstate`). In a few lessons they'll contain real passwords.
- **The `.terraform` folder**, which holds downloaded provider programs. They're large, and anyone can download them again.
- **Variable files** (`*.tfvars`), which are where real values such as your project ID usually go.

Open `.gitignore` in VS Code and add these lines at the end:

```
# Terraform
.terraform/
*.tfstate
*.tfstate.*
*.tfvars
crash.log
crash.*.log
```

One file you **do** commit is `.terraform.lock.hcl`, which Terraform creates for you. It records exactly which provider versions you used, so everyone gets the same ones. You'll meet it in a moment.

Check that Git agrees the lines are working. This shows the file Git would add:

```
git status
```

You should see `.gitignore` as modified, and nothing else yet.

## Step 4: Write your first configuration

Open VS Code and create a new file at `infra/practice/main.tf`. Terraform reads every file ending in `.tf` in a folder as one configuration, and `main.tf` is the usual name for the first one.

```hcl
terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

resource "local_file" "hello" {
  filename = "${path.module}/hello.txt"
  content  = "Hello from Terraform!\n"
}
```

Let's read it.

**The `terraform` block** says which providers this configuration needs. Here that's `local`, a small provider from HashiCorp that can create files on your own computer. It's the safest provider there is, which makes it perfect for practice. The `source` is where to download it from. The `version = "~> 2.5"` means "version 2.5 or any later 2.x, but not 3". That protects you from a surprise major change.

**The `resource` block** describes one thing that should exist. It has two labels:

- `"local_file"` is the **type**: what kind of thing it is. The first part, `local`, tells Terraform which provider owns it.
- `"hello"` is the **name**: your own label for it, used to refer to it from other parts of the code. It's `local_file.hello` everywhere else.

Inside the braces are the **arguments**: `filename`, and `content`. The `${path.module}` part is the folder this configuration is in, so the file appears right next to `main.tf`. The `\n` at the end of the content is a new line.

Notice what's *not* there: no instruction to "check whether the file exists first" and no "overwrite". You describe the end result. Terraform works out the rest.

## Step 5: `terraform init`

Move into the folder:

```
cd infra/practice
```

Then run:

```
terraform init
```

`init` prepares the folder. It reads your configuration, sees that you need the `hashicorp/local` provider, **downloads** it, and records what it did. You'll see something like:

```
Initializing the backend...

Initializing provider plugins...
- Finding hashicorp/local versions matching "~> 2.5"...
- Installing hashicorp/local v2.5.x...
- Installed hashicorp/local v2.5.x (signed by HashiCorp)

Terraform has created a lock file .terraform.lock.hcl to record the provider
selections it made above. Include this file in your version control repository
so that Terraform can guarantee to make the same selections by default when
you run "terraform init" in the future.

Terraform has been successfully initialized!
```

Two things were created:

- **`.terraform/`**, with the downloaded provider inside. Ignored by Git.
- **`.terraform.lock.hcl`**, a short text file listing the exact provider version. **You commit this one.**

You run `init` once per folder, and again whenever you add a provider or change where state is stored. If you're ever unsure, running it again is harmless.

## Step 6: `terraform fmt` and `terraform validate`

Two quick checks, and both are free and instant.

```
terraform fmt
```

`fmt` tidies your files into the standard style (aligned equals signs, consistent indentation). It prints the names of any files it changed, and prints nothing if everything was already tidy. Make this a habit before every commit, the same way you run `ruff` on Python.

```
terraform validate
```

`validate` checks that the configuration makes sense: that your syntax is right and the arguments exist. You should see:

```
Success! The configuration is valid.
```

### Break it on purpose

Change `content` to `contents` in `main.tf` (one extra letter), save, and run `validate` again:

```
terraform validate
```

You'll get an error that names the file and line, and tells you the argument isn't expected. That's the point: Terraform catches a typo before it can touch anything. Put it back, then run `terraform validate` once more to confirm you see `Success!`.

> `validate` doesn't contact any cloud and doesn't know whether your *values* are right. It can tell you that `region` is a real argument, but not that your region exists. That's what `plan` is for.

## Step 7: `terraform plan`, and how to read it

```
terraform plan
```

Terraform compares what you described with what exists (nothing yet) and prints what it **would** do. **It changes nothing.** The output looks like this (the exact lines vary a little between provider versions):

```
Terraform will perform the following actions:

  # local_file.hello will be created
  + resource "local_file" "hello" {
      + content              = <<-EOT
            Hello from Terraform!
        EOT
      + content_base64sha256 = (known after apply)
      + filename             = "./hello.txt"
      + id                   = (known after apply)
      ...
    }

Plan: 1 to add, 0 to change, 0 to destroy.
```

Take it slowly. This is the most important skill in the whole module.

| Symbol                | Meaning                                                                                             | Think                                              |
|-----------------------|-----------------------------------------------------------------------------------------------------|----------------------------------------------------|
| `+`                   | Will be **created**                                                                                 | New thing                                          |
| `-`                   | Will be **destroyed**                                                                               | Gone for good                                      |
| `~`                   | Will be **changed in place**                                                                        | Same thing, new setting                            |
| `-/+`                 | Will be **destroyed and re-created** (a "replace")                                                  | Gone, then new. If it holds data, the data is lost |
| `(known after apply)` | Terraform can't know this value until the thing exists, for example an ID that the platform invents | Fine                                               |

And the last line is the summary: **how many to add, change and destroy**. Look at that line first, every time. If you expected to add one thing and the plan says it will destroy three, stop and read why.

> **Why this matters so much.** In the next lessons the thing being destroyed could be a database. The plan is where you catch that, *before* it happens, for free.

## Step 8: `terraform apply`

```
terraform apply
```

Terraform prints the same plan again, then asks:

```
Do you want to perform these actions?
  Terraform will perform the actions described above.
  Only 'yes' will be accepted to approve.

  Enter a value:
```

Type the whole word `yes` and press Enter. (A plain `y` isn't accepted. That's deliberate.) You'll see:

```
local_file.hello: Creating...
local_file.hello: Creation complete after 0s [id=...]

Apply complete! Resources: 1 added, 0 changed, 0 destroyed.
```

Look at the file it made:

macOS Terminal:

```bash
cat hello.txt
ls
```

Windows PowerShell:

```powershell
Get-Content hello.txt
dir
```

You should see `Hello from Terraform!`, and a new file called `terraform.tfstate` in the list.

## Step 9: The state

That `terraform.tfstate` file is the **state**: Terraform's memory of what it built. Open it in VS Code.

It's plain text (JSON), and you can read it. Find:

- `"resources"`, containing an entry for `local_file` named `hello`
- Inside it, the `filename` and `content` you wrote, plus the `id`

Now imagine this resource were a database user. The state would contain the **password**, in plain text, right there. That's why:

- **State is sensitive.** You treat it like a password file.
- **It's ignored by Git.** You added `*.tfstate` in Step 3. Run `git status` now and check that `terraform.tfstate` does *not* appear.
- **In the next lesson it moves** to the private bucket you made in Lesson 11.7, so it lives somewhere safe and shared instead of on your laptop.

You can also ask Terraform about its state with commands, instead of reading the file:

```
terraform state list
terraform show
```

`state list` prints one line per thing Terraform is managing: `local_file.hello`. `show` prints the details.

## Step 10: Run it again, and nothing happens

```
terraform plan
```

You'll see:

```
No changes. Your infrastructure matches the configuration.
```

This is the heart of **declarative**. You described a file, the file exists, so there's nothing to do. You can run `apply` a hundred times and it makes no difference. This property is called **idempotence**, and it's what makes IaC safe to run repeatedly.

## Step 11: Change the code, read the plan

Edit `content` in `main.tf`:

```hcl
  content  = "Hello again, from a changed file!\n"
```

Save, and run:

```
terraform plan
```

This time the plan isn't `+`. Terraform knows the file exists and its content differs. For this resource, expect the plan to show the resource being **replaced** (`-/+`), with a note beside `content` that says `# forces replacement`. Some settings can be changed in place, and others can't. The plan tells you which, before you commit to anything. Read the summary line: `1 to add, 0 to change, 1 to destroy`.

Apply it:

```
terraform apply
```

Type `yes`, then check that the file's contents changed. Notice that Terraform also created `terraform.tfstate.backup`, a copy of the previous state, as a small safety net.

## Step 12: Drift

**Drift** is when the real world stops matching what Terraform believes. Create some on purpose. Delete the file by hand:

macOS Terminal and Windows PowerShell (this works in both):

```
rm hello.txt
```

Terraform doesn't know you did that. Now ask it:

```
terraform plan
```

It checks reality first, notices the file is gone, and plans to **create it again**: `Plan: 1 to add, 0 to change, 0 to destroy`. Apply it and the file returns.

```
terraform apply
```

Drift is how an unwanted change gets noticed, whether it was a teammate clicking in a console or an accident. In Lesson 12.7 you'll cause drift on Google Cloud and see exactly the same thing.

## Step 13: Destroy what you made

```
terraform destroy
```

`destroy` plans to remove everything in the state, shows you, and asks for `yes`. The plan will be all `-`: `Plan: 0 to add, 0 to change, 1 to destroy`. Type `yes`:

```
Destroy complete! Resources: 1 destroyed.
```

Check that the file is gone, and that Terraform agrees:

```
terraform state list
```

It should print nothing. Terraform removes what it created, and *only* what it created. This is the command that will save you money in Lesson 12.5 and beyond.

## Step 14: Clean up and commit

Leave the folder, and delete the practice folder:

macOS Terminal:

```bash
cd ../..
rm -r infra/practice
```

Windows PowerShell:

```powershell
cd ../..
Remove-Item -Recurse -Force infra/practice
```

That removes the practice files, the state and the downloaded provider. Check what's left to commit:

```
git status
```

You should see only `.gitignore`. Commit it:

```
git add .gitignore
git commit -m "Ignore Terraform state, providers and variable files"
```

If you see `infra/` or `hello.txt` listed, you're still inside the practice folder or didn't delete it. Don't commit them.

> **Why throw the practice away?** It did its job. The real configuration starts fresh in Lesson 12.2, in `infra/` itself, with Google Cloud as the provider.

## The cycle you just learned

You'll use these in this order in every lesson from now on:

| Command              | What it does                                          | Changes anything? |
|----------------------|-------------------------------------------------------|-------------------|
| `terraform init`     | Downloads providers, prepares the folder              | Only your folder  |
| `terraform fmt`      | Tidies the files                                      | Only your files   |
| `terraform validate` | Checks syntax and arguments                           | No                |
| `terraform plan`     | Shows what *would* change                             | No                |
| `terraform apply`    | Makes the change, after you type `yes`                | **Yes**           |
| `terraform destroy`  | Removes everything in the state, after you type `yes` | **Yes**           |

The first four are always safe. The last two ask first. Learn to read the plan, and you'll rarely be surprised by an apply.

## If something goes wrong

| What you see                                                                       | Likely cause                                                                | Fix                                                                                                                    |
|------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| `terraform: command not found` (macOS), or `not recognized` (Windows)              | The terminal started before the install finished                            | Close the terminal, open a new one, try again                                                                          |
| `choco` says you need to run as administrator                                      | PowerShell isn't elevated                                                   | Close it, reopen it with **Run as administrator**                                                                      |
| `brew install hashicorp/tap/terraform` can't find the formula                      | The tap wasn't added                                                        | Run `brew tap hashicorp/tap` first, then install again                                                                 |
| `Error: No configuration files`                                                    | You're in the wrong folder                                                  | `cd infra/practice`, and check `main.tf` is there with `ls` or `dir`                                                   |
| `Error: Failed to query available provider packages`                               | `init` couldn't download the provider (no internet, or a firewall or proxy) | Check your connection and try again. On a work network, ask whether downloads from `registry.terraform.io` are blocked |
| `Error: Unsupported argument`                                                      | A typo in an argument name, or in `required_providers`                      | Read the file and line it names, and compare with the code in this lesson                                              |
| `Error: Inconsistent dependency lock file` or `Required plugins are not installed` | You skipped `init`, or the folder changed                                   | Run `terraform init` again                                                                                             |
| The prompt says `Only 'yes' will be accepted`                                      | You typed `y`                                                               | Type the whole word `yes`                                                                                              |
| `plan` shows a change right after `apply`                                          | You edited a file in between                                                | Save your files and plan again. If it still happens, read the plan to see which value differs                          |
| `terraform fmt` changed my file                                                    | That's what it's for                                                        | Look at `git diff` (if committed), or just keep the result                                                             |
| `git status` shows `terraform.tfstate` or `.terraform/`                            | The `.gitignore` lines are missing or mistyped                              | Fix the lines from Step 3. If you already committed a state file, tell someone now, because it may contain secrets     |

## Check yourself

1. In one sentence, what does *declarative* mean?
2. What is a **provider**? What is a **resource**?
3. What's the difference between `plan` and `apply`?
4. In a plan, what do `+`, `~` and `-/+` mean? Which should make you stop and read carefully if the resource holds data?
5. What is the **state**, and why must it never go into Git?
6. Which Terraform file **should** you commit that Terraform creates for you?
7. You run `terraform apply` twice in a row. What does the second one do, and what's that property called?
8. A teammate deletes a resource by hand in a console. What will the next `plan` show, and what's this called?

<details>
<summary>Answers</summary>

1. You describe the result you want, not the steps, and the tool works out the steps.
2. A provider is a plugin that talks to one platform (Google Cloud, AWS, a local file system). A resource is one thing that should exist, such as a file, a service account or a database.
3. `plan` only shows what would change. `apply` makes the changes, after you type `yes`.
4. `+` is created, `~` is changed in place, `-/+` is destroyed and re-created. `-/+` (and `-`) deserve a careful read when data is involved, because the data goes with the old resource.
5. It's Terraform's record of what it built, and it can contain secrets such as passwords in plain text.
6. `.terraform.lock.hcl`, which pins the provider versions.
7. The second one finds nothing to do (`No changes`). The property is called idempotence.
8. The plan will show the resource being created again. This is called drift.

</details>

## What's next

In Lesson 12.2 you leave the practice folder and start the real configuration. You'll swap the `local` provider for the **Google provider**, point it at your project and region, and move Terraform's state into the private bucket from Lesson 11.7. Then you'll switch on the APIs you need from code, and run your first plan against Google Cloud.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-the-google-provider-state-in-your-bucket-and-enabling-apis.md) |
|:----------------------------------|:------------------------------------------------:|--------------------------------------------------------------------------------------:|
