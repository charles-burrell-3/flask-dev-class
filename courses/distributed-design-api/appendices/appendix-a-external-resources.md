| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix A: External Resources Reference

A taxonomic directory of the external websites, documentation, tools, and
services referenced across *Distributed Design: API Development with Go*.
Resources are grouped by category, with the module(s) where each is introduced
or used.

## Course Community & Support

| Resource       | Link                                                 | Used in         | Notes                                                     |
|----------------|------------------------------------------------------|-----------------|-----------------------------------------------------------|
| Course Discord | [discord.gg/3H8EXZNKn](https://discord.gg/3H8EXZNKn) | Course Overview | Ask questions, share errors, and discuss design decisions |

## Package Managers & Developer Environment

| Resource                 | Link                                                                                 | Used in          | Notes                                                                                                       |
|--------------------------|--------------------------------------------------------------------------------------|------------------|-------------------------------------------------------------------------------------------------------------|
| Homebrew                 | [brew.sh](https://brew.sh/)                                                          | Module 01 onward | macOS package manager for repeatable workstation setup                                                      |
| Chocolatey               | [chocolatey.org/install](https://chocolatey.org/install)                             | Module 01 onward | Windows package manager ([chocolatey.org](https://chocolatey.org/))                                         |
| Visual Studio Code       | [code.visualstudio.com](https://code.visualstudio.com/)                              | Module 01 onward | Recommended cross-platform code editor with integrated terminal                                             |
| Go Extension for VS Code | [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=golang.go) | Module 01 onward | Official Go language support extension ([VS Code Go docs](https://code.visualstudio.com/docs/languages/go)) |
| GNU Make                 | [gnu.org/software/make](https://www.gnu.org/software/make/manual/make.html)          | Module 04 onward | Task runner (`make`) for building, formatting, vetting, and testing Go modules                              |

## Programming Language & Toolchain

| Resource | Link                              | Used in          | Notes                                                                                                     |
|----------|-----------------------------------|------------------|-----------------------------------------------------------------------------------------------------------|
| Go       | [go.dev/doc](https://go.dev/doc/) | Module 03 onward | Primary language docs ([downloads](https://go.dev/dl/), [installation guide](https://go.dev/doc/install)) |

## Version Control & Collaboration

| Resource   | Link                                                                                                                        | Used in          | Notes                                                                                 |
|------------|-----------------------------------------------------------------------------------------------------------------------------|------------------|---------------------------------------------------------------------------------------|
| Git        | [git-scm.com/doc](https://git-scm.com/doc)                                                                                  | Module 02 onward | Distributed version control system for branches, commits, and tags                    |
| GitHub     | [github.com](https://github.com/)                                                                                           | Module 02 onward | Remote hosting, pull requests, and reviews ([new repository](https://github.com/new)) |
| GitHub 2FA | [docs.github.com (2FA)](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa) | Module 02        | Securing your GitHub account with two-factor authentication                           |

## API Design & Specifications

| Resource                    | Link                                                                              | Used in          | Notes                                                                          |
|-----------------------------|-----------------------------------------------------------------------------------|------------------|--------------------------------------------------------------------------------|
| HTTP (MDN Web Docs)         | [developer.mozilla.org (HTTP)](https://developer.mozilla.org/en-US/docs/Web/HTTP) | Module 06 onward | Reference for HTTP methods, status codes, headers, safety, and idempotency     |
| OpenAPI Specification (3.1) | [spec.openapis.org](https://spec.openapis.org/oas/latest.html)                    | Modules 07, 09   | Formal specification for describing HTTP API contracts and reusable components |
| Swagger Editor              | [editor.swagger.io](https://editor.swagger.io/)                                   | Modules 07, 09   | Browser-based editor and validator for OpenAPI specifications                  |

## Cloud Hosting, AWS Services & Deployment

| Resource                  | Link                                                                                                                  | Used in                          | Notes                                                                                                                                                                                                      |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Amazon Web Services (AWS) | [docs.aws.amazon.com](https://docs.aws.amazon.com/)                                                                   | Course baseline (Modules 10–11+) | Target cloud hosting and deployment platform for the course                                                                                                                                                |
| Amazon DynamoDB           | [DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html)        | Module 10                        | Managed NoSQL key-value and document database used for DB Service persistence                                                                                                                              |
| AWS Lambda                | [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)                               | Module 11                        | Serverless compute service for running the Scanner Service on demand ([Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html))                                          |
| Amazon SQS                | [Amazon SQS Developer Guide](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html) | Module 11                        | Managed message queue decoupling API submissions from asynchronous scanning ([Dead-Letter Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)) |

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
