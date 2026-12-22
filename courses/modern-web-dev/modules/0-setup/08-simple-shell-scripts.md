| [← Previous: Lesson 07](07-your-first-python-file.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 09 →](09-automating-with-make.md) |
|:------------------------------------------------------|:------------------------------:|:------------------------------------------------:|------------------------------------------------:|

# Module 00: Getting Set Up
## Lesson 08: Simple shell scripts

### What you'll learn

Up to now you've been typing commands. In this lesson you'll learn to save
a group of them in a file, so you can run them again whenever you like. That
file is a **shell script**.

There's one complication worth being upfront about. macOS and Windows speak
different shell "languages", so you'll write your script in your own
system's language. The ideas are identical, though, and those ideas are the
real lesson. You already know them from Python.

By the end you'll be able to:

- Explain what a shell script is and why you'd write one
- Write and run a short script on your system
- Use variables, arguments, a loop and a condition
- Read a command's exit status

### What's a script for?

Think about commands you've already typed more than once in this module. A
script lets you write them down once, and then:

- you can run them again with a single command
- you never mistype them
- you can share them with someone else

Programmers write scripts for anything they're tired of typing.

### Same ideas, different words

Here's how the same ideas look in each system:

| Idea                            | macOS (bash)                  | Windows (PowerShell)           |
|---------------------------------|-------------------------------|--------------------------------|
| File name                       | `greet.sh`                    | `greet.ps1`                    |
| Set a variable                  | `name="Ada"`                  | `$name = "Ada"`                |
| Use a variable                  | `$name`                       | `$name`                        |
| First argument                  | `$1`                          | `param([string]$Name)`         |
| Loop                            | `for n in 1 2 3; do ... done` | `foreach ($n in 1..3) { ... }` |
| Condition                       | `if [ -f file ]; then ... fi` | `if (Test-Path file) { ... }`  |
| Does a command exist?           | `command -v uv`               | `Get-Command uv`               |
| Exit status of the last command | `$?`                          | `$LASTEXITCODE`                |

If you squint, you'll see Python's variables, loops and `if` statements in
there, wearing different clothes.

### Your first script

**macOS (Terminal):** in VS Code, create `greet.sh` in your `tasktrail`
folder:

```bash
#!/usr/bin/env bash
set -e
name="${1:-friend}"
echo "Hello, $name"
for n in 1 2 3; do
  echo "Count: $n"
done
```

The first line tells the system which program should run the file. `set -e`
makes the script stop at the first error, which is a good habit. Before you
can run it the first time, you need to mark it as runnable. That's a
one-time step:

```bash
chmod +x greet.sh
./greet.sh Ada
```

**Windows (PowerShell):** in VS Code, create `greet.ps1` in your `tasktrail`
folder:

```powershell
param([string]$Name = "friend")
Write-Host "Hello, $Name"
foreach ($n in 1..3) {
    Write-Host "Count: $n"
}
```

PowerShell blocks scripts by default, so there's one thing to do first. In a
normal (not Administrator) window, run this once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Press `Y` if it asks you to confirm. Then run the script:

```powershell
.\greet.ps1 -Name Ada
```

Either way, you should see `Hello, Ada` followed by three counting lines.
Run it again without the name, and you'll see `Hello, friend`. That's the
default value at work.

### Success and failure

Every command quietly reports whether it worked, using a number called an
**exit status**. Zero means success, and anything else means something
went wrong. Scripts use this to stop early or make decisions. You can see
it yourself. Run a command that fails:

```
uv run missing.py
```

You'll get an error, because the file doesn't exist. Now ask for the exit
status.

**macOS (Terminal):**

```bash
echo $?
```

**Windows (PowerShell):**

```powershell
$LASTEXITCODE
```

It prints a number that isn't zero. Now you can see why `set -e` is a
useful habit. It stops a script when something fails, instead of carrying
on and doing damage.

### A little safety advice

Scripts run with your permissions, so:

- Read a script before you run it, especially one you didn't write.
- Don't run scripts you don't understand.
- Never put passwords or other secrets inside a script.

### Try it: write a tool checker

Write a script, `check-tools.sh` (macOS) or `check-tools.ps1` (Windows),
that looks at three tools: Python (`python3` on a Mac, `python` on Windows),
`uv` and `code`. For each one it should print `OK` and the tool name if
the command exists, or `MISSING` and the tool name if it doesn't. At the
end, it should print how many tools were missing.

Run it. Then misspell one tool name on purpose and confirm that the script
reports it as missing. Try to write it yourself before looking at the
answer below. You'll learn a lot more that way.

**Compare with this solution (only after you've tried).**

**macOS (Terminal):**

```bash
#!/usr/bin/env bash
missing=0
for tool in python3 uv code; do
  if command -v "$tool" > /dev/null; then
    echo "OK       $tool"
  else
    echo "MISSING  $tool"
    missing=$((missing + 1))
  fi
done
echo "Missing tools: $missing"
```

**Windows (PowerShell):**

```powershell
$missing = 0
foreach ($tool in "python", "uv", "code") {
    if (Get-Command $tool -ErrorAction SilentlyContinue) {
        Write-Host "OK       $tool"
    } else {
        Write-Host "MISSING  $tool"
        $missing++
    }
}
Write-Host "Missing tools: $missing"
```

A working run prints three `OK` lines and `Missing tools: 0`. Your script
is a small ancestor of the verification script you'll use in lesson 0.10.

### If something goes wrong

| What you see                                                     | What it probably means                                 | What to do                                                                   |
|------------------------------------------------------------------|--------------------------------------------------------|------------------------------------------------------------------------------|
| `Permission denied` when running a `.sh` file                    | The file isn't marked as runnable                      | Run `chmod +x <file>`                                                        |
| `command not found` for `./greet.sh`                             | You're in the wrong folder, or forgot the `./`         | Run `pwd` and `ls`, and include `./`                                         |
| `cannot be loaded because running scripts is disabled` (Windows) | PowerShell's script policy                             | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` in a normal window |
| `is not recognized as the name of a cmdlet` for `greet.ps1`      | You're missing the `.\` in front                       | Run `.\greet.ps1`                                                            |
| `unexpected token` or `syntax error`                             | A typo, or a missing closing bracket or `done` or `fi` | Look at the line number in the message, and check brackets and endings       |
| The script runs but reports every tool as missing                | The terminal hasn't picked up your installs            | Close it, open a new terminal, and run it again                              |

### Check yourself

- Can you name something you've typed more than once that a script could
  save?
- Does your greeting script run, with and without a name?
- Can you point to the variable, the loop and the condition in your
  tool-checking script, and say how each would look in Python?
- Can you explain what stopping on the first failure protects you from?

| [← Previous: Lesson 07](07-your-first-python-file.md) | [Module Overview](00-setup.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 09 →](09-automating-with-make.md) |
|:------------------------------------------------------|:------------------------------:|:------------------------------------------------:|------------------------------------------------:|
