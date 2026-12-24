# Distributed Design: API Development with Go

**Course overview and instructor welcome**

## Purpose of this course

This is a hands-on, self-paced course focused on designing, developing, testing, and deploying a distributed application using **Go**, **GitHub**, and **AWS**. Rather than copying completed solutions, you work from implementation briefs and supplied test suites—designing and implementing each component yourself until all requirements and tests pass.

## What you will build

You will build and deploy a **distributed Go API application** composed of well-defined services and interfaces, backed by automated tests, clean configuration and secret management, structured logging/observability, and repeatable AWS deployment workflows.

## What you will learn

- **Workstation & Go Toolchain:** setting up and maintaining a consistent Go development environment with package managers (Homebrew/Chocolatey) and VS Code
- **Git & GitHub Workflow:** branches, focused commits, pull requests, code reviews, changelogs, and annotated tags
- **API Design & Go Implementation:** clear package boundaries, well-defined interfaces, and maintainable idiomatic Go
- **Distributed Application Design:** building components that communicate reliably across service boundaries
- **Automated Testing:** writing, running, and troubleshooting tests against explicit implementation briefs and acceptance criteria
- **Operational Readiness:** configuration, secrets hygiene, logging, error handling, and observability
- **AWS Deployment:** packaging, deploying, and reasoning through cloud architecture trade-offs on AWS

## How the course works

The course is divided into modules, and each module into focused lessons, implementation outlines, supplied tests (where applicable), and a review lesson. You work at your own pace on macOS (Terminal) or Windows (PowerShell), completing each module on its own Git branch before opening a pull request and tagging the milestone.

## Your instructor
<img src="../../../shared/images/cafe_dumonde.jpeg" alt="Charles Burrell" width="300" />

**Charles Burrell** is a US Navy veteran with a degree in Informatics from the University of Washington. Over 20 years he has worked at more than half a dozen companies, and he built this course to share what he has learned along the way.

## Getting help

Stuck? Please ask. Everyone gets stuck, and a good question is the fastest way out.

- **Email:** deltafront@gmail.com
- **Discord:** https://discord.gg/3H8EXZNKn (discuss issues and ask for help)

### Discord ground rules

1. **Paste the full error.** Copy the whole message from your terminal, not just the last line, so we can see what happened.
2. **Be helpful.** Answer what you can, and be kind. You were a beginner once, too.

## Table of Contents

- **[Module 01: System Setup](01-system-setup/00-overview.md)**
  - [Lesson 01: Package Managers — Homebrew and Chocolatey](01-system-setup/01-package-managers-homebrew-and-chocolatey.md)
  - [Lesson 02: Understanding and Installing an IDE](01-system-setup/02-understanding-and-installing-an-ide.md)
  - [Lesson 03: Review](01-system-setup/03-review.md)
- **[Module 02: Git and GitHub](02-github/00-overview.md)**
  - [Lesson 01: Introduction to Git and GitHub](02-github/01-introduction-to-git-and-github.md)
  - [Lesson 02: Creating a GitHub Account](02-github/02-creating-a-github-account.md)
  - [Lesson 03: Installing Git](02-github/03-installing-git.md)
  - [Lesson 04: Creating a GitHub Repository](02-github/04-creating-a-github-repository.md)
  - [Lesson 05: Creating a Local Repository](02-github/05-creating-a-local-repository.md)
  - [Lesson 06: Branch-Based Development](02-github/06-branch-based-development.md)
  - [Lesson 07: Pull Requests](02-github/07-pull-requests.md)
  - [Lesson 08: Branch Protection and Repository Rulesets](02-github/08-branch-protection-and-repository-rulesets.md)
  - [Lesson 09: Tagging and Releases](02-github/09-tagging-and-releases.md)
  - [Lesson 10: Review](02-github/10-review.md)
- **[Module 03: Introduction to Go](03-go/00-overview.md)**
  - [Lesson 01: Installing Go](03-go/01-installing-go.md)
  - [Lesson 02: Creating and Executing Go Programs](03-go/02-creating-and-executing-go-programs.md)
  - [Lesson 03: Introduction to Go Syntax](03-go/03-introduction-to-go-syntax.md)
  - [Lesson 04: Primitive Types](03-go/04-primitive-types.md)
  - [Lesson 05: Data Structures](03-go/05-data-structures.md)
  - [Lesson 06: Custom Types and Methods](03-go/06-custom-types-and-methods.md)
  - [Lesson 07: Object-Oriented Design Principles](03-go/07-object-oriented-design-principles.md)
  - [Lesson 08: Concurrency — Goroutines and Channels](03-go/08-concurrency-goroutines-and-channels.md)
  - [Lesson 09: Input and Output in Go](03-go/09-input-and-output-in-go.md)
  - [Lesson 10: Review](03-go/10-review.md)
- **[Module 04: Make Is Your Friend](04-make/00-overview.md)**
  - [Lesson 01: Introduction to Makefiles](04-make/01-introduction-to-makefiles.md)
  - [Lesson 02: Installing Make](04-make/02-installing-make.md)
  - [Lesson 03: Review](04-make/03-review.md)
