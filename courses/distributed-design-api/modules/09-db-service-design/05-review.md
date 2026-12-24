| [← Previous: Lesson 04](04-db-service-openapi-specification.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 09: DB Service Design
## Lesson 05: Review

## Objective

In this module, you designed the DB Service interface that provides the application's only point of communication with persistent storage.

You defined the inputs and outputs for its operations, identified possible errors, and documented the API using an OpenAPI specification.

This review consolidates those deliverables and checks that they form a consistent interface.

## 1. Review the Deliverables

Before completing this module, ensure that the following files have been created and committed to your development branch.

| File                | Expected content                                                             |
|---------------------|------------------------------------------------------------------------------|
| `design/inputs.md`  | Input definitions and validation requirements for each DB Service operation. |
| `design/outputs.md` | Output definitions for successful operations, including response structures. |
| `design/errors.md`  | Error conditions, error structures, and proposed HTTP status mappings.       |
| `openapi.yaml`      | OpenAPI 3.1.0 specification describing the DB Service API.                   |

Your designs should agree with one another. If an operation's input, output, or error behavior differs between the design documents and the OpenAPI specification, resolve the inconsistency.

## 2. Review the DB Service Operations

The DB Service must expose the following four operations.

### Create job

- Accepts a fingerprint.
- Creates a new job if no matching fingerprint exists.
- Returns the existing job ID if a matching fingerprint already exists.
- Handles concurrent requests without creating duplicate jobs for the same fingerprint.

### Find by fingerprint

- Accepts a fingerprint.
- Returns only the matching `job_id` when a match is found.
- Returns `204 No Content` when no match is found.
- Does not return job status, results, or other job details.
- Does not treat an ordinary no-match outcome as an error.

The response contract must be:

| Outcome                 | HTTP status | Response body               |
|-------------------------|------------:|-----------------------------|
| Fingerprint found       |       `200` | `{ "job_id": "job-12345" }` |
| No matching fingerprint |       `204` | No response body            |
| Invalid fingerprint     |       `400` | Standard error response     |
| Search failure          |       `500` | Standard error response     |

A missing fingerprint match must not return `404 Not Found`.

### Get job

- Accepts a job ID.
- Returns the job's ID, status, results, and error.
- Returns `404 Not Found` when the requested job does not exist.
- Uses the same response structure regardless of job status.

Every job response must include:

- `job_id`
- `status`
- `results`
- `error`

The `results` object must always contain a `findings` array. The `error` object must always be present and must be `{}` when there is no error.

### Update job

- Accepts a job ID and a new status.
- Accepts optional error information.
- Accepts optional scan results.
- Updates the job as one logical operation.
- Does not require a separate operation to store scan results.

Omitted optional fields must not unintentionally clear existing job information.

## 3. Review the Data Protection Requirements

The DB Service design must preserve the application's data protection requirements.

Confirm that:

- Original submitted text is never persisted.
- Base64-encoded submitted content is never persisted.
- Detected PII values are never stored or returned.
- Fingerprints remain internal to the application and are never exposed through the API.
- Findings contain only the detection type and location.
- No finding contains a `value` property.

Each finding's location must use the following fields:

| Field         | Description                              |
|---------------|------------------------------------------|
| `line_number` | Line on which the finding was detected.  |
| `start_index` | Starting character index of the finding. |
| `end_index`   | Ending character index of the finding.   |

The indexing convention should be documented consistently in the design.

## 4. Review Error Handling

Confirm that your error documentation distinguishes between:

- A normal outcome, such as no matching fingerprint.
- An error executing a DB Service operation.
- An error encountered while processing a scan, which is stored against the job.

Review the proposed error categories:

- `INVALID_INPUT`
- `JOB_NOT_FOUND`
- `JOB_CONFLICT`
- `INTERNAL_ERROR`

Authentication and authorization errors should also be documented if they are part of your chosen API design.

Ensure that error responses do not expose sensitive information, raw database errors, connection details, or stack traces.

## 5. Validate the OpenAPI Specification

Review `openapi.yaml` and confirm that:

- The document uses OpenAPI 3.1.0.
- All four DB Service operations are documented.
- Request schemas match the input definitions.
- Response schemas match the output definitions.
- Error responses match the error definitions.
- Reusable schemas, parameters, and responses are used where appropriate.
- The `Find by fingerprint` no-match response is `204 No Content` with no response body.
- The `Get job` response always includes `results` and `error`.
- Findings do not expose detected PII values.

Validate the YAML syntax and OpenAPI document structure using an appropriate OpenAPI validator.

## 6. Final Submission

Your completed module should have the following structure:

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

Before submitting, ensure that all four design deliverables are complete, internally consistent, and committed to your development branch.

## Live demo

Be prepared to walk your instructor through the following DB Service design artifacts live:

1. **Inputs & Outputs Walkthrough:** Present `inputs.md` and `outputs.md` for all four DB Service operations, showing how fingerprint lookups distinguish a match from a normal no-match outcome and how job responses consistently include `results` and `error`.
2. **Error Mapping:** Walk through `errors.md`, explaining how invalid inputs, conflicts, missing records, and persistence failures map to HTTP status codes and structured error responses.
3. **Privacy Guarantees:** Demonstrate where your schemas enforce that findings contain only detection types and locations, and that no PII values or original submitted text are stored or returned.
4. **OpenAPI Validation:** Open `openapi.yaml` in Swagger Editor (or another OpenAPI 3.1 validator) and show that it validates with zero errors and uses reusable components consistently.

## 7. Git Workflow

Once the review is complete, merge your work into the main branch.

1. Review your commits since the previous module tag (`git log module-08-complete..HEAD --oneline`), add a `## [module-09-complete]` summary section to `CHANGELOG.md`, and commit both your Module 09 design deliverables and `CHANGELOG.md` to your development branch.
2. Push the branch to GitHub:

   ```bash
   git push -u origin module-09-db-service-design
   ```

3. Create a pull request targeting `main`.
4. Review the changes and resolve any outstanding issues.
5. Merge the pull request.
6. Switch to `main` and pull the merged changes:

   ```bash
   git switch main
   git pull origin main
   ```

7. Create an annotated tag marking the completion of the module:

   ```bash
   git tag -a module-09-complete -m "Complete Module 09: DB Service Design"
   git push origin module-09-complete
   ```

8. Delete the local development branch:

   ```bash
   git branch -d module-09-db-service-design
   ```

9. Delete the remote development branch:

   ```bash
   git push origin --delete module-09-db-service-design
   ```

## 8. Completion Criteria

This module is complete when:

- [ ] All four DB Service operations have documented inputs.
- [ ] All four operations have documented outputs.
- [ ] Possible errors and their HTTP status mappings are documented.
- [ ] The fingerprint lookup contract distinguishes a match from a normal no-match outcome.
- [ ] Job responses consistently include `results` and `error`.
- [ ] Findings contain only detection types and locations.
- [ ] No PII values or original submitted content are exposed or persisted.
- [ ] The OpenAPI specification validates successfully.
- [ ] All deliverables have been merged into `main`.
- [ ] The annotated tag `module-09-complete` has been created.

## Next Module

**Module 10: DB Design**

The next module moves from defining the DB Service interface to designing its persistence layer.

The module will cover:

1. Introduction to DynamoDB.
2. DynamoDB table concepts.
3. Designing the table schema.

The objective is to translate the data requirements established in this module into a DynamoDB table design, without changing the DB Service interface.

| [← Previous: Lesson 04](04-db-service-openapi-specification.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:----------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
