---
title: "A convincing email"
kind: playbook
description: "Read a payment request from the receiving side, check what the mail system verified and stop a fraudulent change without losing evidence."
level: Beginner
time: 14 min
prereqs:
  - /cybersecurity/foundations/boundaries/
next:
  - /cybersecurity/identity/sign-in/
---

## The situation

At 16:48 an email from "Pia, accounts" arrives in the thread about a £6,200 lamp shipment. It quotes the order correctly, asks you to change the bank account before closing time and provides a number to call. The spelling is perfect. What would you check first?

## The way through

### Remove the pressure

A request that tries to steer a person into disclosing information or taking an unsafe action is **social engineering**. In a deceptive message it is commonly called **phishing**. In payment fraud the valuable action can be a bank edit. There may be no file or link to detect.

Pause the change. Look up the supplier number in the approved directory as it stood before the request. Ask the known contact to confirm the order and the proposed change through the normal process. Use a separate approver for the payment. The number in the message, a reply to the thread and a new number supplied in a follow-up all depend on the same source.

### Read what the receiving system saw

In a mail client, *Show original* or *View message details* exposes headers, the routing and identity fields attached to a message. Use this fictional extract. Only trust authentication results added by your own receiving service. A message can carry other text that looks similar.

```text
From: "Pia, accounts" <pia@harbor.example>
Reply-To: pay@billing.example
Authentication-Results: inbox.harbor.example
  spf=pass smtp.mailfrom=billing.example
  dkim=pass header.d=billing.example
  dmarc=fail header.from=harbor.example
```

A domain is the part of a mail address after `@`. It names the organisation or service responsible for that address. A digital signature lets the receiver check that a holder of a particular signing key vouched for the signed content.

Cover the display name. The visible sending domain is `harbor.example`. A normal reply goes to `billing.example`. A ticketing system could legitimately do that. Now read the three results one at a time.

1. **SPF** asks whether the connecting mail server is allowed to send for the envelope domain, here billing. A pass says nothing on its own about the address Pia shows you.
2. **DKIM** checks a domain's digital signature over selected headers and message content. Billing signed this one. A valid signature can accompany a dishonest instruction.
3. **DMARC** checks whether at least one passing method aligns with the visible From domain under the sender's alignment rules. Neither billing identity matches harbor here. A failure is a reason to investigate. Forwarding and mailing list edits can also break authentication.

If the mail terms feel unfamiliar, follow one letter through [Email](/networking/services/email/). Imagine all three results now pass for Harbor. An intruder using Pia's genuine mailbox could produce precisely that result. Keep the independent payment check.

### Act according to what happened

| What the recipient did | First action | Evidence and follow-up |
| --- | --- | --- |
| Read only | Report through the approved mail channel | Preserve original and message ID, ask mail team for other deliveries |
| Entered a password or approved a prompt | Contact account response from a trusted device immediately | Revoke sessions, change exposed credentials, inspect recovery and mail rules |
| Ran an unexpected attachment | Contact device responders and follow isolation policy | Record device, time and filename, avoid opening it again |
| Released the payment | Contact finance and the bank immediately via verified channels | Request a hold or recall, preserve transfer reference and timeline |

Avoid forwarding a live attachment to colleagues. Give responders the original through their restricted reporting mechanism. If you administer a domain, inventory legitimate senders, inspect DMARC reports, correct alignment and stage enforcement while monitoring mail delivery. Check the reporting mailbox regularly with a harmless internal test.

## Practise

Write a two-sentence report for the original email. Then change one fact. Pia confirms she sent it but cannot confirm the new bank details.

<details class="check" markdown="1">
<summary>Compare your work</summary>

"At 16:48 I received a request to redirect the £6,200 payment, reference shipment 41. I paused the edit and reported the original because replies go to billing and neither passing identity aligns with harbor." Record the directory callback separately. Even with confirmed authorship, keep the hold until the beneficiary is verified independently and the second approver agrees. Pia herself may have relied on a false invoice.

</details>

A caller says they are from support and need the six digits on your phone to cancel a fraudulent login. Rehearse your reply.

<details class="check" markdown="1">
<summary>Compare your work</summary>

"I'll contact support through the directory." End the call, reject unexpected prompts and report the time and account. A code can approve the caller's action. Reading it back also defeats the independent channel you thought you were using.

</details>

## Check yourself

{% include drill.html id="harbor-messages" %}
