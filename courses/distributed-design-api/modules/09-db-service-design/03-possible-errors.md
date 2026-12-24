| [← Previous: Lesson 02](02-db-service-outputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-db-service-openapi-specification.md) |
|:--------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------:|

# Module 09: DB Service Design
## Lesson 03: Possible Errors

## 1. Introduction

In the previous lessons, you defined the inputs and outputs for the four DB Service operations:

1. Create job
2. Find by fingerprint
3. Get job
4. Update job

This lesson identifies the errors that can occur when these operations are executed and defines how those errors should be represented.

The DB Service is an internal application component, but its callers still need predictable error responses. PIISI and Scanner must be able to distinguish between invalid requests, missing records, conflicts, and failures that prevent the service from completing an operation.

By the end of this lesson, you will have documented a consistent error-handling contract for the DB Service.

## 2. Error Design Principles

The error contract should follow these principles.

### 2.1 Consistent Error Structure

All operations should use a consistent representation for errors.

A proposed structure is:

```json
{
  "code": "INVALID_INPUT",
  "message": "The supplied input is invalid."
}
```

The `code` should be a stable, machine-readable identifier. Callers should use it to determine how to handle an error.

The `message` should provide a safe, human-readable explanation.

You must decide whether additional fields are necessary. Avoid adding fields that do not help callers respond to the error.

### 2.2 Do Not Expose Sensitive Information

Error responses must never contain:

- Original submitted text.
- Base64-encoded submitted content.
- Detected PII values.
- API keys, credentials, or secrets.
- Internal fingerprints.
- Database connection strings or credentials.
- Raw database errors or stack traces.

Error messages should describe the failure without exposing implementation details or sensitive information.

### 2.3 Distinguish Errors from Normal Outcomes

Not every unsuccessful lookup is an application error.

For example, `Find by fingerprint` returning no match is a normal search outcome. It should not be treated as a database failure.

Similarly, `Create job` finding an existing fingerprint should return the existing job ID rather than report a duplicate-job error.

## 3. Common Error Categories

The following categories provide a starting point for the DB Service error contract.

### 3.1 Invalid Input

An operation receives input that does not satisfy its requirements.

Examples include:

- A missing required field.
- An empty fingerprint.
- An empty job ID.
- An unsupported job status.
- An error or results object that does not conform to the agreed structure.

A proposed error code is:

`INVALID_INPUT`

Consider whether validation should happen at the API boundary, within the DB Service, or at both layers.

The DB Service must not assume that every caller has validated its input correctly.

### 3.2 Record Not Found

An operation attempts to access a job that does not exist.

This applies particularly to:

- `Get job`, when the supplied job ID does not exist.
- `Update job`, when the supplied job ID does not exist.

A proposed error code is:

`JOB_NOT_FOUND`

Do not confuse this with `Find by fingerprint` returning no match. That operation has a normal no-match outcome.

### 3.3 Conflict

An operation cannot be completed because the requested change conflicts with the current state of a record.

Potential examples include:

- An update that attempts an invalid status transition.
- An update that conflicts with another concurrent update.
- A uniqueness constraint violation that cannot be resolved by returning the existing job ID.

A proposed error code is:

`JOB_CONFLICT`

You will need to decide which status transitions are valid and whether concurrent updates require conflict detection.

Remember that a repeated Create job request for an existing fingerprint should normally return the existing job ID. It is not automatically a conflict.

### 3.4 Internal Service Failure

The DB Service cannot complete an operation because of an unexpected internal failure.

Examples include:

- Database unavailable.
- Database query failure.
- Storage timeout.
- Unexpected persistence failure.

A proposed error code is:

`INTERNAL_ERROR`

The response should provide a safe message. Detailed technical information should be retained in appropriately protected operational logs rather than exposed to callers.

### 3.5 Authorization Failure

If the DB Service requires callers to authenticate or authorize their requests, it may also need to represent:

- An unauthenticated request.
- An authenticated caller without permission to perform the operation.

Do not assume a particular authentication mechanism. Document whether these errors belong in the DB Service contract or are handled by an upstream gateway or service boundary.

## 4. Errors by Operation

Review each operation and identify the errors it can produce.

### 4.1 Create Job

Potential errors:

| Condition                                       | Proposed error   |
|-------------------------------------------------|------------------|
| Fingerprint is missing or invalid               | `INVALID_INPUT`  |
| Persistence operation fails                     | `INTERNAL_ERROR` |
| A uniqueness conflict cannot be resolved safely | `JOB_CONFLICT`   |

A matching fingerprint should result in the existing job ID being returned, not an error.

### 4.2 Find by Fingerprint

Potential errors:

| Condition                         | Proposed error   |
|-----------------------------------|------------------|
| Fingerprint is missing or invalid | `INVALID_INPUT`  |
| Persistence operation fails       | `INTERNAL_ERROR` |

A fingerprint with no matching job is a normal outcome. It must not be represented as `JOB_NOT_FOUND` unless you explicitly define that as a normal search response rather than an application failure.

### 4.3 Get Job

Potential errors:

| Condition                    | Proposed error   |
|------------------------------|------------------|
| Job ID is missing or invalid | `INVALID_INPUT`  |
| Job does not exist           | `JOB_NOT_FOUND`  |
| Persistence operation fails  | `INTERNAL_ERROR` |

A successful response must continue to include `job_id`, `status`, `results`, and `error`.

### 4.4 Update Job

Potential errors:

| Condition                                               | Proposed error   |
|---------------------------------------------------------|------------------|
| Job ID or status is missing or invalid                  | `INVALID_INPUT`  |
| Job does not exist                                      | `JOB_NOT_FOUND`  |
| Requested update conflicts with the job's current state | `JOB_CONFLICT`   |
| Persistence operation fails                             | `INTERNAL_ERROR` |

The Update job operation remains a single operation. Do not introduce a separate operation for storing results or updating errors.

## 5. HTTP Status Codes

If the DB Service exposes an HTTP API, its error contract should map errors to appropriate HTTP status codes.

The following mappings are reasonable starting points:

| Error category           |     Suggested HTTP status |
|--------------------------|--------------------------:|
| Invalid input            |           400 Bad Request |
| Record not found         |             404 Not Found |
| Conflict                 |              409 Conflict |
| Internal service failure | 500 Internal Server Error |
| Unauthenticated request  |          401 Unauthorized |
| Unauthorized operation   |             403 Forbidden |

These are proposed mappings, not a finalized contract.

Consider whether every error category needs its own code and whether callers should rely on the HTTP status, the application error code, or both.

The application error code should remain stable even if the service's implementation changes.

## 6. Error Handling and Job State

There is an important distinction between an error returned by a DB Service operation and an error recorded against a job.

### 6.1 Operation Errors

An operation error means the DB Service could not successfully perform the requested operation.

For example, `Get job` may return `JOB_NOT_FOUND` because the requested record does not exist.

This is an error response from the DB Service itself.

### 6.2 Job Errors

A job error describes a failure that occurred while processing a particular scan.

For example, the Scanner may fail to process a job and use `Update job` to set its status to `failed` and provide error information.

That error becomes part of the job record and is returned by `Get job`.

The job retrieval response must always contain an `error` property:

- An empty object when the job has no error.
- A structured error object when the job has failed.

These two error concepts must not be confused.

A failure to update a job is an operation error. A scan failure recorded against a job is job error information.

## 7. Exercise: Document DB Service Errors

Create the following file:

```text
modules/09-db-service-design/
└── design/
    └── errors.md
```

Use the following structure:

```markdown
# DB Service Errors

## 1. Error Response Structure

<!--
Define:
- Common error response fields.
- Field data types.
- Which fields are required.
- Whether additional fields are permitted.
-->

## 2. Error Categories

<!--
Define the supported error categories and their codes:
- Invalid input.
- Job not found.
- Job conflict.
- Internal service failure.
- Authentication and authorization, if applicable.
-->

## 3. Create Job Errors

<!--
Document possible errors and their conditions.
Explain how duplicate fingerprints are handled.
-->

## 4. Find by Fingerprint Errors

<!--
Document possible errors.
Explain why a search with no match is a normal outcome.
-->

## 5. Get Job Errors

<!--
Document possible errors, including a missing job.
-->

## 6. Update Job Errors

<!--
Document possible errors, including invalid status transitions
and concurrent update conflicts.
-->

## 7. HTTP Status Mapping

<!--
If the service uses HTTP, define the status code for each error.
Explain how HTTP status and application error codes relate.
-->

## 8. Job Errors Versus Operation Errors

<!--
Explain the difference between an error returned by a DB Service
operation and error information stored against a job.
-->

## 9. Outstanding Design Decisions

<!--
Record unresolved questions about validation, status transitions,
concurrency, error details, and authentication.
-->
```

### Submission Requirements

Your document must:

1. Define a common error response structure.
2. Identify the error categories and their machine-readable codes.
3. Document possible errors for all four operations.
4. Distinguish a missing fingerprint match from an operation failure.
5. Distinguish a job-processing error from a DB Service operation error.
6. Define proposed HTTP status mappings if HTTP is used.
7. Ensure error responses never expose PII, submitted content, fingerprints, credentials, or internal implementation details.
8. Record outstanding design decisions.

Do not implement the DB Service or select a database technology.

## 8. Lesson Completion Criteria

- [ ] A consistent error response structure is documented.
- [ ] Error categories have stable machine-readable codes.
- [ ] Possible errors are documented for all four operations.
- [ ] No-match behavior for Find by fingerprint is clearly distinguished from errors.
- [ ] Missing-job behavior is defined for Get job and Update job.
- [ ] Conflict conditions are documented.
- [ ] Job errors are distinguished from operation errors.
- [ ] HTTP status mappings are documented, if applicable.
- [ ] No sensitive information is exposed in error responses.
- [ ] Outstanding decisions are recorded.

## 9. Next Lesson

The next lesson is **Lesson 04: OpenAPI Specification**.

You will bring together the input, output, and error contracts to define an OpenAPI specification for the DB Service. This specification will provide a formal API contract that can be reviewed before implementation begins.

| [← Previous: Lesson 02](02-db-service-outputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-db-service-openapi-specification.md) |
|:--------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------:|
