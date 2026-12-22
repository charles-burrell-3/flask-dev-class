```go
package oopdesign

import "testing"

// TestEmailNotifierSend verifies email notification formatting.
func TestEmailNotifierSend(t *testing.T) {
	tests := []struct {
		name      string
		recipient string
		message   string
		expected  string
	}{
		{
			name:      "standard email",
			recipient: "alice@example.com",
			message:   "Hello, Alice!",
			expected:  "Email to alice@example.com: Hello, Alice!",
		},
		{
			name:      "different recipient",
			recipient: "bob@example.com",
			message:   "Your order has shipped.",
			expected:  "Email to bob@example.com: Your order has shipped.",
		},
		{
			name:      "empty message",
			recipient: "alice@example.com",
			message:   "",
			expected:  "Email to alice@example.com: ",
		},
		{
			name:      "empty recipient",
			recipient: "",
			message:   "Test message",
			expected:  "Email to : Test message",
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			notifier := EmailNotifier{
				Recipient: test.recipient,
			}

			actual := notifier.Send(test.message)

			if actual != test.expected {
				t.Errorf("Send() = %q, want %q", actual, test.expected)
			}

			if notifier.Recipient != test.recipient {
				t.Errorf(
					"Send() modified Recipient: got %q, want %q",
					notifier.Recipient,
					test.recipient,
				)
			}
		})
	}
}

// TestSMSNotifierSend verifies SMS notification formatting.
func TestSMSNotifierSend(t *testing.T) {
	tests := []struct {
		name        string
		phoneNumber string
		message     string
		expected    string
	}{
		{
			name:        "standard SMS",
			phoneNumber: "555-1234",
			message:     "Your code is 123456.",
			expected:    "SMS to 555-1234: Your code is 123456.",
		},
		{
			name:        "different phone number",
			phoneNumber: "555-9876",
			message:     "Your order has shipped.",
			expected:    "SMS to 555-9876: Your order has shipped.",
		},
		{
			name:        "empty message",
			phoneNumber: "555-1234",
			message:     "",
			expected:    "SMS to 555-1234: ",
		},
		{
			name:        "empty phone number",
			phoneNumber: "",
			message:     "Test message",
			expected:    "SMS to : Test message",
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			notifier := SMSNotifier{
				PhoneNumber: test.phoneNumber,
			}

			actual := notifier.Send(test.message)

			if actual != test.expected {
				t.Errorf("Send() = %q, want %q", actual, test.expected)
			}

			if notifier.PhoneNumber != test.phoneNumber {
				t.Errorf(
					"Send() modified PhoneNumber: got %q, want %q",
					notifier.PhoneNumber,
					test.phoneNumber,
				)
			}
		})
	}
}

// TestNotifierInterface verifies that both concrete notifier types
// satisfy the Notifier interface.
func TestNotifierInterface(t *testing.T) {
	var email Notifier = EmailNotifier{
		Recipient: "alice@example.com",
	}

	var sms Notifier = SMSNotifier{
		PhoneNumber: "555-1234",
	}

	if email == nil {
		t.Fatal("EmailNotifier does not provide a valid Notifier")
	}

	if sms == nil {
		t.Fatal("SMSNotifier does not provide a valid Notifier")
	}

	if actual := email.Send("Hello"); actual != "Email to alice@example.com: Hello" {
		t.Errorf("Email notifier returned %q", actual)
	}

	if actual := sms.Send("Hello"); actual != "SMS to 555-1234: Hello" {
		t.Errorf("SMS notifier returned %q", actual)
	}
}

// TestNewNotificationService verifies service construction.
func TestNewNotificationService(t *testing.T) {
	notifier := EmailNotifier{
		Recipient: "alice@example.com",
	}

	service := NewNotificationService(notifier)

	if service == nil {
		t.Fatal("NewNotificationService() returned nil")
	}

	expected := "Email to alice@example.com: Welcome!"
	actual := service.Notify("Welcome!")

	if actual != expected {
		t.Errorf("Notify() = %q, want %q", actual, expected)
	}
}

// TestNotificationServiceWithEmail verifies that the service
// delegates notification delivery to an email notifier.
func TestNotificationServiceWithEmail(t *testing.T) {
	service := NewNotificationService(EmailNotifier{
		Recipient: "alice@example.com",
	})

	tests := []struct {
		name     string
		message  string
		expected string
	}{
		{
			name:     "welcome message",
			message:  "Welcome!",
			expected: "Email to alice@example.com: Welcome!",
		},
		{
			name:     "order notification",
			message:  "Your order has shipped.",
			expected: "Email to alice@example.com: Your order has shipped.",
		},
		{
			name:     "empty message",
			message:  "",
			expected: "Email to alice@example.com: ",
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := service.Notify(test.message)

			if actual != test.expected {
				t.Errorf("Notify() = %q, want %q", actual, test.expected)
			}
		})
	}
}

// TestNotificationServiceWithSMS verifies that the service
// delegates notification delivery to an SMS notifier.
func TestNotificationServiceWithSMS(t *testing.T) {
	service := NewNotificationService(SMSNotifier{
		PhoneNumber: "555-1234",
	})

	tests := []struct {
		name     string
		message  string
		expected string
	}{
		{
			name:     "welcome message",
			message:  "Welcome!",
			expected: "SMS to 555-1234: Welcome!",
		},
		{
			name:     "security notification",
			message:  "Your verification code is 123456.",
			expected: "SMS to 555-1234: Your verification code is 123456.",
		},
		{
			name:     "empty message",
			message:  "",
			expected: "SMS to 555-1234: ",
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			actual := service.Notify(test.message)

			if actual != test.expected {
				t.Errorf("Notify() = %q, want %q", actual, test.expected)
			}
		})
	}
}

// TestNotificationServiceSetNotifier verifies that the notifier
// can be replaced without creating a new notification service.
func TestNotificationServiceSetNotifier(t *testing.T) {
	service := NewNotificationService(EmailNotifier{
		Recipient: "alice@example.com",
	})

	// Verify the original notifier.
	expectedEmail := "Email to alice@example.com: Original message"
	actualEmail := service.Notify("Original message")

	if actualEmail != expectedEmail {
		t.Fatalf("Initial Notify() = %q, want %q", actualEmail, expectedEmail)
	}

	// Replace the email notifier with an SMS notifier.
	service.SetNotifier(SMSNotifier{
		PhoneNumber: "555-1234",
	})

	// Verify that the same service now uses the SMS notifier.
	expectedSMS := "SMS to 555-1234: Replacement message"
	actualSMS := service.Notify("Replacement message")

	if actualSMS != expectedSMS {
		t.Errorf("Notify() after replacement = %q, want %q", actualSMS, expectedSMS)
	}
}

// TestNotificationServiceSwitchesBetweenNotifiers verifies that
// the service can switch between multiple implementations.
func TestNotificationServiceSwitchesBetweenNotifiers(t *testing.T) {
	service := NewNotificationService(EmailNotifier{
		Recipient: "alice@example.com",
	})

	// First implementation: email.
	actual := service.Notify("First message")
	expected := "Email to alice@example.com: First message"

	if actual != expected {
		t.Errorf("Email notification = %q, want %q", actual, expected)
	}

	// Second implementation: SMS.
	service.SetNotifier(SMSNotifier{
		PhoneNumber: "555-1234",
	})

	actual = service.Notify("Second message")
	expected = "SMS to 555-1234: Second message"

	if actual != expected {
		t.Errorf("SMS notification = %q, want %q", actual, expected)
	}

	// Third implementation: another email notifier.
	service.SetNotifier(EmailNotifier{
		Recipient: "bob@example.com",
	})

	actual = service.Notify("Third message")
	expected = "Email to bob@example.com: Third message"

	if actual != expected {
		t.Errorf("Replacement email notification = %q, want %q", actual, expected)
	}
}

// recordingNotifier is a test implementation of the Notifier interface.
// It verifies that NotificationService works with implementations
// other than EmailNotifier and SMSNotifier.
type recordingNotifier struct {
	lastMessage string
	calls       int
}

func (r *recordingNotifier) Send(message string) string {
	r.lastMessage = message
	r.calls++

	return "Recorded: " + message
}

// TestNotificationServiceWithCustomNotifier verifies polymorphism
// using a third implementation of the Notifier interface.
func TestNotificationServiceWithCustomNotifier(t *testing.T) {
	notifier := &recordingNotifier{}

	service := NewNotificationService(notifier)

	actual := service.Notify("Custom notification")
	expected := "Recorded: Custom notification"

	if actual != expected {
		t.Errorf("Notify() = %q, want %q", actual, expected)
	}

	if notifier.lastMessage != "Custom notification" {
		t.Errorf(
			"lastMessage = %q, want %q",
			notifier.lastMessage,
			"Custom notification",
		)
	}

	if notifier.calls != 1 {
		t.Errorf("Send() called %d times, want 1", notifier.calls)
	}
}

// TestNotificationServiceDelegatesExactlyOnce verifies that
// each Notify call results in exactly one call to Send.
func TestNotificationServiceDelegatesExactlyOnce(t *testing.T) {
	notifier := &recordingNotifier{}
	service := NewNotificationService(notifier)

	messages := []string{
		"First message",
		"Second message",
		"Third message",
	}

	for _, message := range messages {
		service.Notify(message)
	}

	if notifier.calls != len(messages) {
		t.Errorf(
			"Send() called %d times, want %d",
			notifier.calls,
			len(messages),
		)
	}

	if notifier.lastMessage != messages[len(messages)-1] {
		t.Errorf(
			"lastMessage = %q, want %q",
			notifier.lastMessage,
			messages[len(messages)-1],
		)
	}
}
```