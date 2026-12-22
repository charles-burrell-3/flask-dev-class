| [← Previous: Lesson 05](05-ownership-and-data-scoping.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 07: Authentication and Access Control
## Lesson 06: Review and checkpoint

## What you'll learn

TaskTrail now has real accounts, and each person's data is private. This lesson is
about making sure that's actually true. Security work has a nasty property: a mistake
doesn't *look* like a mistake. The page loads, the form submits, and everything seems
fine, right up to the day someone types a different number in the address bar. So you
won't just glance over your work. You'll **audit** it, systematically, and then attack
it one more time.

By the end of this lesson you'll be able to:

- Run the module's checks
- Audit every route in your app, and prove which ones are protected
- Recognise the most common authentication and ownership mistakes
- Prove a fresh copy of your project works, with its migrations
- Document the sample accounts and security notes in your README
- Review your own pull request with a security checklist
- Merge it and tag `checkpoint-07`

There's nothing new to install. Make sure you're on your `module-07` branch.

## Run the checks

```
make check
```

Everything should pass at stage 7, which includes Flask-Login and email-validator. If any
line fails, follow the hint next to it.

## Audit your routes

Most real-world access-control bugs come from one thing: *one route that someone forgot*.
So don't rely on remembering. Make the app list its own routes:

```
uv run flask --app tasktrail routes
```

You'll see a table of every route, its methods, and the function that handles it. Copy it
into a scratch note, and add three columns, filled in by reading your code: **login
required?**, **scoped to the user?** and **why**. It should end up something like this:

| Route            | Methods   | Login required? | Scoped to user? | Why                           |
|------------------|-----------|-----------------|-----------------|-------------------------------|
| `/`              | GET       | No              | n/a             | Public landing page           |
| `/about`         | GET       | No              | n/a             | Public                        |
| `/register`      | GET, POST | No              | n/a             | Has to be public              |
| `/login`         | GET, POST | No              | n/a             | Has to be public              |
| `/logout`        | POST      | No              | n/a             | Only affects your own session |
| `/projects`      | GET       | **Yes**         | **Yes**         | `list_projects(current_user)` |
| `/projects/<id>` | GET       | **Yes**         | **Yes**         | `get_project_or_404`          |
| `/projects/new`  | GET, POST | **Yes**         | **Yes**         | Owner set on creation         |
| ...              |           |                 |                 |                               |

Every row for a private route must say **Yes** twice. A route with a gap in its row is a
bug, or at least a question that you need to be able to answer.

Now have the app **check you**. This script requests every `GET` route as a visitor who
isn't logged in, and prints what happens. Open the shell:

```
uv run flask --app tasktrail shell
```

```python
>>> import re
>>> client = app.test_client()
>>> for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
...     if "GET" in rule.methods and rule.endpoint != "static":
...         path = re.sub(r"<[^>]+>", "1", rule.rule)
...         response = client.get(path)
...         print(response.status_code, path, response.headers.get("Location", ""))
```

(It swaps every `<...>` placeholder for `1`, and visits the path with a test browser that
has no cookies.) You should see `200` for the public pages (`/`, `/about`, `/login` and
`/register`), and **`302` with a `Location` that starts `/login?next=...` for every
private page**. A private route that shows `200` or `404` here is unprotected. Fix it.

This is a taste of what Module 9 will do properly: a check that runs by itself, and
catches the mistake the moment someone makes it.

## The common mistakes

Here are the mistakes that turn up again and again. You've avoided all of them this
module, but you should recognise them in other people's code, and your own, in future.

| Mistake                                             | What goes wrong                                    | How you avoided it                                                            |
|-----------------------------------------------------|----------------------------------------------------|-------------------------------------------------------------------------------|
| **Forgetting to scope one route**                   | One page leaks everyone's data                     | All project lookups go through `get_project_or_404`, and the list is filtered |
| **Checking login, but not ownership**               | Any logged-in user reaches anyone's data (IDOR)    | Lesson 7.5                                                                    |
| **Trusting `next`**                                 | An open redirect sends users to an attacker's site | `safe_next_url`                                                               |
| **Wrong decorator order**                           | `@login_required` silently does nothing            | `@app.route` first, `@login_required` right under it                          |
| **Storing passwords as typed, or with a fast hash** | A stolen database exposes every password           | Salted scrypt hashes through Werkzeug                                         |
| **Telling attackers which emails exist**            | Account enumeration                                | The same message for a wrong email and a wrong password                       |
| **`GET /logout`**                                   | Any page can log users out                         | `POST` with CSRF                                                              |
| **Secrets in the code**                             | Anyone who sees the repository can forge sessions  | **Not yet avoided**. See below                                                |
| **Secrets in the session**                          | Anyone can read the cookie                         | We store only the user's id                                                   |
| **Marking user text `\|safe`**                      | Cross-site scripting                               | We never did. Search for it                                                   |
| **`SameSite` and `Secure` cookie flags**            | Cookies leak to other sites or plain HTTP          | `SameSite=Lax` is set. `Secure` arrives with HTTPS in Module 12               |

### The one that isn't fixed yet

Open `__init__.py`, and look at the `SECRET_KEY` line. It still says
`"dev-only-not-a-real-secret"`, in a file in a **public** repository. As you learned in
Lesson 7.1, whoever knows that key can sign a session cookie that says
`{"_user_id": "1"}`, and they're logged in as user 1 without a password. Nothing in
Module 7 can fix that, because the fix is to **take the key out of the code**. That's the
first job of Module 8. Until then, **don't deploy this app anywhere**, however tempting
it is to show a friend.

## The fresh-copy test

As in Module 6, prove that your project builds from nothing, now with the third
migration in the chain. Push your branch:

```
git push -u origin module-07
```

Make a brand-new copy beside your own, from GitHub:

```
git clone --branch module-07 $(git remote get-url origin) ../tasktrail-fresh
cd ../tasktrail-fresh
```

(If `$(...)` doesn't work in your shell, copy the repository's address from GitHub.) Then
use only what the README tells you:

```
uv sync
make upgrade
make seed
make run
```

Stop your other copy of the app first, since both want port 8000. Open
<http://localhost:8000>, log in as `ada@example.com` with `ada-password-1`, and check
that you see her three projects and nothing else. If a step fails, that's a bug in your
project's setup: a migration that isn't committed, or a dependency that isn't recorded.
Fix it in your **original** project, commit, push, and `git pull` inside the copy.
When it works, stop the app, and delete the copy:

**macOS (Terminal):**

```bash
cd ../tasktrail
rm -rf ../tasktrail-fresh
```

**Windows (PowerShell):**

```powershell
cd ..\tasktrail
Remove-Item -Recurse -Force ..\tasktrail-fresh
```

(Use your own project folder's name in place of `tasktrail` if it's different.)

## Attack it one last time

Run the attacks from Lesson 7.5 again, because you've changed code since then. Use two
accounts, and a third freshly registered one. Then add these, which cover the whole
module:

| Try this                                                                        | What a good app does                         |
|---------------------------------------------------------------------------------|----------------------------------------------|
| As ada, change every id in the address bar to grace's                           | 404 each time                                |
| Visit `/projects` logged out                                                    | A redirect to `/login?next=...`              |
| `/login?next=https://example.com` and log in                                    | You stay on TaskTrail                        |
| Register as `<script>alert(1)</script>`                                         | The name shows as plain text everywhere      |
| Register with `ADA@example.com`                                                 | "An account with that email already exists." |
| Register with a 129-character password                                          | A length error, and no account               |
| Register with an empty form                                                     | One message for each field                   |
| Log in with a wrong password, then an unknown email                             | The same message both times                  |
| Edit the session cookie, and reload                                             | You're logged out                            |
| Visit `/logout` in the address bar                                              | Method Not Allowed                           |
| Open your `evil.html` page, which posts a forged delete, while logged in as ada | Bad Request, and nothing deleted             |
| Log out in one tab, then press a button in another                              | A redirect to the login page, not a crash    |
| Stop and restart the app                                                        | Still logged in. Still your own data         |

If something misbehaves, you've found a bug. Fix it now, and add a line to
`docs/security-holes.md` if it was a security bug.

## Tidy up

1. **Debug leftovers.** Search for `print(` in `src/tasktrail`, as in Lesson 4.6, and
   remove any you find.
2. **Unused imports.** Read the import blocks in `__init__.py` and `store.py`. Is `date`
   still used? `abort`? Anything you added and never used?
3. **Dangerous markers.** Search your templates for `|safe`. There should be none.
4. **Secrets in the repository.** Search for anything that looks like a real password or
   key:

   **macOS (Terminal):**

   ```bash
   git grep -n -i "password\|secret" -- . ':!*.md'
   ```

   **Windows (PowerShell):**

   ```powershell
   git grep -n -i "password\|secret" -- . ":!*.md"
   ```

   You'll find the sample passwords in `seed.py`, the made-up `SECRET_KEY`, and plenty of
   code that mentions the *word* `password`. All of that is expected. You're looking for
   anything that's real: a password you actually use, a key you generated, a token.
   **If you find one, stop.** It's in your Git history now, and removing the line isn't
   enough. Ask for help.
5. **Migrations.** Run `uv run flask --app tasktrail db history`. You should see three
   migrations, in order. Run `db current`, and check the database is at the latest one.

## Update your README

Your README now needs to explain accounts. Update these sections:

```
## Features

- Create, edit and delete projects and tasks
- Tasks have a status, a priority and an optional due date
- Tags, with a many-to-many link to tasks
- User accounts: register, log in and log out, with hashed passwords
- Every user sees only their own projects and tasks
- Data is saved in a SQLite database, and survives restarts
- Forms with validation and CSRF protection

## Sample accounts (development only)

After `make seed`, you can log in with:

| Email | Password |
| --- | --- |
| ada@example.com | ada-password-1 |
| grace@example.com | grace-password-1 |

These passwords are public. Never use anything like them on a real site.

## Known limitations

- The `SECRET_KEY` is a development placeholder in the code. **Do not deploy this
  app yet.**
- No password reset, "remember me", email confirmation or rate limiting
- Tags can't be added or removed from the pages yet
```

Keep your author and contact details at the top, and the Getting started and Make targets
sections from Module 6. The sample accounts list is worth having: the next person to
clone the project will want to log in as someone, and it saves them registering every
time they reset the data.

## Commit, push and open the pull request

```
git status
git add .
git commit -m "Tidy up and update README for Module 7"
git push
gh pr create --fill
gh pr view --web
```

(If `git status` already shows nothing to commit, skip the `add` and `commit` lines.)

## Review your own pull request

Open the **Files changed** tab, and read as though a colleague had sent it, with a
security reviewer's eye. For an overview first:

```
git diff --stat main...HEAD
```

Then check:

- **`models.py`:** Is the password stored only as `password_hash`? Does `User` inherit
  from `UserMixin`? Is `Tag`'s uniqueness per user?
- **`migrations/versions/`:** Are there three files now? Does the user migration back-fill
  safely, and does its `downgrade()` undo it?
- **`security.py`:** Does `safe_next_url` still have all its checks? Did anyone loosen it?
- **`__init__.py`:** Does **every** private route have `@login_required` directly under
  `@app.route`? Is `login` still redirecting through `safe_next_url`? Is `logout` a
  `POST`? Is there any `request.args` value passed straight to `redirect`?
- **`store.py`:** Does every function that returns user data take a user, or an object
  already scoped to one? Is `add_project` free of the temporary `user_id=1`?
- **Templates:** Any `|safe`? Does the logout button include a CSRF token?
- **Forms:** Is the password field a `PasswordField`, with a minimum *and* a maximum?
- **Messages:** Does the login message give away whether the email exists?
- **No data or secrets in the diff:** No `.db` file, no real keys. The `SECRET_KEY` is
  still the placeholder, and the README says so.
- **`docs/`:** Does `security-holes.md` match what you fixed?
- **Commit messages:** Would they make sense to a stranger in six months?

If you find problems, fix them on your branch, commit and push. The pull request updates
by itself.

## Update `CHANGELOG.md`

Before merging, review your Module 7 commits with
`git log checkpoint-06..HEAD --oneline` and add a `## [checkpoint-07]` section at the
top of `CHANGELOG.md` summarizing the relevant changes (`User` model and migration,
password hashing, registration/login/logout with Flask-Login, route protection,
ownership scoping, and `docs/security-holes.md`). Commit and push `CHANGELOG.md` to
`module-07`:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-07"
git push
```

When you're satisfied, click **Merge pull request**, and confirm.

## Tag it

Bring the merged work back to your computer, and create and push an annotated tag:

```
git switch main
git pull
git tag -a checkpoint-07 -m "Module 7: User accounts, password hashing, Flask-Login, and ownership scoping"
git push origin checkpoint-07
git branch -d module-07
```

(GitHub will have deleted the remote branch, if you turned that option on in Module 1.)
Run `make upgrade` once more on `main`, to be sure your own database is up to date.

## Compare with the reference

Open the reference repository's `checkpoint-07` branch (the link is on the course page)
and compare it with yours. You don't need to match it. Look at:

- How does its `get_project_or_404` scope the query?
- Does its `safe_next_url` reject anything yours accepts, or the other way round?
- How does it handle registration errors and the login message?
- Does its migration deal with existing rows the same way?
- Did it protect anything you missed?

Treat differences as things to learn from. If you ever get stuck in a later module, you
can start from the reference checkpoint.

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 7 work:

1. In a logged-out browser window, visit `/projects` and show that it redirects
   to `/login` with `?next=...`.
2. Log in as two different users (such as `ada` and `grace`, using a normal
   window and a private window), create a project as one user, and paste its
   URL into the other user's browser to prove it returns **404**.
3. Query the `users` table in `sqlite3 instance/tasktrail.db` to show that
   passwords are stored as salted hashes rather than plain text.
4. Explain the difference between authentication and authorization, and why
   returning `404` instead of `403` prevents leaking another user's data.

## Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-7-review.txt` and write your own answers under each
question:

```text
# Module 7 Review

Lesson 01: Sessions and cookies
- Why is HTTP called "stateless"? What problem does that cause?
  Answer:

- What does a cookie let a server do?
  Answer:

- Where does Flask keep the data of a session?
  Answer:

- Can a user read it? Can they change it? What exactly stops them?
  Answer:

- What are the three parts of the cookie, and what's each one for?
  Answer:

- What does the `SECRET_KEY` sign? What could an attacker do who learned it?
  Answer:

- Why shouldn't you put a password, or any secret, in the session?
  Answer:

- What does `HttpOnly` protect against?
  Answer:


Lesson 02: Password hashing and the `User` model
- Why must a password never be stored as it was typed?
  Answer:

- What's a hash, and why can't you go backwards from one?
  Answer:

- What does a salt do? What does it protect against?
  Answer:

- Why use a slow hash like scrypt, and not SHA-256?
  Answer:

- Why is there no way to get a user's old password back?
  Answer:

- What do `set_password` and `check_password` do, and why are they the only two places that deal with passwords?
  Answer:

- Why doesn't `Task` have a `user_id` column?
  Answer:

- Why can't a new `NOT NULL` owner column simply be added to a table that has rows? What are the three ways out, and which did we choose?
  Answer:

- Why does the placeholder user have a password hash of `!`?
  Answer:


Lesson 03: Registration and login
- What does Flask-Login do, and what does it leave for you?
  Answer:

- What goes into the session when someone logs in? Why is that safe to store there?
  Answer:

- What's the `user_loader` for? When does Flask-Login call it?
  Answer:

- Why does the login page give the same message for a wrong email and a wrong password?
  Answer:

- Why is logout a `POST` and not a link?
  Answer:

- Why do we store emails in lower case?
  Answer:

- Why does the password field have a *maximum* length?
  Answer:

- What stops two people registering the same email at the same moment?
  Answer:

- After this lesson, what can a logged-out visitor still do that they shouldn't?
  Answer:


Lesson 04: Protecting routes
- What does `@login_required` do when an anonymous visitor reaches the route?
  Answer:

- Why does the order of `@app.route` and `@login_required` matter?
  Answer:

- Which of your routes are public, and why? What's the rule for new routes?
  Answer:

- What's an open redirect? Write an example of an attack on it.
  Answer:

- Why is `safe_next_url` a safelist, and not a blocklist?
  Answer:

- Why are `//evil.example` and `/\evil.example` dangerous, even though they start with a slash?
  Answer:

- Why do we fall back to the project list, and not show an error, when `next` is unsafe?
  Answer:

- What does `@login_required` *not* protect you from?
  Answer:


Lesson 05: Ownership and data scoping
- What is an insecure direct object reference? How would an attacker use one?
  Answer:

- Why do the pages "work" even though they contain this bug?
  Answer:

- What's the rule for every query that touches a user's data?
  Answer:

- Why did we change `get_project_or_404`, and not each of the six routes?
  Answer:

- Why does `store.py` take the user as an argument, and not use `current_user` itself?
  Answer:

- Why do ownership failures give a `404` and not a `403`?
  Answer:

- Why is `add_tag_to_task` safer than `add_tag(task, tag)`?
  Answer:

- What does it mean for security code to "fail closed"?
  Answer:

- Why isn't using random ids a fix?
  Answer:
```

When you've answered every question, commit and push `docs/module-7-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-7-review.txt
git commit -m "Add Module 7 written review answers"
git push
```

Once it is on `main`, open `docs/module-7-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-7-review.txt`)
and send that link to your instructor.

## Check yourself and finish

You've finished Module 7 when you can tick off every line:

- [ ] `make check` passes at stage 7
- [ ] You've audited your routes, and the script shows a redirect for every private one
- [ ] A fresh copy of your project builds with `uv sync`, `make upgrade` and `make seed`
- [ ] You can register, log in and log out, and passwords are stored as hashes
- [ ] `ada` can't see, change or delete `grace`'s data, and gets a 404 for each try
- [ ] `next` can't send anyone to another site
- [ ] `docs/security-holes.md` lists the holes you found and fixed
- [ ] Your README lists the sample accounts and the known limitations
- [ ] `CHANGELOG.md` includes a `checkpoint-07` summary, committed and pushed
- [ ] You reviewed and merged your pull request, and the annotated tag `checkpoint-07` is on GitHub

### If something goes wrong

| What you see                                          | What it probably means                                                                      | What to do                                                                                                  |
|-------------------------------------------------------|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| `[FAIL] Package: flask-login` (or `email-validator`)  | Not installed in this environment                                                           | `uv add flask-login email-validator`, then `make check` again                                               |
| `make check` still runs an earlier stage              | The Makefile wasn't updated                                                                 | Change it to `--stage 7`, and check the line starts with a tab                                              |
| The audit shows `200` for a private route             | A missing `@login_required`                                                                 | Add it directly under `@app.route(...)`                                                                     |
| The audit shows `404` for a route                     | The placeholder `1` isn't a valid id for that route, so the route can't be audited this way | Check that route by hand                                                                                    |
| The audit script raises an error                      | A route needs a database row, and the test visitor isn't logged in                          | Run it after `make seed`, and check the route redirects before looking anything up                          |
| `NameError: name 'app' is not defined` in the shell   | You started a plain Python prompt                                                           | Use `uv run flask --app tasktrail shell`                                                                    |
| The fresh copy fails at `make upgrade`                | A migration isn't committed                                                                 | `git status` in your first copy. `migrations/versions/` must be tracked. Commit, push, and pull in the copy |
| The fresh copy can't log in as `ada`                  | `make seed` wasn't run                                                                      | Run it                                                                                                      |
| `git grep` finds a real secret                        | A real credential is in the repository                                                      | Stop, and get help before pushing. Removing it isn't enough                                                 |
| `git push` is rejected                                | You're on `main`, or the remote has changes                                                 | Check `git branch`. You should be on `module-07`                                                            |
| `gh pr create` says no commits                        | The branch has nothing new, or you're on `main`                                             | Check `git log --oneline main..HEAD`                                                                        |
| `git tag` says the tag already exists                 | You tagged it before                                                                        | `git tag` lists them. Don't re-use a name                                                                   |
| `git pull` says there's nothing to pull after merging | You're still on your branch                                                                 | Run `git switch main` first                                                                                 |

## What's next

TaskTrail works, and it's safe against the commonest mistakes, but its code is in a
heap. Nearly everything lives in one long `__init__.py`, and the `SECRET_KEY` sits in
plain sight. In Module 8 you'll reorganise: split the routes into **blueprints**, build
the app with an **application factory**, and move every secret and setting out of the
code into **environment variables**, which finally fixes the problem we've been warning
you about since Module 3.

| [← Previous: Lesson 05](05-ownership-and-data-scoping.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
