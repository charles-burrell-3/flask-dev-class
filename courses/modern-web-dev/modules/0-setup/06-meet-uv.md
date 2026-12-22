| [← Previous: Lesson 05](05-installing-python-3-and-vs-code.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-your-first-python-file.md) |
|:---------------------------------------------------------------|:------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 06: Meet uv

### What you'll learn

[uv](https://docs.astral.sh/uv/) is probably the newest idea in this module, and it quietly shapes the
rest of the course. Every library you use, every command that runs your
app, and later the way it gets packaged, all go through uv. So we'll spend
a little time on *why* before *how*.

By the end you'll be able to:

- Explain the problem uv solves
- Install uv
- Create a Python project, add a library to it, and remove it again

### The problem

Imagine you have two projects on your laptop. One needs version 2 of a
library, and the other needs version 3. If both projects share one place
for their libraries, one of them is going to break.

The solution is to give each project its own private space for libraries,
called a **virtual environment**. It lives in a folder named `.venv`. You
also want a written record of exactly what each project needs, so you can
rebuild it on any computer.

Python's own tools can do this, but it takes several commands and a bit of
fuss. uv does it all in one tool, and quickly. (This is also why Homebrew's
Python on a Mac refuses to install libraries globally. It's nudging you to
use a project environment, which is exactly what we'll do.)

### Install it

**macOS (Terminal):**

```bash
brew install uv
```

**Windows (PowerShell, Administrator):**

```powershell
choco install uv -y
```

Close your terminal and open a new one, then check:

```
uv --version
```

You should see something like `uv 0.x.x`.

### The four commands you'll use all course

| Command            | What it does                                         |
|--------------------|------------------------------------------------------|
| `uv init`          | Starts a new Python project                          |
| `uv add <library>` | Adds a library to your project                       |
| `uv run <thing>`   | Runs something inside your project's environment     |
| `uv sync`          | Rebuilds the environment from your project's records |

You'll never need to "activate" anything. `uv run` takes care of the
environment for you. That also means you'll skip a PowerShell quirk that
older tutorials often trip over.

### The files uv creates

- **`pyproject.toml`** lists what your project needs.
- **`uv.lock`** records the exact versions, so everyone who uses the
  project gets the same ones.
- **`.venv/`** is the environment itself. You can always rebuild it, so it
  never gets shared.

### A note about older tutorials

You'll find lots of tutorials online that use older tools. Here's how to
translate:

| Older tutorials say                      | With uv, you do this                                   |
|------------------------------------------|--------------------------------------------------------|
| `python -m venv .venv`, then activate it | `uv init` and `uv run` (the environment is automatic)  |
| `pip install flask`                      | `uv add flask`                                         |
| `pip freeze > requirements.txt`          | Nothing. `pyproject.toml` and `uv.lock` are the record |
| `pip install -r requirements.txt`        | `uv sync`                                              |
| `python app.py`                          | `uv run python app.py`                                 |

### Try it: your first uv project

Go to the `tasktrail` folder in your terminal. If you're not sure how, use
`cd` and check with `pwd`.

1. Start a project:

   ```
   uv init --vcs none
   ```

   The `--vcs none` part stops uv from setting up version control. We'll
   do that ourselves in Module 1.

2. Look at what appeared. Open `pyproject.toml`, `main.py` and
   `.python-version` in VS Code.

3. Run the starter program:

   ```
   uv run main.py
   ```

   The first time, uv creates the `.venv` folder for you and you may see
   a few lines about it. Then the program prints a friendly hello.

4. Add a small library, just to see what happens:

   ```
   uv add rich
   ```

   Open `pyproject.toml` and `uv.lock` again. They've changed.

5. Use it:

   ```
   uv run python -c "from rich import print; print('[bold green]It works[/]')"
   ```

   You should see the words in bold green.

6. Remove it again:

   ```
   uv remove rich
   ```

   Check the two files once more. The library is gone from both.

### If something goes wrong

| What you see                                              | What it probably means                                           | What to do                                                                                                                                                        |
|-----------------------------------------------------------|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `uv: command not found` or not recognized                 | The terminal doesn't know about uv yet                           | Close it and open a new terminal. If it still fails, rerun the install command                                                                                    |
| `uv init` says a project already exists                   | You already ran it in this folder                                | That's fine. Look at the files and carry on                                                                                                                       |
| uv prints a message about downloading Python              | It couldn't find the Python you installed, so it fetched its own | Run `uv python list` to see what it found, and check `python3 --version` (macOS) or `python --version` (Windows). Your install from lesson 0.5 may need attention |
| An error mentions a network problem when adding a library | Your connection or a firewall                                    | Check your internet connection and try again                                                                                                                      |
| `uv add` fails inside the wrong folder                    | You're not inside the project                                    | Run `pwd`, move into `tasktrail`, and try again                                                                                                                   |

### Check yourself

- Can you explain, with an example, why two projects might need different
  versions of a library?
- What are `pyproject.toml`, `uv.lock` and `.venv` each for? Which one
  never gets shared?
- Did `uv run main.py` run, and did adding and removing `rich` change your
  files?

| [← Previous: Lesson 05](05-installing-python-3-and-vs-code.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-your-first-python-file.md) |
|:---------------------------------------------------------------|:------------------------------:|:------------------------------------------------:|--------------------------------------------------:|
