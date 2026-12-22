| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-writing-reusable-openapi-components.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------------------:|

# Module 07: OpenAPI Specification
## Lesson 01: Introduction to OpenAPI

## 1. Introduction

When developing an API, it is important to define how clients are expected to interact with it.

An API needs to communicate several things to its consumers:

- Which endpoints are available.
- Which HTTP methods each endpoint supports.
- What information must be supplied in a request.
- Which headers are required.
- What information will be returned.
- Which HTTP status codes may be returned.
- What errors clients should expect.

Without a clear description, API consumers may need to examine the implementation or contact the API developer to understand how the API works.

The **OpenAPI Specification (OAS)** provides a standardized way to describe HTTP APIs. An OpenAPI document defines the API's contract in a machine-readable format that can also be read by developers.

In this lesson, you will learn what OpenAPI is, why it is useful, and how an OpenAPI document is structured.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain what the OpenAPI Specification is.
- Describe the benefits of documenting an API using OpenAPI.
- Identify the major sections of an OpenAPI document.
- Understand how paths and HTTP methods are represented.
- Understand how request and response schemas are described.
- Recognize the role of reusable components.
- Explain how OpenAPI can support API development and testing.

## 3. What Is OpenAPI?

OpenAPI is a specification for describing HTTP APIs.

It defines a standard structure for documenting an API, including its available operations, inputs, outputs, and expected behavior.

An OpenAPI document is typically written in either YAML or JSON.

For this course, YAML will be used because its indentation-based structure makes it relatively easy to read and maintain.

An OpenAPI document is not an API implementation. It does not contain the Go code that processes requests or accesses data.

Instead, it describes the contract that an implementation is expected to satisfy.

For example, an OpenAPI document can describe an endpoint that retrieves a customer:

| Property              | Value              |
|-----------------------|--------------------|
| Path                  | `/customers/{id}`  |
| HTTP method           | `GET`              |
| Path parameter        | `id`               |
| Parameter type        | Integer            |
| Successful response   | `200 OK`           |
| Response content type | `application/json` |
| Response body         | Customer object    |

A developer implementing the API can use this description to understand what must be built.

An API consumer can use the same description to understand how to call the endpoint.

## 4. Why Use OpenAPI?

OpenAPI provides several benefits throughout the API development lifecycle.

### 4.1 Consistent API Documentation

An OpenAPI document gives developers a consistent way to describe an API.

Instead of maintaining separate documentation that may become inconsistent with the implementation, the specification provides a structured contract.

### 4.2 Communication Between Developers

An API usually has at least two sides:

- The API provider, which implements and maintains the API.
- The API consumer, which sends requests and processes responses.

Both parties can use the same OpenAPI document to understand the expected behavior.

This is particularly useful when the provider and consumer are developed by different teams.

### 4.3 API Tooling

OpenAPI documents can be consumed by tools that provide capabilities such as:

- Interactive API documentation.
- Client library generation.
- Server interface or scaffold generation.
- Request and response validation.
- API testing.
- API documentation publishing.

These tools can reduce repetitive work and help identify inconsistencies.

### 4.4 Design Before Implementation

OpenAPI allows developers to define an API before writing its implementation.

This is sometimes called a design-first approach.

The general workflow is:

1. Define the resources and operations the API will expose.
2. Write the OpenAPI specification.
3. Review and validate the specification.
4. Implement the API.
5. Test the implementation against the documented contract.

This approach helps identify design problems before they become embedded in application code.

## 5. YAML Fundamentals

Because this course uses YAML for OpenAPI documents, you need to understand a few basic YAML conventions.

YAML represents structured information using indentation, key-value pairs, and lists.

### 5.1 Key-Value Pairs

A key-value pair associates a name with a value.

For example:

```yaml
name: Customer API
version: 1.0.0
description: An API for managing customers
```

Each key is followed by a colon and a value.

### 5.2 Nested Objects

Indentation represents relationships between values.

```yaml
info:
  title: Customer API
  version: 1.0.0
```

Here, `title` and `version` are properties of the `info` object.

Use spaces for indentation. Do not use tabs.

### 5.3 Lists

A list is represented using a hyphen followed by a space.

```yaml
servers:
  - url: http://localhost:8080
  - url: https://api.example.com
```

### 5.4 Strings and Numbers

YAML can represent different data types.

```yaml
name: Alice
age: 30
active: true
```

In this example:

- `name` is a string.
- `age` is an integer.
- `active` is a boolean.

