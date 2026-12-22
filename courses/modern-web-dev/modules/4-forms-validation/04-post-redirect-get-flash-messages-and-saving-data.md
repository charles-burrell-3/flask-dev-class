| [← Previous: Lesson 03](03-validation.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-edit-and-delete-flows.md) |
|:------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|

# Module 04: Forms and Validation
## Lesson 04: Post/Redirect/Get, flash messages and saving data

## What you'll learn

Your forms check input, but a successful submission still ends in a
throwaway "You submitted" box, and reloading the page sends the data
again. In this lesson you'll fix both. You'll finally *save* projects and
tasks (in memory for now), and you'll learn the pattern every well-behaved
web form follows: **Post/Redirect/Get**.

By the end of this lesson you'll be able to:

- Explain the "refresh problem" and how Post/Redirect/Get solves it
- Redirect after a successful POST
- Show a flash message that survives the redirect
- Save new projects and tasks into your in-memory data
- Explain why the saved data still disappears when the app restarts

There's nothing new to install.

## The refresh problem

Let's start by feeling the problem. Run `make run`, go to `/projects/new`,
and submit a valid project. You land on a page showing the "You submitted"
box. Now press `F5` to reload. The browser warns that it will "resubmit the
form". If you agree, it sends the same POST again.

If our app were saving projects, that reload would **create a duplicate**.
It's the same thing that happens when you refresh an online shop's checkout
page and worry you've been charged twice. Users do it constantly,
especially when a page feels slow.

The cause is simple. After a POST, the page you see *is the answer to a
POST request*. So reloading repeats the POST.

## The fix: Post/Redirect/Get

The solution is a three-step pattern, so common it has a name:

1. **Post:** the browser sends the form (a POST request).
2. **Redirect:** your server does the work, then doesn't show a page. It
   replies with a *redirect*: "go look at this other address instead."
3. **Get:** the browser follows the redirect with a normal GET request, and
   shows the page.

Now the page the user is looking at is the answer to a **GET**, so reloading
just repeats a harmless GET. You saw redirects in Module 2: a 302 response
followed by a second request. Same idea, applied to forms.

The rule: **after a successful POST, always redirect.** After a *failed*
POST (validation errors), don't. You show the form again, with its errors
and what the user typed, directly.

## Flash messages: telling people it worked

There's a catch. After a redirect, the page that appears is a brand new
request. How does it know a project was just created? That's what **flash
messages** are for, and you set them up in Lesson 3.5. You call
`flash("message", "category")` before redirecting, and the next page shows
it once, then it's gone. Our base template already displays them.

## A home for the data

Now we need somewhere to actually save things. Right now your projects live
in the `PROJECTS` list in `sample_data.py`. We'll add to that list, but
rather than scattering that logic through your routes, let's give it a
single home. Create a new file, `src/tasktrail/store.py`:

```python
from .sample_data import PROJECTS


def _next_id(items):
    """Return one more than the biggest id in items (or 1 if it's empty)."""
    return max((item["id"] for item in items), default=0) + 1


def add_project(name, description):
    project = {
        "id": _next_id(PROJECTS),
        "name": name,
        "description": description,
        "tasks": [],
    }
    PROJECTS.append(project)
    return project


def add_task(project, title, status, priority, due):
    all_tasks = [task for p in PROJECTS for task in p["tasks"]]
    task = {
        "id": _next_id(all_tasks),
        "title": title,
        "status": status,
        "priority": priority,
        "due": due.isoformat() if due else "",
    }
    project["tasks"].append(task)
    return task
```

Let's read it:

- `PROJECTS` here is the *same list* that the rest of the app uses. When
  `add_project` does `PROJECTS.append(...)`, every other part of the app
  sees the new project. (This only works because we modify the list. If we
  wrote `PROJECTS = [...]` we'd create a different list, and nothing else
  would notice. Always `append`, never reassign.)
