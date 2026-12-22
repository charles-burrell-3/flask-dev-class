# Module 07: OpenAPI Specification

## 1. Introduction

In this module, you will learn how to describe an HTTP API using the OpenAPI Specification (OAS). OpenAPI provides a standardized, machine-readable way to document an API, including its endpoints, HTTP methods, request parameters, headers, request bodies, response bodies, and possible error responses.

You will apply these concepts by writing an OpenAPI specification for a Customer API. The exercise will require you to describe a set of endpoints, define reusable schemas and responses, and document the rules that govern how clients interact with the API.

This module builds on the API principles covered in Module 06. Rather than implementing an API in Go, the focus is on defining its contract clearly and consistently.

## 2. Learning Objectives

By the end of this module, you should be able to:

- Explain the purpose of the OpenAPI Specification.
- Understand the structure of an OpenAPI document.
- Describe API paths, HTTP methods, parameters, request bodies, and responses.
- Define reusable OpenAPI components.
- Use schemas to describe request and response data.
- Document required HTTP headers.
- Describe successful and unsuccessful API responses.
- Use reusable components to avoid duplicating definitions.
- Validate an OpenAPI document against the specification.

## 3. Prerequisites

Before starting this module, you should have completed Modules 01–06 and Checkpoint 1.

You should be comfortable with:

- The purpose of an API and the relationship between API providers and consumers.
- HTTP requests and responses.
- HTTP methods, including GET, POST, PUT, PATCH, and DELETE.
- HTTP status codes.
- JSON request and response bodies.
- Basic data types, including strings and integers.
- Git and GitHub workflows, including branches and pull requests.

## 4. Development Branch

Create a development branch for this module before beginning the exercises.

From the root of your course repository, run:

```bash
git switch main
git pull origin main
git switch -c module-07-openapi-spec
```

All work for this module must be committed to this branch. Do not make development changes directly on `main`.

## 5. Module Lessons

| Lesson | Topic                               | Description                                                                                                                        |
|--------|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| 00     | Module Overview                     | Introduction to the module, its objectives, and expected deliverables.                                                             |
| 01     | Introduction to OpenAPI             | Understand OpenAPI, its purpose, document structure, and how it describes an HTTP API.                                             |
| 02     | Writing Reusable OpenAPI Components | Define reusable schemas, parameters, headers, responses, and other components. Apply these concepts by documenting a Customer API. |
| 03     | Module Review                       | Review OpenAPI concepts, validate the completed specification, and submit the module.                                              |

## 6. Practical Exercise: Customer API Specification

The primary exercise in this module is to write an OpenAPI specification for a simple Customer API.

The API will manage customer records with the following fields:

| Field           | Type    | Description                               |
|-----------------|---------|-------------------------------------------|
| `id`            | Integer | Internally generated customer identifier. |
| `first_name`    | String  | Customer's first name.                    |
| `last_name`     | String  | Customer's last name.                     |
| `email_address` | String  | Customer's email address.                 |

You will document the following endpoints:

| HTTP Method | Purpose               | Expected Behavior                                           |
|-------------|-----------------------|-------------------------------------------------------------|
| GET         | Retrieve a customer   | Returns a customer identified by ID.                        |
| POST        | Create a customer     | Creates a customer and returns its internally generated ID. |
| PATCH       | Update a customer     | Partially updates an existing customer.                     |
| DELETE      | Delete a customer     | Deletes an existing customer.                               |
| PUT         | Unsupported operation | Returns HTTP 405 Method Not Allowed.                        |

The specification must describe the expected request and response bodies, required headers, validation rules, and possible error responses.

### Required API behavior

Your specification must document the following rules:

- A GET request returns the customer's first name, last name, email address, and ID.
- A POST request requires all non-ID customer fields. Missing fields or malformed email addresses result in HTTP 400.
- A PATCH request must contain at least one field to update. An empty request or malformed email address results in HTTP 400.
- A DELETE request removes the identified customer.
- PUT requests are not supported and return HTTP 405.

