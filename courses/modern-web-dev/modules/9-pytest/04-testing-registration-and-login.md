| [← Previous: Lesson 03](03-the-test-client-and-fixtures.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-testing-crud-and-ownership.md) |
|:------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|

# Module 09: Testing with pytest
## Lesson 04: Testing registration and login

## What you'll learn

Login is the front door of TaskTrail, and the most security-sensitive code in it. It's also
the code you've tested by hand the most. In this lesson you'll turn those hand checks into tests that
guard the door for good.

By the end of this lesson you'll be able to:

- Submit forms in a test with `client.post`, and follow redirects
- Check flash messages, and understand why quote marks can trip you up
- Test the failure paths (bad input, wrong passwords, duplicate emails) as carefully as the happy ones
- Test the security rules you built in Module 7: the safe `next` redirect, and logout as a `POST`
- Build a reusable **logged-in client** fixture for every later test

Stay on `module-09`, with Lesson 9.3 committed.

## Two fixtures first

Most auth tests need a user who already exists, and many later tests need someone *logged in*. Rather than
repeat the set-up, put it in `tests/conftest.py`. Add to the top of the file (with the other imports):

```python
from tasktrail.store import add_user
```

and add these at the bottom:

```python
TEST_PASSWORD = "a-long-test-password"


@pytest.fixture
def user(app):
    """A user who already has an account."""
    return add_user("ada@example.com", "ada", TEST_PASSWORD)


@pytest.fixture
def logged_in_client(client, user):
    """A client that has already logged in as `user`."""
    response = client.post(
        "/login",
        data={"email": "ada@example.com", "password": TEST_PASSWORD},
    )
    assert response.status_code == 302  # a redirect means the login worked
    return client
```

How they fit together:

