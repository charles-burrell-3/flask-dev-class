| [← Previous: Lesson 04](04-requests-and-responses.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-reading-errors-and-debugging.md) |
|:------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|

# Module 02: Your First Flask App
## Lesson 05: Project structure, configuration and a README

### What you'll learn

Your project is about to grow, so let's give it a tidy home. You'll also
learn how an app keeps its settings, and write a README that someone else
could follow to run your app from scratch.

By the end of this lesson you'll be able to:

- Lay out a Flask project the way TaskTrail will keep it
- Use `app.config` for settings
- Write a README, then test it on a fresh copy of your project

### The shape of the project

You already created `src/tasktrail` and `tests` in lesson previously. Now add two
more folders **inside the package**: `templates` and `static`. Flask looks
for them by name, next to your app code. In `templates` you'll keep HTML
pages (starting in Module 2), and in `static` things like images and
stylesheets. Add an empty `.gitkeep` file to each so Git saves them.

**macOS (Terminal):**

```bash
mkdir -p src/tasktrail/templates src/tasktrail/static
touch src/tasktrail/templates/.gitkeep src/tasktrail/static/.gitkeep
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force src/tasktrail/templates, src/tasktrail/static
New-Item -ItemType File -Force src/tasktrail/templates/.gitkeep, src/tasktrail/static/.gitkeep
```

Your project should now look something like this:

```
tasktrail/
  src/
    tasktrail/
      __init__.py
      templates/
      static/
  tests/
  notes/
  Makefile
  README.md
  pyproject.toml
  uv.lock
  .gitignore
```

The rule of thumb: **code and the files it serves live under
`src/tasktrail`; tests live in `tests`, at the same level as `src`;
project-level files (Makefile, README, pyproject.toml) live in the root.**
You'll also have the files from Module 0, such as `hello.py` and
`verify_env.py`, and that's fine.

### Settings with `app.config`

An app often needs settings: a name, a mode, secret values. Flask keeps them
in `app.config`, which works like a dictionary:

```python
app = Flask(__name__)

app.config["APP_NAME"] = "TaskTrail"
```

You can read it back anywhere with `app.config["APP_NAME"]`. Try returning
it from your home route.

One important rule: **never put secrets directly in your code**, and
especially not in a repository. Passwords and keys belong in a separate
file that Git ignores. You'll do that properly in Module 7. For now, we
don't need any secrets, so there's nothing to hide yet.

### Write a README

A README is the front door of a project. Someone should be able to read it
and get your app running without asking you anything. A well-constructed
README has these parts:

- **Project name.** What the project is called.
- **Author.** Who made it.
- **Contact information.** How to reach you with questions or bug reports,
  such as an email address or your GitHub profile.
- **Description.** One short paragraph on what the project does and who
  it's for.
- **Installation instructions.** The exact steps to get it running on a
  fresh computer: what to install first, how to get the code, and how to
  install its dependencies.
- **`make` targets.** A list of the shortcut commands in your Makefile and
  what each one does, so nobody has to open the Makefile to find them.

Replace what's in `README.md` with something like this, using your own
details. (Run `make help` to see your current targets, and list every one
of them.)

```
# TaskTrail

## Description

TaskTrail is a web app for organizing projects and tasks. Each user
has their own projects, and each project has its own tasks. I'm
building it while learning web development with Python and Flask.

## Author

Your Name

## Contact

- Email: you@example.com
- GitHub: https://github.com/your-username

## Installation

You'll need Python 3, uv, make and Git (see Modules 0 and 1 of the
course).

    git clone https://github.com/your-username/tasktrail.git
    cd tasktrail
    uv sync

## Make targets

| Command      | What it does                                     |
| ------------ | ------------------------------------------------ |
| `make help`  | Lists the available targets                      |
| `make run`   | Starts the app at http://127.0.0.1:8000          |
| `make check` | Checks that your tools and packages are installed |

Run `make run`, then open http://127.0.0.1:8000 in your browser.
```

(The indented block holds commands. If your Markdown viewer shows it as
code, you've done it right.)

Whenever you add a new `make` target later in the course, add a row to
this table. Keeping the README current is a habit worth building early.

### Test your README on a fresh copy

This is the real test: can someone follow your README from scratch? You'll
play that someone. First, commit and push your work so far:

```
git add .
git commit -m "Add project structure and README"
git push -u origin module-01
```

Then, from a **different folder**, such as your home folder, clone your
repository into a new place and follow your README exactly, as if you'd
never seen the project:

**macOS (Terminal):**

```bash
cd ~
gh repo clone <your-username>/tasktrail tasktrail-test
cd tasktrail-test
git switch module-01
uv sync
make run
```

**Windows (PowerShell):**

```powershell
cd ~
gh repo clone <your-username>/tasktrail tasktrail-test
cd tasktrail-test
git switch module-01
uv sync
make run
```

If the app starts and you can open it in your browser, your README works.
If you had to do anything that isn't in the README, add it. Also check that
every `make` target you listed really exists. Finally, stop
the server, go back to your home folder, and delete the `tasktrail-test`
folder. It was only a test.

### If something goes wrong

| What you see                                       | What it probably means                                         | What to do                                                                                     |
|----------------------------------------------------|----------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| `gh repo clone` can't find the repository          | Wrong username or name, or you're not logged in                | Check `gh auth status`, and use `<username>/tasktrail`                                         |
| `make run` fails in the fresh copy                 | Something the app needs isn't in the repository                | Check `git status` in your original project. Maybe a file wasn't added                         |
| `uv sync` fails                                    | `pyproject.toml` or `uv.lock` wasn't committed                 | Commit both in the original and push again                                                     |
| Your `.gitkeep` files aren't tracked               | Git ignores empty folders but should track the file            | Run `git add -f src/tasktrail/templates/.gitkeep src/tasktrail/static/.gitkeep tests/.gitkeep` |
| Everything works for you but not in the fresh copy | Your project relies on something local, like an untracked file | That's the point of this test. Find what's missing and commit it                               |

### Check yourself

- Do `src/tasktrail/templates`, `src/tasktrail/static` and `tests` exist, with `tests` at the same level as `src`, and are they in your repository?
- Can you explain why secrets don't go in your code?
- Does your README include the project name, author, contact information,
  description, installation instructions and `make` targets?
- Did the app run from a fresh clone, using only your README?

| [← Previous: Lesson 04](04-requests-and-responses.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-reading-errors-and-debugging.md) |
|:------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|
