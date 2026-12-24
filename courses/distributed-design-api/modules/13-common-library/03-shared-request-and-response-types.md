| [← Previous: Lesson 02](02-shared-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-shared-job-and-scan-types.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|

# Module 13: Common Library Components
## Lesson 03: Shared Request and Response Types

## Introduction

The services in our application communicate with one another using defined request and response structures. These structures form contracts: they specify what information a service sends, what information it expects to receive, and how that information is represented.

We will define these structures in the `common` Go module so that PIISI, the Scanner Service, and the DB Service can share the same definitions.

This lesson introduces three types:

| Type                | Purpose                                                                                          |
|---------------------|--------------------------------------------------------------------------------------------------|
| `JobScanRequest`    | Carries the content and fingerprint information used during job creation or duplicate detection. |
| `JobScanResponse`   | Returns the identifier of the job created or retrieved.                                          |
| `ScannerSqsMessage` | Carries the information the Scanner Service needs to process a job.                              |

These types are related, but they are not interchangeable. In particular, the fingerprint is an internal value used for duplicate detection. It must not be sent to the Scanner Service.

## 1. Understand the request and response contracts

### JobScanRequest

When PIISI receives a submission, it calculates a fingerprint for the submitted content. It then uses the fingerprint and Base64-encoded content when interacting with the job workflow.

The shared `JobScanRequest` structure represents this information.

| Field           | Go type  | Purpose                                                      |
|-----------------|----------|--------------------------------------------------------------|
| `Base64Content` | `string` | The submitted content encoded as Base64.                     |
| `ContentHash`   | `string` | Internal fingerprint used to identify duplicate submissions. |

The fingerprint allows the system to recognize previously submitted content without repeatedly scanning it.

The fingerprint is not a substitute for the submitted content. It is an internal identifier used by the job workflow and must not be exposed to clients or included in messages sent to the Scanner Service.

### JobScanResponse

When PIISI asks the DB Service to create or retrieve a job, it needs the resulting job identifier.

The `JobScanResponse` structure represents that response.

| Field   | Go type  | Purpose                                          |
|---------|----------|--------------------------------------------------|
| `JobID` | `string` | Identifier of the existing or newly created job. |

The response contains only the job identifier. The client uses this identifier when polling PIISI for job status and results.

### ScannerSqsMessage

When a submission requires scanning, PIISI publishes a message to the Scanner Service's SQS queue.

The message must contain the information required to identify the job and scan its content.

| Field           | Go type  | Purpose                                           |
|-----------------|----------|---------------------------------------------------|
| `JobID`         | `string` | Identifies the job being processed.               |
| `Base64Content` | `string` | Content the Scanner Service must decode and scan. |

The Scanner message deliberately excludes `ContentHash`.

The Scanner Service does not need the fingerprint to perform its work. Including it would unnecessarily expose internal duplicate-detection information to another component.

The message also does not include a country code. The application scans for the supported categories across the United States, Canada, and Mexico without requiring a country selection.

## 2. Understand JSON serialization

Go structures use exported field names, which conventionally use PascalCase. JSON contracts generally use lowercase names, often with underscores separating words.

Go's `encoding/json` package supports this through struct tags.

For example:

```go
type Example struct {
    JobID string `json:"job_id"`
}
```

When serialized, the Go field `JobID` becomes the JSON property `job_id`.

This distinction matters because the JSON property names are part of the communication contract between services. Changing a JSON tag can break a consumer even if the Go field name remains unchanged.

### Preserve the Scanner message contract

The existing Scanner SQS message contract uses these JSON properties:

```json
{
  "job_id": "job-12345",
  "content": "VGhpcyBpcyBhIHNhbXBsZSBkb2N1bWVudC4="
}
```

The Go field can still be named `Base64Content`, while its JSON tag remains `content`.

Do not rename the JSON property to `base64_content`. The Go field name and the JSON property name serve different purposes.

## 3. Create the contracts package

We will keep these shared types together in a `contracts` package inside the `common` module.

Create the following files:

```text
common/
├── go.mod
├── contracts/
│   ├── job_scan.go
│   └── scanner_message.go
└── errors/
    └── ...
```

Do not create another Go module for this package. It belongs to the existing `common` module.

### Implement JobScanRequest and JobScanResponse

Create `common/contracts/job_scan.go`.

Start with the following implementation stub:

```go
package contracts

// JobScanRequest represents the content and internal fingerprint
// used during the job creation and duplicate-detection workflow.
type JobScanRequest struct {
    // TODO: Add the exported Base64Content string field.
    // Its JSON property must be "content".

    // TODO: Add the exported ContentHash string field.
    // Its JSON property must be "content_hash".
}

// JobScanResponse represents the response from a job creation
// or retrieval operation.
type JobScanResponse struct {
    // TODO: Add the exported JobID string field.
    // Its JSON property must be "job_id".
}
```

Implement the missing fields and JSON tags.

### Implement ScannerSqsMessage

Create `common/contracts/scanner_message.go`.

Start with this implementation stub:

```go
package contracts

// ScannerSqsMessage represents the message published to the
// Scanner Service's SQS queue.
type ScannerSqsMessage struct {
    // TODO: Add the exported JobID string field.
    // Its JSON property must be "job_id".

    // TODO: Add the exported Base64Content string field.
    // Its JSON property must be "content".
}
```

Pay particular attention to the fields in this structure. It must not contain a fingerprint, country code, or any detected PII values.

## 4. Test the shared contracts

Create a test file at:

`common/contracts/contracts_test.go`

The following tests verify that your structures contain the expected fields and serialize to the established JSON contracts.

Copy the test code exactly. Do not modify the tests to make your implementation pass.

```go
package contracts

import (
    "encoding/json"
    "testing"
)

func TestJobScanRequestFields(t *testing.T) {
    request := JobScanRequest{
        Base64Content: "encoded-content",
        ContentHash:   "content-fingerprint",
    }

    if request.Base64Content != "encoded-content" {
        t.Errorf("unexpected Base64Content: %s", request.Base64Content)
    }

    if request.ContentHash != "content-fingerprint" {
        t.Errorf("unexpected ContentHash: %s", request.ContentHash)
    }
}

func TestJobScanRequestJSON(t *testing.T) {
    request := JobScanRequest{
        Base64Content: "encoded-content",
        ContentHash:   "content-fingerprint",
    }

    data, err := json.Marshal(request)
    if err != nil {
        t.Fatalf("failed to marshal request: %v", err)
    }

    var result map[string]interface{}
    if err := json.Unmarshal(data, &result); err != nil {
        t.Fatalf("failed to unmarshal request JSON: %v", err)
    }

    if result["content"] != "encoded-content" {
        t.Errorf("expected content property, got %v", result["content"])
    }

    if result["content_hash"] != "content-fingerprint" {
        t.Errorf("expected content_hash property, got %v", result["content_hash"])
    }
}

func TestJobScanResponseJSON(t *testing.T) {
    response := JobScanResponse{
        JobID: "job-12345",
    }

    data, err := json.Marshal(response)
    if err != nil {
        t.Fatalf("failed to marshal response: %v", err)
    }

    var result map[string]interface{}
    if err := json.Unmarshal(data, &result); err != nil {
        t.Fatalf("failed to unmarshal response JSON: %v", err)
    }

    if result["job_id"] != "job-12345" {
        t.Errorf("expected job_id property, got %v", result["job_id"])
    }
}

func TestScannerSqsMessageJSON(t *testing.T) {
    message := ScannerSqsMessage{
        JobID:        "job-12345",
        Base64Content: "encoded-content",
    }

    data, err := json.Marshal(message)
    if err != nil {
        t.Fatalf("failed to marshal Scanner message: %v", err)
    }

    var result map[string]interface{}
    if err := json.Unmarshal(data, &result); err != nil {
        t.Fatalf("failed to unmarshal Scanner message JSON: %v", err)
    }

    if result["job_id"] != "job-12345" {
        t.Errorf("expected job_id property, got %v", result["job_id"])
    }

    if result["content"] != "encoded-content" {
        t.Errorf("expected content property, got %v", result["content"])
    }

    if _, exists := result["content_hash"]; exists {
        t.Error("Scanner message must not contain content_hash")
    }

    if _, exists := result["country_code"]; exists {
        t.Error("Scanner message must not contain country_code")
    }
}
```

## 5. Run the tests

Run the tests from the repository root:

```bash
make test
```

If the tests pass, run the complete set of checks:

```bash
make check
```

The root Makefile should still list only `common` in its `MODULES` variable. The other Go modules will be added as they are introduced in later lessons.

If a test fails, review the Go field names, types, and JSON tags. A structure can compile successfully while still producing an incorrect JSON contract.

## 6. Design considerations

Before moving on, consider the following principles:

- **Contracts must be consistent:** Every service consuming a shared type should interpret its fields in the same way.
- **JSON names are part of the contract:** Do not change established property names without considering every consumer.
- **Share only necessary information:** A service should receive only the data it needs to perform its responsibility.
- **Protect internal information:** The content fingerprint is not part of the Scanner message.
- **Avoid exposing sensitive data:** None of these structures should contain detected PII values, credentials, or secrets.

The common library provides shared definitions. It does not decide how PIISI validates requests, how the DB Service persists jobs, or how the Scanner detects PII.

## Exercise

Review your implementation and answer the following questions in `design/shared-contracts.md`:

1. Why is `JobScanRequest` different from `ScannerSqsMessage`?
2. Why does the Scanner Service need the job identifier?
3. Why should the content fingerprint not be included in the Scanner message?
4. What would happen if the JSON property `job_id` were changed to `jobId` without updating the consumers?
5. Why should the common library avoid including service-specific behavior?

Your implementation is complete when all tests pass and your design notes explain the boundaries between the three contracts.

## Next Lesson

In the next lesson, we will define the shared job and scan types used to represent scan findings, job status, and job updates.

| [← Previous: Lesson 02](02-shared-errors.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 04 →](04-shared-job-and-scan-types.md) |
|:---------------------------------------------|:---------------------------------:|:------------------------------------------------:|-----------------------------------------------------:|
