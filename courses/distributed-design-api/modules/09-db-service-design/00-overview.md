

# Module 09: DB Service Design

## 1. Introduction

In the previous module, you designed the high-level architecture of the PII Detection Application and established that the DB Service is the application's sole interface to persistent storage.

The DB Service is responsible for providing a consistent interface through which other components can create, retrieve, find, and update job records.

In this module, you will define the DB Service API contract.

You will identify the inputs accepted by each operation, the outputs returned, the errors that can occur, and how these operations will be represented in an OpenAPI specification.

The objective is to produce a clear, unambiguous API contract that can guide implementation and integration with the rest of the application.

## 2. Learning Objectives

By the end of this module, you should be able to:

- Identify the responsibilities and boundaries of the DB Service.
- Define the inputs required by each DB Service operation.
- Define consistent output structures for successful operations.
- Identify possible errors and determine how they should be represented.
- Design an API that exposes application-level operations rather than database implementation details.
- Write an OpenAPI specification describing the DB Service.
- Use reusable OpenAPI components to avoid unnecessary duplication.

## 3. DB Service Responsibilities

The DB Service is the only component permitted to communicate directly with the application's database.

Other components must use the DB Service API rather than accessing the database themselves.

The DB Service must support the following operations:

| Operation           | Purpose                                                                                                      |
|---------------------|--------------------------------------------------------------------------------------------------------------|
| Create job          | Create a new job record using its fingerprint, or identify an existing job if the fingerprint already exists |
| Find by fingerprint | Find an existing job using its fingerprint and return only its job ID                                        |
| Get job             | Retrieve a job, including its status, results, and error information                                         |
| Update job          | Update a job's status and, when supplied, its error and scan results                                         |

These operations form the starting point for the API contract developed throughout this module.

### 3.1 Important Design Constraints

The DB Service API must preserve the architectural and privacy decisions made in Module 08.

In particular:

- Fingerprints are internal application metadata. They must not be exposed to clients.
- The Scanner must not receive fingerprints through queue messages.
- Original submitted text and Base64-encoded content must not be persisted.
- Detected PII values must never be stored or returned.
- Findings contain only a detection type and location.
- The results object must always contain a `findings` list.
- The error object must always be present, using an empty object when there is no error.
- Updating a job must be handled through a single `Update job` operation. There must not be a separate operation for storing scan results.

The DB Service should expose application-level operations, not the underlying database's tables, queries, or storage mechanisms.

## 4. Module Lessons

The module is divided into the following lessons:

| Lesson | Topic                 | Description                                                            |
|--------|-----------------------|------------------------------------------------------------------------|
| 00     | Module Overview       | Introduction to DB Service design and its responsibilities             |
| 01     | Inputs                | Define the input structures and required fields for each operation     |
| 02     | Outputs               | Define successful responses and their data structures                  |
| 03     | Possible Errors       | Identify error conditions, error structures, and appropriate responses |
| 04     | OpenAPI Specification | Translate the API contract into a reusable OpenAPI specification       |
| 05     | Module Review         | Review and consolidate the completed DB Service contract               |

Each lesson builds on the previous one. By the end of the module, the inputs, outputs, and errors should form a consistent contract that can be represented in OpenAPI.

## 5. Development Approach

This module is focused on API design rather than implementation.

You should not write the DB Service implementation or select a specific database technology during this module.

Instead, concentrate on defining:

- What information each operation requires.
- What information each operation returns.
- What conditions cause an operation to fail.
- How callers distinguish successful operations from failures.
- How the API communicates its behavior to other developers.

The API should be designed around the needs of PIISI and Scanner, while avoiding unnecessary coupling to either component.

## 6. Expected Deliverables

Create the following directory structure:

```text
modules/
└── 09-db-service-design/
    ├── 00-overview.md
    ├── 01-inputs.md
    ├── 02-outputs.md
    ├── 03-possible-errors.md
    ├── 04-openapi-specification.md
    ├── 05-review.md
    └── design/
        ├── inputs.md
        ├── outputs.md
        ├── errors.md
        └── openapi.yaml
```

The design documents will be developed throughout the module.

The final deliverable is a complete OpenAPI specification that accurately represents the DB Service contract.

## 7. Git Workflow

Before starting the module, ensure that Module 08 has been merged into `main` and tagged.

Update your local repository:

```bash
git switch main
git pull origin main
```

Create a development branch for this module:

```bash
git switch -c module-09-db-service-design
```

All work for this module should be committed to this branch.

Do not commit directly to `main`.

## 8. Module Completion Criteria

This module is complete when:

- [ ] The DB Service's responsibilities and boundaries are clearly defined.
- [ ] All four operations have documented input structures.
- [ ] All four operations have documented successful output structures.
- [ ] Possible errors have been identified and documented.
- [ ] The API contract is consistent with the Module 08 architecture.
- [ ] The OpenAPI specification describes all four operations.
- [ ] Reusable OpenAPI components are used where appropriate.
- [ ] The specification accurately reflects the documented inputs, outputs, and errors.
- [ ] The final design has been reviewed for consistency.

## 9. Next Lesson

The next lesson is **Inputs**.

You will define the input structures for each of the four DB Service operations, including required fields, optional fields, data types, and validation requirements.

## The lessons

| Lesson | Topic                                                                      | You'll install |
|--------|----------------------------------------------------------------------------|----------------|
| 01     | [DB Service Inputs](01-db-service-inputs.md)                               | Nothing        |
| 02     | [DB Service Outputs](02-db-service-outputs.md)                             | Nothing        |
| 03     | [Possible Errors](03-possible-errors.md)                                   | Nothing        |
| 04     | [DB Service OpenAPI Specification](04-db-service-openapi-specification.md) | Nothing        |
| 05     | [Review](05-review.md)                                                     | Nothing        |
