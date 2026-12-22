| [← Previous: Lesson 02](02-creating-and-executing-go-programs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-primitive-types.md) |
|:------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 03: Introduction to Go Syntax

## 1. Introduction

In the previous lesson, you created, compiled, and executed your first Go programs. You also learned about Go source files, packages, and the `main` function.

This lesson introduces the basic syntax of the Go programming language.

Syntax describes the rules used to write valid programs. These rules determine how statements are structured, how functions are declared, how values are assigned, and how a program controls its execution.

The objective of this lesson is to provide a high-level understanding of the language's fundamental building blocks. Individual concepts, particularly types and data structures, will be explored in greater detail in subsequent lessons.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Recognize the basic structure of a Go source file.
- Explain the purpose of packages and imports.
- Identify variables and constants.
- Recognize function declarations and function calls.
- Understand basic expressions and statements.
- Identify conditional statements and loops.
- Explain the difference between local and package-level declarations.
- Recognize exported and unexported identifiers.
- Format Go source code using `gofmt`.

## 3. Prerequisites

Before beginning this lesson, you should have:

- Completed Lesson 01: Installing Go.
- Completed Lesson 02: Creating and Executing Go Programs.
- A working Go installation.
- Visual Studio Code installed.
- Access to the course GitHub repository.
- A development branch for Module 03.

Verify that you are working on the correct branch:

```bash
git branch
```

The current branch should be:

```text
module-03-introduction-to-go
```

If necessary, switch to the branch:

```bash
git switch module-03-introduction-to-go
```

## 4. The Structure of a Go Source File

A Go source file contains declarations and statements organized into a package.

A typical source file may contain:

1. A package declaration.
2. Import declarations.
3. Constants and variable declarations.
4. Type and function declarations.

For example:

```go
package main

import "fmt"

const applicationName = "Example Application"

func main() {
    message := "Hello, Go!"
    fmt.Println(applicationName)
    fmt.Println(message)
}
```

This example demonstrates several important elements of Go syntax.

| Element        | Purpose                                               |
|----------------|-------------------------------------------------------|
| `package main` | Identifies the package.                               |
| `import "fmt"` | Makes the `fmt` package available to the source file. |
| `const`        | Declares a constant.                                  |
| `func`         | Declares a function.                                  |
| `main()`       | Defines the program's entry point.                    |
| `:=`           | Declares and initializes a local variable.            |
| `fmt.Println`  | Calls a function from the `fmt` package.              |

You will encounter these elements throughout the course.

## 5. Packages and Imports

### 5.1 Packages

Go organizes code into packages.

A package groups related source files and provides a way to organize functionality into reusable components.

Every Go source file must declare the package to which it belongs.

For example:

```go
package main
```

An executable program uses the `main` package and must contain a `main` function.

Other packages provide functionality that can be imported and used by a program.

### 5.2 Imports

An import declaration makes functionality from another package available to the current source file.

For example:

```go
import "fmt"
```

The `fmt` package provides formatted input and output functionality.

A program can import multiple packages:

```go
import (
    "fmt"
    "strings"
)
```

Each imported package can then be referenced using its package name.

For example:

```go
fmt.Println("Hello")
```

Go requires imported packages to be used. An unused import will cause a compilation error.

You will explore input and output, including the `fmt` package, in a later lesson.

## 6. Variables and Constants

Programs frequently need to store information while they execute.

Go provides variables and constants for this purpose.

### 6.1 Variables

A variable is a named location used to store a value.

Go supports several ways to declare variables.

Using the `var` keyword:

```go
var message string
```

Declaring and initializing a variable:

```go
var message string = "Hello"
```

Using short variable declaration:

```go
message := "Hello"
```

The short declaration operator `:=` declares and initializes a variable.

It is commonly used inside functions.

### 6.2 Constants

A constant represents a value that cannot be changed after declaration.

For example:

```go
const applicationName = "Example Application"
```

Constants are declared using the `const` keyword.

Unlike variables, constants cannot be reassigned.

### 6.3 Understanding Types

Every Go variable has a type.

The type determines what kind of value the variable can hold and what operations can be performed on it.

For example:

```go
var name string
var active bool
var count int
```

These declarations introduce three different types:

| Type     | Description    | Example value |
|----------|----------------|---------------|
| `string` | Text           | `"Go"`        |
| `bool`   | True or false  | `true`        |
| `int`    | Integer number | `42`          |

Go can also infer the type when a variable is initialized:

```go
name := "Go"
count := 42
```

The compiler determines the appropriate types from the assigned values.

Primitive types will be covered in detail in Lesson 04.

## 7. Expressions and Statements

