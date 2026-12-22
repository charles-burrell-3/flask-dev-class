| [← Previous: Lesson 01](01-the-big-picture.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-iam-and-service-accounts.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|

# Module 11: Google Cloud foundations
## Lesson 02: Projects, billing and APIs

## What you'll learn

This is the first **hands-on** lesson of the module, and it's the one that touches your money, so we'll go carefully. You'll set up the foundations that
everything else sits on, and you'll put a safety net under your spending *before* anything that costs money exists.

In this lesson you'll:

- Understand what a Google Cloud **project**, a **billing account** and an **API** are, and how they relate
- Install the **Google Cloud CLI** (`gcloud`) and sign in
- Create a **billing account** and a dedicated **project** for this course
- Link the two, and set a **budget alert**
- Enable the **bootstrap APIs** that Terraform needs before it can start
- Sign in a second time, so Terraform can use your credentials
- **Choose a region** for everything you'll build, and know where to find the list of regions
- Write down what you've set up, in a way that's safe to put in a public repository

Make sure you're on your `module-11` branch.

## Before you start

- **You need a Google account.** Any ordinary one works, but consider using one you're happy to attach to a billing account.
- **You need a payment method.** Google Cloud won't turn on most services for a project without a billing account, and a billing account needs a card.
  Google has offered free credit to new accounts, and some services have free allowances. These terms change, so check the current offer on Google's website
  and don't rely on this lesson for it.
- **Nothing in this lesson costs money by itself.** A project, a billing account and enabled APIs are free. Costs begin when you create things like a
  database, and we won't do that until Terraform does it in Module 12.
- **Use a project just for this course.** At the end you can delete the whole project, and everything in it goes too. That's the cleanest way to be sure nothing is left running.

## Step 1: the three ideas

You've met these words in Lesson 11.1. Here's how they fit together.

| Idea                | What it is                                                                           | A way to think about it                          |
|---------------------|--------------------------------------------------------------------------------------|--------------------------------------------------|
| **Project**         | The container for your resources, permissions and settings                           | A folder that everything you build lives in      |
| **Billing account** | The payment method that pays for usage                                               | The credit card behind the folder                |
| **API**             | A service's front door. Each Google Cloud service is switched on or off, per project | A light switch for each service, in each project |

A project has three names, and it's worth knowing which is which, because you'll use them differently:

| Name               | Example                  | Can you change it?                                                                                                     |
|--------------------|--------------------------|------------------------------------------------------------------------------------------------------------------------|
| **Project name**   | `TaskTrail`              | Yes. It's only a label for people                                                                                      |
| **Project ID**     | `tasktrail-charles-4821` | **No.** It's permanent and must be unique across *all* of Google Cloud. You'll type it in commands and Terraform files |
| **Project number** | `123456789012`           | No. Google assigns it. Some settings need it                                                                           |

A project ID has 6 to 30 characters, may use lowercase letters, digits and hyphens, and must start with a letter. Because it can't be changed and has to be unique, pick something that's
yours: a short version of the course name, your name or initials, and a few digits.

A project can be linked to **one billing account** at a time. The billing account pays for *every* project linked to it. That's why the budget alert in Step 6 is worth setting up properly.

## Step 2: install `gcloud`

`gcloud` is Google's command-line tool for Google Cloud. You'll use it to create things, check on them, and sign in. Terraform will do the heavy lifting later, but `gcloud` is how you
look around and fix things.

**macOS:**

```
brew update && brew install --cask gcloud-cli
```

**Windows (PowerShell, as Administrator):**

```
choco install gcloudsdk -y
```

### macOS: if the install fails with `exited with 126`

On some Macs the install stops with an error like this:

```
Error: gcloud-cli: Failure while executing; `/usr/bin/env /usr/local/share/google-cloud-sdk/bin/gcloud config virtualenv create --python-to-use /usr/local/opt/python@3.14/libexec/bin/python` exited with 126.
.../gcloud: line 212: /usr/local/opt/python@3.14/libexec/bin/python: No such file or directory
```

**What it means.** The `gcloud` cask needs Homebrew's own Python 3.14 to build a small private Python environment for itself. It looks for that Python at the path in the error, and the file isn't there. The `gcloud` files
were copied, but the last step failed. Python is missing or half-installed in Homebrew, and that's what to repair. (The `/usr/local` in the path tells you this is an Intel Mac. On Apple silicon the path starts with `/opt/homebrew` instead, and the fix is the same.)

**The fix**, in this order:

1. Check what Homebrew has. Replace `/usr/local` with `/opt/homebrew` if that's your Homebrew folder:

   ```
   brew list --versions python@3.14
   ls -l /usr/local/opt/python@3.14/libexec/bin/python
   ```

   If the first command prints nothing, or the second says `No such file or directory`, Python 3.14 isn't properly installed.

2. Install it again, cleanly:

   ```
   brew update
   brew reinstall python@3.14
   ```

   If Homebrew says the formula isn't installed, `brew install python@3.14` does the same job. Then run the `ls` command from step 1 again. This time it should show a file.

3. Reinstall the cask:

   ```
   brew reinstall --cask gcloud-cli
   ```

4. Close the terminal, open a new one, and run `gcloud --version`.

**If it still fails,** run `brew doctor` and read what it complains about (problems with permissions or with links are common). Fix those, then repeat steps 2 and 3. If you're stuck, don't lose an hour: skip Homebrew and install by hand from
Google's site, as shown in the next section.

Google describes the Homebrew version as maintained by the community, not by Google. If the Chocolatey command says the package doesn't exist, run `choco search gcloud`
to find the current name, or install by hand with Google's own installer, as shown in the next section.

**Close your terminal and open a new one**, so the new command is on your path. Then check:

```
gcloud --version
```

You should see a version for `Google Cloud SDK`, and a few other components. The exact numbers don't matter.

> **Don't update with your package manager.** From now on, update `gcloud` itself with `gcloud components update`. If that command says updates are managed by another tool,
> use the package manager command from this step instead.

### Alternative: install by hand from Google's site

You can skip the package managers altogether and install straight from Google. This is the route Google documents itself, it works the same whether or not Homebrew or Chocolatey are healthy, and it's the fix if the steps above didn't work.
Everything below comes from Google's own install page for the Google Cloud CLI. If a step doesn't match what you see, trust Google's page, which is kept up to date, and tell me in Discord so I can update this lesson.

If you've already got a half-finished `gcloud` from a failed package install, remove it first, so you don't end up with two. On macOS that's `brew uninstall --cask gcloud-cli` (an error saying it isn't installed is fine).

