| [← Previous: Lesson 03](03-installing-git.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-creating-a-local-repository.md) |
|:----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 04: Creating a GitHub Repository

## Introduction

GitHub provides remote repository hosting for Git projects. A remote repository allows developers to store their work outside their local computers and collaborate with other developers.

Throughout this course, GitHub will serve as the central location for the source code of the distributed application. You will use it to store project files, review changes, manage development branches, and coordinate contributions through pull requests.

In this lesson, you will create a remote GitHub repository that will serve as the home for your course project.

You will not yet connect a local repository to GitHub. That process is covered in the next lesson.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of a remote Git repository.
- Create a new repository on GitHub.
- Configure repository visibility.
- Initialize a repository with a README file.
- Understand the purpose of `.gitignore`.
- Locate and interpret the remote repository URL.
- Identify the repository settings that will be used throughout the course.

## 1. Understanding Remote Repositories

A Git repository stores the history of changes made to a project. A repository hosted on GitHub is commonly referred to as a remote repository.

A remote repository provides a shared location where developers can store and exchange project changes.

| Repository Type    | Description                                                                           |
|--------------------|---------------------------------------------------------------------------------------|
| Local repository   | A Git repository stored on your computer.                                             |
| Remote repository  | A Git repository hosted on a service such as GitHub.                                  |
| Public repository  | A repository that can be viewed by anyone.                                            |
| Private repository | A repository whose contents are restricted to the owner and authorized collaborators. |

The local repository will be created and configured in the next lesson. For now, you will create the remote repository on GitHub.

### 1.1 Why Use a Remote Repository?

A remote repository provides several important capabilities:

| Capability          | Purpose                                                              |
|---------------------|----------------------------------------------------------------------|
| Centralized hosting | Provides a shared location for project files and history.            |
| Collaboration       | Allows multiple developers to contribute to a project.               |
| Backup              | Maintains a copy of the repository outside your local computer.      |
| Code review         | Supports reviewing proposed changes before they are merged.          |
| Branch management   | Allows developers to work on separate development branches.          |
| Project tracking    | Supports issues, discussions, and other project-management features. |

## 2. Choosing a Repository Name

Before creating the repository, choose a name that clearly identifies the project.

For this course, use:

```text
distributed-design-go-course
```

The repository name should be:

- Descriptive of the project.
- Easy to recognize.
- Written without spaces.
- Consistent with the naming conventions used in the course.

Repository names become part of the repository's web address and may also appear in command-line operations.

## 3. Creating the Remote Repository

### 3.1 Sign In to GitHub

Open the GitHub website:

https://github.com/

Sign in using the account you created in the previous lesson.

### 3.2 Start Creating a Repository

From the GitHub dashboard:

1. Locate the option to create a new repository.
2. Select **New repository**.
3. Enter the repository information.

You can also access the repository creation page directly:

https://github.com/new

### 3.3 Configure the Repository

Use the following settings:

| Setting           | Value                                                            | Explanation                                                       |
|-------------------|------------------------------------------------------------------|-------------------------------------------------------------------|
| Owner             | Your GitHub account                                              | Identifies who owns the repository.                               |
| Repository name   | `distributed-design-go-course`                                   | Identifies the course project.                                    |
| Description       | `Distributed application development using Go, GitHub, and AWS.` | Briefly describes the project.                                    |
| Visibility        | Private                                                          | Restricts access to authorized users.                             |
| Add a README file | Enabled                                                          | Creates an initial project documentation file.                    |
| Add `.gitignore`  | No .gitignore                                                    | The course will introduce and configure this file later.          |
| Choose a license  | No license                                                       | Leave this unselected unless your instructor specifies otherwise. |

The repository should be private because it will contain your course work. If your instructor needs access, you will grant access through GitHub's repository collaboration settings.

### 3.4 Create the Repository

After reviewing the settings, select **Create repository**.

GitHub will create the remote repository and display its main page.

