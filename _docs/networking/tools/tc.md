---
title: "tc: Build a Bad Line"
description: Your program works in the office, where everything is 1 ms away. Learn to make a line slow, distant and unreliable on purpose, to see how your program behaves, and to put it back.
kind: tool
tool: tc
level: Advanced
time: 25 min
prereqs:
  - /networking/transport/tcp-congestion/
  - /networking/tools/iperf3/
next:
  - /networking/diagnosis/intermittent/
  - /networking/diagnosis/slow/
papers:
  - gettys-2012
---

## What it is for

On your desk, the program is perfect. Then a customer opens it on a train, and it hangs. You cannot repair what you cannot see, and you cannot sit in a train every day.

`tc` ("traffic control") lets you bring the train to your desk. It changes the queue in front of a network card. You can tell this queue: hold every packet for 120 milliseconds. Throw away three in a hundred. Let through no more than 5 megabits per second. Everything behind it, the kernel, TCP, your program, believes that this is the real world.

The same tool has a second, serious use. On a router with a slow line, it keeps the queue short and shares the line fairly. That turns "nobody can make calls while she uploads" into "nobody notices".

**The delays in [the lab](/networking/foundations/the-lab/) are made with it.** The line of 1,800 kilometres is one line of `tc`.

## Your first run

The desk computer in the lab is 1 ms away from the laptop. Move it to another continent:

```text
desk$ tc qdisc add dev eth0 root netem delay 100ms 10ms

```

There is no output, and that means success. Now ping it:

```text
laptop$ ping -c 5 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 56(84) bytes of data.
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=200 ms
64 bytes from 192.168.10.30: icmp_seq=2 ttl=64 time=100 ms
64 bytes from 192.168.10.30: icmp_seq=3 ttl=64 time=96.1 ms
64 bytes from 192.168.10.30: icmp_seq=4 ttl=64 time=91.9 ms
64 bytes from 192.168.10.30: icmp_seq=5 ttl=64 time=94.3 ms
```

(The first one takes twice as long, because the desk first has to answer the question for its hardware address, and this answer waits for 100 ms too.) Now let the line lose one packet in ten as well. `replace` changes the settings of a queue that is already there:

```text
desk$ tc qdisc replace dev eth0 root netem delay 100ms 10ms loss 10%
laptop$ ping -c 100 -i 0.2 192.168.10.30 | tail -n 2
100 packets transmitted, 87 received, 13% packet loss, time 19978ms
rtt min/avg/max/mdev = 90.953/100.870/111.187/5.925 ms
```

And look at what you have set, together with its counters:

{% capture out %}

```text
desk$ tc -s qdisc show dev eth0
qdisc [[netem]] 8559: [[root]] refcnt 5 [[limit 1000]] [[delay 100ms  10ms loss 10%]]
 Sent 9100 bytes 94 pkt ([[dropped 13]], overlimits 0 requeues 0)
 [[backlog 0b 0p]] requeues 0
```

{% endcapture %}
{% capture notes %}

1. The kind of queue. `netem` ("network emulator") is the one that imitates bad networks. On an ordinary card you see `fq_codel`, `mq` or `noqueue`.
2. For everything that leaves through this card.
3. No more than 1,000 packets may wait. With a long delay and a high speed, this is quickly full, and then packets are lost that you did not want to lose.
4. What you have asked for.
5. What it has really done: 13 of 107, and not exactly 10 %. Chance is not a clockwork.
6. What is waiting at this moment: 0 bytes in 0 packets.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

**Now, before you do anything else, take it away again:**

```text
desk$ tc qdisc del dev eth0 root
```

Learn this line first. A forgotten delay on a test server has cost whole teams days of searching.

## What happens underneath

Between IP and the card there is a queue. Usually it is empty. Only when more comes in than can go out does it fill up. Watch it do that, and see why a longer queue does not help.

{% include viz.html type="link-delay" title="What a packet waits for" %}

1. Set **Send** to the small question and **Its length** to 1,000 km. Nearly all of the time is distance. This is what `delay` adds.
2. Choose the page in several packets. Now the speed of each link matters as well. This is `rate`.
3. Look where packets stand in line behind each other. In front of the slow link, each one waits longer than the one before it. A real line behaves like this when somebody uploads something, and `delay` alone cannot imitate that.

