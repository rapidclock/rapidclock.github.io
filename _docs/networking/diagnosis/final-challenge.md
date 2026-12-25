---
title: "The final challenge"
kind: playbook
description: Four tasks without hints. Repair faults that a dice has chosen, write a report that somebody can use, map your own network, and design one. After that you can say that you know networks.
level: Advanced
time: 3 h
prereqs:
  - /networking/diagnosis/case-files/
  - /networking/diagnosis/unseen-networks/
  - /networking/diagnosis/slow/
  - /networking/diagnosis/intermittent/
---

## The situation

Until now there was always somebody who told you what the page is about. If it is called "ARP", then the fault will have to do with ARP. Real life has no headings.

So here are four tasks in which nobody tells you the topic. Together they are the exam of this track, but there is no mark. There is something better: after each one you will know exactly which page you should read again.

## The way through

### Task 1: Ten faults from the dice

You need [the lab](/networking/foundations/the-lab/). One command causes a fault and does *not* tell you which:

```bash
sudo ./netlab.sh fix              # everything healthy again
sudo ./netlab.sh break            # a random fault, secret
sudo ./netlab.sh shell laptop     # now it is your turn
```

The complaint is always the same: "I can't use the shop properly." Test with `curl -4` and with `curl -6`, because many faults hit only one of the two.

**The rules:**

- Before each command, say out loud what you expect. If the result is different, *then* you have learned something.
- Write down every command. You will need the list in task 2.
- You may only enter other machines when you can say why you need that one.
- When you are sure, write down your answer. Then **repair it with your own hands**, on the machine where the fault is. Not with `fix`.
- `sudo ./netlab.sh check` is the judge. If all tests pass, it also tells you what the fault was.

**The score** for each round:

| Commands until the right answer | You are |
| --- | --- |
| more than 15 | Learning. Read [the method](/networking/diagnosis/the-method/) once more, and use step 2 more |
| 8 to 15 | Solid. This is how most professionals work |
| 4 to 7 | Good. You cut the path in half without thinking about it |
| fewer than 4 | Either very good or lucky. Ten rounds will show which |

And one thing costs you the round: changing something before you know the cause. If you had been wrong, there would now be two faults.

If you want to be fair, count the commands of the repair separately. Two or three are enough for nearly all of them.

Do ten rounds, spread over several days. The first may take half an hour. The last ones take three minutes, and *this* is the feeling that you are looking for: the message appears, and you already know the two or three places where it can be.

And because you know this office by heart by now, two of the ten rounds should happen somewhere else. If you left out one of the [six networks that you have never seen](/networking/diagnosis/unseen-networks/), this is the moment.

### Task 2: A report that somebody can use

Take the hardest of your ten rounds and write half a page. This is not office work. Whoever can explain a fault has understood it, and whoever can't has been lucky.

```text
WHAT        Which program, from where to where, and the exact message
SINCE WHEN  And what had been changed shortly before
WHO         Who is affected, and who is not
CAUSE       One sentence. If you need two, look again
PROOF       The one or two outputs that leave no other explanation
REPAIR      What was changed, on which machine, word for word
CHECK       The command from the beginning, which now works
PREVENTION  What would have reported this before a person did
```

Give it to somebody who does not know about networks. After two minutes, they should be able to tell you what was broken. If they can't, the report is not finished.

A good example of one line under PROOF: "On the server, `tcpdump` shows that the first packet arrives from 192.168.10.20. This is a private address. So the router has not translated it." And a bad one: "NAT was broken."

### Task 3: Your own network

Now a network that nobody has built for practice. Take the one at home, and draw it as you learned in [mapping a network](/networking/diagnosis/map-a-network/). Only scan networks that are yours, or for which you have permission.

Your drawing is finished when it answers all of these questions:

1. Which prefix, which router, how many devices? Do you know *all* of them?
2. Who gives out the addresses, and from which range?
3. Who answers the names? Is it the router, the provider, or somebody else?
4. Do you have IPv6? With which prefix, and does it work?
5. Is your public address really yours, or does the provider translate a second time? (Compare the address your router has with the one that a website sees.)
6. How long is a round trip to the router, to the provider's first station, and to a server on another continent?
7. What happens to the second number when somebody uploads something?
8. What is the narrowest place: the Wi-Fi, the cable, or the line? With three measurements you can prove it.
9. Which ports are open on your own computer, and which program is behind each?
10. If the internet is gone tonight: which three commands do you type first, and in which order?

