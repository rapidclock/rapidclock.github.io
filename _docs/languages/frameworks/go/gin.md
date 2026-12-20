---
title: Gin
description: Building HTTP APIs in Go with Gin. Routing and groups, binding and validating JSON, middleware, consistent error responses, and testing handlers with httptest.
permalink: /languages/frameworks/go/gin/
level: Intermediate
time: 25 min
prereqs:
  - /languages/http-client/
next:
  - /languages/frameworks/go/echo/
  - /languages/frameworks/go/gorm/
requires:
  go: [github.com/gin-gonic/gin]
---

## What it's for

Go's standard `net/http` can serve an API on its own, and since Go 1.22 its router even understands methods and path parameters. Gin adds the conveniences you'd otherwise write yourself: route groups that share middleware, binding a JSON body into a struct **with validation rules**, helpers for responses, and a large collection of ready-made middleware (CORS, gzip, auth, rate limiting). It's the most widely used Go web framework, and it stays close enough to `net/http` that everything you know about Go HTTP still applies.

## The mental model

**An engine holds routes and middleware.** `gin.New()` creates one; `r.GET("/users/:id", handler)` adds a route. The engine is an ordinary `http.Handler`, so `http.ListenAndServe(":8080", r)` or `r.Run(":8080")` serves it, and `httptest` can test it.

**Every handler gets a `*gin.Context`.** It wraps the request and the response writer and adds helpers: `c.Param("id")` for path parameters, `c.Query("q")` for the query string, `c.ShouldBindJSON(&v)` to decode and validate the body, `c.JSON(status, value)` to reply.

**Middleware is a handler that calls `c.Next()`.** Code before `c.Next()` runs on the way in, code after runs on the way out. Calling `c.AbortWithStatusJSON(...)` instead stops the chain: later middleware and the handler never run. That's how authentication works.

**Groups share a prefix and middleware.** `api := r.Group("/api", requireKey)` makes every route registered on `api` start with `/api` and pass through `requireKey` first.

**Validation lives in struct tags.** Gin uses the `validator` package: `binding:"required,min=2,max=50"` on a field means `ShouldBindJSON` fails unless the rule holds. Your handler only ever sees valid data.

## A complete example

A users API with a public health check, an authenticated group, body validation, and a consistent error format. The `main` function exercises it through `httptest`, which is how you'd test it too: no port, no network.

```go
package main

import (
	"fmt"
	"io"
	"net/http"
	"net/http/httptest"
	"strconv"
	"strings"
	"sync"

	"github.com/gin-gonic/gin"
)

type User struct {
	ID    int    `json:"id"`
	Name  string `json:"name"`
	Email string `json:"email"`
}

// The shape of a create request, with validation rules in the tags.
type NewUser struct {
	Name  string `json:"name" binding:"required,min=2,max=50"`
	Email string `json:"email" binding:"required,email"`
}

// Store is shared by all requests, which run concurrently: it needs a lock.
type Store struct {
	mu     sync.Mutex
	nextID int
	users  map[int]User
}

func (s *Store) create(in NewUser) User {
	s.mu.Lock()
	defer s.mu.Unlock()
	s.nextID++
	u := User{ID: s.nextID, Name: in.Name, Email: in.Email}
	s.users[u.ID] = u
	return u
}

func (s *Store) get(id int) (User, bool) {
	s.mu.Lock()
	defer s.mu.Unlock()
	u, ok := s.users[id]
	return u, ok
}

// fail sends every error in the same shape, so clients can rely on it.
func fail(c *gin.Context, status int, msg string) {
	c.AbortWithStatusJSON(status, gin.H{"error": msg})
}

func requireAPIKey(c *gin.Context) {
	if c.GetHeader("X-API-Key") != "s3cret" {
		fail(c, http.StatusUnauthorized, "missing or bad API key")
		return // the handler never runs
	}
	c.Next()
}

func newRouter(store *Store) *gin.Engine {
	r := gin.New()        // no default logger, to keep the demo output clean
	r.Use(gin.Recovery()) // a panic becomes a 500 instead of killing the server

	r.GET("/health", func(c *gin.Context) { c.JSON(http.StatusOK, gin.H{"ok": true}) })

	api := r.Group("/api", requireAPIKey)
	api.POST("/users", func(c *gin.Context) {
		var in NewUser
		if err := c.ShouldBindJSON(&in); err != nil {
			fail(c, http.StatusBadRequest, "invalid user: name (2-50 chars) and a valid email are required")
			return
		}
		c.JSON(http.StatusCreated, store.create(in))
	})
	api.GET("/users/:id", func(c *gin.Context) {
		id, err := strconv.Atoi(c.Param("id"))
		if err != nil {
			fail(c, http.StatusBadRequest, "id must be a number")
			return
		}
		u, ok := store.get(id)
		if !ok {
			fail(c, http.StatusNotFound, "no such user")
			return
		}
		c.JSON(http.StatusOK, u)
	})
	return r
}

// call sends one request through the router and returns "status body".
func call(r http.Handler, method, path, key, body string) string {
	req := httptest.NewRequest(method, path, strings.NewReader(body))
	req.Header.Set("Content-Type", "application/json")
	if key != "" {
		req.Header.Set("X-API-Key", key)
	}
	rec := httptest.NewRecorder()
	r.ServeHTTP(rec, req)
	out, _ := io.ReadAll(rec.Body)
	return fmt.Sprintf("%d %s", rec.Code, out)
}

func main() {
	gin.SetMode(gin.ReleaseMode) // silences Gin's debug-mode startup messages
	r := newRouter(&Store{users: map[int]User{}})

	fmt.Println(call(r, "GET", "/health", "", ""))
	fmt.Println(call(r, "POST", "/api/users", "s3cret", `{"name": "Ada", "email": "ada@example.com"}`))
	fmt.Println(call(r, "GET", "/api/users/1", "s3cret", ""))
	fmt.Println(call(r, "GET", "/api/users/7", "s3cret", ""))
	fmt.Println(call(r, "POST", "/api/users", "s3cret", `{"name": "A", "email": "not-an-email"}`))
	fmt.Println(call(r, "GET", "/api/users/1", "", ""))

	// To serve it for real: r.Run("127.0.0.1:8080")
}

// 200 {"ok":true}
// 201 {"id":1,"name":"Ada","email":"ada@example.com"}
// 200 {"id":1,"name":"Ada","email":"ada@example.com"}
// 404 {"error":"no such user"}
// 400 {"error":"invalid user: name (2-50 chars) and a valid email are required"}
// 401 {"error":"missing or bad API key"}
```

