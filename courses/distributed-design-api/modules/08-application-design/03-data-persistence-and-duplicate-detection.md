| [← Previous: Lesson 02](02-asynchronous-processing-and-job-management.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-logging-and-operational-considerations.md) |
|:--------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------------:|

# Module 08: Application High-Level Design
## Lesson 03: Data Persistence and Duplicate Detection

**Filename:** `03-data-persistence-and-duplicate-detection.md`

## 1. Introduction

The previous lesson established how scan jobs are created, processed asynchronously, and retrieved through client polling.

This lesson focuses on how the application stores job information and scan results, and how it identifies duplicate submissions without retaining the original submitted content.

The application must persist enough information to:

- Track the lifecycle of each scan job.
- Retrieve job status and results.
- Identify previously submitted content.
- Prevent concurrent requests from creating duplicate jobs.
- Record errors when processing fails.

At the same time, the application must not store the original submitted text or its Base64 representation.

The application must also never expose detected PII values. Scan results will identify the types of PII detected and their locations within the submitted content, but will not contain the detected values themselves.

A key design consideration is that the content fingerprint is an internal mechanism used by the PII Service Interface (PIISI) and DB Service. It is not required by the Scanner and must not be included in queue messages.

## 2. Learning objectives

By the end of this lesson, you should be able to:

- Define a persistence model for scan jobs.
- Identify the relationship between jobs and scan results.
- Explain how content fingerprints support duplicate detection.
- Compare hashing approaches for generating fingerprints.
- Identify privacy risks associated with fingerprint storage.
- Explain how database constraints prevent duplicate jobs.
- Define how job status, results, and errors are updated consistently.
- Consider data retention and deletion requirements.

## 3. What information needs to be persisted?

The database must store the information required to manage jobs and return their results.

It must not store the original submitted content or detected PII values.

The logical job record contains all information needed to represent the current state and outcome of a scan job, including its results and any error information.

A proposed logical data model contains:

- Job identifier.
- Content fingerprint.
- Job status.
- Creation and update timestamps.
- Scan results.
- Error information.

These fields may be implemented as database columns, structured documents, or references to separately stored records. The logical job record must nevertheless provide a complete representation of the job.

### 3.1 Job record

The job record represents a submitted scan request.

A proposed job record contains:

| Field         | Purpose                                                     |
|---------------|-------------------------------------------------------------|
| `job_id`      | Unique identifier for the job.                              |
| `fingerprint` | Internal identifier used for duplicate detection.           |
| `status`      | Current job status.                                         |
| `created_at`  | Time the job was created.                                   |
| `updated_at`  | Time the job was last updated.                              |
| `results`     | Scan results, containing a findings list.                   |
| `error`       | Error information, or an empty object when no error exists. |

Both `results` and `error` are part of the job record. They must always be available when retrieving a job.

The results object must always contain a `findings` list. When no findings are available, this list is empty.

The error object must be empty when no error has occurred.

The fingerprint is stored for internal duplicate detection. It must not be exposed through the client-facing API or included in Scanner queue messages.

The job record must not contain:

- Original submitted text.
- Base64-encoded submitted text.
- Detected PII values.
- Unnecessary copies of sensitive information.
- The full queue message payload.

### 3.2 Scan results

Scan results represent the findings produced by the Scanner.

The results must identify the type of PII detected and its location within the submitted content.

They must never contain the detected value.

A logical results structure could look like this:

```json
{
  "findings": [
    {
      "type": "national_id",
      "location": {
        "start": 10,
        "end": 20
      }
    },
    {
      "type": "passport_number",
      "location": {
        "start": 45,
        "end": 57
      }
    }
  ]
}
```

The fields in this example are illustrative. The exact finding schema will be defined when the API and implementation contracts are developed.

The results object belongs to the job record and is associated with that job through its `job_id`.

The physical persistence implementation may store results:

- Directly within the job record as a structured object.
- In a separate results table or collection, referenced by the job record.

Either approach is acceptable, provided that `Get job` returns the complete logical job representation, including results.

The application must not store or return detected PII values, even temporarily as part of a persisted result.

The application should also avoid storing information that is unnecessary to report the findings.

## 4. Defining the relationship between jobs and results

Each job represents one scan operation.

A job may have zero or more findings.

The logical relationship is:

```text
Job
 |
 +---- Job ID
 |
 +---- Status
 |
 +---- Fingerprint
 |
 +---- Results
 |       |
 |       +---- Findings
 |               |
 |               +---- Finding 1
 |               |       |
 |               |       +---- Type
 |               |       +---- Location
 |               |
 |               +---- Finding 2
 |               |       |
 |               |       +---- Type
 |               |       +---- Location
 |               |
 |               +---- Finding N
 |
 +---- Error
```

