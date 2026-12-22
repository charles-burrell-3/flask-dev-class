| [← Previous: Lesson 03](03-routing-in-depth.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-project-structure-configuration-and-a-readme.md) |
|:------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------------------:|

# Module 02: Your First Flask App
## Lesson 04: Requests and responses

### What you'll learn

Routes decide what to do with a request. In this lesson you'll learn to look
inside that request, and to control the response you send back, including
its status code.

By the end of this lesson you'll be able to:

- Read query strings and other data from the `request` object
- Return JSON and set a status code
- Trigger an error response on purpose

### Looking inside a request

When you visit an address like `/echo?name=Ada&colour=green`, everything
after the `?` is a **query string**. Flask gives you access to it, and much
more, through the `request` object. Add this route:

```python
from flask import Flask, abort, jsonify, redirect, request, url_for


@app.route("/echo")
def echo():
    return jsonify(request.args.to_dict())
```

`request.args` holds the query string. `jsonify` turns a Python dictionary
into **JSON**, a simple text format that programs use to exchange data, and
sets the right content type.

Visit `http://127.0.0.1:8000/echo?name=Ada&colour=green`. You should see:

```json
{"colour": "green", "name": "Ada"}
```

Some other things you can read from `request`:

| Expression        | What it gives you                                        |
|-------------------|----------------------------------------------------------|
| `request.args`    | The query string (`?a=1`)                                |
| `request.form`    | Data from a submitted form (you'll use this in Module 3) |
| `request.method`  | `"GET"`, `"POST"` and so on                              |
| `request.headers` | The headers the browser sent                             |

### Controlling the response

A response is more than text. It has a body, a status code and headers.
You can return a status code as a second value:

```python
@app.route("/teapot")
def teapot():
    return "I'm a teapot", 418
```

And you can stop a request with an error using `abort`:

```python
@app.route("/forbidden-fruit")
def forbidden_fruit():
    abort(404)
```

Visit both. Flask shows its standard error page for the 404. In Module 2
you'll learn to make your own.

### Look at it from outside

You can inspect responses in the browser's Network tab, but `curl` shows
them plainly too. The `-i` option includes the status line and headers.

**macOS (Terminal):**

```bash
curl -i "http://127.0.0.1:8000/echo?name=Ada"
```

**Windows (PowerShell):**

```powershell
curl.exe -i "http://127.0.0.1:8000/echo?name=Ada"
```

(Keep the quote marks. Without them, some shells treat the `?` or `&`
specially.) You'll see `HTTP/1.1 200 OK`, a `Content-Type` of
`application/json`, and then the body.

### Try it

1. Add `/echo`, `/teapot` and `/forbidden-fruit`.
2. Visit `/echo` with different query strings. What happens with none at
   all?
3. Use `curl -i` (or `curl.exe -i`) on `/echo`, `/teapot` and
   `/forbidden-fruit`. Write down the status code of each.
4. Write a short note in `notes/web-notes.md` comparing what you see in the
   browser with what `curl` shows.
5. Commit:

   ```
   git add src notes
   git commit -m "Explore requests and responses"
   ```

### If something goes wrong

| What you see                                                       | What it probably means                                  | What to do                                                                                |
|--------------------------------------------------------------------|---------------------------------------------------------|-------------------------------------------------------------------------------------------|
| `NameError: name 'jsonify' is not defined` (or `request`, `abort`) | Missing import                                          | Add it to the `from flask import ...` line                                                |
| `TypeError: Object of type ... is not JSON serializable`           | You passed something to `jsonify` that isn't plain data | Pass a dictionary, list, string or number. `request.args.to_dict()` is a plain dictionary |
| `curl` seems to hang or shows an error about the connection        | The server isn't running                                | Start it with `make run` in another terminal                                              |
| `curl` on Windows gives odd output                                 | You typed `curl` instead of `curl.exe`                  | Use `curl.exe`                                                                            |
| The `&` in the address cuts the URL short in the terminal          | The shell treated `&` as a special character            | Wrap the whole address in double quotes                                                   |

### Check yourself

- What does `request.args` hold, and how is it different from
  `request.form`?
- What status codes did your three test routes return?
- Can you explain what `jsonify` does?

| [← Previous: Lesson 03](03-routing-in-depth.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-project-structure-configuration-and-a-readme.md) |
|:------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------------------:|
