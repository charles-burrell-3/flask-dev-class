| [← Previous: Lesson 04](04-protecting-routes.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 07: Authentication and Access Control
## Lesson 05: Ownership and data scoping

## What you'll learn

This is the most important lesson in the module, and probably the most valuable
security lesson in the whole course. Take your time over it.

At the end of Lesson 7.4 you saw something alarming. Logged in as `ada`, you could open
`grace`'s Garden project, edit it, and delete it. A login proves **who** someone is. It
says nothing about **what's theirs**. In this lesson you'll fix that, by making every
query belong to the person asking.

You'll start as an attacker. You'll break your own app, with two accounts, and write
down every hole you find. Then you'll close them, and prove they're closed. That
order matters, because if you've never seen the hole, it's hard to believe in it, and
even harder to spot in someone else's code.

By the end of this lesson you'll be able to:

- Explain an **insecure direct object reference** (IDOR), and why it's so common
- Test an app for it, using two accounts
- Scope every query to the current user
- Put the ownership check in one place, so it can't be forgotten
- Explain why the answer should be `404`, and not `403`
- Make sure related data (tags) can only be mixed with the same owner's data
- Write up what you found, and how you fixed it

There's nothing new to install. Make sure you're on your `module-07` branch, and
that your database is seeded (`make seed`), so `ada` owns three projects and `grace`
owns one.

## The vulnerability

Look at the address of a project page:

```
http://localhost:8000/projects/4
```

That `4` is the project's **id**, and it's a **direct reference** to a row in your
database. If the app looks it up with `db.get_or_404(Project, project_id)`, and then
shows it, **without ever asking whose it is**, then anyone who is logged in can change
the number, and read someone else's data. That's called an **insecure direct object
reference**, or **IDOR**.

It's not exotic. It's one of the most common serious bugs in real applications, and
it has exposed medical records, bank statements and private messages. There's no
clever hacking involved. The attacker simply types `5` instead of `4`. And it's easy
to write by accident, because the code *works*: every page you tested as yourself did
exactly what it should.

The fix is equally plain, and it's one rule:

> **Every query that touches a user's data must be filtered by that user.**

You've been practising a version of it since Module 4, when you looked tasks up *inside
their project*. Now we'll do the same for projects, *inside their owner*.

## Step 1: attack your own app

Before changing anything, find every hole. You'll need two accounts logged in at once,
so use two browsers, or one normal window and one private window. Log `ada` in
(`ada@example.com`, `ada-password-1`) in one, and `grace` (`grace@example.com`,
`grace-password-1`) in the other.

First, find out the ids. In the `ada` window, the project list shows her three projects,
and the address of each one shows its id (1, 2 and 3). In the `grace` window, the
Garden project's id is 4. (If yours differ, check with
`sqlite3 instance/tasktrail.db "SELECT id, name, user_id FROM projects;"`.)

Now, as **ada**, try to reach **grace's** project. Work through this list, and write
down what happens in each case:

| # | As `ada`, try...                                                    | What you hope             | What happens now? |
|---|---------------------------------------------------------------------|---------------------------|-------------------|
| 1 | The project list (`/projects`)                                      | Only ada's three projects |                   |
| 2 | View Garden: `/projects/4`                                          | A 404 page                |                   |
| 3 | Edit Garden: `/projects/4/edit`, then save                          | A 404 page                |                   |
| 4 | Delete Garden: `/projects/4/delete`, then confirm                   | A 404 page                |                   |
| 5 | Add a task to Garden: `/projects/4/tasks/new`                       | A 404 page                |                   |
| 6 | Edit a Garden task: `/projects/4/tasks/7/edit` (use a real task id) | A 404 page                |                   |
| 7 | Delete a Garden task: `/projects/4/tasks/7/delete`                  | A 404 page                |                   |
| 8 | Create a new project                                                | It belongs to ada         |                   |