A job that is pending or processing will not yet have scan findings.

A completed job may contain findings or an empty findings list.

A failed job may contain an empty findings list and an error describing the failure.

The persistence model must support all these states.

### 4.1 Consistent result and error structures

The client-facing polling response must always include both `results` and `error`.

The database representation must support this requirement.

For example, a newly created job could be represented as:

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

A completed job with no findings:

```json
{
  "job_id": "job-12345",
  "status": "completed",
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

The following rules apply:

- `results` must always be present.
- `results.findings` must always be a list.
- If no findings are available, the list must be empty.
- Findings must contain only PII type and location metadata.
- Detected PII values must never be included.
- `error` must always be present.
- If no error exists, the error object must be empty.
- A completed job must not be visible before its results have been persisted.

The PIISI should return the same response structure for pending, processing, completed, and failed jobs.

The DB Service's `Get job` operation must return enough information for the PIISI to construct this response.

## 5. Content fingerprints and duplicate detection

The application must avoid scanning identical submitted content repeatedly.

However, it must achieve this without storing the original text.

A content fingerprint provides a way to identify content without storing the content itself.

The PIISI calculates a fingerprint from the submitted text and uses it when communicating with the DB Service.

The general workflow is:

1. The client submits Base64-encoded content.
2. The PIISI decodes the content.
3. The PIISI calculates a fingerprint from the decoded content.
4. The PIISI asks the DB Service to find an existing job using that fingerprint.
5. If a matching job exists, the DB Service returns its `job_id`.
6. If no matching job exists, the PIISI creates a new job.
7. The PIISI publishes the scan message without including the fingerprint.

The Scanner never needs to know how duplicate detection works.

### 5.1 Hashing approaches

A common way to generate a fingerprint is to use a cryptographic hash function.

For example, SHA-256 produces a fixed-length digest from input data.

Conceptually:

```text
submitted content
       |
       v
   SHA-256
       |
       v
content fingerprint
```

A conventional hash is deterministic: identical input produces the same output.

This makes it useful for identifying repeated submissions.

However, there is an important privacy consideration.

A hash does not automatically make data anonymous.

If an attacker can guess the original content, they may calculate its hash and compare it with stored fingerprints.

This is particularly concerning when the input has a limited or predictable range of possible values.

### 5.2 Keyed hashing

One alternative is to use a keyed hash function, such as HMAC-SHA-256.

A keyed hash requires a secret key in addition to the input content.

Conceptually:

```text
submitted content
       |
       +------ secret key
       |
       v
    HMAC-SHA-256
       |
       v
