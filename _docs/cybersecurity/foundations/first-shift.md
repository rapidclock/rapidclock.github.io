---
title: "The disputed refund"
kind: playbook
description: "Follow one payment through a shop and decide what would count as harm, evidence and a successful repair."
level: Beginner
time: 12 min
next:
  - /cybersecurity/foundations/boundaries/
---

## The situation

Lea works at Harbor, a shop that sells lamps. Each morning she opens a list of orders and answers questions. Today a customer says, "I returned one lamp. Why are there two refunds of £45?"

The site loads. The customer can sign in. The bank really did send £90. Can a service work perfectly for the person using it and still have a security problem?

## The way through

### Follow the money with three slips of paper

Write `order 41, paid £45` on one slip, `return 8, approved £45` on the next and `transfer 51, £45` on the last. Put the first with the shop, the second with Lea and the third with the bank.

Lea asks the bank to pay. The bank pays, but its answer goes missing. Lea sees a spinning wheel and tries again. Add `transfer 52, £45` to the bank's pile. Count the returns. Now count the transfers.

There needn't be a dishonest person in this story. The shop treated "I didn't hear back" as "nothing happened". Someone could also take advantage of the same mistake. A useful security rule survives both stories. Here it is in ordinary language. **One approved return may cause at most one payment, to the original payer, for the approved amount.**

### Name what must stay true

An **asset** is something valuable you are responsible for. The money is obvious. Try to name three more assets before reading on.

| Asset | A promise to the customer | How we could break it |
| --- | --- | --- |
| Home address | Only the customer and staff shipping this order can see it | An email goes to a stranger |
| Record of returns | It agrees with the bank | The second payment succeeds unnoticed |
| Returns service | A customer can file before the deadline | A queue fills and nobody gets through |

These promises are **confidentiality**, **integrity** and **availability**, often shortened to CIA. Integrity includes correct and complete changes. Encryption uses a key to make information unreadable to people without access. A record can be encrypted and wrong by £45. Availability includes time. A working form tomorrow might be useless today.

### Put each defence where it can help

Hiding the button after one click helps Lea. It can't decide whether the bank paid when the answer went missing. Give return 8 a permanent payment reference. Save that reference before sending anything. Ask the bank to recognise repeats of the same reference and return the original result. If it cannot, hold an uncertain payment for reconciliation, where an operator compares bank and shop records before proceeding.

Try again with the slips. On the second request, look up reference 8 in the bank's pile before adding paper. Now there is one payment. Try a request for £60 with that same reference. Reject the disagreement and call for review. Returning the old result as though £60 had been approved would mislead Lea.

A **control** is something that changes the chance or cost of harm. See how different jobs need different controls.

1. Prevent duplicate payment by enforcing the reference at the point money moves.
2. Detect disagreement by grouping settled transfers by return each day. Two different transfer IDs for one return deserve review. Two copies of one bank statement line might be a reporting error.
3. Recover by pausing further transfers for that return, confirming settlement with the bank and using the authorised correction process. Keep both original entries and record any correction separately.

### Your first incident note

Separate observation from explanation. "Bank shows settled transfers 51 and 52 for return 8. Total £90 against £45 approved. Second click possible. Payments lead to check request history before approving another transfer." This gives someone a job even if your theory is wrong. Calling Lea a thief adds a claim you cannot support.

## Practise

Work a second morning on paper. Return 9 is approved for £30. The statement contains transfer 61 twice for £30 and transfer 62 once for £5, all marked settled against 9. How much excess can you support? What do you preserve?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Check with the bank that transfer IDs uniquely identify settlements and that the two copies of 61 agree. On that assumption you have £35 settled against £30, an excess of £5. Counting rows gives £65 and exaggerates the loss. Preserve the original statement, approval and request history with access limited to the responders. Flag the extra transfer and ask who authorised it. A separate refund recorded against the wrong return could also explain it.

</details>

A packing list now shows a stranger's phone number on ten parcels. How does the response change?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Stop those labels from leaving, identify any already sent and restrict access to the incorrect list. Compare the order, label job and printer output to find the first disagreement. Correct the address mapping, print two dummy orders and check each against its own source. Include the privacy lead for the exposed number. Correcting future labels cannot recall a disclosure.

</details>

## Check yourself

{% include drill.html id="harbor-first-shift" %}
