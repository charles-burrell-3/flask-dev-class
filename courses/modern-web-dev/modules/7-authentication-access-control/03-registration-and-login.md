| [← Previous: Lesson 02](02-password-hashing-and-the-user-model.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-protecting-routes.md) |
|:-------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------:|

# Module 07: Authentication and Access Control
## Lesson 03: Registration and login

## What you'll learn

Now for the part you can see. In this lesson you'll build the pages that let people
create an account, log in and log out. The hard thinking has been done. You know the
login is a signed note in a cookie (Lesson 7.1), and you can store passwords safely
(Lesson 7.2). What's left is the plumbing, and a library called **Flask-Login** does
most of that.

By the end of this lesson you'll be able to:

- Install Flask-Login, and explain what it does and doesn't do
- Set up a `LoginManager` and a `user_loader`
- Build a registration form with validation, including "that email is taken"
- Log a user in and out with `login_user` and `logout_user`
- Show a different navbar to logged-in and logged-out visitors
- Explain why a failed login says "incorrect email or password", and why logout is a
  `POST`

Make sure you're on your `module-07` branch, and that your database is seeded
(`make upgrade`, then `make seed`), so that the sample users `ada` and `grace` exist.

## What Flask-Login does

Flask-Login handles one job: **remembering who's logged in, between requests**. When you
call `login_user(user)`, it puts the user's id into the session cookie. On each later
request it reads the id back, and asks *you* to load that user from the database. Then
it offers the result to your code as `current_user`.

What it *doesn't* do is also worth knowing. It doesn't make registration pages, it
doesn't hash passwords, and it doesn't talk to your database on its own. Those are
your job. It's a small library with a narrow purpose, and that's why it's easy to
understand.

## Step 1: install

You need two new packages. **Flask-Login** is the main one. **email-validator** is a
helper that the email check in WTForms needs:

```
uv add flask-login email-validator
```

Update the `check` target in your `Makefile`:

```make
check:
	uv run verify_env.py --stage 7
```

(The command line starts with a **tab**.) Run `make check`. Stage 7 includes
everything from earlier modules, plus Flask-Login and email-validator.

## Step 2: set up Flask-Login

First, the `User` model needs a few methods that Flask-Login expects, such as
`is_authenticated` and `get_id()`. A ready-made **mixin** called `UserMixin` supplies
them. In `src/tasktrail/models.py`, add this import:

```python
from flask_login import UserMixin
```

and change the first line of the `User` class so that it inherits from it:

```python
class User(UserMixin, db.Model):
```

Now open `src/tasktrail/__init__.py`. Add this import with the other third-party
imports:

```python
from flask_login import LoginManager, current_user, login_user, logout_user
```

And add this setup, right after the `migrate = Migrate(...)` line:

```python
login_manager = LoginManager()
login_manager.login_view = "login"
login_manager.login_message_category = "info"
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
```

You'll also need `User` in your import from `.models`:

```python
from .models import Project, Task, User, db
```

Let's read it:

- **`LoginManager`** is the object that holds the settings. `init_app(app)` attaches it,
  the same pattern as `db` and `migrate`.
- **`login_view = "login"`** names the route to send people to when they need to log in.
  We'll use it in Lesson 7.4. Setting it now is harmless.
- **`login_message_category`** is the Bootstrap colour of the message that appears when
  someone's sent to log in (`info` is blue).
- **`@login_manager.user_loader`** is the callback I mentioned. On every request that has
  a login in its cookie, Flask-Login calls this function with the stored id, and
  expects the matching `User`, or `None`. Two details matter: the id comes back from the
  cookie as **text**, so we convert it with `int(...)`, and if the user has been deleted
  since, `get` returns `None`, and the visitor is treated as logged out.

## Step 3: the database helpers

In keeping with the rule that the routes don't contain SQL, add two functions to
`src/tasktrail/store.py`. First, add `User` to its import from `.models`:

```python
from .models import Project, Task, User, db
```

Then add this to the end of the file:

```python
def find_user_by_email(email):
    return db.session.scalar(select(User).where(User.email == email))


def add_user(email, username, password):
    user = User(email=email, username=username)
    user.set_password(password)
    db.session.add(user)
    _save()
    return user
```

`add_user` hashes the password with `set_password` from Lesson 7.2. The plain password
exists only inside this function, and for as short a time as possible.

## Step 4: the forms

Open `src/tasktrail/forms.py`. Update the imports at the top so they include these
(keep the ones you have):

```python
from wtforms import PasswordField, StringField, SubmitField, TextAreaField
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    Length,
    ValidationError,
)

from .store import find_user_by_email
```

Then add this at the bottom of the file:

```python
def clean_email(value):
    """Remove spaces and use lower case, so 'Ada@Example.com ' matches 'ada@example.com'."""
    return value.strip().lower() if value else value


class RegistrationForm(FlaskForm):
    email = StringField(
        "Email",
        filters=[clean_email],
        validators=[
            DataRequired(message="Please enter your email address."),
            Email(message="That doesn't look like an email address."),
            Length(max=120, message="Keep your email to 120 characters or fewer."),
        ],
    )
    username = StringField(
        "Username",
        filters=[strip_text],
        validators=[
            DataRequired(message="Please choose a username."),
            Length(max=30, message="Keep your username to 30 characters or fewer."),
        ],
    )
    password = PasswordField(
        "Password",
        validators=[
            DataRequired(message="Please choose a password."),
            Length(min=8, max=128, message="Use between 8 and 128 characters."),
        ],
    )
    confirm = PasswordField(
        "Confirm password",
        validators=[
            DataRequired(message="Please type your password again."),
            EqualTo("password", message="The two passwords don't match."),
        ],
    )
    submit = SubmitField("Create account")

    def validate_email(self, field):
        if find_user_by_email(field.data) is not None:
            raise ValidationError("An account with that email already exists.")


class LoginForm(FlaskForm):
    email = StringField(
        "Email",
        filters=[clean_email],
        validators=[DataRequired(message="Please enter your email address.")],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(message="Please enter your password.")],
    )
    submit = SubmitField("Log in")
```

Some points worth noticing:

- **`PasswordField`** draws `<input type="password">`, so the browser hides the
  characters. It also **never fills the value back in** if the form is shown again after
  an error, so a typed password isn't sent back to the browser in the page.
- **`clean_email`** is a filter, like `strip_text` from Lesson 4.3. Emails are stored in
  lower case, so `Ada@Example.com` and `ada@example.com` are the same account.
- **`Email()`** checks that the text has the shape of an email address. (It's the
  validator that needs `email-validator`.) It can't tell whether the mailbox exists.
  That takes sending a message, which we won't do.
- **`Length(max=128)`** on the password may look odd. A maximum is there because
  hashing is deliberately slow, and without a cap, someone could send a huge "password"
  to waste your server's time. There's no rule about what *characters* to use, and
  long passphrases are welcome.
- **`EqualTo("password")`** is the "type it twice" check.
- **`validate_email`** is an inline validator, as in Lesson 4.3. It asks the database
  whether the address is already taken.

## Step 5: the routes

Update the form and store imports in `__init__.py` so that they include the new names:

```python
from .forms import LoginForm, NewTaskForm, ProjectForm, RegistrationForm, TaskForm
```

and add `add_user` and `find_user_by_email` to the list you import from `.store`. Then
add these three routes, together, near your other routes:

```python
@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("project_list"))

    form = RegistrationForm()

    if form.validate_on_submit():
        user = add_user(form.email.data, form.username.data, form.password.data)
        login_user(user)
        flash(f"Welcome to TaskTrail, {user.username}!", "success")
        return redirect(url_for("project_list"))

    return render_template("register.html", form=form)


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
            return redirect(url_for("project_list"))
        flash("Incorrect email or password.", "danger")

    return render_template("login.html", form=form)


@app.route("/logout", methods=["POST"])
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))
```

Let's go through them.

**`register`** follows the Post/Redirect/Get pattern from Module 4. If the form is valid,
we create the user, **log them in straight away** with `login_user(user)`, say hello,
and redirect. Nobody likes registering and then being asked to log in. People who are
already logged in are sent to their projects, since they have no business here.

**`login`** is where the careful part is. Look at the condition:

```python
if user is not None and user.check_password(form.password.data):
```

There are two ways to fail, an unknown email and a wrong password, and **the response is
identical for both**: "Incorrect email or password." This is deliberate. If we said
"no such account" for one and "wrong password" for the other, anyone could use the login
page to find out *which email addresses have accounts here*. That's called **account
enumeration**, and it's a privacy leak. (The registration form has to say "that email's
taken", so it can't fully hide this, and that's a trade-off most sites accept. The login
page is the one that must stay neutral.)

There's one subtle leftover. When the email doesn't exist, we skip the slow hash check,
so that case answers a little faster than a wrong password. A determined attacker could
measure the difference. It's too fine a point for this course, but good to know that
real security work goes down to that level.

**`logout`** only accepts `POST`. The reason is the same one you met in Lesson 4.5: a
link that *changes something* shouldn't be a plain `GET`. A `GET /logout` could be
triggered by any web page (a hidden `<img src="https://yoursite/logout">` would do it),
logging users out against their will. As a `POST` with a CSRF token, only a real button
in your own page can do it.

## Step 6: the templates

**Registration page.** Create `src/tasktrail/templates/register.html`:

