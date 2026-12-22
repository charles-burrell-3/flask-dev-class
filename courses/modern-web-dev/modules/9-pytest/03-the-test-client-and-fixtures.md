| [← Previous: Lesson 02](02-code-coverage.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-testing-registration-and-login.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------:|

# Module 09: Testing with pytest
## Lesson 03: The test client and fixtures

## What you'll learn

So far you've tested a function that needs nothing, and three quick checks that built an app inline.
To test the real thing (pages, forms, logins, data), every test needs two ingredients:

- A **fresh app** with its own **empty database**, so one test can't affect another
- A **client** that can send requests to that app, without starting a server

pytest has a tool for supplying such ingredients: the **fixture**. A fixture is a bit of reusable
set-up code. A test asks for one by naming it as an argument, and pytest builds it, hands it over, and
tidies up afterwards.

By the end of this lesson you'll be able to:

- Write a fixture, and use it in a test
- Put shared fixtures in `conftest.py`
- Build `app` and `client` fixtures that give every test a clean in-memory database
- Send requests with the test client, and check the status, the page's content, and redirects
- Prove that tests are isolated from each other, and from your development data

Make sure you're on `module-09`, with Lesson 9.2 committed. (Remember, your pre-commit hook now runs
the tests whenever you commit.)

## Fixtures in one minute

Here's the idea with no web app in sight. Suppose several tests need the same list of bad redirect
targets. Instead of copying the list into each, make a fixture:

```python
import pytest


@pytest.fixture
def bad_targets():
    return ["", "projects", "//evil.example"]


def test_there_are_three(bad_targets):
    assert len(bad_targets) == 3
```

Three things to see:

- **`@pytest.fixture`** marks a function as a fixture.
- A test **asks for it by name**, as an argument: `def test_there_are_three(bad_targets)`. pytest sees
  the argument, finds the fixture with that name, runs it, and passes in the result.
- **Each test gets a fresh one.** By default a fixture runs again for every test that uses it, so tests
  can change what they're given without affecting anyone else.

A fixture can also do clean-up. Use `yield` instead of `return`: everything *before* the `yield` is set-up, the
value after it is what the test receives, and everything *after* is **tear-down**, which runs when the test
finishes, even if the test failed:

```python
@pytest.fixture
def thing():
    print("set up")
    yield "the thing"
    print("tear down")
```

Keep that shape in mind. It's exactly what the app fixture needs.

## Step 1: `conftest.py`

When several test files need the same fixtures, you don't import them. You put them in a file called
**`conftest.py`** inside `tests/`, and pytest makes everything in it available to every test, automatically.
Create `tests/conftest.py`:

```python
import pytest

from tasktrail import create_app
from tasktrail.models import db


@pytest.fixture
def app():
    """A fresh TaskTrail app with an empty, in-memory database."""
    app = create_app("testing")

    # A safety check: tests must never touch real data.
    assert app.config["SQLALCHEMY_DATABASE_URI"] == "sqlite:///:memory:"

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def client(app):
    """A pretend browser that talks to the app."""
    return app.test_client()
```

Read it slowly, because every test from now on stands on it.

**The `app` fixture:**

1. `create_app("testing")` builds a new app with the testing settings from Lesson 8.3: a fixed secret
   key, CSRF checks off, and an **in-memory SQLite database**. That's a database that lives in RAM,
   starts empty, and vanishes when the app is thrown away.
2. The `assert` is a seat belt. If anyone ever changes the testing config to point at a real
   file, every test refuses to run, instead of wiping your data. This is the "tests never touch your real
   data" rule, enforced.
3. `with app.app_context():` is needed because anything that touches `db` has to run *inside* an app (Lesson 8.2).
   Keeping it open for the whole test means that tests can use `db` and your `store` functions directly.
