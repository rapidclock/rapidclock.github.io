---
title: "netstat: Read the Network Tables"
description: "Follow one request from a listening socket to shutdown. Read TCP queues, UDP bindings, routes, interfaces and protocol counters on Linux, macOS and BSD, then investigate a change in exposure."
kind: tool
tool: netstat
level: Beginner
time: 60 min
prereqs:
  - /networking/transport/ports-and-udp/
  - /networking/transport/tcp-connections/
  - /networking/ip/routing/
next:
  - /networking/tools/ss/
  - /networking/tools/ip/
  - /networking/tools/tcpdump/
---

## What it is for

A page takes five seconds to appear. During those five seconds, is the browser still trying to connect? Has the server accepted the connection? Is a reply piling up because the browser has stopped reading? You can look while it happens.

`netstat` means **network statistics**. It is a program in its own right. Think of the kernel as keeping several notebooks while it moves data. One has a line for each socket, another lists directions to networks, a third keeps totals. Pick the notebook that could answer your question.

| Your question | Start with | Read it as |
| --- | --- | --- |
| Which local endpoints exist? | `netstat -an` | A snapshot of sockets |
| Which way could a packet go? | `netstat -rn` | A table of forwarding choices |
| Is an interface moving data or dropping it? | `netstat -i` | Counts for a particular interface |
| Are TCP retries or UDP errors increasing? | `netstat -s` | Protocol counters across many conversations |

A socket can disappear between two readings. A counter can still include something that happened last week. A route can exist while the next router is down. Before deciding what broke, say **which table, which machine and which time**.

## Your first run

Open a terminal. Use the system switch on this page to match your computer. You can follow the recorded Linux exercise even without installing anything.

- **Linux** has a version in the `net-tools` package. Try `netstat --version`. On Debian or Ubuntu the package is available with `sudo apt install net-tools`. Small containers may have only a reduced BusyBox version. For everyday Linux work, [ss](/networking/tools/ss/) gives richer socket details and [ip](/networking/tools/ip/) covers routes and interfaces.
- **macOS** ships its own BSD-derived program. Use `man netstat` for your installed release. Press `q` to leave the manual.
- **BSD** is a family of systems. This page uses FreeBSD for specific comparisons. The **macOS and BSD** tab gives macOS commands with FreeBSD notes. If you use OpenBSD or NetBSD, check the local manual before borrowing switches.

```bash
netstat -an
```

`-a` includes servers waiting for connections. `-n` keeps addresses and port numbers numeric. With names enabled, the program may wait for name lookups and show a familiar service name merely because it recognizes a port number.

Find a heading containing *Local Address* and *Foreign Address*. Ignore any later Unix socket section for a moment. Choose one TCP row. The local end belongs to the machine where you ran the command. The foreign end is its peer, even when both programs are on the same computer. If there are no TCP rows, the next exercise gives you one.

## What happens underneath

A program asks the kernel for a socket, a handle for sending or receiving data. A TCP server binds one to an address and port and asks the kernel to listen. As clients arrive, the kernel creates a separate connected socket for each successful conversation. The original listener stays available for the next client.

`netstat` reads this local state. On Linux much of it is exposed through files under `/proc/net`. A **network namespace** gives a group of programs its own view of sockets, routes and interfaces. Inside a container you may be reading a different set of tables from the host. Record where you ran the command. Looking up names can produce extra traffic, another reason to begin with `-n`.

## Level by level

### Level 1: Create a listener you can recognise

Download [socket_lab.py](/assets/labs/socket_lab.py). It needs Python 3.8 or newer, serves fixed HTTP replies and binds only to IPv4 loopback. In a terminal in the download directory, run `python3 socket_lab.py`. Leave it running. If it says the address is in use, identify the existing owner before continuing. Avoid sending requests to an unknown service.

In a second terminal choose the command for your machine.

<div class="code-tabs os-tabs">
<div class="tab-panel" data-lang="linux" markdown="1">

```bash
netstat -lntp
```

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```bash
netstat -an -p tcp | grep LISTEN
```

</div>
</div>

Here is the Linux run from a disposable Debian container with net-tools 2.10. The process number will vary.

{% capture out %}

```text
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
[[tcp]]        0      0 [[127.0.0.1:8765]]          [[0.0.0.0:*]]               [[LISTEN]]      [[128/python]]
```

{% endcapture %}
{% capture notes %}

1. TCP. A UDP socket can use the same number independently.
2. Local IPv4 loopback and port 8765. Another machine cannot address this socket directly over the network.
3. No particular client yet. This wildcard is in the **peer** column. The local address is still restricted.
4. Ready to accept TCP connections. No HTTP request is required for this row to exist.
5. Process ID 128, running Python. On Linux `-p` requests this information. Permissions can hide it.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

