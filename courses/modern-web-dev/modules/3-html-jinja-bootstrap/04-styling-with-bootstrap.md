| [← Previous: Lesson 03](03-html-and-css-essentials.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-flash-messages-and-error-pages.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------:|

# Module 03: Jinja Templates, HTML/CSS and Bootstrap
## Lesson 04: Styling with Bootstrap

### What you'll learn

Writing all your own CSS takes ages. **Bootstrap** is a library of
ready-made CSS (and some JavaScript) that gives you a clean design,
responsive layout and good-looking components just by adding class names to
your HTML.

By the end of this lesson you'll be able to:

- Add Bootstrap to your base template
- Use its grid, cards, buttons, badges and spacing classes
- Look up classes in the documentation
- Make a page that rearranges itself on a narrow screen

### Add Bootstrap

You don't install Bootstrap. You link to it. In `base.html`, add this
**before** your own stylesheet in the `<head>`, so your CSS can override
Bootstrap's:

```html
<link
  href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
  rel="stylesheet">
```

And just before the closing `</body>` tag, add Bootstrap's JavaScript,
which makes things like dropdown menus and the collapsing navbar work:

```html
<script
  src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js">
</script>
```

A **CDN** is a network of servers that hosts files like these for everyone.
(You need an internet connection for it to work. In a real project you
might serve your own copy.) Reload any page, and the fonts and spacing
should change immediately. That's Bootstrap.

You'll mostly use the Bootstrap documentation at
[getbootstrap.com](https://getbootstrap.com/docs/5.3/). **Nobody memorizes
class names.** Professionals look them up all the time. Get used to
searching the docs for what you want ("bootstrap card", "bootstrap badge").

### A better layout

Give `base.html` a body that fills the screen and a centered container.
Replace the `<body>` section with:

```html
<body class="d-flex flex-column min-vh-100">
  {% include "_navbar.html" %}

  <main class="container py-4 flex-grow-1">
    {% block content %}{% endblock %}
  </main>

  {% include "_footer.html" %}

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
```

What those classes mean:

- `d-flex flex-column min-vh-100`: the body is a column that's at least
  as tall as the window, so the footer sits at the bottom.
- `container`: centers the content and gives it a sensible maximum width.
- `py-4`: vertical padding. Bootstrap's spacing classes are
  `{property}{sides}-{size}`: `m` is margin, `p` is padding, and `t`, `b`,
  `x`, `y` are top, bottom, left-and-right, up-and-down. The size is 0 to 5.
  So `mb-3` is "margin bottom, size 3".
- `flex-grow-1`: the main area takes all the spare space.

If your `style.css` has the `main { max-width ... }` rule from the last
lesson, delete it. Bootstrap's container does that job now.

Replace `_navbar.html` with a real Bootstrap navbar:

```html
<nav class="navbar navbar-expand-md bg-body-tertiary border-bottom">
  <div class="container">
    <a class="navbar-brand fw-bold" href="{{ url_for('home') }}">TaskTrail</a>
    <button class="navbar-toggler" type="button"
            data-bs-toggle="collapse" data-bs-target="#nav">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="nav">
      <ul class="navbar-nav me-auto">
        <li class="nav-item">
          <a class="nav-link" href="{{ url_for('project_list') }}">Projects</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" href="{{ url_for('about') }}">About</a>
        </li>
      </ul>
    </div>
  </div>
</nav>
```

Narrow your window and the navbar collapses into a menu button. That's
Bootstrap being responsive for you.

And tidy `_footer.html`:

```html
<footer class="border-top py-3 text-center text-body-secondary">
  <small>TaskTrail, built while learning web development.</small>
</footer>
```

### The grid and cards

Bootstrap lays things out with a 12-column **grid**. You make a `row`, then
put `col` elements in it, and say how many of the 12 columns each should
use at each screen size. Let's show projects as cards.

Replace the **entire contents** of
`src/tasktrail/templates/projects.html` with the following. This swaps out
the bulleted list (and the per-project task list and macro import from the
last lesson) for cards. The cards only show a task count, so the macro isn't
needed on this page any more:

```html
{% extends "base.html" %}

{% block title %}Projects | TaskTrail{% endblock %}

{% block content %}
  <h1 class="mb-4">Projects</h1>

  {% if projects %}
    <div class="row g-4">
      {% for project in projects %}
        <div class="col-12 col-md-6 col-lg-4">
          <div class="card h-100">
            <div class="card-body">
              <h2 class="card-title h5">
                <a class="stretched-link text-decoration-none"
                   href="{{ url_for('project_detail', project_id=project.id) }}">
                  {{ project.name }}
                </a>
              </h2>
              <p class="card-text text-body-secondary">
                {{ project.description }}
              </p>
            </div>
            <div class="card-footer text-body-secondary">
              {{ project.tasks|length }} tasks
            </div>
          </div>
        </div>
      {% endfor %}
    </div>
  {% else %}
    <p class="text-body-secondary">You don't have any projects yet.</p>
  {% endif %}
{% endblock %}
```

Notice the structure, from the outside in: a `row` holds one `col` per
project, and each `col` holds one `card`. The `{% if projects %}` sits
**outside** the row, so the "no projects" message isn't squeezed into a grid
column. If your page looks wrong, compare your nesting with this: every
`<div>` that opens must close in the right place.

The column classes are the clever part:

- `col-12`: on small screens, each card takes all 12 columns, so one per
  row.
- `col-md-6`: from medium screens up, 6 of 12, so two per row.
- `col-lg-4`: from large screens up, 4 of 12, so three per row.

Drag your browser window wider and narrower, and watch the cards reflow.
`g-4` adds gaps between them, and `h-100` makes all cards in a row the same
height.

### Badges and buttons

Show task status with a coloured **badge**. A macro is the right place to
do that. Replace the contents of `_macros.html` (the new `task_row` macro
takes over from the earlier `task_item`):

```html
{% macro status_badge(status) %}
  {% if status == "done" %}
    <span class="badge text-bg-success">Done</span>
  {% elif status == "in_progress" %}
    <span class="badge text-bg-warning">In progress</span>
  {% else %}
    <span class="badge text-bg-secondary">To do</span>
  {% endif %}
{% endmacro %}

{% macro task_row(task) %}
  <tr>
    <td class="{{ 'task-done' if task.status == 'done' else '' }}">
      {{ task.title }}
    </td>
    <td>{{ status_badge(task.status) }}</td>
    <td>{{ task.priority }}</td>
    <td>{{ task.due }}</td>
  </tr>
{% endmacro %}
```

Use it in `project_detail.html` with a Bootstrap table:

```html
{% extends "base.html" %}
{% from "_macros.html" import task_row %}

{% block title %}{{ project.name }} | TaskTrail{% endblock %}

{% block content %}
  <h1>{{ project.name }}</h1>
  <p class="lead">{{ project.description }}</p>

  {% if project.tasks %}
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

(One catch: when a macro in `_macros.html` calls another macro in the same
file, as `task_row` calls `status_badge`, it works fine. You only need to
import `task_row`.)

Buttons are `btn` plus a colour: `btn-primary`, `btn-success`,
`btn-outline-secondary`, and so on. The colours are consistent across
badges, buttons and alerts: `primary`, `secondary`, `success`, `danger`,
`warning`, `info`.

### Try it

1. Add Bootstrap's CSS and JS to `base.html`, and update the navbar and
   footer.
2. Show projects as cards in a responsive grid. Check that it shows one,
   two and three columns as you resize.
3. Use badges for status and a table for tasks.
4. Find a Bootstrap component in the docs that we haven't used (an
   "alert", a "list group" or a "progress bar") and add one to a page.
5. Put a few of your own tweaks in `static/style.css`, such as a
   custom colour for the navbar brand.
6. Commit:

   ```
   git add src
   git commit -m "Style the interface with Bootstrap"
   ```

### If something goes wrong

| What you see                                                  | What it probably means                                                                                        | What to do                                                                                                                                     |
|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| The page looks unstyled after adding Bootstrap                | The CDN link failed to load                                                                                   | Check you're online. In dev tools' **Network** tab, look for a failed request to `cdn.jsdelivr.net` and check the link for typos               |
| The navbar menu button doesn't work                           | The Bootstrap JavaScript isn't loaded                                                                         | Add the `<script>` tag just before `</body>`                                                                                                   |
| Your CSS doesn't override Bootstrap                           | Your stylesheet is linked before Bootstrap, or the selector is weaker                                         | Link your stylesheet **after** Bootstrap, and make your selector more specific                                                                 |
| The cards don't line up in columns, or the page looks mangled | Columns aren't directly inside a `row`, a `<div>` is unclosed, or parts of the old list are still in the file | Replace the whole of `projects.html` with the version in this lesson, and check the nesting: `row` contains `col-...`, which contains the card |
| Badges have no colour                                         | You used an older class name                                                                                  | Bootstrap 5.3 uses `text-bg-success`, not `badge-success`                                                                                      |
| A class doesn't work                                          | A typo, or it comes from a different Bootstrap version                                                        | Search the 5.3 documentation for the class                                                                                                     |
| `UndefinedError` or the macro prints nothing                  | The macro isn't imported                                                                                      | Add `{% from "_macros.html" import task_row %}`                                                                                                |

### Check yourself

- Does your project list show one, two or three cards per row as you resize?
- Can you read `mb-3`, `py-4` and `col-md-6` and say what each does?
- Where would you look to find out how to add a progress bar?
- Why is Bootstrap linked before your own stylesheet?

| [← Previous: Lesson 03](03-html-and-css-essentials.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-flash-messages-and-error-pages.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------------:|
