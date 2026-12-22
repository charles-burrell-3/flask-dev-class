| [← Previous: Lesson 05](05-project-structure-configuration-and-a-readme.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:----------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 02: Your First Flask App
## Lesson 06: Reading errors and debugging

### What you'll learn

You're going to hit errors in this course. Every programmer does, every
day. The difference between being stuck and being unstuck is mostly the
ability to read an error message and know what to do. This lesson is
practice for exactly that.

By the end of this lesson you'll be able to:

- Read a traceback from the bottom up
- Use Flask's debug page
- Find and fix common beginner errors

### Anatomy of an error

When Python hits a problem, it prints a **traceback**: a list of the places
it was, ending in what went wrong. Here's the trick, and it's worth
remembering: **read it from the bottom up**.

- The **last line** says what the error is and usually why.
- The lines just above it say where it happened: a file name, a line number,
  and the line of code.

You can ignore most of the rest at first. In debug mode, Flask also shows
the traceback in your browser, and you can click each line to see the
surrounding code.

The errors you'll meet most often:

| Error            | Usual cause                                                            |
|------------------|------------------------------------------------------------------------|
| `SyntaxError`    | A typo in the code itself, like a missing quote or bracket             |
| `NameError`      | Using a name that doesn't exist, often a missing import or a typo      |
| `AttributeError` | Asking an object for something it doesn't have, often a typo           |
| `TypeError`      | Using the wrong kind of thing, such as a function that returns nothing |
| `BuildError`     | `url_for` was given a name that doesn't match a function               |
| `404 Not Found`  | The address doesn't match any route                                    |

Also, `print()` is a handy way to look inside your program while it runs.
Add a `print("got here", project_id)` to a route, and the message appears in
the terminal where the server is running.

### The repair lab

Now for the fun part. Below is a small Flask app that has **five bugs**. Your
job is to find and fix all of them. Save it in your project's root
folder (next to `Makefile`, not inside `src`) as `broken_app.py`:

```python
from flask import Flask, redirect, url_for

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to the broken app"


@app.route("/greet/<name>")
def greet(name):
    message = f"Hello, {name}"


@app.route("/double/<integer:number>")
def double(number):
    return str(number * 2)


@app.route("/go-home")
def go_home():
    return redirect(url_for("homepage"))


@app.route("/data")
def data():
    return jsonify({"status": "ok"})
```

Run it (note the different app name):

```
uv run flask --app broken_app --debug run --port 8000
```

Here are the rules:

- Fix **one bug at a time**, and **commit each fix separately**, with a
  message that says what was wrong.
- Let the error messages guide you. Read each from the bottom up.
- Some bugs stop the app from starting. Others only appear when you visit a
  specific address, so visit them all:
  `/`, `/greet/Ada`, `/double/4`, `/go-home` and `/data`.
- When everything works, `/` shows the welcome text, `/greet/Ada` shows
  `Hello, Ada`, `/double/4` shows `8`, `/go-home` takes you to `/`, and
  `/data` shows `{"status": "ok"}`.

Try to solve all five before reading on. If you get stuck on one, here are
some nudges, from gentle to bigger:

1. The app won't start and the error mentions `rout`. Look closely at the
   decorator.
2. After that, it still won't start, and the message mentions a
   `converter`. Which converters did we use in lesson 2.3?
3. `/greet/Ada` says the view function did not return a valid response.
   What does a route function have to do?
4. `/go-home` says it couldn't build a URL. What does `url_for` take?
5. `/data` says a name isn't defined. What's missing at the top?

**The answers (peek only after you've tried).** The five fixes are:

1. `@app.rout` should be `@app.route`.
2. `<integer:number>` should be `<int:number>`.
3. `greet` builds `message` but never returns it. Add `return message`.
4. `url_for("homepage")` should be `url_for("home")`, the name of the
   function.
5. `jsonify` isn't imported. Change the first line to
   `from flask import Flask, jsonify, redirect, url_for`.

When you're done, delete `broken_app.py` (and commit the deletion) or move
it out of the project. It's served its purpose.

### If something goes wrong

| What you see                                 | What it probably means                                      | What to do                                                                                    |
|----------------------------------------------|-------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| You fixed a bug and the error is the same    | The server hasn't restarted, or you edited the wrong file   | Check that you saved `broken_app.py` and, if needed, stop the server and run it again         |
| A new error appears after a fix              | That's progress. The first bug was hiding it                | Read the new error from the bottom up                                                         |
| You made a mistake while fixing              | It happens                                                  | `git diff` shows what changed, and `git restore <file>` puts the file back to its last commit |
| You can't tell which bug an error belongs to | The line number in the traceback shows where Python stopped | Open the file, go to that line, and read it slowly                                            |

### Check yourself

- Did all five addresses work, with five separate fix commits in
  `git log --oneline`?
- Can you explain which part of a traceback to read first?
- Can you name which error goes with a missing import, and which with a
  function that returns nothing?

| [← Previous: Lesson 05](05-project-structure-configuration-and-a-readme.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-review.md) |
|:----------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
