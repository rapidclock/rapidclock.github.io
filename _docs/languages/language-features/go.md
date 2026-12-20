---
title: "Go: Simple Pieces That Compose"
description: The language features that shape Go code. Values, pointers and zero values, structs and embedding, interfaces satisfied implicitly, errors as values, defer, goroutines, channels and select, context, and generics.
permalink: /languages/language-features/go/
level: Intermediate
time: 40 min
prereqs:
  - /languages/basic-syntax-cheatsheet/
next:
  - /languages/language-specifics/go-patterns/
  - /languages/general/detailed-concurrency/
---

## Why it matters

Go was designed at Google for large teams writing network services, and it shows. The language is deliberately small: no classes, no inheritance, no exceptions, few ways to do any one thing. Code written by different people looks the same (`gofmt` settles formatting for everyone), compiles in seconds into a single static binary, and runs thousands of concurrent tasks cheaply. Docker, Kubernetes, Terraform and Prometheus are written in it.

The flip side is that Go's power comes from **combining** a few features well: small interfaces, embedded structs, errors you wrap with context, goroutines that talk over channels. People coming from other languages often try to recreate class hierarchies or exceptions and end up fighting the language. This page shows the features as they're meant to be used.

## The mental model

### Step 1: Values are copied; pointers share

Assignment and function calls copy values. A struct passed to a function is a copy, so changes inside don't affect the caller, unless you pass a pointer (`*T`). Maps, slices and channels are small headers pointing at shared data, so copying them shares the contents. The visual below steps through each case.

### Step 2: Every type has a useful zero value

A declared but unassigned variable is never garbage: numbers are `0`, strings `""`, pointers, maps, slices and interfaces `nil`, and structs have every field zeroed. Good Go types are designed so their zero value is ready to use: a `sync.Mutex{}` is an unlocked mutex, a `bytes.Buffer{}` is an empty buffer.

### Step 3: Interfaces are satisfied implicitly

An interface lists methods. Any type that has those methods satisfies it automatically, with no `implements` declaration. So interfaces are usually small (one or two methods) and defined by the code that **uses** them, not the code that implements them.

### Step 4: Errors are ordinary return values

A function that can fail returns an `error` as its last result. The caller checks it immediately with `if err != nil`, adds context, and returns it. Failure handling is visible on every line where it can happen. `panic` exists, but it's for programming bugs, not for expected failures.

### Step 5: Concurrency is built in

`go f()` runs `f` in a goroutine, a lightweight thread managed by Go's runtime (a few KB of stack, so you can have hundreds of thousands). Goroutines communicate through **channels**, and `select` waits on several channel operations at once.

## Try it yourself

Step through what happens when you copy a struct, take a pointer to it, and copy a map.

{% include viz.html type="memory-model" scenario="go-values" %}

## Structs, methods and embedding

Methods are functions with a **receiver**. A pointer receiver (`func (c *Counter) Add()`) can change the value; a value receiver works on a copy. Go has no inheritance; instead, you **embed** one struct in another, and the outer struct gets the inner one's fields and methods "promoted" so they can be called directly. It's composition with convenient syntax.

```go
package main

import (
	"fmt"
	"sync"
)

// The zero value is ready to use: no constructor needed.
type Counter struct {
	mu     sync.Mutex
	counts map[string]int
}

func (c *Counter) Add(key string) {
	c.mu.Lock()
	defer c.mu.Unlock()
	if c.counts == nil {
		c.counts = make(map[string]int)
	}
	c.counts[key]++
}

func (c *Counter) Get(key string) int {
	c.mu.Lock()
	defer c.mu.Unlock()
	return c.counts[key] // a nil map reads as zero values
}

type Timestamps struct {
	Created, Updated string
}

func (t *Timestamps) Touch(now string) { t.Updated = now }

// Article embeds Timestamps: its fields and methods are promoted.
type Article struct {
	Title string
	Timestamps
}

type Point struct{ X, Y int }

func (p Point) Moved(dx int) Point { p.X += dx; return p } // value receiver: works on a copy
func (p *Point) Move(dx int)       { p.X += dx }           // pointer receiver: changes p

func main() {
	var c Counter // zero value, used directly
	for _, word := range []string{"go", "rust", "go"} {
		c.Add(word)
	}
	fmt.Println(c.Get("go"), c.Get("python")) // 2 0

	a := Article{Title: "Embedding", Timestamps: Timestamps{Created: "mon"}}
	a.Touch("tue")                             // promoted method
	fmt.Println(a.Title, a.Created, a.Updated) // Embedding mon tue

	p := Point{1, 2}
	q := p.Moved(10)
	fmt.Println(p, q) // {1 2} {11 2}
	p.Move(5)         // Go takes &p for you
	fmt.Println(p)    // {6 2}
}
```

