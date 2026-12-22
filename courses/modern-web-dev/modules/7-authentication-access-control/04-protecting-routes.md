| [← Previous: Lesson 03](03-registration-and-login.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-ownership-and-data-scoping.md) |
|:------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|

# Module 07: Authentication and Access Control
## Lesson 04: Protecting routes

## What you'll learn

People can log in now, but nothing *needs* them to. A visitor who has never heard of
your site can open `/projects` and read, change or delete anything. In this lesson
you'll lock the private pages, so that anyone who isn't logged in is sent to the login
page instead.

You'll also solve a small usability problem, and in doing so meet a classic web
security trap. When someone is sent to log in, they should land back on the page they
wanted afterwards. That means passing the address along, and an address that comes from
the outside world can't be trusted.

By the end of this lesson you'll be able to:

- Protect a route with `@login_required`
- Explain what happens when an anonymous visitor reaches one
- Decide which routes should be public and which private
- Redirect people back to the page they wanted, using the `next` parameter
- Explain what an **open redirect** is, and why it's dangerous
- Validate a `next` address, and test your validation
- Say what `login_required` does *not* protect you from

There's nothing new to install. Make sure you're on your `module-07` branch.

## What `@login_required` does

Flask-Login gives you a **decorator**. Put it on a route function, and the function only
runs for logged-in users. For anyone else, Flask-Login steps in before your code runs,
and does three things:

1. It **redirects** the visitor to the login page. That's the route you named in
   `login_manager.login_view` in Lesson 7.3.
2. It adds the page they wanted to the address, as `?next=/projects`.
3. It **flashes a message**, such as "Please log in to access this page.", with the
   category we set (`info`).

Here's what it looks like:

```python
@app.route("/projects")
@login_required
def project_list():
    ...
```

The **order** matters. `@app.route(...)` must be the outermost decorator, at the top,
and `@login_required` goes between it and the function. If you swap them, Flask
registers the *unprotected* function, and your protection silently does nothing. It's
one of the easiest security mistakes to make, so it's worth checking each time.

## Which routes should be private?

Before you add a decorator everywhere, decide what's what. Go through your routes:

| Route                        | Public or private? | Why                                 |
|------------------------------|--------------------|-------------------------------------|
| `/` (home)                   | Public             | A landing page. Everyone can see it |
| `/about`                     | Public             | Same                                |
| `/login`                     | Public             | You can't require a login to log in |
| `/register`                  | Public             | Same                                |
| `/logout`                    | Either             | It only changes your own session    |
| Everything under `/projects` | **Private**        | It's people's data                  |

The safest rule is **private by default**: when you add a route, ask "why would this be
public?", rather than "why would this be private?" Forgetting to protect a page is a
far worse mistake than protecting one that didn't need it.

## Step 1: protect the routes

Open `src/tasktrail/__init__.py`. Add `login_required` to the Flask-Login import:

```python
from flask_login import (
    LoginManager,
    current_user,
    login_required,
    login_user,
    logout_user,
)
```

Now add `@login_required` **directly under `@app.route(...)`**, on each of these eight
routes: `project_list`, `project_detail`, `project_new`, `task_new`, `project_edit`,
`task_edit`, `project_delete` and `task_delete`. For example:

```python
@app.route("/projects/new", methods=["GET", "POST"])
@login_required
def project_new():
    ...
```

For the routes with a long `@app.route(...)` over several lines, the new line goes
after the closing parenthesis:

```python
@app.route(
    "/projects/<int:project_id>/tasks/<int:task_id>/edit",
    methods=["GET", "POST"],
)
@login_required
def task_edit(project_id, task_id):
    ...
```

Leave `home`, `about`, `register`, `login` and `logout` alone.

While you're in `__init__.py`, give the message a friendlier wording. Add this line next
to the other `login_manager` settings:

```python
login_manager.login_message = "Please log in to see that page."
```

## Step 2: watch it work

Start the app, log out if you're logged in, and visit
<http://localhost:8000/projects>. You'll be sent to the login page, and the address
bar will say something like:

```
http://localhost:8000/login?next=%2Fprojects
```

with the blue message showing. (`%2F` is just an encoded `/`, so `next=/projects`.) You
can see the redirect for yourself with `curl`:

**macOS (Terminal):**

```bash
curl -i http://localhost:8000/projects
```

**Windows (PowerShell):**

```powershell
curl.exe -i http://localhost:8000/projects
```

The first line says `302 FOUND`, and there's a `Location: /login?next=/projects`
header. Notice that the `next` value is a **relative path**, and has no website name in
it. That will matter in a moment.

Now log in. You'll land on the projects page, because your login code ends with
`redirect(url_for("project_list"))`. But you wanted a page you chose, and the redirect
ignored `next`. Let's fix that, carefully.

## The trap: open redirects

