# Module 13: Common Library Components

## Overview

The PII Detector application consists of several independently developed components. Although each component has its own responsibilities, they must agree on how they exchange data and represent common concepts.

This module introduces the **common library**: a Go module containing reusable types, errors, and contracts shared by PIISI, Scanner Service, and DB Service.

The guiding principle is:

> Write once, use in many places.

Instead of defining the same structures independently in each service, we will define them once in the common library and import them wherever needed.

The common library is part of the application's monorepo. It is not a separately deployed service.

## Learning objectives

By the end of this module, you should be able to:

- Explain why distributed applications benefit from shared libraries.
- Identify which types and responsibilities belong in a common library.
- Define reusable Go errors and error codes.
- Define shared request and response structures.
- Define shared job, scan-result, and status types.
- Organize a Go module so other modules in the monorepo can import it.
- Explain how shared contracts reduce inconsistencies between services.

## Lessons

| Lesson | Topic                             | Description                                                                           |
|--------|-----------------------------------|---------------------------------------------------------------------------------------|
| 00     | Overview                          | Introduces the purpose and structure of the common library.                           |
| 01     | Write Once, Use in Many Places    | Identifies which components should be shared and which belong in individual services. |
| 02     | Shared Errors                     | Defines common error types, error codes, and constructors.                            |
| 03     | Shared Request and Response Types | Defines common request and response structures used by the application components.    |
| 04     | Shared Job and Scan Types         | Defines job statuses, scan results, finding locations, and job-related structures.    |
| 05     | Making the Library Available      | Configures the common module for use by the other modules in the monorepo.            |
| 06     | Review                            | Reviews the module's concepts and implementation.                                     |

## Shared components

The common library will contain the following types and contracts.

### Errors

A shared error type and standard error codes allow services to communicate failures consistently.

### Request and response types

| Type                | Go fields                      | JSON properties           |
|---------------------|--------------------------------|---------------------------|
| `JobScanRequest`    | `Base64Content`, `ContentHash` | `content`, `content_hash` |
| `JobScanResponse`   | `JobID`                        | `job_id`                  |
| `ScannerSqsMessage` | `JobID`, `Base64Content`       | `job_id`, `content`       |

The scanner message must not contain a fingerprint or country code.

### Job and scan types

| Type               | Go fields                                                         | JSON properties                                                        |
|--------------------|-------------------------------------------------------------------|------------------------------------------------------------------------|
| `ScanResult`       | `Type`, `Location`                                                | `type`, `location`                                                     |
| `FindingLocation`  | `LineNumber`, `StartIndex`, `EndIndex`                            | `line_number`, `start_index`, `end_index`                              |
| `ScanResults`      | `JobID`, `Findings`                                               | `job_id`, `findings`                                                   |
| `AddJobScan`       | `JobID`, `ContentHash`, `DateCreated`, `DateUpdated`, `JobStatus` | `job_id`, `content_hash`, `date_created`, `date_updated`, `job_status` |
| `JobStatusRequest` | `JobID`                                                           | `job_id`                                                               |
| `JobStatusResult`  | `JobStatus`, `ScanResults`                                        | `job_status`, `scan_results`                                           |
| `UpdateJobStatus`  | `JobID`, `JobStatus`, `Detail`                                    | `job_id`, `job_status`, `detail`                                       |

The `ViolationType` and `JobStatus` types will use named string constants to restrict the values used by the application.

Scan findings contain only the violation type and its location. They must never contain the detected PII value.

## Repository and module arrangement

The application uses four independent Go modules in one monorepo:

```text
distributed-design/
├── Makefile
├── go.work
├── common/
│   └── go.mod
├── scanner/
│   └── go.mod
├── db-service/
│   └── go.mod
└── piisi/
    └── go.mod
```

At the beginning of this module, only the `common` module exists. The other modules will be introduced in their respective modules of the course.

The `go.work` file at the repository root allows the Go toolchain to resolve local module dependencies during development. It is a workspace file, not a Go module.

## Important design boundaries

The common library contains reusable contracts and types. It does not contain the implementation responsibilities of individual services.

| Component       | Responsibility                                                                         |
|-----------------|----------------------------------------------------------------------------------------|
| Common library  | Shared data structures, enums, and errors                                              |
| PIISI           | Client-facing HTTP API, request validation, fingerprint generation, and job submission |
| Scanner Service | PII detection and scan processing                                                      |
| DB Service      | Persistence and database operations                                                    |

The fingerprint is an internal duplicate-detection mechanism. It must not be included in messages sent to Scanner Service.

The application must not store or return detected PII values. Scan findings contain only their type and location.

## Branch setup

Before beginning the module, update your local repository and create a development branch:

```bash
git switch main
git pull origin main
git switch -c module-13-common-library-components
```

Complete each lesson on this branch. The final lesson will walk you through submitting and merging your work.

## The lessons

| Lesson | Topic                                                                        | You'll install |
|--------|------------------------------------------------------------------------------|----------------|
| 01     | [Write Once, Use in Many Places](01-write-once-use-in-many-places.md)        | Nothing        |
| 02     | [Shared Errors](02-shared-errors.md)                                         | Nothing        |
| 03     | [Shared Request and Response Types](03-shared-request-and-response-types.md) | Nothing        |
| 04     | [Shared Job and Scan Types](04-shared-job-and-scan-types.md)                 | Nothing        |
| 05     | [Making the Library Available](05-making-the-library-available.md)           | Nothing        |
| 06     | [Review](06-review.md)                                                       | Nothing        |