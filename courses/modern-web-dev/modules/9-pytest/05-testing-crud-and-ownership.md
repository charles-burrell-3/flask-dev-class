| [← Previous: Lesson 04](04-testing-registration-and-login.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-linting-with-ruff.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------:|

# Module 09: Testing with pytest
## Lesson 05: Testing CRUD and ownership

## What you'll learn

This is the lesson where the tests earn their keep. TaskTrail makes two promises:

1. **It works.** You can create, read, update and delete projects and tasks.
2. **It's private.** You can only ever see and change *your own* data.

The first promise is what users notice. The second is the one that ends up in the news when it's broken, and
it's easy to break by accident: one route that forgets to check who owns something, and any logged-in user can read
anyone's data. In Module 7 you checked this by hand. Now you'll write tests so it's checked every time.

By the end of this lesson you'll be able to:

- Test a **whole flow** (create, read, update, delete) as one scenario
- Test validation failures, and a database rule (deleting a project deletes its tasks)
- Handle a stale test session, after a request changes the data
- Build a **second user and client**, to play the "other person"
- Write **ownership tests** that prove one user can't read, edit or delete another's data
- Show that an ownership test catches a real bug

Stay on `module-09`, with Lesson 9.4 committed.

## More fixtures

You need a project and a task to work with, and later a second user who owns different ones. Add these to
the bottom of `tests/conftest.py`:

```python
from tasktrail.store import add_project, add_task
```

(Put that import with the others at the top of the file.) Then:

```python
@pytest.fixture
def project(user):
    """A project owned by `user` (ada)."""
    return add_project(user, "Learn Flask", "Build TaskTrail from scratch")


@pytest.fixture
def task(project):
    """A task inside `project`."""
    return add_task(project, "Write tests", "todo", 2, None)


@pytest.fixture
def other_client(app):
    """A second, separate client, logged in as a different user (grace)."""
    add_user("grace@example.com", "grace", TEST_PASSWORD)
    client = app.test_client()
    response = client.post(
        "/login",
        data={"email": "grace@example.com", "password": TEST_PASSWORD},
    )
    assert response.status_code == 302
    return client
```

Two points about these:

- **Fixtures can chain.** `task` needs `project`, which needs `user`, which needs `app`. A test that asks for
  `task` gets the whole chain built, in the right order.
- **`other_client` is a second pretend browser.** Each test client has its own cookie jar, so
  `logged_in_client` (ada) and `other_client` (grace) can be used in one test, and each is its own person.
  This is the trick that makes ownership tests possible.

(If your `add_project` or `add_task` take their arguments in a different order, adjust to match your `store.py`.)

## Step 1: a stale-session gotcha

Before the tests, a gotcha that confuses almost everyone once. The test and the app each use their own
database **session**. When a request changes a row, the test's session may still hold an old copy of it
that it loaded earlier. Reading it again can show the *old* values, even though the database has the new ones.

The cure is one line: tell the test's session to forget what it has cached, so it re-reads from the database.

```python
db.session.expire_all()
```

You'll use it in the tests below, right before checking the database after a request. Create
`tests/test_projects.py` with these imports and a helper:

```python
from datetime import date, timedelta

import pytest
from sqlalchemy import func, select

from tasktrail.models import Project, Task, db


def count(model):
    return db.session.scalar(select(func.count()).select_from(model))


def id_from(response):
    """Read the id from a redirect such as '/projects/3'."""
    return int(response.headers["Location"].rstrip("/").rsplit("/", 1)[-1])
```

`count(Project)` counts the rows in any table. `id_from` pulls the new project's id out of the redirect that follows
a successful create, so a test can carry on with it.

## Step 2: the whole project flow, as one story

Add this to `tests/test_projects.py`:

```python
def test_a_project_can_be_created_read_updated_and_deleted(logged_in_client):
    client = logged_in_client

    # Create
    response = client.post(
        "/projects/new",
        data={"name": "Garden", "description": "Spring jobs"},
    )
    assert response.status_code == 302
    project_id = id_from(response)
    assert count(Project) == 1

    # Read
    page = client.get(f"/projects/{project_id}")
    assert page.status_code == 200
    assert "Garden" in page.get_data(as_text=True)

    # Update
    response = client.post(
        f"/projects/{project_id}/edit",
        data={"name": "Vegetable garden", "description": "Spring jobs"},
    )
    assert response.status_code == 302
    page = client.get(f"/projects/{project_id}")
    assert "Vegetable garden" in page.get_data(as_text=True)
    db.session.expire_all()
    assert db.session.get(Project, project_id).name == "Vegetable garden"

    # Delete: GET shows a confirmation, POST does it
    assert client.get(f"/projects/{project_id}/delete").status_code == 200
    assert count(Project) == 1  # asking for confirmation deleted nothing

    response = client.post(f"/projects/{project_id}/delete")
    assert response.status_code == 302
    assert count(Project) == 0
    assert client.get(f"/projects/{project_id}").status_code == 404
```

This one test tells the story of a project's life, one step after another, and it checks the
*database* as well as the pages. Notice the line `assert count(Project) == 1  # asking for confirmation deleted
nothing`: it checks that the confirmation page, a `GET`, doesn't delete anything. That rule is why
destructive actions need a `POST`.

A long scenario like this is the one time it's fine for a test to do many things. When it fails, the `assert` line
and the comments tell you which step broke.

Now the failure and the database rules:

```python
def test_a_project_needs_a_name(logged_in_client):
    response = logged_in_client.post(
        "/projects/new", data={"name": "", "description": "No name"}
    )

    assert response.status_code == 200  # the form again
    assert count(Project) == 0


def test_the_project_list_shows_your_projects(logged_in_client, project):
    response = logged_in_client.get("/projects")

    assert "Learn Flask" in response.get_data(as_text=True)


def test_deleting_a_project_deletes_its_tasks(logged_in_client, project, task):
    assert count(Task) == 1

    logged_in_client.post(f"/projects/{project.id}/delete")

    assert count(Project) == 0
    assert count(Task) == 0  # the tasks went with it
```

The last test checks a rule from Module 6, the `cascade="all, delete-orphan"` on the relationship. It's not
a rule about pages at all, but it's TaskTrail behaviour that a future change could quietly break.

## Step 3: tasks

Add to the same file:

```python
def test_a_task_can_be_created_updated_and_deleted(logged_in_client, project):
    client = logged_in_client
    due = (date.today() + timedelta(days=30)).isoformat()

    # Create
    response = client.post(
        f"/projects/{project.id}/tasks/new",
        data={"title": "Dig beds", "status": "todo", "priority": "1", "due": due},
    )
    assert response.status_code == 302
    assert "Dig beds" in client.get(f"/projects/{project.id}").get_data(as_text=True)
    assert count(Task) == 1
    task_id = db.session.scalar(select(Task.id))

    # Update: mark it done
    response = client.post(
        f"/projects/{project.id}/tasks/{task_id}/edit",
        data={"title": "Dig beds", "status": "done", "priority": "1", "due": due},
    )
    assert response.status_code == 302
    db.session.expire_all()
    updated = db.session.get(Task, task_id)
    assert updated.status == "done"
    assert updated.completed_at is not None  # finishing a task stamps the time

    # Delete
    response = client.post(f"/projects/{project.id}/tasks/{task_id}/delete")
    assert response.status_code == 302
    assert count(Task) == 0


@pytest.mark.parametrize(
    "bad_data",
    [
        {"title": ""},
        {"priority": "7"},
        {"status": "finished"},
        {"due": "2000-01-01"},
    ],
    ids=["no title", "priority out of range", "unknown status", "due date in the past"],
)
def test_bad_task_data_is_refused(logged_in_client, project, bad_data):
    data = {"title": "A task", "status": "todo", "priority": "2", "due": ""}
    data.update(bad_data)

    response = logged_in_client.post(f"/projects/{project.id}/tasks/new", data=data)

    assert response.status_code == 200  # the form again
    assert count(Task) == 0
```

Look at the four bad inputs: one for each kind of validation you wrote in Module 4. The `"finished"` status is
the made-up value that a `SelectField` refuses by itself (Lesson 4.3), and the past date is the one extra rule on
`NewTaskForm`. If one of them ever stops being refused, you'll know which, from the case name.

Run them:

```
uv run pytest tests/test_projects.py -v
```

## Step 4: the ownership tests

Now the important part. Create `tests/test_ownership.py`:

```python
import pytest

from tasktrail.models import Project, db


# Every route that takes a project or a task, as a (method, path template) pair.
PRIVATE_ROUTES = [
    ("get", "/projects/{project_id}"),
    ("get", "/projects/{project_id}/edit"),
    ("post", "/projects/{project_id}/edit"),
    ("get", "/projects/{project_id}/delete"),
    ("post", "/projects/{project_id}/delete"),
    ("get", "/projects/{project_id}/tasks/new"),
    ("post", "/projects/{project_id}/tasks/new"),
    ("get", "/projects/{project_id}/tasks/{task_id}/edit"),
    ("post", "/projects/{project_id}/tasks/{task_id}/edit"),
    ("get", "/projects/{project_id}/tasks/{task_id}/delete"),
    ("post", "/projects/{project_id}/tasks/{task_id}/delete"),
]

FORM_DATA = {
    "name": "Hijacked",
    "description": "Changed by someone else",
    "title": "Hijacked",
    "status": "done",
    "priority": "1",
}


@pytest.mark.parametrize("method, template", PRIVATE_ROUTES)
def test_another_user_gets_a_404_for_every_route(
    other_client, project, task, method, template
):
    path = template.format(project_id=project.id, task_id=task.id)

    response = getattr(other_client, method)(path, data=FORM_DATA)

    assert response.status_code == 404
```

Here's what this does. `project` and `task` belong to **ada**. The client, `other_client`, is **grace**. The test
runs once for *every* route, with both `GET` and `POST`, and checks that grace gets a **404**, not a `200`
(she saw it), not a `403`, and not a `500`. (Lesson 7.5 explained why `404`: it doesn't even confirm
that ada's project exists.) If you add a new route that takes a project, add it to the list.

A `404` isn't enough on its own. A buggy route could return `404` *after* having changed the data. So check
the data too:

```python
def test_another_user_cannot_change_or_delete_your_project(
    other_client, project, task
):
    other_client.post(f"/projects/{project.id}/edit", data=FORM_DATA)
    other_client.post(f"/projects/{project.id}/delete")

    db.session.expire_all()
    still_there = db.session.get(Project, project.id)
    assert still_there is not None
    assert still_there.name == "Learn Flask"
    assert len(still_there.tasks) == 1


def test_the_project_list_only_shows_your_own_projects(other_client, project):
    response = other_client.get("/projects")

    assert response.status_code == 200
    assert "Learn Flask" not in response.get_data(as_text=True)
```

The first checks the *consequence*: after grace's attempted edit and delete, ada's project still exists, still
has its name, and still has its task. The second checks that a list doesn't leak, which is a different
way to fail, since a route can be properly guarded, and a list page can still show everything.

One last case, subtler. A task belongs to a project, and so a task must only be reachable *through its own
project*, even by its own owner:

```python
def test_a_task_is_only_reachable_through_its_own_project(
    logged_in_client, user, task
):
    from tasktrail.store import add_project

    other_project = add_project(user, "Second project", "")

    response = logged_in_client.get(
        f"/projects/{other_project.id}/tasks/{task.id}/edit"
    )

    assert response.status_code == 404  # right user, wrong project
```

Ada owns both projects, but the task is in the *first* one, so asking for it through the second is a 404. This
checks that `get_task_or_404` scopes by project, as well as `get_project_or_404` scoping by user.

Run everything:

```
make test
```

## Step 5: prove an ownership test can catch a real bug

You've written a lot of ownership tests. Do they work? Find out by creating the exact bug they're meant to catch.
Open `src/tasktrail/blueprints/projects.py`, and in `get_project_or_404`, **temporarily** remove the
ownership line:

```python
    stmt = select(Project).where(
        Project.id == project_id,
        # Project.user_id == current_user.id,   <- commented out
    )
```

Run `make test`. Many tests fail at once. Look at the names: every route that uses
`get_project_or_404`, for grace, now returns `200` and shows ada's project. That's the bug that leaks
data, and it's what would have shipped if you'd only clicked around as yourself. **Put the line back**, and
run again to see it go green.

This is what a test is for. It was a one-line mistake that no page looks wrong for, and the tests pointed
to it in a second. Try the other half, too: in `tasks.py`, change `get_task_or_404` to drop its
`Task.project_id == project.id` condition, and see which test notices.

## Step 6: coverage, and commit

```
make coverage
```

Open the HTML report and look at the blueprints. The `projects.py` and `tasks.py` files, which were
red a lesson ago, should be mostly green, since almost every branch now has a test. Compare the total with
the end of Lesson 9.4. If you've reached 80%, the gate is green. If you're a little short, don't worry: the
report shows exactly what's left, and Lesson 9.7 closes any gap.

```
git add .
git commit -m "Add CRUD flow tests and ownership tests"
```

## Try it

1. Do the lesson end to end, and commit.
2. Do both deliberate breakages in Step 5, and write down which tests caught each.
3. Add a test that an **anonymous** visitor can't create a project: a `POST` to `/projects/new` should redirect to login,
   and `count(Project)` should stay `0`.
4. Add a test that grace can create a project of her own, and that ada's list doesn't show it.
5. Add a test that two users can each have a project with the *same name*, without any clash.
6. Add any route you've added since Module 7 to `PRIVATE_ROUTES`.
7. Look at the yellow lines in the HTML report for `projects.py` and `tasks.py`. Which input would turn one green?

## If something goes wrong

| What you see                                                         | What it probably means                                                | What to do                                                                                                                                     |
|----------------------------------------------------------------------|-----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| `TypeError: add_project() takes ... arguments`                       | Your `store.py` has a different signature                             | Match the fixtures to your `add_project` and `add_task`                                                                                        |
| A create test gets `200`, not `302`                                  | The form refused the data                                             | Print the response text. Check field names (`name`, `title`, `status`, `priority`, `due`) and that `status` is `todo`, `in_progress` or `done` |
| `AttributeError: ... has no attribute 'completed_at'`                | Your task model names it differently                                  | Use the column name from your model                                                                                                            |
| `updated.completed_at is not None` fails                             | Your update doesn't stamp the time when `status` is `done`            | Check `update_task` in `store.py` (Lesson 6.7)                                                                                                 |
| `status` or `name` still shows the old value                         | The test's session is stale                                           | Call `db.session.expire_all()` before reading                                                                                                  |
| `DetachedInstanceError`                                              | An object outlived its session                                        | Re-query by id, or read what you need earlier                                                                                                  |
| `404` in the CRUD test, where you expected `200`                     | The id in the path is wrong                                           | Print `response.headers["Location"]`, and check `id_from`                                                                                      |
| `ValueError: invalid literal for int()` in `id_from`                 | The redirect isn't to `/projects/<id>`                                | Print the `Location` header, and adjust the helper                                                                                             |
| An ownership test gets `200`, `302` or `500` instead of `404`        | A real bug: the route isn't scoped, or fails                          | This is the test doing its job. Fix the route, not the test                                                                                    |
| An ownership test passes for the wrong reason                        | The paths don't match real routes, so every request is a `404` anyway | Compare `PRIVATE_ROUTES` with `uv run flask --app tasktrail routes --sort rule`                                                                |
| `405 Method Not Allowed`                                             | A route doesn't accept that method                                    | Check the route's `methods=[...]`                                                                                                              |
| `grace` can log in, but `other_client` fails the fixture's assertion | Registration or login changed                                         | Run the Lesson 9.4 tests first                                                                                                                 |
| `IntegrityError` creating a second user                              | Duplicate email                                                       | Use different emails per fixture                                                                                                               |
| Everything is slow                                                   | Password hashing runs in every login                                  | Normal. Use few logins per test                                                                                                                |
| The hook refuses the commit                                          | A test failed                                                         | Read the output, and fix it                                                                                                                    |

## Check yourself

- What are the two promises that TaskTrail's tests protect?
- Why is one long scenario test acceptable for CRUD?
- Why do we check the *database*, as well as the page?
- What does `db.session.expire_all()` do? When do you need it?
- Why is there a second client, and why does it keep its own cookies?
- Why does the ownership test expect a `404`, and not a `200` or a `403`?
- Why check that ada's project is unchanged, and not only that grace got a `404`?
- Why does the list page need its own ownership test?
- How did you prove the tests catch a real bug?

## What's next

You now have tests for pages, logins, a full CRUD flow, and ownership, plus a coverage report that shows
what's left. Tests find code that *behaves* wrongly. They can't spot an unused import, a misspelt variable
name, or a messy import order, and these things pile up quietly. In Lesson 9.6 you'll add a **linter**,
`ruff`, which reads your code without running it, fixes many problems automatically, and runs in your
pre-commit hook next to the tests. Lesson 9.7 then wraps up the module and tags `checkpoint-09`.

| [← Previous: Lesson 04](04-testing-registration-and-login.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-linting-with-ruff.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------:|
