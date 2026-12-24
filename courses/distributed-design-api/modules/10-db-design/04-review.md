| [← Previous: Lesson 03](03-dynamodb-table-schema.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-----------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 10: Module 10 Overview — DB Design
## Lesson 04: Review

**Filename:** `04-review.md`

## Purpose

In this lesson, you will review the DynamoDB concepts covered in this module and finalize your proposed database design for the PII detection application.

You have examined DynamoDB, learned how tables, items, attributes, keys, and indexes work, and developed a table schema based on the DB Service requirements established in Module 09.

The goal is to ensure that your proposed design supports the required operations, protects sensitive information, and explains the tradeoffs involved in your decisions.

This module is focused on database design. You are not expected to provision a DynamoDB table or implement the DB Service.

## Learning outcomes

By the end of this review, you should be able to:

- Explain why DynamoDB is appropriate for the application's persistence requirements.
- Describe how your table's primary key supports the required access patterns.
- Explain the purpose of any secondary indexes in your design.
- Demonstrate how the schema supports all four DB Service operations.
- Explain how duplicate submissions are handled safely, including concurrent requests.
- Identify how the design protects sensitive information.
- Document the tradeoffs and limitations of your proposed schema.

## 1. Review your DynamoDB design

Review the table schema you developed in Lesson 03.

Confirm that your design documents the following:

| Design element    | Review questions                                                              |
|-------------------|-------------------------------------------------------------------------------|
| Table             | Is the proposed table name documented?                                        |
| Primary key       | Are the partition key and optional sort key clearly identified?               |
| Attributes        | Are the required job attributes represented with appropriate DynamoDB types?  |
| Secondary indexes | Are all proposed indexes justified by an access pattern?                      |
| Access patterns   | Can each required DB Service operation retrieve or modify the necessary data? |
| Data consistency  | Are consistency requirements and limitations documented?                      |
| Tradeoffs         | Have you explained the advantages and disadvantages of your design?           |

Your design should describe the logical job record and its storage representation without changing the DB Service contract.

## 2. Validate the DB Service operations

Review each of the four operations defined in Module 09.

| Operation           | Required behavior                                                                                |
|---------------------|--------------------------------------------------------------------------------------------------|
| Create job          | Create a job for a fingerprint or return the existing job ID if that fingerprint already exists. |
| Find by fingerprint | Return the matching job ID, or indicate that no matching job exists.                             |
| Get job             | Retrieve the job ID, status, results, and error.                                                 |
| Update job          | Update the required status and any supplied optional results or error information.               |

For each operation, verify that your schema provides a clear and efficient way to perform the required access.

Pay particular attention to the following requirements:

- A fingerprint lookup that finds no match is a normal outcome, not an application error.
- A successful fingerprint lookup returns only the matching `job_id`.
- A missing job requested by `job_id` remains an operation error.
- Every job representation retains the required `job_id`, `status`, `results`, and `error` fields.
- An update that omits `results` or `error` must not unintentionally clear existing values.

Your schema must support these behaviors without changing the API or DB Service contracts.

## 3. Review duplicate detection and concurrency

Duplicate detection is an important part of the application's design.

The DB Service must ensure that two concurrent requests containing the same fingerprint cannot create two separate jobs.

Review your design and confirm that it explains:

- How the fingerprint is associated with a job.
- How the system determines whether a fingerprint already exists.
- How the design prevents concurrent requests from creating duplicate jobs.
- How the existing `job_id` is returned when a duplicate is detected.

A secondary index by itself does not enforce uniqueness. Your design must identify an appropriate atomic strategy for ensuring that a fingerprint is associated with only one job.

## 4. Review privacy requirements

The application processes sensitive information. Its database design must preserve the privacy requirements established earlier in the course.

Confirm that your proposed schema and examples do not store or expose:

- Original submitted text.
- Base64-encoded submitted text.
- Detected PII values.
- API keys, credentials, or other secrets.

The `results.findings` collection must contain only the detection `type` and `location`. It must not contain a detected value.

The fingerprint is internal application metadata. It must not be exposed through the API or sent in Scanner queue messages.

## 5. Finalize your design documentation

Review your Lesson 03 submission and make any necessary corrections.

Your final design documentation must include:

1. **Table definition**
   - Proposed table name.
   - Primary key structure.
   - Attribute names and DynamoDB data types.

2. **Secondary indexes**
   - Index names and key structures.
   - The access patterns each index supports.
   - Why each index is necessary.

3. **Operation mapping**
   - How Create job accesses and modifies the table.
   - How Find by fingerprint locates a job.
   - How Get job retrieves a job.
   - How Update job modifies a job.

4. **Duplicate detection**
   - How fingerprint uniqueness is maintained.
   - How concurrent duplicate submissions are handled.
   - How the existing job ID is returned.

5. **Update behavior**
   - How omitted optional fields are handled.
   - How existing results and error information are preserved when they are not supplied.

6. **Design tradeoffs**
   - Why you selected this key structure.
   - The advantages and disadvantages of your index choices.
   - Any limitations or future considerations.

7. **Privacy considerations**
   - How the schema avoids persisting submitted content and detected PII.
   - How internal fingerprints are protected from exposure.

## 6. Completion criteria

You have completed this module when:

- [ ] Your proposed DynamoDB table schema is documented.
- [ ] All required job attributes and their data types are identified.
- [ ] The primary key and any secondary indexes are explained.
- [ ] All four DB Service operations are supported by documented access patterns.
- [ ] Duplicate detection and concurrent creation are addressed.
- [ ] Update behavior preserves optional fields when they are omitted.
- [ ] The stable job response structure is preserved.
- [ ] The privacy requirements are satisfied.
- [ ] Design tradeoffs are documented.
- [ ] Your final documentation has been committed and pushed to your development branch.

## Live demo

Be prepared to walk your instructor through the following DynamoDB design artifacts live:

1. **Table Schema & Key Structure:** Present your proposed DynamoDB table schema, explaining the partition key, any sort key or secondary indexes, and all required job attributes and data types.
2. **Access Patterns:** Trace how each of the four DB Service operations maps to a specific DynamoDB query or item operation without full table scans.
3. **Concurrency & Duplicate Detection:** Explain how your design handles duplicate fingerprint lookups and prevents race conditions during concurrent job creation.
4. **Update Semantics & Privacy:** Show how partial updates preserve omitted optional fields, how the stable job response structure (`results` and `error`) is maintained, and how internal fingerprints and PII are protected.

## 7. Submit your work

Review your commits since the previous module tag (`git log module-09-complete..HEAD --oneline`), add a `## [module-10-complete]` summary section to `CHANGELOG.md`, and commit and push both your completed Module 10 design documentation and `CHANGELOG.md` to your development branch.

Do not push directly to `main`.

Create a pull request from your development branch into `main`. Review the changes, address any issues, and merge the pull request when it is ready.

## 8. Complete the Git workflow

After your pull request has been merged, update your local `main` branch:

```bash
git switch main
git pull origin main
```

Create an annotated tag marking completion of Module 10:

```bash
git tag -a module-10-complete -m "Complete Module 10: DB Design (DynamoDB)"
git push origin module-10-complete
```

Delete your local development branch:

```bash
git branch -d module-10-db-design
```

Delete the remote development branch:

```bash
git push origin --delete module-10-db-design
```

## Module complete

You have completed Module 10 when your DynamoDB design has been reviewed and merged into `main`, and the completion tag has been pushed.

## Next module

In **Module 11 — Scanner Service Design**, you will define the Scanner service's contract and document its behavior.

The module will cover:

- Defining the Scanner service inputs and outputs.
- Identifying possible errors and how they should be handled.
- Introduction to AWS Lambda and why this is a good choice
- Introduction to AWS SQS

| [← Previous: Lesson 03](03-dynamodb-table-schema.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-----------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
