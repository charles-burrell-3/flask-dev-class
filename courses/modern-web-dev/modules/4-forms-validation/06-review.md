| [← Previous: Lesson 05](05-edit-and-delete-flows.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-----------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 04: Forms and Validation
## Lesson 06: Review and checkpoint

## What you'll learn

You've built a lot in this module: forms, validation, redirects, flash
messages, and full create, edit and delete flows. This last lesson is about
finishing properly. You'll tidy up, test the app from top to bottom, review
your own work as a pull request, and mark it with a tag.

By the end of this lesson you'll be able to:

- Run this module's checks
- List every route in your app, and clean up leftovers
- Walk through your app the way a new user would, and try to break it
- Review your own pull request against a forms checklist
- Merge it and tag `checkpoint-04`

## Run the checks

First, update the `check` target in your Makefile so it covers this module's
tools. Change the line to:

```make
check:
	uv run verify_env.py --stage 4
```

(Remember that the command line under a Makefile target starts with a **tab**,
not spaces.) Then run:

```
make check
```

Stage 4 includes everything from earlier modules, plus Flask-WTF. If any
line fails, follow the hint next to it.

## See all your routes

Flask can list every route in your app. Run this:

```
uv run flask --app tasktrail routes
```

You'll get a table with three columns: the **endpoint** (the function name),
the **methods**, and the **rule** (the address). After this module you
should see these, plus a few more:

| Endpoint         | Methods   | Rule                                                    |
|------------------|-----------|---------------------------------------------------------|
| `home`           | GET       | `/`                                                     |
| `about`          | GET       | `/about`                                                |
| `project_list`   | GET       | `/projects`                                             |
| `project_new`    | GET, POST | `/projects/new`                                         |
| `project_detail` | GET       | `/projects/<int:project_id>`                            |
| `project_edit`   | GET, POST | `/projects/<int:project_id>/edit`                       |
| `project_delete` | GET, POST | `/projects/<int:project_id>/delete`                     |
| `task_new`       | GET, POST | `/projects/<int:project_id>/tasks/new`                  |
| `task_edit`      | GET, POST | `/projects/<int:project_id>/tasks/<int:task_id>/edit`   |
| `task_delete`    | GET, POST | `/projects/<int:project_id>/tasks/<int:task_id>/delete` |
| `static`         | GET       | `/static/<path:filename>`                               |

(Flask also adds HEAD and OPTIONS to the methods automatically. You can
ignore those.)

This list is a useful health check. If a route you expected isn't there,
or two are missing, something's misnamed or misplaced.

## Tidy up

Over the last few modules you made some routes and bits of scaffolding just
to experiment with. Before you ship this module, clean them out. Go
through this list:

1. **Playground routes.** Your routes table probably also shows leftovers
   such as `/echo`, `/teapot`, `/forbidden-fruit`, `/go-to-projects`,
   `/go-to-first-project` and `/flash-demo`. They were for learning, and
   you've learned. Delete them from `src/tasktrail/__init__.py`. If you
   delete `/echo`, you may find `jsonify` is no longer used. Remove it from
   the import line too (and any other names that are no longer used).
2. **The `/form-test` route** from Lesson 4.1, if it's still there.
3. **Debug `print` lines.** Search for any left over:

   **macOS (Terminal):**

   ```bash
   grep -n "print(" src/tasktrail/*.py
   ```

   **Windows (PowerShell):**

   ```powershell
   Select-String -Path src/tasktrail/*.py -Pattern "print\("
   ```

   If nothing prints, you're clean. Otherwise, remove each one.
4. **Experiments** you added in "Try it" exercises, such as the extra
   `colour` field, or a `validate_title` check for shouting.
5. **`evil.html`.** If it's still on your Desktop, delete it. Since it
   isn't in your project, Git won't notice, but it's good housekeeping.
6. **`broken_app.py`**, if you didn't remove it in Module 2.

After deleting routes, restart the app, click through every page, and
re-run `flask routes` to confirm what's left matches the table above.

## Walk through your app

Testing individual lessons is one thing. Using the whole app the way a
stranger would is another, and it shows up different problems. **Stop the
app and start it again** so you begin with fresh sample data, then do this:

1. Open the home page. Click through to the projects list.
2. Create a new project called "Garden". Check the message you get.
3. Add three tasks to it, with different statuses, priorities, and due dates.
   Leave one due date blank.
4. Check the project list. Is the new project there, and does its progress bar
   make sense?
5. Edit the project's description. Edit one task's status to "done" and see
   it struck through.
6. Delete one task. Delete the whole project, and check that you're taken
   back to the list.
7. Press the browser's **back** button a few times. Does anything strange
   happen, such as a resubmit warning?
8. Resize the window to a phone width. Is every page still usable?

Now try to **break it**. Real users, and attackers, do things you didn't
plan for. Try each of these, and decide whether the result is acceptable:

| Try this                                                                               | What a good app does                                                                                     |
|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| A project name of 81 characters                                                        | Shows the length error                                                                                   |
| A project name that is only spaces                                                     | Shows the "give it a name" error                                                                         |
| A name like `<script>alert(1)</script>`                                                | Shows it as plain text, with no pop-up, everywhere it appears: the list, the page, and the flash message |
| A task title with emoji, or accents                                                    | Works fine                                                                                               |
| Priority `0`, `4`, `-1`, `2.5`, `abc`                                                  | Shows an error, never saves it                                                                           |
| Two browser tabs: delete a project in one, then submit a task form for it in the other | A 404 page, not a crash                                                                                  |
| Visit `/projects/abc` or `/projects/-1`                                                | A 404 page                                                                                               |
| Double-click the submit button very fast                                               | At most one extra item, and nothing broken. (A real fix is a database constraint, later.)                |
| Leave the form open for more than an hour, then submit                                 | A message about an expired token                                                                         |

If something breaks (an error page, a crash, or a result that makes no
sense), you've found a bug. Fix the ones that are quick to fix, and write the
rest down. You'll see a few of them again in Module 6.

## A checklist for forms

Here's a short list of rules you've learned this module. Keep it, because
you'll apply it to every form you build for the rest of your career:

- Every form that changes data uses **POST**, never GET.
- Every POST form has a **CSRF token**: `{{ form.hidden_tag() }}` for
  Flask-WTF forms, or `csrf_token()` for plain ones. `CSRFProtect` enforces it.
- **The server validates** every field. Browser checks are only a courtesy.
- Error messages say **what to fix**, and sit next to the field.
- After a **successful** POST, **redirect**. After a failed one, show the
  form again with the errors.
- Data you look up by id is looked up **inside its owner**, and a missing
  thing gives a **404**.
- Things the user typed are only ever shown through Jinja's **autoescaping**.
  You never use `|safe` on them.
- Destructive actions ask for **confirmation**.

## Update your README

Your README should describe what the app can do now. Add a short section
under the description, for example:

```
## Features

- Create, edit and delete projects
- Add, edit and delete tasks inside each project
- Forms with validation and CSRF protection
- Flash messages after every action

## Known limitations

- Data is stored in memory and is lost when the app restarts
- There are no user accounts yet, so everyone sees the same data
```

Being upfront about limitations is a sign of a good README. If you added any
`make` targets this module, add them to the table too.

## Commit, push and open the pull request

Check everything's committed, then push your branch:

```
git status
git add .
git commit -m "Tidy up and update README for Module 4"
git push -u origin module-04
```

(If `git status` already shows nothing to commit, skip the `add` and
`commit` lines.) Then open the pull request:

```
gh pr create --fill
gh pr view --web
```

## Review your own pull request

This is the most useful five minutes of the module. Open the **Files
changed** tab, and read every line of your own work as though a colleague had
sent it to you. Before you start, get an overview of its size:

```
git diff --stat main...HEAD
```

Then check, file by file:

- **`forms.py`:** Does every field that needs a validator have one? Are the
  messages friendly? Is the past-date rule only on `NewTaskForm`?
- **`store.py`:** Is the data code all in this one file? Any unused
  function?
- **`__init__.py`:** Is `CSRFProtect` set up? Do all the routes that change
  data accept POST? Any `print` or leftover experiments?
- **Templates:** Does every form have `hidden_tag()` or `csrf_token()`? Is
  `|safe` used anywhere? (It shouldn't be.)
- **Commit messages:** Would they make sense to a stranger in six months?
- **Secrets:** Is there anything in the diff that shouldn't be public? Your
  repository is public, so look carefully, though the only "secret" in the code is the
  made-up development `SECRET_KEY`, which is fine for now.

If you find problems, fix them on your branch, commit, and push. The pull
request updates by itself.

## Update `CHANGELOG.md`

Before merging, review your Module 4 commits with
`git log checkpoint-03..HEAD --oneline` and add a `## [checkpoint-04]` section
at the top of `CHANGELOG.md` summarizing the relevant changes (Flask-WTF
forms, CSRF protection, input validation, Post/Redirect/Get with flash
messages, and create/edit/delete flows). Commit and push `CHANGELOG.md` to
`module-04`:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-04"
git push
```

When you're satisfied, click **Merge pull request**, and confirm.

## Tag it

Bring the merged work back to your computer, then create and push an annotated
tag with a summary message:

```
git switch main
git pull
git tag -a checkpoint-04 -m "Module 4: Flask-WTF forms, CSRF protection, validation, and CRUD flows"
git push origin checkpoint-04
```

Tidy up your local branch with `git branch -d module-04` (GitHub will have
deleted the remote one, if you turned that option on in Module 1).

## Compare with the reference

Open the reference repository's `checkpoint-04` branch (the link is on the
course page) and compare it with yours. You don't need to match it. Look for:

- Does the reference put anything in a different place from you?
- How do its forms and validators differ?
- Is there a test or a check in the reference you didn't think of?
- Did it handle any of the "break it" cases better than you did?

Treat differences as things to learn from, not as mistakes. If you ever get
stuck in a later module, you can start from the reference checkpoint.

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 4 work:

1. Start TaskTrail with `make run` and demonstrate creating a new project,
   then adding, editing, and deleting a task — pointing out the flash messages
   and URL redirects.
2. Submit an invalid form (such as an empty required field or a past due date
   on a new task) to show validation error messages displayed next to the
   fields without saving bad data.
3. Inspect a form in browser dev tools to point out the hidden CSRF token, and
   enter HTML tags (like `<b>test</b>`) into a title to show it renders safely
   as plain text.
4. Explain in your own words why POST routes redirect instead of rendering a
   template directly (Post/Redirect/Get).

## Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-4-review.txt` and write your own answers under each
question:

```text
# Module 4 Review

Lesson 01: HTML forms and POST
- What's the difference between GET and POST, and when do you use each?
  Answer:

- Which form attribute determines the name your Python code uses to read a value?
  Answer:

- What does `request.form.get("name", "")` do that `request.form["name"]` doesn't?
  Answer:

- Why does reloading a page after a POST show a warning?
  Answer:

- In your own words: what is CSRF, and what stops it?
  Answer:

- Did the `evil.html` page manage to submit to your app? What does that tell you?
  Answer:


Lesson 02: Flask-WTF forms
- Can you explain what a form class is, and how it saves you work compared with writing HTML by hand?
  Answer:

- What are the two conditions for `validate_on_submit()` to return `True`?
  Answer:

- What does `{{ form.hidden_tag() }}` add to the page, and why does a forged request fail without it?
  Answer:

- Why does the CSRF token need a `SECRET_KEY`?
  Answer:

- What did `evil.html` do the first time, and what did it do after this lesson? Why?
  Answer:


Lesson 03: Validation
- Why does the server validate, even if the browser does too?
  Answer:

- What's the difference between `DataRequired` and `InputRequired`, and when did we need the second one?
  Answer:

- What does `Optional()` do when the field is empty?
  Answer:

- How does Flask-WTF know to run `validate_due` without you calling it?
  Answer:

- Why did we make `NewTaskForm` a subclass, rather than putting the past-date rule in `TaskForm`?
  Answer:

- Where do the error messages in `field.errors` come from?
  Answer:


Lesson 04: Post/Redirect/Get, flash messages and saving data
- What goes wrong if a route shows a page directly after a successful POST?
  Answer:

- Can you describe Post/Redirect/Get in three steps?
  Answer:

- Why do you **not** redirect when validation fails?
  Answer:

- How does a flash message get from one request to the next?
  Answer:

- Why does `store.py` use `PROJECTS.append(...)` instead of reassigning the list?
  Answer:

- Why is it useful to keep the data-handling code in its own file?
  Answer:

- What happens to your data when the app restarts, and why?
  Answer:


Lesson 05: Edit and delete flows
- What does CRUD stand for, and which letter did this lesson add?
  Answer:

- What does `ProjectForm(data=project)` do, and why do the user's changes win over the stored data on submit?
  Answer:

- Why does deleting need a confirmation step and a POST, and not just a link?
  Answer:

- What does `CSRFProtect(app)` do that `hidden_tag()` alone doesn't?
  Answer:

- Why do we look for a task *inside its project* rather than searching every task?
  Answer:

- Why is there a separate `NewTaskForm`?
  Answer:
```

When you've answered every question, commit and push `docs/module-4-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-4-review.txt
git commit -m "Add Module 4 written review answers"
git push
```

Once it is on `main`, open `docs/module-4-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-4-review.txt`)
and send that link to your instructor.

## Check yourself and finish

You've finished Module 4 when you can tick off every line:

- [ ] `make check` passes at stage 4
- [ ] `flask routes` shows the routes in the table, and the playground routes
      are gone
- [ ] No debug `print` lines or experiments are left in your code
- [ ] You can create, edit and delete projects and tasks
- [ ] Bad input shows errors next to the fields, and is never saved
- [ ] Every successful POST redirects, and shows a flash message
- [ ] Forged requests (like `evil.html`) are rejected
- [ ] HTML typed into a field is shown as plain text everywhere
- [ ] Your README lists the features and the limitations
- [ ] `CHANGELOG.md` includes a `checkpoint-04` summary, committed and pushed
- [ ] You reviewed, merged, and pushed the annotated tag `checkpoint-04` to GitHub
- [ ] You completed the [Checkpoint 1 Quiz (Modules 0–4)](../../quizzes/checkpoint-1-quiz.md) and submitted your answers to your instructor

### If something goes wrong

| What you see                                          | What it probably means                            | What to do                                                          |
|-------------------------------------------------------|---------------------------------------------------|---------------------------------------------------------------------|
| `[FAIL] Package: flask-wtf`                           | Flask-WTF isn't installed in this environment     | `uv add flask-wtf`, then `make check` again                         |
| `make check` still runs stage 3                       | The Makefile wasn't updated                       | Change it to `--stage 4`, and check the line starts with a tab      |
| `flask routes` errors with an import error            | A deleted route left an import or function broken | Read the last line of the error, and fix the file and line it names |
| `NameError` after deleting a route                    | Something still uses a name you removed           | Search the file for that name                                       |
| `git push` is rejected                                | You're on `main`, or the remote has changes       | Check `git branch`. You should be on `module-04`                    |
| `gh pr create` says no commits                        | The branch has nothing new, or you're on `main`   | Check `git log --oneline main..HEAD`                                |
| `git tag` says the tag already exists                 | You tagged it before                              | `git tag` lists them. Don't re-use a name                           |
| `git pull` says there's nothing to pull after merging | You're still on your branch                       | Run `git switch main` first                                         |

## What's next

Your app now looks like a real product and handles input safely, but all
its data vanishes when it restarts. In Module 5 you'll learn **SQL**, the
language databases speak, and practice it on its own. Then in Module 6 you'll
bring a real database into TaskTrail, so that what people create is still
there tomorrow.

| [← Previous: Lesson 05](05-edit-and-delete-flows.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-----------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
