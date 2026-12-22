# Module 01: Git and GitHub

## Welcome to Module 1

Before we build anything, let's set up the habits that will protect
everything you build. In this module you'll learn **Git**, which keeps a
history of your project so you can undo mistakes and try ideas safely, and
**GitHub**, which keeps a copy of your project online.

You'll use both for the rest of the course. Learn them now, and every line
of TaskTrail you write afterwards is already backed up and recoverable.
It's the same order professionals work in.

## The lessons

| Lesson | Topic                                                                                                          | You'll install    |
|--------|----------------------------------------------------------------------------------------------------------------|-------------------|
| 01     | [Git, your project's time machine](01-git-your-projects-time-machine.md)                                       | Git               |
| 02     | [GitHub, sharing and backing up your work](02-github-sharing-and-backing-up-your-work.md)                      | `gh` (GitHub CLI) |
| 03     | [Protecting `main` and working through pull requests](03-protecting-main-and-working-through-pull-requests.md) | Nothing           |
| 04     | [Undoing mistakes and exploring history](04-undoing-mistakes-and-exploring-history.md)                         | Nothing           |
| 05     | [Keeping a changelog](05-keeping-a-changelog.md)                                                               | Nothing           |
| 06     | [Review and checkpoint](06-review.md)                                                                          | Nothing           |

## Before you start

You should have finished Module 0. A quick way to check is to open a
terminal in your `tasktrail` folder and run:

```
make check
```

If every check passes, you're ready. If not, the fix hints will point you
back to the right lesson.

As in Module 0, commands under **macOS (Terminal)** and **Windows
(PowerShell)** are for those systems, and unlabelled commands work on both.
Placeholders look like `<this>`. If you get stuck, use the same routine as
before: read the "If something goes wrong" section, check Appendix D,
search the exact error, then ask in the course community.

## What you'll have at the end

- Git installed, and your project tracked as a repository with a clear
  history
- A GitHub account, with your project backed up online
- A repository that **doesn't allow direct commits to `main`**: every
  change goes through a reviewed pull request, as it does on professional
  teams
- The branch, commit, push, pull request and merge loop you'll use all
  course
- The ability to undo mistakes and look back through your history
- A `CHANGELOG.md` summarizing the changes for each checkpoint tag
- Your work tagged `checkpoint-01`