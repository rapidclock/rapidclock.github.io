---
title: "Workshop: Does the Smaller Service Pay for Itself?"
description: "Replay a burst of difficult requests through a fallback queue. Calculate tail latency, break-even traffic and the cost of a rollback before a release decision."
kind: list
level: Advanced
time: 40 min
lab: llm
prereqs:
  - /ai/distillation/review-threshold/
next:
  - /ai/distillation/release-workshop/
---

Your student sends 21 of 300 scans to a fallback, matching the [previous validation run](/ai/distillation/review-threshold/). A load test reports 83 ms at the 95th percentile. The rollout dashboard reports 433 ms at exactly the same volume and fallback fraction. Can both teams be telling the truth?

Work in [service_cost.py](/assets/labs/llm/service_cost.py) using just Python 3.11 or later. The review fraction comes from the study. All times and prices below are **invented planning assumptions**. We model an automated second service. A human queue would need a different time scale and measured work schedules.

## Rehearse the first three arrivals

One request arrives every ten milliseconds. A single device spends three milliseconds on each. Difficult requests go to a separate worker needing 80 milliseconds each. The device can start the next scan while the worker is busy. Neither station has multiple workers. Each processes its own queue in arrival order.

Suppose the first three all need review. At time 3 the first enters the worker and finishes at 83. The second arrives at time 10 and reaches the worker at 13. It cannot start until 83, so finishes at 163. Its user has waited 153 milliseconds. Work out the third user's wait.

<details class="check" markdown="1">
<summary>Update the two clocks</summary>

The third reaches the worker at 23, starts at 163 and finishes at 243. Subtract its arrival time of 20 to get 223. Each consecutive review adds 70 milliseconds to that user's total. In contrast an ordinary fourth scan could finish at 33 while the first review was still running.

</details>

## Build a deterministic replay

Write a function taking sorted arrival times and a set of indices requiring review. Track when the device and fallback become free. A job can only start once both its input and its worker are ready. Store finish minus arrival, then sort the waits. For 300 rows the nearest-rank 95th percentile is the 285th entry, at Python index 284.

```python
from decimal import Decimal
from math import ceil


def replay(arrivals: list[int], reviews: set[int]) -> tuple[int, int]:
    device, fallback = 0, 0
    times = []
    for i, arrival in enumerate(arrivals):
        device = max(arrival, device) + 3
        finish = device
        if i in reviews:
            fallback = max(device, fallback) + 80
            finish = fallback
        times.append(finish - arrival)
    times.sort()
    return times[ceil(0.95 * len(times)) - 1], times[-1]
```

Replay the same arrivals twice. First choose every fourteenth request until you have 21. Then choose the first 21 requests consecutively. Append the rest of the example and run `python service_cost.py`.

| Arrangement | Reviews | 95th percentile | Maximum |
| --- | ---: | ---: | ---: |
| Spaced | 21 | 83 ms | 83 ms |
| Together | 21 | 433 ms | 1,483 ms |

There are 279 quick requests. The 285th wait is therefore the sixth review, 83 + 5 × 70 = 433. A service-level objective of 150 ms at the 95th percentile passes one arrangement and fails the other.

**Break it on purpose.** Replace `max(device, fallback)` with `device`. The three-arrival assertion will fail. Print its result before the assertion. Both the 95th percentile and maximum now read 83 ms. You have accidentally modelled an unlimited supply of workers. Keep the three-arrival test as a regression case.

## Calculate what the organisation actually saves

The old service costs 0.004 currency units per scan. The new device costs 0.001 per scan, regardless of outcome. Each fallback adds 0.02. Monitoring and maintenance add 50 per month. Training and rollout cost 600 once. The expected volume is 100,000 scans per month.

At a fallback fraction of 0.07, the new variable cost is 0.001 + 0.07 × 0.02 = 0.0024. Savings before fixed costs are 0.0016 per scan. After maintenance the team saves 110 each month. Paying back 600 takes about 5.45 months if volume and prices stay fixed.

<details class="check" markdown="1">
<summary>Handle two ways to miss break-even</summary>

```python
def break_even(review_rate: float, volume: int):
    rate = Decimal(str(review_rate))
    saving = Decimal("0.004") - Decimal("0.001") - rate * Decimal("0.02")
    if saving <= 0:
        return None
    monthly = round(volume * saving - 50, 2)
    months = round(600 / monthly, 2) if monthly > 0 else None
    return monthly, months
```

We use decimal prices and round the monthly bill to cents **before** checking whether it is positive. Binary floating-point subtraction can leave a tiny positive amount when the saving should be zero. Test 500,000 scans at 14.5% fallback. Each saves 0.0001, so the entire 50 goes to maintenance. Expect a monthly saving of zero and no payback date.

