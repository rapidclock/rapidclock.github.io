---
title: "Build a firewall policy"
kind: playbook
description: "Translate business needs into directional rules, catch a shadowed denial and prove that a permitted service still works."
level: Intermediate
time: 18 min
lab: harbor
prereqs:
  - /cybersecurity/networks/paths/
  - /cybersecurity/foundations/first-program/
next:
  - /cybersecurity/networks/local/
---

## The situation

Harbor wants guests to shop, staff to open files, and nobody on the public web machine to reach file sharing. Today's flow log includes `web → files, 445, allow`. A rule saying "deny web to files" already exists. Why didn't it help?

## The way through

### Turn the requirement into examples

A **firewall** decides whether to pass traffic using fields such as source, destination, protocol and port. **Segmentation** separates systems into groups and enforces limits on the connections between them. A network name on a diagram does nothing until a device or host actually checks traffic crossing that line.

Write the intended answers first. These examples describe new TCP connections. Arrows point from the initiator towards the service.

| Connection | Expected | Why |
| --- | --- | --- |
| guest → web 443 | allow | Shop |
| guest → files 445 | deny | Visitors have no file job |
| desk → files 445 | allow | Staff share |
| web → files 445 | deny | Public service has no file job |
| preview → files 445 | deny | Temporary systems have no exception |
| files → desk 445 | deny | A new connection in the opposite direction |

A **stateful firewall** remembers an allowed conversation so reply packets can pass. That last row is a new request. It is different from a reply to desk. This model omits the separate services needed for names, time and administration. List those explicitly before any live change.

### Play the rules in order

{% include viz.html type="security-policy" title="Which rule makes the decision?" %}

1. Choose **Web to files** and **Broad rule first**. Step through the rows. Once a row matches, what happens to the later denial?
2. Choose **Denial first**. Web is fixed. Change to **Preview to files**. What other system got the same accidental privilege?
3. Choose **Only required paths**. Try **Desk to files**, then **Guests to web**. Both need to work. Use **Guests to file sharing** as the negative test for guest access.

In this first-match model a broad earlier rule *shadows* a narrower rule. Moving the denial repairs one example. Removing the unnecessary broad permission protects the next temporary server too. Actual systems can combine rule sets differently. Read [Firewalls](/networking/machines/firewalls/) before mapping this model to a particular product.

### Test every observed decision

Place this program beside [harbor.py](/cybersecurity/foundations/lab/). The braces enclose a set of allowed combinations. Each tuple is one authorised path. Python's `in` asks whether all three fields match one entry.

```python
import harbor

def allowed(src, dst, port):
    return (src, dst, port) in {
        ("guest", "web", 443),
        ("desk", "files", 445),
    }

if __name__ == "__main__":
    db = harbor.database()
    for src, dst, port, verdict in db.execute(
        "SELECT src, dst, port, verdict FROM flows ORDER BY src, dst"
    ):
        if allowed(src, dst, port) != (verdict == "allow"):
            print(src, dst, port, verdict)
    assert not allowed("files", "desk", 445)
    assert allowed("guest", "web", 443)
```

It prints `preview files 445 allow` and `web files 445 allow`. The `!=` test means *different*. It compares our yes-or-no answer with the recorded answer. The recorded policy allowed two connections the proposed policy refuses. An absence of other mismatches covers only the observed rows. Keep the reverse direction assertion even though it never appears in the sample.

### Change without stranding the operator

Check who owns the file job. If a real dependency appears, design a narrow service identity and explicit destination. Save the current rules, arrange an independent management path and a timed rollback. Stage on a test segment. Start fresh test connections for every row and inspect the matched rule counters at both network and host. Existing connections can survive a policy change.

Repeat for IPv6 and any alternate route through a VPN or cloud network. Monitor denied required traffic and application errors. Roll back the specific change on loss of required service and keep the affected zone isolated if needed. Record the exception owner and expiry.

## Practise

A kiosk must reach only web on 443. Add one tuple and two assertions for things that must still fail. Then choose a monitoring signal.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Add `("kiosk", "web", 443),` inside the set. Check `assert allowed("kiosk", "web", 443)`, `assert not allowed("kiosk", "files", 445)` and `assert not allowed("kiosk", "web", 22)`. Review any successful connections from kiosk outside the intended pair and unexpected denials on 443. Test a new flow because old connection state can hide mistakes.

</details>

A deny counter stays at zero while files records a new connection from web. Give two explanations to test.

<details class="check" markdown="1">
<summary>Compare your work</summary>

An earlier permit may have consumed the match. Compare rule order and the earlier counter. Alternatively traffic may bypass this device, for example on a shared local link or an IPv6 path. Compare destination observations with the actual route and interface. A counter only measures traffic that reaches that rule.

</details>

## Check yourself

{% include drill.html id="harbor-segmentation" %}
