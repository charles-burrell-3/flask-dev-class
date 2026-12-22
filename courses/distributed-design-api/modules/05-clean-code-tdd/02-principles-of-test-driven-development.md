| [← Previous: Lesson 01](01-principles-of-clean-code.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 05: Clean Code and Test Driven Development
## Lesson 02: Principles of Test Driven Development

## Introduction

Test Driven Development (TDD) is a software development practice in which automated tests guide the implementation of functionality.

Instead of writing an entire implementation and testing it afterward, developers begin by defining the expected behavior through tests. They then write the minimum amount of code necessary to satisfy those tests.

This approach encourages developers to focus on requirements, avoid unnecessary functionality, and maintain confidence that their implementation behaves as expected.

In this lesson, you will learn the principles of TDD and how to apply them when developing Go applications.

You will also learn why writing only enough code to make the tests pass is an important part of the process.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose and benefits of Test Driven Development.
- Describe the red-green-refactor development cycle.
- Understand how tests define expected behavior.
- Implement functionality incrementally using a supplied test harness.
- Write only enough code to satisfy the requirements.
- Refactor an implementation while keeping tests passing.
- Apply Clean Code principles throughout the TDD process.

## 1. What Is Test Driven Development?

Test Driven Development is an iterative approach to software development in which tests are written before the implementation they verify.

A test describes a specific behavior that the software is expected to provide.

For example, consider a function that determines whether a customer is an adult:

```go
func IsAdult(age int) bool
```

Before implementing the function, tests can define the expected behavior:

| Input | Expected Result |
|-------|-----------------|
| `17`  | `false`         |
| `18`  | `true`          |
| `25`  | `true`          |
| `0`   | `false`         |

The tests describe what the function must do without prescribing how it must be implemented.

The developer then writes an implementation that satisfies those requirements.

This distinction is important: **tests define the required behavior; the implementation provides that behavior.**

## 2. The Red-Green-Refactor Cycle

TDD is commonly organized around three repeating steps.

<box border radius="lg" padding={3} gap={3}>
  <box align="center" gap={1}>
    <badge color="danger">RED</badge>
    **Write a test that fails**

    <text color="secondary" size="sm" textAlign="center">Define the expected behavior and verify that the current implementation does not yet satisfy it.</text>
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box align="center" gap={1}>
    <badge color="success">GREEN</badge>
    **Write enough code to pass**

    <text color="secondary" size="sm" textAlign="center">Implement only what is necessary to make the failing test pass.</text>
  </box>
  <box align="center">
    <icon name="arrow-down" color="secondary" size="lg"/>
  </box>
  <box align="center" gap={1}>
    <badge color="info">REFACTOR</badge>
    **Improve the implementation**

    <text color="secondary" size="sm" textAlign="center">Improve readability and structure without changing the behavior verified by the tests.</text>
  </box>
  <box align="center">
    <icon name="repeat" color="secondary" size="lg"/>
    <text color="secondary" size="xs">Repeat for the next behavior</text>
  </box>
</box>

### Red: Write a Failing Test

Start by identifying a requirement and expressing it as an automated test.

The test should describe a specific input and the expected output.

Run the test and confirm that it fails because the required functionality has not yet been implemented.

A failing test provides evidence that the test is exercising behavior that the implementation does not currently provide.

### Green: Make the Test Pass

Write the minimum implementation necessary to satisfy the failing test.

Do not add functionality that has not been requested.

The objective is to satisfy the requirement, not to anticipate every possible future requirement or build a more elaborate solution than necessary.

Once the test passes, move to the next requirement.

### Refactor: Improve the Code

After the test passes, examine the implementation for opportunities to improve its structure.

You may:

- Rename variables and functions.
- Extract helper functions.
- Remove duplicated logic.
- Simplify conditional statements.
- Improve error handling.
- Improve the organization of types and methods.

Run the tests again after refactoring to verify that the implementation still behaves correctly.

The refactor step connects TDD directly to the Clean Code principles covered in Lesson 01.

## 3. Writing Only Enough Code to Pass

One of the most important principles of TDD is to implement only the functionality required by the current tests and requirements.

This is sometimes described as avoiding speculative or premature implementation.

Consider a requirement:

> Implement a function that returns the larger of two integers.

The required signature is:

```go
func MaxInt(a int, b int) int
```

The function needs to compare two integers and return the larger value.

It does not need to:

- Accept floating-point numbers.
- Sort an arbitrary collection of integers.
- Support configurable comparison rules.
- Introduce a new comparison interface.
- Provide logging or configuration options.

Those features are outside the stated requirement.

Adding unnecessary functionality creates additional code to understand, test, and maintain.

### The Benefits of Minimal Implementation

| Benefit             | Explanation                                                                        |
|---------------------|------------------------------------------------------------------------------------|
| Simplicity          | Less code means fewer opportunities for unnecessary complexity.                    |
| Focus               | Development remains centered on the stated requirements.                           |
| Maintainability     | Smaller implementations are generally easier to understand and modify.             |
| Testability         | Each implementation step is associated with a specific expected behavior.          |
| Reduced assumptions | Developers avoid implementing features based on guesses about future requirements. |

Writing only enough code does not mean writing poor-quality code. The implementation must still be readable, maintainable, and consistent with Clean Code principles.

## 4. Tests Define Behavior, Not Implementation

A test harness describes the externally observable behavior expected from an implementation.

It should not require a particular internal algorithm or code structure unless the exercise explicitly specifies one.

For example, consider:

```go
func Contains(values []string, target string) bool
```

A test might require that the function return `true` when the target exists in the slice and `false` when it does not.

There are multiple ways to implement this behavior. The tests should verify the result rather than require one particular implementation.

This gives developers freedom to produce clean, maintainable code while ensuring that the required behavior is correct.

### What a Test Harness Can Verify

A supplied test harness may verify:

- Expected return values.
- Error handling.
- Boundary conditions.
- Empty or nil inputs.
- Invalid inputs.
- State changes.
- Required output formatting.
- Concurrency behavior, where applicable.

You should read the exercise requirements and test harness carefully before beginning implementation.

## 5. Working with Go Tests

Go includes a built-in testing framework in the `testing` package.

Test files use the `_test.go` suffix.

For example:

```text
example/
├── go.mod
├── example.go
└── example_test.go
```

A test function has the following general structure:

```go
func TestFunctionName(t *testing.T) {
    // Arrange: prepare test inputs.
    // Act: call the function being tested.
    // Assert: compare the actual and expected results.
}
```

The three stages are commonly described as:

| Stage   | Purpose                                                    |
|---------|------------------------------------------------------------|
| Arrange | Prepare the inputs and expected results.                   |
| Act     | Execute the functionality being tested.                    |
| Assert  | Verify that the actual result matches the expected result. |

You will encounter this pattern in the supplied test harnesses throughout the course.

### Running Tests

From a Go module directory, use:

```bash
go test ./...
```

For more detailed output:

```bash
go test -v ./...
```

To run a specific test:

```bash
go test -run TestFunctionName -v
```

To run tests with Go's race detector:

```bash
go test -race ./...
```

## 6. TDD and Clean Code

TDD and Clean Code complement each other.

TDD helps establish that the implementation satisfies its requirements. Clean Code helps ensure that the implementation is understandable and maintainable.

The two practices should be used together.

| TDD Practice                                  | Clean Code Relationship                  |
|-----------------------------------------------|------------------------------------------|
| Write a test for a specific behavior.         | Keep each behavior clearly defined.      |
| Implement the minimum required functionality. | Avoid unnecessary complexity.            |
| Run tests frequently.                         | Make changes with confidence.            |
| Refactor after tests pass.                    | Improve readability and maintainability. |
| Avoid implementing unrequested features.      | Keep responsibilities focused.           |

A passing test suite does not automatically mean that code is clean.

Likewise, clean-looking code is not necessarily correct.

A good implementation must satisfy both requirements.

## 7. Common TDD Mistakes

Avoid the following mistakes when applying TDD:

| Mistake                                                   | Why It Is a Problem                                                                |
|-----------------------------------------------------------|------------------------------------------------------------------------------------|
| Writing the implementation before understanding the tests | Can lead to assumptions about behavior that are not supported by the requirements. |
| Writing more functionality than requested                 | Introduces unnecessary complexity and additional maintenance.                      |
| Modifying tests to make them pass                         | Removes the independent verification of expected behavior.                         |
| Ignoring failing tests                                    | Allows defects to remain undetected.                                               |
| Refactoring without rerunning tests                       | Makes it difficult to verify that behavior was preserved.                          |
| Writing code that only handles visible examples           | May fail other valid inputs and edge cases defined by the requirements.            |
| Combining too many changes before testing                 | Makes it harder to identify the source of a failure.                               |

In this course, the test harness is supplied separately from the lesson materials. You must treat it as the authoritative verification of the exercise requirements.

---

## 8. Exercise: Implementing Functionality Using TDD

### Objective

You will receive a Go source file containing method stubs and a separate test harness.

Your task is to implement the required functionality incrementally, using the supplied tests to guide development.

The implementation must:

- Satisfy all requirements.
- Pass the supplied test harness.
- Follow Clean Code principles.
- Contain only the functionality required by the exercise.

### Exercise Structure

Create the following directory and files:

```text
modules/
└── 05-clean-code-and-tdd/
    └── exercises/
        └── tdd/
            ├── go.mod
            ├── task.go
            └── task_test.go
```

Initialize the exercise module:

```bash
cd modules/05-clean-code-and-tdd/exercises/tdd
go mod init tdd
```

### Student Source File

Create `task.go` with the following content:

```go
package tdd

import "errors"

// ErrNilTask is returned when an operation requires a task
// but receives a nil task pointer.
var ErrNilTask = errors.New("task cannot be nil")

// ErrEmptyTitle is returned when an operation requires a
// task title but the title is empty or contains only whitespace.
var ErrEmptyTitle = errors.New("task title cannot be empty")

// Task represents an individual task.
type Task struct {
    Title     string
    Completed bool
}

// NewTask creates and returns a new Task.
//
// Requirements:
// - Accept a task title as a string.
// - Remove leading and trailing whitespace from the title.
// - Set Completed to false for every newly created task.
// - Return the newly created Task.
// - Do not add fields or other functionality.
func NewTask(title string) Task {
    // TODO: Implement NewTask.
    return Task{}
}

// Complete marks a task as completed.
//
// Requirements:
// - Use a pointer receiver so the Task can be modified.
// - Return ErrNilTask if the receiver is nil.
// - Return ErrEmptyTitle if the task title is empty or contains
//   only whitespace.
// - If validation succeeds, set Completed to true.
// - Return nil when the operation succeeds.
// - Do not modify the task when validation fails.
func (task *Task) Complete() error {
    // TODO: Implement Complete.
    return nil
}

// IsComplete reports whether a task has been completed.
//
// Requirements:
// - Return the value of the Task's Completed field.
// - Do not modify the Task.
// - Use a value receiver.
func (task Task) IsComplete() bool {
    // TODO: Implement IsComplete.
    return false
}
```

### Implementation Requirements

Your implementation must satisfy the following requirements:

| Function or Method           | Required Behavior                                              |
|------------------------------|----------------------------------------------------------------|
| `NewTask(title string) Task` | Trim the title and return a new, incomplete task.              |
| `(*Task).Complete() error`   | Validate the receiver and title, then mark the task completed. |
| `(Task).IsComplete() bool`   | Return whether the task is completed without modifying it.     |

Additional constraints:

1. Preserve the package name `tdd`.
2. Preserve all supplied function and method signatures.
3. Preserve the supplied error variables and their error messages.
4. Do not modify the supplied test harness.
5. Do not introduce additional fields or unrelated functionality.
6. Use meaningful names and straightforward control flow.
7. Do not change the task when `Complete` returns an error.

### Test Harness

The instructor will provide `task_test.go` separately.

The harness will verify:

- Task creation.
- Leading and trailing whitespace handling.
- New tasks begin incomplete.
- Successful task completion.
- Task completion state.
- Nil receiver handling.
- Empty and whitespace-only title handling.
- Task state remains unchanged when completion fails.

Do not modify the test harness to make your implementation pass.

### Exercise Workflow

Work through the implementation using the red-green-refactor cycle.

1. Create the exercise directory and initialize the Go module.
2. Create `task.go` using the supplied stubs.
3. Add the instructor-provided `task_test.go`.
4. Run the tests and examine the failures.
5. Implement the smallest amount of code necessary to satisfy the failing tests.
6. Run the tests again.
7. Refactor the implementation where appropriate.
8. Run the complete test suite.
9. Format and vet the code.

Run these commands from the exercise directory:

```bash
go test -v ./...
go fmt ./...
go vet ./...
go test -v ./...
```

You should repeat the test cycle as you implement each function rather than waiting until all three functions are complete.

### Completion Criteria

The exercise is complete when:

- All three functions and methods have been implemented.
- All supplied tests pass.
- The supplied signatures and error definitions remain unchanged.
- The implementation follows Clean Code principles.
- No unnecessary functionality has been introduced.
- The code has been formatted and vetted.

## 9. Lesson Review

Before moving on, consider the following questions:

1. What is Test Driven Development?
2. What are the three stages of the red-green-refactor cycle?
3. Why should a test be written before its implementation?
4. What does it mean to write only enough code to make a test pass?
5. Why should developers avoid implementing unrequested functionality?
6. What is the difference between a test defining behavior and a test prescribing implementation?
7. How does refactoring relate to TDD?
8. Why must the complete test suite be run after refactoring?
9. How do Clean Code and TDD complement one another?

You should be able to explain the TDD process and describe how you would use it to implement functions and methods from supplied stubs and a test harness.

## Next Lesson

The next lesson is the **Module 05 Review**.

You will review the Clean Code and TDD principles, verify that both exercises are complete, and prepare your work for submission through the course GitHub workflow.

| [← Previous: Lesson 01](01-principles-of-clean-code.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
