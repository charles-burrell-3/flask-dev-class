| [← Previous: Lesson 06](06-custom-types-and-methods.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-concurrency-goroutines-and-channels.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 07: Object-Oriented Design Principles

## 1. Introduction

Object-oriented programming (OOP) is a programming approach that organizes software around objects that combine data and behavior.

Languages such as Java and C# provide built-in support for traditional object-oriented concepts, including classes, inheritance, and access modifiers.

Go takes a different approach.

Go does not have classes or traditional class inheritance. Instead, it uses:

- Structs to represent data.
- Methods to associate behavior with types.
- Interfaces to define behavior contracts.
- Composition to combine functionality.
- Encapsulation through package boundaries and exported or unexported identifiers.

These features allow developers to apply many of the same design principles found in traditional object-oriented programming while using Go's simpler type system.

In this lesson, you will bring together the concepts introduced in previous lessons to design a small notification system.

The exercise will demonstrate how to encapsulate data, define interfaces, use composition, and support polymorphic behavior.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

1. Explain how Go supports object-oriented design without classes.
2. Apply encapsulation using structs, methods, and package visibility.
3. Define and implement interfaces.
4. Use composition to combine functionality.
5. Explain polymorphism in the context of Go interfaces.
6. Design components that depend on interfaces rather than concrete implementations.
7. Implement a small system using these principles.

## 3. Prerequisites

Before beginning this lesson, you should have:

- Completed the previous lessons in Module 03.
- Installed and configured the Go toolchain.
- Created and executed basic Go programs.
- An understanding of Go functions and methods.
- Experience working with structs and custom types.
- An understanding of value receivers and pointer receivers.
- Familiarity with Go modules and packages.

You should also have completed the previous exercise involving custom types and methods.

## 4. Object-Oriented Programming in Go

Traditional object-oriented programming commonly organizes code around classes.

A class typically defines:

- Attributes or properties that hold data.
- Methods that define behavior.
- Access controls that determine how data and behavior can be accessed.
- Relationships between classes.

Go does not provide classes. Instead, it provides several language features that accomplish similar goals.

| Traditional OOP Concept | Go Equivalent                       |
|-------------------------|-------------------------------------|
| Class                   | Struct and associated methods       |
| Object                  | Instance of a struct or custom type |
| Attribute or property   | Struct field                        |
| Method                  | Method with a receiver              |
| Interface               | Interface type                      |
| Encapsulation           | Package visibility and methods      |
| Inheritance             | Composition and embedding           |
| Polymorphism            | Interface implementations           |

These are conceptual comparisons rather than exact equivalents. Go's type system has its own rules and idioms.

### 4.1 Structs as Objects

A struct groups related fields into a single type.

For example, a customer might be represented by:

```go
type Customer struct {
    ID        int
    FirstName string
    LastName  string
    Active    bool
}
```

A variable of type `Customer` represents an individual customer.

Methods can then be associated with the struct:

```go
func (c Customer) FullName() string {
    return c.FirstName + " " + c.LastName
}
```

The struct holds the data, while the method provides behavior associated with that data.

This combination is one of the primary ways Go organizes object-oriented code.

### 4.2 Methods and Receivers

Methods are functions associated with a particular type.

A method has a receiver that identifies the value on which the method operates.

For example:

```go
type Counter struct {
    Value int
}

func (c *Counter) Increment() {
    c.Value++
}
```

The receiver is a pointer to `Counter`, allowing the method to modify the original value.

Go supports both value receivers and pointer receivers.

| Receiver Type    | Behavior                        | Typical Use                                         |
|------------------|---------------------------------|-----------------------------------------------------|
| Value receiver   | Operates on a copy of the value | Reading data or working with small immutable values |
| Pointer receiver | Operates on the original value  | Modifying data or avoiding unnecessary copies       |

The choice of receiver should reflect the behavior and intended use of the method.

## 5. Encapsulation

Encapsulation is the practice of controlling access to an object's internal data and behavior.

In traditional OOP languages, access modifiers such as `private` and `public` are commonly used.

Go uses capitalization to control visibility across package boundaries.

| Identifier    | Visibility |
|---------------|------------|
| `Customer`    | Exported   |
| `NewCustomer` | Exported   |
| `FirstName`   | Exported   |
| `customer`    | Unexported |
| `balance`     | Unexported |
| `validate`    | Unexported |

An identifier beginning with an uppercase letter is exported and can be accessed from other packages.

An identifier beginning with a lowercase letter is unexported and can only be accessed within its own package.

### 5.1 Controlling Access to Struct Fields

Consider a struct that represents a bank account:

```go
type Account struct {
    balance float64
}
```

The `balance` field is unexported.

Other packages cannot directly access or modify this field. Instead, the struct can provide methods that control how its balance is accessed and changed.

For example, a method might return the current balance:

```go
func (a *Account) Balance() float64 {
    return a.balance
}
```

Another method might control deposits:

```go
func (a *Account) Deposit(amount float64) bool {
    // Validate the amount before changing the balance.
    // Return false if the amount is not positive.
    // Otherwise, add the amount to the balance and return true.
}
```

This approach allows the type to enforce rules about its internal state.

### 5.2 Why Encapsulation Matters

Encapsulation helps developers:

- Protect internal data from unintended changes.
- Enforce business rules.
- Reduce dependencies between components.
- Change internal implementations without changing public interfaces.
- Make software easier to test and maintain.

Encapsulation is not simply about preventing access. It is about providing controlled and meaningful ways to interact with data.

## 6. Interfaces

An interface defines a set of method signatures that a type must provide to satisfy the interface.

Unlike some other programming languages, Go does not require a type to explicitly declare that it implements an interface.

A type satisfies an interface automatically when it implements all the required methods with matching signatures.

For example:

```go
type Speaker interface {
    Speak() string
}
```

Any type that implements the `Speak` method with the required signature satisfies the `Speaker` interface.

Consider two types:

```go
type Dog struct{}

func (d Dog) Speak() string {
    return "Woof"
}

type Cat struct{}

func (c Cat) Speak() string {
    return "Meow"
}
```

Both types satisfy the `Speaker` interface.

They can therefore be used interchangeably wherever a `Speaker` is expected.

### 6.1 Interfaces Define Behavior

Interfaces describe what a component can do rather than how it does it.

For example, a notification system might support several delivery methods:

- Email.
- SMS.
- Push notifications.
- Other delivery mechanisms added in the future.

Instead of writing a separate notification service for each delivery method, the application can define a common interface.

```go
type Notifier interface {
    Send(message string) string
}
```

Each notification implementation must provide the `Send` method.

The notification service can then work with any type that satisfies this interface.

### 6.2 Implicit Interface Implementation

Go uses implicit interface implementation.

A type does not need to declare:

```go
// This is not required in Go:
//
// implements Notifier
```

It simply needs to implement the required methods.

This reduces coupling between components and makes it easier to introduce new implementations.

## 7. Composition

Composition is the practice of combining smaller components to create more complex functionality.

Go favors composition over traditional inheritance.

Instead of creating a class hierarchy, developers can build types that contain or use other types.

For example:

```go
type Engine struct {
    Horsepower int
}

type Vehicle struct {
    Engine Engine
}
```

The `Vehicle` struct contains an `Engine`.

This is composition: one type is constructed using another type.

### 7.1 Embedding

Go also supports embedding.

For example:

```go
type Engine struct {
    Horsepower int
}

type Vehicle struct {
    Engine
}
```

The `Engine` type is embedded in `Vehicle`.

Its fields and methods can be promoted to the containing type, subject to Go's visibility and selector rules.

Embedding can be useful, but it does not create traditional inheritance. The embedded type remains a separate component.

### 7.2 Composition and Interfaces

Composition can also be achieved by storing an interface as a field.

For example:

```go
type NotificationService struct {
    notifier Notifier
}
```

The notification service does not need to know whether the notifier sends email, SMS, or another type of notification.

It only needs to know that the notifier satisfies the `Notifier` interface.

This is an important design principle: components should depend on the behavior they need rather than unnecessary implementation details.

## 8. Polymorphism

Polymorphism allows different types to be used through a common interface.

In Go, interfaces provide a straightforward way to achieve polymorphic behavior.

Consider the following interface:

```go
type Notifier interface {
    Send(message string) string
}
```

An email notifier and an SMS notifier can both satisfy this interface.

The notification service can accept either implementation without needing to know which concrete type it receives.

| Component             | Responsibility                             |
|-----------------------|--------------------------------------------|
| `Notifier`            | Defines the required notification behavior |
| `EmailNotifier`       | Provides email notification behavior       |
| `SMSNotifier`         | Provides SMS notification behavior         |
| `NotificationService` | Uses a notifier to deliver messages        |

The notification service can work with either implementation because both satisfy the same interface.

This allows new notification types to be added without requiring the notification service to be rewritten.

## 9. Designing with Interfaces and Composition

A useful design principle is to separate responsibilities between components.

For the notification system, responsibilities are divided as follows:

| Component             | Responsibility                               |
|-----------------------|----------------------------------------------|
| `EmailNotifier`       | Format and represent an email notification   |
| `SMSNotifier`         | Format and represent an SMS notification     |
| `NotificationService` | Manage and use a notification implementation |
| `Notifier`            | Define the behavior required by the service  |

This separation provides several advantages:

1. Each component has a clearly defined responsibility.
2. Notification implementations can be developed independently.
3. The notification service does not depend on a specific delivery mechanism.
4. New notification implementations can be introduced without changing the service.
5. Individual components can be tested independently.

The exercise below applies these principles.

## 10. Exercise: Building a Notification System

### 10.1 Exercise Overview

You will implement a small notification system that supports multiple notification delivery methods.

The system must support:

- Email notifications.
- SMS notifications.
- A common notification interface.
- A notification service that uses the interface.
- Replacing the notification implementation without changing the service.

You will receive the required type and method definitions below. Implement the missing behavior according to the inline requirements.

The instructor will provide a separate test harness.

### 10.2 Project Structure

Create the following directory:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── object-oriented-design/
            ├── go.mod
            ├── notification.go
            └── notification_test.go
```

Initialize the Go module:

```bash
go mod init object-oriented-design
```

The implementation belongs in `notification.go`.

The instructor-supplied test harness will be provided separately as `notification_test.go`.

### 10.3 Implementation Stubs

Create `notification.go` with the following contents:

```go
package oopdesign

// Notifier defines the behavior required by a notification implementation.
type Notifier interface {
	// Send must accept a message and return a formatted representation
	// of the notification.
	Send(message string) string
}

// EmailNotifier represents an email notification implementation.
type EmailNotifier struct {
	// Recipient identifies the destination email address.
	Recipient string
}

// Send implements the Notifier interface.
//
// Requirements:
// - Return the notification in the following exact format:
//   "Email to <recipient>: <message>"
// - Replace <recipient> with the value of Recipient.
// - Replace <message> with the supplied message.
// - Do not modify the Recipient field.
func (e EmailNotifier) Send(message string) string {
	// TODO: Implement email notification formatting.
	return ""
}

// SMSNotifier represents an SMS notification implementation.
type SMSNotifier struct {
	// PhoneNumber identifies the destination phone number.
	PhoneNumber string
}

// Send implements the Notifier interface.
//
// Requirements:
// - Return the notification in the following exact format:
//   "SMS to <phone number>: <message>"
// - Replace <phone number> with the value of PhoneNumber.
// - Replace <message> with the supplied message.
// - Do not modify the PhoneNumber field.
func (s SMSNotifier) Send(message string) string {
	// TODO: Implement SMS notification formatting.
	return ""
}

// NotificationService combines a notification implementation
// with the behavior needed to deliver messages.
type NotificationService struct {
	// notifier stores the notification implementation.
	// Keep this field unexported to encapsulate the implementation.
	notifier Notifier
}

// NewNotificationService creates a notification service.
//
// Requirements:
// - Accept any value that implements the Notifier interface.
// - Store the supplied notifier in the service.
// - Return a pointer to the newly created NotificationService.
func NewNotificationService(notifier Notifier) *NotificationService {
	// TODO: Construct and return the notification service.
	return nil
}

// Notify sends a message using the configured notifier.
//
// Requirements:
// - Call the Send method on the configured notifier.
// - Return the string returned by Send.
// - Do not depend on a specific concrete notifier implementation.
func (n *NotificationService) Notify(message string) string {
	// TODO: Delegate notification delivery to the configured notifier.
	return ""
}

// SetNotifier replaces the notification implementation.
//
// Requirements:
// - Accept any value that implements the Notifier interface.
// - Replace the currently configured notifier.
// - Do not create a new NotificationService.
// - Do not modify any other service state.
func (n *NotificationService) SetNotifier(notifier Notifier) {
	// TODO: Replace the configured notifier.
}
```

### 10.4 Implementation Requirements

Your implementation must satisfy the following requirements.

| Requirement              | Description                                                      |
|--------------------------|------------------------------------------------------------------|
| Interface implementation | Both notification types must satisfy the `Notifier` interface.   |
| Email formatting         | Email notifications must use the specified email format.         |
| SMS formatting           | SMS notifications must use the specified SMS format.             |
| Encapsulation            | The service's notifier field must remain unexported.             |
| Composition              | The service must contain a notifier interface field.             |
| Construction             | The constructor must return a pointer to a configured service.   |
| Delegation               | The service must delegate notification delivery to its notifier. |
| Polymorphism             | The service must work with both email and SMS implementations.   |
| Replacement              | The notifier must be replaceable without creating a new service. |

Do not change the required type names, method names, or signatures.

Do not add additional dependencies or modify the supplied test harness.

### 10.5 Testing

The instructor will provide `notification_test.go` separately.

Run the following commands from the exercise directory:

```bash
gofmt -w .
go vet ./...
go test -v ./...
```

Your implementation should pass the supplied tests.

Passing the tests is necessary, but your code should also follow Go conventions and demonstrate the design principles covered in this lesson.

### 10.6 Questions for Review

After completing the exercise, consider the following questions:

1. Why does `NotificationService` store a `Notifier` interface rather than an `EmailNotifier`?
2. How does the `Notifier` interface support polymorphism?
3. How does the unexported `notifier` field contribute to encapsulation?
4. How does the notification service demonstrate composition?
5. What would need to be implemented to add a push notification implementation?
6. Would adding a push notification implementation require changing `NotificationService`? Explain why or why not.
7. What would be the disadvantages of implementing separate notification services for email and SMS?

## 11. Review of Object-Oriented Design Principles

The following table summarizes the concepts introduced in this lesson.

| Principle              | Description                                                 | Go Implementation                          |
|------------------------|-------------------------------------------------------------|--------------------------------------------|
| Encapsulation          | Controls access to internal data and behavior               | Unexported fields and methods              |
| Abstraction            | Defines behavior without exposing implementation details    | Interfaces                                 |
| Composition            | Combines smaller components to create larger components     | Struct fields and embedding                |
| Polymorphism           | Allows different types to be used through a common contract | Interfaces                                 |
| Separation of concerns | Assigns distinct responsibilities to components             | Structs, methods, packages, and interfaces |

### 11.1 Key Takeaways

Go supports object-oriented design without requiring traditional classes or inheritance.

The most important concepts to remember are:

- Structs represent data and can have associated methods.
- Methods define behavior associated with a type.
- Encapsulation is enforced through package visibility and controlled access.
- Interfaces define behavior contracts.
- Types satisfy interfaces implicitly.
- Composition allows components to be combined.
- Interfaces enable polymorphism and reduce dependencies between components.

These principles become increasingly important as applications grow and are divided into multiple packages and services.

## 12. Expected Deliverables

Complete and commit the following file:

| File              | Description                                                               |
|-------------------|---------------------------------------------------------------------------|
| `notification.go` | Completed notification interface implementations and notification service |

The instructor-supplied test harness should remain unchanged.

## 13. Lesson Completion Criteria

This lesson is complete when:

- All required types and methods have been implemented.
- Both notification implementations satisfy the `Notifier` interface.
- The notification service works with both implementations.
- The notifier can be replaced without creating a new service.
- The supplied test harness passes.
- `gofmt` has been applied.
- `go vet` reports no issues.
- Changes have been committed to the module development branch.

## 14. Next Lesson

The next lesson introduces concurrent programming in Go.

You will learn how to use goroutines and channels to execute work concurrently and coordinate communication between concurrent operations.

| [← Previous: Lesson 06](06-custom-types-and-methods.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 08 →](08-concurrency-goroutines-and-channels.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|---------------------------------------------------------------:|
