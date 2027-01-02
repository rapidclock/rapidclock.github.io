---
title: "The Toolbox"
layout: section
permalink: /networking/tools/
description: "Twenty-one commands that show what a network is really doing. Each has a lesson that starts from zero and a quick reference for the day you are in a hurry, for Linux and for macOS."
---

You do not need to know twenty-one tools to begin. You need to know which **question** you have. Every tool here answers one, and says nothing about the others. (Two of them are there because systems differ: [netstat](/networking/tools/netstat/) does on a Mac what `ss` and `ip` do on Linux, and [dscacheutil](/networking/tools/dscacheutil/) exists only on a Mac.)

## Three kinds of answers

There are only three ways to find something out about a network:

- **Read what this machine believes.** Its addresses, its routes, its rules. It costs nothing, disturbs nobody and takes a second. But a belief can be wrong.
- **Ask, and see who answers.** You send something, and wait. An answer proves a lot. No answer proves little, because it could have been lost on the way there, on the way back, or been refused in silence.
- **Listen.** You look at the packets that really pass. What you see here has really passed, whatever anybody believes. (What stands *in* a packet can still be a lie: a sender's address is easy to fake.) But you have to stand in the right place, and it is a lot to read.

Now put the layers next to it, and you have the whole box on one page:

| Layer | Read what it believes | Ask, and see who answers | Listen |
| --- | --- | --- | --- |
| Application | the program's own log | [curl](/networking/tools/curl/), [openssl](/networking/tools/openssl/) | [Wireshark](/networking/tools/wireshark/) |
| Names | [dscacheutil](/networking/tools/dscacheutil/), `getent` | [nslookup](/networking/tools/nslookup/), [dig](/networking/tools/dig/), [whois](/networking/tools/whois/) | [tcpdump](/networking/tools/tcpdump/) |
| Transport | [ss](/networking/tools/ss/), [netstat](/networking/tools/netstat/), [nft](/networking/tools/nft/) | [nc](/networking/tools/netcat/), [nmap](/networking/tools/nmap/), [iperf3](/networking/tools/iperf3/) | [tcpdump](/networking/tools/tcpdump/) |
| IP | [ip](/networking/tools/ip/), [netstat](/networking/tools/netstat/), [nmcli](/networking/tools/nmcli/) | [ping](/networking/tools/ping/), [traceroute](/networking/tools/traceroute/) | [tcpdump](/networking/tools/tcpdump/) |
| Link | [ip](/networking/tools/ip/), [arp](/networking/tools/arp/), [ethtool](/networking/tools/ethtool/) | [arping](/networking/tools/arp/) | [tcpdump](/networking/tools/tcpdump/) |

One is missing: [tc](/networking/tools/tc/) does not find faults. It makes them, so that you can see how your program behaves on a bad line.

**Work from left to right.** Reading is quick, so do it first. Listening is slow, so do it last, when you know where to stand.

## Which one, for the question in your head

| You think | Take |
| --- | --- |
| "Is it me?" | [ip](/networking/tools/ip/) |
| "Is it there at all?" | [ping](/networking/tools/ping/) |
| "Where does it stop?" | [traceroute](/networking/tools/traceroute/) |
| "Is it the name?" | [dig](/networking/tools/dig/) |
| "Why does my Mac see the old address?" | [dscacheutil](/networking/tools/dscacheutil/) and [dig](/networking/tools/dig/) |
| "Is the door open?" | [nc](/networking/tools/netcat/) |
| "Is my program even listening?" | [ss](/networking/tools/ss/), and on a Mac [netstat](/networking/tools/netstat/) |
| "Is something getting lost, and since when?" | [netstat](/networking/tools/netstat/), twice, and subtract |
| "It connects, but what does it say?" | [curl](/networking/tools/curl/) |
| "Is it the certificate?" | [openssl](/networking/tools/openssl/) |
| "Is it the firewall?" | [nft](/networking/tools/nft/), with a trace |
| "Is it slow, or is it full?" | [iperf3](/networking/tools/iperf3/) |
| "Is the cable bad?" | [ethtool](/networking/tools/ethtool/) |
| "What else is in this network?" | [nmap](/networking/tools/nmap/) |
| "Who does this address belong to?" | [whois](/networking/tools/whois/) |
| "They say that they sent it. Did they?" | [tcpdump](/networking/tools/tcpdump/) |

## How these pages work

Every tool page has two views. **Learn** takes you from the first run to the advanced uses, in levels, and you can stop after any of them. **Reference** has the commands for a purpose, all options that matter, and the differences between Linux and macOS. Select any command there, and it is taken apart piece by piece. The switch between Linux and macOS holds for all pages, and the browser remembers it.

When you only want a command and do not know whose, use [All Commands](/networking/tools/reference/). It searches everything at once.

If you are new, take them in this order: **ip, ping, traceroute, dig, ss, nc, curl.** With these seven you can solve most problems. Then tcpdump, which makes you independent of what others claim. The rest can wait until you need it.
