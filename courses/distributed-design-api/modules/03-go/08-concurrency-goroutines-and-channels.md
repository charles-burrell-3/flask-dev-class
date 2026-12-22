| [← Previous: Lesson 07](07-object-oriented-design-principles.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 09 →](09-input-and-output-in-go.md) |
|:-----------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 08: Concurrency — Goroutines and Channels

## 1. Introduction

Concurrency is an important feature of Go and a key part of building distributed applications. It allows a program to perform multiple tasks independently, coordinating their work when necessary.

Go provides two primary language features for concurrent programming:

- **Goroutines:** Lightweight units of execution that allow functions to run concurrently.
- **Channels:** Typed communication mechanisms that allow goroutines to exchange data and coordinate their work.

In this lesson, you will learn how to create goroutines, communicate through channels, and coordinate concurrent operations. You will also explore common concurrency problems, including race conditions and deadlocks.

The exercise introduces concurrent processing through a set of functions that will be evaluated using a separately supplied test harness.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

1. Explain the difference between concurrency and parallelism.
2. Create and execute goroutines.
3. Create and use channels.
4. Send and receive values through channels.
5. Distinguish between buffered and unbuffered channels.
6. Use `select` to coordinate channel operations.
7. Coordinate goroutines using `sync.WaitGroup`.
8. Recognize and avoid common concurrency problems.
9. Write and test functions that perform concurrent operations.

## 3. Prerequisites

Before starting this lesson, you should have:

- Completed Lessons 01–07 of this module.
- A working Go installation.
- A functioning Go development environment.
- An understanding of functions, structs, custom types, and methods.
- Experience running Go tests using `go test`.

You should also be familiar with the basic concepts of functions returning values and passing slices to functions.

## 4. Concurrency and Parallelism

Concurrency and parallelism are related, but they are not the same.

**Concurrency** describes a program's ability to manage multiple tasks that can make progress independently. These tasks may take turns executing.

**Parallelism** describes multiple tasks actually executing at the same time, typically on different processor cores.

A concurrent program does not necessarily execute in parallel. Go can schedule multiple goroutines so that they make progress independently, even when the program is running on a single processor core.

Concurrency is useful when an application needs to:

- Handle multiple incoming API requests.
- Perform independent operations while waiting for network responses.
- Process multiple records.
- Coordinate background tasks.
- Communicate between components of an application.

## 5. Goroutines

A goroutine is a lightweight execution unit managed by the Go runtime.

A function can be executed as a goroutine by placing the `go` keyword before the function call.

For example:

```go
package main

import "fmt"

func printMessage(message string) {
    fmt.Println(message)
}

func main() {
    go printMessage("Running concurrently")

    fmt.Println("Main function continues")
}
```

The call to `printMessage` starts a goroutine rather than waiting for the function to finish.

There is an important consideration: when the `main` function returns, the program exits. The Go runtime does not automatically wait for other goroutines to finish.

Consequently, the example above does not guarantee that the message from the goroutine will be printed.

A program must coordinate its goroutines when it needs to ensure that their work is completed.

### 5.1 Starting Multiple Goroutines

A program can start multiple goroutines independently.

```go
package main

import "fmt"

func process(id int) {
    fmt.Println("Processing:", id)
}

func main() {
    for i := 0; i < 5; i++ {
        go process(i)
    }

    fmt.Println("Processing started")
}
```

The goroutines may execute in an order that differs from the order in which they were started.

You should not assume that concurrent operations complete in a predictable order unless you explicitly coordinate them.

## 6. Channels

Channels provide a mechanism for communicating between goroutines.

A channel has a type, which determines the type of values that can be sent through it.

A channel can be created using `make`:

```go
messages := make(chan string)
```

This creates an unbuffered channel that can transmit string values.

### 6.1 Sending and Receiving Values

The channel operator is `<-`.

To send a value:

```go
messages <- "Hello"
```

To receive a value:

```go
message := <-messages
```

An unbuffered channel requires a sender and receiver to be ready to communicate. The send and receive operations synchronize with one another.

For example:

```go
package main

import "fmt"

func sendMessage(messages chan string) {
    messages <- "Hello from a goroutine"
}

func main() {
    messages := make(chan string)

    go sendMessage(messages)

    message := <-messages

    fmt.Println(message)
}
```

The main function waits for the message to be sent and received before continuing.

### 6.2 Buffered Channels

A buffered channel can hold a specified number of values without requiring an immediate receiver.

For example:

```go
messages := make(chan string, 3)

messages <- "First"
messages <- "Second"
messages <- "Third"
```

The channel can hold three messages before a sender must wait for a receiver.

A send operation blocks when the buffer is full. A receive operation blocks when the buffer is empty.

