# Module 04: Make Is Your Friend

## 1. Introduction

As a Go project grows, the number of commands required to build, format, validate, and test the code increases.

Running these commands manually can become repetitive and inconsistent. It is also easy to forget a step or execute a command against the wrong directory.

The `make` utility provides a way to automate these common development tasks. By defining commands in a `Makefile`, developers can execute them through simple, memorable targets.

In this module, you will learn how to use Make to manage common development activities across the Go projects created in previous modules.

You will create a `Makefile` in the course repository that provides consistent targets for building, formatting, vetting, and testing your Go code.

## 2. Learning Objectives

By the end of this module, you should be able to:

- Explain the purpose of Make and Makefiles.
- Understand the basic structure and syntax of a Makefile.
- Install Make on your development environment.
- Define targets that execute common development commands.
- Build the Go application located in the `main` directory.
- Format Go source files across all relevant project directories.
- Run `go vet` across all relevant project directories.
- Run Go tests across all relevant project directories.
- Use Make targets to simplify and standardize the development workflow.

## 3. Prerequisites

Before starting this module, you should have completed:

- Module 01: System Setup.
- Module 02: Git and GitHub.
- Module 03: Introduction to Go.

You should also have:

- A working Go installation.
- Git installed and configured.
- Visual Studio Code installed.
- Access to your course GitHub repository.
- A local copy of the course repository.
- A basic understanding of Go modules, packages, and the Go toolchain.

## 4. Development Workflow

As with previous modules, all work must be completed on a development branch.

Create and switch to the following branch:

```bash
git switch main
git pull origin main
git switch -c module-04-make
```

All changes for this module should be committed to this branch.

At the end of the module, you will create a pull request, merge your changes into `main`, create an annotated completion tag, and delete the development branch.

## 5. Lessons

| Lesson | Topic                        | Description                                                                                                           |
|--------|------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| 01     | Introduction to Makefiles    | Understand what Make is, why it is useful, and how Makefiles organize repeatable development commands.                |
| 02     | Installing Make              | Install Make on macOS and Windows, verify the installation, and understand how to execute Make from the terminal.     |
| 03     | Creating the Course Makefile | Create a Makefile in the course repository and define targets for building, formatting, vetting, and testing Go code. |
| 04     | Module Review                | Review Makefile syntax, verify the targets, and submit the completed module.                                          |

## 6. Makefile Requirements

The primary deliverable for this module is a Makefile located at the root of the course repository.

The Makefile must provide the following targets:

| Target  | Purpose                    | Expected Behavior                                                             |
|---------|----------------------------|-------------------------------------------------------------------------------|
| `build` | Build the main application | Build the Go application located in the `main` directory.                     |
| `fmt`   | Format Go code             | Run Go formatting against all relevant Go packages located in subdirectories. |
| `vet`   | Vet Go code                | Run `go vet` against all relevant Go packages located in subdirectories.      |
| `test`  | Test Go code               | Run Go tests against all relevant Go packages located in subdirectories.      |

The targets should be executable from the root of the course repository.

### 6.1 Directory Considerations

The course repository contains multiple Go projects and exercises.

Some directories contain their own `go.mod` files. These are independent Go modules.

This distinction is important: running `go test ./...` from the repository root does not automatically test every nested Go module.

The Makefile must account for the repository structure and execute the appropriate Go commands within each relevant module.

The `build` target has a separate responsibility: it should build the application located in the `main` directory.

The detailed implementation requirements will be established in Lesson 03.

## 7. Expected Deliverables

At the end of this module, your repository should contain:

| Deliverable       | Description                                                  |
|-------------------|--------------------------------------------------------------|
| Make installation | A working Make installation accessible from the terminal     |
| Makefile          | A Makefile located at the root of the course repository      |
| Build target      | A target that builds the application in `main`               |
| Format target     | A target that formats Go code in the relevant subdirectories |
| Vet target        | A target that vets Go code in the relevant subdirectories    |
| Test target       | A target that runs Go tests in the relevant subdirectories   |

## 8. Module Completion Criteria

You have completed this module when:

- [ ] Make is installed and available from the terminal.
- [ ] You understand the basic structure of a Makefile.
- [ ] A Makefile exists at the root of the course repository.
- [ ] The `build` target successfully builds the application in `main`.
- [ ] The `fmt` target formats the relevant Go source files.
- [ ] The `vet` target runs successfully against the relevant Go modules.
- [ ] The `test` target executes the tests in the relevant Go modules.
- [ ] All targets can be executed from the repository root.
- [ ] All changes have been committed and pushed to the development branch.
- [ ] A pull request has been created and merged.
- [ ] The module completion tag has been created and pushed.
- [ ] Local and remote development branches have been deleted.

## 9. Next Lesson

The next lesson introduces Makefiles, explains how Make processes targets and dependencies, and demonstrates how Make can simplify repetitive development tasks.

## The lessons

| Lesson | Topic                                                        | You'll install     |
|--------|--------------------------------------------------------------|--------------------|
| 01     | [Introduction to Makefiles](01-introduction-to-makefiles.md) | Nothing            |
| 02     | [Installing Make](02-installing-make.md)                     | GNU Make (Windows) |
| 03     | [Module 04 Review: Make Is Your Friend](03-review.md)        | Nothing            |