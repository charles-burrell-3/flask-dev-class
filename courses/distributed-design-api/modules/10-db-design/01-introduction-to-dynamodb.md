| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-dynamodb-table-concepts.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------:|

# Module 10: Module 10 Overview — DB Design
## Lesson 01: Introduction to DynamoDB

## Objective

In this lesson, you will learn about Amazon DynamoDB and the characteristics that make it suitable for distributed applications.

You will compare DynamoDB with relational databases, examine its strengths and limitations, and consider why it may be appropriate for the DB Service designed in the previous module.

By the end of this lesson, you should be able to explain what DynamoDB is, how it stores data, and when it is appropriate to use.

## 1. What Is DynamoDB?

Amazon DynamoDB is a fully managed NoSQL database service provided by Amazon Web Services (AWS).

It is designed to provide:

- Low-latency data access.
- Automatic scaling to accommodate changing workloads.
- High availability across multiple Availability Zones.
- Managed infrastructure without requiring you to administer database servers.
- Flexible data structures.
- Integration with other AWS services.

Unlike a traditional relational database, DynamoDB does not require you to define a collection of related tables with fixed columns and relationships.

Instead, DynamoDB stores data as **items** within **tables**. Each item contains a collection of attributes.

DynamoDB is designed to support applications that need predictable, scalable access to data without managing database infrastructure.

## 2. Relational Databases vs NoSQL Databases

Before looking more closely at DynamoDB, it is useful to understand the difference between relational and NoSQL databases.

### Relational databases

Relational databases organize information into tables consisting of rows and columns.

For example, a relational database might store jobs in a table like this:

| job_id  | status    | created_at           |
|---------|-----------|----------------------|
| job-001 | pending   | 2026-12-22T10:00:00Z |
| job-002 | completed | 2026-12-22T10:05:00Z |

Each row has the same defined set of columns.

Relational databases commonly use SQL to query and modify data. They also support relationships between tables through primary keys and foreign keys.

Examples include:

- PostgreSQL
- MySQL
- Microsoft SQL Server
- Amazon RDS

### NoSQL databases

NoSQL databases use data models that do not rely exclusively on relational tables and SQL.

There are several types of NoSQL databases, including:

- Key-value databases.
- Document databases.
- Wide-column databases.
- Graph databases.

DynamoDB is primarily a key-value and document database.

Its items can contain different attributes, and those attributes can include nested structures such as maps and lists.

For example, two job items can have different attributes:

```json
{
  "job_id": "job-001",
  "status": "pending",
  "created_at": "2026-12-22T10:00:00Z"
}
```

```json
{
  "job_id": "job-002",
  "status": "completed",
  "created_at": "2026-12-22T10:05:00Z",
  "results": {
    "findings": []
  },
  "error": {}
}
```

Both items can exist in the same DynamoDB table.

This flexibility can be useful, but it does not mean that data modeling is unnecessary. The table must still be designed around the application's access patterns.

## 3. DynamoDB Characteristics

### Managed infrastructure

AWS manages the underlying database infrastructure.

You do not need to provision database servers, install database software, or manage the operating system.

You are responsible for designing your data model, configuring the table, controlling access, and managing the application's interaction with the database.

### Scalability

DynamoDB is designed to scale as application workloads change.

It supports two capacity modes:

- **On-demand:** DynamoDB manages capacity automatically based on application traffic.
- **Provisioned:** You specify read and write capacity, with the ability to configure automatic scaling.

The appropriate mode depends on workload predictability, traffic patterns, and cost considerations.

You will not need to select a capacity mode for this exercise.

### Availability and durability

DynamoDB stores data redundantly across multiple Availability Zones within an AWS Region.

This helps protect against infrastructure failures and supports high availability.

DynamoDB also supports backup and point-in-time recovery capabilities, subject to configuration.

### Performance

DynamoDB is designed for low-latency access to individual items and queries that use appropriate keys or indexes.

The table's key design is therefore important.

A poorly designed table can make common access patterns inefficient or require operations that read far more data than necessary.

### Flexible data model

DynamoDB items do not need to share exactly the same attributes.

An item can contain strings, numbers, binary values, lists, maps, and other supported data types.

This flexibility allows an application to store related information together when doing so supports its access patterns.