```html
{% extends "base.html" %}
{% from "_macros.html" import form_field %}

{% block title %}Register | TaskTrail{% endblock %}

{% block content %}
  <div class="row justify-content-center">
    <div class="col-md-6 col-lg-5">
      <h1 class="mb-4">Create an account</h1>

      <form method="post" novalidate>
        {{ form.hidden_tag() }}

        {{ form_field(form.email) }}
        {{ form_field(form.username) }}
        {{ form_field(form.password) }}
        {{ form_field(form.confirm) }}

        {{ form.submit(class="btn btn-primary") }}
      </form>

      <p class="mt-3">
        Already have an account?
        <a href="{{ url_for('login') }}">Log in</a>
      </p>
    </div>
  </div>
{% endblock %}
```

**Login page.** Create `src/tasktrail/templates/login.html`:

```html
{% extends "base.html" %}
{% from "_macros.html" import form_field %}

{% block title %}Log in | TaskTrail{% endblock %}

{% block content %}
  <div class="row justify-content-center">
    <div class="col-md-6 col-lg-5">
      <h1 class="mb-4">Log in</h1>

      <form method="post" novalidate>
        {{ form.hidden_tag() }}

        {{ form_field(form.email) }}
        {{ form_field(form.password) }}

        {{ form.submit(class="btn btn-primary") }}
      </form>

      <p class="mt-3">
        New here?
        <a href="{{ url_for('register') }}">Create an account</a>
      </p>
    </div>
  </div>
{% endblock %}
```

Both use the `form_field` macro, so the errors you wrote show up under each field, just
as on your project forms. (If your macro doesn't show error messages, it should. Check
Lesson 4.3.)

**The navbar.** Open `src/tasktrail/templates/_navbar.html`. Find the `<ul
class="navbar-nav me-auto">` list. Directly **after its closing `</ul>`**, and still inside
the `<div class="collapse navbar-collapse" id="nav">`, add a second list:

```html
      <ul class="navbar-nav ms-auto align-items-md-center">
        {% if current_user.is_authenticated %}
          <li class="nav-item">
            <span class="navbar-text me-md-3">
              Signed in as {{ current_user.username }}
            </span>
          </li>
          <li class="nav-item">
            <form method="post" action="{{ url_for('logout') }}" class="d-inline">
              <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
              <button type="submit" class="btn btn-outline-secondary btn-sm">
                Log out
              </button>
            </form>
          </li>
        {% else %}
          <li class="nav-item">
            <a class="nav-link" href="{{ url_for('login') }}">Log in</a>
          </li>
          <li class="nav-item">
            <a class="btn btn-primary btn-sm" href="{{ url_for('register') }}">
              Register
            </a>
          </li>
        {% endif %}
      </ul>
```

`current_user` is available in every template without passing it in, as Flask-Login
adds it for you. `ms-auto` pushes this list to the right-hand end of the bar. The
logout "link" is really a tiny form with a hidden CSRF token, the same as the delete
confirmation. And notice that `current_user.username` is text that the *user chose*,
and Jinja's autoescaping protects you again. Someone who registers as
`<script>alert(1)</script>` will just see that text in their navbar.

## Test everything

Start the app (`make run`), and work through these. Use a private window for the second
person.

1. **Register.** Click **Register**, and create an account. Make up an email, a username
   and a password. You should land on the projects page, with a welcome message, and the
   navbar should say "Signed in as ...".
2. **Look in the database.** Run `sqlite3 instance/tasktrail.db "SELECT id, email,
   username, substr(password_hash, 1, 20) FROM users;"`. Your new user is there, and the
   password is a hash that begins `scrypt:`.
3. **Log out.** Click **Log out**. You're back at the home page, with a message, and the
   navbar shows Log in and Register again.
4. **Log in** as the user you made. Then log out, and log in as `ada@example.com`, with
   password `ada-password-1`.
5. **Failures.** Try a wrong password, and then an email that doesn't exist. You should
   see the same message both times.
6. **Registration errors.** Try an existing email (`ada@example.com`), a password of
   seven characters, two passwords that don't match, `not-an-email`, and an empty form.
   Each should show its own message, and create nothing.
7. **Case.** Register `Someone@Example.COM`, then check the database. The address should
   be stored in lower case.
8. **Already logged in.** While logged in, visit `/login` and `/register`. You should
   be redirected to the projects.
9. **Logout is a POST.** Visit `/logout` in the address bar. You should get **Method Not
   Allowed**. That's the point.
10. **Look at the cookie again.** In your developer tools, find the `session` cookie, and
    decode its first part as you did in Lesson 7.1. You should see something like
    `{'_fresh': True, '_id': '...', '_user_id': '1'}`. There's your login: the user's id, in
    a cookie that only your server can sign.
11. **Try to forge it.** Edit the cookie's first part, and reload. You should be logged
    out, as the signature no longer fits.
12. **Restart.** Stop and restart the app. Are you still logged in? (You should be. The
    cookie is signed with the same key, and holds everything the server needs.)

