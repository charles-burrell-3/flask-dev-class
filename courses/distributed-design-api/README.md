# Distributed Design: API Development with Go — Course Materials

[![Discord](https://img.shields.io/badge/Discord-Join%20Course%20Community-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/3H8EXZNKn)
![Modules](https://img.shields.io/badge/Modules-01--05%20Available-2EA44F?style=for-the-badge)
![Platforms](https://img.shields.io/badge/Platforms-macOS%20%7C%20Windows-lightgrey?style=for-the-badge)

![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
[![Developed with ChatGPT](https://img.shields.io/badge/Developed%20with-ChatGPT-74AA9C?style=for-the-badge&logo=openai&logoColor=white)](https://chatgpt.com)

This folder holds the instructor and student materials for a hands-on course in
distributed API development with **Go**, **GitHub**, and **AWS**. Students work
from implementation briefs and supplied test suites rather than completed
solutions—designing, implementing, testing, and deploying each component until
all requirements pass. Every file is plain Markdown written to convert cleanly
to PDF.

*Note: This course was developed with the assistance of [ChatGPT](https://chatgpt.com).*

Start here: **[Course Overview & Full Table of Contents](modules/0-course-overview-sheet.md)**

## Files, in reading order

| File                                                                                       | Contents                                                                              |
|--------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| [modules/0-course-overview-sheet.md](modules/0-course-overview-sheet.md)                   | Course overview, learning outcomes, instructor welcome, and full TOC                  |
| [modules/01-system-setup/00-overview.md](modules/01-system-setup/00-overview.md)           | Module 01: System Setup (Homebrew/Chocolatey, VS Code orientation, review)            |
| [modules/02-github/00-overview.md](modules/02-github/00-overview.md)                       | Module 02: Git and GitHub (accounts, install, branches, PRs, rulesets, tags)          |
| [modules/03-go/00-overview.md](modules/03-go/00-overview.md)                               | Module 03: Introduction to Go (syntax, types, data structures, OOP, concurrency, I/O) |
| [modules/04-make/00-overview.md](modules/04-make/00-overview.md)                           | Module 04: Make Is Your Friend (Makefiles, installation, build/fmt/vet/test)          |
| [modules/05-clean-code-tdd/00-overview.md](modules/05-clean-code-tdd/00-overview.md)       | Module 05: Clean Code and Test Driven Development (refactoring & Red-Green-Refactor)  |
| [appendices/appendix-a-external-resources.md](appendices/appendix-a-external-resources.md) | Appendix A: Taxonomic reference of external links, tools, and docs                    |

*(Additional modules covering Git/GitHub, Go toolchain, API design, distributed components, automated testing, observability, and AWS deployment will be added as the course expands.)*

## Learning outcomes

By the end of the course, students should be able to:

- Set up and maintain a consistent Go development environment.
- Use Git and GitHub effectively, including branches, commits, pull requests, reviews, changelogs, and annotated tags.
- Design and implement APIs in Go using clear boundaries and maintainable code.
- Build distributed application components that communicate through well-defined interfaces.
- Write, run, and troubleshoot automated tests against stated requirements.
- Apply appropriate practices for configuration, secrets, logging, error handling, and observability.
- Build and deploy application components to AWS and explain key design trade-offs.

## Decisions these files assume

- **Language:** Go (current stable release, introduced in its dedicated module).
- **Shell:** Terminal on macOS and PowerShell on Windows. Commands are labelled when platform-specific.
- **Package managers:** Homebrew (macOS) and Chocolatey (Windows) install workstation software.
- **Editor / IDE:** Visual Studio Code with the official Go extension (configured once Go is installed).
- **Version control:** Git and GitHub, with a branch, pull request, `CHANGELOG.md`, and annotated tag workflow per module.
- **Hosting platform:** Amazon Web Services (AWS).
- **Implementation briefs:** Lessons provide outlines and supplied test expectations rather than completed solutions; all required tests must pass before work is considered complete.

## Conventions & working agreements

- Keep course materials and student implementation work in Git with focused, descriptive commits.
- Never commit credentials, access keys, tokens, or other secrets.
- Follow the branch, pull request, `CHANGELOG.md`, and annotated tag workflow specified by each module.
- Run supplied tests and resolve failures before requesting review.
- Record meaningful design decisions and commands needed to reproduce your work.
- A module is complete when its stated objectives, lessons, tests, documentation, and review Git workflow are all finished.

## Converting to PDF

See [Converting Course Markdown Files to PDF](../../README.md#converting-course-markdown-files-to-pdf) in the repository's master README for installation instructions, `pandoc` usage, and all `Makefile` targets.

Quick examples from the repository root:

```bash
# Convert the entire course to PDFs
make pdf-course COURSE=distributed-design-api

# Convert a single module
make pdf-module COURSE=distributed-design-api MODULE=01-system-setup

# Convert a single lesson
make pdf-lesson FILE=courses/distributed-design-api/modules/01-system-setup/01-package-managers-homebrew-and-chocolatey.md
```
