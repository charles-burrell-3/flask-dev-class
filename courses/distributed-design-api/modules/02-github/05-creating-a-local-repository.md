| [← Previous: Lesson 04](04-creating-a-github-repository.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-branch-based-development.md) |
|:------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 05: Creating a Local Repository

## Introduction

In the previous lesson, you created a remote Git repository on GitHub. That repository provides a central location for storing and sharing the source code for your course project.

Before you can begin developing the application, you need a local copy of the repository on your computer.

A local Git repository allows you to work with project files, track changes, create commits, and manage development branches without requiring a constant connection to GitHub.

In this lesson, you will create a local repository by cloning the remote repository you created on GitHub. You will then examine the relationship between the local repository and its remote counterpart.

This lesson establishes the local development environment that will be used throughout the remainder of the course.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the difference between local and remote Git repositories.
- Clone a remote repository using Git.
- Identify the files and directories created when cloning a repository.
- Explain the purpose of the `origin` remote.
- Inspect the status of a local repository.
- Understand how local and remote repository histories are related.
- Synchronize local changes with a remote repository.

## 1. Understanding Local Repositories

A local repository is a Git repository stored on your computer.

It contains the project files and the information Git needs to track changes to those files.

Unlike a regular directory, a Git repository maintains a history of commits. This history allows you to review previous versions of the project and understand how the project has changed over time.

A local repository provides several capabilities:

| Capability             | Purpose                                               |
|------------------------|-------------------------------------------------------|
| Local development      | Allows you to modify project files on your computer.  |
| Change tracking        | Records modifications to files.                       |
| Commit history         | Maintains a history of recorded changes.              |
| Branch management      | Allows development work to take place independently.  |
| Local testing          | Allows you to build and test the application locally. |
| Remote synchronization | Allows changes to be exchanged with GitHub.           |

Your local repository will be the primary environment in which you develop the application.

## 2. Understanding Local and Remote Repositories

The course project will use two copies of the repository:

- A local repository stored on your computer.
- A remote repository hosted on GitHub.

These repositories contain related Git history, but they are separate repositories. Changes made locally are not automatically reflected on GitHub.

You must explicitly synchronize changes between them.

| Repository | Location      | Primary Purpose                                 |
|------------|---------------|-------------------------------------------------|
| Local      | Your computer | Development, testing, and committing changes.   |
| Remote     | GitHub        | Shared storage, collaboration, and code review. |

The relationship between the two repositories can be represented as follows:

```text
             GitHub
       Remote Repository
                |
          Clone / Fetch
                |
                v
        Local Repository
                |
       Modify, Stage, Commit
                |
                v
        Local Commit History
                |
              Push
                |
                v
             GitHub
```

Git provides commands for retrieving changes from a remote repository and sending local changes to it.

These operations will become part of your regular development workflow.

## 3. Cloning a Remote Repository

The recommended way to create your local repository is to clone the remote repository you created in the previous lesson.

Cloning creates a local copy of the repository, including its files, branches, and commit history.

It also configures a connection to the original remote repository.

### 3.1 Locate the Repository URL

Open your GitHub repository:

`distributed-design-go-course`

Select the **Code** button and copy the HTTPS repository URL.

The URL should follow this general format:

```text
https://github.com/USERNAME/distributed-design-go-course.git
```

Replace `USERNAME` with your GitHub username.

### 3.2 Open Your Command-Line Environment

Open Terminal on macOS or PowerShell on Windows.

Navigate to the directory where you want to store your course projects.

For example, you might use a directory named `projects`.

If the directory does not already exist, create it using the appropriate command:

macOS:

```bash
mkdir -p ~/projects
cd ~/projects
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\projects"
Set-Location "$HOME\projects"
```

The commands create the directory if necessary and move your command-line session into it.

### 3.3 Clone the Repository

Execute the following command, replacing the example URL with your repository's actual HTTPS URL:

```bash
git clone https://github.com/USERNAME/distributed-design-go-course.git
```

Git will:

1. Contact GitHub.
2. Retrieve the remote repository.
3. Create a local directory named `distributed-design-go-course`.
4. Download the repository's files and commit history.
5. Configure the remote repository connection.

If the repository is private, GitHub will require you to authenticate.

GitHub supports HTTPS authentication through supported credential-management methods, including Git Credential Manager. Account passwords are not accepted as a substitute for Git authentication when using HTTPS. Follow GitHub's authentication prompts or your instructor's approved authentication instructions.

### 3.4 Enter the Repository Directory

After cloning completes, enter the newly created directory:

```bash
cd distributed-design-go-course
```

Your command-line environment should now be operating inside the local Git repository.

## 4. Understanding the Repository Structure

Cloning a repository creates a directory containing the project's tracked files and a hidden directory named `.git`.

The `.git` directory contains the internal information Git uses to manage the repository.

A simplified representation of the course repository might look like this:

```text
distributed-design-go-course/
├── .git/
├── README.md
└── modules/
    ├── 01-system-setup/
    └── 02-git-and-github/
```

| Item        | Purpose                                                     |
|-------------|-------------------------------------------------------------|
| `.git/`     | Stores Git repository metadata, history, and configuration. |
| `README.md` | Provides introductory project documentation.                |
| `modules/`  | Contains the course's instructional materials.              |

The `.git` directory is managed by Git. Do not manually modify or delete its contents.

### 4.1 Viewing Hidden Files

The `.git` directory is hidden by default on many operating systems.

To display hidden files in macOS or Linux, use:

```bash
ls -la
```

In Windows PowerShell, use:

```powershell
Get-ChildItem -Force
```

You should see the `.git` directory in the repository's root directory.

## 5. Understanding the Remote Connection

When you clone a repository, Git automatically configures a remote connection to the repository from which it was cloned.

The default remote name is:

```text
origin
```

The name `origin` is a convention. It identifies the remote repository associated with your local repository.

It does not refer to a special GitHub feature or a particular server.

### 5.1 Viewing Remote Information

To view the remote repositories configured for your local repository, execute:

```bash
git remote -v
```

You should see output similar to:

```text
origin  https://github.com/USERNAME/distributed-design-go-course.git (fetch)
origin  https://github.com/USERNAME/distributed-design-go-course.git (push)
```

The output identifies the remote URL used for retrieving and sending changes.

| Remote Operation | Purpose                                                       |
|------------------|---------------------------------------------------------------|
| Fetch            | Retrieves information and updates from the remote repository. |
| Push             | Sends local commits to the remote repository.                 |

### 5.2 Viewing Remote Details

To display additional information about the configured remote, execute:

```bash
git remote show origin
```

This command displays information about the remote repository, including its URL and available branches.

### 5.3 Understanding Remote-Tracking Branches

Git maintains remote-tracking references that represent the state of branches as last observed on the remote repository.

For example:

```text
origin/main
```

This reference represents the `main` branch on GitHub as last retrieved by your local Git repository.

It is not the same as your local `main` branch.

Understanding this distinction will become important when working with branches and synchronizing changes.

## 6. Understanding Repository Status

Git provides a command that reports the current state of your working directory and staging area.

Execute:

```bash
git status
```

The output should indicate that your working tree is clean.

A clean working tree means that Git has not detected uncommitted changes to tracked files or staged changes waiting to be committed.

The status command is one of the most frequently used Git commands.

| Repository State | Meaning                                                                                  |
|------------------|------------------------------------------------------------------------------------------|
| Clean            | No uncommitted changes are present.                                                      |
| Modified         | A tracked file has been changed.                                                         |
| Untracked        | A file exists but is not being tracked by Git.                                           |
| Staged           | Changes have been selected for the next commit.                                          |
| Ahead            | Your local branch contains commits not yet pushed to its upstream branch.                |
| Behind           | The remote-tracking branch contains commits not yet incorporated into your local branch. |

You should become comfortable using `git status` whenever you are unsure about the current state of your work.

## 7. Understanding Local and Remote Synchronization