(To find a Garden task's id, run `sqlite3 instance/tasktrail.db "SELECT id, title,
project_id FROM tasks;"`.) Then do it the other way round, as **grace** against ada's
projects. You'll see the same holes. Hold on to your table, because you'll turn it into
this lesson's write-up.

Item 8 deserves a thought. In Lesson 7.2 we added a temporary patch so that every new
project goes to user 1. So a project `grace` creates **belongs to ada**. Check it with
`sqlite3`. That's a different kind of hole, an *ownership* one, and it's about to be
fixed too.

## Step 2: scope the list

The first hole is the list. A user should only be shown their own projects. In
`src/tasktrail/store.py`, change `list_projects` to take a user, and add a `where`:

```python
def list_projects(user):
    """The user's own projects, oldest first, with their tasks loaded."""
    stmt = (
        select(Project)
        .where(Project.user_id == user.id)
        .options(selectinload(Project.tasks))
        .order_by(Project.id)
    )
    return db.session.scalars(stmt).all()
```

That one `where(Project.user_id == user.id)` is the whole point of this lesson. It's the
`WHERE user_id = ?` that you wrote in SQL in Module 5, and it works the same way: the
database never even returns the other users' rows, so no later bug can leak them.

In `__init__.py`, the route needs to pass in the current user:

```python
@app.route("/projects")
@login_required
def project_list():
    return render_template("projects.html", projects=list_projects(current_user))
```

Notice that the store function takes the user **as an argument**. It doesn't reach for
`current_user` itself. `store.py` knows nothing about Flask or requests, and that
separation is worth keeping. It also means you could call `list_projects(some_user)` from
a script, or a test.

Check it: `ada` should see three projects, and `grace` one. **Commit this.** One hole
fixed deserves one commit:

```
git add .
git commit -m "Scope the project list to the logged-in user"
```

## Step 3: scope the lookup

Every other hole comes through **one function**. Take another look at the routes you
wrote in Lesson 6.7. Every route that touches a single project (`project_detail`,
`project_edit`, `project_delete`, `task_new`, `task_edit`, `task_delete`) starts the same
way:

```python
project = get_project_or_404(project_id)
```

And the task routes then call `get_task_or_404(project, task_id)`, which looks the task
up *inside that project*. So there's a chain: an owned project gives you owned tasks.
That means that **if `get_project_or_404` only ever returns the current user's
projects, six routes are fixed at once**. Find it in `__init__.py` and replace it:

```python
def get_project_or_404(project_id):
    """Find one of the *current user's* projects, or give a 404."""
    stmt = select(Project).where(
        Project.id == project_id,
        Project.user_id == current_user.id,
    )
    return db.first_or_404(stmt)
```

Before, it asked "is there a project with this id?". Now it asks "is there a project with
this id **that belongs to me**?". A project that exists but is someone else's gets
exactly the same answer as one that doesn't exist at all: a 404.

This is the most important design decision in the lesson. All the routes go through
**one choke point**. If you'd written an ownership check separately in six routes,
sooner or later you'd forget the seventh one. With a single function, a new route that
uses it is safe automatically, and you only have to get it right once. And a security
review becomes a short job: find every place that loads a project, and check that it
uses this function.

**Commit this too:**

```
git add .
git commit -m "Only look up projects that belong to the current user"
```

## Step 4: fix creation

Now item 8. A new project must belong to whoever creates it. Open `store.py`, and
replace `add_project`, **removing the temporary patch** from Lesson 7.2:

```python
def add_project(user, name, description):
    project = Project(name=name, description=description, user_id=user.id)
    db.session.add(project)
    _save()
    return project
```

And in the `project_new` route, pass the current user:

```python
        project = add_project(current_user, form.name.data, form.description.data)
```

Note `user_id=user.id`, not `user=user`. `current_user` isn't really a `User`. It's a
**proxy**, a stand-in that Flask-Login hands you, which forwards everything to the real
object. SQLAlchemy doesn't recognise a proxy as a model, so assigning it to a
relationship fails. Using the plain `.id` number avoids the problem.
(If you ever need the real object, `current_user._get_current_object()` gives it to you.)

Tasks don't need a change. They're added with `project.tasks.append(...)` to a project
you got from `get_project_or_404`, so they inherit its owner.

```
git add .
git commit -m "Give new projects to the user who creates them"
```

## Why 404, and not 403?

HTTP has a status for this situation. `403 Forbidden` means "I know what you're asking
for, and you're not allowed it". That sounds right, so why did we send a `404 Not Found`?

Because `403` **tells the attacker something**. If `/projects/4` gives a 403, and
`/projects/999` gives a 404, then an attacker can try every number, and learn exactly
which projects exist, and how many users there are. A 404 for both means they learn
nothing. Someone else's project and a project that never existed look identical.

This is a general security habit: **don't confirm the existence of things people aren't
allowed to see.** (There are cases where 403 is right, such as a *role* check, where
you want to say "you're not an administrator". But for ownership, use 404.)

## Step 5: tags, and the other side of ownership

Tags are the remaining piece of data with an owner, and they have a risk the database
can't prevent. As we said in Lessons 5.5 and 6.5, nothing in the tables stops you from
attaching **ada's tag to grace's task**. Nobody can reach that situation from the pages
today, because there's no tag page yet, but the day someone adds one, the question
will be whose tag it is, and the answer must not come from the request.

Here's the safe pattern, in two small functions. First add `Tag` to the import from
`.models` in `store.py`, and then add these at the bottom:

```python
def get_or_create_tag(user, name):
    """Find one of this user's tags by name, or make it. The caller commits."""
    stmt = select(Tag).where(Tag.user_id == user.id, Tag.name == name)
    tag = db.session.scalar(stmt)
    if tag is None:
        tag = Tag(name=name, user_id=user.id)
        db.session.add(tag)
    return tag


def add_tag_to_task(task, name):
    """Attach a tag to a task. The tag always belongs to the task's owner."""
    tag = get_or_create_tag(task.project.user, name)
    if tag not in task.tags:
        task.tags.append(tag)
    _save()
```

The second function is the clever one. The tag's owner is **worked out from the task**
(`task.project.user`), not passed in. That way, there's no way to ask for a mismatch:
whoever's task it is, that person's tag is used or created. It's a good general
principle. **Derive ownership from the thing you already trust, instead of taking it
from the request.** Try it in the shell:

```
uv run flask --app tasktrail shell
```

```python
>>> from tasktrail.models import db, Task, Tag
>>> from tasktrail.store import add_tag_to_task
>>> task = db.session.get(Task, 7)        # grace's "Order seeds"
>>> add_tag_to_task(task, "urgent")
>>> task.tags
```

You should see grace's two tags, and in particular **grace's `urgent`** (the tag with
id 6, which belongs to her), not ada's. Check with
`sqlite3 instance/tasktrail.db "SELECT id, name, user_id FROM tags;"`.

## Step 6: prove it

Now repeat **every** test from Step 1, with fresh eyes. You should be able to fill the
last column of your table with a boring answer. As `ada`:

| # | Try...                       | Expected now                           |
|---|------------------------------|----------------------------------------|
| 1 | `/projects`                  | Only ada's three projects              |
| 2 | `/projects/4`                | 404                                    |
| 3 | `/projects/4/edit`           | 404                                    |
| 4 | `/projects/4/delete`         | 404                                    |
| 5 | `/projects/4/tasks/new`      | 404                                    |
| 6 | `/projects/4/tasks/7/edit`   | 404                                    |
| 7 | `/projects/4/tasks/7/delete` | 404                                    |
| 8 | Create a new project         | It's owned by ada (check in `sqlite3`) |

Then **swap the roles**, and have `grace` try ada's projects. Also, try these extras:

- **A forged POST.** In the `ada` window, open a delete confirmation for one of *her*
  projects, and view the page source. Think about whether changing the address of the
  form's `action` to `/projects/4/delete` would work. (It shouldn't. The POST goes
  through the same `get_project_or_404`.)
