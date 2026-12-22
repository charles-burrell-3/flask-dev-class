| [← Previous: Lesson 04](04-artifact-registry-and-cloud-run.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-cloud-build-and-github.md) |
|:---------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

# Module 11: Google Cloud foundations
## Lesson 05: Cloud SQL and Secret Manager

## What you'll learn

TaskTrail has somewhere to run (Lesson 11.4). Now it needs somewhere to **remember things**, and a safe place to keep the passwords that unlock it. These are the two boxes on the right-hand side of the diagram: **Cloud SQL** and **Secret Manager**.

This lesson also has the **biggest cost warning in the module**, so we'll look at money as well as ideas.

By the end of this lesson you'll be able to:

- Tell a Cloud SQL **instance**, a **database** and a **database user** apart
- Choose the settings for TaskTrail's instance, including the **edition** trap that can quietly make it much more expensive
- Explain why a database is the main cost in this course, and how to stop and delete one
- Explain how a Cloud Run service reaches Cloud SQL through the **`/cloudsql` socket**, and write the connection URL
- Explain what a **secret**, a **version** and a **replication policy** are in **Secret Manager**
- Say which values are secrets, which are plain settings, and how the app receives both
- Know why Terraform's **state file** needs care once secrets are involved
- (Optional) Create, read and delete a secret, and look at the Cloud SQL creation page *without* creating anything

Make sure you're on your `module-11` branch.

> **Nothing in this lesson requires you to create a database.** Terraform will create it in Module 12. The optional exercises are cheap or free, and the one that *could* be expensive is deliberately a look-only exercise.

## Part 1: Cloud SQL

### What it is

**Cloud SQL** is a database server that Google runs for you. In Module 10 you ran PostgreSQL in a container on your laptop, with `postgres:16` in `compose.yaml`. Cloud SQL is the same database, except that Google takes care of the machine it runs on, the
operating system, the disk, the updates and the backups. You ask for a PostgreSQL server, and you get one.

It isn't free, and it's different from Cloud Run in an important way: **it never scales to zero.** A database has to be running to answer, so you pay for it by the hour while it exists, whether or not anyone is using it. Read the cost section below before you build one.

### Three layers

People mix these up, so it's worth fixing them in your head:

| Layer        | What it is                                                                     | In your Module 10 setup   | For TaskTrail  |
|--------------|--------------------------------------------------------------------------------|---------------------------|----------------|
| **Instance** | The database *server*: a machine with CPU, memory and disk, running PostgreSQL | The `db` container        | `tasktrail-db` |
| **Database** | A named collection of tables *inside* the server. One instance can hold many   | `POSTGRES_DB=tasktrail`   | `tasktrail`    |
| **User**     | A login that the database itself knows about, with a password                  | `POSTGRES_USER=tasktrail` | `tasktrail`    |

When you connect, you connect to an **instance**, say which **database** you want, and log in as a **user**. Your app does all three through one URL.

### Choosing settings

These are the decisions for TaskTrail, and the reason for each. Terraform will turn them into code in Module 12.

| Setting                 | Choice                                             | Why                                                                                                                                                                        |
|-------------------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Instance name**       | `tasktrail-db`                                     | Keep it **short**. Cloud Run's socket path has a length limit, and Google says the full connection name (`project:region:instance`) can't be longer than **71 characters** |
| **PostgreSQL version**  | 16 (`POSTGRES_16`)                                 | The same major version as the `postgres:16` you used in Module 10, so behaviour matches                                                                                    |
| **Region**              | The region you chose in Lesson 11.2                | Same region as Cloud Run, so queries are quick and you avoid cross-region charges                                                                                          |
| **Edition**             | **Enterprise**                                     | See the warning just below                                                                                                                                                 |
| **Machine size**        | A small **shared-core** type                       | The cheapest option, and plenty for learning. `gcloud`'s own help gives `db-g1-small` as an example of one                                                                 |
| **Storage**             | The smallest allowed                               | The course database is tiny                                                                                                                                                |
| **Availability**        | One zone (not "high availability")                 | High availability keeps a second copy ready and **roughly doubles the cost**. Not needed for learning                                                                      |
| **Public IP**           | Yes (the default), with **no authorized networks** | Cloud Run's connection doesn't use the open door, as explained below                                                                                                       |
| **Backups**             | Automatic backups on                               | Cheap protection. We'll fix the details in Module 12                                                                                                                       |
| **Deletion protection** | Off for the course                                 | So `terraform destroy` can remove it. On a real project you'd turn it **on**                                                                                               |

