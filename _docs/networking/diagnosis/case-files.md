---
title: "Case files"
kind: playbook
description: Eighteen real faults, each with a complaint and the recorded output of every command you may want to run. Find the cause with as few commands as you can.
level: Intermediate
time: 3 h
prereqs:
  - /networking/diagnosis/the-method/
  - /networking/diagnosis/cannot-connect/
  - /networking/diagnosis/slow/
next:
  - /networking/diagnosis/unseen-networks/
---

## The situation

Now it is your turn. In each case somebody comes to you with a complaint. They describe what they see, in their own words, and sometimes they are wrong about the cause.

You sit at the laptop in [the lab](/networking/foundations/the-lab/), and you may also look at a few other machines. Every output is real: each fault was caused in the lab, and then all these commands were run and recorded. This is the network, as a healthy one:

```text
  OFFICE                                      INTERNET                  DATA CENTRE

  laptop .20 --+
  desk   .30 --+-- sw1 ----+
  phone  dhcp -+           | eth0 .1
      192.168.10.0/24      |
                           gw ------------ isp1 ------------ isp2 -- sw3 --+-- web .80
      192.168.20.0/24      |   .2       .1      .1        .2   .1          +-- dns .53
                           | eth1 .1                              192.0.2.0/24
  files  .5 ------ sw2 ----+  203.0.113.0/29    198.51.100.0/30

  IPv6: office 2001:db8:10::/64 and 2001:db8:20::/64, data centre 2001:db8:80::/64
```

- `laptop` 192.168.10.20 and `desk` 192.168.10.30, in the office
- `files` 192.168.20.5, the file server in the room next door
- `gw`, our router: 192.168.10.1 on the inside, 203.0.113.2 on the outside
- `isp1` 203.0.113.1 and `isp2` 198.51.100.2, the provider's routers
- `web` 192.0.2.80, the shop (`web.harbor.example`), and `dns` 192.0.2.53, its name server

A healthy ping to the shop takes about 25 ms, and 20 MB take about four seconds.

## The way through

Don't click on everything. **Before each command, say what you expect.** If you are right, you have learnt little. If you are wrong, you are close to the cause.

The first nine or so need two or three commands. If you are stuck, take a hint. If you are wrong, look for the output that contradicts you.

And when you know the cause, the case is only half done. **Find it, repair it, prove it.** After the solution there is a line that brings the same fault into your lab. Say first on which machine you will type what, then do it, and only then open "Compare your commands". `sudo ./netlab.sh check` is the judge.

{% include case-files.html %}

## Practise

The cases above are recordings. In the lab, you can do the same live, and there you have to think of the command yourself:

```bash
sudo ./netlab.sh break       # one of the 19, at random
sudo ./netlab.sh shell laptop
```

<details class="check">
<summary>Find five random faults in a row, repair each of them, and let <code>check</code> confirm it. Write down for each how many commands you needed, and which one was superfluous.</summary>
<p>Three to five commands is good. If you need more than ten, look at your notes: usually you were testing one place several times, or you went on after you had already seen the answer.</p>
</details>

<details class="check">
<summary>Cause <code>duplicate-ip</code> and <code>stale-arp</code> yourself. Can you tell them apart from the laptop with a single command?</summary>
<p>Yes, with <code>ip neigh</code>. With <code>stale-arp</code> the line of the <em>router</em> is wrong and says <code>PERMANENT</code>. With <code>duplicate-ip</code> it is the line of the <em>desk</em>, and if you ask again it can change.</p>
</details>

<details class="check">
<summary>Which cases can you <em>not</em> repair yourself, and what do you send to the person who can?</summary>
<p>The ones at the provider: the loop, the lost way back, the packet size, the losses, IPv6. Send what you have measured: from where, to where, when, with which command, and the last place that answered. "It doesn't work" costs you a day in the queue.</p>
</details>

## Check yourself

<details class="check">
<summary>In which cases did ping tell you that everything was fine, although it was not?</summary>
<p>The two cases about names, the stopped program, the program that listens locally, the blocked port, the expired certificate, the wrong record, the packet size, the double address, and the narrow line while it was empty. Ping tests one thing only: whether small packets get there and back.</p>
</details>

<details class="check">
<summary>What do "refused", "timed out" and "could not resolve" tell you, each in one sentence?</summary>
<p>Refused: the machine is there, and nobody listens on this port. Timed out: something on the way there or back swallows packets. Could not resolve: it has not even started, because the number is missing.</p>
</details>

<details class="check">
<summary>In which three cases did you need the <em>other</em> end to be sure?</summary>
<p>The missing NAT, the lost way back, and the packet size. From here, all of them are only silence. At the server you saw that the calls did arrive, with which sender, and what became of the answers.</p>
</details>