- **A wrong combination.** As `ada`, visit `/projects/1/tasks/7/edit`: her project, but
  grace's task. It should be a 404, because tasks are looked up inside their project.
- **A third person.** Register a brand-new account. Their project list should be empty,
  and `/projects/1` through `/projects/4` should all give 404. Create a project as them,
  and check it belongs to them.
- **The ids don't matter.** Notice that numbered ids make this attack easy, and that
  random ids (UUIDs) would make guessing harder. But hard to guess is *not* the same as
  *protected*. A leaked link would still work. The filter is the fix, and anything else
  is an extra.
- **Look at the failure mode.** Imagine someone forgets `@login_required` on a route that
  uses `get_project_or_404`. An anonymous visitor has no `current_user.id`, so the
  request crashes with an error and shows nothing. It's ugly, but it **fails closed**:
  when something's wrong, the app refuses, and never reveals anything. That's what you
  want from security code.

## Step 7: write it up

The deliverable for this lesson is a short document. Create `docs/security-holes.md`, and
for each hole you found, say what it was, how you exploited it, and which commit fixed
it. Use your table from Step 1. It might look like this:

```markdown
# Holes found in TaskTrail, and how they were fixed

## 1. Anyone could list everyone's projects
- **How:** Log in as any user, and open /projects.
- **Cause:** list_projects() had no filter on the owner.
- **Fix:** Added `where(Project.user_id == user.id)`. Commit: "Scope the project list..."

## 2. Anyone could read, edit and delete anyone's project and tasks
- **How:** Change the id in the address, e.g. /projects/4.
- **Cause:** get_project_or_404() only checked that the project existed.
- **Fix:** It now also checks that the project belongs to the current user.
  Everything goes through that one function. Commit: "Only look up projects..."

## 3. New projects were given to user 1
- **How:** Log in as grace, create a project, and see it belongs to ada.
- **Cause:** A temporary patch in add_project().
- **Fix:** Pass the current user in. Commit: "Give new projects to..."

## Not exploitable yet, but guarded
- Tags could be mixed between users. add_tag_to_task() derives the tag's
  owner from the task.
```

