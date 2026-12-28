---
title: "The first fifteen minutes"
kind: playbook
description: "Run a timed triage, choose containment under uncertainty and write a handover the next responder can use."
level: Advanced
time: 16 min
prereqs:
  - /cybersecurity/detection/telemetry/
  - /cybersecurity/endpoints/processes/
next:
  - /cybersecurity/response/evidence/
---

## The situation

A clerk reports unreadable invoices. Endpoint monitoring reports 380 writes from a viewer's child. Two other clerks are still editing the shared folder. The backup dashboard is green. The branch manager asks you to restart the file server.

## The way through

### Assign the work before the clock starts

An **incident** is a security event or set of events that jeopardises the organisation or requires a coordinated response. **Triage** is deciding how urgent it is and who should act. Severity reflects potential harm, spread, criticality and time pressure. Confidence reflects the quality of the evidence. You can have low confidence about a cause and high urgency about a spreading effect.

For a practice shift assign an incident lead, a technical responder, a recorder and a business contact. One person can play several roles. Identify who may isolate devices, suspend writes and approve service return. Agree on a trusted communication channel in case company email is affected.

### Minute 0 to 3

Open a case with UTC time and a reference. Ask which devices, exact file names or labels, last known successful access, and whether new failures are appearing. Avoid copying customer content into chat. Request a second view from the storage owner. Compare the affected host's process tree with the [process exercise](/cybersecurity/endpoints/processes/).

Mark confirmed observations separately from suspicion. "At 10:02 three files fail to open. The viewer’s child process on desk made 380 writes in a minute. Several writes can touch the same file. The number of affected files is unknown. Active destructive changes possible." A green backup icon says nothing about whether restoration works.

### Minute 3 to 8

**Containment** limits further harm. Choose the smallest action likely to stop active damage and measure whether it worked. In this exercise the responder has explicit authority to isolate an office workstation and the storage owner can pause share writes.

| Observation | Decision | Proof and cost |
| --- | --- | --- |
| Destructive writes local to desk | Isolate desk to limit spread. Have the authorised responder contain the offending process under the endpoint incident procedure | Verify local changes stop and remote access is blocked separately. The clerk loses service |
| Share changes continue under one account | Constrain that account and end applicable share sessions | Verify write rate and service impact, others may use the account |
| Multiple independent writers changing many folders | Escalate to storage owner for broader write hold | Verify change stream stops, activate manual order process |

**Try a split decision.** Desk is disconnected. The share reports no new changes, yet the endpoint reports 70 more writes to unrelated invoices and two more failed opens. Has containment worked?

The network barrier may have limited spread. A program already running can still damage the local disk. Escalate continuing damage immediately to the endpoint lead. Verify process containment and local file activity using a working endpoint sensor. Independently check the share’s change stream and other writers. If isolation cuts off the endpoint sensor, record local containment as unknown and escalate for authorised local verification. A silent sensor cannot count writes.

Capture volatile context through approved tools when feasible. Do not delay urgent containment to collect perfect evidence. Avoid routine reboot or deletion, which can lose state. For clinical, industrial or other safety systems follow the safety owner's emergency procedure. Unplanned isolation can itself endanger people.

### Minute 8 to 15

Check peer devices, related identities and recent backups from a separate trusted management path. Protect backup administration. Look at delivery and outbound transfers as well as file damage. A file recovery alone cannot settle disclosure.

Write an update with a precise next review time.

> 10:12 UTC, case H7. Three invoices confirmed unreadable. Desk isolated at 10:06. Shared writes continue from a second identity. Storage lead is restricting the affected share and will confirm the result at 10:15. Sales is using the manual queue. Cause and external disclosure remain under review.

Notify security leadership, privacy, legal, insurers and relevant business owners according to the incident plan. Record when the organisation became aware and who owns any notification deadlines. Requirements depend on jurisdiction, contracts and data involved. Avoid public attribution or unsupported reassurance.

## Practise

Set a fifteen-minute timer. At minute six learn that the second writer is an authorised recovery worker. At minute nine learn it has no current ticket. Write both decision changes.

<details class="check" markdown="1">
<summary>Compare your work</summary>

At six, distinguish identity from activity. Check job scope, destination and change approval while maintaining protections. At nine pause the disputed recovery job through its owner and protect the recovery store. Compare job configuration, access history and a sample of affected files. Resume only after authority, input integrity and impact are verified. Record who authorised each change.

</details>

The write count reaches zero immediately after desk isolation. Can you close?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Verify that the storage sensor still receives harmless known events, scope other accounts and hosts, check for queued jobs, and assess data integrity and possible disclosure. The drop supports containment on one path. Recovery and investigation remain open.

</details>

## Check yourself

{% include drill.html id="harbor-triage" %}
