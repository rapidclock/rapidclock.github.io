---
title: Echo
description: Building HTTP APIs in Go with Echo. Handlers that return errors, one central error handler, binding and validation, middleware and groups, and testing with httptest.
permalink: /languages/frameworks/go/echo/
level: Intermediate
time: 20 min
prereqs:
  - /languages/frameworks/go/gin/
next:
  - /languages/frameworks/go/gorm/
requires:
  go: [github.com/labstack/echo/v4]
---

## What it's for

Echo is a Go web framework in the same space as [Gin](/languages/frameworks/go/gin/): routing with path parameters, groups, middleware, binding request data into structs, and helpers for responses. Its defining design choice is that **handlers return an `error`**. Instead of writing an error response in every handler, you return the error, and one central error handler turns every error into a response the same way. If you find yourself writing the same "send JSON error and return" lines over and over, that design is the appeal.

## The mental model

**A handler is `func(c echo.Context) error`.** Return `nil` after writing a response, or return an error and let Echo deal with it. `echo.NewHTTPError(404, "no such user")` is an error that carries a status code.

**One error handler for the whole app.** `e.HTTPErrorHandler` receives every error a handler returns. The default one writes `{"message": ...}` with the error's status (or 500 for plain errors). Replace it to control the format and to hide internal details.