## Interfaces

Because interfaces are satisfied implicitly, the standard library's tiny interfaces fit everywhere. `io.Reader` has one method, `Read`, and files, network connections, HTTP bodies, gzip streams and `strings.NewReader` all implement it, so a function written against `io.Reader` works with all of them. A **type switch** recovers the concrete type when you need it.

```go
package main

import (
	"bufio"
	"fmt"
	"io"
	"strings"
)

// Defined where it's used, with only the method we need.
type Notifier interface {
	Notify(to, msg string) error
}

type Email struct{ From string }

func (e Email) Notify(to, msg string) error {
	fmt.Printf("  email %s -> %s: %s\n", e.From, to, msg)
	return nil
}

type Recorder struct{ Sent []string } // a fake for tests

func (r *Recorder) Notify(to, msg string) error {
	r.Sent = append(r.Sent, to+": "+msg)
	return nil
}

func welcome(n Notifier, user string) error {
	return n.Notify(user, "welcome aboard")
}

// Works with any io.Reader: files, sockets, HTTP bodies, strings.
func countLines(r io.Reader) (int, error) {
	sc := bufio.NewScanner(r)
	n := 0
	for sc.Scan() {
		n++
	}
	return n, sc.Err()
}

type Shape interface{ Area() float64 }
type Square struct{ S float64 }
type Circle struct{ R float64 }

func (s Square) Area() float64 { return s.S * s.S }
func (c Circle) Area() float64 { return 3.14159 * c.R * c.R }

// fmt.Println uses this when it exists (the fmt.Stringer interface).
func (s Square) String() string { return fmt.Sprintf("square(%g)", s.S) }

func describe(v any) string {
	switch x := v.(type) {
	case Square:
		return "a square of side " + fmt.Sprint(x.S)
	case Shape:
		return fmt.Sprintf("some shape with area %.1f", x.Area())
	case string:
		return "the text " + x
	default:
		return fmt.Sprintf("a %T", x)
	}
}

func main() {
	_ = welcome(Email{From: "team@example.com"}, "ada@example.com")
	//   email team@example.com -> ada@example.com: welcome aboard
	rec := &Recorder{}
	_ = welcome(rec, "grace@example.com")
	fmt.Println(rec.Sent) // [grace@example.com: welcome aboard]

	n, _ := countLines(strings.NewReader("one\ntwo\nthree\n"))
	fmt.Println(n) // 3

	fmt.Println(Square{2})                                     // square(2)
	fmt.Println(describe(Square{3}), "|", describe(Circle{1})) // a square of side 3 | some shape with area 3.1
	fmt.Println(describe("hi"), "|", describe(42))             // the text hi | a int
}
```

## Errors as values

An `error` is any value with an `Error() string` method. Return it, check it, and wrap it with context using `fmt.Errorf("doing X: %w", err)`. Callers can then ask what's inside the chain: `errors.Is(err, ErrNotFound)` compares against a **sentinel** error value, and `errors.As(err, &target)` extracts a specific error **type** with its fields.

```go
package main

import (
	"errors"
	"fmt"
)

var ErrNotFound = errors.New("not found") // a sentinel: compare with errors.Is

// A custom error type carries details: extract with errors.As.
type ValidationError struct {
	Field, Problem string
}

func (e *ValidationError) Error() string { return e.Field + " " + e.Problem }

var users = map[int]string{1: "ada"}

func findUser(id int) (string, error) {
	name, ok := users[id]
	if !ok {
		return "", fmt.Errorf("user %d: %w", id, ErrNotFound)
	}
	return name, nil
}

func rename(id int, newName string) error {
	if len(newName) < 2 {
		return &ValidationError{Field: "name", Problem: "is too short"}
	}
	if _, err := findUser(id); err != nil {
		return fmt.Errorf("rename: %w", err) // add context, keep the cause
	}
	users[id] = newName
	return nil
}

func main() {
	for _, tc := range []struct {
		id   int
		name string
	}{
		{1, "Ada L"}, {7, "Grace"}, {1, "x"},
	} {
		err := rename(tc.id, tc.name)
		var ve *ValidationError
		switch {
		case err == nil:
			fmt.Println("ok:", users[tc.id])
		case errors.Is(err, ErrNotFound):
			fmt.Println("404:", err)
		case errors.As(err, &ve):
			fmt.Println("400: field", ve.Field, "-", ve.Problem)
		default:
			fmt.Println("500:", err)
		}
	}
	// ok: Ada L
	// 404: rename: user 7: not found
	// 400: field name - is too short
}
```

