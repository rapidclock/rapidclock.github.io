---
title: FastAPI
description: Building HTTP APIs in Python with FastAPI. Routes from type hints, request validation with Pydantic, response models that hide fields, dependencies for shared resources and auth, lifespan setup, and testing with TestClient.
permalink: /languages/frameworks/python/fastapi/
level: Intermediate
time: 30 min
prereqs:
  - /languages/frameworks/python/pydantic/
  - /languages/general/async-io/
next:
  - /languages/frameworks/python/sqlalchemy/
  - /languages/frameworks/python/testing-mocking/
requires:
  python: [fastapi, httpx]
---

## What it's for

FastAPI is a framework for building JSON APIs in Python. You write ordinary functions with type hints, and FastAPI reads those hints to work out where each value comes from (the path, the query string, a header, the JSON body), validates it with [Pydantic](/languages/frameworks/python/pydantic/), converts it to the right type, and turns your return value into JSON. Invalid requests get a detailed `422` response before your code runs. As a bonus, the same hints produce interactive OpenAPI documentation at `/docs`.

It supports both plain functions and `async def` handlers, so it fits services that call databases and other APIs concurrently. It's run by an ASGI server such as Uvicorn: `uvicorn app:app --reload`.

## The mental model

**A route is a decorated function.** `@app.get("/users/{user_id}")` on `def get_user(user_id: int)` means: for `GET /users/42`, call `get_user(user_id=42)`. A `"abc"` in that position never reaches your code; FastAPI answers 422.

**Parameters say where they come from by their type.** A name that's in the path is a path parameter. A simple type (`int`, `str`, `bool`) not in the path is a query parameter (`?limit=5`). A Pydantic model is the JSON body. `Header()`, `Cookie()` and `Query()` make the source explicit and add rules.

**The response model is a filter.** `response_model=UserOut` validates what you return and keeps only `UserOut`'s fields. Return a database row with a password hash in it and the hash is dropped. This is the main defence against leaking fields.

