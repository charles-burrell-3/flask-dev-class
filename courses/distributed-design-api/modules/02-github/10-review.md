| [← Previous: Lesson 09](09-tagging-and-releases.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 10: Review

## 1. Introduction

This review concludes Module 02: Git and GitHub.

Throughout this module, you learned how to use Git for version control and GitHub for repository hosting and collaboration. You created a remote repository, established a local working copy, developed changes using branches, and integrated those changes through pull requests.

You also learned how to configure repository rulesets to protect the `main` branch and how to use annotated tags to identify completed development milestones.

This review provides an opportunity to demonstrate that you understand these concepts and can apply them as part of a structured development workflow.

The exercises in this review should be completed using the `distributed-design-go-course` repository.

## 2. Learning Objectives Review

After completing this module, you should be able to:

| Objective                     | Description                                                                      |
|-------------------------------|----------------------------------------------------------------------------------|
| Understand version control    | Explain the purpose of version control and how it supports software development. |
| Use Git                       | Perform common Git operations using the command-line interface.                  |
| Use GitHub                    | Navigate GitHub and manage remote repositories.                                  |
| Manage repositories           | Create and maintain local and remote repositories.                               |
| Manage branches               | Create, switch between, and delete development branches.                         |
| Create commits                | Stage changes and create meaningful commits.                                     |
| Use pull requests             | Submit, review, and merge proposed changes.                                      |
| Protect branches              | Configure repository rulesets to protect important branches.                     |
| Manage tags                   | Create annotated tags and publish them to GitHub.                                |
| Follow a development workflow | Complete development work using branches, commits, pull requests, and tags.      |

## 3. Key Concepts

Review the following concepts before beginning the practical exercises.

### 3.1 Git and GitHub

| Concept           | Description                                                                             |
|-------------------|-----------------------------------------------------------------------------------------|
| Git               | Distributed version control system used to track changes to files.                      |
| GitHub            | Online platform for hosting Git repositories and supporting collaboration.              |
| Repository        | Collection of project files and their version history.                                  |
| Local repository  | Repository stored on your computer.                                                     |
| Remote repository | Repository hosted on a remote service such as GitHub.                                   |
| Commit            | Recorded snapshot of changes in a repository.                                           |
| Branch            | Separate line of development within a repository.                                       |
| Pull request      | Request to integrate changes from one branch into another.                              |
| Ruleset           | Collection of repository rules used to control operations on selected branches or tags. |
| Tag               | Reference identifying a specific commit.                                                |

### 3.2 Important Git Commands

| Command      | Purpose                                        |
|--------------|------------------------------------------------|
| `git clone`  | Create a local copy of a remote repository.    |
| `git status` | Display the current repository status.         |
| `git add`    | Stage changes for a commit.                    |
| `git commit` | Record staged changes.                         |
| `git log`    | Display commit history.                        |
| `git branch` | List or manage branches.                       |
| `git switch` | Switch between branches or create a branch.    |
| `git fetch`  | Retrieve information from a remote repository. |
| `git pull`   | Retrieve and integrate remote changes.         |
| `git push`   | Send local commits to a remote repository.     |
| `git remote` | Manage remote repository references.           |
| `git tag`    | Create, list, or manage tags.                  |

### 3.3 Important GitHub Features

| Feature       | Purpose                                                              |
|---------------|----------------------------------------------------------------------|
| Repositories  | Store and manage project files and version history.                  |
| Issues        | Track problems, tasks, and project discussions.                      |
| Pull requests | Propose and review changes before merging.                           |
| Reviews       | Provide feedback and approval on proposed changes.                   |
| Rulesets      | Enforce repository policies and branch protections.                  |
| Releases      | Publish information and artifacts associated with software versions. |

## 4. Knowledge Assessment

Answer the following questions.

### 4.1 Version Control

1. What is version control?
2. What problems does version control help solve?
3. What is the difference between Git and GitHub?
4. What is the difference between a local and remote repository?
5. What information does a Git commit contain?

### 4.2 Branches and Commits

1. What is a Git branch?
2. Why should developers use separate branches for development work?
3. What is the difference between staging changes and committing changes?
4. What is the purpose of the `main` branch?
5. Why should developers avoid making development changes directly on `main`?

### 4.3 Pull Requests

1. What is a pull request?
2. What is the difference between the source branch and target branch?
3. Why should pull requests include descriptive titles and explanations?
4. What are the three primary review options available in GitHub?
5. What should a developer do when a reviewer requests changes?
6. What is the difference between approving and merging a pull request?

### 4.4 Repository Rulesets

1. What is a GitHub repository ruleset?
2. How can a ruleset protect the `main` branch?
3. What does requiring a pull request accomplish?
4. Why should force pushes to `main` be prevented?
5. What is the purpose of a ruleset bypass list?

### 4.5 Tags and Releases

1. What is a Git tag?
2. What is the difference between a branch and a tag?
3. What is the difference between lightweight and annotated tags?
4. Why are annotated tags preferred for project milestones?
5. What is the difference between a Git tag and a GitHub release?
6. Why should module completion tags identify commits on `main`?

## 5. Practical Assessment

Complete the following exercises using your course repository.

### Exercise A: Verify Your Repository

Open your local `distributed-design-go-course` repository.

Verify that:

- The repository is connected to the correct GitHub remote.
- The repository contains the expected course files.
- The local `main` branch exists.
- Your local repository is in a known and understood state.

Use the following commands:

```bash
git remote -v
git branch -a
git status
```

Confirm that the remote repository is the correct course repository.

### Exercise B: Create a Development Branch

Update your local `main` branch before beginning new development work.

```bash
git switch main
git pull origin main
```

Create a development branch for Module 02:

```bash
git switch -c module-02-git-and-github
```

Verify that you are working on the development branch:

```bash
git branch
```

The development branch should be the active branch.

### Exercise C: Review and Commit Module Changes

Review the Module 02 files in your repository.

Verify that the following files exist:

| Filename                                          | Description                                    |
|---------------------------------------------------|------------------------------------------------|
| `00-overview.md`                                  | Module overview and learning objectives.       |
| `01-introduction-to-git-and-github.md`            | Introduction to Git and GitHub.                |
| `02-creating-a-github-account.md`                 | Creating a GitHub account.                     |
| `03-installing-git.md`                            | Installing and configuring Git.                |
| `04-creating-a-remote-repository.md`              | Creating a remote repository.                  |
| `05-creating-a-local-repository.md`               | Creating a local repository.                   |
| `06-branch-based-development.md`                  | Branch-based development.                      |
| `07-pull-requests.md`                             | Creating and managing pull requests.           |
| `08-branch-protection-and-repository-rulesets.md` | Protecting branches using repository rulesets. |
| `09-tagging-and-releases.md`                      | Creating tags and understanding releases.      |
| `10-review.md`                                    | Module review.                                 |

If your repository uses different filenames, use the actual filenames established during the module.

Stage the completed Module 02 files:

```bash
git add modules/02-git-and-github/
```

Review the staged changes:

```bash
git status
```

Commit the changes:

```bash
git commit -m "Complete Module 02: Git and GitHub"
```

Verify that the commit was created:

```bash
git log --oneline -5
```

### Exercise D: Push Your Development Branch

Push the development branch to GitHub:

```bash
git push -u origin module-02-git-and-github
```

The `-u` option establishes an upstream relationship between your local branch and the remote branch.

Verify the branch configuration:

```bash
git branch -vv
```

Confirm that your development branch is available on GitHub.

### Exercise E: Create a Pull Request

Using the GitHub web interface:

1. Open the `distributed-design-go-course` repository.
2. Navigate to Pull requests.
3. Select New pull request.
4. Set the base branch to `main`.
5. Set the compare branch to `module-02-git-and-github`.
6. Review the proposed changes.
7. Enter a descriptive title.
8. Write a description of the work completed.
9. Create the pull request.

Your pull request should clearly communicate that Module 02 has been completed.

### Exercise F: Review and Merge the Pull Request

Review the pull request.

Verify that:

- The correct source and target branches are selected.
- All intended Module 02 files are included.
- No unrelated files have been modified.
- The commit history is understandable.
- Required checks have passed, where configured.
- Required review approval has been obtained.

Address any requested changes before merging.

Once the pull request satisfies the course requirements, merge it into `main` using the approved merge method.

Verify that GitHub identifies the pull request as merged.

### Exercise G: Update Your Local Main Branch

After merging the pull request, update your local repository.

Switch to `main`:

```bash
git switch main
```

Pull the latest changes:

```bash
git pull origin main
```

Verify that the Module 02 files are present.

Review the latest commit:

```bash
git log --oneline -5
```

Confirm that your local `main` branch contains the completed Module 02 work.

### Exercise H: Create an Annotated Module Tag

Create an annotated tag identifying the completion of Module 02.

Use the established course naming convention:

`module-02-complete`

Create the tag:

```bash
git tag -a module-02-complete -m "Complete Module 02: Git and GitHub"
```

Verify the tag:

```bash
git tag
git show module-02-complete
```

Push the tag to GitHub:

```bash
git push origin module-02-complete
```

Verify that the tag appears in the GitHub repository.

The tag must identify the completed state of Module 02 on `main`.

### Exercise I: Delete the Development Branch

After verifying that the pull request was merged and the module completion tag was created, delete the development branch.

Delete the local branch:

```bash
git branch -d module-02-git-and-github
```

Delete the remote branch:

```bash
git push origin --delete module-02-git-and-github
```

Verify that the branch no longer exists locally or remotely:

```bash
git branch
git branch -r
```

The `main` branch and the module completion tag should remain.

### Exercise J: Final Repository Verification

Perform a final review of your repository.

Run:

```bash
git switch main
git pull origin main
git status
git tag
git log --oneline -5
```

Confirm that:

- You are on `main`.
- Your local `main` branch is synchronized with GitHub.
- Your working directory is clean.
- The `module-02-complete` tag exists.
- The Module 02 files are present.
- The development branch has been deleted.

## 6. Expected Deliverables

At the end of this review, your repository should contain the completed Module 02 materials.

Your GitHub repository should demonstrate the following:

| Deliverable             | Expected Result                                                      |
|-------------------------|----------------------------------------------------------------------|
| Module 02 documentation | All required Markdown files are present.                             |
| Development branch      | The module was developed on a separate branch.                       |
| Commits                 | Changes were recorded using meaningful commit messages.              |
| Remote branch           | The development branch was pushed to GitHub.                         |
| Pull request            | A pull request was created targeting `main`.                         |
| Review                  | Required review and approval were completed.                         |
| Merge                   | The pull request was successfully merged.                            |
| Main branch             | The completed module is present on `main`.                           |
| Annotated tag           | `module-02-complete` exists locally and remotely.                    |
| Changelog               | `CHANGELOG.md` summarizes Module 02 changes and is pushed to `main`. |
| Branch cleanup          | The completed development branch was deleted locally and remotely.   |

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your Module 02 work:

1. Show your GitHub repository, its active `main` branch protection ruleset, and your merged Module 02 pull request.
2. Run `git status`, `git log --oneline -n 5`, and `git show module-02-complete --no-patch` in the terminal to verify a clean working tree, descriptive commits, and the annotated tag.
3. Show `CHANGELOG.md` containing your `module-02-complete` summary.
4. Explain in your own words why pull requests and branch protection rules are required before merging to `main`.

## 7. Module Completion Criteria

Module 02 is complete when you have demonstrated that you can:

- Explain the purpose of Git and GitHub.
- Create and manage GitHub repositories.
- Install and configure the Git command-line client.
- Clone and manage a local repository.
- Create and manage development branches.
- Stage and commit changes.
- Push changes to a remote repository.
- Create and manage pull requests.
- Review and merge proposed changes.
- Configure repository rulesets to protect `main`.
- Prevent direct pushes to `main` through the configured ruleset.
- Create and publish annotated tags.
- Synchronize local and remote repositories.
- Delete completed development branches.

Your instructor may also evaluate the quality of your repository organization, commit messages, pull request descriptions, and documentation.

## 8. Required Git Workflow Reference

The following sequence summarizes the workflow used throughout this module.

| Step | Action                    | Command or Location                    |
|------|---------------------------|----------------------------------------|
| 1    | Switch to main            | `git switch main`                      |
| 2    | Update main               | `git pull origin main`                 |
| 3    | Create development branch | `git switch -c branch-name`            |
| 4    | Stage changes             | `git add .`                            |
| 5    | Commit changes            | `git commit -m "Description"`          |
| 6    | Push development branch   | `git push -u origin branch-name`       |
| 7    | Create pull request       | GitHub Pull requests                   |
| 8    | Review and approve        | GitHub Pull Request interface          |
| 9    | Merge pull request        | GitHub Pull Request interface          |
| 10   | Return to main            | `git switch main`                      |
| 11   | Update main               | `git pull origin main`                 |
| 12   | Create annotated tag      | `git tag -a tag-name -m "Description"` |
| 13   | Push tag                  | `git push origin tag-name`             |
| 14   | Delete local branch       | `git branch -d branch-name`            |
| 15   | Delete remote branch      | `git push origin --delete branch-name` |

**Remember:** Development changes must never be pushed directly to `main`. All development work must be submitted through a pull request.

## 9. Next Module

The next module introduces the Go programming language.

You will learn how to install and configure Go, understand its development environment, create Go projects, and use the language's core features.

The Git and GitHub workflow established in this module will continue throughout the remainder of the course.

| [← Previous: Lesson 09](09-tagging-and-releases.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
