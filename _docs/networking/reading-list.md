---
title: Reading List
layout: doc
permalink: /networking/reading-list/
kind: list
description: The papers, standards and books behind the Computer Networking track, with a note on what each says, why it matters and which part of it is worth your evening.
---

You do not need any of this to use a network or to repair one. But the people who built the internet wrote down what they were thinking, often in ten clear pages, and there is hardly a field in which the originals are so readable.

If you read only three, take these: *Congestion Avoidance and Control* for the best story, *The Design Philosophy of the DARPA Internet Protocols* for the reasons behind everything, and *Bufferbloat* because it probably concerns your own line.

## The papers

Oldest first. Each links to the page that explains it, so you can read the explanation before the paper, or in its place.

{% include paper-list.html track="networking" %}

## The standards

The rules of the internet are called **RFC**, "Request for Comments", and anybody may read them for nothing. They are not textbooks. Use them like a law: look up the one paragraph that you need. These are worth more than that:

| Document | Pages | Why |
| --- | --- | --- |
| [RFC 1180: A TCP/IP Tutorial](https://www.rfc-editor.org/rfc/rfc1180) | 28 | The only one that is meant as a lesson. It follows a packet through a router, step by step. From 1991, and still right except for the address classes |
| [RFC 1925: The Twelve Networking Truths](https://www.rfc-editor.org/rfc/rfc1925) | 3 | Published on the first of April and completely serious. "It is easier to move a problem around than it is to solve it" |
| [RFC 826: ARP](https://www.rfc-editor.org/rfc/rfc826) | 10 | How little a protocol needs. You can program it in an evening |
| [RFC 768: UDP](https://www.rfc-editor.org/rfc/rfc768) | 3 | A whole transport protocol on three pages |
| [RFC 791: IP](https://www.rfc-editor.org/rfc/rfc791) | 51 | Read the first ten pages, for the idea behind it |
| [RFC 9293: TCP](https://www.rfc-editor.org/rfc/rfc9293) | 98 | The current version, from 2022. It brings together forty years of corrections. The diagram of the states is what everybody looks up |
| [RFC 1034: DNS concepts](https://www.rfc-editor.org/rfc/rfc1034) | 55 | The part of the DNS standard that explains. RFC 1035 has the bytes |
| [RFC 8200: IPv6](https://www.rfc-editor.org/rfc/rfc8200) | 42 | Shorter than its reputation |
| [RFC 9110: HTTP](https://www.rfc-editor.org/rfc/rfc9110) | 194 | For looking things up: what does each status code *really* mean? |

**A trick:** at the top of the page it says "Obsoleted by" if there is a newer version. Look there first. A lot of advice on the web still quotes documents that were replaced ten years ago.

## Books

- **[Beej's Guide to Network Programming](https://beej.us/guide/bgnet/)**. If you want to write your own server in C: funny, free, and it has been the standard for decades.
- **[High Performance Browser Networking](https://hpbn.co/)** by Ilya Grigorik. TCP, TLS, Wi-Fi and HTTP from the point of view of speed. Free online. For everybody who builds web applications.
- **[Computer Networks: A Systems Approach](https://book.systemsapproach.org/)** by Peterson and Davie. A complete university textbook, free online. It asks why things are as they are.
- **TCP/IP Illustrated, Volume 1** by Fall and Stevens. Explains every protocol with real recordings, as this track does, only on a thousand pages. If you want to know something *exactly*, it is in there.
