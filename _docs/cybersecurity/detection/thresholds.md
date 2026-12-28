---
title: "Which alerts are worth waking for?"
kind: playbook
description: "Calculate precision, recall and the cost of mistakes by hand. Tune a detector without mistaking eight training examples for future performance."
level: Advanced
time: 18 min
prereqs:
  - /cybersecurity/detection/telemetry/
next:
  - /cybersecurity/detection/hunt/
---

## The situation

An export review team can examine three jobs per shift. Eight historical jobs have been investigated independently. A proposed detector flags jobs containing at least 20 records. It finds two serious exports. Is that good?

## The way through

### Label every decision

Use `python3 harbor.py samples`. A job is one export. `approved` means a matching approval was recorded. `incident` is a later investigator's conclusion used to grade the rule. Never include that future label as an input.

| Job | Records | Approved | Actual incident | Alert at 20 |
| --- | --- | --- | --- | --- |
| A | 3 | no | no | no |
| B | 12 | no | no | no |
| C | 18 | no | yes | no |
| D | 24 | no | no | yes |
| E | 40 | no | yes | yes |
| F | 80 | yes | no | yes |
| G | 110 | yes | no | yes |
| H | 140 | no | yes | yes |

Draw a square with two rows, alerted and quiet, and two columns, incident and normal. Place each letter once. E and H are true positives. D is a **false positive**, an ordinary job that consumed attention. So are F and G. C is a **false negative**, an incident the rule missed. A and B were correctly quiet.

### Ask two questions with different denominators

**Precision** asks how often the team found an incident when it investigated an alert. Two of five, or 40%. **Recall** asks how many of the three known incidents were flagged. Two of three, about 67%. Even these numbers assume every alert is investigated. At capacity three, two of the five alerts must wait.

{% include viz.html type="security-threshold" title="Review the export queue" %}

1. Set **Minimum records** to 20 and **Approval handling** to **Review all**. Follow C and D as the jobs arrive. Which mistake consumes staff time?
2. Change to **Review unapproved** and keep 20. Only D, E and H alert. Work out precision and recall again.
3. Try 15. C returns but four jobs alert. Then try 150. With no alerts, precision has no denominator. Recall is zero.

### Test the trade against a cost

Suppose every alert costs one unit to review and every missed incident costs ten. At 20 with all jobs the cost is 5 + 10 = 15. At 20 with only unapproved jobs it is 3 + 10 = 13. At 15 with only unapproved jobs it is 4. The last option costs least of these three in the model and exceeds today's staffing. Escalate the capacity conflict or add a second review tier with a measured deadline. Dropping work silently just hides the cost.

```bash
python3 harbor.py "SELECT job, records, incident FROM samples WHERE records >= 15 AND approved=0 ORDER BY records"
```

Expect C, D, E and H. Approval must be independently verified, current, and tied to that job's destination and size. Monitor approved exports too. Suppressing all of them assumes the approval process never fails.

### Change the population

In 10,000 jobs with 10 incidents, suppose recall is 90% and one percent of normal jobs alert. That gives nine true alerts and roughly 100 false ones, around 8% precision. The same rule can feel excellent on a curated sample and swamp a real queue.

Keep a later time period untouched until you have chosen a rule. Independently review some quiet jobs, including approved ones. Otherwise the only incidents you learn about are those your current rule finds. Track precision, missed cases, review latency and the age of the oldest unreviewed alert after rollout.

## Practise

A new audit changes F to an incident despite approval. Recalculate the 20-record unapproved rule, then the all-job rule.

<details class="check" markdown="1">
<summary>Compare your work</summary>

The unapproved rule still flags D, E and H. Two true alerts among three give 67% precision. It now misses C and F, so recall falls to 2/4 or 50%. The all-job rule catches E, F and H among five alerts, 60% precision and 3/4 or 75% recall. Approval ceased to be a safe exclusion.

</details>

Choose a threshold that yields no more than three alerts on the original data while catching every incident, using only size and an optional approval filter. Can you do it?

<details class="check" markdown="1">
<summary>Compare your work</summary>

No. To catch C the threshold must be at most 18. D is larger and unapproved, so it always accompanies C, E and H. You need better evidence, more capacity or acceptance of a specific miss. Tuning a number cannot solve this ordering.

</details>

## Check yourself

{% include drill.html id="harbor-thresholds" %}
