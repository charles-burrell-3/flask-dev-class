| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-code-coverage.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------:|

# Module 09: Testing with pytest
## Lesson 01: pytest basics

## What you'll learn

Before testing a whole web app, let's learn the tool on something small. A test, in pytest, is just
a Python function that checks something and says so loudly if it's wrong. By the end of this lesson
you'll be able to:

- Install `pytest`, and set it up for your project
- Write a test, and run all your tests, or just one
- Read a failure message
- Test one function with many inputs at once
- Run your tests with `make test`

Make sure you're on the `module-09` branch (see the overview), with a clean working tree.

## What you'll install

`pytest` is only needed while you're *developing*, never when the app runs for real. `uv` has a way
to say so, called a **dev dependency**:

```
uv add --dev pytest
```

Commit `pyproject.toml` and `uv.lock` with this lesson's work.

## The rules of the game

pytest finds your tests by name, so you only have to follow three conventions:

- Test files are named `test_something.py`
- Test functions are named `test_something`
- A test uses a plain Python **`assert`** to say what should be true

That's it. There's no class to inherit and nothing to register. If an `assert` is true, nothing
happens, and the test passes. If it's false, the test **fails**, and pytest shows you what it expected,
and what it got.

## Step 1: tell pytest where things are

Open `pyproject.toml` and add this section at the bottom:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
```

- `testpaths` tells pytest to look in the `tests` folder.
- `pythonpath` adds `src` to Python's search path, so a test can say `from tasktrail.security import ...`
  and find your package, wherever it's installed.

Then create the folder for your tests, next to `src`:

**macOS (Terminal):**

```bash
mkdir tests
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force tests
```

## Step 2: your first test

Create `tests/test_first.py`:

```python
def test_addition():
    assert 1 + 1 == 2
```

Now run pytest:

```
uv run pytest
```

You should see something like this:

```
tests/test_first.py .                                                   [100%]

============================== 1 passed in 0.01s ===============================
```

Each dot is one passing test. You've written, found and run a test. Now let's test something real.

## Step 3: test real code

You already have a function that's perfect to test: `safe_next_url` in `src/tasktrail/security.py`,
the one that stops a login page from redirecting someone to an evil website (Lesson 7.3). It's a
**pure function**: text goes in and text comes out, with no database and no web server. That makes it the
easiest kind of thing to test.

Create `tests/test_security.py`:

```python
from tasktrail.security import safe_next_url


def test_a_normal_path_is_allowed():
    assert safe_next_url("/projects") == "/projects"


def test_a_query_string_is_kept():
    assert safe_next_url("/projects?page=2") == "/projects?page=2"


def test_a_missing_target_gives_none():
    assert safe_next_url(None) is None


def test_another_website_is_refused():
    assert safe_next_url("https://evil.example/steal") is None


def test_a_protocol_relative_address_is_refused():
    assert safe_next_url("//evil.example") is None
```

Look at the names. Each reads like a sentence about what should happen, so when one fails, you know
what broke before you've read a single line of it. Run them:

```
uv run pytest
```

You should see `6 passed`: the five new tests, plus `test_addition`.

(Importing `tasktrail.security` loads the whole `tasktrail` package, including Flask. That's fine,
since it's installed. It doesn't create an app, so no `SECRET_KEY` is needed yet.)

## Step 4: make a test fail on purpose

You should know what failure looks like *before* it happens for real. Add this to the bottom of
`tests/test_security.py`:

```python
def test_this_one_fails():
    assert safe_next_url("/projects") == "/project"
```

Run `uv run pytest`. You'll see something like:

```
================================== FAILURES ===================================
____________________________ test_this_one_fails ______________________________

    def test_this_one_fails():
>       assert safe_next_url("/projects") == "/project"
E       AssertionError: assert '/projects' == '/project'
E         
E         - /project
E         + /projects
E         ?         +

tests/test_security.py:20: AssertionError
=========================== short test summary info ============================
FAILED tests/test_security.py::test_this_one_fails - AssertionError: ...
1 failed, 6 passed in 0.02s
```

Read it from the top:

- The **`>`** arrow marks the line that failed.
- The **`E`** lines say what went wrong: pytest evaluated `safe_next_url("/projects")` and got
  `'/projects'`, but you said it should equal `'/project'`. The `?` line even points at the missing `s`.
- The last line counts: **1 failed, 6 passed**. One failure doesn't stop the others.
- The line starting `FAILED` has the test's full name, and you'll use that in a moment.

Now delete that test again.

## Step 5: run just one test

When you're fixing something, you don't want to rerun everything. Ask for one test by its full name:

```
uv run pytest tests/test_security.py::test_a_normal_path_is_allowed
```

(That's the file, then `::`, then the function.) Or run every test whose name contains a word:

```
uv run pytest -k "refused"
```

That runs both "refused" tests and skips the rest. And `-v` (verbose) lists every test by name, instead of
a dot for each one:

```
uv run pytest -v
```

## Step 6: many inputs, one test

`safe_next_url` has a lot of bad inputs to refuse, and writing a function for each would be tedious.
pytest has a feature for exactly this, called **parametrize**. Add this to `tests/test_security.py`,
with `import pytest` at the top of the file:

```python
import pytest
```

```python
@pytest.mark.parametrize(
    "bad_target",
    [
        "",
        "projects",
        "/\\evil.example",
        "javascript:alert(1)",
        "/line\nbreak",
    ],
)
def test_unsafe_targets_are_refused(bad_target):
    assert safe_next_url(bad_target) is None