On macOS look for `127.0.0.1.8765`. The final dot separates the port. For ownership use `lsof -nP -iTCP:8765 -sTCP:LISTEN`. On FreeBSD use `sockstat -4 -l` and match the local port. Several worker processes can share one listener.

### Level 2: Watch one request appear twice

In the second terminal run the following [curl](/networking/tools/curl/) request. The server deliberately waits five seconds before answering.

```bash
curl -sS --max-time 8 http://127.0.0.1:8765/slow
```

During the wait, use a third terminal. Repeat the request if you miss it. The filter simply keeps lines containing the digits 8765. Verify the port column yourself.

<div class="code-tabs os-tabs">
<div class="tab-panel" data-lang="linux" markdown="1">

```bash
netstat -antp | grep 8765
```

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```bash
netstat -an -p tcp | grep 8765
```

</div>
</div>

Here are the relevant rows from the recorded `netstat -antp` run, with unrelated rows omitted. A Python HTTP client requested the same `/slow` path in the recording. Your client process will say `curl`.

```text
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 127.0.0.1:8765          0.0.0.0:*               LISTEN      128/python
tcp        0      0 127.0.0.1:8765          127.0.0.1:41246         ESTABLISHED 128/python
tcp        0      0 127.0.0.1:41246         127.0.0.1:8765          ESTABLISHED 131/python
```

Cover the last line and predict it from the second. The server's peer port is 41246, a temporary port the kernel picked for the client. Swap the local and peer endpoints and you have the client's view. **Three rows describe one listener and one conversation.** When these programs run on different hosts, you usually see only the local half at each host.

The TCP handshake finished. Both queues are empty while curl is still waiting. In this controlled run we know why. The server has read the request and is sleeping. In an unfamiliar service, compare application timestamps with the client wait before blaming a database or a network.

### Level 3: Follow a connection through shutdown

Run the port check again after the JSON arrives. Then stop the server with Ctrl+C in the first terminal and repeat. Here are the matching Linux rows from `netstat -ant` after the reply, before stopping Python.

```text
tcp        0      0 127.0.0.1:8765          0.0.0.0:*               LISTEN
tcp        0      0 127.0.0.1:8765          127.0.0.1:41246         TIME_WAIT
```

After shutdown only the second row remained briefly. The kernel keeps enough state to handle delayed packets and a repeated close. A process can be gone while this bookkeeping continues. For another comparison, the lab's `/berths` path answers immediately. It is much harder to catch in an established snapshot.

| State | What has happened here? | If it persists |
| --- | --- | --- |
| `SYN_SENT` | This end is trying to connect | Check destination, selected route and whether a reply comes back |
| `SYN_RECV` or `SYN_RECEIVED` | A request arrived and the handshake is incomplete | Compare return traffic, load and ordinary connection rates |
| `ESTABLISHED` | TCP can carry data in both directions | Inspect queues and application progress |
| `FIN_WAIT1` or `FIN_WAIT_1` | This side asked to finish sending | Check whether the peer acknowledges the close |
| `FIN_WAIT2` or `FIN_WAIT_2` | The peer acknowledged and may still send | Check whether it has work left |
| `CLOSE_WAIT` | The peer finished sending | Check whether the local program eventually closes its end |
| `LAST_ACK` | The local program closed after the peer | Look for the final acknowledgement |
| `TIME_WAIT` | Closing state is being retained temporarily | Compare turnover with normal traffic |

Several `CLOSE_WAIT` rows immediately after work finishes may be harmless. Track whether the **same** rows linger and whether new ones accumulate. A rising count together with file descriptor exhaustion is a stronger clue than a single large total.

### Level 4: Read queues without mixing units

For an established TCP socket, imagine two trays beside the local program. `Recv-Q` holds received bytes waiting for it to read. `Send-Q` counts outgoing bytes still outstanding, including data waiting for acknowledgement. A brief burst can fill either tray.

Suppose three samples two seconds apart show the following. These are practice numbers.

| Sample | Local Recv-Q | Local Send-Q | What would you check? |
| --- | ---: | ---: | --- |
| First | 0 | 0 | Record the owner and peer |
| Second | 32768 | 0 | Did a batch arrive? |
| Third | 65536 | 0 | Is the reader keeping up? |

The receive queue grew by 65,536 bytes over four seconds. That is a **net buildup** of 16,384 bytes per second. The arrival rate could be much higher if the program was also reading. Check worker capacity and pauses. If the send queue grows instead, compare the peer's receive queue with retransmissions and round-trip times. On Linux `ss -tin` helps separate a slow reader from missing acknowledgements.

