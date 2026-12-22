| [← Previous: Lesson 01](01-package-managers-homebrew-and-chocolatey.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 01: System Setup
## Lesson 02: Understanding and Installing an IDE

## Purpose

Understand the role of an integrated development environment (IDE) in
professional software development, then install and become familiar with
Visual Studio Code.

Visual Studio Code is the recommended editor for this course. It is
technically a code editor rather than a traditional all-in-one IDE, but
its extension system provides many IDE-like capabilities. It is
lightweight, cross-platform, and has well-supported Go language tooling.

> **Naming note:** This course recommends **Visual Studio Code** (often
> shortened to VS Code), not the separate, full **Microsoft Visual
> Studio** product. They are different applications. Visual Studio Code
> is the recommended choice for the Go work in this course.

## Learning objectives

-   Define an integrated development environment.
-   Describe the common components and capabilities found in an IDE.
-   Explain how an IDE fits into the software-development lifecycle.
-   Distinguish an IDE from a text editor, compiler, runtime, debugger,
    and build tool.
-   Install Visual Studio Code.
-   Navigate its primary interface and understand its extension model.
-   Identify the official Go extension without configuring the Go
    toolchain in this module.

## 1. What is an IDE?

An **integrated development environment**, or **IDE**, is a software
application that brings together tools developers commonly use to
create, understand, test, and debug software.

Without an IDE, a developer may need to switch between a text editor,
terminal, compiler, debugger, documentation, and file-management tools.
An IDE combines many of these capabilities in one application and
coordinates them around a project or workspace.

The word *integrated* is important: the tools are designed to work
together. For example, an editor may identify a compile error in a
source file, display the location of the problem, and provide a way to
navigate to the relevant code.

### Common IDE capabilities

Not every IDE includes every capability, and some capabilities are
supplied through extensions or external tools. Common features include:

| Capability                  | What it does                                                                                                                       |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| Source-code editor          | Provides a workspace for writing and modifying source files, with features such as syntax highlighting and automatic indentation.  |
| Syntax highlighting         | Uses visual distinctions to make language keywords, strings, comments, and other code elements easier to recognize.                |
| Code completion             | Suggests identifiers, functions, methods, and other relevant code as the developer types.                                          |
| Language awareness          | Understands the structure and rules of a programming language, enabling navigation, diagnostics, and context-sensitive assistance. |
| Project and file navigation | Organizes files and folders and makes it easier to move around a codebase.                                                         |
| Search and replace          | Finds text or symbols across one file or an entire project.                                                                        |
| Build and task integration  | Provides ways to invoke compilers, build tools, scripts, and other project tasks.                                                  |
| Debugging                   | Allows a developer to run a program under a debugger, pause execution, inspect variables, and step through code.                   |
| Testing integration         | Helps discover, run, and inspect automated tests and their results.                                                                |
| Version-control integration | Can display changed files, diffs, branches, and commit-related information when connected to a version-control tool.               |
| Extensions and plugins      | Adds support for languages, frameworks, cloud services, containers, linters, and other development tools.                          |
| Integrated terminal         | Provides command-line access without requiring the developer to leave the editor.                                                  |

### IDE versus text editor

A basic text editor is primarily intended to create and modify text. It
may have little or no understanding of the programming language in the
file.

An IDE adds development-oriented capabilities around the editing
experience. It may understand project structure, identify errors,
provide code completion, run tests, and support debugging.

The distinction is not absolute. Modern editors such as Visual Studio
Code can gain many IDE capabilities through extensions. For that reason,
developers sometimes use the terms *editor* and *IDE* loosely.

### IDE versus compiler and runtime

An IDE is not, by itself, the programming language or the program
execution environment.

-   A **compiler** translates source code into another form, often
    machine code or an intermediate representation.
-   A **runtime** provides the environment and services needed while a
    program executes.
-   A **debugger** helps inspect a program while it runs and investigate
    incorrect behavior.
-   A **build tool** coordinates the steps needed to produce a software
    artifact.
-   An **IDE** provides an integrated workspace for using these and
    other development tools.

An IDE may invoke external compilers, runtimes, debuggers, and build
tools. Installing an IDE does not necessarily install those tools.

This distinction is important in this course: installing Visual Studio
Code does not install the Go toolchain. Go installation and
configuration will be addressed in a later module.

## 2. Why use Visual Studio Code?

Visual Studio Code is the recommended development environment for this
course because it:

-   Runs on Windows, macOS, and Linux.
-   Provides a capable source-code editor and integrated terminal.
-   Supports extensions for language-specific functionality.
-   Has an established Go extension and Go development workflow.
-   Integrates with common development tools.
-   Is suitable for working with local projects and cloud-oriented
    development workflows.

The editor is only one part of the toolchain. Later modules will install
and configure Go, Git, and other tools, then connect them to the editor.

Official website: <https://code.visualstudio.com/>

## 3. Install Visual Studio Code

### A. Download and install

Visit <https://code.visualstudio.com/> and download the installer for
your operating system.

Follow the installation instructions for Windows or macOS. Use the
standard installation options unless your instructor or organization
specifies otherwise.

### B. Launch the application

Start Visual Studio Code and become familiar with its main interface.

Important areas include:

-   **Activity Bar:** The vertical bar used to switch between major
    views, such as Explorer, Search, Source Control, Run and Debug, and
    Extensions.
-   **Side Bar:** Displays the selected view, such as the files and
    folders in the current workspace.
-   **Editor:** The main area where files are opened and edited.
-   **Panel:** A lower area that can display the integrated terminal,
    problems, output, and debugging information.
-   **Status Bar:** Displays contextual information about the current
    file and workspace.
-   **Command Palette:** A searchable command interface that helps
    locate and execute editor commands.
-   **Extensions view:** The place to find, install, configure, disable,
    and update extensions.

### C. Open a workspace

A workspace is the folder, or collection of folders, that Visual Studio
Code treats as the current working area.

Use **File → Open Folder** to open a folder provided by your instructor
or create a dedicated folder for course work. Explore the Explorer view
and note how files and subfolders are displayed.

Create a simple text file, enter a few lines, save it, close it, and
reopen it. This confirms that you can perform basic file operations in
the editor.

### D. Explore the integrated terminal

Open the integrated terminal using **Terminal → New Terminal**.

The integrated terminal is a command-line shell hosted inside the
editor. It allows developers to run commands while keeping the project
and terminal visible in the same application.

Do not use this lesson to install or configure Git or Go. Those tools
are covered in later modules.

### E. Explore extensions

Extensions add capabilities to Visual Studio Code. They can provide
language support, formatting, debugging integration, themes, and
connections to other tools.

Open the Extensions view and search for the official **Go** extension
published by the Go team. Review its description and capabilities, but
do not attempt to configure the Go toolchain yet. Go installation and
extension configuration will be covered in the appropriate later module.

When installing extensions, verify the publisher and use extensions
approved by your instructor or organization.

## 4. IDE use throughout the course

As the course progresses, Visual Studio Code will become the central
workspace for several activities:

-   Editing Go source code.
-   Navigating packages and project files.
-   Reviewing diagnostics and formatting.
-   Running commands and automated tests.
-   Debugging application behavior.
-   Reviewing source-control changes.
-   Working with configuration and deployment files.

Some of these capabilities depend on tools that have not yet been
installed. The relevant modules will introduce each tool and explain how
to integrate it with the editor.

## Deliverable

Add to your environment notes:

-   Visual Studio Code version.
-   Operating system and version.
-   Confirmation that you can open a workspace, create and save a file,
    and use the integrated terminal.
-   A short explanation, in your own words, of what makes an IDE
    different from a basic text editor.
-   The name of the Go extension you located and its publisher.

## Completion checks

-   [ ] Visual Studio Code is installed and launches successfully.
-   [ ] You can open a folder as a workspace.
-   [ ] You can create, edit, save, close, and reopen a file.
-   [ ] You can locate the Activity Bar, Side Bar, Editor, Panel, Status
    Bar, Command Palette, and Extensions view.
-   [ ] You can open the integrated terminal.
-   [ ] You have located the official Go extension and identified its
    publisher.
-   [ ] You understand that Go and Git installation are deferred to
    later modules.
-   [ ] Your environment notes include the requested details.

| [← Previous: Lesson 01](01-package-managers-homebrew-and-chocolatey.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