### The edition trap

Cloud SQL comes in two **editions**: **Enterprise** and **Enterprise Plus**. Enterprise Plus is the high-end one, with a higher availability guarantee (99.99% against 99.95% for Enterprise, according to Google's documentation) and larger machines. It costs more, and it has
**no shared-core machine types**. You can't get the cheap small machine with it.

The trap: when I read Google's documentation, **PostgreSQL 16 defaulted to Enterprise Plus** when you create an instance with `gcloud` or the API, and the console also preselected Enterprise Plus. So if you click through the defaults, you can end up with a far more expensive
instance than this course needs. The fix is to **choose the Enterprise edition on purpose**, and then pick a shared-core size. In Terraform that's one setting, and in `gcloud` it's `--edition=enterprise`.

Defaults change, so don't rely on this paragraph. On the day you build it, look at the edition and the machine size and the price estimate before you accept.

A shared-core machine is fine for a course project. It isn't what you'd choose to run a business on, because it shares a physical CPU with other customers and has no guarantee of performance.

### What it costs

Cloud SQL is billed for what you've provisioned, not for what you use. The main parts are:

- **The machine:** CPU and memory, charged for every hour the instance exists and is running
- **Storage:** charged per gigabyte, for the disk you asked for
- **Backups:** charged for the space they use
- **Network:** charged for some data leaving the region

I haven't quoted prices because they change and they vary by region. **Look up the current Cloud SQL pricing for your region and tier now**, and write the monthly figure in your notes. A small instance left running for a month will cost real money, and it's the largest cost in the whole course.
Google's free trial for Cloud SQL has been time-limited and limited to new projects, and it was not meant for production, so check its terms before relying on it.

Three ways to control the cost:

1. **Destroy it when you're not using it.** `terraform destroy` in Module 12 removes it. Your data goes with it, which is fine for a practice project, and the seed data can be recreated.
2. **Stop it.** An instance can be set to stop with `gcloud sql instances patch tasktrail-db --activation-policy=never`, and started again with `--activation-policy=always`. A stopped instance isn't charged for the machine, but it **still has storage costs**, so it's a pause and not a delete.
3. **Set the budget alert** you made in Lesson 11.2, and look at the cost reports.

### How Cloud Run connects

You saw arrow 2 in the diagram. Here is how it works.

When you tell Cloud Run that a service uses a Cloud SQL instance, Cloud Run creates a **Unix socket** inside every container, at a path built from the instance's **connection name**:

```
/cloudsql/PROJECT_ID:REGION:INSTANCE_NAME
```

A Unix socket is a special file that programs on the same machine can use to talk to each other, instead of using a network address. Your app talks to the socket, and Cloud Run carries the conversation to Cloud SQL. Three things make this work:

1. The service is told about the instance (the `--add-cloudsql-instances` setting, or a volume in Terraform)
2. The service's account has the **Cloud SQL Client** role (Lesson 11.3), so Google lets the connection through
3. The app's database URL points at the socket instead of a host and port

That's the third one in code. On your laptop, in Module 10, the URL looked like this:

```
postgresql+psycopg://tasktrail:PASSWORD@db:5432/tasktrail
```

On Cloud Run it will look like this:

```
postgresql+psycopg://tasktrail:PASSWORD@/tasktrail?host=/cloudsql/PROJECT_ID:REGION:tasktrail-db
```

Compare them:

|                     | Module 10 (Compose)               | Cloud Run                                              |
|---------------------|-----------------------------------|--------------------------------------------------------|
| Where the server is | `db:5432`, a host name and a port | `?host=/cloudsql/...`, a folder holding the socket     |
| After the `@`       | `db:5432/tasktrail`               | `/tasktrail` (no host, because it comes from `?host=`) |
| The driver          | `psycopg`                         | `psycopg`, the same                                    |
| Your code           | No changes                        | No changes                                             |

Google documents this form for the psycopg2 driver: the driver is given the socket's *folder*, and it adds the `.s.PGSQL.5432` file name itself. TaskTrail uses psycopg 3, which uses the same underlying PostgreSQL client library (libpq),
so the same form should work. I haven't been able to try it against a real instance, so we'll confirm it when we deploy in Module 13.

Also notice what's *not* needed. There's no private network to build and no firewall rule to write for this default setup. The instance has a public address, as Cloud SQL assigns by default, but we won't authorize any network to connect to it directly. The only way in is
the connection that Cloud Run opens with the right role. In Module 12 we'll look at the instance's settings to confirm that.

### The database user

A **database user** is a login that PostgreSQL itself knows, with its own password. It's not the same thing as a service account. They're two different layers:

- The **service account** says: *Google, let this service connect to the instance.* (IAM)
- The **database user** says: *PostgreSQL, I'm `tasktrail` and here's my password.* (the database)

You need both. Cloud SQL can also let a service account log in to the database without a password (this is called IAM database authentication), and it's a good option for some projects. It needs extra setup in the app, so the course uses an ordinary database user and keeps its password
in Secret Manager. Either way, the account in Lesson 11.3 is the one that is allowed to connect.

Terraform will generate the password. We'll use a long random value made only of letters and digits, as you did in Module 10, so that it needs no special handling inside a URL.

### Migrations

Your tables don't exist yet in a brand-new Cloud SQL database. Someone has to run `flask db upgrade` against it, and the diagram doesn't show who. As noted in Lesson 11.1, **Module 13 answers that**. For now, remember that a new database is empty, and that the Lesson 10.6 differences between SQLite and PostgreSQL still apply.

## Part 2: Secret Manager

### What it is

**Secret Manager** is a locked cupboard for passwords, keys and tokens. It's the cloud version of the `.env` file, with extra protection: access is controlled by IAM, every read can be logged, and old values are kept so you can go back.

Three words:

| Word                   | Meaning                                                                                                                                                                                        |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Secret**             | A named container, like `tasktrail-secret-key`. It holds no value by itself                                                                                                                    |
| **Version**            | One stored value inside a secret, numbered `1`, `2`, `3`... Versions can't be edited. To change a secret you **add a new version**, which makes rotating a secret safe and traceable           |
| **Replication policy** | Where Google stores copies of the secret. **Automatic** lets Google choose. **User-managed** lets you pick regions, which matters when rules say data must stay in one place. We use automatic |

### TaskTrail's secrets

Of everything TaskTrail needs from outside, only some of it is secret:

| Value                                           | Secret? | Where it goes                               |
|-------------------------------------------------|---------|---------------------------------------------|
| `SECRET_KEY`                                    | **Yes** | Secret Manager: `tasktrail-secret-key`      |
| `DATABASE_URL` (contains the database password) | **Yes** | Secret Manager: `tasktrail-database-url`    |
| The GitHub token for Cloud Build (Lesson 11.6)  | **Yes** | Secret Manager                              |
| `TASKTRAIL_ENV=production`                      | No      | A plain environment variable on the service |

There's a design choice here. The password is part of `DATABASE_URL`, and TaskTrail's `config.py` reads **one** variable, `DATABASE_URL`. So the simplest thing is to store the **whole URL** as one secret, and let the app read it as it always has.
Your code doesn't change. Keeping the plain `TASKTRAIL_ENV` setting out of Secret Manager is deliberate too: secrets should be rare, so that each one stays meaningful.

### How the app gets them

Cloud Run can hand a secret to the service as an **environment variable**. You say *"make `SECRET_KEY` hold the value of this secret"* in the service's settings. Your code still does `os.environ.get("SECRET_KEY")`, exactly as in Module 8, and has no idea Secret Manager exists.

Things to know about how it behaves:

- **Secrets are read when an instance starts.** Google's Cloud Run documentation says environment-variable secrets are resolved at instance startup. If the secret can't be read, **the instance doesn't start**. That's the runtime account's missing-permission problem from Lesson 11.3, showing up as a failed deploy.
- **Pin a version.** You can ask for `latest`, or for version `3`. Google recommends **pinning to a particular version** instead of using `latest`, because then a change to the secret can't unexpectedly change a running service. Rotating means adding a new version and deploying a new revision that points at it.
- **The permission is Secret Manager Secret Accessor,** on each secret the service reads. You gave it to `tasktrail-run` in the plan from Lesson 11.3.

### Terraform and secrets: a warning

In Module 12, Terraform will generate the database password and store it in Secret Manager. That means the password **will appear in Terraform's state file**, which is the file where Terraform keeps track of what it has built. State files contain real values.

So, from the start:

- **Never commit Terraform state.** It goes in `.gitignore`.
- **Keep the state in a private storage bucket.** That's what Lesson 11.7's bucket is for.
- **Limit who can read that bucket.** Anyone who can read the state can read the secrets.

This is the same principle as `.env`: the secret has to exist somewhere, so be deliberate about where, and about who can see it.

## What Terraform will create

| Piece        | What Terraform will say                                                                            |
|--------------|----------------------------------------------------------------------------------------------------|
| The instance | One Cloud SQL PostgreSQL 16 instance, Enterprise edition, a shared-core tier, one zone, backups on |
| The database | A database `tasktrail`                                                                             |
| The user     | A user `tasktrail` with a generated password                                                       |
| The secrets  | `tasktrail-secret-key` and `tasktrail-database-url`, each with a first version                     |
| Access       | Secret Accessor on each secret for `tasktrail-run`, and Cloud SQL Client for `tasktrail-run`       |
| The wiring   | Cloud Run told to use the instance, and to read both secrets as environment variables              |
| The APIs     | `sqladmin.googleapis.com` and `secretmanager.googleapis.com`                                       |

## Optional: try it yourself

Two small exercises. The first is cheap, and the second creates nothing at all.

### A. A throwaway secret

**Cost:** Secret Manager charges for stored secret versions and for access operations, and has a free allowance. One secret for a few minutes is negligible, but check the current pricing page. The clean-up at the end deletes it.

**1. Switch on the API:**

```
gcloud services enable secretmanager.googleapis.com
```

**2. Make a file holding a harmless value.** This is a *demo*, so use any text you like. Don't put a real secret here:

macOS:

```
printf 'hello-from-secret-manager' > demo.txt
```

Windows (PowerShell):

```
Set-Content -Path demo.txt -Value "hello-from-secret-manager" -NoNewline -Encoding ascii
```

**3. Create the secret from the file:**

```
gcloud secrets create demo-secret --data-file=demo.txt --replication-policy=automatic
```

**4. Read it back:**

```
gcloud secrets versions access latest --secret=demo-secret
```

You should see your text. That's what the Cloud Run service does at startup, with its own identity.

**5. Add a second version, to see rotation:**

macOS:

```
printf 'a-newer-value' > demo.txt
```

Windows (PowerShell):

```
Set-Content -Path demo.txt -Value "a-newer-value" -NoNewline -Encoding ascii
```

Then, on both:

```
gcloud secrets versions add demo-secret --data-file=demo.txt
gcloud secrets versions access 1 --secret=demo-secret
gcloud secrets versions access latest --secret=demo-secret
```

Version `1` still holds the old text, and `latest` is the new one. That's why pinning matters: a service that asked for `latest` would have changed its mind without anyone deploying anything.

**6. Clean up:**

macOS:

```
gcloud secrets delete demo-secret
rm demo.txt
```

Windows (PowerShell):

```
gcloud secrets delete demo-secret
Remove-Item demo.txt
```

Answer yes to the confirmation, then check with `gcloud secrets list`. It should show nothing. Leave the API enabled, because Terraform will use it.

### B. Look at the Cloud SQL page, and don't create anything

1. In the console, search for **SQL** and open **Cloud SQL**. If it asks to enable an API, you can do that, since enabling it is free.
2. Choose to **create an instance**, then **PostgreSQL**.
3. **Look, but do not click Create.** Find:
   - the **edition** selector, and which one is preselected
   - the **version** (choose 16 to see how the options change)
   - the **machine** settings: find the shared-core option, and see whether it's offered for the edition that's selected
   - **availability** (single zone vs high availability), and how the price estimate on the page changes when you switch
   - the **connections** section, with **public IP** and **authorized networks**
   - the **estimated monthly cost** panel
4. Write down the estimated monthly cost for a small Enterprise shared-core instance in your region, and for the preselected default. Compare them.
5. Leave without creating. Closing the page creates nothing.

Nothing needs cleaning up here, because nothing was made. If you ever *do* create an instance by hand while experimenting, the clean-up is `gcloud sql instances delete INSTANCE_NAME`. Check `gcloud sql instances list` afterwards.

## Write it down

Create `docs/data-and-secrets.md`. It records the decisions you've made, so that Module 12 is a matter of translating them into code:

```markdown
# Data and secrets

## Cloud SQL instance

| Setting | Choice | Reason |
| --- | --- | --- |
| Name | tasktrail-db | Short, so the connection name stays under 71 characters |
| Version | PostgreSQL 16 | Matches local development |
| Region | `<my region>` | Same as Cloud Run |
| Edition | Enterprise | Enterprise Plus costs more and has no shared-core tier |
| Machine | `<a shared-core tier>` | Cheapest, fine for learning |
| Availability | One zone | High availability doubles the cost |
| Public IP | Yes, no authorized networks | Cloud Run connects through the socket |
| Deletion protection | Off | So `terraform destroy` works. On for a real project |

Estimated monthly cost of this instance: `<what I found on the pricing page>`

## Connection

postgresql+psycopg://tasktrail:<password>@/tasktrail?host=/cloudsql/<project>:<region>:tasktrail-db

## Secrets

| Secret | Holds | Read by |
| --- | --- | --- |
| tasktrail-secret-key | SECRET_KEY | tasktrail-run |
| tasktrail-database-url | DATABASE_URL, including the password | tasktrail-run |

## Rules

- Secrets are never in Git, in the image, or in `.env.example`
- Secret versions are pinned, not `latest`
- Terraform state is never committed and lives in a private bucket
- The instance is destroyed or stopped when I'm not using it
```

Fill in the angle-bracket values, but **leave the password and your project ID as placeholders**, because the repository is public. Then commit:

```
git add docs
git commit -m "Record Cloud SQL and Secret Manager decisions"
git push
```

## If something goes wrong

| What you see                                                               | Likely cause                                                                                       | What to do                                                                                                                                          |
|----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| `API [secretmanager.googleapis.com] not enabled`                           | The API isn't switched on                                                                          | `gcloud services enable secretmanager.googleapis.com`                                                                                               |
| `PERMISSION_DENIED` on `secrets create`                                    | Wrong account or project                                                                           | `gcloud auth list` and `gcloud config list`                                                                                                         |
| `gcloud secrets versions access` prints a stray character or looks garbled | The file was saved with a different text encoding                                                  | On Windows, use `-Encoding ascii` and `-NoNewline` as shown. Recreate the secret                                                                    |
| `Secret [demo-secret] already exists`                                      | You made it earlier                                                                                | Add a version instead, or delete it and start again                                                                                                 |
| The Cloud SQL console is asking me to enable an API                        | It needs the Cloud SQL Admin API                                                                   | It's free to enable. Terraform will manage it later                                                                                                 |
| The price estimate is far higher than I expected                           | The edition or machine is larger than needed                                                       | Check that the edition is **Enterprise**, the machine is **shared-core**, and availability is **single zone**                                       |
| I can't find a shared-core machine                                         | Enterprise Plus is selected                                                                        | Switch the edition to Enterprise                                                                                                                    |
| I accidentally created an instance                                         | A click-through of the defaults                                                                    | `gcloud sql instances list`, then `gcloud sql instances delete INSTANCE_NAME`. Do it right away, since it bills by the hour                         |
| `bind: invalid argument` in Cloud Run logs (later)                         | The connection name is too long, so the socket path is too long                                    | Use a shorter instance name. The connection name must stay under 71 characters                                                                      |
| The app says it can't connect to the database (later)                      | The service isn't told about the instance, or lacks the Cloud SQL Client role, or the URL is wrong | Check all three. Read the Cloud Run logs                                                                                                            |
| Authentication failed for user `tasktrail` (later)                         | The password in the secret doesn't match the user's password                                       | They must be created together, from the same value                                                                                                  |
| The service won't start and the logs mention a secret (later)              | The runtime account can't read it, or the version doesn't exist                                    | Check the Secret Accessor role on that secret, and the version number                                                                               |
| I pasted a real secret into a file, the chat or Git                        | It's now exposed                                                                                   | Treat it as leaked: create a new value, add it as a new version, deploy it, then disable the old version. Removing it from Git history isn't enough |

## Check yourself

- What are the three layers in Cloud SQL, and which one is the "server"?
- Why does a database cost money even when nobody is using it, when Cloud Run doesn't?
- What is the edition trap, and how do you avoid it?
- Which three things make the `/cloudsql` socket connection work?
- How does TaskTrail's `DATABASE_URL` change between Compose and Cloud Run? What about the code?
- Why is the database *user* different from the service account? What does each one decide?
- What's the difference between a secret and a version? How do you rotate a secret?
- Why pin a secret version instead of using `latest`?
- When does Cloud Run read a secret, and what happens if it can't?
- Which of TaskTrail's settings are secrets, and which aren't? Why is `TASKTRAIL_ENV` left out of Secret Manager?
- Why is Terraform's state file sensitive?
- Name two ways to stop paying for a database you aren't using, and what each one costs you.

## What's next

One piece is left in the diagram: the whole left-hand side, where a `git push` turns into a running service. In **Lesson 11.6** you'll learn about **Cloud Build** and its **triggers**, and then do the **second manual step** of the module: authorising Google Cloud to
read your GitHub repository by installing the Cloud Build GitHub App and creating a connection. It's a consent screen that no script can click for you, which is exactly why it's done by hand.

| [← Previous: Lesson 04](04-artifact-registry-and-cloud-run.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-cloud-build-and-github.md) |
|:---------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|
