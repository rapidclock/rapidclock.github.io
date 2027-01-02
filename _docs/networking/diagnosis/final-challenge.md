---
title: "The final challenge"
kind: playbook
description: Five tasks without hints. Repair faults that a dice has chosen, write a report that somebody can use, map your own network, design one, and take one over from somebody else. After that you can say that you know networks.
level: Advanced
time: 5 h
prereqs:
  - /networking/diagnosis/case-files/
  - /networking/diagnosis/unseen-networks/
  - /networking/diagnosis/slow/
  - /networking/diagnosis/intermittent/
  - /networking/design/who-may-talk-to-whom/
  - /networking/diagnosis/somebody-is-in-the-network/
---

## The situation

Until now there was always somebody who told you what the page is about. If it is called "ARP", then the fault will have to do with ARP. Real life has no headings.

So here are five tasks in which nobody tells you the topic. Together they are the exam of this track, but there is no mark. There is something better: after each one you will know exactly which page you should read again.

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

And because you know this office by heart by now, two of the ten rounds should happen somewhere else. If you left out one of the [eight networks that you have never seen](/networking/diagnosis/unseen-networks/), this is the moment.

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
<p>Guests: only to the internet, nowhere else, and not to each other. Medical devices: only to the one server and the one port they need, <strong>not to the internet, and not to each other</strong>. The last part is the switch's job: the two X-ray machines are in the same network, and what one sends to the other never passes the router. So their sockets are <a href="/networking/design/who-may-talk-to-whom/">isolated ports</a>. In this way, an infected device can reach a single port on a single server. This is how you protect what you can't update.</p>
<p>One switch per floor with power for phones and access points, and one more, configured identically, in the cupboard. That costs a few hundred, and a failure lasts twenty minutes instead of three days. The cable between the floors is the only thing you should lay twice, since it costs almost nothing while the walls are open.</p>
<p>DHCP and a name server that knows the local names run on the router, so that the house can work alone. If the internet is gone, the files are still there. A mobile phone line as a second way out is enough for e-mail and prescriptions.</p>
<p>The free sockets: switched off, or in the guest network. With "DHCP snooping" switched on, the switch ignores a home router that hands out addresses.</p>
</details>

### Task 5: Take over a small network

In all other tasks something was broken, and somebody called. Now nobody calls. A workshop with a shop in front has a small network, the person who looked after it has left, and from today on it is yours. "Nothing is broken," says the owner. "Just look whether it is all right."

This is how security work begins nearly everywhere: not with an alarm, but with a handover. The network is number 9 in the script of [Networks You Have Never Seen](/networking/diagnosis/unseen-networks/):

```bash
sudo apt install -y nmap
sudo ./netcases.sh 9 up
sudo ./netcases.sh 9 story
sudo ./netcases.sh 9 run edge cat /run/netcases/9/handover.txt
```

**Find the five weakest points, close them, and prove that everybody can still work.** Work in this order, and write it down:

1. **What is there?** Which machines, and which doors are open on each? Look from inside, from outside, and as a customer. (Scanning is allowed here, because it is your network.)
2. **Who needs it?** For each open door, find out who really uses it. The page from the person before you is a *claim*. The logs and the list of the router are *observations*. Where the two contradict each other, you have a find.
3. **What is worst?** You won't get everything done on the first day, so you need an order. For each door ask two questions: who can reach it? And what do they get if they walk through it?
4. **Close it.** Each time as near as possible to what you protect, and each time so that those who need it can still get in.
5. **Prove it.** `sudo ./netcases.sh 9 check` runs through the day of all these people. It names everything that no longer works. But of the weak points it only tells you how many are still open.

On the page you will read "The till is from the bank. Don't touch it." That means: change nothing *on* it. It doesn't mean that nobody may protect it from outside. That is even your only way.

And one rule, as in task 1: **if somebody can no longer work after your change, you have lost the round**, even if the network is now very secure. Put it back (`up` builds everything again) and think once more.

Take an hour and a half. If `check` says that all five are closed, and all people can work, write half a page for the owner: what was open, what could have happened, what you have changed, and what is still to be done. No abbreviations.

