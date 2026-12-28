---
title: "Preserve evidence and rebuild time"
kind: playbook
description: "Make a working copy, record custody, correct clock offsets and report what the timeline can and cannot establish."
level: Advanced
time: 18 min
prereqs:
  - /cybersecurity/response/triage/
  - /cybersecurity/endpoints/protection/
next:
  - /cybersecurity/response/recovery/
---

## The situation

The file server says a write happened at 10:00:50. The workstation says the user opened a document at 10:01:10. An investigator concludes the open came too late to matter. The workstation was 45 seconds fast. How do you correct the story without rewriting the evidence?

## The way through

### Decide what might disappear

**Volatile evidence** disappears when a process exits, a session ends or power is lost. Examples include live connections and process state. Logs rotate too, and short cloud retention can erase control changes. Identify the sources, owners, legal authority and minimum scope needed. Use trained responders for forensic acquisition. The exercise below handles a dummy text export only.

Ask owners to protect original records from expiry. Request time windows with a margin for clock error. Note exact export filters and whether records are in local time or UTC. Put originals under restricted access and examine a copy. If containment altered the system, log when and how.

### Start a custody record

A **chain of custody** records who handled an item, when, how and why. Assign one evidence ID per acquisition and record each transfer. Example worksheet values are fictional.

| Field | Example |
| --- | --- |
| Case and item | H7, item E1 |
| Origin and scope | Desk event export, 09:45–10:15 UTC, process creation |
| Collector and method | Mia, approved console export, tool version recorded |
| Acquisition | Exercise day 10:18 UTC, include full date in a real case |
| Integrity | SHA-256 of original bytes, protected manifest ID |
| Storage | Restricted case store, retention hold recorded |
| Transfer | 10:22 UTC, Mia to Alex, verified working copy, timeline review |

### Rehearse a copy check

```python
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

if __name__ == "__main__":
    with TemporaryDirectory() as d:
        original = Path(d) / "export.txt"
        original.write_bytes(b"desk 10:01:10 opened\n")
        expected = digest(original)
        working = Path(d) / "analysis.txt"
        copyfile(original, working)
        print("before", digest(working) == expected)
        working.write_bytes(working.read_bytes().upper())
        print("after", digest(working) == expected)
        assert digest(original) == expected
```

Expect `before True` and `after False`. The transformed text is now a derivative. Record the transformation and a separate digest. This exercise deletes its own temporary workspace on exit. Real originals and manifests must remain in durable controlled storage. Matching hashes show byte agreement with the acquired item. They cannot establish that a compromised producer told the truth.

### Correct the time with uncertainty intact

Define offset as source clock minus trusted clock. Subtract the offset from the source time. Keep the raw column.

| Event | Source time | Offset | Estimated UTC | Uncertainty |
| --- | --- | --- | --- | --- |
| Open | 10:01:10 | +45 s | 10:00:25 | ±5 s |
| Write | 10:00:50 | 0 s | 10:00:50 | ±3 s |
| Network stop | 10:00:35 | −12 s | 10:00:47 | ±7 s |

Opening falls between :20 and :30. Writing falls between :47 and :53. The open preceded the write on these assumptions. The stop could fall anywhere from :40 to :54, overlapping the write. You cannot confidently order those two. Check an independent request ID or ordered storage sequence. A time offset measured much later may have drifted or changed abruptly.

State that timing is *consistent with* the document being involved. Check process ancestry and file identity before claiming cause.

Use the [tcpdump recording exercise](/networking/tools/tcpdump/) to separate a missing packet, a short copy and an overwritten interval before relying on packet evidence.

## Practise

An analyst opens an export in a spreadsheet and saves it over the working copy. The digest changes. What do you keep and what do you do next?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Keep the changed derivative and its history, verify the protected original against the acquisition manifest and generate a fresh working copy. Document the spreadsheet import and any date or character conversions. A mismatch is a reason to investigate the handling path, not proof of malicious alteration.

</details>

A second clock is 90 seconds slow at 23:59:30 on Monday. Give the corrected time and one condition that would undermine it.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Add 90 seconds to get Tuesday 00:01:00. Preserve the date, timezone and measured offset. A clock correction between the event and the measurement could invalidate that offset. Seek earlier synchronisation records.

</details>

## Check yourself

{% include drill.html id="harbor-evidence" %}