The two lines doing the most work are `ShouldBindJSON`, which decodes **and** checks the validation tags in one step, and `AbortWithStatusJSON` in the middleware, which stops an unauthenticated request before it reaches any handler in the group.

## Mistakes that bite

- **`Bind` instead of `ShouldBind`.** `c.BindJSON` writes a 400 response itself when binding fails, and you can't change its format afterwards (you'll see "headers were already written" warnings). Use `ShouldBindJSON` and send your own error.
- **Forgetting `return` after an error response.** `c.JSON` doesn't stop the handler. Without a `return`, the handler carries on and may write a second response.
- **`c.Next()` vs `c.Abort()` in middleware.** Calling neither lets the chain continue anyway once your middleware returns. To block a request you must call `Abort` (or `AbortWithStatusJSON`).
- **Using `*gin.Context` after the handler returns.** Gin reuses context objects between requests. If you start a goroutine, pass it `c.Copy()` or the values it needs, never `c` itself.
- **Shared state without a lock.** Handlers run concurrently, one goroutine per request. Maps and counters shared between them need a mutex, or the race detector (`go test -race`) will find you.
- **Leaving debug mode on.** Debug mode prints route tables and warnings, and `gin.Default()` adds a logger. In production, set `GIN_MODE=release` and choose your logging middleware deliberately.
- **No server timeouts.** `r.Run()` uses an `http.Server` without timeouts. For a public service, create your own `http.Server{Handler: r, ReadHeaderTimeout: ..., ReadTimeout: ..., WriteTimeout: ...}`.

## When to use it

Use Gin for JSON APIs and backend services in Go when you want binding with validation, route groups with middleware, and a large ecosystem of middleware without assembling it yourself. It's a safe, popular default for teams, and its handlers are easy to test with `httptest`.

If your API is small, the standard library's `http.ServeMux` (with Go 1.22's `GET /users/{id}` patterns) plus a few helper functions may be all you need, with no dependency at all.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `net/http` (Go 1.22+ `ServeMux`) | Small services, libraries, or when you want zero dependencies |
| [Echo](/languages/frameworks/go/echo/) | Similar feature set, handlers that return errors, centralised error handling |
| `chi` | You want a lightweight router that sticks to standard `http.Handler` signatures |
| Fiber | Maximum throughput with an Express-like API (built on `fasthttp`, not `net/http`) |
| gRPC (`grpc-go`) or Connect | Service-to-service APIs with a schema and generated clients |

## Check yourself

<details class="check">
<summary>A request without an API key hits /api/users. Which code runs?</summary>
<p>The group's requireAPIKey middleware runs, calls AbortWithStatusJSON with 401, and returns. Abort stops the chain, so the POST handler never runs.</p>
</details>

<details class="check">
<summary>Why does the handler use ShouldBindJSON rather than BindJSON?</summary>
<p>ShouldBindJSON only returns the error, leaving the response to you, so every error can use the same JSON format. BindJSON writes its own 400 response immediately.</p>
</details>

<details class="check">
<summary>A handler starts a goroutine that logs c.Param("id") a second later. What can go wrong?</summary>
<p>By then Gin may have reused that Context for a different request, so the goroutine can read another request's data. Copy what you need first, or pass c.Copy().</p>
</details>
