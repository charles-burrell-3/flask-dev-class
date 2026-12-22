| [← Previous: Lesson 06](06-migrations-with-flask-migrate.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-review.md) |
|:-------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 06: SQLAlchemy and Migrations
## Lesson 07: Wiring CRUD to the database

## What you'll learn

This is the lesson the whole module has been heading for. You have models,
relationships, tags, a seed script and migrations. Now you'll make TaskTrail itself
use them, so that every project and task you create, edit or delete is saved in the
database, and still there after you stop the app and start it again.

Back in Module 4 you put every piece of code that touches data into one file,
`store.py`, and said it would pay off in Module 6. It does. Most of the work is
**rewriting `store.py`**. The routes and templates need only small changes, because
they never knew where the data came from.

By the end of this lesson you'll be able to:

- Rewrite a data layer to use the session instead of lists
- Look up a row, and give a 404 when it doesn't exist, with `db.get_or_404`
- Keep the "look it up inside its owner" rule, using a database query
- Commit safely, and roll back when something goes wrong
- Change the routes and templates from dictionaries to objects
- Prove that your data survives a restart

There's nothing new to install. Make sure you're on your `module-06-part2` branch,
and that your database is up to date (`make upgrade`) and loaded (`make seed`).

## The plan

Here's what changes, and what doesn't:

| File                            | What happens                                                                                   |
|---------------------------------|------------------------------------------------------------------------------------------------|
| `store.py`                      | **Rewritten.** Same job, same function names, but it uses the database                         |
| `__init__.py`                   | Small changes: new imports, two helper functions, and `project["name"]` becomes `project.name` |
| `_macros.html`                  | One word: `task.due` becomes `task.due_date`                                                   |
| `forms.py`, the other templates | **Unchanged**                                                                                  |
| `sample_data.py`                | No longer used by the app. Only the seed script reads it now                                   |

## Step 1: rewrite `store.py`

Open `src/tasktrail/store.py`, and **replace its whole contents** with this:

```python
from sqlalchemy import func, select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import selectinload

from .models import Project, Task, db


def _save():
    """Commit the session. If it fails, undo everything and re-raise."""
    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise


def list_projects():
    """All the projects, oldest first, with their tasks loaded."""
    stmt = select(Project).options(selectinload(Project.tasks)).order_by(Project.id)
    return db.session.scalars(stmt).all()


def add_project(name, description):
    project = Project(name=name, description=description)
    db.session.add(project)
    _save()
    return project


def update_project(project, name, description):
    project.name = name
    project.description = description
    _save()


def delete_project(project):
    db.session.delete(project)  # the cascade deletes its tasks too
    _save()


def add_task(project, title, status, priority, due):
    task = Task(title=title, status=status, priority=priority, due_date=due)
    project.tasks.append(task)
    _save()
    return task


def update_task(task, title, status, priority, due):
    task.title = title
    task.priority = priority
    task.due_date = due

    # Keep completed_at in step with the status.
    if status == "done" and task.status != "done":
        task.completed_at = func.now()
    elif status != "done":
        task.completed_at = None
    task.status = status

    _save()


def delete_task(project, task):
    project.tasks.remove(task)  # "delete-orphan" deletes it from the database
    _save()
```

