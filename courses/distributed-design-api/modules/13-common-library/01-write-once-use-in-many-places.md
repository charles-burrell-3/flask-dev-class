| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-shared-errors.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------:|

# Module 13: Common Library Components
## Lesson 01: Write Once, Use in Many Places

## Introduction

As an application grows, it is common for multiple services to need the same data structures, error definitions, and interfaces.

For example, the PII detection application has several components:

- **PII Service Interface (PIISI):** Accepts client requests and manages scan submissions.
- **Scanner Service:** Processes submitted content and identifies potential PII.
- **DB Service:** Manages persistent job information and scan results.

Although these services have different responsibilities, they need to communicate using consistent data structures.

Without a shared library, each service could define its own version of the same structures. This creates duplication and increases the likelihood that the services will become incompatible.

This lesson introduces the concept of a common library and explains why it is useful in distributed application development.

## The Problem with Duplicated Definitions

Imagine that PIISI and Scanner Service both need to work with a job identifier.

PIISI defines the following structure:

```go
type JobRequest struct {
    JobID string `json:"job_id"`
}
```

Scanner Service independently defines:

```go
type JobRequest struct {
    JobId string `json:"job_id"`
}
```

These structures currently represent the same information. However, they are independently maintained.

This creates several potential problems:

1. **Inconsistent changes:** One service may change a field while another service continues using the old definition.
2. **Duplicated maintenance:** Developers must update multiple definitions whenever a shared contract changes.
3. **Inconsistent validation:** Services may interpret the same data differently.
4. **Increased testing effort:** Each implementation must be tested to ensure that it remains compatible with the others.

The problem becomes more significant as additional services and data structures are introduced.

## Introducing a Common Library

A common library provides a single location for definitions that multiple applications need to use.

Instead of independently defining a shared structure, each service imports the common library and uses its definition.

Conceptually:

```text
             Common Library
             --------------
             Shared Errors
             Request Types
             Response Types
             Job Types
             Scan Types
                    |
          +---------+---------+
          |         |         |
        PIISI    Scanner    DB Service
                 Service
```

The common library is not another running service. It is a Go module that applications import as a dependency.

Each application uses the same definitions when compiling its own code.

### Benefits

A common library provides several advantages:

- **Consistency:** All applications use the same definitions.
- **Maintainability:** Shared changes can be made in one location.
- **Reusability:** New applications can use existing components.
- **Testability:** Shared components can have their own tests.
- **Clearer contracts:** Developers have a common reference for the structures exchanged between application components.

## What Belongs in the Common Library?

A useful rule is that the common library should contain definitions and functionality that are genuinely shared by multiple applications.

For this project, appropriate components include:

| Component           | Purpose                                              |
|---------------------|------------------------------------------------------|
| Shared errors       | Consistent error definitions and handling            |
| Request structures  | Standardize requests between application components  |
| Response structures | Standardize responses between application components |
| Job structures      | Represent job information consistently               |
| Scan structures     | Represent scan results consistently                  |
| Enumerations        | Define supported job statuses and violation types    |

The common library should not become a place to put every function that might be useful.

### What Does Not Belong in the Common Library?

Application-specific responsibilities should remain within their respective services.

| Responsibility                   | Appropriate location |
|----------------------------------|----------------------|
| HTTP routing and API handlers    | PIISI                |
| API key authentication           | PIISI                |
| Fingerprint generation           | PIISI                |
| PII detection logic              | Scanner Service      |
| SQS message processing           | Scanner Service      |
| Database queries and persistence | DB Service           |
| DynamoDB configuration           | DB Service           |

For example, the common library can define a structure representing a scan result, but it should not contain the code that searches submitted content for PII.

Likewise, it can define a shared job status type, but it should not contain the database operations used to update that status.

Keeping these responsibilities separate prevents the common library from becoming tightly coupled to any one application.

## Shared Libraries and Distributed Services

It is important to understand the difference between a shared library and a distributed service.

A distributed service runs independently and communicates with other services through a defined interface, such as HTTP or SQS.

A shared library is imported directly into an application. Its code becomes part of that application's compiled program.

For example:

- PIISI imports the common library and uses its request and response structures.
- Scanner Service imports the same library and uses its message and scan structures.
- DB Service imports the same library and uses its job structures.

The services still communicate through their established interfaces. Importing a common library does not eliminate the need for those interfaces.

It simply ensures that the applications have consistent definitions for the information they exchange.

## Managing Changes to Shared Components

A shared library introduces an important consideration: changes can affect multiple applications.

Suppose the common library contains a structure used by PIISI and Scanner Service. Changing a field name or its JSON representation could break communication between those applications.

For this reason, shared libraries should be versioned.

Applications should explicitly depend on a version of the common library rather than automatically receiving every change.

The next lessons will establish the shared definitions. A later lesson will cover publishing the library and making it available to other Go modules.

When changing a shared contract, consider:

1. Which applications use the component?
2. Will the change remain compatible with existing consumers?
3. Do consuming applications need to be updated?
4. Should the change require a new library version?

## Exercise: Identify Shared Components

Review the responsibilities of PIISI, Scanner Service, and DB Service.

Create a document named `common-library-analysis.md` and complete the following exercises.

### Part 1: Identify Reusable Definitions

For each item below, determine whether it belongs in the common library or should remain within an individual service.

| Item                              | Your decision |
|-----------------------------------|---------------|
| Job status definitions            |               |
| HTTP request handlers             |               |
| Scan result structure             |               |
| DynamoDB query functions          |               |
| Shared error definitions          |               |
| PII detection functions           |               |
| SQS message structure             |               |
| API key validation                |               |
| Job request structure             |               |
| Database connection configuration |               |

For each decision, explain why the item belongs in that location.

### Part 2: Identify the Consumers

For each proposed shared component, identify which services need to use it.

| Shared component    | PIISI | Scanner Service | DB Service |
|---------------------|-------|-----------------|------------|
| Shared errors       |       |                 |            |
| Job scan request    |       |                 |            |
| Job scan response   |       |                 |            |
| Scanner SQS message |       |                 |            |
| Scan result         |       |                 |            |
| Job status          |       |                 |            |

Mark each service that needs the component.

### Part 3: Consider Compatibility

Answer the following questions:

1. What problems could occur if PIISI and Scanner Service independently define the same request structure?
2. Why should application-specific functionality remain outside the common library?
3. Why should the common library be versioned?
4. What could happen if a shared structure changes without updating its consumers?
5. Why does importing a common library not eliminate the need for service interfaces?

## Expected Deliverables

Complete `common-library-analysis.md` with:

- Your shared-component classification.
- The services that consume each shared component.
- Your answers to the compatibility questions.

Do not implement the common library in this exercise. The following lessons will establish its actual Go interfaces and structures.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-shared-errors.md) |
|:----------------------------------|:------------------------------------------------:|-----------------------------------------:|
