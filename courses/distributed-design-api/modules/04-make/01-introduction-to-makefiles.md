| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-installing-make.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------:|

# Module 04: Make Is Your Friend
## Lesson 01: Introduction to Makefiles

## 1. Introduction

As software projects grow, developers repeatedly execute commands to build, format, validate, and test their code.

For example, working with a Go project may require commands such as:

```bash
go build ./...
go fmt ./...
go vet ./...
go test ./...
```

Although these commands are straightforward, remembering and executing them individually becomes inconvenient as a project grows.

The `make` utility provides a way to automate these activities.

Make allows developers to define commonly executed commands in a file called a `Makefile`. Instead of remembering individual commands, developers execute named targets that perform the required operations.

For example:

```bash
make build
make fmt
make vet
make test
```

In this module, you will use Make to automate common development activities across the Go projects created in previous modules.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain what Make is and why developers use it.
- Describe the purpose of a Makefile.
- Understand the basic structure of a Makefile.
- Explain targets, dependencies, and recipes.
- Understand how Make executes commands.
- Describe how Make can simplify Go development workflows.

## 3. What Is Make?

Make is a build automation utility.

It was originally designed to automate the process of compiling software, particularly when only some parts of a project needed to be rebuilt.

Today, Make is also commonly used to automate development tasks such as:

- Compiling applications.
- Running automated tests.
- Formatting source code.
- Performing static analysis.
- Generating documentation.
- Packaging applications.
- Running deployment commands.

Make reads instructions from a file named `Makefile` and executes the commands associated with the requested target.

For example, instead of remembering the command required to run Go tests, a developer can execute:

```bash
make test
```

Make finds the `test` target in the Makefile and executes its associated instructions.

## 4. What Is a Makefile?

A Makefile is a text file containing instructions that Make uses to determine which commands to execute.

The conventional filename is:

```text
Makefile
```

The filename is case-sensitive on many filesystems. Use the exact name `Makefile`, without a file extension.

A Makefile is typically stored at the root of a project.

For this course, the Makefile will be located in the root of the course repository:

```text
distributed-design-go-course/
├── Makefile
├── README.md
├── modules/
│   ├── 01-system-setup/
│   ├── 02-git-and-github/
│   ├── 03-introduction-to-go/
│   └── 04-make/
└── main/
```

This allows Make commands to be executed from the repository root.

## 5. Understanding Makefile Syntax

A Makefile consists of targets, optional dependencies, and recipes.

The general structure is:

```makefile
target: dependencies
<TAB>command
```

Each part has a specific purpose.

| Component    | Description                                                         |
|--------------|---------------------------------------------------------------------|
| Target       | The name of the operation Make should execute.                      |
| Dependencies | Optional targets or files that must be processed before the target. |
| Recipe       | One or more commands executed when the target runs.                 |

A simple example:

```makefile
hello:
	echo "Hello from Make!"
```

In this example:

- `hello` is the target.
- There are no dependencies.
- `echo "Hello from Make!"` is the recipe.

To execute the target:

```bash
make hello
```

Expected output:

```text
echo "Hello from Make!"
Hello from Make!
```

Make executes the command associated with the requested target.

### 5.1 Indentation Matters

Makefiles have an important formatting requirement.

Recipe commands must begin with a tab character, not spaces.

For example:

```makefile
build:
<TAB>go build ./...
```

The `<TAB>` notation above is explanatory. In the actual Makefile, insert a tab character before the command.

Using spaces instead of a tab for recipe indentation commonly produces an error similar to:

```text
*** missing separator.  Stop.
```

Be particularly careful when editing Makefiles in Visual Studio Code. Your editor may automatically insert spaces when you press Tab.

## 6. Understanding Targets

A target represents an operation that can be requested from Make.

Targets are usually named after the operation they perform.

Examples include:

| Target  | Purpose                 |
|---------|-------------------------|
| `build` | Compile an application  |
| `fmt`   | Format source code      |
| `vet`   | Run static analysis     |
| `test`  | Execute automated tests |
| `clean` | Remove generated files  |

A target name is not a special keyword. It is a name chosen by the developer.

For example:

```makefile
test:
	go test ./...
```

The following command executes the recipe associated with `test`:

```bash
make test
```

### 6.1 Default Targets

When Make is executed without a target name, it executes the first target in the Makefile, unless a different default has been configured.

For example:

```makefile
build:
	go build ./...

test:
	go test ./...
```

Running:

```bash
make
```

executes the `build` target because it is the first target.

For the course Makefile, we will explicitly define a default target in a later lesson.

## 7. Understanding Dependencies

Targets can depend on other targets.

