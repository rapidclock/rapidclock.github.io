---
title: "Nine cases on the duty desk"
kind: playbook
description: "Investigate nine unfamiliar reports. Choose the next record, support a conclusion and decide what would prove a repair."
level: Advanced
time: 60 min
prereqs:
  - /cybersecurity/response/programme/
  - /cybersecurity/platform/releases/
  - /cybersecurity/platform/remote/
  - /cybersecurity/software/api/
next:
  - /cybersecurity/practice/exercise/
---

## The situation

The shift has changed. Each caller knows their own corner of the shop. A clerk may accurately report a frightening number and be mistaken about the cause. A green dashboard can coexist with an outage. You decide what to inspect.

## The way through

### Work as the responder

These are independent fictional exercises. Each starts with a fresh set of facts. Treat times within a case as UTC on the same day. In every case you can ask for the same five records. Choose a case, open a record and write down which explanation it supports. Before another click, name an observation that would prove you wrong.

1. For the first three cases, take a hint after two observations if you have no competing explanation.
2. For the next three, draw the path from identity to effect. Put the evidence label beside each arrow and a question mark where a record is missing.
3. For the last three, write a response *before* choosing the cause. Include scope, immediate action, business cost, a test and what remains uncertain.

Use **This is it** to check your choice. An incorrect choice gives a prediction to test. Each solution explains which records mattered. Click a record name in the solution to inspect it again. Solved cases are remembered in this browser. The number of records is a reasoning exercise. In an actual incident collect all evidence needed for safety and scope.

{% include case-files.html data="securitycases" src="security-cases" level="3" %}

### Grade your handover

A **handover** tells the next responder what you know and what is left to do. Give yourself one point per item. A five-point answer can be short.

| Point | Requirement |
| --- | --- |
| 1 | Name two observations and their sources |
| 2 | Rule out a plausible alternative using a specific observation |
| 3 | Separate possible exposure from observed effect |
| 4 | Give an authorised containment action and who bears its cost |
| 5 | Describe the required job that must still work and the unsafe action that must fail |

A correct choice with fewer than four points is worth revisiting. If you got stuck on *who*, redraw [permissions](/cybersecurity/identity/permissions/). If you lost the order of events, repeat [the two clocks](/cybersecurity/detection/telemetry/). If everything seemed suspicious, try [thresholds](/cybersecurity/detection/thresholds/) and write down an ordinary explanation first.

## Practise

Return to The early parcel. Change only the destination from the approved Q1 to an unknown external queue. Keep job identity, hour and volume. Which part of your original conclusion survives?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The job still ran on schedule under the expected identity. Its output no longer matches its authority. Hold pending deliveries through the shipping owner, preserve job configuration and transfer records and ask the privacy lead to assess any delivered addresses. Resume through Q1 with a dummy run after checking configuration history. A broad exception for the job identity would have hidden the change.

</details>

Compare the two cases involving mail after sign-out. How do you test the alternative in each one?

<details class="check" markdown="1">
<summary>Compare your work</summary>

For The extra delivery, F8 executed after revocation. Check whether F8 remains enabled and whether new incoming mail creates more work. In Two copies after the hold, J5 was accepted earlier and retried later. Check the queue and original acceptance ID. Both need delivery review, but clearing one path alone can leave the other alive.

</details>

## Check yourself

{% include drill.html id="harbor-cases" %}