Wrapping with `%w` gives you both a readable message ("rename: user 7: not found") **and** a machine-checkable cause. Using `%v` instead would produce the same text but break `errors.Is`.

## defer, panic and recover

`defer` schedules a call to run when the surrounding function returns, however it returns. Use it right after acquiring something: `f, err := os.Open(p)` followed by `defer f.Close()`. Deferred calls run in reverse order. `panic` stops normal execution and unwinds the stack, running deferred calls; `recover` inside a deferred function stops the unwinding. Servers use that pair at the edge of each request so one bug doesn't crash the whole process.

```go
package main

import "fmt"

func steps() {
	for i := 1; i <= 3; i++ {
		defer fmt.Println("  deferred", i) // arguments are evaluated now, call runs later
	}
	fmt.Println("  body done")
}

// safely turns a panic inside fn into an ordinary error.
func safely(fn func()) (err error) {
	defer func() {
		if r := recover(); r != nil {
			err = fmt.Errorf("recovered: %v", r) // named result can be set here
		}
	}()
	fn()
	return nil
}

func main() {
	steps()
	//   body done
	//   deferred 3
	//   deferred 2
	//   deferred 1

	err := safely(func() {
		var m map[string]int
		m["boom"] = 1 // writing to a nil map panics
	})
	fmt.Println(err) // recovered: assignment to entry in nil map

	err = safely(func() {
		items := []int{1, 2, 3}
		i := 5
		fmt.Println(items[i])
	})
	fmt.Println(err) // recovered: runtime error: index out of range [5] with length 3
}
```

## Goroutines, channels and select

A goroutine is started with `go`. A channel is a typed pipe between goroutines: `ch <- v` sends, `v := <-ch` receives, and both block until the other side is ready (for an unbuffered channel). Closing a channel tells receivers no more values are coming, and `for v := range ch` stops when it's closed. `select` waits on several channel operations and runs whichever is ready first, which is how you add timeouts and cancellation.

```go
package main

import (
	"context"
	"fmt"
	"sync"
	"time"
)

type result struct {
	id      int
	squared int
}

// Three workers read jobs from one channel and send results to another.
func squareAll(nums []int) []int {
	jobs := make(chan int)
	results := make(chan result)

	var wg sync.WaitGroup
	for w := 0; w < 3; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for i := range jobs { // ends when jobs is closed
				results <- result{i, nums[i] * nums[i]}
			}
		}()
	}
	go func() {
		for i := range nums {
			jobs <- i
		}
		close(jobs)
	}()
	go func() {
		wg.Wait()      // all workers finished
		close(results) // so the range below can end
	}()

	out := make([]int, len(nums))
	for r := range results {
		out[r.id] = r.squared // results arrive in any order; the id puts them back
	}
	return out
}

func slowLookup(ctx context.Context, d time.Duration) (string, error) {
	select {
	case <-time.After(d):
		return "found it", nil
	case <-ctx.Done(): // cancelled or timed out
		return "", ctx.Err()
	}
}

func main() {
	fmt.Println(squareAll([]int{1, 2, 3, 4, 5})) // [1 4 9 16 25]

	ctx, cancel := context.WithTimeout(context.Background(), 50*time.Millisecond)
	defer cancel()
	fmt.Println(slowLookup(ctx, 10*time.Millisecond))  // found it <nil>
	fmt.Println(slowLookup(ctx, 200*time.Millisecond)) //  context deadline exceeded

	done := make(chan struct{})
	ticks := 0
	go func() {
		time.Sleep(35 * time.Millisecond)
		close(done)
	}()
	ticker := time.NewTicker(10 * time.Millisecond)
	defer ticker.Stop()
loop:
	for {
		select {
		case <-ticker.C:
			ticks++
		case <-done:
			break loop
		}
	}
	fmt.Println(ticks >= 2) // true
}
```

`context.Context` is the standard way to carry deadlines and cancellation through a call chain: every function that might block takes a `ctx` as its first parameter and gives up when `ctx.Done()` closes. The [concurrency guide](/languages/general/detailed-concurrency/) covers locks, races and the race detector in depth, and [Go patterns](/languages/language-specifics/go-patterns/) covers worker pools, pipelines and errgroup.

## Generics

Since Go 1.18, functions and types can take **type parameters**. A constraint says what the type must support: `any` for anything, `comparable` for types usable with `==` and as map keys, `cmp.Ordered` for types with `<`. Generics are best for containers and algorithms that are otherwise copy-pasted per type; for behaviour, interfaces are still the first choice.

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
	"strings"
)