The repository should now contain an initial `README.md` file.

## 4. Understanding the README File

A README file provides an introduction to a repository. It is commonly written in Markdown and displayed automatically on the repository's main GitHub page.

The README should help someone understand the purpose of the project and how to get started.

For this course, the README will eventually contain information such as:

| Section           | Purpose                                               |
|-------------------|-------------------------------------------------------|
| Project Overview  | Describes the application and its purpose.            |
| Architecture      | Provides an overview of the distributed system.       |
| Technologies      | Identifies the primary tools and technologies.        |
| Project Structure | Explains how the source code is organized.            |
| Development Setup | Describes how to configure a development environment. |
| Testing           | Explains how to execute the project's tests.          |
| Deployment        | Describes the deployment process.                     |

You do not need to complete these sections yet. The README will evolve as the application is developed.

### 4.1 Markdown

Markdown is a lightweight markup language used to format plain-text documents.

GitHub supports Markdown in README files, issues, pull requests, and other areas of the platform.

For example:

```markdown
# Distributed Design Using Go

## Project Overview

This project demonstrates the design and development
of a distributed application using Go.

## Technologies

- Go
- Git
- GitHub
- AWS
```

GitHub renders this content as formatted text.

You will use Markdown throughout the course to document the application, its architecture, and its development process.

## 5. Understanding the .gitignore File

A `.gitignore` file tells Git which files and directories should normally be excluded from version control.

Not every file on a developer's computer belongs in a repository.

Examples include:

| File or Directory            | Reason for Exclusion                                                  |
|------------------------------|-----------------------------------------------------------------------|
| Compiled binaries            | Generated files that can usually be recreated.                        |
| Temporary files              | Files created during development or testing.                          |
| IDE-specific workspace files | Local development preferences that may not apply to other developers. |
| Operating-system metadata    | Files generated automatically by the operating system.                |
| Local environment files      | Files that may contain machine-specific settings or secrets.          |

The `.gitignore` file does not remove files that are already tracked by Git. It primarily prevents matching untracked files from being added to version control.

Later in the course, you will create a `.gitignore` file appropriate for a Go application.

Never rely on `.gitignore` as the only protection for sensitive information. Passwords, access tokens, private keys, and other credentials must not be committed to a repository.

## 6. Understanding Repository Information

After creating the repository, examine its main page.

You should be able to identify the following information:

| Repository Element | Description                                                |
|--------------------|------------------------------------------------------------|
| Repository name    | The name assigned to the project.                          |
| Owner              | The GitHub account that owns the repository.               |
| Visibility         | Whether the repository is public or private.               |
| README             | The main introductory documentation file.                  |
| Branch selector    | Allows you to view and switch between repository branches. |
| Commits            | Provides access to the repository's recorded history.      |
| Issues             | Provides a location for tracking work and problems.        |
| Pull Requests      | Displays proposed changes and their review status.         |
| Settings           | Provides access to repository configuration.               |

Some of these areas will become more important as you work through the remaining lessons.

## 7. Locating the Repository URL

Your local Git repository will need to know where the remote repository is hosted.

GitHub provides repository URLs that can be used to establish this connection.

### 7.1 HTTPS URL

The HTTPS URL typically follows this format:

```text
https://github.com/USERNAME/distributed-design-go-course.git
```

Replace `USERNAME` with your GitHub username.

### 7.2 SSH URL

GitHub also supports SSH URLs:

```text
git@github.com:USERNAME/distributed-design-go-course.git
```

SSH authentication requires additional configuration, including an SSH key associated with your GitHub account.

For this course, use the HTTPS URL unless your instructor directs you to configure SSH authentication.

### 7.3 Copy the Repository URL

From the repository's main page:

1. Select the **Code** button.
2. Select the HTTPS option.
3. Copy the repository URL.

Keep this URL available. You will use it in the next lesson when you connect your local repository to GitHub.

## 8. Repository Access and Collaboration

