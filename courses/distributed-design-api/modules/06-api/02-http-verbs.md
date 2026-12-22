| [← Previous: Lesson 01](01-what-is-an-api.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|

# Module 06: API Principles
## Lesson 02: HTTP Verbs

## 1. Introduction

HTTP methods, commonly called HTTP verbs, describe the operation a consumer wants an API provider to perform on a resource.

When designing an HTTP API, selecting the correct method is important. It helps establish a predictable interface, makes the API easier to understand, and allows consumers to interact with resources consistently.

This lesson examines five commonly used HTTP methods:

- POST
- PUT
- PATCH
- DELETE
- GET

Particular attention is given to the differences between POST, PUT, and PATCH, and when each should be used.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Explain the purpose of the five common HTTP methods.
- Describe the differences between POST, PUT, and PATCH.
- Select the appropriate method for a given API operation.
- Explain the concepts of safe and idempotent HTTP methods.
- Identify common mistakes in HTTP method selection.
- Apply HTTP method conventions when designing resource-oriented APIs.

## 3. HTTP Methods and Resources

An HTTP method describes what a consumer wants to do with a resource.

For example, consider an API that manages customers.

| Method | Example Endpoint | Intended Operation              |
|--------|------------------|---------------------------------|
| POST   | `/customers`     | Create a customer.              |
| PUT    | `/customers/123` | Create or replace customer 123. |
| PATCH  | `/customers/123` | Partially modify customer 123.  |
| DELETE | `/customers/123` | Delete customer 123.            |
| GET    | `/customers/123` | Retrieve customer 123.          |

The endpoint identifies the resource, while the HTTP method identifies the operation.

An API should use methods consistently so that consumers can understand its behavior without needing to know its internal implementation.

## 4. POST

The `POST` method submits data to a resource for processing.

It is commonly used to create a new resource when the server determines the resource's identifier.

For example:

```http
POST /customers HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
    "name": "Jane Smith",
    "email": "jane@example.com"
}
```

The API provider might create a customer and assign an identifier.

A successful response could be:

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /customers/123

{
    "id": 123,
    "name": "Jane Smith",
    "email": "jane@example.com"
}
```

### 4.1 Characteristics of POST

- Commonly used to create resources.
- The server commonly determines the new resource identifier.
- Can also be used to submit data for processing or initiate an operation.
- Is not generally idempotent.

POST is not limited to creating resources. For example, an API might use POST to submit an order, initiate a payment, or execute a search operation.

### 4.2 When to Use POST

Use POST when:

- Creating a resource in a collection where the server assigns its identifier.
- Submitting information for processing.
- Initiating an operation that is not naturally represented as a simple resource replacement or partial update.

For example:

```text
POST /customers
POST /orders
POST /payments
```

## 5. PUT

The `PUT` method creates or replaces the state of a resource at a known URI.

Unlike POST, the consumer generally identifies the resource being created or replaced.

For example:

```http
PUT /customers/123 HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "active": true
}
```

The API provider is being asked to make the resource at `/customers/123` match the supplied representation.

If the resource does not exist, the API may create it when that behavior is supported.

A successful replacement of an existing resource might return:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 123,
    "name": "Jane Smith",
    "email": "jane@example.com",
    "active": true
}
```

Alternatively, the provider may return `204 No Content` if no response body is needed.

### 5.1 Characteristics of PUT

- Identifies the target resource through its URI.
- Represents creation or replacement of the resource's state.
- Is idempotent when implemented according to HTTP semantics.
- Usually expects the consumer to provide the complete representation required for the replacement.

A PUT request should not be treated as a partial update simply because the provider happens to preserve fields that were not supplied. Its contract should clearly define replacement behavior.

### 5.2 When to Use PUT

Use PUT when:

- The consumer knows the resource identifier.
- The consumer is providing the intended complete state of the resource.
- Repeating the request should leave the resource in the same state.

For example:

```text
PUT /customers/123
PUT /products/42
PUT /settings/notifications
```

## 6. PATCH

The `PATCH` method applies a partial modification to an existing resource.

Unlike PUT, PATCH is intended for changes that do not require replacing the entire resource representation.

For example, suppose a customer resource contains:

```json
{
    "id": 123,
    "name": "Jane Smith",
    "email": "jane@example.com",
    "active": true
}
```

The consumer wants to change only the customer's email address.

A PATCH request might look like:

```http
PATCH /customers/123 HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
    "email": "jane.smith@example.com"
}
```

The API provider applies the requested modification while retaining other resource properties.

The exact meaning of the request body depends on the patch format defined by the API contract.

### 6.1 Characteristics of PATCH

- Intended for partial modification.
- Does not generally require the complete resource representation.
- Is not necessarily idempotent.
- Requires a clearly defined patch format and behavior.

For example, setting an email address to a particular value is generally idempotent. However, an operation that increments a counter is not idempotent if repeating it increments the counter again.

