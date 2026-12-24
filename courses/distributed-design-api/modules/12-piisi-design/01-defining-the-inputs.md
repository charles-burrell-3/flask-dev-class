| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-defining-the-outputs.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|

# Module 12: PIISI Design
## Lesson 01: Defining the Inputs

## Overview

The PII Service Interface (PIISI) is the client-facing entry point for the PII detection application.

Clients interact with PIISI to submit content for scanning and retrieve the status and results of submitted jobs.

Before defining the API responses or documenting the interface in OpenAPI, you must establish exactly what information clients are required to provide.

In this lesson, you will identify the client-facing operations and define their input requirements.

## Learning objectives

By the end of this lesson, you should be able to:

- Identify the operations exposed by PIISI.
- Define the input required to submit content for scanning.
- Define the input required to retrieve a job.
- Identify the HTTP headers required by the API.
- Distinguish client-supplied information from information generated internally.
- Apply the application's privacy requirements to API inputs.

## 1. PIISI responsibilities

PIISI coordinates communication between clients and the application's internal services.

Its responsibilities include:

1. Accepting client submissions.
2. Validating incoming requests.
3. Calculating an internal fingerprint of submitted content.
4. Checking whether the content has already been submitted.
5. Creating or retrieving a job through the DB Service.
6. Publishing a message to Amazon SQS when scanning is required.
7. Providing clients with access to job status and results.

PIISI does not scan submitted content itself. That responsibility belongs to the Scanner Service.

PIISI also does not communicate directly with DynamoDB or any other persistent storage. All persistent storage operations must go through the DB Service.

## 2. Client-facing operations

The PIISI API must support two primary operations.

| Operation      | Purpose                                                                 | Client input            |
|----------------|-------------------------------------------------------------------------|-------------------------|
| Submit content | Requests that submitted content be scanned for PII.                     | Base64-encoded content. |
| Retrieve job   | Retrieves the current status and results of a previously submitted job. | Job identifier.         |

These operations form the basis of the client-facing API contract.

The HTTP methods and resource paths will be finalized in the OpenAPI lesson. For now, focus on the information required by each operation.

## 3. Submitting content

The submission operation accepts text that the client wants scanned for supported PII.

The content must be provided as a Base64-encoded string.

The submission request contains one required field:

| Field     | Type   | Required | Description                        |
|-----------|--------|----------|------------------------------------|
| `content` | string | Yes      | Base64-encoded text to be scanned. |

Example request:

```json
{
  "content": "VGhpcyBpcyBhIHNhbXBsZSBkb2N1bWVudC4="
}
```

The client is responsible for converting the content into Base64 before submitting it.

### Submitting a local file

If a client application supports submitting a local file, the client must:

1. Read the file from the client's local filesystem.
2. Convert the file contents into Base64.
3. Submit the encoded content to PIISI.

PIISI must never attempt to read a file path from the client's computer.

Binary file processing and OCR are outside the scope of this application. The supported input is text content.

### Why Base64?

Base64 represents binary data as text characters, making it suitable for inclusion in a JSON request.

Base64 does not encrypt or protect the submitted content. The API must use HTTPS, and the application must follow its established privacy requirements when handling the content.

## 4. Retrieving a job

After a client submits content, PIISI provides a job identifier.

The client uses this identifier to retrieve the current job status and results.

The retrieval operation requires:

| Field    | Type   | Required | Description                     |
|----------|--------|----------|---------------------------------|
| `job_id` | string | Yes      | Identifies the job to retrieve. |

The job identifier is supplied as part of the request's resource path rather than in a JSON request body.

For example:

```text
/jobs/job-12345
```

The job identifier is treated as an opaque value. Clients do not need to know how it is generated or how the job is stored.

PIISI uses the identifier to retrieve the job through the DB Service.

## 5. Request headers

PIISI uses HTTP headers to authenticate clients and identify the format of requests and responses.

| Header         | Purpose                                               |
|----------------|-------------------------------------------------------|
| `X-API-KEY`    | Supplies the API key used to authenticate the client. |
| `Accept`       | Indicates the response format expected by the client. |
| `Content-Type` | Indicates the format of the submitted request body.   |

The API uses JSON for request and response bodies.

The API key must never be included in the request body, application logs, SQS messages, or job records.

The detailed authentication behavior and the HTTP responses for missing or invalid headers will be addressed in the lessons covering outputs and errors.

## 6. Internal information

Some information required by PIISI is generated internally or obtained from other services. It is not part of the client-facing input contract.

### Fingerprints

PIISI calculates a fingerprint of submitted content to identify duplicate submissions.

The fingerprint is used internally when communicating with the DB Service.

Clients must not supply a fingerprint, and PIISI must never return it in an API response.

The fingerprint must not be included in the SQS message sent to the Scanner Service.

### Job status and results

Clients do not supply a job status or scanning results.

PIISI obtains these values from the DB Service when retrieving a job. The Scanner Service is responsible for processing content and updating the job with its results.

### Country codes

The client must not supply a country code to control which PII categories are scanned.

The application detects the supported PII categories consistently across its established scope, which includes the United States, Canada, and Mexico.

The API must not expose country-specific detection controls.

## 7. Privacy requirements

The PIISI input contract must support the application's privacy requirements.

The API must never expose:

- Original submitted content.
- The Base64 representation of submitted content.
- Detected PII values.
- Internal fingerprints.
- Credentials or secrets.

The API must not accept internal implementation details such as database attributes, Scanner Service results, or job status from clients.

The submitted content must not be persisted or logged by PIISI. It may be held temporarily in memory while the fingerprint is calculated and the message is prepared for the queue.

## 8. Exercise: Document the PIISI input contract

Create the following document:

```text
design/piisi-inputs.md
```

Document the input requirements for the PIISI API.

Your document must include the following sections.

### A. API operations

Identify the client-facing operations and explain the purpose of each.

### B. Submission input

Document the submission request, including:

- Field name.
- Data type.
- Whether the field is required.
- Description.
- Encoding requirements.

Include a JSON request example.

### C. Job retrieval input

Document the job identifier required to retrieve an existing job.

Explain how the client supplies the identifier.

### D. Request headers

Document the required request headers and their purposes.

### E. Internal information

Identify information that PIISI calculates or obtains internally.

Explain why clients must not supply or receive this information.

### F. Privacy requirements

Document how the input contract prevents clients from supplying or retrieving internal data and sensitive information.

## Completion criteria

Your work is complete when:

- [ ] Both client-facing operations are documented.
- [ ] The submission input contract is defined.
- [ ] The job retrieval input is defined.
- [ ] Request headers are documented.
- [ ] Internal information is distinguished from client-supplied information.
- [ ] Privacy requirements are documented.
- [ ] The document is consistent with the existing Scanner Service and DB Service designs.

## Next lesson

In the next lesson, you will define the outputs returned by PIISI, including the response to a submission request and the response when retrieving a job's status and results.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-defining-the-outputs.md) |
|:----------------------------------|:------------------------------------------------:|------------------------------------------------:|
