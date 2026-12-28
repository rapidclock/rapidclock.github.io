---
title: "Untrusted files and outbound requests"
kind: playbook
description: "Design a document import that limits what a worker can read, where it can connect and how much work one upload can create."
level: Intermediate
time: 15 min
prereqs:
  - /cybersecurity/software/api/
  - /cybersecurity/networks/segmentation/
next:
  - /cybersecurity/software/transactions/
---

## The situation

A supplier can attach a product photo or ask Harbor to fetch one. The importer has permission to read internal invoices and reach the entire company network. Which of those powers does resizing a photo need?

## The way through

### Follow both entrances

Draw `upload → holding area → decoder → approved image store`. Add a second line `supplier reference → fetcher → holding area`. The first path supplies bytes. The second also asks your service to choose a destination and start a connection.

**Server-side request forgery** (SSRF) describes an application making an unintended request under its own network authority in response to external input. A supplier's browser may have no path to internal services. The importer might. The important power to remove is the ability to choose arbitrary destinations.

### Give each worker one job

| Component | Needs | Withhold |
| --- | --- | --- |
| Intake | Write new items with generated IDs | Existing invoice access and public serving |
| Fetcher | Read via approved supplier integration, write to holding | General outbound access, inherited customer credentials |
| Decoder | Read one held object, create a fresh image | Network access and execution privileges |
| Publisher | Read verified derivatives and publish them | Raw originals and arbitrary paths |

Prefer a supplier ID and an asset reference resolved by a fixed integration. If external fetching is necessary, use a maintained URL parser, approved schemes, ports and hosts, and a controlled outbound gateway. Enforce permitted destinations at actual connection time across IPv4 and IPv6. Disable redirects unless each hop is independently validated. Name resolution can change between validation and connection. Keep internal management services unreachable from this worker.

### Budget decoded work

A compressed image of 4,000 by 3,000 pixels needs about 48 million bytes for a four-byte-per-pixel working buffer. Three concurrent jobs already need 144 million bytes before overhead. A one-megabyte upload limit alone cannot bound memory. Use maintained decoders with hard dimension, pixel, frame, runtime and memory limits. Work in isolation and discard failed output.

```python
def admit(width, height, frames):
    dims = (width, height, frames)
    if any(type(n) is not int or n <= 0 for n in dims):
        return False
    return frames == 1 and max(width, height) <= 5000 and width * height <= 12000000

if __name__ == "__main__":
    for job in [(4000, 3000, 1), (4001, 3000, 1), (80, 60, 2), (0, 5, 1)]:
        print(job, admit(*job))
```

Only the first passes. The check models an admission budget for still images. Actual decoding must enforce limits even if supplied metadata lies. Reject disallowed types based on verified content, re-encode acceptable images, strip unnecessary metadata and keep originals out of publicly served directories. Use generated filenames and never use an uploaded name to choose a storage path.

### Watch the boundary

Record job ID, supplier, destination policy decision, decoded dimensions, resource limit and publication state. Avoid logging full signed URLs. On a sudden rise in refusals compare a supplier format change with blocked destinations. Pause affected jobs, retain restricted evidence and confirm no unapproved derivative became public.

## Practise

You have 256 million bytes to spare for buffers and allow two working buffers per job. Calculate the absolute ceiling at the current pixel budget. Should you use that ceiling in production?

<details class="check" markdown="1">
<summary>Compare your work</summary>

One job needs 96 million bytes for two worst-case buffers. Two need 192 million and three need 288 million. Two is an arithmetic ceiling for buffers alone. Measure decoder overhead and other work, reserve margin and reduce concurrency if necessary. Queue jobs with deadlines so the waiting list also has a bound.

</details>

A file scanner is unavailable. A developer wants to publish uploads immediately to avoid user-visible delays. Design another outcome.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Keep unverified items private with a pending status, bound the queue, notify operators and let customers retain an older approved image. Test that a failed check, timeout and retried job can never publish the original file. Resume after checks complete.

</details>

## Check yourself

{% include drill.html id="harbor-files" %}
