---
title: "How to find a fault"
kind: playbook
description: Stop guessing. Turn a complaint into a test, find what still works, cut the path in half, and prove that you have repaired it.
level: Beginner
time: 30 min
prereqs:
  - /networking/foundations/what-a-network-does/
  - /networking/foundations/layers/
  - /networking/tools/ping/
next:
  - /networking/diagnosis/map-a-network/
  - /networking/diagnosis/error-messages/
---

## The situation

"The shop is down." Ann stands at your desk. Three people already have an idea: restart the router, call the provider, "it was the update".

Each of these ideas could be right. If you try them one after the other, you may even be lucky. But next time you will be standing there again, just as helpless. And a restart destroys the evidence.

There is a better way, and it does not need more knowledge. It needs an **order**. People who find faults quickly do not know more causes than you. They ask better questions, and every answer takes half of the possibilities away.

## The way through

### Step 1: Make the complaint testable

"The shop is down" cannot be tested. Ask until you have one sentence with four parts:

- **Who?** Which machine, on which cable or Wi-Fi?
- **What?** Which address, which program, and *exactly* which message? Have it read to you. "Timed out" and "refused" are two different worlds.
- **Since when?** What happened shortly before? Nearly always, somebody has changed something.
- **Always?** Every time, sometimes, only with large files, only in the morning?

Now it says: "On the laptop, the old till program says *connection timed out* for `web.harbor.example`, since ten past nine, every time." Then reproduce it, as a single command. (If you want to type along, `sudo ./netlab.sh break firewall` puts exactly this fault into the lab. Try to forget the name.)

```text
laptop$ curl -4 -sS -m 10 https://web.harbor.example/
curl: (28) Connection timed out after 10004 milliseconds
```

(`-4`, because the till program only speaks IPv4.) This line is now your measuring instrument. **If you cannot make the fault appear, you will not be able to show that it is gone.**

### Step 2: Look for something that works

This is the step that beginners leave out. A fault alone tells you little. A fault next to something that is **almost** the same and works tells you everything, because the cause must lie in the difference.

Change one thing at a time:

| Compare | If the other one works, then |
| --- | --- |
| Another **computer**, same destination | It is this computer, its cable, or its address: a rule for it somewhere, or a second machine that has it too |
| Same computer, another **destination** | It is the destination, or the way to it. (The way begins on your own computer: `ip route get`) |
| Same machine, another **port** | The machine is there. It is a firewall, or the program. (If the port opens and only the page hangs, it can be the packet size) |
| The **number** instead of the name | It is DNS, or the name leads to a second address that does not work, often the IPv6 one |
| **IPv6** instead of IPv4 | The machine is running. It is a route, NAT or a rule for one of the two, or the program listens on only one of them |
| A **small** page instead of a large one | It is the [packet size](/networking/diagnosis/intermittent/), or loss |
| From the **server itself** | The program is fine. It is on the way, in the server's own firewall, or it listens only locally |

In our case:

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=26.0 ms
…
```

```text
laptop$ nc -vz -w 3 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) timed out: Operation now in progress
```

```text
laptop$ curl http://192.0.2.80/
<h1>Harbor</h1>
```

Same laptop, same server, same second. Ping comes through, port 80 comes through, port 443 does not. With three commands you have cleared *the way*: the cables, the routes, the provider's line, the server's power supply. Not the machines on it, mind you. Any of these routers can still have a rule. **What is left is something that knows what a port is.**

### Step 3: Draw the path

If the comparison does not solve it, take a pencil. Which stations does this request pass, one after the other? For the lab there are eight, and each has a test that reaches exactly as far as this place:

| | Place | It is fine up to here if |
| --- | --- | --- |
| 1 | My settings | `ip route get 192.0.2.80` names the right router and the right sender |
| 2 | Cable and switch | a neighbour answers: `ping 192.168.10.30` |
| 3 | Our router | `ping 192.168.10.1` answers |
| 4 | The provider | `ping 203.0.113.1` answers |
| 5 | The far router | `ping 198.51.100.2` answers |
| 6 | The server | `ping 192.0.2.80` answers |
| 7 | Its door | `nc -vz -w 3 192.0.2.80 443` says "succeeded" |
| 8 | The program | `curl -4 https://web.harbor.example/` brings the page. (`-4`, or curl takes another way, over IPv6. This is also the only test that needs the name) |