4. `db.create_all()` builds the tables from your models. (Your real database is built by
   migrations, but tests don't need the history, only the final shape.)
5. `yield app` hands the app to the test. Everything after it is tear-down: close the session, drop
   the tables, and **dispose of the engine**. The engine is the object that holds the open database
   connection. If you skip `dispose()`, each test leaves one connection open until Python's garbage
   collector finds it, and Python then prints `ResourceWarning: unclosed database in <sqlite3.Connection ...>`.
   The tests still pass, but the warning is noise that hides real problems, so we close the connection ourselves.

**The `client` fixture** asks for `app`, so fixtures can use other fixtures. A test that asks for
`client` gets the app built *for free*, and the client is connected to that same app.

(Why `tests/conftest.py` and not somewhere else? pytest looks for that exact name, in the `tests` folder. If
it's misnamed, your fixtures won't be found.)

## Step 2: meet the test client

The **test client** is a pretend browser. It sends a request straight into your app, with no server
and no network, and gives back a **response** object. Create `tests/test_pages.py`:

```python
def test_the_home_page_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "TaskTrail" in response.get_data(as_text=True)
```

Look at the test's argument, `client`. That's all the set-up the test mentions, and pytest builds the
app, the database and the client behind the scenes. Run it:

```
uv run pytest tests/test_pages.py
```

What's on the response object that you'll use most:

| You write                         | You get                                    |
|-----------------------------------|--------------------------------------------|
| `response.status_code`            | The number: `200`, `302`, `404`, and so on |
| `response.get_data(as_text=True)` | The page's HTML, as text, to look inside   |
| `response.headers["Location"]`    | Where a redirect is sending the browser    |

And the client's calls: `client.get("/path")` for `GET`, and `client.post("/path", data={...})` for `POST`
(you'll use that in the next lesson).

### Why check the content, too?

`assert response.status_code == 200` alone is weak, because an error page that renders nicely is still a `200`.
Checking that the text you expect is *on* the page shows it's the right page. (If your home page
doesn't contain "TaskTrail", assert on something that it really does have.)

## Step 3: more page tests

Add these to `tests/test_pages.py`:

```python
import pytest


def test_the_login_page_has_a_form(client):
    response = client.get("/login")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert 'name="email"' in html
    assert 'name="password"' in html


def test_a_missing_page_gives_a_404(client):
    response = client.get("/no-such-page")

    assert response.status_code == 404


@pytest.mark.parametrize(
    "path",
    [
        "/projects",
        "/projects/new",
        "/projects/1",
        "/projects/1/edit",
        "/projects/1/delete",
        "/projects/1/tasks/new",
        "/projects/1/tasks/1/edit",
        "/projects/1/tasks/1/delete",
    ],
)
def test_private_pages_send_visitors_to_the_login_page(client, path):
    response = client.get(path)

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]
```

The last one is the **route audit** from Lesson 7.6 turned into a real test: it runs once for each path in the
list, and checks that a logged-out visitor is redirected to the login page. If someone ever
forgets `@login_required` on a route, this fails with that route's name. (If you've added more routes of your
own, add them to the list.)

Run everything:

```
uv run pytest -v
```

## Step 4: prove the tests are isolated

Isolation is the whole point of the fixture, so check it. Create `tests/test_isolation.py`:

```python
from sqlalchemy import func, select

from tasktrail.models import User, db
from tasktrail.store import add_user


def count_users():
    return db.session.scalar(select(func.count()).select_from(User))


def test_the_database_starts_empty(app):
    assert count_users() == 0


def test_a_user_can_be_added(app):
    add_user("tester@example.com", "tester", "a-long-test-password")

    assert count_users() == 1


def test_the_database_is_empty_again(app):
    assert count_users() == 0
```

The second test adds a user. The third runs afterwards, and still sees an empty database. Each test got
its *own* fresh database. Run it in the order shown, and then try running only the third test by name. It
passes either way, because it doesn't depend on the others having run (or not run).

Now the other kind of isolation, from your **real** data. Run `make seed` so your development database
has `ada` and `grace`, then run `make test` again. The tests still pass, and they never saw `ada`
(and they didn't delete her, either). Check:

```
uv run flask --app tasktrail shell
```

```python
>>> from sqlalchemy import select
>>> from tasktrail.models import User, db
>>> db.session.scalars(select(User.username)).all()
['ada', 'grace']
```

Your development data is untouched, since the tests ran in memory, in a separate world.

## Step 5: tidy up the earlier test

In Lesson 9.2 you wrote `tests/test_app_basics.py`, with a test that built its own app and client. You have
a fixture for that now, so shorten it. Replace the contents of `tests/test_app_basics.py` with:

```python
import pytest

from tasktrail import create_app


def test_testing_config_uses_a_throwaway_database(app):
    assert app.config["TESTING"] is True
    assert app.config["SQLALCHEMY_DATABASE_URI"] == "sqlite:///:memory:"


def test_an_unknown_config_name_is_refused():
    with pytest.raises(ValueError):
        create_app("nonsense")
```

The 404 test moved to `test_pages.py`, where it belongs. The last test doesn't need the `app` fixture, since it
tests `create_app` itself, so it asks for nothing.

## Step 6: see the coverage

```
make test
make coverage
```

`make test` should be green. `make coverage` will still fail the 80% gate, but look how the report has
changed. Pages, the login route, the error handler and the `store` function are all (at least partly) covered
now. Open the HTML report (`uv run pytest --cov --cov-report=html`) and find what's red. The big
remaining areas are the *successful* paths: registering, logging in, creating, editing and deleting. They're
exactly what the next two lessons are for.

Add `.pytest_cache/` to your `.gitignore` if it isn't there already. Then commit:

```
git add .
git commit -m "Add app and client fixtures with page and isolation tests"
```

The hook runs your new tests as part of the commit.

## Try it

1. Do the lesson end to end, and commit.
2. Make a fixture of your own, for example `sample_user` that returns the three values `add_user` needs. Use it
   in a test.
3. Add a test for the About page, and one for the **Register** page. Assert something about the content.
4. Break `login_required` on one route (comment it out), and run the parametrized test. Which test fails,
   and how does the name tell you which route? Put it back.
5. Change the testing config to point at `sqlite:///tasktrail.db` for a moment, and run a test. Read what
   happens, then put it back. (This is the seat belt.)
6. Add `print("setting up")` before the `yield` in the `app` fixture and `print("tearing down")` after it. Run
   one test with `uv run pytest -s`, and see when each line appears. Remove the prints.
7. Run `uv run pytest --cov`. What's your total now, compared with the end of Lesson 9.2?

## If something goes wrong

| What you see                                                           | What it probably means                                   | What to do                                                                                                                                                                                                                                                                                                            |
|------------------------------------------------------------------------|----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `fixture 'client' not found`                                           | pytest can't see `conftest.py`                           | It must be named `conftest.py`, and live in `tests/`                                                                                                                                                                                                                                                                  |
| `fixture 'app' not found` for a fixture you defined                    | A typo in the name, or the file isn't `conftest.py`      | The argument name must match the fixture's function name exactly                                                                                                                                                                                                                                                      |
| `AssertionError` on the `sqlite:///:memory:` line                      | The testing config points at a real database             | Fix `TestingConfig` in `config.py` (Lesson 8.3). This is the seat belt working                                                                                                                                                                                                                                        |
| `ResourceWarning: unclosed database in <sqlite3.Connection ...>`       | A test's database connection wasn't closed               | Add `db.engine.dispose()` as the last line of the `app` fixture's tear-down (after `db.drop_all()`). Still there? Run `uv run pytest -W error::ResourceWarning -x` to stop at the first test that leaks, and look for a test that builds its own app with `create_app(...)` and uses the database without the fixture |
| `sqlalchemy.exc.OperationalError: no such table`                       | The tables weren't created                               | Check `db.create_all()` is inside `with app.app_context():` before the `yield`                                                                                                                                                                                                                                        |
| `RuntimeError: Working outside of application context`                 | A test touches `db` without the `app` fixture            | Add `app` to the test's arguments                                                                                                                                                                                                                                                                                     |
| `RuntimeError: SECRET_KEY is not set`                                  | `create_app` used the development config                 | Call `create_app("testing")`                                                                                                                                                                                                                                                                                          |
| `KeyError` or `NoAppException` from `create_app("testing")`            | The `configs` dictionary lacks `"testing"`               | Check `config.py` from Lesson 8.3                                                                                                                                                                                                                                                                                     |
| `BuildError` when a page renders                                       | A template still has an old endpoint name                | Fix the `url_for` (Lesson 8.1)                                                                                                                                                                                                                                                                                        |
| The home page test fails on `"TaskTrail" in ...`                       | Your page has different text                             | Print `response.get_data(as_text=True)`, and assert something it contains                                                                                                                                                                                                                                             |
| A private-page test gets `200` or `404`, not `302`                     | `@login_required` is missing, or the route doesn't exist | Check the route and its decorator; check the path matches `flask routes`                                                                                                                                                                                                                                              |
| A test passes alone but fails in the full run (or the other way round) | It depends on leftover state from another test           | Tests must set up everything they need. Use fixtures, not luck                                                                                                                                                                                                                                                        |
| `DetachedInstanceError` when using an object in a test                 | The object's session was closed                          | Query it again inside the test, or use its `id`                                                                                                                                                                                                                                                                       |
| `ImportError` on `tasktrail.store` or `models`                         | A wrong name or path                                     | Check them against your own files                                                                                                                                                                                                                                                                                     |
| `git commit` is refused by the hook                                    | A test failed                                            | Read the output, fix the test or the code, and commit again                                                                                                                                                                                                                                                           |

## Check yourself

- What's a fixture? How does a test ask for one?
- What does `yield` do inside a fixture?
- Why does `conftest.py` have a special name?
- How does `client` get its app? Why does each test get a fresh one?
- Why is the `assert` on the database URI in the `app` fixture there?
- What are the three most useful parts of a response?
- Why check the page's text, as well as its status code?
- How did you prove that tests don't affect each other, or your real data?
- What does the parametrized private-pages test protect against?

## What's next

Public pages and redirects are covered, but a real user *logs in*. In Lesson 9.4 you'll test
registration, login and logout: submitting forms with `client.post`, following redirects, checking flash
messages, and building a **logged-in client** fixture that every later test can reuse.

| [← Previous: Lesson 02](02-code-coverage.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-testing-registration-and-login.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------:|
