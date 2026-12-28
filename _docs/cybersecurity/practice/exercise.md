---
title: "Capstone one — a disputed account"
kind: playbook
description: "Run a timed incident from a partial report through containment, notification and recovery. Submit a written decision before each new observation."
level: Advanced
time: 45 min
prereqs:
  - /cybersecurity/practice/cases/
next:
  - /cybersecurity/practice/design/
---

## The situation

You are shift lead at a different shop, Willow. It is 14:05 UTC. A customer says an invoice went to an ex-employee. The customer has three current buyers and one former buyer, Kai. Leaving staff keep access to historical payslips through a separate service. Finance wants all four identities disabled immediately.

## The way through

### Round one, ten minutes

Only the following exercise records are available. W is a workspace. Here the buyers group may receive customer invoices only while membership is active. A grant ending at 14:00 ceases to be valid then. Notification jobs can retain a recipient between creation and delivery.

```text
13:54   W1  buyers group contains Kai, Rin, Bo and June
13:58   N7  invoice I2 queued for buyers, four recipients captured
14:00   W1  remove Kai from buyers, effective immediately
14:01   ID  Kai invoice session revoked
14:02   W1  Kai interactive read of I2 refused
14:03   N7  four delivery attempts
14:05   W1  customer support opens case
```

Write your first update. Include at least two hypotheses, the data you would preserve, a reversible action and what you would keep running. Give a deadline for the next update.

<details class="check" markdown="1">
<summary>Compare the first decision and open round two</summary>

An old recipient list and a still-active independent mail grant could both explain the report. A refused interactive read weighs against one path. Four attempts cannot establish four deliveries. Preserve N7 payload metadata, **membership** history, session revocation, delivery status and any similar pending notifications. Have the notification owner hold related sends for W1, with a verified manual route for urgent invoices. Keep current buyers and the independent payslip service available unless further evidence changes the scope. Give the customer contact a 14:15 update time.

New records arrive at 14:11.

```text
N7 delivered 14:03 to Kai, Rin and Bo. June temporary failure, retry pending.
N7 worker version 6 used its saved list. No new membership check recorded.
N8 created 14:04 for W1 captured three current buyers, held.
W2 has 18 pending jobs under the same worker version.
I2 contains a delivery address and a negotiated price.
```

</details>

### Round two, fifteen minutes

Count confirmed deliveries, known unintended recipients and potential impact outside W1. Decide what to tell the privacy lead. Specify how a retry should behave if June leaves before it runs. Write a detection rule in plain language including its join fields and time comparison.

<details class="check" markdown="1">
<summary>Compare the scope and open round three</summary>

Three deliveries are confirmed, including one to a former buyer. The address and price warrant restricted privacy and contractual review. There is no proof the recipient opened the invoice. The 18 pending W2 jobs are a scope question. They are neither 18 confirmed disclosures nor necessarily 18 different recipients.

Compare each actual recipient with membership for the matching workspace and invoice at send time. Join on stable recipient and workspace IDs and use the membership start-inclusive, end-exclusive interval. Check removal events arriving late and flag missing history separately. Inventory jobs already delivered since deployment of version 6. Expand the hold to stale or unverifiable jobs as authorised. Recheck current authority at each send including June's retry. Suppress previously completed deliveries using a per-job recipient key.

At 14:22 the worker team offers this staging report.

```text
Case A   active throughout            delivered once
Case B   left before creation         refused
Case C   left while queued            refused
Case D   membership service timeout   delivered from saved list
Case E   unchanged retry after success delivered twice
```

</details>

### Round three, twenty minutes

Write an acceptance decision for the release. Include a failure-mode policy, a duplicate control, positive and negative tests, monitoring and a concise business update. Keep it under 150 words. Compare only after you have a complete answer.

## Practise

Decide whether to release and produce your final handover.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Hold the release. D permits disclosure when membership is unknown. E duplicates deliveries. Queue uncertain jobs with deadlines and operator review. Verify active membership for the workspace at every attempt, keep one durable delivery identity per job and recipient and reconcile uncertain outcomes with the relay. Retest A through E and an account active in another workspace only. Monitor denied stale recipients, duplicate deliveries and queue age.

"As of 14:25 UTC we have confirmed one invoice delivery to a former buyer at 14:03. Confirmation arrived at 14:11. Opening is unknown. We have paused affected notifications, kept verified manual delivery available and requested privacy review. The worker owner is checking historical sends across workspaces and fixing two failed tests. Next update at 14:45."

</details>

Score the exercise out of ten. Award two each for evidence, containment, scope, release criteria and communication. What is an automatic reason to retry?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Retry if you claimed delivery from attempts alone, disabled unrelated access without justification, released despite D, or omitted the privacy assessment. For full credit include time, owner and verification in each decision, plus an explicit limit on what the records show. A strong technical diagnosis cannot compensate for an unsafe release.

</details>

## Check yourself

{% include drill.html id="harbor-exercise" %}
