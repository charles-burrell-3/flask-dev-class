| [← Previous: Lesson 09](09-automating-with-make.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------|:------------------------------:|-------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 10: Verify your setup

### What you'll learn

Let's finish the module by turning "I think it works" into "I know it
works". You'll use a short script that checks your setup and tells you
exactly what's wrong if anything is. Think of it as a friendly safety check
before the real building begins.

A failed check isn't a failure on your part. It's the check doing its job,
and each one tells you how to fix it.

By the end you'll be able to:

- Prove your environment is set up correctly
- Read a failed check and fix it
- Add the check to your Makefile

### Add the verify script

The script is in **Appendix C**. Open it, copy the code, and save it as
`verify_env.py` in your `tasktrail` folder. Make sure the file name is
exactly right.

Then run it for this module. The number after `--stage` is the module
number:

```
uv run verify_env.py --stage 0
```

### What you should see

When everything is set up, the output looks something like this:

```
[PASS] Python 3.10 or newer
[PASS] Homebrew installed
[PASS] uv installed
[PASS] make installed
[PASS] VS Code on PATH

5/5 checks passed
```

(On Windows, the second line says `Chocolatey installed` instead.)

If a check fails, you'll see a `FAIL` line and a hint underneath, like this:

```
[FAIL] uv installed
       fix: Install uv with your package manager (lesson 0.6)
```

Read the hint, follow it, and run the script again. Repeat until every
check passes.

### If something goes wrong

| What you see                                        | What it probably means                                          | What to do                                                                |
|-----------------------------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------------------|
| `FAIL` on Python                                    | Python isn't installed, or is too old                           | Revisit lesson 0.5 and check `python3 --version` or `python --version`    |
| `FAIL` on the package manager                       | It isn't on your PATH                                           | Revisit lesson 0.4, and open a new terminal                               |
| `FAIL` on uv, make or VS Code                       | The tool isn't installed, or the terminal hasn't noticed it yet | Open a new terminal. If it still fails, rerun the install from its lesson |
| `can't open file ... verify_env.py`                 | The file is in a different folder, or misnamed                  | Run `pwd` and `ls`, and check the file name                               |
| `SyntaxError`                                       | The script didn't copy completely                               | Copy it again from Appendix C, making sure you got the whole thing        |
| A check passes in one terminal but fails in another | The two have different PATHs                                    | Use a freshly opened terminal for both                                    |

### Add it to your Makefile

Now make the check a single short command. Add this target to your
Makefile, and remember the tab:

```make
check:
	uv run verify_env.py --stage 0
```

Add `check` to the `.PHONY` line as well. From now on, `make check` runs
your setup check. It will become the first thing you run whenever you sit
down to work. It confirms nothing has changed, and in later modules the
stage number will go up as you add tools.

### Check yourself and finish

You've finished Module 0 when you can tick off every line:

- [ ] `brew --version` or `choco --version` prints a version number
- [ ] `uv --version` works, and you created a project with `uv init`
- [ ] You wrote and ran a shell script
- [ ] You ran at least four Makefile targets, including `check`
- [ ] `uv run verify_env.py --stage 0` shows every check passing
- [ ] `hello.py` runs with `uv run`
- [ ] You can state the goal of the course in one sentence
- [ ] You know which window needs Administrator rights and which doesn't

### What's next

Great work. Your computer is ready, and you've learned more than you might
realize: a package manager, a project tool, a script and a Makefile. In
Module 1 you'll learn Git, which keeps a history of your work, and you'll
start building TaskTrail itself. Before you do, take a moment to enjoy
having a clean, working setup. That's the foundation for everything that
follows.

| [← Previous: Lesson 09](09-automating-with-make.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------|:------------------------------:|-------------------------------------------------:|
