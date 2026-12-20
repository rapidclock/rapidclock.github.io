---
title: "Go Patterns: Idioms for Services That Last"
description: The patterns Go services are built from. Functional options, accepting interfaces and returning structs, HTTP middleware, bounded worker pools with errgroup, cancellable pipelines, one-time initialisation, table-driven tests, and graceful shutdown.
permalink: /languages/language-specifics/go-patterns/
level: Intermediate
time: 40 min
prereqs:
  - /languages/language-features/go/
next:
  - /languages/frameworks/go/gin/
  - /languages/general/detailed-concurrency/
requires:
  go: [golang.org/x/sync]
---

## Why it matters

Go's feature list is short on purpose, so most of the craft is in how the pieces are combined. Read the source of Kubernetes, Docker or the standard library's `net/http` and the same shapes appear again and again: constructors that take option functions, small interfaces defined next to the code that uses them, handlers wrapped in middleware, a fixed number of goroutines pulling work from a channel, `context` threaded through every call, tests written as tables. Learning these shapes makes other people's Go code readable at a glance, and makes yours look like it belongs.

## The mental model

Two ideas run through all of these patterns.

**Compose small things.** Instead of a framework that does everything, Go code wires together small parts with plain function and interface types. A middleware is a function from handler to handler. An option is a function that changes a config. A worker is a loop over a channel. Because each part is a plain value, it's easy to test alone and easy to replace.

**Every goroutine needs a way to stop.** Concurrency is cheap to start and easy to leak. The patterns below all answer "who waits for this goroutine, and how does it learn to quit?" The usual answer is a `context.Context` for cancellation and a `sync.WaitGroup` or `errgroup` for waiting.

## Functional options

**The problem.** A constructor has a couple of required parameters and many optional ones. Go has no default arguments or overloading, and a config struct with fifteen fields makes the zero value ambiguous (is a timeout of `0` "no timeout" or "not set"?).

**The pattern.** Each option is a function that modifies the object being built. The constructor applies defaults, then the options in order. Callers pass only what they want to change, the call reads like a sentence, and new options can be added later without breaking anyone.

```go
package main

import (
	"errors"
	"fmt"
	"time"
)

type Server struct {
	addr     string
	timeout  time.Duration
	maxConns int
	logger   func(string)
}

type Option func(*Server) error

func WithTimeout(d time.Duration) Option {
	return func(s *Server) error {
		if d <= 0 {
			return errors.New("timeout must be positive")
		}
		s.timeout = d
		return nil
	}
}

func WithMaxConns(n int) Option {
	return func(s *Server) error { s.maxConns = n; return nil }
}

func WithLogger(f func(string)) Option {
	return func(s *Server) error { s.logger = f; return nil }
}

func NewServer(addr string, opts ...Option) (*Server, error) {
	s := &Server{addr: addr, timeout: 30 * time.Second, maxConns: 100, logger: func(string) {}}
	for _, opt := range opts {
		if err := opt(s); err != nil {
			return nil, fmt.Errorf("new server: %w", err)
		}
	}
	return s, nil
}

func main() {
	s, _ := NewServer(":8080")
	fmt.Println(s.addr, s.timeout, s.maxConns) // :8080 30s 100

	s, _ = NewServer(":9090", WithTimeout(5*time.Second), WithLogger(func(m string) { fmt.Println("log:", m) }))
	s.logger("ready")                  // log: ready
	fmt.Println(s.timeout, s.maxConns) // 5s 100

	_, err := NewServer(":1", WithTimeout(-1))
	fmt.Println(err) // new server: timeout must be positive
}
```

**Skip it when** there are one or two settings: a plain parameter or a small config struct is simpler. gRPC's `grpc.Dial(target, opts...)` and Zap's logger are well-known users of the pattern.

## Accept interfaces, return structs

**The problem.** A package exports a big interface (`UserRepository` with twelve methods) and returns it from constructors. Every consumer depends on all twelve methods, test fakes must implement all of them, and adding a method breaks every implementation.

**The pattern.** Constructors return concrete types (`*PostgresStore`), so callers get every method and the documentation. Functions that **use** a dependency declare the small interface they need, right where they need it. Because Go interfaces are satisfied implicitly, the concrete type fits without knowing the interface exists, and tests can pass a fake with just those methods.

