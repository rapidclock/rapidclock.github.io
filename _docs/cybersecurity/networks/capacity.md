---
title: "When the shop stops answering"
kind: playbook
description: "Find the exhausted resource in a traffic surge, choose where to shed work and protect a real customer's place in line."
level: Intermediate
time: 14 min
prereqs:
  - /cybersecurity/networks/segmentation/
  - /cybersecurity/networks/trust/
next:
  - /cybersecurity/endpoints/hardening/
---

## The situation

A promotion starts at noon. At 12:02 users wait 30 seconds for checkout. The processor is only 25% busy. Somebody declares a distributed denial of service and wants to block the busiest address, a mobile carrier serving hundreds of customers.

## The way through

### Make a queue with coins

Put twelve coins on a desk each second and take eight away. After five seconds twenty remain. A bigger desk buys time. Service still falls behind by four every second. A queue stores the difference between accepted and completed work.

A **denial of service** makes service unavailable by exhausting a resource or disrupting a dependency. A distributed one (DDoS) comes from many sources. A popular launch can produce the same queue. Restore the service while you investigate intent separately.

### Find the first full resource

| Measurement per second | Quiet | Noon | Limit |
| --- | --- | --- | --- |
| Incoming link | 90 Mb/s | 200 Mb/s | 1,000 Mb/s |
| Completed connections | 200 | 600 | 2,000 |
| Accepted checkouts | 40 | 120 | — |
| Payment completions | 40 | 80 | 80 |

Mb/s means millions of bits per second. At this rate 40 checkouts accumulate each second. A queue of 400 fills in ten seconds from empty. At 80 completions per second the last item in a full queue waits roughly five seconds even if no more arrive. Thirty seconds on the customer clock suggests more delay, perhaps client retries or a second queue. Measure both sides of the payment call.

### Reserve room for useful work

First stop optional expensive work such as live recommendations. Set a bounded checkout queue and admit fewer requests than the measured sustainable completion rate until the backlog drains. At 60 admitted per second and 80 completed, 400 waiting jobs take about 20 seconds to clear. Communicate an estimated retry interval, add variation to automatic retry timing and keep the same payment reference on a retry.

A **rate limit** sets a work allowance over time. Budget by authenticated customer and by operation cost where possible, with an overall ceiling. Shared addresses make a single per-address limit unfair. A **token bucket** adds credits up to a cap and spends one per admitted unit. Start with six credits, refill two per second, and receive four requests at second zero, four at second one and four at second two. Balances after each burst are 2, 0 and 0. Two requests are refused at second two.

### What changes if the line itself is full?

If the provider sees the full 1,000 Mb/s and few requests reach the shop, a server-side queue cannot free the incoming link. Engage the provider's upstream filtering or capacity plan. If incomplete connections climb while bandwidth is spare, inspect handshake completion and connection state with [the networking walkthrough](/networking/design/attacks-and-defences/). Separate incomplete connections from completed but expensive application requests.

Monitor completed legitimate purchases, error rates, oldest waiting job and retries per order. Lift restrictions in stages when queues drain. Reverse a limit that starves a particular customer group. Rehearse with a model and provider contact list before an incident.

## Practise

Payments slow to 50 per second during mitigation. At 60 admitted per second, will the queue drain? Set a target that clears 300 waiting jobs in 30 seconds.

<details class="check" markdown="1">
<summary>Compare your work</summary>

It grows by ten each second. Clearing 300 in 30 seconds needs ten spare completions each second. Admit at most 40 each second assuming stable service, no other work and one payment per checkout. Check that rejected requests do not return immediately as uncontrolled retries.

</details>

Replace the token bucket's capacity with four, keeping it initially full. Repeat the three bursts.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Four go through at zero. Only two credits return before each later burst, so two pass and two wait or are refused each time. Four requests in total exceed the budget. Increasing the cap permits a larger initial burst without changing the long-run refill rate.

</details>

## Check yourself

{% include drill.html id="harbor-capacity" %}