> **What this doesn't do yet.** Logging in changes the navbar, and nothing else.
> Everybody, logged in or not, can still see and change every project. Making logins
> *matter* is the job of the next two lessons.

## Try it

1. Install the packages, set up the `LoginManager`, and add `UserMixin`.
2. Add the two store functions, the two forms, and the three routes.
3. Create both templates, and update the navbar.
4. Run through every test above.
5. Change the failing-login message so it says "No account with that email" when the
   email doesn't exist. Try it, and think about what an attacker would learn. Then
   change it back.
6. Add a stricter password rule to `RegistrationForm`, such as refusing passwords that
   equal the email address. Use an inline validator (hint: `validate_password`).
7. Commit your work:

   ```
   git add .
   git commit -m "Add registration, login and logout with Flask-Login"
   ```

## If something goes wrong

| What you see                                                                 | What it probably means                                        | What to do                                                                                                          |
|------------------------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| `ModuleNotFoundError: No module named 'flask_login'`                         | The package isn't installed                                   | `uv add flask-login email-validator`, and run the app with `uv run`                                                 |
| `Exception: Install 'email_validator' for email validation support.`         | `email-validator` isn't installed                             | `uv add email-validator`                                                                                            |
| `Exception: Missing user_loader or request_loader`                           | The `@login_manager.user_loader` function is missing          | Add `load_user` as in Step 2                                                                                        |
| `AttributeError: 'User' object has no attribute 'is_authenticated'`          | `User` doesn't inherit from `UserMixin`                       | Change it to `class User(UserMixin, db.Model):`, and add the import                                                 |
| `werkzeug.routing.BuildError: Could not build url for endpoint 'login'`      | The function isn't called `login`, or the route isn't defined | Check the three routes are in `__init__.py`, and named `register`, `login` and `logout`                             |
| `NameError: name 'login_user' is not defined` (or `current_user`)            | A missing import                                              | Add them to `from flask_login import ...`                                                                           |
| `ImportError: cannot import name 'find_user_by_email'`                       | The store function is missing, or a typo                      | Check `store.py` defines it, and that `forms.py` imports it from `.store`                                           |
| `ImportError: cannot import name ... (most likely due to a circular import)` | Two files import each other                                   | `forms.py` may import `store`, and `store` may import `models`, but `models` and `store` must never import `forms`  |
| `Method Not Allowed` when you click Log out                                  | The button is a link, or the form isn't a `POST`              | Use the form from Step 6, with `method="post"`                                                                      |
| `Bad Request: The CSRF token is missing` on login, register or logout        | The hidden token isn't in the form                            | Add `{{ form.hidden_tag() }}`, or the hidden `csrf_token` input in the logout form                                  |
| You log in, and the navbar still says "Log in"                               | `user_loader` returned `None`, or `login_user` wasn't called  | Check `load_user` returns `db.session.get(User, int(user_id))`, and `login_user(user)` runs                         |
| You can't log in as `ada`                                                    | The seed hasn't been run, or the password is wrong            | Run `make seed`. The password is `ada-password-1`, with no spaces                                                   |
| `OperationalError: no such table: users`                                     | The migration hasn't been applied                             | `make upgrade`, then `make seed`                                                                                    |
| `IntegrityError: UNIQUE constraint failed: users.email`                      | Two registrations raced, or the email check was skipped       | The database caught it, which is its job. Check `validate_email` is spelt exactly that way, matching the field name |
| The error messages don't show under the fields                               | The `form_field` macro doesn't print errors                   | Check the macro from Lesson 4.3 includes `field.errors`                                                             |
| `The CSRF session token is missing`                                          | Cookies are blocked, or `SECRET_KEY` isn't set                | Allow cookies for `localhost`, and check the config line                                                            |
| The navbar shows the username as plain `<script>` text                       | That's correct, autoescape is working                         | Nothing to fix                                                                                                      |

## Check yourself

- What does Flask-Login do, and what does it leave for you?
- What goes into the session when someone logs in? Why is that safe to store there?
- What's the `user_loader` for? When does Flask-Login call it?
- Why does the login page give the same message for a wrong email and a wrong password?
- Why is logout a `POST` and not a link?
- Why do we store emails in lower case?
- Why does the password field have a *maximum* length?
- What stops two people registering the same email at the same moment?
- After this lesson, what can a logged-out visitor still do that they shouldn't?

## What's next

You can register, log in and log out, but the app doesn't care whether anyone has. A
visitor who isn't logged in can still open `/projects` and read, change or delete
anything. In Lesson 7.4 you'll **protect the routes**, so that private pages need a
login, and learn how to send people back to the page they wanted. There's a classic
security trap in that last part, and you'll defuse it.

| [← Previous: Lesson 02](02-password-hashing-and-the-user-model.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-protecting-routes.md) |
|:-------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------:|
