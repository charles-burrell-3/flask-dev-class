| [← Previous: Lesson 01](01-git-your-projects-time-machine.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-protecting-main-and-working-through-pull-requests.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------------------------------:|

# Module 01: Git and GitHub
## Lesson 02: GitHub, sharing and backing up your work

### What you'll learn

Git lives on your computer. **GitHub** is a website that keeps a copy of
your repository online. That gives you a backup, a way to share your work,
and a place to show it off, since your finished project will live there.

By the end of this lesson you'll be able to:

- Create a GitHub account and log in from the terminal
- Push your repository to GitHub
- Explain why your course repository is public, and what that means for
  secrets

### Create an account and install the GitHub CLI

1. If you don't have one yet, create a free account at
   [github.com](https://github.com). Confirm your email address.
2. Install GitHub's command-line tool, called `gh`. It lets you do GitHub
   things without leaving the terminal, and it makes logging in much less
   painful.

**macOS (Terminal):**

```bash
brew install gh
```
Homebrew may not install `gh` on some Intel-based Macs. If this is the case, you may have to install
the [GitHub CLI universal installer](https://github.com/cli/cli). 

**Windows (PowerShell, Administrator):**

```powershell
choco install gh -y
```

Close your terminal, open a new one, and check:

```
gh --version
```

### Log in

Run:

```
gh auth login
```

It asks a few questions. The wording may differ slightly, but choose these
answers:

1. Which account? **GitHub.com**
2. Preferred protocol for Git operations? **HTTPS**
3. Authenticate Git with your GitHub credentials? **Yes**
4. How would you like to authenticate? **Login with a web browser**

It shows you a one-time code. Press `Enter`, and your browser opens. Paste
the code, sign in, and approve. When the terminal says you're logged in,
confirm with:

```
gh auth status
```

### Push your project to GitHub

Make sure everything is committed (`git status` should be clean), then run:

```
gh repo create tasktrail --public --source=. --remote=origin --push
```

That creates a repository called `tasktrail` on GitHub, connects your folder
to it, and uploads your commits. Open it in your browser with:

```
gh repo view --web
```

You should see your files and your commit history.

### Why public?

You may have noticed we chose `--public`, which means anyone on the
internet can see this repository. There are two reasons:

1. **It's a portfolio.** When you finish, TaskTrail is something you can
   show to employers, and they can only see it if it's public.
2. **It lets you protect `main` for free.** In the next lesson you'll set up
   rules that stop anyone (including you) from committing straight to
   `main`. On a free GitHub account, those rules are only available for
   public repositories. (Paid plans, and GitHub's free student plan, can use
   them on private ones too. If you have one of those, you can make your
   repository private instead with `--private`, and everything else in the
   course still works.)

Public means everyone can read your code, so one rule becomes critical:
**never commit passwords, keys, tokens or your `.env` file.** Anything
pushed to a public repository should be treated as permanently public, even
if you delete it later. That's exactly what `.gitignore` is protecting you
from. If you ever commit a secret by accident, don't just delete it. Treat
the secret as stolen: change or revoke it right away, and ask for help
cleaning up the history.

### If something goes wrong

| What you see                                                               | What it probably means                           | What to do                                                                                               |
|----------------------------------------------------------------------------|--------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| `gh: command not found` or not recognized                                  | The terminal doesn't know about `gh` yet         | Close it, open a new terminal                                                                            |
| `gh auth login` can't open the browser                                     | Your system blocked it                           | Copy the address it prints and open it yourself                                                          |
| `git push` asks for a password or is rejected with an authentication error | You're not logged in, or logged in the wrong way | Run `gh auth status`. If it's not happy, run `gh auth login` again                                       |
| `remote origin already exists`                                             | The folder is already connected to a remote      | Run `git remote -v` to see it. If it's wrong, `git remote remove origin` and try again                   |
| `Updates were rejected` or `failed to push some refs`                      | GitHub has changes you don't                     | Run `git pull`, then push again                                                                          |
| `gh repo create` says the repository already exists                        | You created it earlier                           | Run `git remote add origin <the repo address>` and `git push -u origin main`. Or choose a different name |

### Check yourself

- Can you see your repository, with your commits, at github.com?
- Does your commit show under your own username?
- Can you explain why the repository is public, and what you must never
  commit to it?

| [← Previous: Lesson 01](01-git-your-projects-time-machine.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-protecting-main-and-working-through-pull-requests.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------------------------------:|
