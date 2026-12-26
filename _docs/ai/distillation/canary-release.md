---
title: "Project: Will the Fallback Really Take Over?"
description: "Serve the packed student over local HTTP, trip a version-aware rollback and verify the next response came from the previous service."
kind: list
level: Advanced
time: 50 min
lab: llm
prereqs:
  - /ai/distillation/shadow-replay/
next:
  - /ai/distillation/reproducing-distillation/
---

The [replay](/ai/distillation/shadow-replay/) rejected a model that mishandled “ships”. The service owner asks a different question. If this exact regression escaped the release check, would the fallback actually take over? Test the switch with the known failure in a private exercise on your own machine.

This project runs a short-lived HTTP server on the loopback interface. It sends only invented words. Use Python 3.11 or later and the standard library. Put [canary.py](/assets/labs/llm/canary.py) and [serve_suffix.py](/assets/labs/llm/serve_suffix.py) in an empty directory. Bring `endings.bin` from the [packing experiment](/ai/distillation/packing-a-student/) for the last run.

## Decide which answer the caller sees

In the replay, the student could make mistakes without affecting any answer. A **canary release** sends the candidate's real answers to a limited share of requests. For this simulation a slot divisible by ten enters the canary. The other nine slots use the old rule. This would cover about one tenth of uniformly assigned slots. It says nothing about the fraction of traffic if one large client dominates the selected slots.

Use slot zero for an invented canary customer and slot one for a control. Route the same word through both. For a real release, assign stable groups on the service side. A caller must not choose its own release version. Keep malformed inputs away from both routes.

Write down what you expect from the following requests **in order**. The dummy model's gap is always zero. A positive gap would choose “are”.

| Request | Expected path before any fault |
| --- | --- |
| CAT, slot 0 | Input validation |
| ships, slot 1 | Existing rule |
| ships, slot 0 | Candidate |
| ships, slot 0, after a confirmed failure | Existing rule |

<details class="check" markdown="1">
<summary>Implement the switch without HTTP first</summary>

```python
class Trial:
    def __init__(self, data):
        self.gap = unpack(data)
        self.version = hashlib.sha256(data).hexdigest()[:12]
        self.active = True
        self.seen = self.changed = self.failures = 0

    def predict(self, word, slot):
        self.seen += 1
        if not (isinstance(word, str) and 1 <= len(word) <= 32 and
                word.isascii() and word.isalpha() and word.islower()):
            return ["review", "validation"]
        old = "are" if word.endswith("s") else "is"
        if not self.active or slot % 10 != 0:
            return [old, "rule"]
        new = serve(self.gap, word)
        self.changed += int(new != old)
        return [new, self.version]

    def judge(self, version, answer, expected):
        if version == self.version and answer != expected:
            self.failures += 1
            self.active = False
```

The dummy candidate returns “is”. One confirmed failure on this protected regression suite disables the candidate. The next slot-zero request must return “are” **from the rule**. Checking the answer alone could pass if both versions agreed. Return an identifier for the serving path too.

A short fingerprint is convenient in this local log. In a deployment retain the full identity of the weights, code, input schema and release configuration. A prediction from yesterday's version can arrive for review after today's deployment. `judge` ignores a different version. A real system must associate the observation with the release that served it and handle repeated delivery of a review.

</details>

Run `python canary.py`. Keep Python assertions enabled. The program refuses optimised mode because the checks drive test requests. A printed failure here is the expected input to the rollback test. The script should finish successfully. **Break it on purpose.** Delete `self.active = False` inside `judge` only. Keep the final manual switch inside `exercise`. Which assertion catches the missed automatic rollback before the manual one can hide it?

## Cross the service boundary

Run the following from the same folder. Omit the second run until you have the packed binary.

```bash
python canary.py --http
python canary.py --http endings.bin
```

The local server asks the operating system for a free port by binding port zero. A background thread handles requests one at a time. The driver sends a JSON object as the body of a POST to `/word`. The handler bounds the body, checks the slot type, runs the same router and replies with the answer and version. The driver supplies independent expected answers **after** receiving the response. The request carries no ground truth.

