| [← Previous: Lesson 03](03-protecting-main-and-working-through-pull-requests.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-keeping-a-changelog.md) |
|:---------------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------:|

# Module 01: Git and GitHub
## Lesson 04: Undoing mistakes and exploring history

### What you'll learn

Git's biggest promise is that you can undo things. This lesson shows you
how, so that when you make a mistake later in the course (and you will),
you'll know exactly what to do instead of panicking.

By the end of this lesson you'll be able to:

- See what changed, and when, using `git diff`, `git log` and `git show`
- Throw away changes you haven't committed
- Undo a commit safely without rewriting history
- Know which commands are dangerous, and avoid them

### Looking back

You already know `git log --oneline`. Here are a few more ways to look at
your history:

```
git log --oneline --graph
git show HEAD
git diff
git diff --staged
```

- `git log --oneline --graph` draws your branches and merges as a little
  picture.
- `git show HEAD` shows the most recent commit: its message and exactly
  what it changed. `HEAD` is Git's name for "where you are right now".
  You can also give it a commit code from the log, like `git show a1b2c3d`.
- `git diff` shows changes you haven't staged yet.
- `git diff --staged` shows changes you've staged but not committed.

Press `q` to leave any viewer that fills the screen.

### Undoing changes you haven't committed

Edit a file, and decide you hate the change. To put the file back exactly
as it was at the last commit:

```
git restore hello.py
```

Careful: this throws the change away, and Git can't get it back, because
you never saved it. Use `git diff` first if you aren't sure.

If you've staged a change with `git add` and want to unstage it (keeping
the edit in the file):

```
git restore --staged hello.py
```

### Undoing a commit safely

Suppose you committed something you shouldn't have. The safe way to undo
it is `git revert`, which makes a **new commit** that cancels out an old
one:

```
git revert HEAD
```

Git opens an editor with a suggested message. Save and close it (in Vim,
press `Esc`, type `:wq`, press `Enter`). Check `git log --oneline`. Your
bad commit is still in the history, followed by a commit that undoes it.
Nothing was erased, which is why this is the safe option, and the only one
you should use on work you've already pushed.

### The danger zone

You will see advice online to use `git reset --hard` or `git push --force`.
Both can destroy work permanently. You used `reset --hard` once in Lesson
1.3, which was safe only because that commit had never been pushed and you
wanted it gone. Beyond that, for this course you don't need either, and your
protected `main` blocks force pushes anyway. If you ever feel you need one,
stop and ask for help first.

### Try it

Do the practice on its own branch, so `main` stays clean:

```
git switch main
git switch -c undo-practice
```

1. **Restore.** Open `hello.py`, delete the whole file's contents, and save.
   Run `git status` and `git diff` to see the damage. Then run
   `git restore hello.py` and check the file is back.
2. **Unstage.** Make a small edit to `hello.py`, run `git add hello.py`,
   and see it listed under "Changes to be committed". Unstage it with
   `git restore --staged hello.py`, then restore the file itself.
3. **Revert.** Create a file named `notes/oops.txt` with any text, then
   commit it (`git add notes/oops.txt`, `git commit -m "Add oops file"`).
   Undo it with `git revert HEAD`. Check that the file is gone and that
   `git log --oneline` shows both commits.
4. **Look back.** Run `git log --oneline --graph` and `git show` on one of
   your earlier commits. Find the commit where you changed the greeting.
5. Push the branch, open a pull request with `gh pr create --fill`, review
   it on the **Files changed** tab, and merge it, the way you did for the
   README. Then bring `main` up to date:

   ```
   git push -u origin undo-practice
   gh pr create --fill
   gh pr merge --merge
   git switch main
   git pull
   ```

### If something goes wrong

| What you see                                                                 | What it probably means                                      | What to do                                                           |
|------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------|
| `error: pathspec 'hello.py' did not match any file(s) known to git`          | You're in the wrong folder, or the file was never committed | Run `pwd` and `ls`. Check the file name                              |
| `git revert` opens an editor and you can't get out                           | It's Vim                                                    | Press `Esc`, type `:wq`, press `Enter`                               |
| `git revert` says there's nothing to revert or complains about local changes | You have uncommitted edits                                  | Commit them or run `git restore` on them first, then try again       |
| `gh pr merge` asks questions                                                 | It's asking how you want to merge                           | Choose "Create a merge commit". Or merge on GitHub's website instead |
| You restored a file and wish you hadn't                                      | The change was never committed, so it's gone                | This is why we commit often. Next time, run `git diff` first         |

### Check yourself

- What's the difference between `git restore` and `git revert`?
- Why is `git revert` safe to use on work you've pushed?
- Where does the undone commit go after a revert?
- Can you say which two commands to avoid for now, and why?

| [← Previous: Lesson 03](03-protecting-main-and-working-through-pull-requests.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-keeping-a-changelog.md) |
|:---------------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------:|
