| [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-the-terminal-just-enough.md) |
|:-------------------------------|:------------------------------------------------:|----------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 01: Welcome to the course

### What you'll learn

This lesson is a short orientation, and you won't type any commands. By
the end you'll know where the course is going, what you're building, and
how the course is set up to help you. Let's start with the big picture.

**The goal of the course.** By the end, you'll be able to build, test,
package and deploy a database-backed web application, and explain every
layer of it. That last part matters as much as the first. You're not here
to copy commands that happen to work. You're here to understand what each
piece does, so you can build things on your own afterwards.

**What you'll build.** Everything in this course goes toward one
application, called TaskTrail. It's a simple, useful web app. People
register an account, create projects, add tasks to them, and tag and
filter those tasks. Everyone sees only their own data. By the end it will
be running on the internet. Because every learner builds the same
application, the lessons line up, the examples match what you see on your
screen, and the checkpoints let you compare your work against a reference.

**The tools you'll meet.** Don't worry about understanding these yet. Just
get a feel for where each one fits, like a job title on a team:

| Tool                   | Its job                                            |
|------------------------|----------------------------------------------------|
| Python and Flask       | Run the application                                |
| uv                     | Look after your project's Python libraries         |
| Jinja and Bootstrap    | Build and style the web pages                      |
| SQL and SQLAlchemy     | Store and retrieve the data                        |
| Docker and Terraform   | Package the application and describe where it runs |
| Shell scripts and make | Save the commands you repeat                       |
| Git                    | Keep a history of your work and share it           |

**The order of the course.** The course follows the order in which an
application is really built. It starts with foundations: the terminal,
package managers and Python. Next you'll meet Git and build your first web
pages. Then come data, users, structure and tests. Only after all that do
you package the application, describe the infrastructure and put it live.
It ends with a final push to finish the app, and a chance to show it off.

You'll install each tool only when you need it. That's on purpose.
Installing everything on day one hides what each tool is for, and it means
a failed install of something you won't touch for weeks can ruin your first
week. Docker, for example, is nowhere near your computer yet.

**How the course helps you learn.** Three habits run through the whole
thing:

- You build one application all the way through, so every lesson builds on
  the one before and nothing is a throwaway exercise.
- Sometimes you'll be given a project that's broken on purpose, and your
  job is to read the errors and fix it. Reading an error message is the
  most useful skill in programming, and the one most beginners try to
  avoid. Here, you practice it on purpose.
- You'll have shared checkpoints, which are reference versions of the app
  at key moments. If you ever get lost, you can compare your work against
  one and carry on. Falling behind once never means being behind for good.

Mistakes aren't a sign that something has gone wrong. They're part of the
plan.

### Check yourself

You don't need to memorize anything here. See whether you can answer these
in your own words:

- What's the goal of this course, in one sentence?
- What's TaskTrail, and what can someone do with it?
- Why isn't Docker installed on your computer yet?
- If you get stuck, what's the first thing you should do?

If you can answer all four, you're ready to move on.

### Try it

Open a notes app, or a piece of paper, and write down two things:

1. What you'd like to be able to build by the end of this course.
2. One thing you're nervous about.

Keep it handy. You'll save it as a file in lesson 0.7, and it's a lovely
thing to look back on when you finish. Plenty of people feel nervous about
the command line, databases, or keeping up. That's completely normal, and
this course is built to help with exactly those worries.

| [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-the-terminal-just-enough.md) |
|:-------------------------------|:------------------------------------------------:|----------------------------------------------------:|
