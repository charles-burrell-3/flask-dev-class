| [← Previous: Lesson 01](01-introduction-to-git-and-github.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-installing-git.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------:|

# Module 02: Git and GitHub
## Lesson 02: Creating a GitHub Account

## Introduction

GitHub will serve as the central hosting and collaboration platform for the application developed throughout this course. You will use it to store your project's source code, manage development branches, submit pull requests, review changes, and maintain the project's development history.

Before you can use these features, you need a GitHub account.

A GitHub account identifies you as a user of the platform. It provides access to your repositories, profile, collaboration tools, and account settings. Your account will also associate your contributions with your identity.

This lesson covers creating a GitHub account, configuring basic profile and security settings, and becoming familiar with the GitHub interface.

You will not create the course repository in this lesson. Repository creation and configuration are covered in a later lesson.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of a GitHub account.
- Create and verify a personal GitHub account.
- Select an appropriate GitHub username.
- Configure basic profile information.
- Explain the importance of account security and multifactor authentication.
- Navigate the primary areas of the GitHub interface.
- Distinguish between public and private repositories.
- Identify the account settings relevant to this course.

## 1. Understanding GitHub Accounts

A GitHub account provides an identity on the GitHub platform. It allows you to create and access repositories, contribute to projects, collaborate with other developers, and manage your own development activity.

Your account includes several important elements:

| Element       | Description                                               |
|---------------|-----------------------------------------------------------|
| Username      | Your unique identifier on GitHub.                         |
| Profile       | Information associated with your account.                 |
| Repositories  | Projects that you own or have permission to access.       |
| Contributions | Your recorded activity on GitHub.                         |
| Settings      | Preferences, security options, and account configuration. |

Your GitHub username is particularly important because it is part of your public profile address and may appear in repository activity, commits, pull requests, and other collaboration records.

### Choosing a Username

Choose a username that is professional and appropriate for software development.

Consider the following guidelines:

- Use a name you are comfortable associating with your development work.
- Avoid usernames that are difficult to spell or remember.
- Avoid including private information such as your home address or phone number.
- Prefer a username that you can reasonably use for an extended period.

GitHub usernames must be unique. If your preferred username is unavailable, choose a suitable variation.

Your username can be changed later, but changing it may affect links and references to your account. Choose carefully.

## 2. Creating a GitHub Account

GitHub provides account registration through its website.

### Account Registration

1. Open the official GitHub website: [https://github.com/](https://github.com/)
2. Select the option to sign up for an account.
3. Enter an email address that you can access.
4. Create a strong password.
5. Choose your GitHub username.
6. Complete any verification steps requested by GitHub.
7. Review and complete the remaining registration prompts.

Use an email address that you expect to retain throughout the course. GitHub may use this address for account notifications, verification, and recovery.

You should use your own personal account rather than sharing an account with another student.

### Email Verification

GitHub may require you to verify your email address.

If verification is requested:

1. Open the verification message sent by GitHub.
2. Follow the verification instructions.
3. Return to GitHub.
4. Confirm that the account recognizes the email address as verified.

A verified email address helps establish account ownership and supports account recovery.

## 3. Configuring Your Account Profile

Your GitHub profile is the public-facing representation of your account.

A profile can include:

- Display name.
- Profile photograph or avatar.
- Short biography.
- Location.
- Website or portfolio link.
- Organization information.

You are not required to publish personal information to complete this course. Only provide information you are comfortable making visible.

### Accessing Profile Settings

1. Sign in to GitHub.
2. Select your profile image or account menu.
3. Open **Settings**.
4. Locate the profile settings.
5. Review the available profile fields.

Consider adding a professional display name and a brief description of your interests in software development.

A profile photograph is optional.

### Public Profile Visibility

Some profile information and activity may be visible to other GitHub users.

Before adding information, consider whether it is appropriate for a public professional profile.

Do not publish private information, credentials, access tokens, passwords, or other sensitive data in your profile or repositories.

## 4. Account Security

Your GitHub account may eventually provide access to source code, project configuration, and development resources. Protecting it is therefore an important part of the development process.

### Password Security

Use a strong, unique password for your GitHub account.

A password should:

- Be difficult for someone else to guess.
- Not be reused from another service.
- Not be shared with other students.
- Be stored securely, preferably with a reputable password manager.

Never include passwords in source code, configuration files, repository documentation, or commit messages.

### Multifactor Authentication

Multifactor authentication (MFA) adds another verification step when signing in.

Instead of relying only on a password, MFA requires an additional authentication method. Depending on the method configured, this may involve an authenticator application, security key, or another supported verification mechanism.

MFA reduces the risk of unauthorized access if a password is compromised.

Enable MFA using the options currently supported by GitHub.

Follow GitHub's setup instructions carefully. If recovery codes are provided, store them somewhere secure and separate from your primary authentication device.

Official documentation:

[https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa)

### Account Recovery

Review the recovery options available for your account.

Make sure you can access the email address associated with your account. Keep recovery information and codes secure.

You are responsible for maintaining access to your account throughout the course.

## 5. Navigating GitHub

After signing in, spend some time becoming familiar with the GitHub interface.

The interface provides access to your projects, collaboration activity, notifications, and account configuration.

The exact layout may change as GitHub updates its website, but the following areas are important.

| Area          | Purpose                                                                     |
|---------------|-----------------------------------------------------------------------------|
| Dashboard     | Provides an overview of activity and repositories relevant to your account. |
| Repositories  | Lists repositories that you own or can access.                              |
| Pull Requests | Displays proposed changes awaiting review or already merged.                |
| Issues        | Tracks defects, tasks, questions, and proposed improvements.                |
| Notifications | Shows activity and updates involving repositories and conversations.        |
| Profile       | Displays your public account information and contribution activity.         |
| Settings      | Provides access to account preferences, security, and configuration.        |

### Dashboard

The dashboard is the starting point for much of your GitHub activity.

It provides access to repositories and activity associated with your account and the projects you follow.

### Repositories

The repository area is where you will access the course project once it has been created.

Repositories contain project files and Git history. They may also include documentation, issues, pull requests, and configuration information.

You will create the course repository in a later lesson.

### Pull Requests

Pull requests are used to propose changes to a repository.

You will use them throughout the course to submit development work for review before it is merged into `main`.

### Issues

Issues provide a way to track work that needs to be completed.

They can represent defects, feature requests, questions, or other project tasks.

Although issue management is not the primary focus of this lesson, you should recognize where issues are located and how they are used.

### Notifications

Notifications help you keep track of activity involving repositories and pull requests.

As you work through the course, notifications may alert you to comments, review requests, and other repository activity.

## 6. Public and Private Repositories

GitHub repositories can have different visibility settings.

The two primary visibility options are public and private.

| Visibility | Description                                                                |
|------------|----------------------------------------------------------------------------|
| Public     | The repository can be viewed by anyone.                                    |
| Private    | Access is limited to the owner and users who have been granted permission. |

A public repository is useful for projects intended to be shared openly. A private repository is appropriate when access should be restricted.

Visibility affects who can view repository contents. It does not replace the need to protect sensitive information.

**Never commit passwords, API keys, access tokens, private certificates, or other credentials to a repository, regardless of its visibility.**

The course repository's visibility will be established during the repository creation lesson.

## 7. Course Account Expectations

Your GitHub account will be used throughout the course.

Follow these expectations:

1. Maintain access to your account for the duration of the course.
2. Use your own account rather than sharing credentials.
3. Keep your account email address verified.
4. Enable multifactor authentication.
5. Use a professional username and appropriate profile information.
6. Never publish passwords, access tokens, or other secrets.
7. Use GitHub's pull request workflow for course development.
8. Do not attempt to bypass repository protections or push development work directly to `main`.

Your GitHub account is separate from the Git software installed on your computer. You will install and configure Git in a later lesson.

## 8. Lesson Exercise

Complete the following activities to demonstrate that your GitHub account is ready for use.

### Exercise A: Create Your Account

- Create a personal GitHub account.
- Select a professional username.
- Complete any required account verification.
- Sign in successfully.

### Exercise B: Review Your Profile

- Open your account profile.
- Review the information currently displayed.
- Add a professional display name if appropriate.
- Review which profile details are publicly visible.
- Remove or avoid publishing information you do not want to share.

### Exercise C: Secure Your Account

- Review your account security settings.
- Enable multifactor authentication.
- Review available recovery options.
- Securely store any recovery codes provided.

### Exercise D: Explore GitHub

Locate each of the following areas:

- Dashboard.
- Repositories.
- Pull Requests.
- Issues.
- Notifications.
- Profile.
- Settings.

You do not need to create a repository or submit a pull request yet. Those activities are covered in subsequent lessons.

### Exercise E: Reflection

Answer the following questions in your own words:

1. What is the purpose of a GitHub account?
2. Why should you choose a professional username?
3. What is multifactor authentication, and why is it useful?
4. What is the difference between a public and private repository?
5. Where would you go on GitHub to review a proposed code change?
6. Why should credentials never be committed to a repository?

## Lesson Completion Criteria

You have completed this lesson when you can demonstrate that:

- You have created and can access your personal GitHub account.
- Your account email address has been verified.
- You have reviewed your profile and its public visibility.
- Multifactor authentication has been enabled.
- You can locate the primary areas of the GitHub interface.
- You can explain the difference between public and private repositories.
- You understand the account security expectations for the course.

The next lesson covers installing the Git command-line client and configuring it for use on your development computer.

| [← Previous: Lesson 01](01-introduction-to-git-and-github.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-installing-git.md) |
|:--------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------:|
