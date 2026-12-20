---
title: Testing with pytest and mocks
description: Writing Python tests that catch real bugs. pytest tests, fixtures and parametrize, checking exceptions, temporary files, and unittest.mock done right (autospec, side effects for retries, AsyncMock, and patching where a name is looked up).
permalink: /languages/frameworks/python/testing-mocking/
level: Intermediate
time: 30 min
prereqs:
  - /languages/functional-programming/
next:
  - /languages/frameworks/python/fastapi/
requires:
  python: [pytest]
---

## What it's for

Tests let you change code without fear: you make the change, run the suite, and know in seconds whether anything broke. **pytest** is the standard Python test runner. A test is a plain function whose name starts with `test_`, and a check is a plain `assert`; when one fails, pytest shows you the values on both sides. On top of that it gives you fixtures (reusable setup), parametrisation (one test, many inputs) and a large plugin ecosystem.

**`unittest.mock`** (in the standard library) supplies stand-ins for the parts of a system you can't or shouldn't use in a test: a payment provider, an email service, the clock, the network. A mock records how it was called and returns whatever you tell it to, so you can test your code's logic in isolation and make rare situations (a timeout on the second attempt) happen on demand.

## The mental model

**A test has three parts: arrange, act, assert.** Set up the inputs, call the code, check the result. If a test needs a paragraph of setup, the code under test probably needs a simpler interface.

**Fixtures are dependencies for tests.** A function decorated with `@pytest.fixture` builds something (a mock, a temporary database, a client). A test asks for it by naming it as a parameter. pytest has built-in fixtures too: `tmp_path` (a fresh directory), `monkeypatch` (temporary changes to attributes and environment variables), `capsys` (captured output).

**`parametrize` turns a table into tests.** `@pytest.mark.parametrize("country, expected", [...])` runs the test once per row and reports each row separately.

**A mock is an object that says yes to everything, unless you constrain it.** `Mock()` accepts any attribute and any call. `create_autospec(RealClass)` only accepts the methods and arguments the real class has, so a typo or a changed signature fails the test instead of silently passing.

**`return_value` and `side_effect` script the mock.** `return_value` is what a call returns. `side_effect` can be an exception to raise, a list of results to return (or raise) in order, or a function to call.

**The best seam is a parameter.** The easiest code to test takes its collaborators as arguments (`checkout(gateway, ..., sleep=time.sleep)`). Then a test passes a fake directly, and patching isn't needed at all.

## A complete example

The code under test is a small checkout module: a tax calculation, a `checkout` function that calls a payment gateway and retries timeouts with backoff, a config loader and an async notifier. The tests cover each with the matching pytest or mock feature. Running the file runs pytest on itself.

```python
import asyncio
import json
import time
from dataclasses import dataclass
from pathlib import Path
from unittest import mock

import pytest

# ---------------- The code under test ----------------


class PaymentError(Exception):
    pass


class PaymentGateway:
    """Talks to a real payment provider over the network."""

    def charge(self, customer_id: str, cents: int) -> str:
        raise RuntimeError("tests must never reach the real gateway")


@dataclass
class Receipt:
    charge_id: str
    cents: int
    attempts: int


def price_with_tax(cents: int, country: str) -> int:
    rates = {"GB": 20, "DE": 19, "US": 0}
    if country not in rates:
        raise ValueError(f"unknown country {country!r}")
    return cents + cents * rates[country] // 100


def checkout(gateway: PaymentGateway, customer_id: str, cents: int,
             retries: int = 3, sleep=time.sleep) -> Receipt:
    """Charge a customer, retrying temporary failures with backoff.
    The gateway and sleep are passed in, so tests can replace them."""
    for attempt in range(1, retries + 1):
        try:
            return Receipt(gateway.charge(customer_id, cents), cents, attempt)
        except TimeoutError:
            if attempt == retries:
                raise PaymentError(f"gave up after {retries} attempts")
            sleep(0.1 * 2 ** (attempt - 1))


def load_config(path: Path) -> dict:
    config = json.loads(path.read_text())
    config.setdefault("currency", "GBP")
    return config


async def notify(sender, user: str) -> bool:
    await sender.send(user, "Your order is confirmed")
    return True


# ---------------- The tests ----------------


@pytest.mark.parametrize("country, expected", [("GB", 1200), ("DE", 1190), ("US", 1000)])
def test_price_with_tax(country, expected):
    assert price_with_tax(1000, country) == expected


def test_unknown_country_is_rejected():
    with pytest.raises(ValueError, match="unknown country 'FR'"):
        price_with_tax(1000, "FR")


@pytest.fixture
def gateway():
    # spec= makes the mock reject methods the real class doesn't have.
    return mock.create_autospec(PaymentGateway, instance=True)


def test_checkout_charges_once(gateway):
    gateway.charge.return_value = "ch_1"
    receipt = checkout(gateway, "cus_9", 1200)
    assert receipt == Receipt("ch_1", 1200, 1)
    gateway.charge.assert_called_once_with("cus_9", 1200)


def test_checkout_retries_then_succeeds(gateway):
    # side_effect as a list: raise, raise, then return a value.
    gateway.charge.side_effect = [TimeoutError, TimeoutError, "ch_2"]
    sleeps = []
    receipt = checkout(gateway, "cus_9", 500, sleep=sleeps.append)
    assert receipt.attempts == 3
    assert sleeps == [0.1, 0.2]  # backoff doubled, and no real waiting


def test_checkout_gives_up(gateway):
    gateway.charge.side_effect = TimeoutError
    with pytest.raises(PaymentError, match="gave up after 3"):
        checkout(gateway, "cus_9", 500, sleep=lambda s: None)
    assert gateway.charge.call_count == 3


def test_autospec_catches_typos(gateway):
    with pytest.raises(AttributeError):
        gateway.charge_card("cus_9", 500)  # no such method on the real class


def test_load_config_uses_default_currency(tmp_path):
    path = tmp_path / "config.json"
    path.write_text('{"shop": "Ada\'s Books"}')
    assert load_config(path) == {"shop": "Ada's Books", "currency": "GBP"}


def test_patch_where_it_is_used(monkeypatch):
    # checkout's default sleep was bound when the function was defined,
    # so patching time.sleep now does not affect it.
    calls = []
    monkeypatch.setattr(time, "sleep", calls.append)
    gw = mock.Mock()
    gw.charge.side_effect = [TimeoutError, "ch_3"]
    started = time.perf_counter()
    checkout(gw, "cus_9", 100)
    assert calls == []                                 # patch missed
    assert time.perf_counter() - started >= 0.1       # real sleep happened


def test_notify_awaits_sender():
    sender = mock.AsyncMock()
    assert asyncio.run(notify(sender, "ada")) is True
    sender.send.assert_awaited_once_with("ada", "Your order is confirmed")


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q", "-p", "no:cacheprovider"]))
# ...........                                                              [100%]
# 11 passed
```

