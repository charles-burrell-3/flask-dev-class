| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-flask-wtf-forms.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------:|

# Module 04: Forms and Validation
## Lesson 01: HTML forms and POST

### What you'll learn

(New to Module 4? Read `00-module-04-overview.md` first, and make sure
you're on your `module-04` branch.)

Every time you've logged in, searched, or posted a comment on a website,
you used an HTML form. Forms are how a browser sends information to a
server. In this lesson you'll build one by hand, with no helper libraries,
so you can see exactly what's happening before Flask-WTF does the work for
you in the next lesson.

By the end of this lesson you'll be able to:

- Build an HTML form that sends data to a Flask route
- Explain the difference between GET and POST
- Read submitted data in Flask with `request.form`
- See a form submission in your browser's developer tools
- Describe what CSRF is, and why unprotected forms are risky

### Nothing to install

This lesson uses only what you already have.

### Anatomy of a form

Here's a small form. You don't need to type it yet:

```html
<form method="post" action="/projects/new">
  <label for="name">Name</label>
  <input type="text" id="name" name="name">

  <label for="description">Description</label>
  <textarea id="description" name="description"></textarea>

  <button type="submit">Create</button>
</form>
```

Let's take it piece by piece:

- `<form>` wraps everything. Its `method` says *how* to send the data, and
  its `action` says *where* to send it (an address in your app).
- `<label>` is the text that describes a field. Its `for` attribute matches
  the `id` of its field, which makes clicking the label focus the field. It
  also helps people using screen readers. Always use labels.
- `<input>` is a one-line field. `type="text"` is the most common kind.
  Others include `email`, `password`, `number` and `date`.
- `<textarea>` is a multi-line field.
- `<button type="submit">` sends the form.

The most important attribute is easy to miss: **`name`**. The browser sends
each field's value labelled with its `name`. The `id` is for labels and
CSS, but only `name` matters to your Python code. A field without a `name`
isn't sent at all.

### GET versus POST

A form can send its data in two ways, chosen with `method`:

- **GET** puts the data in the address: `/search?q=flask`. Anyone can see
  it, it ends up in the browser history, and it can be bookmarked. Use GET
  for things that just *look something up*, like a search.
- **POST** puts the data in the body of the request, out of sight. Use POST
  for anything that *changes something*: creating, editing, deleting, and
  logging in.

Try the difference now. Make a throwaway route, so you can see it for
yourself. Open `src/tasktrail/__init__.py` and add this at the bottom:

```python
@app.route("/form-test", methods=["GET", "POST"])
def form_test():
    if request.method == "POST":
        return jsonify(method="POST", data=request.form.to_dict())
    return """
        <h2>GET form</h2>
        <form method="get" action="/form-test">
          <input type="text" name="q">
          <button type="submit">Send with GET</button>
        </form>

        <h2>POST form</h2>
        <form method="post" action="/form-test">
          <input type="text" name="q">
          <button type="submit">Send with POST</button>
        </form>
    """
```

(We're returning a string of HTML here just for a quick experiment. Real
pages use templates. This route is temporary, and you'll delete it at the
end of the lesson.)

Run `make run` and visit `http://127.0.0.1:8000/form-test`. Type "flask"
into each form and submit it. Compare:

- The **GET** form takes you to `/form-test?q=flask`. Your text is right
  there in the address bar. Because the route sees a GET request, it shows
  the forms again.
- The **POST** form takes you to `/form-test` with a clean address, and the
  page shows JSON containing your text. The data travelled in the body.

Two details in the Python are worth noticing:

- `methods=["GET", "POST"]` tells Flask the route accepts both. Without it,
  the route only answers GET, and submitting a POST form gives you
  **405 Method Not Allowed**.
- `request.method` tells you which one arrived, so one function can show
  the form on GET and handle it on POST. This is the pattern you'll use all
  module.

### Watch a submission in the dev tools

Seeing is believing. Open the developer tools (`F12`), click the
**Network** tab, and submit the POST form again. Click the request named
`form-test` (the one with method `POST`) and look at:

- **Headers**: the request method is `POST`, and the status is `200`.
- **Payload** (or **Request**, depending on your browser): the form data,
  shown as `q: flask`. This is what `request.form` gives your code.

Now submit the GET form and look at the same request. The data shows up in
the address, under "Query String Parameters". That's what `request.args`
reads, as you saw in Module 2.

### Why only GET and POST?

HTML forms can only send GET and POST. There's no `method="delete"`. So
when we build "delete project" later in this module, it will be a POST
form that goes to a delete route. That's normal in Flask apps, and you'll
see it in Lesson 4.5.

### Build the real form: new project

Now let's build something real: a form for creating a project. This time we
use a proper template with Bootstrap styling.

**Step 1: the template.** Create
`src/tasktrail/templates/project_form.html`:

```html
{% extends "base.html" %}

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

  <form method="post" action="{{ url_for('project_new') }}">
    <div class="mb-3">
      <label for="name" class="form-label">Name</label>
      <input type="text" class="form-control" id="name" name="name">
    </div>

    <div class="mb-3">
      <label for="description" class="form-label">Description</label>
      <textarea class="form-control" id="description" name="description"
                rows="3"></textarea>
    </div>

    <button type="submit" class="btn btn-primary">Create project</button>
    <a class="btn btn-outline-secondary"
       href="{{ url_for('project_list') }}">Cancel</a>
  </form>
{% endblock %}
```

A few things to notice:

- It extends the base layout like every other page.
- `action="{{ url_for('project_new') }}"` builds the form's address from
  the route's function name, so it can't go out of date.
- `form-label`, `form-control` and `mb-3` are Bootstrap classes that style
  and space the fields.
- The `{% if submitted %}` block shows what was sent. It's scaffolding to
  help us see what's going on, and we'll replace it later in the module.
- `submitted.items()` gives the form's names and values, so the loop lists
  them. (It's the same idea as looping over a dictionary in Python.)

**Step 2: the route.** In `src/tasktrail/__init__.py`, find the placeholder
`project_new` route you wrote in Module 2 (the one that returns a line of
text saying a form will go here). Replace it with this. If you don't have
one, just add it. Put it next to your other `/projects` routes:

```python
@app.route("/projects/new", methods=["GET", "POST"])
def project_new():
    if request.method == "POST":
        name = request.form.get("name", "")
        description = request.form.get("description", "")
        print("Received a new project:", name, "|", description)
        return render_template("project_form.html", submitted=request.form)
    return render_template("project_form.html", submitted=None)
```

Let's read it:

- On a **GET** (someone visiting the page), it shows the empty form.
- On a **POST** (someone submitting it), it reads the two fields with
  `request.form.get("name", "")`. `.get` takes a field name and a fallback
  to use if it's missing, so a missing field gives an empty string instead
  of a crash.
- `print(...)` writes to the terminal where `make run` is running, so you
  can watch the data arrive. This is a handy debugging trick.
- It then shows the same page again, with `submitted` set so the template
  displays what came in.

(Make sure `request` and `render_template` are both in your
`from flask import ...` line at the top.)

**Step 3: a link to the form.** People need a way to reach the page. Open
`src/tasktrail/templates/projects.html`. Find the line near the top of the
content block:

```html
<h1 class="mb-4">Projects</h1>
```

Replace that single line with:

```html
<div class="d-flex justify-content-between align-items-center mb-4">
  <h1 class="mb-0">Projects</h1>
  <a class="btn btn-primary" href="{{ url_for('project_new') }}">New project</a>
</div>
```

That puts the heading on the left and a "New project" button on the right
(`d-flex` lines them up in a row, and `justify-content-between` pushes them
to opposite ends). Nothing else in the file changes.

**Step 4: try it.** Visit `/projects`, click **New project**, fill in a name
and a description, and submit. You should see:

- the page reloads with a blue box listing what you submitted, and
- a line in your terminal: `Received a new project: ...`

The project isn't saved anywhere yet. We'll store it in Lesson 4.4. For now,
the goal is just to prove the data reaches your Python.

Try one more experiment. After submitting, **reload the page** (`F5`). Your
browser warns you it's about to "resubmit the form", and if you continue, it
sends the same data again. That's a classic bug source with POST forms, and
we'll solve it properly in Lesson 4.4.

### What is CSRF?

Our form works, but there's a security problem lurking, and you should see
it for yourself.

**CSRF** stands for *cross-site request forgery*. Here's the idea.
Imagine TaskTrail has users who log in (it will, in Module 7). While you're
logged in, your browser automatically attaches your login cookie to *every*
request it sends to TaskTrail, including requests triggered by some other
website. So if a malicious page can make your browser send a POST to
TaskTrail, TaskTrail will think *you* did it. The attacker never learns your
password. They just borrow your logged-in browser.

Let's see how easy that is. Create a file named `evil.html` **outside** your
project, on your Desktop for example, with this inside:

```html
<h1>You've won a prize!</h1>
<form method="post" action="http://127.0.0.1:8000/projects/new">
  <input type="hidden" name="name" value="Posted by a stranger">
  <input type="hidden" name="description" value="You never typed this.">
  <button type="submit">Claim your prize</button>
</form>
```

Double-click the file to open it in your browser, and click the button.
Your TaskTrail app receives the POST and happily accepts it. Check the
terminal and you'll see `Received a new project: Posted by a stranger | ...`.
That page isn't part of your site at all, but your app couldn't tell the
difference.

Right now it's harmless, because there's no login and nothing is saved. But
once users and real data arrive, this would let any website on the internet
create, change or delete things on a logged-in user's behalf.

The defence is a **CSRF token**: a secret, random value that your server puts
inside every form it serves, and checks when the form comes back. A page
on another website can't see the token, so it can't include it, and your
server rejects the forged request. You'll add this in the next lesson, and
Flask-WTF does it for you with one line.

Delete `evil.html` when you're done.

### Clean up

Remove the temporary `/form-test` route from `__init__.py`. You've learned
what you needed from it. Then commit your work:

```
git add src
git commit -m "Add a hand-built new project form"
```

### Try it

Do these on your own to check that it's sunk in:

1. Add a third field to the form, such as a `colour` text input, and make
   the page show it in the "You submitted" box.
2. Change the form to `method="get"` and submit it. What happens to the
   address? What does your route do, and why? (Hint: look at which
   methods the route accepts and what it checks.) Change it back.
3. Remove the `name="name"` attribute from the first input and submit.
   What does the terminal show? Put it back.
4. Open the Network tab and find the form data for one submission.
5. Leave the page, and use the browser's back button. What do you see?

### If something goes wrong

| What you see                                                 | What it probably means                                                        | What to do                                                                                          |
|--------------------------------------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| `405 Method Not Allowed` when you submit                     | The route doesn't accept POST                                                 | Add `methods=["GET", "POST"]` to the route's decorator                                              |
| `400 Bad Request` with `BadRequestKeyError`                  | Your code used `request.form["x"]` and no field named `x` was sent            | Check the field's `name` attribute matches. Use `request.form.get("x", "")` to be safe              |
| A field's value is always empty                              | The input has no `name`, or it's misspelled                                   | Every field needs a `name`, and your code must use the same one                                     |
| Nothing happens when you click Create                        | The button is outside the `<form>`, or the form tag isn't closed              | Check the `<button>` sits between `<form>` and `</form>`                                            |
| Submitting goes to the wrong page, or a 404                  | `action` is wrong                                                             | Use `action="{{ url_for('project_new') }}"`, or leave `action` out to post back to the same address |
| `jinja2.exceptions.UndefinedError: 'submitted' is undefined` | The route didn't pass `submitted`                                             | Pass `submitted=None` on GET, and `submitted=request.form` on POST                                  |
| `BuildError: Could not build url for endpoint 'project_new'` | The route function isn't named `project_new`                                  | Check the function name, or the name inside `url_for`                                               |
| The "New project" button doesn't appear                      | `projects.html` wasn't changed, or the browser cached it                      | Check the edit, then hard-reload with `Ctrl` + `Shift` + `R` (`Command` + `Shift` + `R`)            |
| The terminal shows nothing when you submit                   | You're looking at the wrong terminal, or the route returns before the `print` | The `print` output shows in the terminal running `make run`                                         |
| `evil.html` gets a "connection refused" error                | The app isn't running                                                         | Start it with `make run`, then try again                                                            |

### Check yourself

- What's the difference between GET and POST, and when do you use each?
- Which form attribute determines the name your Python code uses to read a
  value?
- What does `request.form.get("name", "")` do that `request.form["name"]`
  doesn't?
- Why does reloading a page after a POST show a warning?
- In your own words: what is CSRF, and what stops it?
- Did the `evil.html` page manage to submit to your app? What does that
  tell you?

### What's next

You have a working form, but it's doing a lot by hand: writing every field
in HTML, with no checks, and no protection from forged requests. In Lesson
4.2 you'll install **Flask-WTF**, which lets you describe a form as a Python
class, renders it for you, and adds the CSRF token we just talked about.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-flask-wtf-forms.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------:|
