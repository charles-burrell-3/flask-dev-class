| [← Previous: Lesson 03](03-introduction-to-go-syntax.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-data-structures.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 04: Primitive Types

## 1. Introduction

In the previous lesson, you explored the basic syntax of Go, including variables, constants, functions, and control flow.

This lesson introduces three of Go's fundamental built-in types:

- `string` — represents text.
- `bool` — represents a Boolean value (`true` or `false`).
- `int` — represents an integer number.

Types are an important part of Go. Every variable has a type, and that type determines what values it can hold and what operations can be performed on it.

Go is a statically typed language. This means that the compiler checks types before a program executes. These checks help identify errors early in the development process.

You will learn how to declare variables, assign values, perform operations, and use these types in functions.

The lesson concludes with practical exercises evaluated using a separately supplied hidden test harness.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain what a data type represents.
- Declare and initialize variables using explicit types.
- Use Go's type inference when declaring variables.
- Work with strings and basic string operations.
- Work with Boolean values and logical operators.
- Work with integers and arithmetic operations.
- Convert values between compatible types.
- Understand zero values.
- Use primitive types as function parameters and return values.
- Implement functions that operate on primitive types.
- Execute a supplied test harness to validate your implementation.

## 3. Prerequisites

Before beginning this lesson, you should have:

- Completed Lesson 01: Installing Go.
- Completed Lesson 02: Creating and Executing Go Programs.
- Completed Lesson 03: Introduction to Go Syntax.
- A working Go installation.
- Visual Studio Code installed.
- Access to the course GitHub repository.
- A working Module 03 development branch.

Verify your current branch:

```bash
git branch
```

The current branch should be:

```text
module-03-introduction-to-go
```

## 4. Understanding Types

A type describes the kind of value a variable can contain.

For example:

```go
var name string
var active bool
var age int
```

These declarations create three variables with different types.

| Type     | Description                                 | Example |
|----------|---------------------------------------------|---------|
| `string` | A sequence of characters representing text. | `"Go"`  |
| `bool`   | A logical value representing true or false. | `true`  |
| `int`    | A signed integer number.                    | `42`    |

Go checks that operations are compatible with the types involved.

For example, adding two integers is valid:

```go
total := 10 + 5
```

However, directly adding an integer and a string is not valid:

```go
// This will not compile.
total := 10 + "5"
```

The two values have different types and cannot be combined using the addition operator.

Understanding types and type compatibility is essential when writing Go programs.

## 5. Variable Declaration and Initialization

Variables can be declared using the `var` keyword or the short declaration operator.

### 5.1 Explicit Type Declaration

A variable can be declared with an explicit type:

```go
var name string
var age int
var active bool
```

The variables have been declared but have not been assigned specific values.

Go automatically assigns each variable its type's zero value.

| Type     | Zero value |
|----------|------------|
| `string` | `""`       |
| `bool`   | `false`    |
| `int`    | `0`        |

For example:

```go
var name string
fmt.Println(name)
```

The output is an empty string.

### 5.2 Declaration with Initialization

A variable can be declared and assigned a value at the same time:

```go
var name string = "Alex"
var age int = 30
var active bool = true
```

### 5.3 Type Inference

Go can determine a variable's type from its initial value.

For example:

```go
name := "Alex"
age := 30
active := true
```

The compiler infers the types as `string`, `int`, and `bool`, respectively.

Type inference reduces unnecessary declarations while preserving Go's static type checking.

### 5.4 Constants

Constants represent values that cannot be changed after declaration.

For example:

```go
const applicationName = "Example"
const maximumAttempts = 5
```

Constants are useful for values that should remain consistent throughout a program.

A constant's type can be explicit or inferred.

## 6. Working with Strings

A string represents a sequence of bytes conventionally used to store text.

Go strings are immutable. Once a string has been created, its contents cannot be changed directly. Operations that appear to modify a string produce a new string instead.

### 6.1 Declaring Strings

Strings are commonly declared using double quotation marks:

```go
name := "Alex"
message := "Welcome to Go"
```

Go also supports raw string literals using backticks:

```go
message := `This is a raw string.
It can contain multiple lines.`
```

Raw string literals are useful when text contains quotation marks, backslashes, or line breaks.

### 6.2 String Concatenation

The `+` operator joins strings together.

For example:

```go
firstName := "Alex"
lastName := "Smith"

fullName := firstName + " " + lastName
```

The resulting string contains:

```text
Alex Smith
```

Concatenation is useful when constructing messages or combining pieces of text.

### 6.3 Comparing Strings

Strings can be compared using comparison operators.

| Operator | Meaning                  |
|----------|--------------------------|
| `==`     | Equal to                 |
| `!=`     | Not equal to             |
| `<`      | Less than                |
| `>`      | Greater than             |
| `<=`     | Less than or equal to    |
| `>=`     | Greater than or equal to |

For example:

```go
name := "Alex"

if name == "Alex" {
    fmt.Println("Name matches")
}
```

String comparisons are case-sensitive.

For example, `"Go"` and `"go"` are different strings.

### 6.4 Common String Operations

Go provides the `strings` package for common string operations.

Import the package:

```go
import "strings"
```

Some useful functions include:

| Function                          | Purpose                                                 |
|-----------------------------------|---------------------------------------------------------|
| `strings.TrimSpace(s)`            | Removes leading and trailing whitespace.                |
| `strings.ToUpper(s)`              | Converts text to uppercase.                             |
| `strings.ToLower(s)`              | Converts text to lowercase.                             |
| `strings.Contains(s, substr)`     | Checks whether a string contains another string.        |
| `strings.HasPrefix(s, prefix)`    | Checks whether a string begins with a specified prefix. |
| `strings.HasSuffix(s, suffix)`    | Checks whether a string ends with a specified suffix.   |
| `strings.ReplaceAll(s, old, new)` | Replaces all occurrences of one substring with another. |

For example:

```go
message := "  Hello, Go!  "

cleanMessage := strings.TrimSpace(message)
```

The resulting value is:

```text
Hello, Go!
```

These functions are particularly useful when processing user input or preparing data for an API.

### 6.5 String Length and Characters

The built-in `len` function returns the number of bytes in a string.

For example:

```go
message := "Hello"

length := len(message)
```

The result is `5`.

However, a string's byte length is not necessarily the same as its number of characters.

Go strings use UTF-8 encoding. A character outside the ASCII range may occupy multiple bytes.

When you need to count Unicode code points, use the `unicode/utf8` package:

```go
import "unicode/utf8"

message := "café"

characterCount := utf8.RuneCountInString(message)
```

This distinction is important when processing international text.

For this course, remember:

- `len(s)` counts bytes.
- `utf8.RuneCountInString(s)` counts Unicode code points.

A Unicode code point is not always equivalent to a user-perceived character, because some displayed characters consist of multiple code points.

## 7. Working with Booleans

A Boolean represents a logical value.

Go has two Boolean values:

```go
true
false
```

Boolean values are represented by the `bool` type.

### 7.1 Declaring Boolean Variables

For example:

```go
var active bool = true
var authenticated bool = false
```

Boolean variables are commonly used to represent states, permissions, and conditions.

### 7.2 Comparison Operations

Comparison operators produce Boolean results.

For example:

```go
age := 21

isAdult := age >= 18
```

The expression evaluates to `true`.

Common comparison operators include:

| Operator | Meaning                  |
|----------|--------------------------|
| `==`     | Equal to                 |
| `!=`     | Not equal to             |
| `<`      | Less than                |
| `>`      | Greater than             |
| `<=`     | Less than or equal to    |
| `>=`     | Greater than or equal to |

### 7.3 Logical Operators

Go provides three logical operators.

| Operator | Name | Description                             |
|----------|------|-----------------------------------------|
| `&&`     | AND  | True when both operands are true.       |
| `\|\|`   | OR   | True when at least one operand is true. |
| `!`      | NOT  | Reverses a Boolean value.               |

Examples:

```go
authenticated := true
authorized := true

canAccess := authenticated && authorized
```

Both conditions must be true for `canAccess` to be true.

Another example:

```go
isAdmin := false
isManager := true

hasElevatedAccess := isAdmin || isManager
```

At least one condition must be true.

The NOT operator reverses a Boolean value:

```go
active := true

inactive := !active
```

### 7.4 Boolean Expressions

Boolean expressions are frequently used in conditional statements.

For example:

```go
age := 25
hasPermission := true

if age >= 18 && hasPermission {
    fmt.Println("Access granted")
}
```

The expression combines an integer comparison with a Boolean value.

This is a common pattern in application development, particularly when implementing authorization and validation rules.

## 8. Working with Integers

The `int` type represents signed integer values.

Integers are commonly used for:

- Counters.
- Quantities.
- Indexes.
- Identifiers.
- Calculations.
- Age and other whole-number measurements.

### 8.1 Declaring Integers

An integer can be declared explicitly:

```go
var age int = 30
```

Or using type inference:

```go
age := 30
```

Go also provides additional integer types, including:

- `int8`
- `int16`
- `int32`
- `int64`
- `uint`
- `uint8`
- `uint16`
- `uint32`
- `uint64`

For this lesson, the focus is on `int`.

The size of `int` depends on the target architecture. It is generally 32 bits on 32-bit systems and 64 bits on 64-bit systems.

### 8.2 Arithmetic Operators

Go supports the standard arithmetic operators.

| Operator | Operation      | Example  |
|----------|----------------|----------|
| `+`      | Addition       | `10 + 5` |
| `-`      | Subtraction    | `10 - 5` |
| `*`      | Multiplication | `10 * 5` |
| `/`      | Division       | `10 / 5` |
| `%`      | Remainder      | `10 % 3` |

Integer division discards the fractional portion.

For example:

```go
result := 7 / 2
```

The result is `3`, not `3.5`.

The remainder operator returns the remainder of integer division:

```go
remainder := 7 % 2
```

The result is `1`.

### 8.3 Increment and Decrement

Go provides increment and decrement statements:

```go
count := 0

count++
count--
```

The increment operator increases the value by one.

The decrement operator decreases the value by one.

Unlike some other programming languages, Go does not allow `++` or `--` to be used as expressions.

### 8.4 Integer Comparisons

Integers can be compared using the same comparison operators introduced earlier.

For example:

```go
first := 10
second := 20

isSmaller := first < second
```

The result is a Boolean value.

This illustrates how different primitive types work together: integer comparisons produce Boolean results.

## 9. Type Conversion

Go does not automatically convert between different numeric types.

When converting between compatible types, you must explicitly specify the destination type.

For example:

```go
var count int = 10

var value int64 = int64(count)
```

The conversion is written using the destination type followed by the value in parentheses.

### 9.1 Integer Conversion

For example:

```go
var value int = 42
var converted int64 = int64(value)
```

This converts an `int` value into an `int64`.

When converting between integer types with different ranges, information can be lost if the original value cannot be represented by the destination type.

### 9.2 Converting Integers to Strings

Converting an integer to a string requires more than a direct type conversion.

For example:

```go
import "strconv"

number := 42
text := strconv.Itoa(number)
```

The `strconv.Itoa` function converts an integer into its decimal string representation.

A direct conversion such as:

```go
text := string(number)
```

does not produce the decimal representation of the number. It converts the integer to a Unicode code point.

Use the appropriate conversion function for the operation you intend to perform.

### 9.3 Converting Strings to Integers

The `strconv.Atoi` function converts a string into an integer.

For example:

```go
import "strconv"

text := "42"

number, err := strconv.Atoi(text)
```

The function returns two values:

- The converted integer.
- An error indicating whether conversion succeeded.

Go commonly uses this result-and-error pattern when an operation can fail.

For example, converting `"42"` succeeds, while converting `"hello"` produces an error.

You will explore error handling in greater detail later in the course.

## 10. Using Primitive Types in Functions

Primitive types are frequently used as function parameters and return values.

Consider the following function declaration:

```go
func IsAdult(age int) bool {
    return age >= 18
}
```

This function:

- Accepts an integer parameter.
- Evaluates a condition.
- Returns a Boolean value.

Another example:

```go
func FormatGreeting(name string) string {
    return "Hello, " + name + "!"
}
```

This function accepts a string and returns a string.

Functions allow primitive types to be used as part of reusable application logic.

You will use this approach in the practical exercises.

## 11. Exercise Environment

You will create a separate Go module for this lesson's exercises.

The supplied test harness will be provided separately. It will evaluate your implementation against requirements that are not fully visible in the exercise materials.

You must not modify, replace, or bypass the supplied test harness.

### 11.1 Create the Exercise Directory

From the root of your course repository, create:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── primitive-types/
```

Navigate into the directory:

```bash
cd modules/03-introduction-to-go/exercises/primitive-types
```

Initialize the module:

```bash
go mod init primitive-types
```

### 11.2 Create the Source File

Create a file named:

```text
primitive_types.go
```

The file must begin with:

```go
package primitives
```

You will implement the functions specified in the following exercises in this file.

### 11.3 Test Harness Location

The instructor will supply a separate test file named:

```text
primitive_types_test.go
```

Save this file in the same directory as `primitive_types.go`.

The test file will use the same package:

```go
package primitives
```

The expected directory structure is:

```text
primitive-types/
├── go.mod
├── primitive_types.go
└── primitive_types_test.go
```

Both Go files belong to the `primitives` package.

You do not need to import your own package in the test file because both files belong to the same package.

### 11.4 Running the Tests

Once the test harness has been supplied and saved, run:

```bash
go test -v ./...
```

The test harness will report which requirements your implementation satisfies and which still need attention.

You should not modify the test file to make tests pass.

## 12. Practical Exercises

Create `primitive_types.go` with the following implementation stubs and complete each function according to its inline requirements.

Do not include completed implementations in your submission until you have attempted each exercise yourself.

```go
package primitives

// FormatGreeting formats a greeting for the given name.
//
// Requirements:
// - Accept a person's name as a string.
// - Remove leading and trailing whitespace.
// - Return a greeting in the format "Hello, <name>!".
// - If the supplied name is empty or contains only whitespace, return "Hello, guest!".
//
// Examples:
// - "Alex"     -> "Hello, Alex!"
// - " Jordan " -> "Hello, Jordan!"
// - ""         -> "Hello, guest!"
// - "   "      -> "Hello, guest!"
func FormatGreeting(name string) string {
	// TODO: Implement FormatGreeting.
	return ""
}

// HasPrefix reports whether text begins with prefix.
//
// Requirements:
// - Accept a string and a prefix.
// - Return true if text begins with the supplied prefix.
// - Return false otherwise.
// - Comparisons must be case-sensitive.
// - An empty prefix is considered a valid prefix (returns true).
func HasPrefix(text string, prefix string) bool {
	// TODO: Implement HasPrefix.
	return false
}

// CanAccess determines whether a user has access based on authentication
// and authorization status.
//
// Requirements:
// - Accept two Boolean values.
// - Return true only when both authenticated and authorized are true.
// - Return false in all other cases.
func CanAccess(authenticated bool, authorized bool) bool {
	// TODO: Implement CanAccess.
	return false
}

// IsValidAge reports whether age falls within the valid inclusive range.
//
// Requirements:
// - Accept an integer representing an age.
// - Return true when age is between 0 and 120, inclusive.
// - Return false for negative values.
// - Return false for values greater than 120.
func IsValidAge(age int) bool {
	// TODO: Implement IsValidAge.
	return false
}

// MaxInt returns the larger of two integers.
//
// Requirements:
// - Accept two integers.
// - Return the larger of the two values.
// - If both values are equal, return that value.
func MaxInt(a int, b int) int {
	// TODO: Implement MaxInt.
	return 0
}

// DescribeAccess combines greeting formatting and access control into a
// single status message.
//
// Requirements:
// - Accept a person's name and two Boolean values (authenticated, authorized).
// - Use FormatGreeting for the greeting portion (using "guest" if name is
//   empty or whitespace-only).
// - Use CanAccess to determine whether access is granted or denied.
// - Return the exact format:
//   - Authorized:   "Hello, Alex! Access granted."
//   - Unauthorized: "Hello, Alex! Access denied."
func DescribeAccess(name string, authenticated bool, authorized bool) string {
	// TODO: Implement DescribeAccess.
	return ""
}
```

## 13. Test Harness Requirements

The instructor will supply the hidden test harness separately.

The harness will evaluate the required functions and their behavior.

The test coverage will include:

| Function         | Areas evaluated                                                                        |
|------------------|----------------------------------------------------------------------------------------|
| `FormatGreeting` | Normal names, leading and trailing whitespace, empty strings, whitespace-only strings. |
| `HasPrefix`      | Matching prefixes, nonmatching prefixes, case sensitivity, empty prefixes.             |
| `CanAccess`      | All combinations of authenticated and authorized states.                               |
| `IsValidAge`     | Valid ages, boundary values, negative values, values above the permitted range.        |
| `MaxInt`         | Positive numbers, negative numbers, equal values, and mixed values.                    |
| `DescribeAccess` | Greeting behavior, access decisions, and combined functionality.                       |

The hidden test harness will verify the required behavior. Passing the tests is necessary to complete the exercise.

## 14. Running and Validating Your Implementation

Once you have created your source file and received the test harness, use the following commands.

Format your source code:

```bash
gofmt -w .
```

Run static analysis:

```bash
go vet ./...
```

Run the tests:

```bash
go test -v ./...
```

All supplied tests must pass.

If a test fails:

1. Read the failure message.
2. Identify the function being tested.
3. Review the requirements for that function.
4. Correct your implementation.
5. Run the tests again.

Do not change the supplied test harness to accommodate your implementation.

## 15. Expected Deliverables

Your completed exercise should contain:

```text
primitive-types/
├── go.mod
├── primitive_types.go
└── primitive_types_test.go
```

Your implementation must:

- Contain all required function declarations.
- Use the specified function signatures.
- Follow the stated behavioral requirements.
- Pass the supplied hidden test harness.
- Pass `go vet ./...`.
- Be formatted using `gofmt`.

## 16. Lesson Completion Criteria

You have completed this lesson when you can:

- Explain the purpose of primitive data types.
- Declare and initialize strings, Booleans, and integers.
- Explain the zero values of these types.
- Perform basic string operations.
- Use Boolean comparison and logical operators.
- Perform integer arithmetic and comparisons.
- Convert compatible values between types.
- Use primitive types as function parameters and return values.
- Implement the required exercise functions.
- Pass the supplied hidden test harness.

Commit your completed exercise to your Module 03 development branch:

```bash
git add modules/03-introduction-to-go/exercises/primitive-types/
git commit -m "Add primitive types exercises"
git push
```

## 17. Next Lesson

The next lesson is **Lesson 05: Data Structures**.

You will build on the primitive types introduced here and learn how Go organizes collections of values using:

- Arrays.
- Slices.
- Maps.
- Structs.

The lesson will include practical exercises evaluated using a separately supplied hidden test harness.

| [← Previous: Lesson 03](03-introduction-to-go-syntax.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-data-structures.md) |
|:---------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------:|
