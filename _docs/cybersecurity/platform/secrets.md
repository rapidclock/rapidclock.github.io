---
title: "A secret in the build log"
kind: playbook
description: "Contain an exposed service credential, rotate it without losing a worker and move to short-lived workload identity."
level: Intermediate
time: 14 min
prereqs:
  - /cybersecurity/platform/cloud/
  - /cybersecurity/identity/sessions/
next:
  - /cybersecurity/platform/remote/
---

## The situation

A deployment failed and printed its environment into a job log. A teammate blurred the screenshot in chat. The log still exists. A nightly worker still uses the same storage credential. Should you replace it before disabling it?

## The way through

### Treat the value like a key with copies

A **secret** is information whose possession grants sensitive capability. A service credential can be copied into logs, job artifacts, build caches, diagnostic bundles and backups. Redacting a screenshot prevents one future disclosure. It cannot remove copies already made.

In the exercise use labels K1 and K2 only. Draw K1 in the centre. On the left put who can obtain it. On the right put what it can do. Add a third column for where actions are logged. The distinction between someone *seeing* a log and someone *using* the key will matter.

### Work a five-line timeline

```text
01:00   billing worker A     K1   read invoices   allow
01:05   build job 17         K1   printed         audience unknown
01:06   unfamiliar workload  K1   list invoices   allow
01:07   worker B             K1   read invoices   allow
01:08   responder                 alerted
```

The unfamiliar successful operation increases urgency. Verify its workload identity while the incident lead limits the credential. A list operation may expose names and metadata. It does not establish that invoice contents were retrieved.

If active misuse is plausible and impact is serious, revoke or restrict K1 immediately, even if work queues briefly. Use the approved emergency path. Where evidence supports a controlled overlap, make the overlap short, measured and explicitly owned. Never leave an old key active merely to see who uses it.

### Rehearse a controlled replacement

1. Restrict access to the job log, preserve a controlled copy and stop further logging of secret values. Identify credential ID, scope, issue time and all legitimate consumers through configuration and audit records.
2. Create a narrower replacement through the secret management service. Deliver it directly to the authorised workload at runtime. Never print it for verification.
3. Update worker A and check a dummy read by credential label. Change B and exercise its rarely used job. Check queued workers, scheduled jobs and rollback settings.
4. Revoke K1. Confirm provider status and a denied old-identity test through a controlled test fixture. Check derived sessions and grants separately. A previously issued session may survive key rotation.
5. Watch authentication errors and service completions through the next scheduled run. If B fails, repair its reference to K2. Re-enabling an exposed secret is a dangerous recovery plan.

### Remove the standing key

A **workload identity** lets the platform attest which job is running. A deployment can exchange that proof for short-lived credentials limited to a specific audience and role. Restrict trust to the intended issuer, project, protected branch or environment and workflow. Otherwise any job able to obtain the same broad identity inherits its access.

Separate untrusted test jobs from release jobs. Disable full environment dumps, limit artifact readers and test redaction using a conspicuous dummy marker such as `TRAINING_ONLY_17`. Check both success and failure output. Never test with a real secret.

## Practise

A and B work after rotation but the monthly report fails. Write the smallest safe recovery and add a permanent test.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Find the report's identity and failed credential ID in restricted logs. Point the job at the approved new secret reference or grant a dedicated read-only role. Run it against a dummy invoice, check output destination and verify K1 remains revoked. Add the report to the rotation inventory and schedule a harmless preflight before the next rotation.

</details>

The job log was private to maintainers. Is the issue closed?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Verify membership history, integrations, downloads, mirrors, retention and credential authority. Private access may lower likelihood. It does not make a deployment log an appropriate secret store. Handle the exposure under policy and document the residual uncertainty.

</details>

## Check yourself

{% include drill.html id="harbor-secrets" %}