Expressions and statements are fundamental parts of a programming language.

An expression produces a value.

For example:

```go
5 + 3
```

This expression produces the value `8`.

A statement performs an action.

For example:

```go
count := 5
```

This statement declares a variable and assigns it a value.

Another example:

```go
fmt.Println(count)
```

This statement calls a function.

Statements can contain expressions, and expressions can be combined to produce more complex results.

For example:

```go
total := 10 + 5
```

The expression `10 + 5` is evaluated, and its result is assigned to `total`.

## 8. Functions

Functions are reusable blocks of code that perform a particular task.

A function declaration includes:

- The `func` keyword.
- A function name.
- An optional parameter list.
- An optional return type.
- A function body.

For example:

```go
func greet() {
    fmt.Println("Hello")
}
```

This function is named `greet`.

It does not accept parameters or return a value.

### 8.1 Calling a Function

A function is executed when it is called.

For example:

```go
func main() {
    greet()
}
```

Calling `greet()` executes the statements inside the function.

### 8.2 Parameters

Functions can accept information through parameters.

For example:

```go
func greet(name string) {
    fmt.Println("Hello", name)
}
```

The function accepts a parameter named `name` with the type `string`.

When calling the function, a value must be supplied:

```go
greet("Alex")
```

### 8.3 Return Values

Functions can return values to the code that called them.

For example:

```go
func add(a int, b int) int {
    return a + b
}
```

The function accepts two integer parameters and returns an integer.

The `return` statement specifies the value returned by the function.

Go functions can also return multiple values. This is commonly used when returning a result and an error.

You will explore function declarations, parameters, return values, and error handling in later lessons.

## 9. Conditional Statements

Programs frequently need to make decisions based on information.

Go provides conditional statements to control which sections of code execute.

### 9.1 The if Statement

An `if` statement executes a block of code when a condition is true.

For example:

```go
if count > 10 {
    fmt.Println("Count is greater than 10")
}
```

The condition is evaluated. If it is true, the statements inside the block execute.

### 9.2 The else Statement

An `else` block provides an alternative when the `if` condition is false.

```go
if count > 10 {
    fmt.Println("Count is greater than 10")
} else {
    fmt.Println("Count is 10 or less")
}
```

### 9.3 The else if Statement

Multiple conditions can be evaluated using `else if`.

```go
if count > 10 {
    fmt.Println("Large")
} else if count > 5 {
    fmt.Println("Medium")
} else {
    fmt.Println("Small")
}
```

Go does not require parentheses around conditional expressions.

However, the opening brace must appear on the same line as the condition.

## 10. Loops

Loops allow a program to repeat a set of statements.

Go uses the `for` keyword for its looping constructs.

### 10.1 Traditional for Loop

A traditional `for` loop includes three components:

1. Initialization.
2. Condition.
3. Post-iteration statement.

For example:

```go
for i := 0; i < 5; i++ {
    fmt.Println(i)
}
```

The loop initializes `i`, checks the condition, executes the body, and then increments `i`.

The process repeats until the condition is false.

### 10.2 Condition-Based Loop

Go also supports a loop with only a condition:

```go
count := 0

for count < 5 {
    count++
}
```

This loop continues while the condition is true.

### 10.3 Infinite Loops

A `for` statement without a condition creates an infinite loop:

```go
for {
    // Repeated operations
}
```

Such loops are useful in certain applications, including servers that continuously wait for incoming work.

An infinite loop must have some mechanism for terminating or changing its execution when appropriate.

### 10.4 The range Keyword

The `range` keyword is used to iterate over elements in certain data structures.

For example:

```go
names := []string{"Alex", "Jordan", "Taylor"}

for index, name := range names {
    fmt.Println(index, name)
}
```

This example iterates over a slice, providing the index and corresponding value.

Slices, arrays, and maps will be explored in Lesson 05.

## 11. Scope and Visibility

Scope determines where a variable, constant, function, or other identifier can be accessed.

### 11.1 Local Scope

A variable declared inside a function is generally available only within that function.

For example:

```go
func main() {
    message := "Hello"
    fmt.Println(message)
}
```

The variable `message` is local to `main`.

It cannot be accessed directly from another function.

### 11.2 Package-Level Declarations

Variables, constants, types, and functions can also be declared outside functions.

For example:

```go
package main

var applicationName = "Example"

func main() {
    fmt.Println(applicationName)
}
```

The variable is declared at package level and can be accessed by other source files in the same package.

Package-level variables should be used deliberately. Excessive reliance on shared mutable state can make programs harder to understand and maintain.

### 11.3 Exported and Unexported Identifiers

Go uses capitalization to determine whether an identifier is exported from a package.

