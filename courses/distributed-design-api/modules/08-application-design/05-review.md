| [← Previous: Lesson 04](04-logging-and-operational-considerations.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 08: Application High-Level Design
## Lesson 05: Review

## 1. Module Summary

In this module, you developed the high-level design for the PII Detection Application.

The objective was to identify the application's requirements, define its major components, establish their responsibilities, and describe how they communicate.

You also considered asynchronous processing, job management, data persistence, duplicate detection, logging, and operational monitoring.

The module focused on architectural decisions rather than implementation. The designs produced here will provide the foundation for the detailed service designs and implementation work in subsequent modules.

## 2. Topics Covered

| Lesson | Topic                                      | Key Concepts                                                              |
|--------|--------------------------------------------|---------------------------------------------------------------------------|
| 00     | Module Overview                            | Application scope, architecture, and requirements                         |
| 01     | Service Responsibilities and Communication | PIISI, DB Service, Scanner, message queue, service boundaries             |
| 02     | Asynchronous Processing and Job Management | Job lifecycle, message delivery, retries, polling, failure recovery       |
| 03     | Data Persistence and Duplicate Detection   | Job records, fingerprints, results, database operations, privacy          |
| 04     | Logging and Operational Considerations     | Structured logging, correlation, metrics, health checks, alerts, recovery |
| 05     | Module Review                              | Consolidation and review of architectural decisions                       |

## 3. Architecture Review

Review the architecture diagram from the module overview.

You should be able to explain the purpose of each component and how information moves through the application.

In particular, be prepared to explain:

- Why the application separates the PIISI, DB Service, and Scanner.
- Why the Scanner processes jobs asynchronously.
- Why the message queue is used between PIISI and Scanner.
- Why the DB Service is the only component responsible for database access.
- How clients submit jobs and retrieve their results.
- How failures are detected and handled across component boundaries.

## 4. Design Decision Review

Revisit each of the following areas in your design documents.

### 4.1 Service Responsibilities

Confirm that the responsibilities of the components are clearly defined.

| Component     | Responsibility                                                                                                                                                        |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PIISI         | Accept client requests, validate input, calculate fingerprints, identify duplicate submissions, create jobs, publish messages, and provide job information to clients |
| DB Service    | Provide the application's database interface, including job creation, fingerprint lookup, job retrieval, and job updates                                              |
| Scanner       | Consume messages, scan submitted content, and update job status and results through DB Service                                                                        |
| Message Queue | Provide asynchronous delivery of scan jobs from PIISI to Scanner                                                                                                      |

### 4.2 Asynchronous Processing

Confirm that your design accounts for:

- The job lifecycle: `pending`, `processing`, `completed`, and `failed`.
- At-least-once message delivery.
- Duplicate message delivery.
- Retryable and non-retryable errors.
- Dead-letter handling.
- Recovery of jobs that remain in the processing state.
- Queue and database consistency.
- Client polling.

Remember that a successful submission means the job was accepted, not that scanning has completed.

### 4.3 Data Persistence and Privacy

Confirm that your design follows these requirements:

- Original submitted text is not persisted.
- Base64-encoded content is not persisted.
- Detected PII values are never stored or returned.
- Findings contain only the detection type and location.
- Fingerprints remain internal to PIISI and DB Service.
- Fingerprints are not included in queue messages or exposed to clients.
- Finding an existing fingerprint returns only the corresponding job ID.
- Retrieving a job returns its job ID, status, results, and error.
- Updating a job uses one operation with a required job ID and status, and optional error and results.

The results object must always contain a `findings` list. The error object must always be present, using an empty object when there is no error.

### 4.4 Logging and Operations

Confirm that your design provides:

- Structured logs across all components.
- Correlation across synchronous and asynchronous operations.
- Metrics for request volume, queue health, processing performance, and failures.
- Appropriate liveness and readiness checks.
- Alerts for operational conditions requiring intervention.
- Recovery procedures for component and dependency failures.
- Log retention and access-control policies.

No original text, Base64 content, detected PII values, API keys, credentials, or unnecessary sensitive metadata should appear in logs.

## 5. Final Design Exercise

Review all design documents created during this module.

Create a consolidated architecture document:

```text
modules/08-application-high-level-design/
└── design/
    └── application-architecture.md
```

The document should provide a coherent summary of the application design, referencing the detailed design documents where appropriate.

Include the following sections:

```markdown
# Application Architecture

## 1. Application Purpose and Scope

<!-- Summarize the application's purpose and functional boundaries. -->

## 2. Functional Requirements

<!-- Summarize the application's required behavior. -->

## 3. Non-Functional Requirements

<!-- Summarize privacy, reliability, scalability, security, and operational requirements. -->

## 4. Architecture

<!-- Include the architecture diagram and explain the major components. -->

## 5. Service Responsibilities

<!-- Summarize the responsibilities and interfaces of each component. -->

## 6. Processing Workflow

<!-- Describe submission, asynchronous processing, and result retrieval. -->

## 7. Data Model and Persistence

<!-- Summarize the job record, results, errors, and duplicate detection approach. -->

## 8. Security and Privacy

<!-- Explain how sensitive information is protected throughout the application. -->

## 9. Logging and Monitoring

<!-- Summarize logging, tracing, metrics, health checks, and alerts. -->

## 10. Outstanding Design Decisions

<!-- Identify unresolved questions and decisions that must be addressed
     before implementation. -->
```

This document should not introduce new architectural decisions without updating the relevant detailed design documents.

## 6. Submission Requirements

Your submission must include:

1. The four detailed design documents created during this module.
2. The consolidated `application-architecture.md` document.
3. Any updated diagrams or supporting design material.
4. A list of outstanding design decisions.

Before submitting, check that the documents do not contradict one another.

In particular, verify that:

- Component responsibilities are consistent.
- Database access occurs only through DB Service.
- Fingerprints are not sent to the Scanner.
- No country codes are required in queue messages.
- No detected PII values are stored or returned.
- Job status, results, and error information are represented consistently.
- The logging design does not expose sensitive information.

## 7. Module Completion Criteria

This module is complete when:

- [ ] The application architecture is documented.
- [ ] All major components and their responsibilities are defined.
- [ ] Communication between components is documented.
- [ ] The asynchronous job lifecycle is defined.
- [ ] Message delivery and failure handling are addressed.
- [ ] The job persistence model is documented.
- [ ] Duplicate detection is addressed.
- [ ] Privacy requirements are consistently applied.
- [ ] Logging, monitoring, and operational requirements are documented.
- [ ] The consolidated architecture document is complete.
- [ ] Outstanding design decisions are recorded.

## Live demo

Be prepared to walk your instructor through the following design artifacts live:

1. **Architecture Walkthrough:** Present `application-architecture.md` and trace an end-to-end PII scan request from API submission through queueing, scanning, and DB Service persistence.
2. **Asynchronous Job Lifecycle & Retries:** Explain the job states, how duplicate submissions are detected without sending fingerprints to the Scanner, and how failed or retried messages are handled.
3. **Privacy & Data Boundaries:** Demonstrate how your design guarantees that raw submitted text and detected PII values are never stored, returned, or leaked into logs.
4. **Operational Readiness:** Walk through your logging, correlation/tracing, health check, and alerting design, and explain any outstanding design decisions recorded for later modules.

## 8. Git Submission Workflow

Once your design documents are complete and reviewed:

1. Review your commits since the previous module tag (`git log module-07-complete..HEAD --oneline`), add a `## [module-08-complete]` summary section to `CHANGELOG.md`, and commit both your Module 08 design documents and `CHANGELOG.md` to your development branch.
2. Push your development branch to GitHub.
3. Create a pull request targeting `main`.
4. Review the changes and address any feedback.
5. Merge the pull request.
6. Switch to `main` and pull the latest changes:

   ```bash
   git switch main
   git pull origin main
   ```

7. Create an annotated tag:

   ```bash
   git tag -a module-08-complete -m "Complete Module 08: Application High-Level Design"
   git push origin module-08-complete
   ```

8. Delete the local development branch:

   ```bash
   git branch -d module-08-application-high-level-design
   ```

9. Delete the remote development branch:

   ```bash
   git push origin --delete module-08-application-high-level-design
   ```

## 9. Next Module

The next module moves from the high-level application architecture into the detailed design of one of its core components: the DB Service.

### Module 09: DB Service Design

The DB Service provides the application's only interface to persistent storage. Its design must define how other components interact with it without exposing the underlying database implementation.

| Lesson | Topic                 | Focus                                                    |
|--------|-----------------------|----------------------------------------------------------|
| 00     | Module Overview       | DB Service purpose, scope, and design objectives         |
| 01     | Inputs                | Operations and request structures accepted by DB Service |
| 02     | Outputs               | Response structures and returned data for each operation |
| 03     | Possible Errors       | Error conditions, error responses, and failure handling  |
| 04     | OpenAPI Specification | Formal API contract using reusable OpenAPI components    |
| 05     | Module Review         | Consolidation and validation of the DB Service design    |

At the end of Module 09, you should have a documented DB Service contract that can be used to guide implementation and integration with the other application components.

| [← Previous: Lesson 04](04-logging-and-operational-considerations.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