**Middleware wraps handlers.** A middleware is `func(next echo.HandlerFunc) echo.HandlerFunc`: it returns a new handler that does something, then calls `next(c)` (or doesn't). `e.Use(...)` applies to everything; `e.Group("/api", mw)` applies to one prefix.

**Binding, then validation.** `c.Bind(&v)` fills a struct from the path, query and body (JSON, form or XML, based on the content type). Echo has no built-in validator; you plug one in with `e.Validator` and call `c.Validate(&v)`, or check fields yourself.

## A complete example

The same small users API as on the Gin page, written the Echo way: handlers return errors, a custom error handler formats all of them, validation is plugged in through `e.Validator`, and an API-key middleware protects a group.

```go
package main

import (
	"errors"
	"fmt"
	"io"
	"net/http"
	"net/http/httptest"
	"strconv"
	"strings"
	"sync"

	"github.com/labstack/echo/v4"
)

type User struct {
	ID    int    `json:"id"`
	Name  string `json:"name"`
	Email string `json:"email"`
}

type NewUser struct {
	Name  string `json:"name"`
	Email string `json:"email"`
}

// simpleValidator implements echo.Validator. Real projects usually plug in
// github.com/go-playground/validator here instead.
type simpleValidator struct{}

func (simpleValidator) Validate(i any) error {
	if u, ok := i.(*NewUser); ok {
		if n := len(strings.TrimSpace(u.Name)); n < 2 || n > 50 {
			return echo.NewHTTPError(http.StatusBadRequest, "name must be 2-50 characters")
		}
		if !strings.Contains(u.Email, "@") {
			return echo.NewHTTPError(http.StatusBadRequest, "email must be a valid address")
		}
	}
	return nil
}

type Store struct {
	mu     sync.Mutex
	nextID int
	users  map[int]User
}

func (s *Store) createUser(c echo.Context) error {
	var in NewUser
	if err := c.Bind(&in); err != nil {
		return echo.NewHTTPError(http.StatusBadRequest, "body must be JSON")
	}
	if err := c.Validate(&in); err != nil {
		return err // already an HTTPError with a 400
	}
	s.mu.Lock()
	s.nextID++
	u := User{ID: s.nextID, Name: in.Name, Email: in.Email}
	s.users[u.ID] = u
	s.mu.Unlock()
	return c.JSON(http.StatusCreated, u)
}

func (s *Store) getUser(c echo.Context) error {
	id, err := strconv.Atoi(c.Param("id"))
	if err != nil {
		return echo.NewHTTPError(http.StatusBadRequest, "id must be a number")
	}
	s.mu.Lock()
	u, ok := s.users[id]
	s.mu.Unlock()
	if !ok {
		return echo.NewHTTPError(http.StatusNotFound, "no such user")
	}
	return c.JSON(http.StatusOK, u)
}

func requireAPIKey(next echo.HandlerFunc) echo.HandlerFunc {
	return func(c echo.Context) error {
		if c.Request().Header.Get("X-API-Key") != "s3cret" {
			return echo.NewHTTPError(http.StatusUnauthorized, "missing or bad API key")
		}
		return next(c)
	}
}

// errorHandler turns every returned error into the same JSON shape.
func errorHandler(err error, c echo.Context) {
	status, msg := http.StatusInternalServerError, "internal error" // never leak details
	var he *echo.HTTPError
	if errors.As(err, &he) {
		status, msg = he.Code, fmt.Sprint(he.Message)
	}
	if !c.Response().Committed {
		c.JSON(status, map[string]string{"error": msg})
	}
}

func newServer(store *Store) *echo.Echo {
	e := echo.New()
	e.Validator = simpleValidator{}
	e.HTTPErrorHandler = errorHandler

	e.GET("/health", func(c echo.Context) error { return c.JSON(http.StatusOK, map[string]bool{"ok": true}) })
	e.GET("/boom", func(c echo.Context) error { return errors.New("database password is hunter2") })

	api := e.Group("/api", requireAPIKey)
	api.POST("/users", store.createUser)
	api.GET("/users/:id", store.getUser)
	return e
}

func call(h http.Handler, method, path, key, body string) string {
	req := httptest.NewRequest(method, path, strings.NewReader(body))
	req.Header.Set(echo.HeaderContentType, echo.MIMEApplicationJSON)
	if key != "" {
		req.Header.Set("X-API-Key", key)
	}
	rec := httptest.NewRecorder()
	h.ServeHTTP(rec, req)
	out, _ := io.ReadAll(rec.Body)
	return fmt.Sprintf("%d %s", rec.Code, strings.TrimSpace(string(out)))
}

func main() {
	e := newServer(&Store{users: map[int]User{}})

	fmt.Println(call(e, "GET", "/health", "", ""))
	fmt.Println(call(e, "POST", "/api/users", "s3cret", `{"name": "Ada", "email": "ada@example.com"}`))
	fmt.Println(call(e, "GET", "/api/users/1", "s3cret", ""))
	fmt.Println(call(e, "GET", "/api/users/7", "s3cret", ""))
	fmt.Println(call(e, "POST", "/api/users", "s3cret", `{"name": "A", "email": "ada@example.com"}`))
	fmt.Println(call(e, "GET", "/api/users/1", "", ""))
	fmt.Println(call(e, "GET", "/boom", "", ""))
	fmt.Println(call(e, "GET", "/nowhere", "", ""))

	// To serve it for real: e.Logger.Fatal(e.Start("127.0.0.1:8080"))
}

// 200 {"ok":true}
// 201 {"id":1,"name":"Ada","email":"ada@example.com"}
// 200 {"id":1,"name":"Ada","email":"ada@example.com"}
// 404 {"error":"no such user"}
// 400 {"error":"name must be 2-50 characters"}
// 401 {"error":"missing or bad API key"}
// 500 {"error":"internal error"}
// 404 {"error":"Not Found"}
```

Look at the `/boom` line. The handler returned an error containing a secret; the central error handler logged nothing and sent a generic 500, so the secret never reached the client. One handler enforces that for every route, including the 404 for an unknown path.

## Mistakes that bite

- **Writing a response and also returning an error.** If a handler calls `c.JSON(...)` and then returns a non-nil error, the error handler tries to write a second response. Return the error **instead of** writing, and check `c.Response().Committed` in custom error handlers.
- **Leaking internal errors.** The default error handler sends a plain error's message only in debug mode, but custom handlers often use `err.Error()` as the response body. Map known errors to messages; send a generic message for everything else and log the details.
- **Assuming `Bind` validates.** It only decodes. Without `e.Validator` and a `c.Validate` call, missing and malformed fields reach your handler as zero values.
- **Binding the path and body into one struct by accident.** `Bind` fills fields from path parameters, query parameters **and** the body. A client could set a field you meant to come only from the URL. Bind the body into a dedicated request struct.
- **Middleware order.** `e.Pre` runs before routing, `e.Use` after routing and before the handler. Middleware added with `e.Use` runs in the order added. Put recovery and request IDs first, authentication before the routes that need it.
- **No timeouts on the server.** `e.Start` serves with an `http.Server` that has no timeouts unless you set them on `e.Server` (`ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`).

## When to use it

Use Echo when you like handlers that return errors and want error formatting, logging and status mapping in one place. It suits JSON APIs and backends of any size, has good built-in middleware (CORS, gzip, rate limiting, JWT, request IDs), and is as easy to test with `httptest` as any `net/http` handler.

## Alternatives

| Option | Choose it when |
| --- | --- |
| [Gin](/languages/frameworks/go/gin/) | You want validation built in and the largest community and middleware ecosystem |
| `net/http` (Go 1.22+ `ServeMux`) | Small services or zero dependencies; write your own error helper |
| `chi` | A minimal router on standard `http.Handler`s, with middleware composition |
| `huma` | You want OpenAPI docs generated from your Go types, on top of any of these routers |

## Check yourself

<details class="check">
<summary>What happens when an Echo handler returns echo.NewHTTPError(404, "no such user")?</summary>
<p>Echo passes the error to e.HTTPErrorHandler, which writes the response. In the example's custom handler that's a 404 with {"error":"no such user"}.</p>
</details>

<details class="check">
<summary>A handler returns errors.New("connection refused to 10.0.0.5:5432"). What should the client see?</summary>
<p>A generic 500 such as {"error":"internal error"}. The details (internal hosts, SQL, file paths) belong in your logs, not in the response.</p>
</details>

<details class="check">
<summary>Does c.Bind check that required fields are present?</summary>
<p>No. Bind only decodes the request into the struct. Validation needs a validator registered on e.Validator and an explicit c.Validate call.</p>
</details>
