| [← Previous: Lesson 01](01-html-forms-and-post.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-validation.md) |
|:---------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------:|

# Module 04: Forms and Validation
## Lesson 02: Flask-WTF forms

## What you'll learn

In the last lesson you wrote a form by hand, field by field, and found out
it was open to forged requests. Writing every field in HTML gets old fast,
especially once you add checks and error messages. So now you'll let a
library do the repetitive work.

**Flask-WTF** lets you describe a form as a Python class. It then renders
the fields for you, collects the submitted data, and, importantly, adds the
CSRF protection we just talked about.

By the end of this lesson you'll be able to:

- Install a library with `uv add` and check it with the verify script
- Define a form as a class
- Render a form's fields in a template
- Explain what the CSRF token is, and see it protect your app
- Use `validate_on_submit()` in a route

## Install Flask-WTF

This is the first library we've added since Flask itself. From your
`tasktrail` folder, with the app stopped (`Ctrl` + `C`), run:

```
uv add flask-wtf
```

uv adds it to your project, and updates `pyproject.toml` and `uv.lock`. Open
those two files and find the changes. (Flask-WTF is built on a library called
**WTForms**, which uv installs for you at the same time.)

Now check that it worked, using stage 4 of the verify script:

```
uv run verify_env.py --stage 4
```

