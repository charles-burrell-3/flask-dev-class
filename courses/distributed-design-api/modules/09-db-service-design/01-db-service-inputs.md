| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-db-service-outputs.md) |
|:----------------------------------|:------------------------------------------------:|----------------------------------------------:|

# Module 09: DB Service Design
## Lesson 01: DB Service Inputs

## 1. Introduction

The DB Service provides a controlled interface to the application's persistent data.

In the previous module, four operations were identified:

1. Create job
2. Find by fingerprint
3. Get job
4. Update job

In this lesson, you will define the inputs accepted by each operation.

For each operation, you must identify:

- The fields required.
- The fields that are optional.
- The data type of each field.
- Any validation requirements.
- Any relationships between fields.

The objective is to produce an unambiguous input contract that can later be represented in OpenAPI.

## 2. Design Principles

Before defining the individual operations, consider the following principles.

### 2.1 Explicit Inputs

Each operation should accept only the information it needs to perform its responsibility.

Avoid passing entire job records when an operation only requires a job ID.

### 2.2 Required and Optional Fields

Required fields must be supplied by the caller.

Optional fields may be omitted when they are not applicable.

Do not make a field optional simply because it might be empty in some circumstances. Consider whether the operation requires the caller to explicitly provide that field.

### 2.3 Validation

The DB Service must validate incoming requests.

Validation should cover:

- Required fields.
- Data types.
- Valid field values.
- Constraints between related fields.
- Whether referenced records exist.

The DB Service should not blindly trust callers, even when those callers are internal application components.

## 3. Create Job

The `Create job` operation creates a new job record.

It must also prevent multiple jobs from being created for the same fingerprint.

The fingerprint is calculated by PIISI and supplied to DB Service. It is internal application metadata and must never be exposed to clients or sent to the Scanner.

### 3.1 Proposed Input

| Field         | Type   | Required | Description                                          |
|---------------|--------|----------|------------------------------------------------------|
| `fingerprint` | string | Yes      | Unique fingerprint identifying the submitted content |

The operation should use the fingerprint to determine whether a job already exists.

If a matching job exists, the operation should identify the existing job rather than create another one.

If no matching job exists, it should create a new job record.

### 3.2 Design Considerations

Consider the following questions:

- Should the fingerprint have a defined format or length?
- How should the DB Service handle an empty fingerprint?
- How should concurrent requests with the same fingerprint be handled?
- Should the DB Service enforce uniqueness at the persistence layer?
- What happens if two requests attempt to create a job for the same fingerprint simultaneously?

The design must prevent concurrent requests from creating multiple jobs for the same fingerprint.

## 4. Find by Fingerprint

The `Find by fingerprint` operation determines whether a job exists for a given fingerprint.

This operation is used by PIISI to identify previously submitted content.

### 4.1 Proposed Input

| Field         | Type   | Required | Description               |
|---------------|--------|----------|---------------------------|
| `fingerprint` | string | Yes      | Fingerprint to search for |

The operation must return only the matching job ID when a job is found.

It must not return:

- Job status.
- Scan results.
- Error information.
- The fingerprint itself.
- Any submitted or detected content.

Retrieving job details is the responsibility of the separate `Get job` operation.

### 4.2 Design Considerations

Consider:

- How should an empty fingerprint be handled?
- Should the fingerprint format be validated consistently with `Create job`?
- How should the operation distinguish between a valid search with no match and an invalid request?

## 5. Get Job

The `Get job` operation retrieves the details of an existing job.

It is used by PIISI to provide job information to the client and by other internal components when job details are required.

### 5.1 Proposed Input

| Field    | Type   | Required | Description                              |
|----------|--------|----------|------------------------------------------|
| `job_id` | string | Yes      | Unique identifier of the job to retrieve |

The job ID is the only input required.

The operation must retrieve the job's current status, results, and error information.

### 5.2 Design Considerations

Consider:

- What format should a job ID use?
- Should the DB Service validate the job ID format before querying the database?
- How should a missing job be represented?
- Should the operation accept any additional filtering parameters?

Avoid adding parameters unless they are required by an identified application need.

## 6. Update Job

The `Update job` operation updates an existing job record.

This operation is used by the Scanner to record processing progress and outcomes.

There must be one update operation. Do not introduce a separate operation for storing scan results.

### 6.1 Proposed Input

