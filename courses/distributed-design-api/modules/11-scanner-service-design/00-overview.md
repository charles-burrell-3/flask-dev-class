# Module 11: Scanner Service Design

## Overview

In this module, you will design the Scanner service responsible for processing submitted content and identifying personally identifiable information (PII).

The Scanner is an asynchronous component of the application. It receives work from a message queue, processes the submitted content, and uses the DB Service to update the associated job with its processing status and results.

You will first define the Scanner's inputs and outputs, then identify the errors it may encounter. You will also learn about AWS Lambda and Amazon SQS, the AWS services that will support the Scanner's execution and message processing.

The module concludes by bringing these concepts together in an end-to-end Scanner service workflow.

This module focuses on design. You will document the expected behavior and interactions of the Scanner rather than implement or deploy the service.

## Learning Objectives

By the end of this module, you should be able to:

- Define the Scanner's input and output contracts.
- Identify errors that can occur during message processing, scanning, and persistence.
- Explain how AWS Lambda supports event-driven application components.
- Explain how Amazon SQS supports asynchronous message processing.
- Describe how the Scanner interacts with the message queue and DB Service.
- Design a workflow that accounts for retries, duplicate message delivery, and processing failures.

## Lessons

| Lesson | Topic                         | Description                                                                                       |
|--------|-------------------------------|---------------------------------------------------------------------------------------------------|
| 01     | Defining the Input and Output | Specify the information the Scanner receives and the results it produces.                         |
| 02     | Identifying Possible Errors   | Identify potential errors and determine how the Scanner should handle them.                       |
| 03     | Introduction to AWS Lambda    | Explore Lambda's execution model and how it can run the Scanner.                                  |
| 04     | Introduction to Amazon SQS    | Understand queues, messages, delivery behavior, retries, and dead-letter queues.                  |
| 05     | Scanner Service Workflow      | Combine the service contracts and AWS components into an end-to-end workflow.                     |
| 06     | Review                        | Review the design and verify that the Scanner's responsibilities and interactions are documented. |

## Application Context

The Scanner is responsible for processing submitted content and identifying the supported PII categories:

- National ID numbers
- Passport numbers
- Driver's license numbers

The Scanner does not accept requests directly from clients. Instead, it receives messages through the application's message queue.

The Scanner must use the DB Service to retrieve or update job information. It must not communicate directly with the database.

The existing application design establishes the following constraints:

- The queue message must not contain the internal fingerprint used for duplicate detection.
- Country codes are not included in queue messages.
- The Scanner must never persist or return detected PII values.
- Findings contain only the PII type and its location in the submitted content.
- The Scanner must not log submitted content, Base64-encoded content, detected PII, or other sensitive information.
- A queue message should only be acknowledged after the corresponding job update has been successfully persisted.

These constraints must be considered throughout the module.

## Development Workflow

Before beginning the module, make sure your previous module has been completed and merged into `main`.

Update your local repository and create a new branch for this module:

```bash
git switch main
git pull origin main
git switch -c module-11-scanner-service
```

Complete each lesson in sequence. Keep your design documentation under version control and commit your work as you progress.

Do not push development work directly to `main`. The module review will provide instructions for submitting and merging your work.

## Module Deliverables

By the end of this module, your repository should contain documentation describing:

1. The Scanner's input and output contracts.
2. The possible errors and their expected handling.
3. How AWS Lambda will execute the Scanner.
4. How Amazon SQS will deliver work to the Scanner.
5. The end-to-end Scanner service workflow, including interactions with the DB Service and message queue.

Your design should be consistent with the API and DB Service contracts established in earlier modules.

## Completion Criteria

This module is complete when:

- The Scanner's inputs and outputs are clearly defined.
- Potential errors and their handling are documented.
- The roles of AWS Lambda and Amazon SQS are understood and incorporated into the design.
- The complete Scanner workflow is documented.
- The design respects the application's privacy and data-handling requirements.
- All work has been committed, pushed, reviewed, and merged into `main`.

## The lessons

| Lesson | Topic                                                                | You'll install |
|--------|----------------------------------------------------------------------|----------------|
| 01     | [Defining the Input and Output](01-defining-the-input-and-output.md) | Nothing        |
| 02     | [Identifying Possible Errors](02-identifying-possible-errors.md)     | Nothing        |
| 03     | [Introduction to AWS Lambda](03-introduction-to-aws-lambda.md)       | Nothing        |
| 04     | [Introduction to Amazon SQS](04-introduction-to-amazon-sqs.md)       | Nothing        |
| 05     | [Scanner Service Workflow](05-scanner-service-workflow.md)           | Nothing        |
| 06     | [Review](06-review.md)                                               | Nothing        |
