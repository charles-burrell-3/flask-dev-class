# Checkpoint 1: Course Foundations

## 1. Assessment Overview

This checkpoint assesses the foundational knowledge developed in Modules 01 through 06 of the Distributed Design: API Development with Go course.

The assessment contains 40 multiple-choice questions covering:

| Module    | Subject                                | Questions |
|-----------|----------------------------------------|----------:|
| 01        | System Setup                           |         5 |
| 02        | Git and GitHub                         |         7 |
| 03        | Introduction to Go                     |         8 |
| 04        | Make Is Your Friend                    |         5 |
| 05        | Clean Code and Test Driven Development |         7 |
| 06        | API Principles                         |         8 |
| **Total** |                                        |    **40** |

## 2. Instructions

1. Answer all 40 questions.
2. Select one answer for each question.
3. Each question has exactly one correct answer.
4. Each question is worth one point.
5. There are 40 points available.
6. Do not consult the answer key or other students while completing the assessment.
7. Submit your completed answers according to your instructor's instructions.

The required passing score will be determined by the instructor.

---

## Section 1: System Setup

**Question 1**

What is the primary purpose of an Integrated Development Environment (IDE)?

A. To provide an environment containing tools that support software development.

B. To replace the operating system on a development computer.

C. To host source code repositories for distributed teams.

D. To automatically deploy applications to production.

**Question 2**

Which of the following best describes the role of a code editor within an IDE?

A. It manages the application's database connections.

B. It allows developers to create and modify source code.

C. It automatically creates remote Git repositories.

D. It provides the operating system's command-line interface.

**Question 3**

Which package manager is commonly used to install development tools on macOS?

A. Chocolatey.

B. NuGet.

C. Homebrew.

D. Windows Package Manager.

**Question 4**

Which package manager is commonly used to install development tools on Windows in this course?

A. Homebrew.

B. Chocolatey.

C. APT.

D. RubyGems.

**Question 5**

Why is an IDE useful when developing software?

A. It eliminates the need to understand the programming language.

B. It guarantees that software contains no defects.

C. It removes the need for version control.

D. It brings editing, navigation, debugging, and other development tools together.

---

## Section 2: Git and GitHub

**Question 6**

What is Git primarily used for?

A. Managing and tracking changes to source code.

B. Hosting production databases.

C. Compiling Go applications.

D. Managing cloud infrastructure.

**Question 7**

What is GitHub?

A. A programming language used to build APIs.

B. A graphical replacement for every Git command.

C. A platform for hosting Git repositories and collaborating on software projects.

D. A package manager for installing Git extensions.

**Question 8**

What is the purpose of a Git commit?

A. To upload all local files to GitHub automatically.

B. To record a set of changes in the repository's history.

C. To merge every development branch into main.

D. To delete files that are no longer required.

**Question 9**

Why does this course use development branches instead of making changes directly on `main`?

A. Development branches prevent Go programs from compiling.

B. GitHub requires every repository to have exactly two branches.

C. Changes on development branches cannot be reviewed.

D. They isolate work and allow changes to be reviewed before merging into `main`.

**Question 10**

What is the purpose of a pull request?

A. To request that changes from one branch be reviewed and merged into another branch.

B. To download a repository from GitHub for the first time.

C. To permanently delete a remote repository.

D. To create a new Git user account.

**Question 11**

What does the following command do?

```bash
git clone https://github.com/example/project.git
```

A. Creates a new empty remote repository.

B. Deletes the local repository and replaces it with a branch.

C. Creates a local copy of the remote repository, including its Git history.

D. Uploads the current directory to GitHub.

**Question 12**

What is the purpose of an annotated Git tag?

A. To create a temporary development branch.

B. To mark a specific point in repository history with a named, descriptive reference.

C. To automatically merge all open pull requests.

D. To prevent developers from creating commits.

---

## Section 3: Introduction to Go

**Question 13**

Which package declaration is required for an executable Go program?

A. `package executable`

B. `package program`

C. `package application`

D. `package main`

**Question 14**

What is the purpose of the `main` function in an executable Go program?

A. It is the entry point where program execution begins.

B. It defines the Go module's dependencies.

C. It automatically runs every test in the package.

D. It declares the application's database schema.

**Question 15**

What is the purpose of a `go.mod` file?

A. It stores the output of the Go compiler.

B. It contains all the application's source code.

C. It defines the Go module and records module and dependency information.

D. It specifies which Git branch should be used.

**Question 16**

Which statement about Go variables is correct?

A. Every variable must be declared using the `var` keyword.

B. Go variables have declared types, either explicitly or through type inference.

C. Go variables can change type whenever a new value is assigned.

D. Go does not support constants.

**Question 17**

What is the primary difference between an array and a slice in Go?

A. Arrays can contain only integers, while slices can contain any type.

B. Slices cannot be passed to functions.

C. Arrays and slices are interchangeable types.

D. Arrays have a fixed length, while slices provide a flexible view over an underlying array.

**Question 18**

What is the purpose of a Go map?

A. To store key-value pairs.

