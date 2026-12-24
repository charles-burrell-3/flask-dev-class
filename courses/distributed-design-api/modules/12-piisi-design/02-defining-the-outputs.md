| [← Previous: Lesson 01](01-defining-the-inputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-identifying-possible-errors.md) |
|:---------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------:|

# Module 12: PIISI Design
## Lesson 02: Defining the Outputs

## Overview

In the previous lesson, you defined the inputs accepted by the PII Service Interface (PIISI).

In this lesson, you will define the outputs returned by PIISI. These outputs form the response contract between the application and its clients.

PIISI supports two primary operations:

1. Submit content for scanning.
2. Retrieve the status and results of an existing job.

Because scanning happens asynchronously, submitting content does not mean that scanning has completed. The client receives a job identifier and uses it to retrieve the results later.

## Learning objectives

By the end of this lesson, you should be able to:

- Define the response returned when content is submitted.
- Define the response returned when a job is retrieved.
- Explain how asynchronous processing affects API responses.
- Define consistent response structures for pending, processing, completed, and failed jobs.
- Apply the application's privacy requirements to API responses.

## 1. Submission response

When a client submits content, PIISI coordinates the creation or retrieval of a job through the DB Service.

If the content has not previously been submitted, PIISI creates a job and publishes a message to Amazon SQS.

If the content has already been submitted, PIISI can reuse the existing job rather than creating another job and scanning the same content again.

In either case, the client needs a job identifier so that it can retrieve the job's status and results.

The submission response therefore contains:

| Field    | Type   | Description                                               |
|----------|--------|-----------------------------------------------------------|
| `job_id` | string | Identifies the job associated with the submitted content. |

Example response:

```json id="c3p7fy"
{
  "job_id": "job-12345"
}
```

The job identifier is the only application-specific information the client needs from the submission response.

PIISI must not return the internal fingerprint or submitted content.

### Asynchronous processing

The submission operation does not wait for the Scanner Service to finish processing.

Instead, the workflow is:

1. PIISI accepts the submission.
2. PIISI coordinates job creation through the DB Service.
3. PIISI publishes a message to SQS when processing is required.
4. PIISI returns the job identifier.
5. The client uses the identifier to retrieve the job later.

The client must not assume that the job is complete when the submission response is received.

## 2. Job retrieval response

The client retrieves a job using its `job_id`.

PIISI obtains the current job information from the DB Service and returns it to the client.

The response must contain the following fields:

| Field     | Type   | Description                                       |
|-----------|--------|---------------------------------------------------|
| `job_id`  | string | Identifies the job.                               |
| `status`  | string | Current processing status.                        |
| `results` | object | Contains the findings produced by scanning.       |
| `error`   | object | Contains error information when processing fails. |

Example response for a job that is still pending:

```json id="r2g1uk"
{
  "job_id": "job-12345",
  "status": "pending",
  "results": {
    "findings": []
  },
  "error": {}
}
```

The response structure must remain consistent regardless of the job's status.

## 3. Job statuses

The application uses four job statuses.

| Status       | Meaning                                                  |
|--------------|----------------------------------------------------------|
| `pending`    | The job has been created and is waiting to be processed. |
| `processing` | The Scanner Service is processing the submitted content. |
| `completed`  | Scanning has finished successfully.                      |
| `failed`     | Processing has reached a terminal failure.               |

The expected successful lifecycle is:

```text
pending -> processing -> completed
```

A job can also follow this lifecycle when processing encounters a permanent error:

```text
pending -> processing -> failed
```

PIISI does not determine these statuses itself. It retrieves the current status from the DB Service.

## 4. Results structure

The `results` field must always be an object containing a `findings` array.

If the Scanner Service has not completed processing, or if processing completed without finding PII, the array is empty.

Example with no findings:

```json id="n4j7xs"
{
  "findings": []
}
```

When PII is detected, each finding contains the PII category and its location.

Example:

```json id="v4q8mw"
{
  "findings": [
    {
      "type": "national_id",
      "location": {
        "line_number": 2,
        "start_index": 10,
        "end_index": 20
      }
    },
    {
      "type": "passport_number",
      "location": {
        "line_number": 5,
        "start_index": 4,
        "end_index": 13
      }
    }
  ]
}
```

