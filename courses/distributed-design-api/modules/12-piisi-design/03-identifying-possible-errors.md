| [← Previous: Lesson 02](02-defining-the-outputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-creating-the-openapi-specification.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------------:|

# Module 12: PIISI Design
## Lesson 03: Identifying Possible Errors

### Introduction

The PII Service Interface (PIISI) is responsible for accepting scan requests, coordinating job creation, publishing work to Amazon SQS, and returning job status and results to clients.

Each of these responsibilities introduces potential failure points. A client might submit an invalid request, authentication might fail, the DB Service might be unavailable, or PIISI might be unable to publish a message to SQS.

A well-designed API must identify these conditions and communicate them consistently. It must also avoid exposing sensitive information when reporting errors.

In this lesson, you will identify the errors PIISI can encounter and define how the API should respond to them.

### 1. Categories of Errors

PIISI errors can be divided into several categories.

#### Request validation errors

These errors occur when a client submits a request that does not meet the API contract.

Examples include:

- The request body is missing.
- The `content` field is missing.
- The `content` field is not a string.
- The submitted content is not valid Base64.
- The submitted content is empty, if empty submissions are disallowed.
- The request body contains invalid JSON.
- The job ID in a retrieval request is malformed.

These errors should be detected before PIISI attempts to create a job or publish a message.

#### Authentication and authorization errors

PIISI requires clients to provide an API key using the `X-API-KEY` header.

Potential errors include:

- The required API key header is missing.
- The API key is invalid.
- The client is authenticated but does not have permission to perform the requested operation.

Follow the HTTP status conventions introduced in Module 07. In particular, a missing required header should use the previously established `412 Precondition Failed` response.

#### DB Service errors

PIISI depends on the DB Service for job operations. It does not communicate directly with the database.

Potential errors include:

- The DB Service is unavailable.
- A request to the DB Service times out.
- The DB Service rejects an invalid request.
- The DB Service encounters an internal error.
- A requested job cannot be found.

Remember the distinction between a missing job and a DB Service failure. A job that does not exist is a resource lookup failure; an unavailable DB Service is a dependency failure.

The DB Service's own HTTP response should not automatically be passed through to the PIISI client. PIISI should translate dependency failures into the appropriate client-facing API response.

#### SQS errors

After PIISI creates a job that requires scanning, it publishes a message to SQS.

Potential errors include:

- SQS is unavailable.
- Publishing a message times out.
- SQS rejects the message.
- PIISI cannot confirm that the message was successfully published.

PIISI must not report that a job was successfully submitted if it cannot confirm that the work was accepted for processing.

This creates an important consistency concern: the job might already have been created in the DB Service when publishing to SQS fails. The job could therefore remain in the `pending` state without a corresponding message being processed.

The current DB Service contract does not define an operation for deleting or cancelling a job. Do not invent one. Instead, document this situation as a design consideration that will require a recovery strategy.

Consider whether a retry is safe, how duplicate messages could be handled, and how an abandoned pending job might eventually be identified and recovered.

### 2. HTTP Status Codes

HTTP status codes communicate the general outcome of an API request. PIISI should use them consistently across its operations.

The following table provides a starting point for the API contract.

| Status Code                 | Meaning                                            | Example                                      |
|-----------------------------|----------------------------------------------------|----------------------------------------------|
| `200 OK`                    | Request completed successfully                     | Job submission or retrieval succeeded        |
| `400 Bad Request`           | Request is malformed or invalid                    | Invalid JSON or Base64 content               |
| `401 Unauthorized`          | Authentication failed                              | Invalid API key                              |
| `403 Forbidden`             | Client lacks permission                            | Client is not permitted to access a resource |
| `404 Not Found`             | Requested resource does not exist                  | Job ID is unknown                            |
| `412 Precondition Failed`   | Required request condition is missing              | Missing `X-API-KEY` header                   |
| `500 Internal Server Error` | Unexpected internal failure                        | PIISI encounters an unhandled error          |
| `502 Bad Gateway`           | An upstream dependency returns an invalid response | Invalid response from DB Service             |
| `503 Service Unavailable`   | A required dependency is unavailable               | DB Service or SQS is unavailable             |
| `504 Gateway Timeout`       | An upstream dependency does not respond in time    | DB Service request times out                 |

The final API specification should document the exact status codes used by each operation.

Do not return a successful submission response if the job was created but PIISI could not confirm that the corresponding SQS message was published.

### 3. API Error Response Structure

API errors should follow a consistent JSON structure. Clients should not need to understand the internal architecture of PIISI to interpret a failure.

For example, an API-level error could use the following structure:

```json
{
  "error": {
    "code": "INVALID_CONTENT",
    "message": "The submitted content could not be decoded."
  }
}
```

The `error` object contains:

| Field     | Description                                         |
|-----------|-----------------------------------------------------|
| `code`    | A stable, machine-readable identifier for the error |
| `message` | A safe, human-readable explanation                  |

The error code should remain stable even if the human-readable message changes.

Possible error codes include:

| Error Code               | Description                                 |
|--------------------------|---------------------------------------------|
| `INVALID_REQUEST`        | Request body or fields are invalid          |
| `INVALID_CONTENT`        | Submitted content is not valid Base64       |
| `UNAUTHORIZED`           | Authentication failed                       |
| `FORBIDDEN`              | Client does not have permission             |
| `JOB_NOT_FOUND`          | Requested job does not exist                |
| `DEPENDENCY_UNAVAILABLE` | A required service is unavailable           |
| `DEPENDENCY_TIMEOUT`     | A required service did not respond in time  |
| `MESSAGE_PUBLISH_FAILED` | PIISI could not confirm message publication |
| `INTERNAL_ERROR`         | An unexpected internal error occurred       |

These are proposed identifiers. You should evaluate whether additional codes are necessary and ensure that each code has one clear meaning.

### 4. API Errors Versus Job Errors

It is important to distinguish an error returned by an API operation from an error encountered while processing a submitted job.

An **API error** means that PIISI could not successfully complete the client's request. Examples include invalid input, failed authentication, or an unavailable dependency.

A **job error** means that the job was successfully created and can be retrieved, but the scanning process subsequently failed.

These are different situations and must not be represented interchangeably.

For example, if a client submits valid content and PIISI successfully creates the job and publishes the message, the submission request can succeed. If the Scanner Service later fails, that failure belongs in the job's polling response.

The job retrieval response must continue to contain all four required top-level fields:

- `job_id`
- `status`
- `results`
- `error`

When a job has no error, `error` must be an empty object. When processing fails, it must contain the appropriate job error information.

The `results` object must always be present and must contain a findings array, even when that array is empty.

Do not replace the job retrieval response with the API-level error structure simply because the job has failed.

### 5. Protecting Sensitive Information

Error messages are a potential source of information disclosure. PIISI must never expose sensitive information when reporting failures.

Error responses must not contain:

- Submitted text or its Base64 representation.
- Detected PII values.
- Internal fingerprints.
- API keys or other credentials.
- AWS credentials, secrets, or tokens.
- Stack traces.
- Internal database details.
- Infrastructure details that could help an attacker.

For example, an error response should not include the submitted content just because Base64 decoding failed.

Detailed diagnostic information may be recorded in appropriately protected operational logs, but logs must follow the privacy requirements established earlier in the project. Never log submitted content, detected PII, credentials, or secrets.

### 6. Documenting Recovery and Consistency

Some failures are more complicated than returning an HTTP status code.

Consider this sequence:

1. PIISI calculates the fingerprint for a new submission.
2. PIISI asks the DB Service to create a job.
3. The DB Service successfully creates the job with a `pending` status.
4. PIISI attempts to publish the job to SQS.
5. The publish operation fails.

The database now contains a pending job, but the Scanner Service might never receive a message for it.

There are several possible approaches to this problem, including retrying publication, using a durable message-outbox pattern, or implementing a separate recovery process.

You do not need to implement a recovery mechanism in this lesson. However, your design document must identify the failure and explain its implications. Any proposed solution must respect the existing service boundaries and DB Service contract.

Also consider what PIISI should do when a publish operation times out. A timeout does not necessarily mean that SQS rejected the message; the message might have been accepted even though PIISI did not receive confirmation. Retrying could therefore result in duplicate messages.

The Scanner Service and the overall job-processing workflow must account for the possibility of duplicate delivery.

### 7. Exercise: Document PIISI Errors

Create a Markdown document named:

`design/piisi-errors.md`

Document the possible errors that PIISI can encounter.

Your document must include the following sections:

1. **Request Validation Errors**
   - Identify invalid request conditions.
   - Explain how each condition should be reported.

2. **Authentication and Authorization Errors**
   - Document the expected authentication and authorization failures.
   - Include the required HTTP status codes.

3. **DB Service Errors**
   - Identify possible dependency failures.
   - Distinguish a missing job from a DB Service failure.

4. **SQS Errors**
   - Identify possible message-publishing failures.
   - Explain the consequences of a job being created without a confirmed message publication.

5. **HTTP Status Codes**
   - Document the status codes PIISI will use.
   - Explain when each status code applies.

6. **API Error Response**
   - Define the JSON structure used for synchronous API errors.
   - Document the error codes and their meanings.

7. **Job Processing Errors**
   - Explain how job errors differ from API errors.
   - Confirm that the polling response always includes `job_id`, `status`, `results`, and `error`.

8. **Privacy and Security**
   - Identify information that must never appear in API error responses or logs.

9. **Recovery and Consistency Considerations**
   - Document the pending-job scenario caused by a failed or unconfirmed SQS publication.
   - Identify any recovery questions or design decisions that remain unresolved.

Use the following outline as a starting point:

```markdown
# PIISI Error Handling

## Request Validation Errors

<!-- Document invalid request conditions and their responses. -->

## Authentication and Authorization Errors

<!-- Document authentication and authorization failures. -->

## DB Service Errors

<!-- Document dependency failures and missing-resource behavior. -->

## SQS Errors

<!-- Document message-publishing failures. -->

## HTTP Status Codes

<!-- Map each error condition to an HTTP status code. -->

## API Error Response

<!-- Define the JSON error structure and error codes. -->

## Job Processing Errors

<!-- Distinguish API errors from errors recorded against a job. -->

## Privacy and Security

<!-- Document information that must never be exposed. -->

## Recovery and Consistency Considerations

<!-- Document pending jobs, uncertain publication outcomes, and recovery concerns. -->
```

Do not implement the error-handling logic. Your goal is to establish a clear and consistent contract that can be used during implementation.

### Completion Criteria

Before moving on, verify that:

- All major PIISI failure points have been considered.
- Each API error has an appropriate HTTP status code.
- Error responses use a consistent structure.
- API errors are distinguished from job-processing errors.
- Job retrieval responses retain their required fields, including empty `results` and `error` objects when appropriate.
- No error response exposes submitted content, PII values, fingerprints, credentials, or secrets.
- The SQS publication failure scenario and its consistency implications are documented.

### Next Lesson

In the next lesson, you will combine the inputs, outputs, and error definitions from this module into an OpenAPI specification. This specification will serve as the formal contract for the PIISI API.

| [← Previous: Lesson 02](02-defining-the-outputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-creating-the-openapi-specification.md) |
|:----------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------------:|
