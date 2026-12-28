---
title: "Trust decisions for remote work"
kind: playbook
description: "Design remote support for a printer fleet, evaluate changing device state and set a measurable bound on stale authority."
level: Intermediate
time: 17 min
prereqs:
  - /cybersecurity/platform/cloud/
  - /cybersecurity/networks/segmentation/
  - /cybersecurity/identity/sessions/
next:
  - /cybersecurity/platform/containers/
---

## The situation

A supplier needs twenty minutes to diagnose printer P3. A network tunnel usually gives its support team the same access as everyone at the branch. A technician leaves the supplier at noon while a session is open. What exactly expires, and when?

## The way through

### Start from the work order

A [VPN](/networking/machines/tunnels-and-vpns/) protects traffic crossing an untrusted path. It may authenticate a device or user and constrain routes. It cannot decide on its own whether a particular work order still permits changing P3. **Zero trust** is an approach to access decisions that avoids granting broad authority just because a device is inside a network.

Write the job narrowly. Technician Kai from supplier S may view P3 diagnostics from a managed device for active ticket T8 between 11:50 inclusive and 12:10 exclusive. Configuration changes require a separate approval. No access to pending labels, payment systems or other branches. Evaluate both the person and the device. A managed laptop can still be operated by the wrong person.

### Place the decision and enforcement

```text
supplier device -> access gateway -> management service -> P3 diagnostics
                          |                  |
                     identity and       action, object
                     device checks      and ticket checks
```

A policy decision point combines trusted claims. A policy enforcement point can actually withhold access. Let the gateway verify the supplier, device and current employment. Have the service bind the session to a ticket, branch, printer, action and expiry. Protect the connection between gateway and service with authenticated transport. Ensure no alternate management route bypasses these checks.

Mutual TLS means both ends present and validate certificates. It can identify the gateway to the service. It does not tell the service which technician is using the gateway. Pass a short-lived verified identity assertion intended for this service. Validate its issuer, intended audience and lifetime with maintained tooling. Record a correlation label rather than the credential.

### Run the clock

The directory receives the departure event at 12:00. The gateway cached a positive employment check at 11:59 for five minutes. The management service issues a ten-minute local grant at 12:03 using the gateway result. When would it stop?

- If the service ignores the original ticket's end, the local grant lasts to 12:13.
- If it caps grants at ticket expiry, the grant ends at 12:10.
- If every operation also needs a still-current gateway decision, the cached evidence expires at 12:04. With no further valid proof, refuse new actions then.
- An already open interactive stream might never present another operation. Push revocation to the enforcement point and close active sessions. Recheck on a short interval as a fallback.

A **revocation window** is the interval during which withdrawn authority can still be exercised. Include delay before the supplier reports departures. A two-minute service cache cannot compensate for a one-day directory delay.

### Fail safely

If the directory is unavailable, block new high-impact supplier actions and maintain a documented, separately authorised emergency path. An emergency identity should be protected offline, individually accountable, tested and independently alerted. Require a reason, short expiry, review and fresh credentials after use. Keep ordinary checkout independent of the printer management service.

Record supplier, ticket, device posture, decision time, policy version and actual end of session. Alert on use after expiry, new device enrolment followed by privileged work, and management access outside the gateway.

## Practise

Design five tests for T8 and predict the outcome. Add a sixth for the supplier's departure.

<details class="check" markdown="1">
<summary>Compare your work</summary>

At 11:55 allow P3 diagnostics for Kai on a compliant device. Refuse the same request for P4, a different technician, a device without current posture, and an attempt to edit configuration. At noon send the departure event in a test environment. Measure both time of the last successful command and time of stream closure. A blocked new sign-in alongside a continuing session fails the exercise.

</details>

A contract requires withdrawal within two minutes of directory update. Assume propagation takes up to 35 seconds, rechecks every 60 seconds and closure takes at most 10 seconds. Is there margin?

<details class="check" markdown="1">
<summary>Compare your work</summary>

A conservative serial bound is 105 seconds, leaving 15 seconds. This requires fresh directory evidence at recheck and no independent surviving grant. Add a one-minute cache on top and the bound becomes 165 seconds. Shorten or invalidate the cache and remeasure under failure conditions.

</details>

## Check yourself

{% include drill.html id="harbor-remote" %}