The obvious fix is one line:

```python
return redirect(request.args.get("next"))    # DON'T
```

Don't do that. The `next` value comes from the **address bar**, and anyone can write
anything there. Imagine an attacker sends you an email:

> *Your TaskTrail account needs attention:*
> `http://localhost:8000/login?next=https://tasktrail-login.evil.example/`

The link points at the **real** TaskTrail, so it looks trustworthy, and your browser's
padlock agrees. You log in, successfully. Then the app obediently sends you to
`next`, and you're on `evil.example`, which looks just like TaskTrail and says "Your
session expired, please enter your password again". You do, and the attacker has it.

That's an **open redirect**: a site that will send people to *any* address it's handed.
It looks small, but it turns your good reputation into a weapon. It's one of the most
common web vulnerabilities, and security reviewers look for it.

The fix is to only follow a `next` that is **a path on our own site**. It must not have
a scheme (`https:`) or a host (`evil.example`) in it.

## Step 3: a safe redirect function

Create a new file, `src/tasktrail/security.py`:

```python
from urllib.parse import urlsplit


def safe_next_url(target):
    """Return target if it is a path on this site, otherwise None.

    Used after login, to send people back to the page they asked for. The value
    comes from the address bar, so it must never be trusted.
    """
    if not target:
        return None

    # Backslashes and control characters are used to disguise addresses.
    # Some browsers treat "/\evil.example" like "//evil.example".
    if "\\" in target or any(ord(char) < 32 for char in target):
        return None

    parts = urlsplit(target)

    # A scheme ("https:") or a host ("//evil.example") means another site.
    if parts.scheme or parts.netloc:
        return None

    # It must be an absolute path on this site, and not start with "//".
    if not target.startswith("/") or target.startswith("//"):
        return None

    return target
```

Let's read it. It's short, but every line is there because of a real trick:

- An empty or missing `next` is simply `None`, which means "no page was asked for".
- **Backslashes and control characters** are rejected, because browsers can be fooled
  into treating `/\evil.example` as `//evil.example`, a different website.
- `urlsplit` cuts an address into parts. If it finds a **scheme** (`https`, `javascript`,
  and so on) or a **netloc** (a website name), the address points somewhere else.
- Finally the address must start with a single `/`, a path on *this* site. `//evil.example`
  starts with a slash, but it means "same scheme, different host", so it's refused
  explicitly.

This is a **safelist**: instead of trying to list every bad address, we only accept
what we know is good, and refuse the rest.

Now **test it**, because a security check you haven't tried is only a hope. Open a Python
prompt, with `uv run python`, and run this:

```python
>>> from tasktrail.security import safe_next_url
>>> tests = [
...     "/projects", "/projects/1?x=1",
...     "https://evil.example/", "//evil.example", "/\\evil.example",
...     "javascript:alert(1)", "projects", "evil.example", "", None,
... ]
>>> for t in tests:
...     print(repr(t), "->", repr(safe_next_url(t)))
```

You should see the first two come back unchanged, and the other eight come back as
`None`. If you want to be thorough, make up three more tricks of your own and try
them.

## Step 4: use it in the login route

In `__init__.py`, import the function:

```python
from .security import safe_next_url
```

And change the successful branch of the `login` route. Here's the whole route again,
with the change:

```python
@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("project_list"))

    form = LoginForm()

    if form.validate_on_submit():
        user = find_user_by_email(form.email.data)
        if user is not None and user.check_password(form.password.data):
            login_user(user)
            flash(f"Welcome back, {user.username}!", "success")
            next_url = safe_next_url(request.args.get("next"))
            return redirect(next_url or url_for("project_list"))
        flash("Incorrect email or password.", "danger")

    return render_template("login.html", form=form)
```

If `next` is a safe path, we go there. If it's missing, or fails the check, `next_url`
is `None`, and the `or` falls back to the project list. Nothing bad happens, so there's
no need to show an error, and the attacker learns nothing.

One more thing makes this work. Your login form has no `action`, so it posts back to
**the address it came from**, including the `?next=...` part. That's how `next` survives
the trip from the GET that showed the form, to the POST that submits it. (The
"New here? Create an account" link on the login page doesn't carry it, and that's fine.)

## Step 5: test it, including the attack

Log out, and try each of these:

1. Visit `/projects/1`. You're sent to the login page. Log in as `ada@example.com`. You
   should land on **project 1**, the page you asked for, and not the project list.
2. Log out. Visit `/projects/new`, and log in. You should land on the new-project form.
3. Log out. Go straight to `/login` (no `next`) and log in. You should land on the project
   list.
4. **The attack.** Log out, and visit
   `http://localhost:8000/login?next=https://example.com/`. Log in. You should land on
   **your own project list**, and not on example.com.