Compare it with the old version. The function names are the same (apart from the
new `list_projects`, and the missing `find_task`, which we'll replace in a moment),
and so are their arguments. That's why the routes will barely change.

A few things deserve a closer look:

- **`_save()`** is the one place where we commit. It tries `db.session.commit()`,
  and if the database refuses (a constraint fails, or the file is locked), it calls
  `rollback()`, as you learned in Lesson 6.3, and then **re-raises** the error. The
  rollback leaves the session usable, and the re-raise means you don't hide a
  problem. (Flask will show a 500 error page. Later in the course we'll make that
  one friendlier.) Having a single `_save()` means no commit anywhere can forget the
  rollback.
- **`list_projects()`** uses `selectinload(Project.tasks)`, from Lesson 6.4. The
  projects page shows every project's task count and progress, so it touches
  `project.tasks` in a loop, which is exactly the N+1 case.
- **`add_task`** doesn't set `project_id`. It appends to `project.tasks`, and
  SQLAlchemy does the rest.
- **`update_task`** keeps `completed_at`, the column you added in Lesson 6.6, up to
  date. When a task *becomes* done, it's stamped with the database's current time
  (`func.now()`, the same clock as `created_at`). When it's moved back out of done,
  it's cleared.
- **`delete_task`** removes the task from the project's list, and the `delete-orphan`
  cascade does the deleting.
- Nothing in this file knows about Flask, requests or forms. It only knows about the
  models and the session. That separation is what made this swap easy.

## Step 2: update the imports in `__init__.py`

Open `src/tasktrail/__init__.py`. Update the imports near the top so that they
include these. Keep your other imports (such as `flash`, `redirect`,
`render_template`, `request` and `url_for`). If `jsonify` or `abort` aren't used
anywhere else, you can remove them:

```python
from datetime import date  # you can delete this line if nothing else uses it

from sqlalchemy import select

from .forms import NewTaskForm, ProjectForm, TaskForm
from .models import Project, Task, db
from .seed import seed
from .store import (
    add_project,
    add_task,
    delete_project,
    delete_task,
    list_projects,
    update_project,
    update_task,
)
```

Two imports are gone: `from .sample_data import PROJECTS`, and `find_task` from
`.store`. The app no longer needs either of them.

## Step 3: the lookup helpers

Find your `get_project_or_404`, `get_task_or_404` and `task_form_data` functions, and
replace all three with these:

```python
def get_project_or_404(project_id):
    return db.get_or_404(Project, project_id)


def get_task_or_404(project, task_id):
    """Find a task *inside this project*, or give a 404."""
    stmt = select(Task).where(Task.id == task_id, Task.project_id == project.id)
    return db.first_or_404(stmt)


def task_form_data(task):
    """Prepare a stored task so a TaskForm can pre-fill itself from it."""
    return {
        "title": task.title,
        "status": task.status,
        "priority": task.priority,
        "due": task.due_date,
    }
```

- **`db.get_or_404(Project, project_id)`** looks the project up by its primary key,
  and, if there isn't one, stops the request with a 404. That's the loop and the
  `abort(404)` from Module 4, in one line.
- **`get_task_or_404`** keeps the rule from Lesson 4.5: look the task up *inside its
  project*. The `where` has **two** conditions, the task's id and its `project_id`.
  So `/projects/1/tasks/4/edit` still gives a 404 if task 4 belongs to project 2.
  `db.first_or_404(stmt)` runs the statement, and gives a 404 if there's no row.
  (In Module 7, the same idea will stop one user from reaching another user's data,
  with one more condition.)
- **`task_form_data`** is simpler than before, and doesn't need to convert dates,
  because `due_date` is already a real `date`. It's still needed because the form's
  field is called `due`, and the model's column is `due_date`, and a form can only
  pre-fill from attributes with the *same* name.

## Step 4: update the routes

Now go through your routes one at a time. The changes are small, and mostly the same
two things: dictionary lookups become attributes (`project["name"]` becomes
`project.name`), and the project list comes from `list_projects()`.

**The project list:**

```python
@app.route("/projects")
def project_list():
    return render_template("projects.html", projects=list_projects())
```

**The project page** doesn't change, as it already uses the helper:

```python
@app.route("/projects/<int:project_id>")
def project_detail(project_id):
    project = get_project_or_404(project_id)
    return render_template("project_detail.html", project=project)
```

**Creating:**

```python
@app.route("/projects/new", methods=["GET", "POST"])
def project_new():
    form = ProjectForm()

    if form.validate_on_submit():
        project = add_project(form.name.data, form.description.data)
        flash(f'Project "{project.name}" was created.', "success")
        return redirect(url_for("project_detail", project_id=project.id))

    return render_template(
        "project_form.html",
        form=form,
        heading="New project",
        cancel_url=url_for("project_list"),
    )


@app.route("/projects/<int:project_id>/tasks/new", methods=["GET", "POST"])
def task_new(project_id):
    project = get_project_or_404(project_id)
    form = NewTaskForm()

    if form.validate_on_submit():
        task = add_task(
            project,
            form.title.data,
            form.status.data,
            form.priority.data,
            form.due.data,
        )
        flash(f'Task "{task.title}" was added.', "success")
        return redirect(url_for("project_detail", project_id=project.id))

    return render_template(
        "task_form.html",
        form=form,
        project=project,
        heading="New task",
        cancel_url=url_for("project_detail", project_id=project.id),
    )
```

**Editing.** The project form can now pre-fill from the object itself. Remember
Lesson 4.5, where we promised that `obj=` would be the one to use in Module 6? This
is that moment, because `Project` has attributes called `name` and `description`, the
same as the form's fields:

```python
@app.route("/projects/<int:project_id>/edit", methods=["GET", "POST"])
def project_edit(project_id):
    project = get_project_or_404(project_id)
    form = ProjectForm(obj=project)
    form.submit.label.text = "Save changes"

    if form.validate_on_submit():
        update_project(project, form.name.data, form.description.data)
        flash(f'Project "{project.name}" was updated.', "success")
        return redirect(url_for("project_detail", project_id=project.id))

    return render_template(
        "project_form.html",
        form=form,
        heading="Edit project",
        cancel_url=url_for("project_detail", project_id=project.id),
    )


@app.route(
    "/projects/<int:project_id>/tasks/<int:task_id>/edit",
    methods=["GET", "POST"],
)
def task_edit(project_id, task_id):
    project = get_project_or_404(project_id)
    task = get_task_or_404(project, task_id)
    form = TaskForm(data=task_form_data(task))
    form.submit.label.text = "Save changes"

    if form.validate_on_submit():
        update_task(
            task,
            form.title.data,
            form.status.data,
            form.priority.data,
            form.due.data,
        )
        flash(f'Task "{task.title}" was updated.', "success")
        return redirect(url_for("project_detail", project_id=project.id))

    return render_template(
        "task_form.html",
        form=form,
        project=project,
        heading="Edit task",
        cancel_url=url_for("project_detail", project_id=project.id),
    )
```

**Deleting.** There's one new detail here. Notice that we save the name in a variable
*before* we delete:

```python
@app.route("/projects/<int:project_id>/delete", methods=["GET", "POST"])
def project_delete(project_id):
    project = get_project_or_404(project_id)

    if request.method == "POST":
        name = project.name  # grab it now, while the object still exists
        delete_project(project)
        flash(f'Project "{name}" was deleted.', "success")
        return redirect(url_for("project_list"))

    return render_template(
        "confirm_delete.html",
        what=f'the project "{project.name}"',
        detail=f"This will also delete its {len(project.tasks)} task(s).",
        cancel_url=url_for("project_detail", project_id=project.id),
    )


@app.route(
    "/projects/<int:project_id>/tasks/<int:task_id>/delete",
    methods=["GET", "POST"],
)
def task_delete(project_id, task_id):
    project = get_project_or_404(project_id)
    task = get_task_or_404(project, task_id)

    if request.method == "POST":
        title = task.title
        delete_task(project, task)
        flash(f'Task "{title}" was deleted.', "success")
        return redirect(url_for("project_detail", project_id=project.id))

    return render_template(
        "confirm_delete.html",
        what=f'the task "{task.title}"',
        detail="",
        cancel_url=url_for("project_detail", project_id=project.id),
    )
```

Why the `name = project.name` line? After you delete an object and commit, it's no
longer attached to the session, and reading its attributes can fail. Keeping what you
need in a plain variable first avoids the problem. (In the Module 4 version it
didn't matter, since a dictionary doesn't disappear when you remove it from a list.)

Leave the rest of the file as it is. That includes `home`, `about`, the seed command
from Lesson 6.3, and the error handlers.

## Step 5: one word in the templates

Open `src/tasktrail/templates/_macros.html`. In the `task_row` macro, the due date
cell reads `task.due`. The attribute is now called `due_date`, so change that cell to:

```html
    <td>{{ task.due_date or "—" }}</td>
```

A `date` prints as `2026-12-08`, so it looks the same as before, and a task with no
due date (`None`) still shows the dash. Every other template already uses
`project.name`, `project.tasks`, `task.status` and so on. Jinja doesn't care whether
`project` is a dictionary or an object, which is why nothing else changes. Search your
templates for any other `.due` that's left over (`task.due`, not `task.due_date`):

**macOS (Terminal):**

```bash
grep -rn "\.due\b" src/tasktrail/templates
```

**Windows (PowerShell):**

```powershell
Select-String -Path src/tasktrail/templates/*.html -Pattern "\.due\b"
```

The form template `task_form.html` uses `form.due`, which is the *form's* field and
is correct. Leave that alone. You're looking for a `task.due`.

## Step 6: run it, and watch the terminal

Make sure the database is built and loaded, and start the app:

```
make upgrade
make seed
uv run flask --app tasktrail run --debug --port 8000
```

Open <http://localhost:8000/projects>. It should look exactly as it did at the end of
Module 4: the same three projects, with progress bars. Look at the terminal where the
app is running. Because the SQL echo is still on, you'll see what that one page
cost: a `SELECT` for the projects, and one more `SELECT` for *all* their tasks
together (the `selectinload` from Lesson 6.4). Two queries. Now visit one project's
page, and see what that does.

## Test everything

Work through your Module 4 walk-through again, but this time with a database
underneath. After each step, you can confirm it from outside with `sqlite3`:

1. **Create a project** called "Garden". Check the message, then run
   `sqlite3 instance/tasktrail.db "SELECT id, name FROM projects;"` and find it.
2. **Add three tasks** with different statuses, priorities and dates. Leave one due
   date blank. Check the `INSERT` in the terminal.
3. **Edit the project's description**, and a task's status. Look for the `UPDATE`.
4. **Mark a task done**, then check its `completed_at` in `sqlite3`:
   `sqlite3 instance/tasktrail.db "SELECT title, status, completed_at FROM tasks;"`.
   It should have a timestamp. Edit it back to `todo`, and check again. It should be
   empty.
5. **Delete a task**, and then delete a whole project with tasks. In `sqlite3`, check
   that the tasks went too, and that the `task_tags` rows are gone, too.
6. **Errors.** Submit an empty project name, an 81-character one, and a past due date
   on a new task. They should be refused by the forms, exactly as before, and nothing
   should reach the database.
7. **Missing things.** Visit `/projects/99`, `/projects/99/edit` and
   `/projects/1/tasks/99/edit`. All should give your 404 page. Try editing a task
   through the wrong project's address. That should 404, too.
8. **The forged request.** Open your `evil.html`, and click its button. You should
   still get **Bad Request**.
9. **The big one: restart.** Stop the app with `Ctrl+C`, and start it again. Visit
   `/projects`. **Everything you created is still there.** This is what the whole
   module was for.
10. **Reset.** Run `make seed`, and refresh. The sample data comes back, and your
    experiments are gone.

## Try it

1. Rewrite `store.py`, update `__init__.py` and `_macros.html`, and run every test.
2. Look at the terminal while you click around. Which pages run the most queries?
   Is there any N+1 left?
3. Break something on purpose: remove `selectinload` from `list_projects()`, reload
   `/projects`, and count the queries. Then put it back.
4. Temporarily make `_save()` skip the `commit()`. What happens to your data? (Check
   after a restart.) Put it back.
5. Search your code for `["`, to find any dictionary-style lookups that are left over,
   such as `project["name"]`.
6. Make the project page show each task's tags, using the relationship from
   Lesson 6.5: in `task_row`, add `{% for tag in task.tags %}` and a small badge. (Stretch
   goal. Be careful of N+1, and add `selectinload` to the statement if you do.)
7. Commit your work:

   ```
   git add .
   git commit -m "Use the database for all projects and tasks"
   ```

## If something goes wrong

| What you see                                                                                     | What it probably means                                                       | What to do                                                                                        |
|--------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| `TypeError: 'Project' object is not subscriptable`                                               | A leftover dictionary lookup such as `project["name"]`                       | Change it to `project.name`. Search for `["` in `__init__.py`                                     |
| `TypeError: 'Task' object is not subscriptable`                                                  | The same, for a task                                                         | `task["title"]` becomes `task.title`                                                              |
| `jinja2.exceptions.UndefinedError: 'app.models.Task object' has no attribute 'due'` (or similar) | A template still says `task.due`                                             | Change it to `task.due_date`                                                                      |
| Due dates show nothing, or `—` for every task                                                    | The macro still says `task.due`. Jinja shows nothing for a missing attribute | Use `task.due_date`, in `_macros.html`                                                            |
| `ImportError: cannot import name 'find_task'` (or `PROJECTS`)                                    | An old import is left in `__init__.py`                                       | Remove it, and import from the new `store.py` as shown                                            |
| `sqlalchemy.exc.OperationalError: no such table: projects`                                       | The database hasn't been built                                               | Run `make upgrade`, then `make seed`                                                              |
| The pages are empty                                                                              | The tables exist but have no data                                            | Run `make seed`                                                                                   |
| `DetachedInstanceError` after a delete                                                           | You used the object after deleting it                                        | Save the name in a variable first, as in the delete routes                                        |
| `PendingRollbackError`                                                                           | An earlier error left the session broken, and the rollback didn't happen     | Use `_save()` for every commit, so it rolls back on failure                                       |
| `AttributeError: 'NoneType' object has no attribute ...`                                         | A lookup returned `None`                                                     | Use `get_project_or_404` and `get_task_or_404`, which give a 404 instead                          |
| The edit form's description shows `None`                                                         | The form is filling from a `None` value in an old way                        | Use `ProjectForm(obj=project)`. A `None` description shows as empty                               |
| The task form isn't pre-filled with the date                                                     | `task_form_data` is wrong, or the form isn't given it                        | Check `TaskForm(data=task_form_data(task))`, and that it returns `"due": task.due_date`           |
| A task marked done has no `completed_at`                                                         | `update_task` isn't setting it                                               | Check the `if status == "done" and task.status != "done"` lines run before `task.status = status` |
| `sqlalchemy.exc.IntegrityError` on save                                                          | The database refused the data                                                | Read the last line. Check what the form allowed against the constraints                           |
| `sqlite3.OperationalError: database is locked`                                                   | Another program has the database open for writing                            | Close any `sqlite3` shell that's mid-transaction, and try again                                   |
| After a restart, the data is gone                                                                | Something is rebuilding the database, such as `seed` running at startup      | Check that `seed()` is only called by the `flask seed` command                                    |
| The app works but there are lots of `SELECT` lines per page                                      | The N+1 problem                                                              | Add `selectinload` where a loop touches a relationship                                            |

## Check yourself

- Why was it a good idea to keep all the data code in `store.py` from Module 4?
- What does `db.get_or_404` do, and why is it better than a loop with `abort(404)`?
- How does `get_task_or_404` make sure a task belongs to the project in the address?
- What does `_save()` do when a commit fails, and why does it re-raise the error?
- Why does `list_projects()` use `selectinload`?
- Why do we save `project.name` in a variable before deleting the project?
- What's the difference between `ProjectForm(obj=project)` and
  `TaskForm(data=task_form_data(task))`? Why do we use each?
- How did you prove that the data is really saved?

## What's next

TaskTrail now keeps its data. In the last lesson of the module, you'll finish
properly: tidy up, test it from top to bottom, review your work as a pull request,
and merge it. You'll tag `checkpoint-06`, and update your README for everything
you've built.

| [← Previous: Lesson 06](06-migrations-with-flask-migrate.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-review.md) |
|:-------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
