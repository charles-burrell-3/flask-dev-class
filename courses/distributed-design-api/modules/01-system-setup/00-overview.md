# Module 01: System Setup

## Purpose

Prepare the workstation and development environment that students will
use throughout the Go distributed-application course. This module
introduces package managers and the role of an integrated development
environment (IDE), then guides students through installing and
configuring an appropriate IDE.

This module intentionally does **not** install Git or Go. Those tools,
their installation, and their use will be covered in later modules.

## Objectives

By the end of this module, students should be able to:

-   Identify the operating system and select the appropriate
    package-manager path.
-   Explain what a package manager does and how it supports repeatable
    workstation setup.
-   Install and use Homebrew on macOS or Chocolatey on Windows.
-   Explain the purpose and major capabilities of an IDE.
-   Distinguish an IDE from a text editor, compiler, runtime, and
    command-line tool.
-   Install Visual Studio Code and configure its general-purpose editor
    features.
-   Explain how language extensions add language-specific capabilities
    to an editor.
-   Identify the Go extension for Visual Studio Code and understand when
    it will be configured in the course.
-   Record workstation and IDE details so the environment can be
    reproduced.

## Branch

Start this module on a dedicated development branch created from an
up-to-date `main` branch:

``` bash
git switch main
git pull origin main
git switch -c module/01-system-setup
```

Git installation and command-line use are covered in a later module. If
Git is not yet available on your workstation, use the course-provided
repository workflow or wait until the Git module has been completed
before carrying out the branch operations.

If your instructor has provided a different branch name or repository
workflow, follow that instruction.

## Lessons

1.  [Package Managers: Homebrew and Chocolatey](01-package-managers-homebrew-and-chocolatey.md)
2.  [Understanding and Installing an IDE](02-understanding-and-installing-an-ide.md)

## Deliverables

-   Homebrew installed and verified on macOS, or Chocolatey installed
    and verified on Windows.
-   Visual Studio Code installed.
-   A short workstation record containing operating system,
    package-manager name/version, IDE name/version, and setup notes.
-   A brief explanation of the role an IDE plays in a
    software-development workflow.

## Out of scope

The following are deliberately deferred to later modules:

-   Installing or configuring Git.
-   GitHub authentication and repository operations.
-   Installing or configuring the Go toolchain.
-   Creating, building, or running a Go application.
-   Configuring Go-specific debugging, testing, or language tooling.

## Acceptance criteria

The module is complete when:

-   The package manager appropriate to the student's operating system is
    installed and its version command succeeds.
-   Visual Studio Code is installed and launches successfully.
-   The student can create, open, edit, and save a text file in Visual
    Studio Code.
-   The student can identify the editor's activity bar, primary editor,
    explorer, integrated terminal, and extensions view.
-   The student has recorded the requested environment details.
-   The student can describe how an IDE supports the
    software-development lifecycle.

## Module files

-   `00-overview.md` --- objectives, lessons, branch guidance, and
    acceptance criteria.
-   `01-package-managers.md` --- Homebrew and Chocolatey.
-   `02-ide-setup.md` --- IDE concepts and Visual Studio Code
    installation and orientation.
-   `03-review.md` --- review checklist and Git workflow.

## The lessons

| Lesson | Topic                                                                                          | You'll install                           |
|--------|------------------------------------------------------------------------------------------------|------------------------------------------|
| 01     | [Package Managers --- Homebrew and Chocolatey](01-package-managers-homebrew-and-chocolatey.md) | Homebrew (macOS) or Chocolatey (Windows) |
| 02     | [Understanding and Installing an IDE](02-understanding-and-installing-an-ide.md)               | Visual Studio Code                       |
| 03     | [System Setup --- Review](03-review.md)                                                        | Nothing                                  |
