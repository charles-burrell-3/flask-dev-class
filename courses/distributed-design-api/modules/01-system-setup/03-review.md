| [← Previous: Lesson 02](02-understanding-and-installing-an-ide.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 01: System Setup
## Lesson 03: Review

## Review

This module established the workstation foundation for the course. You
explored package managers and installed Visual Studio Code, the
recommended editor for the Go development work that follows.

Git and Go were intentionally excluded from this module. They will be
installed, configured, and used in later modules.

## Completion checklist

-   [ ] Homebrew is installed and verified on macOS, or Chocolatey is
    installed and verified on Windows.
-   [ ] You can locate the official documentation for common
    package-manager operations.
-   [ ] Visual Studio Code is installed and launches successfully.
-   [ ] You can open a workspace and create, edit, save, and reopen a
    file.
-   [ ] You can identify the major areas of the Visual Studio Code
    interface.
-   [ ] You can open the integrated terminal and Extensions view.
-   [ ] You have located the official Go extension and identified its
    publisher.
-   [ ] You can explain the role of an IDE and how it differs from a
    basic text editor.
-   [ ] Your environment notes are complete.
-   [ ] All module acceptance criteria have been met.

## Git completion workflow

Complete this workflow once Git and the course repository are available
to you. If Git has not yet been installed, defer these steps until the
relevant later module or follow your instructor's repository
instructions.

1.  Update `CHANGELOG.md` with a `## [module-01-system-setup]` summary of the
    workstation and IDE setup completed in this module, then review the working
    tree and commit any remaining changes (including `CHANGELOG.md`) using a
    descriptive commit message.

2.  Push the development branch to GitHub:

    ``` bash
    git push -u origin module/01-system-setup
    ```

3.  Open a pull request from `module/01-system-setup` into `main`.

4.  Review the changes and ensure the pull request is approved or
    otherwise accepted according to the course repository rules.

5.  Merge the pull request.

6.  Switch to `main` and pull the merged changes:

    ``` bash
    git switch main
    git pull origin main
    ```

7.  Create an annotated tag for the completed module and push it:

    ``` bash
    git tag -a module-01-system-setup -m "Complete Module 01: System Setup"
    git push origin module-01-system-setup
    ```

8.  Delete the local and remote development branches:

    ``` bash
    git branch -d module/01-system-setup
    git push origin --delete module/01-system-setup
    ```

If Git reports that the local branch is not fully merged, stop and
investigate rather than forcing deletion. Confirm that the pull request
is merged and that the tag points to the intended commit on `main`
before deleting the branch.

## Reflection

Write a brief response to each question in your course notes:

1.  What does a package manager provide that manual installation may
    not?
2.  What capabilities make an IDE useful for software development?
3.  Why is Visual Studio Code a suitable choice for this course?
4.  What is the difference between an IDE and the Go toolchain?
5.  Which part of your workstation setup required the most
    investigation?

## Looking ahead

The next modules will introduce the Go and Git toolchains. You will
build on this workstation setup as you begin developing, testing,
version-controlling, and eventually deploying Go-based APIs.

| [← Previous: Lesson 02](02-understanding-and-installing-an-ide.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
