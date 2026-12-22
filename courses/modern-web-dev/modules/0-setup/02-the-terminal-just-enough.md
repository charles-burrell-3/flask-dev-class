| [← Previous: Lesson 01](01-welcome-to-the-course.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-why-use-a-package-manager.md) |
|:-----------------------------------------------------|:------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 02: The terminal, just enough

### What you'll learn

The terminal can feel intimidating at first. It's a black or white window
where you type commands instead of clicking. You'll use it every day in this
course, so we're going to make friends with it now. You won't need to
master it. You just need enough to move around, run commands, and read what
comes back.

By the end of this lesson you'll be able to:

- Open the terminal and tell where you are in your files
- Move between folders, create folders and files, and read the results
- Know when to open a window as Administrator, and when not to

### Open your terminal

**macOS (Terminal):** Press `Command` + `Space`, type `Terminal`, and press
`Return`.

**Windows (PowerShell):** Click the Start menu, type `PowerShell`, and open
**Windows PowerShell**. (If you also see a program called **Terminal**,
that's fine too, as long as it's running PowerShell.)

You'll see a line of text ending in a symbol, with a blinking cursor. That
line is called the **prompt**, and it's the terminal telling you it's ready
for a command. It usually shows your username and the folder you're in.

### Where am I?

Every time you use the terminal, you're "in" a folder, called the **current
folder**. Most beginner mistakes come from running the right command in the
wrong place, so the first question to ask whenever something goes wrong is:
where am I?

Try it. Type this and press `Return` (or `Enter`):

```
pwd
```

It prints the full path to your current folder. On macOS you'll see
something like:

```
/Users/ada
```

On Windows you'll see something like:

```
Path
----
C:\Users\Ada
```

Now list what's in that folder:

```
ls
```

You'll see the names of the files and folders there. Those commands, `pwd`
(print working directory) and `ls` (list), work the same on both systems.

### Moving around and making things

Here are the handful of commands that cover most of what you'll need:

| Command        | What it does                 |
|----------------|------------------------------|
| `pwd`          | Shows which folder you're in |
| `ls`           | Lists what's in the folder   |
| `cd <folder>`  | Moves into a folder          |
| `cd ..`        | Moves up one folder          |
| `mkdir <name>` | Makes a new folder           |
| `cat <file>`   | Shows what's in a file       |

Two shortcuts will save you a lot of typing and mistakes. Press the
**Tab** key to finish a name for you, for example type `cd Doc` and press
Tab. Press the **Up arrow** to bring back your previous command.

Let's use them. Create a folder for your course project, then step inside
and make a notes folder:

```
mkdir tasktrail
cd tasktrail
mkdir notes
ls
```

You should see `notes` listed. Now create a tiny file and look at it:

```
echo hello > hello.txt
cat hello.txt
```

It prints `hello`. Finally, go back up to the folder you started in:

```
cd ..
pwd
```

### When to use Administrator

Installing a program changes your whole computer, so it needs extra
permission.

- **On macOS**, the system will ask for your password when it needs it.
  Type it in. Don't worry if no characters appear as you type. That's
  normal, and it's still receiving them.
- **On Windows**, you need to open PowerShell **as Administrator** for the
  install steps that say so. Click Start, type `PowerShell`, right-click
  **Windows PowerShell**, and choose **Run as administrator**. Click Yes if
  Windows asks. The title bar will say "Administrator".

Use that power only for the steps that call for it. For everything else,
including all your Python work, use a normal window, so one slip can't
damage your system. Whenever a step in this module says **(Administrator)**,
that's your cue.

### Check yourself

- Can you open your terminal and say which folder you're in?
- Can you create a folder, go into it, and come back out?
- Can you say which kind of window you'd need to install a program on
  Windows, and why you wouldn't stay in it?

### If something goes wrong

| What you see                                          | What it probably means                                  | What to do                                                                    |
|-------------------------------------------------------|---------------------------------------------------------|-------------------------------------------------------------------------------|
| `command not found` or `is not recognized`            | A typo, or the tool isn't installed                     | Check the spelling and try again                                              |
| `No such file or directory` or `Cannot find path`     | You're in the wrong folder, or the name is misspelled   | Run `pwd` and `ls` to see where you are and what's there                      |
| Nothing seems to happen after you press Enter         | The command finished quietly, or is still running       | Many commands print nothing when they succeed. Try `ls` to look at the result |
| A strange prompt appears and the terminal seems stuck | You may have started something that's waiting for input | Press `Ctrl` + `C` to cancel and get your prompt back                         |

### Try it

Make a folder called `practice`. Go into it, create two files with `echo`,
list them, show one with `cat`, then go back up and confirm with `pwd` that
you're where you started. Don't worry if you have to look back at the
table. That's what it's there for.

| [← Previous: Lesson 01](01-welcome-to-the-course.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-why-use-a-package-manager.md) |
|:-----------------------------------------------------|:------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|