Local and remote repositories do not automatically synchronize.

Git provides several commands for managing the exchange of changes.

### 7.1 Fetching Changes

The `git fetch` command retrieves information from the remote repository.

```bash
git fetch origin
```

Fetching updates your local remote-tracking references without automatically merging changes into your current branch.

This allows you to inspect remote changes before integrating them.

### 7.2 Pulling Changes

The `git pull` command retrieves changes from a remote repository and integrates them into the current local branch.

```bash
git pull
```

This command generally performs a fetch followed by an integration operation, which may be a merge or rebase depending on configuration and options.

Use the appropriate pull strategy established for the course.

### 7.3 Pushing Changes

The `git push` command sends local commits to a remote repository.

```bash
git push
```

The command requires the local branch to have an appropriate remote destination or upstream configuration.

For a newly created development branch, you may need to establish that relationship explicitly:

```bash
git push -u origin branch-name
```

The `-u` option establishes the upstream relationship so that subsequent push and pull commands can use the configured branch relationship.

You will practice this process in the branch-based development lesson.

## 8. Opening the Repository in Visual Studio Code

Visual Studio Code can open and work directly with a local Git repository.

To open the repository:

1. Start Visual Studio Code.
2. Select **File**.
3. Select **Open Folder**.
4. Navigate to the directory containing `distributed-design-go-course`.
5. Select the repository directory.
6. Open it.

Visual Studio Code should recognize the directory as a Git repository.

The Source Control view provides a graphical interface for reviewing changes and performing common Git operations.

You may use this interface to supplement command-line operations, but you should continue to understand the underlying Git commands.

## 9. Lesson Exercise

Complete the following activities to establish your local repository.

### Exercise A: Clone the Remote Repository

Clone the GitHub repository you created in Lesson 04.

Use the HTTPS URL copied from your GitHub repository.

Confirm that the repository directory has been created on your computer.

### Exercise B: Examine the Repository

Navigate into the repository directory.

Locate the following items:

| Item        | What to Identify                              |
|-------------|-----------------------------------------------|
| `.git/`     | The hidden directory containing Git metadata. |
| `README.md` | The repository's introductory documentation.  |
| `modules/`  | The directory containing course materials.    |

### Exercise C: Inspect the Remote Connection

Execute:

```bash
git remote -v
```

Confirm that the remote named `origin` points to your GitHub repository.

Record the remote URL.

### Exercise D: Inspect Repository Status

Execute:

```bash
git status
```

Confirm that the repository has a clean working tree.

### Exercise E: Review Remote Information

Execute:

```bash
git remote show origin
```

Identify the remote repository URL and the default branch.

### Exercise F: Open the Repository in Visual Studio Code

Open the local repository in Visual Studio Code.

Locate the Source Control view and confirm that Visual Studio Code recognizes the repository.

### Exercise G: Answer the Review Questions

1. What is the difference between a local and remote repository?
2. What does the `git clone` command do?
3. What is the purpose of the `.git` directory?
4. What is the purpose of the `origin` remote?
5. What is the difference between `git fetch` and `git pull`?
6. What does the `git status` command report?
7. Why do changes made locally need to be pushed to GitHub?
8. What is a remote-tracking branch?

## 10. Lesson Completion Criteria

This lesson is complete when you can demonstrate that:

- You have cloned the course repository from GitHub.
- You can navigate to the local repository directory.
- You understand the purpose of the `.git` directory.
- You can display the configured remote repository.
- You can explain the purpose of the `origin` remote.
- You can inspect the repository's current status.
- You can distinguish between fetching, pulling, and pushing changes.
- You can open the repository in Visual Studio Code.

Do not create a development branch yet. Branch creation and management are covered in the next lesson.

## Next Lesson

The next lesson introduces branch-based development.

You will learn how to create and manage development branches, use commits to record changes, and work independently of the primary `main` branch.

| [← Previous: Lesson 04](04-creating-a-github-repository.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-branch-based-development.md) |
|:------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|