Inspect `loopback` in the complete file. Why disable request logging? Why shut down and join the server in `finally`? What happens to the switch on a process restart?

<details class="check" markdown="1">
<summary>Trace an actual failure through the counters</summary>

With the original winner-trained binary the second trial returned “is” on the canary. The summary was `105 1 1`. Count the invalid request, control request, candidate request, automatic recovery check, manual recovery check and 100 timed fallback requests. Only the candidate disagreed with the rule and the independent check confirmed that error.

If your binary happens to answer “are”, expect 104 requests, zero disagreements and zero confirmed failures. The manual rollback still runs. The dummy trial always tests the automatic path. The first printed candidate in either command is the dummy.

The exercise retains aggregate counts and excludes the raw request from the service log. `finally` stops the server even if an assertion interrupts the trial. A restart constructs a new active trial, so the local switch does **not** persist across restarts or replicas. In a deployment persist the approved release outside the process, start in fallback until the approved version is known and check that every replica acknowledges the change.

</details>

## Measure the right interval

The printed time is the 95th of 100 sorted durations in milliseconds. Each includes opening a fresh loopback connection, serialisation, request handling, the fallback and reading the answer. It excludes the candidate's inference. Using this number to claim the student meets a latency target would benchmark the wrong system.

Build a second trial for timing. Pin the same requests to candidate and rule in separate runs. Keep the version returned by each request in your timings. Before accepting a measurement, assert that the answer came from the intended path. Warm up each path and separate new connections from persistent ones. Replay bursts from the [queueing study](/ai/distillation/service-economics/) when you need to estimate the effect of concurrent arrivals.

<details class="check" markdown="1">
<summary>Time both paths without accidentally timing recovery twice</summary>

**Hint.** The assertion immediately inside `if result[0] != "are":` catches a missing automatic switch. Restore that switch. In a separate timing copy replace the body of the last `try` in `loopback`, from `exercise(call, trial)` through the timing print, with this block. Indent it one level inside the `try`. Leave `finally` in place.

```python
for slot, version in [(0, trial.version), (1, "rule")]:
    durations = []
    for i in range(110):
        start = perf_counter_ns()
        answer, served = call("ships", slot)
        elapsed = perf_counter_ns() - start
        assert served == version
        if i >= 10:
            durations.append((served, elapsed))
    print(version, sorted(t for _, t in durations)[94] / 1e6)
```

Run the copy with `--http`. The two printed identifiers must differ. The live trial now sees 220 requests including 20 warm-ups. It reports 110 changes with the dummy model and zero confirmed failures because this timing run submits no reviews. All timings still include new connections. Keep the original driver for the automatic recovery test.

</details>

## Write the operating procedure

Hand another engineer a failing input, the approved fallback version and a test they can run **after** switching back. Require counts by version, valid-input denominator, review fraction, error rate from delayed labels and tail latency. Record how long the candidate remained active after the first affected request. A disagreement alone is an investigation signal. The older service can be wrong too.

Add a delayed-label test. Deliver an error from an unrelated version first, then the matching version, then the same event a second time. Confirm that the unrelated error cannot trip today's switch. Which metric double counts the repeated event? Implement a bounded record of processed review IDs and state how you would handle an event older than that record.

