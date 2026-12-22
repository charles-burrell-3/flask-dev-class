| [← Previous: Lesson 05](05-keeping-a-changelog.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:---------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 01: Git and GitHub
## Lesson 06: Review and checkpoint

### What you'll learn

You've set up your whole workflow. Now let's check it's all in place, mark
this point in your project's history, and compare against a reference.

By the end of this lesson you'll be able to:

- Run the checks for this module
- Update `CHANGELOG.md` with a summary of changes for `checkpoint-01`
- Tag your project with an annotated checkpoint tag and push it to GitHub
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

### Update `CHANGELOG.md` and merge

Before tagging, update `CHANGELOG.md` on your `update-check` branch (along
with your `Makefile` change) so the summary of Module 1's changes is committed
and pushed to GitHub as part of your pull request. Run `git log --oneline` to
review your commits, then move your `## [Unreleased]` notes into a
`## [checkpoint-01]` section at the top of `CHANGELOG.md`:

```markdown
## [checkpoint-01] - YYYY-MM-DD

### Added

- Initialized Git repository with `.gitignore` covering `.venv/` and `.env`
- Published repository to GitHub and protected `main` with a branch ruleset
- Added `CHANGELOG.md` and updated `make check` to stage 1
```

Commit both your `Makefile` and `CHANGELOG.md` changes on your `update-check`
branch, push, open a pull request, review it, and merge. Then bring `main` up
to date:

```
git switch main
git pull
```

### Mark it with a tag

Make sure you're on `main` with everything pulled and a clean `git status`.
Create an annotated tag with a summary message and push it to GitHub:

```
git tag -a checkpoint-01 -m "Module 1: Git, GitHub, branch rulesets, and changelog"
git push origin checkpoint-01
```

A **tag** is a permanent label on a commit. You'll create one at the end of
most modules, so there's a clear record of where you were at each stage.
Look at your tags with `git tag`, inspect the tag's summary with
`git show checkpoint-01 --no-patch`, and view it on GitHub by opening your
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

### Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-1-review.txt` and write your own answers under each
question:

```text
# Module 1 Review

Lesson 01: Git, your project's time machine
- Can you explain a commit in your own words?
  Answer:

- Does `git log --oneline` show at least two commits, and does `git status` show a clean working tree?
  Answer:

- Did switching branches change what's in `hello.py`?
  Answer:

- Is `.venv` missing from `git status`, and do you know why?
  Answer:


Lesson 02: GitHub, sharing and backing up your work
- Can you see your repository, with your commits, at github.com?
  Answer:

- Does your commit show under your own username?
  Answer:

- Can you explain why the repository is public, and what you must never commit to it?
  Answer:


Lesson 03: Protecting `main` and working through pull requests
- Did your direct push to `main` get rejected, and can you say why?
  Answer:

- Is your bypass list empty, and do you know why that matters?
  Answer:

- Did you review your README pull request on the **Files changed** tab before merging?
  Answer:

- Does `main` on your computer match `main` on GitHub after `git pull`?
  Answer:

- Can you explain why we require a pull request even when approvals are set to 0?
  Answer:


Lesson 04: Undoing mistakes and exploring history
- What's the difference between `git restore` and `git revert`?
  Answer:

- Why is `git revert` safe to use on work you've pushed?
  Answer:

- Where does the undone commit go after a revert?
  Answer:

- Can you say which two commands to avoid for now, and why?
  Answer:


Lesson 05: Keeping a changelog
- Why keep a `CHANGELOG.md` when `git log` already exists?
  Answer:

- Why must `CHANGELOG.md` be committed on your branch *before* merging and tagging `main`?
  Answer:

- What's the difference between `git tag checkpoint-01` and `git tag -a checkpoint-01 -m "..."`?
  Answer:

- Which command pushes a tag to GitHub?
  Answer:
```

When you've answered every question, commit and push `docs/module-1-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-1-review.txt
git commit -m "Add Module 1 written review answers"
git push
```

Once it is on `main`, open `docs/module-1-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-1-review.txt`)
and send that link to your instructor.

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
- [ ] `CHANGELOG.md` includes a `checkpoint-01` summary, committed and pushed
- [ ] You created and pushed the annotated tag `checkpoint-01`
- [ ] You can explain what a commit, a branch and a pull request are

### What's next

Great work. You now have a safe workflow, backed by GitHub's rules, that
you'll use for the rest of the course. In Module 2 you'll use it to build the first pages of TaskTrail
with Flask.

| [← Previous: Lesson 05](05-keeping-a-changelog.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:---------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