**macOS**

1. **Find out which kind of Mac you have:**

   ```
   uname -m
   ```

   If it prints `x86_64`, you have an **Intel** Mac. If it prints `arm64`, you have **Apple silicon**.

2. **Download the matching archive** into your home folder. Both come from Google's download site:

   Intel Mac:

   ```
   cd ~
   curl -O https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-darwin-x86_64.tar.gz
   ```

   Apple silicon:

   ```
   cd ~
   curl -O https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-darwin-arm.tar.gz
   ```

   Google's install page lists a **SHA256 checksum** for each archive. To check yours, run `shasum -a 256 google-cloud-cli-darwin-*.tar.gz` and compare it with the number on that page. If they differ, delete the file and download again.

3. **Unpack it.** This creates a `google-cloud-sdk` folder in your home folder:

   ```
   tar -xf google-cloud-cli-darwin-*.tar.gz
   ```

4. **Run the installer:**

   ```
   ./google-cloud-sdk/install.sh
   ```

   It asks a few questions. Google's page says to answer `Y` to the prompts that:

   - install **Python 3.14** and the recommended modules, if your Mac needs it (this is how you get around a broken Homebrew Python)
   - add `gcloud` to your **PATH** and turn on command completion
   - send anonymous usage statistics (this one is up to you)

   The installer wants Python 3.10 to 3.15. If you already have one of those, it will use it. Check with `python3 -V`.

5. **Open a new terminal** so the PATH change takes effect, then check:

   ```
   gcloud --version
   ```

   If it says `command not found`, the PATH line wasn't added. Check the install itself works with `~/google-cloud-sdk/bin/gcloud --version`. If that prints a version, add the folder to your path. On a recent Mac the default shell is zsh, so:

   ```
   echo 'export PATH="$HOME/google-cloud-sdk/bin:$PATH"' >> ~/.zshrc
   ```

   Then open another new terminal and try `gcloud --version` again.

