---
title: "How to find a fault"
kind: playbook
description: Stop guessing. Turn a complaint into a test, find what still works, cut the path in half, and prove that you have repaired it.
level: Beginner
time: 25 min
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

Now it says: "On the laptop, the old till program says *connection timed out* for `web.harbor.example`, since ten past nine, every time." Then reproduce it, as a single command:

```text
laptop$ curl -4 -sS -m 10 --cacert ca.crt https://web.harbor.example/
curl: (28) Connection timed out after 10004 milliseconds
```

(`-4`, because the till program only speaks IPv4.) This line is now your measuring instrument. **If you cannot make the fault appear, you will not be able to show that it is gone.**

### Step 2: Look for something that works

This is the step that beginners leave out. A fault alone tells you little. A fault next to something that is **almost** the same and works tells you everything, because the cause must lie in the difference.

Change one thing at a time:

| Compare | If the other one works, then |
| --- | --- |
| Another **computer**, same destination | It is this computer, or its cable |
| Same computer, another **destination** | It is the destination, or the way to it |
| Same machine, another **port** | The way is fine. It is a firewall, or the program |
| The **number** instead of the name | It is DNS |
| **IPv6** instead of IPv4 | The machine is fine. It is a route, NAT or a rule for one of the two |
| A **small** page instead of a large one | It is the [packet size](/networking/diagnosis/intermittent/), or loss |
| From the **server itself** | The program is fine. It is on the way, or it listens only locally |

In our case:

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=26.0 ms
```

```text
laptop$ nc -vz -w 3 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) timed out: Operation now in progress
```

```text
laptop$ curl http://192.0.2.80/
<h1>Harbor</h1>
```

Same laptop, same server, same second. Ping comes through, port 80 comes through, port 443 does not. With three commands you have cleared the laptop, both routers, all cables, the provider and the server's power supply. **What is left is something that knows what a port is.**

### Step 3: Draw the path

If the comparison does not solve it, take a pencil. Which stations does this request pass, one after the other? For the lab there are eight:

my settings, cable and switch, our router, the provider, the far router, the server, its door, the program.

Without this row you will jump about and test some places twice and others never. If you do not know it, [draw a map first](/networking/diagnosis/map-a-network/).

### Step 4: Cut it in half

Now the most useful habit of all. Do not start at your end and work your way along. **Test in the middle.** If it works up to there, the whole near half is innocent. If not, the whole far half is.

{% include viz.html type="path-bisect" title="Eight places, one fault" %}

1. Let it search from the left with the fault at **door**. Seven tests.
2. Now **Always in the middle**. Three. With a path of 16 places it would be four.
3. Choose **I choose the tests** and find a hidden fault yourself. Can you do it in three every time?

You do not have to be exact about the middle. If you have a suspicion, cut near it. But choose tests whose answer **surprises you in both cases**. A test of which you know the result already is a waste of time.

### Step 5: Weigh the answers

Not every answer is worth the same.

- **An answer proves a lot.** If the server answers a ping, then the way there works, the way back works, and the server is running. All of it at once.
- **Silence proves almost nothing.** The question may have been lost, or the answer. Or somebody has decided not to answer pings. So never conclude from a single silence. Ask in another way.
- **A refusal is an answer.** `Connection refused` came from somebody. The network is fine, all the way.
- **What a machine believes is not what is true.** A routing table can be wrong. A diagram usually is.

When what they say does not fit together, [listen](/networking/tools/tcpdump/). Packets do not lie. Put yourself in the middle here too: if the packet is seen in front of the router and not behind it, you have your place.

### Step 6: Say it aloud, then attack it

You now have a suspicion. Write it down as a sentence that could be wrong, and work out what would then have to be true:

> "A rule on our router blocks port 443 to this server, for IPv4. **Then** it must work over IPv6. **Then** it must fail from the desk next door too. **Then** the first packet must arrive at the router and not come out."

Try exactly these things. The brain loves evidence that agrees with it, so look for the kind that does **not**:

```text
laptop$ curl -6 -sS -m 10 --cacert ca.crt https://web.harbor.example/
<h1>Harbor</h1>
```

It fits. Now go and look:

```text
gw$ nft list ruleset
table inet filter {
	chain forward {
		type filter hook forward priority filter; policy drop;
		ip daddr 192.0.2.80 tcp dport 443 drop
		ct state established,related accept
		ct state invalid drop
```

There it stands, the first rule in the list.

### Step 7: Change one thing

One. Then repeat the test from step 1. If it has not helped, **put it back** before you try the next thing.

If you change three things at once and it works, you know nothing. Was it the first? Do the other two do harm? In half a year you will have a network full of "it was like that, better not touch it".

### Step 8: Prove it, and write three lines

Run the command from step 1 again. Then ask the person who complained. "It works for me" is not enough.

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

Start in the middle if you like: if number 5 works, 1 to 4 are fine too, because the question went out to a name server and came back. (Unless the name was still remembered nearby.)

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
<p><code>ping 192.0.2.80</code> gives nothing, so it is not the program. <code>ping 192.168.20.5</code> works, so it is not the laptop and not our router. Traceroute shows the provider in line 2 and then only stars. Three tests, and it lies behind the provider. (The far router has forgotten the way <em>back</em> to us. From our side you cannot see this, only that it is not here. Now you can call the provider and say exactly where it stops.)</p>
</details>

<details class="check">
<summary>You suspect that the server's firewall blocks you. Which observation would prove you <em>wrong</em>?</summary>
<p>If the same port also fails when you try it on the server itself. Or if tcpdump on the server never sees your packet arrive. In both cases the server's firewall has nothing to do with it.</p>
</details>

## Check yourself

<details class="check">
<summary>Why is "refused" better news than "timed out"?</summary>
<p>Because it is an answer. The packet has reached the machine, and the machine's answer has reached you. Everything between you is working, and what is missing is only the program. With "timed out", you know nothing of this kind.</p>
</details>

<details class="check">
<summary>A path has 64 places. How many tests do you need in the worst case from one end, and how many when you always halve?</summary>
<p>63 and 6. Halving 64 six times leaves 1.</p>
</details>

<details class="check">
<summary>You have restarted the router, and it works again. Why is this not a good ending?</summary>
<p>Because you do not know why. The restart has deleted the tables, the memory and the log that would have told you. It will happen again. Next time, save the output of a few commands first. That takes a minute.</p>
</details>
