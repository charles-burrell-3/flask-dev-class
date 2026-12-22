# Module 00: Getting Set Up

## Welcome

Welcome, and thanks for being here! Over this course you're going to build
a real web application from scratch. By the end, you'll have designed it,
tested it, packaged it up, and put it on the internet. More importantly,
you'll understand how every piece of it fits together.

But first, we need to get your computer ready. That's what this module is
for. It's a quiet, practical start: no web pages yet, no databases, just
you, a terminal and a handful of tools. Once it's done, everything that
comes later will run smoothly.

Nobody is standing over your shoulder in a self-paced course, so this
module is written to be your guide. Every step tells you what you should
see, and what to do if you see something different. That second part
matters. Things go wrong when you set up a computer, even for
professionals. Fixing them is part of the skill, and you'll get good at it.

## How this module works

- **Go at your own pace.** Nothing is timed. Stop whenever you like and
  pick up again later.
- **Every lesson follows the same pattern.** You'll see what you're about
  to learn, then the steps, then a "Check it worked" or "Check yourself"
  section, then "If something goes wrong", and finally a "Try it" exercise
  where relevant.
- **Two systems, one course.** Commands appear under the labels **macOS
  (Terminal)** and **Windows (PowerShell)**. Follow the one that matches
  your computer and skip the other. If a command has no label, it works on
  both.
- **Copying and pasting is fine.** But type a few commands yourself. It
  helps more than you'd expect.
- **Placeholders look like `<this>`.** Replace them with your own value.
- **Your numbers will differ.** When an example says `Python 3.13.1`,
  you'll see something similar, not necessarily identical. That's fine.
- **The golden rule of this course: read the error message.** Most error
  messages are clearer than they first look, and they usually say what's
  wrong. When you ask for help, copy the message exactly.

## What you'll have at the end

When you finish Module 0 you'll have:

- A clear picture of where this course is going and what you'll build
- A terminal you're comfortable in
- A package manager (Homebrew or Chocolatey) that installs software for
  you
- Python 3, Visual Studio Code and uv installed and working
- A small Python project, a shell script and a Makefile that you wrote
- A verification script that tells you whether everything is set up
  correctly

Nothing else gets installed yet. No Git, no Docker, no database. Each tool
arrives in the module that needs it, so you're never installing something
you can't use yet. Git, for example, comes right at the start of Module 1.

## The lessons

| Lesson | Topic                                                                        | You'll install                           |
|--------|------------------------------------------------------------------------------|------------------------------------------|
| 01     | [Welcome to the course](01-welcome-to-the-course.md)                         | Nothing                                  |
| 02     | [The terminal, just enough](02-the-terminal-just-enough.md)                  | Nothing                                  |
| 03     | [Why use a package manager](03-why-use-a-package-manager.md)                 | Nothing                                  |
| 04     | [Installing Homebrew or Chocolatey](04-installing-homebrew-or-chocolatey.md) | Homebrew (macOS) or Chocolatey (Windows) |
| 05     | [Installing Python 3 and VS Code](05-installing-python-3-and-vs-code.md)     | Python 3, VS Code, Python extension      |
| 06     | [Meet uv](06-meet-uv.md)                                                     | `uv`                                     |
| 07     | [Your first Python file](07-your-first-python-file.md)                       | Nothing                                  |
| 08     | [Simple shell scripts](08-simple-shell-scripts.md)                           | Nothing                                  |
| 09     | [Automating with make](09-automating-with-make.md)                           | `make` (Windows only)                    |
| 10     | [Verify your setup](10-verify-your-setup.md)                                 | Nothing                                  |

## Before you start

Make sure you have:

- A computer running macOS or 64-bit Windows, with at least 8 GB of memory
  (16 GB is better) and 25 GB of free disk space
- Administrator rights, which just means you're allowed to install
  software on this computer
- A steady internet connection
- A quiet stretch of time for the first few lessons. Installs go more
  smoothly when you're not rushing

## Getting help

You'll get stuck at some point. Everyone does. When it happens, work down
this list:

1. **Re-read the step**, then read the "If something goes wrong" section
   under it. It covers the most common problems.
2. **Check Appendix D**, the troubleshooting guide.
3. **Search the exact error message.** Put it in quotes, and add the name
   of the tool and your operating system.
4. **Ask in the course community.** The link is on the course page. A good
   question gets a fast answer, so include:
   - what you were trying to do
   - the exact command you ran
   - what you expected to happen
   - what actually happened, with the full error text
   - your operating system and the versions of any tools involved

Writing the question out often solves the problem before you post it.