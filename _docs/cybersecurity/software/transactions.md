---
title: "A refund under concurrency"
kind: playbook
description: "Revisit the first refund, reproduce a race with paper tokens and build a durable decision that survives duplicate requests."
level: Intermediate
time: 20 min
prereqs:
  - /cybersecurity/software/api/
next:
  - /cybersecurity/platform/cloud/
---

## The situation

Two workers receive the same approved return. Both look for an existing payout. Both see none. Each sends £45. This time nobody pressed the button twice. How can each check be correct while their combined decision is wrong?

## The way through

### Interleave two ordinary jobs

Draw columns A, B and shared store. Read the following rows across, keeping a finger on the last value each worker saw.

| Step | A | B | Store |
| --- | --- | --- | --- |
| 1 | Reads empty | | empty |
| 2 | | Reads empty | empty |
| 3 | Sends £45 | | empty |
| 4 | | Sends £45 | empty |
| 5 | Records paid | Records paid | paid |

A **race condition** makes the outcome depend on timing. The final store looks reassuring. The bank processed £90. A lock confined to one process cannot coordinate two machines.

### Put the one-time decision in shared storage

A **transaction** groups database changes so they commit together or are rolled back. A unique constraint on the return ID makes the database arbitrate competing claims. Save a pending instruction before any external call. The key must represent the approved return across retries. A new random key on every retry defeats that purpose.

```python
import sqlite3

def reserve(db, ref, amount):
    with db:
        cursor = db.execute(
            "INSERT INTO payouts VALUES (?, ?, 'pending') "
            "ON CONFLICT(ref) DO NOTHING", (ref, amount)
        )
        if cursor.rowcount == 1:
            return "reserved"
        old = db.execute(
            "SELECT amount FROM payouts WHERE ref=?", (ref,)
        ).fetchone()[0]
        return "repeat" if amount == old else "conflict"

if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE payouts (ref TEXT PRIMARY KEY, amount INTEGER, state TEXT)")
    for cents in (4500, 4500, 6000):
        print(reserve(db, "return8", cents))
    print(db.execute("SELECT * FROM payouts").fetchall())
```

Expect `reserved`, `repeat`, `conflict` and one pending row for 4,500 pence. Read the amount from trusted approval data in a real system. Bind the original payer, currency and tenant too. This sequential demonstration tests the uniqueness rule. Production code also needs durable storage, transaction isolation and handling for interrupted or busy transactions.

### Cut power at every arrow

**Idempotency** means repeating the same operation has the same intended effect. A local reservation alone cannot guarantee it at the bank. A worker reads pending instructions, submits the same durable reference to a bank supporting idempotency, checks the result and records settlement. A transactional outbox stores the work to be delivered alongside the business change in one transaction.

| Last completed step | Recovery decision |
| --- | --- |
| Approval saved, no instruction | Ensure creation of the instruction is part of the same transaction or reconcile missing instructions |
| Instruction committed, no send | Resume pending work using the saved reference |
| Bank may have paid, answer lost | Ask bank by reference and avoid a second independent payment |
| Bank paid, local update failed | Reconcile the settlement, record bank transfer ID and close once |

If the bank forgets references after a day, a two-day-old retry is unsafe without reconciliation. If there is no reliable status lookup or repeat guarantee, queue ambiguous cases for human review. Detect duplicate settlements per return, conflicting payees and oldest unresolved pending instruction. Keep a correction ledger.

For the distributed version, follow [Distributed Systems](/distributed-systems/) through failures and transactions.

## Practise

Add a fourth call using `return9` for the same amount. Predict the number of rows. Why would using amount instead of reference as the key lose money?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The fourth call should reserve a second row. Two legitimate customers can both return £45 lamps. Deduplicating by amount would withhold one customer's money. Conversely one return must keep the same key even when two workers see it.

</details>

A report shows one pending return after a crash and one matching settled bank payment. Write the next three actions.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Hold further sends for that reference. Confirm beneficiary, currency, amount and bank ID through the authorised reconciliation channel. Record the verified settlement with audit linkage and resume unrelated work. If any field disagrees, escalate the conflict before updating the record.

</details>

## Check yourself

{% include drill.html id="harbor-transactions" %}