```

pytest runs the test **once per value** in the list, and counts each as a separate test. Run
`uv run pytest -v` and you'll see five lines, one for each value. If one input is wrong, the
failure names *which* one.

The five inputs are:

| Input                   | Why it's refused                              |
|-------------------------|-----------------------------------------------|
| `""`                    | Empty, so there's nowhere to go               |
| `"projects"`            | Doesn't start with `/`                        |
| `"/\\evil.example"`     | A backslash, which some browsers treat as `/` |
| `"javascript:alert(1)"` | Has a scheme, so it's not a path on our site  |
| `"/line\nbreak"`        | A control character in a web address          |

This is a real security feature, and now it's *guarded*: if someone "simplifies" `safe_next_url` next
year and breaks one of these cases, a test will say so.

## Step 7: add a `make test` target

Open your `Makefile`, and add a `test` target, with the others. The line under it must start with a real
**Tab** character, not spaces, like your other targets:

```makefile
test:
	uv run pytest
```

If your `Makefile` begins with a `.PHONY:` line, add `test` to it, too. Then:

```
make test
```

Same result, and shorter to type. Commit it all:

```
git add .
git commit -m "Add pytest and tests for safe_next_url"
```

## Try it

1. Do the lesson end to end, and commit.
2. Run the tests with `-v`, and count the lines. How many tests is that in total?
3. Add three more good inputs to the "allowed" side. Try a path with a fragment, like
   `/projects#top`. Decide what you expect *before* you run it.
4. Break `safe_next_url` on purpose: delete the `startswith("//")` check. Which tests fail? Put it back.
5. Run just one parametrized case. Use `-v` to find its name, which has the value in square brackets,
   and put the name in quotes on the command line.
6. Which of your tests would catch someone breaking `safe_next_url`? Which are just decoration?

## If something goes wrong

| What you see                                                        | What it probably means                        | What to do                                                                            |
|---------------------------------------------------------------------|-----------------------------------------------|---------------------------------------------------------------------------------------|
| `no tests ran` or `collected 0 items`                               | pytest didn't find your tests                 | Names must be `test_*.py` and `def test_*`; the file must be in `tests/`              |
| `ModuleNotFoundError: No module named 'tasktrail'`                  | pytest can't find `src`                       | Check `pythonpath = ["src"]` is under `[tool.pytest.ini_options]` in `pyproject.toml` |
| `ModuleNotFoundError: No module named 'pytest'`                     | It isn't installed                            | `uv add --dev pytest`, and run it with `uv run pytest`                                |
| `uv: command not found` or `pytest: command not found`              | You ran `pytest` outside `uv`                 | Use `uv run pytest`                                                                   |
| `ImportError` from inside `tasktrail` (Flask, SQLAlchemy and so on) | A dependency is missing from your environment | `uv sync`                                                                             |
| `make: *** missing separator`                                       | The `Makefile` line uses spaces               | Replace the spaces with a real Tab                                                    |
| `make: *** No rule to make target 'test'`                           | The target isn't in the `Makefile`            | Add it (Step 7), with no leading spaces on the `test:` line                           |
| `make: 'test' is up to date`                                        | A *folder* called `test` exists               | Add `test` to `.PHONY:`, or ask yourself why the folder is there                      |
| `SyntaxError` when collecting                                       | A typo in the test file                       | Read the line number it gives                                                         |
| A test passes, but you expected it to fail                          | The `assert` isn't checking what you think    | Change the expected value, and see it fail. If it can't fail, it isn't a test         |
| `ValueError: ... parametrize ...`                                   | The argument name doesn't match the function  | The name in quotes must match the function's argument exactly                         |
| `pytest` collects files from other folders                          | `testpaths` is missing                        | Add it to `pyproject.toml`                                                            |

## Check yourself

- What does a pytest test look like? What three naming conventions does it rely on?
- What's the difference between a passing test and a failing one?
- When a test fails, what do the `>` and `E` lines tell you?
- How do you run just one test? How do you run tests matching a word?
- What does `parametrize` do, and when would you use it?
- Why is `safe_next_url` an easy function to test?
- Why must you see a test fail at least once?
- Why is `pytest` a *dev* dependency?

## What's next

You now have a handful of tests, but how much of TaskTrail do they actually cover? Right now,
almost none of it. In Lesson 9.2 you'll measure that with **code coverage**: a report that shows
exactly which lines your tests have run, and which they've never touched. You'll set a minimum of 80%
that the build must reach, and learn strategies for getting there.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-code-coverage.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------:|