- **`user`** needs `app` (so there's a database), and creates one account. A test that lists `user` as an
  argument starts with that account in place.
- **`logged_in_client`** needs `client` and `user`: it logs in, and hands back the same client. The client
  remembers the session **cookie** the way a browser does, so everything it sends afterwards counts as that
  user.
- The `assert` inside the fixture is a tripwire. If login ever breaks, tests that *depend* on being logged
  in fail right there, with a clear message, rather than later with a confusing one.

Why does `TEST_PASSWORD` look fussy? Your registration form requires at least 8 characters, and a test
password needs to pass it.

## Step 1: a helper for reading pages

Flash messages and form errors appear in the page's HTML, and Jinja **escapes** special characters when it
renders: an apostrophe in "doesn't" arrives as `&#39;`. A test that searches for the plain text would fail
mysteriously. The fix is to convert the HTML back before searching.

Create `tests/test_auth.py`, starting with these imports and helpers:

```python
import html

import pytest
from sqlalchemy import func, select

from conftest import TEST_PASSWORD
from tasktrail.models import User, db
from tasktrail.store import find_user_by_email


def page_text(response):
    """The response's HTML, with escaped characters turned back into plain text."""
    return html.unescape(response.get_data(as_text=True))


def count_users():
    return db.session.scalar(select(func.count()).select_from(User))


def register(client, **overrides):
    """Submit the registration form, with sensible defaults."""
    data = {
        "email": "new@example.com",
        "username": "newbie",
        "password": TEST_PASSWORD,
        "confirm": TEST_PASSWORD,
    }
    data.update(overrides)
    return client.post("/register", data=data)


def log_in(client, email="ada@example.com", password=TEST_PASSWORD, url="/login"):
    """Submit the login form."""
    return client.post(url, data={"email": email, "password": password})
```

(`from conftest import TEST_PASSWORD` works because pytest puts `tests/` on the search path. If your
editor complains, you can copy the string instead.) The `register` helper builds a valid form and lets a test
override one field, so each failure test changes only the thing it's about.

## Step 2: registration

Add these tests to `tests/test_auth.py`:

```python
def test_the_register_page_has_a_form(client):
    response = client.get("/register")
    text = page_text(response)

    assert response.status_code == 200
    assert 'name="email"' in text
    assert 'name="confirm"' in text


def test_registering_creates_an_account_and_logs_in(client):
    response = register(client)

    assert response.status_code == 302
    assert response.headers["Location"] == "/projects"
    assert count_users() == 1
    assert client.get("/projects").status_code == 200  # we're logged in


def test_registering_shows_a_welcome_message(client):
    response = register(client)
    follow_up = client.get(response.headers["Location"])

    assert "Welcome to TaskTrail, newbie!" in page_text(follow_up)


def test_the_password_is_stored_hashed(client):
    register(client)
    user = find_user_by_email("new@example.com")

    assert user.password_hash != TEST_PASSWORD
    assert TEST_PASSWORD not in user.password_hash
    assert user.check_password(TEST_PASSWORD)
```

Notice the things being checked: not just "a page came back" but the *redirect target*, the *database
row*, the *login state*, and, in the last one, that the password is never kept in readable form. That
last test is a real security guarantee, and it would catch a future change that stored passwords in
plain text.

Now the failures. These matter as much, since the form must refuse bad input, and the failure
branches are where lines stay red in your coverage report:

```python
@pytest.mark.parametrize(
    "bad_field",
    [
        {"email": "not-an-email"},
        {"email": ""},
        {"username": ""},
        {"password": "short", "confirm": "short"},
        {"confirm": "something-different"},
    ],
    ids=["bad email", "no email", "no username", "short password", "mismatch"],
)
def test_bad_registrations_are_refused(client, bad_field):
    response = register(client, **bad_field)

    assert response.status_code == 200  # the form is shown again, not a redirect
    assert count_users() == 0           # and nothing was created


def test_a_duplicate_email_is_refused(client, user):
    response = register(client, email="ada@example.com")

    assert response.status_code == 200
    assert "already exists" in page_text(response)
    assert count_users() == 1  # still only ada
```

The `ids=[...]` list gives each case a readable name, so a failure says
`test_bad_registrations_are_refused[short password]` and not `[bad_field3]`.

Run them:

```
uv run pytest tests/test_auth.py -v
```

(These tests will run a little slower than the earlier ones. Hashing a password is *deliberately* slow
work, that's what makes stolen hashes hard to crack, so every registration and login costs a moment.)

## Step 3: login

```python
def test_logging_in_with_the_right_password(client, user):
    response = log_in(client)

    assert response.status_code == 302
    assert response.headers["Location"] == "/projects"
    assert client.get("/projects").status_code == 200


def test_logging_in_shows_a_welcome_back_message(client, user):
    response = log_in(client)
    follow_up = client.get(response.headers["Location"])

    assert "Welcome back, ada!" in page_text(follow_up)


@pytest.mark.parametrize(
    "email, password",
    [
        ("ada@example.com", "the-wrong-password"),
        ("nobody@example.com", TEST_PASSWORD),
    ],
    ids=["wrong password", "unknown email"],
)
def test_a_failed_login_gives_the_same_message(client, user, email, password):
    response = log_in(client, email=email, password=password)

    assert response.status_code == 200
    assert "Incorrect email or password." in page_text(response)
    assert client.get("/projects").status_code == 302  # still logged out
```

The last test checks one of the decisions from Lesson 7.3: a wrong password and an unknown email produce
the *identical* message. If they differed, an attacker could use the login page to find out which email
addresses have accounts. Making that a test means nobody can "improve" the wording and open the leak by
accident.

## Step 4: the `next` redirect, a real security feature

In Lesson 7.3 you wrote `safe_next_url`, and tested it as a function in Lesson 9.1. Now test it as it
*behaves in the app*. These are the checks that would catch a mistake in how it's wired in:

```python
def test_visiting_a_private_page_remembers_where_you_were_going(client):
    response = client.get("/projects")

    assert response.status_code == 302
    assert "next=%2Fprojects" in response.headers["Location"]


def test_login_returns_you_to_the_page_you_wanted(client, user):
    response = log_in(client, url="/login?next=/projects/new")

    assert response.headers["Location"] == "/projects/new"


@pytest.mark.parametrize(
    "bad_next",
    ["https://evil.example/steal", "//evil.example", "/\\evil.example"],
)
def test_login_never_redirects_to_another_website(client, user, bad_next):
    response = log_in(client, url=f"/login?next={bad_next}")

    assert response.status_code == 302
    assert response.headers["Location"] == "/projects"  # the safe default
```

The first test checks the redirect to the login page *carries* the destination. The second checks that a
safe `next` is honoured. The third checks that dangerous ones are **ignored**, and you land on the normal
page, not on `evil.example`. This is the open-redirect defence, working end to end.

## Step 5: already logged in, and logging out

```python
def test_a_logged_in_user_is_sent_away_from_the_login_page(logged_in_client):
    response = logged_in_client.get("/login")

    assert response.status_code == 302
    assert response.headers["Location"] == "/projects"


def test_logging_out_ends_the_session(logged_in_client):
    response = logged_in_client.post("/logout")

    assert response.status_code == 302
    assert response.headers["Location"] == "/"
    assert logged_in_client.get("/projects").status_code == 302  # logged out again


def test_logout_refuses_a_plain_link(logged_in_client):
    response = logged_in_client.get("/logout")

    assert response.status_code == 405  # Method Not Allowed: logout must be a POST
    assert logged_in_client.get("/projects").status_code == 200  # and we're still in
```

The first uses your new `logged_in_client` fixture, so a test about being logged in needs one argument and no
set-up code. The last pair checks the Lesson 7.3 decision that logging out is a `POST`, so a stray link
or a hidden image on another website can't log anyone out.

## Step 6: run it all, and check coverage

```
make test
make coverage
```

Everything should pass, and `make coverage` should have climbed a lot. Open the HTML report
(`uv run pytest --cov --cov-report=html`) and look at `blueprints/auth.py`. If your tests do what they
should, it'll be almost entirely green, with perhaps a yellow `if` or two.

Then commit:

```
git add .
git commit -m "Add registration, login and logout tests with a logged-in client fixture"
```

## A test is only worth having if it can fail

You've now written about twenty tests. Prove to yourself that they have teeth, using the check from
Lesson 9.2: *if I broke the code, would a test notice?* Try a few, one at a time, and put each back:

- In `auth.py`, change `"Incorrect email or password."` so that the unknown-email case has its own message.
- In `store.py`'s `add_user`, comment out `user.set_password(password)` and store nothing.
- In `security.py`, make `safe_next_url` always return `target`.
- In the `logout` route, change `methods=["POST"]` to `methods=["GET", "POST"]`.

Each one should turn at least one test red. If one doesn't, you've found a gap, and a test to write.

## Try it

1. Do the lesson end to end, and commit.
2. Write the four deliberate breakages above, one at a time, and note which test caught each.
3. Add a test that a **logged-in** user visiting `/register` is redirected to `/projects`.
4. Add a registration test with an email in capital letters (`New@Example.com`). The form lowercases it, so check
   that `find_user_by_email("new@example.com")` finds the account.
5. Add a test that a password of exactly 8 characters is accepted, and of 7 is refused. Why are the boundaries the
   interesting cases?
6. Run `uv run pytest --cov` and compare your total with Lesson 9.3.
7. Look at your tests as a stranger would. Could they learn how login should behave from the test names alone?

## If something goes wrong

| What you see                                                      | What it probably means                                     | What to do                                                                                                   |
|-------------------------------------------------------------------|------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| `ImportError: cannot import name 'TEST_PASSWORD' from 'conftest'` | The constant is missing or misnamed                        | Check `TEST_PASSWORD` is defined in `tests/conftest.py`                                                      |
| `ModuleNotFoundError: No module named 'conftest'`                 | `tests/` isn't on the search path                          | Copy the password string into the file, or put `TEST_PASSWORD` in a small `tests/helpers.py` and import that |
| A registration test gets `200` instead of `302`                   | The form rejected the data                                 | Print `page_text(response)` and read the error. Check your form's field names match `register()`             |
| `400 Bad Request` with "CSRF"                                     | CSRF isn't disabled in the testing config                  | Check `WTF_CSRF_ENABLED = False` in `TestingConfig`, and that the tests use `create_app("testing")`          |
| A message assertion fails, but the text looks right               | Escaped characters (`&#39;`)                               | Search `page_text(response)`, which unescapes, not the raw HTML                                              |
| `"Welcome to TaskTrail, newbie!" in ...` fails                    | The flash isn't shown on that page, or the wording differs | Print the page text, and match your own message from `auth.py`                                               |
| The `logged_in_client` fixture fails its assertion                | Login is broken, or the email or password differ           | Check `"ada@example.com"` matches the `user` fixture, and run the login tests                                |
| `/projects` returns `302` after you "logged in"                   | The session cookie isn't kept                              | Use the *same* client object throughout the test                                                             |
| `sqlalchemy.exc.IntegrityError: UNIQUE constraint failed`         | A test creates a user that the `user` fixture already made | Use different emails, or don't list `user` as an argument                                                    |
| `DetachedInstanceError` using `user`                              | The object came from a closed session                      | Re-query with `find_user_by_email(...)`, or use `user.email` captured early                                  |
| `405` where you expected `200` or `302`                           | The route doesn't accept that method                       | Use `client.post` for forms, and `client.get` for pages                                                      |
| A failed-login test gets `302`                                    | The credentials were accepted                              | Check you're passing a wrong password, and that the `user` fixture's password matches                        |
| Tests are slow                                                    | Password hashing is deliberately slow                      | Normal. Keep the number of logins per test small, and use `logged_in_client` once                            |
| `Location` isn't exactly `"/projects"`                            | Your Werkzeug version returns a full URL                   | Compare with `.endswith("/projects")`                                                                        |
| The hook refuses the commit                                       | A test failed                                              | Read the output, fix, commit again                                                                           |

## Check yourself

- How does `client.post` send form data? What does `follow_redirects` change?
- Why does the `logged_in_client` fixture stay logged in? What's in the client that remembers?
- Why search `page_text(response)` and not the raw HTML?
- Why test that a wrong password and an unknown email give the same message?
- What does `test_login_never_redirects_to_another_website` protect against?
- Why must logout be a `POST`, and how does a test prove it?
- Why test *failures* (bad input, duplicate email) as carefully as successes?
- How can you tell whether a test would catch a real bug?

## What's next

You can register, log in and log out, and you have a client that's logged in. In Lesson 9.5 you'll use
it to test the heart of TaskTrail: a full create, read, update and delete flow for projects and
tasks, and the **ownership tests** that prove one user can never see or change another user's data.

| [← Previous: Lesson 03](03-the-test-client-and-fixtures.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-testing-crud-and-ownership.md) |
|:------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|
