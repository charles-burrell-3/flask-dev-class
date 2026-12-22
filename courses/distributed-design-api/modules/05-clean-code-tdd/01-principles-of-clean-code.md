| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-principles-of-test-driven-development.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------------------------------:|

# Module 05: Clean Code and Test Driven Development
## Lesson 01: Principles of Clean Code

## Introduction

Clean Code is code that is easy to read, understand, maintain, and modify. Writing code that works is only part of software development. Code should also be structured so that other developers—and your future self—can understand its purpose and safely make changes.

As software grows, poorly structured code becomes increasingly difficult to maintain. Functions become too large, variable names become unclear, logic is duplicated, and small changes can introduce unexpected behavior.

This lesson introduces the principles of Clean Code and gives you an opportunity to apply them by refactoring an existing implementation.

The objective is not to change what the program does. The objective is to improve how the program is written while ensuring that its existing behavior remains unchanged.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose and characteristics of Clean Code.
- Identify common code quality problems.
- Use meaningful names for variables, functions, and types.
- Recognize functions that have too many responsibilities.
- Reduce unnecessary duplication and complexity.
- Improve code readability without changing its behavior.
- Use automated tests to verify that refactoring has not introduced regressions.

## 1. What Is Clean Code?

Clean Code is code that communicates its intent clearly and can be understood without requiring extensive explanation.

Clean Code should be:

| Characteristic | Description                                                                  |
|----------------|------------------------------------------------------------------------------|
| Readable       | Developers can understand what the code does without unnecessary effort.     |
| Understandable | The structure and logic communicate the purpose of the implementation.       |
| Maintainable   | Developers can safely modify and extend the code.                            |
| Consistent     | Naming, formatting, and implementation conventions are applied consistently. |
| Focused        | Functions and types have clear responsibilities.                             |
| Testable       | Behavior can be verified through automated tests.                            |
| Simple         | The implementation avoids unnecessary complexity.                            |

Clean Code does not necessarily mean writing fewer lines of code. Sometimes a few additional lines make an implementation substantially easier to understand.

The goal is to make the intent of the code clear.

## 2. Meaningful Names

Names are one of the most important ways that code communicates its intent.

Variables, functions, methods, and types should have names that describe their purpose.

Consider the following examples:

| Unclear Name | More Descriptive Name   |
|--------------|-------------------------|
| `x`          | `customerAge`           |
| `s`          | `customerName`          |
| `d`          | `discountPercentage`    |
| `check()`    | `isCustomerEligible()`  |
| `process()`  | `calculateOrderTotal()` |

In Go, naming conventions also communicate visibility:

- Names beginning with an uppercase letter are exported from their package.
- Names beginning with a lowercase letter are unexported and accessible only within their package.

For example:

```go
type Customer struct {
    Name  string
    Email string
}

func ValidateCustomer(customer Customer) bool {
    // This function is exported.
    return true
}

func isValidEmail(email string) bool {
    // This function is unexported.
    return true
}
```

Choose names that describe what something represents or does. Avoid abbreviations that are not widely understood.

## 3. Functions Should Have Clear Responsibilities

A function should have a clear purpose.

Functions that perform many unrelated tasks are harder to understand, test, and maintain.

For example, a function that validates customer information, calculates a discount, formats a message, and writes a file has several responsibilities.

Consider whether these responsibilities should be separated into focused functions.

A useful guideline is:

- A function should have one clearly identifiable responsibility.
- Its name should describe that responsibility.
- Its implementation should be understandable without navigating through many unrelated operations.
- Its inputs and outputs should be clear.

This does not mean every few lines of code need their own function. Extract functions when doing so improves clarity or creates a meaningful reusable operation.

## 4. Avoid Unnecessary Complexity

Code should express its logic as simply as possible.

For example, consider:

```go
if active == true {
    return true
} else {
    return false
}
```

The comparison and branching are unnecessary because the condition is already a boolean.

A simpler expression communicates the same intent.

Other sources of unnecessary complexity include:

- Deeply nested conditional statements.
- Repeated checks for the same condition.
- Functions with excessive parameters.
- Complicated expressions that could be made clearer.
- Abstractions that do not provide meaningful value.

The goal is not to eliminate every conditional or abstraction. The goal is to avoid complexity that makes the code harder to understand.

## 5. Avoid Duplicating Logic

Duplicated code makes maintenance more difficult.

When the same logic appears in multiple places, a change may need to be made in several locations. Missing one location can introduce inconsistent behavior.

For example, if multiple functions independently validate an email address, consider whether that validation should be implemented once and reused.

However, not all similar-looking code should automatically be combined. An abstraction should make the code easier to understand and maintain, not introduce unnecessary indirection.

## 6. Handle Errors Explicitly

Go encourages explicit error handling.

Functions that can fail should communicate failure through returned errors rather than silently ignoring problems.

For example:

```go
func LoadConfiguration(path string) error {
    // Read the configuration file.
    // Return an error if the file cannot be read.
    return nil
}
```

Avoid ignoring errors simply to make code shorter.

Error handling should be clear, consistent, and appropriate to the operation being performed.

## 7. Formatting and Consistency

Consistent formatting makes code easier to read.

Go provides `gofmt`, which automatically formats Go source code according to standard conventions.

Use the following commands when working on Go code:

```bash
go fmt ./...
go vet ./...
go test ./...
```

These commands help identify formatting issues, suspicious code, and failing tests.

Formatting does not automatically make code clean, but consistent formatting removes distractions and makes the structure easier to understand.

## 8. Comments and Documentation

Comments should explain information that is not already obvious from the code.

Useful comments may explain:

- Why a particular implementation decision was made.
- Important constraints or assumptions.
- Non-obvious behavior.
- Public API usage.

Avoid comments that simply repeat what the code already says.

For exported Go types and functions, write documentation comments that begin with the name of the type or function.

For example:

```go
// Customer represents a person or organization that uses the service.
type Customer struct {
    Name  string
    Email string
}
```

Good naming and clear structure should make most implementation details understandable without comments.

## 9. Refactoring and Behavior Preservation

Refactoring is the process of changing the internal structure of code without changing its externally observable behavior.

Examples include:

- Renaming variables and functions.
- Extracting repeated logic into a helper function.
- Simplifying conditional statements.
- Breaking large functions into smaller functions.
- Removing unnecessary duplication.
- Improving the organization of types and methods.

A critical part of refactoring is verifying that the program still behaves as it did before.

Automated tests provide a way to verify this.

The process for this lesson is:

1. Examine the existing implementation.
2. Run the supplied tests before making changes.
3. Identify code quality problems.
4. Refactor the implementation.
5. Run the tests again.
6. Confirm that all tests still pass.
7. Run formatting and static analysis tools.

**Do not change the tests to accommodate your refactoring.** The tests define the behavior that your refactored implementation must preserve.

---

## 10. Exercise: Refactoring Unwieldy Code

### Objective

You are given an existing implementation that works but does not follow several Clean Code principles.

Your task is to refactor the implementation so that it is easier to read and maintain while preserving its existing behavior.

The supplied test harness defines the expected behavior. Your refactored implementation must pass all tests.

### Exercise Structure

Create the following directory and files:

```text
modules/
└── 05-clean-code-and-tdd/
    └── exercises/
        └── clean-code/
            ├── go.mod
            ├── customer.go
            └── customer_test.go
```

Initialize the exercise module:

```bash
cd modules/05-clean-code-and-tdd/exercises/clean-code
go mod init clean-code
```

### Starting Implementation

Create `customer.go` with the following code:

```go
package cleancode

import "strings"

type Customer struct {
    Name   string
    Email  string
    Age    int
    Active bool
}

func ProcessCustomer(c Customer) string {
    n := strings.TrimSpace(c.Name)
    e := strings.TrimSpace(c.Email)

    if n == "" {
        return "Invalid customer"
    }

    if e == "" || !strings.Contains(e, "@") {
        return "Invalid customer"
    }

    if c.Age < 0 || c.Age > 120 {
        return "Invalid customer"
    }

    if c.Active == true {
        if c.Age >= 18 {
            return "Active adult customer: " + n
        } else {
            return "Active minor customer: " + n
        }
    } else {
        if c.Age >= 18 {
            return "Inactive adult customer: " + n
        } else {
            return "Inactive minor customer: " + n
        }
    }
}
```

### Implementation Requirements

Refactor the implementation to comply with the Clean Code principles covered in this lesson.

Your implementation must satisfy the following requirements:

1. Preserve the `Customer` struct and its existing fields and types.
2. Preserve the `ProcessCustomer` function signature.
3. Preserve the package name `cleancode`.
4. Use meaningful variable and function names.
5. Simplify unnecessary conditional expressions.
6. Reduce duplicated logic where doing so improves readability.
7. Keep customer validation behavior consistent with the original implementation.
8. Preserve all existing output strings exactly.
9. Keep the implementation straightforward. Do not introduce unnecessary abstractions or functionality.
10. You may introduce unexported helper functions if they improve the clarity of the implementation.

### Behavior That Must Be Preserved

The refactored implementation must continue to:

| Condition                                           | Expected Result                   |
|-----------------------------------------------------|-----------------------------------|
| Customer name is empty or contains only whitespace  | `Invalid customer`                |
| Customer email is empty or contains only whitespace | `Invalid customer`                |
| Customer email does not contain `@`                 | `Invalid customer`                |
| Customer age is less than 0                         | `Invalid customer`                |
| Customer age is greater than 120                    | `Invalid customer`                |
| Customer is active and at least 18                  | `Active adult customer: <name>`   |
| Customer is active and under 18                     | `Active minor customer: <name>`   |
| Customer is inactive and at least 18                | `Inactive adult customer: <name>` |
| Customer is inactive and under 18                   | `Inactive minor customer: <name>` |

The name used in the output must be trimmed of leading and trailing whitespace.

Do not introduce stricter email validation or change the accepted age boundaries. The purpose of this exercise is to improve the implementation without changing its behavior.

### Test Harness

The instructor will provide `customer_test.go` separately.

The tests will verify the existing behavior, including:

- Customer name validation and whitespace handling.
- Email validation.
- Valid and invalid age boundaries.
- Active and inactive customers.
- Adult and minor customers.
- Exact output strings.

Do not modify the supplied test harness.

### Exercise Workflow

1. Create the exercise files and initialize the Go module.
2. Add the supplied test harness.
3. Run the tests against the original implementation.
4. Review the implementation and identify opportunities to improve its structure.
5. Refactor the code without changing its behavior.
6. Run the tests again.
7. Format and vet the implementation.
8. Review your final code against the Clean Code principles in this lesson.

Run the following commands from the exercise directory:

```bash
go test -v ./...
go fmt ./...
go vet ./...
go test -v ./...
```

All supplied tests must pass.

### Completion Criteria

The exercise is complete when:

- The implementation has been refactored.
- All supplied tests pass.
- The original behavior has been preserved.
- The code has been formatted.
- `go vet` completes without reporting problems.
- The resulting implementation is readable and maintainable.

## 11. Lesson Review

Before moving on, consider the following questions:

1. What makes code clean and maintainable?
2. Why are meaningful names important?
3. What problems can arise from functions with multiple responsibilities?
4. Why should duplicated logic be avoided?
5. What is refactoring?
6. Why must tests continue to pass during refactoring?
7. Why should you avoid changing program behavior when the objective is only to improve code structure?
8. How do `gofmt`, `go vet`, and automated tests contribute to code quality?

You should be able to explain each of these concepts and demonstrate them through your completed exercise.

## Next Lesson

The next lesson introduces **Test Driven Development (TDD)**. You will learn how to use tests to guide implementation, write only enough code to satisfy the requirements, and avoid implementing functionality that has not been requested.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-principles-of-test-driven-development.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------------------------------:|
