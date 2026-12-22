| [← Previous: Lesson 01](01-jinja-basics.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-html-and-css-essentials.md) |
|:--------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------:|

# Module 03: Jinja Templates, HTML/CSS and Bootstrap
## Lesson 02: Template inheritance

### What you'll learn

Every page on a site shares things: a navigation bar, a footer, the same
`<head>`. Copying them into each template would be a nightmare. When you
wanted to change the menu, you'd have to edit every page. Jinja solves this
with **template inheritance**: you write the shared layout once, and each
page fills in only the parts that change.

By the end of this lesson you'll be able to:

- Build a base layout that every page extends
- Fill in blocks from child templates
- Split shared pieces into includes
- Use a macro to avoid repeating markup

### A base template

Create `src/tasktrail/templates/base.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{% block title %}TaskTrail{% endblock %}</title>
</head>
<body>
  {% include "_navbar.html" %}

  <main>
    {% block content %}{% endblock %}
  </main>

  {% include "_footer.html" %}
</body>
</html>
```

The `{% block %}` tags mark holes that child pages can fill. The
`{% include %}` tags paste in another template. Files that only exist to be
included often start with an underscore, as a hint to yourself.

Create the two includes. `_navbar.html`:

```html
<nav>
  <a href="{{ url_for('home') }}">TaskTrail</a> |
  <a href="{{ url_for('project_list') }}">Projects</a> |
  <a href="{{ url_for('about') }}">About</a>
</nav>
<hr>
```

And `_footer.html`:

```html
<hr>
<footer>
  <p>TaskTrail, built while learning web development.</p>
</footer>
```

Notice `url_for` works inside templates too, with the same function names
you used in Python. If you rename a route, the links update themselves.

### Child templates

A **child template** is a page that starts from the base and fills in its
blocks. Let's convert the project list first. Replace the whole contents of
`src/tasktrail/templates/projects.html` with this:

```html
{% extends "base.html" %}

{% block title %}Projects | TaskTrail{% endblock %}

{% block content %}
  <h1>Projects</h1>

  {% if projects %}
    <ul>
      {% for project in projects %}
        <li>
          <a href="{{ url_for('project_detail', project_id=project.id) }}">
            {{ project.name }}
          </a>
          ({{ project.tasks|length }} tasks)
        </li>
      {% endfor %}
    </ul>
  {% else %}
    <p>You don't have any projects yet.</p>
  {% endif %}
{% endblock %}
```

(If you added the list of each project's tasks in the last lesson, you can
keep it inside the `<li>`. Just make sure everything stays inside the
`content` block.)

Here's what's new:

- `{% extends "base.html" %}` must be the first line. It says "start from
  the base layout".
- `{% block title %}` and `{% block content %}` fill the two holes we left in
  the base. Everything the page shows goes inside a block. Anything outside
  one is ignored.
- The project name is now a **link** to that project's page. The address is
  built by `url_for('project_detail', project_id=project.id)`. The first
  argument is the name of the route function from Module 2
  (`project_detail`), and `project_id=project.id` fills in the
  `<int:project_id>` part of its address. So for the project with id 2, it
  produces `/projects/2`. Each time round the loop, `project` is a different
  project, so each link points to a different page.
- The link doesn't work yet, because we haven't built the project page. We
  will in a moment.

The page now contains only what's unique to it. Everything else comes from
`base.html`. Visit `/projects`, and look at the page source. You'll see the
whole layout assembled around your list.

### More pages

Create two more child templates. First
`src/tasktrail/templates/home.html`:

```html
{% extends "base.html" %}

{% block content %}
  <h1>Welcome to TaskTrail</h1>
  <p>Organize your work into projects, and your projects into tasks.</p>
  <p><a href="{{ url_for('project_list') }}">See your projects</a></p>
{% endblock %}
```