(Where do the addresses in lines 4 and 5 come from? Traceroute has shown them, on a day when everything worked. Write yours down on such a day.)

Without this row you will jump about and test some places twice and others never. If you do not know it, [draw a map first](/networking/diagnosis/map-a-network/).

### Step 4: Cut it in half

Now the most useful habit of all. Do not start at your end and work your way along. **Test in the middle.** With the table above, this means: begin with line 4. If it works up to there, the whole near half is innocent, and you go on with line 6. If not, the fault is in the near half, and you go on with line 2. What you find in the end is the first place that does not answer. Suspect it, and also the ones before it: a router can answer your ping and still not pass everything on.

{% include viz.html type="path-bisect" title="Eight places, one fault" %}

1. Let it search from the left with the fault at **door**. Seven tests.
2. Now **Always in the middle**. Three. With a path of 16 places it would be four.
3. Choose **I choose the tests** and find a hidden fault yourself. Can you do it in three every time?

You do not have to be exact about the middle. If you have a suspicion, cut near it. But choose tests whose answer **surprises you in both cases**. A test of which you know the result already is a waste of time.

### Step 5: Weigh the answers

Not every answer is worth the same.

- **An answer proves a lot.** If the server answers a ping, then the way there works, the way back works, and the server is running. All of it at once.
- **Silence proves almost nothing.** The question may have been lost, or the answer. Or somebody has decided not to answer pings. So never conclude from a single silence. Ask in another way.
- **A refusal is an answer.** `Connection refused` came from somebody. Nearly always it was the machine itself, and then the network is fine, all the way. But a firewall in between can say it in the machine's name. `tcpdump` on the server decides: did the question ever arrive?
- **What a machine believes is not what is true.** A routing table can be wrong. A diagram usually is.

When what they say does not fit together, [listen](/networking/tools/tcpdump/). What you see there has really passed. Put yourself in the middle here too: if the packet is seen in front of the router and not behind it, you have your place.

### Step 6: Say it aloud, then attack it

You now have a suspicion. Write it down as a sentence that could be wrong, and work out what would then have to be true:

> "A rule on our router blocks port 443 to this server, for IPv4. **Then** it must work over IPv6. **Then** it must fail from the desk next door too. **Then** the first packet must arrive at the router and not come out."

Try exactly these things. The brain loves evidence that agrees with it, so look for the kind that does **not**:

```text
laptop$ curl -6 -sS -m 10 https://web.harbor.example/
<h1>Harbor</h1>
```

It fits. Now go and look:

```text
gw$ nft -a list chain inet filter forward
table inet filter {
	chain forward { # handle 1
		type filter hook forward priority filter; policy drop;
		ip daddr 192.0.2.80 tcp dport 443 drop # handle 8
		ct state established,related accept # handle 2
		ct state invalid drop # handle 3
```

There it stands, the first rule in the list. (`-a` shows a number behind each rule, its *handle*. You need it in a moment.)

### Step 7: Change one thing

One. Before you do, write down how it was, so that you can go back. Here this is easy: copy the line with the rule. Then take away this rule, and nothing else:

```bash
nft delete rule inet filter forward handle 8
```

It runs on the router, and the 8 is the handle from the list. Now repeat the test from step 1:

```text
laptop$ curl -4 -sS -m 10 https://web.harbor.example/
<h1>Harbor</h1>
```

If it had not helped, you would **put the rule back** before you try the next thing.

If you change three things at once and it works, you know nothing. Was it the first? Do the other two do harm? In half a year you will have a network full of "it was like that, better not touch it".

### Step 8: Prove it, and write three lines

The command from step 1 works. That is half of the proof. The other half: **did you break something else?** In the lab, one command goes through everything that has to work:

```text
$ sudo ./netlab.sh check | tail -n 2
All 18 tests pass, so the fault is repaired. It was:
The office router silently drops traffic to the web server's port 443.
```

At work, you need such a list of your own: the shop, the mail, the printer, the way in from outside. Then ask the person who complained. "It works for me" is not enough.

And one more question, which is easy to forget: **does the repair survive the next restart?** You have changed the rules in the router's memory. If the bad rule also stands in the file that is read at the start (`/etc/nftables.conf`), it will be back after the next power cut.

Then write down: *what was seen, what the cause was, how you found out.* Three lines are enough. The same fault comes back more often than you think, and next time it will take you two minutes.

### The first two minutes, on one card

