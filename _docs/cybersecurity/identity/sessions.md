---
title: "After the password reset"
kind: playbook
description: "Distinguish a browser session, delegated access and a mailbox rule. Prove which ones survive each response."
level: Beginner
time: 15 min
prereqs:
  - /cybersecurity/identity/permissions/
next:
  - /cybersecurity/networks/paths/
---

## The situation

At 09:07 an administrator signs out the unfamiliar device. At 09:08 that device is refused. At 09:09 another message still leaves the mailbox. Was signing out broken?

## The way through

### Give each permission a physical shape

Draw three rectangles. Inside the first put a coat-check ticket. Once a browser signs in, it can carry a secret session identifier in a **cookie**, a small value the browser stores and sends back on matching requests. The server checks the ticket against its session records. If possession alone is sufficient, anyone holding it can use it. Never include the ticket in logs. Harbor's `a2` is a separate correlation label.

Inside the second put a written permission for a calendar app to read mail. With **OAuth**, a user or administrator can grant a client limited access. A **scope** describes what it may request. A token is a value a service accepts as evidence of authority. A short-lived access token is what the client presents. A longer-lived refresh token may let it ask for new access tokens. Check the client identity, intended service, scope, expiry and consent record. A calendar that needs free times has little reason to read every message.

Inside the third put a standing instruction, "send a copy of each incoming message outside". The mail server runs this whenever mail arrives. It does not need the original browser to return.

### Cross out one rectangle at a time

Change the password on your drawing. You have changed what works at the next password check. Which rectangles explicitly consulted it? None. Some providers revoke sessions and grants during a reset. Confirm their behaviour and propagation time before drawing a line through anything.

```bash
python3 harbor.py "SELECT id, at, actor, action, result, sid FROM events WHERE sid='a2' OR actor='rule7' ORDER BY at, id"
```

Circle the IDs of the first forward, the denied receipt and the automatic forward. You should have `e10`, `e14` and `e15`. Match each ID to the `event` column of the effects table. Use that shared label even if the two reports arrive in different orders.

```bash
python3 harbor.py "SELECT * FROM effects WHERE event IN ('e10','e14','e15') ORDER BY event"
```

At 09:04 session a2 created rule7 under Lea's account. In this simplified mail log, `forward` with zero bytes and a rule object means creating a rule. A later `forward` with a message object and positive byte count means the rule actually sent a message. At 09:07 ops revoked a2. At 09:08 an attempted receipt read sent zero bytes. At 09:09 rule7 forwarded M8, 800 bytes to outside. The refusal is consistent with revocation. The log gives no reason for it. Ask for the application’s decision reason or compare the revoked session with a fresh authorised session reading the same receipt under otherwise identical conditions. The separate instruction remained. There is no evidence here of an OAuth grant. Checking for one is a scoping step.

To see the difference, [replay the records](/cybersecurity/detection/telemetry/#rewind-the-analysts-clock). At 09:09 compare the last line with **Session a2** selected and the last line with **Session and its rules** selected. The second view can follow the instruction after the browser has lost its authority.

### Close the actual paths

From a trusted admin channel preserve the rule definition, destination, author, time and relevant audit history. Disable disputed forwarding promptly. Revoke affected sessions and delegated grants, check enrolled factors and recovery contacts, and replace compromised credentials. Contact the owner independently. Review messages sent or moved, deleted notices, external shares and the time from first possible access to containment.

Test with dummy messages and authorised test accounts. Old session denied, fresh legitimate session succeeds, controlled mail arrives locally without an external copy, old client cannot renew. A self-contained token may remain acceptable until expiry unless the resource checks a revocation list or equivalent. Keep monitoring through that window. If forwarding persists, inspect organisation-wide mail routing and queued messages before declaring the account compromised again.

## Practise

Draw the timeline again including a1. Which session deserves review even though it is familiar? How would you avoid locking out the legitimate user?

<details class="check" markdown="1">
<summary>Compare your work</summary>

e20 is a successful read from a1 after a2 was revoked. A targeted revocation left a1 working. Familiarity is weak evidence. Verify the owner independently, arrange a trusted route back, and revoke all sessions if exposure cannot be bounded. Compare subsequent sign-ins with the expected device and inspect any new grants. Disabling a2 alone never promised a full sign-out.

</details>

An old client receives a denial at renewal but continues reading for eight minutes. Name two measurements.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Record the access token's expiry from trusted service metadata and the last successful API decision for that client. Compare both with the revocation time. Success beyond the expected limit calls for investigation of other grants, cached decisions and clock errors. Never collect the raw token for convenience.

</details>

## Check yourself

{% include drill.html id="harbor-sessions" %}
