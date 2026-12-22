| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-template-inheritance.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|

# Module 03: Jinja Templates, HTML/CSS and Bootstrap
## Lesson 01: Jinja basics

### What you'll learn

Right now, if you wanted a page with a heading, a list and some styling,
you'd have to build the whole thing as one giant Python string. Nobody does
that. Instead, you write the page as an HTML file with little gaps in it,
and Flask fills in the gaps. That file is a **template**, and the language
for the gaps is **Jinja**.

By the end of this lesson you'll be able to:

- Render a template from a route
- Print values and loop over lists
- Use conditionals and filters
- Explain what autoescaping is and why it protects your users

### Some sample data first

Templates need something to show. Create a file named
`src/tasktrail/sample_data.py` with this inside:

```python
PROJECTS = [
    {
        "id": 1,
        "name": "Learn Flask",
        "description": "Work through the course and build TaskTrail.",
        "tasks": [
            {"id": 1, "title": "Finish Module 2", "status": "done",
             "priority": 1, "due": "2026-12-01"},
            {"id": 2, "title": "Learn Jinja", "status": "in_progress",
             "priority": 1, "due": "2026-12-08"},
            {"id": 3, "title": "Try Bootstrap", "status": "todo",
             "priority": 2, "due": "2026-12-15"},
        ],
    },
    {
        "id": 2,
        "name": "Plan the holidays",
        "description": "Everything to sort out before the end of the year.",
        "tasks": [
            {"id": 4, "title": "Buy gifts", "status": "todo",
             "priority": 2, "due": "2026-12-20"},
            {"id": 5, "title": "Book travel", "status": "done",
             "priority": 1, "due": "2026-11-30"},
        ],
    },
    {
        "id": 3,
        "name": "Empty project",
        "description": "A project with no tasks yet.",
        "tasks": [],
    },
]
```

It's a list of projects, and each project holds a list of tasks. That
matches the TaskTrail model: a project has many tasks. Notice that the last
project has no tasks. We'll need that to test a friendly "nothing here yet"
message.

### Your first template

Flask looks for templates in a folder named `templates` inside your package.
You created it in Module 2, so it's waiting at
`src/tasktrail/templates`. Create a file there named `projects.html`:

```html
<h1>Projects</h1>

<ul>
  {% for project in projects %}
    <li>{{ project.name }}: {{ project.tasks|length }} tasks</li>
  {% endfor %}
</ul>
```

Now let's read it. There are two kinds of Jinja gaps:

- `{{ ... }}` **prints** a value. `{{ project.name }}` prints the project's
  name. (Jinja lets you write `project.name` for a dictionary's `"name"`
  key.)
- `{% ... %}` **does something**: a loop, a condition, or similar. Every
  `{% for %}` needs a matching `{% endfor %}`.

The `|length` part is a **filter**. It transforms a value, and it's written
after a pipe. `project.tasks|length` gives the number of tasks.

### Render it from a route

Open `src/tasktrail/__init__.py`. Add imports at the top and change the
`project_list` route so it renders the template:

```python
from flask import Flask, abort, jsonify, redirect, render_template, request, url_for

from .sample_data import PROJECTS
```

```python
@app.route("/projects")
def project_list():
    return render_template("projects.html", projects=PROJECTS)
```

(Keep your other routes. Just update the import line so it includes
`render_template`, and add the `sample_data` import.)

`render_template("projects.html", projects=PROJECTS)` loads the file and
hands it a variable called `projects`. Inside the template, that's the name
you use. Start the app with `make run` and visit
`http://127.0.0.1:8000/projects`. You should see a bulleted list of your
three projects.

### Conditionals, defaults and filters

Let's make the template smarter. Update `projects.html`:

```html
<h1>Projects</h1>

{% if projects %}
  <ul>
    {% for project in projects %}
      <li>
        {{ project.name|title }}
        ({{ project.tasks|length }} tasks)
        <br>
        {{ project.description|default("No description yet.") }}
      </li>
    {% endfor %}
  </ul>
{% else %}
  <p>You don't have any projects yet.</p>
{% endif %}
```

- `{% if projects %}` is true when the list isn't empty. The `{% else %}`
  part shows when it is.