- **[Module 05: Clean Code and Test Driven Development](05-clean-code-tdd/00-overview.md)**
  - [Lesson 01: Principles of Clean Code](05-clean-code-tdd/01-principles-of-clean-code.md)
  - [Lesson 02: Principles of Test Driven Development](05-clean-code-tdd/02-principles-of-test-driven-development.md)
  - [Lesson 03: Review](05-clean-code-tdd/03-review.md)
- **[Module 06: API Principles](06-api/00-overview.md)**
  - [Lesson 01: What Is an API?](06-api/01-what-is-an-api.md)
  - [Lesson 02: HTTP Verbs](06-api/02-http-verbs.md)
  - [Lesson 03: Review](06-api/03-review.md)
- **[Module 07: OpenAPI Specification](07-openapi/00-overview.md)**
  - [Lesson 01: Introduction to OpenAPI](07-openapi/01-introduction-to-openapi.md)
  - [Lesson 02: Writing Reusable OpenAPI Components](07-openapi/02-writing-reusable-openapi-components.md)
  - [Lesson 03: Review](07-openapi/03-review.md)
- **[Module 08: Application High-Level Design](08-application-design/00-overview.md)**
  - [Lesson 01: Service Responsibilities and Communication](08-application-design/01-service-responsibilities-and-communication.md)
  - [Lesson 02: Asynchronous Processing and Job Management](08-application-design/02-asynchronous-processing-and-job-management.md)
  - [Lesson 03: Data Persistence and Duplicate Detection](08-application-design/03-data-persistence-and-duplicate-detection.md)
  - [Lesson 04: Logging and Operational Considerations](08-application-design/04-logging-and-operational-considerations.md)
  - [Lesson 05: Review](08-application-design/05-review.md)
- **[Module 09: DB Service Design](09-db-service-design/00-overview.md)**
  - [Lesson 01: DB Service Inputs](09-db-service-design/01-db-service-inputs.md)
  - [Lesson 02: DB Service Outputs](09-db-service-design/02-db-service-outputs.md)
  - [Lesson 03: Possible Errors](09-db-service-design/03-possible-errors.md)
  - [Lesson 04: DB Service OpenAPI Specification](09-db-service-design/04-db-service-openapi-specification.md)
  - [Lesson 05: Review](09-db-service-design/05-review.md)
- **[Module 10: Module 10 Overview — DB Design](10-db-design/00-overview.md)**
  - [Lesson 01: Introduction to DynamoDB](10-db-design/01-introduction-to-dynamodb.md)
  - [Lesson 02: DynamoDB Table Concepts](10-db-design/02-dynamodb-table-concepts.md)
  - [Lesson 03: DynamoDB Table Schema](10-db-design/03-dynamodb-table-schema.md)
  - [Lesson 04: Review](10-db-design/04-review.md)
- **[Module 11: Scanner Service Design](11-scanner-service-design/00-overview.md)**
  - [Lesson 01: Defining the Input and Output](11-scanner-service-design/01-defining-the-input-and-output.md)
  - [Lesson 02: Identifying Possible Errors](11-scanner-service-design/02-identifying-possible-errors.md)
  - [Lesson 03: Introduction to AWS Lambda](11-scanner-service-design/03-introduction-to-aws-lambda.md)
  - [Lesson 04: Introduction to Amazon SQS](11-scanner-service-design/04-introduction-to-amazon-sqs.md)
  - [Lesson 05: Scanner Service Workflow](11-scanner-service-design/05-scanner-service-workflow.md)
  - [Lesson 06: Review](11-scanner-service-design/06-review.md)
- **[Module 12: PIISI Design](12-piisi-design/00-overview.md)**
  - [Lesson 01: Defining the Inputs](12-piisi-design/01-defining-the-inputs.md)
  - [Lesson 02: Defining the Outputs](12-piisi-design/02-defining-the-outputs.md)
  - [Lesson 03: Identifying Possible Errors](12-piisi-design/03-identifying-possible-errors.md)
  - [Lesson 04: Creating the OpenAPI Specification](12-piisi-design/04-creating-the-openapi-specification.md)
  - [Lesson 05: Review](12-piisi-design/05-review.md)
- **[Module 13: Common Library Components](13-common-library/00-overview.md)**
  - [Lesson 01: Write Once, Use in Many Places](13-common-library/01-write-once-use-in-many-places.md)
  - [Lesson 02: Shared Errors](13-common-library/02-shared-errors.md)
  - [Lesson 03: Shared Request and Response Types](13-common-library/03-shared-request-and-response-types.md)
  - [Lesson 04: Shared Job and Scan Types](13-common-library/04-shared-job-and-scan-types.md)
  - [Lesson 05: Making the Library Available](13-common-library/05-making-the-library-available.md)
  - [Lesson 06: Review](13-common-library/06-review.md)
- **Appendices**
  - [Appendix A: External Resources Reference](../appendices/appendix-a-external-resources.md)
