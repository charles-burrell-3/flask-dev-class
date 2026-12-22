| [← Previous: Lesson 04](04-styling-with-bootstrap.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-build-the-tasktrail-interface.md) |
|:------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------:|

# Module 03: Jinja Templates, HTML/CSS and Bootstrap
## Lesson 05: Flash messages and error pages

### What you'll learn

Good apps talk back. When you save something, you want a message to say
so. When something goes wrong, you want a helpful page, not a bare error.
In this lesson you'll add both.

By the end of this lesson you'll be able to:

- Show one-time **flash messages** to users
- Explain why flash messages need a `SECRET_KEY`
- Replace Flask's default error pages with your own

### Flash messages

A **flash message** is a note that appears on the next page the user sees,
and then disappears. It's perfect for "Project created!" after a form
submission and redirect. You'll use it a lot in Module 4.

In Python, you call `flash(message, category)`. In templates, you read
them with `get_flashed_messages()`. Let's set up the template side first.
Create `templates/_flashes.html`:

```html
{% with messages = get_flashed_messages(with_categories=true) %}
  {% for category, message in messages %}
    <div class="alert alert-{{ category }} alert-dismissible fade show"
         role="alert">
      {{ message }}
      <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    </div>
  {% endfor %}
{% endwith %}
```

The categories match Bootstrap's colours: success, info, warning, danger. 
Now we need to include it in the layout. Flash messages should appear on every page, so they go in the base template, not in a child page. 
Open src/tasktrail/templates/base.html and find the <main> element in the <body>, the one that wraps {% block content %}. 
It sits between the navbar include and the footer include. 
Add the new include on the line directly above {% block content %}{% endblock %}, inside <main>:

```html
<body class="d-flex flex-column min-vh-100">
  {% include "_navbar.html" %}

  <main class="container py-4 flex-grow-1">
    {% include "_flashes.html" %}          {# <-- add this line #}
    {% block content %}{% endblock %}
  </main>

  {% include "_footer.html" %}

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
```

### Why `SECRET_KEY`?

Flash messages have to survive the redirect from one page to the next.
Flask stores them in the user's **session**, a small piece of data kept in
a cookie in the browser. To stop people tampering with that cookie, Flask
**signs** it using a secret key only your server knows. No key, no
sessions, and no flash messages.

Add one to your app, just after `app = Flask(__name__)`:

```python
app.config["SECRET_KEY"] = "dev-only-not-a-real-secret"
```

Careful here. This is a made-up value that's only fine **for learning on
your own computer**. A real secret key must be long, random, and never
written in your code or committed to Git. You'll set one up properly, from
an environment variable, in Module 8. Until then, don't deploy this
anywhere.

### Trying it out

Add a route that flashes a message and redirects. Update the Flask
import to include `flash`:

```python
@app.route("/flash-demo")
def flash_demo():
    flash("This is a success message!", "success")
    flash("And this one is a warning.", "warning")
    return redirect(url_for("project_list"))
```

Visit `/flash-demo`. You're redirected to the project list, where two
coloured alerts appear. Reload the page, and they're gone. That's the
"one-time" part. Try the other categories too: `info` and `danger`.

### Custom error pages

At the moment a missing page shows Flask's plain default 404. Let's make it
friendly. Create `templates/404.html`:

```html
{% extends "base.html" %}

{% block title %}Page not found | TaskTrail{% endblock %}

{% block content %}
  <div class="text-center py-5">
    <h1 class="display-4">404</h1>
    <p class="lead">We couldn't find that page.</p>
    <a class="btn btn-primary" href="{{ url_for('home') }}">Go home</a>
  </div>
{% endblock %}
```

Then register it in `__init__.py` with an **error handler**:

```python
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404
```

The `, 404` at the end matters. It makes sure the response *status code* is
still 404, not 200. (Browsers don't care, but search engines and tools like
`curl` do.) Visit `/nonsense` and `/projects/99` to see it.

You can do the same for 500 errors (something broke on the server). Create
a simple `500.html` that extends the base and says "Something went wrong on
our side", and add:

```python
@app.errorhandler(500)
def server_error(error):
    return render_template("500.html"), 500
```

To test it, temporarily add a route that does `1 / 0`. In debug mode
you'll still see Flask's debug page instead of yours. That's expected, as
debug mode takes over for errors. Remove the test route afterwards.

### Try it

1. Create `_flashes.html` and include it in the base layout.
2. Set the `SECRET_KEY` and add the `/flash-demo` route. Check that the
   messages show once and vanish on reload.
3. Create `404.html` and register the handler. Check `/nonsense`.
4. Use `curl -i` (or `curl.exe -i` on Windows) on `/nonsense` and confirm
   the status line says `404`.
5. Add the 500 page.
6. Commit:

   ```
   git add src
   git commit -m "Add flash messages and error pages"
   ```

### If something goes wrong

| What you see                                                             | What it probably means                                                                      | What to do                                                            |
|--------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| `RuntimeError: The session is unavailable because no secret key was set` | `SECRET_KEY` is missing                                                                     | Set `app.config["SECRET_KEY"] = ...` right after creating the app     |
| The flash message never appears                                          | The `_flashes.html` include is missing, or you didn't redirect to a page that uses the base | Check the include in `base.html`, and that the destination extends it |
| The message appears twice                                                | You included `_flashes.html` twice                                                          | Include it only once, in the base layout                              |
| `NameError: name 'flash' is not defined`                                 | Missing import                                                                              | Add `flash` to the `from flask import ...` line                       |
| The alert has no colour                                                  | The category isn't one of Bootstrap's                                                       | Use `success`, `info`, `warning` or `danger`                          |
| Your 404 page doesn't show                                               | The handler isn't registered, or the URL isn't actually a 404                               | Check the decorator is `@app.errorhandler(404)` and restart the app   |
| `curl` shows `200` for a missing page                                    | You left off `, 404`                                                                        | Return `render_template(...), 404`                                    |

### Check yourself

- Why do flash messages need a `SECRET_KEY`?
- Why is the key in our code only OK for now?
- What does the `, 404` after `render_template` do?
- Do your flash messages disappear when you reload?

| [← Previous: Lesson 04](04-styling-with-bootstrap.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-build-the-tasktrail-interface.md) |
|:------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------:|