```go
package main

import (
	"errors"
	"fmt"
)

// ---- package storage: concrete type, many methods ----
type PostgresStore struct{ rows map[string]int }

func NewPostgresStore() *PostgresStore {
	return &PostgresStore{rows: map[string]int{"ada": 120, "grace": 80}}
}
func (p *PostgresStore) Balance(user string) (int, error) {
	b, ok := p.rows[user]
	if !ok {
		return 0, errors.New("no such user")
	}
	return b, nil
}
func (p *PostgresStore) SetBalance(user string, v int) error { p.rows[user] = v; return nil }
func (p *PostgresStore) Migrate() error                      { return nil }
func (p *PostgresStore) Close() error                        { return nil }

// ---- package billing: declares only what it uses ----
type BalanceReader interface {
	Balance(user string) (int, error)
}

func CanAfford(r BalanceReader, user string, price int) (bool, error) {
	b, err := r.Balance(user)
	if err != nil {
		return false, fmt.Errorf("can afford: %w", err)
	}
	return b >= price, nil
}

// ---- a test fake needs one method, not four ----
type fakeBalances map[string]int

func (f fakeBalances) Balance(user string) (int, error) { return f[user], nil }

func main() {
	store := NewPostgresStore()
	fmt.Println(CanAfford(store, "ada", 100))             // true <nil>
	fmt.Println(CanAfford(store, "grace", 100))           // false <nil>
	fmt.Println(CanAfford(store, "nobody", 1))            // false can afford: no such user
	fmt.Println(CanAfford(fakeBalances{"t": 5}, "t", 10)) // false <nil>
}
```

## Middleware: wrap handlers in handlers

**The problem.** Every HTTP endpoint needs logging, panic recovery, authentication and request IDs. Copying that into each handler is repetitive and easy to forget.

**The pattern.** A middleware is a `func(http.Handler) http.Handler`: it takes the next handler and returns a new one that does something before and/or after calling it. Middleware stack like layers of an onion. This works with plain `net/http`, and frameworks such as [Gin](/languages/frameworks/go/gin/) and [Echo](/languages/frameworks/go/echo/) use the same idea.

```go
package main

import (
	"context"
	"fmt"
	"net/http"
	"net/http/httptest"
	"strings"
)

type Middleware func(http.Handler) http.Handler

type ctxKey string

func Chain(h http.Handler, mws ...Middleware) http.Handler {
	for i := len(mws) - 1; i >= 0; i-- { // first in the list runs first
		h = mws[i](h)
	}
	return h
}

func Logging(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		rec := &statusRecorder{ResponseWriter: w, status: 200}
		next.ServeHTTP(rec, r)
		fmt.Printf("  %s %s -> %d\n", r.Method, r.URL.Path, rec.status)
	})
}

func Recover(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		defer func() {
			if v := recover(); v != nil {
				http.Error(w, "internal error", http.StatusInternalServerError)
			}
		}()
		next.ServeHTTP(w, r)
	})
}

func RequireKey(key string) Middleware {
	return func(next http.Handler) http.Handler {
		return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
			if r.Header.Get("X-API-Key") != key {
				http.Error(w, "unauthorized", http.StatusUnauthorized)
				return // stop the chain
			}
			ctx := context.WithValue(r.Context(), ctxKey("user"), "ada")
			next.ServeHTTP(w, r.WithContext(ctx))
		})
	}
}

type statusRecorder struct {
	http.ResponseWriter
	status int
}

func (s *statusRecorder) WriteHeader(code int) {
	s.status = code
	s.ResponseWriter.WriteHeader(code)
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /hello", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, "hello %v", r.Context().Value(ctxKey("user")))
	})
	mux.HandleFunc("GET /boom", func(w http.ResponseWriter, r *http.Request) {
		panic("bug")
	})
	app := Chain(mux, Logging, Recover, RequireKey("s3cret"))

	for _, tc := range []struct{ path, key string }{
		{"/hello", "s3cret"}, {"/hello", ""}, {"/boom", "s3cret"},
	} {
		req := httptest.NewRequest("GET", tc.path, nil)
		req.Header.Set("X-API-Key", tc.key)
		w := httptest.NewRecorder()
		app.ServeHTTP(w, req)
		fmt.Printf("%d %s\n", w.Code, strings.TrimSpace(w.Body.String()))
	}
	//   GET /hello -> 200
	// 200 hello ada
	//   GET /hello -> 401
	// 401 unauthorized
	//   GET /boom -> 500
	// 500 internal error
}
```