For a listener the question changes to **how many connections are waiting to be accepted**. Use `ss -ltn` on Linux. On macOS and FreeBSD try `netstat -Lan`. Read the queue counts in order, including unaccepted connections, incomplete connections and the maximum. Compare repeated samples with connection failures. Treat a queue near its limit during a single burst differently from one that stays there after the burst ends.

### Level 5: Follow UDP and local sockets

On Linux compare `netstat -anu` and `netstat -anx`. On macOS or FreeBSD compare `netstat -an -p udp` and `netstat -an -f unix`.

A DNS server can receive a datagram from one client and the next from another. UDP has no TCP handshake to wait for. A wildcard peer can be perfectly normal. A UDP client may also pick a default peer. Seeing that address tells you the program made a choice. It gives no assurance that the peer answered.

A reverse proxy can listen on TCP 443 and pass each request to an application over a Unix domain socket. Look for the configured local path. If the proxy returns a gateway error, check that the application owns a live socket and the proxy account has permission to reach the path. A leftover file after a crash can look reassuring on disk. A missing pathname in the listing can also mean that the socket is unnamed. Compare against the service configuration before changing permissions.

### Level 6: Work out the next hop by hand

Read IPv4 routes with `netstat -rn -4` on Linux or `netstat -rn -f inet` on macOS and FreeBSD. Compare IPv6 with `netstat -rn -6` or `netstat -rn -f inet6` respectively. Here is the Linux container's recorded `netstat -rn` table.

```text
Kernel IP routing table
Destination     Gateway         Genmask         Flags   MSS Window  irtt Iface
0.0.0.0         172.17.0.1      0.0.0.0         UG        0 0          0 eth0
172.17.0.0      0.0.0.0         255.255.0.0     U         0 0          0 eth0
```

1. For `172.17.12.34` both rows match. The second fixes the first 16 bits, so it wins over the zero-bit default. The kernel can try direct delivery through `eth0`.
2. For Harbor's `192.0.2.80` only the default matches. The next hop would be `172.17.0.1`. `U` means the route is up, `G` means use a gateway. The final destination stays `192.0.2.80`. This exercise does not require sending a packet.
3. Imagine a VPN adds `192.0.2.0/24` through a tunnel. For that address the more specific route wins in this table. A working default tells you little about the tunnel.

On macOS a default can be labelled `default` and a direct link may appear as `link#` followed by a number. Read the outgoing interface too. Policy routing, source addresses and multiple tables can change the decision. Ask the kernel about a specific destination with `ip route get 192.0.2.80` on Linux or `route -n get 192.0.2.80` on macOS. See [routing](/networking/ip/routing/) for the matching rule.

### Level 7: Turn old totals into useful rates

Take two samples a known time apart. On Linux start with `netstat -i` and `netstat -ie`. On macOS use `netstat -ind` and `netstat -I en0 -nbd`, substituting your actual interface name. On FreeBSD use the name from `netstat -i`, perhaps `em0`. Identify the active interface from the route first.

- **RX and TX** mean receive and transmit. BSD headings often use `Ipkts` and `Opkts`. Packet counts and byte counts have different units.
- **Errors** count problems detected while receiving or sending. **Drops** can include discarded packets under resource pressure. Check driver definitions and [interface details](/networking/tools/ethtool/) before replacing hardware.
- **MTU** gives the maximum transmission unit for that interface. A smaller limit elsewhere on the path can still affect large transfers.

For practice, suppose the incoming byte count goes from 1,000,000 to 3,500,000 in ten seconds. Subtract first, then divide by ten. That gives 250,000 bytes per second. Multiply by eight for 2,000,000 bits per second, or 2 Mbit/s. This includes other applications. If a counter decreases, check for a restart, interface replacement or counter wrap before computing a rate.

Now run `netstat -s`. Narrow the view with `netstat -st` and `netstat -su` on Linux, or `netstat -s -p tcp` and `netstat -s -p udp` on macOS and FreeBSD. Apple's manual warns that TCP counters can all read zero without sufficient privileges. Confirm access and generate a known local request before trusting a row of zeros.

Compare TCP retransmissions before and after a slow download. A change could belong to another flow. Compare UDP delivery to closed ports with receive buffer errors. The first suggests checking the destination and listener. The second calls for checking arrival bursts and how fast the receiver reads. Use a scoped [packet recording](/networking/tools/tcpdump/) if the totals leave several explanations open.

### Level 8: Investigate a change in exposure

Suppose a release moves a local dashboard from `127.0.0.1:8765` to `0.0.0.0:8765`. The process name is unchanged. Work through this as a paper exercise. Leave the practice server on loopback.

