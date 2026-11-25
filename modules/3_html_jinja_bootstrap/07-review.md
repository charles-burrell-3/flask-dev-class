## Lesson 3.7: Review and checkpoint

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

Fix anything you find, commit, and push. When you're happy, merge the pull
request on GitHub.

### Tag it

```
git switch main
git pull
git tag checkpoint-03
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
- [ ] You merged your pull request and tagged `checkpoint-03`

### What's next

Your app now looks like a real product, but you can't change any of the
data from the browser. In Module 4 you'll add forms, so people can create,
edit and delete projects and tasks. You'll also learn how to check what
they type before you trust it.