Two of those tests are worth reading closely.

`test_checkout_retries_then_succeeds` makes the gateway time out twice and then succeed, and passes `sleeps.append` as the sleep function. The test proves the retry count **and** the backoff schedule (0.1 s, then 0.2 s) without waiting at all. That's the payoff of passing `sleep` in as a parameter.

`test_patch_where_it_is_used` shows the most common mocking surprise. It patches `time.sleep`, but `checkout` captured the original `time.sleep` as its default argument when the module loaded, so the patch is never used and the test really sleeps. The rule is: **patch the name where the code looks it up, at the time it looks it up.** If a module does `from time import sleep`, you must patch `that_module.sleep`, not `time.sleep`. Passing dependencies in avoids the question entirely.

## Mistakes that bite

- **Mocks without a spec.** A plain `Mock()` happily accepts `gateway.charge_card(...)` even though the real method is `charge`. The test passes and production fails. Use `create_autospec` or `Mock(spec=RealClass)`.
- **Patching the wrong name.** `mock.patch("requests.get")` doesn't affect a module that did `from requests import get`. Patch `"mymodule.get"`, the name your code actually uses.
- **Asserting on a mock method that doesn't exist.** `m.assert_called_once()` is real; a misspelled `m.assert_caled_once()` used to pass silently. Modern Python raises for names starting with `assert`, but autospec catches the rest.
- **Testing the mock instead of the code.** If a test sets a return value and then asserts the code returned it, nothing was tested. Assert on decisions your code made: what it retried, what it computed, what it sent.
- **Mocking everything.** Mock what's slow, external or non-deterministic (network, payment, clock, randomness). Don't mock your own pure functions or simple data classes; use the real ones, or the test stops reflecting reality.
- **Real sleeps and real time.** Tests that sleep are slow, and tests that read the clock are flaky. Inject the clock and the sleep function, or use a library such as `time-machine` or `freezegun`.
- **Shared state between tests.** A module-level list or a database that one test fills and another reads makes results depend on order. Build state in fixtures; `tmp_path` and fresh mocks make each test independent.
- **Async mocks that aren't awaitable.** `Mock()` returned from an `await` raises `TypeError`. Use `AsyncMock`, and `assert_awaited_once_with` to check it was actually awaited, not just called.

## When to use it

Use pytest for every Python project; it also runs `unittest`-style test classes, so it works with older suites. Use mocks at the boundaries: anything that crosses the network, costs money, sends messages, depends on the time, or is too slow to run hundreds of times. Keep a smaller set of integration tests that use the real things (a real database in a container, a sandbox payment account), because mocks only prove your code matches **your idea** of how the other system behaves.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `unittest` (standard library) | No dependency allowed, or an existing class-based suite |
| Hypothesis | Generate hundreds of inputs automatically to find edge cases (property-based testing) |
| pytest-asyncio or anyio | Many async tests; write them as `async def test_...` directly |
| respx or `httpx.MockTransport` | Mock HTTP calls by URL instead of patching client methods (see [HTTPX](/languages/frameworks/python/httpx/)) |
| Testcontainers | Integration tests against real Postgres, Redis or Kafka started in Docker |

## Check yourself

<details class="check">
<summary>gateway.charge.side_effect = [TimeoutError, TimeoutError, "ch_2"]. What do three calls do?</summary>
<p>The first two calls raise TimeoutError and the third returns "ch_2". A list side_effect is consumed in order; exceptions in it are raised, other values are returned.</p>
</details>

<details class="check">
<summary>Your module does from time import sleep. Which name do you patch to stop it sleeping in a test?</summary>
<p>yourmodule.sleep. The import copied the function into your module's namespace, so patching time.sleep changes a name your code no longer looks at.</p>
</details>

<details class="check">
<summary>Why does the gateway fixture use create_autospec rather than Mock()?</summary>
<p>An autospec mock only allows methods and signatures the real PaymentGateway has. A typo like charge_card, or calling charge with the wrong arguments, fails the test instead of passing silently.</p>
</details>
