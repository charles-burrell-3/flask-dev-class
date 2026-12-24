| [← Previous: Lesson 02](02-identifying-possible-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-introduction-to-amazon-sqs.md) |
|:-----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|

# Module 11: Scanner Service Design
## Lesson 03: Introduction to AWS Lambda

## Overview

The Scanner service needs an environment in which it can execute without requiring a continuously running server.

Amazon Web Services (AWS) provides several ways to run application code. One of these is AWS Lambda, a serverless compute service that executes code in response to events.

Rather than provisioning and managing a server, you deploy a function to Lambda and configure the events that cause it to execute.

In this application, Lambda will provide the execution environment for the Scanner service. The Scanner will receive work asynchronously, process submitted content, and update the corresponding job through the DB Service.

This lesson introduces Lambda's execution model and the design considerations that apply to the Scanner. It does not require you to create or deploy a Lambda function.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain what AWS Lambda is and how it executes application code.
- Describe the relationship between a Lambda function, an event, and a handler.
- Explain the benefits and limitations of serverless execution.
- Identify the configuration and resource considerations for a Lambda function.
- Explain how permissions and logging apply to Lambda.
- Describe why the Scanner must be designed to handle independent and potentially repeated executions.

## 1. What Is AWS Lambda?

AWS Lambda is a serverless compute service.

Serverless does not mean that servers do not exist. It means AWS manages the underlying compute infrastructure so that developers do not need to provision, maintain, or scale servers themselves.

With Lambda, you deploy code as a function. AWS executes that function when an event invokes it.

For example, a Lambda function might execute when:

- An HTTP request is received through an API Gateway.
- A message becomes available in an SQS queue.
- An object is created in an S3 bucket.
- A scheduled event occurs.
- Another AWS service invokes the function.

The application does not need to keep a server running while it waits for work.

### Benefits

Lambda provides several benefits:

- **Managed infrastructure:** AWS manages the servers and execution environment.
- **Automatic scaling:** Lambda can run multiple instances of a function as demand increases, subject to configured and account-level concurrency limits.
- **Event-driven execution:** Functions run in response to events rather than continuously polling for work themselves.
- **Usage-based pricing:** Billing is based primarily on requests and execution duration, with additional considerations such as allocated memory and other applicable charges.
- **Integration with AWS services:** Lambda integrates with services such as SQS, S3, API Gateway, and CloudWatch.

### Limitations

Lambda also introduces constraints that must be considered:

- Each invocation has a maximum execution duration.
- Memory and other execution resources are configured for the function.
- Execution environments are not permanent.
- A function may execute more than once for the same logical unit of work.
- Multiple instances may execute concurrently.
- Local filesystem and in-memory state should not be treated as durable storage.

These characteristics influence how the Scanner must be designed.

## 2. Lambda Functions and Handlers

A Lambda function is the unit of code deployed to AWS Lambda.

Each function has an entry point known as its handler. The handler receives an event, processes it, and returns a result or an error according to the function's invocation model.

Conceptually, a Lambda function performs the following operations:

1. AWS invokes the function.
2. The function receives an event.
3. The handler validates and processes the event.
4. The function performs any required operations.
5. The invocation completes successfully or reports an error.

For the Scanner, the event will eventually represent a message containing the job identifier and submitted content.

The handler will be responsible for coordinating the Scanner's processing steps. The actual PII detection logic should remain separate from the infrastructure-specific event-handling code.

This separation makes the scanning logic easier to test independently.

### Handler Responsibilities

The Scanner's Lambda handler will eventually need to:

- Receive the event.
- Extract and validate the Scanner input.
- Coordinate content decoding and scanning.
- Communicate with the DB Service.
- Report whether processing completed successfully.

The handler should not contain unrelated responsibilities such as client authentication, duplicate submission detection, or direct database access.

## 3. Lambda Execution Environments

Lambda runs functions inside managed execution environments.

An execution environment provides the runtime and resources required to execute the function.

AWS may reuse an execution environment for subsequent invocations. However, an application must not assume that the same environment will always be reused.

This has several important consequences.

### In-Memory State

A Lambda function may use memory while processing an invocation.

For example, the Scanner may temporarily hold decoded content and intermediate findings in memory.

However, memory must not be used as durable storage. A later invocation may execute in a different environment and will not necessarily have access to the previous invocation's memory.

### Local Filesystem

Lambda provides temporary local storage within its execution environment.

This storage can be useful for temporary processing, but it must not be treated as permanent storage or as a way to share data between independent function executions.

The Scanner should not rely on local files to preserve job state or results.

### Stateless Design

The Scanner should be designed so that each invocation can operate independently.

Persistent job state belongs in the DB Service, not in the Lambda execution environment.

This is especially important because Lambda can execute multiple instances of the Scanner at the same time.

## 4. Lambda Configuration

A Lambda function requires configuration that determines how it executes.

Important settings include the following.

| Setting               | Description                                                                                       |
|-----------------------|---------------------------------------------------------------------------------------------------|
| Runtime               | The language runtime used to execute the function.                                                |
| Handler               | The function entry point invoked by Lambda.                                                       |
| Memory                | The memory allocated to the execution environment.                                                |
| Timeout               | The maximum duration permitted for an invocation.                                                 |
| Environment variables | Configuration values made available to the function.                                              |
| Execution role        | The IAM role defining the AWS permissions available to the function.                              |
| Concurrency           | The number of function invocations that may execute simultaneously, subject to applicable limits. |