<details class="solution" markdown="1">
<summary>One way through, only after you have your own</summary>

**What is there?** First the view of a customer who sits in the shop with a phone, then the view of somebody anywhere in the world:

```text
guest$ nmap -n -sT -p 22,23,80,443,445,3389,5432,8000,8080 --open 192.168.7.0/24 | grep -v "^MAC\|^$\|latency\|^PORT\|Starting"
Nmap scan report for 192.168.7.1
8080/tcp open  http-proxy
Nmap scan report for 192.168.7.10
80/tcp   open  http
445/tcp  open  microsoft-ds
5432/tcp open  postgresql
Nmap scan report for 192.168.7.21
3389/tcp open  ms-wbt-server
Nmap scan report for 192.168.7.30
8000/tcp open  http-alt
Nmap scan report for 192.168.7.90
23/tcp open  telnet
80/tcp open  http
Nmap done: 256 IP addresses (7 hosts up) scanned in 3.04 seconds
stranger$ nmap -n -Pn -sT -p 22,23,80,443,445,3389,5432,8000,8080 --open 198.51.100.34 | grep open
3389/tcp open  ms-wbt-server
8080/tcp open  http-proxy
```

(The lines "Not shown" are left out.) So the customer sees six machines (the seventh in nmap's count is the phone itself), and five of them have open doors, the one with the database among them. And from outside, two doors are open, not one. The handover page said: "Customers have their own Wi-Fi. They can't get at our things", and "The router's settings page can only be opened from our own network". Both are wrong. Try the doors:

```text
stranger$ nc -w 2 198.51.100.34 3389; nc -w 2 198.51.100.34 8080
the screen of the counter
settings of the router
guest$ nc -w 2 192.168.7.10 445; nc -w 2 192.168.7.10 5432; nc -w 2 192.168.7.1 8080; nc -w 2 192.168.7.30 8000
the files of the workshop
customers: 412, notes: 88
settings of the router
service menu of the till
```

**Who needs it?** The remote desktop is for the tax adviser's helper, 192.0.2.20. Who really comes?

```text
edge$ conntrack -L -p tcp 2> /dev/null | grep "dport=3389" | grep -o "src=192.0.2.[0-9]*" | sort | uniq -c
      2 src=192.0.2.20
      7 src=192.0.2.66
```

Somebody else comes three times as often. 192.0.2.66 is on no list. If this were real, you would now stop here and first find out what this one has done on the computer at the counter: [Somebody Is in the Network](/networking/diagnosis/somebody-is-in-the-network/).

And the old server, which "can go, nobody uses it any more"?

```text
old$ cut -d' ' -f1,7 /run/netcases/9/old.access | sort | uniq -c
      1 192.168.7.20 /
      2 192.168.7.20 /invoices-2023.html
```

The owner, 192.168.7.20, opens old invoices on it, all day. Whoever had switched it off on the first day, trusting the page, would have had a very bad second day.

**The five, in this order:**

| | What | Who can reach it | What they get |
| --- | --- | --- | --- |
| 1 | Remote desktop, 3389 | the whole world | a computer in the middle of the company |
| 2 | Settings of the router, 8080, password `admin` | the whole world, and every customer | the router, and with it everything else |
| 3 | The customers' Wi-Fi is in the same network | every customer | files, counter, till, old server |
| 4 | The database, 5432, listens for everybody | everybody inside | all customers' data, past the program that checks who asks |
| 5 | The till can be reached, and it can reach everything | everybody inside | the way to the card payments, and from the till to all the rest |

You may have 1 and 2 the other way round. There are more finds, for example the open `telnet` door on the old server. It is not among the five, because after the repair of 3 no stranger gets there any more. Put it on the list for next week.

**Close them.** Numbers 1 and 2 are decided on the router alone, and half of number 5. This is the whole new `edge.nft`:

```text
flush ruleset
table ip nat {
  chain pre {
    type nat hook prerouting priority dstnat;
    iifname "wan" ip saddr 192.0.2.20 tcp dport 3389 dnat to 192.168.7.21
  }
  chain post {
    type nat hook postrouting priority srcnat;
    oifname "wan" masquerade
  }
}
table inet filter {
  chain input {
    type filter hook input priority filter; policy drop;
    ct state established,related accept
    iifname "lo" accept
    icmp type echo-request accept
    iifname "lan" ip saddr 192.168.7.20 tcp dport 8080 accept
  }
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    ct status dnat accept
    ip saddr 192.168.7.30 ip daddr 203.0.113.80 tcp dport 443 accept
    ip saddr { 192.168.7.30, 192.168.7.90 } counter drop
    iifname "lan" oifname "wan" accept
  }
}
```

Compare it with the old file line by line. The remote desktop is only passed on if the helper calls. The router itself now has a rule for its *own* doors (`input`, before that everything was allowed), and only the owner's laptop gets to the settings. The till may call the bank, on one port, and nothing else. The old server may not call anybody outside: it has no reason to, and nobody updates it.

(There is no IPv6 in this workshop. If you take these rules to a network that has it, two things are missing. `input` needs the [line for neighbour discovery](/networking/ip/ipv6-addresses/), or nobody gets out by IPv6. And `ip saddr` speaks only about IPv4, so the till would get out by IPv6. A line that names it by its hardware address (`ether saddr`), behind the one for the bank, stops it on both ways.)

First test the file, then load it:

```text
edge$ nft -c -f /run/netcases/9/edge.nft && nft -f /run/netcases/9/edge.nft
$ sudo ./netcases.sh 9 check
  Weak points still open: 3 of 5
Not healthy yet.
```

(The eight lines "works" are left out.) Three are still open, although the router now has good rules. You know the reason from network 7: the customer's phone and the files are on the same switch, and **what never passes the router can't be stopped there**. So the rest goes to the switch. Whatever comes in from the customer's socket or from the till may only go out to the router, and there the rules from above apply:

```text
sw$ nft add table bridge guard
sw$ nft add chain bridge guard ports "{ type filter hook forward priority 0; }"
sw$ nft add rule bridge guard ports iifname "{ guest, till }" oifname != edge counter drop
```

And the database gets no rule at all. It is better to repair the thing itself: it should only listen for its own machine.

```text
store$ sed -i 's/^listen = 0.0.0.0/listen = 127.0.0.1/' /run/netcases/9/db.conf; sh /run/netcases/9/db-restart.sh
LISTEN 0      5      127.0.0.1:5432 0.0.0.0:*
$ sudo ./netcases.sh 9 check
  works        the counter opens the notes
  works        the counter opens the files
  works        the till reaches the bank
  works        the tax adviser's helper sees the screen of the counter
  works        the owner opens an old invoice
  works        the owner can change the router's settings
  works        the owner and the counter have the internet
  works        a customer has the internet
  All five weak points are closed:
    - the remote desktop was open to the whole world
    - a customer's phone was in the middle of the company
    - the router's settings were open to customers and to the outside
    - the database answered everybody
    - the till could be reached, and could reach everything
Everybody can work.
```

**What is still to be done,** and belongs in the letter to the owner: a new password for the router (the old one is in every manual). Find out what 192.0.2.66 has done on the counter's computer. Better than a single allowed address for the helper: a [VPN](/networking/machines/tunnels-and-vpns/). A real network of their own for the customers instead of a rule on a socket. Move the old invoices to the new server, and *then* switch off the old one. A backup, and one attempt to restore something from it. And a page for the person who comes after you, in which only things are written that you have tested yourself.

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

<details class="check">
<summary>In task 5, the person before you has written one page. How many of its six points were true, and what do you learn from it for the page that <em>you</em> will write one day?</summary>
<p>Only one was entirely right: nobody outside the server needs the database. (That it was open to everybody nevertheless is not mentioned.) One was half right: the helper does use the remote desktop, but it was not "the only door". "Only from our own network", "their own Wi-Fi" and "nobody uses it" were wrong, and "don't touch it" about the till was a reason not to look. Probably nobody lied. It had been true once, or somebody had meant to do it. So write behind each sentence how you know it and on which day you tested it: "Settings page closed from outside, tested from my phone without Wi-Fi, 29 December."</p>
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
