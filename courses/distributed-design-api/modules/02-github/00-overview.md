# Module 02: Git and GitHub

## Module Overview

### Purpose

This module introduces Git and GitHub as the source-control and collaboration tools used throughout the course.

Students will learn how to manage source code using Git, host repositories on GitHub, and collaborate through a branch-based development workflow.

The course project will be maintained in a GitHub repository. Development work will take place on separate branches, and changes will be integrated into the primary branch through pull requests.

A central requirement of this course is that development work must not be committed directly to the `main` branch. All changes must be developed on separate branches and submitted through pull requests.

### Learning Objectives

By the end of this module, students should be able to:

- Explain the purpose of version control and distributed version-control systems.
- Describe the relationship between Git and GitHub.
- Create and configure a GitHub account.
- Install and configure the Git command-line client.
- Create a remote GitHub repository.
- Create a local Git repository and connect it to a remote repository.
- Create and manage development branches.
- Record changes using Git commits.
- Synchronize local and remote repositories.
- Create, review, and merge pull requests.
- Configure branch protection rules to prevent direct changes to `main`.
- Create annotated Git tags to identify important project versions.

### Prerequisites

Before beginning this module, students should have:

- Completed Module 01: System Setup.
- Installed Visual Studio Code or another approved IDE.
- Access to a computer with an internet connection.
- Basic familiarity with navigating directories and using a command-line environment.
- Access to a GitHub account.

Git will be installed and configured during this module.

## Module Workflow

The course uses a consistent Git workflow to manage development.

All development work must take place on a separate branch. The `main` branch represents the accepted state of the project and must not receive direct development commits.

The expected workflow is:

1. Create or switch to a development branch.
2. Make the required project changes.
3. Stage and commit the changes locally.
4. Push the development branch to GitHub.
5. Create a pull request targeting `main`.
6. Review the proposed changes.
7. Merge the pull request.
8. Switch to the local `main` branch.
9. Pull the latest changes from `origin`.
10. Create an annotated Git tag when required.
11. Delete the completed development branch locally and remotely.

The workflow will be practiced throughout the course and used for subsequent modules.

## Lessons

The module consists of the following lessons:

| Lesson | Filename                               | Topic                          | Description                                                                                  |
|--------|----------------------------------------|--------------------------------|----------------------------------------------------------------------------------------------|
| 01     | `01-introduction-to-git-and-github.md` | Introduction to Git and GitHub | Introduces version control, Git, GitHub, repositories, commits, branches, and pull requests. |
| 02     | `02-creating-a-github-account.md`      | Creating a GitHub Account      | Covers account registration, profile configuration, security, and GitHub navigation.         |
| 03     | `03-installing-git.md`                 | Installing Git                 | Covers installing Git on macOS and Windows and configuring basic Git settings.               |
| 04     | `04-creating-a-remote-repository.md`   | Creating a GitHub Repository   | Covers creating and configuring the remote repository that will host the course project.     |
| 05     | `05-creating-a-local-repository.md`    | Creating a Local Repository    | Covers creating a local Git repository and connecting it to the remote GitHub repository.    |
| 06     | `06-branch-based-development.md`       | Branch-Based Development       | Introduces development branches, branch naming, commits, and synchronization.                |
| 07     | `07-pull-requests.md`                  | Pull Requests                  | Covers creating, reviewing, updating, and merging pull requests.                             |
| 08     | `08-branch-protection.md`              | Branch Protection              | Covers configuring GitHub branch protection rules to prevent direct changes to `main`.       |
| 09     | `09-tagging.md`                        | Git Tagging                    | Introduces annotated tags and their use in identifying important project versions.           |
| 10     | `10-review.md`                         | Module Review                  | Reviews the module's concepts and completes the required repository workflow.                |

## Development Branch

Before beginning the module's practical development activities, create a development branch for the work.

Use the following branch name:

```text
module-02-git-and-github
```

Once Git is installed, create the branch from the local repository and use it for the module's development work.

If the local repository has not yet been created, complete Lesson 05 before creating the branch.

Do not commit development changes directly to `main`.

## Expected Deliverables

At the conclusion of this module, students should have:

| Deliverable        | Description                                                                    |
|--------------------|--------------------------------------------------------------------------------|
| GitHub account     | A functioning GitHub account configured for course participation.              |
| Git installation   | A working Git command-line client.                                             |
| Remote repository  | A private GitHub repository named `distributed-design-go-course`.              |
| Local repository   | A local copy of the project repository connected to GitHub.                    |
| Development branch | A separate branch used for module development.                                 |
| Commits            | One or more commits recording the module's work.                               |
| Pull request       | A pull request demonstrating the process of proposing and integrating changes. |
| Branch protection  | Repository settings that prevent direct development changes to `main`.         |
| Annotated tag      | A tag identifying the completed module version.                                |

## Module Completion Criteria

This module is complete when students can demonstrate that they:

- Understand the fundamental concepts of Git and GitHub.
- Have a functioning GitHub account.
- Have installed and configured Git.
- Have created the course's remote GitHub repository.
- Have created a local repository and connected it to GitHub.
- Can create, switch between, and manage development branches.
- Can stage and commit changes.
- Can push and pull changes between local and remote repositories.
- Can create and merge a pull request.
- Have configured branch protection to prevent direct development changes to `main`.
- Can create an annotated Git tag.

### Final Repository Workflow

Before completing the module, perform the following steps:

1. Commit all outstanding module work to the development branch.
2. Push the development branch to GitHub.
3. Create a pull request targeting `main`.
4. Review and merge the pull request.
5. Switch to the local `main` branch.
6. Pull the latest changes from `origin`.
7. Create an annotated tag identifying the completed module.
8. Push the annotated tag to GitHub.
9. Delete the local development branch.
10. Delete the remote development branch.

The repository's `main` branch should contain the accepted work from this module.

## Looking Ahead

The next module introduces Go, the primary programming language used to implement the distributed application.

The GitHub repository established in this module will serve as the source-code repository for the application throughout the remainder of the course.

## The lessons

| Lesson | Topic                                                                                        | You'll install |
|--------|----------------------------------------------------------------------------------------------|----------------|
| 01     | [Introduction to Git and GitHub](01-introduction-to-git-and-github.md)                       | Nothing        |
| 02     | [Creating a GitHub Account](02-creating-a-github-account.md)                                 | Nothing        |
| 03     | [Installing Git](03-installing-git.md)                                                       | Git            |
| 04     | [Creating a GitHub Repository](04-creating-a-github-repository.md)                           | Nothing        |
| 05     | [Creating a Local Repository](05-creating-a-local-repository.md)                             | Nothing        |
| 06     | [Branch-Based Development](06-branch-based-development.md)                                   | Nothing        |
| 07     | [Pull Requests](07-pull-requests.md)                                                         | Nothing        |
| 08     | [Branch Protection and Repository Rulesets](08-branch-protection-and-repository-rulesets.md) | Nothing        |
| 09     | [Tagging and Releases](09-tagging-and-releases.md)                                           | Nothing        |
| 10     | [Module 02 Review: Git and GitHub](10-review.md)                                             | Nothing        |