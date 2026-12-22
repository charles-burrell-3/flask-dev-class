| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-http-verbs.md) |
|:----------------------------------|:------------------------------------------------:|--------------------------------------:|

# Module 06: API Principles
## Lesson 01: What Is an API?

## 1. Introduction

An Application Programming Interface (API) defines how one software application or component interacts with another.

APIs allow software systems to communicate without requiring each system to understand the internal implementation of the other. They establish a defined way to request information, submit data, and perform operations.

APIs are fundamental to distributed application development. In this course, you will use Go to build an API that allows other applications to interact with your application over a network.

This lesson introduces APIs, their purpose, and the basic concepts needed to understand how an HTTP-based API works.

## 2. Learning Objectives

By the end of this lesson, you should be able to:

- Define an API and explain its purpose.
- Describe the relationship between an API provider and an API consumer.
- Explain how APIs enable communication between software systems.
- Identify the main components of an API request and response.
- Distinguish between an API's public interface and its internal implementation.
- Explain how HTTP is used to expose APIs over a network.

## 3. What Is an API?

An API is a defined interface through which one software component can interact with another.

An API specifies the operations that are available, the information required to perform them, and the results that can be expected.

For example, consider an application that manages customer information. Other applications might need to:

- Retrieve a customer's details.
- Create a new customer.
- Update an existing customer's information.
- Delete a customer.

Rather than allowing other applications to access the customer application's database directly, the application can expose an API that provides these operations.

The API defines how consumers interact with the application while allowing the application to control how those operations are implemented.

### 3.1 API Provider and API Consumer

An API interaction involves two primary roles.

| Role         | Description                                                                            |
|--------------|----------------------------------------------------------------------------------------|
| API Provider | The application or service that exposes the API and performs the requested operations. |
| API Consumer | The application, service, or client that uses the API.                                 |

For example, a web application might request customer information from a Go-based API.

In this scenario:

- The Go application is the API provider.
- The web application is the API consumer.
- The API defines how the web application requests customer information.

The consumer does not need to know how the provider stores or retrieves customer information internally.

### 3.2 Why Use APIs?

APIs provide several important benefits.

| Benefit                | Explanation                                                                                         |
|------------------------|-----------------------------------------------------------------------------------------------------|
| Separation of concerns | Consumers interact with a defined interface rather than internal implementation details.            |
| Reusability            | Multiple applications can use the same API.                                                         |
| Interoperability       | Applications written in different programming languages can communicate through a common interface. |
| Maintainability        | Internal implementation details can change without necessarily affecting consumers.                 |
| Security               | The provider can control which operations and information consumers can access.                     |
| Scalability            | API-based services can be deployed and scaled independently.                                        |

These characteristics make APIs particularly useful when designing distributed applications.

## 4. APIs and Distributed Applications

A distributed application consists of components that communicate across a network.

These components may run:

- On the same physical computer.
- On separate computers within the same network.
- In different cloud environments.
- Across geographically distributed infrastructure.

An API provides a defined interface for communication between these components.

Consider the following example:

```text
+-------------------+
|   Web Application |
|                   |
|   API Consumer    |
+---------+---------+
          |
          | HTTP Request
          v
+-------------------+
|    Go API         |
|                   |
|   API Provider    |
+---------+---------+
          |
          | Application Logic
          v
+-------------------+
|     Database      |
+-------------------+
```

The web application communicates with the Go API. The Go API processes the request and interacts with the database when necessary.

The web application does not need direct access to the database.

This separation allows the API provider to manage validation, business rules, security, and data access independently of its consumers.

## 5. What Is an HTTP API?

An HTTP API is an API that uses the Hypertext Transfer Protocol (HTTP) to exchange requests and responses.

HTTP is the protocol commonly used by web browsers and web servers. It can also be used by applications and services to communicate.

An HTTP API typically exposes resources through URLs and defines operations that consumers can perform on those resources.

For example:

```text
https://api.example.com/customers
```

This URL identifies a customer-related resource.

A consumer might use the API to retrieve a list of customers or submit information to create a new customer.

The HTTP method used with the URL helps define the requested operation. HTTP methods are covered in the next lesson.

## 6. Understanding an HTTP Request

An HTTP request is a message sent by a consumer to an API provider.

A request generally contains the following components:

| Component | Purpose                                             |
|-----------|-----------------------------------------------------|
| Method    | Identifies the operation being requested.           |
| URL       | Identifies the resource or endpoint being accessed. |
| Headers   | Provide additional information about the request.   |
| Body      | Contains data sent to the API, when required.       |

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

This request contains:

- The HTTP method `POST`.
- The resource path `/customers`.
- A `Content-Type` header indicating JSON data.
- A request body containing customer information.

The example illustrates the structure of a request. The next lesson will examine HTTP methods in detail.

## 7. Understanding an HTTP Response

An HTTP response is the message returned by the API provider to the consumer.

A response generally contains:

| Component   | Purpose                                                                  |
|-------------|--------------------------------------------------------------------------|
| Status code | Indicates the result of the request.                                     |
| Headers     | Provide additional information about the response.                       |
| Body        | Contains returned data or information about the result, when applicable. |

