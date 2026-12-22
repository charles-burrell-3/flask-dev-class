# Module 03: Introduction to Go

## 1. Introduction

This module introduces the Go programming language and establishes the programming skills needed for the remainder of the course.

Students will progress from installing and using the Go toolchain to creating programs, understanding the language's syntax, working with built-in types and data structures, and applying more advanced programming concepts.

The module emphasizes practical implementation. Rather than providing complete solutions, exercises will describe the required behavior and provide the necessary function signatures, interfaces, and supporting materials. Students will implement the required functionality and verify their work using supplied test harnesses.

By the end of this module, students should be comfortable writing and executing Go programs and have a foundation for developing the distributed applications introduced in later modules.

## 2. Learning Objectives

By the end of this module, students will be able to:

- Install and use the Go toolchain.
- Create, compile, and execute Go programs.
- Understand the basic structure and syntax of Go programs.
- Work with strings, booleans, and integers.
- Use arrays, slices, maps, and structs.
- Define custom types and methods.
- Apply object-oriented design principles using Go.
- Use goroutines and channels for concurrent programming.
- Perform basic input and output operations.
- Organize Go source files and use Go's testing tools to validate implementations.

## 3. Prerequisites

Before beginning this module, students should have:

- Completed Module 01: System Setup.
- Completed Module 02: Git and GitHub.
- A functioning development environment.
- Visual Studio Code installed.
- A GitHub account with access to the course repository.
- Basic familiarity with using a command-line interface.
- An understanding of repositories, commits, branches, and pull requests.
- Completed the Module 02 review and created the associated completion tag.

Students are not expected to have previous experience with Go.

## 4. Development Workflow

All development work for this module must take place on a separate Git branch.

From the course repository's `main` branch, create and switch to the following development branch:

```bash
git switch main
git pull origin main
git switch -c module-03-introduction-to-go
```

Students should commit their work regularly as they complete lessons and exercises.

The `main` branch must not be used for direct development commits. All module changes must be submitted through a pull request.

At the end of the module, students will:

1. Commit and push their completed work to the development branch.
2. Create a pull request targeting `main`.
3. Review and merge the pull request.
4. Switch to the local `main` branch.
5. Pull the latest changes from `origin`.
6. Create an annotated tag identifying the completed module.
7. Delete the local and remote development branches.

## 5. Lessons

The module consists of the following lessons.

| Lesson | Title                                | Description                                                                                                                                                                                                                   |
|-------:|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     01 | Installing Go                        | Install the Go toolchain and configure the development environment.                                                                                                                                                           |
|     02 | Creating and Executing Go Programs   | Create basic Go programs, understand the role of source files and packages, and compile and execute programs.                                                                                                                 |
|     03 | Introduction to Go Syntax            | Explore the basic structure of Go programs, including declarations, variables, functions, imports, and control flow. This lesson provides a high-level overview rather than an exhaustive treatment of each language feature. |
|     04 | Primitive Types                      | Introduce strings, booleans, and integers. Students will work with these types through practical exercises evaluated using a separately supplied hidden test harness.                                                         |
|     05 | Data Structures                      | Introduce arrays, slices, maps, and structs. Students will implement operations using these structures and validate their work with a hidden test harness.                                                                    |
|     06 | Custom Types and Methods             | Learn to define custom types and associate methods with those types.                                                                                                                                                          |
|     07 | Object-Oriented Design Principles    | Apply object-oriented design concepts using Go, building on the types, data structures, and methods introduced earlier. Exercises will be evaluated using a hidden test harness.                                              |
|     08 | Concurrency: Goroutines and Channels | Introduce goroutines and channels and use them to implement concurrent operations. Exercises will be evaluated using a hidden test harness.                                                                                   |
|     09 | Input and Output                     | Perform basic input and output operations using Go's standard library. Exercises will be evaluated using a hidden test harness.                                                                                               |
|     10 | Module Review                        | Review the concepts introduced throughout the module and complete the required practical and repository activities.                                                                                                           |

## 6. Exercise and Testing Approach

This module uses an implementation-focused approach.

Students will receive exercise descriptions that explain the required behavior, along with any necessary function signatures, type definitions, or other structural requirements.

For selected lessons, a test harness will be supplied separately from the lesson materials. These tests will not reveal the expected implementation. They will evaluate whether the student's code meets the exercise requirements.

Students are expected to:

- Read the exercise requirements carefully.
- Implement the required functionality.
- Preserve supplied function signatures and type definitions.
- Run the supplied tests against their implementation.
- Correct any failures and rerun the tests.
- Avoid modifying or bypassing the supplied tests.
- Ensure their code is formatted and maintainable.

The standard Go test command is:

```bash
go test ./...
```

Students should also become familiar with these supporting commands:

```bash
gofmt -w .
go vet ./...
go test -v ./...
```

Passing the supplied tests is necessary for completing an exercise. However, students should also consider code readability, maintainability, and whether their implementation follows established Go conventions.

## 7. Expected Deliverables

By the end of this module, students should have:

- A working Go development environment.
- A collection of Go programs demonstrating basic language syntax.
- Implementations of exercises involving primitive types.
- Implementations using arrays, slices, maps, and structs.
- Custom types with associated methods.
- An implementation demonstrating object-oriented design principles using Go.
- An implementation demonstrating concurrent programming with goroutines and channels.
- An implementation demonstrating basic input and output.
- Passing results from all required test harnesses.
- Committed and merged module work in the course repository.

## 8. Module Completion Criteria

Students must satisfy the following criteria to complete this module:

- Successfully install and use the Go toolchain.
- Create, compile, and execute Go programs.
- Demonstrate an understanding of basic Go syntax.
- Complete the primitive types exercises.
- Complete the data structures exercises.
- Define and use custom types and methods.
- Complete the object-oriented design exercise.
- Complete the concurrency exercise.
- Complete the input and output exercise.
- Pass all required test harnesses.
- Ensure their code is formatted and passes the appropriate Go checks.
- Submit and merge their work through a pull request.
- Create an annotated Git tag identifying the completed module.
- Delete the local and remote development branches.

## 9. Next Lesson

The next lesson is **Lesson 01: Installing Go**.

Students will install the Go toolchain and prepare their development environment for writing and executing Go programs.

## The lessons

| Lesson | Topic                                                                              | You'll install |
|--------|------------------------------------------------------------------------------------|----------------|
| 01     | [Installing Go](01-installing-go.md)                                               | Go             |
| 02     | [Creating and Executing Go Programs](02-creating-and-executing-go-programs.md)     | Nothing        |
| 03     | [Introduction to Go Syntax](03-introduction-to-go-syntax.md)                       | Nothing        |
| 04     | [Primitive Types](04-primitive-types.md)                                           | Nothing        |
| 05     | [Data Structures](05-data-structures.md)                                           | Nothing        |
| 06     | [Custom Types and Methods](06-custom-types-and-methods.md)                         | Nothing        |
| 07     | [Object-Oriented Design Principles](07-object-oriented-design-principles.md)       | Nothing        |
| 08     | [Concurrency — Goroutines and Channels](08-concurrency-goroutines-and-channels.md) | Nothing        |
| 09     | [Input and Output in Go](09-input-and-output-in-go.md)                             | Nothing        |
| 10     | [Module 03 Review: Introduction to Go](10-review.md)                               | Nothing        |