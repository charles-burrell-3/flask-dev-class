| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-asynchronous-processing-and-job-management.md) |
|:----------------------------------|:------------------------------------------------:|----------------------------------------------------------------------:|

# Module 08: Application High-Level Design
## Lesson 01: Service Responsibilities and Communication

**Filename:** `01-service-responsibilities-and-communication.md`

## 1. Introduction

In the module overview, you were introduced to the high-level architecture for the PII detection application.

The architecture consists of three primary application components:

- PII Service Interface
- DB Service
- Scanner

A message queue connects the PII Service Interface to the Scanner, while the DB Service provides the only application-level interface to persistent storage.

In this lesson, you will define the responsibilities of each component and establish how they communicate.

A distributed application should have clearly defined service boundaries. Each component should have a specific responsibility, and other components should interact with it through an agreed interface rather than relying on its internal implementation.

## 2. Learning objectives

By the end of this lesson, you should be able to:

- Define the responsibilities of each application component.
- Explain why database access is isolated behind the DB Service.
- Distinguish synchronous communication from asynchronous messaging.
- Identify the information exchanged between components.
- Describe the advantages and disadvantages of separating application components.
- Document service interfaces and communication contracts.

## 3. Defining component responsibilities

Each component should have a clear area of responsibility.

### 3.1 PII Service Interface

The PII Service Interface is the application's entry point for client requests.

It is responsible for:

- Exposing the HTTPS API.
- Authenticating and validating client requests.
- Accepting Base64-encoded text.
- Coordinating the creation of scan jobs.
- Obtaining a job identifier for accepted requests.
- Coordinating duplicate-content checks.
- Publishing scan jobs to the message queue.
- Returning job status and scan results to clients.
- Logging request processing and errors.

The PII Service Interface should not perform the actual PII detection.

It should also not connect directly to the database. All application-level persistence operations must go through the DB Service.

### 3.2 DB Service

The DB Service is the application's only component responsible for accessing the database.

It is responsible for:

- Creating and retrieving job records.
- Updating job status and associated information.
- Storing scan results.
- Retrieving job details and results.
- Managing content fingerprints used for duplicate detection.
- Providing a consistent interface for database operations.

The DB Service should not know how PII detection works. It should not be responsible for interpreting submitted text or deciding whether a particular value is a national identification number.

Its responsibility is data persistence and retrieval.

Other application components must not bypass this service to access the database directly.

### 3.3 Scanner

The Scanner performs the actual PII detection.

It is responsible for:

- Receiving scan jobs from the message queue.
- Decoding the Base64-encoded content.
- Identifying supported PII categories.
- Applying the relevant detection rules.
- Reporting scan results.
- Updating job status and associated information through the DB Service.
- Reporting processing errors.

The Scanner should identify supported PII categories consistently, regardless of whether the request originates from the US, Canada, or Mexico. Country of operation must not be used to exclude PII categories from detection.

The Scanner should be independently deployable and capable of running multiple instances.

This allows the application to increase scanning capacity without necessarily increasing the number of PII Service Interface instances.

The Scanner must not connect directly to the database.

## 4. Component communication

The components communicate using two different patterns:

1. Synchronous service communication.
2. Asynchronous message communication.

Understanding the distinction is important when designing a distributed application.

### 4.1 Synchronous communication

Synchronous communication occurs when one component makes a request to another component and waits for a response.

For example, when a client submits a scan request:

1. The PII Service Interface receives the request.
2. It asks the DB Service to create or retrieve the relevant job information.
3. The DB Service performs the operation.
4. The DB Service returns a response.
5. The PII Service Interface continues processing the request.

An illustrative request to the DB Service might look like:

```json
{
  "operation": "create_job",
  "fingerprint": "example-content-fingerprint"
}
```

An illustrative response might look like:

```json
{
  "job_id": "job-12345",
  "status": "pending"
}
```

These examples describe the information exchanged, not a final API contract. The exact fields and response structure will be defined as the design develops.

Synchronous communication is useful when a component needs an immediate result before continuing.

However, it introduces dependencies: if the DB Service is unavailable, the PII Service Interface may be unable to complete operations that require persistence.

### 4.2 Asynchronous communication

Asynchronous communication allows a component to send a message without waiting for the receiving component to complete its work.

In this application, the message queue is used to deliver scan jobs to the Scanner.

The PII Service Interface publishes a message, and the Scanner processes it independently.

An illustrative message might look like:

```json
{
  "job_id": "job-12345",
  "fingerprint": "example-content-fingerprint",
  "content": "BASE64_ENCODED_TEXT"
}
```

The message contains the job identifier, the content to scan, and the fingerprint used to identify the submitted content.

The Scanner does not need to know anything about the original client request or the HTTP API. It only needs the information required to perform the scan.

The application must identify supported PII categories consistently, regardless of the country in which it operates. Country codes are therefore not required in the queue message.