6. **You can delete the archive** once it's installed: `rm ~/google-cloud-cli-darwin-*.tar.gz`. Keep the `google-cloud-sdk` folder. That's the installed tool.

**Windows**

1. **Download Google's installer.** Either open Google's Google Cloud CLI install page in your browser and download `GoogleCloudSDKInstaller.exe`, or do it from PowerShell:

   ```
   (New-Object Net.WebClient).DownloadFile("https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe", "$env:Temp\GoogleCloudSDKInstaller.exe")
   ```

2. **Run it:**

   ```
   & $env:Temp\GoogleCloudSDKInstaller.exe
   ```

   You can also double-click the file. Windows should show **Google LLC** as the publisher. If it doesn't, stop and download again from Google's page.

3. **Click through the installer.** Two choices matter:

   - **Bundled Python.** By default the installer installs and manages its own Python 3 for `gcloud`. Leave this ticked unless you already have a Python 3.10 to 3.15 that you want it to use.
   - **At the end,** it offers to start a `gcloud` shell and to create shortcuts. Google suggests turning off starting the shell, because we'll do the sign-in ourselves in Step 3. Shortcuts are up to you.

4. **Open a new PowerShell window** and check:

   ```
   gcloud --version
   ```

   If installation fails with a message that `find` isn't recognized, make sure `C:\WINDOWS\system32` is on your PATH. If it fails while unpacking, run the installer again as Administrator. If you uninstall, restart the computer before installing again.

**Both systems: don't run `gcloud init` yet.** Google's page ends the install by telling you to run it. That command signs you in and picks a project, and you don't have a project yet. We'll do the sign-in in Step 3, and the project in Step 5. Running it early isn't harmful, but you'd have to pick "no project" along the way.

**Updating later.** A manual install updates itself: run `gcloud components update`.

## Step 3: sign in

```
gcloud auth login
```

A browser window opens. Choose your Google account and approve the request. When it's done, the terminal says you're signed in. Check who `gcloud` thinks you are:

```
gcloud auth list
```

The account marked with an asterisk is the active one. If you have several Google accounts, make sure the right one is active. It's the one that will own the project.

## Step 4: create a billing account

This step is done in the **web console**, because it's your payment details and Google wants you to enter them yourself.

1. Go to the Google Cloud console (`console.cloud.google.com`) and sign in with the same account.
2. Accept the terms if it asks.
3. Open **Billing** (use the search bar at the top, and type "Billing").
4. If you don't have a billing account, choose to create one and follow the prompts: your country, account type and a payment method.
5. If Google offers a free trial or credit, read its terms carefully, including what happens when it ends, before you accept.

Back in the terminal, list your billing accounts:

```
gcloud billing accounts list
```

You'll see a table with an `ACCOUNT_ID` that looks like `012345-6789AB-CDEF01`. Copy it somewhere handy (not into your repository). You'll need it twice, in Steps 5 and 6.

If the list is empty, either the billing account isn't finished yet, or you're signed in to a different Google account than the one that created it.

## Step 5: create the project and link billing

Choose your project ID first, following the rules in Step 1. In the commands below, replace `YOUR_PROJECT_ID` with your choice and `YOUR_BILLING_ACCOUNT_ID` with the ID from Step 4.

Create the project:

```
gcloud projects create YOUR_PROJECT_ID --name="TaskTrail"
```

If the ID is taken, Google says so. Add a few more digits and try again. If you see a message offering to enable the Cloud Resource Manager API, say yes.

Make it the default project for `gcloud`, so you don't have to name it in every command:

```
gcloud config set project YOUR_PROJECT_ID
```

Link the billing account:

```
gcloud billing projects link YOUR_PROJECT_ID --billing-account=YOUR_BILLING_ACCOUNT_ID
```

Check it worked:

```
gcloud billing projects describe YOUR_PROJECT_ID
```

You should see `billingEnabled: true`. If it says `false`, the link didn't take. The most common causes are in the table at the end of this lesson.

