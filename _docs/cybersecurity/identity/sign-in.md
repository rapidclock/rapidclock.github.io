---
title: "Passwords, passkeys and recovery"
kind: playbook
description: "Set up an account that can survive both a stolen password and a lost phone, then test the recovery path."
level: Beginner
time: 16 min
prereqs:
  - /cybersecurity/identity/messages/
next:
  - /cybersecurity/identity/permissions/
---

## The situation

Lea uses a long unique password and a phone prompt. She leaves her phone on a train. Support offers to disable the prompt after she supplies a date of birth and an order number. Both appear in a delivery dispute email. How much protection does that phone actually buy?

## The way through

### Trace every way in

**Authentication** is the act of checking a claim of identity. Draw two roads to the same account. The front one asks for a password and an approval. The back one asks support to replace the phone. Walk the easier road. Anyone who can satisfy it can change what the stronger road checks.

A password is something you know. A device holding a private key is something you have. A fingerprint can locally unlock that device. **Multi-factor authentication** (MFA) combines distinct factor types. Two passwords still depend on knowledge. A password manager can create a different long random password per service, so a leak at one site does not expose another. Protect the manager and its recovery procedure as carefully as your main email.

### Why the type of second factor matters

Imagine typing a six-digit code into a page that looks familiar. The digits cannot tell which page received them. A time limit reduces how long they work. A prompt with a number to match reduces accidental approvals. Both still rely on your judgement about who is asking.

With a **passkey** the device holds a private signing key. The service keeps the corresponding public key. The service sends a fresh challenge. A private key makes a signature, while the public key lets the service check it. After a local unlock, the device signs a response tied to the service identity through the browser. A different website cannot simply ask the browser to use Harbor's key for it. A fresh challenge prevents yesterday's signed answer from being a useful login today. A fingerprint used to unlock the key stays local in this arrangement.

Some passkeys synchronise across devices. Include the sync account and its recovery in the drawing. Two copies that vanish when the same cloud account is locked may leave you stranded. A separate hardware key can give an independent way back.

### Rehearse without locking yourself out

Use a practice account you control or work through the following on paper. Keep an existing trusted session and recovery method until the new ones are checked. Follow your organisation's account policy.

1. Open security settings from a saved, verified address. Inventory sign-in methods, recovery email and phone, authorised devices and connected applications. Record labels only. Keep secrets off your worksheet.
2. Enrol a phishing-resistant method where supported. Add an independent backup, such as a second registered hardware key kept securely elsewhere. Store any single-use recovery codes in a protected location separate from the phone.
3. In a second browser window that starts signed out, check the primary method, then the backup. Confirm the expected sign-in notification reaches a channel you still control. If either fails, keep the original method while you resolve it.
4. On paper cross out the phone and everything stored only on it. Trace the surviving road. Remove obsolete methods only after checking a working replacement. Retire a missing device and invalidate its sessions promptly using a trusted device or verified support.
5. For the help desk, require a documented identity check using previously established records and an independent reviewer for sensitive resets. Notify the former trusted contact, monitor new enrolments and restrict high-value actions during recovery.

### Read a suspicious sequence

`factor removed → new device registered → payment changed` in six minutes deserves rapid attention even when every step says success. Compare support ticket, staff identity and prior account contact. Pause the payment if disputed. Record failures too, but avoid automatic permanent lockouts that let someone else deny the owner access.

## Practise

Mia has a phone passkey, recovery codes photographed on that phone, and a recovery mailbox signed in only on the phone. Draw the dependencies. Suggest two changes, then test one failure at a time.

<details class="check" markdown="1">
<summary>Compare your work</summary>

All three roads run through the phone. Register and test a separate key. Generate a fresh set of recovery codes, invalidate the photographed set and protect the replacement separately. Simulate loss by putting the phone aside with the original session still open. Check that an independent device can use the spare key. Now assume the key is lost too and verify access to the sealed recovery method without publishing or consuming a code unnecessarily.

</details>

The employee denies making a reset recorded under a support agent's name. Which records matter?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Preserve reset time, agent account, case reference, verification steps, enrolment and notification history. Use a known channel to contact the employee. Suspend disputed changes and review sessions and grants. The agent account label alone cannot distinguish an error, impersonation or an agent account compromise.

</details>

## Check yourself

{% include drill.html id="harbor-sign-in" %}