`Logging` is outermost, so it sees the final status of every request, including ones that `RequireKey` rejected and ones where `Recover` caught a panic. Order matters: put recovery outside anything that might panic, and authentication before the handlers it protects.

## Bounded worker pools with errgroup

**The problem.** You have 1,000 items to process concurrently (fetch URLs, resize images, call an API). Starting 1,000 goroutines may overload the other side; and if one fails, you want to stop the rest and report the error.

**The pattern.** `golang.org/x/sync/errgroup` runs goroutines, waits for them all, returns the first error, and (with `WithContext`) cancels a shared context when any of them fails. `SetLimit(n)` caps how many run at once, so `g.Go` blocks when the pool is full. It replaces a hand-written combination of `WaitGroup`, semaphore channel and error variable.

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"sync/atomic"
	"time"

	"golang.org/x/sync/errgroup"
)

func fetch(ctx context.Context, id int) (int, error) {
	select {
	case <-time.After(10 * time.Millisecond): // stands in for real work
	case <-ctx.Done():
		return 0, ctx.Err() // stop early if another fetch failed
	}
	if id == 13 {
		return 0, fmt.Errorf("item %d: %w", id, errors.New("server said 500"))
	}
	return id * id, nil
}

func fetchAll(ids []int, limit int) ([]int, int32, error) {
	g, ctx := errgroup.WithContext(context.Background())
	g.SetLimit(limit)
	results := make([]int, len(ids)) // each goroutine writes its own slot: no lock needed
	var running, peak int32
	for i, id := range ids {
		g.Go(func() error {
			n := atomic.AddInt32(&running, 1)
			for {
				p := atomic.LoadInt32(&peak)
				if n <= p || atomic.CompareAndSwapInt32(&peak, p, n) {
					break
				}
			}
			defer atomic.AddInt32(&running, -1)
			v, err := fetch(ctx, id)
			if err != nil {
				return err
			}
			results[i] = v
			return nil
		})
	}
	err := g.Wait() // waits for every started goroutine
	return results, peak, err
}

func main() {
	ids := make([]int, 20)
	for i := range ids {
		ids[i] = i + 1
	}
	res, peak, err := fetchAll(ids[:10], 4)
	fmt.Println(res, "peak", peak, "err", err) // [1 4 9 16 25 36 49 64 81 100] peak 4 err <nil>

	_, _, err = fetchAll(ids, 4)
	fmt.Println("err:", err) // err: item 13: server said 500
}
```

Go 1.22 gives each loop iteration its own `i` and `id`, so the closures capture the right values. In older code you'll see `i, id := i, id` inside the loop for the same reason.

## Pipelines with cancellation

**The problem.** Data flows through stages (read, parse, transform, write). Writing it as one loop mixes concerns; running stages concurrently with channels is natural in Go, but if the consumer stops early, the upstream goroutines block forever on sends and leak.

**The pattern.** Each stage is a function that takes an input channel and returns an output channel, starts one goroutine that closes its output when done, and selects on `ctx.Done()` around every send. When the consumer cancels the context, every stage unblocks and exits.

```go
package main

import (
	"context"
	"fmt"
	"runtime"
	"time"
)

func generate(ctx context.Context, n int) <-chan int {
	out := make(chan int)
	go func() {
		defer close(out)
		for i := 1; i <= n; i++ {
			select {
			case out <- i:
			case <-ctx.Done():
				return
			}
		}
	}()
	return out
}

func square(ctx context.Context, in <-chan int) <-chan int {
	out := make(chan int)
	go func() {
		defer close(out)
		for v := range in {
			select {
			case out <- v * v:
			case <-ctx.Done():
				return
			}
		}
	}()
	return out
}

func filter(ctx context.Context, in <-chan int, keep func(int) bool) <-chan int {
	out := make(chan int)
	go func() {
		defer close(out)
		for v := range in {
			if !keep(v) {
				continue
			}
			select {
			case out <- v:
			case <-ctx.Done():
				return
			}
		}
	}()
	return out
}

