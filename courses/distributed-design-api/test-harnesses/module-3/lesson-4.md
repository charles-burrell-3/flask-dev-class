```go
package primatives

import "testing"

func TestFormatGreeting(t *testing.T) {
	tests := []struct {
		name     string
		input    string
		expected string
	}{
		{
			name:     "normal name",
			input:    "Alex",
			expected: "Hello, Alex!",
		},
		{
			name:     "name with leading whitespace",
			input:    "  Jordan",
			expected: "Hello, Jordan!",
		},
		{
			name:     "name with trailing whitespace",
			input:    "Taylor  ",
			expected: "Hello, Taylor!",
		},
		{
			name:     "name with surrounding whitespace",
			input:    "  Morgan  ",
			expected: "Hello, Morgan!",
		},
		{
			name:     "empty name",
			input:    "",
			expected: "Hello, guest!",
		},
		{
			name:     "whitespace only",
			input:    "   ",
			expected: "Hello, guest!",
		},
		{
			name:     "tab and newline whitespace",
			input:    "\t\n ",
			expected: "Hello, guest!",
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := FormatGreeting(test.input)

			if actual != test.expected {
				t.Errorf(
					"FormatGreeting(%q): expected %q, got %q",
					test.input,
					test.expected,
					actual,
				)
			}
		})
	}
}

func TestHasPrefix(t *testing.T) {
	tests := []struct {
		name     string
		text     string
		prefix   string
		expected bool
	}{
		{
			name:     "matching prefix",
			text:     "Hello, Go!",
			prefix:   "Hello",
			expected: true,
		},
		{
			name:     "complete string as prefix",
			text:     "Go",
			prefix:   "Go",
			expected: true,
		},
		{
			name:     "nonmatching prefix",
			text:     "Hello, Go!",
			prefix:   "Goodbye",
			expected: false,
		},
		{
			name:     "case sensitive comparison",
			text:     "Hello",
			prefix:   "hello",
			expected: false,
		},
		{
			name:     "empty prefix",
			text:     "Hello",
			prefix:   "",
			expected: true,
		},
		{
			name:     "empty string and empty prefix",
			text:     "",
			prefix:   "",
			expected: true,
		},
		{
			name:     "empty string with nonempty prefix",
			text:     "",
			prefix:   "Go",
			expected: false,
		},
		{
			name:     "prefix longer than string",
			text:     "Go",
			prefix:   "Golang",
			expected: false,
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := HasPrefix(test.text, test.prefix)

			if actual != test.expected {
				t.Errorf(
					"HasPrefix(%q, %q): expected %t, got %t",
					test.text,
					test.prefix,
					test.expected,
					actual,
				)
			}
		})
	}
}

func TestCanAccess(t *testing.T) {
	tests := []struct {
		name          string
		authenticated bool
		authorized    bool
		expected      bool
	}{
		{
			name:          "authenticated and authorized",
			authenticated: true,
			authorized:    true,
			expected:      true,
		},
		{
			name:          "authenticated but not authorized",
			authenticated: true,
			authorized:    false,
			expected:      false,
		},
		{
			name:          "not authenticated but authorized",
			authenticated: false,
			authorized:    true,
			expected:      false,
		},
		{
			name:          "neither authenticated nor authorized",
			authenticated: false,
			authorized:    false,
			expected:      false,
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := CanAccess(test.authenticated, test.authorized)

			if actual != test.expected {
				t.Errorf(
					"CanAccess(%t, %t): expected %t, got %t",
					test.authenticated,
					test.authorized,
					test.expected,
					actual,
				)
			}
		})
	}
}

func TestIsValidAge(t *testing.T) {
	tests := []struct {
		name     string
		age      int
		expected bool
	}{
		{"zero", 0, true},
		{"one", 1, true},
		{"typical age", 35, true},
		{"lower boundary", 0, true},
		{"upper boundary", 120, true},
		{"negative age", -1, false},
		{"below lower boundary", -10, false},
		{"above upper boundary", 121, false},
		{"large age", 1000, false},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := IsValidAge(test.age)

			if actual != test.expected {
				t.Errorf(
					"IsValidAge(%d): expected %t, got %t",
					test.age,
					test.expected,
					actual,
				)
			}
		})
	}
}

func TestMaxInt(t *testing.T) {
	tests := []struct {
		name     string
		a        int
		b        int
		expected int
	}{
		{"first is larger", 10, 5, 10},
		{"second is larger", 5, 10, 10},
		{"equal values", 7, 7, 7},
		{"both negative", -5, -10, -5},
		{"first negative", -5, 10, 10},
		{"second negative", 10, -5, 10},
		{"both zero", 0, 0, 0},
		{"first zero", 0, 5, 5},
		{"second zero", 5, 0, 5},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := MaxInt(test.a, test.b)

			if actual != test.expected {
				t.Errorf(
					"MaxInt(%d, %d): expected %d, got %d",
					test.a,
					test.b,
					test.expected,
					actual,
				)
			}
		})
	}
}

func TestDescribeAccess(t *testing.T) {
	tests := []struct {
		name          string
		personName    string
		authenticated bool
		authorized    bool
		expected      string
	}{
		{
			name:          "authorized user",
			personName:    "Alex",
			authenticated: true,
			authorized:    true,
			expected:      "Hello, Alex! Access granted.",
		},
		{
			name:          "authenticated but unauthorized",
			personName:    "Jordan",
			authenticated: true,
			authorized:    false,
			expected:      "Hello, Jordan! Access denied.",
		},
		{
			name:          "not authenticated",
			personName:    "Taylor",
			authenticated: false,
			authorized:    true,
			expected:      "Hello, Taylor! Access denied.",
		},
		{
			name:          "neither authenticated nor authorized",
			personName:    "Morgan",
			authenticated: false,
			authorized:    false,
			expected:      "Hello, Morgan! Access denied.",
		},
		{
			name:          "empty name",
			personName:    "",
			authenticated: true,
			authorized:    true,
			expected:      "Hello, guest! Access granted.",
		},
		{
			name:          "whitespace only name",
			personName:    "   ",
			authenticated: true,
			authorized:    true,
			expected:      "Hello, guest! Access granted.",
		},
		{
			name:          "name with surrounding whitespace",
			personName:    "  Alex  ",
			authenticated: true,
			authorized:    true,
			expected:      "Hello, Alex! Access granted.",
		},
		{
			name:          "empty name without access",
			personName:    "",
			authenticated: false,
			authorized:    false,
			expected:      "Hello, guest! Access denied.",
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := DescribeAccess(
				test.personName,
				test.authenticated,
				test.authorized,
			)

			if actual != test.expected {
				t.Errorf(
					"DescribeAccess(%q, %t, %t): expected %q, got %q",
					test.personName,
					test.authenticated,
					test.authorized,
					test.expected,
					actual,
				)
			}
		})
	}
}
```