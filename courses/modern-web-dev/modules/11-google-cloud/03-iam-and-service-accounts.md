| [← Previous: Lesson 02](02-projects-billing-and-apis.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-artifact-registry-and-cloud-run.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------------:|

# Module 11: Google Cloud foundations
## Lesson 03: IAM and service accounts

## What you'll learn

In Lesson 11.1 you saw a box around the Cloud Run service labelled "Runtime service account". This lesson is about what that box means. It's the most important idea in the module,
because almost every confusing error you'll meet on Google Cloud comes down to the same question: **who is asking, and are they allowed?**

By the end of this lesson you'll be able to:

- Describe an **IAM** rule in one sentence: *this principal has this role on this resource*
- Tell a **user**, a **service account** and `allUsers` apart, and say when each is used
- Explain what a **permission** is, what a **role** is, and why the **basic roles** (Owner, Editor, Viewer) are the wrong choice for software
- Explain **least privilege**, and apply it
- Say why you never create or download a **service account key** for TaskTrail
- Name the identities TaskTrail will use, and the exact roles each one gets
- Read a `PERMISSION_DENIED` error and work out what's missing
- Look at your project's IAM settings, and (optionally) create, use and delete a throwaway service account

There's nothing to install and nothing here costs money. Make sure you're on your `module-11` branch, with `gcloud` signed in and your project set (Lesson 11.2). Check:

```
gcloud config list
```

## Step 1: IAM in one sentence

**IAM** stands for *Identity and Access Management*. It's the system that answers one question every time something is done on Google Cloud: **is this allowed?**

Every rule in IAM has the same three parts:

> **This principal** has **this role** on **this resource**.

For example: *the account `tasktrail-run` has the role Cloud SQL Client on the project.* Each part has a meaning:

| Part          | What it is                                                 | Examples                                                |
|---------------|------------------------------------------------------------|---------------------------------------------------------|
| **Principal** | *Who* is asking. A person, a piece of software, or a group | You, a service account, a Google Group, `allUsers`      |
| **Role**      | *What they may do.* A named bundle of permissions          | Cloud SQL Client, Secret Manager Secret Accessor, Owner |
| **Resource**  | *What it applies to*                                       | A project, a secret, a repository, a service account    |

One rule like this is called a **binding**, and all the bindings on a resource make up its **policy**.

### Principals

| Principal             | Looks like                                                             | What it is                                                                  |
|-----------------------|------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| A **user**            | `user:you@example.com`                                                 | A person with a Google account. That's you, in the console and in `gcloud`  |
| A **service account** | `serviceAccount:tasktrail-run@YOUR_PROJECT_ID.iam.gserviceaccount.com` | An identity for *software*. No person, no password                          |
| A **group**           | `group:team@example.com`                                               | A set of people, so you can give a role to all of them at once              |
| **`allUsers`**        | `allUsers`                                                             | **Anyone on the internet, signed in or not.** Be very careful with this one |

That last one is dangerous, and it's also sometimes exactly what you want. TaskTrail is a public website, so in Lesson 11.4 you'll see Cloud Run's public-access setting, which is a binding that gives `allUsers`
the right to *call* the service (and only that). It's a deliberate choice, made on one resource, and never the way to give anything else access.

### Permissions and roles

A **permission** is one single thing that can be done, named in the form `service.resource.verb`. For example:

- `cloudsql.instances.connect`: connect to a Cloud SQL instance
- `secretmanager.versions.access`: read the value of a secret
- `run.services.create`: create a Cloud Run service

You almost never give out permissions one by one. You give out **roles**, which bundle the permissions that go together to do a job. There are three kinds:

| Kind           | Example                                                                                                           | When to use it                                                                                                                                      |
|----------------|-------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Basic**      | Owner, Editor, Viewer                                                                                             | Almost never for software. They cover *every* service in the project. **Editor** can change almost everything, which is far more than any app needs |
| **Predefined** | Cloud SQL Client (`roles/cloudsql.client`), Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`) | Your normal choice. Google maintains them, and each one is about one service and one job                                                            |
| **Custom**     | A role you design yourself                                                                                        | Only when no predefined role is small enough. We won't need any                                                                                     |

You created your project, so you are its **Owner**. That's why you can do everything in the previous lesson. It's right for you, doing the setup, and it's exactly what the running app must **not** have.

### Where a rule applies, and how it spreads

Resources sit in a hierarchy, and a rule on a higher level flows *down* to everything below it. A role granted on the **project** applies to everything in the project. A role granted on a single **secret** applies to that secret only.

So there's a second way to be careful, besides picking a small role: **grant it as low down as you can.** Letting the app read *all* secrets in the project is wider than letting it read the two it needs. In Module 12, Terraform will grant secret access one secret at a time.

## Step 2: service accounts

A **service account** is an identity for a program. It has an email-style name:

```
tasktrail-run@YOUR_PROJECT_ID.iam.gserviceaccount.com
```

It's the thing that appears in logs, the thing you give roles to, and the thing a running service *becomes*. There are two ways a program can use one, and only one of them is good.

**The good way: attach it.** When you create a Cloud Run service, you say "run as this service account". Google then hands the running container short-lived credentials automatically, and the Google libraries find them on their own.
Nothing is stored. Nothing can be copied. There's no secret for you to look after. This is how TaskTrail works.

**The bad way: a key file.** You can also ask Google to create a **key**: a file that works like a password for the service account, and then put it on a laptop or in a repository. Don't. A key doesn't expire on its own, it can be copied
without anyone noticing, and many real-world breaches have started with a key left in a public repository. You've already learned this lesson from `.env`: **a secret that doesn't exist can't be leaked.**
For TaskTrail there is no reason to create a single service account key.

### The default service accounts

Google Cloud also creates some service accounts for you, and it's useful to know they exist and why we don't use them:

- **The Compute Engine default service account** has a name that starts with your project number: `PROJECT_NUMBER-compute@developer.gserviceaccount.com`. Unless you choose otherwise, Cloud Run services run as it. In many projects it holds
  broad permissions, so a service that runs as it is wildly over-trusted.
- **Google-managed service agents.** Services like Cloud Build and Cloud Run have accounts that Google creates and manages for its own behind-the-scenes work. You don't create them and shouldn't change them. Sometimes you need to give one a role. For
  example, in Lesson 11.6 the Cloud Build service agent will need to read the secret that holds your GitHub token.

Google changes which account Cloud Build uses by default from time to time, and it can depend on your organisation's settings. Google's own advice, in its Cloud Build and Cloud Run documentation, is to **specify your own service account**
following least privilege, instead of relying on a default. That's what we'll do.

## Step 3: TaskTrail's identities

Here's everyone and everything that will act on your project, with exactly what each needs. This is the plan for Module 12.

| Identity                      | Who or what it is                                                          | Roles it gets                                                                                                                           | Why                                                                                          | Exists today?                                                                                                          |
|-------------------------------|----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| **You**                       | A person, signed in with `gcloud`. In Module 12, Terraform runs as you     | **Owner** on the project (you already have it)                                                                                          | You need to set everything up. You'd use something smaller in a team                         | **Yes.** It came with the project                                                                                      |
| **`tasktrail-run`**           | The **runtime** service account. The Cloud Run service runs as this        | **Cloud SQL Client**, on the project. **Secret Manager Secret Accessor**, on each secret it needs                                       | To connect to the database and to read `SECRET_KEY` and the database password. Nothing else  | **No.** Terraform creates it in Module 12                                                                              |
| **`tasktrail-build`**         | The **build** service account. Cloud Build runs builds and deploys as this | **Artifact Registry Writer**, on the repository. A Cloud Run deploy role. **Service Account User**, on `tasktrail-run`. **Logs Writer** | To push images, deploy a revision, deploy *as* the runtime account, and write its build logs | **No.** Terraform creates it in Module 12                                                                              |
| **Cloud Build service agent** | Google-managed                                                             | **Secret Manager Secret Accessor**, on the GitHub token's secret only                                                                   | So Cloud Build can read the token it needs to talk to GitHub (Lesson 11.6)                   | **Not yet.** Google creates it when the Cloud Build API is switched on. You grant its role in Lesson 11.6 or Module 12 |

**So don't look for `tasktrail-run` or `tasktrail-build` in your project yet. They won't be there.** Nothing in this module creates them. This lesson is about understanding the plan, so that when Terraform creates them
in Module 12 you'll know exactly what each one is for and why it has the roles it has. The only identity that exists right now is **you**, and the only one you create in this lesson is the throwaway `demo-sa` in the optional exercise, which you delete again.

A few notes about this table:

- **`tasktrail-run` is the "box around Cloud Run"** in the diagram from Lesson 11.1. It really is that small: two roles.
- **"Service Account User" is the odd one out.** It's the permission to *act as* another service account. To deploy a Cloud Run service that runs as `tasktrail-run`, the deployer has to be allowed to use that identity. This stops someone with deploy rights from
  quietly running code as a more powerful account.
- **The build account's list is the least certain.** Google's documentation names Service Account User on the runtime account as a requirement for deploying a service. For the other roles, such as which Cloud Run role is the smallest that works, we'll confirm the exact
  set when we build it in Module 12, starting from the smallest and adding only what an error tells us is missing. Google also asks you to choose where build logs go when a build runs as your own account. We'll set that in Lesson 11.6.
- **The two service accounts have different jobs.** One *runs* the app and the other *ships* it. If they were the same account, anyone who could get into the running app could also deploy new code. Keeping them separate limits the damage.

## Step 4: least privilege, in practice

**Least privilege** means giving an identity the smallest set of permissions that gets its job done. You'll use these habits:

1. **Start with nothing, and add.** A new service account can do nothing. Add a role only when something fails for want of it.
2. **Choose the narrowest role.** Predefined roles over basic ones, always.
3. **Grant on the narrowest resource.** A secret rather than the project; one repository rather than all of them.
4. **No keys.** Attach the account to the thing that runs, instead.
5. **Name accounts for their job.** `tasktrail-run` tells you what it's for. `service-account-1` tells you nothing.
6. **One job, one account.** Don't reuse an identity because it's convenient.
7. **Look at the policy sometimes.** Anything that's there but unexplained is worth asking about.

## Step 5: reading a permission error

You'll meet this error often. Here's an example, shortened:

```
ERROR: (gcloud.run.deploy) PERMISSION_DENIED: Permission 'run.services.create' denied on resource
'projects/my-project/locations/us-central1' (or resource may not exist).
```

Read it in three parts:

1. **`PERMISSION_DENIED`**: it's an access problem, not a mistake in the command
2. **`run.services.create`**: the missing permission, in the form `service.resource.verb`
3. **the resource**: where it was refused

Then ask: **who was making the request?** (You, `tasktrail-build`, `tasktrail-run`?) and **which role contains that permission?** Search Google's IAM documentation for the permission name, or look it up in the console on the IAM page, where you can see what each role includes.
Then grant the **smallest role that includes it**, on the **narrowest resource** that makes sense.

Two cautions:

- **"…or resource may not exist."** Google words it this way on purpose. A typo in the project, region or name can look like a permission problem. Check the spelling first.
- **Changes take a moment.** A new binding can take a minute or two to apply. If it fails straight after you granted it, wait and retry before assuming you got it wrong.

## Step 6: look at your own project

This is a read-only look around. It costs nothing and changes nothing. List the rules on your project:

```
gcloud projects get-iam-policy YOUR_PROJECT_ID
```

You'll see a list of `bindings`. Find the one with `role: roles/owner` and your own account in `members`. That's you.

Then see which service accounts exist:

```
gcloud iam service-accounts list
```

A brand-new project may show none yet, or only a default one. **You will not see `tasktrail-run` or `tasktrail-build`** because they don't exist until Module 12. If `gcloud` says an API such as the IAM API needs to be enabled, say yes, since it's free. If you do, add a line to your `docs/gcp-setup.md` table saying that you
enabled it, as you did for the first two APIs.

You can see the same thing in the console under **IAM & Admin → IAM**. It shows each principal and its roles, which is the easier view when the policy gets long.

## Optional: try it yourself

Create a throwaway service account, give it the smallest role there is, look at it, and then remove everything. It costs nothing, and it makes the vocabulary real.

**1. Create it:**

```
gcloud iam service-accounts create demo-sa --display-name="Throwaway demo account"
```

**2. Give it a tiny role.** The **Browser** role lets an account look around the project's structure and nothing else:

```
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member="serviceAccount:demo-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/browser"
```

(PowerShell: use a backtick `` ` `` at the end of each line instead of `\`, or write it on one line.) If `gcloud` asks about a condition, choose `None`. Conditions are an advanced feature we don't use.

**3. See your rule in the policy:**

```
gcloud projects get-iam-policy YOUR_PROJECT_ID
```

Find the new binding: `roles/browser`, with your demo account under `members`. That's the whole IAM sentence: *this principal, this role, this resource.*

**4. Remove the rule, then the account:**

```
gcloud projects remove-iam-policy-binding YOUR_PROJECT_ID \
  --member="serviceAccount:demo-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/browser"

gcloud iam service-accounts delete demo-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com
```

Say yes when it asks you to confirm.

**5. Confirm it's gone:**

```
gcloud iam service-accounts list
```

You've now created an identity, given it a role on a resource, found the rule in the policy, and removed it again. Notice what you *didn't* do: you never made a key.

**Clean-up check.** The two removal commands in step 4 are the clean-up. A leftover service account isn't a cost problem, but it's an unexplained identity, which is exactly what Step 4 asks you not to leave around.

## Write it down

Make a short plan for the identities you'll create, so that Module 12 is a matter of writing down what you've already decided. Create `docs/iam-plan.md`. Roles are not secrets, so this file is safe to publish. Use `<project ID>` in
the account emails rather than your real one, because the repository is public.

```markdown
# IAM plan

## Identities

| Identity | Type | Roles | On what | Why |
| --- | --- | --- | --- | --- |
| Me | User | Owner | Project | I'm doing the setup. Terraform runs as me |
| `tasktrail-run@<project ID>.iam.gserviceaccount.com` | Service account (runtime) | Cloud SQL Client | Project | Connect to the database |
| `tasktrail-run@...` | | Secret Manager Secret Accessor | Each secret it reads | Read SECRET_KEY and the database password |
| `tasktrail-build@<project ID>.iam.gserviceaccount.com` | Service account (build) | Artifact Registry Writer | The repository | Push images |
| `tasktrail-build@...` | | A Cloud Run deploy role (to be confirmed) | The service or project | Deploy a new revision |
| `tasktrail-build@...` | | Service Account User | `tasktrail-run` | Deploy a service that runs as it |
| `tasktrail-build@...` | | Logs Writer | Project | Write build logs |
| Cloud Build service agent | Google-managed | Secret Manager Secret Accessor | The GitHub token secret | Talk to GitHub |

## Rules I'm following

- No service account keys, ever
- No basic roles (Owner, Editor, Viewer) for software
- Roles are granted on the narrowest resource I can
- Runtime and build use different accounts
```

Fill in the "Why" for any row where you're not sure of the reason. If a row is hard to explain, reread Step 3.

Commit it:

```
git add docs
git commit -m "Add an IAM plan for the runtime and build service accounts"
git push
```

## If something goes wrong

| What you see                                                       | Likely cause                                                                 | What to do                                                                                                                |
|--------------------------------------------------------------------|------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| `PERMISSION_DENIED` on `get-iam-policy`                            | You're signed in with a different account than the one that owns the project | `gcloud auth list` and `gcloud config list`. Switch with `gcloud config set account you@example.com`                      |
| `IAM Service Account Credentials API has not been used` or similar | A command needs the IAM API                                                  | Say yes when asked, or run `gcloud services enable iam.googleapis.com`. Add it to your setup record                       |
| `Service account demo-sa does not exist`                           | A typo, or it's already deleted                                              | `gcloud iam service-accounts list` to see what's there                                                                    |
| `The service account already exists`                               | You created it earlier                                                       | Use it, or delete it and create it again                                                                                  |
| Invalid service account name                                       | The ID breaks the naming rules                                               | 6 to 30 characters, lowercase letters, digits and hyphens, starting with a letter                                         |
| `Policy modification failed` or a prompt about conditions          | The command wants to know about IAM conditions                               | Choose `None`, or add `--condition=None`                                                                                  |
| `Role roles/xyz is not supported for this resource`                | That role can't be granted on that kind of resource                          | Check the role's page in Google's IAM documentation, or grant it on the project instead                                   |
| The binding doesn't seem to work straight away                     | IAM changes take a short time to apply                                       | Wait a minute or two and try again                                                                                        |
| `PERMISSION_DENIED ... (or resource may not exist)`                | A permission is missing, *or* a name is misspelt                             | Check spellings of project, region and resource first. Then work out the identity and the permission                      |
| I can't tell which role includes a permission                      | Role contents aren't obvious from names                                      | Search Google's IAM documentation for the permission name. The console's IAM page lets you inspect a role                 |
| I gave an account Owner "to make it work"                          | The temptation of the quick fix                                              | Remove it, work out the actual missing permission from the error, and grant only that                                     |
| I created a service account key file                               | You didn't need to, and it's now a secret on your disk                       | Delete the key in the console (IAM & Admin → Service Accounts → the account → Keys), delete the file, and never commit it |

## Check yourself

- What are the three parts of an IAM rule? Give an example in a sentence.
- What's the difference between a permission and a role?
- Why is Editor the wrong role for TaskTrail's running app?
- What does `allUsers` mean, and where in TaskTrail will you meet it?
- What's the safe way for a running service to prove who it is? What's the unsafe way, and why is it unsafe?
- Why do you use two service accounts, one to run the app and one to build it?
- What does the Service Account User role let the build account do, and why is it needed to deploy?
- Why grant the Secret Accessor role on each secret instead of on the project?
- In `Permission 'run.services.create' denied`, what do the three parts of the permission name tell you?
- What should you check *before* assuming a `PERMISSION_DENIED` error needs a new role?

## What's next

Now that you know who is allowed to do what, you can look at the first two services in the picture. In **Lesson 11.4** you'll learn about **Artifact Registry**, the shelf where your images are stored, and **Cloud Run**, the service
that runs them: what a revision is, how scaling to zero works, how the container's port is chosen, and what making a service public really means. There's an optional hands-on at the end where you push your own TaskTrail image and run it on Cloud Run.

| [← Previous: Lesson 02](02-projects-billing-and-apis.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-artifact-registry-and-cloud-run.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------------:|
