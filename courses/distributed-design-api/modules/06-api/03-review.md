| [← Previous: Lesson 02](02-http-verbs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 06: API Principles
## Lesson 03: Review

## 1. Introduction

This lesson reviews the concepts introduced in Module 06: API Principles.

You have examined what APIs are, how applications use APIs to communicate, and how HTTP methods define operations on resources.

This review consolidates those concepts and prepares you for **Checkpoint 1**, which assesses your understanding of Modules 01 through 06.

Checkpoint 1 must be completed successfully before proceeding to the next stage of the course.

## 2. Learning Objectives

By completing this review, you should be able to:

- Explain what an API is and why APIs are important in distributed applications.
- Identify API providers and consumers.
- Describe the structure of HTTP requests and responses.
- Explain the purpose of an API contract.
- Select appropriate HTTP methods for common API operations.
- Distinguish between POST, PUT, and PATCH.
- Explain safe and idempotent HTTP methods.
- Apply API design principles to practical scenarios.

## 3. Review of Key Concepts

### 3.1 APIs

An Application Programming Interface defines how one software component interacts with another.

| Concept      | Description                                                                                |
|--------------|--------------------------------------------------------------------------------------------|
| API          | A defined interface through which software components communicate.                         |
| API Provider | The application or service that exposes the API.                                           |
| API Consumer | The application or service that uses the API.                                              |
| Endpoint     | A URL identifying a resource or operation exposed by an API.                               |
| API Contract | The documented interface, expected behavior, and requirements for interacting with an API. |

APIs allow applications to communicate without requiring consumers to understand the provider's internal implementation.

### 3.2 HTTP Requests and Responses

An HTTP request is sent by a consumer to a provider.

| Request Component | Purpose                                            |
|-------------------|----------------------------------------------------|
| Method            | Identifies the requested operation.                |
| URL               | Identifies the resource or endpoint.               |
| Headers           | Provide additional request information.            |
| Body              | Contains data submitted to the API, when required. |

An HTTP response is returned by the provider.

| Response Component | Purpose                                                                  |
|--------------------|--------------------------------------------------------------------------|
| Status Code        | Indicates the result of the request.                                     |
| Headers            | Provide additional response information.                                 |
| Body               | Contains returned data or information about the result, when applicable. |

### 3.3 Common HTTP Status Codes

| Status Code | Meaning               |
|-------------|-----------------------|
| 200         | OK                    |
| 201         | Created               |
| 204         | No Content            |
| 400         | Bad Request           |
| 401         | Unauthorized          |
| 403         | Forbidden             |
| 404         | Not Found             |
| 500         | Internal Server Error |

### 3.4 HTTP Methods

The five methods covered in this module are:

| Method | Purpose                                                        | Safe | Idempotent      |
|--------|----------------------------------------------------------------|------|-----------------|
| GET    | Retrieve a resource.                                           | Yes  | Yes             |
| POST   | Submit data or initiate processing; commonly create resources. | No   | Not generally   |
| PUT    | Create or replace a resource at a known URI.                   | No   | Yes             |
| PATCH  | Partially modify a resource.                                   | No   | Not necessarily |
| DELETE | Remove a resource.                                             | No   | Yes             |

### 3.5 Choosing the Correct Method

The distinction between POST, PUT, and PATCH is particularly important.

| Scenario                                             | Method | Reason                                                |
|------------------------------------------------------|--------|-------------------------------------------------------|
| Create a customer with a server-assigned identifier. | POST   | The provider determines the resource identifier.      |
| Replace the complete representation of customer 123. | PUT    | The consumer supplies the intended replacement state. |
| Change only the email address of customer 123.       | PATCH  | Only part of the resource is modified.                |
| Retrieve customer 123.                               | GET    | The consumer wants information.                       |
| Remove customer 123.                                 | DELETE | The consumer requests removal.                        |

### 3.6 Safe and Idempotent Methods

A safe method is intended to retrieve information without requesting a change to resource state.

An idempotent method has the same intended effect on resource state when the same request is made multiple times.

These concepts are important in distributed systems because requests can be retried after network failures or timeouts.

## 4. Knowledge Assessment

Answer the following questions without referring to the previous lessons.

### Exercise A: API Fundamentals

1. What does API stand for?
2. What is the purpose of an API?
3. What is the difference between an API provider and an API consumer?
4. Why should an API consumer not need to know the provider's internal implementation?
5. What is an API contract?
6. Why are APIs useful in distributed applications?

### Exercise B: HTTP Requests and Responses

Consider the following request:

```http
POST /customers HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
    "name": "Jane Smith",
    "email": "jane@example.com"
}
```

Answer the following:

1. What is the HTTP method?
2. What is the resource path?
3. What is the purpose of the `Content-Type` header?
4. What information is contained in the request body?
5. What response status code would commonly indicate successful creation?

### Exercise C: HTTP Methods

For each scenario, identify the appropriate HTTP method.

| Scenario                                             | Method |
|------------------------------------------------------|--------|
| Retrieve a list of customers.                        |        |
| Retrieve customer 123.                               |        |
| Create a customer with a server-assigned identifier. |        |
| Replace the complete representation of customer 123. |        |
| Change only the email address of customer 123.       |        |
| Delete customer 123.                                 |        |
| Submit a new order.                                  |        |
| Change the delivery address of an existing order.    |        |

### Exercise D: Safe and Idempotent Methods

1. Which of the five methods covered in this module are safe?
2. Which are idempotent?
3. Why is POST not generally idempotent?
4. Why is PUT idempotent?
5. Why does idempotency matter when a consumer retries a request?
6. Can PATCH be idempotent? Explain.

### Exercise E: API Design

A developer proposes the following API:

```text
GET /products/42
GET /products/42/delete
GET /products/42/change-price
POST /products
```

The intended operations are:

- Retrieve product 42.
- Delete product 42.
- Change the price of product 42.
- Create a new product.

Identify the problems with the proposed design and provide an improved endpoint and HTTP method for each operation.

## 5. Practical Assessment

### Scenario: Online Store API

You are designing an HTTP API for an online store.

The application must support:

- Retrieving products.
- Creating products.
- Replacing product information.
- Updating individual product fields.
- Deleting products.
- Creating customer orders.
- Retrieving customer orders.

Complete the following design table.

| Requirement                | Endpoint | HTTP Method | Expected Success Status |
|----------------------------|----------|-------------|-------------------------|
| Retrieve all products.     |          |             |                         |
| Retrieve product 42.       |          |             |                         |
| Create a product.          |          |             |                         |
| Replace product 42.        |          |             |                         |
| Change product 42's price. |          |             |                         |
| Delete product 42.         |          |             |                         |
| Create a customer order.   |          |             |                         |
| Retrieve order 456.        |          |             |                         |

For each operation, briefly explain why you selected the HTTP method.

Your design should be consistent and should distinguish between resource creation, replacement, partial modification, retrieval, and deletion.

## 6. Review of Common Design Mistakes

Before proceeding, make sure you understand why the following practices should be avoided.

| Mistake                                       | Correct Principle                                      |
|-----------------------------------------------|--------------------------------------------------------|
| Using GET to modify data.                     | GET should be safe.                                    |
| Using POST for every operation.               | Select methods according to the intended operation.    |
| Using PUT for an undocumented partial update. | PUT represents creation or replacement at a known URI. |
| Using PATCH without defining its behavior.    | Define the patch format and modification semantics.    |
| Ignoring idempotency.                         | Consider how requests behave when retried.             |
| Leaving API behavior undocumented.            | Maintain a clear API contract.                         |

## 7. Module Deliverables

This module is conceptual and does not introduce a Go implementation exercise.

Your deliverables are:

1. Completed Module 06 lessons.
2. Completed knowledge assessment.
3. Completed practical API design assessment.
4. Readiness to undertake Checkpoint 1.

The assessment exercises in this review are preparation for Checkpoint 1. Your instructor may use different questions or scenarios in the actual checkpoint.

## 8. Module Completion Criteria

You have completed Module 06 when you can:

- Explain the purpose and structure of an API.
- Describe how API consumers and providers interact.
- Explain HTTP requests and responses.
- Interpret common HTTP status codes.
- Explain the purpose of an API contract.
- Select appropriate HTTP methods for API operations.
- Distinguish between POST, PUT, and PATCH.
- Explain safe and idempotent behavior.
- Design a consistent set of HTTP endpoints for a simple application.

## Live demo

Be prepared to walk your instructor through the following conceptual API design tasks live:

1. **HTTP Request and Response Walkthrough:** Given a sample HTTP request and response, identify the method, resource path, headers, body, and status code, and explain what each communicates between consumer and provider.
2. **POST vs. PUT vs. PATCH:** Walk through a resource lifecycle (creating a record, replacing it, and updating a single field) and justify why you chose `POST`, `PUT`, or `PATCH` for each operation.
3. **Online Store API Design:** Present your completed Online Store API design table from Section 5, explaining your endpoint paths, HTTP methods, and expected success status codes.
4. **Safety and Idempotency under Retries:** Explain which HTTP methods are safe and/or idempotent, and walk through what happens if a client retries a timed-out `POST`, `PUT`, `PATCH`, or `DELETE` request.

## 9. Checkpoint 1: Course Foundations

<em>Checkpoint 1 follows Module 06 and is a separate course assessment.</em>

Checkpoint 1 assesses the foundational knowledge developed throughout Modules 01 through 06.

| Module                         | Assessment Coverage                                                              |
|--------------------------------|----------------------------------------------------------------------------------|
| Module 01: System Setup        | Development environment, IDEs, and development tools.                            |
| Module 02: Git and GitHub      | Version control, repositories, branches, pull requests, and tagging.             |
| Module 03: Introduction to Go  | Go toolchain, syntax, types, data structures, methods, concurrency, and I/O.     |
| Module 04: Make Is Your Friend | Makefiles, targets, build automation, formatting, vetting, and testing.          |
| Module 05: Clean Code and TDD  | Clean Code principles, refactoring, test-driven development, and test harnesses. |
| Module 06: API Principles      | APIs, HTTP requests and responses, HTTP methods, and API design.                 |

Checkpoint 1 is intended to verify that you have the foundational knowledge required for the API implementation modules that follow.

You must complete and pass Checkpoint 1 before proceeding.

## 10. Looking Ahead

After successfully completing Checkpoint 1, you will move into the next stage of the course: designing and implementing APIs using Go.

The foundational skills developed so far will be used to build, test, and maintain an application that exposes a well-defined API.

| [← Previous: Lesson 02](02-http-verbs.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------|:---------------------------------:|-------------------------------------------------:|