B. To execute functions concurrently.

C. To define a new package.

D. To represent a fixed-length sequence of values.

**Question 19**

What is a goroutine?

A. A Go module dependency.

B. A special type of struct.

C. A lightweight concurrent execution mechanism managed by the Go runtime.

D. A function that can only execute after the main function finishes.

**Question 20**

What is the purpose of a channel in Go?

A. To store application configuration permanently.

B. To communicate values between goroutines.

C. To define the fields of a struct.

D. To compile multiple Go packages into one executable.

---

## Section 4: Make Is Your Friend

**Question 21**

What is the primary purpose of GNU Make?

A. To replace the Go compiler.

B. To manage GitHub repository permissions.

C. To provide a database for build information.

D. To automate tasks using instructions defined in a Makefile.

**Question 22**

Where should the course Makefile be located?

A. At the root of the course repository.

B. Inside every individual Go source directory.

C. Inside the `.git` directory.

D. In the user's home directory.

**Question 23**

What is the purpose of a Make target?

A. To define a Git branch that should be merged.

B. To declare a Go data type.

C. To identify a task that Make can execute.

D. To specify a remote repository URL.

**Question 24**

Why should the following declaration be included in the course Makefile?

```makefile
.PHONY: build fmt vet test
```

A. It forces Make to compile all Go files before executing any target.

B. It declares these targets as commands rather than names of files that Make should treat as existing targets.

C. It prevents the targets from being executed more than once.

D. It automatically installs Go and Make.

**Question 25**

Why must recipes in a traditional Makefile use a tab character for indentation?

A. Go requires all Makefile commands to be indented with tabs.

B. GitHub only accepts Makefiles containing tabs.

C. Tabs allow Make to identify the target name.

D. Make uses the tab indentation to identify recipe commands.

---

## Section 5: Clean Code and Test Driven Development

**Question 26**

What is the primary objective of Clean Code?

A. To make source code easier to understand, maintain, and modify.

B. To minimize the number of files in every project.

C. To remove all comments from source code.

D. To ensure every function contains the same number of statements.

**Question 27**

Which of the following is an example of a meaningful variable name?

A. `x`

B. `data1`

C. `customerEmail`

D. `thing`

**Question 28**

What does the Single Responsibility Principle encourage?

A. Every application should contain only one package.

B. A component should have one clear responsibility and a focused reason to change.

C. Every function should perform several related operations.

D. Every struct should contain only one field.

**Question 29**

When refactoring existing code, what is the most important requirement?

A. The code must be rewritten using a different programming language.

B. All existing tests should be removed and replaced.

C. The external behavior must change to demonstrate improvement.

D. Existing behavior must be preserved while the internal code structure is improved.

**Question 30**

What does TDD stand for?

A. Test Driven Development.

B. Technical Design Documentation.

C. Type Definition Development.

D. Test Deployment Design.

**Question 31**

Which sequence correctly describes the TDD cycle?

A. Refactor, deploy, test.

B. Implement, document, release.

C. Red, Green, Refactor.

D. Build, merge, tag.

**Question 32**

During the Green stage of TDD, what should the developer do?

A. Rewrite the entire application before running tests.

B. Write only enough implementation code to make the failing test pass.

C. Remove tests that currently fail.

D. Add unrelated functionality before testing.

---

## Section 6: API Principles

**Question 33**

What is an API?

A. A database that stores application information.

B. A programming language used to build distributed systems.

C. A network device that connects computers.

D. A defined interface that allows software components to interact.

**Question 34**

In an HTTP API, what is the role of the API consumer?

A. It sends requests to the API provider to use the API's functionality.

B. It necessarily manages the provider's database.

C. It defines the provider's internal implementation.

D. It controls the provider's operating system.

**Question 35**

What is the purpose of an HTTP status code?

A. To identify the programming language used by the API.

B. To specify the database table being accessed.

C. To communicate the result of an HTTP request.

D. To identify the Git branch used to deploy the API.

**Question 36**

Which HTTP method is most appropriate when creating a new customer and allowing the server to assign the customer's identifier?

A. GET.

B. POST.

C. DELETE.

D. PATCH.

**Question 37**

Which HTTP method is intended to replace the representation of a resource at a known URI?

A. GET.

B. POST.

C. PATCH.

D. PUT.

**Question 38**

Which HTTP method is intended for making a partial modification to an existing resource?

A. PATCH.

B. GET.

C. DELETE.

D. OPTIONS.

**Question 39**

Which statement correctly describes an idempotent HTTP method?

A. It can only be used to retrieve information.

B. It must always return the same HTTP status code.

C. Repeating the same request has the same intended effect on resource state as making it once.

D. It cannot contain a request body.

**Question 40**

Which HTTP method should be used to retrieve a customer's information without requesting a change to the resource?

A. POST.

B. GET.

C. PUT.

D. DELETE.

---

## 3. Completion

Before submitting your assessment:

- Confirm that all 40 questions have been answered.
- Confirm that only one answer has been selected for each question.
- Review your answers.
- Submit the completed assessment according to your instructor's instructions.