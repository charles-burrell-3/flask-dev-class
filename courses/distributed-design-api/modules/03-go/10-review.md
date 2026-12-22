| [← Previous: Lesson 09](09-input-and-output-in-go.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 10: Review

## 1. Introduction

This lesson reviews the Go programming concepts, tools, and development practices introduced throughout Module 03.

You will revisit the work completed in each lesson, verify that your exercises and supplied test harnesses pass, and prepare your work for submission through the course's GitHub workflow.

By completing this review, you should be able to demonstrate a foundational understanding of Go and be prepared to use it to develop API applications in the next module.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Install and use the Go toolchain.
- Create, execute, and compile Go programs.
- Recognize and use fundamental Go syntax.
- Work with strings, booleans, and integers.
- Select and use appropriate Go data structures.
- Define custom types and methods.
- Apply object-oriented design principles using Go.
- Use goroutines and channels for concurrent programming.
- Perform basic input and output operations.
- Test, format, and validate Go code.
- Manage and submit development work using Git and GitHub.

## 3. Module Review

The following table summarizes the lessons completed in this module.

| Lesson | Topic                                | Key Concepts                                                              |
|--------|--------------------------------------|---------------------------------------------------------------------------|
| 01     | Installing Go                        | Go toolchain, environment variables, Go installation, VS Code integration |
| 02     | Creating and Executing Go Programs   | Source files, packages, modules, `main()`, `go run`, `go build`           |
| 03     | Introduction to Go Syntax            | Variables, constants, functions, conditionals, loops, scope               |
| 04     | Primitive Types                      | Strings, booleans, integers, type conversions                             |
| 05     | Data Structures                      | Arrays, slices, maps, structs                                             |
| 06     | Custom Types and Methods             | Type definitions, methods, receivers, encapsulation                       |
| 07     | Object-Oriented Design Principles    | Interfaces, composition, polymorphism, abstraction                        |
| 08     | Concurrency: Goroutines and Channels | Goroutines, channels, synchronization, concurrent execution               |
| 09     | Input and Output                     | Standard input and output, readers, writers, files, error handling        |
| 10     | Module Review                        | Consolidation, testing, and submission                                    |

## 4. Key Go Concepts

Use the following tables as a reference when reviewing your work.

### 4.1 Go Toolchain

| Command         | Purpose                                          |
|-----------------|--------------------------------------------------|
| `go version`    | Display the installed Go version                 |
| `go env`        | Display Go environment configuration             |
| `go mod init`   | Initialize a Go module                           |
| `go run .`      | Compile and execute a Go program                 |
| `go build`      | Compile a Go program                             |
| `go test ./...` | Run tests in packages beneath the current module |
| `go fmt ./...`  | Format Go packages                               |
| `go vet ./...`  | Identify suspicious constructs in Go code        |

### 4.2 Language Fundamentals

| Concept   | Description                                                  |
|-----------|--------------------------------------------------------------|
| Package   | A collection of Go source files that are compiled together   |
| Module    | A collection of related Go packages managed through `go.mod` |
| Variable  | A named storage location whose value can change              |
| Constant  | A named value that cannot be changed after declaration       |
| Function  | A reusable block of code that performs a task                |
| Type      | Defines the kind of value a variable can hold                |
| Method    | A function associated with a receiver type                   |
| Interface | Defines a set of method requirements                         |
| Struct    | A composite type containing named fields                     |

### 4.3 Data Structures

| Structure | Description                                                | Typical Use                           |
|-----------|------------------------------------------------------------|---------------------------------------|
| Array     | Fixed-length collection of values of the same type         | A collection with a known, fixed size |
| Slice     | Dynamically sized view into an underlying array            | A collection whose size may change    |
| Map       | Collection of key-value pairs                              | Looking up values by a key            |
| Struct    | Collection of named fields, potentially of different types | Representing an entity or object      |

### 4.4 Object-Oriented Design in Go

| Principle     | Go Implementation                               |
|---------------|-------------------------------------------------|
| Encapsulation | Exported and unexported identifiers             |
| Abstraction   | Interfaces                                      |
| Polymorphism  | Different types implementing the same interface |
| Composition   | Combining types and embedding structs           |
| Behavior      | Methods associated with types                   |

Go does not use traditional classes or class-based inheritance. Its type system, interfaces, and composition provide alternative ways to organize and reuse behavior.

### 4.5 Concurrency

| Concept            | Description                                                                    |
|--------------------|--------------------------------------------------------------------------------|
| Goroutine          | Independently scheduled execution of a function                                |
| Channel            | Mechanism for communication between goroutines                                 |
| Buffered channel   | Channel that can hold a limited number of values without an immediate receiver |
| Unbuffered channel | Channel that requires a sender and receiver to synchronize                     |
| `select`           | Waits for communication operations on multiple channels                        |
| `sync.WaitGroup`   | Waits for a collection of goroutines to finish                                 |

### 4.6 Input and Output

| Concept        | Description                                                                   |
|----------------|-------------------------------------------------------------------------------|
| `fmt`          | Formatting and formatted input/output                                         |
| `bufio`        | Buffered input and output operations                                          |
| `io.Reader`    | Interface for reading data                                                    |
| `io.Writer`    | Interface for writing data                                                    |
| `os.ReadFile`  | Reads an entire file                                                          |
| `os.WriteFile` | Creates or replaces a file's contents                                         |
| `defer`        | Schedules a function call for execution when the surrounding function returns |
| `error`        | Built-in interface used to represent errors                                   |

## 5. Exercise Review

Review each exercise completed during this module.

You should be able to explain your implementation, describe the decisions you made, and demonstrate that the supplied test harness passes.

| Lesson | Exercise                 | Review Requirements                                                                 |
|--------|--------------------------|-------------------------------------------------------------------------------------|
| 02     | First Go Program         | Create, execute, and compile a Go program.                                          |
| 03     | Syntax Overview          | Demonstrate variables, functions, conditionals, and loops.                          |
| 04     | Primitive Types          | Pass the supplied tests for strings, booleans, and integers.                        |
| 05     | Data Structures          | Pass the supplied tests for arrays, slices, maps, and structs.                      |
| 06     | Custom Types and Methods | Pass the supplied tests for custom types, methods, and receiver behavior.           |
| 07     | Object-Oriented Design   | Pass the supplied tests for interfaces, implementations, and notification services. |
| 08     | Concurrency              | Pass the supplied tests for goroutines, channels, and concurrent operations.        |
| 09     | Input and Output         | Pass the supplied tests for readers, writers, file operations, and error handling.  |

### 5.1 Verify Your Exercise Files

Confirm that your repository contains the exercise files expected from the module.

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        ├── first-program/
        ├── syntax-overview/
        ├── primitive-types/
        │   ├── go.mod
        │   ├── primitive_types.go
        │   └── primitive_types_test.go
        ├── data-structures/
        │   ├── go.mod
        │   ├── data_structures.go
        │   └── data_structures_test.go
        ├── custom-types-and-methods/
        │   ├── go.mod
        │   ├── custom_types.go
        │   └── custom_types_test.go
        ├── object-oriented-design/
        │   ├── go.mod
        │   ├── notification.go
        │   └── notification_test.go
        ├── concurrency/
        │   ├── go.mod
        │   ├── concurrency.go
        │   └── concurrency_test.go
        └── input-output/
            ├── go.mod
            ├── input_output.go
            └── input_output_test.go
```

Your implementation files should remain separate from the instructor-supplied test harnesses.

Do not modify supplied test files to make an exercise pass.

## 6. Testing and Code Quality

Each exercise directory containing a Go module should be tested independently.

The exercises in this module use separate `go.mod` files. Running `go test ./...` from the course repository root will not automatically run tests inside every nested module.

For each exercise that includes a test harness:

1. Change into the exercise directory.
2. Format the source files.
3. Run the Go vet checks.
4. Run the supplied tests.
5. Resolve any failures before moving on.

For example, to test the primitive types exercise:

```bash
cd modules/03-introduction-to-go/exercises/primitive-types

gofmt -w .
go vet ./...
go test -v ./...
```

Repeat this process for the data structures, custom types, object-oriented design, concurrency, and input/output exercises.

For the concurrency exercise, also run the race detector:

```bash
go test -race ./...
```

### 6.1 Code Quality Checklist

Review your implementations against the following requirements.

- [ ] All Go source files are formatted with `gofmt`.
- [ ] All supplied tests pass.
- [ ] `go vet ./...` reports no unresolved issues.
- [ ] The concurrency exercise passes the race detector.
- [ ] Functions and methods use the required signatures.
- [ ] Errors are handled appropriately.
- [ ] Input data is not modified unless the exercise explicitly requires it.
- [ ] Resources are closed when your code owns them.
- [ ] No unnecessary dependencies have been introduced.
- [ ] Code is readable and consistently named.

Passing the tests is necessary, but it is not the only measure of quality. Your implementation should also be understandable, maintainable, and consistent with Go conventions.

## 7. Knowledge Assessment

Answer the following questions in your own words. Your answers should demonstrate that you understand the concepts rather than simply recalling terminology.

1. What is the difference between a Go package and a Go module?
2. What is the purpose of the `main` package and `main()` function?
3. What is the difference between an array and a slice?
4. When would you choose a map instead of a slice?
5. What is the difference between defining a new type and creating a type alias?
6. What is the difference between a value receiver and a pointer receiver?
7. How does Go implement polymorphism through interfaces?
8. What is composition, and how does it differ from traditional inheritance?
9. What is a goroutine?
10. What problem do channels solve in concurrent Go programs?
11. What is the difference between a buffered and an unbuffered channel?
12. What is the purpose of the `io.Reader` and `io.Writer` interfaces?
13. Why should Go programs handle errors explicitly?
14. What is the purpose of `defer` when working with files?
15. Why should automated tests be kept separate from student implementation code in this course?

## 8. Final Practical Assessment

Before submitting the module, complete the following assessment.

### 8.1 Verify the Go Environment

Run:

```bash
go version
go env
```

Confirm that the Go toolchain is installed and available from your terminal.

### 8.2 Verify Your Programs

- [ ] The first Go program executes successfully.
- [ ] The syntax overview exercise executes successfully.
- [ ] All primitive type tests pass.
- [ ] All data structure tests pass.
- [ ] All custom type and method tests pass.
- [ ] All object-oriented design tests pass.
- [ ] All concurrency tests pass.
- [ ] The concurrency race detector passes.
- [ ] All input and output tests pass.

### 8.3 Review Your Repository

- [ ] All exercise source files are committed.
- [ ] No instructor-supplied test harness has been modified.
- [ ] No generated binaries or temporary files have been committed unnecessarily.
- [ ] No credentials, passwords, or other secrets are present.
- [ ] The module directory contains the expected lesson and exercise files.

## 9. Expected Deliverables

At the end of this module, your repository should contain:

| Deliverable                     | Description                                                       |
|---------------------------------|-------------------------------------------------------------------|
| Go environment                  | A functioning Go toolchain and configured development environment |
| First Go program                | A working executable Go program                                   |
| Syntax exercise                 | A program demonstrating basic Go syntax                           |
| Primitive types exercise        | Implementations passing the supplied primitive type tests         |
| Data structures exercise        | Implementations passing the supplied data structure tests         |
| Custom types exercise           | Implementations passing the supplied custom type and method tests |
| Object-oriented design exercise | A working notification system using interfaces and composition    |
| Concurrency exercise            | Implementations passing the supplied concurrency tests            |
| Input/output exercise           | Implementations passing the supplied input/output tests           |
| Git history                     | Commits documenting the development of the module                 |

## 10. Submit Your Work

Once all exercises and review requirements are complete, submit the module using the GitHub workflow established in Module 02.

### 10.1 Verify Your Development Branch

Confirm that you are working on the Module 03 development branch:

```bash
git branch
```

The expected branch name is:

```text
module-03-introduction-to-go
```

If you are not on the correct branch, switch to it before continuing.

### 10.2 Commit and Push Your Changes

Review your working tree:

```bash
git status
```

Stage and commit your completed module:

```bash
git add modules/03-introduction-to-go/
git commit -m "Complete Module 03: Introduction to Go"
```

Push your development branch:

```bash
git push origin module-03-introduction-to-go
```

### 10.3 Create and Merge a Pull Request

On GitHub:

1. Open the course repository.
2. Create a pull request from `module-03-introduction-to-go` into `main`.
3. Provide a meaningful title and description.
4. Review the changed files.
5. Confirm that required checks pass.
6. Request a review if required.
7. Merge the pull request after approval.

Do not push development changes directly to `main`.

### 10.4 Update Your Local Main Branch

After the pull request has been merged, switch to `main` and pull the latest changes:

```bash
git switch main
git pull origin main
```

Verify that the Module 03 files are present.

### 10.5 Create an Annotated Tag

Create an annotated tag marking the completion of the module:

```bash
git tag -a module-03-complete -m "Complete Module 03: Introduction to Go"
```

Push the tag to GitHub:

```bash
git push origin module-03-complete
```

### 10.6 Delete the Development Branch

After confirming that the pull request has been merged and the tag has been pushed, delete the local development branch:

```bash
git branch -d module-03-introduction-to-go
```

Delete the remote development branch:

```bash
git push origin --delete module-03-introduction-to-go
```

### 10.7 Final Repository Verification

Run:

```bash
git status
git branch -a
git tag
```

Confirm that:

- Your local `main` branch is up to date.
- `CHANGELOG.md` includes a `## [module-03-complete]` summary of Module 03's changes, committed and pushed before tagging.
- The Module 03 completion tag exists.
- The development branch has been deleted locally and remotely.
- Your working tree is clean.

## Live demo

Be ready to walk your instructor through a 3–5 minute live demo of your Module 03 work:

1. Run `go version`, `gofmt -l .`, `go vet ./...`, and `go test -race -v ./...` live in your terminal to prove all Module 03 exercise harnesses pass cleanly without data races.
2. Walk through one interface/struct implementation (e.g., `notification.go`) and one concurrency exercise (`goroutines` + `channels`) in VS Code.
3. Show your `module-03-complete` annotated tag and `CHANGELOG.md` entry on GitHub.
4. Explain how Go achieves polymorphism with interfaces instead of class inheritance, and how channels coordinate goroutines safely.

## 11. Module Completion Criteria

You have completed Module 03 when:

- [ ] The Go toolchain is installed and working.
- [ ] All nine lessons have been completed.
- [ ] All required exercises have been implemented.
- [ ] All supplied test harnesses pass.
- [ ] Code formatting and vet checks are complete.
- [ ] The concurrency race detector passes.
- [ ] The knowledge assessment has been completed.
- [ ] All work has been committed and pushed.
- [ ] The pull request has been reviewed and merged.
- [ ] The `module-03-complete` annotated tag has been created and pushed.
- [ ] Local and remote development branches have been deleted.

## 12. Looking Ahead

In the next module, you will begin applying your Go knowledge to the development of APIs.

The concepts introduced in this module will form the foundation for building application components, defining data structures, handling requests and responses, implementing business logic, and testing API behavior.

You should now have the Go programming foundation needed to begin developing distributed applications.

| [← Previous: Lesson 09](09-input-and-output-in-go.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
