| [← Previous: Lesson 08](08-concurrency-goroutines-and-channels.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 10 →](10-review.md) |
|:-------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 03: Introduction to Go
## Lesson 09: Input and Output in Go

## 1. Introduction

Applications need to receive input, process information, and produce output. In a distributed application, this includes reading data from users, receiving information from other services, writing logs, and working with files.

Go provides a standard library with packages for handling these operations. Some of the most commonly used packages are:

- `fmt`: Formatted input and output.
- `bufio`: Buffered input and output.
- `os`: Operating-system functionality, including file access and standard input/output.
- `io`: General-purpose input and output interfaces.
- `strings`: Working with string data.

In this lesson, you will learn how to use these packages to perform basic input and output operations.

You will also implement functions that read and write data using Go's standard library. The exercise will be evaluated using a separately supplied test harness.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

1. Use `fmt` to display formatted output.
2. Read input from standard input.
3. Understand the difference between buffered and unbuffered input.
4. Use `bufio.Scanner` to read input line by line.
5. Use `io.Reader` and `io.Writer` interfaces.
6. Read data from files.
7. Write data to files.
8. Handle input/output errors.
9. Implement and test basic input/output functions.

## 3. Prerequisites

Before starting this lesson, you should have:

- Completed Lessons 01–08 of this module.
- A working Go installation.
- A functioning Go development environment.
- An understanding of functions, interfaces, structs, and methods.
- Experience using Go's standard library.
- Experience running Go tests using `go test`.

## 4. Standard Output

Standard output is the normal destination for information produced by a program. In a command-line application, this is typically the terminal.

Go provides several functions in the `fmt` package for writing output.

### 4.1 Using Println

The `fmt.Println` function writes one or more values to standard output, separating multiple values with spaces and adding a newline.

```go
package main

import "fmt"

func main() {
    fmt.Println("Hello, Go!")
    fmt.Println("The answer is", 42)
}
```

### 4.2 Using Printf

The `fmt.Printf` function provides formatted output using format verbs.

```go
package main

import "fmt"

func main() {
    name := "Alice"
    age := 30

    fmt.Printf("Name: %s\n", name)
    fmt.Printf("Age: %d\n", age)
}
```

Common format verbs include:

| Verb | Description                       |
|------|-----------------------------------|
| `%s` | String                            |
| `%d` | Integer                           |
| `%f` | Floating-point number             |
| `%t` | Boolean                           |
| `%v` | Default representation of a value |
| `%T` | Type of a value                   |
| `%q` | Quoted string representation      |
| `%%` | Literal percent sign              |

### 4.3 Using Sprintf

The `fmt.Sprintf` function creates a formatted string instead of writing directly to standard output.

```go
message := fmt.Sprintf("Hello, %s!", "Alice")
```

The resulting string can be stored, returned from a function, or written somewhere else.

This distinction is important when developing reusable application components. A function that creates a string does not necessarily need to decide where that string will be displayed.

## 5. Standard Input

Standard input is the normal source of information provided to a command-line application. It is typically connected to the terminal, although it can also receive redirected data from another process or file.

Go exposes standard input through `os.Stdin`.

### 5.1 Reading Input with fmt

The `fmt.Scanln` function reads input from standard input.

```go
package main

import (
    "fmt"
    "os"
)

func main() {
    var name string

    fmt.Print("Enter your name: ")

    _, err := fmt.Fscanln(os.Stdin, &name)
    if err != nil {
        fmt.Println("Unable to read input:", err)
        return
    }

    fmt.Println("Hello,", name)
}
```

The `&` operator passes the address of the variable so that the scanning function can store the input value in it.

Input operations can fail. Applications should check returned errors rather than assuming that input was successfully received.

### 5.2 Reading a Complete Line with bufio

The `bufio` package provides buffered input and output functionality.

A scanner can read standard input one line at a time:

```go
package main

import (
    "bufio"
    "fmt"
    "os"
)

func main() {
    scanner := bufio.NewScanner(os.Stdin)

    fmt.Print("Enter a message: ")

    if scanner.Scan() {
        message := scanner.Text()
        fmt.Println("You entered:", message)
    }

    if err := scanner.Err(); err != nil {
        fmt.Println("Input error:", err)
    }
}
```

The scanner reads a line and makes its contents available through `Text()`.

By default, `bufio.Scanner` splits input into lines and removes the line-ending delimiter.

The scanner also has a default maximum token size. If your application needs to process unusually long lines, you may need to configure its buffer using `Scanner.Buffer`.

### 5.3 Scanner Versus Reader

The `bufio` package also provides `bufio.Reader`, which supports more flexible reading operations.

For example:

```go
reader := bufio.NewReader(os.Stdin)

line, err := reader.ReadString('\n')
```

This reads input through the newline character.

Unlike `Scanner.Text()`, `ReadString('\n')` includes the delimiter in the returned string when it is present.

