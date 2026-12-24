| [← Previous: Lesson 03](03-shared-request-and-response-types.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-making-the-library-available.md) |
|:-----------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|

# Module 13: Common Library Components
## Lesson 04: Shared Job and Scan Types

## Introduction

The PII Detector application uses several structures to represent jobs, scan results, and job status updates.

These structures are exchanged between PIISI, Scanner Service, and DB Service. Defining them in the common library ensures that each component uses the same field names and data formats.

This lesson introduces:

- Job status values.
- PII violation types.
- Scan results and finding locations.
- Job creation and status-update structures.

All Go fields will use exported PascalCase names. JSON properties will use the established snake_case naming convention.

## 1. Job status

A scan job moves through a defined lifecycle:

| Status       | Description                                               |
|--------------|-----------------------------------------------------------|
| `pending`    | The job has been accepted but has not started processing. |
| `processing` | Scanner Service is processing the job.                    |
| `completed`  | Processing completed successfully.                        |
| `failed`     | Processing could not be completed.                        |

Create the file:

`common/contracts/job_status.go`

Add the following implementation stub:

```go
package contracts

// JobStatus represents the current state of a scan job.
//
// Define JobStatus as a named string type.
//
// Define these constants:
//   JobStatusPending    = "pending"
//   JobStatusProcessing = "processing"
//   JobStatusCompleted  = "completed"
//   JobStatusFailed     = "failed"
```

## 2. Violation types

The scanner identifies several categories of PII.

| Go constant                   | JSON value        |
|-------------------------------|-------------------|
| `ViolationTypeNationalID`     | `national_id`     |
| `ViolationTypePassportNumber` | `passport_number` |
| `ViolationTypeDriversLicense` | `drivers_license` |

Create the file:

`common/contracts/enums.go`

Add the following implementation stub:

```go
package contracts

// ViolationType represents a category of detected PII.
//
// Define ViolationType as a named string type.
//
// Define these constants:
//   ViolationTypeNationalID     = "national_id"
//   ViolationTypePassportNumber = "passport_number"
//   ViolationTypeDriversLicense = "drivers_license"
```

## 3. Scan results

A scan result represents one detected PII occurrence.

The application must never return the detected PII value. A finding contains only the violation type and the location where the match was found.

The structure must use the same field names as the PIISI API contract:

```json
{
  "type": "national_id",
  "location": {
    "line_number": 2,
    "start_index": 10,
    "end_index": 20
  }
}
```

The corresponding Go structures are:

| Structure         | Go field     | JSON property |
|-------------------|--------------|---------------|
| `ScanResult`      | `Type`       | `type`        |
| `ScanResult`      | `Location`   | `location`    |
| `FindingLocation` | `LineNumber` | `line_number` |
| `FindingLocation` | `StartIndex` | `start_index` |
| `FindingLocation` | `EndIndex`   | `end_index`   |

Create the file:

`common/contracts/scan_results.go`

Add the following implementation stubs:

```go
package contracts

// ScanResult represents one detected PII occurrence.
//
// Required fields:
//   Type     ViolationType   with JSON property "type"
//   Location FindingLocation with JSON property "location"
//
// Do not include a field containing the detected PII value.

// FindingLocation identifies where a finding occurred.
//
// Required fields:
//   LineNumber int with JSON property "line_number"
//   StartIndex int with JSON property "start_index"
//   EndIndex   int with JSON property "end_index"
//
// Use JSON struct tags for all fields.

// ScanResults represents the scan findings associated with a job.
//
// Required fields:
//   JobID    string       with JSON property "job_id"
//   Findings []ScanResult with JSON property "findings"
//
// The Findings field must serialize as an empty JSON array ([])
// when there are no findings, rather than null.
```

The `StartIndex` and `EndIndex` fields identify the matching range within the line. The `LineNumber` field identifies the line containing the match.

The `ScanResults` structure groups all findings for a particular job.

## 4. Job creation and retrieval structures

The application needs shared structures for creating jobs and retrieving their status.

