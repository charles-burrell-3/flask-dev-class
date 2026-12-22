# Module 09: Testing with pytest

## Welcome to Module 9

Over the last eight modules, you've checked TaskTrail by hand: you clicked through the pages,
typed the wrong password on purpose, and pasted a project address that belonged to someone else. That
works, but it has two problems. It's slow, and you'll forget something. The more TaskTrail grows, the
more there is to re-check every time you change a line.

An **automated test** is a small program that does the checking for you. You write it once, and
from then on one command repeats every check in a few seconds. Tests also give you the confidence to
change code, because if you break something, a test tells you straight away, and tells you *where*.

In Module 8 you built `create_app("testing")` for exactly this moment. Now you'll use it.

## What you'll be able to do

By the end of this module you'll be able to:

- Write tests with `pytest`, run them all or one at a time, and read a failure
- Measure **code coverage**, read a coverage report, and enforce a minimum of 80%
- Omit non-behaviour files from coverage, and run your tests automatically before every commit
- Lint your code with `ruff`, auto-fix what it can, and run it in the commit hook too
- Use **fixtures** to give each test a fresh app, a clean in-memory database and a test client
- Test pages, registration, login and logout without starting a server
- Test a whole create, read, update and delete flow
- Write an **ownership test**, which proves one user can't touch another user's data
- Explain what makes a test worth having

## The lessons

| Lesson | Topic                                                                  | You'll install                                        |
|--------|------------------------------------------------------------------------|-------------------------------------------------------|
| 01     | [pytest basics](01-pytest-basics.md)                                   | `pytest` (a development-only dependency)              |
| 02     | [Code coverage and a pre-commit hook](02-code-coverage.md)             | `pytest-cov` and `pre-commit` (both development-only) |
| 03     | [The test client and fixtures](03-the-test-client-and-fixtures.md)     | Nothing                                               |
| 04     | [Testing registration and login](04-testing-registration-and-login.md) | Nothing                                               |
| 05     | [Testing CRUD and ownership](05-testing-crud-and-ownership.md)         | Nothing                                               |
| 06     | [Linting with ruff](06-linting-with-ruff.md)                           | `ruff` (also development-only)                        |
| 07     | [Review and checkpoint](07-review.md)                                  | Nothing                                               |

Work through them in order. This module ends with the tag `checkpoint-09`, which covers
Modules 8 and 9 together: your structure (blueprints, factory, config) plus a passing test suite that meets the coverage gate.

## Branch

Start the module on a new branch, from an up-to-date `main`:

```
git switch main
git pull
git switch -c module-09
```

You'll merge it with a pull request in Lesson 9.7, as always.

## What makes a good test

A test that passes proves little. A test that *would fail if the code were wrong* proves a lot.
Keep these in mind through the module:

1. **One test, one idea.** If it fails, its name should tell you what broke.
2. **Check something that matters.** `assert response.status_code == 200` alone isn't enough, since an
   error page can be a 200. Check what's *on* the page too.
3. **Tests are independent.** Each one starts from a clean state, and none depends on another having
   run first. Fixtures (Lesson 9.3) make this easy.
4. **Tests never touch your real data.** They run on their own throwaway database.
5. **Meaning beats count.** Ten tests that assert nothing are worth less than three that would catch a real bug.
6. **Measure what you test.** Code coverage (Lesson 9.2) shows which lines your tests never ran. It's a
   useful floor, though not proof that the tests are good.

## What you'll have at the end

- A `tests/` folder next to `src`, with a shared `conftest.py`
- Fixtures for an app, a client, and a logged-in client
- Tests for pages, registration, login, logout, one full CRUD flow, and an ownership check
- A coverage report, with a gate that fails the build below 80%
- A pre-commit hook that lints and fixes your code, and runs the tests, before every commit
- `make test`, `make coverage`, `make lint`, `make lint-fix` and `make hooks` commands
- A merged pull request, and the tag `checkpoint-09`