This single-threaded server uses [Python's development HTTP server](https://docs.python.org/3/library/http.server.html). Keep it local and short-lived. A real release needs a maintained serving stack, authenticated control plane, concurrency tests, explicit timeouts and an independent way to disable a candidate even when its process hangs.

<details class="check" markdown="1">
<summary>Process a delayed label exactly once within a small window</summary>

**Hint.** The version identifies a release. Several distinct failures can come from that same release. Give each review its own event ID and check the version **before** remembering the ID.

Save `delayed.py` beside `canary.py` and run `python delayed.py`.

```python
import struct
from collections import deque
from canary import FORMAT, Trial

trial = Trial(struct.pack(FORMAT, b"END1", 1., 0., *([0] * 78)))
answer, version = trial.predict("ships", 0)
recent = deque(maxlen=100)

def receive(event, source):
    if source != trial.version or event in recent:
        return
    trial.judge(source, answer, "are")
    recent.append(event)

receive("request-7", "yesterday")
assert trial.active and trial.failures == 0
receive("request-7", version)
receive("request-7", version)
assert not trial.active and trial.failures == 1
assert trial.predict("ships", 0) == ["are", "rule"]
print(trial.seen, trial.changed, trial.failures)
```

Expect `2 1 1`. Without the duplicate check, `failures` would reach two although only one bad answer was served. This example knows the answer for one request. For a service, join each review to its own recorded prediction. A bounded queue forgets old IDs. Route reviews older than the retained window to reconciliation against a durable event ledger before updating counts.

An operator can rehearse with ships in slot zero, disable this candidate and verify `["are", "rule"]` from the same slot. For this two-prediction test both requests are valid and neither goes to review. One candidate request has a label and it failed. Report that tiny denominator. To measure exposure, timestamp the first affected response and the confirmed fallback, then subtract. The counters alone cannot give elapsed time.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
rehearse a deterministic failure with a dummy binary
assign synthetic requests to a candidate or the old rule
match delayed labels to the model version and disable on a protected failure
verify the serving path over HTTP and time the recovered fallback
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
import json
import struct
import sys
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
from time import perf_counter_ns

from serve_suffix import FORMAT, serve, unpack


class Trial:
    def __init__(self, data):
        self.gap = unpack(data)
        self.version = hashlib.sha256(data).hexdigest()[:12]
        self.active = True
        self.seen = self.changed = self.failures = 0

    def predict(self, word, slot):
        self.seen += 1
        if not (isinstance(word, str) and 1 <= len(word) <= 32 and
                word.isascii() and word.isalpha() and word.islower()):
            return ["review", "validation"]
        old = "are" if word.endswith("s") else "is"
        if not self.active or slot % 10 != 0:
            return [old, "rule"]
        new = serve(self.gap, word)
        self.changed += int(new != old)
        return [new, self.version]

    def judge(self, version, answer, expected):
        if version == self.version and answer != expected:
            self.failures += 1
            self.active = False


def exercise(predict, trial):
    assert predict("CAT", 0) == ["review", "validation"]
    assert predict("ships", 1) == ["are", "rule"]
    result = predict("ships", 0)
    assert result[1] == trial.version
    trial.judge(result[1], result[0], "are")
    print("candidate", result, "active", trial.active)
    if result[0] != "are":
        assert predict("ships", 0) == ["are", "rule"]
    trial.active = False
    assert predict("ships", 0) == ["are", "rule"]


def loopback(trial):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if self.path != "/word" or not 0 < length <= 256:
                    raise ValueError
                item = json.loads(self.rfile.read(length))
                if not isinstance(item, dict) or type(item.get("slot")) is not int:
                    raise ValueError
            except ValueError:
                self.send_error(400)
                return
            response = json.dumps(trial.predict(item.get("word"), item["slot"])).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            self.wfile.write(response)

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()

        def call(word, slot):
            client = HTTPConnection(*server.server_address, timeout=5)
            try:
                client.request("POST", "/word", json.dumps(dict(word=word, slot=slot)))
                response = client.getresponse()
                assert response.status == 200
                return json.loads(response.read())
            finally:
                client.close()

        try:
            exercise(call, trial)
            times = []
            for _ in range(100):
                start = perf_counter_ns()
                result = call("ships", 0)
                assert result == ["are", "rule"]
                times.append(perf_counter_ns() - start)
            print("fallback p95 ms", sorted(times)[94] / 1e6)
        finally:
            server.shutdown()
            thread.join()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This exercise requires assertions. Run without -O or PYTHONOPTIMIZE.")
    dummy = struct.pack(FORMAT, b"END1", 1., 0., *([0] * 78))
    check = Trial(dummy)
    exercise(check.predict, check)
    assert check.failures == 1 and not check.active
    if "--http" in sys.argv:
        data = Path(sys.argv[2]).read_bytes() if len(sys.argv) == 3 else dummy
        live = Trial(data)
        loopback(live)
        print("requests, changes, failures", live.seen, live.changed, live.failures)
```

</div>
</div>
