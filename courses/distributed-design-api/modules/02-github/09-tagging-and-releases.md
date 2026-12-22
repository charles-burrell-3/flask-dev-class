| [← Previous: Lesson 08](08-branch-protection-and-repository-rulesets.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 10 →](10-review.md) |
|:-------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 02: Git and GitHub
## Lesson 09: Tagging and Releases

## 1. Introduction

Throughout this module, you have learned how to use Git and GitHub to manage source code, organize development work, and collaborate through pull requests.

You have also learned how to protect the `main` branch so that changes must follow an established review process.

This lesson introduces **Git tags**. Tags provide a way to identify specific commits in a repository's history. They are commonly used to mark software releases, completed development milestones, and important project versions.

Unlike branches, which continue to move forward as new commits are added, tags normally identify a specific commit and remain associated with it.

Throughout this course, annotated tags will be used to identify completed modules and important project milestones.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of Git tags.
- Describe the difference between branches and tags.
- Distinguish between lightweight and annotated tags.
- Create an annotated tag.
- Associate a tag with a specific commit.
- View existing tags.
- Push tags to a remote repository.
- Delete local and remote tags.
- Explain the relationship between Git tags and GitHub releases.
- Apply a consistent tagging convention to course milestones.

## 3. Understanding Git Tags

A Git tag is a reference to a specific commit in a repository.

Tags are commonly used to identify:

- Software releases.
- Completed development milestones.
- Stable versions of an application.
- Important project checkpoints.
- Completed course modules.

For example, suppose a project has reached its first completed version. You might create a tag named:

`v1.0.0`

This tag identifies the commit representing that version of the project.

If additional development occurs afterward, the tag continues to identify the original commit.

### 3.1 Tags and Branches

Tags and branches both reference commits, but they serve different purposes.

| Feature                 | Branch                                               | Tag                                                   |
|-------------------------|------------------------------------------------------|-------------------------------------------------------|
| Purpose                 | Represents an ongoing line of development.           | Identifies a specific commit.                         |
| Movement                | Advances as new commits are added.                   | Normally remains associated with its original commit. |
| Typical use             | Feature development, maintenance, and collaboration. | Releases and milestones.                              |
| Can receive new commits | Yes, by committing while on the branch.              | No, tags do not function as development branches.     |
| Example                 | `main`, `feature/customer-api`                       | `v1.0.0`, `module-02-complete`                        |

A branch is used to organize ongoing development. A tag identifies a particular point in the repository's history.

### 3.2 Lightweight Tags

A lightweight tag is a simple reference to a commit.

It does not contain additional tag metadata such as a tagger identity, date, or message.

For example:

```bash
git tag v1.0.0
```

This creates a lightweight tag for the current commit.

Lightweight tags are useful for temporary references, but they do not provide the additional information associated with annotated tags.

### 3.3 Annotated Tags

An annotated tag is a Git object containing additional information about the tag.

It includes:

- Tag name.
- Tagger identity.
- Tag creation date.
- A descriptive message.
- The commit being identified.

Annotated tags are generally preferred for releases and important project milestones because they provide more information about why the tag was created.

The course will use annotated tags.

## 4. Creating Annotated Tags

Annotated tags are created with the `git tag -a` command.

The general syntax is:

```bash
git tag -a TAG_NAME -m "TAG MESSAGE"
```

For example:

```bash
git tag -a v1.0.0 -m "Initial project release"
```

This creates an annotated tag named `v1.0.0` pointing to the current commit.

The message should describe the purpose of the tag.

### 4.1 Tagging the Current Commit

By default, Git associates the new tag with the current commit.

Before creating a tag, verify that you are on the correct branch and that the commit you want to identify is the current commit.

Check the current branch:

```bash
git branch
```

Review the latest commits:

```bash
git log --oneline -5
```

Create the annotated tag:

```bash
git tag -a module-02-complete -m "Complete Module 02: Git and GitHub"
```

The tag now identifies the current commit.

### 4.2 Tagging a Specific Commit

You can also create a tag for a commit other than the current one.

First, identify the commit:

```bash
git log --oneline
```

Then create the tag using the commit hash:

```bash
git tag -a v1.0.0 COMMIT_HASH -m "Initial project release"
```

