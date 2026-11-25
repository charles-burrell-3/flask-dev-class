## Lesson 1.5: Review and checkpoint

### What you'll learn

You've set up your whole workflow. Now let's check it's all in place, mark
this point in your project's history, and compare against a reference.

By the end of this lesson you'll be able to:

- Run the checks for this module
- Tag your project with a checkpoint
- Compare your work with the reference version

### Run the checks

Update the `check` target in your Makefile so it checks this module's tools:

```make
check:
	uv run verify_env.py --stage 1
```

Then run:

```
make check
```

Stage 1 includes everything from Module 0, plus Git, the GitHub CLI, and a
check that your repository has an active ruleset protecting it. If anything
fails, follow the hint.

Commit that change using the loop you've learned: a new branch (for
example `update-check`), a commit, a push, a pull request and a merge. Then
run `git switch main` and `git pull`.

### Mark it with a tag

Make sure you're on `main` with everything pulled and a clean `git status`.
Then:

```
git tag checkpoint-01
git push origin checkpoint-01
```

A **tag** is a permanent label on a commit. You'll create one at the end of
most modules, so there's a clear record of where you were at each stage.
Look at your tags with `git tag`, and at the tag on GitHub by opening your
repository and clicking **Tags**.

### Compare with the reference

The course has a reference repository, a clean copy of the project as it
should look after each module. You'll find its link on the course page.
Compare your repository with its `checkpoint-01` branch. You don't need an
exact match. Look for:

- Do you have a `.gitignore` that covers `.venv/` and `.env`?
- Does your ruleset match the reference settings (pull request required,
  deletions and force pushes blocked, empty bypass list)?
- Does your history have clear, specific commit messages?
- Is anything in the reference that you're missing?

Treat differences as things to learn from, not as mistakes. And if you're
ever lost in a later module, you can copy that module's reference
checkpoint and carry on from there.

### Check yourself and finish

You've finished Module 1 when you can tick off every line:

- [ ] `make check` passes at stage 1
- [ ] Your repository is on GitHub, under your own account, and you know
      why it's public
- [ ] A ruleset protects `main`: your test push was rejected, and the
      bypass list is empty
- [ ] `.venv` and `.env` are in your `.gitignore`, and not in your
      repository
- [ ] You've made commits on a branch, opened a pull request, reviewed it
      on the **Files changed** tab, and merged it
- [ ] You can undo uncommitted changes with `git restore`, and a commit
      with `git revert`
- [ ] You tagged `checkpoint-01` and pushed the tag
- [ ] You can explain what a commit, a branch and a pull request are

### What's next

Great work. You now have a safe workflow, backed by GitHub's rules, that
you'll use for the rest of the course. In Module 2 you'll use it to build the first pages of TaskTrail
with Flask.
