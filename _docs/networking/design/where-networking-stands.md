---
title: "Where networking stands"
description: What is changing in networks at the end of 2026, why, and what it means for somebody who has to repair them.
kind: survey
level: Intermediate
time: 15 min
as_of: 2026-12
prereqs:
  - /networking/ip/ipv6-in-practice/
  - /networking/services/tls/
  - /networking/ip/bgp/
next:
  - /networking/tools/
  - /networking/diagnosis/
---

## Why it matters

You now know how a network works. Most of it is forty years old: IP, TCP, ARP, DNS. That is good news, because knowledge that has lasted forty years will last for some more.

But some of the tricks you have just learned have an expiry date. Today you can still see in Wireshark which website somebody opens. Tomorrow perhaps not. Today you renew a certificate by hand once a year. In 2029 this would be every six weeks.

This page tells you what is moving, in which direction, and **what it changes in the way you look for faults**. The numbers are from December 2026. The directions will last longer.

## The mental model

Behind nearly all news there are only five forces. If you know them, you can sort any new thing in a minute.

**1. The middle should see less.** Every decade, more of the packet is encrypted. First the content, then the certificate, now the name of the server. The reason: whatever a box in the middle can read, it can also misuse. And whatever it can read, it sooner or later *relies* on, and then nobody can ever change it.

*For you:* less and less is visible on the wire. Fault-finding moves to the ends, to the logs of programs and the counters of the kernel.

**2. The ends should be clever, and the middle fast.** Routers and switches do one simple thing, a billion times a second. Everything clever, such as repairing losses, sorting or choosing ways, belongs in the machines at the edge. [QUIC](/networking/transport/quic/) even takes TCP's job out of the kernel and puts it into the program.

*For you:* "the network" is more and more often software on a computer. `ss`, `nft` and `bpftool` are network tools too.

**3. Who you are counts, and not where you are.** "Inside" was once a synonym for "trusted". With laptops in cafés and servers in three clouds, there is no inside any more. So every service checks for itself who is asking.

*For you:* "But I am in the VPN!" explains less and less. A *refusal* may come from a system that knows nothing about networks.

**4. Nobody types into routers any more.** The wanted state is in a file, a program compares it with reality and corrects the difference. This is how fast large networks are changed, and how fast they are broken too. The largest failures of recent years were rarely caused by broken cables. They were correct commands, delivered everywhere at once.

*For you:* the first question is no longer "what is broken?", but **"what was changed?"**.

**5. Machines talk to machines.** Most traffic in a data centre has no human at either end. Computers that train AI models are the extreme case: thousands of them send at exactly the same moment, and all wait for the slowest. For them a single lost packet is expensive, and a separate kind of network is being built.

*For you:* unless you work in such a data centre, not much changes. But the technology will reach you in ten years, as always.

## Where things stand

### Addresses

IPv6 is no longer the future, and IPv4 is not the past. Mobile networks and large providers run on IPv6 and carry IPv4 only as a guest. Many offices still have only IPv4. You will need both for the rest of your career, and above all the ability to see **which of the two** is broken.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** about half of Google's users come over IPv6. On 28 March 2026 it was [more than 50 % on a single day](https://www.shopifreaks.com/google-data-shows-ipv6-carried-50-1-of-internet-traffic-for-a-single-day-in-march-a-symbolic-milestone-for-the-long-delayed-protocol/) for the first time. The differences are huge: [73 % in France and 72 % in India, 10 % in Spain](https://pulse.internetsociety.org/en/blog/18-years-later-ipv6-reaches-majority/).
</div>

### Encryption

TLS 1.3 is the normal case. Three things are happening on top of it.

**A new kind of key.** A large quantum computer could break today's key exchange. None exists yet. But somebody can record your traffic *today* and read it *then*. So browsers and servers already use two methods at once, the old one and a new one called ML-KEM. Whoever wants to read along has to break both. For you, this means: the first TLS packet has become larger than 1,500 bytes and arrives in **two pieces**. Old firewalls that expect everything in one packet stumble over this.

**The name disappears.** With *Encrypted Client Hello* (ECH), the name of the website is no longer readable. Filters that sort by name in [TLS](/networking/services/tls/) become blind.