When nobody has told you anything, start with these six. They cut the usual path in good places, and each takes a second.

| | Command | It is good if | If not |
| --- | --- | --- | --- |
| 1 | `ip -br addr` | the card is `UP` and has an address that is not 169.254 | cable, [DHCP](/networking/services/dhcp/) |
| 2 | `ip route` | there is a `default via` | [ip](/networking/tools/ip/) |
| 3 | `ping` the router from line 2 | it answers | cable, switch, Wi-Fi, [arp](/networking/tools/arp/) |
| 4 | `ping 1.1.1.1` | it answers | router, provider: [traceroute](/networking/tools/traceroute/) |
| 5 | `dig +short` the name | an address comes back, the right one | [dig](/networking/tools/dig/) |
| 6 | `curl -v` the address | you see where it stops | [what the message means](/networking/diagnosis/error-messages/) |

(In the lab, line 4 needs another address. The lab has no real internet, so 1.1.1.1 gives "Destination Net Unreachable" there, even in perfect health. Use `ping 192.0.2.53`, the name server on the far side.)

Start in the middle if you like: if number 5 works, number 1 is fine too, because the question went out to a name server and came back. (Unless the name was still remembered nearby.) Numbers 2 to 4 are fine only if this name server stands outside. In the lab, and in most homes, it is the router itself, and a question to a neighbour needs no way out.

### What to do when you are stuck

- **You have believed something that you did not test.** Go through your list and ask of each point: did I see this, or did somebody tell me? "The cable is fine" is the classic.
- **You are testing something else than the user.** Another machine, another name, IPv6 instead of IPv4, no proxy.
- **There are two faults.** Then nothing fits together. Repair the one that you are sure of, and look again.
- **Explain it to somebody**, even if they know nothing about it. About half of the time you will find it in the middle of a sentence.

## Practise

<details class="check">
<summary>Ann says: "The internet is broken." What are your first three questions?</summary>
<p>What exactly did you do, and what does the message say, word for word? Does it happen with other sites too, and on the computer next to you? When did it last work? After these three you usually know which half to look in.</p>
</details>

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>netlab.sh break return-route</code>. Before you look anything up, write down the eight places, and find out with as few tests as possible where it stops.</summary>
<p><code>ping 192.0.2.80</code> gives nothing, so it is not the program. <code>ping 192.168.20.5</code> works, so it is not the laptop. Traceroute shows the provider in line 2 and then only stars. The provider's answer has come back to you, so our router passes packets on and translates too. Three tests, and it lies behind the provider. (The far router has forgotten the way <em>back</em> to us. From our side you cannot see this, only that it is not here. Now you can call the provider and say exactly where it stops.)</p>
<p>In the lab you are the provider too, so repair it. On the far router, <code>run isp2 ip route get 203.0.113.2</code> says "Network is unreachable": there it is. The way back leads to the near provider's address on the line between the two: <code>run isp2 ip route add 203.0.113.0/29 via 198.51.100.1</code>. Then <code>ping 192.0.2.80</code> once more, and <code>check</code>.</p>
</details>

<details class="check">
<summary>You suspect that the server's firewall blocks you. Which observation would prove you <em>wrong</em>?</summary>
<p>If tcpdump on the server never sees your packet arrive: tcpdump listens in front of the firewall, so the packet was lost before. Or if <code>ss -ltn</code> on the server has no line with this port: then nobody is listening. (A <em>timeout</em> or a <em>refusal</em> on the server itself proves nothing for you. A firewall can block the machine's own attempts too.)</p>
</details>

## Check yourself

<details class="check">
<summary>Why is "refused" better news than "timed out"?</summary>
<p>Because it is an answer. Nearly always, the packet has reached the machine, and the machine's answer has reached you. So everything between you is working, and only the program is missing. In the rare other case, a firewall has answered, and that is a clear trace too. With "timed out", you know nothing of this kind.</p>
</details>

<details class="check">
<summary>A path has 64 places. How many tests do you need in the worst case from one end, and how many when you always halve?</summary>
<p>63 and 6. Halving 64 six times leaves 1.</p>
</details>

<details class="check">
<summary>You have restarted the router, and it works again. Why is this not a good ending?</summary>
<p>Because you do not know why. The restart has deleted the tables, the memory and the log that would have told you. It will happen again. Next time, save the output of a few commands first. That takes a minute.</p>
</details>
