| [← Previous: Lesson 08](08-simple-shell-scripts.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 10 →](10-verify-your-setup.md) |
|:----------------------------------------------------|:------------------------------:|:------------------------------------------------:|---------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 09: Automating with make

### What you'll learn

This lesson introduces a handy idea that comes back throughout the course:
a project should be able to describe its own routine jobs. Later you'll
have commands like "start the app" and "run the tests". Instead of
remembering them, you'll give each a short name, with a tool called
`make`.

You haven't got much to automate yet, so we'll plant the habit with a few
small tasks. Your Makefile will grow with every module. A fair warning:
`make` is old, fussy about tabs, and a little rougher on Windows. We'll
point out the bumps.

By the end you'll be able to:

- Explain what `make` does and why projects use it
- Read and write a small Makefile
- Run a named task from the terminal

### Install it

**macOS:** `make` comes with Apple's Command Line Tools, which Homebrew
installed in lesson 0.4. Check:

```bash
make --version
```

**Windows (PowerShell, Administrator):**

```powershell
choco install make -y
```

Close your terminal, open a new normal PowerShell window, and check:

```powershell
make --version
```

You should see something like `GNU Make 4.x`.

### What make does

`make` runs named tasks, called **targets**, that are written in a file
called a `Makefile`. It was invented to build programs, but today it's
mostly used as a project's menu of shortcuts. It's useful because:

- long commands get a short, memorable name
- the Makefile documents how the project works
- everyone on the project runs the same commands

How is it different from a script? A script is a small program with logic
inside it. A Makefile is a menu of named commands. Use a script when you
need decisions and loops, and `make` when you just want short names.

### Anatomy of a Makefile

Each rule looks like this:

```make
target:
	command to run
```

The most important thing to know is that the command line must be
**indented with a tab**, not spaces. This catches almost everyone out at
least once. VS Code is good at handling it for Makefiles, but it's the first
thing to check when something breaks.

A line starting with `.PHONY` tells `make` that these names are tasks, not
files.

### Try it: your first Makefile

In VS Code, create a file named exactly `Makefile` (no extension) in your
`tasktrail` folder, and paste this in:

```make
ifeq ($(OS),Windows_NT)
SHELL := powershell.exe
.SHELLFLAGS := -NoProfile -Command
endif

.PHONY: help hello update

help:
	@echo Targets are help, hello and update
hello:
	uv run hello.py
update:
	uv lock
	uv sync
```

The first three lines only matter on Windows, where they tell `make` to run
its commands in PowerShell. On a Mac they do nothing. Keep recipes simple,
with one command per line and no quote marks inside them. Commands like
`uv` and `ls` work the same on both systems, so they're safe.

Now run your targets:

```
make help
make hello
make update
```

Each prints what you'd expect. Running plain `make` with no name runs the
first target, here `help`.

Then:

1. Add a target of your own that runs one of your warm-up programs from
   lesson 0.7.
2. **Break it on purpose.** Change the tab in front of one command to
   spaces, and run `make`. You'll get an error that says `missing
   separator`. That's the classic Makefile mistake. Now you'll recognize
   it. Put the tab back and it works again.

### If something goes wrong

| What you see                                            | What it probably means                                | What to do                                                                           |
|---------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------|
| `missing separator`                                     | A recipe line starts with spaces, not a tab           | Replace the leading spaces with a single tab                                         |
| `make: command not found` or not recognized             | The terminal doesn't know about make yet              | Close it and open a new terminal. On Windows, check the install ran as Administrator |
| `No rule to make target 'xyz'`                          | The target name is misspelled or isn't in the file    | Check the spelling and the Makefile                                                  |
| `make: *** No targets specified and no makefile found`  | You're in the wrong folder, or the file name is wrong | Run `pwd` and `ls`, and make sure the file is named exactly `Makefile`               |
| A command with quote marks behaves strangely on Windows | Quoting differs between make and PowerShell           | Simplify the recipe, or move the complicated part into a script                      |
| `make hello` says `hello.py` can't be found             | You're running it from the wrong folder               | Run `pwd` and move into `tasktrail`                                                  |
| Nothing prints for `make notes` on Windows              | The `notes` folder is empty or missing                | Run `ls notes` yourself and check                                                    |

### Check yourself

- Can you explain the difference between a script and a Makefile?
- Did four targets run, including one you wrote?
- Can you explain what `missing separator` means and how to fix it?

| [← Previous: Lesson 08](08-simple-shell-scripts.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 10 →](10-verify-your-setup.md) |
|:----------------------------------------------------|:------------------------------:|:------------------------------------------------:|---------------------------------------------:|
