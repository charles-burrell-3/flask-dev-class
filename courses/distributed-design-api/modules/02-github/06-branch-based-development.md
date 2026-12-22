| [← Previous: Lesson 05](05-creating-a-local-repository.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-pull-requests.md) |
|:-----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------:|

# Module 02: Git and GitHub
## Lesson 06: Branch-Based Development

## Introduction

As software applications grow, developers frequently need to work on multiple features, improvements, and bug fixes at the same time.

Making all these changes directly on the primary branch can create problems. Incomplete features may interfere with other development work, and changes that have not been reviewed could become part of the accepted application.

Git branches provide a way to isolate development work.

A branch allows you to make changes independently of other branches. You can develop a feature, correct a defect, or experiment with an implementation without immediately affecting the primary branch.

Throughout this course, all application development will take place on separate development branches. The `main` branch will contain the accepted state of the application.

Changes will be integrated into `main` through pull requests.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of Git branches.
- Describe the relationship between the `main` branch and development branches.
- Create a new development branch.
- Switch between branches.
- Understand the difference between creating and switching branches.
- Follow consistent branch-naming conventions.
- Stage and commit changes on a development branch.
- Examine branch and commit history.
- Push development branches to GitHub.
- Establish upstream branch relationships.
- Identify the prerequisites for creating a pull request.
- Explain how branch-based development supports collaboration.

## 1. Understanding Git Branches

A Git branch is an independent line of development within a repository.

Branches allow developers to work on changes without immediately modifying the contents of other branches.

For example, consider a distributed application that provides customer and product APIs.

| Branch                        | Purpose                                 |
|-------------------------------|-----------------------------------------|
| `main`                        | Contains the accepted application code. |
| `feature/customer-api`        | Develops the customer API.              |
| `feature/product-api`         | Develops the product API.               |
| `feature/customer-validation` | Adds customer input validation.         |
| `fix/product-errors`          | Corrects product API errors.            |
| `docs/api-documentation`      | Updates API documentation.              |

Each development branch provides an isolated workspace for its associated changes.

### 1.1 Why Use Branches?

| Advantage            | Description                                                                             |
|----------------------|-----------------------------------------------------------------------------------------|
| Isolation            | Keeps unfinished work separate from accepted code.                                      |
| Parallel development | Allows multiple features to be developed independently.                                 |
| Collaboration        | Allows multiple developers to work on different parts of an application.                |
| Code review          | Makes it possible to review proposed changes before integration.                        |
| Experimentation      | Allows developers to investigate alternative implementations.                           |
| Change management    | Makes it easier to identify which changes belong to a particular feature or correction. |

Branch-based development is particularly useful when developing distributed applications because different services and API components can often be developed independently.

## 2. Understanding the Main Branch

The primary branch in this course is named `main`.

The `main` branch represents the accepted state of the project.

It should contain changes that have been reviewed and integrated into the application.

The course follows these rules:

1. Do not perform application development directly on `main`.
2. Create a separate branch for each development task.
3. Commit development changes to the appropriate development branch.
4. Push development branches to GitHub.
5. Submit changes through pull requests.
6. Merge changes into `main` only after the required review.

This workflow helps maintain a stable primary branch.

### 2.1 Development Branches

A development branch is created from an existing branch, usually `main`.

For example:

```text
main
  |
  +-- feature/customer-api
  |
  +-- feature/product-api
  |
  +-- fix/customer-validation
```

Each branch can contain its own commits and changes.

The branches remain independent until their changes are integrated.

### 2.2 Branches and Commits

Git branches are references to commits.

When you create a branch, Git creates a new reference to an existing commit. As you make new commits on that branch, the branch reference advances.

Branches are generally lightweight. They do not require copying the entire repository each time a new branch is created.

## 3. Examining Existing Branches

Before creating a development branch, examine the branches currently available in your repository.

Open Terminal or PowerShell and navigate to your local course repository.

Execute:

```bash
git branch
```

This command displays your local branches.

You should see output similar to:

```text
* main
```

The asterisk identifies the branch currently checked out.

### 3.1 Viewing Remote Branches

To display remote-tracking branches, execute:

```bash
git branch -r
```

To display both local and remote-tracking branches, execute:

```bash
git branch -a
```

| Command         | Purpose                                      |
|-----------------|----------------------------------------------|
| `git branch`    | Displays local branches.                     |
| `git branch -r` | Displays remote-tracking branches.           |
| `git branch -a` | Displays local and remote-tracking branches. |

## 4. Creating a Development Branch

The first step in branch-based development is creating a branch for the work you intend to perform.

For this module, use the following branch name:

```text
module-02-git-and-github
```

