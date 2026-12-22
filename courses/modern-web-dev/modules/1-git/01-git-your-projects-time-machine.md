| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-github-sharing-and-backing-up-your-work.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------------------------------:|

# Module 01: Git and GitHub
## Lesson 01: Git, your project's time machine

### What you'll learn

Have you ever saved a file as `report-final.docx`, then `report-final-2.docx`,
then `report-REALLY-final.docx`? Git solves that problem properly. It
remembers every version of your project, lets you go back to any of them,
and lets you try risky ideas without fear.

By the end of this lesson you'll be able to:

- Explain what Git is for, and what a commit is
- Install Git and tell it who you are
- Create a repository and save your work as commits
- Use a branch to try something, then bring it back
- Keep files you shouldn't share out of your history

### The big ideas

- A **repository** (or "repo") is your project folder plus its complete
  history, kept in a hidden folder named `.git`.
- A **commit** is a saved snapshot of your project at one moment, with a
  short message about what changed. Think of a save point in a video game.
- Saving takes two steps. First you **stage** the changes you want
  (`git add`), then you **commit** them (`git commit`). Staging lets you
  choose exactly what goes in each snapshot.
- A **branch** is a separate line of work. You can experiment on a branch
  and either bring the changes back or throw them away, and your main work
  stays untouched.

### Install Git

Macs already include a version of Git, but installing it with Homebrew
gives you a current one that matches everyone else's.

**macOS (Terminal):**

```bash
brew install git
```

**Windows (PowerShell, Administrator):**

```powershell
choco install git -y
```

Close your terminal and open a new one (a normal window on Windows), then
check:

```
git --version
```

You should see something like `git version 2.x.x`.

### Tell Git who you are

Git attaches your name and email to every commit. Set them once. Use your
own details (the email you'll use for GitHub is a good choice):

```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

One more setting avoids trouble between Windows and Mac/Linux line endings.

**macOS (Terminal):**

```bash
git config --global core.autocrlf input
```

**Windows (PowerShell):**

```powershell
git config --global core.autocrlf true
```

You can see everything you've set with `git config --list`.

### Decide what Git should ignore

Some files should never be saved in your history: things that can be
rebuilt, things that are private, and clutter. Create a file named
`.gitignore` (with the leading dot) in your `tasktrail` folder, with this
inside:

```
.venv/
.env
__pycache__/
*.pyc
.DS_Store
```

- `.venv/` is your environment. uv can always rebuild it.
- `.env` is where you'll keep secrets later. Secrets must never be
  committed.
- `__pycache__/` and `*.pyc` are files Python creates automatically.
- `.DS_Store` is clutter that macOS leaves behind.

Do commit `pyproject.toml`, `uv.lock` and `.python-version`. They're the
record of what your project needs.

### Your first commit

In the terminal, in your `tasktrail` folder:

```
git init
git status
```

`git init` turns the folder into a repository. `git status` shows what Git
sees. You'll get a list of "untracked files", which are files Git hasn't
been told about yet. Check that `.venv` is **not** in that list. If it is,
check your `.gitignore` for typos.

Now stage everything and make your first commit:

```
git add .
git status
git commit -m "Add Module 0 project files"
```

After `git add .`, the second `git status` shows your files under "Changes
to be committed". After the commit you'll see a short summary. Look at your
history:

```
git log --oneline
```

You should see one line, with a short code and your message, something like:

```
a1b2c3d Add Module 0 project files
```

That's your first save point.

A quick word on commit messages. Keep them short, in the present tense, and
specific: "Add about page" is far more useful than "changes" when you're
looking through history in a month.

### Make a change, and commit it

1. Open `hello.py` and change the greeting.
2. Run `git status`. It lists `hello.py` as modified.
3. Run `git diff` to see exactly what changed. (Press `q` to leave the
   viewer.)
4. Stage and commit:

   ```
   git add hello.py
   git commit -m "Change the greeting"
   ```

5. Run `git log --oneline`. You now have two commits.

### Try a branch

Branches are where Git really shines. Let's experiment safely.

```
git switch -c experiment
```

That creates a branch called `experiment` and moves you onto it. Now change
`hello.py` again, something silly this time, and commit it:

```
git add hello.py
git commit -m "Try a silly greeting"
```

Now go back to your main line of work:

```
git switch main
```

Open `hello.py`. Your silly change is gone, because it lives on the other
branch. Switch back with `git switch experiment` and it returns. Branches
let you move between versions of your project in a second.

When you like an experiment, bring it back into `main`:

```
git switch main
git merge experiment
```

If you'd rather throw an experiment away, you can delete the branch
instead. For now, tidy up after merging:

```
git branch -d experiment
```

You'll use this pattern a lot in the course. Do your work on a branch, and
merge it once it works.

### If something goes wrong

| What you see                                              | What it probably means                                        | What to do                                                                                                                            |
|-----------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| `git: command not found` or not recognized                | The terminal doesn't know about Git yet                       | Close it, open a new terminal. If it still fails, rerun the install                                                                   |
| "Author identity unknown" or "Please tell me who you are" | You haven't set your name and email                           | Run the two `git config --global` commands above                                                                                      |
| `fatal: not a git repository`                             | You're not inside your project, or you haven't run `git init` | Run `pwd` and `ls`, move into `tasktrail`, and run `git init` if needed                                                               |
| `nothing to commit, working tree clean`                   | You haven't changed anything since the last commit            | That's fine, nothing is wrong. Make a change first                                                                                    |
| `.venv` or `.env` shows up in `git status`                | `.gitignore` is missing, misnamed or has a typo               | Check the file is named exactly `.gitignore` and the lines match. If you've already committed `.venv`, ask for help or see Appendix D |
| A strange text editor opens when you commit               | You left off `-m "message"`, so Git opened an editor          | If it's Vim, press `Esc`, type `:q!` and press `Enter` to leave, then commit again with `-m`                                          |
| `warning: CRLF will be replaced by LF` (Windows)          | Git is tidying line endings                                   | It's a harmless warning. Carry on                                                                                                     |
| `CONFLICT` appears when you merge                         | The two branches changed the same lines                       | Don't panic. Run `git merge --abort` to go back to how things were. We won't create conflicts in this course                          |

### Check yourself

- Can you explain a commit in your own words?
- Does `git log --oneline` show at least two commits, and does
  `git status` show a clean working tree?
- Did switching branches change what's in `hello.py`?
- Is `.venv` missing from `git status`, and do you know why?

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-github-sharing-and-backing-up-your-work.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------------------------------:|
