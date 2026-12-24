| [← Previous: Lesson 05](05-scanner-service-workflow.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 11: Scanner Service Design
## Lesson 06: Review

## Overview

In this module, you designed the Scanner Service as an asynchronous component of the distributed PII detection application.

The Scanner Service receives messages from Amazon SQS, executes through AWS Lambda, processes submitted content, and updates job records through the DB Service.

The focus of this module was to define the service's responsibilities, interfaces, error handling, and workflow without implementing or deploying the AWS resources.

Before completing this module, review your design documents and ensure that they are consistent with the architecture and requirements established in previous modules.

## 1. Review of learning objectives

You should now be able to:

- Define the input and output contracts for an asynchronous service.
- Identify and categorize errors that can occur during processing.
- Explain the role of AWS Lambda in event-driven application design.
- Explain how Amazon SQS supports asynchronous processing.
- Design a workflow that coordinates message delivery, processing, and persistence.
- Account for retries, duplicate message delivery, and failed processing.
- Apply privacy requirements throughout an asynchronous workflow.

## 2. Review of deliverables

Confirm that the following design documents have been completed:

| Document                     | Expected content                                                                              |
|------------------------------|-----------------------------------------------------------------------------------------------|
| `design/scanner-contract.md` | Scanner input message, findings structure, output, and DB Service interactions.               |
| `design/scanner-errors.md`   | Possible processing, dependency, and infrastructure errors and their handling.                |
| `design/scanner-lambda.md`   | Lambda execution model, responsibilities, configuration, and permissions.                     |
| `design/scanner-queue.md`    | SQS message contract, delivery behavior, retries, visibility timeout, and DLQ considerations. |
| `design/scanner-workflow.md` | End-to-end processing workflow, status transitions, failure handling, and duplicate delivery. |

## 3. Design consistency review

Your Scanner Service design must be consistent with the decisions made in earlier modules.

### Input and output

- The Scanner Service receives a `job_id` and Base64-encoded content.
- The message does not contain the internal fingerprint or country codes.
- Findings contain only the PII type and location.
- Detected PII values are never stored or returned.
- Results always contain a findings array, including when no findings are detected.

### DB Service integration

- The Scanner Service communicates with persistent storage only through the DB Service.
- The Get job operation is used to retrieve the current job state.
- The Update job operation persists status and, where applicable, results or error information.
- The Scanner Service does not acknowledge a message until the corresponding processing outcome has been persisted.
- DB Service operation failures are distinguished from job processing errors.

### Error handling and reliability

- Permanent processing errors are distinguished from transient failures.
- Transient failures that prevent persistence result in message retry.
- Duplicate delivery is considered in the workflow.
- Terminal job states are not overwritten by stale processing attempts.
- Concurrent duplicate processing is addressed, including any DB Service capabilities still required.
- Dead-letter queue behavior and recovery responsibilities are documented.

### Privacy and security

- Original submitted content and Base64 representations are not persisted.
- Detected PII values are not stored or logged.
- Fingerprints, credentials, and secrets are not included in queue messages or logs.
- Lambda permissions follow the principle of least privilege.
- Operational logging contains only information needed to monitor and troubleshoot processing.

## 4. Outstanding design decisions

Review your documents for decisions that may require further clarification before implementation.

In particular, ensure that you have documented:

- The indexing convention used for finding locations, including whether indexes are zero-based or one-based and whether the end index is inclusive or exclusive.
- How concurrent processing of the same job is prevented or made safe.
- The queue's maximum receive count and dead-letter queue recovery process.
- How messages that cannot be associated with a valid job are handled.
- How Lambda batch processing reports individual message failures.
- How visibility timeout and Lambda execution timeout work together.

Do not assume that an unresolved requirement is supported by the existing DB Service contract or AWS configuration. Identify any required changes explicitly.

## Live demo

Be prepared to walk your instructor through the following Scanner Service design artifacts live:

1. **Input, Output & Error Contracts:** Present your Scanner Service input/output and error documents, showing how Base64 decoding, invalid payloads, and DB Service update failures are handled without leaking PII.
2. **AWS Lambda & SQS Integration:** Explain why AWS Lambda + Amazon SQS fit this workload, including visibility timeout vs. Lambda execution timeout, batch failure reporting, and dead-letter queue (DLQ) recovery.
3. **End-to-End Scanner Workflow:** Trace a single SQS message through validation, PII scanning, DB Service status/result updates, and error handling, highlighting how duplicate or concurrent executions are made safe.
4. **Outstanding Design Decisions:** Walk through the open decisions recorded in Section 4 (such as finding index conventions and DLQ handling) and explain their tradeoffs.

## 5. Git workflow

Once your design documents are complete, review your commits since the previous module tag (`git log module-10-complete..HEAD --oneline`), add a `## [module-11-complete]` summary section to `CHANGELOG.md`, and commit and push your work to your module branch.

### Step 1: Commit and push your changes

```bash
git add design/ CHANGELOG.md
git commit -m "Complete Module 11: Scanner Service Design"
git push origin module-11-scanner-service
```

### Step 2: Create a pull request

Create a pull request on GitHub from:

`module-11-scanner-service` → `main`

Review the changes and ensure that all required design documents are included. Merge the pull request when the review is complete.

### Step 3: Update your local main branch

After the pull request has been merged:

```bash
git switch main
git pull origin main
```

### Step 4: Create an annotated completion tag

```bash
git tag -a module-11-complete -m "Complete Module 11: Scanner Service Design"
git push origin module-11-complete
```

### Step 5: Delete the development branch

Once the work has been merged and tagged, delete the local and remote development branches:

```bash
git branch -d module-11-scanner-service
git push origin --delete module-11-scanner-service
```

## 6. Next module: PIISI Design

In Module 12, you will design the **PII Service Interface (PIISI)**.

PIISI is the entry point for client requests. It accepts submissions, coordinates job creation, publishes work for asynchronous processing, and provides clients with a way to retrieve job status and results.

The module will cover:

| Lesson | Topic                              |
|--------|------------------------------------|
| 00     | Overview                           |
| 01     | Defining the Inputs                |
| 02     | Defining the Outputs               |
| 03     | Identifying Possible Errors        |
| 04     | Creating the OpenAPI Specification |
| 05     | Review                             |

The module will focus on defining the external API contract and documenting it using OpenAPI. It will build on the API principles and OpenAPI knowledge developed earlier in the course, as well as the DB Service and Scanner Service designs.

You will not implement the PIISI service in this module.

## Completion criteria

- [ ] All five Scanner Service design documents are complete.
- [ ] The documents are consistent with the existing architecture and DB Service contract.
- [ ] Outstanding design decisions are documented.
- [ ] Privacy and security requirements are addressed.
- [ ] Changes have been committed and pushed.
- [ ] A pull request has been merged into `main`.
- [ ] The `module-11-complete` annotated tag has been created and pushed.
- [ ] Local and remote development branches have been deleted.

| [← Previous: Lesson 05](05-scanner-service-workflow.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:--------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
