---
title: "Can you trust the logs?"
kind: playbook
description: "Design a useful security event, measure delay and missing data, then reconstruct what an analyst could have known at a particular time."
level: Advanced
time: 18 min
prereqs:
  - /cybersecurity/identity/sessions/
  - /cybersecurity/networks/paths/
next:
  - /cybersecurity/detection/workbench/
---

## The situation

At 09:05 the application refuses an export. The analyst sees a new forwarding rule but no corresponding successful sign-in. At 09:07 the sign-in appears. Did someone create the rule before logging in?

## The way through

### Follow the observation through the pipeline

**Telemetry** is information systems send about what they are doing. A typical pipeline runs from a producing service to a collector, then a parser, a searchable store and a rule that can alert a person. A SIEM, or security information and event management system, brings these sources together. Each arrow can delay, duplicate or drop a record.

Go back to [Harbor](/cybersecurity/foundations/lab/). Each record follows a schema, a set of names and meanings for its fields. The lab has event time `at` and receipt time `arrived`. In production also record when a row became queryable. For this exercise receipt means available to search.

### Rewind the analyst's clock

{% include viz.html type="security-evidence" mode="timeline" title="What was visible at the time?" %}

1. Start with **Session a2** and **Event time**. Step to 09:05 on the analyst clock. Write down the visible event IDs. At this point, can you say the user never signed in?
2. Step to 09:07. Locate the new row at the **top**. How can the oldest event in the table have just arrived?
3. Switch **Sort by** to **Arrival time** and return to 09:07. The records are the same, but the order tells a different story. Use one order to describe what happened at the shop and the other to explain why you could not raise the login alert at 09:05.
4. At 09:09 compare **Session a2** with **Session and its rules**. The latter follows the rule created under a2 to the later automatic send. Now set **Mail records** to **Missing creation (e10)** and replay. You have removed a record from the investigation, without changing what the mail server did.

<details class="check" markdown="1">
<summary>Check the two timelines</summary>

At 09:05 e10 and e11 are visible. At 09:07 e09 appears with an event time of 09:03. In arrival order it follows e12 and ties with e13. Sorting by ID breaks that tie for display only. At 09:09 the session has six records. Following the rule adds a seventh, e15, which reports 800 bytes. Without e10, the link between the session and the rule disappears. The [independent check for outbound mail](/cybersecurity/detection/hunt/#practise) still finds e15.

</details>

### Reproduce the first two views with SQL

```bash
python3 harbor.py "SELECT id, at, arrived, action FROM events WHERE sid='a2' AND arrived <= '09:05' ORDER BY arrived, id"
python3 harbor.py "SELECT id, at, arrived, action FROM events WHERE sid='a2' AND arrived <= '09:07' ORDER BY at, id"
```

At 09:05 only e10 and e11 are visible under a2. The second view adds e09 at the beginning and e12 and e13 later. Sort by event time to reconstruct the story. Filter by arrival time to evaluate a real-time decision. Using the future record in a retrospective test makes your detector look faster than it could be.

### Measure instead of hoping

```bash
python3 harbor.py "SELECT id, (strftime('%s',arrived)-strftime('%s',at))/60 AS minutes FROM events WHERE arrived > at"
```

Only e09 is late by four minutes. SQLite interprets these times on a common date. In production include full UTC timestamps, source timezone, clock offset and a time synchronisation health check. A negative delay can mean a clock problem. Preserve the raw value alongside any correction.

Suppose a job runs every minute. Looking back only one minute of event time at 09:07 cannot find e09. Re-evaluate an overlapping interval long enough for correlation plus accepted delay and scheduling jitter. For a pattern spanning five minutes and a delay of up to four minutes, reserve at least nine minutes plus scheduling margin. The [next detection rule](/cybersecurity/detection/correlation/) has two five-minute windows, one before and one after a login. A query that rebuilds the whole sequence on each run needs to cover both. A failure at 09:00, login at 09:05 and change at 09:10 arriving at 09:14 can all belong together. A nine-minute lookback from 09:14 drops the failure. Use at least fourteen minutes plus scheduling margin, or keep the earlier events as state between runs. Deduplicate alerts by stable event and rule IDs. Review late arrivals beyond that window separately.

### Design a record the next shift can use

| Field | Reason | Mistake to avoid |
| --- | --- | --- |
| Source, event ID, schema version | Identify duplicates and format changes | Assuming IDs are globally unique |
| Event, arrival and processing times | Detect gaps and measure delay | Overwriting strange timestamps |
| Actor, effective role, action, object, decision | Reconstruct an access check | Assuming success means authorised by policy |
| Request and session correlation labels | Connect services | Copying cookies, codes or passwords |
| Reason, policy version and effect | Explain refusals and impact | Collecting full messages and addresses |

Use structured events with consistent types. Store originals in restricted, tamper-resistant storage with a separate administration path and documented retention. Normalise copies for search. Alert on changes to collection, unusually high parse failures, unexpected volume drops and clock drift. Record access to the audit store itself.

### Test the detector's eyes

Send a scheduled harmless marker through the same path as business events. Give the marker an expected arrival deadline. Check the producer count, accepted count, parse success and searchable count. A collector heartbeat alone can stay green while the parser discards every new record. Route pipeline failures independently of the pipeline being monitored.

Try the [Wireshark and TShark recording](/networking/tools/wireshark/). Count DNS replies, match questions by frame and describe what an empty field can mean.

## Practise

A producer emitted 100 unique event IDs. The collector received 101 rows including three duplicate deliveries. The index has 95 unique events. Locate the gaps.

<details class="check" markdown="1">
<summary>Compare your work</summary>

The collector has 98 distinct IDs, so two producer events have yet to reach it. Three more unique records are missing between collection and search. Compare ID sets, parser failures, queue age and arrival cutoff before calling them permanently lost. Counting rows alone would have suggested a surplus.

</details>

Design an alert for a low-volume source that can legitimately be silent all night.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Use a synthetic authorised test event with a fixed schedule and a separate source-health signal. Notify the collector owner if two markers miss the agreed deadline. Test by withholding a marker in a fixture, then verify the healthy state is recognised on resumption. Avoid setting an arbitrary minimum number of real customer actions.

</details>

## Check yourself

{% include drill.html id="harbor-telemetry" %}
