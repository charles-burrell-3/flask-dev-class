| [← Previous: Lesson 01](01-service-responsibilities-and-communication.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-data-persistence-and-duplicate-detection.md) |
|:--------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------------------:|

# Module 08: Application High-Level Design
## Lesson 02: Asynchronous Processing and Job Management

**Filename:** `02-asynchronous-processing-and-job-management.md`

## 1. Introduction

In the previous lesson, you defined the responsibilities of the PII Service Interface (PIISI), DB Service, and Scanner, and established how these components communicate.

This lesson focuses on how a scan request moves through the application after it has been submitted.

The application uses asynchronous processing so that clients do not need to wait for a scan to finish before receiving a response. Instead, the PIISI creates a job, places a message on the queue, and returns a job identifier. The client can then use that identifier to check the job's status and retrieve its results.

You will also consider how the application handles failures, retries, duplicate submissions, and messages that are delivered more than once.

## 2. Learning objectives

By the end of this lesson, you should be able to:

- Describe the complete lifecycle of an asynchronous scan job.
- Define the states a job can occupy and the transitions between them.
- Explain how the message queue delivers work to the Scanner.
- Identify how the application should handle retries and processing failures.
- Explain how duplicate submissions are detected and handled.
- Describe how clients poll for job status and results.
- Identify consistency risks between database operations and message publication.
- Explain why a Scanner must be able to process messages safely when delivery occurs more than once.

## 3. The asynchronous processing workflow

The application follows this general workflow when a client submits content for scanning.

1. The client sends a scan request to the PIISI.
2. The PIISI validates the request and calculates a content fingerprint internally.
3. The PIISI asks the DB Service whether a job already exists for that fingerprint.
4. If a matching job exists, the PIISI returns the existing job identifier.
5. If no matching job exists, the PIISI asks the DB Service to create a new job.
6. The PIISI publishes a scan message to the message queue.
7. The PIISI returns the new job identifier to the client.
8. A Scanner instance receives the message.
9. The Scanner updates the job status to `processing` through the DB Service.
10. The Scanner decodes the submitted content and performs PII detection.
11. The Scanner updates the job with its final status and either scan results or error information.
12. The client polls the PIISI using the job identifier.
13. The PIISI retrieves the job through the DB Service and returns its status, results, and error information.

The client does not need to maintain an open HTTP connection while scanning takes place.

### 3.1 Queue message contents

The queue message must contain the information the Scanner needs to perform its work.

At a minimum, it contains:

- `job_id`
- The submitted Base64-encoded content, or a protected reference to that content.

For example:

```json
{
  "job_id": "job-12345",
  "content": "BASE64_ENCODED_TEXT"
}
```

The content fingerprint is used internally by the PIISI for duplicate detection. It must not be included in the queue message or exposed to the Scanner.

The Scanner does not need the fingerprint to perform PII detection or update the job.

Country codes are also unnecessary. The Scanner must detect all supported PII categories consistently, regardless of the country in which the application operates.

The queue and its messages must be protected through appropriate access controls, encryption, and retention policies. Message payloads must not be written to application logs.

## 4. Job lifecycle and status transitions

Each scan request is represented by a job record.

A job moves through a defined set of states as it is processed.

The proposed states are:

| Status       | Description                                                             |
|--------------|-------------------------------------------------------------------------|
| `pending`    | The job has been created and is waiting to be processed.                |
| `processing` | A Scanner has started processing the job.                               |
| `completed`  | Scanning has finished successfully and the results have been persisted. |
| `failed`     | The job could not be processed successfully.                            |

The normal lifecycle is:

```text
pending
   |
   v
processing
   |
   +----------> completed
   |
   +----------> failed
```

A job must not be marked `completed` until its scan results have been successfully persisted.

Likewise, a job must not be marked `failed` until the relevant failure information has been recorded.

### 4.1 Status transition rules

The application should enforce the following rules:

- A newly created job starts in the `pending` state.
- A Scanner updates the job to `processing` when it begins work.
- A successful scan changes the job to `completed`.
- An unsuccessful scan changes the job to `failed`.
- A completed job must not be returned to `pending` or `processing` because of a duplicate queue delivery.
- A failed job must not be silently treated as completed.

The DB Service should validate state transitions and prevent stale or duplicate processing attempts from overwriting a more recent job state.

## 5. Updating a job

