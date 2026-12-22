| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-password-hashing-and-the-user-model.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------------------:|

# Module 07: Authentication and Access Control
## Lesson 01: Sessions and cookies

## What you'll learn

Before you build a login page, you need to understand what a login *is*. It turns out
to be a surprisingly small trick, built on something you've already used without
looking closely: the **session** that holds your flash messages and CSRF tokens.

Here's the puzzle. A web server forgets you the moment it has answered. Every request
arrives with no memory of the last one. So how does a site know you're still logged in
when you click to the next page? In this lesson you'll find out, by looking at the
actual cookie your browser holds, decoding it, and trying to tamper with it.

By the end of this lesson you'll be able to:

- Explain why HTTP is **stateless**, and what a cookie adds
- Store a value in Flask's `session`, and read it on another request
- Say what's inside a Flask session cookie, and what's *not* protected
- Explain what the `SECRET_KEY` signs, and what happens if it leaks
- Inspect a cookie in your browser's developer tools
- Show that editing the cookie makes Flask throw it away

There's nothing new to install. Make sure you're on your `module-07` branch.

## HTTP forgets

Each time your browser asks for a page, it makes a separate **request**, and the server
sends back a **response**. That's all. The server doesn't keep a connection open, and
doesn't remember anything about you from the last request. Two requests from the same
person look exactly like two requests from two strangers. We say HTTP is
**stateless**.

That's a good design for most things, but it's a problem for anything personal. If
the server forgets you every time, you'd have to send your username and password with
*every single request*. A better answer is to give the browser something to carry
around and show each time. That something is a **cookie**.

A cookie is a small piece of text that a server asks your browser to remember. The
server sends it in a response, in a header called `Set-Cookie`. From then on, the
browser attaches it to *every request to that same site*, in a header called `Cookie`,
until it expires. It's like a wristband at a festival: you show it each time, and
nobody needs to ask who you are again.

## The session

Flask uses a cookie called `session` to give you a place to remember things *about one
visitor* between requests. In your code it looks like a dictionary:

```python
session["visits"] = 3        # store something
session.get("visits", 0)     # read it back, with a default of 0
session.pop("visits", None)  # remove it
session.clear()              # remove everything
```

You've been using it already, without seeing it. Flash messages (Lesson 3.5) wait in the
session until the next page shows them, and the CSRF token from Module 4 lives in the
session, too. In Lesson 7.3, "who's logged in" will live there as well.

### Where does the data actually live?

This is the key fact, and it surprises people: **Flask keeps the session data in the
cookie itself**, in the browser, and not on the server. The server doesn't store
anything. It puts everything into the cookie, **signs** it, and sends it. On each
later request, the browser sends the cookie back, and Flask checks the signature, then
reads the data from it.

That raises an obvious worry. If the data is in the browser, what stops you from
editing it? Let's see for ourselves.

## Step 1: a counter

Open `src/tasktrail/__init__.py`. Add `session` to the Flask import, so the import
includes it alongside the other names:

```python
from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
```

(Keep whatever other names you already import.) Then add this **temporary** route near
the bottom, above any error handlers. It counts how many times *you* have visited:

```python
@app.route("/visits")
def visits():
    session["visits"] = session.get("visits", 0) + 1
    return f"You have visited this page {session['visits']} time(s)."
```

Start the app (`make run`), and visit <http://localhost:8000/visits>. Reload the page a
few times, and the number goes up each time. The server isn't counting on its own
memory. The number is travelling in your cookie. To prove it, open the same address in
a **private window**. It starts again at 1, because that window has a different cookie.

## Step 2: look at the cookie

Your browser will show you the cookie.

- **Chrome or Edge:** press `F12`, choose the **Application** tab, and under
  **Cookies** click `http://localhost:8000`.
- **Firefox:** press `F12`, choose the **Storage** tab, and under **Cookies** click
  `http://localhost:8000`.
- **Safari:** turn on the Develop menu in Settings, then choose Develop, Show Web
  Inspector, and the **Storage** tab.

You'll see a cookie named `session`, with a value that looks like this (yours will
differ):

