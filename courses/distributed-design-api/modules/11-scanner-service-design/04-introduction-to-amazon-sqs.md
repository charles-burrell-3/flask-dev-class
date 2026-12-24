| [← Previous: Lesson 03](03-introduction-to-aws-lambda.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-scanner-service-workflow.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|

# Module 11: Scanner Service Design
## Lesson 04: Introduction to Amazon SQS

## Overview

The Scanner service processes jobs asynchronously. The PII Service Interface accepts submissions and places work into a message queue rather than waiting for the Scanner to complete processing.

Amazon Simple Queue Service (SQS) is a managed message-queuing service provided by AWS. It allows application components to communicate without needing to be available at the same time.

In this application, SQS will act as the communication mechanism between the PII Service Interface and the Scanner. AWS Lambda will execute the Scanner when messages become available.

This lesson introduces SQS, explains how messages are delivered and processed, and examines the reliability considerations involved in using a queue.

## Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of Amazon SQS.
- Describe how producers and consumers interact with a queue.
- Distinguish between standard and FIFO queues.
- Explain message visibility, acknowledgement, and deletion.
- Describe how retries and dead-letter queues work.
- Explain how SQS integrates with AWS Lambda.
- Identify the reliability and privacy considerations for the Scanner queue.

## 1. What Is Amazon SQS?

Amazon SQS is a fully managed message-queuing service.

A queue provides a temporary holding area for messages that one application component wants another component to process.

The component that sends a message is called the **producer**. The component that receives and processes a message is called the **consumer**.

The producer and consumer do not need to execute at the same time.

For example:

1. The PII Service Interface accepts a submission.
2. It creates or retrieves the associated job through the DB Service.
3. It sends a message to SQS.
4. SQS holds the message until it can be processed.
5. The Scanner receives the message and processes the submitted content.
6. The Scanner updates the job through the DB Service.

The PII Service Interface does not need to wait for the Scanner to finish.

### Benefits of SQS

SQS provides several benefits:

- **Decoupling:** Producers and consumers do not need to know how each other is implemented.
- **Asynchronous processing:** Work can be queued and processed later.
- **Buffering:** Messages can accumulate when consumers are temporarily unavailable.
- **Scalability:** Consumers can process multiple messages concurrently.
- **Reliability:** Messages remain available for processing until successfully handled or otherwise removed according to the queue configuration.

SQS is particularly useful when application components have different processing requirements or availability characteristics.

## 2. Standard and FIFO Queues

SQS provides two primary queue types: Standard and FIFO (First-In, First-Out).

### Standard Queues

Standard queues provide high throughput and support a large number of concurrent message-processing operations.

However, Standard queues provide at-least-once delivery. A message may be delivered more than once.

Message ordering is not guaranteed. Messages may be received in a different order from the order in which they were sent.

This means consumers must be designed to handle duplicate messages and should not depend on receiving messages in a particular order.

### FIFO Queues

FIFO queues provide ordering guarantees and deduplication features.

Messages are processed in the order established by their message group, subject to the queue's FIFO behavior.

FIFO queues are useful when message ordering is important.

However, FIFO deduplication does not eliminate the need for application-level idempotency. A message may still require safe handling if processing is repeated after a failure or visibility timeout.

### Choosing a Queue Type

For the Scanner, the most important considerations are:

- Whether message ordering is required.
- Whether high throughput is important.
- How duplicate message delivery will be handled.
- Whether the Scanner can process jobs independently.

The Scanner should not depend on messages arriving in a particular order. Each message identifies its own job, and the DB Service is responsible for maintaining persistent job state.

You will evaluate the appropriate queue type as part of the exercise.

## 3. Sending and Receiving Messages

SQS messages are sent to a queue by a producer and received by a consumer.

A producer sends a message containing the information required by the consumer.

For this application, the message contract established in Lesson 01 is:

```json
{
  "job_id": "job-12345",
  "content": "VGhpcyBpcyBhIHNhbXBsZSBkb2N1bWVudC4="
}
```

The message contains the job identifier and Base64-encoded submitted content.

It must not contain:

- The internal fingerprint.
- Country codes.
- Client credentials.
- API keys or secrets.

The Scanner uses the job identifier to associate its processing results with the correct job through the DB Service.

### Message Size

SQS imposes a maximum message size. The limit must be considered when deciding whether submitted content should be included directly in the message.

If submitted content can exceed the applicable SQS message-size limit, the architecture will need an alternative approach, such as placing the content in protected storage and sending a reference in the message.

For this course, the initial design uses the established message contract. Any change to that contract must be documented and reflected consistently in the application design.

## 4. Message Visibility and Acknowledgement

Receiving a message from SQS does not immediately remove it from the queue.

Instead, SQS makes the message temporarily invisible to other consumers. This period is called the **visibility timeout**.

The purpose of the visibility timeout is to give the consumer time to process the message without another consumer receiving it simultaneously.

The general processing sequence is:

1. The consumer receives a message.
2. SQS makes the message invisible.
3. The consumer processes the message.
4. The consumer deletes the message after successful processing.
5. The message is permanently removed from the queue.

Deleting the message is the acknowledgement that processing has completed.

### Visibility Timeout

The visibility timeout must be long enough to allow normal processing to complete.

If the timeout expires before the message is deleted, the message becomes available for another consumer.

This can result in duplicate processing.

For example, a Scanner might successfully update the DB Service but fail before deleting the message. When the visibility timeout expires, another invocation may receive the same message.

This is why the Scanner must be designed to handle repeated delivery safely.

### Acknowledgement Rules

For this application, the message must only be acknowledged after the job's final processing outcome has been persisted successfully.

| Situation                                              | Expected Behavior               |
|--------------------------------------------------------|---------------------------------|
| Scan succeeds and results are persisted                | Acknowledge the message.        |
| Permanent processing error is recorded as a failed job | Acknowledge the message.        |
| DB Service update fails                                | Do not acknowledge the message. |
| Scanner terminates before persisting the outcome       | Do not acknowledge the message. |

A message must not be deleted simply because the Scanner started processing it.

## 5. Retries and Dead-Letter Queues

Messages may need to be processed more than once.

For example, a message may become available again because:

- The Scanner encountered a transient error.
- The DB Service was temporarily unavailable.
- The Lambda invocation timed out.
- The execution environment terminated unexpectedly.
- The message visibility timeout expired before acknowledgement.

SQS supports repeated delivery, allowing failed processing attempts to be retried.

### Receive Count

SQS tracks how many times a message has been received without being successfully deleted.

A queue can be configured with a maximum receive count.

When a message exceeds that count, it can be moved to a **dead-letter queue (DLQ)**.

### Dead-Letter Queues

A dead-letter queue stores messages that could not be successfully processed within the configured retry policy.

A DLQ provides a way to:

- Identify repeatedly failing messages.
- Investigate processing failures.
- Prevent problematic messages from continuously consuming processing resources.
- Support controlled recovery or reprocessing.

A DLQ does not automatically resolve the underlying error. Operational procedures are still needed to investigate and decide what should happen to messages stored there.

The Scanner design must account for messages reaching the DLQ without exposing their submitted content through logs or operational tooling.

## 6. Integrating SQS with AWS Lambda

AWS Lambda can be configured to consume messages from an SQS queue.

This integration uses an event source mapping.

The event source mapping polls the queue and invokes the Lambda function with batches of messages.

The Lambda function receives the messages as an event and processes them through its handler.

The general workflow is:

1. The PII Service Interface sends a message to SQS.
2. SQS stores the message.
3. Lambda's event source mapping retrieves available messages.
4. Lambda invokes the Scanner function.
5. The Scanner processes the messages.
6. Lambda reports the invocation outcome.
7. SQS removes successfully processed messages according to the integration's acknowledgement behavior.

### Batch Processing

An SQS event source mapping can deliver multiple messages in a single Lambda invocation.

This introduces an important design consideration: a batch may contain several independent jobs.

The Scanner must not assume that every message in a batch will succeed or fail together.

AWS Lambda supports partial batch responses for SQS event source mappings. This allows a function to identify messages that failed processing so that unsuccessful messages can be retried without unnecessarily retrying every message in the batch.

The design must explicitly consider how individual message failures are reported.

### Concurrency

Lambda can execute multiple instances of the Scanner concurrently.

This allows the application to process multiple jobs at the same time.

However, concurrency must be considered alongside:

- DB Service capacity.
- SQS queue depth.
- Lambda concurrency limits.
- Submitted content size.
- Processing duration.

Increasing concurrency does not necessarily improve overall throughput if another component becomes the bottleneck.

## 7. Reliability and Privacy Considerations

SQS helps make the application more resilient, but it does not guarantee that each message will be processed exactly once.

The Scanner must be designed for at-least-once delivery and repeated processing.

The application must also maintain its privacy requirements.

In particular:

- Never log the complete message body.
- Never log submitted content or its Base64 representation.
- Never expose detected PII values.
- Never include internal fingerprints in queue messages.
- Restrict access to the queue using IAM.
- Encrypt messages at rest and use secure transport.
- Limit access to dead-letter queues.
- Establish retention and recovery procedures for messages.

The message queue is part of the application's sensitive data-handling boundary. Access to messages must be restricted to the components that need them.

## Exercise: Document the SQS Design

Create a design document named:

`design/scanner-queue.md`

Your document must include the following sections.

### 1. Queue Overview

Explain:

- Why SQS is appropriate for the Scanner.
- The responsibilities of the producer and consumer.
- How asynchronous processing benefits the application.

### 2. Queue Type

Evaluate Standard and FIFO queues.

Document:

- Whether message ordering is required.
- The importance of throughput.
- How duplicate delivery will be handled.
- Which queue type you recommend and why.

### 3. Message Contract

Document the message structure established in Lesson 01.

Include:

- Field names and data types.
- Required fields.
- Message-size considerations.
- Information that must never be included.

### 4. Message Processing

Explain:

- How message visibility works.
- When a message should be acknowledged.
- What happens when processing fails.
- Why the visibility timeout matters.

### 5. Retry and Dead-Letter Strategy

Document:

- Which errors should result in retries.
- How the maximum receive count will be used.
- When messages should be moved to a DLQ.
- How failed messages will be investigated and recovered.

You do not need to select final timeout or retry values.

### 6. Lambda Integration

Explain:

- The role of the event source mapping.
- How Lambda receives messages.
- How batch processing works.
- How partial batch failures should be handled.
- How concurrency affects the Scanner and DB Service.

### 7. Security and Privacy

Document:

- Queue access permissions.
- Encryption requirements.
- Logging restrictions.
- DLQ access and retention considerations.

## Submission Requirements

Commit `design/scanner-queue.md` to your module branch.

Your document should explain how SQS will deliver work to the Scanner and how the application will handle message delivery failures.

Do not implement or provision the queue in this lesson.

## Completion Criteria

- [ ] The purpose of SQS is explained.
- [ ] Standard and FIFO queues are evaluated.
- [ ] The queue message contract is documented.
- [ ] Message visibility and acknowledgement are explained.
- [ ] Retry and DLQ behavior is documented.
- [ ] Lambda event source mapping is explained.
- [ ] Batch processing and partial failures are considered.
- [ ] Security and privacy requirements are documented.
- [ ] Work is committed to the module branch.

## Additional Reference

Use the official AWS documentation when researching SQS and Lambda integration:

- [Amazon Simple Queue Service Developer Guide](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html)
- [Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html)
- [Configuring an SQS dead-letter queue](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)

| [← Previous: Lesson 03](03-introduction-to-aws-lambda.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-scanner-service-workflow.md) |
|:----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------------------------:|
