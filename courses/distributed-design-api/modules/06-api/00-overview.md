# Module 06: API Principles

## Introduction

Application Programming Interfaces (APIs) provide a standard way for software applications to communicate and exchange information.

In this module, you will be introduced to the fundamental concepts behind APIs, with particular emphasis on HTTP-based APIs. You will learn what an API is, why APIs are used, and how HTTP methods define the operations that clients can perform on resources.

Understanding these concepts is essential before moving on to designing and implementing APIs using Go.

This module focuses on the principles and semantics of APIs rather than implementing a complete API. Practical API development will be covered in subsequent modules.

## Learning Objectives

By the end of this module, you should be able to:

- Explain what an API is and why applications use APIs to communicate.
- Describe the relationship between API consumers and API providers.
- Explain the role of HTTP in API communication.
- Identify the purpose of the principal HTTP methods.
- Distinguish between retrieving, creating, replacing, modifying, and deleting resources.
- Explain the differences between POST, PUT, and PATCH.
- Select an appropriate HTTP method for a given API operation.
- Explain the concepts of safe and idempotent HTTP methods.

## Prerequisites

Before beginning this module, you should have completed Modules 01–05.

You should be comfortable with:

- Using your development environment and Visual Studio Code.
- Using Git and GitHub for version control and collaboration.
- Writing and executing Go programs.
- Working with Go functions, methods, structs, interfaces, and error handling.
- Using Make to automate development tasks.
- Writing and executing tests.
- Applying Clean Code and Test Driven Development principles.

You should also have completed the previous module's exercises and merged your work into `main`.

## Module Lessons

| Lesson | Topic           | Description                                                                                                   |
|--------|-----------------|---------------------------------------------------------------------------------------------------------------|
| 00     | Module Overview | Introduces the module, its objectives, and expected deliverables.                                             |
| 01     | What Is an API? | Explains APIs, their purpose, how applications communicate, and the roles of API consumers and providers.     |
| 02     | HTTP Verbs      | Introduces the HTTP methods used to interact with API resources, including GET, POST, PUT, PATCH, and DELETE. |
| 03     | Module Review   | Reviews the concepts covered in this module and prepares you for Checkpoint 1.                                |

## Topics Covered

### 1. What Is an API?

You will learn:

- What an Application Programming Interface is.
- Why applications expose APIs.
- How APIs allow independently developed applications to communicate.
- The difference between an API consumer and an API provider.
- How APIs define the operations and data that are available to consumers.
- How HTTP-based APIs use requests and responses to exchange information.

### 2. HTTP Verbs

You will examine the HTTP methods commonly used when designing APIs.

| Method | Purpose                                     | Typical Operation                             |
|--------|---------------------------------------------|-----------------------------------------------|
| GET    | Retrieve information                        | Retrieve a customer or list of customers.     |
| POST   | Submit data or initiate an operation        | Create a new customer.                        |
| PUT    | Create or replace a resource at a known URI | Replace a customer's complete representation. |
| PATCH  | Partially modify a resource                 | Change a customer's email address.            |
| DELETE | Remove a resource                           | Delete a customer.                            |

Particular attention will be given to understanding when to use POST, PUT, and PATCH.

You will also be introduced to the concepts of:

- Safe HTTP methods.
- Idempotent HTTP methods.
- Resource-oriented API design.
- The relationship between HTTP methods and resource operations.

## Learning Approach

This module is primarily conceptual.

You will work through explanations and practical scenarios to determine which HTTP methods are appropriate for different API operations.

You should focus on understanding the intended behavior of each method rather than memorizing a list of definitions.

These concepts will be used in later modules when you begin designing and implementing HTTP APIs in Go.

## Expected Deliverables

By the end of this module, you should have:

1. Completed the lessons on APIs and HTTP methods.
2. Completed the knowledge and scenario-based exercises.
3. Demonstrated that you can select appropriate HTTP methods for common API operations.
4. Completed the module review.

## Checkpoint 1: Course Foundations

After completing Module 06, you will proceed to **Checkpoint 1**, which assesses your understanding of Modules 01–06.

Checkpoint 1 is a course-level knowledge assessment. It is intended to confirm that you understand the foundational tools, programming concepts, development practices, and API principles required for the next stage of the course.

The checkpoint will cover:

| Module | Assessment Subject                     |
|--------|----------------------------------------|
| 01     | System Setup                           |
| 02     | Git and GitHub                         |
| 03     | Introduction to Go                     |
| 04     | Make                                   |
| 05     | Clean Code and Test Driven Development |
| 06     | API Principles                         |

The checkpoint will include questions covering fundamental concepts, practical scenarios, code comprehension, and development workflows.

You must successfully complete Checkpoint 1 before proceeding to the next stage of the course.

## Module Completion Criteria

You have successfully completed this module when:

- [ ] You can explain what an API is.
- [ ] You understand the relationship between API consumers and providers.
- [ ] You understand how HTTP requests and responses support API communication.
- [ ] You can explain the purpose of GET, POST, PUT, PATCH, and DELETE.
- [ ] You can distinguish between POST, PUT, and PATCH.
- [ ] You understand safe and idempotent HTTP methods.
- [ ] You have completed the module review.
- [ ] You are ready to attempt Checkpoint 1.

## Looking Ahead

Checkpoint 1 marks the end of the course's foundational stage.

Once you have successfully completed the checkpoint, you will move into the next stage of the course, where you will begin applying these concepts to the design and implementation of distributed applications and HTTP APIs using Go.

## The lessons

| Lesson | Topic                                            | You'll install |
|--------|--------------------------------------------------|----------------|
| 01     | [What Is an API?](01-what-is-an-api.md)          | Nothing        |
| 02     | [HTTP Verbs](02-http-verbs.md)                   | Nothing        |
| 03     | [Module 06 Review: API Principles](03-review.md) | Nothing        |