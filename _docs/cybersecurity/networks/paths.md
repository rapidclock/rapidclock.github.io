---
title: "Which door did the traffic use?"
kind: playbook
description: "Read the layers of a web request, reconcile a firewall decision with a receipt read and place sensors on a diagram."
level: Intermediate
time: 15 min
prereqs:
  - /cybersecurity/foundations/inventory/
next:
  - /cybersecurity/networks/segmentation/
---

## The situation

The firewall team says every visitor used the approved entrance. A customer still reports a receipt disclosure. On your desk are three numbers, 192.0.2.80, 443 and R4. Which one does each system actually see?

## The way through

### Follow a single envelope

Use the [Computer Networking lab](/networking/foundations/the-lab/) addresses. An IP address identifies a network destination for delivery. A port picks a service there. A protocol is an agreed set of rules for communication. Here the browser uses TCP, which delivers an ordered stream of bytes. TLS wraps that stream in an authenticated, encrypted channel. HTTP describes the request inside. HTTPS is HTTP protected by TLS. A router passes data between networks. A gateway is the way out to another network, and a proxy can speak to another service on your behalf.

```text
laptop                 office gateway                  web
192.168.10.20    --->  203.0.113.2          --->        192.0.2.80
browser                rewrites source address         TCP port 443
                                                       opens TLS
                                                       checks account and R4
```

Take three index cards. Write `get R4` inside a folded card. On its outside write `encrypted for web.harbor.example`. On the delivery card write `TCP, destination 192.0.2.80:443`. A network firewall checks traffic against rules, often at a gateway. The office gateway can read the delivery card. It cannot normally see R4 inside the folded one. Port 443 is a convention. The number alone cannot prove which protocol or URL was used.

A gateway using [**NAT**](/networking/ip/nat/) translates an internal address and often the originating port. Both desk and laptop may appear as 203.0.113.2. A server log containing only that public address cannot tell which one sent a request.

### Match two observations

Here are simplified worksheet records. Each pair after a colon combines an address with a port.

```text
gateway 10:00:01 laptop:51001 -> public:62001 -> web:443
gateway 10:00:01 desk:51001   -> public:62002 -> web:443
web     10:00:02 public:62002 -> web:443      -> request Q7
app     10:00:02 Q7  account lea  receipt R4  allowed
```

Start from Q7. Find the same request at web, then take 62002 back to the gateway. Only desk fits this mapping in the interval. If you instead match on 51001 you get two answers. Include protocol, both endpoint pairs and the lifetime of the mapping. Port numbers are reused. An account recorded on desk still does not tell you who was at the keyboard.

### Put a question beside each sensor

| Question | Record to ask for | Blind spot |
| --- | --- | --- |
| Which device held that internal address? | Address lease and device inventory at that time | Static addressing and stale leases |
| Was a connection allowed? | Firewall decision and connection record | Allowed traffic can still carry a harmful request |
| Was R4 actually returned? | Application outcome and response metadata | Delivery does not prove a person read it |
| Who could have read it? | Historical ownership, session and access decisions | Shared accounts obscure attribution |

Keep clocks synchronised, protect the mapping logs and use non-secret request IDs between services. If a proxy speaks to web on behalf of browsers, collect the proxy's mapping too. Trust forwarded client fields only from a configured proxy that replaces client-supplied values.

For the packet-by-packet version see [TCP connections](/networking/transport/tcp-connections/) and [proxies](/networking/services/proxies/).

## Practise

Using the lab's flows table, work out which allowed connections to files came from customer-facing machines. Then say what the answer leaves open.

<details class="check" markdown="1">
<summary>Compare your work</summary>

```bash
python3 harbor.py "SELECT src, port, sent FROM flows JOIN assets ON src=host WHERE dst='files' AND verdict='allow' AND zone='edge' ORDER BY src"
```

Preview sent 120 bytes and web sent 7,600, both on 445. This is consistent with a file service. Ask files for authenticated access events and object decisions. No filenames, people or reverse byte counts are present here.

</details>

Remove both port numbers from the web record on the worksheet. Can you still confidently identify desk?

<details class="check" markdown="1">
<summary>Compare your work</summary>

No. Both machines share a public address and time window. A unique trusted request trace from a managed device or more complete mapping could help. Record both candidates if you lack it.

</details>

## Check yourself

{% include drill.html id="harbor-paths" %}
