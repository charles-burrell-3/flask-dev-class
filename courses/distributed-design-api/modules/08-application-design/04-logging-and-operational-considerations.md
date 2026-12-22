| [← Previous: Lesson 03](03-data-persistence-and-duplicate-detection.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-review.md) |
|:------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 08: Application High-Level Design
## Lesson 04: Logging and Operational Considerations

## 1. Introduction

A distributed application is made up of multiple components that communicate across process and service boundaries. When something goes wrong, it is not always immediately obvious which component caused the problem or where the failure occurred.

Logging and operational monitoring help developers and operators understand:

- What the application is doing.
- Whether individual components are operating correctly.
- Where failures are occurring.
- How long operations are taking.
- Whether the application is keeping up with incoming work.
- Whether sensitive information is being handled appropriately.

In this lesson, you will design the logging and operational monitoring approach for the PII Detection Application.

The design must support troubleshooting without exposing the information the application is designed to protect.

## 2. Logging Requirements

The application must record significant operational events.

At a minimum, each component should log:

- The start of significant operations.
- The successful completion of significant operations.
- Errors encountered while performing operations.
- Relevant retry and recovery activity.

Examples include:

| Component     | Events to log                                                                                   |
|---------------|-------------------------------------------------------------------------------------------------|
| PIISI         | Request received, job created, duplicate submission detected, request completed, request failed |
| DB Service    | Database operation started, operation completed, database operation failed                      |
| Scanner       | Job received, processing started, processing completed, processing failed                       |
| Message Queue | Message published, delivery attempted, message acknowledged, message moved to dead-letter queue |

Logs should help reconstruct what happened during an operation without recording the submitted content.

### 2.1 Sensitive Information

The application processes potentially sensitive information. Logging must not undermine its privacy requirements.

The following information must never be written to logs:

- Original submitted text.
- Base64-encoded submitted content.
- Detected PII values.
- API keys.
- Passwords, credentials, or other secrets.

Fingerprints should also be treated as sensitive internal metadata. They should not normally be included in logs.

Logs should contain enough information to identify and investigate an operation without revealing its underlying content.

For example, a Scanner log entry might identify a job and report that processing failed, without including the submitted text or any detected values.

### 2.2 Structured Logging

Logs should use a structured format rather than relying exclusively on free-form text.

A structured log entry could contain:

| Field            | Purpose                                                                |
|------------------|------------------------------------------------------------------------|
| `timestamp`      | When the event occurred                                                |
| `severity`       | Event severity, such as INFO, WARN, or ERROR                           |
| `service`        | Component producing the log entry                                      |
| `operation`      | Operation being performed                                              |
| `event`          | Description or identifier for the event                                |
| `request_id`     | Identifier associated with an individual API request, where applicable |
| `job_id`         | Job associated with the event, where applicable                        |
| `correlation_id` | Identifier used to connect related events across components            |
| `error_code`     | Machine-readable error category, where applicable                      |
| `duration_ms`    | Time taken to complete an operation, where applicable                  |
| `environment`    | Deployment environment                                                 |
| `version`        | Application version                                                    |

Not every field will be present in every log entry. For example, a database health-check event may not have a `job_id`.

Structured logs make it easier to search, filter, aggregate, and analyze operational events.

## 3. Correlation Across Components

A single job may involve several components:

1. PIISI receives a submission.
2. PIISI creates a job through DB Service.
3. PIISI publishes a message to the queue.
4. Scanner receives the message.
5. Scanner processes the submitted content.
6. Scanner updates the job through DB Service.
7. The client retrieves the job status and results.

If each component logs independently, it can be difficult to determine which events belong to the same operation.

The application should therefore support correlation across component boundaries.

### 3.1 Request IDs, Job IDs, and Correlation IDs

These identifiers serve different purposes.

| Identifier     | Purpose                                                  |
|----------------|----------------------------------------------------------|
| Request ID     | Identifies an individual incoming API request            |
| Job ID         | Identifies a submitted scan job                          |
| Correlation ID | Connects related events across components and operations |
| Trace ID       | Identifies a distributed trace containing related spans  |

A request ID may change when a client makes another polling request. The job ID remains the same for the submitted job.

A correlation ID or trace ID can connect the initial submission to downstream processing, even when the work crosses an asynchronous message queue.

The design should specify how correlation information is propagated through the message queue. It should not introduce fingerprints or country codes into the queue message.

