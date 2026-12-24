| [← Previous: Lesson 01](01-db-service-inputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-possible-errors.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------:|

# Module 09: DB Service Design
## Lesson 02: DB Service Outputs

## Objective

Define the output contracts for each operation exposed by the DB Service.

By the end of this lesson, you should have documented the expected successful outputs, how operations communicate that a record was not found, and how job data is represented.

## 1. Create Job

The Create Job operation accepts a fingerprint and either creates a new job or identifies an existing job with the same fingerprint.

In both cases, the operation returns a job ID.

Example response:

```json
{
  "job_id": "job-12345"
}
```

The operation must handle concurrent requests safely. If two requests attempt to create a job with the same fingerprint, they must not result in two separate jobs.

The fingerprint must never be included in the response.

## 2. Find by Fingerprint

The Find by Fingerprint operation accepts a fingerprint and looks for an existing job.

If a matching job is found, the operation returns only its job ID.

Example response:

```json
{
  "job_id": "job-12345"
}
```

This operation must not return the job status, scan results, error information, or any other job details.

If no matching job exists, this is a normal search outcome, not an application error. You must decide how the operation represents this outcome. For example, you could use a successful response with no matching result, or a distinct not-found response.

Whichever approach you choose, callers must be able to distinguish a missing match from an actual operation failure.

## 3. Get Job

The Get Job operation accepts a job ID and returns the complete job information required by the calling service.

The response must have the same structure regardless of the job's status.

Example response:

```json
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
      },
      {
        "type": "passport_number",
        "location": {
          "line_number": 4,
          "start_index": 45,
          "end_index": 57
        }
      }
    ]
  },
  "error": {}
}
```

### Results

The `results` property must always be present and must always contain a `findings` array.

Each finding contains only:

| Property               | Description                                                               |
|------------------------|---------------------------------------------------------------------------|
| `type`                 | The category of PII detected, such as `national_id` or `passport_number`. |
| `location.line_number` | The line number where the finding occurs.                                 |
| `location.start_index` | The starting index of the finding within that line.                       |
| `location.end_index`   | The ending index of the finding within that line.                         |

The finding must not contain the detected PII value or any other representation of it.

You must also decide and document whether indexes are zero-based or one-based, and whether `end_index` is inclusive or exclusive. The convention must be consistent across all findings.

When no PII is detected, the response must still contain the `results` object with an empty findings array:

```json
{
  "findings": []
}
```

### Error

The `error` property must always be present.

When the job has no error, it must be an empty object:

```json
{}
```

When a job has failed, the property contains the error information associated with that job.

The detailed error structure will be addressed in the next lesson.

### Job Status

The `status` property represents the current state of the job. The supported values are:

- `pending`
- `processing`
- `completed`
- `failed`

The response structure must not change depending on which status is returned.

For example, a pending job must still include `results` and `error`, even when no findings or error information are available yet.

## 4. Update Job

The Update Job operation accepts a job ID and a new status, with optional error and results information.

The successful response contract has not yet been finalized.

Consider whether the operation should return a minimal acknowledgement:

```json
{
  "success": true
}
```

Or return the updated job representation.

Choose one approach and document why it is appropriate for an internal service operation.

The operation must not expose the fingerprint or any detected PII values.

## 5. Exercise: Document DB Service Outputs

Create the following file:

```text
design/
└── outputs.md
```

Document the output contract for all four DB Service operations.

Your document must include:

1. **Create Job**
   - The response when a new job is created.
   - The response when a matching fingerprint already exists.

2. **Find by Fingerprint**
   - The response when a matching job is found.
   - How the absence of a matching job is represented.
   - Confirmation that no other job information is returned.

3. **Get Job**
   - The complete job response structure.
   - The representation of results when findings exist.
   - The representation of results when no findings exist.
   - The representation of errors when no error exists.
   - The representation of errors when a job has failed.
   - The location index convention, including the meaning of `start_index` and `end_index`.
   - Confirmation that detected PII values are never included.

4. **Update Job**
   - The successful response structure.
   - An explanation of why you selected that response.

Your definitions must be consistent across all operations.

Do not implement the DB Service or select a database technology as part of this exercise.

## Completion Criteria

This lesson is complete when:

- All four operations have documented output contracts.
- Find by Fingerprint returns only a job ID when a match exists.
- Get Job always returns `job_id`, `status`, `results`, and `error`.
- The results object always contains a findings array.
- Findings contain the PII type and its line number and indexes, but never the detected value.
- The error property is always present.
- The Update Job response has been explicitly defined.
- The document contains no ambiguity about how callers interpret the responses.

| [← Previous: Lesson 01](01-db-service-inputs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-possible-errors.md) |
|:-------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------:|
