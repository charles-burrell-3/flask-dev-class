| [← Previous: Lesson 02](02-creating-a-github-account.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-creating-a-github-repository.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 03: Installing Git

## Introduction

Git is the version control system used throughout this course to track changes to source code, manage development branches, and coordinate work through GitHub.

Before working with repositories locally, you need to install the Git command-line client on your computer. Git provides commands that allow you to create repositories, record changes, compare versions, and synchronize your work with remote repositories.

This lesson covers installing Git on macOS and Windows, configuring the basic settings required for development, and confirming that the installation is available from your command-line environment.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of the Git command-line client.
- Install Git on macOS using Homebrew.
- Install Git on Windows using Chocolatey.
- Confirm that Git is installed and accessible from the command line.
- Configure your Git username and email address.
- Understand the purpose of Git's basic configuration settings.

## 1. Understanding the Git Command-Line Client

Git is a command-line application that provides the tools needed to manage version-controlled projects.

Although graphical applications can provide an interface for Git, the command-line client is important because it exposes the underlying Git operations directly. It also ensures that you can follow the same instructions and workflows used throughout this course.

You will use Git to:

| Capability             | Purpose                                              |
|------------------------|------------------------------------------------------|
| Repository management  | Create and manage local repositories.                |
| Change tracking        | Record modifications to project files.               |
| Commits                | Save snapshots of project changes.                   |
| Branches               | Develop features and fixes independently.            |
| Merging                | Combine changes from different branches.             |
| Remote synchronization | Exchange changes with repositories hosted on GitHub. |
| History inspection     | Review previous commits and project changes.         |

The Git command-line client is separate from GitHub. Git runs on your computer, while GitHub provides remote repository hosting and collaboration services.

## 2. Installing Git on macOS

This course uses Homebrew as the recommended package manager for installing Git on macOS.

### 2.1 Open the Terminal

Open the Terminal application.

Terminal provides a command-line environment where you can execute programs and interact with your operating system.

### 2.2 Install Git

Enter the following command:

```bash
brew install git
```

Homebrew will locate the Git package, download it, and install it along with any required dependencies.

If Homebrew reports that it needs to update its package information, allow the update to complete before continuing.

### 2.3 Confirm the Installation

After the installation completes, enter:

```bash
git --version
```

The command should display the installed Git version.

For example:

```text
git version 2.x.x
```

The exact version number may differ depending on the version available through Homebrew.

If the command is not recognized, confirm that Homebrew is installed and that its executable directory is included in your shell's PATH.

## 3. Installing Git on Windows

This course uses Chocolatey as the recommended package manager for installing Git on Windows.

### 3.1 Open a Command-Line Environment

Open PowerShell.

Depending on your Chocolatey installation and system configuration, you may need to run PowerShell with administrator privileges to install software.

### 3.2 Install Git

Enter the following command:

```powershell
choco install git -y
```

Chocolatey will locate the Git package, download it, and install it along with any required dependencies.

The `-y` option automatically confirms the installation prompts.

### 3.3 Confirm the Installation

After the installation completes, open a new PowerShell window and enter:

```powershell
git --version
```

The command should display the installed Git version.

For example:

```text
git version 2.x.x.windows.x
```

The exact version number may differ depending on the version available through Chocolatey.

If the command is not recognized, close and reopen the command-line environment so that updated PATH settings can be loaded. If the problem continues, check that Git was installed successfully and that its executable directory is available through PATH.

## 4. Configuring Git

After installing Git, configure the identity information that Git will associate with your commits.

Git stores this information in its configuration settings. When you create a commit, Git uses the configured name and email address to identify the author.

### 4.1 Configure Your Name

Enter the following command, replacing the example with the name you want associated with your commits:

```bash
git config --global user.name "Your Name"
```

For example:

```bash
git config --global user.name "Alex Developer"
```

### 4.2 Configure Your Email Address

Enter the following command, replacing the example with your chosen email address:

```bash
git config --global user.email "you@example.com"
```

Use an email address associated with your GitHub account when appropriate. If you prefer not to expose your personal email address in public commits, GitHub provides a private email address that can be used for commit attribution.

### 4.3 Understand Global Configuration

The `--global` option tells Git to apply the setting to all repositories associated with your operating-system user account.

Git supports three configuration levels:

| Configuration Level | Scope                                                                       |
|---------------------|-----------------------------------------------------------------------------|
| System              | Applies to all users and repositories on the computer.                      |
| Global              | Applies to all repositories belonging to the current operating-system user. |
| Local               | Applies only to the current repository.                                     |

For this course, the global configuration is sufficient.

### 4.4 Review Your Configuration

To display your current Git configuration, enter:

```bash
git config --list
```

You should be able to locate the name and email address you configured.

You can also inspect individual settings:

```bash
git config user.name
git config user.email
```

These commands display the configured values.

## 5. Understanding Additional Git Settings

Git has many configuration options. You do not need to configure all of them before continuing, but it is useful to understand several settings that may be relevant to development.

| Setting              | Purpose                                                                         |
|----------------------|---------------------------------------------------------------------------------|
| `user.name`          | Identifies the author of commits.                                               |
| `user.email`         | Associates an email address with commits.                                       |
| `core.editor`        | Specifies the text editor Git should use when an operation requires one.        |
| `init.defaultBranch` | Specifies the default branch name when creating a new repository.               |
| `core.autocrlf`      | Controls certain line-ending conversions when working across operating systems. |

### 5.1 Default Branch Name

Many repositories use `main` as their primary branch.

You can configure Git to use `main` as the default branch name when creating new repositories:

```bash
git config --global init.defaultBranch main
```

This setting does not create a repository or change the branch of an existing repository. It establishes the default name for newly initialized repositories.

### 5.2 Text Editor

Some Git operations require a text editor, such as when entering a commit message.

Git may use the operating system's default editor if you do not specify one. You can configure an editor explicitly, but the appropriate command depends on which editor you use and how it is installed.

Visual Studio Code can be configured as Git's editor after its command-line integration is available.

## 6. Git and Visual Studio Code

Visual Studio Code provides built-in source control functionality that can work with Git.

Once Git is installed, Visual Studio Code can detect local repositories and provide a graphical interface for common operations, including:

- Viewing modified files.
- Reviewing changes.
- Staging files.
- Creating commits.
- Switching branches.
- Reviewing repository history.

However, the course will use Git commands as the foundation for its source-control exercises. Understanding the command-line operations will make it easier to work with other development environments and troubleshoot problems.

You may use Visual Studio Code's graphical source control features as a supplement, but you should be able to perform the required Git operations from the command line.

## 7. Lesson Exercise

Complete the following activities to demonstrate that Git is installed and configured.

### Exercise A: Install Git

Install Git using the package manager appropriate for your operating system.

| Operating System | Installation Command   |
|------------------|------------------------|
| macOS            | `brew install git`     |
| Windows          | `choco install git -y` |

### Exercise B: Confirm Git Availability

Open a new command-line session and execute:

```bash
git --version
```

Record the version reported by your installation.

### Exercise C: Configure Your Identity

Configure your name and email address using the global Git configuration settings.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Replace the example values with your own information.

### Exercise D: Configure the Default Branch

Configure Git to use `main` as the default branch for newly created repositories.

```bash
git config --global init.defaultBranch main
```

### Exercise E: Review Your Configuration

Execute:

```bash
git config --list
```

Confirm that the following settings are present:

| Setting              | Expected Result                |
|----------------------|--------------------------------|
| `user.name`          | Your configured name.          |
| `user.email`         | Your configured email address. |
| `init.defaultbranch` | `main`.                        |

## 8. Lesson Completion Criteria

This lesson is complete when you can demonstrate that:

- Git is installed on your computer.
- The Git command-line client is accessible from your terminal or PowerShell session.
- You can display the installed Git version.
- Your global username and email address are configured.
- Your default branch name is configured as `main`.
- You understand the difference between Git and GitHub.

You do not need to create a repository or a development branch for this lesson. Those activities are covered in the upcoming lessons.

## Next Lesson

The next lesson covers creating a remote repository on GitHub. You will establish the repository that will eventually hold the distributed application developed throughout this course.

| [← Previous: Lesson 02](02-creating-a-github-account.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-creating-a-github-repository.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|