A private repository is only accessible to its owner and authorized collaborators.

If your instructor needs access to your repository, you can grant it through the repository's settings.

### 8.1 Adding a Collaborator

To grant someone access:

1. Open the repository.
2. Select **Settings**.
3. Locate the access-management section.
4. Open the collaborator or access-management options.
5. Invite the GitHub account specified by your instructor.
6. Select the appropriate access level.

Only grant access to people who need it.

The appropriate access level depends on the work being performed. A person who only needs to review the project should not automatically receive administrative permissions.

### 8.2 Repository Permissions

GitHub provides different permission levels.

| Permission | General Capabilities                                                         |
|------------|------------------------------------------------------------------------------|
| Read       | View and download repository contents.                                       |
| Triage     | Manage issues and pull requests without write access to repository contents. |
| Write      | Contribute changes to the repository.                                        |
| Maintain   | Manage the repository without full administrative access.                    |
| Admin      | Manage repository settings and permissions.                                  |

Your instructor will specify the access they require.

## 9. Understanding Repository Branches

A GitHub repository can contain multiple branches.

Branches allow developers to work on separate features or fixes without immediately changing the primary branch.

For this course, the primary branch will be named:

```text
main
```

Development work will take place on separate branches.

For example:

| Branch                    | Purpose                                       |
|---------------------------|-----------------------------------------------|
| `main`                    | Contains the accepted project state.          |
| `feature/customer-api`    | Contains work related to the customer API.    |
| `feature/product-api`     | Contains work related to the product API.     |
| `fix/customer-validation` | Contains a correction to customer validation. |

You do not need to create these branches in this lesson.

The next lessons will cover local repository creation and branch-based development.

## 10. Lesson Exercise

Complete the following activities to create and inspect your remote repository.

### Exercise A: Create the Repository

Create a new GitHub repository using the following information:

| Setting         | Required Value                                                   |
|-----------------|------------------------------------------------------------------|
| Repository name | `distributed-design-go-course`                                   |
| Description     | `Distributed application development using Go, GitHub, and AWS.` |
| Visibility      | Private                                                          |
| README          | Enabled                                                          |
| `.gitignore`    | None                                                             |
| License         | None                                                             |

### Exercise B: Review the README

Open the repository's README file.

Confirm that GitHub displays it on the repository's main page.

Identify the Markdown heading and any introductory text.

### Exercise C: Locate the Repository URL

Copy the HTTPS repository URL.

Record it for use in the next lesson.

### Exercise D: Review Repository Settings

Locate the repository's settings and identify:

| Setting or Area | What to Identify                                 |
|-----------------|--------------------------------------------------|
| General         | Repository name and description.                 |
| Access          | Where collaborators and permissions are managed. |
| Branches        | Where branch-related settings are managed.       |
| Collaborators   | Where access invitations are managed.            |

Do not change branch protection settings yet. Those will be configured in a later lesson.

### Exercise E: Answer the Review Questions

1. What is the difference between a local and remote repository?
2. Why are remote repositories useful for collaborative development?
3. What is the purpose of a README file?
4. What is the purpose of a `.gitignore` file?
5. What is the difference between a public and private repository?
6. Why should credentials never be committed to a repository?
7. What is the purpose of the repository URL?

## 11. Lesson Completion Criteria

This lesson is complete when you can demonstrate that:

- You have created the GitHub repository.
- The repository is named `distributed-design-go-course`.
- The repository is private.
- The repository contains an initial README file.
- You can locate the repository's HTTPS URL.
- You understand the purpose of the README and `.gitignore` files.
- You can locate the repository's settings and access-management areas.

## Next Lesson

The next lesson covers creating a local Git repository and connecting it to the remote repository on GitHub.

You will establish the relationship between your local development environment and the remote project repository so that changes can be synchronized between them.

| [← Previous: Lesson 03](03-installing-git.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-creating-a-local-repository.md) |
|:----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------:|
