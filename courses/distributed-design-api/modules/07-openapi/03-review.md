| [← Previous: Lesson 02](02-writing-reusable-openapi-components.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 07: OpenAPI Specification
## Lesson 03: Review

## 1. Introduction

In this module, you learned how to describe an HTTP API using the OpenAPI Specification.

You examined the structure of an OpenAPI document, learned how to define paths and operations, and used reusable components to describe request and response structures.

You then applied these concepts by creating an OpenAPI specification for a Customer API.

This review will help you consolidate those concepts and verify that your specification is complete, consistent, and valid.

## 2. Learning Objectives Review

By the end of this module, you should be able to:

- Explain the purpose of the OpenAPI Specification.
- Describe the structure of an OpenAPI document.
- Define API paths and HTTP operations.
- Define request and response schemas.
- Define reusable components.
- Describe required headers and authentication requirements.
- Document successful and unsuccessful API responses.
- Validate an OpenAPI document.
- Explain how an OpenAPI document acts as an API contract.

## 3. Key Concepts

### 3.1 OpenAPI Document Structure

An OpenAPI document describes an HTTP API using a standardized structure.

The following table summarizes the major sections:

| Section      | Purpose                                                             |
|--------------|---------------------------------------------------------------------|
| `openapi`    | Identifies the OpenAPI Specification version.                       |
| `info`       | Describes the API, including its title and version.                 |
| `servers`    | Defines the base URLs where the API is available.                   |
| `paths`      | Describes the endpoints and supported HTTP operations.              |
| `components` | Defines reusable schemas, parameters, responses, and other objects. |

### 3.2 Reusable Components

Reusable components allow common definitions to be created once and referenced throughout an OpenAPI document.

| Component         | Purpose                              |
|-------------------|--------------------------------------|
| `schemas`         | Defines reusable data structures.    |
| `parameters`      | Defines reusable request parameters. |
| `headers`         | Defines reusable header definitions. |
| `responses`       | Defines reusable responses.          |
| `requestBodies`   | Defines reusable request bodies.     |
| `securitySchemes` | Defines authentication mechanisms.   |

The `$ref` property references a reusable component.

For example:

```yaml
schema:
  $ref: '#/components/schemas/Customer'
```

This references the Customer schema defined in the document's components section.

### 3.3 Request and Response Definitions

An OpenAPI operation should describe:

- Its HTTP method and endpoint.
- Required path, query, and header parameters.
- Its request body, where applicable.
- Its successful responses.
- Its possible error responses.

Request and response schemas define the structure and data types of the information exchanged between the client and server.

### 3.4 Validation

A valid YAML document is not necessarily a valid OpenAPI document.

The specification must conform to the OpenAPI version it declares, and all references and definitions must be valid.

Validation tools help identify structural errors, missing definitions, and invalid references.

## 4. Customer API Review

The practical exercise required you to document a Customer API.

The API manages the following resource:

| Field           | Type    | Description                               |
|-----------------|---------|-------------------------------------------|
| `id`            | Integer | Internally generated customer identifier. |
| `first_name`    | String  | Customer's first name.                    |
| `last_name`     | String  | Customer's last name.                     |
| `email_address` | String  | Customer's email address.                 |

### 4.1 Required Operations

Your specification should document the following operations:

| HTTP Method | Endpoint          | Expected Behavior                              |
|-------------|-------------------|------------------------------------------------|
| GET         | `/customers/{id}` | Retrieve a customer by ID.                     |
| POST        | `/customers`      | Create a customer and return its generated ID. |
| PATCH       | `/customers/{id}` | Partially update an existing customer.         |
| DELETE      | `/customers/{id}` | Delete an existing customer.                   |
| PUT         | `/customers/{id}` | Return HTTP 405 Method Not Allowed.            |

### 4.2 Required Headers

The API requires the following headers:

| Header         | Requirement                                          |
|----------------|------------------------------------------------------|
| `X-API-KEY`    | Required API key used for authorization.             |
| `Accept`       | Client must accept JSON responses.                   |
| `Content-Type` | Request body must use JSON where a body is supplied. |

For this exercise, all three headers were specified as required for the supported operations.

Missing required headers must be documented as HTTP 412.

### 4.3 Required Responses

Your specification must describe the following behavior:

| Operation | Success | Additional Errors                                             |
|-----------|---------|---------------------------------------------------------------|
| GET       | 200     | 401, 404, 412, 500                                            |
| POST      | 200     | 400, 401, 403, 412, 500                                       |
| PATCH     | 200     | 400, 401, 403, 404, 412, 500                                  |
| DELETE    | 200     | 401, 404, 412, 500                                            |
| PUT       | 405     | Not required to document the common errors for this exercise. |

The error codes have the following meanings:

| Status | Description                                                                        |
|--------|------------------------------------------------------------------------------------|
| 400    | Invalid request, missing required fields, malformed email, or empty PATCH request. |
| 401    | User is not authorized to make the request.                                        |
| 403    | Duplicate customer based on email address.                                         |
| 404    | Customer not found.                                                                |
| 405    | HTTP method is not allowed.                                                        |
| 412    | One or more required headers are missing.                                          |
| 500    | Internal server error.                                                             |

### 4.4 Important Design Considerations

When reviewing your specification, make sure you have addressed the following:

- The customer ID is generated internally and is not supplied when creating a customer.
- POST requires `first_name`, `last_name`, and `email_address`.
- PATCH allows partial updates but must contain at least one updateable field.
- Email addresses must be represented as strings with email format.
- Duplicate email addresses must be documented as an error.
- PUT must explicitly return HTTP 405.
- Common errors should use reusable response definitions.
- The API key security scheme must be applied to the supported operations.

Remember that OpenAPI can describe many validation requirements, but some business rules, such as checking whether an email address already exists, must be enforced by the eventual application implementation.

## 5. Practical Assessment

Use the following exercises to verify that your Customer API specification meets the requirements.

### Exercise A: Document Structure

Inspect your OpenAPI document and verify:

1. The specification version is 3.1.0.
2. The API title, description, and version are present.
3. A development server URL is defined.
4. All required paths are documented.
5. Reusable components are defined in the correct section.

### Exercise B: Resource Schemas

Verify that:

1. The Customer schema defines all four fields.
2. The customer creation schema excludes the ID.
3. The customer update schema permits partial updates.
4. The creation response includes an integer ID.
5. The update and deletion responses have the required status and message fields.
6. Email address fields use an appropriate email format.

### Exercise C: Request Requirements

Verify that:

1. The customer ID is defined as a reusable path parameter.
2. The API key is represented by an API-key security scheme.
3. The required JSON headers are documented.
4. POST requires all three customer fields.
5. PATCH allows individual fields to be updated.
6. PATCH documents the requirement for at least one updateable field.

### Exercise D: Response Requirements

Verify that:

1. GET returns the Customer response structure.
2. POST returns an internally generated customer ID.
3. PATCH returns the required update confirmation.
4. DELETE returns the required deletion confirmation.
5. PUT returns HTTP 405.
6. All applicable common errors are documented.
7. Common error responses are defined once and reused.

### Exercise E: Specification Validation

Open your `openapi.yaml` file in Swagger Editor or another OpenAPI 3.1-compatible validator.

Verify that:

- The YAML is correctly structured.
- All required OpenAPI sections are present.
- All `$ref` references resolve.
- All operations have valid response definitions.
- The document passes OpenAPI validation.

Correct any errors before submitting the module.

## 6. Knowledge Assessment

Answer the following questions without referring to your lesson notes.

1. What problem does OpenAPI solve?
2. What is the difference between an OpenAPI document and an API implementation?
3. What is the purpose of the `paths` section?
4. What is the purpose of the `components` section?
5. What does `$ref` do?
6. What is the difference between a request schema and a response schema?
7. Why should reusable components be used for common error responses?
8. What is the difference between the `Accept` and `Content-Type` headers?
9. How does an API-key security scheme describe authentication?
10. Why is the customer ID generated internally rather than supplied in the POST request?
11. What is the difference between the validation requirements for POST and PATCH?
12. Why must the PUT operation explicitly document HTTP 405?
13. Can OpenAPI enforce a duplicate email address check by itself? Explain.
14. Why is valid YAML not necessarily valid OpenAPI?
15. Why should the OpenAPI specification be reviewed before implementing the API?

## 7. Expected Deliverables

Your completed Module 07 submission must contain:

| Deliverable    | Description                                                                     |
|----------------|---------------------------------------------------------------------------------|
| `openapi.yaml` | Complete OpenAPI specification for the Customer API.                            |
| `README.md`    | Brief explanation of the API and instructions for validating the specification. |

The expected directory structure is:

```text
modules/
└── 07-openapi-spec/
    └── exercises/
        └── customer-api/
            ├── openapi.yaml
            └── README.md
```

The specification must pass validation and satisfy the requirements defined in Lesson 02.

## Live demo

Be prepared to walk your instructor through the following tasks live:

1. **Validate `openapi.yaml`:** Open your Customer API specification in Swagger Editor (or another OpenAPI 3.1 validator) and show that it parses and validates with zero errors.
2. **Walk Through Reusable Components:** Show how your `components` section defines shared schemas, headers, security schemes, and common error responses, and trace how `$ref` reuses them across operations.
3. **Explain Operation Semantics:** Walk through `GET`, `POST`, `PATCH`, `DELETE`, and `PUT` (`405 Method Not Allowed`) on your customer endpoints, explaining why `POST` generates the ID internally and how `PATCH` differs from `POST` in validation.

## 8. Module Submission

Once you have completed the practical assessment and knowledge assessment, submit your work using the established GitHub workflow.

### Step 1: Verify Your Branch

Make sure you are working on:

```bash
git branch
```

Your active branch should be:

```text
module-07-openapi-spec
```

### Step 2: Review Your Changes

Check the status of your working directory:

```bash
git status
```

Review the changes:

```bash
git diff
```

Confirm that the OpenAPI specification has been validated.

### Step 3: Update `CHANGELOG.md` and Commit Your Work

Review your commits since the previous module tag (`git log module-05-complete..HEAD --oneline`), add a `## [module-07-complete]` summary section to `CHANGELOG.md`, and stage both your module files and `CHANGELOG.md`:

```bash
git add modules/07-openapi-spec/ CHANGELOG.md
```

Commit the changes:

```bash
git commit -m "Complete Module 07: OpenAPI Specification"
```

### Step 4: Push Your Branch

```bash
git push -u origin module-07-openapi-spec
```

### Step 5: Create a Pull Request

Create a pull request on GitHub with:

| Field         | Value                                       |
|---------------|---------------------------------------------|
| Source branch | `module-07-openapi-spec`                    |
| Target branch | `main`                                      |
| Title         | `Complete Module 07: OpenAPI Specification` |

Review the changes and address any feedback.

Merge the pull request once it has been approved.

### Step 6: Update Your Local Main Branch

After the pull request has been merged:

```bash
git switch main
git pull origin main
```

### Step 7: Create an Annotated Tag

Create a tag marking the completion of the module:

```bash
git tag -a module-07-complete -m "Complete Module 07: OpenAPI Specification"
```

Push the tag to GitHub:

```bash
git push origin module-07-complete
```

### Step 8: Delete the Development Branch

Delete the local development branch:

```bash
git branch -d module-07-openapi-spec
```

Delete the remote development branch:

```bash
git push origin --delete module-07-openapi-spec
```

## 9. Module Completion Criteria

Module 07 is complete when:

- [ ] You understand the purpose of OpenAPI.
- [ ] You can explain the structure of an OpenAPI document.
- [ ] You have created the Customer API specification.
- [ ] All required operations are documented.
- [ ] Request and response schemas are correctly defined.
- [ ] Reusable components are used appropriately.
- [ ] Required headers and security requirements are documented.
- [ ] Successful and error responses are documented.
- [ ] The specification passes OpenAPI validation.
- [ ] Your changes have been committed and pushed.
- [ ] Your pull request has been reviewed and merged.
- [ ] The annotated module tag has been created.
- [ ] Local and remote development branches have been deleted.

## 10. Looking Ahead: Module 08 — Application High-Level Design

In Module 07, you defined an API contract using OpenAPI.

In Module 08, you will begin designing the application that will eventually implement an API.

The application will be a **PII detection service**. It will accept textual content encoded as Base64, scan that content for selected personally identifiable information (PII), and return results to the client.

The application will need to support:

- Detection of national identification numbers, passport numbers, and driver's license numbers for the United States, Canada, and Mexico.
- Asynchronous scan requests.
- Job identifiers that clients can use to poll for scan status.
- Reuse of previous scan results when identical content is submitted again.
- Logging of operation starts, completions, and errors.
- Separation of responsibilities between the API interface, database service, and scanning service.

You will examine the high-level architecture, consider how the services should communicate, and decide how to store scan results without retaining the original submitted text.

The goal is to move from describing an API contract to designing a distributed application that can implement it.

| [← Previous: Lesson 02](02-writing-reusable-openapi-components.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:-------------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
