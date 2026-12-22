| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-understanding-and-installing-an-ide.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------------------:|

# Module 01: System Setup
## Lesson 01: Package Managers — Homebrew and Chocolatey

## Purpose

Learn how package managers simplify the installation, updating, and
removal of software. Use the package manager that matches your operating
system.

## Learning objectives

-   Explain what a package manager is.
-   Install or verify Homebrew on macOS, or Chocolatey on Windows.
-   Understand how package managers help keep development workstations
    consistent.
-   Locate official package documentation and identify common
    package-management operations.

## Background

A package manager is a tool that automates the process of obtaining and
maintaining software. Rather than manually locating installers,
downloading files, and following a separate installation process for
every application, a package manager provides a consistent interface for
finding, installing, updating, and removing supported packages.

Depending on the package manager and package, it may also:

-   Resolve and install software dependencies.
-   Keep track of which packages have been installed.
-   Make it easier to update software.
-   Support repeatable setup instructions across multiple workstations.
-   Provide command-line access to software installation and
    maintenance.

A package manager does not guarantee that every application is safe,
compatible, or correctly configured. Students should use official
sources, understand commands before executing them, and follow
organizational security policies.

For this course, use:

-   **Homebrew** on macOS.
-   **Chocolatey** on Windows.

## Tasks

### A. Identify your environment

Record:

-   Operating system and version.
-   CPU architecture, if relevant.
-   Terminal or shell you plan to use.

### B. Install or verify the package manager

**macOS:** Follow the official Homebrew installation instructions at
<https://brew.sh/>. Then open a new terminal and verify:

``` bash
brew --version
```

**Windows:** Follow the official Chocolatey installation instructions at
<https://chocolatey.org/install>. Use the installation method
appropriate to your Windows configuration, then open a new terminal and
verify:

``` powershell
choco --version
```

Do not run both installation paths unless you have a specific reason to
do so.

### C. Explore package-manager operations

Consult the current official documentation for your package manager.
Find the commands or documented procedures for:

-   Searching for a package.
-   Viewing package information.
-   Installing a package.
-   Listing installed packages.
-   Upgrading a package.
-   Uninstalling a package.

You do not need to install Git or Go in this module. Those installations
are intentionally reserved for later course modules.

### D. Consider repeatability

Imagine that you need to prepare five new workstations for a development
team. Write a short paragraph describing how using a package manager
could make the process more consistent and easier to maintain than
installing every application manually.

## Deliverable

Add an environment-notes file to your course workspace. Include your
operating system, package manager and version, the documentation you
consulted, and any issues or fixes.

## Completion checks

-   [ ] The correct package manager is installed.
-   [ ] Its version command succeeds.
-   [ ] You can locate the official documentation for common
    package-management operations.
-   [ ] You have not installed Git or Go as part of this module.
-   [ ] Environment notes are saved in the repository.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-understanding-and-installing-an-ide.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------------------:|
