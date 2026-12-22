# Module 08: Application Architecture

## Welcome to Module 8

TaskTrail works. It has forms, a database, accounts and private data. But look at
`src/tasktrail/__init__.py`. Over seven modules, nearly everything has piled up in
that one file: the routes for projects, tasks and logins, helper functions, error pages,
extensions, and settings. It's long, it's getting hard to find things, and it contains
something we've been warning you about since Module 3: a `SECRET_KEY` written straight
into the code, in a public repository.

This module doesn't add a single feature. It's about **structure**: the way the code
is organised, so that the app stays easy to change as it grows. It's a bit like tidying
a workshop. Nothing you can sell comes out of it, but everything afterwards gets faster
and safer. And it's a necessary step. In Module 9 you'll test the app, and in
Module 10 you'll put it in a container. Both of those are much easier with a tidy app
that reads its settings from the environment.

You'll do three things:

- Split the routes into **blueprints**, one per area of the app
- Build the app inside a function, the **application factory**
- Move every setting and secret out of the code, into **environment variables**

## What you'll be able to do

By the end of this module you'll be able to:

- Explain why one big file stops scaling, and what a blueprint is
- Split an app into blueprints, and update every `url_for` that points at one
- Create the app inside `create_app()`, and attach extensions with `init_app`
- Explain why tests need a factory
- Keep settings in config classes, one for each situation
- Load secrets from environment variables and a `.env` file
- Keep secrets out of Git, and say what to do when one leaks

## The lessons

| Lesson | Topic                                                        | You'll install |
|--------|--------------------------------------------------------------|----------------|
| 01     | [Blueprints](01-blueprints.md)                               | Nothing        |
| 02     | [The application factory](02-the-application-factory.md)     | Nothing        |
| 03     | [Configuration and secrets](03-configuration-and-secrets.md) | python-dotenv  |
| 04     | [Review and wrap-up](04-review.md)                           | Nothing        |

Work through them in order. There's no `checkpoint` tag for this module, because it
adds no features. Its work is checked at `checkpoint-09`, after testing. But you'll
still merge a pull request at the end, as always.

## Refactoring: changing structure without changing behaviour

A **refactor** changes how code is arranged, while leaving what it *does* exactly the
same. It's risky in a particular way. Nothing is meant to look different, so if
something breaks, you've no new feature to blame it on, and the breakage can be
anywhere. Three habits make it safe:

1. **Start from a clean, committed state.** If it all goes wrong, you can throw away
   your changes with one command and begin again. You'll check this in Lesson 8.1.
2. **Take a "before" snapshot.** You'll record what your app's routes look like before
   you start, so you can prove they're unchanged after.
3. **Use a safety net.** You wrote one in Lesson 7.6: a script that visits every route
   and shows what happens. It's your regression check for this whole module. Module 9
   turns that idea into proper automated tests.

Expect the app to be **broken for a while** in the middle of each lesson. Moving code
around means changing several files before the whole thing works again. That's normal,
and it's why the commit comes first.

## Before you start

You should have finished Module 7 and merged it, with `checkpoint-07` tagged. Check that
your tools are in order and `main` is up to date:

```
make check
git switch main
git pull
git status
```

Everything should pass, and `git status` should be clean. Then start this module's
branch:

```
git switch -c module-08
```

As always, commands under **macOS (Terminal)** and **Windows (PowerShell)** are for
those systems, and unlabelled commands work on both. If you get stuck, read the "If
something goes wrong" table, check Appendix D, search the exact error, then ask in the
course community.

## What you'll have at the end

- Routes organised into four blueprints (`main`, `auth`, `projects` and `tasks`)
- An application factory, `create_app()`, that builds the app on demand
- Settings in config classes, with every secret read from the environment
- A `.env` file (never committed) and a `.env.example` (committed, with no real values)
- A real, random `SECRET_KEY` that appears nowhere in Git
- A pull request, merged into `main`

## A tip for the whole module

Change one thing at a time, and run the app after each change. When you move a route,
reload the page it serves before you move the next one. A refactor done in small,
checked steps is dull and safe. A refactor done all at once is how you lose an
afternoon.