| Field     | Type   | Required | Description                               |
|-----------|--------|----------|-------------------------------------------|
| `job_id`  | string | Yes      | Identifier of the job to update           |
| `status`  | string | Yes      | New job status                            |
| `error`   | object | No       | Error information associated with the job |
| `results` | object | No       | Scan results associated with the job      |

The supported job statuses are:

- `pending`
- `processing`
- `completed`
- `failed`

The `error` and `results` fields are optional because they may not be relevant to every status transition.

### 6.2 Results Structure

When results are supplied, they must follow the established results structure.

```json
{
  "findings": [
    {
      "type": "national_id",
      "location": {
        "start": 10,
        "end": 20
      }
    }
  ]
}
```

The findings list must contain only the detection type and location.

Detected PII values must never be stored or returned.

An empty findings list is valid.

### 6.3 Error Structure

When error information is supplied, it must be represented as an object.

The detailed structure will be defined in the next lesson.

When no error exists, the job's error field must still be present in the stored job representation as an empty object.

### 6.4 Design Considerations

Consider:

- What happens if the job ID does not exist?
- What happens if an unsupported status is supplied?
- Should results be accepted for every status?
- Should error information be accepted for every status?
- What should happen when optional fields are omitted?
- Should the operation permit a transition from `completed` back to `processing`?
- How should repeated updates be handled?

The API contract must make the behavior of omitted optional fields explicit.

In particular, omitting `results` or `error` must not accidentally clear existing information unless that behavior is explicitly intended.

## 7. Input Contract Summary

The following table summarizes the proposed inputs.

| Operation           | Required Inputs    | Optional Inputs    |
|---------------------|--------------------|--------------------|
| Create job          | `fingerprint`      | None               |
| Find by fingerprint | `fingerprint`      | None               |
| Get job             | `job_id`           | None               |
| Update job          | `job_id`, `status` | `error`, `results` |

These definitions are the starting point for the input contract. You must resolve the outstanding design considerations before treating the contract as final.

## 8. Exercise: Document DB Service Inputs

Create the following file:

```text
modules/09-db-service-design/
└── design/
    └── inputs.md
```

Use the following structure:

```markdown
# DB Service Inputs

## 1. Create Job

<!--
Document:
- Input fields.
- Data types.
- Required and optional fields.
- Validation requirements.
- Duplicate fingerprint behavior.
- Concurrent creation behavior.
-->

## 2. Find by Fingerprint

<!--
Document:
- Input fields.
- Data types.
- Required and optional fields.
- Validation requirements.
- Behavior when no matching job exists.
-->

## 3. Get Job

<!--
Document:
- Input fields.
- Data types.
- Required and optional fields.
- Validation requirements.
- Behavior when the job does not exist.
-->

## 4. Update Job

<!--
Document:
- Input fields.
- Data types.
- Required and optional fields.
- Valid status values.
- Results structure.
- Error structure requirements.
- Behavior when optional fields are omitted.
- Valid status transitions.
-->

## 5. Validation Rules

<!--
Summarize common validation rules and any rules specific to individual operations.
-->

## 6. Outstanding Design Decisions

<!--
List any unresolved questions that must be addressed before the API contract is finalized.
-->
```

### Submission Requirements

Your document must:

1. Define the input contract for all four operations.
2. Identify the data type and required status of every field.
3. Define validation requirements.
4. Address duplicate fingerprint handling.
5. Address concurrent job creation.
6. Define the behavior of optional fields in `Update job`.
7. Preserve the application's privacy requirements.
8. Record any unresolved design decisions.

Do not write implementation code or select a database technology.

## 9. Lesson Completion Criteria

- [ ] Inputs for all four operations are documented.
- [ ] Required and optional fields are clearly identified.
- [ ] Data types and validation requirements are specified.
- [ ] Duplicate fingerprint handling is addressed.
- [ ] Concurrent creation behavior is addressed.
- [ ] Job status values are defined.
- [ ] Optional update-field behavior is documented.
- [ ] Privacy requirements are preserved.
- [ ] Outstanding design decisions are recorded.

## 10. Next Lesson

The next lesson is **Lesson 02: Outputs**.

You will define the successful response structures for each DB Service operation, including how existing jobs, missing jobs, job status, scan results, and error information are represented.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-db-service-outputs.md) |
|:----------------------------------|:------------------------------------------------:|----------------------------------------------:|