For example:

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
    "id": 123,
    "name": "Jane Smith",
    "email": "jane@example.com"
}
```

This response indicates that a resource was successfully created.

### 7.1 HTTP Status Codes

HTTP status codes communicate the result of a request.

| Status Code | Meaning               | Typical Use                                             |
|-------------|-----------------------|---------------------------------------------------------|
| 200         | OK                    | Request completed successfully.                         |
| 201         | Created               | A resource was successfully created.                    |
| 204         | No Content            | Request succeeded without a response body.              |
| 400         | Bad Request           | The request is invalid or malformed.                    |
| 401         | Unauthorized          | Authentication is required or has failed.               |
| 403         | Forbidden             | The consumer is not permitted to perform the operation. |
| 404         | Not Found             | The requested resource does not exist.                  |
| 500         | Internal Server Error | The provider encountered an unexpected error.           |

The status code is an important part of an API's contract. Consumers use it to determine whether an operation succeeded and how to respond.

## 8. The API Contract

An API contract describes how consumers are expected to interact with an API.

It defines the interface that the provider promises to support.

An API contract commonly specifies:

- Available endpoints.
- Supported HTTP methods.
- Required request headers.
- Request parameters and body formats.
- Response formats.
- HTTP status codes.
- Validation rules.
- Authentication and authorization requirements.
- Error response formats.

For example, an API contract might specify that:

- `GET /customers/123` retrieves customer 123.
- `POST /customers` creates a customer.
- A customer must have a name and valid email address.
- Successful customer creation returns HTTP `201 Created`.
- Requests for unknown customers return HTTP `404 Not Found`.

The API provider must implement the behavior described by the contract.

The consumer should be able to rely on the contract without needing to understand the provider's internal code.

## 9. API Interface Versus Implementation

An important principle of API design is separating the public interface from the internal implementation.

The public interface defines what consumers can do.

The implementation defines how the provider performs those operations.

For example, an API might provide an operation to retrieve a customer:

```text
GET /customers/123
```

Internally, the provider might:

1. Validate the request.
2. Check whether the consumer is authorized.
3. Retrieve the customer from a database.
4. Convert the result into a response.
5. Return the response to the consumer.

The consumer does not need to know these implementation details.

The provider could later change its database, introduce caching, or reorganize its internal code without changing the API contract.

However, changing the public interface or its documented behavior may affect consumers and should be managed carefully.

## 10. Exercise: Identify API Components

### Objective

Demonstrate an understanding of API providers, consumers, requests, responses, and API contracts.

This is a conceptual exercise. No Go implementation is required.

### Scenario

A company operates an online store.

The store has:

- A web application used by customers.
- A Go-based API that provides access to store functionality.
- A database containing customer and product information.

The web application uses the API to retrieve products, create customer accounts, and submit orders.

### Exercise A: Identify the Components

For each item, identify whether it is an API provider, API consumer, resource, or internal implementation component.

| Item                                       | Your Answer |
|--------------------------------------------|-------------|
| Web application                            |             |
| Go-based API                               |             |
| Customer information                       |             |
| Product database                           |             |
| Application requesting product information |             |

### Exercise B: Identify Request Components

Consider the following request:

```http
GET /products/42 HTTP/1.1
Host: api.example.com
Accept: application/json
```

Identify:

1. The HTTP method.
2. The resource path.
3. The host.
4. The purpose of the `Accept` header.
5. Whether this request contains a body.

### Exercise C: Interpret Responses

For each response, explain what the status code communicates to the consumer.

| Status Code | Explanation |
|-------------|-------------|
| 200         |             |
| 201         |             |
| 400         |             |
| 401         |             |
| 404         |             |
| 500         |             |

### Exercise D: Understand the API Contract

For the online store scenario, describe the information that should be included in the API contract for an operation that creates a customer account.

Your answer should consider:

- The endpoint.
- The HTTP method.
- Required request information.
- Successful response.
- Possible error responses.

### Exercise E: Interface and Implementation

Explain why the web application should interact with the Go API rather than access the database directly.

Identify two internal implementation details that the API provider should be able to change without requiring changes to the consumer.

## 11. Review Questions

1. What is an API?
2. What is the difference between an API provider and an API consumer?
3. Why are APIs useful in distributed applications?
4. What is the purpose of an HTTP request?
5. What information is commonly included in an HTTP response?
6. What is an API contract?
7. Why should consumers be independent of the provider's internal implementation?
8. What is the purpose of an HTTP status code?

## 12. Lesson Completion Criteria

You have completed this lesson when you can:

- Explain what an API is and why applications use APIs.
- Identify API providers and consumers.
- Describe the basic structure of HTTP requests and responses.
- Interpret common HTTP status codes.
- Explain the purpose of an API contract.
- Complete the conceptual exercises.

## 13. Next Lesson

The next lesson is **Lesson 02: HTTP Verbs**.

You will examine the HTTP methods used by APIs, including POST, PUT, PATCH, DELETE, and GET, and learn how to select the appropriate method for a given operation.

| [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 02 →](02-http-verbs.md) |
|:----------------------------------|:------------------------------------------------:|--------------------------------------:|
