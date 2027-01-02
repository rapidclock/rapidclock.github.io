---
title: "nslookup and host: The Quick Question"
description: Two small tools for the everyday question "which address has this name?". Learn what they leave out, when that matters, and why nslookup is the one that is there when nothing else is.
kind: tool
tool: nslookup
level: Beginner
time: 12 min
prereqs:
  - /networking/tools/dig/
next:
  - /networking/tools/whois/
  - /networking/services/dns-in-practice/
---

## What it is for

You are on the telephone with somebody who is not technical, and they have a Windows computer. Or you are inside a tiny container with almost no tools in it. You want to know which address a name has, and `dig` is not there.

`nslookup` is. It is part of Windows, of macOS and of most Linux systems, and it is even built into the small toolbox of many containers. It is older than most of the people who use it, and its output is less exact than dig's. For a quick question, that does not matter.

`host` is its polite little brother. It answers in whole sentences, and it is the shortest way to look something up. If you only want to **know**, use `host`. If you want to **find a fault**, use [dig](/networking/tools/dig/).

## Your first run

{% capture out %}

```text
laptop$ nslookup web.harbor.example
Server:         [[192.168.10.1]]
Address:        192.168.10.1#53

[[Non-authoritative answer]]:
Name:   web.harbor.example
Address: [[192.0.2.80]]
Name:   web.harbor.example
Address: [[2001:db8:80::80]]
```

{% endcapture %}
{% capture notes %}

1. **Whom you have asked.** Look at it every time. If this is not the server that you expect, the rest is about the wrong world.
2. This sounds like a warning and is not one. It only means: this server is not the home of the name, it repeats what it has learned. Almost every answer that you ever get is of this kind.
3. The IPv4 address.
4. The IPv6 address. `nslookup` asks for both by itself, and `dig` does not. (The older version on macOS asks for IPv4 only. There you also need `nslookup -type=aaaa NAME`.)
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

`host` says the same in fewer words:

```text
laptop$ host web.harbor.example
web.harbor.example has address 192.0.2.80
web.harbor.example has IPv6 address 2001:db8:80::80
```

## Level by level

### Level 1: Four questions for every day

```text
laptop$ host 192.0.2.80
80.2.0.192.in-addr.arpa domain name pointer web.harbor.example.
laptop$ host -t mx harbor.example
harbor.example mail is handled by 10 mail.harbor.example.
laptop$ host nosuch.harbor.example
Host nosuch.harbor.example not found: 3(NXDOMAIN)
```

The first is the other way round: from the address to the name. The second asks who takes the mail. In `nslookup` the same questions are `nslookup 192.0.2.80` and `nslookup -type=mx harbor.example`.

And whom do you ask? With both tools you write the server at the end, **without** an `@`:

```text
laptop$ nslookup web.harbor.example 192.0.2.53
Server:		192.0.2.53
Address:	192.0.2.53#53

Non-authoritative answer:
Name:	web.harbor.example
Address: 192.0.2.80
Name:	web.harbor.example
Address: 2001:db8:80::80
```

This works in the same way on Windows, and so it is the best question for a telephone call: "Please type `nslookup www.harbor.example` and read me the first two lines, and then the last two."

### Level 2: What they leave out

Three things that `dig` shows are missing here:

- **How long the answer may be stored.** So you cannot tell a fresh answer from an old one.
- **A clear verdict.** `nslookup` begins with `can't find` in both cases: if the name does not exist, and if the server has failed. Read on to the last word: `NXDOMAIN` or `SERVFAIL`.
- **The flags.** So you don't see whether an answer comes from the home of the name. Only the words "Non-authoritative" tell you that it does **not**.

(`host -v` and `nslookup -debug` show more. If you need that, use `dig`.)

### Level 3: Neither of them does what your programs do

`nslookup`, `host` and `dig` all go straight to a name server. Your browser does not. It first looks into the file `/etc/hosts` and into various memories. So a program may see something else than these tools. To see what programs see:

| System | Command |
| --- | --- |
| Linux | `getent ahosts web.harbor.example` |
| macOS | `dscacheutil -q host -a name web.harbor.example` |
| Everywhere | `ping web.harbor.example`, and read the address in the first line |

The last line is the emergency solution, and quite a good one: ping looks for names in the same way as other programs, and it shows the address that it has found, even if there is no reply. On a Mac, [dscacheutil](/networking/tools/dscacheutil/) shows more, and its page goes through the places from which a wrong address can come.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| An address | The name works | Test the [connection](/networking/tools/netcat/) |
| `** server can't find X: NXDOMAIN` | There is no such name | Typing mistake? Missing record? |
| `** server can't find X: SERVFAIL` | The server could not find out | [dig](/networking/tools/dig/), and ask another server |
| `** server can't find X: REFUSED` | This server does not work for you | Ask the right one |
| `communications error to ADDRESS#53: timed out`, `no servers could be reached` | No way to the server | Is this address right? Can it be reached? (Older versions, as on macOS, say `connection timed out` without the address. Then look up whom you ask: `cat /etc/resolv.conf`) |
| `*** Can't find X: No answer` | The name exists, but not with this kind of record. (Try it: `nslookup -type=txt web.harbor.example`) | Another `-type` |
| `Non-authoritative answer` | Normal | Nothing |

## What people get wrong

- **"Non-authoritative means that the answer is wrong."** It means second-hand. Nearly all answers are.
- **"nslookup is outdated and must not be used."** It was once announced that it would disappear. That was taken back more than twenty years ago. It is less exact, and that is all.
- **"It works with nslookup, so it works in the browser."** They go different ways. See Level 3.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, write the line <code>192.0.2.99 web.harbor.example</code> into <code>/etc/netns/laptop/hosts</code>, which is the laptop's hosts file. Compare <code>host web.harbor.example</code> with <code>getent ahosts web.harbor.example</code>. Which one does curl believe?</summary>
<p><code>host</code> still says 192.0.2.80, because it asks the name server. <code>getent</code> says 192.0.2.99, and so does curl. Run <code>netlab.sh fix</code> afterwards, or delete the file.</p>
</details>

<details class="check">
<summary>Look up <code>www</code> without an ending on your own machine: <code>nslookup www</code>. What is asked for in reality?</summary>
<p>Your machine adds the endings from <code>search</code> in <code>/etc/resolv.conf</code>, one after the other. In a company network, <code>www</code> may lead to the internal site. At home, you usually get <code>NXDOMAIN</code>.</p>
</details>

## Check yourself

<details class="check">
<summary>Somebody reads to you from Windows: "Server: UnKnown, Address: 10.8.0.1". They are at home. What do you ask?</summary>
<p>Whether a VPN is on. 10.8.0.1 does not look like a home router, and all their names go to this server. ("UnKnown" only means that this address has no name.)</p>
</details>

<details class="check">
<summary>You need to know whether an answer is still the old one, and how long it will stay. Which tool, and why?</summary>
<p><code>dig</code>. It shows the seconds that are left, and with <code>@</code> you can compare it with the home of the name.</p>
</details>
