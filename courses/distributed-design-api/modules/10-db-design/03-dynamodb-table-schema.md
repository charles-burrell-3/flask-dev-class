| [← Previous: Lesson 02](02-dynamodb-table-concepts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-review.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 10: Module 10 Overview — DB Design
## Lesson 03: DynamoDB Table Schema

## Learning Objectives

By the end of this lesson, you should be able to:

- Translate application access patterns into a DynamoDB table design.
- Select an appropriate primary key structure.
- Identify the attributes required to represent a job.
- Determine whether secondary indexes are necessary.
- Explain how conditional writes and transactions can support atomic operations.
- Design a table that supports the DB Service contract from Module 09.
- Document the tradeoffs associated with a proposed schema.

## 1. From Access Patterns to Table Design

In the previous lesson, you identified the access patterns required by the DB Service.

Those access patterns are the starting point for designing a DynamoDB table.

A database schema should not be designed simply by converting every application object into a collection of attributes. Instead, consider how the application will retrieve and modify its data.

The PII detection application has four DB Service operations:

| Operation           | Access pattern                                                               |
|---------------------|------------------------------------------------------------------------------|
| Create job          | Determine whether a fingerprint already exists; create a job if it does not. |
| Find by fingerprint | Locate a job using its fingerprint.                                          |
| Get job             | Retrieve a job using its `job_id`.                                           |
| Update job          | Locate and modify a job using its `job_id`.                                  |

The design must support all four operations without changing the DB Service interface.

A design that makes one operation efficient but requires expensive table scans for another is not necessarily a good design.

## 2. Selecting a Primary Key

The primary key determines how items are uniquely identified and accessed.

For this application, two important attributes are already part of the logical job record:

- `job_id`: identifies a job.
- `fingerprint`: identifies previously submitted content for duplicate detection.

Both are important, but they serve different purposes.

The DB Service must retrieve jobs by `job_id`, while also locating existing jobs by `fingerprint`.

A primary key based on `job_id` provides direct access to a job. However, it does not automatically provide efficient access by fingerprint.

There are several possible approaches.

### Option A: Primary key based on job ID

A table can use `job_id` as its partition key.

This makes retrieving and updating a job straightforward.

However, finding a job by fingerprint requires another access mechanism. A secondary index might provide that mechanism.

The important limitation is that a Global Secondary Index does not enforce uniqueness. Two items can have the same indexed fingerprint.

Consequently, a GSI alone does not satisfy the application's requirement to prevent concurrent duplicate jobs.

### Option B: Primary key based on fingerprint

A table could instead use `fingerprint` as its partition key.

This makes it possible to locate an existing fingerprint directly.

However, the DB Service must also retrieve jobs by `job_id`. A design based only on fingerprint would need another access mechanism for that operation.

It must also account for the requirement that fingerprints remain internal and are never returned to clients.

### Option C: Multiple item types in one table

DynamoDB permits a table to contain different types of items.

For example, a table could contain:

- Job records.
- Records that associate fingerprints with job IDs.

These records can use different key values while sharing the same table.

This approach can support multiple access patterns without requiring a separate table for every logical entity.

It also provides a way to coordinate related writes using DynamoDB transactions.

You will evaluate these approaches in the exercise rather than assume that one is automatically the best choice.

## 3. Representing Job Attributes

The logical job record was defined in Module 09.

The DynamoDB design must preserve its meaning and support the existing DB Service responses.

The following attributes are required by the logical model:

| Attribute     | Purpose                                    | Considerations                                                 |
|---------------|--------------------------------------------|----------------------------------------------------------------|
| `job_id`      | Identifies the job.                        | Must be available for retrieval and updates.                   |
| `fingerprint` | Supports duplicate detection.              | Internal metadata; never exposed through the API.              |
| `status`      | Represents the job lifecycle.              | Values are `pending`, `processing`, `completed`, and `failed`. |
| `created_at`  | Records when the job was created.          | Should use a consistent representation.                        |
| `updated_at`  | Records the most recent update.            | Must change when the job is updated.                           |
| `results`     | Contains scan findings.                    | Must retain the established results structure.                 |
| `error`       | Contains job-processing error information. | Must always be represented; use `{}` when there is no error.   |

The physical DynamoDB representation does not have to use exactly the same structure as the logical API representation. However, the DB Service must translate between them without changing the API contract.

### Results representation

The `results` attribute must preserve the established structure:

```json
{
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
}
```

The example illustrates the structure only. It must never contain the detected PII value.

The design must also document the indexing convention used for `line_number`, `start_index`, and `end_index`. Do not assume whether indexes are zero-based or one-based, or whether the end index is inclusive or exclusive.

### Error representation

The `error` attribute is part of the job representation, not the mechanism used to report failures of DB Service operations.

For a job without an error, the logical representation remains:

```json
{
  "error": {}
}
```

The DynamoDB schema must allow the DB Service to produce this consistent response.

## 4. Supporting Atomic Duplicate Detection

Duplicate detection is one of the most important requirements in this design.

The Create job operation must:

1. Check whether a fingerprint already exists.
2. Return the existing `job_id` if it does.
3. Otherwise create a new job and return its new `job_id`.

A simple sequence of reading the database and then writing a new item is not sufficient.

Consider two submissions containing identical content arriving at approximately the same time.

Both requests could perform the lookup before either request creates its job. Both could conclude that the fingerprint is new and create separate jobs.

This is a race condition.

### Conditional writes

DynamoDB supports conditional writes.

A conditional write allows an operation to succeed only when a specified condition is satisfied.

For example, an item can be created only if the relevant key does not already exist.

This prevents an individual conditional creation from overwriting an existing item that uses the same key.

However, a conditional write on one item does not automatically make a sequence of writes to multiple items atomic.

### Transactions

DynamoDB transactions allow multiple related operations to be performed as a single atomic unit.

A transaction either succeeds as a whole or fails as a whole.

This can be used to coordinate the creation of a job record and the record used to associate a fingerprint with that job.

A suitable design must ensure that:

- Only one request can successfully claim a particular fingerprint.
- The job record and fingerprint association cannot be left partially created.
- A competing request can identify that the fingerprint has already been claimed.
- The DB Service can return the existing job ID to the competing request.
- A failed transaction does not leave an incomplete job.

This is a critical distinction: a secondary index can make a lookup efficient, but it does not provide the uniqueness guarantee required here.

Your design must explain how it achieves atomicity, not simply state that it checks for duplicates before creating a job.

## 5. Updating Jobs

The Update job operation accepts:

- A required `job_id`.
- A required new `status`.
- An optional `results`.
- An optional `error`.

The DB Service must locate the correct job and update its attributes.

An important requirement from Module 09 is that omitted optional fields must not unintentionally clear existing values.

For example, a status-only update must not erase previously stored results or error information simply because those fields were omitted from the request.

Your design should explain how updates distinguish between:

- An attribute that should be updated.
- An attribute that should remain unchanged.
- An attribute that should explicitly be set to an empty value.

This distinction is particularly important for the `results` and `error` attributes.

The DB Service must also update `updated_at` when a job is modified.

## 6. Consistency and Index Considerations

DynamoDB offers different consistency options depending on how an item is accessed.

A strongly consistent read returns the most up-to-date data available for the requested item, subject to DynamoDB's documented consistency guarantees.

Eventually consistent reads may return data that has not yet incorporated a recent write.

Global Secondary Indexes support eventually consistent reads only. They do not support strongly consistent reads.

This matters when choosing how the application retrieves a job.

For example, after a Scanner updates a job, a client may poll the API expecting to see the latest status.

Your design should identify which operations need to observe recent updates and explain the consistency behavior of the chosen access path.

Do not assume that every lookup mechanism provides the same consistency guarantees.

## 7. Privacy and Data Protection

The table schema must preserve the privacy requirements established earlier in the course.

The database must never persist:

- Original submitted text.
- The Base64 representation of submitted text.
- Detected PII values.
- API keys, credentials, or secrets.

The database may store the internal fingerprint required for duplicate detection, but it must never be returned through the DB Service API to clients.

Findings must contain only:

- `type`
- `location`

The database must not include a `value` attribute containing detected PII.

Your schema documentation should explicitly identify the attributes that contain sensitive or internal application metadata and explain how they are protected from unintended exposure.

## 8. Exercise: Design the DynamoDB Table

Design a DynamoDB table that supports the four DB Service operations established in Module 09.

You are responsible for selecting the primary key structure and determining whether secondary indexes or multiple item types are necessary.

Your design must address the following requirements.

### A. Table definition

Document:

- Proposed table name.
- Primary key structure.
- Partition key attribute and data type.
- Sort key attribute and data type, if applicable.
- Whether the table uses multiple item types.

Explain why you selected this key structure.

### B. Attribute definitions

Document every attribute used by your design.

For each attribute, include:

- Attribute name.
- DynamoDB data type.
- Purpose.
- Whether it is required or optional.
- Whether it is internal application metadata.

Include the logical job attributes defined in Module 09. If your physical representation differs, explain how the DB Service will translate it.

### C. Secondary indexes

Identify any Global Secondary Indexes or Local Secondary Indexes required by your design.

For each index, document:

- Index name.
- Partition key.
- Sort key, if applicable.
- The access pattern it supports.
- Why the primary table key alone is insufficient.

If your design does not require a secondary index, explain why.

### D. Operation mapping

Create a table mapping each DB Service operation to its DynamoDB access strategy.

Include:

| DB Service operation | Lookup attributes | DynamoDB operation or strategy | Expected outcome                       |
|----------------------|-------------------|--------------------------------|----------------------------------------|
| Create job           | To be determined  | To be determined               | Existing or new `job_id`               |
| Find by fingerprint  | To be determined  | To be determined               | Matching `job_id` or no match          |
| Get job              | To be determined  | To be determined               | Complete job record                    |
| Update job           | To be determined  | To be determined               | Updated job record or operation result |

Explain how each operation is supported without relying on a full-table Scan as its normal lookup mechanism.

### E. Duplicate detection and concurrency

Describe how your design prevents two concurrent submissions with the same fingerprint from creating separate jobs.

Your explanation must address:

1. How the fingerprint is claimed.
2. How the design prevents a competing request from claiming the same fingerprint.
3. How the job record and fingerprint association are kept consistent.
4. How the DB Service obtains the existing `job_id` when another request has already claimed the fingerprint.
5. What happens when a transaction fails.

Identify the DynamoDB conditional-write and transaction capabilities relevant to your approach.

### F. Update behavior

Explain how the DB Service updates a job while preserving optional attributes that were omitted from the request.

Include the behavior for:

- Status-only updates.
- Updates that include results.
- Updates that include error information.
- Updates that explicitly set results or error to empty values.

### G. Design tradeoffs

Document at least three tradeoffs associated with your design.

Consider:

- Read efficiency.
- Write efficiency.
- Index maintenance.
- Storage overhead.
- Consistency.
- Transaction complexity.
- Future changes to access patterns.

## 9. Submission Requirements

Submit a Markdown design document containing all sections A through G.

Your submission must be detailed enough that another developer could understand how the DB Service will use the table without needing to infer the key structure or access strategies.

Do not implement the DB Service or provision AWS resources in this lesson.

Do not include actual submitted text, detected PII values, or secrets in your design examples.

## 10. Completion Criteria

This lesson is complete when:

- A DynamoDB table structure has been proposed.
- The primary key structure is documented and justified.
- All required job attributes are represented.
- Secondary indexes are documented and tied to access patterns.
- All four DB Service operations have a defined data-access strategy.
- Duplicate fingerprint detection is addressed with an atomic approach.
- Update behavior preserves omitted optional attributes.
- Privacy requirements are reflected in the schema.
- Design tradeoffs are documented.

## Next Lesson

**Lesson 04: Module Review**

You will review the DynamoDB concepts and table design decisions, verify that your design supports the DB Service contract, and complete the module's Git workflow.

| [← Previous: Lesson 02](02-dynamodb-table-concepts.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-review.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
