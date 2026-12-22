| [← Previous: Lesson 06](06-branch-based-development.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-branch-protection-and-repository-rulesets.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 07: Pull Requests

## 1. Introduction

In the previous lesson, you learned how to use Git branches to develop changes without modifying the `main` branch directly. You created a development branch, made changes, committed those changes, and pushed your branch to GitHub.

This lesson introduces **pull requests**, which provide a structured way to propose changes to a repository, review those changes, and merge them into another branch.

Pull requests are an important part of collaborative software development. They allow developers to review code before it becomes part of the main codebase, discuss potential improvements, identify problems, and verify that changes meet project requirements.

Throughout this course, pull requests will be the required method for integrating development work into the `main` branch.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of a pull request.
- Identify the source and target branches of a pull request.
- Create a pull request using GitHub.
- Write a meaningful pull request title and description.
- Review the changes included in a pull request.
- Understand the role of reviewers and automated checks.
- Respond to review comments and requested changes.
- Merge an approved pull request.
- Verify that merged changes are present in the `main` branch.
- Synchronize your local repository after a pull request is merged.

## 3. What Is a Pull Request?

A pull request (PR) is a request to integrate changes from one branch into another branch.

In a typical development workflow, a developer creates a development branch from `main`, makes changes, commits those changes, and pushes the branch to GitHub.

The developer then creates a pull request asking that the changes be merged into `main`.

The pull request provides a place for other developers to:

- Review the proposed changes.
- Examine the differences between branches.
- Ask questions and provide feedback.
- Identify potential problems.
- Verify that automated tests pass.
- Approve or request changes before merging.

A pull request does not automatically merge changes. It creates an opportunity to review and approve them before integration.

### 3.1 Source and Target Branches

Every pull request has two important branches:

| Branch        | Description                                       |
|---------------|---------------------------------------------------|
| Source branch | The branch containing the changes being proposed. |
| Target branch | The branch that will receive the changes.         |

For this course, the normal configuration will be:

| Setting       | Value                   |
|---------------|-------------------------|
| Source branch | Your development branch |
| Target branch | `main`                  |

For example, suppose you created a development branch named:

`module-02-git-and-github`

You made several commits and pushed the branch to GitHub. You can now create a pull request with the following configuration:

- **Source:** `module-02-git-and-github`
- **Target:** `main`

This requests that GitHub integrate the changes from your development branch into `main`.

### 3.2 Pull Requests and the Course Workflow

The required development workflow is:

1. Start from the latest version of `main`.
2. Create a development branch.
3. Make changes on the development branch.
4. Commit your changes.
5. Push the development branch to GitHub.
6. Create a pull request targeting `main`.
7. Review the proposed changes.
8. Address any requested changes.
9. Obtain the required approval.
10. Merge the pull request.
11. Update your local `main` branch.
12. Delete the development branch when it is no longer needed.

**Important:** Do not push development changes directly to `main`. All development changes must be submitted through pull requests, even if repository settings have not yet been configured to enforce this requirement.

## 4. Prerequisites for Creating a Pull Request

Before creating a pull request, verify that the development work is ready for review.

The previous lesson introduced these requirements. They are repeated here as a reference.

| Prerequisite                  | Description                                                           |
|-------------------------------|-----------------------------------------------------------------------|
| Development branch exists     | You have created a branch specifically for your work.                 |
| Correct source branch         | Your changes are on the development branch, not `main`.               |
| Changes are committed         | All intended changes have been committed locally.                     |
| Branch is pushed              | Your development branch has been pushed to GitHub.                    |
| Working directory is reviewed | You have checked for unintended uncommitted changes.                  |
| Tests pass                    | Any tests applicable to your changes have been executed successfully. |
| Requirements are satisfied    | Your work meets the applicable lesson or assignment requirements.     |
| Target branch is identified   | You know which branch should receive your changes, normally `main`.   |

You can use the following commands to review your local repository before creating a pull request:

Check the current branch:

```bash
git branch
```

Check the working directory:

```bash
git status
```

Review commits that are on your current branch but not on `main`:

```bash
git log --oneline main..HEAD
```

Verify that your development branch has been pushed:

```bash
git branch -vv
```

If your branch is not up to date on GitHub, push it before continuing:

```bash
git push
```

## 5. Creating a Pull Request

Pull requests are created through the GitHub web interface.

### 5.1 Open Your Repository

1. Sign in to your GitHub account.
2. Navigate to the `distributed-design-go-course` repository.
3. Select the **Pull requests** tab.
4. Select **New pull request**.

GitHub will display a page where you can select the branches to compare.

### 5.2 Select the Branches

Select the appropriate source and target branches.

For the Module 02 exercise, use:

| Field   | Branch                     |
|---------|----------------------------|
| Base    | `main`                     |
| Compare | `module-02-git-and-github` |

The base branch is the target branch. The compare branch is the source branch.

GitHub will display a comparison of the changes that would be included in the pull request.

Before continuing, verify that:

- The base branch is `main`.
- The compare branch is your development branch.
- The changes shown are the changes you intend to submit.

If the comparison is incorrect, do not create the pull request until you have selected the correct branches.

### 5.3 Review the Changes

GitHub provides a comparison of the source and target branches.

Review the displayed changes before creating the pull request.

Pay attention to:

- Files that were added.
- Files that were modified.
- Files that were deleted.
- Unexpected changes.
- Formatting problems.
- Accidental additions of temporary or generated files.
- Sensitive information such as passwords, API keys, and access tokens.

The pull request should contain only the changes related to the work being submitted.

### 5.4 Write a Pull Request Title

The title should clearly describe the purpose of the proposed changes.

Avoid vague titles such as:

- Updates
- Changes
- Assignment
- Finished

Prefer descriptive titles such as:

- Complete Module 02 Git and GitHub exercises
- Add initial repository documentation
- Implement customer API endpoints
- Add unit tests for product service

A good title allows reviewers to understand the purpose of the pull request without first examining every changed file.

### 5.5 Write a Pull Request Description

The description should explain what was changed and why.

A useful pull request description includes:

| Section      | Purpose                                                          |
|--------------|------------------------------------------------------------------|
| Summary      | Briefly describe the work completed.                             |
| Changes      | Identify the important files or functionality added or modified. |
| Testing      | Describe the tests performed and their results.                  |
| Requirements | Identify the lesson or assignment requirements addressed.        |
| Notes        | Mention anything reviewers should pay particular attention to.   |

For example:

```markdown
## Summary

Completed the Module 02 Git and GitHub exercises.

## Changes

- Added the required branch exercise file.
- Committed the changes to the module development branch.
- Pushed the development branch to GitHub.

## Testing

- Verified the repository status.
- Confirmed the expected file is present.
- Reviewed the commits included in this pull request.

## Requirements

Completes the branch-based development exercise
for Module 02.
```

The description should provide enough information for someone else to understand and review your work.

### 5.6 Create the Pull Request

After reviewing the branches, changes, title, and description:

1. Select **Create pull request**.
2. Wait for GitHub to create the pull request.
3. Review the resulting pull request page.
4. Confirm that the pull request has the correct source and target branches.

The pull request is now available for review.

## 6. Understanding the Pull Request Interface

GitHub provides several areas for working with a pull request.

| Area          | Purpose                                                              |
|---------------|----------------------------------------------------------------------|
| Conversation  | Displays the description, comments, discussion, and review activity. |
| Commits       | Lists the commits included in the pull request.                      |
| Checks        | Displays automated checks and their results.                         |
| Files changed | Displays the differences between the source and target branches.     |
| Reviewers     | Identifies people requested to review the changes.                   |
| Labels        | Categorizes the pull request.                                        |
| Assignees     | Identifies the person responsible for the pull request.              |

You should become familiar with these areas because they will be used throughout the course.

### 6.1 Conversation

The Conversation tab is the main discussion area for the pull request.

It contains:

- The pull request description.
- Comments from reviewers.
- Review summaries.
- Notifications about changes.
- Information about the merge.

Use this area to communicate with reviewers and respond to questions.

### 6.2 Commits

The Commits tab displays the commits included in the pull request.

Reviewers can use this information to understand how the work was developed and identify individual changes.

Commit messages should be descriptive and should communicate the purpose of each change.

### 6.3 Files Changed

The Files changed tab displays the differences between the source branch and the target branch.

This is one of the most important areas of a pull request.

Reviewers use it to examine the actual changes being proposed.

GitHub displays additions and deletions so that reviewers can identify what has changed.

### 6.4 Checks

The Checks tab displays the results of automated processes associated with the pull request.

Depending on repository configuration, these may include:

- Automated tests.
- Code formatting checks.
- Static analysis.
- Build verification.
- Security checks.

Not every repository will have automated checks configured.

As the course progresses, automated tests and other validation processes will become increasingly important.

## 7. Reviewing a Pull Request

Code review is an important part of collaborative development.

A review allows another developer to examine proposed changes before they become part of the main codebase.

The purpose of a review is not simply to find mistakes. It is also an opportunity to improve code quality, maintain consistency, identify design problems, and share knowledge.

### 7.1 What Reviewers Should Examine

Reviewers should consider the following:

| Review Area     | Questions                                           |
|-----------------|-----------------------------------------------------|
| Requirements    | Does the change satisfy the requested requirements? |
| Correctness     | Does the implementation behave as expected?         |
| Readability     | Is the code understandable?                         |
| Maintainability | Will the code be easy to modify later?              |
| Testing         | Are appropriate tests included and passing?         |
| Security        | Does the change introduce security risks?           |
| Scope           | Are all changes relevant to the pull request?       |
| Documentation   | Is necessary documentation included or updated?     |

The specific review criteria will vary depending on the type of work being submitted.

For example, a change to an API endpoint may require reviewers to examine request validation, response formats, error handling, and tests.

### 7.2 Adding Review Comments

Reviewers can add comments to individual lines of code in the Files changed tab.

Comments should be:

- Specific.
- Constructive.
- Relevant to the proposed change.
- Clear about the problem or suggested improvement.

A useful review comment explains why a change should be considered rather than simply stating that something is wrong.

### 7.3 Submitting a Review

GitHub provides several review options.

| Review Option   | Description                                                          |
|-----------------|----------------------------------------------------------------------|
| Comment         | Submit comments without formally approving or rejecting the changes. |
| Approve         | Indicate that the proposed changes are acceptable.                   |
| Request changes | Indicate that changes are required before approval.                  |

If a reviewer requests changes, the author should address the feedback before the pull request is merged.

## 8. Responding to Review Feedback

The author of a pull request is responsible for addressing review feedback.

When changes are requested:

1. Read the review comments.
2. Determine what needs to be changed.
3. Switch to the local development branch.
4. Make the required changes.
5. Run applicable tests.
6. Commit the changes.
7. Push the updated branch to GitHub.
8. Respond to the reviewer when appropriate.

For example, to switch to the development branch:

```bash
git switch module-02-git-and-github
```

After making the requested changes:

```bash
git add .
git commit -m "Address pull request feedback"
git push
```

The existing pull request will automatically include the new commits because it tracks the source branch.

You do not need to create another pull request.

### 8.1 Responding to Comments

When responding to review comments:

- Explain what you changed.
- Ask questions if feedback is unclear.
- Identify comments that have been addressed.
- Avoid dismissing feedback without explanation.

Review discussions should remain professional and focused on improving the proposed changes.

## 9. Merging a Pull Request

A pull request can be merged after the required reviews and checks have been completed.

Before merging, verify:

- The pull request targets `main`.
- The changes have been reviewed.
- Required approvals have been obtained.
- Requested changes have been addressed.
- Required automated checks have passed.
- The pull request contains only the intended changes.

### 9.1 Merge Options

GitHub provides several methods for merging pull requests.

| Merge Method          | Description                                                                  |
|-----------------------|------------------------------------------------------------------------------|
| Create a merge commit | Combines the branches and preserves the development branch's commit history. |
| Squash and merge      | Combines the changes into a single commit on the target branch.              |
| Rebase and merge      | Replays the commits onto the target branch without creating a merge commit.  |

Each method has different effects on the repository's commit history.

The course will use the merge method specified by the instructor or repository configuration. Do not select a different method simply because it is available.

### 9.2 Merge the Pull Request

When the pull request is ready to merge:

1. Navigate to the Conversation tab.
2. Review the approval and check status.
3. Select the appropriate merge option.
4. Confirm the merge if prompted.
5. Wait for GitHub to complete the operation.

After the merge is successful, GitHub will indicate that the pull request has been merged.

The changes are now part of the target branch.

### 9.3 Verify the Merge

After merging, verify that the pull request has been completed successfully.

Confirm that:

- GitHub identifies the pull request as merged.
- The pull request targets `main`.
- The expected commits or changes are present in the target branch.

Do not assume that a pull request has been merged simply because it was approved. Approval and merging are separate operations.

## 10. Updating Your Local Repository

After a pull request is merged, your local `main` branch must be synchronized with the remote repository.

First, switch to `main`:

```bash
git switch main
```

Pull the latest changes:

```bash
git pull origin main
```

Your local `main` branch should now contain the changes merged through the pull request.

You can verify the updated commit history:

```bash
git log --oneline
```

You can also check the repository status:

```bash
git status
```

The working directory should be clean unless you have other local changes.

### 10.1 Delete the Development Branch

Once the pull request has been merged and the local repository has been updated, the development branch is no longer needed for this work.

Delete the local development branch:

```bash
git branch -d module-02-git-and-github
```

Delete the remote development branch:

```bash
git push origin --delete module-02-git-and-github
```

The branch may also be deleted using GitHub's pull request interface after the merge.

**Important:** Only delete a development branch after confirming that its changes have been merged and that you no longer need the branch.

## 11. Pull Request Best Practices

Follow these practices when creating and reviewing pull requests throughout the course.

| Practice                   | Explanation                                                                    |
|----------------------------|--------------------------------------------------------------------------------|
| Keep pull requests focused | Each pull request should address a specific task or related group of changes.  |
| Use descriptive titles     | Make the purpose of the pull request immediately clear.                        |
| Write useful descriptions  | Explain the changes and how they were tested.                                  |
| Review before submitting   | Examine the proposed changes before requesting review.                         |
| Test your changes          | Run applicable tests before submitting a pull request.                         |
| Respond to feedback        | Address review comments and requested changes professionally.                  |
| Avoid unrelated changes    | Do not include unrelated files or modifications.                               |
| Keep `main` protected      | Integrate development changes through pull requests rather than direct pushes. |
| Verify merges              | Confirm that the pull request was successfully merged.                         |
| Clean up branches          | Delete development branches when they are no longer needed.                    |

## 12. Lesson Exercise

### Exercise A: Prepare Your Development Branch

Use the development branch created in the previous lesson:

`module-02-git-and-github`

Verify that:

- The branch exists locally.
- Your changes have been committed.
- The branch has been pushed to GitHub.
- Your working directory has no unintended changes.

### Exercise B: Create a Pull Request

Using the GitHub web interface:

1. Open your `distributed-design-go-course` repository.
2. Navigate to Pull requests.
3. Select New pull request.
4. Set the base branch to `main`.
5. Set the compare branch to `module-02-git-and-github`.
6. Review the proposed changes.
7. Create a descriptive pull request title.
8. Write a description summarizing your work.
9. Create the pull request.

### Exercise C: Review the Pull Request

Examine the pull request interface.

Identify:

- The source branch.
- The target branch.
- The commits included.
- The files changed.
- The available review options.
- The status of any automated checks.

If another student or instructor is available, exchange pull requests and perform a review.

Otherwise, review your own pull request to become familiar with the process.

### Exercise D: Address Review Feedback

If a reviewer requests changes:

1. Identify the requested changes.
2. Update your local development branch.
3. Make the changes.
4. Commit and push them.
5. Verify that the pull request reflects the new commits.

If no changes are requested, document that the pull request was reviewed and no additional changes were necessary.

### Exercise E: Merge and Synchronize

After receiving the required approval:

1. Merge the pull request using the course-approved merge method.
2. Verify that GitHub identifies it as merged.
3. Switch to your local `main` branch.
4. Pull the latest changes from `origin`.
5. Verify that your changes are present.
6. Delete the local development branch.
7. Delete the remote development branch.

## 13. Lesson Completion Criteria

You have completed this lesson when you can:

- Explain the purpose of a pull request.
- Identify the source and target branches.
- Create a pull request targeting `main`.
- Write a meaningful pull request title and description.
- Review the commits and files included in a pull request.
- Explain the available review options.
- Address requested changes.
- Explain the available merge methods.
- Merge an approved pull request.
- Verify that the changes are present in `main`.
- Synchronize your local repository.
- Delete the completed development branch locally and remotely.

## 14. Next Lesson

The next lesson covers **Branch Protection and Repository Rulesets**.

You will learn how to configure GitHub repository rules to enforce the course's development workflow, including preventing direct pushes to `main` and requiring changes to be submitted through pull requests.

| [← Previous: Lesson 06](06-branch-based-development.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-branch-protection-and-repository-rulesets.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------------------:|