Before creating the branch, make sure your local `main` branch is up to date.

Execute:

```bash
git switch main
git pull origin main
```

These commands switch to `main` and retrieve the latest changes from GitHub.

Now create the development branch:

```bash
git switch -c module-02-git-and-github
```

The `-c` option creates a new branch and switches to it.

### 4.1 Verify the Current Branch

Execute:

```bash
git branch
```

The output should resemble:

```text
* module-02-git-and-github
  main
```

The asterisk indicates that the development branch is currently active.

### 4.2 Understanding `git switch -c`

The command:

```bash
git switch -c branch-name
```

performs two operations:

| Operation     | Description                                   |
|---------------|-----------------------------------------------|
| Create branch | Creates a new branch with the specified name. |
| Switch branch | Makes the new branch the active branch.       |

Git also provides the older `git checkout -b` command for creating and switching branches.

For this course, use `git switch` because it separates branch operations from other checkout functionality.

## 5. Branch Naming Conventions

Consistent branch names make repositories easier to understand and maintain.

A branch name should communicate the purpose of the development work.

This course uses prefixes to identify the type of work being performed.

| Prefix      | Purpose                                                | Example                     |
|-------------|--------------------------------------------------------|-----------------------------|
| `feature/`  | New application functionality.                         | `feature/customer-api`      |
| `fix/`      | Corrections to existing functionality.                 | `fix/customer-validation`   |
| `docs/`     | Documentation changes.                                 | `docs/api-documentation`    |
| `test/`     | Test-related development.                              | `test/customer-api`         |
| `refactor/` | Code restructuring without changing intended behavior. | `refactor/customer-service` |
| `module-`   | Course module work.                                    | `module-02-git-and-github`  |

Branch names should:

- Be descriptive.
- Use lowercase characters.
- Separate words with hyphens.
- Identify the purpose of the work.
- Avoid unnecessary abbreviations.

For example, `feature/customer-api` is more descriptive than `feature/new`.

## 6. Switching Between Branches

Git allows you to switch between branches without creating a new repository.

To switch to `main`, execute:

```bash
git switch main
```

To return to your development branch, execute:

```bash
git switch module-02-git-and-github
```

The files in your working directory will reflect the contents of the branch you have selected.

### 6.1 Important Considerations

Git may prevent you from switching branches if doing so would overwrite uncommitted changes.

Before switching branches, examine the repository status:

```bash
git status
```

Commit or otherwise safely handle your changes before switching branches.

Do not use commands that discard changes unless you understand exactly what will be lost.

## 7. Making Changes on a Development Branch

Once you have created and switched to a development branch, you can begin modifying project files.

For this exercise, create a Markdown file in the repository root named:

`branch-exercise.md`

Add the following content:

```markdown
# Branch Exercise

This file demonstrates branch-based development.

The changes in this file are being developed
on a separate Git branch.
```

Save the file.

Now examine the repository status:

```bash
git status
```

Git should identify `branch-exercise.md` as an untracked file.

### 7.1 Understanding Git's Working Areas

Git uses several areas to manage changes.

| Area              | Description                                              |
|-------------------|----------------------------------------------------------|
| Working directory | Contains the files you are currently modifying.          |
| Staging area      | Contains changes selected for the next commit.           |
| Local repository  | Contains committed project history.                      |
| Remote repository | Contains the version of the repository hosted on GitHub. |

The general process is:

```text
Working Directory
       |
       | git add
       v
  Staging Area
       |
       | git commit
       v
 Local Repository
       |
       | git push
       v
 Remote Repository
```

Understanding these areas is important because Git does not automatically include every modified file in a commit.

## 8. Staging and Committing Changes

A commit records a snapshot of selected changes in the repository.

Before creating a commit, you must stage the changes you want to include.

### 8.1 Stage the File

Execute:

```bash
git add branch-exercise.md
```

This command adds the file to the staging area.

To stage all changes in the current directory and its subdirectories, you can use:

```bash
git add .
```

For this exercise, stage only the file you created.

### 8.2 Review the Staged Changes

Execute:

```bash
git status
```

The file should now appear under changes to be committed.

You can also examine the staged changes using:

```bash
git diff --staged
```

This command displays the differences that will be included in the next commit.

### 8.3 Create a Commit

Create a commit using:

```bash
git commit -m "Add branch exercise"
```

The `-m` option supplies the commit message directly.

Commit messages should describe the changes being recorded.

Good commit messages are:

- Concise.
- Descriptive.
- Written in a consistent style.
- Focused on the changes included in the commit.