### AddJobScan

`AddJobScan` represents the information required to create a job record.

| Go field      | JSON property  | Description                                        |
|---------------|----------------|----------------------------------------------------|
| `JobID`       | `job_id`       | Unique identifier assigned to the job.             |
| `ContentHash` | `content_hash` | Internal fingerprint used for duplicate detection. |
| `DateCreated` | `date_created` | Time the job was created.                          |
| `DateUpdated` | `date_updated` | Time the job was last updated.                     |
| `JobStatus`   | `job_status`   | Current job status.                                |

The fingerprint is used internally by PIISI and DB Service. It must not be included in messages sent to Scanner Service or exposed through the public API.

### JobStatusRequest

`JobStatusRequest` identifies the job whose status is being requested.

| Go field | JSON property |
|----------|---------------|
| `JobID`  | `job_id`      |

### JobStatusResult

`JobStatusResult` contains the current status and scan results associated with a job.

| Go field      | JSON property  |
|---------------|----------------|
| `JobStatus`   | `job_status`   |
| `ScanResults` | `scan_results` |

The `ScanResults` field uses the shared `ScanResults` structure defined earlier.

PIISI is responsible for mapping this internal representation to the public API response. The public response uses `results`, not `scan_results`, and must also include the `job_id` and `error` fields required by the PIISI API contract.

## 5. Job status updates

Scanner Service needs to communicate job status changes through DB Service.

`UpdateJobStatus` represents this operation.

| Go field    | JSON property | Description                                         |
|-------------|---------------|-----------------------------------------------------|
| `JobID`     | `job_id`      | Job being updated.                                  |
| `JobStatus` | `job_status`  | New job status.                                     |
| `Detail`    | `detail`      | Non-sensitive description of the update or failure. |

The `Detail` field must never contain submitted content, detected PII, fingerprints, credentials, or other sensitive information.

The DB Service update contract must also define how optional error and scan-result data is handled. An omitted optional field must not unintentionally clear previously stored data. A plain Go zero value alone cannot distinguish an omitted field from a field explicitly set to its zero value.

## 6. Implementation exercise

Implement the structures described in this lesson.

Your implementation must:

1. Define the `JobStatus` named string type and its four constants.
2. Define the `ViolationType` named string type and its three constants.
3. Implement `ScanResult` and `FindingLocation` with the exact JSON property names.
4. Implement `ScanResults` with `job_id` and `findings`.
5. Ensure an empty findings collection serializes as `[]`.
6. Implement `AddJobScan`, `JobStatusRequest`, `JobStatusResult`, and `UpdateJobStatus`.
7. Use the exact field names and JSON properties specified in this lesson.
8. Never include a field that stores or exposes a detected PII value.

## 7. Test your implementation

Create the test file:

`common/contracts/job_status_test.go`

Copy the following test harness into the file. Do not modify the tests to make your implementation pass.

