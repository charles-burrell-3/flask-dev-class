| [← Previous: Lesson 02](02-installing-make.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-----------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 04: Make Is Your Friend
## Lesson 03: Review

## Introduction

In this module, you learned how to use GNU Make to automate common development tasks in your Go course repository.

You installed Make, learned the structure of a Makefile, and created a root-level Makefile with targets for building, formatting, vetting, and testing Go code.

The purpose of this review is to verify that you understand Make, can use the targets you created, and can demonstrate that the automation works across the course repository.

## Learning Objectives Review

By the end of this module, you should be able to:

- Explain the purpose of Make and Makefiles.
- Install and verify GNU Make.
- Explain Makefile targets, dependencies, and recipes.
- Explain the purpose of `.PHONY`.
- Create a Makefile at the root of a repository.
- Build the Go application in the `main` directory.
- Format Go code across the repository's Go modules.
- Run `go vet` across the repository's Go modules.
- Run tests across the repository's Go modules.
- Explain how Make reports and handles command failures.

## Key Concepts

| Concept        | Description                                                                      |
|----------------|----------------------------------------------------------------------------------|
| Make           | A build automation utility that executes defined tasks.                          |
| Makefile       | A file containing targets, dependencies, and recipes for Make.                   |
| Target         | A named task that Make can execute.                                              |
| Dependency     | Another target or file that must be considered before a target runs.             |
| Recipe         | The command or commands executed by a target.                                    |
| `.PHONY`       | Identifies targets that represent actions rather than files.                     |
| Default target | The first target in a Makefile, executed when Make is run without a target name. |

## Make Commands

| Command          | Purpose                                        |
|------------------|------------------------------------------------|
| `make`           | Execute the default target.                    |
| `make build`     | Build the application in the `main` directory. |
| `make fmt`       | Format Go source code.                         |
| `make vet`       | Run Go static analysis using `go vet`.         |
| `make test`      | Run Go tests.                                  |
| `make --version` | Display the installed Make version.            |

On macOS, if GNU Make is installed as `gmake`, use `gmake` in place of `make` unless you have configured your PATH to use GNU Make as `make`.

## Review Your Makefile

Your repository should contain a Makefile at its root.

The Makefile must provide the following targets:

| Target  | Expected Behavior                                                |
|---------|------------------------------------------------------------------|
| `build` | Build the Go application located in `main`.                      |
| `fmt`   | Format Go code across the relevant Go modules in the repository. |
| `vet`   | Run `go vet` across the relevant Go modules in the repository.   |
| `test`  | Run the tests across the relevant Go modules in the repository.  |

The course contains multiple independent Go modules, each with its own `go.mod` file. Running `go test ./...` from the repository root does not automatically test packages inside those nested modules.

Your Makefile must therefore discover and process the independent Go modules rather than assuming that the repository is a single Go module.

## Practical Assessment

Complete the following exercises to verify your implementation.

### Exercise A: Verify Make

1. Open a terminal in the root of your course repository.
2. Verify that Make is installed.
3. Confirm that the installed version is GNU Make.

### Exercise B: Build the Application

1. Run the `build` target.
2. Confirm that the application in `main` builds successfully.
3. Investigate and correct any build errors.

### Exercise C: Format Go Code

1. Run the `fmt` target.
2. Confirm that Go source files across the repository's relevant modules are formatted.
3. Run the target again to confirm that no further formatting changes are required.

### Exercise D: Vet Go Code

1. Run the `vet` target.
2. Confirm that `go vet` is executed for each relevant Go module.
3. Investigate and correct any reported issues.

### Exercise E: Run Tests

1. Run the `test` target.
2. Confirm that tests are executed across the relevant Go modules.
3. Investigate and correct any failing tests.

### Exercise F: Verify Failure Handling

Review your Makefile and confirm that a failure in any module causes the corresponding target to report failure.

A target must not report success if one of the commands it runs has failed.

## Knowledge Assessment

You should be able to answer the following questions:

1. What problem does Make solve?
2. What is the purpose of a Makefile?
3. What is the difference between a target and a recipe?
4. Why must Makefile recipes be indented with tabs?
5. What is the purpose of `.PHONY`?
6. What happens when you run `make` without specifying a target?
7. Why does the course repository need to account for multiple Go modules?
8. Why should the `fmt`, `vet`, and `test` targets process all relevant modules?
9. What should happen when a command within a target fails?
10. Why is it useful to automate these tasks rather than run each command manually?

## Expected Repository Structure

At the end of this module, your repository should have the following high-level structure:

```text
distributed-design-go-course/
├── Makefile
├── README.md
├── main/
└── modules/
    ├── 01-system-setup/
    ├── 02-git-and-github/
    ├── 03-introduction-to-go/
    └── 04-make/
```

The Makefile must be located at the root of the repository.

## Module Submission

Before submitting this module, verify that your Makefile is complete and that all required targets work.

### 1. Review Your Changes

```bash
git status
git diff
```

Confirm that you are working on the `module-04-make` development branch and that your changes are limited to the intended files.

### 2. Commit Your Changes

```bash
git add Makefile modules/04-make/
git commit -m "Add Makefile build automation"
```

### 3. Push Your Branch

```bash
git push
```

### 4. Create a Pull Request

Create a pull request on GitHub with the following settings:

| Setting       | Value                      |
|---------------|----------------------------|
| Source branch | `module-04-make`           |
| Target branch | `main`                     |
| Title         | `Complete Module 04: Make` |

Review the changes and confirm that the Makefile meets the module requirements. Merge the pull request when it is ready.

### 5. Update Your Local Main Branch

```bash
git switch main
git pull origin main
```

### 6. Update `CHANGELOG.md` and Create an Annotated Tag

Before merging your pull request, add a `## [module-04-complete]` summary entry to `CHANGELOG.md` and commit/push it on your development branch. Once merged and pulled onto `main`, create and push the annotated tag:

```bash
git tag -a module-04-complete -m "Complete Module 04: Make"
git push origin module-04-complete
```

### 7. Delete the Development Branch

```bash
git branch -d module-04-make
git push origin --delete module-04-make
```

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your Module 04 work:

1. Open your root `Makefile` in VS Code and walk through the `build`, `fmt`, `vet`, and `test` targets.
2. Run `make fmt`, `make vet`, `make build`, and `make test` live in the terminal and confirm all targets succeed.
3. Introduce a brief formatting or test failure, run `make test` to show Make reporting a non-zero failure, then restore the file and re-run to show it passing.
4. Explain why recipe lines in a `Makefile` require tab indentation and why `.PHONY` targets matter.

## Module Completion Criteria

This module is complete when:

- [ ] GNU Make is installed and available.
- [ ] A Makefile exists at the root of the course repository.
- [ ] The `build` target builds the application in `main`.
- [ ] The `fmt` target formats Go code across the relevant modules.
- [ ] The `vet` target runs `go vet` across the relevant modules.
- [ ] The `test` target runs tests across the relevant modules.
- [ ] Target failures are correctly reported.
- [ ] Changes have been committed and pushed to the development branch.
- [ ] The pull request has been reviewed and merged.
- [ ] The `module-04-complete` annotated tag has been created and pushed.
- [ ] Local and remote development branches have been deleted.

## Looking Ahead: Module 05 — Clean Code and Test Driven Development

In the next module, you will focus on writing code that is maintainable, readable, and supported by effective tests.

You will study two closely related practices: **Clean Code** and **Test Driven Development (TDD)**.

The module will cover:

| Lesson | Topic                                 | Focus                                                                                                                |
|--------|---------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| 01     | Principles of Clean Code              | Understand the characteristics of clean, maintainable code.                                                          |
| 02     | Refactoring for Clean Code            | Refactor unwieldy existing code to comply with Clean Code principles while continuing to pass the supplied tests.    |
| 03     | Principles of Test Driven Development | Understand the TDD cycle and how tests guide implementation.                                                         |
| 04     | Implementing Code Through TDD         | Given a test harness and method stubs, write only enough Clean Code-compliant implementation to make the tests pass. |
| 05     | Module Review                         | Review Clean Code and TDD concepts and demonstrate the required practices.                                           |

You will learn to use tests not only to verify completed implementations, but also to guide the development process itself.

The central principle of the implementation exercises will be:

**Write only enough code to make the tests pass, and no more.**

You will also practice improving existing code without changing its externally observable behavior. Supplied tests must continue to pass throughout the refactoring process.

The automation established in this module will support that work by giving you consistent commands for formatting, vetting, and testing your Go code.

| [← Previous: Lesson 02](02-installing-make.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-----------------------------------------------|:---------------------------------:|-------------------------------------------------:|
