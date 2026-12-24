| [← Previous: Lesson 01](01-introduction-to-dynamodb.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-dynamodb-table-schema.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|

# Module 10: Module 10 Overview — DB Design
## Lesson 02: DynamoDB Table Concepts

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the relationship between DynamoDB tables, items, and attributes.
- Identify the data types supported by DynamoDB.
- Explain partition keys and sort keys.
- Distinguish between primary keys and secondary indexes.
- Explain how access patterns influence table design.
- Relate DynamoDB concepts to the DB Service operations designed in Module 09.

## 1. Tables, Items, and Attributes

DynamoDB is a NoSQL database. Rather than organizing data into relational tables with fixed columns and relationships, DynamoDB stores data as items within tables.

The three fundamental concepts are:

| Concept   | Description                                 |
|-----------|---------------------------------------------|
| Table     | A collection of related items.              |
| Item      | An individual record stored in a table.     |
| Attribute | A named piece of data belonging to an item. |

For the PII detection application, a table might contain job records. Each item would represent one job, and its attributes would describe that job.

For example, a logical job record might contain:

```json
{
  "job_id": "job-12345",
  "fingerprint": "internal-fingerprint",
  "status": "completed",
  "created_at": "2026-12-22T10:00:00Z",
  "updated_at": "2026-12-22T10:00:12Z",
  "results": {
    "findings": []
  },
  "error": {}
}
```

This is an illustrative logical representation, not a proposed DynamoDB key design.

The actual table schema will be designed in the next lesson.

## 2. DynamoDB Attribute Data Types

DynamoDB supports several data types. Understanding them is important when deciding how application data should be represented.

### Scalar types

Scalar attributes contain a single value.

| Type             | Description             | Example        |
|------------------|-------------------------|----------------|
| String (`S`)     | Text values             | `"completed"`  |
| Number (`N`)     | Numeric values          | `42`           |
| Binary (`B`)     | Binary data             | Binary content |
| Boolean (`BOOL`) | True or false           | `true`         |
| Null (`NULL`)    | Represents a null value | `null`         |

Numbers are stored as numeric values, not as strings. Timestamps can be represented as strings in a consistent format or as numeric values, depending on the requirements of the application.

### Document types

Document attributes allow nested structures.

| Type       | Description                                             |
|------------|---------------------------------------------------------|
| Map (`M`)  | A collection of named attributes, similar to an object. |
| List (`L`) | An ordered collection of values.                        |

For example, the `results` attribute could be represented as a map containing a list of findings:

```json
{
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
  }
}
```

The nested `location` value is also a map.

### Set types

DynamoDB supports sets containing unique values of a single supported scalar type:

- String Set (`SS`)
- Number Set (`NS`)
- Binary Set (`BS`)

Sets are unordered and cannot contain duplicate values.

Do not assume a set is interchangeable with a list. A list preserves ordering and can contain repeated values; a set does neither.

## 3. Primary Keys

Every DynamoDB item must have a primary key. The primary key uniquely identifies an item within its table.

DynamoDB supports two primary key structures.

### Partition key

A partition key consists of a single attribute.

The value of this attribute determines how DynamoDB distributes items across its underlying storage partitions.

For example, a table could use `job_id` as its partition key:

| job_id    | status     |
|-----------|------------|
| job-12345 | completed  |
| job-67890 | processing |

Each item must have a unique partition key value.

This structure is suitable when the application primarily retrieves records using a unique identifier.

### Partition key and sort key

A composite primary key consists of:

- A partition key.
- A sort key.

The combination of these two values must be unique within the table.

Multiple items can share a partition key, provided their sort key values differ.

For example:

| customer_id (partition key) | record_type (sort key) | value            |
|-----------------------------|------------------------|------------------|
| customer-1                  | profile                | Customer profile |
| customer-1                  | invoice-001            | Invoice details  |
| customer-1                  | invoice-002            | Invoice details  |
| customer-2                  | profile                | Customer profile |

This structure allows related items to be grouped under the same partition key and retrieved using the sort key.

A sort key can also support ordered retrieval and range-based queries within a partition key.

### Choosing a primary key

The primary key should be selected based on how the application needs to retrieve and manage its data.

Consider the DB Service operations:

| Operation           | Required lookup or modification                                         |
|---------------------|-------------------------------------------------------------------------|
| Create job          | Determine whether a fingerprint already exists; otherwise create a job. |
| Find by fingerprint | Find a job using its fingerprint and return its `job_id`.               |
| Get job             | Retrieve a job using its `job_id`.                                      |
| Update job          | Modify a job using its `job_id`.                                        |

A key design that supports only retrieval by `job_id` does not automatically support efficient retrieval by `fingerprint`.

The table design must account for both access patterns.

## 4. Secondary Indexes

A secondary index provides an alternative way to retrieve items without using the table's primary key.

DynamoDB supports two types of secondary indexes.

### Global Secondary Index (GSI)

A Global Secondary Index has its own partition key and, optionally, its own sort key.

Its key structure can differ from the table's primary key.

A GSI can therefore support additional access patterns that would otherwise require scanning the table.

For example, if the table's primary key is based on `job_id`, a GSI could be designed to support retrieval by `fingerprint`.

A GSI is maintained separately from the table's primary key structure. Its updates are asynchronous, so a recently written item might not immediately be visible through the index.

A GSI does not enforce uniqueness of its key values.

### Local Secondary Index (LSI)

A Local Secondary Index uses the same partition key as the table's primary key but a different sort key.

It provides another way to query items within the same partition key.

An LSI must be created when the table is created. It cannot be added to an existing table later.

### Comparing the two index types

| Characteristic | GSI                               | LSI                            |
|----------------|-----------------------------------|--------------------------------|
| Partition key  | Can be different from the table   | Must match the table           |
| Sort key       | Optional                          | Required                       |
| Creation       | Can be added after table creation | Must be created with the table |
| Query scope    | Across its partition key values   | Within a table partition key   |
| Consistency    | Eventually consistent reads       | Eventual or strong consistency |

Indexes have storage and write-capacity implications. They should be introduced to support identified access patterns, not simply because an attribute exists.

**Important:** A secondary index is not a uniqueness constraint. A GSI on `fingerprint` alone does not guarantee that only one item can have a particular fingerprint. The duplicate-submission requirement must be addressed through an appropriate atomic design in the schema lesson.

## 5. Querying and Access Patterns

DynamoDB table design begins with the questions the application needs to answer.

These questions are known as access patterns.

An access pattern describes how the application retrieves or modifies data. It should identify the attributes used to locate records and the information required by the operation.

For this application, the access patterns include:

1. Find an existing job using its fingerprint.
2. Retrieve a job using its job ID.
3. Update a job using its job ID.

The Create job operation also needs to determine whether a fingerprint already exists before creating a new job. This must be handled safely when multiple submissions with the same fingerprint arrive concurrently.

### Query versus Scan

DynamoDB provides two important ways to retrieve items.

**Query**

A Query operation retrieves items using a partition key value. It can also apply conditions to the sort key when the table or index has one.

Query is generally the preferred approach when the access pattern is known and supported by the key design.

**Scan**

A Scan operation examines items across a table or index to find matching records.

A Scan can be useful for administrative or infrequent tasks, but it can become expensive as the table grows. It does not replace a suitable key design for frequently used application operations.

For this application, routinely searching the entire jobs table to find a fingerprint would be an undesirable design.

## 6. Applying These Concepts to the DB Service

The DB Service interface was established in Module 09. The DynamoDB design must support that interface without changing its contracts.

The following table summarizes the design considerations.

| DB Service operation | DynamoDB design consideration                                                       |
|----------------------|-------------------------------------------------------------------------------------|
| Create job           | Must safely handle an existing fingerprint and concurrent duplicate submissions.    |
| Find by fingerprint  | Must support efficient lookup by fingerprint and return only the matching `job_id`. |
| Get job              | Must efficiently retrieve the complete job record by `job_id`.                      |
| Update job           | Must efficiently locate the job by `job_id` and update its attributes.              |

Remember the established application constraints:

- The original submitted text and Base64 representation must never be persisted.
- Detected PII values must never be stored.
- Findings contain only `type` and `location`.
- Fingerprints are internal metadata and must never be returned to clients.
- Every job retains the established `results` and `error` structure.
- The DB Service remains the only application component that accesses persistent storage.

The next lesson will use these access patterns to develop the actual DynamoDB table schema.

## 7. Exercise: Identify the Access Patterns

Before designing the table, document the access patterns that the schema must support.

For each operation, identify:

1. The attributes used to locate the item or items.
2. Whether the operation requires a single item or potentially multiple items.
3. Whether it needs to retrieve an item, create an item, or update an item.
4. Whether the operation has any concurrency or consistency requirements.

Your submission should include a table covering all four DB Service operations.

Do not select the final primary key or secondary indexes in this exercise. Those decisions belong to the next lesson.

### Submission Requirements

Submit a Markdown document containing:

- A short explanation of tables, items, and attributes.
- A comparison of partition keys and composite primary keys.
- An explanation of the difference between GSIs and LSIs.
- The access-pattern table for the four DB Service operations.
- A short explanation of why a Scan is not an appropriate default for frequently used application lookups.
- An explanation of why a GSI does not guarantee fingerprint uniqueness.

Do not include actual submitted text, detected PII values, or other sensitive content in examples.

### Completion Criteria

This lesson is complete when:

- You can explain the basic structure of a DynamoDB table.
- You can distinguish scalar, document, and set data types.
- You can explain how primary keys identify items.
- You can describe when secondary indexes are useful.
- You have documented the access patterns required by the DB Service.
- You understand why the access patterns must guide the table schema.

## Next Lesson

**Lesson 03: Table Schema**

You will use the access patterns identified in this lesson to design the DynamoDB table, including its primary key, attributes, and any required secondary indexes. You will also address the atomicity requirement for duplicate fingerprint detection.

| [← Previous: Lesson 01](01-introduction-to-dynamodb.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-dynamodb-table-schema.md) |
|:--------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|-------------------------------------------------:|
