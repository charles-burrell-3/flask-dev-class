| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-your-first-flask-app.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|

# Module 02: Your First Flask App
## Lesson 01: How the web works

### What you'll learn

Before we build a web app, let's look at what a web app actually does. It's
less mysterious than it seems, and understanding it makes everything else in
the course easier to follow.

By the end of this lesson you'll be able to:

- Describe a request and a response
- Read an HTTP status code
- Use your browser's developer tools to watch a real request

### The conversation

Whenever you visit a web page, a conversation happens:

1. Your browser (the **client**) sends a **request** to a computer
   somewhere (the **server**). A request says what the browser wants, for
   example, "give me the page at this address".
2. The server sends back a **response**: some content (usually a web page),
   and a **status code** that says how it went.

A web app is a program on the server that takes each request, decides what
to do, and builds a response. Flask is the tool we'll use to write that
program.

Two things about requests are worth knowing:

- Each has a **method**. `GET` means "give me something", and is what
  happens when you type an address. `POST` means "here's some data for
  you", and is what happens when you submit a form.
- Each response has a **status code**. A few you'll meet constantly:

| Code       | Meaning                        |
|------------|--------------------------------|
| 200        | OK, here's what you asked for  |
| 301 or 302 | Go somewhere else (a redirect) |
| 404        | Not found                      |
| 500        | The server hit an error        |

### Watch it happen

Let's look at a real conversation. Open your browser and visit any website.
Then:

1. Open the developer tools. In Chrome, Edge or Firefox press `F12`, or
   `Ctrl` + `Shift` + `I` on Windows, or `Command` + `Option` + `I` on a
   Mac.
2. Click the **Network** tab.
3. Reload the page.

You'll see a list of every request your browser made to build the page: the
page itself, images, stylesheets and more. Click the first one. You can see
its **method**, its **status code**, and under the headers, its **content
type** (what kind of thing came back).

Now try the same thing from the terminal. This asks a server for just the
headers:

**macOS (Terminal):**

```bash
curl -I https://example.com
```

**Windows (PowerShell):**

```powershell
curl.exe -I https://example.com
```

(On Windows, remember to type `curl.exe`. Plain `curl` means something
different in PowerShell.)

You'll see something like `HTTP/2 200` and a list of headers. That's a
server answering a request, with no browser involved.

### Try it

Choose three websites. For each, record the method, status code and content
type of the main page, and of one image. Find one request that returns
something other than HTML. Save your notes in `notes/web-notes.md`. You
should end up with nine findings.

### Check yourself

- Can you explain what a request and a response are?
- What do 200, 404 and 500 mean?
- What's the difference between a `GET` and a `POST`?
- Can you find a request's status code in your browser's Network tab?

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-your-first-flask-app.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|
