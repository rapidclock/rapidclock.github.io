---
title: Pydantic
description: Validating data at the edges of a Python program with Pydantic. Models from type hints, coercion and strictness, constraints and custom validators, readable errors, tagged unions, and serialising back to JSON.
permalink: /languages/frameworks/python/pydantic/
level: Intermediate
time: 25 min
prereqs:
  - /languages/file-formats/
next:
  - /languages/frameworks/python/fastapi/
requires:
  python: [pydantic]
---

## What it's for

Data that comes into a program from outside (an HTTP request body, a JSON file, environment variables, a message from a queue) can be anything: missing fields, wrong types, numbers as strings, extra keys, values out of range. Pydantic lets you describe what valid data looks like as a Python class with type hints, and then checks and converts incoming data against it in one call. You get back a typed object you can trust, or an error that lists **every** problem with its location.

It's the validation layer behind FastAPI, and it's widely used for configuration, data pipelines and anywhere a program reads data it didn't create. The core is written in Rust, so it's fast enough to validate every request.

## The mental model

**A model is a class whose fields are type hints.** `class Signup(BaseModel): age: int` says "age must be an integer". Nested models, `list[str]`, `Optional[...]`, `Literal[...]`, dates and enums all work the way their type hints read.

**Validation happens when you build the object.** `Signup.model_validate(data)` (or `Signup(**data)`, or `model_validate_json(bytes)`) checks everything and either returns a fully valid instance or raises `ValidationError`. There's no half-valid object.

**By default it converts sensible inputs.** In the default "lax" mode, `"36"` becomes `36` for an `int` field and `"2026-03-10"` becomes a `date`. That's convenient for form data and query strings. When you want exact types, use `strict=True` on a field or the model.

**Rules go in `Field` and validators.** `Field(ge=13)`, `min_length`, `max_length` and `pattern` cover common limits. A `@field_validator` runs your own code on one field (normalise, reject); a `@model_validator(mode="after")` sees the whole object for rules that involve several fields.

**Going back out is `model_dump`.** `model_dump()` gives a dict, `model_dump_json()` gives a JSON string, with options to exclude fields, use aliases or drop unset values.

## A complete example

A sign-up payload with a nested address, a booking with a rule across two fields, and a list of payment events where a `kind` field decides which model applies.

```python
from datetime import date
from typing import Annotated, Literal, Union

from pydantic import (BaseModel, ConfigDict, Field, TypeAdapter, ValidationError,
                      field_validator, model_validator)


class Address(BaseModel):
    city: str = Field(min_length=1)
    country: str = Field(pattern=r"^[A-Z]{2}$")  # ISO code, like "GB"


class Signup(BaseModel):
    # Reject keys we don't expect instead of silently ignoring them, and
    # strip whitespace before length limits are checked.
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    username: str = Field(min_length=3, max_length=20)
    email: str
    age: int = Field(ge=13)
    address: Address
    tags: list[str] = []

    @field_validator("username", "email")
    @classmethod
    def lowercase(cls, value: str) -> str:
        return value.lower()

    @field_validator("email")
    @classmethod
    def looks_like_email(cls, value: str) -> str:
        if "@" not in value or value.startswith("@"):
            raise ValueError("not an email address")
        return value


class Booking(BaseModel):
    start: date
    end: date

    @model_validator(mode="after")
    def end_after_start(self) -> "Booking":
        if self.end <= self.start:
            raise ValueError("end must be after start")
        return self


# A tagged union: the "kind" field decides which model is used.
class Paid(BaseModel):
    kind: Literal["paid"]
    amount_cents: int = Field(gt=0)


class Refunded(BaseModel):
    kind: Literal["refunded"]
    reason: str


Event = Annotated[Union[Paid, Refunded], Field(discriminator="kind")]


def show_errors(err: ValidationError) -> None:
    for e in err.errors():
        where = ".".join(str(part) for part in e["loc"]) or "(model)"
        print(f"  {where}: {e['msg']}")


if __name__ == "__main__":
    raw = {
        "username": "  Ada_L ",
        "email": "ADA@example.com",
        "age": "36",                      # a string, coerced to int
        "address": {"city": "London", "country": "GB"},
    }
    user = Signup.model_validate(raw)
    print(repr(user.username), user.age, type(user.age).__name__, user.address.city)
    print(user.model_dump(exclude={"tags"}))

    bad = {
        "username": "al",
        "email": "nobody",
        "age": 9,
        "address": {"city": "", "country": "gb"},
        "is_admin": True,
    }
    try:
        Signup.model_validate(bad)
    except ValidationError as err:
        print(f"{err.error_count()} problems:")
        show_errors(err)

    try:
        Booking(start="2026-03-10", end="2026-03-09")
    except ValidationError as err:
        print("booking:")
        show_errors(err)

    # Parse a JSON array of events straight from bytes.
    events = TypeAdapter(list[Event]).validate_json(
        b'[{"kind": "paid", "amount_cents": 1999},'
        b' {"kind": "refunded", "reason": "damaged"}]'
    )
    for ev in events:
        print(type(ev).__name__, ev.model_dump_json())
# 'ada_l' 36 int London
# {'username': 'ada_l', 'email': 'ada@example.com', 'age': 36, 'address': {'city': 'London', 'country': 'GB'}}
# 6 problems:
#   username: String should have at least 3 characters
#   email: Value error, not an email address
#   age: Input should be greater than or equal to 13
#   address.city: String should have at least 1 character
#   address.country: String should match pattern '^[A-Z]{2}$'
#   is_admin: Extra inputs are not permitted
# booking:
#   (model): Value error, end must be after start
# Paid {"kind":"paid","amount_cents":1999}
# Refunded {"kind":"refunded","reason":"damaged"}
```

