| [← Previous: Lesson 04](04-installing-homebrew-or-chocolatey.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-meet-uv.md) |
|:-----------------------------------------------------------------|:------------------------------:|:------------------------------------------------:|-----------------------------------:|

# Module 00: Getting Set Up
## Lesson 05: Installing Python 3 and VS Code

### What you'll learn

These are the two tools you'll use every day for the rest of the course:
**Python**, the language you'll write the application in, and **Visual
Studio Code** (VS Code), the editor where you'll write it. You'll install
both with one command.

By the end you'll be able to:

- Install both tools using your package manager
- Check each version
- Open VS Code and set it up for Python

### Install them

**macOS (Terminal):**

```bash
brew install python
brew install --cask visual-studio-code
```

**Windows (PowerShell, Administrator):**

```powershell
choco install python vscode -y
```

Compare this with the manual install you looked up in lesson 0.3. That's
the whole point of a package manager. When the installs finish, **close
your terminal and open a new one**. Windows users, open a normal (not
Administrator) PowerShell window from here on.

### Check it worked

**macOS (Terminal):**

```bash
python3 --version
code --version
```

**Windows (PowerShell):**

```powershell
python --version
code --version
```

You should see something like `Python 3.13.1`, and for `code` a few lines
starting with a version number. The exact numbers don't matter. What
matters is that the Python version starts with a 3.

You might wonder why macOS uses `python3` and Windows uses `python`.
That's just a difference in how each system is set up. When this course
says `python`, use `python3` on a Mac.

### Open VS Code and set it up

Open VS Code from your Applications folder or Start menu. Take a moment to
look around. On the left is the **file explorer**, in the middle is the
**editor** where you'll write code, and along the bottom is the **status
bar**.

1. Click the **Extensions** icon in the left sidebar (it looks like four
   squares).
2. Search for **Python** and install the one published by **Microsoft**.
3. Open your project folder. Use **File, Open Folder**, and choose the
   `tasktrail` folder you made in lesson 0.2.
4. Open VS Code's built-in terminal from the menu with **Terminal, New
   Terminal**.

That built-in terminal is the very same kind you've been using. Having it
right inside the editor is handy, because your code and your commands sit
side by side. From now on you can use whichever terminal you prefer.

You can also open a folder in VS Code straight from the terminal. Move into
the folder, then type:

```
code .
```

The dot means "this folder".

### If something goes wrong

| What you see                                         | What it probably means                               | What to do                                                                                                                                   |
|------------------------------------------------------|------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| `command not found: python` on a Mac                 | On macOS the command is `python3`                    | Use `python3`                                                                                                                                |
| Typing `python` on Windows opens the Microsoft Store | A Store shortcut is getting in the way               | Open **Settings, Apps, Advanced app settings, App execution aliases**, switch off the two **python** entries, then open a new PowerShell     |
| `python` is not recognized on Windows                | The terminal was opened before the install finished  | Close it and open a new one                                                                                                                  |
| `python --version` shows Python 2, or something old  | An older Python is earlier on your PATH              | Run `where python` (Windows) or `which -a python3` (macOS) to see which ones exist, and check Appendix D                                     |
| `code: command not found` on a Mac                   | The `code` command wasn't added                      | Open VS Code, press `Command` + `Shift` + `P`, type `shell command`, and choose **Install 'code' command in PATH**. Then open a new Terminal |
| `code` is not recognized on Windows                  | The terminal was opened before VS Code was installed | Close it and open a new one                                                                                                                  |
| Homebrew says a package wasn't found                 | The package name has changed                         | Run `brew search vscode` or `brew search visual-studio-code` and use the current name                                                        |

### Check yourself

- Do both version commands print a version, with Python starting with a 3?
- Is VS Code open on your `tasktrail` folder, with the Python extension
  installed?
- Can the built-in terminal in VS Code run `pwd` and show your folder?

| [← Previous: Lesson 04](04-installing-homebrew-or-chocolatey.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-meet-uv.md) |
|:-----------------------------------------------------------------|:------------------------------:|:------------------------------------------------:|-----------------------------------:|
