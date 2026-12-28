---
title: "Hunt for unapproved data movement"
kind: playbook
description: "Turn a suspicion into a falsifiable question, join sender and object records, and distinguish observed transfers from possible exposure."
level: Advanced
time: 20 min
lab: harbor
prereqs:
  - /cybersecurity/detection/correlation/
  - /cybersecurity/detection/thresholds/
  - /cybersecurity/platform/cloud/
next:
  - /cybersecurity/response/triage/
---

## The situation

The export alert dashboard is empty. Lea's mailbox still sent a message outside the company. A manager wants a yes or no answer to "did data leave?" One detector is looking at the wrong pile of events.

## The way through

### State a question that can fail

A **threat hunt** is a proactive investigation driven by a hypothesis. Try "during this exercise day, a forwarding rule created from the disputed session sent data to an external destination after that session was revoked." This specifies an identity, mechanism, outcome and time relation. A legitimate company archiving rule is an alternative explanation for an external send. Look for its approved destination and change record.

An **indicator** is a concrete sign such as a destination or file digest. A behaviour describes an action such as an automatic external forward after revocation. The same destination may serve many customers. A behaviour may recur at a different destination. Keep both views.

### Establish what the tables mean

For this exercise only, a successful mail action by a human with zero bytes and a rule object records creation. An automatic send has that rule as its actor. `outside` denotes an external mail destination. `new` denotes a device, whose ownership is still unknown.

```bash
python3 harbor.py "SELECT e.id, e.actor, e.action, e.result, f.object, f.destination, f.bytes_sent FROM events e LEFT JOIN effects f ON e.id=f.event WHERE e.sid='a2' OR e.actor='rule7' ORDER BY e.at"
```

Circle e10, e13 and e15. The first names the new object, the second ends the session and the third uses that object as its actor. e11 and e14 have zero bytes and explicit denials. e09 and e13 have missing effect fields. Unknown is not a measured zero. Keep these distinctions in the report.

### Build a repeatable join

Save this program beside `harbor.py`. Read the first part as a temporary table of rules created by the disputed session. The second part finds the session's revocation and follows each rule to its sends. The final comparison uses event time after revocation.

```python
import harbor

query = """
WITH rules AS (
    SELECT e.sid, e.at AS created, f.object AS rule
    FROM events e JOIN effects f ON e.id=f.event
    WHERE e.sid=? AND e.source='mail' AND e.action='forward'
      AND e.result='ok' AND f.bytes_sent=0
)
SELECT r.rule, revoke.at, sent.at, outbox.object, outbox.bytes_sent
FROM rules r
JOIN events revoke ON revoke.sid=r.sid AND revoke.action='revoke'
JOIN events sent ON sent.actor=r.rule AND sent.source='mail'
JOIN effects outbox ON outbox.event=sent.id
WHERE revoke.result='ok' AND r.created <= revoke.at
  AND sent.action='forward' AND sent.result='ok' AND sent.at > revoke.at
  AND outbox.destination='outside' AND outbox.bytes_sent > 0
"""

if __name__ == "__main__":
    db = harbor.database()
    print(db.execute(query, ("a2",)).fetchall())
    assert not db.execute(query, ("a1",)).fetchall()
```

Expect `[('rule7', '09:07', '09:09', 'M8', 800)]`. Replacing a2 with a1 is a negative control. It establishes that the filter matters. Real systems need separate creation and send event types, stable tenant-specific IDs, verified mail routing and handling for multiple revocations. Repeated joins can multiply a single send. Deduplicate on a trusted send ID before adding bytes.

### Write a bounded answer

"Mail reports 800 bytes sent externally for M8 at 09:09 by rule7, two minutes after revocation. We have no content classification or confirmation a person opened M8. R4 was separately served to an unfamiliar device. The bulk export was refused." Ask the data owner for classification and the mail team for recipient and delivery evidence. Limit access to message content.

Look for sibling rules, shared mailboxes, alternate forwarding methods and authorised archiving changes. Turn the behaviour into monitoring only after checking frequency, false positives, required fields and a named responder. Use a coverage matrix such as MITRE ATT&CK to organise behaviours and sources. A coloured square without a tested observation is still a gap.

## Practise

A collector outage erased the row for e10. What would the join return, and what other question can still find the outward send?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The join returns no rows because the rule origin is missing. Search the effect itself.

```bash
python3 harbor.py "SELECT event, object, bytes_sent FROM effects WHERE destination='outside' AND bytes_sent > 0"
```

e15 still reports M8 and 800 bytes. You can report the observed send while lowering confidence about who created the rule. Seek mail configuration history and provider audit records.

</details>

An auditor adds R4's 1,200 bytes to M8 and calls it a 2,000-byte external mail breach. Repair the statement.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Keep separate service, destination and evidence categories. Only the 800 bytes are labelled external mail. R4 went to the unfamiliar device. Confirm that device's owner and investigate both events without claiming the same destination or the total number of personal records.

</details>

## Check yourself

{% include drill.html id="harbor-hunt" %}