## Step 6: set a budget alert

This is the most important step in the lesson. A **budget** watches your spending and emails you when it crosses thresholds you choose.

First, two things to know:

- **A budget does not stop spending.** It only *warns* you. If you ignore the emails, the resources keep running and keep billing. The real protection is deleting what you
  don't need (and, in Module 12, `terraform destroy`).
- **There can be a delay.** Google updates cost data with a lag, so an alert can arrive hours after the spending happened.

You'll make a small budget, with alerts at 50%, 90% and 100%. Pick an amount you'd be comfortable losing. We'll use 20 US dollars as an example, and you can choose differently.

You need your **project number** for the budget's filter:

```
gcloud projects describe YOUR_PROJECT_ID --format="value(projectNumber)"
```

Now create the budget. Replace the billing account ID, the project ID and the amount:

**macOS:**

```
gcloud billing budgets create \
  --billing-account=YOUR_BILLING_ACCOUNT_ID \
  --display-name="TaskTrail course budget" \
  --budget-amount=20USD \
  --threshold-rule=percent=0.5 \
  --threshold-rule=percent=0.9 \
  --threshold-rule=percent=1.0 \
  --filter-projects=projects/YOUR_PROJECT_ID
```

**Windows (PowerShell):** the same command, with a backtick `` ` `` at the end of each line instead of a backslash, or all on one line.

Two details from `gcloud`'s own help are worth knowing. Each `--threshold-rule` is a fraction between 0 and 1, so `0.5` means 50%. And `--filter-projects` takes the form `projects/{project_id}`, so
the budget only counts this project's usage.

If `gcloud` says an API needs to be enabled, such as the Billing Budget API, say yes and run the command again.

Check that it exists:

```
gcloud billing budgets list --billing-account=YOUR_BILLING_ACCOUNT_ID
```

By default, alerts go to the billing account's administrators and owners by email. Look in the console under **Billing, Budgets and alerts** to see the budget and its recipients. Make sure the
email address that's listed is one you read.

## Step 7: enable the bootstrap APIs

Every Google Cloud service in a project has to be switched on first. Terraform will switch on most of what it needs itself, using a resource for each API. But there's a chicken-and-egg problem:
**Terraform needs two APIs enabled in order to enable the rest.** So you switch those two on by hand.

```
gcloud services enable serviceusage.googleapis.com cloudresourcemanager.googleapis.com
```

| API                                   | Why Terraform needs it                                                                                              |
|---------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| `serviceusage.googleapis.com`         | The **Service Usage API**. It's how APIs get switched on and off, which is exactly what Terraform will ask it to do |
| `cloudresourcemanager.googleapis.com` | The **Cloud Resource Manager API**. It's how project settings and permissions are read and changed                  |

This can take a minute. Check:

```
gcloud services list --enabled
```

You should see both in the list, along with a few others that Google switches on for every new project.

If, in Module 12, Terraform reports that another API must be enabled first, the error will name it and give a link. Enabling it by hand is a quick fix, and we'll note it in the setup record.

## Step 8: a second sign-in, for Terraform

You signed in once in Step 3. That sign-in is for the **`gcloud` command**. Terraform is a different program, and it looks for credentials in a different place, called **Application Default Credentials**. So it needs its
own sign-in:

```
gcloud auth application-default login
```

Another browser window opens. Approve it. Then tell those credentials which project to charge for API usage:

```
gcloud auth application-default set-quota-project YOUR_PROJECT_ID
```

If that command says you lack permission, check that you finished Steps 5 and 7, and that you're signed in with the account that created the project.

> **Treat these credentials like a password.** They're stored in a file on your computer, and anything running as you can use them. They are **not** part of your project, so they never get committed. Never copy them into a repository, a chat or an email.

## Step 9: choose a region

Everything you build on Google Cloud lives in a **region**: a place in the world where Google runs its data centres. The Cloud Run service, the Cloud SQL database and the Artifact Registry repository each have one.
You choose a region now, because you'll type it into Terraform in Module 12, and because it's hard to change later. A Cloud SQL instance's region is fixed when it's created, so a mistake means building a new database and moving your data.

### What a region name means

A region name has a place and a number, for example `us-central1` (Iowa, in the United States), `europe-west1` (Belgium) or `asia-northeast1` (Tokyo). Inside a region there are separate **zones**, written with a letter on the end, like `us-central1-a`. For
this course you'll choose a *region*. Google picks the zone for you unless you ask.

### How to choose

Work through these, in this order:

1. **Closest to your users.** The nearer the region is to the people using TaskTrail, the faster it feels. For a course project that's probably *you*, so pick a region near where you live.
2. **All the services you need are there.** Cloud Run, Cloud SQL and Artifact Registry each publish their own list of locations. The same region name needs to appear on all three lists. Most regions do, but check rather than assume.
3. **Use the same region for everything.** A database far from the app that talks to it means every query makes a long trip. Google's own advice for Cloud SQL is to put the database in the same region as the other services that use it. So choose **one** region and use it for Cloud Run, Cloud SQL and Artifact Registry.
4. **The price.** Prices differ by region. Cloud Run's list splits regions into two groups, **Tier 1 pricing** and **Tier 2 pricing**, and Cloud SQL and the other services have their own prices per region. Tier 1 regions are generally the cheaper group, but check Google's pricing pages for Cloud Run and Cloud SQL
   before you decide, because prices change and I haven't quoted any here. Since this is a course project, the price of the database matters most.
5. **Rules about where data may live.** Your data is stored in the region you choose. For a course project this doesn't matter, but for a real business, laws or company policy can require data to stay in a particular country or area. If you ever work on one, this is where you'd check. Your organisation can also restrict which regions you may select.
6. **Optional: lower carbon.** Cloud Run's list marks some regions as "Low CO2". If everything else is equal, that's a reasonable tie-breaker.

**A good default for this course:** `us-central1` (Iowa) is a popular choice. It's in Cloud Run's Tier 1 pricing group, and it's an easy default for students in North America. If you live in Europe or Asia, a Tier 1 region such as `europe-west1` (Belgium)
or `asia-northeast1` (Tokyo) is likely a better fit. Whatever you choose, it must pass the check in the next section.

### Where to find the list of regions

There isn't one master list. Each service publishes its own, which is why the check above matters. Search for these pages by name, because Google moves its documentation around:

| Where                                                                       | What it shows                                                                                |
|-----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| **Cloud Run locations** (Google's documentation)                            | Every Cloud Run region, grouped into Tier 1 and Tier 2 pricing, with notes such as "Low CO2" |
| **Cloud SQL locations** (Google's documentation, in the PostgreSQL section) | The regions where a Cloud SQL instance can be created, grouped by continent                  |
| **Artifact Registry locations** (Google's documentation)                    | The regions and multi-regions where a repository can live                                    |
| **Google Cloud locations** (Google's overview page)                         | A map and list of all regions, with a feel for where they are in the world                   |
| **The pricing pages** for Cloud Run and Cloud SQL                           | What each region costs                                                                       |

On the command line, you can also ask `gcloud`:

```
gcloud artifacts locations list
```

That lists the Artifact Registry locations. A similar command, `gcloud run regions list`, lists Cloud Run's regions. It needs the Cloud Run API to be switched on. We haven't switched that on yet, because Terraform will do it. So if `gcloud` asks whether to enable an API,
answer **no** and use the web page instead. You can run it after Module 12, when the API is on.

### Check your choice

Before you commit to a region, tick all of these:

- [ ] It's on the **Cloud Run** list
- [ ] It's on the **Cloud SQL** list
- [ ] It's on the **Artifact Registry** list
- [ ] You've looked at the **price** of Cloud Run and Cloud SQL there
- [ ] It's reasonably **close** to you or your users

### Make it your default

Tell `gcloud` your region, so you don't have to type it into every command. Replace `YOUR_REGION` with your choice:

```
gcloud config set run/region YOUR_REGION
gcloud config set artifacts/location YOUR_REGION
```

Check what's set:

```
gcloud config list
```

You should see your project, your account, and both settings. These only affect your `gcloud` commands, not Terraform. In Module 12 you'll put the region into a Terraform variable too, using the same value.

## Step 10: write it down

Create `docs/gcp-setup.md`. It's your setup record, and by Lesson 11.7 it'll list everything done by hand. For now, add what you did in this lesson. **Your repository is public**, so read this next list carefully before you type anything.

**Safe to record:**

- Your **project ID** and your **project name**
- The **region** you chose in Step 9
- The **APIs** you enabled by hand
- The **date**, and what you chose for your budget **amount and thresholds**

**Do not record:**

- Your **billing account ID**
- Your **email address**, or the Google account you used
- Anything from your **credentials files**
- A screenshot of the billing page

A project ID isn't a secret, but it's an identifier for your account. If you'd rather keep it out of a public repository altogether, write `<your project ID>` in the file and keep the real one in a private note.

Your **region** goes in this file too. You'll choose it in the previous step.

Here's a skeleton:

```markdown
# Google Cloud setup record