### 6.2 When to Use PATCH

Use PATCH when:

- Only selected fields need to change.
- Sending the complete resource representation would be unnecessary.
- The API contract defines how partial modifications are applied.

For example:

```text
PATCH /customers/123
PATCH /products/42
PATCH /orders/456
```

## 7. Choosing Between POST, PUT, and PATCH

These three methods are sometimes confused because all can result in a resource being created or changed.

The important distinction is the intent of the operation.

| Consideration          | POST                                                           | PUT                                                | PATCH                                            |
|------------------------|----------------------------------------------------------------|----------------------------------------------------|--------------------------------------------------|
| Primary purpose        | Submit data or initiate processing; commonly create resources. | Create or replace a resource at a known URI.       | Partially modify a resource.                     |
| Resource identifier    | Commonly assigned by the server.                               | Identified by the consumer through the URI.        | Identified by the consumer through the URI.      |
| Request representation | Data required for the operation.                               | Intended complete resource representation.         | Information describing the partial modification. |
| Idempotent             | Not generally.                                                 | Yes, when implemented according to HTTP semantics. | Not necessarily.                                 |
| Typical example        | Create a new customer.                                         | Replace customer 123.                              | Change customer 123's email address.             |

### 7.1 Decision Examples

Consider the following requirements.

| Requirement                                            | Appropriate Method | Reason                                                |
|--------------------------------------------------------|--------------------|-------------------------------------------------------|
| Create a new customer and let the server assign an ID. | POST               | The server determines the new resource URI.           |
| Replace all editable information for customer 123.     | PUT                | The consumer supplies the intended replacement state. |
| Change only the email address for customer 123.        | PATCH              | Only part of the resource needs modification.         |
| Submit an order for processing.                        | POST               | The request initiates an operation.                   |
| Replace the settings at a known URI.                   | PUT                | The consumer supplies the complete intended settings. |

The API contract must define the precise behavior of each operation. Do not choose a method solely because it happens to work with a particular implementation.

## 8. DELETE

The `DELETE` method requests removal of a resource.

For example:

```http
DELETE /customers/123 HTTP/1.1
Host: api.example.com
```

A successful response might be:

```http
HTTP/1.1 204 No Content
```

The API provider may also return `200 OK` with a response body describing the result.

### 8.1 Characteristics of DELETE

- Identifies the resource to be removed through its URI.
- Is idempotent according to HTTP semantics.
- Does not necessarily mean that the underlying data is physically erased immediately.

For example, an API might implement deletion as a soft delete, marking the resource as inactive rather than physically removing its database record.

Repeated DELETE requests should have the same intended effect on the resource state, even if the responses differ. For example, the first request might return `204`, while a later request returns `404` because the resource is no longer available.

### 8.2 When to Use DELETE

Use DELETE when a consumer requests removal of a resource.

Examples:

```text
DELETE /customers/123
DELETE /products/42
DELETE /orders/456
```

The API should define what deletion means, including any restrictions, dependencies, or retention requirements.

## 9. GET

The `GET` method retrieves a representation of a resource.

For example:

```http
GET /customers/123 HTTP/1.1
Host: api.example.com
Accept: application/json
```

A successful response might be:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 123,
    "name": "Jane Smith",
    "email": "jane@example.com",
    "active": true
}
```

GET requests can retrieve individual resources or collections of resources.

Examples:

```text
GET /customers
GET /customers/123
GET /products
GET /products/42
```

### 9.1 Characteristics of GET

- Retrieves information.
- Should not cause a requested change to the resource state.
- Is safe and idempotent.
- Commonly returns a response body containing the requested representation.

GET requests may include query parameters to filter, sort, or paginate results.

For example:

```text
GET /customers?active=true
GET /products?category=books
GET /orders?limit=20&page=2
```

A GET request should not be used to perform operations that change application state.

## 10. Safe and Idempotent Methods

Two important HTTP concepts are safety and idempotency.

Understanding these concepts helps API designers choose methods correctly.

### 10.1 Safe Methods

A safe method is one that is intended to retrieve information without requesting a change to the resource state.

The following methods are safe:

- GET
- HEAD
- OPTIONS

This course focuses primarily on GET.

A safe method does not guarantee that the server performs no internal activity. For example, the server may write access logs or update monitoring information. The important point is that the requested operation does not change the resource state.

### 10.2 Idempotent Methods

A method is idempotent when making the same request multiple times has the same intended effect on the resource state as making it once.

For example, consider:

```http
PUT /customers/123 HTTP/1.1
Content-Type: application/json

