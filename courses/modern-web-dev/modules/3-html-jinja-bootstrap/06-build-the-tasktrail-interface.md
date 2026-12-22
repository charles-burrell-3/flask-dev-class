| [← Previous: Lesson 05](05-flash-messages-and-error-pages.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 03: Jinja Templates, HTML/CSS and Bootstrap
## Lesson 06: Build the TaskTrail interface

### What you'll learn

You have all the pieces. Now put them together into the first real
TaskTrail interface. There are no new ideas in this lesson, only practice,
and a couple of handy Jinja tricks.

By the end of this lesson you'll be able to:

- Build a polished project list and project detail page
- Compute simple summaries in a template
- Look at your own pages with a critical eye

### What to build

You're building two pages, using the sample data.

**The projects page (`/projects`):**

- A responsive grid of cards, one per project
- Each card shows the project's name, description, and how many tasks are
  done out of the total (for example, "1 of 3 done")
- A progress bar on each card
- A friendly message and a nice-looking empty state if there are no
  projects

**The project page (`/projects/<id>`):**

- The project's name and description at the top
- A table of its tasks, with status badges, priority and due date
- Completed tasks struck through
- A small summary above the table (for example, "1 to do, 1 in progress,
  1 done")
- A "Back to projects" button, and a friendly message when there are no
  tasks

### Counting in a template

How do you count the done tasks inside a template? Jinja has filters for
picking items out of a list. This gives you the done tasks:

```
{{ project.tasks|selectattr("status", "equalto", "done")|list }}
```

`selectattr("status", "equalto", "done")` keeps only the items whose
`status` equals `"done"`. Add `|list` to turn the result into a list, and
`|length` to count it:

```
{% set done_count = project.tasks|selectattr("status", "equalto", "done")|list|length %}
{% set total = project.tasks|length %}
```

`{% set %}` stores a value in a variable. A progress percentage then needs
a little care, to avoid dividing by zero for the empty project:

```
{% set percent = (done_count / total * 100)|round|int if total else 0 %}
```

And a Bootstrap progress bar uses it:

```html
<div class="progress" role="progressbar" aria-valuenow="{{ percent }}"
     aria-valuemin="0" aria-valuemax="100">
  <div class="progress-bar" style="width: {{ percent }}%"></div>
</div>
```

### Where does this code go?

Those snippets are Jinja and HTML, so they go in your **templates**, not in
`__init__.py`. Here's exactly where.

**On the projects page.** Open `src/tasktrail/templates/projects.html`. The
`{% set %}` lines have to be **inside the `{% for project in projects %}`
loop**, because they use `project`, which only exists inside the loop. Put
them as the first lines of the loop, above the column `<div>`. The progress
bar goes inside the card, and the "done of total" text goes in the card
footer. Here's the whole loop body, with the new parts marked:

```html
{% for project in projects %}
  {# new: work out the numbers for THIS project #}
  {% set done_count = project.tasks|selectattr("status", "equalto", "done")|list|length %}
  {% set total = project.tasks|length %}
  {% set percent = (done_count / total * 100)|round|int if total else 0 %}

  <div class="col-12 col-md-6 col-lg-4">
    <div class="card h-100">
      <div class="card-body">
        <h2 class="card-title h5">
          <a class="stretched-link text-decoration-none"
             href="{{ url_for('project_detail', project_id=project.id) }}">
            {{ project.name }}
          </a>
        </h2>
        <p class="card-text text-body-secondary">{{ project.description }}</p>

        {# new: the progress bar #}
        <div class="progress" role="progressbar" aria-valuenow="{{ percent }}"
             aria-valuemin="0" aria-valuemax="100">
          <div class="progress-bar" style="width: {{ percent }}%"></div>
        </div>
      </div>
      <div class="card-footer text-body-secondary">
        {# new: replaces the old "N tasks" text #}
        {{ done_count }} of {{ total }} done
      </div>
    </div>
  </div>
{% endfor %}
```

Everything from `<div class="col-12 ...">` down is what you already have
from Lesson 3.4. The `{% set %}` lines, the progress bar and the footer
text are the only changes. The rest of the file (`extends`, the title block,
the `<h1>`, the `{% if projects %}` and the `row`) stays the same.

**On the project page.** Open
`src/tasktrail/templates/project_detail.html`. Here the variable is
`project` (not looped), so the `{% set %}` lines can go at the top of the
`content` block, before the heading. Here's the complete page as it should
look at the end of this lesson, with a summary line added above the table:

```html
{% extends "base.html" %}
{% from "_macros.html" import task_row %}

{% block title %}{{ project.name }} | TaskTrail{% endblock %}

{% block content %}
  {% set todo_count = project.tasks|selectattr("status", "equalto", "todo")|list|length %}
  {% set doing_count = project.tasks|selectattr("status", "equalto", "in_progress")|list|length %}
  {% set done_count = project.tasks|selectattr("status", "equalto", "done")|list|length %}

  <h1>{{ project.name }}</h1>
  <p class="lead">{{ project.description }}</p>

  {% if project.tasks %}
    <p class="text-body-secondary">
      {{ todo_count }} to do, {{ doing_count }} in progress, {{ done_count }} done
    </p>

    <table class="table align-middle">
      <thead>
        <tr><th>Task</th><th>Status</th><th>Priority</th><th>Due</th></tr>
      </thead>
      <tbody>
        {% for task in project.tasks %}
          {{ task_row(task) }}
        {% endfor %}
      </tbody>
    </table>
  {% else %}
    <p class="text-body-secondary">No tasks yet.</p>
  {% endif %}

  <a class="btn btn-outline-primary" href="{{ url_for('project_list') }}">
    Back to projects
  </a>
{% endblock %}
```

A couple of things to notice. `{% set %}` lines belong **inside a block** in
a child template. Anything outside a block is ignored. And a variable you
set inside a `{% for %}` loop only exists inside that loop, which is why
the projects page puts them in the loop and the project page puts them at
the top.

If you'd rather keep your templates tidy, you can compute these numbers in
the route instead and pass them in. Either way works for now. In Module 6
the database will do a lot of this counting for you.

### A friendly nudge toward good design

Before you declare it finished, look at your pages with fresh eyes:

- Can you tell at a glance which tasks are done?
- Is the most important thing on each page the most obvious thing?
- Does it still look good on a narrow window?
- Is there too much text, too little spacing, or too many colours?

Spend a little time improving the layout. Try changing spacing, headings
and colours until it feels easy to read. If you finish early and want a
challenge, try a custom colour theme, a different font from Google Fonts,
or a dark mode (Bootstrap 5.3 supports it with `data-bs-theme="dark"` on
the `<html>` tag).

### Try it

1. Build the projects page and the project page as described.
2. Test with all three sample projects, including the empty one.
3. Test with a very long project name, and a task title with HTML in it.
   Make sure nothing breaks.
4. Look at both pages on a narrow window.
5. Commit your work:

   ```
   git add src
   git commit -m "Build the TaskTrail interface from sample data"
   ```

### If something goes wrong

| What you see                                          | What it probably means                           | What to do                                                           |
|-------------------------------------------------------|--------------------------------------------------|----------------------------------------------------------------------|
| `ZeroDivisionError` or `UndefinedError` in a template | You divided by zero for the empty project        | Use the `if total else 0` guard                                      |
| The progress bar doesn't move                         | The width isn't being set                        | Check `style="width: {{ percent }}%"` and that `percent` is a number |
| The count is always 0                                 | The status text doesn't match                    | The status values are exactly `todo`, `in_progress`, `done`          |
| `TypeError` about a `list` in the template            | You forgot to turn the filter result into a list | Add `\|list` before `\|length`                                       |
| Cards have uneven heights                             | Missing `h-100` on the cards                     | Add `h-100` to each `card`                                           |
| Too much going on in one template                     | The logic has crept into the page                | Move calculations into the route or a macro                          |

### Check yourself

- Do both pages work for all three sample projects?
- Does your empty project look intentional, not broken?
- Can you explain how `selectattr` counts the done tasks?
- Did you look at your pages on a narrow window?

| [← Previous: Lesson 05](05-flash-messages-and-error-pages.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
