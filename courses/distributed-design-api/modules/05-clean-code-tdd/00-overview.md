# Module 05: Clean Code and Test Driven Development

## Introduction

This module introduces two complementary software development practices: **Clean Code** and **Test Driven Development (TDD)**.

Clean Code focuses on writing software that is readable, understandable, maintainable, and straightforward to modify. You will learn to recognize common code quality problems and refactor existing implementations without changing their behavior.

Test Driven Development uses automated tests to guide implementation. Rather than writing an entire solution before testing it, you will work from a supplied test harness and method stubs, implementing only enough functionality to make the tests pass.

Throughout this module, you will apply Clean Code principles while using tests to verify correctness. The objective is to develop software that satisfies its requirements without introducing unnecessary complexity or functionality.

## Learning Objectives

By the end of this module, you should be able to:

- Explain the principles and characteristics of Clean Code.
- Identify code quality problems in existing Go implementations.
- Refactor existing code to improve readability and maintainability without changing behavior.
- Explain the purpose and process of Test Driven Development.
- Understand the red-green-refactor cycle.
- Use a supplied test harness to guide implementation.
- Implement only the functionality required to satisfy the tests.
- Apply Clean Code principles while developing test-driven implementations.
- Use automated tests, formatting, and static analysis to verify code quality.

## Prerequisites

Before starting this module, you should have completed Modules 01–04 and be comfortable with:

- The Go programming language, including functions, methods, structs, interfaces, and error handling.
- Go modules and package organization.
- Writing and executing Go tests.
- Git and GitHub workflows, including branches and pull requests.
- Using Make targets to build, format, vet, and test Go code.

You should also have access to the course repository and a working Go development environment.

## Development Branch

Create a development branch for this module before beginning the lessons.

Update your local `main` branch and create the new branch:

```bash
git switch main
git pull origin main
git switch -c module-05-clean-code-and-tdd
```

All work for this module must be committed to this development branch. Do not commit directly to `main`.

## Module Lessons

| Lesson | Topic                                 | Description                                                                                                                                                                                                                                 |
|--------|---------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 00     | Module Overview                       | Introduces the module, learning objectives, exercises, and expected deliverables.                                                                                                                                                           |
| 01     | Principles of Clean Code              | Learn the characteristics of Clean Code. Refactor an existing implementation to improve its structure and readability while preserving its behavior and passing the supplied tests.                                                         |
| 02     | Principles of Test Driven Development | Understand the TDD process, including the red-green-refactor cycle. Learn to use tests to guide implementation and write only enough code to satisfy the requirements. Complete an exercise using supplied method stubs and a test harness. |
| 03     | Module Review                         | Review Clean Code and TDD principles, verify exercise implementations, and submit the completed module.                                                                                                                                     |

## Development Approach

This module contains two practical exercises.

### Exercise 1: Refactoring Existing Code

You will receive an existing Go implementation that works but does not follow good Clean Code practices.

Your task is to:

1. Examine the existing implementation.
2. Run the supplied tests to establish its current behavior.
3. Identify problems with readability, naming, duplication, and complexity.
4. Refactor the implementation to improve its structure.
5. Run the tests again to verify that behavior has not changed.

The supplied tests define the behavior that must be preserved. You must not modify the tests to make your implementation pass.

### Exercise 2: Test Driven Development

You will receive:

- A test harness defining the required behavior.
- Go source files containing method and function stubs.
- Implementation requirements for the functions and methods.

Your task is to implement the required functionality incrementally, using the tests to guide development.

Follow the red-green-refactor cycle:

1. **Red:** Run the tests and identify failing tests.
2. **Green:** Write only enough code to make the failing tests pass.
3. **Refactor:** Improve the implementation while keeping all tests passing.

Do not implement functionality that has not been requested. Your implementation should satisfy the supplied tests while following the Clean Code principles introduced in Lesson 01.

### Test Harnesses

Test harnesses are supplied separately from the student-facing lesson materials.

You must:

- Use the supplied tests without modifying them.
- Implement the required functionality in the provided stubs.
- Run tests frequently during development.
- Ensure all supplied tests pass before submitting your work.

Passing tests is necessary, but code quality remains an important part of the assessment.

## Expected Deliverables

By the end of this module, your repository should contain:

1. A refactored Go implementation that follows Clean Code principles and passes the supplied tests.
2. A Go implementation developed using TDD, based on the supplied method stubs and test harness.
3. Code that has been formatted and checked using the course Makefile targets.
4. Completed module work committed to your development branch and submitted through a pull request.

## Completion Criteria

You have completed this module when:

- You can explain the key principles of Clean Code.
- You have successfully refactored the supplied implementation without changing its behavior.
- All tests for the refactoring exercise pass.
- You can explain the red-green-refactor cycle.
- You have implemented the TDD exercise using the supplied stubs and test harness.
- Your implementation contains only the functionality required by the exercise.
- All supplied tests pass.
- Your code has been formatted and vetted.
- You have completed the module review and submitted your work through a pull request.

## Module Submission

When all lessons and exercises are complete:

1. Ensure all work is committed to `module-05-clean-code-and-tdd`.
2. Push your development branch to GitHub.
3. Create a pull request targeting `main`.
4. Review the changes and ensure all required checks pass.
5. Merge the pull request.
6. Switch to `main` and pull the merged changes.
7. Create an annotated tag:

   ```bash
   git tag -a module-05-complete -m "Complete Module 05: Clean Code and TDD"
   git push origin module-05-complete
   ```

8. Delete the local and remote development branches.

Do not push development commits directly to `main`.

## Looking Ahead

In the next module, you will build on these practices as you begin developing more substantial application functionality. Clean Code and TDD will remain important throughout the remainder of the course.

## The lessons

| Lesson | Topic                                                                                | You'll install |
|--------|--------------------------------------------------------------------------------------|----------------|
| 01     | [Principles of Clean Code](01-principles-of-clean-code.md)                           | Nothing        |
| 02     | [Principles of Test Driven Development](02-principles-of-test-driven-development.md) | Nothing        |
| 03     | [Clean Code and Test Driven Development — Review](03-review.md)                      | Nothing        |