| Feature            | bufio.Scanner                              | bufio.Reader                            |
|--------------------|--------------------------------------------|-----------------------------------------|
| Typical use        | Reading tokens or lines                    | More flexible reading                   |
| Line delimiter     | Removed from returned text                 | Can be retained                         |
| Maximum token size | Has a default limit that can be configured | Does not use Scanner's token-size limit |
| Common operation   | `Scan()` and `Text()`                      | `ReadString()` and `ReadBytes()`        |

Choose the approach that best fits the input format and requirements.

## 6. The io Package

The `io` package provides interfaces and functions for working with data streams.

Two particularly important interfaces are `io.Reader` and `io.Writer`.

### 6.1 io.Reader

The `io.Reader` interface represents a source from which data can be read.

Its method signature is:

```go
type Reader interface {
    Read(p []byte) (n int, err error)
}
```

A reader places data into a supplied byte slice and reports how many bytes were read.

Many standard library types implement this interface, including:

- Files opened using `os.Open`.
- Buffered readers.
- String readers.
- Network connections.

For example:

```go
reader := strings.NewReader("Hello, Go!")

buffer := make([]byte, 5)

n, err := reader.Read(buffer)
if err != nil && err != io.EOF {
    panic(err)
}

fmt.Println(string(buffer[:n]))
```

This reads up to five bytes from the string reader.

### 6.2 io.Writer

The `io.Writer` interface represents a destination to which data can be written.

Its method signature is:

```go
type Writer interface {
    Write(p []byte) (n int, err error)
}
```

A writer accepts a byte slice and reports how many bytes were written.

Many standard library types implement this interface, including:

- Files.
- Standard output.
- Buffered writers.
- Network connections.
- In-memory buffers.

For example:

```go
var buffer bytes.Buffer

_, err := buffer.Write([]byte("Hello, Go!"))
if err != nil {
    panic(err)
}

fmt.Println(buffer.String())
```

The `bytes.Buffer` type provides an in-memory destination for written data.

### 6.3 Why Interfaces Matter

Using `io.Reader` and `io.Writer` allows functions to work with many different input and output sources.

For example, a function accepting an `io.Reader` can receive data from a file, a string, a network connection, or an in-memory test reader.

This is useful when developing APIs and services because it separates the processing of data from the location where that data originates.

It also makes functions easier to test.

## 7. Reading and Writing Files

The `os` package provides functions for interacting with files and the operating system.

### 7.1 Reading a File

The `os.ReadFile` function reads the entire contents of a file.

```go
package main

import (
    "fmt"
    "os"
)

func main() {
    data, err := os.ReadFile("example.txt")
    if err != nil {
        fmt.Println("Unable to read file:", err)
        return
    }

    fmt.Println(string(data))
}
```

The function returns a byte slice containing the file contents.

The contents can be converted to a string when working with text files.

### 7.2 Writing a File

The `os.WriteFile` function writes data to a file.

```go
package main

import "os"

func main() {
    content := []byte("Hello, Go!\n")

    err := os.WriteFile("example.txt", content, 0644)
    if err != nil {
        panic(err)
    }
}
```

The final argument specifies the file permissions used when a new file is created.

The mode `0644` gives the owner read/write permissions and other users read permissions, subject to the operating system's permission rules.

If the file already exists, `os.WriteFile` truncates it before writing the new contents.

### 7.3 Opening and Closing Files

For more control over file operations, use `os.Open` and `os.Create`.

```go
file, err := os.Open("example.txt")
if err != nil {
    panic(err)
}
defer file.Close()
```

The `defer` statement schedules the file to be closed when the surrounding function returns.

For writing:

```go
file, err := os.Create("output.txt")
if err != nil {
    panic(err)
}
defer file.Close()
```

`os.Create` creates or truncates a file for writing.

When working with files, resources should be closed when they are no longer required.

## 8. Handling Input and Output Errors

Input and output operations can fail for several reasons:

- A requested file does not exist.
- The application does not have permission to access a file.
- A disk or device error occurs.
- A reader encounters an unexpected error.
- A writer cannot complete an operation.

Go uses the `error` interface to report these conditions.

A typical operation follows this pattern:

```go
data, err := os.ReadFile("example.txt")
if err != nil {
    return err
}
```

A function should normally return an error to its caller when it cannot complete the requested operation.

The caller can then decide how to handle the failure.

For more information about an error, the `fmt.Errorf` function can add context:

```go
return fmt.Errorf("unable to read configuration: %w", err)
```

The `%w` verb wraps the original error, allowing callers to inspect it using functions such as `errors.Is` and `errors.As`.

Do not silently ignore errors from input and output operations.

## 9. Exercise: Basic Input and Output

In this exercise, you will implement functions that read and write data using Go's standard library.

The exercise will cover:

1. Reading lines from an input source.
2. Writing lines to an output destination.
3. Reading an entire file.
4. Writing data to a file.

The instructor will supply a separate test harness.

### 9.1 Exercise Setup

Create the following directory structure:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── input-output/
            ├── go.mod
            ├── input_output.go
            └── input_output_test.go
```

Create the module:

```bash
cd modules/03-introduction-to-go/exercises
mkdir input-output
cd input-output

go mod init input-output
```

Create `input_output.go` with the following initial structure.

### 9.2 Implementation Stubs

**File: `input_output.go`**

```go
package inputoutput

