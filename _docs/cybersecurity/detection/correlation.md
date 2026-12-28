---
title: "Build a detection rule"
kind: playbook
description: "Join three kinds of event, account for delay, and test a rule against ordinary mistakes, missing data and duplicate delivery."
level: Advanced
time: 22 min
lab: harbor
prereqs:
  - /cybersecurity/detection/workbench/
next:
  - /cybersecurity/detection/thresholds/
---

## The situation

An alert fires whenever an account fails sign-in twice and then succeeds. Tom mistyped twice. Lea denied creating a forwarding rule. Mia struggled with a kiosk. Which behaviour actually deserves an urgent call?

## The way through

### Specify the unit of work

A **detection rule** turns observations into a reason to investigate. Write the hypothesis before the query. "A successful sign-in following repeated failures, followed quickly by a forwarding change in the same session, deserves urgent verification." This is deliberately narrower than all account abuse. A perfectly clean sign-in followed by a disputed forwarding change still matters and needs independent coverage.

First use one successful sign-in as an anchor. Count failures for its actor and device in the preceding five minutes, including exactly five minutes earlier and excluding the success minute. Then look up a successful forwarding change from the same actor and session in the following five minutes. Our minute-resolution exercise excludes same-minute ties because their order is uncertain.

### Work it by hand

| Success | Failure times | Count in window | Same-session change |
| --- | --- | --- | --- |
| Tom 08:58 | 08:56, 08:57 | 2 | none |
| Lea 09:03 | 09:01, 09:02 | 2 | e10 at 09:04 |
| Mia 09:19 | 09:10, 09:13 | 0 | none |

Notice what the second condition buys. Tom is ordinary for this exercise. A query looking for any successful login and any forwarding change on the same day would pair Tom with Lea's change. Even in a five-minute window, another user's login at 09:02 could appear to explain a change at 09:04. Time alone makes strangers look related.

### Build in three passes

First index observations by source and ID so a repeated delivery cannot double the failure count. Then split the events into failures, successes and forwarding actions. For each success compute elapsed minutes and test the two sides independently. Save the program beside `harbor.py`.

```python
import sqlite3
import harbor

def minute(row):
    h, m = map(int, row["at"].split(":"))
    return h * 60 + m

def detect(rows):
    unique = {}
    for row in rows:
        key = (row["source"], row["id"])
        if key in unique and dict(unique[key]) != dict(row):
            raise ValueError(f"conflicting records for {key}")
        unique[key] = row
    events = list(unique.values())
    failures = [r for r in events if r["source"] == "id"
                and r["action"] == "login" and r["result"] == "fail"]
    changes = [r for r in events if r["source"] == "mail"
               and r["action"] == "forward" and r["result"] == "ok"]
    alerts = set()
    for s in events:
        if (s["source"], s["action"], s["result"]) != ("id", "login", "ok"):
            continue
        count = sum(f["actor"] == s["actor"] and f["device"] == s["device"]
                    and 0 < minute(s) - minute(f) <= 5 for f in failures)
        if count < 2 or s["sid"] == "-":
            continue
        for c in changes:
            if (c["actor"] == s["actor"] and c["sid"] == s["sid"]
                    and 0 < minute(c) - minute(s) <= 5):
                alerts.add((s["id"], c["id"]))
    return sorted(alerts)

if __name__ == "__main__":
    db = harbor.database()
    db.row_factory = sqlite3.Row
    rows = db.execute("SELECT * FROM events").fetchall()
    for cutoff in ("09:05", "09:07"):
        print(cutoff, detect([r for r in rows if r["arrived"] <= cutoff]))
    assert detect(rows + rows) == [("e09", "e10")]
    disputed = dict(next(r for r in rows if r["id"] == "e09"))
    disputed["result"] = "fail"
    try:
        detect(rows + [disputed])
    except ValueError as error:
        print(error)
    else:
        raise AssertionError("conflict was ignored")
    assert detect([r for r in rows if r["id"] != "e07"]) == []
```

The repeated batch leaves the alert unchanged. The edited e09 instead prints a conflict for `('id', 'e09')`. Both copies claim the same identity but disagree about the login. Reverse their order and the conflict remains. Stop this small batch for review. In production quarantine the disputed pair, flag affected decisions and continue processing unrelated events.

The SQLite row factory lets us use column names in Python. `sum` counts true comparisons. An empty list at 09:05 becomes `[('e09', 'e10')]` at 09:07. The final assertion deliberately loses a failure. The detector falls silent even though the forward remains. Monitor forwarding changes separately and attach this correlation as extra urgency.

### Turn a script into a maintained rule

Index production events by actor, device, tenant and time. Use stable correlation labels and full timestamps. Reject conflicting duplicates for review. A map that silently overwrites different events with the same ID is unsafe outside this controlled dataset. Handle sign-in providers that cannot supply a session mapping by lowering confidence and documenting the gap.

Assign the mail response team, state which grants and forwarding rules to check and give a response deadline. Run silently against historical data, review triggered and missed incidents, then enable notifications. Keep test fixtures with the rule version and define when to revert if event volume or processing time becomes unacceptable.

## Practise

Change the minute of e07 to 08:58 and then 08:57. Predict the exact boundary. Also replace e10's session with a1. Add tests inside the main block.

<details class="check" markdown="1">
<summary>Compare your work</summary>

```python
    edited = [dict(r) for r in rows]
    by_id = {r["id"]: r for r in edited}
    by_id["e07"]["at"] = "08:58"
    assert detect(edited) == [("e09", "e10")]
    by_id["e07"]["at"] = "08:57"
    assert detect(edited) == []
    by_id["e07"]["at"] = "09:01"
    by_id["e10"]["sid"] = "a1"
    assert detect(edited) == []
```

Exactly five minutes counts. Six does not. Restoring the failure while changing the session still leaves no linked change. The experiment uses dictionaries because SQLite row objects are read-only.

</details>

A delayed success arrives twice in consecutive monitoring runs. What key should the notification system remember?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Include tenant, rule version and the stable source IDs for the success and change. Keep the key across runs through the overlap and replay interval. Attach new evidence to the same incident. Deduplicating by account alone can conceal a later independent event.

</details>

## Check yourself

{% include drill.html id="harbor-correlation" %}
