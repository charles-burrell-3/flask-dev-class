| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-creating-a-github-account.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 01: Introduction to Git and GitHub

## Introduction

Software development involves frequent changes to source code.
Developers add features, fix defects, improve existing functionality,
and sometimes reverse changes that cause problems. Managing these
changes becomes increasingly difficult as an application grows or
multiple developers contribute to the same project.

Version control systems address this problem by recording changes to
files over time. They make it possible to review project history,
compare versions, restore earlier work, and coordinate contributions
from multiple developers.

This course uses **Git** for version control and **GitHub** for hosting
repositories and supporting collaborative development.

This lesson introduces the concepts and terminology you will use
throughout the course. You will learn how Git and GitHub work together
and why the course uses a branch-based development workflow.

## Learning Objectives

By the end of this lesson, you should be able to:

-   Explain what version control is and why software projects use it.
-   Describe the purpose of Git.
-   Describe the purpose of GitHub.
-   Explain the difference between a local and remote repository.
-   Define commits, branches, and remotes.
-   Explain how Git tracks changes to project files.
-   Describe how pull requests support collaborative development.
-   Explain why development work should not be committed directly to
    `main`.

## 1. Version Control

Version control is the practice of tracking changes to files over time.

Without version control, developers often rely on manually creating
copies of files or directories before making changes. This approach
quickly becomes difficult to manage.

For example, a developer might create files with names such as:

-   `application-final.go`
-   `application-final-updated.go`
-   `application-final-updated-2.go`
-   `application-final-really-final.go`

These filenames provide little information about what changed, why it
changed, or which version should be considered authoritative.

A version control system maintains a structured history of changes.
Instead of manually creating copies, developers record changes as part
of the project's history.

Version control provides several important capabilities:

-   **Change history:** Review what changed and when.
-   **Change attribution:** Identify who made a change.
-   **Recovery:** Restore earlier versions of files or the project.
-   **Comparison:** Examine differences between versions.
-   **Collaboration:** Allow multiple developers to work on the same
    project.
-   **Organization:** Separate independent changes so they can be
    developed and reviewed safely.

Version control is useful even when a project has only one developer. It
becomes essential when several people contribute to the same codebase.

## 2. What Is Git?

Git is a distributed version control system. It tracks changes to files
and maintains a history of those changes.

Git is distributed because each developer can maintain a complete local
copy of a repository, including its version history. Developers can make
commits and examine project history without requiring a constant
connection to a central server.

Git is primarily operated through commands entered into a terminal or
command-line interface. Many development tools, including Visual Studio
Code, also provide graphical interfaces for common Git operations.

Git is responsible for:

-   Tracking changes to project files.
-   Recording commits.
-   Maintaining branches.
-   Comparing versions.
-   Merging changes.
-   Synchronizing repository history with other repositories.

Git does not require GitHub. It can be used independently, with
repositories stored locally or hosted on other services.

## 3. What Is GitHub?

GitHub is an online platform for hosting Git repositories and
collaborating on software projects.

Git manages version history. GitHub provides a place to store and share
repositories, review proposed changes, manage project collaboration, and
enforce development policies.

GitHub provides several features that will be used throughout this
course:

-   **Repository hosting:** Store a Git repository online.
-   **Pull requests:** Propose and review changes before merging them.
-   **Branch protection:** Establish rules governing changes to
    important branches.
-   **Issue tracking:** Record defects, questions, and proposed
    improvements.
-   **Project collaboration:** Coordinate work among contributors.
-   **Release and tag management:** Identify important versions of a
    project.

Git and GitHub are related, but they are not the same thing.

| Git                                           | GitHub                                                    |
|-----------------------------------------------|-----------------------------------------------------------|
| Version control software.                     | Online hosting and collaboration platform.                |
| Tracks changes and maintains project history. | Hosts Git repositories.                                   |
| Runs locally on your computer.                | Accessed through a website and related tools.             |
| Supports commits, branches, and merges.       | Supports pull requests, reviews, and repository policies. |
| Can operate without an internet connection.   | Requires network access for its online services.          |