import "io"

// ReadLines reads all lines from the supplied reader.
//
// Requirements:
// - Accept any value implementing io.Reader.
// - Read the input one line at a time.
// - Return each line as a separate string.
// - Do not include newline characters in the returned strings.
// - Preserve empty lines.
// - Preserve the original order of the lines.
// - Return an initialized empty slice when the input contains no lines.
// - Return an error if the reader is nil.
// - Return any input error encountered while reading.
// - Do not close the supplied reader.
func ReadLines(reader io.Reader) ([]string, error) {
    return nil, nil
}

// WriteLines writes the supplied strings to the provided writer.
//
// Requirements:
// - Accept any value implementing io.Writer.
// - Write each string on a separate line.
// - Append a newline after every string, including the last one.
// - Preserve the order of the supplied strings.
// - Return nil when the input slice is empty and no write is necessary.
// - Return an error if the writer is nil.
// - Return any error encountered while writing.
// - Do not close the supplied writer.
func WriteLines(writer io.Writer, lines []string) error {
    return nil
}

// ReadFile reads the complete contents of the specified file.
//
// Requirements:
// - Use the supplied file path.
// - Return the complete file contents as a string.
// - Return an error if the file does not exist or cannot be read.
// - Return an empty string when the file exists but contains no data.
// - Do not suppress file access errors.
func ReadFile(path string) (string, error) {
    return "", nil
}

// WriteFile writes the supplied content to the specified file.
//
// Requirements:
// - Use the supplied file path.
// - Write the complete content to the file.
// - Create the file if it does not exist.
// - Replace the existing contents if the file already exists.
// - Use file permissions of 0644 when creating a new file.
// - Return an error if the file cannot be created or written.
// - Return nil when the write completes successfully.
func WriteFile(path string, content string) error {
    return nil
}
```

The comments describe the expected behavior. Do not change the function signatures.

### 9.3 Implementation Requirements

| Function     | Required concepts                                         |
|--------------|-----------------------------------------------------------|
| `ReadLines`  | `io.Reader`, `bufio.Scanner`, error handling              |
| `WriteLines` | `io.Writer`, formatted or buffered output, error handling |
| `ReadFile`   | `os.ReadFile`, byte slices, string conversion             |
| `WriteFile`  | `os.WriteFile`, file permissions, error handling          |

For `ReadLines`, remember that `bufio.Scanner` removes line delimiters when using its default split function.

For `WriteLines`, make sure the output contains a newline after each supplied string.

For the file functions, use the standard library rather than implementing operating-system file access yourself.

### 9.4 Testing

The instructor will supply `input_output_test.go` separately.

The test harness will verify:

- Reading multiple lines.
- Reading a single line.
- Reading empty input.
- Preserving blank lines and line order.
- Handling nil readers and writers.
- Writing multiple lines.
- Writing empty input.
- Reading existing files.
- Handling empty files.
- Handling missing files.
- Creating new files.
- Replacing existing file contents.
- Returning errors when file operations fail.

The file tests should use temporary directories and files so that they do not depend on files outside the exercise.

Do not modify the supplied test harness to make your implementation pass.

Run the following commands from the exercise directory:

```bash
gofmt -w .
go vet ./...
go test -v ./...
```

## 10. Best Practices for Input and Output

When working with input and output in Go, follow these practices:

1. Use `fmt` for straightforward formatted input and output.
2. Use `bufio.Scanner` for convenient line-based input.
3. Use `bufio.Reader` when more flexible reading behavior is required.
4. Accept `io.Reader` and `io.Writer` when a function should work with multiple data sources or destinations.
5. Check errors returned by input and output operations.
6. Close files and other resources when they are no longer required.
7. Use `os.ReadFile` and `os.WriteFile` for straightforward whole-file operations.
8. Avoid assuming that input will always be valid.
9. Keep file paths configurable rather than hardcoding application-specific locations.
10. Use temporary files and directories when testing file operations.

## 11. Expected Deliverables

When you complete this lesson, your exercise directory should contain:

```text
input-output/
├── go.mod
├── input_output.go
└── input_output_test.go
```

Your implementation must:

- Compile successfully.
- Pass all supplied tests.
- Pass `go vet`.
- Follow Go formatting conventions.
- Meet all documented function requirements.
- Handle errors without silently ignoring failed operations.

## 12. Lesson Completion Criteria

This lesson is complete when you can:

- Produce formatted output using `fmt`.
- Read input from standard input.
- Explain the difference between `bufio.Scanner` and `bufio.Reader`.
- Explain the purpose of `io.Reader` and `io.Writer`.
- Read and write files using the `os` package.
- Handle common input and output errors.
- Implement the four required functions.
- Pass the supplied test harness.

Commit your completed exercise to your development branch and push the changes to GitHub.

## 13. Next Lesson

The next lesson is the **Module 03 Review**.

You will review the Go language concepts introduced throughout this module, verify your completed exercises, and prepare your work for submission through the course's GitHub pull-request workflow.

| [← Previous: Lesson 08](08-concurrency-goroutines-and-channels.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 10 →](10-review.md) |
|:-------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