The submitted content must not be persisted in the database. If the content is carried in a queue message, the queue must be appropriately protected, including access controls, encryption, and retention policies. Message payloads must not be written to application logs.

An alternative for larger submissions is to store the content temporarily in protected object storage and place a reference in the queue message. This introduces additional infrastructure and lifecycle requirements, so it is a design decision to evaluate rather than an assumed requirement.

### 4.3 Comparing communication patterns

| Characteristic              | Synchronous                         | Asynchronous                  |
|-----------------------------|-------------------------------------|-------------------------------|
| Caller waits for response   | Yes                                 | Not for processing completion |
| Coupling                    | Usually tighter in time             | Looser in time                |
| Typical use                 | Job creation and status retrieval   | Scan job delivery             |
| Failure handling            | Request failure or timeout          | Retry and message recovery    |
| Processing duration         | Usually short                       | Can be longer                 |
| Example in this application | PII Service Interface to DB Service | Message Queue to Scanner      |

Both patterns are necessary for the proposed application.

## 5. Defining the communication contracts

A communication contract describes what one component expects from another.

It should define:

- The operation being requested.
- Required input fields.
- Optional input fields.
- The expected response.
- Possible errors.
- Any authentication or authorization requirements.

For this application, the initial contracts should include the following operations.

### 5.1 PII Service Interface to DB Service

| Operation           | Purpose                                           | Expected inputs                                                              | Expected result                                                                                                               |
|---------------------|---------------------------------------------------|------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Create job          | Create a new scan job.                            | Content fingerprint.                                                         | Newly created `job_id` and initial status.                                                                                    |
| Find by fingerprint | Check whether content has already been submitted. | Content fingerprint.                                                         | The matching `job_id` if found; otherwise, an indication that no matching job exists. No job details or results are returned. |
| Get job             | Retrieve a job using its identifier.              | `job_id`.                                                                    | Job details, current status, and scan results if available.                                                                   |
| Update job          | Update a job's status and associated information. | `job_id`, new status, optional error information, and optional scan results. | Confirmation of the update.                                                                                                   |

**Important contract rules:**

- `Find by fingerprint` must return only the matching `job_id`. It must not return job status, scan results, or other job details.
- `Get job` is the only operation that returns job details and scan results.
- `Update job` accepts a new status and may also include error information or scan results. These additional inputs are optional.
- If a fingerprint is not found, `Find by fingerprint` must clearly indicate that no matching job exists.
- If a job identifier supplied to `Get job` does not exist, the operation must indicate that the job was not found.
- The DB Service must not return the original submitted text or its Base64 representation through any operation.

The PII Service Interface can use `Find by fingerprint` to determine whether it needs to create and publish a new scan job or reuse an existing job identifier.

### 5.2 PII Service Interface to Message Queue

The PII Service Interface needs an operation to publish a scan job.

The queue message must contain sufficient information for the Scanner to perform its work.

At a minimum, the message needs:

- A job identifier.
- The submitted content or a protected reference to it.
- The content fingerprint.

The queue contract must also define message versioning, delivery behavior, and how invalid messages are handled.

The message must not include country codes or other metadata that would cause the Scanner to exclude categories of PII based on the country of operation.

### 5.3 Scanner to DB Service

The Scanner needs to communicate the progress and outcome of each job.

It uses the `Update job` operation for these updates.

| Operation  | Purpose                                              | Expected inputs                                                          | Expected result             |
|------------|------------------------------------------------------|--------------------------------------------------------------------------|-----------------------------|
| Update job | Record processing progress or the outcome of a scan. | `job_id`, new status, optional error information, optional scan results. | Confirmation of the update. |

For example:

- When scanning begins, the Scanner updates the job status to `processing`.
- When scanning completes successfully, the Scanner updates the status to `completed` and includes the scan results.
- When scanning fails, the Scanner updates the status to `failed` and includes appropriate error information.

The Scanner should not be responsible for deciding how the database stores these records.

The DB Service should handle the update consistently, including persisting any optional information supplied with the new status.

## 6. Data ownership and job state

Each component should have clear ownership of the information it manages.

The DB Service owns the persisted job records and scan results.

The PII Service Interface owns the client-facing API behavior and coordinates job submission.

The Scanner owns the detection process and the interpretation of submitted content.

A proposed job record might contain:

| Field         | Purpose                                                 |
|---------------|---------------------------------------------------------|
| `job_id`      | Unique identifier for the scan job.                     |
| `fingerprint` | Identifier used to detect previously processed content. |
| `status`      | Current processing state.                               |
| `created_at`  | Time the job was created.                               |
| `updated_at`  | Time the job was last updated.                          |
| `results`     | Reference to or representation of the scan results.     |
| `error_code`  | Error category when processing fails.                   |

The record must not contain the original submitted text or its Base64 representation.

A possible set of job states is:

- `pending`
- `processing`
- `completed`
- `failed`

