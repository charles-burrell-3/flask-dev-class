## Lesson 2.7: Review and checkpoint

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
itself. When you're happy, click **Merge pull request**.

### Bring it home and mark it

```
git switch main
git pull
git tag checkpoint-02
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
- [ ] You merged a pull request and tagged `checkpoint-02`
- [ ] You can explain a request and a response, and what a status code is

### What's next

Great work. You now have a workflow you'll use for the rest of the course,
and the first real pages of TaskTrail. In Module 3 you'll make those pages
look good, using templates, so your app produces proper web pages instead of
plain text.