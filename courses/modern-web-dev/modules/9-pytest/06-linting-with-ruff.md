| [← Previous: Lesson 05](05-testing-crud-and-ownership.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 09: Testing with pytest
## Lesson 06: Linting with ruff

## What you'll learn

Your tests find code that *behaves* wrongly. But some problems never fail a test:

- An `import` that nothing uses, left behind after a refactor (and you did a lot of refactoring in Module 8)
- A variable you assign and never read
- A misspelt name that only crashes when that line finally runs
- Imports in a different order in every file

A **linter** is a program that reads your code *without running it*, and reports problems like these. Think
of it as a spell-checker for code. **`ruff`** is a modern, very fast linter, and it can also **fix many
problems automatically**.

By the end of this lesson you'll be able to:

- Install `ruff`, and configure which checks it runs
- Read a lint report: the rule code, the location, and the explanation
- Fix problems **automatically** with `--fix`, and know what "unsafe" fixes are
- Fix the ones that need a human
- Add `ruff` to your pre-commit hook, in front of the tests
- Decide, honestly, when it's acceptable to silence a warning

Stay on `module-09`, with Lesson 9.5 committed.

## What you'll install

```
uv add --dev ruff
```

Like `pytest`, it's a development-only tool. Commit `pyproject.toml` and `uv.lock` with this lesson.

## Step 1: choose the checks

A linter is made of hundreds of **rules**, each with a short code like `F401`. Switching them all on
would drown you, so choose a sensible set. Add this to the bottom of `pyproject.toml`:

```toml
[tool.ruff]
line-length = 88
src = ["src", "tests"]
extend-exclude = ["migrations"]

[tool.ruff.lint]
select = ["E", "F", "W", "I", "B"]
```

What it says:

- **`line-length = 88`** is the longest line allowed before rule `E501` complains.
- **`src`** tells `ruff` where your own code lives, so it can tell your imports (`tasktrail`) from other
  people's (`flask`), which matters for sorting them.
- **`extend-exclude = ["migrations"]`** skips your `migrations/` folder. Alembic *generates* those files, and
  they're full of things a linter dislikes. You don't maintain them by hand, so don't lint them.
- **`select`** is the list of rule families to run, each named by its first letter:

| Letters  | What they check                                                                   |
|----------|-----------------------------------------------------------------------------------|
| `E`, `W` | Basic style: line length, stray whitespace, imports not at the top                |
| `F`      | Real mistakes: unused imports and variables, undefined names                      |
| `I`      | Import order (the same job the `isort` tool does)                                 |
| `B`      | Likely bugs and traps (the "bugbear" rules), such as a list as a default argument |

You can add more families later. This set finds real problems without much noise.

## Step 2: see it work on a small example

Before pointing `ruff` at your project, try it on a file made to have problems. Create `lint_demo.py` in the
project root (next to `pyproject.toml`):

```python
import sys
import os
from tasktrail.models import db, User


def total(items):
    count = len(items)
    result = sum(items)
    return reslt
```

(That's a *temporary* file. You'll delete it at the end of this step.) Run the linter:

```
uv run ruff check .
```

You'll get a report, and each problem looks like this:

```
F401 [*] `sys` imported but unused
 --> lint_demo.py:1:8
  |
1 | import sys
  |        ^^^
2 | import os
3 | from tasktrail.models import db, User
  |
help: Remove unused import: `sys`
```

Read it from the top:

- **`F401`** is the rule's code.
- **`[*]`** means *`ruff` can fix this one for you*.
- The headline says what's wrong, and the **arrow** gives the file, the line and the column.
- The picture underneath points at the exact spot, and `help:` suggests the remedy.

For this file you should see about eight problems, ending with a summary like:

```
Found 8 errors.
[*] 5 fixable with the `--fix` option (2 hidden fixes can be enabled with the `--unsafe-fixes` option).
```

(Your exact numbers might differ a little, depending on the version of `ruff`.) The problems are:

| Code                  | Problem                                                  |
|-----------------------|----------------------------------------------------------|
| `I001`                | The imports are in the wrong order, and not grouped      |
| `F401` (four of them) | `sys`, `os`, `db` and `User` are imported but never used |
| `F841` (two)          | `count` and `result` are assigned but never used         |
| `F821`                | `reslt` is not defined, and is a typo for `result`       |

That last one is the important kind. If `total` were rarely called, it would sit there broken until someone
hit it. The linter found it without running anything.

Ask `ruff` to explain any rule:

```
uv run ruff rule F401
```

### Preview, then fix

`--fix` changes your files, so first **look at what it would do**:

```
uv run ruff check --fix --diff .
```

`--diff` prints the changes without making them, in the same format as `git diff`. In our example, you'd see
the four unused imports removed. Satisfied? Do it:

```
uv run ruff check --fix .
```

The summary tells you what happened:

```
Found 7 errors (4 fixed, 3 remaining).
No fixes available (2 hidden fixes can be enabled with the `--unsafe-fixes` option).
```

Open `lint_demo.py`. The unused imports are gone, and the order is tidy. Three problems remain: the two unused
variables and the typo.

### Safe and unsafe fixes

`ruff` splits its fixes into two kinds. **Safe** fixes can't change what your program does: removing an unused
import, sorting imports. `--fix` applies only those. **Unsafe** fixes *might* change behaviour, so they
need the extra flag. See what that means:

```
uv run ruff check --fix --unsafe-fixes .
```

Look at the file again:

```python
def total(items):
    len(items)
    sum(items)
    return reslt
```

`ruff` removed the unused *variables*, but it kept the calls, `len(items)` and `sum(items)`, because a
call might have side effects, and deleting it could change what happens. That's exactly why it was
"unsafe", and why you should read a diff before accepting one. Here the leftovers are pointless, and it was
you, not the tool, who knew that.

Only the typo is left, and **no tool can fix a typo for you**. Fix it by hand, and finish the little function
properly:

```python
def total(items):
    return sum(items)
```

Run `uv run ruff check .` and you should see `All checks passed!`. Now delete the demo file:

**macOS (Terminal):**

```bash
rm lint_demo.py
```

**Windows (PowerShell):**

```powershell
Remove-Item lint_demo.py
```

## Step 3: lint the real project

Now the real thing. Look first, and don't fix anything yet:

```
uv run ruff check .
```

Your results will be your own, because they depend on how your code ended up. After eight modules,
it's common to see a handful of problems. Typical ones:

| Code           | What it means                                                               | Fix                                                                             |
|----------------|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| `F401`         | An import that's never used (often left over from the refactor in Module 8) | Automatic                                                                       |
| `I001`         | Imports in the wrong order                                                  | Automatic                                                                       |
| `W291`, `W293` | Spaces at the end of a line, or on a blank line                             | Automatic                                                                       |
| `F841`         | A variable that's assigned but never used                                   | Look: delete it, or *use* it. If it was meant to be checked, you've found a gap |
| `F821`         | A name that doesn't exist                                                   | By hand. Usually a typo or a missing import                                     |
| `E402`         | An `import` below other code                                                | By hand. Move it to the top of the file                                         |
| `E501`         | A line that's too long                                                      | By hand: wrap it onto several lines                                             |
| `B` codes      | Something that's usually a bug                                              | By hand. Read `uv run ruff rule <code>` first                                   |

Now let `ruff` do what it can:

```
uv run ruff check --fix .
```

Then run `git diff`, and **read it**. Changes you didn't write deserve a look, always. Usually you'll see removed
imports and re-ordered import blocks. Then run your tests, to prove that the clean-up broke nothing:

```
make test
```

Now see what's left:

```
uv run ruff check .
```

Whatever remains needs you. Work through it with the table above. (A small warning about `F401`: if
removing an "unused" import makes a test fail, that import was doing something at import time, such as
registering a model. Put it back, and tell `ruff` why with a comment, as in Step 6.)

Repeat until:

```
All checks passed!
```

## Step 4: add `make` targets

Add these to your `Makefile`, with a real Tab before each command:

```makefile
lint:
	uv run ruff check .

lint-fix:
	uv run ruff check --fix .
```

Add both to `.PHONY:` if you have one. `make lint` only *reports*, and is safe to run any time. `make lint-fix`
*changes files*, so run it, then read `git diff`.

## Step 5: lint before every commit

In Lesson 9.2 you made a hook that runs the tests before each commit. Add `ruff` to it. Open
`.pre-commit-config.yaml`, and add a hook **above** the pytest one:

```yaml
repos:
  - repo: local
    hooks:
      - id: ruff
        name: Lint and fix with ruff
        entry: uv run ruff check --fix .
        language: system
        pass_filenames: false
        always_run: true
      - id: pytest
        name: Run the unit tests
        entry: uv run pytest -q
        language: system
        pass_filenames: false
        always_run: true
```

Why this order? Hooks run top to bottom, and the linter takes a fraction of a second, whereas the tests take
longer. If your code has an unused import, you'd like to hear that *first*.

Why `--fix` in the hook? So the boring problems (imports, whitespace) are tidied automatically, and you
only hear about the ones that need you. Now try it. Create a scratch problem. At the top of
`src/tasktrail/security.py`, add a line:

```python
import os
```

Then try to commit:

```
git add .
git commit -m "Test the lint hook"
```

You'll see something like:

```
Lint and fix with ruff...................................................Failed
- hook id: ruff
- files were modified by this hook

Found 1 error (1 fixed, 0 remaining).
```

Notice what happened: `ruff` **removed the unused import**, and the commit was **cancelled**. That's how
`pre-commit` works whenever a hook changes files. It stops, so you can review the change. Check it:

```
git status
git diff
```

The `import os` is gone, and the change isn't staged yet. Run `git add .` and commit again, and now the
hooks pass. (Then amend or discard that scratch commit. For example, `git reset --soft HEAD~1`, then
check `security.py` is back to how it was.)

If the problem *can't* be fixed automatically, the hook fails and prints the report, and nothing is
changed. You fix it, and commit again.

## Step 6: when you may silence a warning

Sometimes `ruff` is technically right, and you still want the line as it is. There are two honest ways to
say so, and one dishonest one.

**1. A `# noqa` comment on one line.** It tells `ruff` to skip a specific rule, on that line only:

```python
from .models import User  # noqa: F401  (imported so the model is registered)
```

Always name the rule (`F401`, not a bare `# noqa`), and always say *why*. A bare `# noqa` hides every
problem that line will ever have.

**2. A per-file ignore in `pyproject.toml`.** This is for a whole file where one rule just doesn't suit.
For example, your sample data has long lines of text that are fine as they are:

```toml
[tool.ruff.lint.per-file-ignores]
"src/tasktrail/sample_data.py" = ["E501"]
```

Use that only for a genuine, specific reason, as with `omit` in Lesson 9.2.

**3. The dishonest way** is to remove rules from `select`, or to scatter `# noqa` until the report goes quiet. That
makes the number go away and leaves the problems where they were, the same as writing tests with no assertion
to raise coverage. Ask first: *is the warning right?* Most of the time it is, and the fix is the right
answer.

## Commit

Check that `lint_demo.py` is gone, and that `make lint` and `make test` both pass. Then:

```
git add .
git commit -m "Add ruff linting, fix lint problems and run it in the pre-commit hook"
```

This commit runs both hooks. If they pass, you've just passed the same checks that every future commit
will.

Also update your README: wherever you describe `make` targets, add `make lint` and `make lint-fix`.

## Try it

1. Do the lesson end to end, and commit.
2. Re-create the `lint_demo.py` problems, and watch `--diff`, `--fix`, and `--unsafe-fixes` differ.
3. Run `uv run ruff rule E501`, `uv run ruff rule B006` and `uv run ruff rule I001`. Which of the three would
   most likely catch a real bug?
4. Put a mutable default argument in a function (`def add(item, items=[])`). Which rule catches it? Why is it a
   trap? (Hint: the list is created once, and shared by every call.)
5. Put an `import` in the middle of a test file. Which code appears, and can `--fix` repair it?
6. Add `"UP"` and `"SIM"` to `select`, run `make lint`, and decide which new findings you'd accept. Then take them
   out again, or keep them if you like them.
7. Make the hook fail on a problem `ruff` *can't* fix, such as `return reslt`. How is the message different from
   the one in Step 5?

## If something goes wrong

| What you see                                            | What it probably means                                              | What to do                                                                                      |
|---------------------------------------------------------|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| `ruff: command not found`                               | You ran it outside `uv`                                             | `uv run ruff check .`                                                                           |
| `error: Failed to parse pyproject.toml`                 | A typo in the TOML                                                  | Check the brackets and commas under `[tool.ruff...]`                                            |
| `warning: Unknown rule selector`                        | A mistake in `select`                                               | Use letters like `"E"`, `"F"`, `"I"`                                                            |
| It lints your `migrations/` folder                      | The exclude isn't applied                                           | Check `extend-exclude = ["migrations"]` is under `[tool.ruff]`, not `[tool.ruff.lint]`          |
| A flood of `E501` errors                                | Lines over 88 characters                                            | Wrap them by hand. `E501` can't be fixed automatically. For data files, see the per-file ignore |
| `I001` keeps coming back                                | `src` isn't set, so your package isn't recognised                   | Check `src = ["src", "tests"]`, and run `--fix` again                                           |
| Tests fail after `--fix`                                | An import you removed was needed (for example, to register a model) | Restore it, with `# noqa: F401` and a reason                                                    |
| `--fix` changed more than you expected                  | It tidied things across the whole project                           | Read `git diff`. To undo: `git restore .`                                                       |
| The hook says `files were modified by this hook`        | It fixed something, and stopped so you can review                   | `git diff`, then `git add .` and commit again                                                   |
| The hook passes, but `make lint` fails (or the reverse) | The hook and the command differ                                     | Both should be `uv run ruff check ... .`. Compare                                               |
| `E402 Module level import not at top of file`           | An import sits below code                                           | Move it to the top of the file. `--fix` won't                                                   |
| `F401` in an `__init__.py`                              | An import used only to re-export                                    | Add `# noqa: F401` with a reason, or list it in `__all__`                                       |
| `F841` on a variable that "has to" exist                | You assign it to check or inspect it later                          | Use it, or delete it. Don't keep dead values                                                    |
| `make: *** missing separator`                           | The `Makefile` line uses spaces                                     | Use a real Tab                                                                                  |
| The hook is slow                                        | Both hooks run on every commit                                      | Ruff takes under a second. If tests are slow, run fewer logins per test                         |

## Check yourself

- What is a linter, and what does it check that tests can't?
- What do `F401`, `I001` and `F821` mean? Which of those can `--fix` repair?
- What does `[*]` beside a rule mean in the report?
- What's the difference between a safe and an unsafe fix? Why did `--unsafe-fixes` leave `len(items)` in the code?
- Why preview with `--diff`, and read `git diff` after `--fix`?
- Why does the `ruff` hook come before the `pytest` hook?
- Why does a commit fail when the hook *fixed* something?
- When is `# noqa` acceptable? What must it always include?
- Why is deleting a rule from `select` a worse fix than fixing the code?

## What's next

You now have tests, coverage, a linter, and a commit hook that runs the lot. In Lesson 9.7 you'll wrap up
Module 9: close any remaining gap to the 80% coverage gate, run the complete set of checks, open and merge
the pull request, and tag **`checkpoint-09`**.

| [← Previous: Lesson 05](05-testing-crud-and-ownership.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
