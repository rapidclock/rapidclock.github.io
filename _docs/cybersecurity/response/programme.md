---
title: "Make prevention routine"
kind: playbook
description: "Convert an incident review into measurable controls, prioritise a limited budget and verify that the fixes keep working."
level: Advanced
time: 18 min
prereqs:
  - /cybersecurity/response/recovery/
  - /cybersecurity/detection/hunt/
next:
  - /cybersecurity/practice/cases/
---

## The situation

Six weeks after the forwarding incident the same alert returns. Last month's action read "remind staff about phishing". The reminder was sent. The mail system still permits every user to create external rules, and the night shift still has no way to disable one.

## The way through

### Reconstruct the decisions without hindsight

A **post-incident review** asks why the system and the people in it behaved as they did. Gather the timeline, known uncertainty and effects of containment. Ask the night analyst what was visible then. A late login event and an approval queue may explain the delay better than "analyst too slow".

Trace the chain from receipt of a request through account access, standing rule creation, outbound mail and detection. For each link ask what could prevent it, reveal it or reduce its consequence. One incident can have several contributing conditions. Removing only the earliest suspected one leaves every later opportunity intact.

### Buy two changes

The exercise has eight engineering days. Costs are estimates for this shop. The mail owner confirms only two approved archive destinations need automatic forwarding.

| Change | Days | What you can test |
| --- | --- | --- |
| Restrict external forwarding to approved destinations | 5 | Dummy outside send refused, archive still works |
| Notify a staffed responder on new forwarding and logging failure | 3 | Alert delivered within five minutes on both shifts |
| Replace every workstation | 8 | Devices start from known images |
| Rebuild the reporting dashboard | 4 | New charts render |

Choose the first two. They address the confirmed path, preserve required business use and create an independent warning. If the investigation instead found a fleet-wide device compromise, you would revisit the ranking. Document **residual risk**, the risk that remains after controls. Authorised archiving can still be misused. Review archive access separately.

### Make an acceptance test someone can repeat

Write a ticket with a named owner, deadline, test fixture, expected positive and negative results, evidence location, rollback condition and expiry of exceptions. For Harbor assign the mail owner by Friday. Use two test mailboxes and an internal sink representing the external destination. Confirm the unapproved rule is denied and recorded, and the approved archive receives only its designated mail.

Next simulate delayed log delivery and verify a data-health warning reaches a different channel. Ask the night shift to demonstrate its authority on a fictional case. If the archive fails, hold or queue authorised work while the specific grant is repaired. Retain the broader restriction.

### Measure a system over time

Use the six NIST Cybersecurity Framework functions as questions. They can run concurrently.

| Function | Question for Harbor | Evidence |
| --- | --- | --- |
| Govern | Who accepts a forwarding exception? | Signed owner and expiry |
| Identify | Which mailboxes and integrations exist? | Reconciled inventory |
| Protect | Can unauthorised forwarding occur? | Tested destination policy |
| Detect | Will we know when the policy changes? | Delivered alert and data health check |
| Respond | Can someone stop it tonight? | Timed exercise record |
| Recover | Can a user return without the rule? | Clean sign-in and mail delivery test |

Last month 90 of 100 mailboxes had the policy. Now 108 of 120 do. Coverage stayed at 90% and uncovered mailboxes grew from ten to twelve. Report both counts. Look at which twelve. A single finance mailbox may be more consequential than ten demonstration accounts.

Review urgent exceptions daily, compare assets and logging coverage weekly and schedule recovery and identity-loss drills with the owners. Pick a cadence that fits how quickly your system changes. Repeat after major releases and supplier changes.

## Practise

An external payroll supplier needs unrestricted forwarding for one week. Write a bounded alternative with a measurable exit.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Ask which fields, recipient and legal purpose are required. Prefer a controlled transfer of only the required records. If mail is justified, approve a specific sending mailbox and verified destination, restrict data scope, record transfers and schedule automatic expiry. Verify a permitted dummy transfer, a refused second recipient and a refusal after expiry. Obtain supplier retention and deletion commitments.

</details>

Mean response time fell from 30 minutes to five after changing the timer to start when an analyst accepts a case. Does it prove improvement?

<details class="check" markdown="1">
<summary>Compare your work</summary>

No. Queue delay has disappeared from the measurement. Record occurrence, availability, first notification, acknowledgement, containment and service return separately. Compare the same start and end points across similar severity groups and inspect long delays as well as averages.

</details>

## Check yourself

{% include drill.html id="harbor-programme" %}