You should see a new line, `[PASS] Package: flask-wtf`, along with all the
earlier checks. If you'd like `make check` to do this for you from now on,
change the `check` target in your Makefile to say `--stage 4`. (We'll do
that formally in Lesson 4.6, but it's fine to do it now.)

## Defining a form as a class

A Flask-WTF form is a Python class. Each field is a class attribute. Create
a new file, `src/tasktrail/forms.py`, next to `__init__.py`:

```python
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField


class ProjectForm(FlaskForm):
    name = StringField("Name")
    description = TextAreaField("Description")
    submit = SubmitField("Create project")
```

Let's read it:

- `ProjectForm` inherits from `FlaskForm`, which supplies all the form
  behaviour, including the CSRF protection.
- `StringField` is a one-line text input, `TextAreaField` is a multi-line
  one, and `SubmitField` is the submit button.
- The text in each is the field's **label**, the words shown next to it.
- The *names* of the attributes (`name`, `description`) become the `name`
  attributes in the HTML, exactly like the ones you wrote by hand.

Other field types you'll meet include:

| Field           | Use                                 |
|-----------------|-------------------------------------|
| `StringField`   | One line of text                    |
| `TextAreaField` | Several lines of text               |
| `PasswordField` | A text box that hides what you type |
| `SelectField`   | A drop-down list                    |
| `DateField`     | A date picker                       |
| `IntegerField`  | A whole number                      |
| `BooleanField`  | A checkbox                          |
| `SubmitField`   | The submit button                   |

You don't need to memorize them. You'll use `SelectField` and `DateField`
when you build the task form.

## Using the form in a route

Open `src/tasktrail/__init__.py`. Add an import near the top, with the
others:

```python
from .forms import ProjectForm
```

Then replace the `project_new` route from last lesson with this:

```python
@app.route("/projects/new", methods=["GET", "POST"])
def project_new():
    form = ProjectForm()
    submitted = None

    if form.validate_on_submit():
        submitted = {
            "name": form.name.data,
            "description": form.description.data,
        }
        print("Received a new project:", submitted)
    elif request.method == "POST":
        print("Form not accepted:", form.errors)

    return render_template("project_form.html", form=form, submitted=submitted)
```

Here's what it does:

- `ProjectForm()` creates a form object. Behind the scenes, if this is a POST
  request, Flask-WTF automatically fills it with the data from
  `request.form`. That's a big saving: no more `request.form.get(...)` for
  every field.
- `form.validate_on_submit()` is the workhorse. It returns `True` only when
  **two things are true**: the request is a POST, and the form passed all its
  checks, including the CSRF check. On a normal page visit (a GET), it's
  `False`.
- `form.name.data` is the value the user typed into the `name` field.
- The `elif request.method == "POST"` branch handles a POST that **failed**
  its checks. It prints `form.errors`, a dictionary of what went wrong, so
  you can see it in the terminal. We'll show real error messages to users in
  Lesson 4.3.
- We pass `form` to the template, so it can draw the fields.

(`submitted` is the same scaffolding as last lesson, so we can see the data
arrive. It'll disappear in Lesson 4.4 when we store the project for real.)

## Rendering the form

Now the template. First, let's make a macro for drawing one field, so we
don't repeat the Bootstrap markup for every field. Open
`src/tasktrail/templates/_macros.html`, and add this at the **bottom** of
the file, after your existing macros:

```html
{% macro form_field(field) %}
  <div class="mb-3">
    {{ field.label(class="form-label") }}
    {{ field(class="form-control") }}
  </div>
{% endmacro %}
```

What it does:

- `field.label(class="form-label")` draws the field's label as a `<label>`
  tag, with a Bootstrap class.
- `field(class="form-control")` draws the input itself. Calling a field
  like a function renders its HTML, and any keyword arguments become
  attributes. Here, `class="form-control"` is the Bootstrap styling.

Now replace the entire contents of
`src/tasktrail/templates/project_form.html` with this:

```html
{% extends "base.html" %}
{% from "_macros.html" import form_field %}

{% block title %}New project | TaskTrail{% endblock %}

{% block content %}
  <h1 class="mb-4">New project</h1>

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

    {{ form_field(form.name) }}
    {{ form_field(form.description) }}

    {{ form.submit(class="btn btn-primary") }}
    <a class="btn btn-outline-secondary"
       href="{{ url_for('project_list') }}">Cancel</a>
  </form>
{% endblock %}
```

Let's look at what's different from the hand-written version:

- `{% from "_macros.html" import form_field %}` imports the new macro. (As
  you learned in Module 3, each template must import the macros it uses.)
- `{{ form.hidden_tag() }}` draws the **hidden CSRF token** field, and any
  other hidden fields the form has. **Don't forget this line.** Without it,
  every submission is rejected.
- `{{ form_field(form.name) }}` draws the whole label-and-input group in one
  line.
- `form.submit(class="btn btn-primary")` draws the button.
- We left out `action`. A form with no `action` posts back to the page it
  came from, which is what we want here.
- `novalidate` tells the browser not to do its own validation. We'll do the
  checking on the server in the next lesson, which is the one that matters.
  (Browser checks are a convenience, and anyone can bypass them.)

Start the app (`make run`), go to `/projects/new`, and fill in the form. You
should see the "You submitted" box, and the data in your terminal, just as
before. The form looks the same, but now it's built from a class.

## See the CSRF token

Let's look at what `hidden_tag()` added. On the form page, right-click and
choose **View page source**, and find the `<form>`. Inside it you'll see
something like:

```html
<input id="csrf_token" name="csrf_token" type="hidden" value="ImY0YT...long random text...">
```

That's the **CSRF token**. Each time the form is displayed, Flask-WTF
generates a token that is tied to the user's session, and signed using your
`SECRET_KEY`. When the form comes back, Flask-WTF checks that the token is
present, genuine, and belongs to this user. Reload the page and look again:
the value changes.

That's also why the `SECRET_KEY` from Module 3 matters. Without one,
Flask-WTF can't create tokens.

## Prove it works

Remember `evil.html`, the fake prize page from the last lesson? Let's see
what happens to it now. If you deleted it, create it again, on your Desktop
rather than in your project:

```html
<h1>You've won a prize!</h1>
<form method="post" action="http://127.0.0.1:8000/projects/new">
  <input type="hidden" name="name" value="Posted by a stranger">
  <input type="hidden" name="description" value="You never typed this.">
  <button type="submit">Claim your prize</button>
</form>
```

Open it, and click the button. This time, your app's page shows the new
project form again, with **no** "You submitted" box. Look at your terminal:

```
Form not accepted: {'csrf_token': ['The CSRF token is missing.']}
```

That's the defence working. The forged request had no token, so
`validate_on_submit()` returned `False`, and your app never touched the
data. The attacker's page can't read your token, so it can't forge a
request that includes it.

Now try the real form once more, to confirm it still works: fill it in and
submit it. Delete `evil.html` when you're done.

## Try it

1. Add `ProjectForm` to your app, and rebuild the `project_form.html`
   template as shown.
2. Make the form show your data in the "You submitted" box when you submit it.
3. View the page source and find the CSRF token. Reload and confirm it
   changes.
4. Re-run the `evil.html` experiment and read the message in your terminal.
5. Temporarily remove `{{ form.hidden_tag() }}` from the template and submit
   the real form. What happens, and what does the terminal say? Put the line
   back.
6. Add a third field to `ProjectForm`, such as `colour = StringField("Colour")`,
   and add `{{ form_field(form.colour) }}` to the template. Does it show up
   and get submitted? (You can remove it again afterwards.)
7. Commit your work:

   ```
   git add src pyproject.toml uv.lock
   git commit -m "Add Flask-WTF and a ProjectForm"
   ```

## If something goes wrong

| What you see                                                                                 | What it probably means                                                    | What to do                                                                             |
|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| `ModuleNotFoundError: No module named 'flask_wtf'`                                           | Flask-WTF isn't installed in the project environment                      | Run `uv add flask-wtf`, and start the app with `make run`                              |
| `[FAIL] Package: flask-wtf` in the verify script                                             | The same, or you ran Python outside uv                                    | Run `uv add flask-wtf`, then `uv run verify_env.py --stage 4`                          |
| `ImportError: cannot import name 'ProjectForm'`                                              | The class is misnamed, or `forms.py` is in the wrong place                | The file must be `src/tasktrail/forms.py`, and the class `ProjectForm`                 |
| The form submits but nothing is accepted, and the terminal shows `The CSRF token is missing` | `{{ form.hidden_tag() }}` is missing from the template                    | Add it just inside the `<form>` tag                                                    |
| `The CSRF token is missing` even though you included `hidden_tag()`                          | The form tag isn't `method="post"`, or `hidden_tag()` is outside the form | Check it's inside `<form method="post">`                                               |
| `The CSRF session token is missing`                                                          | There's no `SECRET_KEY`, or your browser is blocking cookies              | Check `app.config["SECRET_KEY"]` is set in `__init__.py`, and that cookies are enabled |
| `The CSRF token has expired`                                                                 | The form page sat open for over an hour                                   | Reload the page and submit again. Tokens expire on purpose                             |
| `RuntimeError: A secret key is required to use CSRF`                                         | `SECRET_KEY` isn't set                                                    | Set it right after creating the app, as in Module 3                                    |
| `jinja2.exceptions.UndefinedError: 'form' is undefined`                                      | The route didn't pass the form                                            | Pass `form=form` in `render_template`                                                  |
| `jinja2.exceptions.UndefinedError: 'form_field' is undefined`                                | The macro isn't imported, or isn't in `_macros.html`                      | Check the `{% from ... import form_field %}` line, and that you added the macro        |
| The fields appear without Bootstrap styling                                                  | The class wasn't passed                                                   | Check the macro calls `field(class="form-control")`                                    |
| A `TypeError` mentioning `class` in a template                                               | You wrote `class_=` or similar                                            | In Jinja, the keyword is just `class="..."`                                            |
| The button label is "Submit" instead of "Create project"                                     | You used a different text in `SubmitField`                                | The text passed to `SubmitField("...")` is the label                                   |

## Check yourself

- Can you explain what a form class is, and how it saves you work compared
  with writing HTML by hand?
- What are the two conditions for `validate_on_submit()` to return `True`?
- What does `{{ form.hidden_tag() }}` add to the page, and why does a
  forged request fail without it?
- Why does the CSRF token need a `SECRET_KEY`?
- What did `evil.html` do the first time, and what did it do after this
  lesson? Why?

## What's next

Your form is protected against forgery, but it'll still accept absolutely
anything: an empty name, a name a million characters long, or nothing at
all. In Lesson 4.3 you'll add **validation**, so your forms reject bad input
and tell people exactly what to fix.

| [← Previous: Lesson 01](01-html-forms-and-post.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-validation.md) |
|:---------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------:|
