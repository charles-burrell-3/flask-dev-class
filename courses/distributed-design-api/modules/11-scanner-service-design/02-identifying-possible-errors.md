| [← Previous: Lesson 01](01-defining-the-input-and-output.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-introduction-to-aws-lambda.md) |
|:-------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|

# Module 11: Scanner Service Design
## Lesson 02: Identifying Possible Errors

## Overview

The Scanner operates asynchronously and depends on several components to complete its work. Errors can occur while receiving a message, decoding submitted content, scanning for PII, or communicating with the DB Service.

Because the Scanner processes jobs through a message queue, error handling requires more consideration than simply returning an HTTP error response.

The Scanner must distinguish between errors that can be resolved by retrying and errors that require the job to be marked as failed. It must also ensure that messages are not acknowledged before the corresponding job update has been persisted.

This lesson focuses on identifying possible errors and documenting how they should be handled. The next lessons will introduce AWS Lambda and Amazon SQS, which provide the execution and messaging infrastructure for this workflow.

## Learning Objectives

By the end of this lesson, you should be able to:

- Identify errors that can occur during Scanner processing.
- Distinguish between permanent and potentially transient errors.
- Define how errors affect job status.
- Explain when a queue message should be retried or acknowledged.
- Define safe error information for the DB Service.
- Document an error-handling strategy for the Scanner.

## 1. Categories of Errors

The Scanner can encounter errors at several stages of its workflow.

### Message Input Errors

These errors occur when the Scanner receives a message that cannot be processed.

Examples include:

- Missing `job_id`.
- Missing `content`.
- Invalid field types.
- Empty or malformed message content.
- An invalid job identifier.

A message that does not satisfy the input contract should not proceed to scanning.

### Content Decoding Errors

The Scanner receives Base64-encoded content and must decode it before scanning.

Possible errors include:

- Invalid Base64 encoding.
- Content that cannot be decoded into the expected text representation.
- Empty content when empty submissions are not permitted by the input contract.
- Content exceeding an established processing limit.

The Scanner must distinguish between invalid submitted content and an unexpected failure in its decoding implementation.

### Scanning Errors

Errors can occur while inspecting the decoded content.

Examples include:

- An unexpected failure in the scanning implementation.
- A pattern or detection rule that cannot be evaluated.
- An internal processing exception.
- A resource limitation that prevents scanning from completing.

A scanning error must not be treated as a successful scan with no findings.

### DB Service Errors

The Scanner relies on the DB Service to persist processing status and results.

Possible errors include:

- DB Service unavailable.
- Request timeout.
- Network communication failure.
- Authentication or authorization failure.
- Invalid update request.
- Job not found.
- Unexpected DB Service response.

The Scanner must not acknowledge the queue message when the required job update has not been confirmed.

### Infrastructure Errors

The Scanner also depends on its execution environment and message delivery infrastructure.

Examples include:

- Execution timeout.
- Insufficient memory.
- Runtime initialization failure.
- Unexpected termination.
- Message delivery failure.

Some of these errors may occur before the Scanner has an opportunity to update the job.

## 2. Permanent and Transient Errors

An important part of error handling is determining whether an error is likely to succeed if the operation is attempted again.

### Permanent Errors

A permanent error is one that is not expected to be resolved by simply repeating the same operation.

Examples:

- Invalid message structure.
- Missing required input.
- Invalid Base64 content.
- Unsupported content format.
- A job identifier that does not identify an existing job.

Retrying these errors without changing the input or correcting the underlying problem is unlikely to help.

### Transient Errors

A transient error is one that may resolve itself after some time.

Examples:

- Temporary DB Service unavailability.
- Network timeout.
- Temporary infrastructure failure.
- Resource contention.

These errors may justify retrying the operation.

However, retrying must be controlled. Repeated attempts should not result in duplicate job creation, inconsistent job state, or loss of results.

## 3. Job Status and Error Handling

The application already defines the following job statuses:

| Status       | Meaning                                                   |
|--------------|-----------------------------------------------------------|
| `pending`    | The job has been accepted but processing has not started. |
| `processing` | The Scanner is currently processing the job.              |
| `completed`  | Processing finished successfully.                         |
| `failed`     | Processing could not be completed.                        |

The Scanner is responsible for updating the job as processing progresses.

A typical successful sequence is:

1. Receive the message.
2. Update the job to `processing`.
3. Decode the submitted content.
4. Scan the content.
5. Persist the results and `completed` status.
6. Acknowledge the message.

