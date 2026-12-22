| [← Previous: Lesson 03](03-why-use-a-package-manager.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-installing-python-3-and-vs-code.md) |
|:---------------------------------------------------------|:------------------------------:|:------------------------------------------------:|-----------------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 04: Installing Homebrew or Chocolatey

### What you'll learn

This is the first time you'll change your computer, so we'll go carefully.
By the end you'll have a working package manager and you'll know how to
look things up with it.

You'll be able to:

- Install the package manager for your system
- Confirm that it works
- Use `search`, `info` and `list`

### Install it

Follow the section for your system.

**macOS (Terminal):** paste this one line and press `Return`:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Here's what to expect:

- It explains what it's about to do, and asks you to press `Return` to
  continue.
- It asks for your password. Type it and press `Return`. Nothing shows as
  you type, which is normal.
- It may install Apple's **Command Line Tools** first. That can take a few
  minutes. Be patient and let it finish.
- At the very end, it prints a section called **Next steps**, with two
  lines to run so your Terminal can find Homebrew. **Copy and run those two
  lines.** They're easy to miss, and skipping them is the most common
  reason Homebrew "doesn't work" after installing.

When it's done, close Terminal completely and open a new one.

**Windows (PowerShell, Administrator):** open PowerShell as Administrator
(see lesson 0.2), then run these lines one after another:

```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = `
  [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
iex ((New-Object System.Net.WebClient).DownloadString(
  'https://community.chocolatey.org/install.ps1'))
```

It prints a lot of text and finishes by telling you Chocolatey is ready.
When it's done, close PowerShell and open a new Administrator window.

### Check it worked

Run the version command for your system:

**macOS (Terminal):**

```bash
brew --version
```

**Windows (PowerShell):**

```powershell
choco --version
```

You should see a version number, something like `Homebrew 4.x.x` on macOS
or `2.x.x` on Windows. If you do, it worked.

### Why close and reopen the terminal?

A terminal reads its list of known commands when it starts. Anything you
install afterwards doesn't show up until you open a new one. That's the
explanation behind a huge share of "command not found" errors, and it will
come up again. When in doubt, close the terminal and open a new one.

That list of places a terminal looks is called the **PATH**. It's just an
ordered list of folders. Homebrew's final two lines add its folder to that
list.

### Try it: look things up

A package manager is something you can explore. Try these, swapping in
the right name for your system.

**macOS (Terminal):**

```bash
brew search python
brew info python
brew info uv
brew info visual-studio-code
brew list
```

**Windows (PowerShell):**

```powershell
choco search python
choco info python
choco info uv
choco info vscode
choco list
```

Write down the current version of Python, uv and VS Code. Package names and
versions change over time, so when an install ever fails, searching the
catalog for the current name is a good first move. Here's a handy summary
you can come back to:

| Task           | Homebrew                | Chocolatey (Administrator)  |
|----------------|-------------------------|-----------------------------|
| Search         | `brew search <name>`    | `choco search <name>`       |
| Details        | `brew info <name>`      | `choco info <name>`         |
| Install        | `brew install <name>`   | `choco install <name> -y`   |
| List installed | `brew list`             | `choco list`                |
| Upgrade one    | `brew upgrade <name>`   | `choco upgrade <name> -y`   |
| Remove         | `brew uninstall <name>` | `choco uninstall <name> -y` |

One rule for the rest of the course: only install what the lesson asks
for, and please don't run an "upgrade everything" command partway through.
A surprise update to Python or Docker in the middle of a module can cost
you an afternoon.

### If something goes wrong

| What you see                                                             | What it probably means                                               | What to do                                                                                                                                                                                         |
|--------------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `brew: command not found` right after installing                         | Homebrew isn't on your PATH yet                                      | Run the two "Next steps" lines the installer printed, then open a new Terminal. If you've lost them, run `brew shellenv` instructions from the Homebrew site, or search "Homebrew PATH next steps" |
| The Homebrew install seems to hang                                       | It's installing Command Line Tools, which takes a while              | Wait. Check for a pop-up window asking you to agree to terms                                                                                                                                       |
| `choco` is not recognized                                                | The window was opened before the install finished, or isn't elevated | Close it and open a new PowerShell **as Administrator**                                                                                                                                            |
| "Chocolatey detected you are not running from an elevated command shell" | You're in a normal window                                            | Reopen PowerShell as Administrator and run the command again                                                                                                                                       |
| `Set-ExecutionPolicy` fails with an access error                         | The window isn't elevated                                            | Open PowerShell as Administrator                                                                                                                                                                   |
| The install fails with a network or certificate error                    | Your connection, VPN or a firewall is interfering                    | Check your internet, try turning off a VPN, then run the command again                                                                                                                             |
| You pasted the command and got a long error                              | A line may have broken when you copied it                            | Copy it again and make sure every line of the command was pasted                                                                                                                                   |

### Check yourself

- Does `brew --version` or `choco --version` print a version number in a
  newly opened terminal?
- Can you explain why you had to reopen the terminal?
- Did you look up Python, uv and VS Code, and write down their versions?

| [← Previous: Lesson 03](03-why-use-a-package-manager.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-installing-python-3-and-vs-code.md) |
|:---------------------------------------------------------|:------------------------------:|:------------------------------------------------:|-----------------------------------------------------------:|
