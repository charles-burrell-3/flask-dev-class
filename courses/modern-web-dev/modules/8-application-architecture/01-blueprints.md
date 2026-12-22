| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-the-application-factory.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------:|

# Module 08: Application Architecture
## Lesson 01: Blueprints

## What you'll learn

Open `src/tasktrail/__init__.py` and scroll. It holds the routes for the home page, the
projects, the tasks and the logins, plus helper functions, error pages, extensions,
and settings. One file doing five jobs. It's already awkward to find things in, and it
will only get worse. A real app has dozens of routes.

Flask's answer is the **blueprint**: a bundle of related routes, defined in its own
file, and plugged into the app. You can think of a blueprint as one chapter of a book,
where the app is the whole book. In this lesson you'll split TaskTrail into four
chapters, `main`, `projects`, `tasks` and `auth`, without changing a single thing
that users can see.

By the end of this lesson you'll be able to:

- Explain what a blueprint is, and why a big app needs them
- Create a blueprint, with a `url_prefix`, and register it
- Explain why endpoint names change (`project_list` becomes `projects.index`)
- Update every `url_for` in your Python and your templates
- Prove that a refactor didn't change your URLs

There's nothing new to install. Make sure you're on your `module-08` branch.

## What a blueprint is

A blueprint is created like this:

```python
bp = Blueprint("projects", __name__, url_prefix="/projects")
```

It takes a **name** (`"projects"`), the module's `__name__` (so Flask can find things),
and an optional **`url_prefix`**, which is put in front of every route in the blueprint.
You then use `@bp.route(...)` where you used to write `@app.route(...)`:

```python
@bp.route("/new")
def new():
    ...
```

With the prefix, that route lives at `/projects/new`. Finally, you **register** the
blueprint with the app, which is the moment its routes are plugged in:

```python
app.register_blueprint(bp)
```

### The catch: endpoint names change

Remember from Lesson 2.3 that `url_for` takes the **name of the function**, such as
`url_for("project_detail", project_id=1)`. That name is called the route's
**endpoint**. Inside a blueprint, the endpoint gets the blueprint's name stuck on the
front: a function `detail` in the `projects` blueprint has the endpoint
`projects.detail`. So after the move, you have to write
`url_for("projects.detail", project_id=1)`.

This is the part that takes effort, since every `url_for` in every template and every
redirect must be updated. But it has a benefit. Two blueprints can both have a function
called `new` without clashing, because `projects.new` and `tasks.new` are different
endpoints.

### Where the templates go

A blueprint can have its own `templates` folder, but we won't use that feature. Our pages
share one base layout, one navbar and one set of macros, so a single `templates` folder
is simpler. Keep all your templates where they are.

## The plan

You'll move your routes in **three small stages**, and test after each one:

| Stage | Blueprint              | Endpoints                     | URL prefix                             |
|-------|------------------------|-------------------------------|----------------------------------------|
| 1     | `main`                 | `home`, `about`               | none                                   |
| 2     | `projects` and `tasks` | the project and task routes   | `/projects` and `/projects/<id>/tasks` |
| 3     | `auth`                 | `register`, `login`, `logout` | none                                   |

Your URLs won't change at all. Only the code's layout, and the endpoint names, do.

## Step 0: get ready

First, make sure you have a clean, committed starting point. If anything goes wrong in
this lesson, you can come back to it:

```
git status
```

It should say `nothing to commit, working tree clean`. If it doesn't, commit your
changes first.

Now take a "before" snapshot. Run:

```
uv run flask --app tasktrail routes --sort rule
```

You'll see a table with three columns: `Endpoint`, `Methods` and `Rule`. Copy it into a
scratch note, or leave the terminal open. At the end you'll check that the **Methods** and
**Rule** columns are exactly the same. Only the **Endpoint** column should have changed.

Then make the package that the blueprints will live in.

**macOS (Terminal):**

```bash
mkdir -p src/tasktrail/blueprints
touch src/tasktrail/blueprints/__init__.py
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force src/tasktrail/blueprints
New-Item -ItemType File -Force src/tasktrail/blueprints/__init__.py
```

