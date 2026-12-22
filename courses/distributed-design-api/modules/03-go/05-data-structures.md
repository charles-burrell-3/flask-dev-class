| [← Previous: Lesson 04](04-primitive-types.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-custom-types-and-methods.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|

# Module 03: Introduction to Go
## Lesson 05: Data Structures

## 1. Introduction

Go provides several built-in ways to organize and work with data. These data structures allow programs to store collections of values, associate values with keys, and represent more complex information.

In this lesson, you will work with four fundamental Go data structures:

- **Arrays** — fixed-size collections of elements of the same type.
- **Slices** — flexible, dynamically sized views of arrays.
- **Maps** — collections of key-value pairs.
- **Structs** — collections of fields that represent a single value or entity.

You will learn how to declare, initialize, access, modify, and pass these structures to functions.

The practical exercise uses a separately supplied test harness. You will implement the required functions and use the tests to verify your work.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

1. Explain the differences between arrays and slices.
2. Declare, initialize, and access array elements.
3. Create, modify, and iterate over slices.
4. Declare and manipulate maps.
5. Check whether a map contains a particular key.
6. Define and initialize structs.
7. Access and modify struct fields.
8. Pass arrays, slices, maps, and structs to functions.
9. Use each data structure appropriately when solving programming problems.

## 3. Prerequisites

Before beginning this lesson, you should have:

- Completed the previous lessons in this module.
- Installed and configured the Go toolchain.
- Created and executed basic Go programs.
- An understanding of variables, functions, and primitive types.
- Access to the course GitHub repository.
- Created and switched to the development branch for this module.

You should also be familiar with running Go tests using:

```bash
go test ./...
```

## 4. Arrays

An array is a fixed-size collection of elements. Every element in an array must have the same type.

The size of an array is part of its type. Consequently, an array containing five integers is a different type from an array containing ten integers.

### 4.1 Declaring Arrays

An array declaration specifies the number of elements and their type.

For example:

```go
var scores [5]int
```

This declares an array named `scores` containing five integers.

Go initializes array elements to their type's zero value. For an integer array, every element initially contains `0`.

You can also initialize an array when declaring it:

```go
scores := [5]int{85, 90, 78, 92, 88}
```

Go can infer the array length from the number of supplied elements:

```go
scores := [...]int{85, 90, 78, 92, 88}
```

### 4.2 Accessing Array Elements

Array elements are accessed using an index.

Indexes begin at zero:

```go
scores := [5]int{85, 90, 78, 92, 88}

firstScore := scores[0]
lastScore := scores[4]
```

The following table illustrates the relationship between an array's indexes and its values.

| Index | Value |
|------:|------:|
|     0 |    85 |
|     1 |    90 |
|     2 |    78 |
|     3 |    92 |
|     4 |    88 |

Attempting to access an index outside the array's valid range causes a runtime panic.

### 4.3 Modifying Array Elements

Individual elements can be changed by assigning a new value to an index:

```go
scores[2] = 80
```

The array retains its original size.

### 4.4 Iterating Over Arrays

You can use a `for` loop to iterate over an array.

A traditional loop provides access to the index:

```go
for i := 0; i < len(scores); i++ {
    // Work with scores[i].
}
```

Alternatively, use `range`:

```go
for index, score := range scores {
    // Work with index and score.
}
```

If you only need the value, you can omit the index:

```go
for _, score := range scores {
    // Work with score.
}
```

### 4.5 Array Assignment and Function Parameters

Arrays are value types. Assigning an array to another variable copies its elements.

Similarly, passing an array to a function passes a copy of the array. Changes made to the function's parameter do not change the original array.

This behavior is important when deciding whether an array or a slice is appropriate.

## 5. Slices

A slice is a flexible, dynamically sized sequence of elements.

Slices are used more frequently than arrays in typical Go applications because they allow collections to grow and shrink as needed.

A slice is built on top of an underlying array. It provides access to a portion of that array and tracks its length and capacity.

### 5.1 Declaring and Initializing Slices

A slice can be declared without specifying its length:

```go
var names []string
```

This creates a nil slice.

You can initialize a slice with values:

```go
names := []string{"Alice", "Bob", "Charlie"}
```

You can also create an empty slice using `make`:

```go
names := make([]string, 0)
```

Although both a nil slice and an empty slice have a length of zero, they are not identical.

### 5.2 Length and Capacity

Slices have two important properties:

- **Length:** The number of elements currently contained in the slice.
- **Capacity:** The number of elements the slice can hold before its underlying array needs to be replaced.

Use the built-in `len` and `cap` functions to inspect these properties:

```go
numbers := make([]int, 3, 5)

length := len(numbers)
capacity := cap(numbers)
```

In this example, the slice has a length of three and a capacity of five.

### 5.3 Accessing and Modifying Slice Elements

Like arrays, slices use zero-based indexes.

```go
names := []string{"Alice", "Bob", "Charlie"}

firstName := names[0]

names[1] = "Robert"
```

You can use `append` to add elements:

```go
names = append(names, "Diana")
```

The result of `append` must be assigned back to the slice variable because the operation may return a new slice.

You can append multiple elements in a single operation:

```go
names = append(names, "Edward", "Frank")
```

You can also append the elements of another slice using the variadic expansion operator:

```go
additionalNames := []string{"Grace", "Henry"}

names = append(names, additionalNames...)
```

### 5.4 Creating Slices from Existing Slices

The slice expression allows you to create a new slice representing part of an existing collection.

```go
numbers := []int{10, 20, 30, 40, 50}

subset := numbers[1:4]
```

The resulting slice contains the elements at indexes 1, 2, and 3.

The ending index is exclusive.

A slice created this way generally shares its underlying array with the original slice. Modifying an element through one slice may therefore affect the other.

### 5.5 Iterating Over Slices

You can iterate over slices using either a traditional `for` loop or `range`.

```go
for index, name := range names {
    // Work with index and name.
}
```

Slices are particularly useful when the number of elements is not known in advance.

## 6. Maps

A map is a collection of key-value pairs.

Maps allow you to retrieve a value using its associated key rather than a numeric index.

Each key in a map must be unique. The key type must support comparison, and all values in a map must have the same type.

### 6.1 Declaring and Initializing Maps

A map declaration specifies both its key type and value type.

For example:

```go
var ages map[string]int
```

This declares a map that associates strings with integers.

A map declared this way is nil and cannot be used to store values until it is initialized.

You can initialize a map using `make`:

```go
ages := make(map[string]int)
```

You can also initialize it with values:

```go
ages := map[string]int{
    "Alice": 30,
    "Bob":   25,
    "Charlie": 28,
}
```

### 6.2 Adding and Updating Map Entries

Assigning a value to a key adds a new entry or updates an existing entry.

```go
ages["Diana"] = 32
ages["Alice"] = 31
```

Map entries can be accessed using their keys:

```go
aliceAge := ages["Alice"]
```

If the requested key does not exist, Go returns the zero value for the map's value type.

For an integer map, this means a missing key returns `0`.

### 6.3 Checking Whether a Key Exists

A map lookup can return two values:

1. The value associated with the key.
2. A boolean indicating whether the key exists.

For example:

```go
age, exists := ages["Alice"]
```

The `exists` variable is `true` if the key is present and `false` otherwise.

This distinction matters when a zero value is also a valid stored value.

For example, a map might contain a person's age as `0`. Checking only the returned integer would not tell you whether the key exists.

### 6.4 Removing Map Entries

Use the built-in `delete` function to remove an entry:

```go
delete(ages, "Bob")
```

Deleting a key that does not exist is safe and does not cause an error.

### 6.5 Iterating Over Maps

Use `range` to iterate over a map:

```go
for name, age := range ages {
    // Work with name and age.
}
```

**Important:** Go does not guarantee a consistent iteration order for maps.

If your program requires a particular order, you must explicitly sort or otherwise organize the keys.

## 7. Structs

A struct is a collection of named fields.

Structs allow you to group related information into a single value. They are commonly used to represent entities such as customers, products, orders, and configuration settings.

Unlike arrays and slices, the fields of a struct can have different types.

### 7.1 Defining a Struct

A struct is defined using the `type` and `struct` keywords.

For example:

```go
type Person struct {
    Name string
    Age  int
}
```

This defines a new type named `Person` with two fields:

| Field | Type   | Description       |
|-------|--------|-------------------|
| Name  | string | The person's name |
| Age   | int    | The person's age  |

Defining a struct creates a type. It does not automatically create an instance of that type.

### 7.2 Creating Struct Values

You can create a struct value using a composite literal.

The recommended approach is to specify field names:

```go
person := Person{
    Name: "Alice",
    Age:  30,
}
```

You can also declare a variable without explicitly initializing its fields:

```go
var person Person
```

In this case, each field receives its zero value.

For the `Person` struct, `Name` is initially an empty string and `Age` is initially zero.

### 7.3 Accessing and Modifying Fields

Use the dot operator to access a field:

```go
name := person.Name
```

You can also modify a field:

```go
person.Age = 31
```

Struct fields can be accessed and modified individually.

### 7.4 Passing Structs to Functions

Structs can be passed to functions just like other values.

For example, a function might accept a `Person` value and return whether that person is an adult.

When a struct is passed by value, the function receives a copy. Changes to the copy do not modify the original struct.

Pointers can be used when a function needs to modify the original value. Pointers and their use with structs will be explored in greater detail in later lessons.

### 7.5 Structs as Application Data Models

Structs are especially important when developing APIs.

An API frequently receives, processes, and returns structured information.

For example, a product might be represented using a struct containing:

| Field     | Type    | Description                      |
|-----------|---------|----------------------------------|
| ID        | int     | Unique product identifier        |
| Name      | string  | Product name                     |
| Price     | float64 | Product price                    |
| Available | bool    | Whether the product is available |

Later modules will build on this concept when introducing API request and response models.

## 8. Choosing the Appropriate Data Structure

Each data structure has different characteristics and use cases.

| Data Structure | Characteristics                            | Common Uses                                            |
|----------------|--------------------------------------------|--------------------------------------------------------|
| Array          | Fixed size; elements have the same type    | Collections with a known, fixed number of elements     |
| Slice          | Flexible size; elements have the same type | Lists and collections that change over time            |
| Map            | Key-value pairs; unique keys               | Lookups, indexes, and associations                     |
| Struct         | Named fields that may have different types | Representing entities and grouping related information |

In general:

- Use an array when the number of elements is fixed and known.
- Use a slice when working with a collection that may grow or shrink.
- Use a map when you need to associate values with keys.
- Use a struct when you need to represent a value composed of multiple related fields.

## 9. Exercise: Implementing Data Structures 

### 9.1 Exercise Overview

For this exercise, you will implement a set of functions that demonstrate your ability to work with arrays, slices, maps, and structs.

The instructor will provide a separate Go test file containing the test cases.

You are responsible for implementing the required functions in the supplied source file.

Do not modify the supplied test file to make your implementation pass.

### 9.2 Exercise Directory Structure

Create the following directory:

```text
modules/
└── 03-introduction-to-go/
    └── exercises/
        └── data-structures/
            ├── go.mod
            ├── data_structures.go
            └── data_structures_test.go
```

Navigate to the exercise directory:

```bash
cd modules/03-introduction-to-go/exercises/data-structures
```

Initialize the Go module:

```bash
go mod init data-structures
```

Create the source file:

```text
data_structures.go
```

The source file must use the following package declaration:

```go
package datastructures
```

The instructor will supply `data_structures_test.go` separately. It must be saved in the same directory and use the same package declaration.

### 9.3 Required Implementations

Create `data_structures.go` with the following type and function stubs and implement each according to its inline requirements.

```go
package datastructures

// Person represents a person with a name and an age.
type Person struct {
	Name string
	Age  int
}

// SumArray returns the sum of all five integers in values.
//
// Requirements:
// - Accept an array containing exactly five integers.
// - Return the sum of all five elements.
// - Do not modify the supplied array.
func SumArray(values [5]int) int {
	// TODO: Implement SumArray.
	return 0
}

// ContainsArrayValue reports whether target exists in values.
//
// Requirements:
// - Accept an array containing exactly five integers.
// - Return true if target exists in the array; false otherwise.
// - Use exact integer equality.
func ContainsArrayValue(values [5]int, target int) bool {
	// TODO: Implement ContainsArrayValue.
	return false
}

// FilterPositive returns a new slice containing only positive integers from values.
//
// Requirements:
// - Preserve the original relative order of retained elements.
// - Exclude zero and negative values.
// - Do not modify the supplied slice.
// - Return an initialized empty slice ([]int{}) when there are no positive
//   values, including when values is nil or empty.
func FilterPositive(values []int) []int {
	// TODO: Implement FilterPositive.
	return nil
}

// AppendValue returns a new slice containing all original elements followed by value.
//
// Requirements:
// - Preserve the original element order.
// - Do not change the length or contents of the original slice.
// - Correctly handle nil and empty input slices.
func AppendValue(values []int, value int) []int {
	// TODO: Implement AppendValue.
	return nil
}

// CountWords returns a map counting occurrences of each string in words.
//
// Requirements:
// - Use the complete string as the map key.
// - Treat uppercase and lowercase strings as different values.
// - Treat an empty string as a valid value to count.
// - Return an initialized empty map (map[string]int{}) when words is nil or empty.
func CountWords(words []string) map[string]int {
	// TODO: Implement CountWords.
	return nil
}

// GetMapValue looks up key in values.
//
// Requirements:
// - Return the associated value and true if key exists.
// - Return 0 and false if key does not exist.
// - Correctly handle nil maps.
// - Do not modify the supplied map.
func GetMapValue(values map[string]int, key string) (int, bool) {
	// TODO: Implement GetMapValue.
	return 0, false
}

// CreatePerson constructs and returns a Person struct.
//
// Requirements:
// - Assign name to the Name field and age to the Age field.
// - Do not impose additional validation on either value.
func CreatePerson(name string, age int) Person {
	// TODO: Implement CreatePerson.
	return Person{}
}

// IsAdult reports whether person is 18 or older.
//
// Requirements:
// - Return true when person.Age is 18 or greater (18 is considered adult).
// - Return false when person.Age is less than 18.
func IsAdult(person Person) bool {
	// TODO: Implement IsAdult.
	return false
}

// FormatPerson returns a formatted description of person.
//
// Requirements:
// - Return the exact format: "Name: <name>, Age: <age>"
//   (for example: "Name: Alice, Age: 30").
// - Do not add extra text, whitespace, or punctuation.
func FormatPerson(person Person) string {
	// TODO: Implement FormatPerson.
	return ""
}
```

### 9.4 Testing Your Implementation

The instructor will provide the test harness separately.

Once the supplied test file is in the exercise directory, run:

```bash
go test -v ./...
```

The tests will evaluate:

- Array element access and calculations.
- Array searches.
- Slice filtering and appending.
- Empty and nil slice handling.
- Map creation and value counting.
- Map lookups, including missing keys.
- Struct creation and field assignment.
- Struct-based calculations and formatting.
- Boundary conditions and edge cases.

You should also run:

```bash
gofmt -w .
go vet ./...
go test ./...
```

All supplied tests must pass before submitting the exercise.

### 9.5 Implementation Guidelines

As you complete the exercise, consider the following:

- Avoid modifying input collections unless the requirements explicitly permit it.
- Use `range` where it makes collection iteration clearer.
- Use `len` when determining the number of elements in an array or slice.
- Use the two-value map lookup when you need to distinguish between a missing key and a key containing a zero value.
- Use named fields when creating struct values.
- Keep each function focused on its stated responsibility.
- Do not introduce unnecessary global variables or additional dependencies.

## 10. Expected Deliverables

Before completing this lesson, your exercise directory should contain:

| File                      | Purpose                                                   |
|---------------------------|-----------------------------------------------------------|
| `go.mod`                  | Defines the exercise's Go module                          |
| `data_structures.go`      | Contains the required struct and function implementations |
| `data_structures_test.go` | Instructor-supplied test harness                          |

You should also be able to explain the differences between arrays, slices, maps, and structs and describe when each is appropriate.

## 11. Lesson Completion Criteria

This lesson is complete when you can demonstrate that:

- You understand how arrays are declared, initialized, accessed, and modified.
- You understand how slices differ from arrays.
- You can append elements to slices and iterate over them.
- You can create, update, and retrieve map entries.
- You can determine whether a map contains a particular key.
- You can define structs and work with their fields.
- You have implemented all nine required functions.
- All instructor-supplied tests pass.
- Your source code is formatted and passes `go vet`.
- Your work has been committed and pushed to your development branch.

## 12. Next Lesson

The next lesson is **Lesson 06: Custom Types and Methods**.

You will learn how to define custom types in Go, attach methods to those types, and use methods to organize behavior around the data they represent.

| [← Previous: Lesson 04](04-primitive-types.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-custom-types-and-methods.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|