## Level by level

### Level 1: The four plagues

You can combine everything in one line. `replace` works whether something was set before or not, and `add` only if nothing was. But be careful between two experiments: `replace` keeps an old `rate`, `reorder` or `corrupt` that the new line doesn't name. So remove everything first, with `tc qdisc del dev eth0 root`.

| You want | Write |
| --- | --- |
| Distance | `delay 80ms` |
| Irregular delays, like in Wi-Fi | `delay 40ms 20ms rate 100mbit` (between 20 and 60. Without a `rate`, the packets also overtake each other, and TCP almost stops) |
| Losses | `loss 1%` |
| A slow line | `rate 5mbit` |
| Wrong order | `delay 20ms reorder 25%` |

For example a mobile phone on a train:

```text
sudo tc qdisc replace dev eth0 root netem delay 120ms 60ms loss 3% rate 5mbit
```

And now use your program. Does it show that it is waiting? Does it try again? Does it do everything twice? Usually you find something in the first five minutes.

**Clean up when you have finished.** A forgotten `netem` on a server is a real fault, and people look for it for days, because every cable is fine. It has one sign that gives it away: real networks are never this regular. A delay that is always the same, and that began on one day, was typed in by somebody. `tc qdisc show` on both ends shows it.

(`mbit` are megabits per second. `mbps` are mega**bytes** here, eight times as much. No other tool does it like this. And never leave out the `ms`: `delay 80` are 80 micro**seconds**, and nobody notices them.)

### Level 2: Only half of the way

`tc` works only on packets that **leave**. In the example above, the replies of the desk were delayed, and its incoming packets were not. For a ping, this makes no difference: 100 ms are 100 ms.

But it matters for speed. If you put `rate 5mbit` on the server, the download is slow, and the upload is not. For both, you need it on both sides, or on both cards of a router in between. That is how the lab does it: 2 ms and 50 Mbit/s on the router's side, the same on the provider's side.

### Level 3: Only one service

On a server that you are connected to over SSH, you don't want to slow down **yourself**. So build four lanes and put the bad line into the last one:

```text
desk$ tc qdisc add dev eth0 root handle 1: prio bands 4
desk$ tc qdisc add dev eth0 parent 1:4 handle 40: netem delay 200ms
desk$ tc filter add dev eth0 parent 1: protocol ip u32 match ip sport 80 0xffff flowid 1:4
desk$ tc filter add dev eth0 parent 1: protocol ipv6 u32 match ip6 sport 80 0xffff flowid 1:4
```

(`desk$ python3 -m http.server 80 > /dev/null 2>&1 &` gives the desk a web server first.) The first line makes the lanes. The second puts a delay into lane 4. The third and the fourth say who has to use it: whoever comes from port 80, over IPv4 and over IPv6. Why four lanes? `prio` fills the first three by itself, and some packets of SSH belong to the third. Nobody gets into the fourth without a filter. The difference:

```text
laptop$ ping -c 2 192.168.10.30
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=2.24 ms
64 bytes from 192.168.10.30: icmp_seq=2 ttl=64 time=0.761 ms
laptop$ curl -s -o /dev/null -w '%{time_connect}\n' http://192.168.10.30/
0.212922
```

Ping is as fast as before, and the web server is 200 ms away. The language for the filters is not pretty. Copy these two and change the number of the port.

### Level 4: On a Mac

macOS has no `tc`. The comfortable way is Apple's **Network Link Conditioner**, a switch in the System Settings with ready-made bad networks. It is part of the *Additional Tools for Xcode*, which you can download with a free developer account. iPhones have it, too, under *Developer*.

On the command line it takes two tools. `dnctl` makes a pipe with bad properties, and a rule of the packet filter leads packets into it:

```text
sudo dnctl pipe 1 config bw 5Mbit/s delay 60 plr 0.03
(cat /etc/pf.conf; echo 'dummynet-anchor "slow"'; echo 'anchor "slow"') | sudo pfctl -f -
echo 'dummynet in quick proto tcp from any port 443 to any pipe 1' | sudo pfctl -a slow -f -
sudo pfctl -e
```

