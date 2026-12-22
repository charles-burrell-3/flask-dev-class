| [← Previous: Lesson 01](01-how-the-web-works.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-routing-in-depth.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------:|

# Module 02: Your First Flask App
## Lesson 02: Your first Flask app

### What you'll learn

Time to build. You'll create a tiny Flask app, run it, and see it in your
browser.

By the end of this lesson you'll be able to:

- Install Flask in your project with uv
- Write and run a minimal Flask app
- Explain what the development server and debug mode do

### Start a branch

Let's do the module's work on its own branch, so we can review it at the
end. From your `tasktrail` folder:

```
git switch main
git switch -c module-01
```

### Install Flask

```
uv add flask
```

uv adds Flask to your project and updates `pyproject.toml` and `uv.lock`.
Open them and see what changed.

### Give the project a home: the `src` layout

Real Python projects keep their code in a predictable place. We'll use a
common layout called the **src layout**: all your application code lives
inside a `src` folder, and your tests live in a `tests` folder right next
to it. It keeps your code, your tests and your project files from getting
tangled together as the project grows.

Create these folders and files (a folder named `tasktrail` inside `src`,
and an empty `tests` folder beside `src`):

**macOS (Terminal):**

```bash
mkdir -p src/tasktrail tests
touch src/tasktrail/__init__.py tests/.gitkeep
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force src/tasktrail, tests
New-Item -ItemType File -Force src/tasktrail/__init__.py, tests/.gitkeep
```

A folder with an `__init__.py` file is a Python **package**, which means
you can import it by name. Our package is called `tasktrail`. (You'll
write your first tests in Module 8. For now `tests` just holds a
`.gitkeep` file, because Git doesn't save empty folders.)

For `uv` to treat `src/tasktrail` as a package of your project, tell it how
to build the project. Open `pyproject.toml` and add this at the bottom:

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

Then run:

```
uv sync
```

uv now installs your own `tasktrail` package into your environment, so
Python can import it from anywhere in the project. Hatchling, the build
tool we named, automatically finds `src/tasktrail` because the folder name
matches the project name in `pyproject.toml`.

### Write the app

Open `src/tasktrail/__init__.py` and put this inside:

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello from TaskTrail!"
```

Let's read it. `Flask(__name__)` creates your application. The
`@app.route("/")` line is a **route**. It says "when someone asks for the
address `/`, run the function below". Whatever the function returns is the
response.

### Run it

```
uv run flask --app tasktrail --debug run --port 8000
```

You'll see a few lines, including one that mentions
`http://127.0.0.1:8000`. Open that address in your browser. You should see
"Hello from TaskTrail!". You've built a web server.

A few notes on what you just ran:

- `uv run` runs the command inside your project's environment.
- `--app tasktrail` means "the app is in the `tasktrail` package", which
  Flask finds in `src/tasktrail`.
- `--debug` turns on **debug mode**. The server restarts by itself when you
  save a change, and if something breaks, the browser shows a detailed
  error page. It's great while you're building, and you must never use it
  on a real website.
- `--port 8000` chooses the door number. We use 8000 throughout this
  course. (Flask's default, 5000, clashes with a macOS feature on some
  Macs.)
- `127.0.0.1` means "this computer". The app is only visible to you.

To stop the server, click in the terminal and press `Ctrl` + `C`.

### Add it to your Makefile

That command is long, so give it a short name. Add this to your Makefile,
with a tab in front of the command, and add `run` to the `.PHONY` line:

```make
run:
	uv run flask --app tasktrail --debug run --port 8000
```

Now `make run` starts your app.

### Try it

1. Start the app with `make run`.
2. Add an `/about` route to `src/tasktrail/__init__.py` that returns a sentence about
   TaskTrail. Save the file and, without restarting, visit
   `http://127.0.0.1:8000/about`. Debug mode reloads for you.
3. Open your browser's developer tools, reload, and find the request. What
   status code and content type did you get?
4. Commit your work:

   ```
   git add src tests Makefile pyproject.toml uv.lock
   git commit -m "Add a first Flask app"
   ```

### If something goes wrong

| What you see                                                                    | What it probably means                                              | What to do                                                                                                                                                         |
|---------------------------------------------------------------------------------|---------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `ModuleNotFoundError: No module named 'flask'`                                  | Flask isn't installed in the environment you're using               | Run `uv add flask`, and start the app with `uv run` or `make run`                                                                                                  |
| `Error: Could not locate a Flask application` or `Could not import 'tasktrail'` | Flask can't find your package, or you're in the wrong folder        | Run `pwd` and `ls` from your project folder. Check that `src/tasktrail/__init__.py` exists, `pyproject.toml` has the `[build-system]` block, and you ran `uv sync` |
| `ModuleNotFoundError: No module named 'tasktrail'`                              | uv hasn't installed your package                                    | Check the `[build-system]` block, then run `uv sync` again                                                                                                         |
| `uv sync` complains about hatchling or finding files to build                   | The package folder name doesn't match the project name              | The `name` in `pyproject.toml` should be `tasktrail`, and the folder `src/tasktrail`                                                                               |
| `Address already in use` or `Port 8000 is in use`                               | Another program, or an earlier run of the server, is using the port | Find an old terminal still running it and press `Ctrl` + `C`. Or check what has it: `lsof -i :8000` (macOS) or `Get-NetTCPConnection -LocalPort 8000` (Windows)    |
| The browser says "This site can't be reached"                                   | The server isn't running, or you typed the address wrong            | Check the terminal still shows the server running, and the address is `http://127.0.0.1:8000`                                                                      |
| Windows asks about firewall access                                              | Windows is checking whether Python may listen                       | Allow it for private networks                                                                                                                                      |
| A change doesn't show up                                                        | Your file wasn't saved, or the browser cached the page              | Save the file, then reload with `Ctrl` + `Shift` + `R` (or `Command` + `Shift` + `R`)                                                                              |
| `SyntaxError` in the terminal                                                   | A typo in `src/tasktrail/__init__.py`                               | Read the line number in the message and check that line                                                                                                            |

### Check yourself

- Does `http://127.0.0.1:8000` show your greeting, and `/about` show your
  new page?
- Can you explain what the `@app.route` line does?
- What's debug mode, and why should you never use it on a real site?
- Is your first Flask commit in `git log --oneline`?

| [← Previous: Lesson 01](01-how-the-web-works.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-routing-in-depth.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------:|