(It has no `title` block, so the browser tab shows the base's default,
"TaskTrail". That's a nice example of a default in action.) Then
`src/tasktrail/templates/about.html`:

```html

{% extends "base.html" %}

{% block title %}About | TaskTrail{% endblock %}

{% block content %}
  <h1>About TaskTrail</h1>
  <p>TaskTrail is a project I'm building while learning Flask.</p>
{% endblock %}
```

### The project page

Now the page the links point to. Create
`src/tasktrail/templates/project_detail.html` with this plain first
version. We'll improve it in a moment:

```html
{% extends "base.html" %}

{% block title %}{{ project.name }} | TaskTrail{% endblock %}

{% block content %}
  <h1>{{ project.name }}</h1>
  <p>{{ project.description }}</p>

  <h2>Tasks</h2>
  {% for task in project.tasks %}
    <p>{{ task.title }} ({{ task.status }})</p>
  {% else %}
    <p>No tasks yet.</p>
  {% endfor %}

  <p><a href="{{ url_for('project_list') }}">Back to projects</a></p>
{% endblock %}
```

This template expects a single variable called `project`, which is one
dictionary from your sample data. Your route has to supply it.

### Update the routes

All four pages need routes that render them. Open
`src/tasktrail/__init__.py` and make sure these four routes look like this.
Replace the versions you wrote in Module 2 and earlier in this module, and
leave your other routes (such as `/echo`) alone:

```python
@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/projects")
def project_list():
    return render_template("projects.html", projects=PROJECTS)


@app.route("/projects/<int:project_id>")
def project_detail(project_id):
    for project in PROJECTS:
        if project["id"] == project_id:
            return render_template("project_detail.html", project=project)
    abort(404)
```

The last route is the new one. It loops through the sample projects looking
for the one whose `id` matches the number in the address. When it finds it,
it renders the page with `project=project`. If the loop finishes without a
match, `abort(404)` sends a "not found" error, so `/projects/99` gives a
proper 404 instead of crashing. (Make sure `abort` and `render_template` are
both in your `from flask import ...` line.)

Now click through the site: home, the navbar, the project list, and each
project link and back. Everything should work, and every page should share
the same navbar and footer.

### Macros: reusable bits of markup

The project page prints each task with a bit of markup. You'll want to show
tasks in more than one place eventually, so let's write that markup just
once. A **macro** is like a function for templates: it takes arguments and
produces HTML. Create `src/tasktrail/templates/_macros.html`:

```html
{% macro task_item(task) %}
  <p>
    {{ task.title }}
    <small>({{ task.status|replace("_", " ") }}, priority {{ task.priority }},
    due {{ task.due }})</small>
  </p>
{% endmacro %}
```

Now use it. Replace the whole contents of `project_detail.html` with this
version. Compare it with the earlier one. There are exactly two changes: a
new `{% from ... import ... %}` line near the top, and the call
`{{ task_item(task) }}` in place of the hand-written `<p>`:

```html
{% extends "base.html" %}
{% from "_macros.html" import task_item %}

{% block title %}{{ project.name }} | TaskTrail{% endblock %}

{% block content %}
  <h1>{{ project.name }}</h1>
  <p>{{ project.description }}</p>

  <h2>Tasks</h2>
  {% for task in project.tasks %}
    {{ task_item(task) }}
  {% else %}
    <p>No tasks yet.</p>
  {% endfor %}

  <p><a href="{{ url_for('project_list') }}">Back to projects</a></p>
{% endblock %}
```

Reload a project page. Each task now shows its status, priority and due
date. And if you ever decide tasks should look different, you change one
macro, and every page that uses it changes too.

### Try it

1. Create `base.html`, `_navbar.html` and `_footer.html`.
2. Make `home.html`, `about.html`, `projects.html` and
   `project_detail.html` all extend the base, and update the four routes.
3. Click through the navbar and the project links. Check that `/projects/99`
   gives a 404.
4. Add the `task_item` macro, and use it on the project page.
5. Change something in the footer and check it changes on every page.
6. Commit:

   ```
   git add src
   git commit -m "Add base layout, includes and a task macro"
   ```

### If something goes wrong

| What you see                                            | What it probably means                        | What to do                                                                                     |
|---------------------------------------------------------|-----------------------------------------------|------------------------------------------------------------------------------------------------|
| `TemplateNotFound: base.html`                           | The name or location is wrong                 | It must be in `src/tasktrail/templates/`                                                       |
| The page shows no content from the child                | The child isn't using the base's block names  | The names in `{% block content %}` must match between base and child                           |
| Content appears twice, or outside the layout            | The child has content outside any block       | In a child template, all content must be inside blocks (apart from `extends` and `from` lines) |
| `BuildError` from `url_for` in a template               | The name doesn't match a function             | Use the function name, such as `project_list`. For `project_detail`, pass `project_id=...`     |
| `TemplateAssertionError: block 'content' defined twice` | The same block name appears twice in one file | Each block name may appear only once per template                                              |
| `UndefinedError: 'project' is undefined`                | The route didn't pass `project`               | Check the keyword in `render_template(..., project=project)`                                   |
| The macro prints nothing                                | You didn't call it, or didn't import it       | Check the `{% from ... import ... %}` line and the `{{ task_item(task) }}` call                |

### Check yourself

- Can you explain what `{% extends %}` and `{% block %}` do?
- If you change the footer, do all pages change?
- What's the difference between an include and a macro?
- Does `/projects/99` give a 404?

| [← Previous: Lesson 01](01-jinja-basics.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-html-and-css-essentials.md) |
|:--------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------:|