The API must also document these required headers:

| Header         | Type   | Requirement                                                               |
|----------------|--------|---------------------------------------------------------------------------|
| `X-API-KEY`    | String | Required API key.                                                         |
| `Accept`       | JSON   | Indicates that the client accepts JSON responses.                         |
| `Content-Type` | JSON   | Indicates that the request body is JSON where a request body is supplied. |

The following common error responses must be documented for all supported methods:

| HTTP Status | Description                                                               |
|-------------|---------------------------------------------------------------------------|
| 401         | User is not authorized to make the request.                               |
| 403         | User has attempted to create a duplicate customer based on email address. |
| 404         | Customer not found.                                                       |
| 412         | One or more required header fields are missing.                           |
| 500         | Internal server error.                                                    |

The exercise will require you to represent these rules using OpenAPI paths, operations, schemas, parameters, headers, and reusable responses.

## 7. Learning Approach

This module is specification-focused. You will not be implementing the Customer API in Go.

Instead, you will describe the API contract in a format that can be read by developers and API tooling. Your specification should make it clear what a client must send, what the server will return, and how errors are represented.

Particular attention should be paid to reusable components. Where multiple endpoints share the same schema, header requirement, or error response, define it once and reference it where appropriate.

The completed specification should be internally consistent and sufficiently detailed that another developer could implement the API without needing to make assumptions about its expected behavior.

## 8. Expected Deliverables

By the end of this module, you must have:

1. An OpenAPI specification for the Customer API.
2. Definitions for the Customer resource and its request and response schemas.
3. Documentation for all required HTTP methods and their expected behavior.
4. Reusable definitions for common headers and error responses.
5. A specification that passes the validation process introduced during the module.
6. A completed module review.

## 9. Module Completion Criteria

This module is complete when:

- You can explain the purpose and structure of an OpenAPI document.
- Your specification describes all required Customer API operations.
- Request and response schemas are correctly defined.
- Required headers are documented.
- Successful and error responses are documented.
- Reusable components are used where appropriate.
- The OpenAPI document passes validation.
- Your work has been committed, pushed, reviewed, and merged through a pull request.

## 10. Submitting the Module

When you have completed the lessons and exercise, submit your work using the established GitHub workflow.

1. Confirm that you are working on `module-07-openapi-spec`.
2. Review your changes and ensure the OpenAPI document validates.
3. Commit your work:

   ```bash
   git add modules/07-openapi-spec/
   git commit -m "Complete Module 07: OpenAPI Specification"
   ```

4. Push your development branch:

   ```bash
   git push -u origin module-07-openapi-spec
   ```

5. Create a pull request from `module-07-openapi-spec` into `main`.
6. Review the changes and address any feedback.
7. Merge the pull request.
8. Switch to `main` and update your local repository:

   ```bash
   git switch main
   git pull origin main
   ```

9. Create and push an annotated tag:

   ```bash
   git tag -a module-07-complete -m "Complete Module 07: OpenAPI Specification"
   git push origin module-07-complete
   ```

10. Delete the development branch locally and remotely:

    ```bash
    git branch -d module-07-openapi-spec
    git push origin --delete module-07-openapi-spec
    ```

## 11. Looking Ahead

In this module, you will define an API contract using OpenAPI. The next stage of the course will build on that contract by moving toward implementation.

The specification you create here provides a documented reference for the API's behavior and will help guide its implementation in Go.

## The lessons

| Lesson | Topic                                                                            | You'll install |
|--------|----------------------------------------------------------------------------------|----------------|
| 01     | [Introduction to OpenAPI](01-introduction-to-openapi.md)                         | Nothing        |
| 02     | [Writing Reusable OpenAPI Components](02-writing-reusable-openapi-components.md) | Nothing        |
| 03     | [Review](03-review.md)                                                           | Nothing        |