```
eyJ2aXNpdHMiOjN9.axCE5w.oi3cV1-j4EFJ0aQ84VQkLStPtVc
```

It's made of **three parts, separated by dots**:

1. **The data.** `eyJ2aXNpdHMiOjN9` is your session, converted to JSON and then
   encoded in a text format called *base64*.
2. **A timestamp.** `axCE5w` says when it was signed.
3. **The signature.** `oi3cV1-...` is a fingerprint, worked out from the first two
   parts and your `SECRET_KEY`.

Also look at the other columns in the developer tools. You should see **HttpOnly**
ticked, which means JavaScript on the page can't read this cookie, so a script
injected by an attacker can't steal it. Look at **Expires**, too. It probably says
"Session", which means the browser throws the cookie away when it's closed.

## Step 3: read the data

Base64 isn't encryption, and it takes seconds to undo. Copy the **first part** of your
cookie (up to the first dot), and decode it in Python:

```
uv run python
```

```python
>>> import base64, json
>>> part = "eyJ2aXNpdHMiOjN9"        # paste your own first part here
>>> json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)))
{'visits': 3}
```

(The `"=" * ...` bit puts back the padding that cookies leave off.) There's your data,
in plain sight. This is the most important thing in the lesson:

> **A Flask session is signed, but it is not encrypted.** Anyone who holds the cookie
> can **read** everything in it. So never put a secret in the session: not a password,
> not a card number, not anything you wouldn't show the user.

For a login, we'll only ever store the user's **id**, which is fine to be seen.

You can try it on flash messages, too. Visit a page that flashes something (for
example, create a project), then look at the cookie again. You'll find a key named
`_flashes` holding the message. Once the message has been shown, it's removed.

## Step 4: try to cheat

If anybody can read the cookie, can they *change* it? Let's see. Pretend you want to
claim that you've visited 99 times. You could edit the data part, and make the cookie
say `{"visits": 99}`.

In the developer tools, double-click the cookie's **Value**, and change one letter of
the **first part**, for example the first few characters. Press Enter, then reload
`/visits`. Instead of going up to 4, the count says:

```
You have visited this page 1 time(s).
```

Your session has gone. Flask looked at the signature, found that it no longer matched
the data, and **threw the whole cookie away**, as though you'd arrived for the first
time. (Look at the cookie again. Flask has sent you a new one.)

This is what the signature is for. It's worked out from the data **and the secret
key**. If you change the data, the old signature doesn't fit. To make a new, valid
signature, you'd need the key, and only the server has it. You can read the wristband,
but you can't forge one.

## The `SECRET_KEY`

You've had one in `__init__.py` since Module 3:

```python
app.config["SECRET_KEY"] = "dev-only-not-a-real-secret"
```

Now you can see what it does. It's the ingredient for every signature, so it decides
**whether anyone can forge a session**. Think about what that means once login exists.
If your session says `{"user_id": 7}`, and someone knows your key, they can sign
a cookie that says `{"user_id": 1}`, and become the user with id 1, without a password.

So the key must be:

- **Long and random.** Not a word, or a phrase someone could guess.
- **Secret.** Never in your code, never in Git. Anyone who can see your code could
  forge sessions on your site.
- **Stable.** If it changes, every session signed with the old key becomes invalid,
  and everyone is logged out.

Notice that your repository is **public**, so the value above is visible to the world.
That's the reason for the warning in Module 3. It's fine while you're learning on
your own computer, and **not** fine for a real site. In Module 8 you'll load a proper
key from the environment. Until then, don't deploy TaskTrail.

## Other cookie settings

Flask lets you tighten how the session cookie behaves. Add this line next to your other
`app.config` lines:

```python
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
```

