| [← Previous: Lesson 02](02-flask-wtf-forms.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-post-redirect-get-flash-messages-and-saving-data.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------------------------:|

# Module 04: Forms and Validation
## Lesson 03: Validation

## What you'll learn

Right now your forms will accept anything: an empty name, a name a million
characters long, a priority of "banana". In this lesson you'll teach them to
say no, politely, and to tell people exactly what to fix.

This matters for two reasons. People make honest mistakes, and a good form
helps them recover. And some people aren't honest, or aren't people at all.
Bots and attackers send forms things your browser would never let you type.

By the end of this lesson you'll be able to:

- Explain why the server must validate, even if the browser does too
- Use built-in validators such as `DataRequired`, `Length`, `NumberRange` and
  `Optional`
- Show error messages next to the field that caused them
- Build a task form with a drop-down, a number and a date
- Write your own validator

There's nothing new to install.

## Never trust the browser

Browsers can check some things themselves. For example, an input marked
`required` won't submit while it's empty. That's friendly, but it's only a
courtesy. Anyone can switch it off in the developer tools, or skip the
browser completely and send requests with a script. (Remember `evil.html`?
That page wasn't even your site.)

So the rule is: **the server always validates.** Browser checks make things
nicer for honest users. Server checks are the ones that actually protect your
app. That's why we added `novalidate` to our forms in the last lesson: it
switches off the browser's checks, so we can see our own.

## Built-in validators

A **validator** is a small check attached to a field. If it fails, the form
is rejected, and the validator's message is stored in the field's
`errors`. You list validators in the field definition. Here are the ones you'll use
most:

| Validator               | What it checks                                                   |
|-------------------------|------------------------------------------------------------------|
| `DataRequired`          | The field isn't empty (spaces alone count as empty)              |
| `InputRequired`         | Something was submitted. Unlike `DataRequired`, it accepts a `0` |
| `Length(min, max)`      | The text is between `min` and `max` characters long              |
| `NumberRange(min, max)` | A number is between `min` and `max`                              |
| `Optional`              | The field may be left blank. If it is, skip the other checks     |

Open `src/tasktrail/forms.py` and replace its whole contents with this
version of `ProjectForm`, which has validators on it. Read it before you
move on. We'll add the task forms in a moment:

```python
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length


def strip_text(value):
    """Remove spaces from both ends of a text value."""
    return value.strip() if value else value


class ProjectForm(FlaskForm):
    name = StringField(
        "Name",
        filters=[strip_text],
        validators=[
            DataRequired(message="Please give your project a name."),
            Length(max=80, message="Keep the name to 80 characters or fewer."),
        ],
    )
    description = TextAreaField(
        "Description",
        filters=[strip_text],
        validators=[
            Length(max=500, message="Keep the description to 500 characters or fewer."),
        ],
    )
    submit = SubmitField("Create project")
```

What's new:

- `validators=[...]` is a list. WTForms runs them in order, and shows the
  messages for any that fail. The `message=` is what the user will see.
  Write messages for humans: say what to do, not just what went wrong.
- `name` is required and limited to 80 characters. `description` has no
  `DataRequired`, so it's optional, but it's capped at 500. An empty
  description passes `Length(max=500)`, because zero is under the limit.
- `filters=[strip_text]` runs *before* validation and tidies the value. Here
  it trims stray spaces from either end, so `"  Learn Flask  "` is stored as
  `"Learn Flask"`. (`DataRequired` already counts a name of only spaces as
  empty, but trimming means the saved data is tidy too.)

## Showing the errors

The validators work now, but you'd never know. Failed fields have messages
stored in `field.errors`, a list of strings, and our template doesn't show them
yet. Let's fix the `form_field` macro we wrote in Lesson 4.2. Open
`src/tasktrail/templates/_macros.html`, and replace the whole `form_field`
macro (only that one, and leave the other macros alone) with this:

```html
{% macro form_field(field) %}
  {% set css = "form-select" if field.type == "SelectField" else "form-control" %}
  <div class="mb-3">
    {{ field.label(class="form-label") }}
    {% if field.errors %}
      {{ field(class=css ~ " is-invalid") }}
      {% for error in field.errors %}
        <div class="invalid-feedback">{{ error }}</div>
      {% endfor %}
    {% else %}
      {{ field(class=css) }}
    {% endif %}
  </div>
{% endmacro %}
```

How it works:

- `field.errors` is empty when everything's fine, so `{% if field.errors %}`
  is only true when something went wrong.
- Bootstrap's `is-invalid` class turns the box's border red, and its
  `invalid-feedback` element, placed right after, shows the message in red.
  Each error gets its own line.
- `field.type` is the kind of field as text, such as `"SelectField"`.
  Drop-downs use Bootstrap's `form-select` class rather than `form-control`,
  and we'll need that for the task form. The `css` variable holds whichever
  one applies.
- `~` joins two pieces of text together in Jinja. Here it makes
  `"form-control is-invalid"`.

Now test it. Run `make run`, go to `/projects/new`, and submit the form:

1. **Leave the name empty.** The field turns red, with "Please give your
   project a name."
2. **Type only spaces** in the name. The same message appears.
3. **Type a name of more than 80 characters.** Paste in something long. You
   see the length message.
4. **Enter a valid name.** The "You submitted" box appears, and the terminal
   shows the data.

Notice that the form **keeps what you typed** when it shows an error. You
don't have to start from scratch. Flask-WTF fills the form with the
submitted values again automatically.

## A task form

Projects are simple. Tasks have more variety: a title, a status picked from a
list, a priority number, and an optional due date. Add these to
`src/tasktrail/forms.py`. First, update the import lines at the top so the
file starts like this:

```python
from datetime import date

from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    IntegerField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import (
    DataRequired,
    InputRequired,
    Length,
    NumberRange,
    Optional,
    ValidationError,
)
```

Then add this to the **bottom** of the file, below `ProjectForm`:

```python
class TaskForm(FlaskForm):
    title = StringField(
        "Title",
        filters=[strip_text],
        validators=[
            DataRequired(message="Please give the task a title."),
            Length(max=100, message="Keep the title to 100 characters or fewer."),
        ],
    )
    status = SelectField(
        "Status",
        choices=[
            ("todo", "To do"),
            ("in_progress", "In progress"),
            ("done", "Done"),
        ],
    )
    priority = IntegerField(
        "Priority (1 is the most important, 3 the least)",
        default=2,
        validators=[
            InputRequired(message="Please choose a priority."),
            NumberRange(min=1, max=3, message="Priority must be 1, 2 or 3."),
        ],
    )
    due = DateField(
        "Due date (optional)",
        validators=[Optional()],
    )
    submit = SubmitField("Save task")


class NewTaskForm(TaskForm):
    """The form for creating a task. It also rejects due dates in the past."""

    def validate_due(self, field):
        if field.data and field.data < date.today():
            raise ValidationError("The due date can't be in the past.")
```

There's a lot here, so let's go through it:

- **`SelectField`** draws a drop-down. `choices` is a list of pairs: the first
  part (`"in_progress"`) is the value sent to your code, and the second
  (`"In progress"`) is the label the user sees. WTForms also **rejects any
  value that isn't in the list**, so nobody can submit a made-up status. That's
  a built-in validator you didn't have to write.
- **`IntegerField`** draws a number box and converts what's typed into a
  whole number. If someone types "banana", it fails with a built-in "Not a
  valid integer value" message. `default=2` makes the box start on 2.
  `NumberRange(min=1, max=3)` then limits the number. We used
  `InputRequired` here rather than `DataRequired` for a reason: `DataRequired`
  treats a `0` as empty.
- **`DateField`** draws a date picker, and gives you back a real Python
  `date` object, not text. `Optional()` means the user can leave it blank,
  and if they do, any other checks on that field are skipped.
- **`NewTaskForm`** is a **subclass** of `TaskForm`. It gets all the same
  fields, and adds one rule. We want creating a task to refuse a due date in
  the past, but we'll reuse `TaskForm` for editing in Lesson 4.5, where an
  old overdue task should still be saveable. Inheritance lets two forms
  share everything except that one rule.
- **`validate_due`** is a **custom validator**. Any method named
  `validate_` followed by a field's name is run automatically as a check on
  that field. It receives the field, and raises `ValidationError("message")`
  to reject the value. The `if field.data and ...` part makes sure there's a
  date at all, so a blank due date still passes. `date.today()` is today's
  date.

## The task page

Now let's use the task form. We need a route, a template, and a way to get
there.

**A helper in `__init__.py`.** We're about to look up a project by its id in
a second place, so let's stop repeating that loop. Open
`src/tasktrail/__init__.py`. Add this function anywhere above your routes
(just below the `app.config` lines is a good spot):

```python
def get_project_or_404(project_id):
    for project in PROJECTS:
        if project["id"] == project_id:
            return project
    abort(404)
```

Then tidy up your `project_detail` route to use it:

```python
@app.route("/projects/<int:project_id>")
def project_detail(project_id):
    project = get_project_or_404(project_id)
    return render_template("project_detail.html", project=project)
```

**The new route.** Update the form import near the top of the file:

```python
from .forms import NewTaskForm, ProjectForm
```

And add this route next to your other project routes:

```python
@app.route("/projects/<int:project_id>/tasks/new", methods=["GET", "POST"])
def task_new(project_id):
    project = get_project_or_404(project_id)
    form = NewTaskForm()
    submitted = None

    if form.validate_on_submit():
        submitted = {
            "title": form.title.data,
            "status": form.status.data,
            "priority": form.priority.data,
            "due": form.due.data,
        }
        print("Received a new task for", project["name"], ":", submitted)
    elif request.method == "POST":
        print("Form not accepted:", form.errors)

    return render_template(
        "task_form.html", form=form, project=project, submitted=submitted
    )
```

It follows the same shape as `project_new`, with one difference: the address
contains the project's id, so we know which project the task is for.
(`/projects/2/tasks/new` means a new task for project 2.)

**The template.** Create `src/tasktrail/templates/task_form.html`:

```html
{% extends "base.html" %}
{% from "_macros.html" import form_field %}

{% block title %}New task | TaskTrail{% endblock %}

{% block content %}
  <h1 class="mb-1">New task</h1>
  <p class="text-body-secondary mb-4">in {{ project.name }}</p>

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

  <form method="post" novalidate>
    {{ form.hidden_tag() }}

    {{ form_field(form.title) }}
    {{ form_field(form.status) }}
    {{ form_field(form.priority) }}
    {{ form_field(form.due) }}

    {{ form.submit(class="btn btn-primary") }}
    <a class="btn btn-outline-secondary"
       href="{{ url_for('project_detail', project_id=project.id) }}">Cancel</a>
  </form>
{% endblock %}
```

**A way to get there.** Open `src/tasktrail/templates/project_detail.html`.
Find the heading line inside the content block:

```html
<h1>{{ project.name }}</h1>
```

Replace just that one line with:

```html
<div class="d-flex justify-content-between align-items-center mb-2">
  <h1 class="mb-0">{{ project.name }}</h1>
  <a class="btn btn-primary"
     href="{{ url_for('task_new', project_id=project.id) }}">Add task</a>
</div>
```

It's the same trick as the "New project" button: a flex row with the heading
on the left and the button on the right. Nothing else in the file changes.

## Test everything

Visit `/projects/1`, click **Add task**, and try each of these. Check the
message and the red border each time:

| What you do                          | What you should see                                                                                                                 |
|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Submit with the title empty          | "Please give the task a title."                                                                                                     |
| Title of 101 or more characters      | The length message                                                                                                                  |
| Priority `5`                         | "Priority must be 1, 2 or 3."                                                                                                       |
| Priority `0`                         | The same range message (and not "choose a priority", because we used `InputRequired`)                                               |
| Priority box emptied                 | "Please choose a priority."                                                                                                         |
| Priority `abc`                       | A built-in message about a valid integer. (Browsers may stop you typing letters in a number box. That's the browser being helpful.) |
| A due date in the past               | "The due date can't be in the past."                                                                                                |
| No due date at all                   | Accepted                                                                                                                            |
| A valid title, today's date or later | The "You submitted" box, and data in the terminal                                                                                   |

Notice that you can have **several errors at once**, and all of them show up
together. Try submitting a task with an empty title *and* priority 7.

Then confirm projects still work. Go to `/projects/new` and repeat the
tests from earlier.

## Try it

1. Add the validators to `ProjectForm`, and update the macro so errors
   appear next to the fields.
2. Build `TaskForm` and `NewTaskForm`, the route, and the template, and run
   through the whole table above.
3. Visit `/projects/99/tasks/new`. What do you get, and why?
4. Add a custom message-only validator of your own. For example, reject any
   task title that is entirely uppercase ("STOP SHOUTING"). Write it as a
   method named `validate_title` on `TaskForm`, using
   `field.data.isupper()`. (You can remove it afterwards.)
5. Look at `form.errors` in your terminal after a failed submission. How is it
   organized?
6. Commit your work:

   ```
   git add src
   git commit -m "Add validation and a task form"
   ```

## If something goes wrong

| What you see                                                                   | What it probably means                                                | What to do                                                                                                            |
|--------------------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Errors never appear on the page                                                | The macro isn't showing them, or the form isn't being re-rendered     | Check `form_field` has the `{% if field.errors %}` block, and the route returns `render_template` after a failed POST |
| The field is red but there's no message                                        | The `invalid-feedback` div is missing, or isn't right after the input | Check the macro puts the `invalid-feedback` div directly after the field                                              |
| An empty form submits successfully                                             | `DataRequired` is missing from the field's validators                 | Check the `validators=[...]` list for that field                                                                      |
| `ImportError: cannot import name 'NewTaskForm'`                                | The class isn't defined, or is misspelled                             | Check `forms.py` and the import line in `__init__.py`                                                                 |
| `NameError: name 'DataRequired' is not defined` (or `Length`, `Optional`, ...) | A missing import                                                      | Add it to the `from wtforms.validators import ...` block                                                              |
| `NameError: name 'date' is not defined`                                        | `from datetime import date` is missing                                | Add it at the top of `forms.py`                                                                                       |
| The drop-down looks like a plain text box                                      | The macro used `form-control`                                         | Check the `field.type == "SelectField"` line in the macro                                                             |
| `Not a valid choice` on the status field                                       | The submitted value isn't one of the `choices`                        | Check the first part of each pair matches (`todo`, `in_progress`, `done`)                                             |
| Past dates are accepted                                                        | `validate_due` is on the wrong class, or misnamed                     | It must be a method of `NewTaskForm`, named exactly `validate_due`                                                    |
| A blank due date gives an error                                                | `Optional()` is missing from `due`                                    | Add `validators=[Optional()]`                                                                                         |
| `TypeError: '<' not supported between instances of 'str' and 'datetime.date'`  | You compared text to a date                                           | `field.data` should be a date from a `DateField`. Check the field type                                                |
| The task page 404s for a project that exists                                   | The URL doesn't match the route                                       | The route is `/projects/<id>/tasks/new`. Check for a typo                                                             |
| `jinja2.exceptions.UndefinedError: 'project' is undefined`                     | The route didn't pass `project`                                       | Pass `project=project` in `render_template`                                                                           |
| The "Add task" button doesn't appear                                           | `project_detail.html` wasn't updated                                  | Check you replaced the `<h1>` line                                                                                    |

## Check yourself

- Why does the server validate, even if the browser does too?
- What's the difference between `DataRequired` and `InputRequired`, and
  when did we need the second one?
- What does `Optional()` do when the field is empty?
- How does Flask-WTF know to run `validate_due` without you calling it?
- Why did we make `NewTaskForm` a subclass, rather than putting the
  past-date rule in `TaskForm`?
- Where do the error messages in `field.errors` come from?

## What's next

Your forms now say no to bad input, but a *good* submission still just
shows a box and vanishes into the terminal, and reloading the page sends it
again. In Lesson 4.4 you'll finally **save** projects and tasks (in memory,
for now), and learn the Post/Redirect/Get pattern and flash messages, so
that every successful submission ends cleanly.

| [← Previous: Lesson 02](02-flask-wtf-forms.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-post-redirect-get-flash-messages-and-saving-data.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------------------------:|