- `|title` capitalizes Each Word.
- `|default("...")` supplies a fallback when a value is missing or empty.

Other filters you'll use a lot: `upper`, `lower`, `length`, `join`, `first`,
`last`. You can look up the full list in the Jinja documentation whenever
you need it, and nobody expects you to memorize them.

To test the empty message, temporarily change the route to pass
`projects=[]`, reload the page, then change it back.

Inside a `{% for %}` loop, Jinja also gives you a special `loop` variable.
`{{ loop.index }}` is the position (starting at 1), and `{{ loop.first }}`
and `{{ loop.last }}` tell you when you're at either end. Try adding
`{{ loop.index }}.` in front of each project name.

### Autoescaping: why your users are safe

Here's something important. Add a task to the first project in
`sample_data.py`:

```python
{"id": 6, "title": "<b>bold</b> & <script>alert('hi')</script>",
 "status": "todo", "priority": 3, "due": "2026-12-30"},
```

Then change `projects.html` to also list that project's tasks, for example
inside the `<li>`:

```html
<ul>
  {% for task in project.tasks %}
    <li>{{ task.title }}</li>
  {% endfor %}
</ul>
```

Reload. You'll see the text `<b>bold</b> & <script>alert('hi')</script>`
printed exactly as typed. It isn't bold, and no pop-up appears. That's
**autoescaping**: Jinja automatically turns special characters like `<`
into harmless text before they reach the page. Look at the page source (right
click, "View page source") and you'll see `&lt;b&gt;` where the `<b>` was.

Why does that matter? Imagine a user types that script into a task title.
Without escaping, the browser would *run it* for everyone who views the
task. That attack is called **cross-site scripting (XSS)**, and Jinja
protects you from it by default.

There is a filter, `|safe`, that switches escaping off for one value.
**Don't use it on anything a user typed.** Try it once to see what happens
(`{{ task.title|safe }}`), then remove it.

### Try it

1. Create `sample_data.py` and `projects.html`, and render the list from
   the `/projects` route.
2. Show each project's name, description, and task count.
3. Show each project's tasks, with their status and priority.
4. Add the `<b>bold</b>` task, and confirm it appears as plain text.
5. Make sure the empty project shows a friendly message instead of an empty
   list. (Hint: a `{% for %}` loop can have its own `{% else %}`, which
   runs when the list is empty.)
6. Commit your work:

   ```
   git add src
   git commit -m "Render the project list with Jinja"
   ```

### If something goes wrong

| What you see                                                        | What it probably means                                 | What to do                                                                                                                  |
|---------------------------------------------------------------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| `jinja2.exceptions.TemplateNotFound: projects.html`                 | Flask can't find the template                          | The file must be in `src/tasktrail/templates/`, and the name in `render_template` must match exactly, including the `.html` |
| `ImportError: cannot import name 'PROJECTS'`                        | A typo, or `sample_data.py` is in the wrong place      | Check the file is in `src/tasktrail/` and the list is named `PROJECTS`                                                      |
| `ImportError: attempted relative import`                            | The app is being run as a plain script                 | Use `make run`, which runs the package properly                                                                             |
| `NameError: name 'render_template' is not defined`                  | Missing import                                         | Add `render_template` to the `from flask import ...` line                                                                   |
| `jinja2.exceptions.TemplateSyntaxError: Unexpected end of template` | A tag isn't closed                                     | Check every `{% for %}` has an `{% endfor %}`, and every `{% if %}` an `{% endif %}`                                        |
| Nothing prints where you used `{{ ... }}`                           | The variable name doesn't match, or the value is empty | Check the name you passed to `render_template` matches the one in the template                                              |
| Your changes to a template don't show                               | The browser cached it, or you saved the wrong file     | Reload with `Ctrl` + `Shift` + `R` (or `Command` + `Shift` + `R`)                                                           |

### Check yourself

- Can you explain the difference between `{{ ... }}` and `{% ... %}`?
- Does your `/projects` page show all three projects, with a message for
  the empty one?
- What does autoescaping do, and what attack does it prevent?
- Why shouldn't you use `|safe` on something a user typed?

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-template-inheritance.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|