| Commit Message               | Description                                          |
|------------------------------|------------------------------------------------------|
| `Add customer API interface` | Introduces an interface for customer API operations. |
| `Fix customer validation`    | Corrects customer input validation.                  |
| `Add API documentation`      | Adds documentation for API endpoints.                |
| `Update repository README`   | Changes the project README.                          |

Avoid vague messages such as `changes`, `updates`, or `stuff`.

## 9. Examining Commit History

Git maintains a history of commits in the repository.

To display the commit history, execute:

```bash
git log
```

For a shorter history display, execute:

```bash
git log --oneline
```

To view the history of all branches, execute:

```bash
git log --oneline --all --graph --decorate
```

This format is useful for understanding how branches and commits relate to one another.

### 9.1 Understanding Commit Identifiers

Each commit receives a unique identifier based on its contents and parent history.

Git uses these identifiers to locate and reference individual commits.

You will encounter commit identifiers when reviewing pull requests, examining repository history, and troubleshooting development problems.

## 10. Pushing a Development Branch to GitHub

At this point, your development branch exists locally and contains a commit.

However, the branch has not yet been published to GitHub.

To make the branch available remotely, push it to GitHub.

Execute:

```bash
git push -u origin module-02-git-and-github
```

This command performs two important operations:

| Component                  | Purpose                                               |
|----------------------------|-------------------------------------------------------|
| `git push`                 | Sends local commits to a remote repository.           |
| `origin`                   | Identifies the remote repository.                     |
| `module-02-git-and-github` | Identifies the branch being pushed.                   |
| `-u`                       | Establishes the upstream relationship for the branch. |

After the first push, Git remembers the upstream relationship.

For subsequent pushes, you can generally use:

```bash
git push
```

### 10.1 Verify the Remote Branch

Open your GitHub repository in a web browser.

Use the branch selector to locate:

`module-02-git-and-github`

Select the branch and confirm that `branch-exercise.md` appears in the repository.

Your local development branch is now published on GitHub.

### 10.2 Understanding Upstream Branches

An upstream branch identifies the remote branch associated with a local branch.

For example:

```text
Local:
module-02-git-and-github

Remote:
origin/module-02-git-and-github
```

The upstream relationship allows Git to determine where to send commits when you execute `git push` and where to retrieve changes when you execute `git pull`.

To inspect the upstream configuration, execute:

```bash
git branch -vv
```

This command displays local branches and their associated upstream branches, when configured.

## 11. Understanding Pull-Request Prerequisites

A pull request is a proposal to integrate changes from one branch into another branch.

In this course, development branches will be merged into `main` through pull requests.

A pull request is not created directly from an uncommitted local working directory. The changes must first be committed and pushed to GitHub.

Before creating a pull request, the following prerequisites must be satisfied.

### 11.1 Required Prerequisites

| Prerequisite           | Requirement                                                                                     |
|------------------------|-------------------------------------------------------------------------------------------------|
| Development branch     | A separate development branch must exist.                                                       |
| Correct source branch  | All changes must be committed to the development branch, not `main`.                            |
| Local commits          | All intended changes must be committed locally.                                                 |
| Successful push        | The development branch and its commits must be pushed to GitHub.                                |
| Upstream configuration | The local development branch should track its corresponding remote branch.                      |
| Working tree           | All intended changes must be committed; no uncommitted work should be unintentionally excluded. |
| Testing                | Required tests must execute successfully.                                                       |
| Code quality           | Changes must satisfy the applicable course requirements and coding standards.                   |
| Target branch          | The pull request must target `main`, unless the instructor specifies otherwise.                 |

### 11.2 Verify the Development Branch

Before creating a pull request, confirm that you are working on the correct branch.

Execute:

```bash
git branch
```

The active branch should be the development branch containing your changes.

For example:

```text
* module-02-git-and-github
  main
```

### 11.3 Verify the Working Tree

Execute:

```bash
git status
```

Confirm that all intended changes have been committed.

A clean working tree is recommended before submitting a pull request. It helps ensure that the submitted work is complete and that no uncommitted changes are accidentally left out.

### 11.4 Verify the Commits

Execute:

```bash
git log --oneline main..HEAD
```

This command displays commits on the current branch that are not present in the local `main` branch.

Review the output to confirm that the intended commits are included.

### 11.5 Verify the Remote Branch

Execute:

```bash
git branch -vv
```

Confirm that the development branch has an upstream relationship with its corresponding remote branch.

Then execute:

```bash
git push
```

This ensures that any outstanding local commits are sent to GitHub.

### 11.6 Verify Tests and Acceptance Criteria

Before requesting review, execute the tests required for the development task.

Throughout this course, students will receive tests and implementation requirements. A development task is not ready for review until its required tests pass.

The pull request should represent a complete, testable unit of work.

