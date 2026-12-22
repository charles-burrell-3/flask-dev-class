| [← Previous: Lesson 02](02-your-first-flask-app.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-requests-and-responses.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

# Module 02: Your First Flask App
## Lesson 03: Routing in depth

### What you'll learn

A **route** connects an address to a function. TaskTrail will have many of
them, such as a list of projects, a single project, and a page to add one.
This lesson shows you how routes can hold variables, accept different kinds
of requests, and link to each other.

By the end of this lesson you'll be able to:

- Use variables in a route
- Restrict a route to certain methods
- Build addresses with `url_for` and redirect between routes

### Variables in routes

Add these routes to `src/tasktrail/__init__.py`:

```python
@app.route("/projects")
def project_list():
    return "All projects will go here."


@app.route("/projects/<int:project_id>")
def project_detail(project_id):
    return f"Details for project number {project_id}."
```

The `<int:project_id>` part is a **variable**. Whatever number appears in
that spot in the address is handed to your function as `project_id`. The
`int:` is a **converter**. It says "only match whole numbers".

Try these addresses:

- `/projects/3` shows "Details for project number 3."
- `/projects/abc` shows a **404 Not Found**

That second one is a feature, not a bug. Because of the converter, a
non-number never reaches your function, so you don't have to check for it.
There are other converters too, such as `string` (the default) and `path`.

### Methods

By default, a route answers `GET` requests. Later you'll have forms, which
send `POST` requests. A route can say which methods it accepts:

```python
@app.route("/projects/new", methods=["GET", "POST"])
def project_new():
    return "A form to create a project will go here."
```

You'll fill this in properly in Module 3. For now it shows that one address
can handle more than one kind of request.

### Building addresses with `url_for`

It's tempting to write addresses by hand, like `"/projects/3"`. But if you
rename a route later, every hand-written address breaks. Instead, ask Flask
to build the address from the function's name:

```python
from flask import Flask, redirect, url_for


@app.route("/go-to-projects")
def go_to_projects():
    return redirect(url_for("project_list"))


@app.route("/go-to-first-project")
def go_to_first_project():
    return redirect(url_for("project_detail", project_id=1))
```

`url_for("project_list")` returns `"/projects"`. For a route with a
variable, you pass the value by name. `redirect` sends the browser to
another address, using a 302 status code. You can watch it happen in the
Network tab.

(Don't forget to update the first line of `__init__.py` so it imports `redirect`
and `url_for` alongside `Flask`.)

### Try it

1. Add all the routes above, and visit each in your browser.
2. Visit `/projects/abc`, and explain to yourself why you got a 404.
3. Visit `/go-to-first-project` and watch the address change. In the
   Network tab, find the 302 response and the redirect that follows.
4. Commit:

   ```
   git add src
   git commit -m "Add project routes and redirects"
   ```

### If something goes wrong

| What you see                                            | What it probably means                                         | What to do                                                                 |
|---------------------------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------------------|
| `NameError: name 'redirect' is not defined`             | You didn't import it                                           | Update the import: `from flask import Flask, redirect, url_for`            |
| `BuildError: Could not build url for endpoint`          | The name you gave `url_for` doesn't match a function           | `url_for` takes the **function name**, not the address. Check the spelling |
| Two routes with the same function name                  | Python and Flask use the function name as the route's identity | Give every function in a Flask app a unique name                           |
| `/projects/3` shows a 404                               | The route is missing or mistyped                               | Check the decorator and the converter `<int:project_id>`                   |
| `TypeError: ... missing 1 required positional argument` | The function's parameter doesn't match the name in the route   | Make the variable name in `<...>` and in the function identical            |

### Check yourself

- Can you say what `<int:project_id>` does, and why `/projects/abc` gives a
  404?
- Why is `url_for` better than writing the address by hand?
- Did you see the redirect (a 302 followed by a 200) in your Network tab?

| [← Previous: Lesson 02](02-your-first-flask-app.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-requests-and-responses.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|