This allows developers to organize related operations and ensure that prerequisite tasks are executed first.

For example:

```makefile
build:
	go build ./...

fmt:
	go fmt ./...

vet:
	go vet ./...

test:
	go test ./...

check: fmt vet test
```

The `check` target depends on `fmt`, `vet`, and `test`.

Running:

```bash
make check
```

causes Make to process the dependencies before completing `check`.

This is useful when a development workflow consists of several related operations.

For example, a developer might want to format code, run static analysis, and execute tests as part of a single command.

### 7.1 Dependencies and Execution Order

When a target has multiple prerequisites, Make processes them before executing the target's own recipe.

The example above does not define a recipe for `check`; it simply groups other targets together.

This is called a phony or aggregate target when used to represent an operation rather than a generated file. We will examine phony targets in a later lesson.

## 8. Make and Go Development

Make is particularly useful in Go projects because the Go toolchain already provides commands for common development tasks.

| Go Command | Purpose                           |
|------------|-----------------------------------|
| `go build` | Compile Go applications           |
| `go fmt`   | Format Go source files            |
| `go vet`   | Identify suspicious Go constructs |
| `go test`  | Execute Go tests                  |

A Makefile provides a convenient interface for these commands.

For example:

```makefile
build:
	go build ./...

fmt:
	go fmt ./...

vet:
	go vet ./...

test:
	go test ./...
```

After defining these targets, developers can use:

```bash
make build
make fmt
make vet
make test
```

The Makefile does not replace the Go toolchain. It provides a consistent way to execute its commands.

### 8.1 Why This Matters for Our Course Repository

Our course repository contains several independent Go modules.

Some of these modules are nested inside the `modules` directory and contain their own `go.mod` files.

This means a command such as:

```bash
go test ./...
```

executed at the repository root will not automatically test every nested Go module.

The Makefile will need to account for this structure.

We will address this in the implementation lesson, where you will create targets that discover and process the relevant Go modules.

## 9. Exercise: Explore Makefile Syntax

This exercise is an introductory practice activity. Its purpose is to help you become familiar with Makefile syntax and executing targets before you begin creating the actual course Makefile.

**This exercise is not a separate course repository deliverable.** You do not need to commit or submit the temporary files created for this exercise.

### 9.1 Create a Temporary Exercise

Create a temporary directory outside your course repository:

```bash
mkdir make-introduction
cd make-introduction
```

Create a file named `Makefile`.

Add the following target:

```makefile
hello:
	echo "Hello from Make!"
```

Execute it:

```bash
make hello
```

Confirm that the message is displayed.

### 9.2 Exercise Requirements

Complete the following tasks:

1. Create a Makefile containing a target named `hello`.
2. Execute the target using `make hello`.
3. Change the message displayed by the target.
4. Execute the target again.
5. Add a second target named `goodbye`.
6. Execute both targets individually.
7. Run `make` without specifying a target and observe which target executes.

### 9.3 Exercise Verification

Before considering the exercise complete, confirm that:

- The file is named `Makefile`.
- The `hello` target executes successfully.
- The `goodbye` target executes successfully.
- Both targets display their expected messages.
- Running `make` without a target executes the first target.

### 9.4 Exercise Submission Requirements

There is no formal submission for this introductory exercise.

You are not required to:

- Add the temporary `make-introduction` directory to the course repository.
- Commit or push the temporary Makefile.
- Create a pull request for this exercise.
- Submit screenshots or copies of the terminal output.

You should, however, be able to demonstrate the exercise to your instructor if requested and explain how the targets work.

**The actual deliverable for Module 04 will be the Makefile created at the root of the course repository in Lesson 03.** That Makefile must implement the required build, formatting, vetting, and testing targets. It will be tested and submitted as part of the normal module GitHub workflow.

### 9.5 Review Questions

Answer the following questions as part of your understanding of the lesson:

1. What is the purpose of a Makefile?
2. What is a target?
3. What is a recipe?
4. What character must be used to indent recipe commands?
5. What happens when Make is executed without a target?
6. How can one target depend on another target?
7. Why is Make useful when working with Go projects?

These questions are for your own review. They do not require a separate submission unless your instructor requests one.

## 10. Completion Criteria

You have completed this lesson when:

- [ ] You understand the purpose of Make.
- [ ] You can explain the role of a Makefile.
- [ ] You understand targets and recipes.
- [ ] You understand how dependencies work.
- [ ] You have created and executed a basic Makefile.
- [ ] You can explain why Make is useful for Go development.

## 11. Next Lesson

The next lesson covers installing Make on your development environment.

You will install Make, verify that it is available from the terminal, and confirm that you can execute Make targets.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-installing-make.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------:|
