# Module 10: Module 10 Overview — DB Design

## Objective

In Module 09, you defined the DB Service interface, including its operations, inputs, outputs, and error handling.

In this module, you will design the persistence layer that supports that interface using **Amazon DynamoDB**.

DynamoDB is a managed NoSQL database service provided by AWS. Unlike a relational database, DynamoDB does not require a predefined relational schema or the use of SQL. Instead, it stores data as items within tables and uses primary keys and indexes to support access patterns.

The goal of this module is to understand DynamoDB's data model and translate the logical job data model from the previous module into a practical table design.

You will not implement the DB Service or deploy a DynamoDB table in this module. The focus is on understanding the database and producing a documented table schema.

## Learning Outcomes

By the end of this module, you should be able to:

- Explain the purpose and characteristics of Amazon DynamoDB.
- Describe the difference between relational and NoSQL databases.
- Explain DynamoDB tables, items, attributes, and data types.
- Understand partition keys and sort keys.
- Explain how DynamoDB indexes support access patterns.
- Identify the access patterns required by the DB Service.
- Design a DynamoDB table schema that supports those access patterns.
- Explain the trade-offs involved in choosing a table and key structure.

## Lesson Sequence

| Lesson | Topic                    | Description                                                                         |
|--------|--------------------------|-------------------------------------------------------------------------------------|
| 00     | Overview                 | Establishes the objectives and deliverables for this module.                        |
| 01     | Introduction to DynamoDB | Introduces DynamoDB, its characteristics, and its role as a managed NoSQL database. |
| 02     | DynamoDB Table Concepts  | Explains tables, items, attributes, primary keys, indexes, and querying data.       |
| 03     | Table Schema             | Applies DynamoDB concepts to design a table schema for the DB Service.              |
| 04     | Review                   | Consolidates the design and prepares it for implementation in a later module.       |

## 1. Context from the Previous Module

The DB Service currently exposes four operations:

1. **Create job** — creates a job or returns the existing job ID when a matching fingerprint already exists.
2. **Find by fingerprint** — finds a job using its fingerprint and returns only the job ID.
3. **Get job** — retrieves the job's status, results, and error information.
4. **Update job** — updates the job status and, when supplied, its results and error information.

The logical job record contains:

| Attribute     | Description                                                 |
|---------------|-------------------------------------------------------------|
| `job_id`      | Unique identifier for the job.                              |
| `fingerprint` | Internal identifier used to detect duplicate submissions.   |
| `status`      | Current job status.                                         |
| `created_at`  | Time the job was created.                                   |
| `updated_at`  | Time the job was last updated.                              |
| `results`     | Scan results, containing a `findings` array.                |
| `error`       | Error information, or an empty object when no error exists. |

The table design must support these operations without changing the DB Service interface established in Module 09.

The data protection requirements also remain unchanged:

- Original submitted text must never be persisted.
- Base64-encoded submitted content must never be persisted.
- Detected PII values must never be stored or returned.
- Fingerprints must remain internal and must not be exposed through the API.
- Findings contain only detection types and locations.

## 2. Designing for Access Patterns

A DynamoDB table should be designed around the ways the application needs to access its data.

Before choosing keys or indexes, identify the access patterns the DB Service must support.

At a minimum, the design must support:

| Access pattern                      | Required information                                                            |
|-------------------------------------|---------------------------------------------------------------------------------|
| Find an existing job by fingerprint | Matching job ID.                                                                |
| Retrieve a job by ID                | Job status, results, and error information.                                     |
| Create a job                        | Create a new job or identify an existing job with the same fingerprint.         |
| Update a job                        | Locate the job and update its status and optional results or error information. |

You will use these access patterns to evaluate the table design in Lesson 03.

Do not assume that a relational database design can be transferred directly into DynamoDB. The choice of partition keys, sort keys, and indexes must reflect the actual access patterns.

## 3. Module Deliverables

By the end of this module, you will produce a documented DynamoDB table design.

The design must include:

- The proposed table name.
- The table's primary key structure.
- The attributes stored in each item.
- The data types of those attributes.
- Any secondary indexes required by the access patterns.
- How each DB Service operation will retrieve or modify data.
- Any relevant design trade-offs or limitations.

You should be able to explain why your chosen schema supports the DB Service operations.

You are not expected to create an AWS account, provision infrastructure, or write database access code as part of this module.

## 4. Development Workflow

Before starting the module, ensure that Module 09 has been merged into `main`.

Create a new development branch:

```bash
git switch main
git pull origin main
git switch -c module-10-db-design
```

Complete each lesson on this branch and commit your work as you progress.

## 5. Completion Criteria

This module is complete when:

- [ ] You can explain the fundamental characteristics of DynamoDB.
- [ ] You understand DynamoDB tables, items, attributes, and key structures.
- [ ] You have identified the DB Service access patterns.
- [ ] You have designed a table schema that supports all four DB Service operations.
- [ ] You have documented the table's keys, attributes, data types, and indexes.
- [ ] Your design respects the application's data protection requirements.
- [ ] The completed design has been committed to your development branch.

## Next Lesson

**Lesson 01 — Introduction to DynamoDB**

You will learn what DynamoDB is, how it differs from relational databases, and why it is suitable for applications that require a managed, scalable NoSQL database.

## The lessons

| Lesson | Topic                                                      | You'll install |
|--------|------------------------------------------------------------|----------------|
| 01     | [Introduction to DynamoDB](01-introduction-to-dynamodb.md) | Nothing        |
| 02     | [DynamoDB Table Concepts](02-dynamodb-table-concepts.md)   | Nothing        |
| 03     | [DynamoDB Table Schema](03-dynamodb-table-schema.md)       | Nothing        |
| 04     | [Review](04-review.md)                                     | Nothing        |