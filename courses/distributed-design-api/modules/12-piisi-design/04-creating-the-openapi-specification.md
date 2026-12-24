| [← Previous: Lesson 03](03-identifying-possible-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-review.md) |
|:-----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 12: PIISI Design
## Lesson 04: Creating the OpenAPI Specification

### Introduction

In the previous lessons, you defined the inputs, outputs, and possible errors for the PII Service Interface (PIISI).

The next step is to combine those decisions into an OpenAPI specification.

An OpenAPI specification provides a machine-readable description of an API. It defines the available endpoints, HTTP methods, request parameters, request bodies, response structures, authentication requirements, and possible error responses.

The specification will serve as the formal contract between PIISI and its clients. It will also provide a reference when you begin implementing the service.

You were introduced to OpenAPI in Module 07. This lesson applies those concepts to the PIISI design.

### 1. Defining the API Operations

PIISI exposes two primary operations to clients.

| Operation      | HTTP Method | Endpoint         | Purpose                                                       |
|----------------|-------------|------------------|---------------------------------------------------------------|
| Submit content | `POST`      | `/jobs`          | Submit content for scanning and receive a job ID              |
| Retrieve job   | `GET`       | `/jobs/{job_id}` | Retrieve the status and results of a previously submitted job |

The submission operation accepts Base64-encoded text and returns a job ID.

The retrieval operation accepts a job ID as a path parameter and returns the current status and results.

The API does not expose operations for directly creating, updating, or deleting jobs. Those responsibilities remain internal to the service architecture.

### 2. Defining the Schemas

OpenAPI schemas describe the structure and constraints of request and response data.

PIISI requires several reusable schemas.

#### Submission request

The submission request contains one required property:

| Property  | Type   | Required | Description                                |
|-----------|--------|----------|--------------------------------------------|
| `content` | string | Yes      | Base64-encoded text submitted for scanning |

The specification should identify the field as a string and document that its contents must be valid Base64-encoded text.

Do not add fields for fingerprints, country codes, job status, or scan results.

#### Submission response

A successful submission returns a job ID.

| Property | Type   | Description                                        |
|----------|--------|----------------------------------------------------|
| `job_id` | string | Identifier assigned to the submitted or reused job |

The response must not contain submitted content or the internal fingerprint.

#### Job response

A job retrieval response always contains the following properties:

| Property  | Type   | Description                      |
|-----------|--------|----------------------------------|
| `job_id`  | string | Job identifier                   |
| `status`  | string | Current job status               |
| `results` | object | Scan results                     |
| `error`   | object | Job-processing error information |

The allowed status values are:

- `pending`
- `processing`
- `completed`
- `failed`

The `results` object must always contain a `findings` array. The array may be empty.

#### Finding schema

Each finding contains a type and location.

| Property   | Type   | Description                                   |
|------------|--------|-----------------------------------------------|
| `type`     | string | Category of PII detected                      |
| `location` | object | Location of the finding in the submitted text |

Supported finding types are:

- `national_id`
- `passport_number`
- `drivers_license`

The location object contains:

| Property      | Type    | Description                      |
|---------------|---------|----------------------------------|
| `line_number` | integer | Line containing the finding      |
| `start_index` | integer | Starting position of the finding |
| `end_index`   | integer | Ending position of the finding   |

The index convention must be consistent with the Scanner Service contract. Do not independently redefine the meaning of these indexes in PIISI.

There must never be a `value` property in the finding schema.

#### Error schemas

There are two distinct error contexts.

**API errors** describe failures that prevent PIISI from successfully completing a client request.

**Job errors** describe failures encountered after a job has been created and can be retrieved.

The API error response uses the following structure:

```json id="g8n1qx"
{
  "error": {
    "code": "INVALID_CONTENT",
    "message": "The submitted content could not be decoded."
  }
}
```

The job response continues to use its required top-level `error` object. When no job error exists, that object is empty.

Do not combine these two response structures or omit required job response fields when a job fails.

### 3. Defining Authentication

PIISI requires API key authentication.

Use an OpenAPI security scheme to describe the required `X-API-KEY` header.

The specification should define the API key as an API key security scheme located in the HTTP header.

Apply the security requirement to both operations.

Do not place API keys in request bodies or examples.

### 4. Defining Responses

Each operation must document its successful response and the errors it can return.

Use the error decisions from Lesson 03 as the basis for the response definitions.

At a minimum, consider:

| HTTP Status | When It Applies                              |
|-------------|----------------------------------------------|
| `200`       | Successful submission or job retrieval       |
| `400`       | Invalid request or content                   |
| `401`       | Invalid authentication                       |
| `403`       | Insufficient permissions                     |
| `404`       | Requested job does not exist                 |
| `412`       | Required request header is missing           |
| `500`       | Unexpected internal error                    |
| `502`       | Invalid response from an upstream dependency |
| `503`       | Required dependency is unavailable           |
| `504`       | Upstream dependency times out                |

Do not include every status code automatically on every operation. Document only the responses that can reasonably occur for that operation.

The successful submission response should contain only the job ID.

The successful retrieval response must contain all four required top-level fields, regardless of job status.

### 5. Reusable Components