Understanding these basic structures will make it easier to read and write OpenAPI documents.

## 6. The Structure of an OpenAPI Document

An OpenAPI document contains several top-level sections.

The following example introduces the basic structure of an OpenAPI 3.1 document:

```yaml
openapi: 3.1.0

info:
  title: Customer API
  description: An API for managing customer records
  version: 1.0.0

servers:
  - url: http://localhost:8080
    description: Local development server

paths: {}

components: {}
```

This is a valid starting structure, although it does not yet describe any API operations.

The major sections are:

| Section      | Purpose                                                     |
|--------------|-------------------------------------------------------------|
| `openapi`    | Identifies the OpenAPI specification version being used.    |
| `info`       | Describes the API, including its title and version.         |
| `servers`    | Defines the base URLs where the API is available.           |
| `paths`      | Describes available endpoints and their operations.         |
| `components` | Contains reusable definitions used throughout the document. |

### 6.1 The OpenAPI Version

The `openapi` property identifies the version of the OpenAPI Specification used by the document.

For this course, use:

```yaml
openapi: 3.1.0
```

This identifies the document as using OpenAPI Specification version 3.1.0.

Do not confuse this with the version of the API itself.

### 6.2 The Info Section

The `info` section provides general information about the API.

```yaml
info:
  title: Customer API
  description: An API for managing customer records
  version: 1.0.0
```

The `version` property identifies the version of the API being described. It is independent of the OpenAPI specification version.

### 6.3 The Servers Section

The `servers` section describes the base URL of the API.

```yaml
servers:
  - url: http://localhost:8080
    description: Local development server
```

An API can have multiple server definitions, such as development, testing, and production environments.

The server URL is combined with a path to determine the full endpoint URL.

For example:

| Server URL              | Path         | Full URL                          |
|-------------------------|--------------|-----------------------------------|
| `http://localhost:8080` | `/customers` | `http://localhost:8080/customers` |

### 6.4 The Paths Section

The `paths` section describes the endpoints exposed by the API.

Each path can contain one or more HTTP operations.

For example:

```yaml
paths:
  /customers:
    get:
      summary: Retrieve customers
      responses:
        '200':
          description: Successful response
```

This describes a GET operation on `/customers`.

The path identifies the resource location, while the HTTP method describes the operation performed against that resource.

A path can support multiple methods:

```yaml
paths:
  /customers:
    get:
      summary: Retrieve customers
      responses:
        '200':
          description: Successful response

    post:
      summary: Create a customer
      responses:
        '201':
          description: Customer created
```

The indentation is important. Both `get` and `post` are operations on the `/customers` path.

### 6.5 The Components Section

The `components` section contains reusable definitions.

These definitions can be referenced from different parts of the OpenAPI document.

For example, a Customer schema can be defined once and reused by several operations.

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
```

An operation can reference this schema rather than repeating the same property definitions.

Reusable components are particularly important when an API has many endpoints or shared response structures.

You will work with components in detail in the next lesson.

## 7. Describing Requests and Responses

OpenAPI describes both the information clients send to an API and the information the API returns.

### 7.1 Request Parameters

Parameters allow an API operation to receive values outside its request body.

Common parameter locations include:

| Location | Description                            | Example                  |
|----------|----------------------------------------|--------------------------|
| `path`   | A value embedded in the endpoint URL.  | `/customers/{id}`        |
| `query`  | A value supplied after `?` in the URL. | `/customers?active=true` |
| `header` | A value supplied in an HTTP header.    | `X-API-KEY`              |
| `cookie` | A value supplied in an HTTP cookie.    | Session identifier       |

For example, a customer ID can be supplied as a path parameter:

```yaml
paths:
  /customers/{id}:
    get:
      summary: Retrieve a customer by ID
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        '200':
          description: Customer retrieved successfully
```

The `{id}` placeholder in the path is matched by the parameter named `id`.

### 7.2 Request Bodies

An operation that accepts data from a client can describe that data using `requestBody`.

For example, a POST operation might accept a new customer:

```yaml
paths:
  /customers:
    post:
      summary: Create a customer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                first_name:
                  type: string
                last_name:
                  type: string
                email_address:
                  type: string
      responses:
        '201':
          description: Customer created successfully
