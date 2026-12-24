| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-identifying-possible-errors.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------------------:|

# Module 11: Scanner Service Design
## Lesson 01: Defining the Input and Output

## Overview

The Scanner service processes submitted content to identify personally identifiable information (PII).

Unlike the PII Service Interface, the Scanner does not receive requests directly from clients. It receives work asynchronously through a message queue. After processing the content, it uses the DB Service to update the corresponding job.

Before deciding how the Scanner will be implemented, you must define its input and output contracts.

This lesson focuses on the information exchanged between the queue, Scanner, and DB Service. It does not require you to implement the Scanner or select a specific AWS service.

## Learning Objectives

By the end of this lesson, you should be able to:

- Identify the information required by the Scanner to process a job.
- Define the Scanner's input contract.
- Define the structure of the Scanner's results.
- Explain how the Scanner communicates results and status changes to the DB Service.
- Identify information that must never be included in Scanner inputs, outputs, or logs.

## 1. Understanding the Scanner's Responsibilities

The Scanner has four primary responsibilities:

1. Receive a job for processing.
2. Decode and inspect the submitted content.
3. Identify supported PII and record its location.
4. Update the job through the DB Service.

The Scanner is not responsible for accepting client requests, calculating fingerprints, detecting duplicate submissions, or communicating directly with the database.

The Scanner must support these PII categories:

| PII Type          | Description                     |
|-------------------|---------------------------------|
| `national_id`     | National identification numbers |
| `passport_number` | Passport numbers                |
| `drivers_license` | Driver's license numbers        |

Detection must be consistent across the supported categories and must not depend on the country in which the application is operating.

## 2. Defining the Input

The Scanner receives a message representing work that needs to be processed.

At a minimum, it needs:

- A job identifier.
- The submitted content, encoded as Base64.

The job identifier allows the Scanner to associate its results with the correct job through the DB Service.

The submitted content is Base64 encoded because the application accepts encoded text from clients. The Scanner must decode this content before inspecting it.

### Input Contract

The initial input contract is:

| Field     | Type   | Required | Description                         |
|-----------|--------|----------|-------------------------------------|
| `job_id`  | String | Yes      | Identifies the job being processed. |
| `content` | String | Yes      | Base64-encoded submitted text.      |

An example message:

```json
{
  "job_id": "job-12345",
  "content": "VGhpcyBpcyBhIHNhbXBsZSBkb2N1bWVudC4="
}
```

This example illustrates the proposed message structure. It does not prescribe the eventual AWS message format.

### Input Restrictions

The message must not contain:

- The internal fingerprint.
- Country codes.
- Client credentials or API keys.
- Additional copies of information that can be retrieved through the DB Service.

The Scanner must not attempt to read a file from the client's local filesystem. If a client submits a file, the client is responsible for reading and encoding its contents before submission.

Binary file processing and OCR are outside the scope of this application.

## 3. Defining the Output

The Scanner produces a collection of findings.

Each finding identifies:

- The category of PII detected.
- The location of that finding within the submitted content.

The Scanner must never return or persist the actual PII value.

### Finding Structure

A finding has the following structure:

```json
{
  "type": "national_id",
  "location": {
    "line_number": 2,
    "start_index": 10,
    "end_index": 20
  }
}
```

The location fields have the following meanings:

| Field         | Description                                            |
|---------------|--------------------------------------------------------|
| `line_number` | The line containing the finding.                       |
| `start_index` | The starting position of the finding within that line. |
| `end_index`   | The ending position of the finding within that line.   |

You must explicitly document whether line numbers and character indexes are zero-based or one-based, and whether `end_index` is inclusive or exclusive. Do not leave these conventions ambiguous.

### Results Structure

The Scanner's complete results are represented as an object containing a `findings` array.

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
    },
    {
      "type": "passport_number",
      "location": {
        "line_number": 4,
        "start_index": 45,
        "end_index": 57
      }
    }
  ]
}
```

When no PII is detected, the Scanner must still produce a valid results object:

```json
{
  "findings": []
}
```

The results structure must remain consistent regardless of whether findings are present.

## 4. Updating the Job

The Scanner does not write directly to the database. It uses the DB Service's existing Update job operation.

The operation requires:

- `job_id`
- `status`

It optionally accepts:

- `results`
- `error`

The Scanner must use this operation to communicate the outcome of processing.

The expected successful processing sequence is:

1. Receive the job.
2. Decode and inspect the submitted content.
3. Construct the results object.
4. Update the job with status `completed` and the results.
5. Allow the message to be acknowledged after the DB Service confirms that the update was persisted.

If processing fails, the Scanner must use the appropriate failure status and error information where applicable. The next lesson will examine possible errors and how they should be handled.

Remember that the job's `error` field must always be an object. When there is no error, it is represented by an empty object:

```json
{}
```

The job's polling response must continue to include `job_id`, `status`, `results`, and `error`, regardless of its status.

## 5. Privacy and Data Handling

The Scanner processes potentially sensitive content. Its input, output, logging, and persistence behavior must respect the application's privacy requirements.

The following rules are mandatory:

- Never include detected PII values in findings.
- Never store the original submitted content.
- Never store the Base64 representation of submitted content.
- Never include the fingerprint in the queue message.
- Never log submitted content or detected PII.
- Never include credentials, secrets, or API keys in messages or logs.

The Scanner may temporarily hold submitted content in memory while processing it. It must not retain that content after processing is complete.

## Exercise: Document the Scanner Contract

Create a design document named:

`design/scanner-contract.md`

Document the Scanner's input and output contracts.

Your document must include the following sections.

### 1. Input Contract

Document:

- Every input field.
- Its data type.
- Whether it is required.
- Its purpose.
- Any validation requirements.

Include an example input message.

### 2. Output Contract

Document:

- The structure of a finding.
- The supported PII categories.
- The meaning and indexing conventions of each location field.
- The structure of the complete results object.
- The representation of an empty results collection.

Include examples with and without findings.

### 3. DB Service Interaction

Document:

- Which DB Service operation the Scanner uses.
- Which fields are required.
- Which fields are optional.
- How successful processing is recorded.
- How unsuccessful processing will be represented.

Do not create a new DB Service operation. Use the contract established in the previous modules.

### 4. Privacy Requirements

Document the information that must not be included in messages, results, persistent storage, or logs.

### 5. Design Decisions

Identify any decisions that still need to be resolved before implementation. Explain why each decision matters.

## Submission Requirements

Commit `design/scanner-contract.md` to your module branch.

Your document should be sufficiently detailed that another developer could implement the Scanner's input and output handling without having to make assumptions about the contract.

## Completion Criteria

- [ ] Input fields, types, and requirements are documented.
- [ ] Input message example is provided.
- [ ] Finding structure is documented.
- [ ] Location indexing conventions are explicitly defined.
- [ ] Results structure is documented, including the empty case.
- [ ] DB Service interaction follows the existing Update job contract.
- [ ] Privacy requirements are documented.
- [ ] Outstanding design decisions are identified.
- [ ] Work is committed to the module branch.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-identifying-possible-errors.md) |
|:----------------------------------|:------------------------------------------------:|-------------------------------------------------------:|
