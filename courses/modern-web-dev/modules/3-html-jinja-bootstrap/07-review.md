| [← Previous: Lesson 06](06-build-the-tasktrail-interface.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 03: Jinja Templates, HTML/CSS and Bootstrap
## Lesson 07: Review and checkpoint

### What you'll learn

Time to wrap up Module 3. You'll check your tools, review your own work,
merge it, tag it, and compare against the reference.

### Run the checks

Update your Makefile's `check` target to this module's stage:

```make
check:
	uv run verify_env.py --stage 3
```

Then run:

```
make check
```

Nothing new is installed in this module, so it should pass. If it doesn't,
follow the hints.

### Update your README

Your README lists your `make` targets. If you added any this module, add
them to the table. It's also a good time to add a sentence about what the
app can do now.

### Review your pull request

```
git push -u origin module-03
gh pr create --fill
gh pr view --web
```

Open the **Files changed** tab and read your own work as though a colleague
sent it. Ask yourself:

- Is there leftover test code, such as a `1 / 0` route or a `projects=[]`
  experiment?
- Are there templates I'm no longer using?
- Is any template doing too much?
- Would someone understand my commit messages?

Fix anything you find, commit, and push.

### Update `CHANGELOG.md`

Before merging, review your Module 3 commits with
`git log checkpoint-02..HEAD --oneline` and add a `## [checkpoint-03]` section
at the top of `CHANGELOG.md` summarizing the relevant changes (Jinja
templates, shared base layout, Bootstrap styling, flash messages, and custom
error pages). Commit and push `CHANGELOG.md` to `module-03`:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-03"
git push
```

When you're happy, merge the pull request on GitHub.

### Tag it

```
git switch main
git pull
git tag -a checkpoint-03 -m "Module 3: Jinja templates, Bootstrap styling, flash messages, and error pages"
git push origin checkpoint-03
```

### Compare with the reference

Open the reference repository's `checkpoint-03` branch (the link is on the
course page) and compare with yours. You don't need to match it. Look for:

- Does its base template do anything yours doesn't?
- How did it organize its macros and includes?
- Is its layout easier to read than yours? What makes it so?
- Is there a Bootstrap component it uses that you haven't tried?

If you ever get stuck in a later module, you can start from the reference
version of the previous checkpoint.

### Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 3 work:

1. Start TaskTrail with `make run` and visit `/`, `/about`, `/projects`, and
   `/projects/1`, showing the shared navbar and footer, responsive Bootstrap
   project cards with progress bars, and the task table with status badges.
2. Resize the browser window between narrow and wide widths to demonstrate the
   responsive Bootstrap grid.
3. Trigger a flash message and visit a nonexistent URL (such as
   `/projects/999`) to show your custom 404 error page.
4. Open `base.html` and one child template in VS Code and explain how template
   inheritance and Jinja auto-escaping work.

### Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-3-review.txt` and write your own answers under each
question:

```text
# Module 3 Review

Lesson 01: Jinja basics
- Can you explain the difference between `{{ ... }}` and `{% ... %}`?
  Answer:

- Does your `/projects` page show all three projects, with a message for the empty one?
  Answer:

- What does autoescaping do, and what attack does it prevent?
  Answer:

- Why shouldn't you use `|safe` on something a user typed?
  Answer:


Lesson 02: Template inheritance
- Can you explain what `{% extends %}` and `{% block %}` do?
  Answer:

- If you change the footer, do all pages change?
  Answer:

- What's the difference between an include and a macro?
  Answer:

- Does `/projects/99` give a 404?
  Answer:


Lesson 03: HTML and CSS essentials
- Can you name the four layers of the box model, from inside to outside?
  Answer:

- What's the difference between a class selector and an element selector?
  Answer:

- Why use `<nav>` and `<main>` instead of just `<div>`?
  Answer:

- Can you change something in the dev tools, and then make the change permanent in your CSS file.
  Answer:


Lesson 04: Styling with Bootstrap
- Does your project list show one, two or three cards per row as you resize?
  Answer:

- Can you read `mb-3`, `py-4` and `col-md-6` and say what each does?
  Answer:

- Where would you look to find out how to add a progress bar?
  Answer:

- Why is Bootstrap linked before your own stylesheet?
  Answer:


Lesson 05: Flash messages and error pages
- Why do flash messages need a `SECRET_KEY`?
  Answer:

- Why is the key in our code only OK for now?
  Answer:

- What does the `, 404` after `render_template` do?
  Answer:

- Do your flash messages disappear when you reload?
  Answer:


Lesson 06: Build the TaskTrail interface
- Do both pages work for all three sample projects?
  Answer:

- Does your empty project look intentional, not broken?
  Answer:

- Can you explain how `selectattr` counts the done tasks?
  Answer:

- Did you look at your pages on a narrow window?
  Answer:
```

When you've answered every question, commit and push `docs/module-3-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-3-review.txt
git commit -m "Add Module 3 written review answers"
git push
```

Once it is on `main`, open `docs/module-3-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-3-review.txt`)
and send that link to your instructor.

### Check yourself and finish

You've finished Module 3 when you can tick off every line:

- [ ] `make check` passes at stage 3
- [ ] Your pages are rendered from templates, not Python strings
- [ ] All pages share one base layout, with a navbar and footer
- [ ] `/projects` shows responsive cards with progress bars
- [ ] `/projects/<id>` shows a task table with badges
- [ ] Flash messages and a custom 404 page work
- [ ] A task titled `<b>bold</b>` appears as plain text, and you can
      explain why
- [ ] `CHANGELOG.md` includes a `checkpoint-03` summary, committed and pushed
- [ ] You merged your pull request and pushed the annotated tag `checkpoint-03`

### What's next

Your app now looks like a real product, but you can't change any of the
data from the browser. In Module 4 you'll add forms, so people can create,
edit and delete projects and tasks. You'll also learn how to check what
they type before you trust it.

| [← Previous: Lesson 06](06-build-the-tasktrail-interface.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