func main() {
	before := runtime.NumGoroutine()
	ctx, cancel := context.WithCancel(context.Background())

	odd := func(v int) bool { return v%2 == 1 }
	results := filter(ctx, square(ctx, generate(ctx, 1_000_000)), odd)

	var first []int
	for v := range results {
		first = append(first, v)
		if len(first) == 5 {
			break // we only wanted five
		}
	}
	cancel()           // tell every stage to stop
	fmt.Println(first) // [1 9 25 49 81]

	time.Sleep(20 * time.Millisecond)             // let the stages notice
	fmt.Println(runtime.NumGoroutine() == before) // true: nothing leaked
}
```

Without the `select` on `ctx.Done()`, the three stage goroutines would stay blocked on their sends forever, holding memory, after `main` stopped reading. In a server that runs this per request, that's a slow leak that eventually takes the process down.

## One-time initialisation

**The problem.** Something expensive (a parsed template set, a connection pool, a compiled regular expression table) should be created once, on first use, and shared, even if many goroutines ask for it at the same moment.

**The pattern.** `sync.Once` runs a function exactly once, and every other caller waits until it has finished. Go 1.21 added `sync.OnceValue` and `sync.OnceValues`, which wrap a function returning a value (and an error) and cache the result.

```go
package main

import (
	"fmt"
	"strings"
	"sync"
)

var loads int

// Runs at most once, however many goroutines call it at the same time.
var stopWords = sync.OnceValue(func() map[string]bool {
	loads++
	words := map[string]bool{}
	for _, w := range strings.Fields("a an the and or of to in") {
		words[w] = true
	}
	return words
})

func keywords(text string) []string {
	var out []string
	for _, w := range strings.Fields(strings.ToLower(text)) {
		if !stopWords()[w] {
			out = append(out, w)
		}
	}
	return out
}

func main() {
	var wg sync.WaitGroup
	for i := 0; i < 50; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			keywords("The art of the deal")
		}()
	}
	wg.Wait()
	fmt.Println(keywords("The Art of Programming"), "loads:", loads) // [art programming] loads: 1
}
```

Prefer plain package-level initialisation (`var re = regexp.MustCompile(...)`) when the work is cheap and can't fail; reach for `Once` when it's expensive, may not be needed at all, or depends on configuration that isn't ready at start-up.

## Table-driven tests

**The problem.** Ten test functions that differ only in their inputs and expected outputs are hard to read and tedious to extend.

**The pattern.** Put the cases in a slice of structs and loop over them, running each as a named subtest with `t.Run`. Adding a case is one line, failures name the case, and `go test -run 'TestSlug/unicode'` runs just one.

```go
// slug_test.go, run with: go test ./...
package slug

import "testing"

func TestSlug(t *testing.T) {
	tests := []struct {
		name, in, want string
	}{
		{"simple", "Hello World", "hello-world"},
		{"extra spaces", "  Go   Patterns ", "go-patterns"},
		{"punctuation", "Rust, Go & Python!", "rust-go-python"},
		{"empty", "", ""},
	}
	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			t.Parallel() // cases are independent, so they can run concurrently
			if got := Slug(tc.in); got != tc.want {
				t.Errorf("Slug(%q) = %q, want %q", tc.in, got, tc.want)
			}
		})
	}
}
```

The function under test, and the same table run from `main` so you can see it work here:

```go
package main

import (
	"fmt"
	"strings"
	"unicode"
)

func Slug(s string) string {
	var b strings.Builder
	dash := false
	for _, r := range strings.ToLower(s) {
		switch {
		case unicode.IsLetter(r) || unicode.IsDigit(r):
			if dash && b.Len() > 0 {
				b.WriteByte('-')
			}
			b.WriteRune(r)
			dash = false
		default:
			dash = true
		}
	}
	return b.String()
}