The transitions between these states will be examined in more detail in the next lesson.

## 7. Service boundaries and trade-offs

Separating components provides several advantages:

- **Independent scaling:** Scanner instances can be scaled according to scanning demand.
- **Separation of concerns:** Each component has a well-defined responsibility.
- **Failure isolation:** A failure in one component does not necessarily require the entire application to stop.
- **Independent deployment:** Components can be updated and deployed separately.
- **Technology flexibility:** Components can use different implementation technologies where justified.

However, distributed components also introduce complexity:

- Network communication can fail.
- Requests can time out.
- Messages can be delivered more than once.
- Components can become temporarily unavailable.
- Monitoring and troubleshooting become more complicated.
- Additional infrastructure increases operational cost.

The architecture should not introduce separate services without a clear reason.

For this application, the separation is justified by the different responsibilities and scaling requirements of the API interface, database access, and PII scanning.

## 8. Exercise: Document component responsibilities and communication

Create the following file:

```text
modules/08-application-high-level-design/
└── design/
    └── component-responsibilities.md
```

Use the following structure as your starting point.

```markdown
# Component Responsibilities and Communication

## 1. PII Service Interface

<!--
Document the responsibilities of the PII Service Interface.

Include:
- Client-facing operations.
- Request validation and authentication.
- Job creation and coordination.
- Message queue publishing.
- Job status and result retrieval.

Identify responsibilities that explicitly do not belong to this component.
-->

## 2. DB Service

<!--
Document the responsibilities of the DB Service.

Include:
- Job persistence.
- Job status updates.
- Scan result persistence and retrieval.
- Duplicate-content lookup.
- Database access boundaries.

Explain why other components must not access the database directly.
-->

## 3. Scanner

<!--
Document the responsibilities of the Scanner.

Include:
- Queue message consumption.
- Content decoding.
- PII detection across all supported categories.
- Result reporting.
- Job status updates.

Explain why detection must not be restricted by the country in which
the application operates.

Identify responsibilities that explicitly do not belong to this component.
-->

## 4. Communication Contracts

<!--
For each component interaction, document:

- Source component.
- Destination component.
- Communication method.
- Operation or message purpose.
- Required input.
- Expected output or outcome.
- Possible errors.

For DB Service operations, distinguish between:
- Find by fingerprint, which returns only a job_id when found.
- Get job, which returns job details, status, and results.
- Update job, which accepts a new status and optional error information
  and scan results.

For the queue message, document why country codes are not required.
-->

## 5. Data Ownership

<!--
Identify which component owns each category of information.

Include:
- Job records.
- Scan results.
- Content fingerprints.
- Submitted content during processing.
-->

## 6. Architectural Trade-offs

<!--
Describe the advantages and disadvantages of the proposed component separation.

Identify at least two risks introduced by distributed communication and explain
how the design could address them.
-->

## 7. Open Questions

<!--
Record unresolved decisions that need to be addressed before implementation.
-->
```

### Exercise requirements

Your document must:

1. Describe the responsibilities of all three application components.
2. Identify which component is responsible for each database operation.
3. Document all communication paths between components.
4. Distinguish synchronous service calls from asynchronous queue messages.
5. Define the minimum information required for a scan job message.
6. Explain how the design avoids storing the original submitted text.
7. Explain why PII detection must not be restricted by country.
8. Identify at least two distributed-system risks and discuss possible mitigations.
9. Document the distinction between finding a job by fingerprint and retrieving a job by its identifier.
10. Document the single `Update job` operation, including its required and optional inputs.

Do not select specific cloud services or implementation technologies at this stage. Those decisions will be considered when the architecture is developed further.

## 9. Review questions

1. Why should the Scanner not connect directly to the database?
2. What is the difference between synchronous communication and asynchronous messaging?
3. Why does the PII Service Interface publish scan jobs to a message queue?
4. What information must be included in a scan job message?
5. Why are country codes unnecessary in the queue message?
6. Which operation returns a job identifier when a fingerprint matches?
7. Which operation is responsible for returning scan results?
8. What inputs does `Update job` accept, and which are optional?
9. What are the advantages of independently scaling the Scanner?
10. What additional failure scenarios are introduced by distributed communication?

## 10. Completion criteria

This lesson is complete when:

- The responsibilities of each component are documented.
- The communication paths are clearly identified.
- The initial service and message contracts are documented.
- Expected inputs and outputs are defined for DB Service operations.
- Data ownership is unambiguous.
- The design explains why database access is isolated.
- The design explains why PII detection is independent of operating country.
- The single `Update job` operation and its inputs are documented.
- Distributed-system risks and potential mitigations are recorded.

## 11. Next lesson

In the next lesson, you will develop the asynchronous processing workflow and job management model, including job creation, queue delivery, processing states, retries, and client polling.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-asynchronous-processing-and-job-management.md) |
|:----------------------------------|:------------------------------------------------:|----------------------------------------------------------------------:|
