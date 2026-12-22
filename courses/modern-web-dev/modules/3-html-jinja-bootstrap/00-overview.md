# Module 03: Jinja Templates, HTML/CSS and Bootstrap

## Welcome to Module 3

So far your app answers every request with a line of plain text. That's
fine for learning how routes work, but real websites send back real pages.
In this module you'll turn TaskTrail into one.

You'll learn three things that work together:

- **Jinja**, Flask's template language, which lets you write an HTML page
  once and fill it with data.
- **HTML and CSS**, the languages every web page is made of. You'll learn
  just enough to read and write them with confidence.
- **Bootstrap**, a ready-made set of styles, so your pages look good
  without you being a designer.

All the data in this module is made up and typed straight into Python.
That's on purpose. Your pages come first, and the real database arrives
in Module 6. When it does, you'll feel the difference.

## The lessons

| Lesson | Topic                                                                  | You'll install |
|--------|------------------------------------------------------------------------|----------------|
| 01     | [Jinja basics](01-jinja-basics.md)                                     | Nothing        |
| 02     | [Template inheritance](02-template-inheritance.md)                     | Nothing        |
| 03     | [HTML and CSS essentials](03-html-and-css-essentials.md)               | Nothing        |
| 04     | [Styling with Bootstrap](04-styling-with-bootstrap.md)                 | Nothing        |
| 05     | [Flash messages and error pages](05-flash-messages-and-error-pages.md) | Nothing        |
| 06     | [Build the TaskTrail interface](06-build-the-tasktrail-interface.md)   | Nothing        |
| 07     | [Review and checkpoint](07-review.md)                                  | Nothing        |

## Before you start

You should have finished Module 2. Open a terminal in your `tasktrail`
folder and run:

```
make check
```

Everything should pass. Also make sure Git is in good shape:

```
git switch main
git pull
git status
```

`git status` should say your working tree is clean. If it doesn't, commit
or restore your changes first (Module 1 has the commands).

As before, commands under **macOS (Terminal)** and **Windows
(PowerShell)** are for those systems, and unlabelled commands work on both.

## What gets installed

Nothing! Jinja comes with Flask, and Bootstrap loads from the internet
through a link in your HTML, so there's nothing to install. Use this
module's `make check` at the end to confirm all is well.

## What you'll have at the end

- Pages built from templates, not Python strings
- One shared layout (navbar, footer) that every page uses
- A TaskTrail interface styled with Bootstrap: a project list as cards,
  and a project page with its tasks
- Flash messages and a custom "not found" page
- Your work compared against a reference, and tagged `checkpoint-03`

## Start a branch

Do this module's work on its own branch:

```
git switch -c module-03
```
