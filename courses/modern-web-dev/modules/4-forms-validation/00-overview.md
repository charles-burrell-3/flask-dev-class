# Module 04: Forms and Validation

## Welcome to Module 4

Right now TaskTrail is a one-way street. It shows data, but visitors can't
change anything. In this module you'll fix that. By the end, people will be
able to create, edit and delete projects and tasks from their browser, and
your app will check what they type before trusting it.

Forms are also where web apps get attacked most often: forged requests,
missing fields, and text that was never meant to be there. So this module
is as much about **safety** as it is about features. You'll learn to build
forms that are friendly to the people using them and hard for anyone else
to abuse.

## One thing to know up front

Your data is still stored in Python lists, in memory. When you restart the
app, every change you made disappears. That's deliberate. It will bug you,
and that feeling is the reason Module 6 (databases) exists. For now, think
of this module as building the doorway, and the database as the room behind
it.

## What you'll be able to do

By the end of this module you'll be able to:

- Build HTML forms and handle POST requests in Flask
- Define forms as Python classes with Flask-WTF
- Protect forms against CSRF
- Validate input and show helpful error messages
- Use the Post/Redirect/Get pattern, with flash messages
- Create, edit and delete projects and tasks

## The lessons

| Lesson | Topic                                                                                                                     | You'll install |
|--------|---------------------------------------------------------------------------------------------------------------------------|----------------|
| 01     | [HTML forms and POST](01-html-forms-and-post.md)                                                                          | Nothing        |
| 02     | [Flask-WTF forms and CSRF protection](02-flask-wtf-forms.md)                                                              | Flask-WTF      |
| 03     | [Validation](03-validation.md)                                                                                            | Nothing        |
| 04     | [Post/Redirect/Get and flash messages, and saving data in memory](04-post-redirect-get-flash-messages-and-saving-data.md) | Nothing        |
| 05     | [Edit and delete flows](05-edit-and-delete-flows.md)                                                                      | Nothing        |
| 06     | [Review and checkpoint](06-review.md)                                                                                     | Nothing        |

Work through them in order. Each lesson builds on the last, and each one
ends with a short "Check yourself". If you can't answer those questions,
that's a sign to go back over the lesson before moving on.

## Before you start

You should have finished Module 3 and merged it. Check that your tools are
in order and `main` is up to date:

```
make check
git switch main
git pull
git status
```

Everything should pass, and `git status` should be clean. If it isn't,
sort that out first (Module 1 has the commands).

Then start this module's branch:

```
git switch -c module-04
```

You'll do all of this module's work on that branch, and open a pull request
at the end, in Lesson 4.6.

As always, commands under **macOS (Terminal)** and **Windows
(PowerShell)** are for those systems, and unlabelled commands work on both.
If you get stuck, use the usual routine: read the "If something goes wrong"
table, check Appendix D, search the exact error, then ask in the course
community.

## What you'll have at the end

- Working create, edit and delete flows for projects and tasks
- Forms that check their input and explain what's wrong
- CSRF protection on every form
- A pull request, merged into `main`
- Your work compared against a reference, and tagged `checkpoint-04`
- `make check` passing at stage 4
