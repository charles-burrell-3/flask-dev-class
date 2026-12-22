# Module 02: Your First Flask App

## Welcome to Module 2

Time to build. In Module 1 you set up your workflow: Git tracks your
history and GitHub keeps a copy online. Now you'll use that workflow to
build the first pages of TaskTrail with a framework called Flask.

You'll start by looking at how the web works, then build and run a small
app, learn how routes and requests work, lay out the project properly, and
practice reading errors, which is the skill that will save you the most
time in this whole course.

## The lessons

| Lesson | Topic                                                                                               | You'll install |
|--------|-----------------------------------------------------------------------------------------------------|----------------|
| 01     | [How the web works](01-how-the-web-works.md)                                                        | Nothing        |
| 02     | [Your first Flask app](02-your-first-flask-app.md)                                                  | Flask          |
| 03     | [Routing in depth](03-routing-in-depth.md)                                                          | Nothing        |
| 04     | [Requests and responses](04-requests-and-responses.md)                                              | Nothing        |
| 05     | [Project structure, configuration and a README](05-project-structure-configuration-and-a-readme.md) | Nothing        |
| 06     | [Reading errors and debugging](06-reading-errors-and-debugging.md)                                  | Nothing        |
| 07     | [Review and checkpoint](07-review.md)                                                               | Nothing        |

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