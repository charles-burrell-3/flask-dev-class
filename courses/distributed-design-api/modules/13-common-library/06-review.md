| [← Previous: Lesson 05](05-making-the-library-available.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|

# Module 13: Common Library Components
## Lesson 06: Review

## Introduction

In this module, you created the foundation for sharing code across the PII Detector application.

The common library provides reusable types, errors, and contracts that PIISI, Scanner Service, and DB Service can use without duplicating definitions.

You also configured the common library as an independent Go module within the application's monorepo and introduced Go workspaces for local development.

This lesson reviews the concepts and establishes the completion requirements for Module 13.

## 1. Module review

You should now understand the following concepts.

| Topic                      | Key concepts                                                                                 |
|----------------------------|----------------------------------------------------------------------------------------------|
| Shared libraries           | Why common code belongs in a reusable library rather than being duplicated across services.  |
| Service boundaries         | Which responsibilities belong in the common library and which belong in individual services. |
| Shared errors              | Consistent error types, error codes, constructors, and error wrapping.                       |
| Request and response types | Shared structures for job submission and Scanner Service messages.                           |
| Job and scan types         | Shared job statuses, violation types, scan results, and finding locations.                   |
| Go modules                 | How independent Go modules organize packages and dependencies.                               |
| Go workspaces              | How multiple local modules can be developed together in one repository.                      |

## 2. Verify the common library

Before submitting your work, verify that the common library contains the expected packages and structures.

### Shared errors

Confirm that:

- `ServiceError` implements Go's `error` interface.
- Standard error codes are defined.
- Error constructors return the appropriate error values.
- Errors can be wrapped and inspected using Go's standard error facilities.

### Shared request and response types

Confirm that:

- `JobScanRequest` uses `content` and `content_hash`.
- `JobScanResponse` uses `job_id`.
- `ScannerSqsMessage` uses `job_id` and `content`.
- Scanner messages do not contain fingerprints or country codes.

### Shared job and scan types

Confirm that:

- Job statuses are `pending`, `processing`, `completed`, and `failed`.
- Violation types use the established string values.
- `ScanResult` contains `type` and `location`.
- `FindingLocation` contains `line_number`, `start_index`, and `end_index`.
- `ScanResults` contains `job_id` and `findings`.
- Empty findings serialize as an empty array.
- No scan-result structure exposes a detected PII value.
- Job creation, retrieval, and update structures use consistent field names and JSON properties.

## 3. Verify the module arrangement

The repository should use independent Go modules within the monorepo.

At this stage, only the common module has been created.

```text
distributed-design/
├── Makefile
├── go.work
└── common/
    ├── go.mod
    ├── errors/
    └── contracts/
```

Confirm that:

- `common/go.mod` declares the correct module path.
- The root `go.work` includes `./common`.
- The common module can be imported using its module path.
- The root Makefile runs its targets from the repository root.

The Scanner Service, DB Service, and PIISI modules will be introduced in later course modules.

## 4. Run the checks

From the repository root, run:

```bash
make fmt
make vet
make test
make build
```

All commands must complete successfully.

If a command fails, resolve the issue before submitting your work.

## Live demo

Be prepared to walk your instructor through your common library implementation live:

1. **Workspace & Makefile Checks:** Run `make fmt`, `make vet`, `make test`, and `make build` from the repository root and show that all targets pass cleanly.
2. **Shared Types & JSON Contracts:** Walk through the shared request, response, job, and scan types, demonstrating consistent Go field names, JSON tags, and enumerations (job statuses and violation types).
3. **Shared Errors:** Show how shared error types/sentinels are defined and tested so that PIISI, DB Service, and Scanner Service handle errors consistently.
4. **Multi-Module Consumption:** Show `go.work` and demonstrate how `./common` is exposed and imported cleanly from other Go modules in the workspace.

## 5. Submission requirements

Review your commits since the previous module tag (`git log module-12-complete..HEAD --oneline`), add a `## [module-13-complete]` summary section to `CHANGELOG.md`, and commit and push your completed work to your development branch:

```bash
git add .
git commit -m "Complete Module 13: Common Library Components"
git push origin module-13-common-library-components
```

Create a pull request against `main`.

Review your changes, confirm that the checks pass, and merge the pull request.

## 6. Complete the Git workflow

After the pull request has been merged, update your local `main` branch:

```bash
git switch main
git pull origin main
```

Create an annotated tag marking the completion of the module:

```bash
git tag -a module-13-complete -m "Complete Module 13: Common Library Components"
git push origin module-13-complete
```

Finally, delete your development branch locally and remotely:

```bash
git branch -d module-13-common-library-components
git push origin --delete module-13-common-library-components
```

## Completion criteria

Module 13 is complete when:

- The common library contains the shared errors and contracts.
- The implementation uses consistent Go field names and JSON properties.
- All tests pass.
- The common module is configured in the root Go workspace.
- The root Makefile checks complete successfully.
- Your changes have been merged into `main`.
- The annotated completion tag has been pushed.
- Your local and remote development branches have been deleted.

## What's next?

**Module 14: Project Setup for the Application**

The next module prepares the repository for ongoing application development. It will cover:

- Pre-commit hooks that run all project checks.
- A `.gitignore` appropriate for the repository.
- Root-level `README.md`, `Makefile`, and `CHANGELOG.md`.
- Documentation for individual application modules.
- Removing extraneous code.
- Securing dependencies and the repository with GitHub Dependabot.

| [← Previous: Lesson 05](05-making-the-library-available.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) |
|:------------------------------------------------------------|:---------------------------------:|-------------------------------------------------:|