And back:

```text
sudo pfctl -f /etc/pf.conf
sudo dnctl -q flush
```

FreeBSD has the same thing under the name `ipfw pipe`. Both come from the same old piece of software, *dummynet*.

### Level 5: The useful side

Your line has 20 Mbit/s of upload. Somebody sends a video, and everybody's calls break up. The reason is not that there is too little capacity. The reason is the long queue in the modem, in which the small packets of a call have to wait behind the large ones of the video.

You can't change the modem. But you can take care that its queue never fills up. Send a little less than the line can carry. Then the queue forms at **your** router, and there you can choose a clever one:

```text
sudo tc qdisc replace dev eth0 root cake bandwidth 18mbit
```

`cake` gives everybody a fair share, and lets the small and the rare ones go first. See it in the lab. First a simple brake of 10 Mbit/s with a long queue (`tbf`), as in a cheap modem. The laptop sends as fast as it can, and pings at the same time:

```text
desk$ iperf3 -s > /dev/null 2>&1 &
laptop$ tc qdisc replace dev eth0 root tbf rate 10mbit burst 32kb latency 400ms
laptop$ iperf3 -c 192.168.10.30 -t 8 > /tmp/upload &
laptop$ ping -c 5 192.168.10.30 | tail -n 1
rtt min/avg/max/mdev = 41.229/69.797/93.244/17.806 ms
laptop$ grep receiver /tmp/upload
[  5]   0.00-8.12   sec  9.25 MBytes  9.56 Mbits/sec                  receiver
```

(Wait until the eight seconds are over before you type the last line.) Now the same with `cake`:

```text
laptop$ tc qdisc replace dev eth0 root cake bandwidth 10mbit
laptop$ iperf3 -c 192.168.10.30 -t 8 > /tmp/upload &
laptop$ ping -c 5 192.168.10.30 | tail -n 1
rtt min/avg/max/mdev = 0.961/1.399/1.911/0.331 ms
laptop$ grep receiver /tmp/upload
[  5]   0.00-8.04   sec  9.12 MBytes  9.53 Mbits/sec                  receiver
laptop$ tc qdisc del dev eth0 root
```

**The same speed, and fifty times less waiting.** It costs one line. Many home routers have this as a setting, often under the name *SQM* or *Smart Queue*.

**And the download?** That is the more frequent complaint, and `tc` only works on packets that leave. What comes from the provider arrives, and it has already waited in the provider's queue. The way out is a detour: a card that exists only in software, `ifb0`. Everything that comes in is first sent *out* through it, and there you can brake it. In the lab, `eth2` is gw's port to the provider:

```text
laptop$ iperf3 -c 192.0.2.80 -R -t 6 | grep receiver
[  5]   0.00-6.00   sec  33.8 MBytes  47.2 Mbits/sec                  receiver
gw$ ip link add ifb0 type ifb; ip link set ifb0 up
gw$ tc qdisc add dev eth2 handle ffff: ingress
gw$ tc filter add dev eth2 parent ffff: matchall action mirred egress redirect dev ifb0
gw$ tc qdisc add dev ifb0 root cake bandwidth 20mbit
laptop$ iperf3 -c 192.0.2.80 -R -t 6 | grep receiver
[  5]   0.00-6.00   sec  12.6 MBytes  17.6 Mbits/sec                  receiver
```

The second line makes a place where arriving packets can be handled. The third leads all of them (`matchall`) to `ifb0`. The fourth is the brake that you know. How can it help to brake what has already arrived? The packets that `cake` holds back or drops are not confirmed, so the senders out there slow down. After a moment, a little less arrives than the line can carry, and the queue at the *provider* stays empty. That is why the number has to be smaller than your line: take 90 percent of what you measure. To undo it: `tc qdisc del dev eth2 ingress; ip link del ifb0`.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| No output | It worked | `tc qdisc show dev eth0` |
| `Exclusivity flag on, cannot modify` | There is one already | `replace` instead of `add` |
| `Specified qdisc kind is unknown` | The kernel module is missing | `modprobe sch_netem`. In containers, often not possible |
| `Cannot delete qdisc with handle of zero` | There is nothing to delete | It is already normal |
| `dropped` goes up, and you have not set any `loss` | With `cake` and `fq_codel`, a few are normal: they drop early, so that the sender slows down. With others, the queue is full | Is the line really full? Or is `limit` too small for your delay? |
| `backlog` is never 0 | More comes in than goes out. Or you have set a `delay`: packets that are held back count too | This is where the delay comes from |

