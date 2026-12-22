| [← Previous: Lesson 06](06-reading-errors-and-debugging.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 02: Your First Flask App
## Lesson 07: Review and checkpoint

### What you'll learn

You've done a lot in this module. This lesson wraps it up: you'll review
your own work, merge it, mark it with a tag, and compare it against a
reference.

By the end of this lesson you'll be able to:

- Review your own pull request
- Merge it and tag your project
- Compare your work with the reference version

### Run the checks

First, update your `check` target so it checks this module's tools. Change
the line in your Makefile to:

```make
check:
	uv run verify_env.py --stage 2
```

Then run:

```
make check
```

Stage 2 includes everything from Modules 0 and 1, plus Flask. If anything
fails, follow the hint.

### Review your own work

You've been committing on the `module-02` branch. Make sure everything is
pushed, then open a pull request:

```
git push
gh pr create --fill
```

Open it in your browser with `gh pr view --web`. Click **Files changed**
and read through everything you did in this module, line by line, as if a
colleague had sent it to you. Ask yourself:

- Is there anything I'd be embarrassed to leave in?
- Are there leftover test routes or files I no longer need?
- Would someone understand each commit message?

If you spot something, fix it, commit and push again. The PR updates by
itself.

### Update `CHANGELOG.md`

Before merging, review your Module 2 commits with
`git log checkpoint-01..HEAD --oneline` and add a `## [checkpoint-02]` section
at the top of `CHANGELOG.md` summarizing the relevant changes (Flask app,
routes, `src/tasktrail` layout, README, and bug fixes). Commit and push
`CHANGELOG.md` to your branch so it is included in the pull request:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-02"
git push
```

When you're happy with the pull request, click **Merge pull request**.

### Bring it home and mark it

```
git switch main
git pull
git tag -a checkpoint-02 -m "Module 2: First Flask app, routes, project layout, and README"
git push origin checkpoint-02
```

A **tag** is a permanent label on a commit. You'll create one at the end of
most modules, so there's a clear record of where you were at each stage.

### Compare with the reference

The course has a reference repository, a clean copy of the project as it
should look after each module. You'll find its link on the course page.
Compare your project with its `checkpoint-02` branch. You don't need an
exact match, and your code will certainly differ in details. Look for:

- Do your routes cover the same things?
- Is anything in the reference that you're missing?
- Is there a better way of doing something than yours?

Treat differences as things to learn from, not as mistakes. And if you're
ever lost in a later module, you can copy that module's reference checkpoint
and carry on from there.

### Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 2 work:

1. Start TaskTrail from a clean terminal with `make run` and open
   `http://127.0.0.1:8000` in your browser.
2. Visit `/`, `/about`, `/projects`, `/projects/1`, `/echo?name=<your-name>`,
   and your redirect route while keeping the browser **Network** tab open so
   you can point out `200`, `302`, and `404` status codes.
3. Open `src/tasktrail/` and `README.md` in VS Code and briefly walk through
   your project layout.
4. Explain in your own words what happens between typing a URL in the browser
   and Flask returning a response.

### Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-2-review.txt` and write your own answers under each
question:

```text
# Module 2 Review

Lesson 01: How the web works
- Can you explain what a request and a response are?
  Answer:

- What do 200, 404 and 500 mean?
  Answer:

- What's the difference between a `GET` and a `POST`?
  Answer:

- Can you find a request's status code in your browser's Network tab?
  Answer:


Lesson 02: Your first Flask app
- Does `http://127.0.0.1:8000` show your greeting, and `/about` show your new page?
  Answer:

- Can you explain what the `@app.route` line does?
  Answer:

- What's debug mode, and why should you never use it on a real site?
  Answer:

- Is your first Flask commit in `git log --oneline`?
  Answer:


Lesson 03: Routing in depth
- Can you say what `<int:project_id>` does, and why `/projects/abc` gives a 404?
  Answer:

- Why is `url_for` better than writing the address by hand?
  Answer:

- Did you see the redirect (a 302 followed by a 200) in your Network tab?
  Answer:


Lesson 04: Requests and responses
- What does `request.args` hold, and how is it different from `request.form`?
  Answer:

- What status codes did your three test routes return?
  Answer:

- Can you explain what `jsonify` does?
  Answer:


Lesson 05: Project structure, configuration and a README
- Do `src/tasktrail/templates`, `src/tasktrail/static` and `tests` exist, with `tests` at the same level as `src`, and are they in your repository?
  Answer:

- Can you explain why secrets don't go in your code?
  Answer:

- Does your README include the project name, author, contact information, description, installation instructions and `make` targets?
  Answer:

- Did the app run from a fresh clone, using only your README?
  Answer:


Lesson 06: Reading errors and debugging
- Did all five addresses work, with five separate fix commits in `git log --oneline`?
  Answer:

- Can you explain which part of a traceback to read first?
  Answer:

- Can you name which error goes with a missing import, and which with a function that returns nothing?
  Answer:
```

When you've answered every question, commit and push `docs/module-2-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-2-review.txt
git commit -m "Add Module 2 written review answers"
git push
```

Once it is on `main`, open `docs/module-2-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-2-review.txt`)
and send that link to your instructor.

### Check yourself and finish

You've finished Module 2 when you can tick off every line:

- [ ] `make check` passes at stage 2
- [ ] Your repository is on GitHub, with your Module 2 commits
- [ ] `make run` starts your app, and you can see it at
      `http://127.0.0.1:8000`
- [ ] Your code lives in `src/tasktrail`, with `tests` beside `src`
- [ ] Your app has routes for `/`, `/about`, `/projects`,
      `/projects/<number>`, `/echo` and a redirect
- [ ] Your README has all six parts and worked on a fresh clone
- [ ] You fixed all five bugs in the repair lab
- [ ] `CHANGELOG.md` includes a `checkpoint-02` summary, committed and pushed
- [ ] You merged a pull request and pushed the annotated tag `checkpoint-02`
- [ ] You can explain a request and a response, and what a status code is

### What's next

Great work. You now have a workflow you'll use for the rest of the course,
and the first real pages of TaskTrail. In Module 3 you'll make those pages
look good, using templates, so your app produces proper web pages instead of
plain text.

| [← Previous: Lesson 06](06-reading-errors-and-debugging.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
