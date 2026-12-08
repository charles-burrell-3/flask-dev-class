# Module 2: Your First Flask App

## Welcome to Module 2

Time to build. In Module 1 you set up your workflow: Git tracks your
history and GitHub keeps a copy online. Now you'll use that workflow to
build the first pages of TaskTrail with a framework called Flask.

You'll start by looking at how the web works, then build and run a small
app, learn how routes and requests work, lay out the project properly, and
practice reading errors, which is the skill that will save you the most
time in this whole course.

## The lessons

| Lesson | Topic                                                                    | You'll install |
|--------|--------------------------------------------------------------------------|----------------|
| 2.1    | [How the web works](01-web.md)                                           | Nothing        |
| 2.2    | [Your first Flask app](02-flask.md)                                      | Flask          |
| 2.3    | [Routing in depth](03-routing.md)                                        | Nothing        |
| 2.4    | [Requests and responses](04-request_response.md)                         | Nothing        |
| 2.5    | [Project structure, configuration and a README](05-project_structure.md) | Nothing        |
| 2.6    | [Reading errors and debugging](06-errors_debugging.md)                   | Nothing        |
| 2.7    | [Review and checkpoint](07-review.md)                                    | Nothing        |

## Before you start

You should have finished Module 1. A quick way to check is to open a
terminal in your `tasktrail` folder and run:

```
make check
```

If every check passes, you're ready. If not, the fix hints will point you
back to the right lesson. Your project should also be on GitHub, with
`main` up to date (`git status` is clean, and `git pull` has nothing to
fetch).

As before, commands under **macOS (Terminal)** and **Windows
(PowerShell)** are for those systems, and unlabelled commands work on both.
Placeholders look like `<this>`. If you get stuck, read the "If something
goes wrong" section, check Appendix D, search the exact error, then ask in
the course community.

## What you'll have at the end

- A web app running at `http://127.0.0.1:8000`, with several routes
- A tidy `src/tasktrail` project layout, with a `tests` folder beside `src`
- A project README that someone else could follow
- The skill of reading an error and fixing it
- Your work compared against a reference, and tagged `checkpoint-02`