The Scanner communicates progress and the outcome of processing through one DB Service operation: **Update job**.

There must not be a separate operation for storing scan results.

The Update job input contains:

| Field     | Requirement | Description                              |
|-----------|-------------|------------------------------------------|
| `job_id`  | Required    | Identifies the job being updated.        |
| `status`  | Required    | The new job status.                      |
| `error`   | Optional    | Error information when processing fails. |
| `results` | Optional    | Scan results when available.             |

The operation allows the Scanner to update the job status and any associated error or scan results as one logical update.

For example, when scanning starts, the Scanner can submit:

```json
{
  "job_id": "job-12345",
  "status": "processing"
}
```

When scanning succeeds:

```json
{
  "job_id": "job-12345",
  "status": "completed",
  "results": {
    "findings": [
      {
        "type": "national_id",
        "value": "REDACTED",
        "location": {
          "start": 10,
          "end": 20
        }
      }
    ]
  }
}
```

When scanning fails:

```json
{
  "job_id": "job-12345",
  "status": "failed",
  "error": {
    "code": "SCAN_FAILED",
    "message": "The scan could not be completed."
  }
}
```

The examples illustrate the intended information, not a final implementation schema.

The DB Service must ensure that a completed status and its associated results are persisted together. It must not expose a completed job before its results are available.

## 6. Message delivery and processing

Message queues commonly provide at-least-once delivery.

This means that a message may be delivered to a Scanner more than once.

For example:

1. A Scanner receives a message.
2. It successfully scans the content.
3. It updates the job in the DB Service.
4. The Scanner fails before acknowledging the message.
5. The queue makes the message available again.
6. Another Scanner receives the same message.

The application must be designed to handle this situation safely.

### 6.1 Idempotent processing

An operation is idempotent when repeating it does not produce an unintended additional effect.

The Scanner should check the current job state before performing work.

For example:

- If the job is already `completed`, the Scanner should not scan it again.
- If the job is already `failed`, the Scanner should not automatically overwrite the failure.
- If the job is `pending`, the Scanner may claim it and update it to `processing`.
- If another Scanner is already processing the job, the second Scanner must not independently process it.

The DB Service should enforce the necessary state-transition rules so that two Scanner instances cannot accidentally process and overwrite the same job concurrently.

The queue message should only be acknowledged after the Scanner has successfully persisted the appropriate job update.

If the Scanner cannot persist the update, the message should not be acknowledged as successfully processed.

## 7. Retry and failure handling

Not every processing failure is permanent.

The application should distinguish between retryable and non-retryable errors.

### 7.1 Retryable errors

Examples include:

- Temporary database unavailability.
- Temporary network failures.
- Temporary queue or infrastructure failures.
- A service dependency being temporarily unavailable.

These errors may be resolved by retrying the operation.

### 7.2 Non-retryable errors

Examples include:

- Invalid or malformed Base64 content.
- A message that does not contain required fields.
- Unsupported message versions.
- Content that cannot be processed according to the application's requirements.

Repeatedly retrying these errors is unlikely to resolve the problem.

### 7.3 Retry strategy

A common retry strategy is exponential backoff.

The delay between attempts increases after each failure, reducing unnecessary load on an unavailable service.

For example:

| Attempt | Approximate delay |
|---------|-------------------|
| 1       | 1 second          |
| 2       | 2 seconds         |
| 3       | 4 seconds         |
| 4       | 8 seconds         |
| 5       | 16 seconds        |

The exact retry policy will depend on the queue technology and operational requirements.

After the configured retry limit has been reached, the message should be moved to a dead-letter queue or another controlled failure-handling process.

The application should also consider jobs that remain in `processing` because a Scanner instance terminated unexpectedly. These jobs may need a recovery mechanism that identifies abandoned work and makes it available for processing again.

## 8. Duplicate submissions and concurrent requests

The PIISI uses a content fingerprint to determine whether identical content has already been submitted.

The fingerprint is an internal implementation detail of the PIISI and DB Service. It is not part of the Scanner's responsibilities.

The general workflow is:

1. The PIISI calculates the fingerprint.
2. It calls `Find by fingerprint` on the DB Service.
3. If a matching job exists, the DB Service returns only its `job_id`.
4. The PIISI returns that identifier to the client.
5. If no matching job exists, the PIISI creates a new job and publishes a queue message.

The `Find by fingerprint` operation must return only the matching job identifier. It must not return status, scan results, or other job details.

