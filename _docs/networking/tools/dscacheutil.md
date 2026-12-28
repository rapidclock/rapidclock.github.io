---
title: "dscacheutil: Which Address Does My Mac See?"
description: "Compare a Mac’s system lookup with a DNS reply, follow a VPN resolver choice and decide when a cache refresh is useful. Practise reading the exact command before making a change."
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

The shop moved to a new address this morning. A colleague checks DNS and sees the new server. Your Mac still opens the old one. Where did it get that number?

Imagine a receptionist with a contact list. Some numbers are written down locally. Some came from the company directory and were copied for a while. For a new question the receptionist may have to call another office. Asking for the number and asking **which office supplied it** are two different jobs.

`dscacheutil` is Apple's Directory Service cache utility. A **cache** keeps previous results so the next lookup can be faster. A host query asks the Mac for a record through its system lookup facilities. If necessary it can fetch a fresh result. An answer alone cannot tell you whether it came from the cache.

This page covers **macOS**. Linux and FreeBSD have their own lookup tools. You can work through the examples and type commands in [Reference](/networking/tools/dscacheutil/#reference) on any system. The explainer never runs them.

## Your first run

On a Mac open Terminal. Begin with a name that belongs to this computer.

```bash
dscacheutil -q host -a name localhost
```

Read it from left to right.

| Piece | What you just asked |
| --- | --- |
| `dscacheutil` | Use the Mac’s directory lookup utility |
| `-q host` | Query the category of machines and their addresses |
| `-a name localhost` | Keep the record whose name is `localhost` |

Here is an illustrative result. Field order varies.

```text
name: localhost
ip_address: 127.0.0.1

name: localhost
ipv6_address: ::1
```

Read each block as a name followed by an address. The usual loopback addresses are `127.0.0.1` and `::1`. You may see one or both. These point back to the same machine. You just tested a local lookup. Your Wi-Fi could be disconnected and this could still work.

Now reverse the question.

```bash
dscacheutil -q host -a ip_address 127.0.0.1
dscacheutil -q host -a ip_address ::1
```

Here the address is the input. See whether the result contains a name you recognise. A forward lookup can have several addresses, and several names can share one address. A missing reverse result does not invalidate a forward answer.

## What happens underneath

A program that asks the system to resolve a name can benefit from local host mappings, directory information and cached answers. When DNS is needed, the system can choose a resolver for the network interface or domain. A VPN can supply a resolver just for company names.

Three tools observe different parts of that process.

| Tool | Question it answers | What it leaves open |
| --- | --- | --- |
| `dscacheutil -q host -a name …` | What host record does the system lookup return now? | Which source supplied it and whether an app uses the same path |
| `scutil --dns` | Which DNS resolvers and scopes are configured? | Whether a server answered this lookup |
| [dig](/networking/tools/dig/) | What DNS reply did a particular server send? | Local host overrides, application caches and the Mac's full resolver selection |

A browser may have its own cached result, use encrypted DNS independently or reuse an existing connection. An application can therefore keep talking to the old address after the Mac starts returning the new one.

## Level by level

### Level 1: Check one change at a time

Pick a hostname you are allowed to use and whose expected address you know. The example name belongs to the private [Harbor lab](/networking/foundations/the-lab/). Substitute a real name from your own network if your Mac has no route to Harbor.

```bash
dscacheutil -q host -a name web.harbor.example
scutil --dns
```

1. Write down the time, exact hostname, VPN state and every address in the first result. Separate IPv4 from IPv6. Two tools can print the same set in a different order.
2. In the resolver report look for a domain matching the end of the hostname, its nameservers and any interface scope. A VPN-specific resolver can be more relevant than the first address printed.
3. If the intended resolver is reachable and approved for that name, compare its A and AAAA replies. In the private lab the recursive server is `192.0.2.53`. Keep private names within the approved network.

```bash
dig @192.0.2.53 web.harbor.example A
dig @192.0.2.53 web.harbor.example AAAA
```

If you are working on paper, use these illustrative excerpts from a Mac after a server move. The service owner expects IPv4 address `192.0.2.80`.

```text
dscacheutil
  name: web.harbor.example
  ip_address: 192.0.2.79

scutil --dns
  resolver #2
    domain   : harbor.example
    nameserver[0] : 192.0.2.53

dig (A)
  status: NOERROR
  web.harbor.example.  120  IN  A  192.0.2.80
  SERVER: 192.0.2.53#53
```

Start with the last line. The server that replied matches the one listed for `harbor.example`. Its **A** record gives the expected IPv4 address. The system lookup still returns an address ending in `.79`. We have found a disagreement. We have yet to show which server the Mac actually consulted, or whether it consulted one at all.

The `120` is the remaining time to live (TTL) in seconds for the **new** DNS answer. It tells you nothing about when the Mac's old answer will expire. Compare the **AAAA** record separately for IPv6. An app that prefers IPv6 can reach a different server even when both IPv4 answers agree.

Check the status, answer, TTL and server in your own result. If a server still has an old copy, clearing your laptop's cache can simply fetch that old copy again.

<details class="solution" markdown="1">
<summary>The system gives an old address, the intended resolver gives a new one and only VPN users are affected. What should you check next?</summary>

Confirm that the VPN actually installed a resolver for the expected suffix. Check whether the application used a short name with an added search domain. Repeat with the full hostname. Inspect `/etc/hosts` for an explicit override. A local mapping will survive a flush. Compare with a working Mac on the same network before changing configuration.

</details>

### Level 2: Separate names, services and listeners

```bash
dscacheutil -q service -a name https
dscacheutil -q protocol -a name tcp
```

The first question looks up the conventional service port. The second asks for an IP protocol number. HTTPS commonly uses port 443, while TCP is protocol 6. Think about what each number selects. IP needs to deliver the packet to the right transport. The transport needs to deliver its data to the right socket.

Neither lookup opens a connection. To find a local listener use [netstat](/networking/tools/netstat/). To test whether an intended web service replies, use [curl](/networking/tools/curl/). A successful directory query cannot confirm either fact.

### Level 3: Inspect the cache before clearing it

Check `dscacheutil -h` for your release. Some diagnostic reports have limited output or require additional privileges.

```bash
dscacheutil -configuration
dscacheutil -statistics
dscacheutil -q host -a name localhost
dscacheutil -q host -a name localhost
dscacheutil -statistics
```

Compare the two reports. A **hit** means the requested data was available in the relevant cache. A **miss** means that lookup could not be satisfied there. One request can cause several internal calls while other applications are working. Two repeated queries need not add exactly two hits. If the report is empty or unavailable, record that limitation. Do not turn it into a zero.

`-cachedump` requests an overview. `-buckets` adds information about how records are grouped internally. `-entries` can expose detailed cached records. Prefer a single targeted question whenever possible. Internal hostnames and directory records can reveal names and services that should stay private.

### Level 4: Read the two-command refresh safely

Paste this into **Explain a command** in [Reference](/networking/tools/dscacheutil/#reference). You do not need administrator access or a Mac to do this exercise. Leave Terminal alone for this step.

```bash
sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder
```

| Piece | Meaning |
| --- | --- |
| First `sudo` | Request administrator privileges for the first command |
| `dscacheutil -flushcache` | Clear the Directory Service cache across categories. This has a wider effect than removing one host |
| `;` | Wait for the first command to finish, then run the second even if the first failed |
| Second `sudo` | Request privileges separately for the next command |
| `killall -HUP` | Send the hangup signal to processes matching the name that follows |
| `mDNSResponder` | Apple's service for DNS and multicast DNS. On macOS this signal is commonly used to request a resolver cache refresh |

The shell recognises the semicolon without a preceding space. The option ends at `-flushcache`. A signal is a message to a process. How it responds depends on the program. Omitting `-HUP` changes the signal and can stop the service. Do not borrow this command for other systems or processes.

Replace `;` with `&&` in the explainer. Predict what happens if the first operation fails. With `&&` the shell skips the second. With `;` the second can succeed and its exit status can obscure the first failure. For troubleshooting on an authorised Mac, separate commands make it easier to check each result.

### Level 5: Decide whether a refresh is warranted

A cache flush affects other users and applications. Most records expire or get refreshed normally. Consider a controlled refresh only when the intended resolver is already correct, the system answer remains stale and you have ruled out local overrides and resolver selection.

1. Save the original lookup, expected result, resolver and time. If the new address is unexpected, verify the change with the service owner before discarding evidence.
2. On an authorised Mac, follow its administration guidance. If a refresh is appropriate, perform one step at a time. Check any error immediately. Success may produce no text.
3. Reissue the identical host query and compare both address families. Test a fresh connection using the intended hostname and normal certificate verification. An empty terminal after a flush is no proof of a fix.
4. If the system answer is right but an application still uses the old address, check its connection pool, DNS settings and caches. If the original answer returns, check the upstream resolver and published records. Repeated flushing can hide the pattern.

A name leading to an unexpected server deserves a [certificate check](/networking/services/tls/). Keep the hostname check enabled. A certificate warning is a reason to stop and investigate before sending private data.

## What people get wrong

- **“This shows only cached data.”** A query can fetch data and change the cache you are observing.
- **“A blank reply means the name does not exist.”** Check the spelling, category, key, resolver path and DNS status. A missing local result does not distinguish absence from a timeout.
- **“The Linux button makes this a Linux command.”** The utility belongs to macOS. On Linux, `getent ahosts localhost` asks the system lookup service. `resolvectl status` is useful where systemd-resolved runs.
- **“Every .local name goes to my normal DNS server.”** Multicast DNS commonly handles these names on the local link. Compare interface and network scope before drawing conclusions from a unicast DNS query.

## Practise

### Find the stale layer

The following are paper cases. For each, choose one observation that would change your decision before you clear anything.

| Case | Intended DNS resolver | Mac host query | Application |
| --- | --- | --- | --- |
| A | Old address | Old address | Old server |
| B | New address | Old address | Old server |
| C | New address | New address | Old server |

<details class="solution" markdown="1">
<summary>Compare your investigation with the worked decisions</summary>

**A.** Check the authoritative record and the recursive answer's remaining TTL. If the authority is already correct, measure whether the recursive copy expires normally. A local flush alone cannot correct the source.

**B.** Verify that the system uses the intended resolver for the suffix. Inspect the local host mapping and VPN settings. If the lookup remains stale with the right configuration, record the before and after values for a controlled refresh.

**C.** Check which address the application actually connected to, including IPv6. Compare a new connection with an existing one. If both reach the same new address, investigate a proxy or old content on the server. A page displaying old text does not establish that its IP address is old.

</details>

### Explain a lookup yourself

In [All Commands](/networking/tools/reference/) filter for `dscacheutil`. Select the example for an IPv4 reverse lookup. Clear the filter, then type `dscacheutil -q host -a ip_address 127.0.0.1` into the explainer. Change the last two arguments to `name localhost`.

<details class="solution" markdown="1">
<summary>What stayed the same?</summary>

The category stayed `host`. The matching key and value changed together. With `ip_address` you start from an address. With `name` you start from a hostname. In both cases the widget describes the command locally without contacting a resolver.

</details>

## Check yourself

<details class="check">
<summary>Does a successful localhost lookup prove that the VPN resolver works?</summary>
<p>No. Loopback can be resolved locally. Use an approved name specific to the VPN and check the resolver scope.</p>
</details>

<details class="check">
<summary>Can the Mac’s cache flush change the record published by the domain owner?</summary>
<p>No. The next lookup can still retrieve the same upstream answer. Compare the authoritative and recursive replies and their lifetimes.</p>
</details>

<details class="check">
<summary>Which separator runs the second command only after success?</summary>
<p><code>&amp;&amp;</code> tests for a zero exit status. The semicolon proceeds after either success or failure.</p>
</details>
