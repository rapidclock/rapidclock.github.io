---
title: "A stranger on the office network"
kind: playbook
description: "Distinguish a normal gateway replacement from a local redirection, then separate visitors, staff and equipment."
level: Intermediate
time: 13 min
prereqs:
  - /cybersecurity/networks/paths/
next:
  - /cybersecurity/networks/trust/
---

## The situation

At 08:58 three tills lose the shop for ten seconds. At 09:00 one till shows a certificate warning. Someone suggests forgetting the Wi-Fi network and trying again. Before it reconnects, what evidence would you want?

## The way through

### Three different claims

When a machine joins, it needs an address, a route out and a service that translates names. [**DHCP**](/networking/services/dhcp/) offers those settings as a lease. The default gateway is the router used for destinations elsewhere. To send to that router on a local IPv4 network, the till needs its link address, also called a MAC address. [**ARP**](/networking/link/arp/) asks which local link address belongs to an IPv4 address.

Think of a hotel. Reception hands over the room number and says which door leads outside. A porter points to a door. The sign on that door names the destination. Reception, porter and sign can each be wrong independently.

### Compare with a second till

Use this paper snapshot. The last two characters stand for different complete link addresses. The approved lease service is D1 and the approved router is .1.

| Observation | Till A before | Till A after | Till B after |
| --- | --- | --- | --- |
| Lease server | D1 | D1 | D1 |
| Gateway IP | .1 | .1 | .1 |
| Link address for .1 | 01 | 30 | 01 |
| Name service | .53 | .53 | .53 |
| Shop certificate | accepted | wrong name | accepted |

Only A has changed its local mapping. Check the gateway's own interface record, the switch table mapping link addresses to physical ports, and any approved failover. The laptop observations alone cannot tell whether 30 is an impostor, a new router or a mistaken configuration. A wrong certificate is an independent reason to stop entering information.

Adapt the [recorded neighbour investigation](/networking/design/attacks-and-defences/) to this table. A switch connects devices on the same local network. On an authorised Linux lab host `ip neigh show` reads the neighbour cache. On macOS `arp -an` shows IPv4 mappings. Neither command tells you which mapping *should* be there. An empty cache means no recent entry, so ask for a time-matched record.

### Put checks at the join point

Keep staff and guest wireless on separate routed segments with explicit firewall rules. Use managed wireless profiles, modern WPA3 security where supported and validated server identities for enterprise Wi-Fi. A familiar network name can be copied. For managed devices, certificate-based 802.1X admission can require proof before assigning the staff network.

On suitable switches, DHCP snooping restricts lease replies to trusted ports and builds address bindings. Dynamic ARP inspection checks claims against those bindings. Inventory static printers and redundant routers first. Missing bindings can block legitimate devices. IPv6 uses neighbour discovery and router advertisements, so include authorised router checks there separately.

Have the network owner isolate the suspect connection under policy while preserving switch and lease records. Use a verified alternate connection for the till. Validate that a test guest receives guest settings, cannot open the staff share, can shop, and that staff still get the expected router and valid certificate.

## Practise

Change the table. Both tills show link address 40, an approved gateway replacement is recorded at 08:58 and both certificates validate. What can you close? What could still go wrong?

<details class="check" markdown="1">
<summary>Compare your work</summary>

The replacement plausibly explains the common mapping. Confirm 40 on the expected switch port and the device inventory. Check a fresh lease, both address families and normal transactions. The ten-second outage may be an availability issue even when the identity change is legitimate. A persistent warning on just one till still deserves its own investigation.

</details>

A visitor and printer share a guest segment. A rule at the router blocks visitors from printers, yet print jobs arrive. Explain.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Two devices on the same local network may exchange frames without visiting the router. Put printers on a separate controlled network or enforce client isolation and printer access controls at the local layer. Test with a dummy job and confirm legitimate print service survives.

</details>

## Check yourself

{% include drill.html id="harbor-local" %}
