| [← Previous: Lesson 03](03-possible-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-review.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 09: DB Service Design
## Lesson 04: DB Service OpenAPI Specification

## 1. Introduction

In the previous lessons, you defined the inputs, outputs, and possible errors for the DB Service.

This lesson brings those definitions together into an OpenAPI specification.

The OpenAPI specification describes the HTTP interface exposed by the DB Service. It provides a formal contract that other components can use to understand how to interact with the service.

The specification must accurately reflect the decisions made in the previous lessons. It should not introduce new behavior or change the agreed operation contracts.

By the end of this lesson, you will have produced an OpenAPI document describing all four DB Service operations.

## 2. OpenAPI Design Requirements

Use OpenAPI 3.1.0.

The specification must describe the following operations:

| Operation           | Purpose                                                                |
|---------------------|------------------------------------------------------------------------|
| Create job          | Create a job or return the existing job ID for a matching fingerprint. |
| Find by fingerprint | Return the job ID associated with a fingerprint, if one exists.        |
| Get job             | Retrieve the job ID, status, results, and error information.           |
| Update job          | Update the status and optionally supply results and error information. |

You must define the HTTP method and path for each operation.

Consider the responsibilities of the DB Service when selecting these paths. They should be consistent, resource-oriented, and understandable to callers.

Do not expose database table names, database-specific identifiers, or persistence implementation details through the API.

## 3. Reusable OpenAPI Components

The specification should make appropriate use of reusable components.

At a minimum, consider defining the following:

### 3.1 Schemas

Define reusable schemas for:

- Create job request.
- Create job response.
- Find by fingerprint request.
- Find by fingerprint response.
- Get job response.
- Job results.
- Finding.
- Finding location.
- Update job request.
- Update job response.
- Error response.
- Job error information, where appropriate.

Avoid defining the same structure repeatedly.

### 3.2 Parameters

Consider whether job identifiers and other frequently used parameters should be defined as reusable components.

### 3.3 Responses

Define reusable responses for common error conditions, including:

- Invalid input.
- Job not found.
- Job conflict.
- Internal service failure.
- Authentication and authorization failures, if applicable.

Use the decisions recorded in `design/errors.md`.

## 4. Defining the Operations

Each operation must include:

- A unique `operationId`.
- A summary and description.
- Required path or query parameters, where applicable.
- A request body, where applicable.
- Successful response definitions.
- Possible error responses.

### 4.1 Create Job

The operation accepts a fingerprint and returns a job ID.

The service must return the existing job ID if a job already exists for the supplied fingerprint.

The fingerprint is internal application metadata. It must not appear in the response.

### 4.2 Find by Fingerprint

The operation accepts a fingerprint and searches for an existing job.

The no-match outcome must be explicitly defined as a successful response, not an application error.

Use the following response contract:

| HTTP status                 | Meaning                                                           | Response body                         |
|-----------------------------|-------------------------------------------------------------------|---------------------------------------|
| `200 OK`                    | A matching job was found.                                         | JSON object containing only `job_id`. |
| `204 No Content`            | No matching job was found.                                        | No response body.                     |
| `400 Bad Request`           | The supplied fingerprint is missing or invalid.                   | Standard error response.              |
| `500 Internal Server Error` | The search could not be completed because of an internal failure. | Standard error response.              |

A successful match must return a response such as:

```json
{
  "job_id": "job-12345"
}
```

A successful no-match response must use HTTP `204` and must not contain a response body.

Do not return an empty JSON object, an empty `job_id`, or a `null` job ID to represent no match.

Do not use HTTP `404 Not Found` for this outcome. A missing fingerprint match is an expected search result, not a missing resource requested by its identifier.

The operation must never return:

- Job status.
- Scan results.
- Error information.
- Fingerprint.
- Submitted content.
- Other job metadata.

### 4.3 Get Job

The operation accepts a job ID and returns the job representation.

The response must always contain:

- `job_id`
- `status`
- `results`
- `error`

The `results` object must always contain a `findings` array, including when there are no findings.

The `error` property must always be present. It must be an empty object when no error exists.

Each finding must contain:

- `type`
- `location.line_number`
- `location.start_index`
- `location.end_index`

The location indexes must follow the convention selected in the previous lessons.

Detected PII values must never be included in the response.

### 4.4 Update Job

The operation accepts:

- A required job ID.
- A required new status.
- An optional error object.
- Optional scan results.

There must be one Update job operation. Do not define separate operations for updating status and storing scan results.

The specification must reflect the successful response contract selected in `design/outputs.md`.

It must also describe how omitted optional fields behave. In particular, the contract must not accidentally imply that omitting an optional field clears the existing value.

## 5. Security

The DB Service is an internal application component.

Consider how its API will authenticate and authorize callers.

If the previous design decisions specify an authentication mechanism, represent it using an OpenAPI security scheme.

If the mechanism has not yet been decided, record that as an outstanding decision rather than inventing a particular authentication provider.

The specification must not include real credentials, API keys, or secrets.

## 6. Exercise: Create the OpenAPI Specification

Create the following file:

```text
modules/09-db-service-design/
└── openapi.yaml
```

Use the following initial structure:

```yaml
openapi: 3.1.0

info:
  title: DB Service API
  version: 1.0.0
  description: |
    <!--
    Describe the purpose and responsibilities of the DB Service.
    -->

servers:
  # Define the development server URL.
  # Do not include credentials or secrets.

paths:
  # Define the four DB Service operations.
  #
  # Create job
  #
  # Find by fingerprint
  #
  # Get job
  #
  # Update job

components:
  schemas:
    # Define reusable request and response schemas.
    #
    # Define the job representation.
    #
    # Define findings and their locations.
    #
    # Define error structures.

  parameters:
    # Define reusable parameters where appropriate.

  responses:
    # Define reusable error responses.

  securitySchemes:
    # Define the security scheme if one has been selected.

security:
  # Apply the selected security requirements,
  # if applicable.
```

The comments are guidance. Replace them with valid OpenAPI definitions.

### 6.1 Specification Requirements

Your specification must:

1. Use OpenAPI 3.1.0.
2. Define all four DB Service operations.
3. Use consistent paths, methods, and operation IDs.
4. Define request and response schemas using reusable components.
5. Define all successful responses.
6. Define the possible error responses for each operation.
7. Define Find by fingerprint with:
   - `200 OK` and a response containing only `job_id` when a match exists.
   - `204 No Content` with no response body when no match exists.
   - Appropriate error responses when the operation cannot be completed.
8. Preserve the consistent Get job response structure.
9. Define findings using `type` and `location`, including `line_number`, `start_index`, and `end_index`.
10. Ensure no detected PII values can be returned.
11. Represent the optional fields of Update job correctly.
12. Define security requirements where the authentication design is known.
13. Include descriptions for fields and operations where their purpose or behavior might otherwise be ambiguous.

For the `204 No Content` response, do not define a response content schema or response body.

## 7. Validation

Validate your OpenAPI document using an OpenAPI 3.1-compatible validator.

You should check for:

- YAML syntax errors.
- Invalid OpenAPI structure.
- Missing or incorrectly referenced schemas.
- Incorrect request and response definitions.
- Missing response codes.
- Inconsistent field names and data types.
- Incorrect required and optional fields.
- Inconsistent error representations.
- A response body incorrectly defined for HTTP `204`.

A document that is valid YAML is not necessarily a valid OpenAPI specification.

You must validate both the syntax and the OpenAPI structure.

Do not modify the API contract simply to make the validator pass. Correct the specification while preserving the decisions documented in the preceding lessons.

## 8. Submission Requirements

Your submission should contain:

```text
modules/09-db-service-design/
├── 00-overview.md
├── 01-inputs.md
├── 02-outputs.md
├── 03-possible-errors.md
├── 04-openapi-specification.md
├── 05-review.md
├── design/
│   ├── inputs.md
│   ├── outputs.md
│   └── errors.md
└── openapi.yaml
```

Submit the completed `openapi.yaml` file.

The specification must be consistent with the three supporting design documents. If you make a change to a previously documented decision, update the relevant design document as well.

## 9. Lesson Completion Criteria

- [ ] All four operations are defined.
- [ ] Request schemas match the documented inputs.
- [ ] Successful response schemas match the documented outputs.
- [ ] Error responses match the documented error contract.
- [ ] Find by fingerprint returns only a job ID when a match exists.
- [ ] Find by fingerprint returns `204 No Content` with no body when no match exists.
- [ ] Get job always includes `job_id`, `status`, `results`, and `error`.
- [ ] Findings include line number and the agreed start and end indexes.
- [ ] No detected PII values are exposed.
- [ ] Update job is represented as a single operation.
- [ ] Security requirements are documented.
- [ ] The specification passes OpenAPI 3.1 validation.
- [ ] The specification is consistent with the supporting design documents.

## 10. Next Lesson

The next lesson is **Lesson 05: Module Review**.

You will review the DB Service design, ensure all deliverables are complete, and merge the module into the course repository's `main` branch.

| [← Previous: Lesson 03](03-possible-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-review.md) |
|:-----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
