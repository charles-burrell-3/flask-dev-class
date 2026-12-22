| [← Previous: Lesson 01](01-installing-go.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-introduction-to-go-syntax.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 02: Creating and Executing Go Programs

## 1. Introduction

Now that the Go toolchain is installed, the next step is to use it to create and execute Go programs.

Go is a compiled programming language. Developers write source code in files with a `.go` extension. The Go toolchain can compile these files into executable programs or run them directly during development.

In this lesson, you will create your first Go program, execute it from the command line, and explore the basic organization of a Go project.

This lesson introduces the mechanics of writing and running Go programs. The language syntax itself will be explored in greater detail in the next lesson.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain the basic process of creating and executing a Go program.
- Create a Go source file.
- Identify the purpose of a package declaration and the `main` function.
- Execute a Go program using `go run`.
- Compile a Go program using `go build`.
- Identify the executable produced by the Go compiler.
- Create and initialize a Go module.
- Organize source files within a basic Go project.
- Use the Go toolchain to inspect and validate a project.

## 3. Prerequisites

Before beginning this lesson, you should have:

- Completed Lesson 01: Installing Go.
- A working Go installation.
- Visual Studio Code installed.
- Access to the course GitHub repository.
- A basic understanding of navigating directories using a command-line interface.

You should be working on the development branch created for Module 03:

```bash
git branch
```

The current branch should be:

```text
module-03-introduction-to-go
```

If you are not on this branch, switch to it before continuing.

## 4. Understanding a Go Program

A Go program is written in one or more source files. Each source file uses the `.go` extension.

A basic executable Go program contains two important elements:

1. A package declaration.
2. A `main` function within the `main` package.

Consider the following example:

```go
package main

func main() {
    println("Hello, Go!")
}
```

This program contains a package declaration and a function.

### 4.1 Package Declaration

Every Go source file begins with a package declaration.

```go
package main
```

A package groups related Go source files together.

The `main` package has a special purpose: it identifies a program that can be executed directly.

Other packages are generally created to provide reusable functionality that can be imported by other packages.

### 4.2 The Main Function

An executable Go program must contain a function named `main` in the `main` package.

```go
func main() {
    println("Hello, Go!")
}
```

The Go runtime begins executing the program by calling this function.

For now, think of the `main` function as the entry point of an executable program.

### 4.3 Statements and Functions

The example includes a statement that prints text:

```go
println("Hello, Go!")
```

Go provides built-in functions such as `println` for basic diagnostic output. Later lessons will introduce the `fmt` package and its formatted input and output functions.

You do not need to understand every detail of the example yet. The next lesson will examine Go syntax more closely.

## 5. Creating Your First Go Program

You will now create a simple Go program using Visual Studio Code.

### 5.1 Create a Project Directory

Create a directory for the exercise.

From the root of your course repository, create the following directory:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── first-program/
```

You can create the directory using your file manager or command line.

From the root of the repository, the following command works on macOS, Linux, and PowerShell:

```bash
mkdir -p modules/03-introduction-to-go/exercises/first-program
```

Navigate into the directory:

```bash
cd modules/03-introduction-to-go/exercises/first-program
```

### 5.2 Initialize a Go Module

A Go module is a collection of related Go packages managed together.

Modules provide a way to identify a project and manage its dependencies.

Initialize the exercise directory as a Go module:

```bash
go mod init first-program
```

This creates a file named `go.mod`.

Your directory should now contain:

```text
first-program/
└── go.mod
```

The `go.mod` file identifies the module and records the Go version and dependency information.

For this introductory exercise, the module name `first-program` is sufficient. Later lessons will introduce more detailed module naming conventions.

### 5.3 Create a Go Source File

Open the `first-program` directory in Visual Studio Code.

Create a new file named:

```text
main.go
```

Add the following content:

```go
package main

func main() {
    println("Hello, Go!")
}
```

Save the file.

Your project should now look like this:

```text
first-program/
├── go.mod
└── main.go
```

The `main.go` file contains the source code for your program.

## 6. Executing a Go Program

The Go toolchain provides several commands for working with programs.

The two commands you will use most frequently are:

- `go run`
- `go build`

### 6.1 Using go run

The `go run` command compiles and executes a Go program.

From the directory containing `main.go`, execute:

```bash
go run .
```

The program should produce:

```text
Hello, Go!
```

You can also specify the source file directly:

```bash
go run main.go
```

Both commands execute the program.

For this course, prefer `go run .` when working with a Go module containing the program you want to execute.

### 6.2 Understanding the Execution Process

When you execute:

```bash
go run .
```

The Go toolchain performs several operations:

1. Locates the Go source files in the current package.
2. Checks the source code for errors.
3. Compiles the source code.
4. Executes the resulting program.
5. Displays the program's output.

The executable produced during this process is managed by the Go toolchain. You do not need to create or manage it manually.

### 6.3 What Happens When the Program Contains an Error?

The Go compiler checks your source code before executing it.

For example, suppose you accidentally remove a closing brace from the program.

The Go toolchain will report an error rather than executing the program.

Compiler errors identify problems that must be corrected before the program can run.

When an error occurs:

1. Read the compiler error message.
2. Identify the file and line associated with the error.
3. Correct the source code.
4. Save the file.
5. Execute the program again.

Learning to interpret compiler errors is an important part of programming.

## 7. Compiling a Go Program

The `go build` command compiles a Go program and produces an executable file.

From the `first-program` directory, execute:

```bash
go build
```

This creates an executable in the current directory.

The executable name is based on the module directory name.

For this exercise, the resulting directory will resemble:

```text
first-program/
├── first-program
├── go.mod
└── main.go
```

On Windows, the executable will have an `.exe` extension:

```text
first-program.exe
```

### 7.1 Executing the Compiled Program

You can execute the compiled program directly.

On macOS or Linux:

```bash
./first-program
```

On Windows PowerShell:

```powershell
.\first-program.exe
```

The output should be:

```text
Hello, Go!
```

Unlike `go run`, this executes the executable that was created by `go build`.

### 7.2 go run Compared with go build

The two commands serve different purposes.

| Command                   | Purpose                                            | Result                                                                               |
|---------------------------|----------------------------------------------------|--------------------------------------------------------------------------------------|
| `go run .`                | Compile and execute a program during development.  | Program executes without requiring you to manage the executable.                     |
| `go build`                | Compile a program into an executable.              | Creates an executable file.                                                          |
| `go build -o application` | Compile a program and specify the executable name. | Creates an executable named `application` (with the appropriate platform extension). |

You will use `go run` frequently while developing and testing programs. You will use `go build` when you need to produce an executable.

## 8. Working with Multiple Source Files

Go programs can contain multiple source files within the same package.

This allows developers to organize related functionality into separate files.

For example:

```text
first-program/
├── go.mod
├── main.go
└── message.go
```

Both files can belong to the `main` package.

The `main.go` file contains the program entry point, while `message.go` can contain additional functionality.

When multiple source files belong to the same package, the Go toolchain compiles them together.

You can execute the package using:

```bash
go run .
```

You do not need to list each source file individually.

### 8.1 Package Consistency

Source files in the same directory generally belong to the same package.

For example, both files could begin with:

```go
package main
```

A source file in the same directory cannot declare a different package name from the other source files in that directory, except for special test-file conventions.

This is an important organizational rule that will become more relevant as your programs grow.

## 9. Understanding go.mod

When you initialized the project, Go created a `go.mod` file.

A simplified example might look like this:

```go
module first-program

go 1.XX
```

The actual Go version will depend on the version installed on your computer.

The `go.mod` file identifies the module and records information about its Go version and dependencies.

You should commit this file to your repository.

It allows other developers to work with the same module and helps Go manage its dependencies.

Do not manually change the Go version in this file unless you understand the compatibility implications.

## 10. Basic Go Toolchain Commands

The Go toolchain includes commands for common development activities.

The following table summarizes commands you should become familiar with.

| Command         | Purpose                                  |
|-----------------|------------------------------------------|
| `go version`    | Display the installed Go version.        |
| `go env`        | Display Go environment settings.         |
| `go mod init`   | Initialize a new Go module.              |
| `go run .`      | Compile and execute the current package. |
| `go build`      | Compile the current package.             |
| `go fmt ./...`  | Format Go source files in the module.    |
| `go vet ./...`  | Examine code for suspicious constructs.  |
| `go test ./...` | Execute tests throughout the module.     |

Testing will be covered in the context of the practical exercises in later lessons.

You should understand what the commands do, but you are not expected to master all of them in this lesson.

## 11. Exercise: Create and Execute a Go Program

### Exercise Objective

Create a small Go application, organize its source files, and demonstrate that you can execute and compile it.

Unlike later exercises, this introductory exercise does not use a hidden test harness. Its purpose is to establish familiarity with the Go toolchain.

### Exercise A: Create the Project

Create the following directory within your course repository:

```text
modules/03-introduction-to-go/exercises/program-exercise/
```

Navigate into the directory and initialize a Go module:

```bash
go mod init program-exercise
```

Create the following source file:

```text
main.go
```

The file must:

- Declare the `main` package.
- Contain a `main` function.
- Print the text `Go program running`.

Do not copy the completed program from the earlier example. Create the program yourself using the requirements above.

### Exercise B: Execute the Program

Execute the program using:

```bash
go run .
```

Verify that the output matches the exercise requirement.

### Exercise C: Compile the Program

Compile the program:

```bash
go build
```

Execute the resulting executable.

Verify that the compiled program produces the same output as the program executed with `go run`.

### Exercise D: Add a Second Source File

Create a second Go source file:

```text
information.go
```

This file must:

- Belong to the same package as `main.go`.
- Contain a separate function.
- Provide a simple piece of information about the application.

Update `main.go` so that the application uses the functionality provided by the second source file.

Execute the program again.

**Note:** The detailed syntax required to implement this exercise will be covered in the next lesson. You may refer to the earlier example when necessary.

### Exercise E: Inspect the Project

Inspect the project directory and verify that it contains:

```text
program-exercise/
├── go.mod
├── main.go
└── information.go
```

You may also see the compiled executable created by `go build`.

Run the following commands:

```bash
go fmt ./...
go vet ./...
go build
```

Correct any problems reported by the Go toolchain.

## 12. Expected Deliverables

Your completed exercise should contain:

- A valid `go.mod` file.
- A `main.go` file containing the program entry point.
- An `information.go` file containing additional functionality.
- A program that executes successfully using `go run .`.
- A program that compiles successfully using `go build`.
- Source files formatted using Go's formatting tools.

The exercise directory should be:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── program-exercise/
            ├── go.mod
            ├── main.go
            └── information.go
```

Do not commit generated executables to the course repository.

## 13. Lesson Completion Criteria

You have completed this lesson when you can:

- Create a Go project directory.
- Initialize a Go module.
- Create Go source files.
- Explain the purpose of the `main` package and `main` function.
- Execute a program using `go run`.
- Compile a program using `go build`.
- Execute the compiled program.
- Organize related source files within the same package.
- Use basic Go toolchain commands.
- Complete the practical exercise.

Commit your completed exercise to your Module 03 development branch.

From the root of the course repository:

```bash
git add modules/03-introduction-to-go/exercises/program-exercise/
git commit -m "Add Go program execution exercise"
git push
```

## 14. Next Lesson

The next lesson is **Lesson 03: Introduction to Go Syntax**.

In that lesson, you will examine the basic structure of Go programs in greater detail, including:

- Variables and constants.
- Functions.
- Imports.
- Expressions and statements.
- Conditional statements.
- Loops.
- Scope and visibility.

The objective is to develop a working understanding of Go syntax before introducing the language's primitive types and data structures.

| [← Previous: Lesson 01](01-installing-go.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-introduction-to-go-syntax.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|