{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "active": true
}
```

Sending this request once or several times should leave the resource in the same intended state.

The commonly used HTTP methods have these characteristics:

| Method | Safe | Idempotent      |
|--------|------|-----------------|
| GET    | Yes  | Yes             |
| POST   | No   | Not generally   |
| PUT    | No   | Yes             |
| PATCH  | No   | Not necessarily |
| DELETE | No   | Yes             |

Idempotency is important in distributed applications because network failures can make it difficult for a consumer to know whether a request was successfully processed.

A consumer might retry a request after a timeout. Using an idempotent operation can help prevent repeated requests from producing unintended additional changes.

## 11. Common HTTP Method Design Mistakes

When designing APIs, avoid the following mistakes.

| Mistake                                       | Why It Is a Problem                                                               |
|-----------------------------------------------|-----------------------------------------------------------------------------------|
| Using GET to modify data.                     | GET is intended to be safe and should not request state changes.                  |
| Using POST for every operation.               | Consumers lose the consistency and meaning provided by standard HTTP methods.     |
| Using PUT for an undocumented partial update. | Consumers may not know whether omitted fields are replaced, retained, or cleared. |
| Using PATCH without defining patch behavior.  | Consumers cannot reliably predict how partial updates are applied.                |
| Returning success when an operation failed.   | Consumers cannot determine the actual outcome.                                    |
| Ignoring idempotency.                         | Retried requests may create duplicate or unintended operations.                   |

A well-designed API uses HTTP methods consistently and documents behavior clearly.

## 12. Exercise: Select the Correct HTTP Method

### Objective

Select the appropriate HTTP method for a set of API operations and explain the reasoning behind each choice.

No Go implementation is required for this exercise.

### Scenario

You are designing an API for an online store.

The API manages customers, products, and orders.

### Exercise A: Method Selection

For each operation, identify the most appropriate HTTP method.

| Operation                                               | HTTP Method |
|---------------------------------------------------------|-------------|
| Retrieve all products.                                  |             |
| Retrieve product 42.                                    |             |
| Create a new product with a server-assigned identifier. |             |
| Replace all editable information for product 42.        |             |
| Change only the price of product 42.                    |             |
| Delete product 42.                                      |             |
| Submit a new customer order.                            |             |
| Retrieve order 456.                                     |             |
| Change the delivery address on order 456.               |             |

### Exercise B: POST, PUT, or PATCH?

For each scenario, select POST, PUT, or PATCH and explain why.

1. A consumer submits a new customer record. The API assigns the customer ID.
2. A consumer knows the ID of a customer that needs to be created or replaced, and supplies the complete representation.
3. A consumer wants to change only the email address of an existing customer.
4. A consumer submits a payment request for processing.
5. A consumer wants to replace the complete settings representation at a known URI.

### Exercise C: Safe and Idempotent

For each HTTP method, identify whether it is safe and whether it is idempotent.

| Method | Safe? | Idempotent? |
|--------|-------|-------------|
| GET    |       |             |
| POST   |       |             |
| PUT    |       |             |
| PATCH  |       |             |
| DELETE |       |             |

### Exercise D: API Design Review

Consider the following proposed API operations:

```text
GET /customers/123/delete
GET /customers/123/update-email
POST /customers/123
POST /customers
```

Identify the design problems with these endpoints.

Propose a more appropriate endpoint and HTTP method for each intended operation:

- Delete customer 123.
- Change the email address of customer 123.
- Retrieve customer 123.
- Create a new customer.

Explain why your proposed design is preferable.

### Exercise E: Retry Behavior

A consumer submits a request to an API but receives no response because of a network timeout.

For each scenario, explain the potential consequences of retrying the request:

1. A POST request that creates an order.
2. A PUT request that replaces a customer's address.
3. A PATCH request that increments a customer's loyalty points.
4. A DELETE request that removes a product.

Explain why idempotency matters when designing APIs that operate across unreliable networks.

## 13. Review Questions

1. What is the purpose of an HTTP method?
2. What is the primary difference between POST and PUT?
3. When should PATCH be used instead of PUT?
4. Why should GET not be used to modify resources?
5. What does it mean for a method to be safe?
6. What does it mean for a method to be idempotent?
7. Why is DELETE considered idempotent?
8. Is every PATCH request idempotent? Explain.
9. Why might a consumer retry a request?
10. Why should an API contract define the behavior of each HTTP method?

## 14. Lesson Completion Criteria

You have completed this lesson when you can:

- Explain the purpose of POST, PUT, PATCH, DELETE, and GET.
- Distinguish between resource creation, replacement, and partial modification.
- Select an appropriate method for common API operations.
- Explain safe and idempotent behavior.
- Identify common HTTP method design mistakes.
- Complete the method-selection and API design exercises.

## 15. Next Lesson

The next lesson is **Module 06 Review**.

You will review API fundamentals, HTTP requests and responses, and HTTP method selection. After completing the module review, you will proceed to **Checkpoint 1**, which assesses your understanding of Modules 01 through 06.

| [← Previous: Lesson 01](01-what-is-an-api.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 03 →](03-review.md) |
|:----------------------------------------------|:---------------------------------:|:------------------------------------------------:|----------------------------------:|