OpenAPI allows schemas, responses, parameters, and security schemes to be defined once and reused throughout the specification.

Use reusable components where appropriate.

For PIISI, consider defining reusable schemas for:

- Submission requests.
- Submission responses.
- Job responses.
- Scan results.
- Findings.
- Finding locations.
- API errors.
- Job errors.

Reusable components reduce duplication and make the specification easier to maintain.

For example, both operations may return the same API error structure. Rather than defining that structure independently for each operation, reference a reusable response component.

### 6. Exercise: Create the PIISI OpenAPI Specification

Create a YAML file named:

`design/piisi-openapi.yaml`

Use OpenAPI version `3.1.0`.

Your specification must document:

1. The API title, description, and version.
2. The `POST /jobs` submission operation.
3. The `GET /jobs/{job_id}` retrieval operation.
4. The required `X-API-KEY` authentication scheme.
5. The submission request schema.
6. The submission response schema.
7. The job response schema.
8. The scan results and findings schemas.
9. The finding location schema.
10. The API error and job error schemas.
11. The applicable HTTP response codes for each operation.
12. Examples for successful requests and responses.

Use the following scaffold as a starting point. Complete the missing definitions and references. Do not replace the exercise with a copied, completed specification.

```yaml
openapi: 3.1.0

info:
  title: PIISI API
  description: |
    <!-- Describe the purpose and responsibilities of PIISI. -->
  version: 1.0.0

servers:
  - url: https://api.example.com
    description: <!-- Describe the server environment. -->

paths:
  /jobs:
    post:
      summary: Submit content for scanning
      description: |
        <!-- Describe the submission workflow. -->
      security:
        - ApiKeyAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SubmissionRequest'
      responses:
        '200':
          description: <!-- Describe successful submission. -->
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/SubmissionResponse'

        # TODO: Define applicable error responses.

  /jobs/{job_id}:
    get:
      summary: Retrieve a scan job
      description: |
        <!-- Describe job retrieval and polling behavior. -->
      security:
        - ApiKeyAuth: []
      parameters:
        - name: job_id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: <!-- Describe successful retrieval. -->
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/JobResponse'

        # TODO: Define applicable error responses.

components:
  securitySchemes:
    ApiKeyAuth:
      type: apiKey
      in: header
      name: X-API-KEY

  schemas:
    SubmissionRequest:
      type: object
      required:
        - content
      properties:
        content:
          type: string
          description: <!-- Document the Base64 content requirement. -->

    SubmissionResponse:
      type: object
      required:
        - job_id
      properties:
        job_id:
          type: string

    JobResponse:
      type: object
      required:
        - job_id
        - status
        - results
        - error
      properties:
        job_id:
          type: string
        status:
          type: string
          enum:
            - pending
            - processing
            - completed
            - failed
        results:
          $ref: '#/components/schemas/ScanResults'
        error:
          $ref: '#/components/schemas/JobError'

    ScanResults:
      type: object
      required:
        - findings
      properties:
        findings:
          type: array
          items:
            $ref: '#/components/schemas/Finding'

    Finding:
      type: object
      required:
        - type
        - location
      properties:
        type:
          type: string
          enum:
            - national_id
            - passport_number
            - drivers_license
        location:
          $ref: '#/components/schemas/FindingLocation'

    FindingLocation:
      type: object
      required:
        - line_number
        - start_index
        - end_index
      properties:
        line_number:
          type: integer
        start_index:
          type: integer
        end_index:
          type: integer

    JobError:
      type: object
      description: <!-- Define the job error contract. -->

    ApiError:
      type: object
      description: <!-- Define the API error response contract. -->

    # TODO: Add reusable response components where appropriate.
```

The scaffold includes the core structure and schemas. You are responsible for completing the descriptions, defining the error schemas, adding reusable responses, and documenting all applicable responses.

### 7. Validate the Specification

After completing the specification, validate the YAML and OpenAPI document.

You should check that:

- The YAML is syntactically valid.
- The document uses OpenAPI 3.1.0.
- All `$ref` references point to valid components.
- Required properties are documented.
- Both operations require API key authentication.
- Every documented response has an appropriate schema.
- The job response always requires `job_id`, `status`, `results`, and `error`.
- The findings schema does not expose a PII value.
- The submission request does not accept a fingerprint or country code.
- Examples do not contain sensitive information.

You may use an OpenAPI validation tool to identify structural errors. Validation does not replace reviewing the specification against your design documents.

### Completion Criteria

Before moving on, verify that:

- `design/piisi-openapi.yaml` exists and is valid YAML.
- Both PIISI operations are documented.
- Authentication requirements are defined.
- Request and response schemas match the earlier lessons.
- Error responses are consistent with `design/piisi-errors.md`.
- Job retrieval responses preserve the required response structure.
- No PII values, submitted content, fingerprints, credentials, or secrets are exposed.
- Reusable components are used where appropriate.

### Next Lesson

In the next lesson, you will review the complete PIISI design. You will verify that the input, output, error, and OpenAPI documents agree with one another and are consistent with the DB Service and Scanner Service designs developed in previous modules.

| [← Previous: Lesson 03](03-identifying-possible-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-review.md) |
|:-----------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