These settings affect the Scanner's performance, cost, security, and reliability.

### Runtime

The course application uses Go as its primary programming language.

AWS Lambda supports Go through its provided runtime interfaces and deployment options. The specific runtime and deployment approach should be selected when the Scanner implementation is developed.

### Memory and Timeout

The Scanner's resource requirements depend on the size of submitted content and the complexity of the detection logic.

A function with insufficient memory may fail or perform poorly. A timeout that is too short may prevent a scan from completing.

A timeout that is unnecessarily long may also increase the time a failed operation occupies execution resources.

These settings should be selected using realistic workload expectations and adjusted through testing and monitoring.

### Environment Variables

Environment variables allow configuration to be supplied without embedding environment-specific values in application code.

For example, a Scanner might need the DB Service endpoint or other non-secret configuration values.

Environment variables must not be treated as a secure location for arbitrary sensitive information. Secrets should be managed through an appropriate secrets-management mechanism, with access controlled through IAM.

## 5. Security and Permissions

AWS uses Identity and Access Management (IAM) to control access to AWS resources.

A Lambda function executes using an IAM execution role.

The execution role determines which AWS operations the function is permitted to perform.

For example, the Scanner may need permission to:

- Receive messages through its configured SQS integration.
- Access the logging facilities required for operational monitoring.
- Retrieve configuration or secrets when explicitly required.

The function should receive only the permissions necessary to perform its responsibilities.

This is known as the principle of least privilege.

The Scanner should not receive permissions to access the application's database directly. All persistent job operations must go through the DB Service.

Credentials and secrets must not be hardcoded in the function or written to logs.

## 6. Logging and Monitoring

A distributed application needs visibility into the behavior of its individual components.

AWS Lambda integrates with Amazon CloudWatch for logging and monitoring.

CloudWatch can be used to examine function execution logs, invocation counts, errors, duration, and other operational metrics.

The Scanner should produce structured logs that help developers identify:

- Which job is being processed.
- Which processing stage is executing.
- Whether processing completed successfully.
- Whether the DB Service update succeeded.
- Whether an invocation failed or timed out.

The existing privacy requirements continue to apply.

The Scanner must never log:

- Original submitted content.
- Base64-encoded content.
- Detected PII values.
- Internal fingerprints.
- API keys, credentials, or secrets.

Monitoring should help identify operational problems without exposing sensitive application data.

## 7. Applying Lambda to the Scanner

The Scanner is a good candidate for Lambda because its workload is event-driven.

It does not need to run continuously waiting for new jobs. Instead, it can execute when work becomes available.

The proposed responsibilities are:

1. Receive a work event.
2. Validate the event.
3. Process the submitted content.
4. Produce findings without exposing PII values.
5. Update the job through the DB Service.
6. Complete the invocation according to the configured message-processing behavior.

The relationship between Lambda and Amazon SQS will be explored in the next lesson.

For now, understand that Lambda provides the compute environment, while a separate messaging service will provide the mechanism for delivering work.

The Scanner's design must account for independent invocations, concurrent execution, execution limits, and the possibility of repeated processing.

## Exercise: Document the Lambda Design

Create a design document named:

`design/scanner-lambda.md`

Your document must include the following sections.

### 1. Lambda Overview

Explain:

- Why Lambda is appropriate for the Scanner.
- How event-driven execution differs from running a continuously available server.
- The benefits and limitations relevant to this application.

### 2. Function Responsibilities

Document the responsibilities of the Scanner's Lambda handler.

Identify which responsibilities belong to the Scanner's processing logic and which belong to the handler or execution environment.

### 3. Configuration Requirements

Identify the configuration settings that will need to be established for the Scanner.

For each setting, explain its purpose and any considerations that may affect its value.

You do not need to choose final memory or timeout values.

### 4. Execution and State

Explain:

- Why each invocation must be able to operate independently.
- Why in-memory state cannot be used as persistent job storage.
- Why multiple Scanner instances must be able to execute concurrently.
- Why processing must account for repeated invocations.

### 5. Security and Monitoring

Document:

- The AWS permissions the Scanner is likely to require.
- Why the Scanner must not access the database directly.
- How logs and metrics will support operations.
- Which information must never be logged.

### 6. Outstanding Design Decisions

Identify any Lambda-specific decisions that must be finalized before implementation.

Explain why each decision matters.

## Submission Requirements

Commit `design/scanner-lambda.md` to your module branch.

Your document should describe how Lambda will support the Scanner without introducing implementation details that have not yet been established.

## Completion Criteria

- [ ] Lambda's role in the application is explained.
- [ ] Function and handler responsibilities are documented.
- [ ] Required configuration settings are identified.
- [ ] Stateless and concurrent execution considerations are documented.
- [ ] Security and least-privilege requirements are identified.
- [ ] Logging and monitoring requirements are documented.
- [ ] Outstanding design decisions are identified.
- [ ] Work is committed to the module branch.

| [← Previous: Lesson 02](02-identifying-possible-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-introduction-to-amazon-sqs.md) |
|:-----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|------------------------------------------------------:|