### 8.1 Concurrent duplicate submissions

A simple lookup followed by job creation is not sufficient to prevent duplicates.

Consider two requests containing identical content:

1. Request A checks for an existing fingerprint.
2. Request B checks for the same fingerprint.
3. Neither request finds an existing job.
4. Both requests attempt to create a job.

Without additional protection, two jobs could be created for the same content.

The DB Service must enforce uniqueness or provide an equivalent atomic operation to ensure that only one job is created for a given fingerprint within the defined deduplication scope.

If another request has already created the job, the DB Service should return the existing `job_id`.

The PIISI should publish a scan message only for a job that it successfully created. It should not publish another message simply because a duplicate submission was received.

The precise fingerprinting algorithm and deduplication scope will be considered in the data persistence lesson.

## 9. Database and queue consistency

Creating a job and publishing a queue message are two separate operations.

This creates a potential consistency problem.

For example:

1. The DB Service successfully creates a job.
2. The PIISI attempts to publish the message.
3. Message publication fails.

The database now contains a `pending` job that has no corresponding queue message.

The application must have a strategy for recovering from this situation.

Possible approaches include:

- Retrying message publication.
- Running a scheduled process that identifies pending jobs that have not been published.
- Using a transactional outbox pattern, where the job and an event to publish are recorded together in the database.

The transactional outbox pattern is a common approach because it reduces the risk of a job being created without a corresponding message.

The design should also consider what happens if a message is published successfully but the PIISI fails before responding to the client.

A client retry must not create a second job for the same content.

These consistency concerns should be documented and addressed before implementation.

## 10. Client polling and result retrieval

After submitting a scan request, the client receives a job identifier.

The client uses that identifier to poll the PIISI for the current job state.

The PIISI retrieves the job using the DB Service's `Get job` operation.

`Get job` is the operation that returns job details, status, scan results, and error information.

The `Find by fingerprint` operation must never be used to retrieve polling information. It returns only a job identifier when a matching fingerprint is found.

### 10.1 Consistent polling response

Every polling response must contain all of the following fields:

- `job_id`
- `status`
- `results`
- `error`

Both `results` and `error` must always be present, regardless of the job's status.

When no findings are available, the results object must contain an empty findings list.

When no error has occurred, the error object must be empty.

For example, a pending job:

```json
{
  "job_id": "job-12345",
  "status": "pending",
  "results": {
    "findings": []
  },
  "error": {}
}
```

A job that is currently processing:

```json
{
  "job_id": "job-12345",
  "status": "processing",
  "results": {
    "findings": []
  },
  "error": {}
}
```

A completed job with findings:

```json
{
  "job_id": "job-12345",
  "status": "completed",
  "results": {
    "findings": [
      {
        "type": "national_id",
        "value": "REDACTED",
        "location": {
          "start": 10,
          "end": 20
        }
      }
    ]
  },
  "error": {}
}
```

A failed job:

```json
{
  "job_id": "job-12345",
  "status": "failed",
  "results": {
    "findings": []
  },
  "error": {
    "code": "SCAN_FAILED",
    "message": "The scan could not be completed."
  }
}
```

These examples demonstrate the response structure. The exact finding fields and error schema will be defined in the API design.

Maintaining a consistent response structure means clients do not need to determine whether a field has been omitted. They can always expect both objects to be present and inspect their contents.

### 10.2 Polling frequency

The client should not poll continuously without a delay.

Polling too frequently can create unnecessary load on the PIISI and DB Service.

The client should use a reasonable polling interval, potentially increasing the interval if a job takes longer than expected.

The application should also define an appropriate timeout or maximum polling duration for client behavior.

A client timing out or stopping its polling does not automatically cancel the server-side job.

## 11. Exercise: Document asynchronous processing and job management

Create the following file:

```text
modules/08-application-high-level-design/
└── design/
    └── async-processing.md
```

Use the following structure as your starting point.

