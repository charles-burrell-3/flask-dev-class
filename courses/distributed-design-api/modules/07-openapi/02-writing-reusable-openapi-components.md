| [← Previous: Lesson 01](01-introduction-to-openapi.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 07: OpenAPI Specification
## Lesson 02: Writing Reusable OpenAPI Components

## 1. Introduction

In the previous lesson, you learned how OpenAPI describes an HTTP API and examined the structure of an OpenAPI document.

In this lesson, you will use that knowledge to write a complete OpenAPI specification for a Customer API.

A key objective is learning how to define reusable components.

As an API grows, multiple operations often share the same data structures, headers, parameters, and error responses. Defining these repeatedly makes a specification harder to maintain and increases the risk of inconsistencies.

OpenAPI provides a `components` section that allows these definitions to be created once and referenced wherever they are needed.

You will use this approach to describe a Customer resource and its GET, POST, PATCH, DELETE, and PUT operations.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Define reusable OpenAPI schemas.
- Define reusable parameters and headers.
- Define reusable responses.
- Reference components using `$ref`.
- Describe request bodies and response bodies.
- Document required headers and media types.
- Describe validation requirements.
- Document successful and unsuccessful HTTP responses.
- Produce and validate a complete OpenAPI specification.

## 3. Understanding Reusable Components

The `components` section provides a place to define objects that can be referenced from other parts of an OpenAPI document.

Common component categories include:

| Component         | Purpose                                                     |
|-------------------|-------------------------------------------------------------|
| `schemas`         | Defines reusable data structures.                           |
| `parameters`      | Defines reusable path, query, cookie, or header parameters. |
| `headers`         | Defines reusable response headers.                          |
| `responses`       | Defines reusable HTTP responses.                            |
| `requestBodies`   | Defines reusable request bodies.                            |
| `securitySchemes` | Defines authentication mechanisms.                          |

For this exercise, you will primarily use schemas, parameters, responses, and security schemes.

### 3.1 Defining a Reusable Schema

A schema describes the structure and constraints of a data object.

For example:

```yaml
components:
  schemas:
    Customer:
      type: object
      properties:
        id:
          type: integer
        first_name:
          type: string
        last_name:
          type: string
        email_address:
          type: string
          format: email
```

The `Customer` schema describes the fields associated with a customer.

Once defined, it can be referenced by multiple operations.

### 3.2 Referencing a Schema

The `$ref` property references another definition in the OpenAPI document.

For example:

```yaml
schema:
  $ref: '#/components/schemas/Customer'
```

The value `#/components/schemas/Customer` identifies the location of the Customer schema within the current document.

This avoids repeating the same schema wherever a customer object is returned.

### 3.3 Defining Reusable Responses

Responses can also be defined once and reused.

For example:

```yaml
components:
  responses:
    NotFound:
      description: The requested customer was not found.
```

An operation can reference this response:

```yaml
responses:
  '404':
    $ref: '#/components/responses/NotFound'
```

If the description needs to change, it only needs to be updated in one place.

### 3.4 Defining Reusable Parameters

Parameters can be reused in the same way.

For example:

```yaml
components:
  parameters:
    CustomerId:
      name: id
      in: path
      required: true
      schema:
        type: integer
      description: The unique identifier of the customer.
```

An operation can then reference the parameter:

```yaml
parameters:
  - $ref: '#/components/parameters/CustomerId'
```

This is particularly useful when multiple operations use the same customer ID path parameter.

## 4. The Customer API

You will create an OpenAPI specification for a simple API that manages customer records.

The API will support the following resource:

### 4.1 Customer Resource

| Field           | Type    | Description                               |
|-----------------|---------|-------------------------------------------|
| `id`            | Integer | Internally generated customer identifier. |
| `first_name`    | String  | Customer's first name.                    |
| `last_name`     | String  | Customer's last name.                     |
| `email_address` | String  | Customer's email address.                 |

The ID is generated internally by the API. Clients must not supply it when creating a customer.

### 4.2 API Operations

The API must describe the following operations:

| HTTP Method | Path              | Purpose                                       |
|-------------|-------------------|-----------------------------------------------|
| GET         | `/customers/{id}` | Retrieve a customer by ID.                    |
| POST        | `/customers`      | Create a new customer.                        |
| PATCH       | `/customers/{id}` | Partially update an existing customer.        |
| DELETE      | `/customers/{id}` | Delete an existing customer.                  |
| PUT         | `/customers/{id}` | Return HTTP 405 because PUT is not supported. |

All supported operations must document the required headers and common error responses described in this lesson.

## 5. Required Headers

The API requires the following headers:

| Header         | Type   | Requirement                                      |
|----------------|--------|--------------------------------------------------|
| `X-API-KEY`    | String | Required API key used to authorize the request.  |
| `Accept`       | JSON   | Client indicates that it accepts JSON responses. |
| `Content-Type` | JSON   | Request body uses JSON when a body is supplied.  |

For this exercise, treat all three headers as required for the supported operations, including GET and DELETE.

The specification must describe their names, expected values or formats, and required status.

The `Accept` header identifies the response media type the client accepts. The `Content-Type` header identifies the media type of a request body.

A request without a required header must be documented as returning HTTP 412.

**Important distinction:** HTTP header requirements and security requirements are related but not identical. The `X-API-KEY` header is the credential used for authorization. The API should also document HTTP 401 for requests that are not authorized.

For this exercise, document the API key using an OpenAPI API-key security scheme. Document the required `Accept` and `Content-Type` headers separately.

## 6. API Operation Requirements

### 6.1 GET — Retrieve a Customer

**Endpoint:** `GET /customers/{id}`

The GET operation retrieves an existing customer using the customer's ID.

The path parameter is:

| Parameter | Type    | Required | Description          |
|-----------|---------|----------|----------------------|
| `id`      | Integer | Yes      | Customer identifier. |

A successful request returns HTTP 200 with the following JSON structure:

```json
{
  "first_name": "",
  "last_name": "",
  "email_address": "",
  "id": 0
}
```

The response must use the reusable Customer schema.

The operation must document these possible responses:

| Status | Description                                 |
|--------|---------------------------------------------|
| 200    | Customer retrieved successfully.            |
| 401    | User is not authorized to make the request. |
| 404    | Customer not found.                         |
| 412    | One or more required headers are missing.   |
| 500    | Internal server error.                      |

### 6.2 POST — Create a Customer

**Endpoint:** `POST /customers`

The POST operation creates a new customer.

The request body must contain:

```json
{
  "first_name": "",
  "last_name": "",
  "email_address": ""
}
```

The request must not contain an ID. The API generates the ID internally.

All three fields are required.

The email address must be valid. The specification must describe the email address as a string with email format.

A successful request returns HTTP 200 with the following response structure:

```json
{
  "id": 123
}
```

The value `123` represents an example of an internally generated ID. Your specification must describe it as an integer rather than hardcoding this value.

The operation must document these possible responses:

| Status | Description                                                    |
|--------|----------------------------------------------------------------|
| 200    | Customer created successfully.                                 |
| 400    | A required field is missing or the email address is malformed. |
| 401    | User is not authorized to make the request.                    |
| 403    | A customer with the supplied email address already exists.     |
| 412    | One or more required headers are missing.                      |
| 500    | Internal server error.                                         |

**Note:** Although HTTP 201 Created is commonly used for resource creation, this exercise explicitly requires HTTP 200. Do not substitute 201.

### 6.3 PATCH — Partially Update a Customer

**Endpoint:** `PATCH /customers/{id}`

The PATCH operation partially updates an existing customer.

The request body may contain any combination of the following fields:

```json
{
  "first_name": "",
  "last_name": "",
  "email_address": ""
}
```

All fields are optional individually, but the request body must contain at least one field.

The ID must be supplied as a path parameter, not in the request body.

The email address must be valid if supplied.

An empty request body, or a request body containing no updateable fields, must return HTTP 400.

A successful request returns HTTP 200 with:

```json
{
  "status": 200,
  "message": "customer has been updated"
}
```

The operation must document these possible responses:

| Status | Description                                                |
|--------|------------------------------------------------------------|
| 200    | Customer updated successfully.                             |
| 400    | The request is empty or the email address is malformed.    |
| 401    | User is not authorized to make the request.                |
| 403    | A customer with the supplied email address already exists. |
| 404    | Customer not found.                                        |
| 412    | One or more required headers are missing.                  |
| 500    | Internal server error.                                     |

The 403 response applies when the requested email address would create a duplicate customer.

### 6.4 DELETE — Delete a Customer

**Endpoint:** `DELETE /customers/{id}`

The DELETE operation removes an existing customer.

The customer ID is supplied as a path parameter.

A successful request returns HTTP 200 with:

```json
{
  "status": 200,
  "message": "customer has been deleted"
}
```

The operation must document these possible responses:

| Status | Description                                 |
|--------|---------------------------------------------|
| 200    | Customer deleted successfully.              |
| 401    | User is not authorized to make the request. |
| 404    | Customer not found.                         |
| 412    | One or more required headers are missing.   |
| 500    | Internal server error.                      |

### 6.5 PUT — Method Not Allowed

**Endpoint:** `PUT /customers/{id}`

PUT is not supported by this API.

The operation must be explicitly documented as returning HTTP 405 Method Not Allowed.

The response must include a description explaining that PUT is not supported for this resource.

Do not document PUT as an operation that updates or replaces a customer.

### 6.6 Common Error Responses

The supported operations must document the applicable common errors.

| Status | Error                 | Description                                                               |
|--------|-----------------------|---------------------------------------------------------------------------|
| 401    | Unauthorized          | User is not authorized to make the request.                               |
| 403    | Forbidden             | User has attempted to create a duplicate customer based on email address. |
| 404    | Not Found             | Customer not found.                                                       |
| 412    | Precondition Failed   | One or more required header fields are missing.                           |
| 500    | Internal Server Error | An unexpected server-side error occurred.                                 |

Define reusable response components for these errors.

Reference them from the relevant operations rather than duplicating their definitions.

The PUT operation is the exception: it is required to return 405. It does not need to document the common errors listed for the supported methods.

## 7. Exercise: Write the Customer API Specification

### 7.1 Exercise Objective

Create a complete OpenAPI specification for the Customer API.

Your specification must describe the resource, its operations, the required headers, request and response structures, validation requirements, and error responses.

You must use reusable components wherever appropriate.

### 7.2 Directory Structure

Create the following directory and files:

```text
modules/07-openapi-spec/
└── exercises/
    └── customer-api/
        ├── openapi.yaml
        └── README.md
```

The `openapi.yaml` file contains your specification.

The `README.md` file should briefly describe the API and explain how to validate the specification.

### 7.3 Starting File

Create `openapi.yaml` with the following initial structure:

```yaml
# OpenAPI Specification for the Customer API.
#
# Requirements:
# - Use OpenAPI Specification version 3.1.0.
# - Define the API title, description, and version.
# - Define the development server URL.
# - Describe all required Customer API paths and operations.
# - Define reusable schemas, parameters, responses, and security schemes.
# - Do not implement the API in Go.
# - Use YAML indentation with spaces, not tabs.

openapi: 3.1.0

info:
  # TODO: Define the Customer API title, description, and version.

servers:
  # TODO: Define the local development server URL.

paths:
  # TODO: Define GET, POST, PATCH, DELETE, and PUT operations.

components:
  schemas:
    # TODO: Define reusable Customer and request/response schemas.

  parameters:
    # TODO: Define reusable path parameters.

  responses:
    # TODO: Define reusable error responses.

  securitySchemes:
    # TODO: Define the X-API-KEY API-key security scheme.
```

This is a structural starting point, not a completed specification. You must determine the appropriate definitions and references.

### 7.4 Implementation Requirements

Your specification must satisfy all of the following requirements.

**A. General document requirements**

- Use OpenAPI Specification version 3.1.0.
- Use YAML.
- Include API title, description, and version.
- Include a local development server URL.
- Include all five required operations.
- Use consistent naming and indentation.

**B. Resource schemas**

- Define a reusable Customer schema.
- Define a reusable schema for customer creation.
- Define a reusable schema for customer updates.
- Define a reusable schema for customer creation responses.
- Define a reusable schema for update and deletion responses.
- Use appropriate string and integer types.
- Identify required fields.
- Apply email format validation to email address properties.
- Do not allow the client to supply the customer ID when creating a customer.

**C. Parameters and headers**

- Define a reusable customer ID path parameter.
- Document the required `X-API-KEY` header through an API-key security scheme.
- Document the required `Accept` header.
- Document the required `Content-Type` header.
- Ensure the header requirements are reflected in the relevant operations.

**D. Operations**

- GET retrieves a customer by ID.
- POST creates a customer and returns an internally generated ID.
- PATCH partially updates a customer.
- DELETE deletes a customer.
- PUT returns HTTP 405.

**E. Responses**

- Document all successful responses using the required status codes and body structures.
- Document HTTP 400 for invalid POST and PATCH requests.
- Document all applicable common errors.
- Define reusable error responses.
- Reference reusable responses from the relevant operations.

**F. Reusability**

- Do not duplicate the Customer schema.
- Reuse the customer ID parameter.
- Reuse common error response definitions.
- Use `$ref` wherever a reusable component is appropriate.

### 7.5 Important Validation Considerations

OpenAPI schemas can describe many data constraints, but not every business rule can be expressed directly in a standard schema.

For example:

- A schema can identify required fields in a POST request.
- A schema can identify the email address as a string with email format.
- A PATCH schema can allow optional fields.
- A rule requiring at least one PATCH field needs an appropriate constraint or explicit operation documentation.
- A duplicate email address check requires application-level validation.

Document these distinctions. The specification must describe the API contract even where enforcement occurs in the eventual implementation.

Also ensure that the `X-API-KEY` security scheme is applied to the supported operations. The PUT operation must still be documented as unsupported.

## 8. Validation

Your completed specification must be valid OpenAPI 3.1.0.

Use Swagger Editor or another OpenAPI 3.1-compatible validator to check the document.

Validation should identify problems such as:

- Incorrect YAML indentation.
- Missing required OpenAPI properties.
- Invalid references.
- Incorrect schema definitions.
- Invalid response structures.
- Incorrect parameter definitions.
- Unsupported or incorrectly structured fields.

Fix all validation errors before submitting the exercise.

A specification that is valid YAML is not necessarily a valid OpenAPI document. Both levels of correctness matter.

## 9. Exercise Verification Checklist

Before considering the exercise complete, verify the following:

- [ ] `openapi.yaml` uses OpenAPI 3.1.0.
- [ ] API metadata is complete.
- [ ] The local development server is defined.
- [ ] The Customer schema contains all four fields.
- [ ] The customer creation schema excludes the ID.
- [ ] The customer update schema permits partial updates.
- [ ] The customer ID path parameter is reusable.
- [ ] The API key security scheme is defined.
- [ ] Required JSON headers are documented.
- [ ] GET, POST, PATCH, DELETE, and PUT are documented.
- [ ] All required success responses are documented.
- [ ] All applicable error responses are documented.
- [ ] Common error responses use reusable components.
- [ ] The document passes OpenAPI validation.

## 10. Review Questions

1. What is the purpose of the `components` section?
2. What does `$ref` do?
3. Why should the Customer schema be defined only once?
4. What is the difference between a schema and a response component?
5. Why is the customer ID a path parameter for GET, PATCH, and DELETE?
6. Why should the POST request schema exclude the ID?
7. What is the difference between a required property and an optional property?
8. How does a PATCH request differ from a POST request in this exercise?
9. Why is an API-key security scheme used for `X-API-KEY`?
10. Which validation rules can be expressed in OpenAPI schemas, and which require application-level logic?
11. Why is valid YAML not necessarily a valid OpenAPI document?
12. Why is it important to document the same behavior that the eventual API implementation will provide?

## 11. Lesson Completion Criteria

This lesson is complete when:

- You have created the Customer API OpenAPI specification.
- All required paths and methods are documented.
- Request and response schemas are defined.
- Reusable components are used appropriately.
- Required headers and security requirements are documented.
- Successful and error responses are documented.
- The specification passes OpenAPI 3.1.0 validation.
- You can explain the purpose of the major components in your document.

## 12. Next Lesson

The next lesson is the Module 07 Review.

You will review the OpenAPI concepts introduced in this module, verify your Customer API specification, and submit your completed work through GitHub.

| [← Previous: Lesson 01](01-introduction-to-openapi.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:-------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