The capacity of a channel can be inspected using `cap`, while `len` reports the number of values currently waiting in the buffer.

Buffered channels are useful when producers and consumers do not need to synchronize on every individual operation.

### 6.3 Closing Channels

A channel can be closed to indicate that no more values will be sent.

```go
close(messages)
```

A receiver can continue reading values that were already sent before the channel was closed.

A common way to receive values until a channel is closed is to use `range`:

```go
for message := range messages {
    fmt.Println(message)
}
```

Important channel rules:

- The sender is normally responsible for closing a channel.
- A channel should only be closed when no more values will be sent.
- Sending on a closed channel causes a runtime panic.
- Receiving from a closed channel returns the zero value immediately once all buffered values have been received.
- Closing a channel more than once causes a runtime panic.

Do not close a channel simply because a receiver has finished reading from it.

## 7. Coordinating Goroutines

Channels are one way to coordinate concurrent operations. Go also provides synchronization mechanisms through the `sync` package.

### 7.1 WaitGroups

A `sync.WaitGroup` allows a program to wait for a collection of goroutines to finish.

The primary operations are:

| Operation | Purpose                                             |
|-----------|-----------------------------------------------------|
| `Add`     | Increases the number of operations being tracked.   |
| `Done`    | Indicates that one operation has completed.         |
| `Wait`    | Blocks until the tracked operations have completed. |

Example:

```go
package main

import (
    "fmt"
    "sync"
)

func process(id int, wg *sync.WaitGroup) {
    defer wg.Done()

    fmt.Println("Processing:", id)
}

func main() {
    var wg sync.WaitGroup

    for i := 0; i < 5; i++ {
        wg.Add(1)
        go process(i, &wg)
    }

    wg.Wait()

    fmt.Println("All processing completed")
}
```

The call to `Add` occurs before starting each goroutine. Each goroutine calls `Done` when it finishes.

The main function waits until all five operations have completed.

### 7.2 The Select Statement

The `select` statement allows a goroutine to wait on multiple channel operations.

For example:

```go
select {
case message := <-messages:
    fmt.Println(message)

case result := <-results:
    fmt.Println(result)
}
```

The program waits until one of the listed channel operations can proceed.

If multiple cases are ready, Go selects one of them. You should not depend on a particular case being selected first.

A `select` statement can also include a `default` case, which executes immediately if no other case is ready.

This is useful when a program needs to check whether communication is available without blocking.

## 8. Common Concurrency Problems

Concurrent programs introduce challenges that do not normally occur in sequential programs.

### 8.1 Race Conditions

A race condition occurs when multiple goroutines access shared data concurrently and the result depends on the timing of their operations.

For example, two goroutines incrementing the same integer without synchronization can produce an incorrect result.

The problem is that an increment is not necessarily one indivisible operation. Concurrent updates can interfere with one another.

Possible solutions include:

- Using channels to coordinate access.
- Protecting shared data with `sync.Mutex`.
- Using appropriate atomic operations from `sync/atomic`.
- Designing the program to avoid shared mutable state.

### 8.2 Deadlocks

A deadlock occurs when goroutines are unable to proceed because they are waiting for operations that cannot happen.

For example, a goroutine attempting to send a value through an unbuffered channel will block if no receiver is available.

Deadlocks can also occur when goroutines wait for one another in a circular dependency.

To avoid deadlocks:

- Ensure channel sends have corresponding receivers.
- Ensure channel receives can eventually obtain a value or detect completion.
- Close channels when the sender has finished producing values.
- Avoid circular waiting between goroutines.
- Ensure synchronization operations are balanced.

### 8.3 Goroutine Leaks

A goroutine leak occurs when a goroutine remains active indefinitely even though the program no longer needs it.

This can happen when a goroutine is permanently blocked waiting for a channel operation.

When designing concurrent functions, consider how goroutines will finish and how their results will be collected.

## 9. Exercise: Concurrent Processing

In this exercise, you will implement functions that use goroutines and channels to process collections of integers.

The exercise will introduce three patterns:

1. Processing multiple values concurrently.
2. Collecting results from multiple goroutines.
3. Producing a sequence of values through a channel.

### 9.1 Exercise Setup

Create the following directory structure:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── concurrency/
            ├── go.mod
            ├── concurrency.go
            └── concurrency_test.go
```

Create the module:

```bash
cd modules/03-introduction-to-go/exercises
mkdir concurrency
cd concurrency

go mod init concurrency
```

Create `concurrency.go` with the following initial structure.

### 9.2 Implementation Stubs

**File: `concurrency.go`**

```go
package concurrency