Notice what the bad payload produced: six problems in one error, each with a path (`address.country`) and a message. That's what you want to send back to an API client, so they can fix everything at once instead of one field per attempt. `extra="forbid"` caught `is_admin`, a key that a default model would have silently ignored. Silently ignoring it is usually fine, but here it might be someone probing for a mass-assignment bug, and a typo like `emial` would otherwise go unnoticed.

The good payload shows the other side: `"36"` arrived as a string and came out as the integer 36, and the username was stripped and lowercased before anything else saw it.

## Mistakes that bite

- **Validating too late.** Pydantic pays off at the boundary: parse once where data enters, then pass the model around. Passing raw dicts deeper and validating "when needed" brings back every `KeyError` you were trying to avoid.
- **Constraints checked before your cleanup.** Field limits run on the value before an ordinary (after) `field_validator` changes it, so `"  a "` passes `min_length=3` and is then stripped to `"a"`. Strip with `str_strip_whitespace=True` (as the example does) or use `mode="before"` validators.
- **Mutable defaults are safe here.** Unlike plain classes, `tags: list[str] = []` gives each instance its own list in Pydantic. Don't "fix" it with `None` checks everywhere.
- **Expecting strictness you didn't ask for.** Lax mode turns `"1"` into `1` and `1` into `True` for a `bool`. If a field must arrive as a real integer or boolean, mark it `strict=True`.
- **Using Pydantic v1 examples.** Version 2 renamed most methods: `parse_obj` is `model_validate`, `.dict()` is `model_dump()`, `@validator` is `@field_validator`, and `class Config` is `model_config = ConfigDict(...)`. Old blog posts still show v1.
- **Leaking secrets in errors and dumps.** Validation errors include the input value, and `model_dump` includes every field. Use `SecretStr` for passwords and tokens, and `exclude=` when logging.
- **Validating your own trusted objects.** Re-validating data you just built yourself is wasted work. For internal values, use `model_construct` (no validation) or plain dataclasses.

## When to use it

Use Pydantic at the edges of a program: API request and response bodies, configuration (with the `pydantic-settings` package for environment variables), messages read from queues, rows from a CSV you don't control, and the JSON an LLM or third-party API returns. It also generates JSON Schema from your models (`Signup.model_json_schema()`), which keeps documentation and validation in sync.

Inside the program, where data is already valid, plain `dataclasses` or ordinary classes are lighter and just as clear.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `dataclasses` | Internal data you create yourself; no validation needed |
| attrs + cattrs | You want classes and conversion as separate, configurable pieces |
| msgspec | Very fast JSON or MessagePack decoding into typed structs, with stricter rules |
| marshmallow | Schemas defined separately from your classes, common in older Flask code |
| JSON Schema (`jsonschema`) | The schema is shared with other languages and lives as a JSON document |

## Check yourself

<details class="check">
<summary>The example payload sends "age": "36". Why does it validate, and how would you reject it?</summary>
<p>Pydantic's default lax mode converts a numeric string to an int. Declare the field with Field(strict=True), or set strict=True in model_config, to require a real integer.</p>
</details>

<details class="check">
<summary>Why does the booking rule use a model_validator instead of a field_validator?</summary>
<p>The rule compares two fields, start and end. A field validator only sees its own field; an after-mode model validator runs once all fields are valid and sees the whole object.</p>
</details>

<details class="check">
<summary>What does Field(discriminator="kind") buy you in the events list?</summary>
<p>Pydantic reads kind first and validates against exactly one model, Paid or Refunded. Errors then point at that model's fields, instead of a confusing list of failures from trying every model in the union.</p>
</details>