At 12% fallback the monthly saving falls to 10. Recovery takes 60 months. At 18%, the new variable cost already exceeds the old cost. No increase in volume can fix that under the given prices.

At 7% fallback and 25,000 scans per month the variable saving is 40. Maintenance still costs 50. Even with a positive saving per scan, the service loses 10 per month. At 31,250 monthly scans the saving exactly covers maintenance. Try 31,253 and 31,254 in the program. The first surplus is 0.0048, which rounds to zero. The next is 0.0064, the first surplus that rounds to a cent.

</details>

## Put a price on the missing assumptions

What if the teacher changes every four months and each refresh costs another 600? The initial 7% scenario saves only 440 in four months. It never recovers the first training cost before the next one arrives. Suppose a failed rollout sends 10,000 scans through both services before the team restores the old one. How much extra must you add to the new service budget?

<details class="check" markdown="1">
<summary>Choose the baseline before counting the overlap</summary>

The new service budget already includes those scans. The old service adds 10,000 × 0.004 = 40 during the overlap. If the team later resumes the rollout at the same 110 monthly saving, recovering the initial 600 plus this 40 takes 5.82 full-rate months in total. Add any time spent back on the old service to the calendar estimate. A permanent rollback ends the savings stream.

</details>

Replace each assumption with a measurement before signing off. Include tokenisation and transfer, actual hardware occupancy, peak memory, energy and fallback concurrency. If an instance draws an extra 60 watts during work for 100 hours, that is 6 kWh. Measure idle power separately and avoid charging electricity twice if the service rental already includes it.

## Deliver a decision

Write a six-line release record covering the quality gates, subgroup failures, largest burst, cost horizon, intervention trigger and known working fallback. Would you switch today?

<details class="check" markdown="1">
<summary>A defensible recommendation on these figures</summary>

Hold the release. The burst fails the stated latency objective. The quality sample remains small and a four-month replacement cycle would lose money under these assumptions. Replay a real permitted arrival trace, add fallback workers with their cost included and rerun the latency and economic tests. On this burst a second worker still gives 203 ms at the 95th percentile. Only a third one meets the objective, with 133 ms. Keep the previous service available until both checks pass. Do not reduce review volume by lowering the confidence gate without rechecking automatic errors.

Carry this record into the [final release workshop](/ai/distillation/release-workshop/), where you must compare an edit, distillation and a simpler application rule.

</details>

<details class="check" markdown="1">
<summary>Compare a six-line handover</summary>

1. **Quality.** The held batch had four automatic errors in 279 accepted scans and 21 reviews in 300. Both observed limits passed.
2. **Groups.** Digit 1 had two errors in 34 accepted scans. Seek fresh examples from more writers before generalising.
3. **Burst.** With 21 adjacent reviews the 95th percentile reached 433 ms and the worst wait reached 1,483 ms. The 150 ms objective fails.
4. **Cost.** At 110 saved monthly we recover only 440 before the next assumed 600 refresh. Reprice any added worker.
5. **Trigger.** Keep the candidate in shadow. The service owner stops promotion on a quality or latency breach and checks that the old queue can absorb the traffic.
6. **Fallback.** Keep the existing service version and settings. Replay the three-arrival fixture and the full burst against the restored path before ending the incident.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
feed requests through a device and a separate serial fallback
compare two orderings with the same number of escalations
report a tail percentile and worst wait
subtract fallback and fixed costs from the expected savings
estimate months to pay back the training run
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from decimal import Decimal
from math import ceil


def replay(arrivals: list[int], reviews: set[int]) -> tuple[int, int]:
    device, fallback = 0, 0
    times = []
    for i, arrival in enumerate(arrivals):
        device = max(arrival, device) + 3
        finish = device
        if i in reviews:
            fallback = max(device, fallback) + 80
            finish = fallback
        times.append(finish - arrival)
    times.sort()
    return times[ceil(0.95 * len(times)) - 1], times[-1]


def break_even(review_rate: float, volume: int):
    rate = Decimal(str(review_rate))
    saving = Decimal("0.004") - Decimal("0.001") - rate * Decimal("0.02")
    if saving <= 0:
        return None
    monthly = round(volume * saving - 50, 2)
    months = round(600 / monthly, 2) if monthly > 0 else None
    return monthly, months


if __name__ == "__main__":
    assert replay([0, 10, 20], {0, 1, 2}) == (223, 223)
    assert break_even(0.145, 500000) == (0, None)
    assert break_even(0.07, 25000) == (-10, None)
    assert break_even(0.18, 100000) is None
    arrivals = [i * 10 for i in range(300)]
    for reviews in (set(range(0, 294, 14)), set(range(21))):
        assert len(reviews) == 21
        print(replay(arrivals, reviews))
    for rate in (0.07, 0.12, 0.18):
        print(rate, break_even(rate, 100000))
```

</div>
</div>