**Certificates live for a shorter time.** A stolen key should be useful for only a few weeks. So renewal has to run by itself. If it does not, you will get a visit from the fault *expired certificate* much more often.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** [73 % of the HTTPS connections](https://itwire.com/guest-articles/guest-opinion/a-year-in-milliseconds-2026-radar-year-in-review) that people make to Cloudflare use the new keys, up from about 60 % in January. ECH has been a standard since March 2026, as [RFC 9849](https://www.rfc-editor.org/info/rfc9849/). Since 15 March 2026 a public certificate may live for at most 200 days. From March 2027 it will be 100, and from March 2029 only [47 days](https://groups.google.com/a/groups.cabforum.org/g/servercert-wg/c/bvWh5RN6tYI).
</div>

### Transport

HTTP/3, and with it [QUIC](/networking/transport/quic/), carries a good part of the web. In your fault-finding this means: UDP port 443 is normal. Whoever blocks it makes the web a little slower and does not notice.

The next idea concerns [full queues](/networking/transport/tcp-congestion/). Until now, a sender only learns from a *lost* packet that it is too fast. By then, the queue is already full and everybody waits. With **L4S** (low latency, low loss, scalable throughput), the router marks packets *before* it is full, and the sender brakes gently and at once. The queue stays almost empty. Both sides have to take part: the router at the narrow point and the sender.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** HTTP/3 carries [about a fifth of the requests](https://radar.cloudflare.com/adoption-and-usage) that Cloudflare sees. L4S has left the laboratory: the American cable provider Comcast reported [more than 10 million homes](https://datatracker.ietf.org/meeting/125/materials/slides-125-tsvwg-l4s-update-livingood-00) in March 2026, with video calls and games in the cloud as the first users.
</div>

### Routing

[BGP](/networking/ip/bgp/) still believes what it is told. But two signatures are being added. **RPKI** says: this address range belongs to this network. So nobody can claim it by mistake any more. What it does not notice is a wrong *way* to the right owner. For this there is **ASPA**: each network signs who its providers are. A path that goes uphill again after going downhill is then recognisably nonsense.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** [around 70 % of all routes](https://bgpkit.com/blog/rpki-validation-ris-2016-2026/) are signed with RPKI. But a signature protects only those who check it, and [many networks still do not](https://ipregistry.co/blog/rpki-blind-spots/). ASPA is at the very beginning: a few per cent of the networks.
</div>

### Speed

Data centres double their speed every two to three years, and the reason is AI. When thousands of graphics cards wait for each other, the network decides how many of them really work. Two ideas compete there: InfiniBand, which never loses packets because nobody sends without permission, and Ethernet with a new transport protocol on top (**Ultra Ethernet**), which spreads the packets of one connection over all ways and sorts them at the end.

At home, Wi-Fi is no longer about the highest number. The next version promises something better: fewer dropouts.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** Ethernet with 1.6 Tbit/s became [a standard on 9 December](https://techblog.comsoc.org/2026/12/12/what-the-ieee-802-3dj-standard-and-1-6tbe-mean-for-high-speed-lans-and-infiniband/). That is one hundred and sixty times the 10 Gbit/s of a good office switch. Ultra Ethernet has had [version 1.0](https://www.linuxfoundation.org/press/uec-launches-spec-1.0) since June 2025. Wi-Fi 7 is in the shops. Wi-Fi 8 is a draft and is expected [in 2028](https://en.wikipedia.org/wiki/Wi-Fi_8).
</div>

### From space

Satellites used to be 36,000 km up, and a ping took more than half a second. The new ones fly at about 550 km, and it takes 25 to 50 ms. In return they race across the sky, and your connection moves to another satellite every few seconds or minutes. If somebody's ping jumps in a regular rhythm, ask what is on their roof.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** Starlink reported [12 million customers](https://mezha.ua/en/news/starlink-12m-users-312001/) in June. A second provider, Amazon Leo, has several hundred satellites in the sky and [wants to begin soon](https://www.lightreading.com/satellite/amazon-leo-inches-toward-service-launch).
</div>

### Attacks

[Floods](/networking/design/attacks-and-defences/) have become so large that hardly anybody can survive them alone. Most come from hundreds of thousands of cheap devices: cameras, TV boxes, routers whose owners know nothing about it. Protection against them has become a service that you buy, like electricity.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** the largest publicly reported flood had [31.4 Tbit/s and lasted 35 seconds](https://www.stingrai.io/blog/ddos-attack-statistics-2026). In the third quarter of 2026, Cloudflare counted [18.2 million attacks on networks](https://securityonline.info/cloudflare-ddos-report-q3-2026/). There were more than ever, but fewer giant ones, after the police had switched off four large botnets.
</div>

### Inside the machine

Here, much has already been settled. With **eBPF** you can load small, checked programs into the running Linux kernel. They can look at every packet, count it, redirect it or throw it away, without a new kernel and without a restart. Many container networks and load balancers are built this way, and so are good diagnostic tools (`bpftrace`, `pwru`). In the case of a fault, this means: `nft list ruleset` may be empty, and *still* somebody is throwing packets away. Look with `bpftool net` too.

And the network card is becoming a computer of its own (**SmartNIC** or **DPU**), with its own processor and its own Linux. In large clouds, the firewall and the virtual network run there. The server does not even notice them.

### What does not change

A cable is either plugged in or not. An address belongs to a network or does not. A packet needs a way there **and** a way back. A name leads to an address. A program listens or it does not. A queue fills up when more comes in than goes out.

Every fault that you will look for in the next thirty years is one of these.

## Check yourself

<details class="check">
<summary>Your company filters websites with a box that reads the name in the first TLS packet. For some sites the filter no longer works. What could be the reason, and what are the ways out?</summary>
<p>ECH: the name is encrypted. The company can filter earlier, in its own DNS server, or later, on the computer itself. In both cases, it moves from the middle to the ends. That is force number one.</p>
</details>

<details class="check">
<summary>Since a browser update, some users cannot open any HTTPS sites behind an old firewall. Others can. In tcpdump, you see that the first TLS message consists of two packets. What do you suspect?</summary>
<p>The new keys against quantum computers make the first message larger than one packet. The firewall waits for the whole name in the first piece and throws away what it does not understand. Update the firewall. Switching the new keys off in the browser is only an emergency exit.</p>
</details>

<details class="check">
<summary>A headline says: "New protocol makes the internet twice as fast." Which questions do you ask?</summary>
<p>Which of the five forces is behind it? Who has to take part: only the ends, or every router on the way? What does it do about the speed of light and about full queues? If everybody in the middle has to join in, it will take twenty years. If two ends are enough, it can be there next year.</p>
</details>

<details class="check">
<summary>In 2029, a certificate lives for 47 days. Your company has 60 servers and somebody who renews certificates by hand. How often would they have to do it, and what do you suggest?</summary>
<p>60 servers, each about eight to nine times a year (you do not wait until the last day): more than 500 renewals, two on every working day. So it has to run automatically, with ACME. And there must be an alarm for certificates that have less than two weeks left, because then the automation has failed.</p>
</details>
