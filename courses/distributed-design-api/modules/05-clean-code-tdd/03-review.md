| [← Previous: Lesson 02](02-principles-of-test-driven-development.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:---------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 05: Clean Code and Test Driven Development
## Lesson 03: Review

## Introduction

This review consolidates the concepts and practical skills covered in Module 05.

Throughout this module, you have examined how to write maintainable Go code and how to use tests to guide implementation. You have also completed two practical exercises:

1. Refactoring an existing implementation to improve code quality without changing its behavior.
2. Implementing functionality using a supplied test harness and method stubs, following the Test Driven Development process.

The purpose of this review is to verify that you understand these principles and can apply them consistently in your Go development work.

## Learning Objectives Review

By the end of this module, you should be able to:

- Explain the principles of Clean Code.
- Identify code that is difficult to read, understand, or maintain.
- Refactor existing code without changing its externally observable behavior.
- Explain the purpose and benefits of Test Driven Development.
- Describe the Red-Green-Refactor cycle.
- Use a test harness to guide implementation.
- Implement only the functionality required to satisfy the tests.
- Use Go formatting, vetting, and testing tools to verify your work.

## Key Concepts

### Principles of Clean Code

| Principle                | Description                                                                           |
|--------------------------|---------------------------------------------------------------------------------------|
| Meaningful names         | Use descriptive names for variables, functions, methods, and types.                   |
| Small, focused functions | Keep functions responsible for a clear and limited task.                              |
| Simplicity               | Prefer straightforward implementations over unnecessary complexity.                   |
| Avoid duplication        | Reuse appropriate logic rather than maintaining multiple copies of the same behavior. |
| Consistency              | Follow consistent formatting, naming, and structural conventions.                     |
| Error handling           | Handle errors explicitly and predictably.                                             |
| Useful comments          | Explain intent and non-obvious decisions rather than restating the code.              |
| Maintainability          | Write code that another developer can understand and safely modify.                   |
| Testability              | Structure code so that its behavior can be verified independently.                    |

### Principles of Test Driven Development

TDD uses a repeating development cycle:

| Stage    | Description                                                                            |
|----------|----------------------------------------------------------------------------------------|
| Red      | Write or select a test that describes the required behavior and confirm that it fails. |
| Green    | Implement the minimum functionality necessary to make the test pass.                   |
| Refactor | Improve the implementation while keeping the tests passing.                            |

The central principle of TDD is to implement only what is necessary to satisfy the requirements expressed by the tests.

Tests should describe expected behavior, not dictate the internal implementation.

### Go Testing and Code Quality Commands

| Command                    | Purpose                                              |
|----------------------------|------------------------------------------------------|
| `go test ./...`            | Run tests in the current Go module and its packages. |
| `go test -v ./...`         | Run tests with verbose output.                       |
| `go test -run TestName -v` | Run tests matching a particular name.                |
| `go fmt ./...`             | Format Go source files.                              |
| `go vet ./...`             | Check for suspicious Go constructs.                  |

Remember that the course exercises use separate Go modules. Run these commands from the relevant exercise directory.

## Practical Exercise Review

### Exercise 1: Principles of Clean Code

In this exercise, you were given an existing implementation of a customer-processing function.

Your task was to refactor the implementation to improve its readability and maintainability while preserving its existing behavior.

Review your implementation and confirm that:

- The public `Customer` structure remains unchanged.
- The `ProcessCustomer` function retains its original signature.
- Variable and function names are meaningful.
- Conditional logic is straightforward and easy to follow.
- Unnecessary duplication has been removed.
- Validation behavior has not changed.
- All returned strings remain exactly as specified.
- The supplied test harness passes without modification.

**Important:** Refactoring must not introduce behavioral changes. A cleaner implementation that produces different results is not a successful refactoring.

### Exercise 2: Principles of Test Driven Development

In this exercise, you implemented a task-management type using supplied method stubs and a separate test harness.

The implementation included:

| Function or Method           | Required Behavior                                                                     |
|------------------------------|---------------------------------------------------------------------------------------|
| `NewTask(title string) Task` | Create a task with a trimmed title and an incomplete status.                          |
| `(*Task).Complete() error`   | Mark a valid task as completed, returning the specified errors when validation fails. |
| `(Task).IsComplete() bool`   | Report whether a task is completed without modifying it.                              |

Review your implementation and confirm that:

- You preserved the supplied type and function signatures.
- You implemented only the requested functionality.
- You handled nil task pointers correctly.
- You rejected empty and whitespace-only titles when completing a task.
- Failed operations did not modify task state.
- You used the tests to guide implementation.
- You refactored only while maintaining passing tests.
- You did not modify the supplied test harness.

## Knowledge Assessment

Answer the following questions in your own words.

1. What is Clean Code, and why is it important in a software development project?
2. Why should functions have a single, clearly defined responsibility?
3. What problems can arise from duplicated code?
4. What is the difference between refactoring and adding new functionality?
5. Why must refactoring preserve existing behavior?
6. What is Test Driven Development?
7. Describe the Red-Green-Refactor cycle.
8. Why should a developer write only enough code to make the tests pass?
9. What is the difference between a test describing behavior and a test prescribing implementation?
10. Why should supplied test harnesses remain unchanged during an exercise?

## Practical Assessment

Before submitting this module, complete the following checks.

| Assessment             | Expected Result                                                          |
|------------------------|--------------------------------------------------------------------------|
| Clean Code exercise    | Existing behavior is preserved and the supplied tests pass.              |
| Naming and readability | Code uses meaningful names and understandable control flow.              |
| Duplication            | Unnecessary duplicated logic has been removed.                           |
| TDD implementation     | All required methods have been implemented.                              |
| Error handling         | Required errors are returned and invalid operations do not mutate state. |
| Formatting             | `go fmt ./...` completes successfully.                                   |
| Static analysis        | `go vet ./...` completes successfully.                                   |
| Tests                  | All supplied tests pass.                                                 |

## Submission Requirements

Once you have completed both exercises and verified your implementation, submit the module using the established GitHub workflow.

### 1. Verify Your Development Branch

Ensure that you are working on:

```bash
module-05-clean-code-and-tdd
```

Check your working tree:

```bash
git status
```

Review your changes:

```bash
git diff
```

### 2. Commit Your Changes

Stage the completed module:

```bash
git add modules/05-clean-code-and-tdd/
```

Commit your changes:

```bash
git commit -m "Complete Module 05: Clean Code and TDD"
```

### 3. Push Your Branch

```bash
git push
```

### 4. Create a Pull Request

On GitHub, create a pull request with:

| Setting       | Value                                    |
|---------------|------------------------------------------|
| Source branch | `module-05-clean-code-and-tdd`           |
| Target branch | `main`                                   |
| Title         | `Complete Module 05: Clean Code and TDD` |

Review the changes and ensure that the pull request contains the expected work.

Merge the pull request once it has been approved and all required checks have passed.

### 5. Update Your Local Main Branch

Switch to `main`:

```bash
git switch main
```

Pull the merged changes:

```bash
git pull origin main
```

### 6. Create an Annotated Tag

Before merging your pull request, add a `## [module-05-complete]` summary entry to `CHANGELOG.md` and commit/push it on your development branch. Once merged and pulled onto `main`, tag the completed module:

```bash
git tag -a module-05-complete -m "Complete Module 05: Clean Code and TDD"
```

Push the tag:

```bash
git push origin module-05-complete
```

### 7. Delete the Development Branch

Delete the local branch:

```bash
git branch -d module-05-clean-code-and-tdd
```

Delete the remote branch:

```bash
git push origin --delete module-05-clean-code-and-tdd
```

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your Module 05 work:

1. Run `make fmt`, `make vet`, and `make test` live to show both your refactored Clean Code exercise and your TDD implementation passing all supplied tests.
2. Walk through a before-and-after diff of your refactoring exercise, pointing out specific improvements to naming, function size, and clarity without changing behavior.
3. Explain the Red–Green–Refactor cycle using one requirement from your TDD task implementation as an example.
4. Show your `module-05-complete` annotated tag and `CHANGELOG.md` entry on GitHub.

## Module Completion Criteria

You have successfully completed Module 05 when:

- [ ] You can explain the key principles of Clean Code.
- [ ] You have completed the refactoring exercise.
- [ ] The refactored implementation passes the supplied tests.
- [ ] You can explain the Red-Green-Refactor cycle.
- [ ] You have completed the TDD implementation exercise.
- [ ] The TDD implementation passes the supplied tests.
- [ ] Your code has been formatted and vetted.
- [ ] You have pushed your work and merged your pull request.
- [ ] You have created the annotated tag `module-05-complete`.
- [ ] You have deleted the local and remote development branches.

## Looking Ahead: Module 06 — API Principles

The next module introduces the principles behind Application Programming Interfaces (APIs), with a particular focus on HTTP-based APIs.

You will cover:

| Lesson | Topic           | Description                                                                                  |
|--------|-----------------|----------------------------------------------------------------------------------------------|
| 00     | Module Overview | Introduction, objectives, and expected deliverables.                                         |
| 01     | What Is an API? | Understand what an API is, why APIs are used, and how applications communicate through them. |
| 02     | HTTP Verbs      | Understand the HTTP methods used to retrieve, create, update, and delete resources.          |
| 03     | Module Review   | Review API concepts and verify your understanding.                                           |

The HTTP methods covered will include:

- **GET** — Retrieve a resource or collection of resources.
- **POST** — Submit data, commonly to create a resource or initiate an operation.
- **PUT** — Create or replace the state of a resource at a known URI.
- **PATCH** — Apply a partial modification to an existing resource.
- **DELETE** — Remove a resource.

An important part of the next module will be understanding when to use POST, PUT, and PATCH, and the differences in their intended semantics.

These concepts will provide the foundation for designing and implementing HTTP APIs in Go in subsequent modules.

| [← Previous: Lesson 02](02-principles-of-test-driven-development.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:---------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