## Done by hand

| Date | What | Why it can't be automated |
| --- | --- | --- |
| YYYY-MM-DD | Created a billing account | It's my payment details |
| YYYY-MM-DD | Created the project `<project ID>` and linked billing | Terraform needs a project to exist |
| YYYY-MM-DD | Created a budget alert: 20 USD, alerts at 50%, 90% and 100% | I wanted it in place before anything costs money |
| YYYY-MM-DD | Installed `gcloud` and signed in (twice) | The tools need credentials to start |
| YYYY-MM-DD | Enabled `serviceusage.googleapis.com` and `cloudresourcemanager.googleapis.com` | Terraform needs them to enable other APIs |

## Choices

- Project ID: `<project ID>`
- Region: `<region>`
- Why this region: `<one sentence, for example: nearest to me, in Cloud Run's Tier 1 group, and on the Cloud SQL and Artifact Registry lists>`
```

Commit it:

```
git add docs
git commit -m "Record the Google Cloud project, budget and bootstrap APIs"
git push
```

## Optional: try it yourself

These are optional and cost nothing. They help the pieces make sense, and nothing later depends on them.

1. **A console tour.** Open `console.cloud.google.com` and pick your project from the project selector at the top. Look at:
   - the **Dashboard**, where the project name, ID and number are shown
   - **APIs & Services**, where the two APIs you enabled are listed, and where you could browse the library of the many you haven't
   - **Billing**, where you'll find your budget, and the **Reports** page that will show costs once you have some
   - **IAM & Admin**, where you'll see *you* listed with the Owner role. We'll come back to this in Lesson 11.3
2. **See an API switch.** Run `gcloud services list --available --filter="name:run"` to see what's available, then `gcloud services list --enabled` to see what's on. Don't enable anything extra yet.

**Nothing to clean up here**, because nothing that costs money exists. If you want to start over, or you've finished the course, you can delete the whole project, which removes everything inside it:

```
gcloud projects delete YOUR_PROJECT_ID
```

Google keeps a deleted project for a recovery period before removing it for good. Check Google's documentation for the current length.

## If something goes wrong

| What you see                                                                           | Likely cause                                                               | What to do                                                                                                                                                       |
|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `gcloud: command not found` (or "not recognized")                                      | The terminal hasn't picked up the new install                              | Close it and open a new one. On Windows, open PowerShell again as Administrator if you used `choco`                                                              |
| macOS: `gcloud-cli: Failure while executing ... virtualenv create ... exited with 126` | Homebrew's Python 3.14, which the cask needs, is missing or half-installed | `brew reinstall python@3.14`, then `brew reinstall --cask gcloud-cli`. Full steps are under Step 2                                                               |
| `choco` says it can't find the package                                                 | The package name has changed                                               | `choco search gcloud`, or install by hand (see "Alternative: install by hand from Google's site", above)                                                         |
| After a manual install: `gcloud: command not found`                                    | The PATH line wasn't added, or the terminal is old                         | Open a new terminal. Try `~/google-cloud-sdk/bin/gcloud --version`. If that works, add `export PATH="$HOME/google-cloud-sdk/bin:$PATH"` to `~/.zshrc`            |
| Two different versions of `gcloud`                                                     | A package-manager install and a manual install are both present            | `which gcloud` (macOS) or `Get-Command gcloud` (PowerShell) shows which one runs. Remove the one you don't want                                                  |
| `gcloud auth login` doesn't open a browser                                             | A headless or restricted terminal                                          | Run `gcloud auth login --no-launch-browser`, and follow the instructions it prints                                                                               |
| `gcloud billing accounts list` shows nothing                                           | The billing account isn't finished, or you're on another Google account    | Finish it in the console. Check `gcloud auth list` for the active account                                                                                        |
| `The project ID you specified is already taken`                                        | Project IDs are unique across all of Google Cloud                          | Pick a new ID with different digits                                                                                                                              |
| `The project ID ... is invalid`                                                        | It breaks the naming rules                                                 | 6 to 30 characters, lowercase letters, digits and hyphens, starting with a letter                                                                                |
| `billingEnabled: false` after linking                                                  | The link failed, or you don't have permission on the billing account       | Run the link command again and read its error. You need to be an administrator of the billing account                                                            |
| A command asks to enable an API                                                        | A service is needed for that command                                       | Say yes. It's free to switch on                                                                                                                                  |
| `PERMISSION_DENIED` when enabling APIs                                                 | The project is new, or you're on the wrong account                         | Check `gcloud config list` shows the right account and project, then try again in a minute                                                                       |
| `Cloud Billing Budget API has not been used`                                           | The budgets API isn't enabled yet                                          | Enable it when asked, or `gcloud services enable billingbudgets.googleapis.com`, then repeat                                                                     |
| The budget command rejects `--filter-projects`                                         | The value is in the wrong form                                             | Use `projects/YOUR_PROJECT_ID`                                                                                                                                   |
| I'm not sure which project `gcloud` is using                                           | The default project isn't set                                              | `gcloud config list`. Fix with `gcloud config set project YOUR_PROJECT_ID`                                                                                       |
| I can't find my region on one of the lists                                             | It isn't offered for that service                                          | Pick a different region that's on all three. Don't mix regions to get around it                                                                                  |
| I'm not sure which region is nearest                                                   | Region names don't say much                                                | Cloud Run's locations page shows a city or area beside each name. Pick the closest one in the Tier 1 group if the prices suit you                                |
| `gcloud run regions list` asks to enable an API                                        | The Cloud Run API isn't on yet                                             | Answer no, and use Google's Cloud Run locations page                                                                                                             |
| I picked the wrong region                                                              | The region is part of the setup                                            | Nothing is built yet, so just change your choice and the two `gcloud config set` lines. This is cheap now and expensive after Module 12                          |
| Terraform (later) says it can't find credentials                                       | The second sign-in wasn't done                                             | Repeat Step 8                                                                                                                                                    |
| I committed my billing account ID by mistake                                           | It's in your repository's history                                          | Treat it as exposed. Remove it from the file, commit that, and tell me in Discord if you want help cleaning the history. It isn't a password, but don't leave it |

## Check yourself

- What are the three names a project has? Which one can never be changed?
- What does a billing account do? Can a project be linked to more than one at a time?
- Why do you enable `serviceusage.googleapis.com` and `cloudresourcemanager.googleapis.com` by hand, when Terraform could enable other APIs for you?
- Does a budget alert stop your spending? What does it actually do, and what *does* protect you from a surprise bill?
- Why did you sign in twice (`gcloud auth login` and `gcloud auth application-default login`)? Which tool uses which?
- Which things must you *not* write into `docs/gcp-setup.md`, and why? (Think about who can read your repository.)
- Why does the region matter more for a database than for most other things? Can you change it later?
- What are the factors for choosing a region, and why should Cloud Run, Cloud SQL and Artifact Registry share one?
- Where do you find the list of available regions, and why isn't there just one list?
- Why use a project just for this course?
- How would you remove everything you've made in this lesson?

## What's next

You have a project, a payment method, a budget alert and a way to sign in. Now it's time to decide *who is allowed to do what*. In **Lesson 11.3** you'll learn how **IAM** works
(principals, roles and permissions), why software gets its own **service account**, and which accounts TaskTrail will need: one for the running app and one for Cloud Build.

| [← Previous: Lesson 01](01-the-big-picture.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-iam-and-service-accounts.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|