func Map[T, U any](items []T, f func(T) U) []U {
	out := make([]U, 0, len(items))
	for _, it := range items {
		out = append(out, f(it))
	}
	return out
}

func MaxBy[T any, K cmp.Ordered](items []T, key func(T) K) (T, bool) {
	var best T
	if len(items) == 0 {
		return best, false
	}
	best = items[0]
	for _, it := range items[1:] {
		if key(it) > key(best) {
			best = it
		}
	}
	return best, true
}

// A generic type: a stack of anything.
type Stack[T any] struct{ items []T }

func (s *Stack[T]) Push(v T) { s.items = append(s.items, v) }
func (s *Stack[T]) Pop() (T, bool) {
	var zero T
	if len(s.items) == 0 {
		return zero, false
	}
	v := s.items[len(s.items)-1]
	s.items = s.items[:len(s.items)-1]
	return v, true
}

func Count[K comparable](items []K) map[K]int {
	m := make(map[K]int)
	for _, it := range items {
		m[it]++
	}
	return m
}

func main() {
	words := []string{"go", "generics", "are", "here"}
	fmt.Println(Map(words, strings.ToUpper))                      // [GO GENERICS ARE HERE]
	fmt.Println(Map(words, func(s string) int { return len(s) })) // [2 8 3 4]

	longest, _ := MaxBy(words, func(s string) int { return len(s) })
	fmt.Println(longest) // generics

	var s Stack[int]
	s.Push(1)
	s.Push(2)
	v, _ := s.Pop()
	fmt.Println(v) // 2

	fmt.Println(Count([]string{"a", "b", "a"})["a"]) // 2
	fmt.Println(slices.Max([]float64{2.5, 9.1, 3}))  // 9.1  (the standard library is generic too)
}
```

## Mistakes that bite

- **Forgetting to check (or return) an error.** `f, _ := os.Open(p)` and carrying on gives you a nil file and a panic later, far from the cause. Handle every error, and wrap it with context when you return it.
- **The nil interface that isn't nil.** A function returning `error` that does `var e *MyErr = nil; return e` returns a **non-nil** interface holding a nil pointer, and `err != nil` is true. Return a literal `nil` when there's no error.
- **Writing to a nil map.** Reading a nil map is fine; writing panics. Initialise with `make(map[K]V)` or a literal.
- **Value receivers that were meant to modify.** `func (c Counter) Inc() { c.n++ }` increments a copy. If a method changes the struct, use a pointer receiver, and keep all of a type's receivers consistent.
- **Copying a struct that contains a mutex.** A copied `sync.Mutex` is a separate lock, so the copy and the original no longer protect each other. Pass such structs by pointer; `go vet` warns about this.
- **Goroutine leaks.** A goroutine blocked forever on a channel nobody will send to (or read from) is never collected. Give every goroutine a way to finish: close channels, and select on `ctx.Done()`.
- **Sending on a closed channel.** It panics. Only the sender closes a channel, and only when it's sure no more sends will happen.
- **`defer` in a loop.** Deferred calls run when the **function** returns, not at the end of each iteration, so `defer f.Close()` in a loop over 10,000 files keeps them all open. Move the loop body into its own function.
- **Ignoring the race detector.** `go test -race` finds data races that only show up under load. Run it in CI.

## Check yourself

<details class="check">
<summary>A method func (a Account) Deposit(n int) { a.Balance += n } is called, but the balance never changes. Why?</summary>
<p>It has a value receiver, so it works on a copy of the account. Change it to a pointer receiver, func (a *Account) Deposit(n int).</p>
</details>

<details class="check">
<summary>Your type has a Read(p []byte) (int, error) method but never mentions io.Reader. Can you pass it to bufio.NewScanner?</summary>
<p>Yes. Go interfaces are satisfied implicitly: having the methods with the right signatures is enough.</p>
</details>

<details class="check">
<summary>Why wrap with fmt.Errorf("load config: %w", err) instead of returning err directly or using %v?</summary>
<p>%w adds context to the message while keeping the original error in the chain, so callers can still use errors.Is and errors.As. Returning err alone loses the context; %v loses the chain.</p>
</details>

<details class="check">
<summary>In squareAll, what would happen if the goroutine that calls wg.Wait() and close(results) were removed?</summary>
<p>The for r := range results loop would never end, because nobody closes results. After the last result, main would block forever and the runtime would report "all goroutines are asleep - deadlock!".</p>
</details>
