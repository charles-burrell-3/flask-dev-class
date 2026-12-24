| [← Previous: Lesson 04](04-introduction-to-amazon-sqs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 11: Scanner Service Design
## Lesson 05: Scanner Service Workflow

## Overview

In this lesson, you will bring together the Scanner Service design decisions from the previous lessons and define how a submitted job moves through the distributed system.

The Scanner Service receives work from Amazon SQS, processes the submitted content using AWS Lambda, and communicates with the DB Service to update the job. It does not communicate directly with the database or accept requests from clients.

The workflow must account for successful processing, errors, retries, duplicate messages, and message acknowledgement.

## Learning objectives

By the end of this lesson, you should be able to:

- Describe the complete Scanner Service workflow.
- Explain how the Scanner Service interacts with SQS, Lambda, and the DB Service.
- Define the job status transitions during processing.
- Identify how successful and unsuccessful processing affects a queue message.
- Explain how duplicate delivery and retries affect the workflow.
- Document the privacy and reliability requirements of the service.

## 1. Architecture and responsibilities

The Scanner Service is one component in a larger distributed application.

The relevant components are:

| Component             | Responsibility                                                           |
|-----------------------|--------------------------------------------------------------------------|
| PII Service Interface | Accepts submissions, creates jobs, and publishes messages to SQS.        |
| Amazon SQS            | Holds messages until they can be processed.                              |
| AWS Lambda            | Executes the Scanner Service in response to queued messages.             |
| Scanner Service       | Decodes submitted content, detects supported PII, and prepares findings. |
| DB Service            | Reads and updates job records in persistent storage.                     |

The Scanner Service must use the DB Service for all job access. It must not connect directly to DynamoDB or any other persistent storage.

The queue message contains the following information:

```json
{
  "job_id": "job-12345",
  "content": "VGhpcyBpcyBhIHNhbXBsZSBkb2N1bWVudC4="
}
```

The message must not contain the internal fingerprint, country codes, credentials, or secrets.

## 2. Successful processing workflow

The normal processing workflow consists of the following stages:

1. The PII Service Interface creates or retrieves a job through the DB Service.
2. The PII Service Interface publishes a message to SQS.
3. Lambda receives the message through its SQS event source mapping.
4. The Scanner Service validates the message.
5. The Scanner Service retrieves the job using the DB Service's Get job operation.
6. The Scanner Service updates the job status to `processing`.
7. The Scanner Service decodes the submitted content.
8. The Scanner Service scans the content for supported PII.
9. The Scanner Service constructs the findings.
10. The Scanner Service updates the job to `completed`, including the results.
11. The Lambda invocation reports successful processing of the message.

The DB Service update must be persisted before the message is acknowledged. With the standard Lambda SQS integration, the event source mapping handles message deletion based on the Lambda invocation result. The handler does not normally delete messages directly.

### Workflow diagram

```mermaid
flowchart TD
    A[PII Service Interface] --> B[Publish message]
    B --> C[Amazon SQS]
    C --> D[Lambda invocation]
    D --> E[Validate message]
    E --> F[Get job from DB Service]
    F --> G[Update status: processing]
    G --> H[Decode content]
    H --> I[Scan for PII]
    I --> J[Construct findings]
    J --> K[Update job: completed]
    K --> L[Return successful message result]
    L --> M[SQS message acknowledged]
```

The Scanner Service must use the location convention defined in `design/scanner-contract.md` when constructing findings.

### Results

If the Scanner Service finds PII, it records the type and location of each finding. It must not include the detected value.

If no PII is found, it still stores a results object with an empty findings array:

```json
{
  "findings": []
}
```

The job's error field must remain an empty object when there is no error:

```json
{}
```

The polling response must retain its established structure, including `job_id`, `status`, `results`, and `error`.

## 3. Job status transitions

The job lifecycle uses four statuses:

| Status       | Meaning                                                            |
|--------------|--------------------------------------------------------------------|
| `pending`    | The job has been created and is awaiting processing.               |
| `processing` | The Scanner Service is working on the job.                         |
| `completed`  | Processing succeeded and the results were persisted.               |
| `failed`     | Processing reached a terminal failure and the error was persisted. |

The expected successful transition is:

```text
pending -> processing -> completed
```

A permanent processing error can result in:

```text
pending -> processing -> failed
```

A transient infrastructure or DB Service error does not necessarily mean the job should be marked `failed`. If the Scanner Service cannot persist the outcome, it must not acknowledge the message. The message should remain eligible for retry.

### Updating job status

The Scanner Service uses the DB Service's existing operations:

- **Get job:** Retrieve the current job state before processing.
- **Update job:** Persist a new status and, where applicable, results or error information.

The Update job operation requires `job_id` and `status`. The `results` and `error` fields are optional. Omitted optional fields must not unintentionally clear existing values.

A DB Service operation failure is different from a processing error. For example, an invalid Base64 value is a processing error, while a DB Service timeout is an infrastructure or dependency failure.

## 4. Handling errors

The Scanner Service must distinguish between errors that are unlikely to succeed on retry and errors that may be temporary.

### Permanent processing errors

Examples include:

- Missing or invalid message fields.
- Invalid Base64 content.
- Unsupported content representation.
- A job identifier that cannot be associated with an existing job.
- A known job that cannot be processed because its input is invalid.

When a permanent error can be associated with a known job, the Scanner Service should update that job to `failed`, including an appropriate error object.

For example:

```json
{
  "code": "INVALID_CONTENT",
  "message": "The submitted content could not be decoded."
}
```

The message can be treated as successfully handled only after the terminal failure has been persisted.

If the message is malformed and does not contain a usable job identifier, the Scanner Service cannot update a job. Such messages must be handled through the queue's redrive and dead-letter queue policy. The design must avoid repeatedly processing an unidentifiable poison message indefinitely.

### Transient errors

Examples include:

- DB Service unavailable.
- Network timeout.
- Temporary authentication or authorization service failure.
- Lambda execution interruption.
- Temporary resource constraints.

If a transient error prevents the Scanner Service from persisting the processing outcome, the message must be reported as failed to the Lambda event source mapping so it can be retried.

The Scanner Service must not mark a job `completed` or `failed` unless the corresponding update has been persisted.

## 5. Duplicate message delivery and idempotency

Amazon SQS Standard queues provide at-least-once delivery. A message may therefore be delivered more than once.

The Scanner Service must be designed to handle duplicate delivery safely.

Before processing a message, the Scanner Service retrieves the job using its `job_id`.

If the job is already `completed` or has a persisted terminal `failed` status, the Scanner Service should not overwrite that terminal state with `processing` or repeat the work unnecessarily. The message can be treated as already handled.

However, checking the job status alone does not prevent two concurrent Lambda invocations from processing the same job. Both invocations could read the same initial status before either updates it.

The design must therefore consider how concurrent processing is prevented or made safe. Possible approaches include:

- Conditional state transitions enforced by the DB Service.
- An idempotent processing and update strategy.
- A combination of state validation and safe handling of repeated results.

The current DB Service contract does not yet define conditional updates or a processing lock. Do not assume these capabilities exist. Document the concurrency-control decision as an outstanding design requirement if it has not been resolved.

## 6. Lambda, SQS, and message acknowledgement

Lambda uses an SQS event source mapping to poll the queue and invoke the Scanner Service.

Messages are temporarily hidden from other consumers after being received. This period is controlled by the SQS visibility timeout.

The visibility timeout must be long enough to accommodate normal processing and the configured Lambda execution timeout. If a message becomes visible again before processing finishes, another invocation may receive it.

### Acknowledgement rules

| Processing outcome                                 | Expected message handling                             |
|----------------------------------------------------|-------------------------------------------------------|
| Results persisted successfully                     | Acknowledge the message.                              |
| Permanent error persisted as `failed`              | Acknowledge the message.                              |
| DB Service update fails                            | Report message failure so it can be retried.          |
| Lambda execution is interrupted before persistence | Message remains eligible for retry.                   |
| Message is already in a persisted terminal state   | Treat as already handled.                             |
| Message cannot be associated with a job            | Allow redrive/DLQ policy to handle repeated delivery. |

For Lambda's SQS event source mapping, the invocation result determines whether messages are considered successful. Configure partial batch responses so the handler can identify individual failed messages rather than forcing successful messages in the same batch to be retried.

### Dead-letter queues

A dead-letter queue (DLQ) receives messages that exceed the source queue's configured maximum receive count.

The DLQ provides a place to investigate messages that repeatedly fail processing. It does not automatically correct the underlying problem or update the associated job.

The design should specify:

- Which source queue uses the DLQ.
- The maximum receive count.
- How failed messages are investigated.
- How messages are safely redriven after the problem is resolved.
- How the associated job state is reconciled during recovery.

## 7. Privacy and operational requirements

The workflow must preserve the application's privacy requirements throughout processing.

The Scanner Service must:

- Never store the original submitted content or its Base64 representation.
- Never store or return detected PII values.
- Include only the PII type and location in findings.
- Never include fingerprints or country codes in queue messages.
- Never log submitted content, Base64 data, detected PII, credentials, or secrets.
- Avoid retaining submitted content after processing has finished.

Operational logs and metrics may include:

- Job ID.
- Processing stage.
- Error category.
- Processing duration.
- Retry attempt.
- Queue depth and message age.
- Lambda invocation count, duration, and error count.

The Scanner Service must also be designed for concurrent Lambda invocations. Consider the effect of queue depth, message size, processing duration, and Lambda concurrency on the DB Service.

## 8. Exercise: Document the Scanner Service workflow

Create the following document:

```text
design/scanner-workflow.md
```

Use the decisions from the previous lessons to describe the complete workflow.

Your document must include the following sections.

### A. Component responsibilities

Describe the responsibilities of:

- PII Service Interface.
- Amazon SQS.
- AWS Lambda.
- Scanner Service.
- DB Service.

Identify which components communicate directly with one another.

### B. Successful processing sequence

Document each stage from message publication through successful persistence of results.

Include a sequence diagram showing the interactions between the components.

### C. Failure workflows

Document at least three failure scenarios:

1. Invalid message or content.
2. DB Service unavailable during processing.
3. Lambda execution interrupted before the job outcome is persisted.

For each scenario, identify:

- The component detecting the error.
- Whether the job can be updated.
- The resulting job status, if applicable.
- Whether the message is acknowledged or retried.
- Whether the DLQ may eventually be involved.

### D. Duplicate delivery and concurrency

Explain how the Scanner Service identifies a job that has already reached a terminal state.

Describe how concurrent duplicate processing could occur and document the strategy selected to prevent inconsistent updates.

If the current DB Service contract does not support the required strategy, identify the necessary contract change rather than assuming it is already available.

### E. Queue and Lambda configuration considerations

Document the design decisions for:

- Queue type.
- Visibility timeout.
- Lambda execution timeout.
- Batch size and partial batch response.
- Maximum receive count.
- Dead-letter queue.
- Lambda concurrency.

You are not required to configure or deploy these resources in this lesson.

### F. Privacy and logging

Document how the workflow prevents submitted content, detected PII, fingerprints, credentials, and secrets from being persisted or logged.

## Completion criteria

Your work is complete when:

- [ ] The end-to-end workflow is documented.
- [ ] A successful processing sequence diagram is included.
- [ ] Failure workflows explain persistence and message acknowledgement.
- [ ] Duplicate delivery and concurrent processing are addressed.
- [ ] Queue and Lambda configuration decisions are documented.
- [ ] Privacy and logging requirements are included.
- [ ] The workflow is consistent with the input/output contract, error design, Lambda design, SQS design, and DB Service contract.

## References

- [Amazon SQS Developer Guide](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html)
- [Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html)
- [Amazon SQS dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)

## Next lesson

The next lesson reviews the Scanner Service Design module and prepares you to integrate its design decisions into the implementation work that follows.

| [← Previous: Lesson 04](04-introduction-to-amazon-sqs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 06 →](06-review.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