## What people get wrong

- **"I have set 50 ms, so a ping takes 100 ms."** Only if it is set on both sides. On one side, it is 50.
- **"1% loss is nearly nothing."** For a web page on a good line, almost. For a large file over a long distance, it takes away most of the speed. Try it, with `iperf3`.
- **"I test with a delay. That is enough."** Real bad lines are **irregular**. Add the second number to `delay`, and a little `loss`. The bugs come out then.
- **"It has been working for a while, so I leave it."** Restarting the machine removes everything that `tc` has set. If your router needs it, it belongs in a file that is run at the start. Put your lines into `/usr/local/sbin/queue.sh` (with `#!/bin/sh` on top, and `chmod 755`), and write a second file, `/etc/systemd/system/queue.service`:

  ```text
  [Unit]
  After=network-online.target
  Wants=network-online.target

  [Service]
  Type=oneshot
  ExecStart=/usr/local/sbin/queue.sh

  [Install]
  WantedBy=multi-user.target
  ```

  `sudo systemctl enable --now queue` runs it now and at every start. The proof is `tc qdisc show` after a restart.

## Practise

<details class="check">
<summary>Give the lab's <code>desk</code> a delay of 100 ms and a loss of 2%. Download something from it with <code>iperf3 -R</code>. How fast is it, compared with before? Then leave out the loss.</summary>
<p>With both, only a few megabits per second are left, although the "line" has no limit at all. Without the loss it is much faster again. The combination does it: after every loss, TCP needs many round trips to get going again, and each of them takes 100 ms.</p>
</details>

<details class="check">
<summary>Look at the queues of the lab's router: <code>tc -s qdisc show dev eth2</code> on <code>gw</code>. What do you find, and what would you have to change to make the line twice as fast?</summary>
<p>A <code>netem</code> with 2 ms and 50 Mbit/s. That is the access line. You would have to change it on both sides, on <code>gw</code> for the upload and on <code>isp1</code> for the download, and keep the delay:</p>
<p><code>gw$ tc qdisc replace dev eth2 root netem delay 2ms rate 100mbit</code><br><code>isp1$ tc qdisc replace dev eth0 root netem delay 2ms rate 100mbit</code></p>
</details>

<details class="check">
<summary>Open your own web site with 300 ms of delay, or with "slow 3G" in the developer tools of your browser. (No site of your own? Take any large shop or newspaper.) Which part is painful?</summary>
<p>Usually not the large picture. It is the chain: a script that loads a script that loads a font. Each link in the chain costs a full round trip.</p>
</details>

## The paper behind this

{% include paper.html id="gettys-2012" %}

## Check yourself

<details class="check">
<summary>You put <code>netem delay 100ms</code> on the server. The client pings the server: 100 ms. The server pings the client: how much?</summary>
<p>Also 100 ms. In the first case the answer is held back, in the second the question. Each ping passes this queue exactly once.</p>
</details>

<details class="check">
<summary>Why does <code>cake bandwidth</code> need a number that is a little <strong>below</strong> the speed of the line?</summary>
<p>So that the queue forms here, where it is handled cleverly, and not in the modem, which has a long and stupid one. If you send exactly as fast as the line or faster, the modem's queue fills up, and everything was in vain.</p>
</details>

<details class="check">
<summary>A test server has been strangely slow for two weeks, always by the same 80 ms. What do you type first?</summary>
<p><code>tc qdisc show</code>. A delay that is always the same and appears from one day to the next does not look like a real network. Somebody has tested something and forgotten to clean up.</p>
</details>