content fingerprint
```

An attacker who obtains the stored fingerprints but does not have access to the secret key cannot independently calculate matching fingerprints as easily.

However, this introduces additional requirements:

- The key must be stored securely.
- Access to the key must be restricted.
- Key rotation must be considered.
- The application must retain the ability to identify previously submitted content across key changes, or explicitly define how deduplication behaves after rotation.

Neither conventional hashing nor keyed hashing makes the fingerprint harmless. It should still be treated as sensitive internal metadata.

### 5.3 Content normalization

The application must also decide whether two submissions should be considered identical when their textual representations differ.

For example:

```text
Example Text
example text
```

Should these be treated as identical?

Similarly, consider:

- Leading or trailing whitespace.
- Different line endings.
- Unicode normalization.
- Different character encodings.

If the application normalizes content before generating its fingerprint, it must define exactly which transformations are applied.

Normalization can introduce risks of its own. Two distinct documents could become identical after normalization if the rules are too aggressive.

The normalization process must therefore be deliberate, documented, and consistent.

For the initial design, do not assume that text should be lowercased, whitespace removed, or otherwise transformed. Record the intended behavior as an explicit design decision.

## 6. Database constraints and concurrent requests

As established in the previous lesson, a lookup followed by a create operation is not sufficient to guarantee that only one job is created.

Consider two requests containing identical content.

Both requests calculate the same fingerprint and perform a lookup at approximately the same time.

Both may find that no matching job exists.

If the application simply creates a job after the lookup, two records could be created.

The DB Service must prevent this.

### 6.1 Uniqueness enforcement

The database should enforce uniqueness for the fingerprint within the defined deduplication scope.

For example, a unique constraint could be applied to the fingerprint field.

The DB Service should provide an operation that handles the creation attempt atomically.

The expected behavior is:

- If no matching job exists, create a job and return its identifier.
- If a matching job already exists, return the existing job identifier.
- If another request creates the job concurrently, return the identifier of the job that won the creation race.

The PIISI must not publish a new scan message when it receives an existing job identifier.

The database constraint is the final protection against concurrent duplicate creation. Application-level checks alone are not sufficient.

### 6.2 Deduplication scope

The application must also define how long a fingerprint remains eligible for duplicate detection.

Possible policies include:

- Deduplicate for as long as the job record exists.
- Deduplicate for a fixed retention period.
- Retain fingerprints separately from job records for a defined period.

This is an important distinction because job retention and deduplication retention do not necessarily need to be the same.

For example, the application may delete scan results after a defined period but retain fingerprints for longer to avoid rescanning the same content.

The privacy implications of retaining fingerprints must be considered before selecting this approach.

## 7. DB Service operations

The DB Service provides the only application-level interface to persistent storage.

Its operations must support the workflows established in the previous lessons.

The proposed operations are:

| Operation           | Input                                                  | Expected behavior                                                                        |
|---------------------|--------------------------------------------------------|------------------------------------------------------------------------------------------|
| Create job          | Fingerprint                                            | Atomically create a job or return the existing job ID if the fingerprint already exists. |
| Find by fingerprint | Fingerprint                                            | Return only the matching `job_id`, or indicate that no match exists.                     |
| Get job             | `job_id`                                               | Return job details, status, results, and error.                                          |
| Update job          | `job_id`, new status, optional error, optional results | Update the job status and any supplied error or results as one logical operation.        |

### 7.1 Find by fingerprint

This operation is strictly for internal duplicate detection.

It must return only the matching `job_id`.

It must not return:

- Job status.
- Scan results.
- Error information.
- Original submitted content.
- Base64-encoded content.

The PIISI can use the returned identifier to respond to the client.

### 7.2 Get job

This operation retrieves the information required by the polling workflow.

It returns:

- `job_id`
- `status`
- `results`
- `error`

Both `results` and `error` must always be present.

If there are no findings, the results object contains an empty findings list.

If there is no error, the error object is empty.

The DB Service must never return the fingerprint through this operation.

The results must never contain detected PII values.

### 7.3 Update job

There is one operation for updating a job.

It accepts:

- Required `job_id`.
- Required new `status`.
- Optional `error`.
- Optional `results`.

The operation must update the job status and any supplied information consistently.

For example, when the Scanner completes a successful scan, it should submit the completed status and scan results in the same update.

The results supplied by the Scanner must contain only finding types and location metadata. The DB Service must not persist detected PII values.

There must not be a separate operation for storing scan results.

When a job is marked failed, the Scanner should provide the relevant error information.

When no error or results are supplied, the persisted representation must still support the consistent polling response contract.

The DB Service must validate state transitions and ensure that stale updates do not overwrite a completed job.

## 8. Data retention and deletion

The application stores sensitive information even though it does not retain the original submitted text or detected PII values.

Finding metadata may reveal information about the presence and location of PII in submitted content. Fingerprints may also reveal information about submitted content under certain circumstances.

The application must therefore define retention policies for:

- Job records.
- Scan results.
- Error information.
- Content fingerprints.
- Any temporary content held for asynchronous processing.

These retention periods may differ.

For example, scan results may need to be deleted before the associated fingerprint is removed.

However, retaining a fingerprint after deleting the results still has privacy implications.

The design should consider:

- How long clients need to retrieve results.
- Whether results can be deleted independently of job records.
- Whether fingerprints need to remain available for deduplication.
- How expired records are identified and removed.
- Whether deletion must propagate to backups or replicas.
- How temporary queue messages and protected content references expire.

Do not assume that deleting the original job record automatically removes every copy of associated data.

The final retention policy should be based on the application's operational and privacy requirements.

## 9. Exercise: Design the persistence model

Create the following file:

```text
modules/08-application-high-level-design/
└── design/
    └── data-persistence-and-duplicate-detection.md
```

Use the following structure as your starting point.

```markdown
# Data Persistence and Duplicate Detection

## 1. Job Data Model

<!--
Define the logical structure of a job record.

Include:
- job_id
- fingerprint
- status
- created_at
- updated_at
- results
- error

Explain why the original submitted text and Base64 content are not stored.

Both results and error must be part of the logical job record.
-->

## 2. Scan Results Model

<!--
Define the structure of the results object.

Include:
- findings collection
- finding type
- location information

Detected PII values must never be included in scan results.

