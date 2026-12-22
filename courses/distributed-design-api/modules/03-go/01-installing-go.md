| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-creating-and-executing-go-programs.md) |
|:----------------------------------|:------------------------------------------------:|--------------------------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 01: Installing Go

**Module:** 03 — An Introduction to Go  
**Filename:** `01-installing-go.md`

## 1. Introduction

Go is a compiled programming language designed for building reliable, efficient, and maintainable software. Before writing Go applications, you need to install the Go toolchain and configure your development environment.

The Go toolchain includes the compiler, standard library, and command-line utilities used to build, run, format, and test Go applications.

In this lesson, you will install Go, verify that the installation is working, and configure Visual Studio Code to support Go development.

You will also become familiar with several commands and environment variables that will be used throughout the course.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of the Go toolchain.
- Install Go on macOS or Windows.
- Verify that Go is installed and accessible from the command line.
- Identify the purpose of `GOROOT` and `GOPATH`.
- Use basic Go command-line utilities.
- Install and configure the Go extension for Visual Studio Code.
- Diagnose common installation and configuration problems.

## 3. Prerequisites

Before beginning this lesson, you should have:

- Completed Module 01: System Setup.
- Completed Module 02: Git and GitHub.
- A working installation of Visual Studio Code.
- A GitHub account with access to the course repository.
- Git installed and configured.
- Access to a terminal or command prompt.

You should also have completed the Module 02 review and created the corresponding completion tag.

## 4. Understanding the Go Toolchain

The Go toolchain is the collection of software required to develop Go applications.

It includes several important components:

| Component              | Purpose                                                                     |
|------------------------|-----------------------------------------------------------------------------|
| Go Compiler            | Converts Go source code into executable programs.                           |
| Standard Library       | Provides reusable functionality for common programming tasks.               |
| `go` Command           | Provides commands for building, running, testing, and managing Go projects. |
| Go Formatter           | Formats source code according to Go conventions.                            |
| Go Documentation Tools | Provide access to documentation for Go commands and packages.               |

Unlike an interpreted scripting language, Go source code is compiled before execution.

You will use the `go` command throughout this course. It provides a consistent interface for working with Go projects and their dependencies.

## 5. Installing Go

Go provides official installation packages for macOS, Windows, and Linux.

For this course, use the package manager introduced in Module 01 where possible.

Before installing, check the official Go download and installation instructions for the current release:

- [Official Go Download Page](https://go.dev/dl/)
- [Official Go Installation Instructions](https://go.dev/doc/install)

### 5.1 Installing Go on macOS

If you are using macOS and installed Homebrew in Module 01, use it to install Go.

Open Terminal and execute:

```bash
brew install go
```

Homebrew will download and install the Go toolchain.

After the installation completes, close and reopen your terminal if necessary.

Verify that the Go executable is available:

```bash
go version
```

The command should display the installed Go version.

If the terminal reports that `go` cannot be found, check that Homebrew's executable directories are available through your shell's `PATH`.

### 5.2 Installing Go on Windows

If you are using Windows and installed Chocolatey in Module 01, use it to install Go.

Open PowerShell with administrator privileges and execute:

```powershell
choco install golang -y
```

Chocolatey will download and install the Go toolchain.

After the installation completes, close and reopen PowerShell so that updated environment variables are loaded.

Verify that Go is available:

```powershell
go version
```

The command should display the installed Go version.

If Windows cannot find the `go` command, check that the Go installation directory is included in the system `PATH`.

### 5.3 Alternative Installation Method

If you cannot use Homebrew or Chocolatey, download the appropriate installer from the official Go website.

Select the installer for your operating system and follow the installation instructions.

Avoid downloading Go installers from unofficial websites.

## 6. Verifying the Installation

After installing Go, verify that the toolchain is available and working.

Open a new terminal session and execute:

```bash
go version
```

This command displays the installed Go version.

Next, execute:

```bash
go env
```

This displays the environment configuration used by the Go toolchain.

You can also inspect individual environment variables:

```bash
go env GOROOT
go env GOPATH
go env GOOS
go env GOARCH
```

These commands provide information about the Go installation and the environment in which Go programs will be built.

### 6.1 Understanding GOROOT

`GOROOT` identifies the location of the Go installation.

It contains the Go compiler, standard library, and other components included with the Go distribution.

Most developers do not need to modify `GOROOT` manually. The Go installer or package manager normally configures it correctly.

### 6.2 Understanding GOPATH

`GOPATH` identifies the workspace location used by Go for certain development tools and cached or installed resources.

On most systems, its default location is a directory named `go` inside the user's home directory.

You can inspect its value using:

```bash
go env GOPATH
```

Go modules are the standard approach for managing application dependencies. You will learn more about modules as you begin creating Go projects.

Do not change `GOPATH` simply because it differs from the location of your course repository.

### 6.3 Understanding GOOS and GOARCH

Go supports compiling applications for different operating systems and processor architectures.

The environment variables `GOOS` and `GOARCH` identify the target operating system and architecture.

For example:

```bash
go env GOOS
go env GOARCH
```

These values are useful when developing software that must run on multiple platforms.

Cross-compilation will be discussed in more detail when the course reaches application development and deployment.

## 7. Introduction to Go Commands

The `go` command provides access to the tools used throughout the course.

The following table introduces commands you will use frequently.

| Command         | Purpose                                       |
|-----------------|-----------------------------------------------|
| `go version`    | Displays the installed Go version.            |
| `go env`        | Displays Go environment configuration.        |
| `go help`       | Displays general help for the Go command.     |
| `go help build` | Displays documentation for the build command. |
| `go help run`   | Displays documentation for the run command.   |
| `go help test`  | Displays documentation for the test command.  |
| `go fmt`        | Formats Go source files.                      |
| `go vet`        | Examines code for suspicious constructs.      |

You do not need to memorize every command at this stage.

You should, however, become comfortable using the command line to inspect your Go environment and access documentation.

## 8. Configuring Visual Studio Code for Go

Visual Studio Code provides an extension for Go development.

The extension is maintained by the Go team and provides language-specific functionality that is not included in the standard editor installation.

### 8.1 Installing the Go Extension

Open Visual Studio Code.

1. Open the Extensions view.
2. Search for `Go`.
3. Locate the extension published by the Go team.
4. Confirm that its extension identifier is `golang.go`.
5. Install the extension.

You can also find it in the Visual Studio Code Marketplace:

[Go Extension for Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=golang.Go)

### 8.2 Installing Supporting Tools

The Go extension uses additional tools to provide its development features.

One important component is `gopls`, the Go language server.

The language server provides functionality such as:

- Code completion.
- Navigation to declarations.
- Identification of errors.
- Documentation and information about symbols.
- Assistance with imports and formatting.

When the Go extension detects missing supporting tools, it may prompt you to install them.

Accept the installation prompt.

You can also open the Visual Studio Code Command Palette and execute:

```text
Go: Install/Update Tools
```

Select the recommended tools and allow the extension to install them.

Some tools may require Git to be available on your system.

### 8.3 Confirming the Extension Is Active

The Go extension activates when you open a Go source file or a Go module.

Once activated, Visual Studio Code should display Go-related information in its status bar.

The extension should also provide language assistance when working with Go source files.

If the extension does not activate:

- Confirm that Go is installed.
- Confirm that the `go` command works in a terminal.
- Restart Visual Studio Code.
- Check the extension's output and error messages.
- Use the `Go: Install/Update Tools` command to install missing components.

Refer to the official documentation if you encounter problems:

[Go in Visual Studio Code](https://code.visualstudio.com/docs/languages/go)

## 9. Course Development Environment

The course repository will contain the Go applications and exercises developed throughout the remaining modules.

You should keep the repository in the projects directory established in Module 01 and Module 02.

Your repository should continue to follow the established course structure:

```text
distributed-design-go-course/
├── README.md
└── modules/
    ├── 01-system-setup/
    ├── 02-git-and-github/
    └── 03-introduction-to-go/
```

For this module, use the development branch:

```text
module-03-introduction-to-go
```

Before proceeding, confirm that you are working on the correct branch:

```bash
git branch
```

The current branch should be marked with an asterisk.

Do not commit development changes directly to `main`.

## 10. Lesson Exercise: Verify the Go Environment

### Objective

Demonstrate that the Go toolchain is installed and accessible from both the terminal and Visual Studio Code.

This exercise is primarily an environment configuration task. You will use the supplied verification harnesses to confirm that your installation meets the course requirements.

### Exercise A: Verify the Go Installation

Run the following commands and record their output:

```bash
go version
go env GOROOT
go env GOPATH
go env GOOS
go env GOARCH
```

You should be able to identify:

- The installed Go version.
- The location of the Go installation.
- The configured Go workspace location.
- The operating system and architecture reported by Go.

### Exercise B: Verify the Visual Studio Code Extension

Open Visual Studio Code and confirm that:

- The Go extension is installed.
- The extension activates when a Go source file or Go module is opened.
- The Go language server is available.
- No unresolved installation errors are displayed.

### Exercise C: Run the Installation Verification Harness

Create a file named `verify-go-install.sh` on macOS or Linux with the following supplied verification harness:

```bash
#!/bin/sh

set -eu

echo "Checking Go installation..."

if ! command -v go >/dev/null 2>&1; then
    echo "FAIL: Go executable was not found."
    exit 1
fi

if ! go version >/dev/null 2>&1; then
    echo "FAIL: Go version command failed."
    exit 1
fi

if [ -z "$(go env GOROOT)" ]; then
    echo "FAIL: GOROOT is not configured."
    exit 1
fi

if [ -z "$(go env GOPATH)" ]; then
    echo "FAIL: GOPATH is not configured."
    exit 1
fi

echo "PASS: Go executable is available."
echo "PASS: Go version command works."
echo "PASS: GOROOT is configured."
echo "PASS: GOPATH is configured."
echo "Go environment verification completed."
```

Run the harness:

```bash
chmod +x verify-go-install.sh
./verify-go-install.sh
```

Windows users should create `verify-go-install.ps1` with the following supplied verification harness:

```powershell
Write-Host "Checking Go installation..."

$goCommand = Get-Command go -ErrorAction SilentlyContinue

if ($null -eq $goCommand) {
    Write-Host "FAIL: Go executable was not found."
    exit 1
}

go version

if ($LASTEXITCODE -ne 0) {
    Write-Host "FAIL: Go version command failed."
    exit 1
}

$goroot = go env GOROOT
$gopath = go env GOPATH

if ([string]::IsNullOrWhiteSpace($goroot)) {
    Write-Host "FAIL: GOROOT is not configured."
    exit 1
}

if ([string]::IsNullOrWhiteSpace($gopath)) {
    Write-Host "FAIL: GOPATH is not configured."
    exit 1
}

Write-Host "PASS: Go executable is available."
Write-Host "PASS: GOROOT is configured."
Write-Host "PASS: GOPATH is configured."
Write-Host "Go environment verification completed."
```

Run the harness from PowerShell:

```powershell
.\verify-go-install.ps1
```

If the script execution policy prevents the harness from running, consult your instructor before changing system-wide security settings.

### Exercise D: Record Your Environment

Create a Markdown file named:

```text
go-environment.md
```

Record the following information:

| Item                 | Required Information                          |
|----------------------|-----------------------------------------------|
| Go Version           | Installed Go version.                         |
| Operating System     | Value reported by `go env GOOS`.              |
| Architecture         | Value reported by `go env GOARCH`.            |
| GOROOT               | Configured Go installation directory.         |
| GOPATH               | Configured Go workspace directory.            |
| VS Code Go Extension | Confirmation that the extension is installed. |
| Go Language Server   | Confirmation that `gopls` is available.       |
| Verification Harness | Whether the supplied harness passed.          |

Do not include passwords, access tokens, private keys, or other sensitive information in this file.

### Expected Deliverables

Commit the following files to your development branch:

```text
modules/
└── 03-introduction-to-go/
    └── environment/
        ├── go-environment.md
        └── verify-go-install.sh
```

Windows users should submit `verify-go-install.ps1` instead of the shell script.

The verification harness must be included in the repository. Do not modify the supplied harness simply to make it pass.

## 11. Lesson Completion Criteria

This lesson is complete when you can demonstrate that:

- Go is installed on your computer.
- The `go` command is available from your terminal.
- `go version` displays the installed version.
- `GOROOT` and `GOPATH` return valid values.
- You understand the basic purpose of the Go environment variables.
- The Visual Studio Code Go extension is installed.
- The Go language server is available.
- Your supplied installation verification harness passes.
- Your environment information has been documented.
- Your changes have been committed to the module development branch.

## 12. Next Lesson

The next lesson introduces Go syntax.

You will learn how Go source files are organized, how Go programs are structured, and how to work with the basic syntax used to create Go applications.

**Next lesson:** `02-introduction-to-go-syntax.md`

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-creating-and-executing-go-programs.md) |
|:----------------------------------|:------------------------------------------------:|--------------------------------------------------------------:|