// DoubleValuesConcurrently processes each value in the input slice
// using a separate goroutine.
//
// Requirements:
// - Start one goroutine for each input value.
// - Each goroutine must calculate twice its input value.
// - Use a channel to collect the results.
// - Preserve the original order of the input values in the returned slice.
// - Do not modify the input slice.
// - Return an initialized empty slice when the input is nil or empty.
// - Ensure that all started goroutines can complete.
// - Do not rely on the order in which goroutines finish.
func DoubleValuesConcurrently(values []int) []int {
    return nil
}

// SumConcurrently calculates the sum of the supplied integer values
// using concurrent processing.
//
// Requirements:
// - Divide the input into independently processed portions.
// - Use goroutines to calculate partial sums.
// - Use a channel to collect the partial sums.
// - Return the combined sum of all input values.
// - Return zero when the input is nil or empty.
// - Ensure that all started goroutines complete.
// - Do not modify the input slice.
// - The result must be correct for positive, negative, and zero values.
func SumConcurrently(values []int) int {
    return 0
}

// GenerateSequence produces a sequence of consecutive integers
// through a channel.
//
// Requirements:
// - Return a receive-only channel of integers.
// - Start a goroutine that sends the requested sequence.
// - The first value must equal start.
// - Send exactly count values.
// - Each subsequent value must increase by one.
// - Close the channel after all values have been sent.
// - If count is zero or negative, close the channel without sending values.
// - The caller must be able to receive all values using range.
// - Ensure the goroutine does not remain blocked after producing the sequence.
func GenerateSequence(start int, count int) <-chan int {
    return nil
}
```

The comments in these stubs describe the required implementation. Do not change the function signatures.

### 9.3 Implementation Requirements

Your implementation must demonstrate the following:

| Function                   | Required concepts                                                |
|----------------------------|------------------------------------------------------------------|
| `DoubleValuesConcurrently` | Goroutines, channels, result collection, preserving result order |
| `SumConcurrently`          | Goroutines, independent processing, channel synchronization      |
| `GenerateSequence`         | Goroutines, channel communication, channel closure               |

The functions must work with empty and non-empty input. They must not leave goroutines blocked after the operation has completed.

### 9.4 Testing

The instructor will supply `concurrency_test.go` separately.

The test harness will verify:

- Correct results for ordinary input.
- Correct behavior with negative and zero values.
- Correct handling of nil and empty slices.
- Preservation of input ordering where required.
- Correct number and order of values produced by the sequence generator.
- Correct channel closure.
- Completion of concurrent operations.

Do not modify the supplied test harness to make your implementation pass.

Run the following commands from the exercise directory:

```bash
gofmt -w .
go vet ./...
go test -v ./...
```

You should also run the race detector:

```bash
go test -race ./...
```

The race detector can help identify unsynchronized access to shared memory. Passing the race detector does not prove that a program is free from every possible concurrency problem.

## 10. Best Practices for Go Concurrency

When writing concurrent Go programs, follow these practices:

1. Use goroutines when operations can make progress independently.
2. Use channels when goroutines need to exchange data or coordinate work.
3. Use `sync.WaitGroup` when you need to wait for multiple goroutines to finish.
4. Avoid unnecessary shared mutable state.
5. Ensure that every goroutine has a clear completion condition.
6. Close channels only when no further values will be sent.
7. Do not assume that goroutines execute or finish in a particular order.
8. Keep concurrent functions small and focused.
9. Use the race detector during development.
10. Prefer straightforward synchronization over complicated coordination mechanisms.

## 11. Expected Deliverables

When you complete this lesson, your exercise directory should contain:

```text
concurrency/
├── go.mod
├── concurrency.go
└── concurrency_test.go
```

Your implementation must:

- Compile successfully.
- Pass all supplied tests.
- Pass `go vet`.
- Pass the race detector for the supplied test suite.
- Follow Go formatting conventions.
- Meet all documented function requirements.

## 12. Lesson Completion Criteria

This lesson is complete when you can:

- Explain the difference between concurrency and parallelism.
- Create and execute goroutines.
- Send and receive values through channels.
- Explain the difference between buffered and unbuffered channels.
- Explain how and when channels should be closed.
- Use `sync.WaitGroup` to coordinate goroutines.
- Describe how race conditions and deadlocks occur.
- Implement the three concurrent processing functions.
- Pass the supplied test harness and race detector.

Commit your completed exercise to your development branch and push the changes to GitHub.

## 13. Next Lesson

The next lesson introduces **basic input and output operations in Go**.

You will learn how to work with standard input and output, read and write data, and perform basic file operations using Go's standard library.

| [← Previous: Lesson 07](07-object-oriented-design-principles.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 09 →](09-input-and-output-in-go.md) |
|:-----------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------:|