### 3.2 Asynchronous Tracing

Traditional request tracing follows a request through synchronous calls. This application also needs to account for asynchronous processing.

For example, the initial PIISI request may finish successfully even though the Scanner has not yet processed the job.

The tracing design should allow an operator to connect:

- The original submission request.
- The database operations associated with creating the job.
- The message publication.
- The Scanner's processing activity.
- The database update that records the outcome.

The design should explain how trace context is passed across the queue boundary and how a trace is represented when processing occurs substantially later than submission.

## 4. Metrics and Monitoring

Logs provide details about individual events. Metrics provide measurements that help identify trends and operational problems.

The application should collect metrics from each component.

### 4.1 Suggested Metrics

| Component     | Metric                      | What it helps identify                            |
|---------------|-----------------------------|---------------------------------------------------|
| PIISI         | Number of requests received | Incoming application demand                       |
| PIISI         | Request error rate          | API failures                                      |
| PIISI         | Duplicate submission count  | Frequency of previously submitted content         |
| DB Service    | Database operation duration | Database performance                              |
| DB Service    | Database error rate         | Persistence problems                              |
| Message Queue | Queue depth                 | Amount of outstanding work                        |
| Message Queue | Age of oldest message       | How long work has been waiting                    |
| Scanner       | Jobs processed              | Processing throughput                             |
| Scanner       | Processing duration         | Scanner performance                               |
| Scanner       | Retry count                 | Repeated processing failures                      |
| Scanner       | Failed job count            | Processing reliability                            |
| Message Queue | Dead-letter count           | Messages that could not be processed successfully |

Metrics should be measured over time so that operators can identify changes in application behavior.

### 4.2 Dashboards

Operational dashboards should provide a useful overview of application health.

At a minimum, the dashboard should help an operator understand:

- How many requests are being received.
- How many jobs are pending, processing, completed, or failed.
- Whether the queue is accumulating work.
- Whether Scanner instances are processing jobs successfully.
- Whether database operations are failing or becoming slower.
- Whether error rates have increased.

The dashboard should make it possible to distinguish an application that is receiving more work than usual from one whose components are no longer processing work correctly.

## 5. Health Checks

Each application component should provide an appropriate way to determine whether it is healthy.

Three concepts are particularly useful:

| Check             | Purpose                                                             |
|-------------------|---------------------------------------------------------------------|
| Liveness          | Determines whether a component is running and should remain running |
| Readiness         | Determines whether a component is ready to accept or process work   |
| Dependency health | Indicates whether required external dependencies are available      |

For example:

- PIISI may be running but not ready to accept requests if it cannot access a required dependency.
- Scanner may be alive but unable to process jobs if it cannot reach DB Service.
- DB Service may be running while the underlying database is unavailable.

A failed dependency check should not necessarily cause every component to restart. The design should distinguish between a component failure and a dependency failure.

## 6. Failure Handling and Recovery

Distributed systems must be designed to tolerate temporary failures.

The application should account for failures involving each component and the communication between them.

Consider the following scenarios:

| Failure scenario                  | Operational concern                                         |
|-----------------------------------|-------------------------------------------------------------|
| PIISI cannot access DB Service    | Job creation or retrieval may fail                          |
| PIISI cannot publish to the queue | A job may exist without being processed                     |
| Scanner crashes during processing | A job may remain in the processing state                    |
| DB Service becomes unavailable    | Job status and results cannot be updated                    |
| Queue accumulates messages        | Jobs may take too long to complete                          |
| A message repeatedly fails        | The message may require dead-letter handling                |
| Client stops polling              | A job may complete without the client retrieving its result |

Your design should explain how these situations are detected and handled.

Consider the following operational mechanisms:

- Bounded retries for transient failures.
- Backoff between retry attempts.
- Dead-letter handling for messages that cannot be processed.
- Recovery of jobs left in a processing state.
- Alerts for prolonged queue backlogs.
- Alerts for persistent database or service failures.
- Graceful shutdown of Scanner instances so that messages are not lost.
- Idempotent processing so that redelivered messages do not cause inconsistent job state.

The design should build on the job lifecycle and message delivery decisions made in the previous lessons.

## 7. Alerts and Operational Response

Metrics and logs are most useful when they help an operator take action.

Define alerts for conditions that require investigation or intervention.

Examples include:

- Queue depth remains above an acceptable threshold.
- The oldest queued message exceeds an acceptable age.
- Scanner processing failures increase significantly.
- Database operations repeatedly fail.
- Jobs remain in the processing state longer than expected.
- The API error rate exceeds an acceptable threshold.

Alerts should be actionable. Avoid creating alerts for every individual failure if the system already handles that failure through retries.

For each alert, identify:

- The condition that triggers it.
- The severity of the alert.
- The component responsible.
- The information an operator needs to investigate.
- The expected operational response.

## 8. Log Retention and Access Control

Logs may contain operational information that should not be available to every application user or operator.

The design must specify:

- Who can access application logs.
- Whether access is read-only or allows modification.
- How long logs are retained.
- How logs are protected from unauthorized access.
- How sensitive information is prevented from entering logs.
- How access to logs is audited.

Apply least-privilege principles. Components and operators should only have the access they need to perform their responsibilities.

Log retention should be considered separately from job and scan-result retention. Deleting a job record does not automatically mean that related operational logs have been deleted.

## 9. Exercise: Design Logging and Operational Monitoring

Create a design document describing how logging, monitoring, tracing, health checks, and failure recovery will work across the PII Detection Application.

Create the following file:

```text
modules/08-application-high-level-design/
└── design/
    └── logging-and-operational-considerations.md
```

Use the following structure as a starting point:

```markdown
# Logging and Operational Considerations

## 1. Logging Strategy

<!--
Describe the logging approach used by the application.

Explain:
- Which events each component logs.
- Which structured fields are included.
- How log severity is assigned.
- How sensitive information is excluded.
-->

## 2. Correlation and Distributed Tracing

<!--
Explain how related operations are connected across components.

Address:
- Request IDs.
- Job IDs.
- Correlation IDs.
- Trace IDs.
- Propagation of correlation and trace context through the queue.
-->

## 3. Metrics and Dashboards

<!--
Identify the metrics collected by each component.

Explain:
- What each metric measures.
- What operational problem it helps identify.
- Which metrics should appear on the main dashboard.
-->

## 4. Health Checks

<!--
Define the health checks required for:
- PIISI.
- DB Service.
- Scanner.

Distinguish liveness, readiness, and dependency health.
-->

## 5. Failure Handling and Recovery

<!--
Describe how the application responds to the failure scenarios
identified in this lesson.

Address retries, backoff, dead-letter handling, abandoned jobs,
queue backlogs, and graceful shutdown.
-->

## 6. Alerts and Operational Response

<!--
Define the alerts required by the application.

For each alert, identify:
- Trigger condition.
- Severity.
- Responsible component.
- Expected operational response.
-->

## 7. Log Retention and Access Control

<!--
Describe log retention, access permissions, protection,
and auditing requirements.

Explain how these policies prevent operational logs from
becoming a source of sensitive information exposure.
-->

## 8. Outstanding Design Decisions

<!--
List any decisions that still require further investigation
or agreement.

Do not select specific cloud services or vendors in this exercise.
-->
```

### Submission Requirements

Your submission must:

1. Define a consistent logging strategy across all application components.
2. Explain how events can be correlated across synchronous and asynchronous operations.
3. Identify meaningful metrics for monitoring application health and performance.
4. Define health checks for the application's components.
5. Explain how the application detects and recovers from the failure scenarios identified in this lesson.
6. Define actionable alerts and their expected responses.
7. Address log retention, access control, and protection of sensitive information.
8. Identify unresolved operational design decisions.

Do not select specific cloud services, database products, message brokers, or monitoring vendors at this stage. Focus on the application's requirements and the responsibilities of its components.

## 10. Lesson Completion Criteria

This lesson is complete when:

- [ ] The logging strategy covers PIISI, DB Service, Scanner, and the message queue.
- [ ] Logs contain useful operational context without exposing submitted content or detected PII.
- [ ] Correlation across asynchronous processing is addressed.
- [ ] Metrics provide visibility into application health, throughput, and failures.
- [ ] Liveness, readiness, and dependency health are distinguished.
- [ ] Failure and recovery behavior is documented.
- [ ] Alerts have defined triggers and operational responses.
- [ ] Log retention and access control are addressed.
- [ ] Outstanding design decisions are recorded.

| [← Previous: Lesson 03](03-data-persistence-and-duplicate-detection.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-review.md) |
|:------------------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