When a permanent processing error occurs, the Scanner should attempt to persist the `failed` status and an appropriate error object.

When a transient infrastructure or DB Service error occurs, the Scanner may need to retry instead of immediately marking the job as failed.

The exact retry and terminal-failure behavior will be finalized when the queue and execution workflow are designed.

### Error Object

The job's `error` field must always be an object.

For example:

```json
{
  "code": "INVALID_CONTENT",
  "message": "The submitted content could not be decoded."
}
```

The error object must not expose:

- Submitted content.
- Base64-encoded content.
- Detected PII.
- Internal fingerprints.
- Database error details.
- Stack traces.
- Credentials or secrets.

When a job has no error, the field must contain an empty object:

```json
{}
```

The Scanner must preserve the established polling response structure, including `job_id`, `status`, `results`, and `error`.

## 4. Message Acknowledgement and Retries

The Scanner must not acknowledge a message simply because it received or attempted to process it.

Acknowledgement indicates that the message has been handled successfully according to the workflow.

Consider the following situations:

| Situation                                                     | Expected Behavior                             |
|---------------------------------------------------------------|-----------------------------------------------|
| Message is processed and results are persisted                | Acknowledge the message.                      |
| Invalid message is identified and failure status is persisted | Acknowledge the message.                      |
| DB Service is unavailable                                     | Do not acknowledge; allow retry.              |
| Scanner terminates before persisting results                  | Do not acknowledge; allow recovery and retry. |
| Processing fails and the job is successfully marked failed    | Acknowledge the message.                      |

This approach prevents a message from being removed before its outcome has been recorded.

It also introduces an important design consideration: messages may be delivered more than once.

The Scanner must therefore be designed to handle duplicate delivery safely. For example, it should not overwrite a completed job with an incorrect status simply because an earlier message is delivered again.

The detailed behavior will be developed in the Scanner Service Workflow lesson.

## 5. Safe Logging and Monitoring

Logging is necessary to diagnose failures in a distributed application. However, the Scanner handles sensitive content and must follow strict privacy requirements.

The Scanner may log:

- Job identifier.
- Processing stage.
- Error category.
- Processing duration.
- Retry attempt information.
- Service availability and operational metrics.

The Scanner must never log:

- Original submitted content.
- Base64-encoded content.
- Detected PII values.
- Internal fingerprints.
- Credentials, API keys, or secrets.
- Raw exception details that may contain sensitive information.

Logs should make it possible to investigate a failure without exposing the information being scanned.

## Exercise: Document Scanner Error Handling

Create a design document named:

`design/scanner-errors.md`

Your document must include the following sections.

### 1. Error Inventory

Identify possible errors in each of these areas:

- Message input.
- Content decoding.
- PII scanning.
- DB Service communication.
- Execution infrastructure.

For each error, document:

- A descriptive name.
- The stage where it occurs.
- Its likely cause.
- Whether it is permanent or transient.

### 2. Error Handling Strategy

For each error, define:

- Whether processing should continue.
- Whether the job should be marked `failed`.
- Whether the message should be retried.
- Whether the message can be acknowledged.

Explain any assumptions you make.

### 3. Error Response Structure

Define the structure of the error object stored with a job.

Include at least three representative error examples.

Ensure that your examples do not expose sensitive information.

### 4. Duplicate Delivery

Explain why a queue message might be delivered more than once.

Document how the Scanner should avoid:

- Repeating a completed scan unnecessarily.
- Overwriting completed results with stale processing information.
- Losing results when a DB Service update fails.

Do not implement the solution yet.

### 5. Logging and Monitoring

Document the information that should be logged to diagnose Scanner failures.

Identify information that must never be logged.

## Submission Requirements

Commit `design/scanner-errors.md` to your module branch.

Your document should provide enough detail for another developer to understand the Scanner's error-handling expectations without having to invent behavior.

## Completion Criteria

- [ ] Errors are identified for all major processing stages.
- [ ] Errors are classified as permanent or transient.
- [ ] Job status behavior is documented.
- [ ] Retry and acknowledgement behavior is documented.
- [ ] Error object structure is defined.
- [ ] Duplicate message delivery is considered.
- [ ] Logging and privacy requirements are documented.
- [ ] Work is committed to the module branch.

| [← Previous: Lesson 01](01-defining-the-input-and-output.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-introduction-to-aws-lambda.md) |
|:-------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|
