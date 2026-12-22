| [← Previous: Lesson 06](06-linting-with-ruff.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 09: Testing with pytest
## Lesson 07: Review and checkpoint

## What you'll learn

This is the last lesson of Module 9, and it's also where Module 8 gets its checkpoint. Modules 8 and 9
belong together: Module 8 gave TaskTrail a shape that's easy to test, and Module 9 tested it. In this lesson
you'll:

- Close any remaining gap to the **80% coverage** gate, by writing tests (not by lowering the number)
- Run the complete set of checks: tests, coverage, linting and the verify script
- Review your own tests, asking whether each one could really fail
- Prove a **fresh copy** of the project builds, including its `.env`
- Review, merge and tag your work as **`checkpoint-09`**

There's nothing new to install. Make sure you're on your `module-09` branch, with Lesson 9.6 committed.

## Step 1: run the checks

First, update your `Makefile`. Find your `check` target, and change the stage number to 9:

```makefile
check:
	uv run python verify_env.py --stage 9
```

(Keep whatever form your target already has. Only the number changes.) Then run it:

```
make check
```

Everything should pass at stage 9, which includes `pytest`, `pytest-cov`, `pre-commit` and `ruff`. If a line
fails, follow the hint beside it.

## Step 2: where do you stand?

```
make test
make lint
make coverage
```

You're hoping for three greens. `make test` and `make lint` should be there already. `make coverage` is the
one that may still be red, and that's the gate from Lesson 9.2 doing its job. Read the bottom of the report:

```
FAIL Required test coverage of 80% not reached. Total coverage: 7x.xx%
```

or, if you're already there, it'll say the required coverage was reached. If it's green, you may skip to
Step 4, though it's worth reading the next step anyway, since it's the skill you'll use on every project.

## Step 3: close the gap, honestly

The rule: **don't lower `fail_under`.** The report tells you exactly which lines have no test, so write
tests for them. Open the HTML report:

```
uv run pytest --cov --cov-report=html
```

Then open `htmlcov/index.html` (see Lesson 9.2 for the command for your system). Sort by the number of
missing lines, and start with the biggest. Use the strategies from Lesson 9.2. Here are the gaps that
students most often find at this stage, with a test for each. Write only the ones your report actually asks for.

**A small function that no page reaches directly.** For example, the lookup that login uses:

```python
from tasktrail.store import find_user_by_email


def test_finding_a_user_by_email(user):
    assert find_user_by_email("ada@example.com").username == "ada"


def test_finding_an_unknown_email_gives_none(app):
    assert find_user_by_email("nobody@example.com") is None
```

Put these in `tests/test_store.py`. The `store.py` functions are the layer between your routes and the database, and
testing them directly is quick, and points straight at a bug. Look through the red lines in `store.py` and write
a test for each function that has none. Work out the arguments from the function itself.

**The `seed` command.** It's not part of the web app, but it lives in `create_app`, and a command that breaks
is a nuisance. Flask gives tests a way to run commands:

```python
from tasktrail.store import find_user_by_email


def test_the_seed_command_loads_sample_data(app):
    runner = app.test_cli_runner()

    result = runner.invoke(args=["seed"])

    assert result.exit_code == 0
    assert "Sample data reloaded" in result.output
    assert find_user_by_email("ada@example.com") is not None
```

(If your seed command prints something different, or uses other accounts, match your own.)

**The 500 error page.** A test needs a route that fails on purpose. It can add one to its own throwaway app:

```python
def test_a_crash_shows_the_500_page(app):
    app.config["PROPAGATE_EXCEPTIONS"] = False  # let the error handler run

    @app.route("/boom")
    def boom():
        raise RuntimeError("deliberate crash")

    response = app.test_client().get("/boom")

    assert response.status_code == 500
```

In testing mode Flask normally re-raises errors so you can see them, so the first line switches that off, and the
error handler gets to run. The extra route exists only inside this test's app, and disappears with it.

**Branches that never went the other way.** The yellow lines are `if` statements that were only ever true, or only
ever false. For each, ask what input would flip it. Typical ones: an update that changes *only* the due
date, a task with no due date, a project with no description, a name at the maximum length.

Run `make coverage` after each test, and watch the number rise. Stop when it passes. You don't need
100%, and you shouldn't write a test with no assertion to get there.

## Step 4: review your own tests

Coverage says your lines *ran*. It doesn't say your tests are any good. Spend ten minutes reviewing them
the way you'd review a colleague's. Take **three tests at random**, and for each one ask:

1. **Does it assert something that matters?** A test that only checks `status_code == 200` on a page whose
   content could be anything is weak. Add a check for what's on the page, or what changed in the database.
2. **Would it fail if the code were wrong?** Delete or change the line it covers, and see. (You did this in
   Lessons 9.4 and 9.5. Do it again for one test you wrote since.)
3. **Does its name say what it checks?** `test_a_failed_login_gives_the_same_message` is a good name.
   `test_login_2` isn't.
4. **Is it independent?** Does it pass when run alone? Try:

   ```
   uv run pytest tests/test_auth.py::test_logging_out_ends_the_session
   ```

Then look at the whole suite for gaps in *meaning*. TaskTrail's two promises are "it works" and "it's private".
Check that you have tests for both on every route that takes a project or a task. The ownership table
(`PRIVATE_ROUTES`) in `test_ownership.py` should list every such route. Compare it with the real list:

```
uv run flask --app tasktrail routes --sort rule
```

Any route in that output that handles a project or a task, and isn't in your table, is a gap. Add it.

## Step 5: update the README and `.gitignore`

Open `README.md`. Under your `make` targets, make sure these are listed:

| Command         | What it does                                                   |
|-----------------|----------------------------------------------------------------|
| `make test`     | Run the tests                                                  |
| `make coverage` | Run the tests, and fail if coverage is below 80%               |
| `make lint`     | Check the code with `ruff`                                     |
| `make lint-fix` | Fix what `ruff` can, automatically. Read `git diff` afterwards |
| `make hooks`    | Turn on the pre-commit checks (once per clone)                 |

Then check that the installation steps, in order, are what a stranger would need. After Module 8 and 9 they
should be:

1. Clone the repository
2. `uv sync`
3. Copy `.env.example` to `.env`, and put a random `SECRET_KEY` in it (with the command from Lesson 8.3)
4. `make upgrade` and `make seed`
5. `make hooks`
6. `make run`

Finally, open `.gitignore`, and make sure these are all in it:

```
.env
.coverage
htmlcov/
.pytest_cache/
.ruff_cache/
```

## Step 6: the fresh-copy test

As in earlier modules, prove that your project builds from nothing, and this time that includes the part that
Module 8 added: the `.env` file. Push your branch:

```
git push -u origin module-09
```

Make a brand-new copy beside your own:

```
git clone --branch module-09 $(git remote get-url origin) ../tasktrail-fresh
cd ../tasktrail-fresh
```

(If `$(...)` doesn't work in your shell, copy the repository's address from GitHub.) Now follow **only the
README**:

```
uv sync
```

Create the `.env`, as the README says:

**macOS (Terminal):**

```bash
cp .env.example .env
uv run python -c "import secrets; print(secrets.token_hex(32))"
```

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
uv run python -c "import secrets; print(secrets.token_hex(32))"
```

Open `.env`, and paste the printed value after `SECRET_KEY=`. Then:

```
make upgrade
make seed
make test
make coverage
make lint
make hooks
make run
```

(Stop your other copy of the app first, since both want port 8000.) Log in as `ada@example.com` with
`ada-password-1`, and check you see her projects. Every command should pass. If one fails, that's a bug in
your project's setup, such as a file that isn't committed, a dependency that isn't recorded, or a README step
that's missing. Fix it in your **original** project, commit, push, and `git pull` inside the copy. When it all
works, stop the app and delete the copy:

**macOS (Terminal):**

```bash
cd ..
rm -rf tasktrail-fresh
cd tasktrail
```

**Windows (PowerShell):**

```powershell
cd ..
Remove-Item -Recurse -Force tasktrail-fresh
cd tasktrail
```

(Use your own project folder's name in the last line.)

## Commit, push and open the pull request

```
git status
git add .
git commit -m "Add store, seed and error-page tests; update README for Module 9"
git push
gh pr create --fill
gh pr view --web
```

(If `git status` already shows nothing to commit, skip the `add` and `commit` lines. Your hooks will run on the
commit, and that's the point.)

## Review your own pull request

Open the **Files changed** tab, and read it as though a colleague had sent it. For an overview first:

```
git diff --stat main...HEAD
```

Then check:

- **`tests/`:** Is there a test for each page, form and route? Does every test assert something that matters?
  Are there any tests that are skipped or commented out?
- **`conftest.py`:** Does the `app` fixture still check that the database is `sqlite:///:memory:`, and does it
  dispose of the engine?
- **`pyproject.toml`:** Is `fail_under` still **80**? Is the `omit` list short, and limited to data and set-up
  files? Is there any new `per-file-ignores`, and does each have a reason?
- **`# noqa` and `# pragma: no cover`:** Search the diff for them. Does each name a rule or give a reason?
- **`.pre-commit-config.yaml`:** Does it run `ruff` first, and then `pytest`?
- **`Makefile`:** Do `test`, `coverage`, `lint`, `lint-fix` and `hooks` exist? Does `check` say `--stage 9`?
- **`uv.lock` and `pyproject.toml`:** Are `pytest`, `pytest-cov`, `pre-commit` and `ruff` all **dev** dependencies?
- **No data or secrets in the diff:** No `.env`, no `.db` file, no `.coverage` or `htmlcov/`, and no real keys.
- **`README.md`:** Does it list the new commands, and the `.env` step?
- **Commit messages:** Would they make sense to a stranger in six months? Look for any commit named
  `TEMPORARY:`, and check the threshold was restored.

If you find problems, fix them on your branch, commit and push. The pull request updates by itself.

## Update `CHANGELOG.md`

Before merging, review all commits since `checkpoint-07` (covering both Module 8 and Module 9) with
`git log checkpoint-07..HEAD --oneline` and add a `## [checkpoint-09]` section at the top of `CHANGELOG.md`
summarizing the relevant changes (blueprints, `create_app()` factory, environment-based config and secrets,
`pytest` suite with fixtures, 80% coverage gate, `ruff` linting, and pre-commit hooks). Commit and push
`CHANGELOG.md` to `module-09`:

```
git add CHANGELOG.md
git commit -m "Update CHANGELOG.md for checkpoint-09"
git push
```

When you're satisfied, click **Merge pull request**, and confirm.

## Tag it

Bring the merged work back to your computer, and create and push an annotated tag:

```
git switch main
git pull
git tag -a checkpoint-09 -m "Modules 8-9: Blueprints, app factory, config/secrets, pytest suite, coverage gate, and ruff"
git push origin checkpoint-09
git branch -d module-09
```

(If Git says the branch "is not fully merged" after a squash merge, confirm on GitHub that the pull request was
merged, then use `git branch -D module-09`.) Run `make test` once more on `main`, to be sure it's all in place.

## Compare with the reference

Open the reference repository's `checkpoint-09` branch (the link is on the course page), and compare it with
yours. You don't need to match it. Look at:

- How are its fixtures organised? Does it have a `conftest.py` like yours?
- Which routes and rules does it test that you don't, and the other way round?
- What does it leave out of coverage, and why?
- Which `ruff` rules does it enable?
- How does its pre-commit config differ?

Treat differences as things to learn from. If you get stuck in a later module, you can start from the
reference checkpoint.

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your
Module 9 work:

1. Run `make test`, `make coverage`, and `make lint` live in your terminal,
   showing all tests passing, coverage at or above the **80%** gate, and `ruff`
   reporting zero issues.
2. Open `tests/conftest.py` and an ownership test, and explain how the fixtures
   isolate each test with a fresh in-memory SQLite database.
3. Temporarily break a route or ownership check (or introduce a small lint
   error), run `make test` or `make lint` to show it catching the bug, then
   restore the file with `git restore` and show everything passing again.
4. Explain what your pre-commit hook runs and why it runs in that order.

## Written review

Create the `docs/` folder if you don't already have one, then copy the template
below into `docs/module-9-review.txt` and write your own answers under each
question:

```text
# Module 9 Review

Lesson 01: pytest basics
- What does a pytest test look like? What three naming conventions does it rely on?
  Answer:

- What's the difference between a passing test and a failing one?
  Answer:

- When a test fails, what do the `>` and `E` lines tell you?
  Answer:

- How do you run just one test? How do you run tests matching a word?
  Answer:

- What does `parametrize` do, and when would you use it?
  Answer:

- Why is `safe_next_url` an easy function to test?
  Answer:

- Why must you see a test fail at least once?
  Answer:

- Why is `pytest` a *dev* dependency?
  Answer:


Lesson 02: Code coverage
- What does code coverage measure? What does it *not* measure?
  Answer:

- Why can a test with no `assert` still raise coverage? Why is that a problem?
  Answer:

- What does `fail_under = 80` do? What happens to the command when coverage is below it?
  Answer:

- What does `branch = true` add?
  Answer:

- What do green, red and yellow lines mean in the HTML report?
  Answer:

- Name three strategies for raising coverage honestly.
  Answer:

- Why is lowering `fail_under` to pass the build the wrong fix?
  Answer:

- Why do we keep `make test` and `make coverage` separate?
  Answer:

- Which files are fair to omit from coverage, and which never are? Why does omitting carry a risk?
  Answer:

- What does a `pre-commit` hook do when a test fails? What does `--no-verify` do?
  Answer:

- Why does the hook run `pytest` and not the coverage gate?
  Answer:

- What are the steps for lowering the threshold responsibly? What makes the change "temporary"?
  Answer:


Lesson 03: The test client and fixtures
- What's a fixture? How does a test ask for one?
  Answer:

- What does `yield` do inside a fixture?
  Answer:

- Why does `conftest.py` have a special name?
  Answer:

- How does `client` get its app? Why does each test get a fresh one?
  Answer:

- Why is the `assert` on the database URI in the `app` fixture there?
  Answer:

- What are the three most useful parts of a response?
  Answer:

- Why check the page's text, as well as its status code?
  Answer:

- How did you prove that tests don't affect each other, or your real data?
  Answer:

- What does the parametrized private-pages test protect against?
  Answer:


Lesson 04: Testing registration and login
- How does `client.post` send form data? What does `follow_redirects` change?
  Answer:

- Why does the `logged_in_client` fixture stay logged in? What's in the client that remembers?
  Answer:

- Why search `page_text(response)` and not the raw HTML?
  Answer:

- Why test that a wrong password and an unknown email give the same message?
  Answer:

- What does `test_login_never_redirects_to_another_website` protect against?
  Answer:

- Why must logout be a `POST`, and how does a test prove it?
  Answer:

- Why test *failures* (bad input, duplicate email) as carefully as successes?
  Answer:

- How can you tell whether a test would catch a real bug?
  Answer:


Lesson 05: Testing CRUD and ownership
- What are the two promises that TaskTrail's tests protect?
  Answer:

- Why is one long scenario test acceptable for CRUD?
  Answer:

- Why do we check the *database*, as well as the page?
  Answer:

- What does `db.session.expire_all()` do? When do you need it?
  Answer:

- Why is there a second client, and why does it keep its own cookies?
  Answer:

- Why does the ownership test expect a `404`, and not a `200` or a `403`?
  Answer:

- Why check that ada's project is unchanged, and not only that grace got a `404`?
  Answer:

- Why does the list page need its own ownership test?
  Answer:

- How did you prove the tests catch a real bug?
  Answer:


Lesson 06: Linting with ruff
- What is a linter, and what does it check that tests can't?
  Answer:

- What do `F401`, `I001` and `F821` mean? Which of those can `--fix` repair?
  Answer:

- What does `[*]` beside a rule mean in the report?
  Answer:

- What's the difference between a safe and an unsafe fix? Why did `--unsafe-fixes` leave `len(items)` in the code?
  Answer:

- Why preview with `--diff`, and read `git diff` after `--fix`?
  Answer:

- Why does the `ruff` hook come before the `pytest` hook?
  Answer:

- Why does a commit fail when the hook *fixed* something?
  Answer:

- When is `# noqa` acceptable? What must it always include?
  Answer:

- Why is deleting a rule from `select` a worse fix than fixing the code?
  Answer:
```

When you've answered every question, commit and push `docs/module-9-review.txt`
to GitHub (include it in your module pull request, or open a short pull request
if you've already merged):

```
git add docs/module-9-review.txt
git commit -m "Add Module 9 written review answers"
git push
```

Once it is on `main`, open `docs/module-9-review.txt` on GitHub (for
example, `https://github.com/<your-username>/tasktrail/blob/main/docs/module-9-review.txt`)
and send that link to your instructor.

## Check yourself and finish

You've finished Module 9 (and checkpointed Module 8) when you can tick off every line:

- [ ] `make check` passes at stage 9
- [ ] `make test` passes, and `make coverage` reaches the **80%** gate, with the gate still set to 80
- [ ] `make lint` says `All checks passed!`
- [ ] The pre-commit hook runs `ruff` and then the tests, and has stopped a bad commit at least once
- [ ] You have tests for pages, registration, login, logout, a full CRUD flow, and ownership
- [ ] A fresh copy builds from the README, including the `.env`
- [ ] The README lists the new commands and the `.env` step
- [ ] `CHANGELOG.md` includes a `checkpoint-09` summary, committed and pushed
- [ ] You reviewed and merged your pull request, and the annotated tag `checkpoint-09` is on GitHub
- [ ] You completed the [Checkpoint 2 Quiz (Modules 5–9)](../../quizzes/checkpoint-2-quiz.md) and submitted your answers to your instructor

## If something goes wrong

| What you see                                                     | What it probably means                                | What to do                                                                           |
|------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------|
| `make check` fails on `pre-commit` or `ruff`                     | They aren't installed                                 | `uv add --dev pre-commit ruff`, then run `uv sync`                                   |
| `make check` still runs an earlier stage                         | The `Makefile` wasn't updated                         | Change it to `--stage 9`, and check the line starts with a Tab                       |
| `make coverage` is still below 80%                               | There are untested lines                              | Open the HTML report, and test the biggest red areas. Don't lower `fail_under`       |
| Coverage is lower in the fresh copy                              | Something isn't committed, so tests are missing there | `git status` in the original. Commit and push the missing files                      |
| The fresh copy says `SECRET_KEY is not set`                      | You haven't created `.env` there                      | Copy `.env.example` to `.env`, and fill in the key                                   |
| The fresh copy's tests pass but `make run` fails                 | `.env` is missing or malformed                        | Check the file is in the project root, with `SECRET_KEY=...` and no spaces or quotes |
| The seed-command test fails                                      | Your seed prints or does something different          | Match the assertions to your own `seed.py`                                           |
| The 500-page test raises `RuntimeError` instead of returning 500 | The error is propagating                              | Check `app.config["PROPAGATE_EXCEPTIONS"] = False` is set before the request         |
| The 500-page test says it's too late to add a route              | The app already handled a request                     | Add the route *before* the first `client` call, in a fresh `app`                     |
| The hook refuses to commit                                       | A lint problem or a failing test                      | Read the output. If it says files were modified, `git add .` and commit again        |
| `git push origin checkpoint-09` is rejected                      | That tag exists remotely                              | `git tag` lists them. Don't re-use a name                                            |
| `git pull` says there's nothing to pull after merging            | You're still on your branch                           | `git switch main` first                                                              |
| The PR shows `htmlcov/` or `.coverage` files                     | They were committed                                   | `git rm -r --cached htmlcov .coverage`, and add them to `.gitignore`                 |
| `gh: command not found`                                          | The GitHub CLI isn't installed                        | Open the PR on the GitHub website instead (the **Compare & pull request** button)    |

## What's next

TaskTrail is tested, linted and tidy, and it runs on your own computer. But "it works on my machine" is
a famous place to stop. In **Module 10** you'll put the app in a **Docker container**, so it runs the same way
everywhere, and then run it next to a real **PostgreSQL** database with Docker Compose. You'll add the
`psycopg` driver, tune your settings so the same code can talk to either database, and finish with
`checkpoint-10`. The `.env` file and the `create_app()` factory you built in Module 8 are exactly what makes
that possible.

| [← Previous: Lesson 06](06-linting-with-ruff.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