```

The request body describes the information supplied by the client.

The `content` property identifies the media type. In this example, the request body uses JSON.

### 7.3 Responses

Every OpenAPI operation must describe its possible responses.

A response includes:

- An HTTP status code.
- A description.
- Optionally, response headers.
- Optionally, a response body.

For example:

```yaml
responses:
  '200':
    description: Customer retrieved successfully
    content:
      application/json:
        schema:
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

  '404':
    description: Customer not found
```

The response description explains the meaning of the status code.

The `content` section describes the response body and its media type.

### 7.4 Required and Optional Properties

Schemas can identify which properties must be supplied.

For example:

```yaml
type: object
required:
  - first_name
  - last_name
  - email_address
properties:
  first_name:
    type: string
  last_name:
    type: string
  email_address:
    type: string
```

In this example, all three properties are required.

The `required` list is separate from the `properties` definitions. Defining a property does not automatically make it required.

This distinction will be important when documenting POST and PATCH operations.

## 8. OpenAPI and API Contracts

An OpenAPI document describes the API contract between the provider and its consumers.

The contract should answer the following questions:

| Question                                 | OpenAPI Description                         |
|------------------------------------------|---------------------------------------------|
| What operations are available?           | Paths and HTTP methods.                     |
| What information must the client supply? | Parameters, headers, and request bodies.    |
| What information will the API return?    | Response schemas.                           |
| Which status codes can be returned?      | Response definitions.                       |
| Which fields are mandatory?              | Required properties and parameters.         |
| Which data types are expected?           | Schema definitions.                         |
| What rules apply to the data?            | Schema constraints and documented behavior. |

The specification should describe the intended behavior clearly enough that an API consumer can use the API without needing to inspect its implementation.

It is important to understand that writing a specification does not automatically enforce every rule it describes. The eventual API implementation must still validate requests and return the documented responses.

## 9. OpenAPI Tools

Several tools can help developers create, view, and validate OpenAPI documents.

Examples include:

| Tool              | Purpose                                                                    |
|-------------------|----------------------------------------------------------------------------|
| Swagger Editor    | Write and validate OpenAPI documents in an editor.                         |
| Swagger UI        | Generate interactive API documentation from an OpenAPI document.           |
| Redoc             | Present OpenAPI documentation in a readable documentation interface.       |
| OpenAPI Generator | Generate client libraries and server scaffolding from an OpenAPI document. |

For this course, you may use Swagger Editor to work with and validate your YAML document.

Tool usage does not replace understanding the specification. You must be able to explain the structure and behavior described by your document.

## 10. Exercise: Examine an OpenAPI Document

Before writing the Customer API specification in the next lesson, examine the example provided in this lesson.

Complete the following activities:

1. Identify the top-level sections of the example OpenAPI document.
2. Explain the difference between the OpenAPI specification version and the API version.
3. Identify the server URL and explain how it combines with an API path.
4. Identify the path and HTTP method in the example GET operation.
5. Explain the purpose of the `parameters` section.
6. Explain the purpose of the `requestBody` section.
7. Identify the HTTP status codes described by an operation.
8. Explain why reusable schemas are useful.

You do not need to create a separate API implementation for this exercise.

This is an introductory exercise intended to prepare you for writing your own specification in the next lesson.

## 11. Review Questions

Before proceeding, make sure you can answer the following questions:

1. What problem does the OpenAPI Specification solve?
2. Is an OpenAPI document an API implementation? Explain your answer.
3. What is the purpose of the `openapi` property?
4. What information belongs in the `info` section?
5. What is the purpose of the `servers` section?
6. What is the relationship between a path and an HTTP method?
7. What is the difference between a request body and a response body?
8. What is the purpose of the `components` section?
9. How does an OpenAPI document identify required properties?
10. Why should an OpenAPI document accurately describe the behavior of the eventual implementation?

## 12. Lesson Completion Criteria

This lesson is complete when you can:

- Explain what OpenAPI is and why it is useful.
- Identify the major sections of an OpenAPI document.
- Read a basic OpenAPI YAML document.
- Explain how paths and HTTP methods are represented.
- Identify request parameters, request bodies, and responses.
- Explain the purpose of reusable components.
- Describe how OpenAPI defines an API contract.

## 13. Next Lesson

In the next lesson, you will learn how to write reusable OpenAPI components.

You will apply those concepts by creating an OpenAPI specification for the Customer API, including its GET, POST, PATCH, DELETE, and unsupported PUT operations.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-writing-reusable-openapi-components.md) |
|:----------------------------------|:------------------------------------------------:|---------------------------------------------------------------:|
