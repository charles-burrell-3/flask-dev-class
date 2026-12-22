# Module 07: Authentication and Access Control

## Welcome to Module 7

Right now, TaskTrail has a problem. Anyone who opens the app sees every project, and
can edit or delete any of them. That's fine for one person on one laptop, but an app
that other people will use needs to know **who is asking**, and to show each person
only what's theirs.

That takes two things, and they're easy to mix up:

- **Authentication** is working out *who someone is*. Registering, logging in and
  logging out.
- **Authorization**, or access control, is working out *what they're allowed to do*.
  Alice can see Alice's projects, but not Bob's.

You'll build both in this module. You'll also learn how login really works under the
hood (it's a cookie, and the details matter), why passwords are never stored as
they're typed, and how to find and fix one of the most common security holes on the
web. Of everything in the course, this is the module where mistakes cost the most in
real life, so take your time with it.

## What you'll be able to do

By the end of this module you'll be able to:

- Explain how a server remembers who you are, over a protocol that forgets everything
- Store passwords safely, and explain why you must never store them as typed
- Add a `User` model, and change existing tables with a migration
- Build registration, login and logout
- Protect pages so that only logged-in people can use them
- Make every query belong to the current user
- Find an *insecure direct object reference* by attacking your own app, and fix it

## The lessons

| Lesson | Topic                                                                               | You'll install |
|--------|-------------------------------------------------------------------------------------|----------------|
| 01     | [Sessions and cookies](01-sessions-and-cookies.md)                                  | Nothing        |
| 02     | [Password hashing, and the `User` model](02-password-hashing-and-the-user-model.md) | Nothing        |
| 03     | [Registration and login](03-registration-and-login.md)                              | Flask-Login    |
| 04     | [Protecting routes](04-protecting-routes.md)                                        | Nothing        |
| 05     | [Ownership and data scoping](05-ownership-and-data-scoping.md)                      | Nothing        |
| 06     | [Review and checkpoint](06-review.md)                                               | Nothing        |

Work through them in order. Lesson 7.5 is the most important one in the module, and
probably the most valuable security lesson in the whole course, so don't rush to
get to it.

## Things we'll deliberately leave for later

- The `SECRET_KEY` is still the made-up one from Module 3, written in your code.
  **That is not acceptable for a real app**, and Module 8 moves it out of the code
  and into the environment. Until then, don't put TaskTrail on the internet.
- Roles and admin accounts, "forgot my password" emails, "remember me" and
  two-factor login are all real features. They're also stretch goals. Get the basics
  right first.
- Automated tests for all this security code arrive in Module 9.

## Before you start

You should have finished Module 6 and merged it, with `checkpoint-06` tagged. Check
that your tools are in order and `main` is up to date:

```
make check
git switch main
git pull
git status
```

Everything should pass, and `git status` should be clean. Then start this module's
branch:

```
git switch -c module-07
```

As always, commands under **macOS (Terminal)** and **Windows (PowerShell)** are for
those systems, and unlabelled commands work on both. If you get stuck, read the "If
something goes wrong" table, check Appendix D, search the exact error, then ask in
the course community.

## What you'll have at the end

- A `User` model, and migrations that tie projects and tags to their owners
- Registration, login and logout, with hashed passwords
- Every private page requiring a login, and every query scoped to the current user
- A short write-up of the security holes you found and fixed in your own app
- A pull request, merged into `main`, and `checkpoint-07` on GitHub

## A tip for the whole module

Security work needs **two accounts**. From Lesson 7.3 onward, keep two browsers (or one
normal and one private window) open, logged in as two different users, so that you
can try to read one person's data from the other's account. Most security bugs don't
show up when you're testing as one user.

And adopt the attacker's mindset when you test. Don't only ask "does it work?". Ask
"what if I type a different number in the address bar?"