5. Try `http://localhost:8000/login?next=//example.com` and
   `http://localhost:8000/login?next=/%5Cexample.com`. Same result: you stay on your own
   site.
6. Check the other direction too. Log out, visit `/projects/1/edit` and then `/projects/1/delete`.
   Both should send you to the login page, and neither should show the page.

## What this does not protect you from

Now log in as `ada`, and open **<http://localhost:8000/projects/4>**. That's the
**Garden** project that belongs to `grace`. You can see it. You can edit and delete it,
too.

`@login_required` only asks "is this person logged in?". It doesn't ask "is this *their*
data?". Every logged-in user can still read, change and delete every other user's
projects and tasks, just by typing a different number in the address. Right now a login
is a ticket to the whole building, not a key to your own room.

Fixing that is the **next lesson**, and it's the most important one in the module. For
now, just make sure you've seen the problem for yourself, with a real second account.

## Try it

1. Add `login_required` to all eight routes, and the friendlier message.
2. Run the redirect tests in Step 2, with the browser and `curl`.
3. Create `security.py`, and run the ten test inputs.
4. Update the `login` route, and run every test in Step 5.
5. Put the decorators in the wrong order on one route (`@login_required` *above*
   `@app.route`). Does the route still redirect? Fix it. (This is what to look for in a
   code review.)
6. In the navbar, only show the **Projects** link when the visitor is logged in
   (`{% if current_user.is_authenticated %}`), and add a "Log in to get started" button
   to the home page for visitors who aren't. (Stretch goal.)
7. Log in as `ada`, and note down every URL that lets you reach `grace`'s Garden project
   (view, edit, delete, add a task). You'll fix each one in the next lesson.
8. Commit your work:

   ```
   git add .
   git commit -m "Require login for project routes, with a safe next redirect"
   ```

## If something goes wrong

| What you see                                                 | What it probably means                                       | What to do                                                                                        |
|--------------------------------------------------------------|--------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| `NameError: name 'login_required' is not defined`            | A missing import                                             | Add `login_required` to `from flask_login import ...`                                             |
| A protected page still opens when logged out                 | The decorator is missing, or above `@app.route`              | Put `@login_required` **directly under** `@app.route(...)`                                        |
| You're sent to `/login` but with no `next` in the address    | `login_view` isn't set, or the page is the login page itself | Check `login_manager.login_view = "login"`                                                        |
| `ImportError: cannot import name 'safe_next_url'`            | A typo, or the file is in the wrong place                    | Check `src/tasktrail/security.py` defines `def safe_next_url(target):`                            |
| You always land on the project list, even with a good `next` | The `next` value isn't reaching the POST, or fails the check | The login form must have **no** `action`. Check `request.args.get("next")`, and test the function |
| `/login?next=https://example.com/` takes you to example.com  | The `next` value isn't being validated                       | Use `safe_next_url(...)` and never pass `request.args["next"]` straight to `redirect`             |
| A redirect loop (`ERR_TOO_MANY_REDIRECTS`)                   | `@login_required` is on the login route itself               | Remove it from `login` and `register`                                                             |
| `Method Not Allowed` on a protected `POST`                   | The decorator order, or `methods` is missing                 | Check `methods=["GET", "POST"]` is still in the `@app.route` line                                 |
| Logging in sends you back to the login page                  | The session isn't being saved                                | Check cookies are allowed, and `SECRET_KEY` is set. Try a private window                          |
| `curl -i` shows `200 OK` for `/projects`                     | You're sending a cookie, or the route isn't protected        | Use a fresh `curl` with no cookies, and recheck the decorator                                     |
| The flash message doesn't show on the login page             | The login page doesn't extend the base layout                | Check `login.html` starts with `{% extends "base.html" %}`                                        |
| After a delete confirmation you land on the login page       | Your session expired, or you logged out in another tab       | That's correct behaviour. Log in, and try again                                                   |

## Check yourself

- What does `@login_required` do when an anonymous visitor reaches the route?
- Why does the order of `@app.route` and `@login_required` matter?
- Which of your routes are public, and why? What's the rule for new routes?
- What's an open redirect? Write an example of an attack on it.
- Why is `safe_next_url` a safelist, and not a blocklist?
- Why are `//evil.example` and `/\evil.example` dangerous, even though they start with a
  slash?
- Why do we fall back to the project list, and not show an error, when `next` is
  unsafe?
- What does `@login_required` *not* protect you from?

## What's next

Everyone has to log in now, but every logged-in person can still reach everyone else's
data. In Lesson 7.5 you'll make it so that each user can only see, change and delete
**their own** projects, tasks and tags. You'll attack your own app with two accounts,
find the holes, and close them one by one. It's the most valuable security lesson in the
course.

| [← Previous: Lesson 03](03-registration-and-login.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-ownership-and-data-scoping.md) |
|:------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|