Writing it down is part of the skill. When you find a bug like this in a real project,
the write-up is how you make sure it doesn't come back.

## Try it

1. Do the attack in Step 1, and fill in your table.
2. Fix the list, the lookup, and the creation, with three commits.
3. Add the two tag helpers, and try `add_tag_to_task` in the shell.
4. Repeat every test, in both directions, and with a third account.
5. Write `docs/security-holes.md`.
6. Search your code for `db.get_or_404(Project` and `db.session.get(Project`. Is there any
   place left that loads a project *without* going through `get_project_or_404`? If so,
   it's a hole.
7. Make the project list page show a friendly message when a user has no projects
   (`{% if not projects %}`), with a button to create one. (Stretch goal. A new user
   will see this first.)
8. Commit your write-up:

   ```
   git add .
   git commit -m "Document the security holes found and fixed"
   ```

## If something goes wrong

| What you see                                                                                 | What it probably means                                                        | What to do                                                                                                  |
|----------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| `TypeError: list_projects() missing 1 required positional argument: 'user'`                  | The route still calls it with no argument                                     | Use `list_projects(current_user)`                                                                           |
| `TypeError: add_project() missing 1 required positional argument`                            | The route still uses the old arguments                                        | Use `add_project(current_user, name, description)`                                                          |
| `sqlalchemy.orm.exc.UnmappedInstanceError: Class 'werkzeug.local.LocalProxy' is not mapped`  | You assigned `current_user` itself to a relationship                          | Use `user_id=user.id`, or `current_user._get_current_object()`                                              |
| `AttributeError: 'AnonymousUserMixin' object has no attribute 'id'`                          | An anonymous visitor reached a route that needs a user                        | Add `@login_required` to the route                                                                          |
| Every project gives a 404, even your own                                                     | The seed gave projects to the wrong user, or you're logged in as someone else | Run `make seed`, and check `SELECT id, name, user_id FROM projects;` against `SELECT id, email FROM users;` |
| The project list is empty for `ada`                                                          | `list_projects` is filtering by the wrong thing                               | Check it's `Project.user_id == user.id`, and that you pass `current_user`                                   |
| `grace` can still open `/projects/1`                                                         | `get_project_or_404` wasn't updated, or a route loads a project another way   | Search for other places that call `db.session.get(Project, ...)` or `db.get_or_404(Project, ...)`           |
| Item 8 still gives projects to ada                                                           | The temporary `user_id=1` is still in `add_project`                           | Replace it with `user_id=user.id`, and pass `current_user` from the route                                   |
| `NameError: name 'select' is not defined` (or `Project`, `current_user`) in `__init__.py`    | A missing import                                                              | Check `from sqlalchemy import select`, `Project` in `.models`, and `current_user` in `flask_login`          |
| `NameError: name 'Tag' is not defined` in `store.py`                                         | `Tag` isn't imported                                                          | Add `Tag` to `from .models import ...`                                                                      |
| `add_tag_to_task` raises `IntegrityError: UNIQUE constraint failed: tags.user_id, tags.name` | Two tags of the same name were created for one user in a single step          | Use `get_or_create_tag` for every lookup, and `commit` between creations                                    |
| A task's tags show the wrong owner's tag                                                     | The tag was found without filtering by user                                   | Check `get_or_create_tag` filters on `Tag.user_id == user.id`                                               |
| After the changes, a page returns 404 for your own project                                   | A typo in the `where`, such as comparing `Project.id` with `current_user.id`  | The two conditions are `Project.id == project_id` and `Project.user_id == current_user.id`                  |

## Check yourself

- What is an insecure direct object reference? How would an attacker use one?
- Why do the pages "work" even though they contain this bug?
- What's the rule for every query that touches a user's data?
- Why did we change `get_project_or_404`, and not each of the six routes?
- Why does `store.py` take the user as an argument, and not use `current_user` itself?
- Why do ownership failures give a `404` and not a `403`?
- Why is `add_tag_to_task` safer than `add_tag(task, tag)`?
- What does it mean for security code to "fail closed"?
- Why isn't using random ids a fix?

## What's next

Authentication and ownership are done, and they're the hard part. In the last lesson of
the module, you'll check your work against the common mistakes (forgetting to scope one
route, trusting `next`, leaving the secret key in the code), walk through the whole
app one more time, review your own pull request, and tag `checkpoint-07`.

| [← Previous: Lesson 04](04-protecting-routes.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