- `_next_id` finds the highest existing id and adds one. The `default=0`
  means that if the list is empty, we start at 1. (The underscore at the
  start of the name is a convention that means "this is for use inside
  this file".)
- `add_task` collects every task from every project, `[task for p in
  PROJECTS for task in p["tasks"]]`, because task ids are unique across all
  projects, not just within one.
- A due date arrives as a Python `date`, or `None` if it was left blank.
  We store it as text like `"2026-12-08"` (that's what `isoformat()` gives),
  matching the sample data, or as an empty string if there's no date.

This file is also a deliberate design choice. All the code that touches the
data now lives in one place, so in Module 6, when we swap the lists for a
real database, the routes barely need to change. Good programmers draw
boundaries like this early.

## Update the routes

Open `src/tasktrail/__init__.py`. First, make sure the imports at the top
include everything we need. You'll want `flash` and `redirect` from Flask, and
the two new functions:

```python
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

from .forms import NewTaskForm, ProjectForm
from .sample_data import PROJECTS
from .store import add_project, add_task
```

(Your first line may look a little different if you've written it with
everything on one line. That's fine. What matters is that all those names are
imported.)

Now replace the `project_new` route with this version, which saves the
project, flashes a message, and redirects:

```python
@app.route("/projects/new", methods=["GET", "POST"])
def project_new():
    form = ProjectForm()

    if form.validate_on_submit():
        project = add_project(form.name.data, form.description.data)
        flash(f'Project "{project["name"]}" was created.', "success")
        return redirect(url_for("project_detail", project_id=project["id"]))

    return render_template("project_form.html", form=form)
```

And replace `task_new`:

```python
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

    return render_template("task_form.html", form=form, project=project)
```

Compare these with the old versions. The shape is the heart of the pattern:

```python
form = SomeForm()
if form.validate_on_submit():
    # 1. do the work (save the data)
    # 2. flash a message
    # 3. redirect
    return redirect(...)
# Otherwise: a GET, or a POST that failed validation. Show the form.
return render_template(...)
```

You'll write this shape again and again, so it's worth getting comfortable
with it. Notice what's gone, too: the `submitted` variable and the
`print` calls. We don't need that scaffolding any more, since the data is
really being saved.

(A small detail: if validation fails, the route reaches the last line and
shows the form again with a normal `200` response, with errors on the
fields. That's expected and fine.)

## Remove the scaffolding from the templates

Both form templates still have the "You submitted" box. Open
`src/tasktrail/templates/project_form.html` and delete this whole block:

```html
  {% if submitted %}
    <div class="alert alert-info">
      <strong>You submitted:</strong>
      <ul class="mb-0">
        {% for key, value in submitted.items() %}
          <li>{{ key }}: {{ value }}</li>
        {% endfor %}
      </ul>
    </div>
  {% endif %}
```

That's everything from `{% if submitted %}` to its matching `{% endif %}`.
Leave the `<h1>` above it and the `<form>` below it. Do exactly the same in
`src/tasktrail/templates/task_form.html`.

## One small tidy: empty due dates

A task with no due date is stored with an empty `due`. Our table would show a
blank cell. Let's make that friendlier. Open
`src/tasktrail/templates/_macros.html`, find this line in the `task_row`
macro:

```html
<td>{{ task.due }}</td>
```

and change it to:

```html
<td>{{ task.due or "—" }}</td>
```

The `or` means "use the due date, but if it's empty, show a dash instead".

## Try it out

Restart nothing, since debug mode reloads for you. Test the whole flow:

1. Go to `/projects` and click **New project**. Submit a **valid** project.
   You should land on the new project's page, with a green "was created"
   message at the top.
2. **Reload the page** (`F5`). There's no resubmit warning, and the flash
   message has gone. You've reloaded a GET.
3. Go back to `/projects`. Your new project is in the list.
4. On the project's page, click **Add task**. Add a task with a title, a
   priority, and a due date. You land back on the project page, with a
   message, and the task is in the table.
5. Add another task with no due date. Its due column shows a dash.
6. Submit a form with an **error** (an empty name, say). The errors show,
   there's no redirect, and nothing is saved.

Now watch what's really happening. Open the developer tools, click the
**Network** tab, and create another project. You'll see two requests:

- a `POST` to `/projects/new` with status **302**, with a `Location` header
  showing where it's sending you, and
- a `GET` for the project page with status **200**.

That's Post/Redirect/Get, in the flesh.

Finally, stop the app (`Ctrl` + `C`) and start it again. Everything you
created is gone. The data lived only in memory, and a restart wipes it. This
is exactly the problem a database solves, and it's why Module 6 is coming.

## A couple of honest limitations

It's worth knowing what this version *doesn't* do, so you don't mistake it
for finished:

- **Data vanishes on restart,** as you just saw.
- **Everyone shares the same data.** There are no users yet, so any
  visitor sees and changes the same projects. Users arrive in Module 7.
- **Ids can be reused.** If you could delete the newest project, its id
  would be given to the next one created. Databases handle this properly.
- **Two visitors at once could clash.** Real servers handle many requests at
  the same time, which plain Python lists aren't designed for. Another
  thing a database fixes.

## Try it

1. Do the full flow above and check each step.
2. Create a project with the name `<b>Hello</b>`. How does the flash message
   display it, and why? (Think back to autoescaping in Module 3.)
3. Add a flash message category of `"warning"` or `"info"` somewhere. For
   example, flash a warning if someone creates a project whose name already
   exists. Check it shows the right colour. (This one is a stretch goal.
   You can remove it afterwards.)
4. Press the browser's **back** button after creating a project. Where do
   you land, and is that sensible?
5. Commit your work:

   ```
   git add src
   git commit -m "Save projects and tasks, with redirect and flash"
   ```

## If something goes wrong

| What you see                                                      | What it probably means                                                            | What to do                                                                                    |
|-------------------------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| `ImportError: cannot import name 'add_project'`                   | `store.py` is missing, misnamed, or in the wrong folder                           | It must be `src/tasktrail/store.py`, with the functions spelled exactly                       |
| `NameError: name 'flash' is not defined` (or `redirect`)          | Missing import                                                                    | Add it to the `from flask import ...` block                                                   |
| The form submits but you stay on the form, with no errors showing | The form failed validation on something you can't see, such as the CSRF token     | Temporarily add `print(form.errors)` after the `if`, and check the terminal                   |
| The new project doesn't appear in the list                        | You reassigned `PROJECTS` somewhere, or the data was saved to a different list    | Use `PROJECTS.append(...)` only. Check `store.py` imports `PROJECTS` from `sample_data`       |
| The flash message doesn't appear                                  | You rendered a page instead of redirecting, or the base template lost its include | Check the route returns `redirect(...)`, and `_flashes.html` is still included in `base.html` |
| The flash message appears twice, or on the wrong page             | You flashed on a request that also got shown immediately                          | Flash only just before a redirect                                                             |
| `jinja2.exceptions.UndefinedError: 'submitted' is undefined`      | A template still refers to `submitted`                                            | Delete the `{% if submitted %}` block from `project_form.html` and `task_form.html`           |
| `BuildError` on the redirect                                      | The `url_for` name or argument is wrong                                           | Use `url_for("project_detail", project_id=project["id"])`                                     |
| `KeyError: 'id'` or `TypeError` inside `_next_id`                 | A sample project or task is missing its `id`                                      | Check every dictionary in `sample_data.py` has an `"id"`                                      |
| `AttributeError: 'NoneType' object has no attribute 'isoformat'`  | The `if due` guard was left off                                                   | Keep `due.isoformat() if due else ""`                                                         |
| Due dates show as `2026-12-08 00:00:00`                           | The date wasn't converted                                                         | Use `due.isoformat()`, which gives just the date                                              |
| After a restart, everything's gone                                | That's how in-memory data works                                                   | Expected for now. A database arrives in Module 6                                              |

## Check yourself

- What goes wrong if a route shows a page directly after a successful POST?
- Can you describe Post/Redirect/Get in three steps?
- Why do you **not** redirect when validation fails?
- How does a flash message get from one request to the next?
- Why does `store.py` use `PROJECTS.append(...)` instead of reassigning the
  list?
- Why is it useful to keep the data-handling code in its own file?
- What happens to your data when the app restarts, and why?

## What's next

You can create projects and tasks now. But a real app needs to let people fix
typos and remove things too. In Lesson 4.5 you'll build **edit** and
**delete**: pre-filling a form with existing data, and deleting safely with
a POST and a confirmation step.

| [← Previous: Lesson 03](03-validation.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-edit-and-delete-flows.md) |
|:------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|
