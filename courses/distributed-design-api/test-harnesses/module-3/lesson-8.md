```go
package concurrency

import (
	"reflect"
	"slices"
	"testing"
	"time"
)

func TestDoubleValuesConcurrently(t *testing.T) {
	tests := []struct {
		name   string
		input  []int
		expect []int
	}{
		{
			name:   "positive values",
			input:  []int{1, 2, 3, 4},
			expect: []int{2, 4, 6, 8},
		},
		{
			name:   "negative values",
			input:  []int{-1, -2, -3},
			expect: []int{-2, -4, -6},
		},
		{
			name:   "mixed values",
			input:  []int{-2, 0, 3, -4},
			expect: []int{-4, 0, 6, -8},
		},
		{
			name:   "single value",
			input:  []int{5},
			expect: []int{10},
		},
		{
			name:   "empty slice",
			input:  []int{},
			expect: []int{},
		},
		{
			name:   "nil slice",
			input:  nil,
			expect: []int{},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			original := slices.Clone(tt.input)

			got := DoubleValuesConcurrently(tt.input)

			if !reflect.DeepEqual(got, tt.expect) {
				t.Errorf("DoubleValuesConcurrently(%v) = %v; want %v",
					tt.input, got, tt.expect)
			}

			if !reflect.DeepEqual(tt.input, original) {
				t.Errorf("input slice was modified: got %v; want %v",
					tt.input, original)
			}

			if got == nil {
				t.Error("expected an initialized result slice, got nil")
			}
		})
	}
}

func TestSumConcurrently(t *testing.T) {
	tests := []struct {
		name   string
		input  []int
		expect int
	}{
		{
			name:   "positive values",
			input:  []int{1, 2, 3, 4, 5},
			expect: 15,
		},
		{
			name:   "negative values",
			input:  []int{-1, -2, -3, -4},
			expect: -10,
		},
		{
			name:   "mixed values",
			input:  []int{-5, 0, 10, -2, 7},
			expect: 10,
		},
		{
			name:   "single value",
			input:  []int{42},
			expect: 42,
		},
		{
			name:   "all zeroes",
			input:  []int{0, 0, 0},
			expect: 0,
		},
		{
			name:   "empty slice",
			input:  []int{},
			expect: 0,
		},
		{
			name:   "nil slice",
			input:  nil,
			expect: 0,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			original := slices.Clone(tt.input)

			got := SumConcurrently(tt.input)

			if got != tt.expect {
				t.Errorf("SumConcurrently(%v) = %d; want %d",
					tt.input, got, tt.expect)
			}

			if !reflect.DeepEqual(tt.input, original) {
				t.Errorf("input slice was modified: got %v; want %v",
					tt.input, original)
			}
		})
	}
}

func TestGenerateSequence(t *testing.T) {
	tests := []struct {
		name  string
		start int
		count int
		want  []int
	}{
		{
			name:  "positive sequence",
			start: 1,
			count: 5,
			want:  []int{1, 2, 3, 4, 5},
		},
		{
			name:  "sequence starting at zero",
			start: 0,
			count: 4,
			want:  []int{0, 1, 2, 3},
		},
		{
			name:  "negative starting value",
			start: -3,
			count: 5,
			want:  []int{-3, -2, -1, 0, 1},
		},
		{
			name:  "single value",
			start: 10,
			count: 1,
			want:  []int{10},
		},
		{
			name:  "zero count",
			start: 5,
			count: 0,
			want:  []int{},
		},
		{
			name:  "negative count",
			start: 5,
			count: -2,
			want:  []int{},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			ch := GenerateSequence(tt.start, tt.count)

			if ch == nil {
				t.Fatal("GenerateSequence returned a nil channel")
			}

			var got []int

			for value := range ch {
				got = append(got, value)
			}

			if got == nil {
				got = []int{}
			}

			if !reflect.DeepEqual(got, tt.want) {
				t.Errorf("GenerateSequence(%d, %d) produced %v; want %v",
					tt.start, tt.count, got, tt.want)
			}
		})
	}
}

func TestGenerateSequenceChannelCloses(t *testing.T) {
	ch := GenerateSequence(1, 3)

	if ch == nil {
		t.Fatal("GenerateSequence returned a nil channel")
	}

	for range ch {
		// Consume all generated values.
	}

	select {
	case _, ok := <-ch:
		if ok {
			t.Error("expected channel to be closed after sequence completion")
		}
	case <-time.After(time.Second):
		t.Fatal("channel did not close after sequence completion")
	}
}

func TestGenerateSequenceLargeCount(t *testing.T) {
	const count = 1000

	ch := GenerateSequence(1, count)

	if ch == nil {
		t.Fatal("GenerateSequence returned a nil channel")
	}

	expected := 1

	for value := range ch {
		if value != expected {
			t.Errorf("sequence value = %d; want %d", value, expected)
		}
		expected++
	}

	if expected != count+1 {
		t.Errorf("received %d values; want %d", expected-1, count)
	}
}
```