Explain whether results should be embedded in the job record or stored
separately with a reference from the job record. Justify your choice.

The logical job record must always expose results.findings as a list.
-->

## 3. Polling Response

<!--
Document the response returned by Get job.

The response must always contain:
- job_id
- status
- results
- error

The results object must always contain a findings list.
The error object must always be present.

Document the representation used when findings or errors are absent.

Ensure that no detected PII values are exposed.
-->

## 4. Fingerprint Generation

<!--
Describe how the PIISI generates a fingerprint.

Evaluate:
- Conventional cryptographic hashing.
- Keyed hashing such as HMAC.
- Privacy risks.
- Key management requirements.
-->

## 5. Content Normalization

<!--
Define whether content normalization is required before fingerprinting.

Consider:
- Case sensitivity.
- Whitespace.
- Line endings.
- Unicode normalization.
- Character encoding.

Explain the consequences of the chosen rules.
-->

## 6. Duplicate Detection

<!--
Document how Find by fingerprint works.

It must return only:
- The matching job_id; or
- An indication that no match exists.

Explain how the database prevents concurrent duplicate creation.

Document the deduplication scope and retention period.
-->

## 7. DB Service Contract

<!--
Document the following operations:

- Create job
- Find by fingerprint
- Get job
- Update job

Update job must accept:
- Required job_id.
- Required new status.
- Optional error.
- Optional results.

There must not be a separate Store results operation.

Ensure that scan results contain no detected PII values.
-->

## 8. Retention and Deletion

<!--
Define proposed retention requirements for:
- Job records.
- Scan results.
- Fingerprints.
- Error information.
- Temporary processing content.

Explain how deletion and retention interact.
-->

## 9. Open Questions

<!--
Record unresolved decisions that must be addressed before implementation.
-->
```

### Exercise requirements

Your design must:

1. Define the logical job record, including results and error.
2. Define the structure of the findings list.
3. Explain how scan results are associated with jobs.
4. Ensure findings contain no detected PII values.
5. Explain why the original content and Base64 representation are not persisted.
6. Define a consistent polling response containing `job_id`, `status`, `results`, and `error`.
7. Explain how empty findings and empty error objects are represented.
8. Compare conventional hashing with keyed hashing.
9. Identify privacy risks associated with storing fingerprints.
10. Define the content normalization rules or document why they remain undecided.
11. Explain how database-level uniqueness prevents duplicate jobs.
12. Define the behavior of `Find by fingerprint`.
13. Document the four DB Service operations.
14. Explain why the fingerprint is not included in Scanner messages.
15. Propose retention policies for jobs, results, fingerprints, and temporary content.

Do not select a specific database technology or implement database operations at this stage.

Your objective is to produce a logical data design that can later be translated into a concrete implementation.

## 10. Review questions

1. Why does the application need to persist job records?
2. Why should scan results be associated with a job identifier?
3. Why must the logical job record include both results and error?
4. What information should a finding contain?
5. Why must detected PII values never be included in scan results?
6. Why is storing a content fingerprint preferable to storing the original submitted content?
7. Why does a conventional cryptographic hash not guarantee anonymity?
8. What additional protection does keyed hashing provide?
9. What is content normalization, and why does it matter for duplicate detection?
10. Why is a database uniqueness constraint required?
11. What information should `Find by fingerprint` return?
12. Which operation retrieves results for client polling?
13. Why must `results` and `error` always be present in polling responses?
14. Why should job retention and fingerprint retention be considered separately?
15. Why must the fingerprint remain an internal PIISI/DB Service concern?

## 11. Completion criteria

This lesson is complete when:

- The logical job record includes status, fingerprint, results, and error.
- The scan results structure and relationship to jobs are defined.
- Findings contain only PII types and location metadata.
- No detected PII values are stored or exposed.
- The polling response contract is documented.
- Empty findings and error objects are represented consistently.
- Fingerprint generation and its privacy implications are evaluated.
- Content normalization requirements are documented.
- Duplicate creation and concurrent requests are addressed.
- DB Service operations are defined consistently with previous lessons.
- Retention and deletion requirements are documented.
- The design does not expose fingerprints to the Scanner or client.

## 12. Next lesson

In the next lesson, you will examine logging and operational considerations.

You will define what the application should log, how errors should be recorded, and how the distributed components can be monitored without exposing submitted content, detected PII values, or unnecessary personal information.

| [← Previous: Lesson 02](02-asynchronous-processing-and-job-management.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-logging-and-operational-considerations.md) |
|:--------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------------------:|
