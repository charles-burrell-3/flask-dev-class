| [← Previous: Lesson 01](01-pytest-basics.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-the-test-client-and-fixtures.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|

# Module 09: Testing with pytest
## Lesson 02: Code coverage

## What you'll learn

You have some tests. The big question is: *how much of TaskTrail do they actually exercise?*

**Code coverage** answers it. While your tests run, a tool watches which lines of your code get
executed, and afterwards it tells you what percentage ran, and, more usefully, **which lines never did**.
Every line that never ran is a line that could be broken, and nothing would tell you.

By the end of this lesson you'll be able to:

- Measure coverage with `pytest-cov`, and read the report
- Explain why good coverage matters, and what it *can't* tell you
- Configure a minimum, **80%**, that makes the build fail when coverage drops below it
- Use a set of strategies to raise coverage honestly
- Create an HTML report that shows missed lines in colour
- **Leave out** files that hold data and set-up, not behaviour (like `seed.py`), and explain why that's fair
- Install a **pre-commit hook** that runs your tests before every commit
- Know when, and how, to **lower the threshold temporarily**, without letting it become permanent

Make sure you're on your `module-09` branch, with your Lesson 9.1 work committed.

## Why coverage matters

Imagine TaskTrail has a bug in the "delete project" route, and none of your tests ever visit it.
Every test passes. You change something next month, the route quietly breaks, and you find out when a
user complains. Coverage would have flagged that route on day one as **0% covered**.

Good coverage gives you:

- **A map of your blind spots.** The report names the exact files and line numbers that no test has run.
- **Confidence to change things.** The more of your code is exercised by tests, the more a green test run tells you.
- **A guard against slow decay.** A minimum percentage turns "we should test more" into a rule the
  build enforces. When someone adds code without tests, the number drops, and the build fails.

And just as important, here's what it **can't** do:

- **Executed isn't verified.** A test that calls a function and asserts nothing still counts as covering it.
  Coverage tells you a line *ran*, not that it ran *correctly*.
- **100% isn't the goal.** Chasing the last few percent produces silly tests. 80% is a common, sensible floor.
- **A high number can't make weak tests good.** It's a floor, not a grade.

Think of coverage as a smoke detector. It tells you where nobody has looked, but it can't tell you
the house is safe.

## What you'll install

```
uv add --dev pytest-cov
```

This installs `pytest-cov`, a pytest plugin, and `coverage`, the tool that does the measuring. Both are
development-only. In Step 8 you'll also run `uv add --dev pre-commit`, for the commit hook. Commit
`pyproject.toml` and `uv.lock` with this lesson.

## Step 1: measure it

Run your tests with coverage switched on:

```
uv run pytest --cov=src/tasktrail
```

`--cov=src/tasktrail` says "measure the code in this folder". After the usual test results you'll get a
table like this one. (Your numbers and file list will differ.)

```
---------- coverage: platform ... ----------
Name                                    Stmts   Miss  Cover
-----------------------------------------------------------
src/tasktrail/__init__.py                  32     14    56%
src/tasktrail/blueprints/auth.py           41     41     0%
src/tasktrail/blueprints/projects.py       52     52     0%
...
-----------------------------------------------------------
TOTAL                                     340    250    26%
```

Here's what the columns mean:

- **Stmts**: how many lines of real code (statements) are in the file.
- **Miss**: how many of them no test ran.
- **Cover**: the percentage that did run.

Right now, you'll see a low total, and several files at **0%**: the routes, the store, the models. That's
exactly what you'd expect. So far, you've only tested one small function. The report just made that
visible, in numbers.

(Notice that `__init__.py` isn't at zero. Importing a file runs its top-level lines, like `import`
statements and `def` lines, so those count as covered. The *bodies* of the functions haven't run.)

## Step 2: put the settings in `pyproject.toml`

Typing `--cov=src/tasktrail` every time is tedious, and the minimum needs a home. Add these sections
to the bottom of `pyproject.toml`:

```toml
[tool.coverage.run]
source = ["src/tasktrail"]
branch = true

[tool.coverage.report]
fail_under = 80
show_missing = true
skip_covered = true
exclude_also = [
    "if __name__ == .__main__.:",
]
```

What each line does:

- **`source`** tells coverage which code to measure: yours, not Flask's, not the tests themselves.
- **`branch = true`** also measures **branches**: both sides of every `if`. Without it, a line like
  `if x: ...` counts as covered even if the `if` was never false. With it, coverage notices that you
  never tested the other way.
- **`fail_under = 80`** is the gate. If total coverage is below 80%, the command **fails** (a non-zero
  exit code), exactly as a failing test would.
- **`show_missing = true`** adds a `Missing` column with the line numbers that didn't run.
- **`skip_covered = true`** hides files that are at 100%, so the report shows only what needs attention.
- **`exclude_also`** lists lines to ignore. This one skips the `if __name__ == "__main__":` line that you
  might have at the bottom of a script. (The dots stand for any character, so we avoid quote-mark clashes.)

Now the command is shorter:

```
uv run pytest --cov
```

## Step 3: watch it fail

Run it:

```
uv run pytest --cov
```

At the bottom of the report you'll see something like:

```
FAIL Required test coverage of 80% not reached. Total coverage: 26.42%
```

Your tests all passed, but the command still fails. That's the gate working. Check the exit code
if you like, to see what a CI server (Module 12) would see:

**macOS (Terminal):**

```bash
uv run pytest --cov > /dev/null; echo $?
```

**Windows (PowerShell):**

```powershell
uv run pytest --cov | Out-Null; echo $LASTEXITCODE
```

A `0` means success, and anything else means failure. You should see a non-zero number.

**This failure is expected.** You've set a standard, and you haven't yet met it. Over the next
lessons you'll write tests for the pages, the logins and the whole CRUD flow, and the number will
climb. By the end of the module, the gate will be green. Until then, don't lower the 80. Raise
the tests instead.

## Step 4: add `make coverage`

Open your `Makefile`. Add a `coverage` target below `test`, with a real Tab before the command:

```makefile
coverage:
	uv run pytest --cov
```

Add `coverage` to the `.PHONY:` line too, if you have one. Why a separate target, and not
change `test`? Because `make test` is the quick command you'll run constantly while you work, and
you don't want it red for every small change. `make coverage` is the full check you run before a
commit, and that automation will run later. Both use the same tests.

Also tell Git to ignore the files coverage produces. Add these lines to `.gitignore`:

```
.coverage
htmlcov/
```

`.coverage` is a data file, and `htmlcov/` is the HTML report from Step 7. Neither belongs in your repo.

## Step 5: leave out what isn't behaviour

Coverage should measure the code that *does things* for your users. Some files aren't like that. Your
`seed.py` loads sample users and projects for development, and `sample_data.py` is a pile of data
that `seed.py` reads. Neither one is part of the running app, they hold little or no logic, and
testing them is mostly testing that a list is a list. Counting them just drags your percentage down
for no benefit.

Coverage lets you **omit** files, so they're left out of the measurement altogether. Add one line to
the `[tool.coverage.run]` section in `pyproject.toml`:

```toml
[tool.coverage.run]
source = ["src/tasktrail"]
branch = true
# Development tooling and sample data: not app behaviour, so not measured.
omit = [
    "src/tasktrail/seed.py",
    "src/tasktrail/sample_data.py",
]
```

If your files live somewhere else, change the paths to match. (A pattern with a star works too:
`"*/seed.py"` matches a `seed.py` in any folder.) Run `uv run pytest --cov` again, and the two files
disappear from the report, and the total changes.

(Your `migrations/` folder doesn't need to be listed. It sits outside `src/tasktrail`, and `source`
already limits the measurement to your package.)

### The rules for omitting

Omitting is legitimate, but it's also the easiest way to cheat, because every omitted file *shrinks the
thing being measured*. Apply a strict test before you add one:

- **Is it data or set-up, rather than behaviour?** Sample data, seed scripts and one-off tools: yes.
  A route, a model method, a form or a security check: **never**.
- **Would a bug in it hurt a user?** If so, it needs a test, not an exemption.
- **Can you say why in one line?** Put the reason in a comment above the list, like the one above.
- **Is the list short?** If it keeps growing, ask what you're avoiding.

`seed.py` passes that test. It only runs when *you* type `make seed`, and its output is visible
straight away. `auth.py` fails it, however awkward it is to test.

## Step 6: see the number move

Let's add a few quick tests and watch the total change. (You'll learn what the `test_client` is in
the next lesson. For now, just type it in.) Create `tests/test_app_basics.py`:

```python
import pytest

from tasktrail import create_app


def test_testing_config_uses_a_throwaway_database():
    app = create_app("testing")

    assert app.config["TESTING"] is True
    assert app.config["SQLALCHEMY_DATABASE_URI"] == "sqlite:///:memory:"


def test_an_unknown_config_name_is_refused():
    with pytest.raises(ValueError):
        create_app("nonsense")


def test_a_missing_page_shows_the_404_page():
    app = create_app("testing")
    client = app.test_client()

    response = client.get("/no-such-page")

    assert response.status_code == 404
```

Three things are new:

- **`pytest.raises(ValueError)`** is a test that passes only if the code inside it *raises* that error.
  Testing that bad input is refused is just as important as testing that good input works.
- **`create_app("testing")`** is the factory you built in Module 8, giving you a fresh app that uses the
  throwaway settings.
- **`app.test_client()`** is a pretend browser. It sends a request straight to the app, with no server
  and no network, and gives you back the response.

Run `uv run pytest --cov` again. The total will rise, since you've now run the factory, the config,
the error handler, and the routing. It'll still be well below 80, and that's fine. Look at what
changed in the report, though, and notice that `config.py` and parts of `__init__.py` have moved up.

## Step 7: read the report like a detective

The terminal table tells you *how much*. The HTML report shows you *exactly where*. Run:

```
uv run pytest --cov --cov-report=html
```

This writes a folder called `htmlcov`. Open `htmlcov/index.html` in your browser:

**macOS (Terminal):**

```bash
open htmlcov/index.html
```

**Windows (PowerShell):**

```powershell
start htmlcov/index.html
```

You'll see every file, with its coverage. Click one, such as `blueprints/projects.py`. Your source
code appears, with the lines **highlighted**:

- **Green** lines ran during your tests.
- **Red** lines never ran.
- **Yellow** lines are *partial branches*: an `if` that only ever went one way.

Read the red lines. This is the most useful thing in the lesson: the report is literally a to-do
list of tests to write. A red `flash(...)` inside `if form.validate_on_submit():` tells you "no test ever
submitted this form successfully". A red `return render_template(...)` after a failed check says "no
test ever submitted bad data".

## Step 8: run the tests before every commit

Tests only protect you if you run them, and the moment you're most likely to forget is when you're
in a hurry to commit. Git has a built-in answer: a **hook** is a small script that Git runs at a
particular moment. The `pre-commit` hook runs just before a commit is recorded, and if it fails,
**the commit is cancelled**.

Git's hooks live in a hidden folder that isn't part of the repo, so they don't travel with a clone.
The `pre-commit` tool fixes that. It keeps the hook's settings in a file you *do* commit, and installs
the hook with one command. Install it as a dev dependency:

```
uv add --dev pre-commit
```

Create a file called `.pre-commit-config.yaml` in the project root:

```yaml
repos:
  - repo: local
    hooks:
      - id: pytest
        name: Run the unit tests
        entry: uv run pytest -q
        language: system
        pass_filenames: false
        always_run: true
```

What it says:

- **`repo: local`** means the hook runs a command on your own machine, with nothing downloaded.
- **`entry: uv run pytest -q`** is the command. `-q` keeps the output short.
- **`language: system`** means "just run the command as it is", using your own tools.
- **`pass_filenames: false`** and **`always_run: true`** mean "don't hand pytest the list of changed
  files, and run on every commit". We want the *whole* suite, always, since a change in one file can break a
  test for another.

Now install the hook into your repository. You do this once per clone:

```
uv run pre-commit install
```

It prints `pre-commit installed at .git/hooks/pre-commit`. Add a target to your `Makefile`, so
nobody forgets the command, and so you can put it in your README:

```makefile
hooks:
	uv run pre-commit install
```

(Add `hooks` to `.PHONY:` if you have one.)

### Watch it block a commit

Let's prove it works. Break a test on purpose. In `tests/test_security.py`, change an expected value
so a test fails. Then try to commit:

```
git add .
git commit -m "This should be stopped"
```

You'll see:

```
Run the unit tests.......................................................Failed
- hook id: pytest
- exit code: 1

...the failing test output...
```

and **no commit is made**. Fix the test, run the same `git commit` again, and the hook shows
`Passed` and the commit goes through. Remember, `git status` still shows your changes after a blocked
commit, because nothing was thrown away.

### Which command should the hook run?

The hook above runs the plain tests, not the coverage gate, and that's deliberate:

- **Plain tests** are fast, and "your change broke something" is exactly what you want to hear *before* a commit.
- **The coverage gate** is a measure of the whole suite, so it's stricter. If the hook ran it, a
  commit with a small new feature would be refused until you had written all of its tests, and
  people tend to respond by switching the hook off.

The coverage gate does its job in `make coverage`, and later in an automated check (Module 12). If your
team wants it in the hook, change the `entry` to `uv run pytest --cov -q`, and read the next
section first.

### The escape hatch

Git lets you skip hooks: `git commit --no-verify`. It exists for emergencies, such as committing a
half-finished file to a branch just to save your work. It isn't a habit. Anything you skip locally
will be checked again by the automated build later, so skipping only delays the bad news.

## When to lower the threshold, temporarily

Sometimes you'll hit a situation like this: the gate is at 80%, you add a feature, and coverage
dips to 78%, so `make coverage` fails (or your hook does, if you added `--cov` to it). You can't write
all the tests *right now*, but the feature has to be committed. Is lowering `fail_under` ever
the right move?

**Sometimes, yes, if it's honest, visible and temporary.** Think of it as borrowing against the
future. It's fine if you write it down, and dangerous if you forget. The responsible way:

1. **First, try to write the tests.** Look at the HTML report for the red lines in your *new* code.
   Often two or three tests close the gap, and no lowering is needed.
2. **If you really must, lower it to your actual number, not lower.** Run `make coverage`, read the
   total (say 78.4%), and set `fail_under = 78`. That keeps the floor where you are, and it still
   blocks any further slide. Dropping it to 50 "to be safe" gives away everything.
3. **Say it's temporary, in the file:**

   ```toml
   [tool.coverage.report]
   # TEMPORARY: lowered from 80 while the dashboard tests are written. Restore to 80.
   fail_under = 78
   ```

4. **Put it in its own commit**, with a message that can't be missed:

   ```
   git commit -m "TEMPORARY: lower coverage gate from 80 to 78 for the dashboard work"
   ```

   Because it's separate, anyone reading the history can see exactly when the standard slipped, and
   `git log -S"fail_under" --oneline` finds every change to it.
5. **Set a way to restore it.** Write the tests as the very next piece of work, and put "restore
   the coverage gate to 80" on your to-do list, or on the pull request checklist. A temporary change
   with no reminder attached is a permanent one.
6. **Restore it before you merge.** The pull request that lands on `main` should have the real number.

For a *single run*, there's a lighter option that changes no files: give the number on the command
line, which overrides the file:

```
uv run pytest --cov --cov-fail-under=70
```

Use it to see if a change is close, or to commit with a temporary hook override. It leaves nothing behind
to forget.

### Don't confuse this with cheating

Lowering the gate is acceptable when the code is **coming**, with the tests following within the
module or the week. It isn't acceptable when the aim is to avoid ever writing them. The difference
is the paper trail. If your changes to `fail_under` are labelled, separate, and always followed by a
restore, you're managing a schedule. If it only ever goes down, and nobody can explain why, you're
losing the standard.

In *this* course, you've been given a ready-made example: the gate is already red, because the
tests are still to come. By Lesson 9.7, you'll have restored the standard through tests alone,
with nothing lowered.

## Strategies for raising coverage

You'll use all of these in the next few lessons. Keep the list handy.

1. **Start with the biggest red.** Sort by the `Miss` column, and test the file with the most untested
   lines first, which is where the effort pays most.
2. **Test the happy path and the failure path.** Every route has two stories: the form is valid and
   things work, and the form is invalid, or the user isn't allowed, and they don't. A route
   with only a happy-path test leaves its error branches red.
3. **Test each HTTP method.** A route that accepts `GET` and `POST` needs a test for each: one to show
   the form, one to submit it.
4. **Test every branch.** Whenever you see an `if`, `elif` or `else`, you need an input that goes down each
   side. That's what `branch = true` is checking.
5. **Test the unhappy users.** Logged out, wrong password, someone else's project, an id that doesn't
   exist. In TaskTrail, these are your security features, and also a big share of your lines.
6. **Use `parametrize`.** One test, many inputs (Lesson 9.1), is the cheapest way to cover many branches.
7. **Test the layers separately.** The functions in `store.py` can be tested directly with the database,
   without going through a web page. Small tests like these are fast, and they point straight at the bug.
8. **Delete dead code.** If a line can't be reached, it's clutter, so remove it instead of testing it.
9. **Exclude only what's truly untestable, and say why.** For the rare line that can't be tested, add the
   comment `# pragma: no cover` to it. Use this sparingly, since every exclusion is a promise that the
   line is safe, with nothing to check it.
10. **Raise the floor over time.** When coverage settles at 90%, raise `fail_under` to 90, and it can't slide back.

## What not to do

It's tempting to game the number, and it's worth saying plainly that it defeats the purpose:

- **Don't write tests with no `assert`.** They raise the percentage, and prove nothing.
- **Don't lower `fail_under` quietly to make a build pass.** If it fails, find the untested code first. If you must lower it, follow the temporary-lowering steps above, so it's labelled, separate and restored.
- **Don't scatter `# pragma: no cover`, or grow the `omit` list, to hide red lines.** That's hiding the smoke, not putting out the fire.
- **Don't chase 100%.** The last few lines are often not worth it. Chase *meaning*.

A useful self-check for any test: *if I deleted the line this test covers, would the test fail?* If
the answer is no, the test isn't protecting anything, whatever the report says.

## Commit

```
git add .
git commit -m "Add pytest-cov with an 80% coverage gate and a pre-commit test hook"
```

This is the first commit that runs your new hook, so you'll see `Run the unit tests... Passed` before it
goes through. You're committing a gate that currently fails, and that's deliberate: the hook and
`make test` stay green, `make coverage` is red, and the lessons ahead will turn it green. (By the
pull request in Lesson 9.7, it'll have been green for a while.)

Also add a line to your `README.md`, under the installation steps, so the next person who clones the
project doesn't miss it: *"After installing, run `make hooks` once to turn on the pre-commit test check."*

## Try it

1. Do the lesson end to end, and commit.
2. Note your total coverage after Step 3, and again after Step 5.
3. Open the HTML report. Which file has the most red? Which has the least?
4. Open `htmlcov` for `config.py`. Which lines are red, and why?
5. Make `fail_under` 20 temporarily, and run `make coverage`. Does it pass now? Put it back to 80, and say
   in a sentence why changing it would be the wrong fix.
6. In the HTML report, find a **yellow** (partial branch) line. What input would turn it green?
7. Write a test that covers a line but asserts nothing. Watch coverage go up, and then ask yourself what
   the test is worth.
8. Add `seed.py` and `sample_data.py` to `omit`, and compare the totals before and after. By how many
   points did it move? Would you be comfortable explaining that in a code review?
9. Make a test fail, and try to commit. Then try `git commit --no-verify`. What's the difference, and
   what did you give up? Undo that commit (`git reset --soft HEAD~1`) and fix the test.
10. Practise the temporary lowering on a scratch branch: set `fail_under` to your current total, rounded
    down, add the comment, and make `make coverage` pass. Commit it with a `TEMPORARY:` message, then
    restore 80 and see it go red again. Then delete the branch.

## If something goes wrong

| What you see                                                    | What it probably means                                                        | What to do                                                                             |
|-----------------------------------------------------------------|-------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| `pytest: error: unrecognized arguments: --cov`                  | `pytest-cov` isn't installed                                                  | `uv add --dev pytest-cov`, and run with `uv run`                                       |
| `CoverageWarning: No data was collected`                        | Coverage is measuring the wrong folder                                        | Check `source = ["src/tasktrail"]`, and run from the project root                      |
| The report is empty, or has the wrong files                     | `source` is wrong, or `pythonpath` is missing                                 | Check both settings in `pyproject.toml`                                                |
| `FAIL Required test coverage of 80% not reached`                | The gate is working                                                           | That's expected for now. Add tests; don't lower the number                             |
| Coverage is very low even for files you tested                  | The module was imported before measuring began                                | Run through `pytest --cov`, not by hand                                                |
| `ValueError: Unknown config 'nonsense'` fails your test         | The test isn't expecting it                                                   | Wrap the call in `with pytest.raises(ValueError):`                                     |
| `RuntimeError: SECRET_KEY is not set` in a test                 | A test is using the development config                                        | Use `create_app("testing")`, which has its own key                                     |
| The 404 test returns 500                                        | The error page's template failed                                              | Run the app, visit `/no-such-page`, and read the error                                 |
| `htmlcov` won't open                                            | Wrong path, or the report wasn't made                                         | Add `--cov-report=html`, and check the folder exists                                   |
| `.coverage` or `htmlcov/` appears in `git status`               | They aren't in `.gitignore`                                                   | Add both lines, then `git rm -r --cached htmlcov .coverage` if they were already added |
| `make: *** missing separator`                                   | The `Makefile` line uses spaces                                               | Use a real Tab                                                                         |
| A file you omitted still shows in the report                    | The path in `omit` doesn't match                                              | Match the path as shown in the report, or use a pattern like `"*/seed.py"`             |
| `pre-commit: command not found`                                 | You ran it outside `uv`                                                       | `uv run pre-commit install`                                                            |
| The hook doesn't run when you commit                            | It isn't installed in this clone                                              | `uv run pre-commit install` (or `make hooks`)                                          |
| `An error has occurred: InvalidConfigError`                     | A typo or bad indentation in `.pre-commit-config.yaml`                        | YAML uses spaces, never Tabs, and the indentation matters. Compare with the lesson     |
| The hook fails with `uv: command not found`                     | Your Git tool can't see `uv`                                                  | Open a new terminal, and check `uv --version` works there                              |
| `[WARNING] Unstaged files detected` and messages about stashing | `pre-commit` sets your unstaged edits aside while it runs, then restores them | Normal. Your changes come back afterwards                                              |
| The hook passes, but the gate still fails in `make coverage`    | The hook runs the plain tests, not coverage                                   | Expected. See "Which command should the hook run?"                                     |
| You committed with `--no-verify` by mistake                     | The hook was skipped                                                          | Run `make test`, fix anything, and commit the fix                                      |
| Coverage varies a little between runs                           | Something in a test is random or order-dependent                              | Note it; it usually means a test depends on another's leftovers                        |

## Check yourself

- What does code coverage measure? What does it *not* measure?
- Why can a test with no `assert` still raise coverage? Why is that a problem?
- What does `fail_under = 80` do? What happens to the command when coverage is below it?
- What does `branch = true` add?
- What do green, red and yellow lines mean in the HTML report?
- Name three strategies for raising coverage honestly.
- Why is lowering `fail_under` to pass the build the wrong fix?
- Why do we keep `make test` and `make coverage` separate?
- Which files are fair to omit from coverage, and which never are? Why does omitting carry a risk?
- What does a `pre-commit` hook do when a test fails? What does `--no-verify` do?
- Why does the hook run `pytest` and not the coverage gate?
- What are the steps for lowering the threshold responsibly? What makes the change "temporary"?

## What's next

To go from a low percentage to 80, you need to test pages, forms and logins, and for that, every test
needs its own fresh app and its own empty database. In Lesson 9.3 you'll build **fixtures**, which are
reusable setup code that pytest hands to each test, and a proper **test client**.

| [← Previous: Lesson 01](01-pytest-basics.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-the-test-client-and-fixtures.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|