### 11.7 Pull-Request Readiness Checklist

Before creating a pull request, confirm the following:

- [ ] I am working on the correct development branch.
- [ ] All intended changes have been committed.
- [ ] My commit messages describe the changes.
- [ ] The required tests pass.
- [ ] The working tree has no unintended uncommitted changes.
- [ ] My development branch has been pushed to GitHub.
- [ ] I have reviewed the commits included in the branch.
- [ ] The pull request will target `main`.

The next lesson will explain how to create, review, update, and merge the pull request.

## 12. Understanding the Course Branch Workflow

The course uses development branches to isolate individual areas of work.

For example, when developing the customer API, you might create:

```bash
git switch main
git pull origin main
git switch -c feature/customer-api
```

You would then implement the required functionality, run the supplied tests, and commit your changes.

When development is complete, you would push the branch and create a pull request.

### 12.1 One Branch per Development Task

Create a separate branch for each meaningful development task.

| Development Task           | Branch                        |
|----------------------------|-------------------------------|
| Implement customer API     | `feature/customer-api`        |
| Implement product API      | `feature/product-api`         |
| Add customer validation    | `feature/customer-validation` |
| Correct product API errors | `fix/product-errors`          |
| Add customer API tests     | `test/customer-api`           |

This approach makes it easier to understand the purpose of individual branches and review their changes independently.

### 12.2 Keep Development Branches Focused

A development branch should contain changes related to a specific task.

Avoid combining unrelated features and corrections into a single branch.

Focused branches make pull requests easier to review and reduce the likelihood of conflicts when integrating changes.

## 13. Lesson Exercise

Complete the following activities to demonstrate your understanding of branch-based development.

### Exercise A: Create a Development Branch

From your local repository:

1. Switch to `main`.
2. Pull the latest changes from GitHub.
3. Create a branch named `module-02-git-and-github`.
4. Confirm that the new branch is active.

Use:

```bash
git switch main
git pull origin main
git switch -c module-02-git-and-github
```

### Exercise B: Create a File

Create a file named `branch-exercise.md`.

Add a short Markdown description explaining that the file demonstrates branch-based development.

### Exercise C: Stage and Commit

Stage the file and create a commit.

Use an appropriate commit message.

### Exercise D: Examine Commit History

Execute:

```bash
git log --oneline
```

Identify the commit you just created.

### Exercise E: Push the Development Branch

Push the development branch to GitHub.

Use:

```bash
git push -u origin module-02-git-and-github
```

Confirm that the branch appears in your GitHub repository.

### Exercise F: Examine Branch Information

Execute:

```bash
git branch -a
git branch -vv
```

Identify:

- Your local `main` branch.
- Your local development branch.
- The remote-tracking development branch.
- The upstream relationship associated with your development branch.

### Exercise G: Evaluate Pull-Request Readiness

Use the pull-request readiness checklist in Section 11.

Determine whether your development branch satisfies all prerequisites for a pull request.

You will create the actual pull request in the next lesson.

### Exercise H: Answer the Review Questions

1. What is a Git branch?
2. Why should development work take place on separate branches?
3. What is the purpose of the `main` branch?
4. What does `git switch -c` do?
5. What is the difference between a working directory and a staging area?
6. What does `git commit` do?
7. What is the purpose of a commit message?
8. What does `git push` do?
9. What is an upstream branch?
10. Why should development branches focus on individual tasks?
11. Why must a development branch be pushed before creating a pull request?
12. Why should required tests pass before requesting a review?
13. What is the difference between a local development branch and its remote-tracking branch?

## 14. Lesson Completion Criteria

This lesson is complete when you can demonstrate that:

- You understand the purpose of Git branches.
- You can identify the primary `main` branch.
- You can create and switch between development branches.
- You can follow the course branch-naming conventions.
- You can create and modify project files on a development branch.
- You can stage and commit changes.
- You can inspect commit history.
- You can push a development branch to GitHub.
- You understand the relationship between local and remote branches.
- You can identify an upstream branch.
- You understand the prerequisites for creating a pull request.

Your repository should contain the following branches:

| Branch                     | Location         |
|----------------------------|------------------|
| `main`                     | Local and remote |
| `module-02-git-and-github` | Local and remote |

The `branch-exercise.md` file should exist on the development branch.

Do not merge the development branch into `main` yet. The pull request and merging process will be covered in the next lesson.

## Next Lesson

The next lesson covers pull requests.

You will learn how to create a pull request targeting `main`, review proposed changes, respond to review feedback, and merge approved changes into the primary branch.

| [← Previous: Lesson 05](05-creating-a-local-repository.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-pull-requests.md) |
|:-----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------:|