func main() {
	tests := []struct{ name, in, want string }{
		{"simple", "Hello World", "hello-world"},
		{"extra spaces", "  Go   Patterns ", "go-patterns"},
		{"punctuation", "Rust, Go & Python!", "rust-go-python"},
		{"empty", "", ""},
	}
	for _, tc := range tests {
		got := Slug(tc.in)
		fmt.Printf("%-13s %-5v %q\n", tc.name, got == tc.want, got)
	}
	// simple        true  "hello-world"
	// extra spaces  true  "go-patterns"
	// punctuation   true  "rust-go-python"
	// empty         true  ""
}
```

## Graceful shutdown

**The problem.** When a service is redeployed it receives `SIGTERM`. Exiting immediately cuts off requests that are halfway through: half-written responses, lost work, errors for users.

**The pattern.** Run the server in a goroutine, wait for a signal (`signal.NotifyContext`), then call `server.Shutdown(ctx)` with a deadline. `Shutdown` stops accepting new connections and waits for in-flight requests to finish, up to the deadline. Then close everything else (database pools, queues) in reverse order of creation. The demo below triggers the shutdown itself instead of waiting for a real signal.

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"io"
	"net"
	"net/http"
	"time"
)

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("/slow", func(w http.ResponseWriter, r *http.Request) {
		time.Sleep(200 * time.Millisecond) // a request that's in flight during shutdown
		fmt.Fprint(w, "finished")
	})
	srv := &http.Server{Handler: mux, ReadHeaderTimeout: 5 * time.Second}
	ln, _ := net.Listen("tcp", "127.0.0.1:0")

	serveErr := make(chan error, 1)
	go func() { serveErr <- srv.Serve(ln) }()

	// In production: ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	ctx, stop := context.WithCancel(context.Background())

	got := make(chan string, 1)
	go func() {
		resp, err := http.Get("http://" + ln.Addr().String() + "/slow")
		if err != nil {
			got <- "error: " + err.Error()
			return
		}
		body, _ := io.ReadAll(resp.Body)
		resp.Body.Close()
		got <- string(body)
	}()
	time.Sleep(50 * time.Millisecond)
	stop() // "SIGTERM arrives" while /slow is running

	<-ctx.Done()
	fmt.Println("shutting down")
	shutdownCtx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()
	if err := srv.Shutdown(shutdownCtx); err != nil { // waits for /slow
		fmt.Println("forced shutdown:", err)
	}
	fmt.Println("in-flight request got:", <-got)
	err := <-serveErr
	fmt.Println("serve returned ErrServerClosed:", errors.Is(err, http.ErrServerClosed))
	// shutting down
	// in-flight request got: finished
	// serve returned ErrServerClosed: true
}
```

Kubernetes sends `SIGTERM` and waits 30 seconds by default before killing the pod, so keep the shutdown deadline below that.

## Mistakes that bite

- **Interfaces defined by the implementer "just in case".** An interface with one implementation and no consumer adds indirection and nothing else. Define interfaces where they're consumed, when you actually need a second implementation (often a test fake).
- **Middleware that forgets to call `next`, or calls it twice.** Forgetting means the request silently gets an empty 200; calling twice writes two responses. Return right after writing an error.
- **Unbounded `go` statements in loops.** One goroutine per item is fine for 100 items and a disaster for 10 million. Use `errgroup.SetLimit` or a fixed pool.
- **Pipelines without cancellation.** A stage that does a bare `out <- v` blocks forever once the consumer stops reading. Always `select` on `ctx.Done()` next to the send.
- **Storing contexts in structs.** A `context.Context` belongs to one call. Pass it as the first parameter of each function, not as a field set once.
- **`sync.Once` with a function that can fail.** If the initialisation fails, `Once` still considers it done and never retries. Use `sync.OnceValues` and handle the error, or a mutex with your own retry logic.
- **`os.Exit` or `log.Fatal` in library code.** They skip deferred calls and graceful shutdown. Return errors up to `main` and decide there.
- **No deadline on `Shutdown`.** `srv.Shutdown(context.Background())` can wait forever for a stuck connection. Always give it a timeout.

## Check yourself

<details class="check">
<summary>A new option WithTLS(cert) needs to be added to NewServer. Which existing callers have to change?</summary>
<p>None. Functional options are variadic: existing calls keep passing the options they already use, and only callers that want TLS add WithTLS.</p>
</details>

<details class="check">
<summary>In the middleware example, why does the log line for the panicking request show 500 rather than nothing?</summary>
<p>Logging wraps Recover. The panic is caught inside Recover, which writes a 500, and control returns normally to Logging, whose status recorder saw that 500.</p>
</details>

<details class="check">
<summary>Item 13 fails in fetchAll. What happens to the fetches still running at that moment?</summary>
<p>errgroup cancels the shared context when the first error is returned. The other fetches see ctx.Done() in their select and return early, and Wait returns the first error.</p>
</details>

<details class="check">
<summary>What does srv.Shutdown do that srv.Close does not?</summary>
<p>Shutdown stops accepting new connections and waits for active requests to finish (until its context expires). Close closes all connections immediately, cutting off requests in progress.</p>
</details>
