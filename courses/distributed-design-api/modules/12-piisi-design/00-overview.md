# Module 12: PIISI Design

## Overview

In this module, you will design the **PII Service Interface (PIISI)**, the client-facing API for the PII detection application.

PIISI is responsible for accepting client submissions, coordinating job creation through the DB Service, publishing work to Amazon SQS, and allowing clients to retrieve job status and results.

Unlike the Scanner Service, which processes submitted content asynchronously, PIISI handles the application's external HTTP requests. Its API must provide a clear and consistent contract for clients while keeping internal implementation details private.

You will define the API inputs and outputs, identify possible errors, and document the complete interface using OpenAPI.

This module is design-focused. You will not implement or deploy PIISI.

## Learning objectives

By the end of this module, you should be able to:

- Identify the responsibilities of a client-facing service in a distributed application.
- Define API request inputs and response outputs.
- Identify and categorize errors that can occur when handling client requests.
- Apply HTTP and API design principles to a service interface.
- Document an API using the OpenAPI specification.
- Ensure an API contract is consistent with the application's existing architecture and privacy requirements.

## Lessons

| Lesson | Topic                              | Description                                                           |
|--------|------------------------------------|-----------------------------------------------------------------------|
| 00     | Overview                           | Introduces PIISI and the goals of this module.                        |
| 01     | Defining the Inputs                | Defines the information clients must provide to PIISI.                |
| 02     | Defining the Outputs               | Defines the responses returned by PIISI.                              |
| 03     | Identifying Possible Errors        | Identifies errors and determines how the API should communicate them. |
| 04     | Creating the OpenAPI Specification | Documents the PIISI API using OpenAPI.                                |
| 05     | Review                             | Reviews the module's design work and prepares for the next module.    |

## Prerequisites

Before starting this module, you should have completed:

- Module 06: API Principles.
- Module 07: OpenAPI Specification.
- Module 09: DB Service Design.
- Module 11: Scanner Service Design.

You will build on the API concepts and design decisions established in those modules.

## Design constraints

Your PIISI design must remain consistent with the architecture and requirements established earlier in the course.

In particular:

- PIISI is the client-facing entry point.
- PIISI communicates with the DB Service for job operations.
- PIISI publishes scanning work to Amazon SQS.
- The Scanner Service performs PII detection.
- PIISI does not communicate directly with persistent storage.
- Submitted content is supplied as Base64-encoded text.
- The client must not supply an internal fingerprint or country code.
- The API must never expose submitted content, detected PII values, fingerprints, credentials, or secrets.
- Job retrieval responses must always include `job_id`, `status`, `results`, and `error`.
- Results must contain a findings array, even when that array is empty.
- The error field must always be an object, including an empty object when no error exists.

Do not introduce new application behavior that conflicts with the existing DB Service or Scanner Service contracts.

## Prepare your repository

Before beginning the lessons, update your local repository and create a branch for this module.

```bash
git switch main
git pull origin main
git switch -c module-12-piisi-design
```

Complete all exercises and save the resulting design documents in your repository.

## Expected deliverables

By the end of this module, you should have completed the following design documents:

| File                        | Purpose                                       |
|-----------------------------|-----------------------------------------------|
| `design/piisi-inputs.md`    | Defines the client-facing API inputs.         |
| `design/piisi-outputs.md`   | Defines the API response structures.          |
| `design/piisi-errors.md`    | Documents possible errors and their handling. |
| `design/piisi-openapi.yaml` | Provides the OpenAPI specification for PIISI. |

The documents should describe one consistent API contract. Changes made in later lessons should be reflected in the OpenAPI specification.

## Completion criteria

You will have completed this module when:

- [ ] All four design documents have been completed.
- [ ] The API inputs and outputs are clearly defined.
- [ ] Possible errors and their HTTP responses are documented.
- [ ] The OpenAPI specification reflects the documented API contract.
- [ ] The design is consistent with the DB Service and Scanner Service.
- [ ] Privacy and security requirements are addressed throughout the API.

The final lesson will provide instructions for reviewing your work and completing the Git workflow for this module.

## The lessons

| Lesson | Topic                                                                          | You'll install |
|--------|--------------------------------------------------------------------------------|----------------|
| 01     | [Defining the Inputs](01-defining-the-inputs.md)                               | Nothing        |
| 02     | [Defining the Outputs](02-defining-the-outputs.md)                             | Nothing        |
| 03     | [Identifying Possible Errors](03-identifying-possible-errors.md)               | Nothing        |
| 04     | [Creating the OpenAPI Specification](04-creating-the-openapi-specification.md) | Nothing        |
| 05     | [Review](05-review.md)                                                         | Nothing        |