An identifier beginning with an uppercase letter is exported.

An identifier beginning with a lowercase letter is unexported.

For example:

```go
func CalculateTotal() {
    // Exported function
}

func calculateSubtotal() {
    // Unexported function
}
```

An exported identifier can be accessed by code importing the package.

An unexported identifier is accessible only within its own package.

This convention applies to functions, types, variables, constants, and other identifiers.

It is an important part of designing reusable Go packages.

## 12. Code Formatting and Conventions

Go has an official formatting tool called `gofmt`.

Unlike some programming languages, Go developers generally do not choose their own formatting conventions. The formatting tool applies a consistent style.

For example, developers should use `gofmt` to format source files rather than manually adjusting indentation and spacing.

To format the current module:

```bash
gofmt -w .
```

The `-w` option tells the tool to write the formatted result back to the source files.

Go also follows several common naming conventions:

| Convention                                           | Example                                |
|------------------------------------------------------|----------------------------------------|
| Package names are generally short and lowercase.     | `package customer`                     |
| Exported identifiers begin with uppercase letters.   | `Customer`                             |
| Unexported identifiers begin with lowercase letters. | `customer`                             |
| Multiword identifiers commonly use camel case.       | `customerName`                         |
| Constants use the `const` keyword.                   | `const MaxRetries = 5`                 |
| Braces follow Go's standard formatting rules.        | Opening brace on the declaration line. |

Consistent formatting and naming make Go code easier to read and maintain.

## 13. Exercise: Exploring Go Syntax

### Exercise Objective

Create a small Go program that demonstrates the basic language constructs introduced in this lesson.

This exercise is intended to reinforce your understanding of Go syntax. It does not use a hidden test harness.

You should focus on understanding the structure of the program rather than writing complex logic.

### Exercise A: Create the Project

Within your Module 03 development branch, create the following directory:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── syntax-overview/
```

Navigate into the directory:

```bash
cd modules/03-introduction-to-go/exercises/syntax-overview
```

Initialize a Go module:

```bash
go mod init syntax-overview
```

Create the following source files:

```text
syntax-overview/
├── go.mod
├── main.go
└── functions.go
```

Both source files must belong to the same package.

### Exercise B: Demonstrate Basic Syntax

In `main.go`, create a program that demonstrates:

- A package declaration.
- An import declaration.
- The `main` function.
- At least one variable declaration.
- At least one constant declaration.
- A function call.
- A conditional statement.
- A loop.

The program should execute successfully.

### Exercise C: Create a Separate Function

In `functions.go`, define a function that accepts a value and returns a result.

Your function must:

- Have an appropriate name.
- Accept at least one parameter.
- Declare an appropriate return type.
- Return a value.

Call this function from `main.go`.

### Exercise D: Demonstrate Scope

Modify your program to demonstrate the difference between:

- A variable declared inside a function.
- A variable declared at package level.

Ensure that your program uses both variables appropriately.

### Exercise E: Format and Execute

From the `syntax-overview` directory, execute:

```bash
gofmt -w .
go vet ./...
go run .
```

Correct any errors reported by the Go toolchain.

## 14. Expected Deliverables

Your completed exercise should contain:

```text
syntax-overview/
├── go.mod
├── main.go
└── functions.go
```

The program must:

- Compile successfully.
- Execute successfully.
- Demonstrate the required syntax elements.
- Use a separate function declared in `functions.go`.
- Demonstrate local and package-level scope.
- Follow Go formatting conventions.

## 15. Lesson Completion Criteria

You have completed this lesson when you can:

- Identify the basic components of a Go source file.
- Explain the purpose of packages and imports.
- Recognize variable and constant declarations.
- Identify function declarations and calls.
- Understand the basic purpose of expressions and statements.
- Recognize conditional statements and loops.
- Explain local and package-level scope.
- Distinguish between exported and unexported identifiers.
- Use `gofmt` to format Go source code.
- Complete the practical exercise.

Commit your completed exercise to your Module 03 development branch:

```bash
git add modules/03-introduction-to-go/exercises/syntax-overview/
git commit -m "Add Go syntax overview exercise"
git push
```

## 16. Next Lesson

The next lesson is **Lesson 04: Primitive Types**.

In that lesson, you will begin working with Go's fundamental data types:

- `string`
- `bool`
- `int`

You will learn how to declare, initialize, manipulate, and use these types.

The lesson will include practical exercises evaluated using a separately supplied hidden test harness. You will implement the required functionality and use the tests to verify that your solutions meet the specified requirements.

| [← Previous: Lesson 02](02-creating-and-executing-go-programs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-primitive-types.md) |
|:------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------:|
