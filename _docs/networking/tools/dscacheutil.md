---
title: "dscacheutil: Which Address Does My Mac See?"
description: "dig says the new address, and the Mac still opens the old one. Ask the Mac itself, find out which of three layers holds the old answer, and clear a memory only when it is really the guilty one."
kind: tool
tool: dscacheutil
level: Beginner
time: 35 min
prereqs:
  - /networking/services/dns/
next:
  - /networking/tools/dig/
  - /networking/services/dns-in-practice/
---

## What it is for

The shop has moved to a new address this morning. You ask [dig](/networking/tools/dig/), and it shows the new one. You open the shop in the browser of your Mac, and there is the old one. Who is lying?

Nobody. `dig` asks a name server. But the programs on a Mac don't do that. They ask *the Mac*, and the Mac has several places to look before it asks anybody: a list of its own, a memory, and perhaps a special name server that the VPN has brought along. `dscacheutil` asks the Mac in the same way as the programs do. **So with `dig` you see what the world says, and with `dscacheutil` what your Mac believes.**

The name stands for "Directory Service cache utility". It exists only on macOS. On Linux, `getent ahosts NAME` does the same job, and [dig, Level 6](/networking/tools/dig/#level-6-what-the-browser-really-does) shows it. You can read this page without a Mac, and the [box that explains commands](/networking/tools/dscacheutil/#reference) works everywhere. It only explains, it runs nothing.

(There is no Mac in our lab. So the outputs on this page are not recordings. They are written by hand after Apple's manual, and yours can look a little different.)

## Your first run

Ask for a name that every computer knows:

```text
$ dscacheutil -q host -a name localhost
name: localhost
ipv6_address: ::1

name: localhost
ip_address: 127.0.0.1
```

Read the command from the left: *query* (`-q`) in the category `host`, and there look for the entry whose `name` is `localhost`. The `-a` stands for *attribute*: it wants a key and a value.

The answer has a block for each kind of address. `127.0.0.1` and `::1` both mean "this computer itself". No name server was needed for this, because the line is in the file `/etc/hosts`. Switch off your Wi-Fi and try again: it still works.

It also works backwards, with the address as the key:

```bash
dscacheutil -q host -a ip_address 127.0.0.1
dscacheutil -q host -a ip_address ::1
```

And if a name does not exist? Then you see *nothing at all*. No error, no reason. Keep that in mind for later.

## What happens underneath

When Safari wants to open `shop.example`, it does not know any name server. It asks the system. The system goes through these places, and takes the first answer:

1. **The file `/etc/hosts`.** What stands here always wins.
2. **The memory.** Answers of the last minutes, until their time to live is over.
3. **A name server.** But *which one*? A Mac can know several: one for normal names, and one from the VPN that is responsible only for names ending in `company.example`.

This is why three commands can give you three different answers, and all of them are right:

| Command | Its question | What it does not see |
| --- | --- | --- |
| `dscacheutil -q host -a name NAME` | What does the Mac tell its programs? | From which of the three places it comes |
| `scutil --dns` | Which name servers does the Mac know, and for which names? | What they would answer |
| `dig NAME` | What does *one* name server say? | `/etc/hosts`, the memory, and the special servers of the VPN |

And there is a fourth layer above all of them. A browser has a memory of its own. It may even ask a name server of its own over HTTPS. And a connection that is already open does not ask for any name again.

## Level by level

### Level 1: Where are the two still the same?

Back to the shop. Take the name that makes trouble, and put the three questions one after the other. (In the lab, it is `web.harbor.example`. At home, use a name of your own.)

```text
$ dscacheutil -q host -a name web.harbor.example
name: web.harbor.example
ip_address: 192.0.2.79

$ scutil --dns
…
resolver #2
  domain   : harbor.example
  nameserver[0] : 192.0.2.53
…

$ dig @192.0.2.53 web.harbor.example A
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 4711
web.harbor.example.  120  IN  A  192.0.2.80
;; SERVER: 192.0.2.53#53(192.0.2.53)
```

Before you read on: what do these three tell you, and what is still open?

The Mac says `.79`, and the name server says `.80`. So they disagree. And we have asked the *right* server: `scutil` says that for names ending in `harbor.example`, 192.0.2.53 is responsible. If you had asked the normal server of your provider, you would have compared two things that have nothing to do with each other. **With a VPN, this is the most common mistake.** `dig` without an `@` does not know the special servers.

So the old address comes from the Mac itself: from `/etc/hosts`, or from its memory. And the 120? That is how long the *new* answer may be kept. It says nothing about how long the Mac will keep the old one.

Ask for IPv6 too (`dig … AAAA`, and the line `ipv6_address`). Programs like to take it first. If only the IPv4 address was changed, half of your colleagues still visit the old server.

### Level 2: First the file, then the memory

Look into the file first. It costs you one second:

```bash
grep -v '^#' /etc/hosts
```

If there is a line with this name, you have found the guilty one. Somebody has "just quickly tested something", perhaps you, perhaps last year. Clearing the memory does not help against this file. Take the line out, and ask again.

If the file is clean, then it is the memory, or a name server that you haven't thought of. Now it is worth looking at the clock. Ask once, wait until the old time to live is over, and ask again. (How long is that? If a name server still gives the old answer, `dig` shows the seconds that are left, as the number in front of `IN`. If all of them give the new one already, ask the person who looks after the zone what it was. Often it is an hour, sometimes a whole day.) If the Mac has the new address now, everything was in order. It was just not its turn yet.

There are options that look into the memory itself: `-statistics`, `-configuration` and `-cachedump`. On newer versions of macOS they often say only that they can't. Then you know nothing, and "nothing" is not the same as "the memory is empty".

### Level 3: Clear the memory, and know what you do

You find this line in a thousand places on the internet:

```bash
sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder
```

Never type a line with `sudo` that you can't read. So piece by piece:

- **`sudo`**: as the administrator. The second command needs its own.
- **`dscacheutil -flushcache`**: forget everything that this service has noted. Not only this name: all of them.
- **`;`**: when the first is finished, do the second, *even if the first has failed*. With `&&` instead, the second would run only after a success.
- **`killall -HUP mDNSResponder`**: this looks brutal, and is not. `mDNSResponder` is the program that asks the name servers and remembers their answers. `killall` sends a *signal* to all programs with this name. The signal `HUP` means here: "clear your memory". **Without the `-HUP`**, it would be the signal "please stop". (The system starts it again, but don't make a habit of it.)

Both commands say nothing when everything goes well. **So silence is not a proof.** The proof is the question from level 1: does the Mac say `.80` now?

When should you do this? Only if all three are true: the responsible name server already gives the right answer, `/etc/hosts` is clean, and you can't wait. In all other cases it does nothing, or worse: it removes the trace. If the *name server* still has the old address, your Mac forgets it and fetches the same old address again.

### Level 4: The Mac is right, and the browser is still wrong

You have cleared the memory. `dscacheutil` shows the new address, and the browser still shows the old shop. Now go up one floor:

1. **An open connection.** The browser still has a line to the old server. Quit the browser completely (not only the window), and start it again.
2. **A name server of its own.** Firefox and Chrome can ask over HTTPS, past the Mac. Look in their settings for "Secure DNS".
3. **An old page.** Perhaps it is the new server, and the page comes from the memory of the browser or of a [proxy](/networking/services/proxies/). An old text does not prove an old address.

The network tools of the browser (Option-Command-I, then *Network*) show the *remote address* of each request. (In Safari, first switch them on: Settings, *Advanced*, "Show features for web developers".) In the terminal, `curl -v https://shop.example/` shows it in the line `Trying`, because [curl](/networking/tools/curl/) asks the Mac as well. If curl is right and the browser is wrong, it is one of these three.

### Level 5: An address that nobody can explain

So far, the old address was the old address. But what if the Mac shows a third one, neither the old nor the new, and nobody in the company knows it?

Then **don't clear anything yet**. You would destroy the only trace. First write down: the time, the exact name, the network you are in, whether the VPN was on, and all three outputs from level 1. Then ask where it comes from:

| Where is the strange address? | What it probably is |
| --- | --- |
| In `/etc/hosts` | A forgotten test. Or a program has written it, and then you want to know which. Look at the date of the file with `ls -l` |
| Only in this café or hotel | Its login page. Before you have logged in, every name leads there |
| From a name server in `scutil --dns` that you don't know | A VPN, a filter program, or somebody has changed the settings. [Can you trust the name?](/networking/services/trust-the-name/) goes on from here |
| At the domain's own server, too | The owner has changed it. Ask them, on another way than by a mail to this domain |

Until this is clear, don't type a password there. If the browser warns about the certificate, **believe it**. That is exactly what the [certificate](/networking/services/certificates/) is for: somebody who only sends you to a wrong address can't show one for this name.

### Level 6: The other categories

`dscacheutil` can look up more than machines:

```bash
dscacheutil -q service -a name https
dscacheutil -q protocol -a name tcp
```

The first says which port `https` usually has: 443. The second says which number TCP has in the IP header: 6. Both only look into lists on this Mac. They don't tell you whether somebody is *listening* on port 443. For that, there is [netstat](/networking/tools/netstat/).

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| The same address as with `dig` | The name is fine | The connection: [curl](/networking/tools/curl/) |
| The old address, and the server has the new one | `/etc/hosts`, or the memory | Look into the file, then wait or clear |
| The old address, and the server has it too | The change has not arrived there | [dig, Level 3](/networking/tools/dig/#level-3-ask-somebody-else). Clearing does not help |
| Nothing | No such name, or no answer in time, or a typing mistake | `dig` says which of these it is |
| Only `ip_address`, no `ipv6_address` | There is no IPv6 address | Mostly fine |
| An address that nobody knows | Level 5 | Write everything down first |

## What people get wrong

- **"It shows what is in the memory."** It shows what the Mac *answers*. If nothing is in the memory, it goes and asks, and only then does it answer.
- **"No output, so the name does not exist."** It may also be a name server that does not answer. Only `dig` tells you the difference between `NXDOMAIN` and `timed out`.
- **"First flush, then look."** Then you will never know what it was. And next week it is back.
- **"`dig` works, so the name works."** Not on a Mac with a VPN. They ask different servers.
- **"A name with `.local` can't be found, so DNS is broken."** Names ending in `.local` don't normally go to a name server. The Mac calls them out [in its own network](/networking/ip/broadcast-multicast-anycast/), and the printer answers by itself. (Some companies have called their inner network `.local` all the same. The Mac asks their name server only for names with three or more parts, such as `wiki.company.local`, and only if this server is responsible for `.local`.)

## Practise

### Which layer is the old one?

A name has moved from `.79` to `.80`. Three colleagues, three pictures. For each: who is guilty, what do you do, and would clearing the memory help?

| Case | The responsible name server | `dscacheutil` | The browser |
| --- | --- | --- | --- |
| A | `.79` | `.79` | The old shop |
| B | `.80` | `.79` | The old shop |
| C | `.80` | `.80` | The old shop |

<details class="solution" markdown="1">
<summary>The three cases</summary>

**A: the name server.** The Mac only repeats what it is told. Look at the time to live in its answer, and ask the domain's own server. If that one is right, wait. If not, the change was never made. Clearing the Mac: useless.

**B: the Mac.** First `/etc/hosts`. If there is a line, take it out. If not, it is the memory. Waiting helps, and clearing helps as well. This is the only one of the three cases where it does.

**C: the browser.** An open connection, a name server of its own, or a stored page. Quit it completely, or compare with `curl -v`. Clearing the Mac: useless, it is already right.

The way is always the same: from the bottom to the top, and **the first layer that is wrong is the guilty one**. All above it only repeat it.

</details>

### Only with the VPN

`wiki.company.example` exists only inside the company. Your VPN is on, and your Mac still can't find the name. `dig wiki.company.example` says `NXDOMAIN`, with and without the VPN. A colleague with the same VPN opens the page without a problem, and gets the same `NXDOMAIN` from `dig`. Which command do you both run, and what do you compare?

<details class="solution" markdown="1">
<summary>Compare the lists of the name servers</summary>

`scutil --dns`, on both Macs, with the VPN on. The colleague has a block with `domain : company.example` and a name server in the company. If yours is missing, the VPN has not set it, and your Mac asks a server that doesn't know the inner names. That is a matter of the VPN's settings, not of your memory.

If the block is there on yours as well, ask that very server: `dig @THAT-ADDRESS wiki.company.example`. If it answers, look at `/etc/hosts`. If it is silent, the way through the [tunnel](/networking/machines/tunnels-and-vpns/) is broken.

And don't be confused by the `NXDOMAIN` of plain `dig`. It has asked the normal server, and that one is right: in the outside world, this name does not exist. It is the colleague's proof that `dig` without `@` is the wrong question here.

</details>

## Check yourself

<details class="check">
<summary><code>localhost</code> is found at once. Does this prove that the name server works?</summary>
<p>No. It is in <code>/etc/hosts</code>, and nobody was asked. Take a name that only the server in question can know.</p>
</details>

<details class="check">
<summary>You clear the memory, and the old address is back after a second. What does this tell you?</summary>
<p>That the memory was not guilty. The Mac has asked again and got the old answer again, from <code>/etc/hosts</code> or from a name server. Don't clear it a second time. Ask the server directly.</p>
</details>

<details class="check">
<summary>In a guide, you find <code>sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder</code>, in another one the same with <code>;</code>. When does this make a difference?</summary>
<p>Only when the first command fails. With <code>&amp;&amp;</code>, the second does not run then. With <code>;</code> it runs all the same. For finding a fault, type them one after the other. Then you see which one complains.</p>
</details>