The empty `__init__.py` is what makes `blueprints` a package that Python can import from.

## A tool for renaming endpoints

You'll need to rename endpoints in many files, so let's learn the quickest safe way, in
VS Code. Choose **Edit, Replace in Files** (or press `Cmd+Shift+H` on a Mac, `Ctrl+Shift+H`
on Windows). In the panel that opens:

1. Turn on **regular expressions** by clicking the `.*` button.
2. In the **files to include** box, type `src/tasktrail`.
3. Type the **Find** and **Replace** text from the table for the stage you're on.
4. Look through the preview, and then click **Replace All**.

For example, to rename the endpoint `home`, you'd use:

| Find                    | Replace                 |
|-------------------------|-------------------------|
| `url_for\((['"])home\1` | `url_for($1main.home$1` |

That pattern means "`url_for(`, then a quote mark, then `home`, then the *same* quote
mark", and it keeps whichever quote style it found. It looks for `url_for(` on purpose.
A search for plain `home` would also hit the tag called `"home"` in your seed script, and
break it.

After each batch of replacements, run `git diff` to read exactly what changed. It takes a
minute, and it's the best protection you have against a replacement that was too greedy.

## Stage 1: the `main` blueprint

Create `src/tasktrail/blueprints/main.py`:

```python
from flask import Blueprint, render_template

bp = Blueprint("main", __name__)


@bp.route("/")
def home():
    return render_template("home.html")


@bp.route("/about")
def about():
    return render_template("about.html")
```

Compare it with the two routes you're about to remove. Only three things differ: the
`Blueprint(...)` line, `@bp.route` instead of `@app.route`, and the imports, which no
longer include the app. This file doesn't know anything about `app`, and that's what
makes it reusable.

Now open `src/tasktrail/__init__.py`. **Delete** the `home` and `about` route functions
(the two functions, and their `@app.route` lines). Then add this import with your other
imports from your own package, and register the blueprint. Put the `register_blueprint`
line after the extensions are set up:

```python
from .blueprints import main
```

```python
app.register_blueprint(main.bp)
```

Now update every link to those two endpoints. Run these two replacements:

| Find                     | Replace                  |
|--------------------------|--------------------------|
| `url_for\((['"])home\1`  | `url_for($1main.home$1`  |
| `url_for\((['"])about\1` | `url_for($1main.about$1` |

Check with `git diff`. You should see changes in `_navbar.html`, the error pages, and
the `redirect(url_for(...))` in your logout route.

Start the app, and check the home page, the About page, and the navbar links. Visit a
page that doesn't exist, too, so you can see the 404 page's "Go home" button works.

```
git add .
git commit -m "Move home and about into a main blueprint"
```

## Stage 2: the `projects` and `tasks` blueprints

These two go together. A project page links to the "Add task" form, and the task forms
link back to the project, so moving only one leaves broken links.

**The projects blueprint.** Create `src/tasktrail/blueprints/projects.py`:

```python
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import select

from ..forms import ProjectForm
from ..models import Project, db
from ..store import add_project, delete_project, list_projects, update_project

bp = Blueprint("projects", __name__, url_prefix="/projects")


def get_project_or_404(project_id):
    """Find one of the *current user's* projects, or give a 404."""
    stmt = select(Project).where(
        Project.id == project_id,
        Project.user_id == current_user.id,
    )
    return db.first_or_404(stmt)


@bp.route("")
@login_required
def index():
    return render_template("projects.html", projects=list_projects(current_user))


@bp.route("/<int:project_id>")
@login_required
def detail(project_id):
    project = get_project_or_404(project_id)
    return render_template("project_detail.html", project=project)


@bp.route("/new", methods=["GET", "POST"])
@login_required
def new():
    form = ProjectForm()

    if form.validate_on_submit():
        project = add_project(current_user, form.name.data, form.description.data)
        flash(f'Project "{project.name}" was created.', "success")
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template(
        "project_form.html",
        form=form,
        heading="New project",
        cancel_url=url_for("projects.index"),
    )


@bp.route("/<int:project_id>/edit", methods=["GET", "POST"])
@login_required
def edit(project_id):
    project = get_project_or_404(project_id)
    form = ProjectForm(obj=project)
    form.submit.label.text = "Save changes"

    if form.validate_on_submit():
        update_project(project, form.name.data, form.description.data)
        flash(f'Project "{project.name}" was updated.', "success")
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template(
        "project_form.html",
        form=form,
        heading="Edit project",
        cancel_url=url_for("projects.detail", project_id=project.id),
    )


@bp.route("/<int:project_id>/delete", methods=["GET", "POST"])
@login_required
def delete(project_id):
    project = get_project_or_404(project_id)

    if request.method == "POST":
        name = project.name  # grab it now, while the object still exists
        delete_project(project)
        flash(f'Project "{name}" was deleted.', "success")
        return redirect(url_for("projects.index"))

    return render_template(
        "confirm_delete.html",
        what=f'the project "{project.name}"',
        detail=f"This will also delete its {len(project.tasks)} task(s).",
        cancel_url=url_for("projects.detail", project_id=project.id),
    )
```

Look closely at three things:

- **`@bp.route("")`** has an *empty* route. With the prefix, it means exactly `/projects`.
  (If you'd written `"/"`, the address would become `/projects/`, with a trailing slash,
  and your old `/projects` links would break.)
- **The imports start with `..`**. Two dots means "go up one level, to the `tasktrail`
  package", so `..forms` is `tasktrail/forms.py`. The blueprint file is inside the
  `blueprints` folder, one level down.
- **`@login_required` is still directly under `@bp.route`**, in the right order, on
  every route. Moving code is exactly when protection gets dropped by accident. Check
  each one.

**The tasks blueprint.** Create `src/tasktrail/blueprints/tasks.py`:

```python
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from sqlalchemy import select

from ..forms import NewTaskForm, TaskForm
from ..models import Task, db
from ..store import add_task, delete_task, update_task
from .projects import get_project_or_404

bp = Blueprint("tasks", __name__, url_prefix="/projects/<int:project_id>/tasks")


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


@bp.route("/new", methods=["GET", "POST"])
@login_required
def new(project_id):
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
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template(
        "task_form.html",
        form=form,
        project=project,
        heading="New task",
        cancel_url=url_for("projects.detail", project_id=project.id),
    )


@bp.route("/<int:task_id>/edit", methods=["GET", "POST"])
@login_required
def edit(project_id, task_id):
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
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template(
        "task_form.html",
        form=form,
        project=project,
        heading="Edit task",
        cancel_url=url_for("projects.detail", project_id=project.id),
    )


@bp.route("/<int:task_id>/delete", methods=["GET", "POST"])
@login_required
def delete(project_id, task_id):
    project = get_project_or_404(project_id)
    task = get_task_or_404(project, task_id)

    if request.method == "POST":
        title = task.title
        delete_task(project, task)
        flash(f'Task "{title}" was deleted.', "success")
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template(
        "confirm_delete.html",
        what=f'the task "{task.title}"',
        detail="",
        cancel_url=url_for("projects.detail", project_id=project.id),
    )
```

Notice the prefix on this one: `/projects/<int:project_id>/tasks`. It contains a
**variable**, so every route in this blueprint receives `project_id`, and so each function
must take `project_id` as an argument. The routes themselves are short (`/new`,
`/<int:task_id>/edit`), because the long front part is the prefix's job. And the tasks
blueprint **reuses** `get_project_or_404` from `projects.py`, so the ownership check
from Lesson 7.5 still lives in exactly one place.

Now return to `__init__.py`. **Delete** every project and task route, along with the
helper functions `get_project_or_404`, `get_task_or_404` and `task_form_data`. Add the
imports, and register both blueprints:

```python
from .blueprints import main, projects, tasks
```

```python
app.register_blueprint(projects.bp)
app.register_blueprint(tasks.bp)
```

