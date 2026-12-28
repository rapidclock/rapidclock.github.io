---
title: "Who may do what?"
kind: playbook
description: "Build a permission table, find dangerous combinations and remove access without interrupting approved work."
level: Beginner
time: 15 min
prereqs:
  - /cybersecurity/foundations/lab/
  - /cybersecurity/identity/sign-in/
next:
  - /cybersecurity/identity/sessions/
---

## The situation

Tom needs to request refunds in the morning and approve someone else's requests in the afternoon. His manager adds the second role at 09:00. At 09:01 both jobs work. What third job did Tom acquire?

## The way through

### Write a sentence before choosing a role

**Authorisation** decides whether a particular action on a particular object is allowed. Complete the sentence "At this time, this principal may perform this action on this object under these conditions." A **principal** is an account or service that can act. In this shop the account `batch` runs automatic jobs. A **role** bundles permissions for a job. A **grant** gives a principal a permission or role, often with a scope and expiry.

Look at `python3 harbor.py grants` from the [lab](/cybersecurity/foundations/lab/). Freeze the exercise clock at 09:30. Expiry is exclusive, so a grant ending at 10:00 is already invalid at 10:00.

| Principal | Resource | Active permissions at 09:30 |
| --- | --- | --- |
| lea | R4 | read |
| mia | R9 | read |
| tom | refund | request and approve |
| batch | archive | write |
| al | R4 | none, expired at 08:00 |

**Least privilege** means giving each principal only the actions, objects and duration required. Remove approval entirely and Tom cannot cover his shift. Let the two roles add up without a further check and he may approve his own refund. A missing condition on the object caused the problem.

### Make the hidden combination visible

```bash
python3 harbor.py "SELECT principal, resource FROM grants WHERE expires > '09:30' AND role IN ('request','approve') GROUP BY principal, resource HAVING count(DISTINCT role)=2"
```

`WHERE` first removes expired and unrelated rows. Make piles by person and resource. `DISTINCT` counts each role once even when granted twice. `HAVING` tests each resulting pile. Only `tom | refund` survives. Change the time to 10:00 and no row survives. The string comparison works because the exercise uses zero-padded times on one day. Real grants need dates and a shared clock.

### Enforce the business rule

**Separation of duties** divides sensitive work so one principal cannot complete it alone. Save the requester with the return. At approval time fetch the original requester from trusted storage, verify current approval rights and reject an equal requester. Perform the check and update together so a change cannot slip between them. Use a durable staff identity if the same person can hold two accounts.

Test four slips. Tom approves Lea's request at 09:30, allowed. Tom approves his own, denied. Tom approves Lea's at 10:00, denied. Mia without approval rights tries at 09:30, denied. An absent requester means stop for review. **Default deny** makes missing evidence a reason to withhold access.

### Remove a person from a job

At a transfer, compare intended role with effective rights from direct grants, groups and temporary exceptions. Remove obsolete paths, invalidate cached permissions and test with a controlled account in the old and new jobs. Monitor successful approvals after expiry as well as refused attempts. Preserve the decision, policy version and stable identity for review.

## Practise

At 10:00 Tom has a still-open browser displaying Approve. Sketch a test that distinguishes a stale button from a stale permission. Then handle a monthly exception.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Use a dummy pending request in the practice design. At 09:59 verify a different person's request can be approved. At 10:00 submit a fresh dummy request through the old session. Check the server decision and unchanged record. A visible button with denial is a display problem. A changed record means enforcement failed. For monthly cover use a separately approved time-bounded grant, log each use and repeat the expiry test.

</details>

Find every live reader of R4 at 07:59 and 09:30.

<details class="check" markdown="1">
<summary>Compare your work</summary>

```bash
python3 harbor.py "SELECT principal FROM grants WHERE role='reader' AND resource='R4' AND expires > '07:59' ORDER BY principal"
```

Expect al and lea, then only lea at 09:30. The lab assumes all grants already started. In a real review also test start time, membership changes and explicit restrictions.

</details>

## Check yourself

{% include drill.html id="harbor-permissions" %}