```markdown
# Asynchronous Processing and Job Management

## 1. Job Lifecycle

<!--
Document the job states and the permitted transitions between them.

Include:
- pending
- processing
- completed
- failed

Explain when a job is considered successfully completed.
-->

## 2. Submission Workflow

<!--
Document the complete workflow from client submission to queue publication.

Include:
- Request validation.
- Internal fingerprint calculation by the PIISI.
- Duplicate lookup.
- Job creation.
- Queue publication.
- Returning the job identifier.

Explain what happens when a matching job already exists.
-->

## 3. Queue Message Contract

<!--
Document the minimum information required by the Scanner.

Include:
- job_id
- Submitted Base64 content or a protected reference.

Explain why the content fingerprint is not included in the message.

Explain why country codes are not required.
-->

## 4. Scanner Processing

<!--
Document the Scanner's processing workflow.

Include:
- Receiving a queue message.
- Checking the job state.
- Updating the job to processing.
- Decoding the content.
- Performing PII detection.
- Updating the job with its final status and optional results or error.
- Acknowledging the queue message.

There must be one Update job operation, not a separate Store results operation.
-->

## 5. Retry and Failure Handling

<!--
Identify retryable and non-retryable failures.

Describe:
- Retry policy.
- Backoff strategy.
- Dead-letter handling.
- Recovery of abandoned processing jobs.
-->

## 6. Duplicate Submission Handling

<!--
Describe how duplicate content is detected.

Explain:
- The PIISI's internal use of the fingerprint.
- Find by fingerprint returning only job_id.
- DB-level uniqueness or atomic job creation.
- Concurrent duplicate requests.
- Why duplicate requests must not publish additional scan messages.
-->

## 7. Database and Queue Consistency

<!--
Describe the risk of creating a job without successfully publishing a message.

Evaluate possible recovery approaches, including:
- Retrying publication.
- Scheduled recovery.
- Transactional outbox.

Select an approach for the proposed design and justify it.
-->

## 8. Client Polling

<!--
Document the polling workflow.

Every polling response must always contain:
- job_id
- status
- results
- error

When there are no findings, results.findings must be an empty list.
When there is no error, error must be an empty object.

Explain which DB Service operation retrieves polling information.
-->

## 9. Open Questions

<!--
Record unresolved decisions that need to be addressed before implementation.
-->
```

### Exercise requirements

Your document must:

1. Describe the complete asynchronous processing workflow.
2. Define the job lifecycle and permitted state transitions.
3. Define the minimum queue message contract.
4. Explain why the fingerprint is not sent to the Scanner.
5. Explain how duplicate queue delivery is handled.
6. Identify retryable and non-retryable errors.
7. Describe how abandoned jobs are recovered.
8. Explain how concurrent duplicate submissions are prevented.
9. Identify the consistency risk between job creation and message publication.
10. Select and justify a recovery approach for that consistency risk.
11. Define a consistent polling response containing `job_id`, `status`, `results`, and `error`.
12. Explain the use of empty findings and empty error objects when no corresponding information is available.

Do not implement the queue, database, or Scanner at this stage. This exercise is focused on documenting the expected behavior and responsibilities.

## 12. Review questions

1. Why does the application use asynchronous processing?
2. What information must be included in a queue message?
3. Why is the content fingerprint not sent to the Scanner?
4. What are the four proposed job states?
5. When should a job be marked `completed`?
6. Why must the Scanner be designed to handle duplicate message delivery?
7. What is the difference between a retryable and a non-retryable error?
8. What is a dead-letter queue used for?
9. Why is a lookup followed by job creation insufficient to prevent duplicate jobs?
10. Why must the DB Service enforce uniqueness for fingerprints?
11. What consistency problem can occur when a job is created but message publication fails?
12. What is the purpose of a transactional outbox?
13. Which DB Service operation retrieves polling information?
14. Why must every polling response include both `results` and `error`?
15. What should the polling response contain when no findings or errors are available?

## 13. Completion criteria

This lesson is complete when:

- The asynchronous workflow is documented.
- Job states and transitions are defined.
- The queue message contract is documented without the content fingerprint.
- Scanner processing and message acknowledgement behavior are defined.
- Retry and failure handling are documented.
- Duplicate submissions and concurrent requests are addressed.
- Database and queue consistency risks are documented.
- A recovery approach has been selected and justified.
- The polling response contract always includes results and error.
- Empty findings and error objects are represented consistently.

## 14. Next lesson

In the next lesson, you will design the application's data persistence model and duplicate detection mechanism.

You will define how job records and scan results are stored, how fingerprints are managed internally, and how the DB Service ensures that duplicate submissions do not create multiple jobs.

| [← Previous: Lesson 01](01-service-responsibilities-and-communication.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-data-persistence-and-duplicate-detection.md) |
|:--------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------------------:|
