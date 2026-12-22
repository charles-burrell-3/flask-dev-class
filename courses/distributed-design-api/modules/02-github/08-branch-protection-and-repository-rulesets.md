| [← Previous: Lesson 07](07-pull-requests.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 09 →](09-tagging-and-releases.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 08: Branch Protection and Repository Rulesets

## 1. Introduction

In the previous lessons, you learned how to use Git branches and pull requests to manage changes to a repository.

Although this workflow encourages developers to work on separate branches, it does not automatically prevent someone from pushing changes directly to `main`.

GitHub provides repository rulesets that allow repository administrators to define and enforce requirements for how branches can be modified.

In this lesson, you will create a branch ruleset that protects the `main` branch. The ruleset will require changes to be submitted through pull requests rather than pushed directly to the branch.

This is an important part of maintaining a reliable codebase. It ensures that changes are reviewed before they become part of the main development branch.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of branch protection.
- Explain the difference between branch protection rules and repository rulesets.
- Describe how GitHub rulesets control changes to branches.
- Create a repository branch ruleset.
- Configure a ruleset to protect the `main` branch.
- Require pull requests before changes can be merged.
- Configure additional protections against branch deletion and force pushes.
- Understand bypass permissions.
- Verify that a ruleset is active and configured correctly.
- Explain how branch protection supports the course development workflow.

## 3. Why Protect the Main Branch?

The `main` branch represents the primary version of the project.

It should contain changes that have been reviewed and accepted into the project rather than unfinished or unreviewed development work.

Allowing developers to push directly to `main` introduces several risks:

- Changes may be committed without review.
- Incomplete implementations may become part of the main codebase.
- Bugs may be introduced without being identified.
- Required tests may be skipped.
- Changes may conflict with work being performed by other developers.
- It may be difficult to identify when or why an unwanted change was introduced.

Branch protection reduces these risks by enforcing rules before changes can be integrated.

### 3.1 The Protected Development Workflow

The course requires all development changes to follow this workflow:

1. Start from the latest version of `main`.
2. Create a development branch.
3. Make changes on the development branch.
4. Commit changes locally.
5. Push the development branch to GitHub.
6. Create a pull request targeting `main`.
7. Review the proposed changes.
8. Address requested changes.
9. Obtain required approval.
10. Merge the pull request.

The purpose of branch protection is to make this workflow enforceable rather than relying entirely on developers remembering to follow it.

## 4. Understanding GitHub Repository Rulesets

A ruleset is a named collection of rules that controls how users can interact with selected branches or tags in a repository.

Rulesets can control operations such as:

- Creating branches.
- Updating branches.
- Deleting branches.
- Requiring pull requests.
- Requiring reviews.
- Requiring automated checks.
- Preventing force pushes.

A ruleset can target one branch, multiple branches, or branches matching a specified naming pattern.

For this course, the initial ruleset will target the `main` branch.

### 4.1 Rulesets and Branch Protection Rules

GitHub supports two approaches to protecting branches:

| Feature                 | Description                                                                                           |
|-------------------------|-------------------------------------------------------------------------------------------------------|
| Branch protection rules | An older mechanism for defining protections on branches using branch-name patterns.                   |
| Repository rulesets     | A newer mechanism that groups rules together and provides centralized management and bypass controls. |

Both approaches can enforce requirements such as pull requests and reviews.

This course will use repository rulesets for branch protection.

### 4.2 Repository Permissions

Creating or modifying a repository ruleset requires administrative access or an appropriate custom repository permission.

You should be signed in to the GitHub account that owns or administers the course repository.

If you cannot access the repository's ruleset settings, ask the repository owner or instructor to provide the necessary permissions.

### 4.3 GitHub Plan Requirements

GitHub's ruleset availability depends on the repository visibility and account plan.

At the time of writing:

| Repository Type      | Availability                                                          |
|----------------------|-----------------------------------------------------------------------|
| Public repositories  | Rulesets are available with GitHub Free.                              |
| Private repositories | Rulesets require GitHub Pro, GitHub Team, or GitHub Enterprise Cloud. |

If your repository is private and your account does not have access to repository rulesets, you may need to change the repository visibility or use an eligible GitHub plan.

Do not make a private course repository public without first reviewing its contents and confirming that it contains no private information, credentials, or other material that should not be publicly accessible.

## 5. Planning the Main Branch Ruleset

Before creating the ruleset, determine which protections should be applied.

The course will use the following configuration:

| Setting                               | Configuration                                  | Purpose                                                                 |
|---------------------------------------|------------------------------------------------|-------------------------------------------------------------------------|
| Ruleset name                          | Protect Main Branch                            | Identifies the ruleset.                                                 |
| Enforcement status                    | Active                                         | Enforces the rules immediately.                                         |
| Target branches                       | `main`                                         | Applies the rules to the main branch.                                   |
| Require a pull request before merging | Enabled                                        | Requires changes to be submitted through a pull request.                |
| Required approvals                    | One, when an independent reviewer is available | Requires review before merging.                                         |
| Restrict deletions                    | Enabled                                        | Prevents accidental deletion of `main`.                                 |
| Block force pushes                    | Enabled                                        | Prevents rewriting the protected branch's history through force pushes. |
| Bypass list                           | No routine contributor bypass                  | Prevents contributors from avoiding the required workflow.              |

The exact options available may vary depending on the GitHub plan and repository configuration.

### 5.1 Why Require Pull Requests?

The most important setting is **Require a pull request before merging**.

This setting requires changes to be associated with a pull request before they can be integrated into the protected branch.

It prevents developers from simply pushing their development commits directly to `main`.

Instead, developers must:

1. Push their changes to a development branch.
2. Create a pull request.
3. Complete the required review process.
4. Merge the pull request.

### 5.2 Why Require Reviews?

Pull request reviews provide an opportunity for another developer to examine proposed changes.

For this course, one approval is recommended when an independent reviewer, such as the instructor or another student, is available.

An author should not be expected to approve their own work.

If you are working alone and do not have an independent reviewer, do not configure a required approval count that would prevent you from completing the exercise. The instructor can establish the appropriate review requirement for the course repository.

### 5.3 Why Prevent Deletion?

The `main` branch is the primary branch of the repository.

Accidentally deleting it could disrupt development and require administrative recovery.

The ruleset should prevent ordinary contributors from deleting the branch.

### 5.4 Why Block Force Pushes?

A force push can rewrite the history of a branch.

This can remove commits from the branch's visible history and interfere with other developers' work.

Blocking force pushes helps preserve the integrity of `main`.

## 6. Creating a Repository Ruleset

You will now create the ruleset for your course repository.

### 6.1 Open Repository Settings

1. Sign in to GitHub.
2. Navigate to the `distributed-design-go-course` repository.
3. Select the **Settings** tab.
4. Locate the **Rules** section in the left navigation.
5. Select **Rulesets**.
6. Select **New ruleset**.
7. Select **New branch ruleset**.

GitHub may reorganize its settings interface over time. If the navigation labels differ, look for the repository's Rulesets settings.

### 6.2 Configure the Ruleset Name

Enter the following name:

`Protect Main Branch`

The name should clearly communicate the purpose of the ruleset.

You may also provide a description:

`Protects the main branch by requiring pull requests and preventing direct updates, deletion, and force pushes.`

### 6.3 Configure Enforcement Status

Set the enforcement status to:

`Active`

A ruleset must be active to enforce its configured requirements.

GitHub may also offer a disabled status. A disabled ruleset does not enforce its rules.

### 6.4 Configure the Target Branch

Locate the **Target branches** section.

1. Select **Add a target**.
2. Choose the option to include a branch.
3. Select the default branch or specify the branch name.
4. Confirm that the target is `main`.

The ruleset should apply to `main` only.

Do not target all branches unless you intentionally want the same restrictions applied to development branches.

### 6.5 Configure Branch Protection Rules

Locate the **Branch protections** section.

Enable the following settings where available:

| Rule                                  | Setting | Reason                                                         |
|---------------------------------------|---------|----------------------------------------------------------------|
| Require a pull request before merging | Enabled | Prevents direct integration of changes without a pull request. |
| Restrict deletions                    | Enabled | Protects the `main` branch from accidental deletion.           |
| Block force pushes                    | Enabled | Protects the commit history.                                   |

If you configure required approvals, set the required number according to the course's review policy.

Do not enable optional requirements such as signed commits or required status checks unless the instructor has configured the necessary infrastructure.

Those requirements can be introduced in later modules.

### 6.6 Configure the Bypass List

GitHub rulesets provide a bypass list that identifies users, roles, teams, or applications permitted to bypass some or all of the rules.

For the course repository, contributors should not have routine bypass permission.

Use the following guidelines:

- Do not add ordinary contributors to the bypass list.
- Do not grant students permission to bypass the pull request requirement.
- Limit administrative exceptions to repository maintainers when necessary.
- Understand that a bypass permission can allow an otherwise prohibited operation.

For this course, the intended behavior is that development changes must go through pull requests.

### 6.7 Save the Ruleset

Review the configuration before saving.

Verify the following:

| Item                     | Expected Value                |
|--------------------------|-------------------------------|
| Ruleset name             | Protect Main Branch           |
| Enforcement status       | Active                        |
| Target branch            | `main`                        |
| Pull request requirement | Enabled                       |
| Required review          | As specified by course policy |
| Restrict deletions       | Enabled                       |
| Block force pushes       | Enabled                       |
| Contributor bypass       | Not permitted                 |

Select **Create** to save the ruleset.

The ruleset should now be active.

## 7. Understanding How the Ruleset Works

Once the ruleset is active, GitHub evaluates operations against the protected branch.

Consider the following examples.

### 7.1 Attempting to Push Directly to Main

Suppose a developer is working on the `main` branch and attempts to push a new commit:

```bash
git switch main
git add .
git commit -m "Add customer API"
git push origin main
```

GitHub evaluates the push against the active ruleset.

Because the ruleset requires changes to be submitted through a pull request, the direct push should be rejected.

The developer must instead create a development branch and submit the changes through a pull request.

### 7.2 Pushing to a Development Branch

A developer can continue to push changes to a development branch:

```bash
git switch -c feature/customer-api
```

After making and committing changes:

```bash
git add .
git commit -m "Add customer API"
git push -u origin feature/customer-api
```

The development branch is not targeted by the `main` ruleset, so the normal development workflow can continue.

### 7.3 Merging a Pull Request

When a pull request is approved and meets the configured requirements, GitHub can merge it into `main`.

The merge operation is permitted because it follows the required pull request workflow.

The ruleset does not prevent changes from reaching `main`; it controls how those changes are accepted.

## 8. Verifying the Ruleset

After creating the ruleset, verify that it is configured correctly.

### 8.1 Review the Ruleset

Return to the repository's Rulesets page.

Confirm that:

- The ruleset exists.
- Its enforcement status is Active.
- It targets `main`.
- The pull request requirement is enabled.
- The additional protections are configured as intended.

You can also inspect the ruleset from the repository's branch information.

### 8.2 Understand the Expected Behavior

The following table summarizes the intended behavior.

| Operation                                     | Expected Result |
|-----------------------------------------------|-----------------|
| Push commits directly to `main`               | Rejected        |
| Push commits to a development branch          | Allowed         |
| Create a pull request targeting `main`        | Allowed         |
| Merge a pull request that satisfies the rules | Allowed         |
| Delete `main`                                 | Rejected        |
| Force push to `main`                          | Rejected        |

The actual result depends on the active ruleset, account permissions, and any configured bypass permissions.

### 8.3 Safe Testing

Do not test branch protection by making an actual direct push to the course's `main` branch.

Instead:

1. Review the active ruleset configuration.
2. Confirm that `main` is included in the target branches.
3. Confirm that the pull request requirement is enabled.
4. Confirm that contributors do not have bypass permissions.
5. Ask the instructor to verify the configuration if you do not have administrative access.

If hands-on testing of rejected pushes is required, use a separate disposable test repository rather than the course repository.

## 9. Managing Repository Rulesets

Rulesets can be modified as the project evolves.

A repository administrator can:

- Change the ruleset name.
- Change the target branches.
- Add or remove protections.
- Modify bypass permissions.
- Disable the ruleset.
- Delete the ruleset.

Changes to a ruleset can affect every contributor who works with the repository.

For this reason, ruleset modifications should be deliberate and documented.

### 9.1 Disabling a Ruleset

A ruleset can be disabled temporarily.

However, disabling the ruleset removes its protections while it is inactive.

Do not disable the course's `main` branch ruleset merely to make a direct push easier.

If a legitimate administrative change is required, use the approved process and restore the protections afterward.

### 9.2 Bypass Permissions and Administrative Responsibility

Repository administrators may have permissions that allow them to bypass protections, depending on the ruleset configuration.

Administrative access should be limited to people responsible for maintaining the repository.

Students should not be given administrative access simply to make routine development easier.

## 10. Branch Protection Best Practices

Follow these practices when protecting branches in a collaborative repository.

| Practice                     | Explanation                                                                    |
|------------------------------|--------------------------------------------------------------------------------|
| Protect the default branch   | The primary branch should not accept unreviewed development changes.           |
| Require pull requests        | Use pull requests as the standard integration mechanism.                       |
| Require appropriate reviews  | Have changes reviewed before merging when independent reviewers are available. |
| Prevent force pushes         | Preserve the history of important branches.                                    |
| Prevent accidental deletion  | Protect branches that are essential to the project.                            |
| Limit bypass permissions     | Restrict exceptions to authorized maintainers.                                 |
| Review ruleset configuration | Verify that protections remain active and target the correct branches.         |
| Document exceptions          | Record the reason for any administrative bypass or temporary change.           |

## 11. Lesson Exercise

### Exercise A: Inspect Repository Settings

Open the `distributed-design-go-course` repository.

Navigate to Settings and locate Rulesets.

Identify:

- Where repository rulesets are managed.
- Which account permissions are required to create a ruleset.
- Whether your current GitHub plan supports rulesets for the repository.

### Exercise B: Create the Main Branch Ruleset

Create a ruleset using the configuration described in this lesson.

Use:

- Ruleset name: `Protect Main Branch`
- Enforcement status: `Active`
- Target branch: `main`
- Pull request requirement: Enabled
- Restrict deletions: Enabled
- Block force pushes: Enabled
- Bypass list: No routine contributor bypass

Configure required approvals according to the instructor's review policy.

### Exercise C: Verify the Configuration

Review the completed ruleset.

Document:

- The ruleset name.
- Its enforcement status.
- The branch it protects.
- The enabled protections.
- Any configured bypass permissions.

If you do not have administrative access, ask the instructor to verify the configuration.

### Exercise D: Explain the Workflow

Answer the following questions:

1. Why should developers avoid pushing directly to `main`?
2. What is the purpose of requiring a pull request?
3. What is the difference between a source branch and a target branch?
4. Why might a project require an approval before merging?
5. What problems can result from force pushing to a shared branch?
6. What is the purpose of a ruleset bypass list?
7. Why should administrative bypass permissions be limited?

## 12. Lesson Completion Criteria

You have completed this lesson when you can:

- Explain why the main branch should be protected.
- Describe the purpose of GitHub repository rulesets.
- Explain the difference between branch protection rules and rulesets.
- Identify the permissions required to manage rulesets.
- Create a branch ruleset targeting `main`.
- Require pull requests before merging.
- Configure protections against branch deletion and force pushes.
- Explain the purpose and risks of bypass permissions.
- Verify that a ruleset is active.
- Explain how the ruleset enforces the course development workflow.

## 13. Next Lesson

The next lesson covers **Tagging and Releases**.

You will learn how Git tags identify specific points in a repository's history and how annotated tags can be used to mark completed modules and important project milestones.

| [← Previous: Lesson 07](07-pull-requests.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 09 →](09-tagging-and-releases.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------:|