The supported finding types are:

- `national_id`
- `passport_number`
- `drivers_license`

The location fields identify where the finding occurred in the submitted content.

The indexing convention must be the one documented in the Scanner Service contract. PIISI must not change or reinterpret these values.

### Privacy requirement

Findings must never contain the actual detected PII value.

For example, the following is not an acceptable finding:

```json id="t9q1ef"
{
  "type": "national_id",
  "value": "123-45-6789",
  "location": {
    "line_number": 2,
    "start_index": 10,
    "end_index": 20
  }
}
```

The `value` field must not exist in the API contract.

## 5. Error structure

The `error` field must always be an object.

When a job has no error, the field contains an empty object:

```json id="q8j3vs"
{}
```

When a job has failed, the field contains an error code and a descriptive message.

Example:

```json id="b5v2nw"
{
  "code": "INVALID_CONTENT",
  "message": "The submitted content could not be decoded."
}
```

Error messages must not expose submitted content, detected PII, internal fingerprints, credentials, secrets, stack traces, or sensitive infrastructure details.

The exact error codes and HTTP status codes will be established in the next lesson.

## 6. Complete response examples

The following examples demonstrate the required response structure for each job status.

### Pending

```json id="j5u2wb"
{
  "job_id": "job-12345",
  "status": "pending",
  "results": {
    "findings": []
  },
  "error": {}
}
```

### Processing

```json id="k7x4pt"
{
  "job_id": "job-12345",
  "status": "processing",
  "results": {
    "findings": []
  },
  "error": {}
}
```

### Completed with findings

```json id="m9c3zr"
{
  "job_id": "job-12345",
  "status": "completed",
  "results": {
    "findings": [
      {
        "type": "national_id",
        "location": {
          "line_number": 2,
          "start_index": 10,
          "end_index": 20
        }
      }
    ]
  },
  "error": {}
}
```

### Completed without findings

```json id="w6p8dk"
{
  "job_id": "job-12345",
  "status": "completed",
  "results": {
    "findings": []
  },
  "error": {}
}
```

### Failed

```json id="z3n5fc"
{
  "job_id": "job-12345",
  "status": "failed",
  "results": {
    "findings": []
  },
  "error": {
    "code": "INVALID_CONTENT",
    "message": "The submitted content could not be decoded."
  }
}
```

Notice that every example contains the same four top-level fields.

This consistency makes it easier for clients to process responses without having to determine which fields are present for each status.

## 7. Exercise: Document the PIISI output contract

Create the following document:

```text id="f4r8yc"
design/piisi-outputs.md
```

Document the response requirements for the PIISI API.

Your document must include the following sections.

### A. Submission response

Document the response returned when a client submits content.

Include:

- Field name.
- Data type.
- Description.
- A JSON response example.

Explain why the submission response does not include scanning results.

### B. Job retrieval response

Document all four required top-level fields:

- `job_id`
- `status`
- `results`
- `error`

Explain the purpose of each field.

### C. Job statuses

Document all four job statuses and their meanings.

### D. Results structure

Document the `findings` array and the structure of an individual finding.

Include an example with multiple findings and an example with no findings.

### E. Error structure

Document the error object, including its behavior when no error exists.

Include an example of a failed job response.

### F. Privacy requirements

Explain how the output contract prevents the exposure of:

- Original submitted content.
- Base64-encoded content.
- Detected PII values.
- Internal fingerprints.
- Credentials and secrets.

## Completion criteria

Your work is complete when:

- [ ] The submission response is documented.
- [ ] The job retrieval response is documented.
- [ ] All four job statuses are defined.
- [ ] The results structure is documented.
- [ ] The error structure is documented.
- [ ] All response examples use the same required top-level structure where applicable.
- [ ] No response exposes detected PII values or other internal information.
- [ ] The document is consistent with the DB Service and Scanner Service contracts.

## Next lesson

In the next lesson, you will identify the possible errors PIISI can encounter and determine how those errors should be represented in HTTP responses.

| [← Previous: Lesson 01](01-defining-the-inputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-identifying-possible-errors.md) |
|:---------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------------:|
