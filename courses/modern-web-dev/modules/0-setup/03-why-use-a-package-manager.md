| [← Previous: Lesson 02](02-the-terminal-just-enough.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-installing-homebrew-or-chocolatey.md) |
|:--------------------------------------------------------|:------------------------------:|:------------------------------------------------:|-------------------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 03: Why use a package manager

### What you'll learn

Before we install anything, let's talk about *how* we install things,
because it shapes the whole course. This lesson is short on typing and long
on thinking, and it's worth the few minutes.

By the end of it you'll be able to:

- Explain what a package manager is
- Compare it with installing software by hand
- Understand what you're trusting when you run an install command

### What's a package manager?

You've probably installed software before by visiting a website,
downloading a file, running an installer and clicking "Next" a few times.
That works, but it's slow, it's easy to pick the wrong download, and it's
hard to repeat exactly on another computer.

A **package manager** is a program that does all of that for you, from a
single typed command. It finds the software in a catalog, downloads it,
installs it, and later can update or remove it. Think of it as an app store
you control by typing.

There are two kinds of package manager in this course, and it helps to name
them now:

- **[Homebrew](https://brew.sh/)** (on macOS) and **[Chocolatey](https://chocolatey.org/)** (on Windows) install
  **programs on your computer**, like Python and VS Code.
- **[uv](https://docs.astral.sh/uv/)**, which you'll meet in lesson 0.6, installs **libraries inside a
  Python project**.

### Why bother?

- **It's faster.** One line instead of a dozen clicks.
- **It's repeatable.** The same command gives the same result on any
  computer. Imagine setting up fifty laptops by hand.
- **It's easy to update and remove.** No hunting for uninstallers.
- **It's what professionals do.** Developers use package managers to set
  up their machines, and to write scripts that set up new ones.

### A word about trust

There's one thing worth understanding before you run any install command.
The commands in the next lesson download a script from the internet and run
it on your computer. That's a real act of trust. It's perfectly normal, and
these ones come straight from the official Homebrew and Chocolatey
websites, but it's a good habit to know what you're doing.

The working rule is simple: only run commands like this from sources you
have good reason to trust, such as a tool's official website, and read what
you're about to run if you can. You don't have to understand every line.
You just want to see that it looks like what it claims to be.

### Check yourself

- In your own words, what does a package manager do?
- What's the difference between Homebrew or Chocolatey and uv?
- What's one thing you'd check before running an install command someone
  sent you?

### Try it

Open a browser and look up how to install Python the manual way, from its
official website. Don't actually do it. Just read the steps and count them.
Then write down a quick comparison of the manual way and a one-line
package manager command:

- How many steps does each take?
- What could go wrong in each?
- How would you update or remove the program afterwards?
- How would you do the same thing on a second computer?

Keep your notes. You'll add to them in the next lessons.

| [← Previous: Lesson 02](02-the-terminal-just-enough.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-installing-homebrew-or-chocolatey.md) |
|:--------------------------------------------------------|:------------------------------:|:------------------------------------------------:|-------------------------------------------------------------:|
