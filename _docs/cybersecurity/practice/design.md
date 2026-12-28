---
title: "Capstone two — defend a new branch"
kind: playbook
description: "Design a branch from a blank sheet, respond to two operational surprises and demonstrate which risks the design leaves open."
level: Advanced
time: 60 min
prereqs:
  - /cybersecurity/practice/exercise/
  - /cybersecurity/platform/containers/
  - /cybersecurity/networks/capacity/
  - /cybersecurity/software/files/
next:
  - /cybersecurity/reading-list/
---

## The situation

Willow is opening a branch tomorrow. Twelve staff use four shared tills and one packing printer. Customers need guest Wi-Fi. An external supplier maintains the printer remotely. A hosted ordering service accepts product photos and handles 60 orders per minute. Each order triggers a payment and one label. The branch can tolerate 30 minutes without checkout and five minutes of lost order history.

You can fund ten engineer-days before opening. The manager wants a go or no-go decision. You have authority to design and test a fictional environment. No real network access is needed.

## The way through

### Deliverable one, architecture and priorities

Draw people, devices, services, administration, backups and data movement. Mark the point where each identity is verified and where each policy is enforced. Name three failure scenarios with different consequences. Write an allowed flow table, its denied counterparts and the evidence you would collect.

For this exercise the hosted platform already provides verified sign-in, managed encryption, protected order journalling every two minutes and an existing central log store. Those features still need testing. Choose work from this estimate.

| Work | Days |
| --- | --- |
| Separate networks and verify traffic policies | 2 |
| Individual accounts, operator roles and recovery rehearsal | 2 |
| Review and constrain supplier access | 1 |
| Alert wiring and shift exercise | 2 |
| Timed restore and reconciliation | 2 |
| Isolated photo processing | 3 |
| Test printer queue limits | 1 |
| Brand the security dashboard | 2 |

State which feature can stay off. A control that misses the deadline is a launch dependency if the risky work continues.

<details class="check" markdown="1">
<summary>Compare one defensible design</summary>

Spend 2 + 2 + 1 + 2 + 2 + 1 = 10. Keep photo intake disabled at the service until an isolated path is ready. If launch requires photos, renegotiate scope or defer launch. Restrict the supplier to a time-limited, verified management session for the printer. Exclude direct public printer access. Require local supervision and record changes.

```text
Guests    -> internet only             no branch devices
Tills     -> hosted ordering over TLS  no guest or printer management
Print agent -> verified job service    outbound authenticated pull
Print agent -> printer                 label protocol only
Supplier  -> managed access service -> printer management during grant
Ordering  -> payment service           stable operation references
Services  -> restricted audit store    separate readers
Journal   -> isolated recovery store   independent restore authority
```

Include required managed DNS, time and update services with their own limits. Verify staff sessions end between users. Test a guest purchase, a denied guest print, a real dummy label and a denied supplier read of an order. Check logs at each enforcement point. Lost address confidentiality, duplicate payment and stalled checkout now have distinct prevention and response paths.

</details>

### Deliverable two, a live constraint

At opening the printer completes 40 labels per minute. The queue holds 300 and starts empty. A rushed operator proposes retrying every order whose label is late. Determine time to saturation and how to keep sales and funds safe. Then consider an independent alert that the supplier account was used ten minutes after its approved window.

<details class="check" markdown="1">
<summary>Compare the incident decisions</summary>

The queue grows by 20 per minute and fills in 15 minutes. A larger queue alone postpones the failure. Never replay an entire paid order to repair printing. Preserve durable label jobs and reissue only missing labels after checking job status. Add approved capacity or throttle intake with a customer-visible delay and a bounded manual queue. At 30 accepted per minute it takes another 30 minutes to drain a full queue. Protect customer addresses in any manual process.

Have the management owner end disputed supplier access, preserve session and printer changes, check whether the record was a delayed event and inspect device activity. Verify the supplier through a known channel. Keep management separate from ordinary print jobs. Reopen remote access only after a fresh scoped grant and denial test at expiry.

</details>

### Deliverable three, launch decision

A dry run takes 8 minutes to obtain recovery access, 12 to restore, 6 to replay the journal and 7 for business checks. The **journal** is complete through four minutes before failure. Write a launch memo with the measured result, blockers, a named decision owner, evidence required to reverse the decision and your first week's tests.

## Practise

Decide whether the branch can open under the stated promises. Give a concrete retest and escalation path.

<details class="check" markdown="1">
<summary>Compare your work</summary>

The four-minute recovery point meets the five-minute target in this drill. The 33-minute service recovery misses 30. Hold full launch under these commitments. Have the recovery lead prepare verified access before the exercise, test it under identity-provider loss and repeat from a cold start. Cutting access time to four minutes would yield 29 minutes if other times hold, with little margin. Measure several full runs. Resolve print capacity and disputed supplier access separately. The business owner must explicitly approve any revised commitment with affected parties.

During week one check daily access expiry and logging health, compare queue growth with expected load, run a lost-device drill and verify a sample restore. Revisit photo intake only with a tested resource budget, isolation and publication checks.

</details>

Grade your portfolio with one point for each item below. Repeat any failed decision using the linked lesson.

<details class="check" markdown="1">
<summary>Compare your work</summary>

1. Data flow with boundaries and owners from [threat modelling](/cybersecurity/foundations/boundaries/).
2. Explicit permissions including expiry from [identity](/cybersecurity/identity/permissions/).
3. Required and denied flows from [segmentation](/cybersecurity/networks/segmentation/).
4. Protection of shared workstations from [hardening](/cybersecurity/endpoints/hardening/).
5. Isolated input plan from [untrusted files](/cybersecurity/software/files/).
6. Supplier and service permissions from [cloud access](/cybersecurity/platform/cloud/).
7. A tested signal and missing-data alert from [telemetry](/cybersecurity/detection/telemetry/).
8. A queue and replay calculation from [capacity](/cybersecurity/networks/capacity/).
9. Service and data recovery evidence from [restoration](/cybersecurity/response/recovery/).
10. An honest launch decision with unresolved risk and named owner from [prevention](/cybersecurity/response/programme/).

For a second run assume the supplier manages five branches through one identity. Narrow grants per branch, check cross-branch access, and expand the incident scope to every branch reachable during the disputed session.

</details>

## Check yourself

{% include drill.html id="harbor-design" %}
