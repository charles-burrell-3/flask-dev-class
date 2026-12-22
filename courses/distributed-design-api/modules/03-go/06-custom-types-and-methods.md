| [← Previous: Lesson 05](05-data-structures.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-object-oriented-design-principles.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 06: Custom Types and Methods

## 1. Introduction

Go allows developers to define custom types based on existing types. Custom types provide a way to give meaning to data, establish clearer interfaces between parts of an application, and organize related behavior.

Go also supports methods. A method is a function associated with a particular type. Methods allow behavior to be organized alongside the data it operates on.

In the previous lessons, you worked with primitive types, arrays, slices, maps, and structs. In this lesson, you will combine those concepts to create custom types and attach methods to them.

These capabilities are important when designing maintainable applications. Rather than passing unrelated primitive values throughout a program, you can define types that represent meaningful concepts and provide operations appropriate to those concepts.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

1. Explain the purpose of custom types in Go.
2. Define a custom type using the `type` keyword.
3. Create custom types based on primitive types.
4. Define custom types based on structs.
5. Explain the difference between a type definition and a type alias.
6. Define methods associated with custom types.
7. Distinguish between value receivers and pointer receivers.
8. Determine when a method should use a pointer receiver.
9. Define and use methods that modify the value of a struct.
10. Organize data and behavior using custom types and methods.

## 3. Prerequisites

Before beginning this lesson, you should have:

- Completed the previous lessons in this module.
- An understanding of Go primitive types.
- Experience working with arrays, slices, maps, and structs.
- Experience defining and calling functions.
- Access to the course GitHub repository.
- An active development branch for Module 03.

You should also be familiar with the following Go commands:

```bash
go test ./...
gofmt -w .
go vet ./...
```

## 4. Understanding Custom Types

A custom type is a new type defined using the `type` keyword.

Custom types allow you to create meaningful representations of information rather than relying exclusively on Go's built-in types.

For example, consider an application that tracks customer account balances.

A basic implementation might use a `float64`:

```go
var balance float64
```

Although this works, the variable's type does not communicate what the value represents.

You can define a custom type:

```go
type AccountBalance float64
```

You can then declare a variable using that type:

```go
var balance AccountBalance
```

The variable still uses the underlying representation of a `float64`, but it is now a distinct Go type.

### 4.1 Defining Custom Types

The general syntax for defining a custom type is:

```go
type TypeName ExistingType
```

For example:

```go
type CustomerID int
type Username string
type IsActive bool
```

These declarations define three distinct types.

| Custom Type | Underlying Type | Intended Meaning                    |
|-------------|-----------------|-------------------------------------|
| CustomerID  | int             | Identifies a customer               |
| Username    | string          | Represents a username               |
| IsActive    | bool            | Represents an active/inactive state |

Although these types use familiar underlying representations, Go treats them as distinct types.

### 4.2 Type Safety

Custom types provide additional protection against accidentally mixing values that represent different concepts.

Consider:

```go
type CustomerID int
type ProductID int
```

Both types have `int` as their underlying type, but they are distinct types.

A function that accepts a `CustomerID` should not automatically accept a `ProductID`.

This distinction makes code easier to understand and helps prevent certain programming errors.

### 4.3 Converting Between Types

Go requires explicit conversions when working with distinct types.

For example:

```go
type CustomerID int

var id CustomerID = 100

var numericID int = int(id)
```

The conversion is explicit.

Likewise, you can convert an integer into a custom type:

```go
var id CustomerID = CustomerID(100)
```

Conversions should be used deliberately. A conversion changes the type of a value, but it does not necessarily validate whether the value is appropriate for its intended purpose.

## 5. Custom Types Based on Structs

Custom types can also be defined using structs.

This is particularly useful when a type represents an entity with multiple related fields.

For example:

```go
type Customer struct {
    ID       int
    Name     string
    Email    string
    Active   bool
}
```

The `Customer` type represents a customer and groups related information into one value.

You can create a value of this type:

```go
customer := Customer{
    ID:     1001,
    Name:   "Alice",
    Email:  "alice@example.com",
    Active: true,
}
```

You can access individual fields using the dot operator:

```go
name := customer.Name
```

You can also modify individual fields:

```go
customer.Active = false
```

Struct-based custom types are widely used in Go applications, particularly when representing business entities and API data.

## 6. Type Definitions and Type Aliases

Go supports both type definitions and type aliases.

Although their syntax looks similar, they have different purposes.

### 6.1 Type Definitions

A type definition creates a new, distinct type.

For example:

```go
type CustomerID int
```

`CustomerID` is a new type with `int` as its underlying type.

It is not interchangeable with `int` without an explicit conversion.

### 6.2 Type Aliases

A type alias gives another name to an existing type.

The syntax uses the assignment operator:

```go
type CustomerIdentifier = int
```

In this example, `CustomerIdentifier` is another name for `int`. It is not a distinct type.

The following table summarizes the difference:

| Characteristic                                   | Type Definition          | Type Alias                           |
|--------------------------------------------------|--------------------------|--------------------------------------|
| Syntax                                           | `type Name ExistingType` | `type Name = ExistingType`           |
| Creates a new type                               | Yes                      | No                                   |
| Distinct from original type                      | Yes                      | No                                   |
| Requires explicit conversion in many assignments | Yes                      | No                                   |
| Common purpose                                   | Domain-specific types    | Compatibility and alternative naming |

For most application development, type definitions are more useful when creating domain-specific types.

Type aliases are particularly useful when maintaining compatibility during package refactoring or reorganizing existing code.

## 7. Understanding Methods

A method is a function associated with a particular type.

Methods allow you to organize behavior alongside the data it operates on.

A regular function is declared independently:

```go
func IsActive(active bool) bool {
    return active
}
```

A method has a receiver:

```go
type Customer struct {
    Name   string
    Active bool
}

func (c Customer) IsActive() bool {
    return c.Active
}
```

The `(c Customer)` portion is the receiver declaration.

It indicates that `IsActive` is a method associated with the `Customer` type.

You call the method using a value of that type:

```go
customer := Customer{
    Name:   "Alice",
    Active: true,
}

active := customer.IsActive()
```

The receiver gives the method access to the value on which it is operating.

### 7.1 Method Receivers

Go supports two primary receiver types:

- Value receivers.
- Pointer receivers.

The choice affects how the method interacts with its receiver.

## 8. Value Receivers

A value receiver receives a copy of the value.

For example:

```go
type Rectangle struct {
    Width  float64
    Height float64
}

func (r Rectangle) Area() float64 {
    return r.Width * r.Height
}
```

The `Area` method receives a copy of the `Rectangle`.

It calculates and returns the area without modifying the original value.

You can call the method as follows:

```go
rectangle := Rectangle{
    Width:  10,
    Height: 5,
}

area := rectangle.Area()
```

The method returns `50`.

### 8.1 When to Use Value Receivers

Value receivers are generally appropriate when:

- The method does not need to modify the receiver.
- The receiver is relatively small.
- Copying the receiver is inexpensive.
- You want the method to operate on an independent copy.

Value receivers are particularly common for methods that calculate or return information about a value.

## 9. Pointer Receivers

A pointer receiver receives a pointer to the original value.

This allows the method to modify the receiver directly.

Consider the following example:

```go
type Account struct {
    Balance float64
}

func (a *Account) Deposit(amount float64) {
    a.Balance += amount
}
```

The receiver is declared as `*Account`, indicating that the method operates on a pointer to an `Account`.

You can call the method using a variable:

```go
account := Account{
    Balance: 100,
}

account.Deposit(50)
```

After the method executes, the account's balance is `150`.

The original value has been modified.

### 9.1 Understanding the Address Operator

The `&` operator obtains the address of a variable.

For example:

```go
account := Account{
    Balance: 100,
}

accountPointer := &account
```

The variable `accountPointer` contains the address of the original `account`.

You can call a pointer-receiver method using the pointer:

```go
accountPointer.Deposit(50)
```

Go also allows you to call a pointer-receiver method directly on an addressable variable:

```go
account.Deposit(50)
```

The compiler automatically takes the address of the variable when appropriate.

This convenience does not mean that the receiver is a copy. The method still operates on the original value.

### 9.2 When to Use Pointer Receivers

Pointer receivers are generally appropriate when:

- A method needs to modify the receiver.
- The receiver is large and copying it would be inefficient.
- You want methods on a type to consistently operate on the same underlying value.
- The type contains fields that should not be copied unnecessarily.

For consistency, Go developers often use pointer receivers for all methods on a type when at least one method needs a pointer receiver.

## 10. Methods and Custom Primitive Types

Methods are not limited to structs.

You can define methods on custom types based on primitive types.

For example:

```go
type Temperature float64

func (t Temperature) IsFreezing() bool {
    return t <= 0
}
```

You can use the method like this:

```go
temperature := Temperature(-5)

freezing := temperature.IsFreezing()
```

The method provides behavior directly associated with the custom type.

This is useful when a value has a specific meaning and you want to define operations appropriate to that meaning.

A method receiver must be a type defined in the same package as the method. You cannot attach methods directly to built-in types or types defined in another package.

## 11. Methods and Encapsulation

Encapsulation is the practice of organizing data and the operations that work with that data.

Go uses package-level visibility rules to control access to identifiers.

An identifier beginning with an uppercase letter is exported and can be accessed from another package.

An identifier beginning with a lowercase letter is unexported and can only be accessed within its own package.

For example:

```go
type Account struct {
    Balance float64
}
```

The `Balance` field is exported.

A different package can access it directly.

Alternatively:

```go
type Account struct {
    balance float64
}
```

The `balance` field is unexported.

Code outside the package cannot access it directly.

You can expose behavior through methods:

```go
type Account struct {
    balance float64
}

func (a *Account) Deposit(amount float64) {
    if amount > 0 {
        a.balance += amount
    }
}

func (a Account) Balance() float64 {
    return a.balance
}
```

This allows the package to control how the balance is modified and accessed.

**Important:** Go does not have traditional class-based access modifiers such as `private` and `protected`. Exported and unexported identifiers are controlled by package boundaries.

## 12. Choosing Between Functions and Methods

Both functions and methods are important in Go.

A function is appropriate when the operation does not naturally belong to a particular type.

A method is appropriate when the operation is closely associated with a particular type.

| Consideration                  | Function                                                | Method                                                           |
|--------------------------------|---------------------------------------------------------|------------------------------------------------------------------|
| Associated with a type         | No                                                      | Yes                                                              |
| Has a receiver                 | No                                                      | Yes                                                              |
| Can operate on supplied values | Yes                                                     | Yes                                                              |
| Can modify supplied data       | Yes, if given a pointer or mutable reference-like value | Yes, if using a pointer receiver or mutable reference-like value |
| Common purpose                 | General-purpose operations                              | Behavior associated with a type                                  |

For example, a function that calculates the distance between two geographic coordinates may be independent of either coordinate type.

A method that determines whether a particular coordinate is valid may naturally belong to a coordinate type.

The choice should make the code easier to understand and maintain.

## 13. Exercise: Custom Types and Methods

### 13.1 Exercise Overview

In this exercise, you will define custom types and implement methods associated with those types.

The exercise builds on the previous lessons by combining:

- Custom types.
- Structs.
- Functions.
- Value receivers.
- Pointer receivers.
- Encapsulation.

The instructor will provide a separate test harness.

You are responsible for implementing the required types, fields, functions, and methods.

### 13.2 Exercise Directory Structure

Create the following directory:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── custom-types-and-methods/
            ├── go.mod
            ├── custom_types.go
            └── custom_types_test.go
```

Navigate to the exercise directory:

```bash
cd modules/03-introduction-to-go/exercises/custom-types-and-methods
```

Initialize the Go module:

```bash
go mod init custom-types-and-methods
```

Create the source file:

```text
custom_types.go
```

The source file must use the following package declaration:

```go
package customtypes
```

The instructor will supply `custom_types_test.go` separately. It must be saved in the same directory and use the same package declaration.

### 13.3 Required Implementations

Implement the following types and methods in `custom_types.go`.

#### Custom Type 1: `CustomerID`

Define a custom type based on `int`:

```go
type CustomerID int
```

Implement the following method:

```go
func (id CustomerID) IsValid() bool
```

Requirements:

- Return `true` when the ID is greater than zero.
- Return `false` when the ID is zero or negative.
- Do not modify the receiver.

#### Custom Type 2: `Temperature`

Define a custom type based on `float64`:

```go
type Temperature float64
```

Implement the following methods:

```go
func (t Temperature) IsFreezing() bool
```

Requirements:

- Return `true` when the temperature is less than or equal to zero.
- Return `false` when the temperature is greater than zero.

```go
func (t Temperature) ToFahrenheit() float64
```

Requirements:

- Convert the temperature from Celsius to Fahrenheit.
- Use the standard conversion formula.
- Return the result as a `float64`.
- Do not modify the receiver.

#### Struct 1: `Account`

Define the following struct:

```go
type Account struct {
    Balance float64
}
```

Implement the following methods:

```go
func (a Account) GetBalance() float64
```

Requirements:

- Return the account's current balance.
- Do not modify the receiver.

```go
func (a *Account) Deposit(amount float64) bool
```

Requirements:

- Add the supplied amount to the account balance.
- Only positive amounts may be deposited.
- Return `true` when the deposit succeeds.
- Return `false` when the amount is zero or negative.
- A failed deposit must not modify the account balance.

```go
func (a *Account) Withdraw(amount float64) bool
```

Requirements:

- Subtract the supplied amount from the account balance.
- Only positive amounts may be withdrawn.
- A withdrawal must not exceed the available balance.
- Return `true` when the withdrawal succeeds.
- Return `false` when the amount is zero, negative, or greater than the available balance.
- A failed withdrawal must not modify the account balance.

#### Struct 2: `Customer`

Define the following struct:

```go
type Customer struct {
    ID        CustomerID
    FirstName string
    LastName  string
    Active    bool
}
```

Implement the following methods:

```go
func (c Customer) FullName() string
```

Requirements:

- Return the customer's first and last names separated by one space.
- Do not add additional whitespace or punctuation.
- Do not modify the receiver.

```go
func (c Customer) IsActive() bool
```

Requirements:

- Return the value of the `Active` field.
- Do not modify the receiver.

```go
func (c *Customer) Deactivate()
```

Requirements:

- Set the customer's `Active` field to `false`.
- Modify the original customer value.
- Do not change any other fields.

### 13.4 Implementation Guidelines

As you complete the exercise:

- Use the exact type and method names provided.
- Use the specified receiver types.
- Use pointer receivers when the method must modify the original value.
- Use value receivers for methods that only inspect or calculate information.
- Do not introduce additional validation unless required by the exercise.
- Do not change the supplied function signatures.
- Keep each method focused on its stated responsibility.

### 13.5 Testing Your Implementation

The instructor will supply `custom_types_test.go` separately.

Once the test file is in the exercise directory, run:

```bash
go test -v ./...
```

The test harness will evaluate:

- Custom type definitions.
- Valid and invalid customer IDs.
- Temperature comparisons and conversions.
- Account balance retrieval.
- Successful and unsuccessful deposits.
- Successful and unsuccessful withdrawals.
- Customer name formatting.
- Customer activity status.
- Pointer-receiver behavior and modification of original values.

You should also run:

```bash
gofmt -w .
go vet ./...
go test ./...
```

All supplied tests must pass before submitting the exercise.

## 14. Expected Deliverables

Your exercise directory should contain:

| File                   | Purpose                                         |
|------------------------|-------------------------------------------------|
| `go.mod`               | Defines the exercise's Go module                |
| `custom_types.go`      | Contains the custom types, structs, and methods |
| `custom_types_test.go` | Instructor-supplied test harness                |

You should also be able to explain why a method uses a value receiver or pointer receiver and describe how custom types improve code organization.

## 15. Lesson Completion Criteria

This lesson is complete when you can demonstrate that:

- You can define custom types using the `type` keyword.
- You understand the difference between type definitions and aliases.
- You can define methods on custom types.
- You understand value receivers and pointer receivers.
- You can explain when to use each receiver type.
- You can implement methods that inspect and modify struct values.
- You understand how Go controls visibility through exported and unexported identifiers.
- You have implemented all required types and methods.
- All instructor-supplied tests pass.
- Your source code is formatted and passes `go vet`.
- Your work has been committed and pushed to your development branch.

## 16. Next Lesson

The next lesson is **Lesson 07: Object-Oriented Design Principles**.

You will build on custom types, structs, and methods to explore how Go supports object-oriented design principles without traditional classes and inheritance.

The lesson will cover encapsulation, composition, interfaces, and polymorphism, and will bring together the concepts introduced throughout this module.

| [← Previous: Lesson 05](05-data-structures.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 07 →](07-object-oriented-design-principles.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------------:|
