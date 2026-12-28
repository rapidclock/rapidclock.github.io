---
title: "Work with raw security logs"
kind: playbook
description: "Compare operating system records, parse a small JSON log and prove every input line has been accounted for before alerting."
level: Advanced
time: 20 min
prereqs:
  - /cybersecurity/detection/telemetry/
  - /cybersecurity/endpoints/hardening/
  - /cybersecurity/foundations/first-program/
next:
  - /cybersecurity/detection/correlation/
---

## The situation

A report says a workstation produced zero failed logins overnight. The collector says it read five lines. Before congratulating anyone, can you show what happened to all five?

## The way through

### Identify the producer

A Windows laptop, a Linux workstation and a cloud identity provider may all observe a single sign-in differently. Decide which one made the decision you are investigating. A successful local unlock cannot tell you whether the mail service issued a new session.

On a practice device you administer, the following are optional read-only ways to inspect recent records. Stay within your permissions. These commands can show private information. Keep output local. The exercise below works without any live records.

| Environment | Read-only starting point | Limits of this view |
| --- | --- | --- |
| Windows PowerShell | `Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624,4625} -MaxEvents 10` | Only available sign-in successes and failures under current audit and retention settings |
| Linux with systemd | `journalctl --since "1 hour ago" --no-pager -u ssh.service -u sshd.service` | Only those service units, not every way to sign in |
| macOS | `log show --last 10m --style compact --predicate 'process == "loginwindow"'` | Only selected process records, possibly redacted |
| Hosted identity | Open the provider's sign-in reports and select a test identity and UTC interval | Existing session use may produce no fresh sign-in |

Here SSH is a service for encrypted remote logins. On Windows, 4624 denotes a successful logon and 4625 a failed one. Read the logon type, target account and reporting computer. Type 2 is interactive and type 3 is network access. Several events can describe ordinary background activity. On Linux verify which unit handles SSH on the distribution. "Access denied", "no matching events" and an empty hour from an inactive unit are three different outcomes. Check audit configuration and retention with the owner.

### Inspect the shape before counting

A **schema** specifies the meaning and types of fields in a record. JSON represents a record using named fields. The practice file below has one JSON object per line. Its fourth row uses a different field name. Decide what to do with that row before running anything.

```text
{"id":"A","result":"ok"}
{"id":"B","result":"fail"}
{"id":"B","result":"fail"}
{"id":"C","outcome":"fail"}
incomplete
```

The third line repeats a delivery. The fifth cannot be read as JSON. A program that drops both problems without reporting them creates false confidence. A program that counts every occurrence doubles B.

### Make the loss visible

```python
import json
from collections import Counter

def parse(lines):
    seen = {}
    counts = Counter()
    for line in lines:
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            counts["malformed"] += 1
            continue
        if (not isinstance(row, dict) or not isinstance(row.get("id"), str)
                or not row["id"] or row.get("result") not in ("ok", "fail")):
            counts["schema"] += 1
            continue
        key = row["id"]
        if key in seen:
            reason = "duplicate" if seen[key] == row else "conflict"
            counts[reason] += 1
            continue
        seen[key] = row
        counts[row["result"]] += 1
    return counts

if __name__ == "__main__":
    lines = ['{"id":"A","result":"ok"}', '{"id":"B","result":"fail"}',
             '{"id":"B","result":"fail"}', '{"id":"C","outcome":"fail"}',
             'incomplete']
    totals = parse(lines)
    print(sorted(totals.items()))
    assert sum(totals.values()) == len(lines)
    assert totals["fail"] == 1
```

The parser first turns each line into a Python value. If decoding fails it counts the error and moves on. It checks type and vocabulary before treating the value as a security decision. A dictionary remembers prior IDs for this single-source batch. The five categories duplicate, fail, malformed, ok and schema each count one. The correct statement is "one confirmed failure among two unique accepted records, with two unreadable or incompatible lines and one duplicate."

At scale keep source, tenant and event identity together. Bound input size and deduplication memory. Preserve restricted originals with rejection reasons and parser version, and quarantine conflicting records for resolution. Apply documented mappings only when field meanings are verified. A field called outcome may refer to the transport instead of authentication.

## Practise

The producer confirms that outcome in version 2 means the same thing as result in version 1. Change C's key in the fixture to model approved normalisation. Predict and then repair the failing test.

<details class="check" markdown="1">
<summary>Compare your work</summary>

After replacing outcome with result the count of fail is two, schema is zero and the old assertion fails. Change it to `assert totals["fail"] == 2` and keep the total-count test. In production branch on a trusted schema version, retain the original record, replay the affected interval and confirm previously accepted IDs are not double-counted.

</details>

Change the second B to ok. How does the output change? Can an analyst declare B a failure?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The duplicate count moves to conflict. The simple counter still includes the first B as a failure. Mark B disputed and withhold a definitive result until comparing original producer records. A production pipeline needs a correction path that can retract or revise a prior conclusion.

</details>

## Check yourself

{% include drill.html id="harbor-workbench" %}