Replace `COMMIT_HASH` with the actual commit identifier.

This is useful when you need to identify a previously completed milestone.

## 5. Viewing Tags

Git provides several commands for viewing tags.

### 5.1 List All Tags

Use:

```bash
git tag
```

This displays the tags in the local repository.

### 5.2 Display Tag Information

To display the information associated with an annotated tag:

```bash
git show module-02-complete
```

Git displays information about the tag and the commit it identifies.

### 5.3 List Tags Matching a Pattern

You can filter tags using a pattern.

For example:

```bash
git tag -l "module-*"
```

This displays tags whose names begin with `module-`.

### 5.4 Inspect the Commit Associated with a Tag

To display the commit identified by a tag:

```bash
git rev-parse module-02-complete
```

This returns the commit hash associated with the tag.

## 6. Pushing Tags to GitHub

Creating a tag locally does not automatically make it available on GitHub.

Tags must be pushed to the remote repository.

### 6.1 Push a Specific Tag

Use:

```bash
git push origin module-02-complete
```

This pushes the specified tag to the remote repository named `origin`.

### 6.2 Push All Tags

You can push all local tags using:

```bash
git push origin --tags
```

This sends local tags that are not already present on the remote repository.

For this course, prefer pushing individual tags so that you explicitly control which milestones are published.

### 6.3 Verify Tags on GitHub

After pushing a tag:

1. Open the `distributed-design-go-course` repository on GitHub.
2. Navigate to the repository's tag or release information.
3. Locate the tag you created.
4. Verify that its name and associated commit are correct.

The tag should now be available to other users who access the repository.

## 7. Tagging Convention for the Course

Consistent tag names make it easier to identify completed work.

The course will use the following naming convention for module completion:

`module-NN-complete`

Where `NN` is the two-digit module number.

Examples:

| Module    | Tag                  |
|-----------|----------------------|
| Module 01 | `module-01-complete` |
| Module 02 | `module-02-complete` |
| Module 03 | `module-03-complete` |
| Module 04 | `module-04-complete` |

Each tag should have an annotated message describing the completed module.

For example:

```bash
git tag -a module-02-complete -m "Complete Module 02: Git and GitHub"
```

This convention provides a consistent way to identify completed course milestones.

### 7.1 When to Create a Module Tag

A module tag should be created after:

1. All required lessons have been completed.
2. Required exercises have been completed.
3. `CHANGELOG.md` has been updated with a summary of changes for the tag and committed to the development branch.
4. Changes have been committed to the development branch.
4. The development branch has been pushed.
5. A pull request has been created and reviewed.
6. The pull request has been merged into `main`.
7. The local `main` branch has been updated.

The tag should identify the completed state of the module on `main`.

Do not create a completion tag while the module's work is still on an unmerged development branch.

### 7.2 Tagging the Correct Commit

Before creating a module completion tag, switch to `main` and pull the latest changes:

```bash
git switch main
git pull origin main
```

Verify the latest commit:

```bash
git log -1 --oneline
```

Create the annotated tag:

```bash
git tag -a module-02-complete -m "Complete Module 02: Git and GitHub"
```

Push the tag:

```bash
git push origin module-02-complete
```

This ensures that the tag identifies the completed module state on `main`.

## 8. GitHub Releases

Git tags and GitHub releases are related, but they are not the same thing.

A Git tag identifies a commit in the repository.

A GitHub release is a GitHub feature that provides additional information and distribution options associated with a tag.

Releases are commonly used to publish software versions.

A release can include:

- A version number.
- Release notes.
- A description of changes.
- Downloadable files.
- Build artifacts.
- Information about bug fixes and new features.

### 8.1 Creating a GitHub Release

To create a release:

1. Open the repository on GitHub.
2. Navigate to the **Releases** section.
3. Select **Draft a new release**.
4. Select an existing tag or create a new tag.
5. Enter a release title.
6. Add release notes.
7. Review the release information.
8. Publish the release.

For example:

| Field         | Example                                                   |
|---------------|-----------------------------------------------------------|
| Tag           | `v1.0.0`                                                  |
| Release title | Initial Project Release                                   |
| Description   | Initial completed version of the distributed application. |

### 8.2 Release Notes

Release notes describe the changes included in a particular version.

