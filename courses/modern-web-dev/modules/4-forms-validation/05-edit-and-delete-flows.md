| [← Previous: Lesson 04](04-post-redirect-get-flash-messages-and-saving-data.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:--------------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 04: Forms and Validation
## Lesson 05: Edit and delete flows

## What you'll learn

You can create projects and tasks. Now let's finish the set. People make
typos, plans change, and things get finished or abandoned, so a real app
needs to let them **edit** and **delete** what they've made. Together with
create and view, that's the classic four operations that nearly every web
app is built around, often called **CRUD**: Create, Read, Update, Delete.

By the end of this lesson you'll be able to:

- Pre-fill a form with existing data
- Reuse one form and template for both creating and editing
- Delete things safely: with POST, behind a confirmation step
- Protect every POST request in your app with `CSRFProtect`
- Return a 404 for things that don't exist, or don't belong where the URL
  says they do

There's nothing new to install.

## Plan of attack

This lesson has more moving parts than the last ones, so here's the map. You
will:

1. Teach `store.py` how to update and delete.
2. Turn on app-wide CSRF protection.
3. Add routes for editing and deleting projects and tasks.
4. Update the form templates so they work for both new and edit, and add a
   confirmation page.
5. Add Edit and Delete buttons to the pages.

Work through them in order, and test at the end.

## Step 1: update and delete in `store.py`

Open `src/tasktrail/store.py`. Replace its whole contents with this version.
It keeps everything from last lesson, and adds the new functions:

```python
from .sample_data import PROJECTS


def _next_id(items):
    """Return one more than the biggest id in items (or 1 if it's empty)."""
    return max((item["id"] for item in items), default=0) + 1


def _due_text(due):
    """Turn a date (or None) into the text we store."""
    return due.isoformat() if due else ""


def add_project(name, description):
    project = {
        "id": _next_id(PROJECTS),
        "name": name,
        "description": description,
        "tasks": [],
    }
    PROJECTS.append(project)
    return project


def update_project(project, name, description):
    project["name"] = name
    project["description"] = description


def delete_project(project):
    PROJECTS.remove(project)


def find_task(project, task_id):
    """Find a task inside this project, or return None."""
    for task in project["tasks"]:
        if task["id"] == task_id:
            return task
    return None


def add_task(project, title, status, priority, due):
    all_tasks = [task for p in PROJECTS for task in p["tasks"]]
    task = {
        "id": _next_id(all_tasks),
        "title": title,
        "status": status,
        "priority": priority,
        "due": _due_text(due),
    }
    project["tasks"].append(task)
    return task


def update_task(task, title, status, priority, due):
    task["title"] = title
    task["status"] = status
    task["priority"] = priority
    task["due"] = _due_text(due)


def delete_task(project, task):
    project["tasks"].remove(task)
```

What's new:

- `update_project` and `update_task` change an existing dictionary in place.
- `delete_project` and `delete_task` use the list's `.remove(...)` method,
  which takes out the matching item.
- `find_task(project, task_id)` looks for a task **inside one project**. If
  it isn't there, it returns `None`. That detail matters. We'll come back to
  it in a moment.
- We tidied the date conversion into one helper, `_due_text`, so adding and
  updating a task share it.

## Step 2: protect every POST with `CSRFProtect`

Your forms built with Flask-WTF check their own CSRF token. But the delete
buttons we're about to build will be plain HTML forms, with no form class
behind them. We still need to protect them, because a forged "delete"
request is every bit as dangerous as a forged "create".

Flask-WTF has a switch for this. It checks **every** POST request in the app
for a valid CSRF token, no matter how the form was built. Open
`src/tasktrail/__init__.py`. Add this import with the others at the top:

```python
from flask_wtf.csrf import CSRFProtect
```

Then, right after the line that sets `SECRET_KEY`, add:

```python
csrf = CSRFProtect(app)
```

Two consequences:

- Any POST without a valid token is rejected immediately, with a plain
  **400 Bad Request** page, before your route even runs.
- A `csrf_token()` function becomes available in every template, so hand-written
  forms can include the token too.

## Step 3: the routes

Still in `__init__.py`, update the import lines near the top so they
include everything the new routes need. They should end up like this (keep
any other imports you have):

```python
from datetime import date

from flask import (
    Flask,
    abort,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)
from flask_wtf.csrf import CSRFProtect

from .forms import NewTaskForm, ProjectForm, TaskForm
from .sample_data import PROJECTS
from .store import (
    add_project,
    add_task,
    delete_project,
    delete_task,
    find_task,
    update_project,
    update_task,
)
```

Now add two helper functions next to your existing `get_project_or_404`:

```python
def get_task_or_404(project, task_id):
    task = find_task(project, task_id)
    if task is None:
        abort(404)
    return task


def task_form_data(task):
    """Prepare a stored task so a TaskForm can pre-fill itself from it."""
    data = dict(task)
    data["due"] = date.fromisoformat(task["due"]) if task["due"] else None
    return data
```

`get_task_or_404` is the sibling of `get_project_or_404`. Look at how we use
it, which is to find the task *inside the project from the URL*. That means
`/projects/1/tasks/5/edit` only works if task 5 really belongs to project
1. If it belongs to a different project, you get a 404, as though it doesn't
exist. Looking things up *within their owner* is a habit worth building now.
In Module 7, when different users own different projects, it will be what
stops one user from reading or changing another's data.

`task_form_data` solves a small mismatch. We store the due date as text
(`"2026-12-08"`), but a `DateField` wants a real `date` to display. So the
helper makes a copy of the task, and converts the text back into a `date`
(or `None` if there isn't one). `date.fromisoformat(...)` is the reverse of
the `.isoformat()` we used to save it.

Now the routes. First, **replace** `project_new` and `task_new` with these
versions. They're the same as before, except they also pass a `heading` and a
`cancel_url` to the template, since we're about to share templates with the
edit pages:

```python
@app.route("/projects/new", methods=["GET", "POST"])
def project_new():
    form = ProjectForm()

    if form.validate_on_submit():
        project = add_project(form.name.data, form.description.data)
        flash(f'Project "{project["name"]}" was created.', "success")
        return redirect(url_for("project_detail", project_id=project["id"]))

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
        flash(f'Task "{task["title"]}" was added.', "success")
        return redirect(url_for("project_detail", project_id=project["id"]))

    return render_template(
        "task_form.html",
        form=form,
        project=project,
        heading="New task",
        cancel_url=url_for("project_detail", project_id=project["id"]),
    )
```

Next, the **edit** routes. Add these below them:

```python
@app.route("/projects/<int:project_id>/edit", methods=["GET", "POST"])
def project_edit(project_id):
    project = get_project_or_404(project_id)
    form = ProjectForm(data=project)
    form.submit.label.text = "Save changes"

    if form.validate_on_submit():
        update_project(project, form.name.data, form.description.data)
        flash(f'Project "{project["name"]}" was updated.', "success")
        return redirect(url_for("project_detail", project_id=project["id"]))

    return render_template(
        "project_form.html",
        form=form,
        heading="Edit project",
        cancel_url=url_for("project_detail", project_id=project["id"]),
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
        flash(f'Task "{task["title"]}" was updated.', "success")
        return redirect(url_for("project_detail", project_id=project["id"]))

    return render_template(
        "task_form.html",
        form=form,
        project=project,
        heading="Edit task",
        cancel_url=url_for("project_detail", project_id=project["id"]),
    )
```

The new idea is pre-filling. `ProjectForm(data=project)` hands the form a
dictionary of starting values, and the form uses them to fill its fields.
On a normal visit (GET), you see the form pre-filled with the project's
current name and description. When the user submits, whatever they typed
takes priority over those starting values, so their changes are what get
validated and saved. If validation fails, the form redisplays their
changes, with the errors, not the old data.

(You'll sometimes see forms pre-filled with `obj=` instead of `data=`. `obj=`
reads *attributes* of an object. Our projects are plain dictionaries, so we use
`data=`. In Module 6, when projects become database objects, `obj=` will be
the one to use.)

Two other details:

- `form.submit.label.text = "Save changes"` changes the button's words for
  this page. The same form class says "Create project" by default, and we
  override it for editing.
- `task_edit` uses `TaskForm`, **not** `NewTaskForm`. That's why we split
  them in Lesson 4.3. Editing a task that's overdue doesn't trip the
  "no past dates" rule, because that rule only exists on `NewTaskForm`.

Finally, the **delete** routes:

```python
@app.route("/projects/<int:project_id>/delete", methods=["GET", "POST"])
def project_delete(project_id):
    project = get_project_or_404(project_id)

    if request.method == "POST":
        delete_project(project)
        flash(f'Project "{project["name"]}" was deleted.', "success")
        return redirect(url_for("project_list"))

    return render_template(
        "confirm_delete.html",
        what=f'the project "{project["name"]}"',
        detail=f"This will also delete its {len(project['tasks'])} task(s).",
        cancel_url=url_for("project_detail", project_id=project["id"]),
    )


@app.route(
    "/projects/<int:project_id>/tasks/<int:task_id>/delete",
    methods=["GET", "POST"],
)
def task_delete(project_id, task_id):
    project = get_project_or_404(project_id)
    task = get_task_or_404(project, task_id)

    if request.method == "POST":
        delete_task(project, task)
        flash(f'Task "{task["title"]}" was deleted.', "success")
        return redirect(url_for("project_detail", project_id=project["id"]))

    return render_template(
        "confirm_delete.html",
        what=f'the task "{task["title"]}"',
        detail="",
        cancel_url=url_for("project_detail", project_id=project["id"]),
    )
```

These do two jobs in one route, depending on the method:

- A **GET** shows a confirmation page: "Are you sure?" It deletes nothing.
- A **POST**, which only happens when someone presses the confirm button,
  does the deleting, flashes a message, and redirects.

The rule being followed is: **never change data in response to a GET.**
Browsers, search-engine crawlers and link-preview tools all follow links
automatically. If a link like `/projects/1/delete` deleted things when
visited, any of them could wipe your data just by looking. Deleting only on
a protected POST, with a confirmation step in between, avoids that (and
guards against misclicks, too).

## Step 4: the templates

**The form templates.** Both need to show a variable heading, and a
variable "Cancel" link. Open `src/tasktrail/templates/project_form.html` and
make these three changes:

- Change the title block to:

  ```html
  {% block title %}{{ heading }} | TaskTrail{% endblock %}
  ```

- Change the heading line to:

  ```html
  <h1 class="mb-4">{{ heading }}</h1>
  ```

- Change the Cancel link's `href`, so the link reads:

  ```html
  <a class="btn btn-outline-secondary" href="{{ cancel_url }}">Cancel</a>
  ```

Open `src/tasktrail/templates/task_form.html` and make the same three
changes. In this one, the heading is the line
`<h1 class="mb-1">New task</h1>`, which should become
`<h1 class="mb-1">{{ heading }}</h1>`. The line below it,
`in {{ project.name }}`, stays as it is.

**The confirmation page.** Create
`src/tasktrail/templates/confirm_delete.html`:

```html
{% extends "base.html" %}

{% block title %}Confirm delete | TaskTrail{% endblock %}

{% block content %}
  <h1 class="mb-3">Are you sure?</h1>

  <p>You're about to delete {{ what }}. {{ detail }}</p>
  <p class="fw-bold">This can't be undone.</p>

  <form method="post">
    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
    <button type="submit" class="btn btn-danger">Yes, delete it</button>
    <a class="btn btn-outline-secondary" href="{{ cancel_url }}">Cancel</a>
  </form>
{% endblock %}
```

The hidden `csrf_token` field is how this plain form passes the CSRF check
that `CSRFProtect` runs on every POST. `csrf_token()` is the function that
`CSRFProtect` made available in step 2. Without that line, the delete would be
rejected with a 400.

Because `what` includes names the user typed, Jinja's autoescaping protects
you here too. A project named `<script>` would show as plain text.

## Step 5: Edit and Delete buttons

**On the project page.** Open `src/tasktrail/templates/project_detail.html`.
Find the heading block we added in Lesson 4.3, which looks like this:

```html
<div class="d-flex justify-content-between align-items-center mb-2">
  <h1 class="mb-0">{{ project.name }}</h1>
  <a class="btn btn-primary"
     href="{{ url_for('task_new', project_id=project.id) }}">Add task</a>
</div>
```

Replace that whole block with:

```html
<div class="d-flex justify-content-between align-items-center mb-2">
  <h1 class="mb-0">{{ project.name }}</h1>
  <div class="d-flex gap-2">
    <a class="btn btn-primary"
       href="{{ url_for('task_new', project_id=project.id) }}">Add task</a>
    <a class="btn btn-outline-secondary"
       href="{{ url_for('project_edit', project_id=project.id) }}">Edit</a>
    <a class="btn btn-outline-danger"
       href="{{ url_for('project_delete', project_id=project.id) }}">Delete</a>
  </div>
</div>
```

The three buttons are now grouped on the right, with `gap-2` spacing them out.

**On each task row.** In the same file, make two small changes. First, add an
empty header cell to the table, so there's a column for the buttons. Change the
header row to:

```html
<tr><th>Task</th><th>Status</th><th>Priority</th><th>Due</th><th></th></tr>
```

Then change the call inside the loop so it also passes the project:

```html
{{ task_row(task, project) }}
```

Now open `src/tasktrail/templates/_macros.html` and update the `task_row`
macro. The first line changes to take the extra argument, and a new cell is
added at the end of the row. The whole macro should now look like this:

```html
{% macro task_row(task, project) %}
  <tr>
    <td class="{{ 'task-done' if task.status == 'done' else '' }}">
      {{ task.title }}
    </td>
    <td>{{ status_badge(task.status) }}</td>
    <td>{{ task.priority }}</td>
    <td>{{ task.due or "—" }}</td>
    <td class="text-end">
      <a class="btn btn-sm btn-outline-secondary"
         href="{{ url_for('task_edit', project_id=project.id, task_id=task.id) }}">Edit</a>
      <a class="btn btn-sm btn-outline-danger"
         href="{{ url_for('task_delete', project_id=project.id, task_id=task.id) }}">Delete</a>
    </td>
  </tr>
{% endmacro %}
```

(Leave the `status_badge` macro above it as it is.)

## Test everything

Work through each of these, and check the flash message each time:

1. **Edit a project.** On a project page, click **Edit**. The form should
   be **pre-filled**. Change the name and save. You're redirected to the
   project, with a green message, and the new name shows.
2. **Edit with an error.** Edit a project, clear the name and save. You get
   the "Please give your project a name" error, and nothing changes.
3. **Edit a task.** Click **Edit** on a task. Check the status drop-down and
   priority are already set, and the due date is filled in. Change something
   and save.
4. **Edit an overdue task.** Edit a task whose due date is in the past (the
   sample data has some). Change the title and save. It should work, since
   editing uses `TaskForm`. Then try *creating* a new task with a past date
   and confirm it's still refused.
5. **Delete a task.** Click **Delete** on a task. You see "Are you sure?",
   and the task is still there if you go back. Confirm, and it's gone, with a
   message.
6. **Cancel.** Start deleting something, then click **Cancel**. Nothing is
   deleted.
7. **Delete a project.** Delete a project that has tasks. The page warns how
   many tasks go with it. Confirm, and you're back at the list.
8. **Missing things.** Visit `/projects/99/edit` and `/projects/1/tasks/99/edit`.
   Both should give your 404 page. Now find a task that belongs to project 2,
   and try to edit it through project 1's address, such as
   `/projects/1/tasks/4/edit`. It should also 404.
9. **The forged request.** Open your `evil.html` from earlier, and click its
   button. Since `CSRFProtect` is on, you should now get a plain
   **Bad Request** page, and nothing is created. (The page's wording is
   plain, since Flask-WTF's default error page is minimal.)

## Try it

1. Complete every step above, and run the tests.
2. Visit `/projects/1/delete` directly in the address bar. Nothing is deleted.
   Why not? What would be dangerous about a version where it did delete?
3. Remove the hidden `csrf_token` line from `confirm_delete.html`, and try to
   confirm a delete. What do you get? Put the line back.
4. Make the "Yes, delete it" button feel safer, such as adding a short line
   of text saying how many tasks will be removed for a task's parent project.
   (Stretch goal.)
5. Commit your work:

   ```
   git add src
   git commit -m "Add edit and delete for projects and tasks"
   ```

## If something goes wrong

| What you see                                                                    | What it probably means                                                                  | What to do                                                                                                                    |
|---------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| `ImportError` or `NameError` for `TaskForm`, `date`, `delete_project` and so on | A missing import                                                                        | Compare your imports with the block in Step 3                                                                                 |
| `BuildError: Could not build url for endpoint 'task_edit'`                      | A route is missing or misnamed, or `url_for` is missing an argument                     | Check the function names, and that links pass both `project_id` and `task_id`                                                 |
| `jinja2.exceptions.UndefinedError: 'heading' is undefined`                      | A route doesn't pass `heading`                                                          | Add `heading=...` and `cancel_url=...` to every route that renders the form templates, including `project_new` and `task_new` |
| `UndefinedError: 'cancel_url' is undefined`                                     | The same                                                                                | The same                                                                                                                      |
| `UndefinedError: 'csrf_token' is undefined`                                     | `CSRFProtect` isn't set up                                                              | Add `from flask_wtf.csrf import CSRFProtect` and `csrf = CSRFProtect(app)` after the `SECRET_KEY` line                        |
| `Bad Request: The CSRF token is missing` when confirming a delete               | The hidden field isn't in the form                                                      | Add `<input type="hidden" name="csrf_token" value="{{ csrf_token() }}">` inside the `<form>`                                  |
| `Bad Request: The CSRF token is missing` on a **normal** form                   | `{{ form.hidden_tag() }}` is missing                                                    | Add it just inside the `<form>`                                                                                               |
| The edit form is empty                                                          | `data=` wasn't passed, or the dictionary keys don't match the field names               | Use `ProjectForm(data=project)`. Field names must be `name` and `description`                                                 |
| The edit form shows today's data again after you changed it and got an error    | The form was rebuilt from the stored data after a failed POST                           | Create the form once, as `form = ProjectForm(data=project)`. WTForms puts the submitted data first                            |
| `AttributeError: 'str' object has no attribute 'strftime'`                      | The task form got the due date as text                                                  | Use `TaskForm(data=task_form_data(task))`, so the date is converted                                                           |
| `ValueError: Invalid isoformat string`                                          | A stored due date isn't in `YYYY-MM-DD` form                                            | Check `sample_data.py` dates, and that `add_task` stores `due.isoformat()`                                                    |
| The Edit and Delete buttons on task rows are missing                            | The macro or its call wasn't updated                                                    | Check the macro's new `<td>`, and that the template calls `task_row(task, project)`                                           |
| `TypeError: task_row() missing 1 required positional argument: 'project'`       | The macro changed but the call didn't                                                   | Update the call to pass `project`                                                                                             |
| `ValueError: list.remove(x): x not in list`                                     | You tried to remove something twice, such as reloading the delete page after confirming | It's harmless. Go back to the project list                                                                                    |
| A task from another project opens in the wrong project                          | `find_task` or the lookup isn't scoped to the project                                   | Check `get_task_or_404(project, task_id)` looks inside `project`                                                              |
| A past due date is refused on **edit**                                          | The edit route uses `NewTaskForm`                                                       | Use `TaskForm` for editing                                                                                                    |

## Check yourself

- What does CRUD stand for, and which letter did this lesson add?
- What does `ProjectForm(data=project)` do, and why do the user's changes win
  over the stored data on submit?
- Why does deleting need a confirmation step and a POST, and not just a link?
- What does `CSRFProtect(app)` do that `hidden_tag()` alone doesn't?
- Why do we look for a task *inside its project* rather than searching every
  task?
- Why is there a separate `NewTaskForm`?

## What's next

You've got a complete set of create, read, update and delete flows, running
on in-memory data. In Lesson 4.6, the last in this module, you'll tidy up,
review your own work, open a pull request, and tag `checkpoint-04`.

| [← Previous: Lesson 04](04-post-redirect-get-flash-messages-and-saving-data.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:--------------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