`SameSite` tells the browser not to send the cookie on requests that come from other
websites, apart from simple link clicks. It's a second layer of defence, next to the
CSRF tokens from Module 4. (Flask doesn't set it by default.) There's a third setting,
`SESSION_COOKIE_SECURE = True`, which tells the browser to send the cookie only over
HTTPS. We can't switch it on yet, because your local app runs on plain HTTP, and the
browser would then refuse to send the cookie at all. When we deploy with HTTPS in
Module 12, we will.

Two limits worth knowing:

- A cookie can hold about **4 KB**, so the session suits small things, such as an id
  or a flash message, and not whole objects.
- Because the data lives in the browser, you **can't take a session away from a user**
  from the server. If you want to log someone out everywhere, you need another
  approach. That's a topic for another day.

## Step 5: write it up, and clean up

This lesson's deliverable is a short note. Create a file, `docs/sessions-note.md`, and
in your own words answer these questions. A few sentences each is plenty:

1. What's inside a Flask session cookie? Which part holds your data?
2. Can a user read their own session cookie? Can they change it and have it accepted?
   Why or why not?
3. What does the `SECRET_KEY` do, and what could someone do if they learned it?
4. Why shouldn't you store a password in the session?

Then delete the temporary `/visits` route. It was only a lab. Keep the `session`
import, since you'll use it later, and the new `SESSION_COOKIE_SAMESITE` line.

## Try it

1. Add the `/visits` route and watch the counter. Open it in a private window.
2. Find the `session` cookie in your developer tools. Note the `HttpOnly` flag.
3. Decode the first part of the cookie in Python.
4. Edit the cookie, and watch the session disappear.
5. Change `SECRET_KEY` to a different value, and restart the app. Reload `/visits`
   *without* touching the cookie. What happens to the counter, and why? (Change it
   back afterwards.)
6. Visit a page that makes a flash message. Find `_flashes` in the cookie.
7. Write `docs/sessions-note.md`, delete the `/visits` route, and commit:

   ```
   git add .
   git commit -m "Add session notes and SameSite cookie setting"
   ```

## If something goes wrong

| What you see                                                             | What it probably means                                                | What to do                                                                                 |
|--------------------------------------------------------------------------|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| `NameError: name 'session' is not defined`                               | A missing import                                                      | Add `session` to the `from flask import ...` block                                         |
| `RuntimeError: The session is unavailable because no secret key was set` | `SECRET_KEY` is missing                                               | Set `app.config["SECRET_KEY"] = ...` right after creating the app                          |
| The counter stays at 1                                                   | Your browser isn't keeping the cookie                                 | Check cookies are allowed for `localhost`, and you're not in a window that blocks them     |
| There's no `session` cookie in the developer tools                       | You haven't visited a page that uses the session                      | Visit `/visits` first, then refresh the cookie list                                        |
| The cookie value starts with a `.`                                       | Flask compressed the data because it was large                        | Ignore the leading dot. Decoding needs a zlib step, so use a smaller session for this test |
| `binascii.Error: Incorrect padding` when decoding                        | The padding wasn't added                                              | Keep the `"=" * (-len(part) % 4)` part of the line                                         |
| `json.decoder.JSONDecodeError`                                           | You pasted the wrong part of the cookie                               | Use only the **first** part, up to the first dot                                           |
| Editing the cookie did nothing                                           | You changed the cookie, but didn't reload, or edited the wrong cookie | Check you changed the `session` cookie for `localhost:8000`, then reload                   |
| Everyone's counter reset after you changed the key                       | That's what should happen                                             | Old cookies are signed with the old key, so they're now invalid                            |
| `uv run python` shows `ModuleNotFoundError` for `flask`                  | You ran Python outside the project                                    | Always use `uv run python`                                                                 |

## Check yourself

- Why is HTTP called "stateless"? What problem does that cause?
- What does a cookie let a server do?
- Where does Flask keep the data of a session?
- Can a user read it? Can they change it? What exactly stops them?
- What are the three parts of the cookie, and what's each one for?
- What does the `SECRET_KEY` sign? What could an attacker do who learned it?
- Why shouldn't you put a password, or any secret, in the session?
- What does `HttpOnly` protect against?

## What's next

You know how a server can remember who you are: by putting a signed note in your
cookie. To build a login, the note will say "this is user 7", and so you need a
`User` to put there. In Lesson 7.2 you'll create the `User` model, store passwords
safely (it turns out you must never store them as typed), and use a migration to tie
the projects and tags you already have to their owners.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-password-hashing-and-the-user-model.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------------------:|