**Dependencies are functions FastAPI calls for you.** `store: Annotated[UserStore, Depends(get_store)]` means "call `get_store()` and pass me the result". Dependencies can depend on other dependencies, raise `HTTPException` to stop a request (that's how auth works), and be swapped in tests with `app.dependency_overrides`.

**Errors are exceptions.** `raise HTTPException(404, "no such user")` ends the request with that status and `{"detail": "no such user"}`.

**Lifespan holds startup and shutdown.** Code before `yield` in the lifespan function runs once when the app starts (open a database pool, load a model), code after runs at shutdown.

## A complete example

A small users API: a public health check, a protected `POST /users`, lookup and listing, a store created at startup and reached through a dependency, and an API-key check as a dependency. It's exercised with `TestClient`, which calls the app in-process, so no server or network is needed.

```python
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field, field_validator


# Request and response shapes. The response model has no password field,
# so it can never leak, whatever the handler returns.
class UserIn(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: str
    password: str = Field(min_length=8)

    @field_validator("email")
    @classmethod
    def looks_like_email(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("not an email address")
        return value.lower()


class UserOut(BaseModel):
    id: int
    name: str
    email: str


class UserStore:
    """Stands in for a database. Real code would hold a connection pool."""

    def __init__(self) -> None:
        self.rows: dict[int, dict] = {}

    def add(self, user: UserIn) -> dict:
        row = {"id": len(self.rows) + 1, **user.model_dump(), "password": "hashed!"}
        self.rows[row["id"]] = row
        return row


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.store = UserStore()  # startup: open pools, load config
    yield
    app.state.store = None         # shutdown: close them


app = FastAPI(lifespan=lifespan)


# Dependencies: FastAPI calls these and passes the results to handlers.
def get_store() -> UserStore:
    return app.state.store


def require_api_key(x_api_key: Annotated[str | None, Header()] = None) -> str:
    if x_api_key != "secret":
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "missing or bad API key")
    return x_api_key


Store = Annotated[UserStore, Depends(get_store)]


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.post("/users", response_model=UserOut, status_code=201,
          dependencies=[Depends(require_api_key)])
def create_user(user: UserIn, store: Store):
    if any(r["email"] == user.email for r in store.rows.values()):
        raise HTTPException(status.HTTP_409_CONFLICT, "email already registered")
    return store.add(user)  # includes "password"; response_model drops it


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int, store: Store):
    if user_id not in store.rows:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "no such user")
    return store.rows[user_id]


@app.get("/users", response_model=list[UserOut])
def list_users(store: Store, limit: int = 10, offset: int = 0):
    rows = sorted(store.rows.values(), key=lambda r: r["id"])
    return rows[offset:offset + limit]


def show(resp) -> None:
    body = resp.json()
    if resp.status_code != 422:
        print(resp.status_code, body)
        return
    print(422, "validation failed:")  # one line per problem
    for err in body["detail"]:
        print("   ", ".".join(map(str, err["loc"])), "-", err["msg"])


if __name__ == "__main__":
    key = {"X-API-Key": "secret"}
    ada = {"name": "Ada", "email": "ada@example.com", "password": "correct horse"}
    with TestClient(app) as client:  # "with" runs the lifespan
        show(client.get("/health"))
        show(client.post("/users", json=ada, headers=key))
        show(client.post("/users", json=ada, headers=key))
        show(client.post("/users", json=ada))
        show(client.post("/users", json={"name": "A", "email": "nope", "password": "x"},
                         headers=key))
        show(client.get("/users/1"))
        show(client.get("/users/abc"))
        show(client.get("/users/99"))
        show(client.get("/users", params={"limit": 5}))

    # In tests, swap a dependency without touching the handlers.
    class FakeStore(UserStore):
        def __init__(self) -> None:
            super().__init__()
            self.rows = {7: {"id": 7, "name": "Test", "email": "t@example.com"}}

    app.dependency_overrides[get_store] = FakeStore
    with TestClient(app) as client:
        show(client.get("/users/7"))
    app.dependency_overrides.clear()
# 200 {'ok': True}
# 201 {'id': 1, 'name': 'Ada', 'email': 'ada@example.com'}
# 409 {'detail': 'email already registered'}
# 401 {'detail': 'missing or bad API key'}
# 422 validation failed:
#     body.name - String should have at least 2 characters
#     body.email - Value error, not an email address
#     body.password - String should have at least 8 characters
# 200 {'id': 1, 'name': 'Ada', 'email': 'ada@example.com'}
# 422 validation failed:
#     path.user_id - Input should be a valid integer, unable to parse string as an integer
# 404 {'detail': 'no such user'}
# 200 [{'id': 1, 'name': 'Ada', 'email': 'ada@example.com'}]
# 200 {'id': 7, 'name': 'Test', 'email': 't@example.com'}
```

Follow the first `POST`. FastAPI ran `require_api_key` (from the route's `dependencies`), validated the JSON body into a `UserIn`, called `get_store()`, and only then called `create_user`. The handler returned a dict **with** the password field; `response_model=UserOut` stripped it, so the client saw only `id`, `name` and `email`.

The two `422` responses came from FastAPI, not from any handler: one from the body model's rules (with all three problems listed), one because `"abc"` isn't an integer. The last request shows the testing pattern: override the `get_store` dependency with a fake and the handlers use it without any change.

## Mistakes that bite

- **Blocking calls inside `async def`.** An `async def` handler runs on the event loop. Calling `requests.get`, `time.sleep` or a synchronous database driver inside it freezes **every** request on that worker. Either use async libraries (`httpx.AsyncClient`, an async driver) or write the handler as plain `def`, which FastAPI runs in a thread pool.
- **Returning database objects without a response model.** Without `response_model` (or a return type hint), whatever you return is serialised, including password hashes and internal fields. Always declare what goes out.
- **Global clients created at import time.** A database pool or HTTP client created at module level is shared across tests, can't be closed cleanly and breaks with multiple workers. Create it in the lifespan and reach it through a dependency.
- **Forgetting `with TestClient(app)`.** Without the `with`, the lifespan doesn't run, and anything it sets up (like `app.state.store` here) is missing.
- **Confusing query and body parameters.** A `list[str]` or a plain `dict` parameter isn't automatically the body. Use a Pydantic model for bodies, and `Query()` for lists in the query string.
- **Doing slow work in the request.** `BackgroundTasks` runs after the response but in the same process; if the process restarts, the work is lost. Send emails, reports and long jobs to a real queue (Celery, RQ, Arq).
- **One worker in production.** `uvicorn app:app` runs one process. Run several workers (`--workers 4`, or Gunicorn with Uvicorn workers) and put the app behind a reverse proxy.

## When to use it

Choose FastAPI for JSON APIs and microservices in Python, especially when you want validation and documentation generated from the same type hints, or when handlers mostly wait on databases and other services (async helps there). It's a natural fit for serving machine-learning models, internal APIs, and backends for single-page or mobile apps.

For server-rendered websites with forms, an admin interface, and user accounts out of the box, Django is the stronger choice.

## Alternatives

| Option | Choose it when |
| --- | --- |
| Django (+ Django REST Framework) | A full web application with ORM, admin, auth and templates included |
| Flask | Small sync apps, or you want to pick every extension yourself |
| Litestar | A FastAPI-like design with more built in (DTOs, channels, stricter structure) |
| Starlette | You want the ASGI toolkit FastAPI is built on, without the validation layer |
| [Gin](/languages/frameworks/go/gin/) or [axum](/languages/frameworks/rust/tower-axum/) | Throughput, memory use or deployment as a single binary matter more than Python's ecosystem |

## Check yourself

<details class="check">
<summary>create_user returns a dict that includes the password. Why doesn't the client see it?</summary>
<p>The route declares response_model=UserOut. FastAPI validates the return value against UserOut and serialises only its fields, so password is dropped.</p>
</details>

<details class="check">
<summary>GET /users/abc returns 422. Which line of your code ran?</summary>
<p>None. user_id is declared as int, so FastAPI rejects "abc" while parsing the request and never calls get_user.</p>
</details>

<details class="check">
<summary>An async def handler calls requests.get on a slow API. What happens to other requests?</summary>
<p>They stall. requests.get blocks the event loop thread, so no other coroutine on that worker can run until it returns. Use httpx.AsyncClient with await, or make the handler a plain def so it runs in the thread pool.</p>
</details>
