# Module 08: Application High-Level Design

## Overview

In this module, you will design the high-level architecture of a distributed application that detects Personally Identifiable Information (PII) in submitted text.

The application will allow users to submit textual content for scanning. The system will identify supported PII categories, process requests asynchronously, and make scan results available to clients.

The purpose of this module is to establish the application's architecture and define the responsibilities and interactions of its major components before implementation begins.

## Application requirements

The application must support the following capabilities:

- Accept text submitted as a Base64-encoded binary payload.
- Detect the following categories of PII:
  - National identification numbers.
  - Passport numbers.
  - Driver's license numbers.
- Support identification formats for:
  - United States.
  - Canada.
  - Mexico.
- Allow users to submit a file for scanning through a client interface. The client must read the file from the user's local drive and convert its contents to Base64 before submitting it to the service. The server must not attempt to access the client's local file path.
- Process scan requests asynchronously.
- Return a unique job number when a scan request is accepted.
- Allow clients to poll for the status and results of a submitted job.
- Avoid scanning identical text repeatedly by identifying previously processed content.
- Store scan results without retaining the original submitted text.
- Log the start and completion of operations, along with relevant errors.

## Proposed high-level architecture

The application will initially be designed around three primary application components:

1. **PII Service Interface** — the entry point for client requests. It accepts scan requests, validates them, coordinates job creation, and provides job status and results.
2. **DB Service** — the sole application-level interface to the database. It manages job records, scan results, and information used to identify previously processed content.
3. **Scanner** — a separately deployable component that consumes scan requests, detects PII, and reports the results.

A message queue connects the PII Service Interface to the Scanner, allowing scan requests to be processed asynchronously.

### High-level architecture drawing

The following diagram illustrates the proposed component structure and the primary communication paths.

```mermaid
flowchart TB
    Client["Client Application"]

    subgraph Application["PII Detection Application"]
        API["PII Service Interface"]
        Queue[("Message Queue")]
        Scanner["Scanner"]
        DBService["DB Service"]
        Database[("Database")]
    end

    Client -->|"HTTPS: Submit scan request"| API
    API -->|"Create job / Check existing result"| DBService
    DBService -->|"Read and write records"| Database

    API -->|"Publish scan job"| Queue
    Queue -->|"Deliver scan job"| Scanner

    Scanner -->|"Update job status and store results"| DBService

    Client -->|"HTTPS: Poll job status and results"| API
    API -->|"Retrieve job information"| DBService
```

**Communication paths:**

| Communication                         | Purpose                                                                            |
|---------------------------------------|------------------------------------------------------------------------------------|
| Client → PII Service Interface        | Submit scan requests and retrieve job status or results.                           |
| PII Service Interface → DB Service    | Create jobs, check for previously processed content, and retrieve job information. |
| PII Service Interface → Message Queue | Publish accepted scan jobs for asynchronous processing.                            |
| Message Queue → Scanner               | Deliver scan jobs to available Scanner instances.                                  |
| Scanner → DB Service                  | Update job status and persist scan results.                                        |
| DB Service → Database                 | Perform all application-level database operations.                                 |

The Scanner must not connect directly to the database. All application-level database access must go through the DB Service.

This architecture is a starting point. The detailed responsibilities, communication contracts, and processing workflows will be developed throughout the module.

## Asynchronous processing

A scan request should not require the client to wait until PII detection is complete.

Instead, the application will:

1. Accept and validate the scan request.
2. Create a job and return its unique identifier.
3. Place the job on the message queue.
4. Allow a Scanner instance to retrieve and process the job.
5. Store the scan results and update the job status.
6. Allow the client to retrieve the status and results using the job identifier.

This approach allows the application to handle multiple requests without requiring the client connection to remain open during scanning.

## Duplicate detection and data persistence

The application must avoid repeatedly scanning identical text.

However, it must not retain the original submitted text in the database.

The architecture will therefore need a mechanism for identifying previously submitted content without storing that content itself. One possible approach is to calculate a content fingerprint using a cryptographic hash or keyed hash.

The design must consider:

- How the fingerprint is calculated.
- Whether identical content produces the same fingerprint.
- How fingerprints are stored and associated with scan results.
- The privacy implications of storing fingerprints.
- How the application handles hash collisions.
- Whether normalization is required before calculating a fingerprint.

These decisions will be explored in the data persistence and duplicate detection lesson.

## Module lessons

| Lesson | Topic                                      | Description                                                                                                       |
|--------|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| 00     | Module Overview                            | Understand the purpose, requirements, and proposed architecture.                                                  |
| 01     | Application Requirements and Architecture  | Identify functional and non-functional requirements and establish the initial architecture.                       |
| 02     | Service Responsibilities and Communication | Define component boundaries, responsibilities, and communication contracts.                                       |
| 03     | Asynchronous Processing and Job Management | Design job creation, queue processing, status transitions, and client polling.                                    |
| 04     | Data Persistence and Duplicate Detection   | Design the data model and a mechanism for identifying previously scanned content without retaining original text. |
| 05     | Logging and Operational Considerations     | Define logging, error handling, monitoring, and operational requirements.                                         |
| 06     | Module Review                              | Consolidate the design and prepare for implementation.                                                            |

## Expected deliverables

By the end of this module, you should have produced a high-level design that includes:

- A documented set of functional and non-functional requirements.
- A high-level architecture diagram.
- Clearly defined component responsibilities.
- Documented communication paths and contracts.
- An asynchronous processing workflow.
- A proposed job lifecycle and status model.
- A data persistence design.
- A duplicate detection strategy.
- Logging and operational considerations.
- A record of important architectural decisions and unresolved questions.

These documents will form the design specification for the implementation work in subsequent modules.

## Development workflow

Before beginning the module, switch to the `main` branch and pull the latest changes.

Create a new development branch:

```bash
git switch main
git pull origin main
git switch -c module-08-application-high-level-design
```

All work for this module must be committed to this branch. Do not push development changes directly to `main`.

At the end of the module, you will push your branch, create and merge a pull request, update your local `main` branch, create an annotated tag, and delete the development branch.

## Review

The module is complete when you can explain:

- Why the application is divided into separate components.
- Why scan requests are processed asynchronously.
- How the components communicate.
- How job status and results are managed.
- How duplicate content can be identified without retaining the original text.
- How the application avoids exposing submitted PII through logs or unnecessary data storage.

You should also be able to explain the trade-offs involved in the proposed architecture and identify decisions that need to be made before implementation begins.

The module review will consolidate these decisions and prepare the design for the next stage of the course.

## The lessons

| Lesson | Topic                                                                                          | You'll install |
|--------|------------------------------------------------------------------------------------------------|----------------|
| 01     | [Service Responsibilities and Communication](01-service-responsibilities-and-communication.md) | Nothing        |
| 02     | [Asynchronous Processing and Job Management](02-asynchronous-processing-and-job-management.md) | Nothing        |
| 03     | [Data Persistence and Duplicate Detection](03-data-persistence-and-duplicate-detection.md)     | Nothing        |
| 04     | [Logging and Operational Considerations](04-logging-and-operational-considerations.md)         | Nothing        |
| 05     | [Review](05-review.md)                                                                         | Nothing        |