Many people find a surprise during this. An old device that nobody remembers. A cable that only does 100 Mbit/s. A queue with 800 ms in it, and the cure is one tick in the router's settings.

### Task 4: Design one

A practice with twelve doctors is moving into a new house. It has two floors. Each floor has 20 sockets for computers, and there are 6 phones, 4 printers, 3 access points and 2 X-ray machines with old software that nobody may update. The patients want Wi-Fi in the waiting room. Patient files are on a server in the cellar. If the internet is gone, they must still be able to work. There is no money for two of everything.

Draw it. Write down the prefixes, VLANs, and who may talk to whom. Then play the opponent of your own design. **This is what matters, not the drawing:**

- Can somebody in the waiting room reach an X-ray machine? Prove it with your own rules.
- What if the switch on the first floor dies? Who can no longer work, and what is in the cupboard for that?
- Where do addresses come from if the server in the cellar is off?
- An X-ray machine is infected. What can it reach?
- In three years they buy 30 more devices. Does your numbering still work?
- Somebody plugs a home router into a free socket. What happens?

<details class="check">
<summary>One possible answer, only after you have your own</summary>
<p>Five networks, each with its own VLAN and a prefix with room to grow, for example <code>10.40.10.0/24</code> for work, <code>.20</code> for phones, <code>.30</code> for medical devices, <code>.40</code> for guests, <code>.50</code> for servers and the administration of the switches. One router with a firewall between them. Its first rule for each network is "no", and then come the exceptions.</p>
<p>Guests: only to the internet, nowhere else, and not to each other. Medical devices: only to the one server and the one port they need, <strong>and not to the internet</strong>. In this way, an infected device can reach a single port on a single server. This is how you protect what you can't update.</p>
<p>One switch per floor with power for phones and access points, and one more, configured identically, in the cupboard. That costs a few hundred, and a failure lasts twenty minutes instead of three days. The cable between the floors is the only thing you should lay twice, since it costs almost nothing while the walls are open.</p>
<p>DHCP and a name server that knows the local names run on the router, so that the house can work alone. If the internet is gone, the files are still there. A mobile phone line as a second way out is enough for e-mail and prescriptions.</p>
<p>The free sockets: switched off, or in the guest network. With "DHCP snooping" switched on, the switch ignores a home router that hands out addresses.</p>
</details>

## Practise

<details class="check">
<summary>You have solved a round of task 1 with three commands. Was that good?</summary>
<p>Only if you could say <em>why</em> each of them was the right next step. If you first tried the last round's fault, and it was the same one, you were lucky. Do another.</p>
</details>

<details class="check">
<summary>In question 5 of task 3, your router says its address is 100.72.18.4, and a website says that you are 198.51.100.77. What does this mean, and what will not work?</summary>
<p>Addresses from 100.64.0.0/10 are for a second translation at the provider's. You share the public address with others. Nobody can connect to you from the outside over IPv4, however many port forwardings you set in your router. With <a href="/networking/ip/ipv6-in-practice/">IPv6</a> it is possible.</p>
</details>

<details class="check">
<summary>In task 4, somebody suggests: "We'll put everything in one network, and all devices get a good password." What is your answer in two sentences?</summary>
<p>The X-ray machines have software that nobody may update, so sooner or later somebody will get in without any password. In one common network they are then next to every patient file, and in their own network they are next to nothing.</p>
</details>

## Check yourself

<details class="check">
<summary>You stand in front of an unknown network with an unknown fault. What are your first three questions?</summary>
<p>"What exactly does the message say?" "Who has it, and who doesn't?" "What has been changed?" Then you write a single command that shows the fault, and look for something almost the same that works.</p>
</details>

<details class="check">
<summary>What is the difference between somebody who knows a hundred commands and somebody who can find faults?</summary>
<p>The second one knows, before pressing Enter, what each possible answer would mean. A command whose answer does not change what you do next is not a test. It is only typing.</p>
</details>

<details class="check">
<summary>And what do you do on the first quiet day after this track?</summary>
<p>Record how your network looks when it is <strong>healthy</strong>: round trips, speeds, the list of devices, a small recording with tcpdump. Everybody measures when it is broken. But only somebody who also knows the healthy numbers can see what is different.</p>
</details>