1. **Establish the baseline.** Record the time, host or container, transport, family, bind address, port and expected service owner. Inspect IPv6 separately. A wildcard `[::]` can also accept IPv4 on some configurations.
2. **Confirm the change.** Compare the running process with its [parent and service definition](/cybersecurity/endpoints/processes/). Check the startup arguments, release settings and approved change record. Process IDs can be reused.
3. **Bound the exposure.** The wildcard widens the set of local addresses. Review host filtering, container port publication, proxies and [network boundaries](/cybersecurity/networks/segmentation/). A loopback-only service can still be published through a proxy. A wildcard alone cannot prove external access.
4. **Look for actual use.** Compare approved access logs, connection records and authentication events across the change window. Preserve timestamps and relevant evidence privately. A clean snapshot now cannot clear earlier activity.
5. **Repair and verify.** Restore the approved bind setting through the service configuration, restart under the normal change procedure and repeat the listing. Confirm the intended client still works and an approved test from the restricted side is denied. Add the expected listener inventory to release checks.

## What people get wrong

- **Copying flags between machines.** Linux `-p` shows process information. On macOS and FreeBSD it consumes a protocol argument. Linux `-l` selects listeners. On macOS lowercase `-l` expands IPv6 addresses and uppercase `-L` shows listen queues.
- **Using `-w` as a universal timer.** On Linux it selects raw sockets. For repeated snapshots try `netstat -ant 2`. On macOS or FreeBSD `netstat -I en0 -w 2` samples the chosen interface. Replace the interface name and use Ctrl+C to stop.
- **Counting every line as a user.** A browser can open several connections. HTTP/2 can carry many requests on one. A local conversation can appear twice.
- **Treating a remote port as an identity.** A peer on 443 could be a proxy, a shared service or another application. Check the owning process and application logs before attributing the traffic.

## Practise

### Is the network responsible for those five seconds?

Restart the loopback lab. Compare `/berths` and `/slow` using the same curl command from Level 2. Capture a socket snapshot during each. Predict the state, then compare the process and both queues. Stop the lab afterwards.

<details class="solution" markdown="1">
<summary>What result explains a slow request with no network traffic?</summary>

Both requests use the same local listener. The fast one may finish before the snapshot. During the slow one, the established pair can have empty queues because the server already read the request. Open `socket_lab.py` and find `sleep(5)`. That line explains the pause. The socket table alone could only narrow the possibilities. Repeating the fast request gives you a control.

</details>

### The same letters, two different reports

Paste `netstat -anp` into **Reference → Explain a command**. Switch operating systems without editing it. Then append a space and `tcp` on the macOS and BSD tab. Try the same experiment in [All Commands](/networking/tools/reference/#explain-any-command).

<details class="solution" markdown="1">
<summary>Which part changed, and why?</summary>

Linux splits this into `-a`, `-n` and `-p`. It can show the owning process. On the other tab the final switch needs a protocol. With the extra word, `-p tcp` is one instruction. Compare `netstat -rn -f inet6` there with `netstat -rn -6` on Linux. Both narrow the route report to IPv6.

</details>

### A busy server after a deployment

In a one-minute interval, completed requests double. TCP retransmissions rise from 100 to 105. The same application's `CLOSE_WAIT` count rises from 8 to 380 and stays there ten minutes after traffic returns to normal. Interface errors stay flat. Write down the first two checks you would ask for.

<details class="solution" markdown="1">
<summary>Which hypothesis should you test first?</summary>

Follow a sample of the original socket pairs and verify the process still owns them. Check open descriptor counts and the application's cleanup paths, especially exceptions introduced in the release. Five additional retransmissions across the machine give little context without traffic volume. Compare a known good version under similar load. After repair, old sockets should drain and new work should complete without steady descriptor growth.

</details>

## Check yourself

<details class="check">
<summary>A listener shows a wildcard in the foreign column and loopback in the local column. Who can connect directly?</summary>
<p>Clients that can reach that loopback address in the same network context. The peer wildcard means no client is selected yet. Check proxies and forwarding separately.</p>
</details>

<details class="check">
<summary>A route exists and the interface has transmitted packets. Has the destination received this request?</summary>
<p>Those observations describe a possible path and aggregate activity. Match the particular request with an acknowledgement, a second capture or a server log.</p>
</details>

<details class="check">
<summary>On modern Linux, which tools take over the main jobs?</summary>
<p>Use <code>ss</code> for sockets and timers, <code>ip route</code> for routes, <code>ip -s link</code> for interface counters and <code>nstat</code> for protocol counters. Check the sampling rules before comparing numbers across tools.</p>
</details>
