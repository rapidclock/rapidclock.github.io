---
title: "Which patch goes first?"
kind: playbook
description: "Turn an advisory into an affected list, prioritise exposure, stage a repair and check what code is actually running."
level: Intermediate
time: 14 min
prereqs:
  - /cybersecurity/foundations/inventory/
  - /cybersecurity/endpoints/hardening/
next:
  - /cybersecurity/endpoints/protection/
---

## The situation

Friday, 16:00. A supplier says its fictional Render component through 2.3 mishandles public preview jobs. The corrected build is 2.4. Payroll also has a higher-scoring issue in an optional feature that is disabled. You have one maintenance window.

## The way through

### Read the applicability conditions

A **security advisory** describes affected products, versions, preconditions and remedies. A CVE identifier names a publicly documented vulnerability. A CVSS score describes technical severity under stated assumptions. An entry in CISA's Known Exploited Vulnerabilities catalog indicates exploitation has been observed. None tells you which copy is in your running preview process.

Write four columns. Is the affected code present? Is the relevant feature enabled? Can the relevant input reach it? Is there evidence of harm? Unknown gets an owner and investigation deadline. It never silently becomes "no".

```bash
python3 harbor.py "SELECT host, owner, zone, version, seen FROM assets WHERE version IN ('2.2','2.3') ORDER BY host"
```

Kiosk, preview and web qualify for investigation. Explicit version matching works for this tiny fictional list. Alphabetical order puts 2.10 before 2.3. Real vendors may backport a fix without changing the upstream version, so compare package build and vendor advisory.

### Add the facts the inventory lacks

| Asset | New evidence | Decision |
| --- | --- | --- |
| preview | Public job enabled, owner unknown | Platform team restricts public feature now and keeps service records |
| web | Same component, job enabled, revenue critical | Disable only the affected path, stage fixed build and test checkout |
| kiosk | Old observation, no confirmed job | Ask sales to confirm current build and reachability today |
| payroll | Optional feature disabled by policy | Verify effective setting, monitor drift and schedule correction |

A **compensating control** temporarily reduces exposure while a permanent fix is prepared. Verify the public feature is actually unavailable from the normal customer path and through any alternate endpoint. A menu item disappearing is weak evidence. Look at permitted job records and worker input too.

### Stage a change and its reversal

1. Record current build IDs, service indicators, recent jobs, configuration and a known restore point. Check whether a schema change prevents rollback.
2. Obtain the vendor-authenticated release. Apply it to a representative staging system. Check startup, a normal preview with dummy data and rejection of a job outside the caller's rights.
3. Send a small share of ordinary work to one updated instance, a **canary**. Compare error counts and latency against the old group under similar load. Decide the stop condition first.
4. Roll out gradually. Confirm every running process and new autoscaled instance loaded the corrected build. Replace obsolete deployment templates. Retain restrictions if rollback would reintroduce exposure.
5. Review earlier job history for unexpected reads or outbound activity. Closing a weakness cannot undo previous access. Send credible evidence to incident response.

For example stop if more than 2% of 500 trial jobs fail. With 14 errors the rate is 2.8%, so stop. Check which jobs and why. An unchanged low-volume canary running only health checks may never exercise the affected function.

## Practise

An update dashboard says 100% installed. Two of eight workers still report 2.3 and their start times predate deployment. What is the likely gap and how do you close it?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The files on disk may be current while old processes still hold loaded code. Drain those workers, restart or replace through the controlled deployment, verify runtime build IDs and send a harmless representative job to each. Check the parent image used for replacements too. Keep restrictions until all paths are accounted for.

</details>

The advisory is corrected. Only a server-side module absent from web is affected. How does your priority change?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Verify the deployed module inventory and dependencies against the correction. Document why web is out of scope with a date for re-evaluation if the module appears. Keep preview high if it has the module. Revisit payroll using its own exposure and impact rather than applying yesterday's ranking.

</details>

## Check yourself

{% include drill.html id="harbor-patches" %}
