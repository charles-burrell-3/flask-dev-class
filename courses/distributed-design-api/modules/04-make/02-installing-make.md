| [← Previous: Lesson 01](01-introduction-to-makefiles.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 04: Make Is Your Friend
## Lesson 02: Installing Make

## Introduction

Before creating the course Makefile, you need to install Make on your development machine.

Make is available on macOS and Windows through the package managers introduced in Module 01:

- **Homebrew** for macOS.
- **Chocolatey** for Windows.

This course uses **GNU Make**. Although macOS includes a version of Make, installing GNU Make ensures that students use a consistent implementation across development environments.

## Learning Objectives

By the end of this lesson, you will be able to:

- Install GNU Make using your operating system's package manager.
- Verify that Make is installed and accessible from the terminal.
- Identify the Make executable used by your system.
- Configure your terminal environment to run Make.
- Execute a Makefile from the command line.

## 1. Check Your Existing Installation

Open a terminal and check whether Make is already installed.

On macOS or Windows, try:

```bash
make --version
```

On macOS, you may also try:

```bash
gmake --version
```

If the command displays version information identifying GNU Make, you may already have a suitable installation.

If neither command works, follow the installation instructions for your operating system.

## 2. Installing Make on macOS

macOS includes a system-provided version of Make. However, Homebrew installs GNU Make separately to avoid replacing the system-provided executable.

### Install GNU Make

Open a terminal and run:

```bash
brew update
brew install make
```

Homebrew installs GNU Make with the executable name `gmake`.

Verify the installation:

```bash
gmake --version
```

You should see output identifying GNU Make and its installed version.

### Using `gmake`

For this course, you can invoke GNU Make using:

```bash
gmake
```

For example, to execute a Makefile in the current directory:

```bash
gmake
```

To execute a specific target:

```bash
gmake build
```

### Optional: Use `make` Instead of `gmake`

If you prefer to use the command `make`, you can add Homebrew's GNU Make executable directory to your shell's PATH.

First, identify the appropriate directory:

```bash
brew --prefix make
```

For the default Homebrew installation, add the following line to your shell configuration file.

For Zsh:

```bash
echo 'export PATH="$(brew --prefix make)/libexec/gnubin:$PATH"' >> ~/.zshrc
```

Reload your shell configuration:

```bash
source ~/.zshrc
```

Verify that the GNU Make executable is now available as `make`:

```bash
make --version
```

This configuration is optional. You can continue using `gmake` throughout the course.

## 3. Installing Make on Windows

This course uses Chocolatey to install GNU Make on Windows.

Open PowerShell with the permissions required to install software and run:

```powershell
choco install make -y
```

If the installation completes successfully, close and reopen your terminal so that updated PATH settings are available.

Verify the installation:

```powershell
make --version
```

The output should identify GNU Make and its installed version.

### Windows Terminal Environment

Make executes commands through a shell. The course Makefile will use common Unix-style shell commands to locate and process Go modules.

For this reason, Windows students should use **Git Bash** or **Windows Subsystem for Linux (WSL)** when running the course Makefile.

Git Bash is installed with Git for Windows, which was introduced in Module 02.

Open Git Bash and verify that Make is available:

```bash
make --version
```

If Make is not recognized, check that the Chocolatey installation directory is included in your PATH.

## 4. Verify the Installation

Regardless of your operating system, confirm the following:

| Requirement               | Verification                                                  |
|---------------------------|---------------------------------------------------------------|
| Make is installed         | A Make version command displays version information.          |
| GNU Make is available     | The output identifies GNU Make.                               |
| Make is accessible        | The command works from a newly opened terminal.               |
| Course shell is available | You can open Git Bash, WSL, or a compatible Unix-style shell. |

On macOS, use `gmake` unless you have configured GNU Make to be available as `make`.

On Windows, use `make` from Git Bash or WSL.

## 5. Practice: Execute a Makefile

In Lesson 01, you created a simple Makefile with `hello` and `goodbye` targets.

If you still have that exercise directory, navigate to it and execute the targets using your newly installed Make executable.

For example:

```bash
make hello
make goodbye
```

On macOS, if you have not configured the GNU Make PATH, use:

```bash
gmake hello
gmake goodbye
```

Confirm that each target executes successfully.

If you no longer have the Lesson 01 exercise directory, recreate the simple Makefile from that lesson and repeat the commands.

## 6. Exercise: Installation Verification

Complete the following tasks:

1. Install GNU Make using the instructions for your operating system.
2. Open a new terminal session.
3. Execute the appropriate version command.
4. Confirm that the output identifies GNU Make.
5. Navigate to your Lesson 01 Makefile exercise.
6. Execute the `hello` and `goodbye` targets.
7. Record which command you use to invoke GNU Make: `make` or `gmake`.

### Exercise Submission Requirements

This is an installation and verification exercise.

You do not need to add files to the course repository, create a commit, or open a pull request for this exercise.

You should be able to demonstrate that GNU Make is installed and execute the targets from your Lesson 01 exercise. Your instructor may ask you to demonstrate the installation or explain which Make command your operating system uses.

The formal Module 04 deliverable will be created in Lesson 03.

## Lesson Completion Criteria

You have completed this lesson when:

- [ ] GNU Make is installed.
- [ ] The version command successfully identifies GNU Make.
- [ ] Make is accessible from a newly opened terminal.
- [ ] You can execute a Makefile target.
- [ ] You know whether to use `make` or `gmake` in your environment.

## Next Lesson

In the next lesson, you will create a Makefile at the root of your course repository.

That Makefile will provide targets to:

- Build the application located in the `main` directory.
- Format Go source code across the course's Go modules.
- Run `go vet` across those modules.
- Run Go tests across those modules.

The resulting Makefile will become a permanent part of your course repository and will be submitted through the normal GitHub branch and pull request workflow.

| [← Previous: Lesson 01](01-introduction-to-makefiles.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
