---
title: "Who can make a bucket public?"
kind: playbook
description: "Evaluate effective cloud permissions, separate administration from data access and investigate an exposure without assuming a download."
level: Intermediate
time: 16 min
prereqs:
  - /cybersecurity/identity/permissions/
  - /cybersecurity/endpoints/protection/
next:
  - /cybersecurity/platform/secrets/
---

## The situation

Harbor stores invoices in a **bucket**, a named container for objects such as files. The dashboard says public access is blocked today. A support ticket includes a screenshot of an invoice that a stranger could read yesterday. Which history do you need?

## The way through

### Draw two paths

The **control plane** changes the service itself, including its policies, identities and audit configuration. The **data plane** handles operations such as reading one invoice. A provider may log management changes by default while object reads need separate configuration. If yesterday's reads were never captured, switching on logging today cannot reconstruct them.

On paper give the storage operator permission to change policy and no direct read permission. Give the billing worker read permission within `invoices/` and no control-plane access. Could the operator still gain a route to data? A person able to grant themselves read access has indirect power. Protect policy edits with review and independently enforced limits.

### Evaluate a fictional policy

Providers differ in how identity policies, resource policies, organisation restrictions and public access controls combine. Use this explicit model. A matching prohibition wins. Otherwise at least one applicable grant is required. The public block removes anonymous grants only. A signed link embeds time-limited authority in a URL. The block does not remove a valid signed link that acts under the authority of a signer.

| Time | Change | What becomes possible? |
| --- | --- | --- |
| 08:00 | Billing can read invoices, public block active | Billing reads |
| 08:12 | Public block disabled | Existing grants unchanged |
| 08:15 | Anonymous read granted on invoices | Anonymous reads become possible |
| 08:25 | Public block restored | Anonymous path closed, underlying grant remains |
| 08:32 | Anonymous grant removed | Latent exposure removed |

Shade 08:15 up to 08:25 on a timeline. That is ten minutes of possible anonymous exposure assuming immediate enforcement. Now add a signed link issued at 08:05 expiring at 09:05. It may explain a read at 08:45. Check the provider's revocation semantics and cache behaviour before promising a cutoff.

### Build a test matrix

```python
def read(actor, invoice, block, public, suspended):
    if suspended or not invoice:
        return False
    return actor == "billing" or (public and not block and actor == "guest")

if __name__ == "__main__":
    for block, public in [(True, False), (False, False),
                          (False, True), (True, True)]:
        print(block, public, read("guest", True, block, public, False))
    assert read("billing", True, True, False, False)
    assert not read("billing", True, False, True, True)
    assert not read("billing", False, False, True, False)
```

Read the last boolean in each printed row. Only the third permits the guest. Change suspension to true and the prohibition wins even there. This miniature evaluator covers direct billing and anonymous access only. Add signed links, cross-account access and service integrations to a real review.

### Work the incident

Preserve versioned policy, change identity, source role, effective times and the previous configuration. Contain through the provider's approved public access controls and remove the overly broad grant. Check signed links, replicas and caches separately. Keep a record of any interruption to legitimate billing.

Collect object-read decisions, bytes, object versions and distribution logs. Count distinct sensitive objects delivered, distinguish failed attempts and state gaps. Involve privacy and the data owner. Enforce public restrictions above individual projects where feasible, require reviewed infrastructure changes and alert when public protection or auditing is weakened.

## Practise

At 08:19 a read record shows object I4, anonymous, 200 and 840 bytes sent. At 08:20 I4 appears again. At 08:21 I7 gives 403. Describe the evidence without inflating the count.

<details class="check" markdown="1">
<summary>Compare your work</summary>

There are two reported successful reads of one distinct object if the second also succeeded, and one refused read of I7. Check the second outcome and object versions. At minimum I4 was served once. These records do not establish how many people received copies or whether gaps hide other activity.

</details>

A new rule blocks every read, including billing. What makes a safe rollback different from restoring the old public policy?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Keep the public prohibition. Restore the narrow billing grant through review, verify one dummy invoice works for billing and fails for a guest, and check that billing cannot change bucket policy. A service restoration should not recreate yesterday's exposure.

</details>

## Check yourself

{% include drill.html id="harbor-cloud" %}
