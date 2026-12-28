---
title: "Restore a shop you can trust"
kind: playbook
description: "Choose a clean recovery point, restore a real disposable database, reconcile payments and decide when to reopen."
level: Advanced
time: 22 min
prereqs:
  - /cybersecurity/response/evidence/
  - /cybersecurity/endpoints/patches/
  - /cybersecurity/software/transactions/
next:
  - /cybersecurity/response/programme/
---

## The situation

At 10:00 the shop shuts down after unexplained file changes. The newest backup is from 09:55. Changes may have begun at 09:37. Management promises reopening within an hour with at most fifteen minutes of lost orders. Can you keep both promises?

## The way through

### Set two clocks

The **recovery time objective** (RTO) is the target time to restore a service. The **recovery point objective** (RPO) describes the tolerable gap in recoverable data before interruption. A twelve-minute restore of yesterday's copy can meet the time target and miss the data target by nearly a day.

Put the outage at 10:00. Draw snapshots at 09:00, 09:30 and 09:55. The last may contain damage. Treat 09:30 as a candidate subject to verification, since the true start may be earlier. That leaves a thirty-minute gap. A protected independent order journal verified through 09:52 could reduce the gap to eight minutes. Validate its entries for business legitimacy before replaying them.

### Protect a copy from the same failure

A replica can promptly copy bad changes. A synchronised folder can propagate deletion. Keep multiple versions, a separately administered copy protected against modification or deletion during retention, and a recovery path independent of the damaged identity system. Test access to encryption keys, backup catalogues and clean installation material. A backup inaccessible when the usual identity provider is down cannot meet the promise.

**Eradication** removes the cause and remaining unauthorised access. Rebuild affected systems from verified sources, correct the failed control, revoke affected credentials and inspect scheduled jobs, rules and service grants. Restoring data into a still-compromised environment can repeat the loss immediately.

### Restore a disposable shop

Save and run the following locally. SQLite's backup operation copies a consistent database to a separate file. The dummy recovery target begins empty. The protected journal supplies one duplicate and one additional payment, both in pence.

```python
import sqlite3
from tempfile import TemporaryDirectory
from pathlib import Path

def replay(db, ref, amount):
    old = db.execute("SELECT amount FROM paid WHERE ref=?", (ref,)).fetchone()
    if old is None:
        db.execute("INSERT INTO paid VALUES (?, ?)", (ref, amount))
    elif old[0] != amount:
        raise ValueError("settlement disagrees")

if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        path = Path(folder) / "snapshot.db"
        live = sqlite3.connect(":memory:")
        live.execute("CREATE TABLE paid (ref TEXT PRIMARY KEY, amount INTEGER)")
        with live:
            replay(live, "R4", 4500)
        snapshot = sqlite3.connect(path)
        live.backup(snapshot)
        snapshot.close()
        live.close()

        clean = sqlite3.connect(":memory:")
        source = sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)
        source.backup(clean)
        source.close()
        assert clean.execute("PRAGMA integrity_check").fetchone() == ("ok",)
        with clean:
            for entry in [("R4", 4500), ("R9", 3000)]:
                replay(clean, *entry)
        print(clean.execute("SELECT count(*), sum(amount) FROM paid").fetchone())
        clean.close()
```

Expect `(2, 7500)`. The duplicate did not double the money. Change the second R4 amount in the journal to 4600. The program stops with `settlement disagrees`. This is a reconciliation task. Never pay again merely to make a restored database agree. The demonstration uses the same computer for convenience. It offers no disaster isolation.

### Decide when to reconnect

Suppose trusted rebuild takes 20 minutes, restore 12, journal reconciliation 11, checks 10 and staged reopening 12. Sequentially that is 65 minutes. The target is missed by five. Prepare a clean environment ahead of time or overlap independent work after identifying dependencies. Never silently delete the checks to make the arithmetic work.

During isolated verification compare manifest, record counts, settlement totals and owners. Test a new dummy order, a denied cross-account read and delivery of a harmless alert. Obtain business and technical approval. Reopen to a small group, monitor errors, unexpected grants and file changes, and stop on renewed damage or accounting disagreement. Continue privacy assessment even after availability returns.

## Practise

Your journal is complete to 09:52 except for an unexplained gap from 09:33 to 09:38. Can you claim eight minutes of lost data? How do you close the gap?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The latest timestamp does not establish continuous coverage. Compare sequence numbers and independent order or bank records. Hold conflicting orders for review. Without proof of continuity, the last fully supported point could be 09:33 or earlier, missing the fifteen-minute objective. Report the uncertainty and use the manual order queue until resolved.

</details>

Rehearse a second interruption during recovery. What should happen if replay runs twice?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Repeat the journal loop before the final print. The total remains 7,500 and the row count remains two. For side effects outside SQLite, such as customer notifications and actual payments, use durable operation IDs and reconcile downstream state as in the refund lesson.

</details>

## Check yourself

{% include drill.html id="harbor-recovery" %}
