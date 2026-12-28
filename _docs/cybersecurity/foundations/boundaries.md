---
title: "Draw a threat model"
kind: playbook
description: "Trace a receipt across four boundaries, turn possible failures into testable questions and choose a first investment."
level: Beginner
time: 15 min
prereqs:
  - /cybersecurity/foundations/first-shift/
next:
  - /cybersecurity/foundations/lab/
---

## The situation

Two receipts get mixed up. Lea says the database is locked. The developer says every customer signs in. Both are telling the truth. How can a customer still see a neighbour's address?

## The way through

### Start with the ordinary job

A **browser** is the program displaying the shop. A **server** is a program answering requests, often on another computer. A **database** stores records the server can retrieve. An **identity provider** is the service that checks a sign-in and tells the shop which account succeeded.

Draw this small **data flow diagram**. The arrows name what travels. Copy it even if you have never drawn software before.

```text
Customer's browser --- receipt number ---> Shop server --- lookup ---> Database
        ^                                      |                       |
        |                                      <------ receipt --------+
        +----------- receipt page -------------+
Identity provider --- verified account ------> Shop server
Shop server --------- print job -------------> Delivery partner
```

Circle everything the customer controls, including the receipt number. Draw a line just before the server. This is a **trust boundary**. On the far side, the server must decide what to believe. A second line separates the shop from the partner. The partner can print a label with a name and address. Does it need the customer's order history?

### Play the server

Make two rows, `R4 belongs to Lea` and `R9 belongs to Mia`. Lea is shopping on her own account here. The identity provider says Lea. The browser asks for R9. Follow the tempting rule "signed in, so fetch the requested receipt". Look at the paper in your hand. Mia's address just crossed the line.

The missing question was "does the verified account have permission for this particular row?" Require both receipt number and owner to match at the server. Repeat with R9, then R4. The first should reveal nothing about Mia. The second should still work. If you shut off every receipt you passed only half the test.

### Change one assumption per arrow

A **threat** is a possible cause of harm. A **vulnerability** is a weakness that lets harm happen. **Risk** combines how plausible a scenario is with how bad its consequences would be. A **threat model** records those scenarios and the decisions they lead to. Try reading an arrow backwards and asking what happens if the sender, content, audience or timing is wrong.

| What could happen? | Weak assumption | Prevention | Evidence to collect |
| --- | --- | --- | --- |
| A stranger gets a receipt | Sign-in grants every row | Check owner on every read | Account label, receipt label, decision |
| A delivery partner keeps old addresses | Every copy expires with the original | Set deletion terms and send fewer fields | Partner deletion report and sample check |
| A print job returns twice | Each delivery is unique | Keep a job ID and recognise repeats | Job ID and number of completed labels |
| A slow partner freezes checkout | The answer always comes quickly | Bound waiting and queue jobs separately | Oldest waiting job and checkout time |

The set of ways someone can interact with the system is its **attack surface**. Include the forgotten export, help desk and old mobile app. A careful drawing of only the happy path can miss the widest entrance.

### Spend one afternoon

Suppose all 4,000 accounts can request receipts and five trusted staff can print. Both routes expose addresses. Start with the confirmed missing check open to every account. Assign the application owner today, disable that view if necessary, and have support offer verified retrieval meanwhile. Review past successful reads against ownership as it stood then. A denied request today says little about yesterday.

Change one fact. A public partner link already contains 4,000 addresses. Contain the active exposure immediately. Counting potential callers alone missed the size of a single loss. Write down what made you change order and when to revisit the other work.

## Practise

Add "send receipt by email" to your drawing. A customer can save a new email address. Decide where to send a receipt during an address change and name a test that would expose a mistake.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Draw browser to account service, account service to mail queue, queue to recipient. The new address is a claim until verified. Pause sensitive sends during a disputed change, require recent verification of the account and confirmation of the new address, and alert the old contact without including receipt data. Test a queued job copied before the change. It must recheck the intended destination and hold on disagreement. Otherwise a good check at sign-up is undone by an old queue entry.

</details>

The partner offers to delete addresses immediately. What could still be exposed?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Check downloaded spreadsheets, label reprints, error records and backups. Give each a purpose, owner, access list and expiry. Ask for a dummy delivery to be deleted and check the reprint path after the deadline. A promise covering one table leaves the paper copy unaccounted for.

</details>

## Check yourself

{% include drill.html id="harbor-boundaries" %}