Useful release notes identify:

- New functionality.
- Changes to existing functionality.
- Bug fixes.
- Known limitations.
- Important configuration changes.

For larger software projects, release notes help users understand what changed between versions.

Module completion tags in this course do not require a GitHub release unless the instructor requests one.

## 9. Deleting Tags

Tags can be deleted locally and remotely.

Deleting a tag should be done carefully because other developers may already depend on it.

### 9.1 Delete a Local Tag

Use:

```bash
git tag -d module-02-complete
```

This deletes the local tag.

### 9.2 Delete a Remote Tag

Use:

```bash
git push origin --delete module-02-complete
```

This deletes the tag from the remote repository.

### 9.3 Important Considerations

Deleting a tag does not delete the commit it identifies.

It only removes the tag reference.

Before deleting a published tag, consider whether other developers or systems may already be using it.

For course completion tags, do not delete or replace tags unless instructed to do so.

## 10. Tagging Best Practices

Follow these practices when creating and managing tags.

| Practice                          | Explanation                                                              |
|-----------------------------------|--------------------------------------------------------------------------|
| Use annotated tags for milestones | Annotated tags include metadata and a descriptive message.               |
| Use consistent names              | Follow the project's tagging convention.                                 |
| Tag completed work                | Create milestone tags only after the work has been completed and merged. |
| Tag the correct commit            | Verify that the tag identifies the intended commit.                      |
| Use descriptive messages          | Explain what the tag represents.                                         |
| Push tags to GitHub               | Publish tags so that other contributors can access them.                 |
| Avoid changing published tags     | Treat milestone and release tags as permanent references.                |
| Review tags before release        | Confirm that the tag identifies the correct version.                     |

## 11. Lesson Exercise

### Exercise A: Review Existing Tags

In your local repository:

1. List the existing tags.
2. Determine whether any tags already exist.
3. Identify the command used to display annotated tag information.
4. Review the commit history.

Use:

```bash
git tag
git log --oneline
```

### Exercise B: Create an Annotated Tag

After completing the Module 02 work and merging it into `main`:

1. Switch to `main`.
2. Pull the latest changes.
3. Review the latest commit.
4. Create an annotated tag named `module-02-complete`.
5. Include a descriptive tag message.

Use:

```bash
git switch main
git pull origin main
git log -1 --oneline
git tag -a module-02-complete -m "Complete Module 02: Git and GitHub"
```

### Exercise C: Verify and Push the Tag

1. Display the tag list.
2. Inspect the annotated tag.
3. Push the tag to GitHub.
4. Verify that it appears in the remote repository.

Use:

```bash
git tag
git show module-02-complete
git push origin module-02-complete
```

### Exercise D: Understand GitHub Releases

Explore the Releases section of your repository.

Identify:

- Where releases are displayed.
- How a release is associated with a tag.
- Where release notes are entered.
- How downloadable release artifacts can be attached.

You do not need to publish a release for this exercise.

### Exercise E: Review Tag Management

Answer the following questions:

1. What is the difference between a branch and a tag?
2. What is the difference between a lightweight tag and an annotated tag?
3. Why are annotated tags preferred for important milestones?
4. Does creating a tag locally automatically publish it to GitHub?
5. Why should module completion tags identify commits on `main`?
6. What is the difference between a Git tag and a GitHub release?
7. What happens when a tag is deleted?

## 12. Lesson Completion Criteria

You have completed this lesson when you can:

- Explain the purpose of Git tags.
- Describe the difference between branches and tags.
- Distinguish between lightweight and annotated tags.
- Create an annotated tag.
- Tag the current commit.
- Tag a specific commit.
- List and inspect existing tags.
- Push an individual tag to GitHub.
- Explain how GitHub releases relate to Git tags.
- Delete local and remote tags.
- Apply the course's module tagging convention.

## 13. Next Lesson

The next lesson is the **Module 02 Review**.

You will review the Git and GitHub concepts covered throughout the module and complete the required repository workflow. This includes committing work to a development branch, submitting and merging a pull request, updating your local `main` branch, creating an annotated module completion tag, and deleting the completed development branch.

| [← Previous: Lesson 08](08-branch-protection-and-repository-rulesets.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 10 →](10-review.md) |
|:-------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
