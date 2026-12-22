```go
package datastructures

import (
	"reflect"
	"testing"
)

func TestSumArray(t *testing.T) {
	tests := []struct {
		name     string
		input    [5]int
		expected int
	}{
		{
			name:     "positive values",
			input:    [5]int{1, 2, 3, 4, 5},
			expected: 15,
		},
		{
			name:     "negative values",
			input:    [5]int{-1, -2, -3, -4, -5},
			expected: -15,
		},
		{
			name:     "mixed values",
			input:    [5]int{-5, 10, -3, 8, 2},
			expected: 12,
		},
		{
			name:     "all zeros",
			input:    [5]int{0, 0, 0, 0, 0},
			expected: 0,
		},
		{
			name:     "single nonzero value",
			input:    [5]int{0, 0, 7, 0, 0},
			expected: 7,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			original := tt.input
			result := SumArray(tt.input)

			if result != tt.expected {
				t.Errorf("SumArray() = %d, want %d",
					result, tt.expected)
			}

			if tt.input != original {
				t.Errorf("SumArray() modified its input")
			}
		})
	}
}

func TestContainsArrayValue(t *testing.T) {
	tests := []struct {
		name     string
		input    [5]int
		target   int
		expected bool
	}{
		{
			name:     "value exists at beginning",
			input:    [5]int{10, 20, 30, 40, 50},
			target:   10,
			expected: true,
		},
		{
			name:     "value exists in middle",
			input:    [5]int{10, 20, 30, 40, 50},
			target:   30,
			expected: true,
		},
		{
			name:     "value exists at end",
			input:    [5]int{10, 20, 30, 40, 50},
			target:   50,
			expected: true,
		},
		{
			name:     "value does not exist",
			input:    [5]int{10, 20, 30, 40, 50},
			target:   99,
			expected: false,
		},
		{
			name:     "zero exists",
			input:    [5]int{1, 2, 0, 4, 5},
			target:   0,
			expected: true,
		},
		{
			name:     "negative value exists",
			input:    [5]int{-1, -2, -3, -4, -5},
			target:   -3,
			expected: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := ContainsArrayValue(tt.input, tt.target)

			if result != tt.expected {
				t.Errorf("ContainsArrayValue() = %t, want %t",
					result, tt.expected)
			}
		})
	}
}

func TestFilterPositive(t *testing.T) {
	tests := []struct {
		name     string
		input    []int
		expected []int
	}{
		{
			name:     "mixed positive and negative values",
			input:    []int{-2, 5, 0, 8, -1, 3},
			expected: []int{5, 8, 3},
		},
		{
			name:     "all positive values",
			input:    []int{1, 2, 3, 4},
			expected: []int{1, 2, 3, 4},
		},
		{
			name:     "all negative values",
			input:    []int{-1, -2, -3},
			expected: []int{},
		},
		{
			name:     "all zeros",
			input:    []int{0, 0, 0},
			expected: []int{},
		},
		{
			name:     "empty slice",
			input:    []int{},
			expected: []int{},
		},
		{
			name:     "nil slice",
			input:    nil,
			expected: []int{},
		},
		{
			name:     "single positive value",
			input:    []int{5},
			expected: []int{5},
		},
		{
			name:     "single negative value",
			input:    []int{-5},
			expected: []int{},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			var original []int
			if tt.input != nil {
				original = append([]int{}, tt.input...)
			}

			result := FilterPositive(tt.input)

			if !reflect.DeepEqual(result, tt.expected) {
				t.Errorf("FilterPositive() = %v, want %v",
					result, tt.expected)
			}

			if !reflect.DeepEqual(tt.input, original) {
				t.Errorf("FilterPositive() modified its input")
			}

			if result == nil {
				t.Errorf("FilterPositive() returned nil; want initialized empty or populated slice")
			}
		})
	}
}

func TestAppendValue(t *testing.T) {
	tests := []struct {
		name     string
		input    []int
		value    int
		expected []int
	}{
		{
			name:     "append to populated slice",
			input:    []int{1, 2, 3},
			value:    4,
			expected: []int{1, 2, 3, 4},
		},
		{
			name:     "append to empty slice",
			input:    []int{},
			value:    10,
			expected: []int{10},
		},
		{
			name:     "append to nil slice",
			input:    nil,
			value:    5,
			expected: []int{5},
		},
		{
			name:     "append zero",
			input:    []int{1, 2},
			value:    0,
			expected: []int{1, 2, 0},
		},
		{
			name:     "append negative value",
			input:    []int{1, 2},
			value:    -5,
			expected: []int{1, 2, -5},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			var original []int
			if tt.input != nil {
				original = append([]int{}, tt.input...)
			}

			result := AppendValue(tt.input, tt.value)

			if !reflect.DeepEqual(result, tt.expected) {
				t.Errorf("AppendValue() = %v, want %v",
					result, tt.expected)
			}

			if !reflect.DeepEqual(tt.input, original) {
				t.Errorf("AppendValue() modified its input")
			}
		})
	}
}

func TestCountWords(t *testing.T) {
	tests := []struct {
		name     string
		input    []string
		expected map[string]int
	}{
		{
			name:  "repeated words",
			input: []string{"go", "python", "go", "java", "go"},
			expected: map[string]int{
				"go":     3,
				"python": 1,
				"java":   1,
			},
		},
		{
			name:  "all unique words",
			input: []string{"apple", "banana", "cherry"},
			expected: map[string]int{
				"apple":  1,
				"banana": 1,
				"cherry": 1,
			},
		},
		{
			name:  "case-sensitive words",
			input: []string{"Go", "go", "GO", "Go"},
			expected: map[string]int{
				"Go": 2,
				"go": 1,
				"GO": 1,
			},
		},
		{
			name:  "empty strings",
			input: []string{"", "hello", "", ""},
			expected: map[string]int{
				"":      3,
				"hello": 1,
			},
		},
		{
			name:     "empty slice",
			input:    []string{},
			expected: map[string]int{},
		},
		{
			name:     "nil slice",
			input:    nil,
			expected: map[string]int{},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := CountWords(tt.input)

			if !reflect.DeepEqual(result, tt.expected) {
				t.Errorf("CountWords() = %v, want %v",
					result, tt.expected)
			}

			if result == nil {
				t.Errorf("CountWords() returned nil; want initialized map")
			}
		})
	}
}

func TestGetMapValue(t *testing.T) {
	tests := []struct {
		name          string
		input         map[string]int
		key           string
		expectedValue int
		expectedFound bool
	}{
		{
			name: "existing key",
			input: map[string]int{
				"alice": 30,
				"bob":   25,
			},
			key:           "alice",
			expectedValue: 30,
			expectedFound: true,
		},
		{
			name: "missing key",
			input: map[string]int{
				"alice": 30,
				"bob":   25,
			},
			key:           "charlie",
			expectedValue: 0,
			expectedFound: false,
		},
		{
			name: "existing key with zero value",
			input: map[string]int{
				"alice": 0,
			},
			key:           "alice",
			expectedValue: 0,
			expectedFound: true,
		},
		{
			name:          "nil map",
			input:         nil,
			key:           "alice",
			expectedValue: 0,
			expectedFound: false,
		},
		{
			name:          "empty map",
			input:         map[string]int{},
			key:           "alice",
			expectedValue: 0,
			expectedFound: false,
		},
		{
			name: "empty string key",
			input: map[string]int{
				"": 42,
			},
			key:           "",
			expectedValue: 42,
			expectedFound: true,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result, found := GetMapValue(tt.input, tt.key)

			if result != tt.expectedValue {
				t.Errorf("GetMapValue() value = %d, want %d",
					result, tt.expectedValue)
			}

			if found != tt.expectedFound {
				t.Errorf("GetMapValue() found = %t, want %t",
					found, tt.expectedFound)
			}
		})
	}
}

func TestCreatePerson(t *testing.T) {
	tests := []struct {
		name         string
		inputName    string
		inputAge     int
		expectedName string
		expectedAge  int
	}{
		{
			name:         "typical person",
			inputName:    "Alice",
			inputAge:     30,
			expectedName: "Alice",
			expectedAge:  30,
		},
		{
			name:         "zero age",
			inputName:    "Bob",
			inputAge:     0,
			expectedName: "Bob",
			expectedAge:  0,
		},
		{
			name:         "negative age",
			inputName:    "Charlie",
			inputAge:     -5,
			expectedName: "Charlie",
			expectedAge:  -5,
		},
		{
			name:         "empty name",
			inputName:    "",
			inputAge:     25,
			expectedName: "",
			expectedAge:  25,
		},
		{
			name:         "large age",
			inputName:    "Diana",
			inputAge:     120,
			expectedName: "Diana",
			expectedAge:  120,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := CreatePerson(tt.inputName, tt.inputAge)

			if result.Name != tt.expectedName {
				t.Errorf("CreatePerson() Name = %q, want %q",
					result.Name, tt.expectedName)
			}

			if result.Age != tt.expectedAge {
				t.Errorf("CreatePerson() Age = %d, want %d",
					result.Age, tt.expectedAge)
			}
		})
	}
}

func TestIsAdult(t *testing.T) {
	tests := []struct {
		name     string
		person   Person
		expected bool
	}{
		{
			name:     "adult",
			person:   Person{Name: "Alice", Age: 30},
			expected: true,
		},
		{
			name:     "exactly eighteen",
			person:   Person{Name: "Bob", Age: 18},
			expected: true,
		},
		{
			name:     "seventeen",
			person:   Person{Name: "Charlie", Age: 17},
			expected: false,
		},
		{
			name:     "zero age",
			person:   Person{Name: "Diana", Age: 0},
			expected: false,
		},
		{
			name:     "negative age",
			person:   Person{Name: "Edward", Age: -1},
			expected: false,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := IsAdult(tt.person)

			if result != tt.expected {
				t.Errorf("IsAdult() = %t, want %t",
					result, tt.expected)
			}
		})
	}
}

func TestFormatPerson(t *testing.T) {
	tests := []struct {
		name     string
		person   Person
		expected string
	}{
		{
			name:     "typical person",
			person:   Person{Name: "Alice", Age: 30},
			expected: "Name: Alice, Age: 30",
		},
		{
			name:     "zero age",
			person:   Person{Name: "Bob", Age: 0},
			expected: "Name: Bob, Age: 0",
		},
		{
			name:     "negative age",
			person:   Person{Name: "Charlie", Age: -5},
			expected: "Name: Charlie, Age: -5",
		},
		{
			name:     "empty name",
			person:   Person{Name: "", Age: 25},
			expected: "Name: , Age: 25",
		},
		{
			name:     "name with spaces",
			person:   Person{Name: "Mary Jane", Age: 42},
			expected: "Name: Mary Jane, Age: 42",
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := FormatPerson(tt.person)

			if result != tt.expected {
				t.Errorf("FormatPerson() = %q, want %q",
					result, tt.expected)
			}
		})
	}
}
```