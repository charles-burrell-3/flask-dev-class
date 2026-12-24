| [← Previous: Lesson 04](04-creating-the-openapi-specification.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 12: PIISI Design
## Lesson 05: Review

### Introduction

In this module, you designed the PII Service Interface (PIISI), the client-facing component responsible for accepting scan requests, coordinating job creation, publishing work to Amazon SQS, and providing clients with job status and results.

You defined the API inputs and outputs, identified possible errors, and combined those decisions into an OpenAPI specification.

The purpose of this review is to verify that the PIISI design is complete, internally consistent, and compatible with the DB Service and Scanner Service designs developed in previous modules.

You should have completed the following documents:

| Document                    | Purpose                                     |
|-----------------------------|---------------------------------------------|
| `design/piisi-inputs.md`    | Defines the inputs accepted by PIISI        |
| `design/piisi-outputs.md`   | Defines the outputs returned by PIISI       |
| `design/piisi-errors.md`    | Defines possible errors and their responses |
| `design/piisi-openapi.yaml` | Defines the formal PIISI API contract       |

### 1. Review the PIISI Architecture

Before reviewing the individual documents, make sure you understand PIISI's responsibilities and its relationship with the other services.

PIISI is the public-facing entry point for clients. It coordinates job creation and retrieval but does not directly access persistent storage or perform PII detection.

The high-level submission workflow is:

1. A client submits Base64-encoded text to PIISI.
2. PIISI validates the request.
3. PIISI calculates an internal fingerprint.
4. PIISI checks whether the content has already been submitted.
5. PIISI creates a new job or reuses an existing job through the DB Service.
6. If scanning is required, PIISI publishes a message to SQS.
7. The Scanner Service processes the message and updates the job through the DB Service.
8. The client retrieves the job status and results through PIISI.

The retrieval workflow is:

1. A client requests a job using its job ID.
2. PIISI requests the job from the DB Service.
3. The DB Service returns the job information.
4. PIISI returns the job status, results, and error information to the client.

Verify that your design preserves these service boundaries.

### 2. Review the Inputs

Open `design/piisi-inputs.md`.

Verify that:

- The submission operation accepts Base64-encoded text.
- The request contains the required `content` field.
- The client does not supply a fingerprint.
- The client does not supply a country code.
- The client does not supply job status or scan results.
- Job retrieval uses a job ID.
- API key authentication is documented using `X-API-KEY`.
- The API does not require clients to expose local file paths.

Remember that Base64 is an encoding mechanism, not encryption. Requests must use HTTPS.

### 3. Review the Outputs

Open `design/piisi-outputs.md`.

Verify that a successful submission returns a job ID and does not expose internal processing information.

The job retrieval response must always contain:

- `job_id`
- `status`
- `results`
- `error`

The status must be one of:

- `pending`
- `processing`
- `completed`
- `failed`

The results object must always contain a findings array, even when no findings exist.

Each finding must contain only:

- `type`
- `location`

The location must contain:

- `line_number`
- `start_index`
- `end_index`

There must never be a `value` field containing detected PII.

The error field must always be an object. When no error exists, it must be an empty object.

### 4. Review Error Handling

Open `design/piisi-errors.md`.

Verify that you have documented errors associated with:

- Request validation.
- Authentication and authorization.
- DB Service communication.
- SQS message publication.
- Job retrieval.
- Unexpected internal failures.

Confirm that your HTTP status codes follow the conventions established in Module 07.

Pay particular attention to the distinction between API errors and job-processing errors.

An API error prevents the request from being successfully completed. A job-processing error is recorded against an existing job and returned as part of the normal job retrieval response.

Also verify that you documented the possibility of a job being created successfully while SQS publication fails or times out. Your design must acknowledge this consistency problem without introducing unsupported DB Service operations.

### 5. Review the OpenAPI Specification

Open `design/piisi-openapi.yaml`.

Verify that it accurately represents the decisions made in the other three documents.

The specification must include:

- OpenAPI version 3.1.0.
- `POST /jobs`.
- `GET /jobs/{job_id}`.
- API key authentication.
- All request and response schemas.
- The supported job status values.
- The findings and location schemas.
- API error and job error schemas.
- Applicable HTTP response codes.
- Representative request and response examples.

Pay particular attention to the following consistency requirements:

- The submission request must not accept a fingerprint or country code.
- The findings schema must not contain a PII value.
- The job response must require all four top-level fields.
- The error response definitions must agree with `piisi-errors.md`.
- Every referenced schema or response component must exist.

### 6. Cross-Service Design Review

PIISI is not an independent application. It relies on the DB Service and communicates with the Scanner Service through SQS.

Review the designs from Modules 09 and 11 alongside your PIISI documents.

Consider the following questions:

1. Does PIISI use the DB Service operations as they were defined?
2. Does PIISI publish the message format expected by the Scanner Service?
3. Is the fingerprint kept internal to PIISI and the DB Service?
4. Does the SQS message contain the job ID and submitted content without introducing unnecessary fields?
5. Are job statuses consistent across all service designs?
6. Are scan findings represented consistently across the Scanner Service, DB Service, and PIISI?
7. Are error definitions and status transitions compatible across the services?

If you discover inconsistencies, update the appropriate design documents rather than allowing multiple conflicting definitions to remain.

### 7. Privacy and Security Review

The application handles potentially sensitive information. Verify that all service contracts preserve the privacy requirements established earlier in the course.

Confirm that:

- Submitted content is not persisted or logged.
- Detected PII values are never stored or returned.
- Fingerprints are not exposed through the client-facing API or SQS messages.
- Credentials and secrets are not included in request or response bodies.
- Error messages do not expose sensitive information.
- API communication uses HTTPS.
- The API does not expose country-specific detection controls.

### 8. Exercise: Finalize the PIISI Design

Review and update all four design documents.

Your deliverables must be complete and consistent:

| File                        | Required Outcome            |
|-----------------------------|-----------------------------|
| `design/piisi-inputs.md`    | Complete input definitions  |
| `design/piisi-outputs.md`   | Complete output definitions |
| `design/piisi-errors.md`    | Complete error definitions  |
| `design/piisi-openapi.yaml` | Valid OpenAPI specification |

Do not begin implementing PIISI yet. The goal of this module is to establish the service contract before implementation begins.

### Completion Criteria

You have completed Module 12 when:

- All four design documents exist.
- The OpenAPI specification is valid.
- The PIISI inputs and outputs are clearly defined.
- API errors and job errors are distinguished.
- PIISI's responsibilities and service boundaries are clear.
- The PIISI contract agrees with the DB Service and Scanner Service designs.
- Privacy and security requirements are consistently addressed.

### Live demo

Be prepared to walk your instructor through the following PIISI design artifacts live:

1. **OpenAPI Specification Validation:** Open `design/piisi-openapi.yaml` in Swagger Editor (or an OpenAPI 3.1 validator) and show that it validates with zero errors and uses reusable components consistently.
2. **Inputs, Outputs & Error Separation:** Walk through `piisi-inputs.md`, `piisi-outputs.md`, and `piisi-errors.md`, explaining the distinction between synchronous API errors and asynchronous job errors.
3. **Cross-Service Consistency:** Trace how PIISI interacts with the DB Service (keeping fingerprints internal) and publishes the expected SQS message format to the Scanner Service.
4. **Privacy & Security Review:** Show how the contract guarantees that submitted content and detected PII values are never stored, returned, or logged, and that no country-specific detection controls are exposed.

### 9. Submit Your Work

Once your design documents are complete, review your commits since the previous module tag (`git log module-11-complete..HEAD --oneline`), add a `## [module-12-complete]` summary section to `CHANGELOG.md`, and commit and push your work to your development branch.

```bash
git add design/ CHANGELOG.md
git commit -m "Complete Module 12: PIISI Design"
git push origin module-12-piisi-design
```

Create a pull request from `module-12-piisi-design` into `main`.

Review the changes, address any feedback, and merge the pull request.

After the pull request has been merged, update your local `main` branch:

```bash
git switch main
git pull origin main
```

Create and push an annotated tag marking the completion of the module:

```bash
git tag -a module-12-complete -m "Complete Module 12: PIISI Design"
git push origin module-12-complete
```

Finally, delete the local and remote development branches:

```bash
git branch -d module-12-piisi-design
git push origin --delete module-12-piisi-design
```

### Next Module: Common Library Components

In Module 13, you will begin designing shared components that can be used by multiple applications.

Instead of independently defining the same inputs, outputs, errors, and data structures in each service, you will establish common definitions in a reusable Go library.

You will explore:

- The principle of writing once and using components in many places.
- Defining, implementing, and testing shared inputs, outputs, and errors in one location.
- Making a common Go library available to multiple applications.
- Designing shared interfaces and data structures for job scanning, SQS messages, scan results, job creation, and job status operations.

You will also consider which values should be represented by enumerations, including violation types and job statuses.

The goal is to reduce duplication, improve consistency, and establish a shared foundation for implementing the distributed application.

| [← Previous: Lesson 04](04-creating-the-openapi-specification.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