Now rename the endpoints. Run these replacements, in the same way as before:

| Find                              | Replace                       |
|-----------------------------------|-------------------------------|
| `url_for\((['"])project_list\1`   | `url_for($1projects.index$1`  |
| `url_for\((['"])project_detail\1` | `url_for($1projects.detail$1` |
| `url_for\((['"])project_new\1`    | `url_for($1projects.new$1`    |
| `url_for\((['"])project_edit\1`   | `url_for($1projects.edit$1`   |
| `url_for\((['"])project_delete\1` | `url_for($1projects.delete$1` |
| `url_for\((['"])task_new\1`       | `url_for($1tasks.new$1`       |
| `url_for\((['"])task_edit\1`      | `url_for($1tasks.edit$1`      |
| `url_for\((['"])task_delete\1`    | `url_for($1tasks.delete$1`    |

Run `git diff`, and check that the changes are in the templates (`_navbar.html`,
`projects.html`, `project_detail.html`, and so on) and in the login and register routes
that are still in `__init__.py`. (There's a small chance of a miss: a link built some
other way, for example in a `{% set %}`. Hunt for any `url_for(` that still has an old name
in the next step.)

Test thoroughly, because this is the big stage. Log in, and then:

1. Open the project list, a project's page, and use **New project**, **Edit** and
   **Delete** on it.
2. Add, edit and delete a task.
3. Press **Cancel** on every form.
4. Try `/projects/99` and `/projects/1/tasks/99/edit`. You should get your 404 page.
5. Run the **route audit** from Lesson 7.6 (below), which you'll reuse at the end of
   this lesson too.

```
git add .
git commit -m "Move project and task routes into blueprints"
```

## Stage 3: the `auth` blueprint

Create `src/tasktrail/blueprints/auth.py`:

```python
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_user, logout_user

from ..forms import LoginForm, RegistrationForm
from ..security import safe_next_url
from ..store import add_user, find_user_by_email

bp = Blueprint("auth", __name__)


@bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("projects.index"))

    form = RegistrationForm()

    if form.validate_on_submit():
        user = add_user(form.email.data, form.username.data, form.password.data)
        login_user(user)
        flash(f"Welcome to TaskTrail, {user.username}!", "success")
        return redirect(url_for("projects.index"))

    return render_template("register.html", form=form)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("projects.index"))

    form = LoginForm()

    if form.validate_on_submit():
        user = find_user_by_email(form.email.data)
        if user is not None and user.check_password(form.password.data):
            login_user(user)
            flash(f"Welcome back, {user.username}!", "success")
            next_url = safe_next_url(request.args.get("next"))
            return redirect(next_url or url_for("projects.index"))
        flash("Incorrect email or password.", "danger")

    return render_template("login.html", form=form)


@bp.route("/logout", methods=["POST"])
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.home"))
```

In `__init__.py`, delete the `register`, `login` and `logout` routes, update the import and
register this blueprint, too:

```python
from .blueprints import auth, main, projects, tasks
```

```python
app.register_blueprint(auth.bp)
```

There's one more **special place** that mentions an endpoint, and it isn't a `url_for`. It
tells Flask-Login where the login page is. Find this line and change it:

```python
login_manager.login_view = "auth.login"
```

Forget this, and every anonymous visitor to a protected page gets an error instead of the
login page. Then the three remaining endpoints:

| Find                        | Replace                     |
|-----------------------------|-----------------------------|
| `url_for\((['"])register\1` | `url_for($1auth.register$1` |
| `url_for\((['"])login\1`    | `url_for($1auth.login$1`    |
| `url_for\((['"])logout\1`   | `url_for($1auth.logout$1`   |

Run `git diff`, and look at `_navbar.html`, `login.html` and `register.html`. Then test: log
out, log in, register a new account, and try visiting `/projects` while logged out. You
should be sent to the login page, with `?next=%2Fprojects` in the address, and landed
back on `/projects` after logging in.

```
git add .
git commit -m "Move login, registration and logout into an auth blueprint"
```