Throughout this course, Git will manage the project's version history,
while GitHub will host the shared repository and support the review
process.

## 4. Repositories

A repository, commonly called a *repo*, is a collection of project files
and the version history maintained by Git.

A repository contains the files that make up a project, along with the
information Git uses to track changes.

For this course, the repository will eventually contain:

-   Go source code.
-   API definitions and documentation.
-   Automated tests.
-   Configuration files.
-   Deployment resources.
-   Course-related documentation.

A repository can exist on your computer or on a remote hosting service
such as GitHub.

### Local Repositories

A local repository is stored on your development computer.

You use the local repository to work on project files, record commits,
create branches, and inspect project history.

Most development work in this course will initially take place in a
local repository.

### Remote Repositories

A remote repository is another copy of a Git repository, typically
hosted on a service such as GitHub.

The remote repository provides a shared location where developers can
publish their changes and retrieve changes made by others.

The course will use GitHub as the remote repository for the project.

### Local and Remote Repositories Together

The local and remote repositories work together but are not
automatically identical.

You will use Git commands to transfer changes between them:

-   **Push:** Send local commits to a remote repository.
-   **Pull:** Retrieve remote changes and integrate them into the
    current local branch.
-   **Fetch:** Retrieve remote changes without automatically integrating
    them into the current branch.

These operations allow developers to work independently while
maintaining a shared project history.

## 5. Commits

A commit is a recorded set of changes in a Git repository.

Think of a commit as a checkpoint in the development history. It records
the changes selected for inclusion, along with information such as the
author, date, and commit message.

Commits allow developers to understand how a project evolved.

A useful commit message explains the purpose of the change.

Examples of descriptive commit messages include:

-   `Add initial API project structure`
-   `Implement health check endpoint`
-   `Add validation for customer requests`
-   `Fix error handling in repository layer`

Avoid vague messages such as:

-   `Changes`
-   `Update`
-   `Fix`
-   `Working version`

A good commit should represent a reasonably focused unit of work. Small,
meaningful commits make the project history easier to understand and
review.

## 6. Branches

A branch is an independent line of development within a Git repository.

Branches allow developers to work on changes without immediately
modifying the main development line.

For example, imagine a project that needs two new features:

-   A customer API endpoint.
-   A product API endpoint.

Developers can create separate branches for these features. Each branch
can contain its own commits and changes.

Once the work is complete, the changes can be reviewed and merged into
the main branch.

### The Main Branch

The `main` branch is the primary branch of the project.

It represents the shared, integrated version of the codebase. In this
course, `main` should contain only changes that have passed through the
pull request workflow.

You must not commit or push development work directly to `main`.

### Development Branches

A development branch is created to contain a specific unit of work.

For example:

-   `feature/customer-api`
-   `feature/product-api`
-   `fix/request-validation`
-   `module/02-git-and-github`

The branch name should communicate the purpose of the work.

Development branches allow changes to be isolated, tested, and reviewed
before they become part of `main`.

## 7. Pull Requests

A pull request is a GitHub mechanism for proposing that changes from one
branch be merged into another branch.

In this course, pull requests are the required mechanism for integrating
development work into `main`.

A typical pull request workflow is:

1.  Create a development branch.
2.  Make changes on that branch.
3.  Commit the changes locally.
4.  Push the development branch to GitHub.
5.  Open a pull request targeting `main`.
6.  Review the proposed changes.
7.  Address any required feedback.
8.  Merge the pull request when the changes are approved.

Pull requests provide an opportunity to examine changes before they
become part of the shared project.

They also create a record of the work, including its purpose,
discussion, and review history.

Even when working independently, you will use pull requests to maintain
the same process used by larger development teams.

## 8. The Course Development Workflow

The course uses a consistent workflow for all development modules.

The general process is:

1.  Start with the latest version of `main`.
2.  Create a development branch for the work.
3.  Implement the required changes.
4.  Run the supplied tests and verify that they pass.
5.  Commit the changes to the development branch.
6.  Push the development branch to GitHub.
7.  Create a pull request targeting `main`.
8.  Review and merge the pull request.
9.  Switch back to `main` and pull the latest changes.
10. Create an annotated tag when the module is complete.
11. Delete the local and remote development branches.

This workflow provides several benefits:

-   Keeps incomplete work separate from the shared codebase.
-   Makes changes easier to review.
-   Encourages small, focused development tasks.
-   Maintains a useful project history.
-   Establishes a repeatable process for every module.

### Why We Protect `main`

The `main` branch is the shared foundation for future development.

If incomplete or unreviewed changes are pushed directly to `main`, they
can interfere with other work and make the project difficult to
maintain.

Branch protection rules will be configured later in this module to
prevent direct pushes to `main` and require pull requests.

This is an important course requirement, not simply an optional
recommendation.

## 9. Git Terminology Reference

The following terms will appear throughout the course.

| Term               | Definition                                                                             |
|--------------------|----------------------------------------------------------------------------------------|
| Git                | A distributed version control system used to track changes to files.                   |
| GitHub             | An online platform for hosting Git repositories and supporting collaboration.          |
| Repository         | A project directory and its associated Git history.                                    |
| Local repository   | A repository stored on your development computer.                                      |
| Remote repository  | A repository hosted elsewhere, such as on GitHub.                                      |
| Commit             | A recorded set of changes in a repository.                                             |
| Branch             | An independent line of development.                                                    |
| `main`             | The primary branch of the project.                                                     |
| Development branch | A branch used to implement a specific change or unit of work.                          |
| Remote             | A named reference to another Git repository.                                           |
| Push               | Transfer local commits to a remote repository.                                         |
| Pull               | Retrieve and integrate remote changes into the current branch.                         |
| Fetch              | Retrieve remote changes without automatically integrating them.                        |
| Merge              | Combine changes from one branch into another.                                          |
| Pull request       | A proposal to merge changes from one branch into another through GitHub.               |
| Tag                | A named reference to a specific commit, often used to identify a release or milestone. |
| Branch protection  | Repository rules that restrict how changes can be made to a branch.                    |

## 10. Lesson Exercise

Before proceeding, demonstrate your understanding of the concepts
introduced in this lesson.

Answer the following questions in your own words:

1.  What problem does version control solve?
2.  What is the difference between Git and GitHub?
3.  What is the difference between a local repository and a remote
    repository?
4.  What information does a Git commit record?
5.  Why would a developer create a branch instead of working directly on
    `main`?
6.  What is the purpose of a pull request?
7.  What is the difference between pushing and pulling?
8.  Why does this course require changes to be merged through pull
    requests?
9.  What is the purpose of an annotated Git tag?

### Practical Exercise

Consider a hypothetical application that provides customer and product
APIs.

You are assigned two independent tasks:

-   Implement a customer endpoint.
-   Implement a product endpoint.

Describe how you would organize this work using Git branches and GitHub
pull requests.

Your response should identify:

-   The branches you would create.
-   Where you would commit your changes.
-   How you would publish your work.
-   How you would propose merging the changes.
-   How you would ensure that `main` remains protected.

You do not need to install or configure Git for this lesson. Those
activities are covered in the following lessons.

## Lesson Completion Criteria

You have completed this lesson when you can:

-   Explain the purpose of version control.
-   Describe how Git and GitHub work together.
-   Explain the concepts of repositories, commits, branches, and
    remotes.
-   Describe the purpose of pull requests.
-   Explain the course's branch-based development workflow.
-   Complete the lesson exercise and explain why direct development on
    `main` is prohibited.

The next lesson will guide you through creating a GitHub account, which
will be used to host and manage the course project repository.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-creating-a-github-account.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------------------:|
