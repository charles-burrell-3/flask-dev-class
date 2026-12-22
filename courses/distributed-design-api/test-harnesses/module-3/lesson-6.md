```go
package customtypes

import (
	"math"
	"testing"
)

func TestCustomerIDIsValid(t *testing.T) {
	tests := []struct {
		name     string
		id       CustomerID
		expected bool
	}{
		{"positive ID", CustomerID(1), true},
		{"large positive ID", CustomerID(1000), true},
		{"zero ID", CustomerID(0), false},
		{"negative ID", CustomerID(-1), false},
		{"large negative ID", CustomerID(-1000), false},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			if actual := test.id.IsValid(); actual != test.expected {
				t.Errorf("IsValid() = %v, want %v", actual, test.expected)
			}
		})
	}
}

func TestTemperatureIsFreezing(t *testing.T) {
	tests := []struct {
		name     string
		temp     Temperature
		expected bool
	}{
		{"below freezing", Temperature(-10), true},
		{"at freezing", Temperature(0), true},
		{"above freezing", Temperature(1), false},
		{"room temperature", Temperature(20), false},
		{"high temperature", Temperature(100), false},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			if actual := test.temp.IsFreezing(); actual != test.expected {
				t.Errorf("IsFreezing() = %v, want %v", actual, test.expected)
			}
		})
	}
}

func TestTemperatureToFahrenheit(t *testing.T) {
	tests := []struct {
		name     string
		temp     Temperature
		expected float64
	}{
		{"freezing point", Temperature(0), 32},
		{"boiling point", Temperature(100), 212},
		{"water freezes below zero", Temperature(-40), -40},
		{"room temperature", Temperature(20), 68},
		{"negative temperature", Temperature(-10), 14},
		{"decimal temperature", Temperature(37.5), 99.5},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := test.temp.ToFahrenheit()

			if math.Abs(actual-test.expected) > 0.000001 {
				t.Errorf("ToFahrenheit() = %v, want %v", actual, test.expected)
			}
		})
	}
}

func TestAccountGetBalance(t *testing.T) {
	tests := []struct {
		name     string
		account  Account
		expected float64
	}{
		{"positive balance", Account{Balance: 100}, 100},
		{"zero balance", Account{Balance: 0}, 0},
		{"negative balance", Account{Balance: -25}, -25},
		{"decimal balance", Account{Balance: 123.45}, 123.45},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			if actual := test.account.GetBalance(); actual != test.expected {
				t.Errorf("GetBalance() = %v, want %v", actual, test.expected)
			}
		})
	}
}

func TestAccountDeposit(t *testing.T) {
	tests := []struct {
		name            string
		initialBalance  float64
		amount          float64
		expectedBalance float64
		expectedResult  bool
	}{
		{"positive deposit", 100, 50, 150, true},
		{"decimal deposit", 100, 25.50, 125.50, true},
		{"deposit into zero balance", 0, 100, 100, true},
		{"zero deposit", 100, 0, 100, false},
		{"negative deposit", 100, -25, 100, false},
		{"deposit into negative balance", -50, 20, -30, true},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			account := Account{Balance: test.initialBalance}

			actualResult := account.Deposit(test.amount)

			if actualResult != test.expectedResult {
				t.Errorf("Deposit() = %v, want %v", actualResult, test.expectedResult)
			}

			if account.Balance != test.expectedBalance {
				t.Errorf("Balance = %v, want %v", account.Balance, test.expectedBalance)
			}
		})
	}
}

func TestAccountWithdraw(t *testing.T) {
	tests := []struct {
		name            string
		initialBalance  float64
		amount          float64
		expectedBalance float64
		expectedResult  bool
	}{
		{"valid withdrawal", 100, 40, 60, true},
		{"withdraw entire balance", 100, 100, 0, true},
		{"decimal withdrawal", 100, 25.50, 74.50, true},
		{"zero withdrawal", 100, 0, 100, false},
		{"negative withdrawal", 100, -25, 100, false},
		{"withdraw more than balance", 100, 150, 100, false},
		{"withdraw from zero balance", 0, 10, 0, false},
		{"withdraw from negative balance", -50, 10, -50, false},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			account := Account{Balance: test.initialBalance}

			actualResult := account.Withdraw(test.amount)

			if actualResult != test.expectedResult {
				t.Errorf("Withdraw() = %v, want %v", actualResult, test.expectedResult)
			}

			if account.Balance != test.expectedBalance {
				t.Errorf("Balance = %v, want %v", account.Balance, test.expectedBalance)
			}
		})
	}
}

func TestCustomerFullName(t *testing.T) {
	tests := []struct {
		name     string
		customer Customer
		expected string
	}{
		{
			name:     "typical name",
			customer: Customer{FirstName: "Alice", LastName: "Smith"},
			expected: "Alice Smith",
		},
		{
			name:     "different name",
			customer: Customer{FirstName: "John", LastName: "Doe"},
			expected: "John Doe",
		},
		{
			name:     "empty first name",
			customer: Customer{FirstName: "", LastName: "Smith"},
			expected: " Smith",
		},
		{
			name:     "empty last name",
			customer: Customer{FirstName: "Alice", LastName: ""},
			expected: "Alice ",
		},
		{
			name:     "both names empty",
			customer: Customer{FirstName: "", LastName: ""},
			expected: " ",
		},
		{
			name:     "names containing spaces",
			customer: Customer{FirstName: "Mary Jane", LastName: "Watson Parker"},
			expected: "Mary Jane Watson Parker",
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			if actual := test.customer.FullName(); actual != test.expected {
				t.Errorf("FullName() = %q, want %q", actual, test.expected)
			}
		})
	}
}

func TestCustomerIsActive(t *testing.T) {
	tests := []struct {
		name     string
		customer Customer
		expected bool
	}{
		{
			name:     "active customer",
			customer: Customer{Active: true},
			expected: true,
		},
		{
			name:     "inactive customer",
			customer: Customer{Active: false},
			expected: false,
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			if actual := test.customer.Active; actual != test.expected {
				t.Errorf("IsActive() = %v, want %v", actual, test.expected)
			}
		})
	}
}

func TestCustomerDeactivate(t *testing.T) {
	tests := []struct {
		name     string
		customer Customer
	}{
		{
			name: "deactivate active customer",
			customer: Customer{
				ID:        CustomerID(1),
				FirstName: "Alice",
				LastName:  "Smith",
				Active:    true,
			},
		},
		{
			name: "deactivate already inactive customer",
			customer: Customer{
				ID:        CustomerID(2),
				FirstName: "John",
				LastName:  "Doe",
				Active:    false,
			},
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			originalID := test.customer.ID
			originalFirstName := test.customer.FirstName
			originalLastName := test.customer.LastName

			test.customer.Deactivate()

			if test.customer.Active {
				t.Error("Deactivate() did not set Active to false")
			}

			if test.customer.ID != originalID {
				t.Errorf("Deactivate() changed ID: got %v, want %v",
					test.customer.ID, originalID)
			}

			if test.customer.FirstName != originalFirstName {
				t.Errorf("Deactivate() changed FirstName: got %q, want %q",
					test.customer.FirstName, originalFirstName)
			}

			if test.customer.LastName != originalLastName {
				t.Errorf("Deactivate() changed LastName: got %q, want %q",
					test.customer.LastName, originalLastName)
			}
		})
	}
}
```