## 4. Consistency Models

DynamoDB provides different consistency options for reading data.

Understanding these options is important when designing distributed applications.

### Eventually consistent reads

An eventually consistent read may not immediately reflect a recently completed write.

DynamoDB propagates changes across its infrastructure, and subsequent reads will eventually reflect the latest successful write.

Eventually consistent reads are the default for many read operations and typically consume fewer read capacity units than strongly consistent reads.

### Strongly consistent reads

A strongly consistent read returns the most up-to-date data from a successful prior write, subject to the supported operation and consistency scope.

Strongly consistent reads are available for tables and local secondary indexes, but not global secondary indexes.

They typically consume more read capacity than eventually consistent reads.

### Application considerations

Consider the PII detection application's workflow.

1. A client submits a scan request.
2. The DB Service creates a job with status `pending`.
3. The Scanner retrieves the job and processes it.
4. The Scanner updates the job to `completed` or `failed`.
5. The client polls the DB Service for the job status.

The application needs to consider how quickly a client should observe status changes.

For example, if the Scanner has successfully updated a job to `completed`, a subsequent client poll should have a clearly defined consistency expectation.

The choice of consistency model is part of the database design and should be considered alongside the application's behavior.

## 5. When Should You Use DynamoDB?

DynamoDB is particularly suitable for applications where:

- Access patterns are understood in advance.
- Low-latency reads and writes are important.
- Workloads vary significantly.
- The application needs managed scaling and availability.
- Data can be modeled effectively using keys and indexes.
- The application benefits from storing related information together.

It may be less suitable when an application depends heavily on:

- Complex joins across many entities.
- Arbitrary ad hoc queries.
- Relational constraints and foreign keys.
- Complex analytical queries over large datasets.

These requirements may be better served by a relational database or an analytical data platform.

Choosing a database is a design decision. DynamoDB is not automatically the right choice for every application.

## 6. Applying DynamoDB to the PII Detection Application

The DB Service has four primary operations:

| Operation           | Data access requirement                                             |
|---------------------|---------------------------------------------------------------------|
| Create job          | Create a job or identify an existing job with the same fingerprint. |
| Find by fingerprint | Find a job using its fingerprint and return its job ID.             |
| Get job             | Retrieve a job using its job ID.                                    |
| Update job          | Update a job's status and optional results or error information.    |

DynamoDB may be a suitable choice because the application's access patterns are relatively well-defined.

However, there are design questions that must be resolved before creating a table:

- How should a job be identified?
- How should a job be found using its fingerprint?
- Should the table use a simple primary key or a composite primary key?
- Will a secondary index be required?
- How will concurrent attempts to create jobs with the same fingerprint be handled?
- How will updates prevent unintended overwriting of existing attributes?

These questions will be addressed in the next lessons.

Remember that the fingerprint is internal application metadata. It must never be returned to clients or included in Scanner queue messages.

## 7. Exercise — Evaluate DynamoDB for the Application

Create a short design note evaluating DynamoDB for the PII detection application.

Your note should address the following questions:

1. What characteristics of DynamoDB make it suitable for this application?
2. Which of the application's requirements are well supported by DynamoDB?
3. What limitations or trade-offs should the team consider?
4. Why is it important to understand access patterns before designing a DynamoDB table?
5. What consistency expectations should apply when clients poll for job status?

Do not design the table schema yet. That will be the focus of a later lesson.

**Submission requirements:**

- Write a short Markdown document.
- Answer all five questions.
- Explain your reasoning rather than simply listing DynamoDB features.
- Commit your work to the Module 10 development branch.

## Completion Criteria

- [ ] You can explain what DynamoDB is.
- [ ] You can distinguish relational and NoSQL databases.
- [ ] You understand DynamoDB's managed infrastructure and scaling characteristics.
- [ ] You can explain eventual and strong consistency.
- [ ] You can identify the advantages and limitations of DynamoDB for the PII detection application.
- [ ] You have completed and committed the exercise.

## Next Lesson

**Lesson 02 — DynamoDB Table Concepts**

You will examine how DynamoDB organizes data into tables, items, and attributes, and learn how primary keys and secondary indexes determine how data can be accessed.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-dynamodb-table-concepts.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------:|