```go
package contracts

import (
	"encoding/json"
	"testing"
	"time"
)

func TestJobStatusValues(t *testing.T) {
	tests := []struct {
		name string
		got  JobStatus
		want string
	}{
		{"pending", JobStatusPending, "pending"},
		{"processing", JobStatusProcessing, "processing"},
		{"completed", JobStatusCompleted, "completed"},
		{"failed", JobStatusFailed, "failed"},
	}

	for _, test := range tests {
		if string(test.got) != test.want {
			t.Errorf("%s: expected %q, got %q",
				test.name, test.want, test.got)
		}
	}
}

func TestViolationTypeValues(t *testing.T) {
	tests := []struct {
		name string
		got  ViolationType
		want string
	}{
		{"national ID", ViolationTypeNationalID, "national_id"},
		{"passport", ViolationTypePassportNumber, "passport_number"},
		{"driver license", ViolationTypeDriversLicense, "drivers_license"},
	}

	for _, test := range tests {
		if string(test.got) != test.want {
			t.Errorf("%s: expected %q, got %q",
				test.name, test.want, test.got)
		}
	}
}

func TestScanResultJSON(t *testing.T) {
	result := ScanResult{
		Type: ViolationTypeNationalID,
		Location: FindingLocation{
			LineNumber: 2,
			StartIndex: 10,
			EndIndex:   20,
		},
	}

	data, err := json.Marshal(result)
	if err != nil {
		t.Fatalf("could not marshal ScanResult: %v", err)
	}

	var decoded map[string]json.RawMessage
	if err := json.Unmarshal(data, &decoded); err != nil {
		t.Fatalf("could not decode ScanResult: %v", err)
	}

	if len(decoded) != 2 {
		t.Fatalf("expected exactly 2 top-level properties, got %d", len(decoded))
	}

	var violationType string
	if err := json.Unmarshal(decoded["type"], &violationType); err != nil {
		t.Fatalf("could not decode type: %v", err)
	}
	if violationType != "national_id" {
		t.Errorf("expected type national_id, got %q", violationType)
	}

	var location map[string]int
	if err := json.Unmarshal(decoded["location"], &location); err != nil {
		t.Fatalf("could not decode location: %v", err)
	}

	expected := map[string]int{
		"line_number": 2,
		"start_index": 10,
		"end_index":   20,
	}

	for key, want := range expected {
		if got := location[key]; got != want {
			t.Errorf("expected %s=%d, got %d", key, want, got)
		}
	}

	if _, exists := decoded["value"]; exists {
		t.Error("ScanResult must not expose a PII value")
	}
}

func TestScanResultsJSON(t *testing.T) {
	results := ScanResults{
		JobID: "job-12345",
		Findings: []ScanResult{
			{
				Type: ViolationTypePassportNumber,
				Location: FindingLocation{
					LineNumber: 3,
					StartIndex: 5,
					EndIndex:   15,
				},
			},
		},
	}

	data, err := json.Marshal(results)
	if err != nil {
		t.Fatalf("could not marshal ScanResults: %v", err)
	}

	var decoded struct {
		JobID    string            `json:"job_id"`
		Findings []json.RawMessage `json:"findings"`
	}

	if err := json.Unmarshal(data, &decoded); err != nil {
		t.Fatalf("could not decode ScanResults: %v", err)
	}

	if decoded.JobID != "job-12345" {
		t.Errorf("expected job_id job-12345, got %q", decoded.JobID)
	}

	if len(decoded.Findings) != 1 {
		t.Fatalf("expected 1 finding, got %d", len(decoded.Findings))
	}

	var finding map[string]json.RawMessage
	if err := json.Unmarshal(decoded.Findings[0], &finding); err != nil {
		t.Fatalf("could not decode finding: %v", err)
	}

	if _, exists := finding["value"]; exists {
		t.Error("findings must not expose PII values")
	}
}

func TestAddJobScanJSON(t *testing.T) {
	now := time.Date(2026, 1, 2, 3, 4, 5, 0, time.UTC)

	job := AddJobScan{
		JobID:       "job-12345",
		ContentHash: "internal-hash",
		DateCreated: now,
		DateUpdated: now,
		JobStatus:   JobStatusPending,
	}

	data, err := json.Marshal(job)
	if err != nil {
		t.Fatalf("could not marshal AddJobScan: %v", err)
	}

	var decoded map[string]json.RawMessage
	if err := json.Unmarshal(data, &decoded); err != nil {
		t.Fatalf("could not decode AddJobScan: %v", err)
	}

	required := []string{
		"job_id",
		"content_hash",
		"date_created",
		"date_updated",
		"job_status",
	}

	for _, key := range required {
		if _, exists := decoded[key]; !exists {
			t.Errorf("missing JSON property %q", key)
		}
	}

	var status string
	if err := json.Unmarshal(decoded["job_status"], &status); err != nil {
		t.Fatalf("could not decode job_status: %v", err)
	}
	if status != "pending" {
		t.Errorf("expected pending status, got %q", status)
	}
}

func TestJobStatusRequestJSON(t *testing.T) {
	request := JobStatusRequest{JobID: "job-12345"}

	data, err := json.Marshal(request)
	if err != nil {
		t.Fatalf("could not marshal JobStatusRequest: %v", err)
	}

	var decoded map[string]string
	if err := json.Unmarshal(data, &decoded); err != nil {
		t.Fatalf("could not decode JobStatusRequest: %v", err)
	}

	if decoded["job_id"] != "job-12345" {
		t.Errorf("expected job_id job-12345, got %q", decoded["job_id"])
	}
}

func TestJobStatusResultJSON(t *testing.T) {
	result := JobStatusResult{
		JobStatus: JobStatusCompleted,
		ScanResults: ScanResults{
			JobID:    "job-12345",
			Findings: []ScanResult{},
		},
	}

	data, err := json.Marshal(result)
	if err != nil {
		t.Fatalf("could not marshal JobStatusResult: %v", err)
	}

	var decoded struct {
		JobStatus   string          `json:"job_status"`
		ScanResults json.RawMessage `json:"scan_results"`
	}

	if err := json.Unmarshal(data, &decoded); err != nil {
		t.Fatalf("could not decode JobStatusResult: %v", err)
	}

	if decoded.JobStatus != "completed" {
		t.Errorf("expected completed status, got %q", decoded.JobStatus)
	}

	var scanResults struct {
		JobID    string            `json:"job_id"`
		Findings []json.RawMessage `json:"findings"`
	}

	if err := json.Unmarshal(decoded.ScanResults, &scanResults); err != nil {
		t.Fatalf("could not decode scan_results: %v", err)
	}

	if scanResults.JobID != "job-12345" {
		t.Errorf("expected job_id job-12345, got %q", scanResults.JobID)
	}

	if scanResults.Findings == nil {
		t.Fatal("expected findings to be an empty array, not null")
	}

	if len(scanResults.Findings) != 0 {
		t.Errorf("expected 0 findings, got %d", len(scanResults.Findings))
	}
}

func TestUpdateJobStatusJSON(t *testing.T) {
	update := UpdateJobStatus{
		JobID:     "job-12345",
		JobStatus: JobStatusFailed,
		Detail:    "A dependency was unavailable.",
	}

	data, err := json.Marshal(update)
	if err != nil {
		t.Fatalf("could not marshal UpdateJobStatus: %v", err)
	}

	var decoded map[string]string
	if err := json.Unmarshal(data, &decoded); err != nil {
		t.Fatalf("could not decode UpdateJobStatus: %v", err)
	}

	if decoded["job_id"] != "job-12345" {
		t.Errorf("expected job_id job-12345, got %q", decoded["job_id"])
	}

	if decoded["job_status"] != "failed" {
		t.Errorf("expected failed status, got %q", decoded["job_status"])
	}

	if decoded["detail"] != "A dependency was unavailable." {
		t.Errorf("unexpected detail: %q", decoded["detail"])
	}
}
```

Run the tests from the repository root:

```bash
make test
```

You can also run the contracts package tests directly:

```bash
cd common
go test ./contracts
```

## Completion criteria

Before moving on, verify that:

- All four job statuses are represented by the correct constants.
- All three violation types are represented by the correct constants.
- Scan findings use `type` and nested `location` properties.
- Location fields use `line_number`, `start_index`, and `end_index`.
- Scan results use `job_id` and `findings`.
- Empty findings serialize as an empty array.
- No scan-result structure exposes a PII value.
- All job-related structures use the field names and JSON properties defined in this lesson.
- All tests pass.

The next lesson will make the common library available to the other Go modules in the monorepo.

| [← Previous: Lesson 03](03-shared-request-and-response-types.md) | [Module Overview](00-overview.md) | [Course Overview](../0-course-overview-sheet.md) | [Next: Lesson 05 →](05-making-the-library-available.md) |
|:-----------------------------------------------------------------|:---------------------------------:|:------------------------------------------------:|--------------------------------------------------------:|
