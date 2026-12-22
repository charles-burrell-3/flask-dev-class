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

- **[Module 01: System Setup --- Overview](01-system-setup/00-overview.md)**
  - [Lesson 1.1: Package Managers --- Homebrew and Chocolatey](01-system-setup/01-package-managers.md)
  - [Lesson 1.2: Understanding and Installing an IDE](01-system-setup/02-ide-setup.md)
  - [Lesson 1.3: System Setup --- Review](01-system-setup/03-review.md)
- **[Module 02: Git and GitHub](02-github/00-overview.md)**
  - [Lesson 2.1: Introduction to Git and GitHub](02-github/01-introduction-to-git-and-github.md)
  - [Lesson 2.2: Creating a GitHub Account](02-github/02-accounts.md)
  - [Lesson 2.3: Installing Git](02-github/03-install.md)
  - [Lesson 2.4: Creating a GitHub Repository](02-github/04-remote-repository.md)
  - [Lesson 2.5: Creating a Local Repository](02-github/05-local-repository.md)
  - [Lesson 2.6: Branch-Based Development](02-github/06-branch-development.md)
  - [Lesson 2.7: Pull Requests](02-github/07-pull-request.md)
  - [Lesson 2.8: Branch Protection and Repository Rulesets](02-github/08-branch-protection.md)
  - [Lesson 2.9: Tagging and Releases](02-github/09-tagging-release.md)
  - [Lesson 2.10: Module 02 Review: Git and GitHub](02-github/10-review.md)
- **[Module 03: Introduction to Go](03-go/00-overview.md)**
  - [Lesson 3.1: Installing Go](03-go/01-installation.md)
  - [Lesson 3.2: Creating and Executing Go Programs](03-go/02-go-program.md)
  - [Lesson 3.3: Introduction to Go Syntax](03-go/03-syntax.md)
  - [Lesson 3.4: Primitive Types](03-go/04-primatives.md)
  - [Lesson 3.5: Data Structures](03-go/05-data-structures.md)
  - [Lesson 3.6: Custom Types and Methods](03-go/06-custom-types.md)
  - [Lesson 3.7: Object-Oriented Design Principles](03-go/07-oop.md)
  - [Lesson 3.8: Concurrency — Goroutines and Channels](03-go/08-concurrency.md)
  - [Lesson 3.9: Input and Output in Go](03-go/09-io.md)
  - [Lesson 3.10: Module 03 Review: Introduction to Go](03-go/10-review.md)
- **[Module 04: Make Is Your Friend](04-make/00-overview.md)**
  - [Lesson 4.1: Introduction to Makefiles](04-make/01-makefile.md)
  - [Lesson 4.2: Installing Make](04-make/02-installation.md)
  - [Lesson 4.3: Module 04 Review: Make Is Your Friend](04-make/03-review.md)
- **[Module 05: Clean Code and Test Driven Development](05-clean-code-tdd/00-overview.md)**
  - [Lesson 5.1: Principles of Clean Code](05-clean-code-tdd/01-clean-code.md)
  - [Lesson 5.2: Principles of Test Driven Development](05-clean-code-tdd/02-tdd.md)
  - [Lesson 5.3: Clean Code and Test Driven Development — Review](05-clean-code-tdd/03-review.md)
- **Appendices**
  - [Appendix A: External Resources Reference](../appendices/appendix-a-external-resources.md)