## Your `__init__.py` now

Open `src/tasktrail/__init__.py`. It should be much shorter, and look roughly like this.
(Yours may differ in small ways, such as the order of the lines. If you added something of
your own that isn't here, keep it.)

```python
import click
from flask import Flask, render_template
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect

from .blueprints import auth, main, projects, tasks
from .models import User, db
from .seed import seed

app = Flask(__name__)
app.config["APP_NAME"] = "TaskTrail"
app.config["SECRET_KEY"] = "dev-only-not-a-real-secret"
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
csrf = CSRFProtect(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasktrail.db"
db.init_app(app)
migrate = Migrate(app, db, render_as_batch=True)

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "Please log in to see that page."
login_manager.login_message_category = "info"
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


app.register_blueprint(main.bp)
app.register_blueprint(projects.bp)
app.register_blueprint(tasks.bp)
app.register_blueprint(auth.bp)


@app.cli.command("seed")
def seed_command():
    """Reset the database and load the sample data."""
    seed()
    click.echo("Sample data reloaded.")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def server_error(error):
    return render_template("500.html"), 500
```

There are no routes in it any more. What's left is **setup**: the app, its settings, the
extensions, the blueprints, and a couple of handlers. Everything that *does* something is in
a file named for what it does. In the next lesson you'll wrap this setup in a function.

## Prove nothing changed

Your URLs should be exactly what they were. Compare against your "before" snapshot:

```
uv run flask --app tasktrail routes --sort rule
```

Compare the **Rule** and **Methods** columns line by line with the snapshot from Step 0.
They should be identical. The **Endpoint** column is the one that changed, and should now
show names such as `main.home`, `projects.detail`, `tasks.edit` and `auth.login`. (There'll
also be the `static` route, which isn't ours.)

Then run the **route audit** from Lesson 7.6, as an automatic check that every private
route still redirects a logged-out visitor:

```
uv run flask --app tasktrail shell
```

```python
>>> import re
>>> client = app.test_client()
>>> for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
...     if "GET" in rule.methods and rule.endpoint != "static":
...         path = re.sub(r"<[^>]+>", "1", rule.rule)
...         response = client.get(path)
...         print(response.status_code, path, response.headers.get("Location", ""))
```

You should see the same results as you did then: `200` for `/`, `/about`, `/login` and
`/register`, and a `302` to `/login?next=...` for every private page. That check just
earned its keep. It would catch a `@login_required` lost in the move.

Finally, search for any old endpoint name that's left over. Use VS Code's **Find in Files**,
or:

**macOS (Terminal):**

```bash
grep -rnE "url_for\(['\"](home|about|register|login|logout|project_|task_)" src/tasktrail
```

**Windows (PowerShell):**

```powershell
Select-String -Path src/tasktrail/*.py, src/tasktrail/*/*.py, src/tasktrail/templates/*.html -Pattern "url_for\(['""](home|about|register|login|logout|project_|task_)"
```

You should find nothing. Anything it shows is an old name, and will crash when someone
clicks it.

## Try it

1. Take the "before" snapshot, and do the three stages, committing after each.
2. Run the route comparison and the audit.
3. Click through the whole app, logged in as `ada`, then as a freshly registered user.
4. Run the **IDOR checks** from Lesson 7.5 again: as `ada`, try to open `grace`'s project.
   Moving code is exactly when ownership checks get lost.
5. Run `make seed`, and check that the sample data still loads.
6. Break something on purpose: in `tasks.py`, remove `project_id` from the arguments of
   `new`. Visit the page, and read the error. Then put it back.
7. Break another: change `login_manager.login_view` back to `"login"`, and visit
   `/projects` logged out. Read the error. Put it back.
8. Look at `git diff --stat main...HEAD`. How many lines moved? How many are new?

## If something goes wrong

| What you see                                                                                                             | What it probably means                                                 | What to do                                                                                                |
|--------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| `werkzeug.routing.BuildError: Could not build url for endpoint 'project_list'. Did you mean 'projects.index'?`           | A `url_for` still uses an old name                                     | Rename it with the table for that stage. Flask's "Did you mean" is usually right                          |
| `BuildError: ... endpoint 'projects.detail' with values ['id']`                                                          | A link passes the wrong argument name                                  | The argument is `project_id`, so write `url_for("projects.detail", project_id=...)`                       |
| `BuildError: Could not build url for endpoint 'tasks.edit'. Did you forget to specify values ['project_id', 'task_id']?` | A link doesn't pass both ids                                           | Pass both: `url_for("tasks.edit", project_id=project.id, task_id=task.id)`                                |
| `TypeError: new() missing 1 required positional argument: 'project_id'`                                                  | A task route doesn't accept the `project_id` from the prefix           | Add `project_id` to the function's arguments                                                              |
| `ImportError: attempted relative import beyond top-level package`                                                        | Too many dots in an import                                             | In `blueprints/*.py`, use `..forms`, `..models`, `..store`; and `.projects` for a sibling                 |
| `ImportError: cannot import name 'main' from 'tasktrail.blueprints'`                                                     | The file is missing, in the wrong folder, or misnamed                  | Check `src/tasktrail/blueprints/main.py` exists, and that `__init__.py` is in the same folder             |
| `ImportError: ... most likely due to a circular import`                                                                  | A blueprint imports something from `tasktrail` itself, such as `app`   | Blueprints must import `forms`, `models`, `store` and `security`, never `app`                             |
| `AssertionError: View function mapping is overwriting an existing endpoint function: projects.new`                       | Two functions in one blueprint share a name                            | Rename one, or delete the duplicate left over from copying                                                |
| `ValueError: The name 'projects' is already registered for a different blueprint`                                        | The same blueprint is registered twice, or two blueprints share a name | Register each once, and check the `Blueprint("name", ...)` names are different                            |
| Everything gives 404                                                                                                     | The blueprint isn't registered                                         | Add `app.register_blueprint(...)` for each                                                                |
| `/projects` is a 404, but `/projects/` works                                                                             | The route is `"/"` and not `""`                                        | Use `@bp.route("")` for the list                                                                          |
| Logged-out visitors get a `BuildError` for `login`                                                                       | `login_view` still says `"login"`                                      | Change it to `"auth.login"`                                                                               |
| The navbar or a page shows a `BuildError`                                                                                | A template still has an old endpoint                                   | Find it with the search at the end of the lesson                                                          |
| A page that used to need a login now opens when logged out                                                               | `@login_required` was lost in the move, or is above `@bp.route`        | Check every route has it, directly under the route line                                                   |
| `jinja2.exceptions.UndefinedError` in a template                                                                         | A variable was lost in the move                                        | Compare the `render_template` call with the one in your old route                                         |
| The replacement changed text in your seed script                                                                         | A pattern was too broad                                                | `git diff`, undo it with `git restore <file>`, and use the patterns that include `url_for\(`              |
| You're stuck, and nothing works                                                                                          | Too many changes at once                                               | `git stash` or `git restore .` to return to your last commit, and redo the current stage in smaller steps |

## Check yourself

- What is a blueprint? Why does a larger app need them?
- What does `url_prefix` do? What happens if you write `"/"` instead of `""` for the list?
- What's an endpoint? How does a blueprint change its name?
- Why did we move `projects` and `tasks` together?
- Which line, outside any `url_for`, also had to change for logins to work?
- Why do the blueprint files use `..forms` and not `.forms`?
- Why must blueprints never import `app`?
- How did you prove the refactor didn't change your URLs?
- Why is moving code a risky moment for `@login_required` and ownership checks?

## What's next

The routes are tidy, but `__init__.py` still creates the app the moment it's imported, as a
single global `app`. That's awkward for two things we need soon: **tests**, which want a
fresh app each time, and **different settings** for different situations. In Lesson 8.2 you'll
wrap the setup in a function, the **application factory**, and learn how extensions fit in
without causing import loops.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-the-application-factory.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------:|
