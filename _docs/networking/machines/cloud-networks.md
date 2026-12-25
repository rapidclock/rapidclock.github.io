---
title: "Cloud networks"
description: A network without cables, switches or routers that you could log in to. Learn where its rules hide, how a packet is stopped without a word, and how to find the one line that did it.
level: Advanced
time: 100 min
prereqs:
  - /networking/ip/routing/
  - /networking/ip/nat/
  - /networking/machines/firewalls/
  - /networking/machines/container-networks/
next:
  - /networking/design/topologies/
  - /networking/diagnosis/cannot-connect/
---

## The problem

You have rented three machines in a cloud. `front` serves the web page, `app` does the thinking, `data` keeps the prices. All three programs are running. The web page says: `504 Gateway Time-out`.

You do what you have learned. `ss -ltn` on `app`: port 8000 is open. `nft list ruleset`: no firewall. `ip route`: one default route, the same as on every other machine. `ip neigh`: the neighbour is `REACHABLE`. And yet tcpdump on `app` shows nothing at all. Somewhere between the two machines, the packet disappears.

In an office you would now walk to the switch, or log in to the router. Here there is no switch and no router. **Where do you look when the network is not a thing?**

## Building the idea

### Step 1: There is no cable

Your machine is a virtual one. It runs on a large computer in a hall, next to the machines of people you will never meet. When it sends a packet, the packet does not go into a cable. It goes to a **program of the provider** on the same computer. This program does everything: it looks up on which computer the destination lives, packs your packet into another one, and sends it there. You know this trick from [containers on several computers](/networking/machines/container-networks/). It is a tunnel, and the network that you see on top of it is an overlay.

For you, this has three consequences.

- **Nobody shouts.** There is no shared cable on which an ARP question could reach everybody. The program answers ARP itself. In [Google's cloud](https://docs.cloud.google.com/vpc/docs/compute-instance-netmasks) it does so even for addresses that nobody uses. So `ip neigh` says that a neighbour is `REACHABLE`, and all it proves is that the program is alive.
- **The rules are not on your machine.** Routes and firewalls are lines in a database of the provider. No command on the machine shows them. You find them in the web console, or with the provider's own command.
- **There is no small talk.** A packet that is not allowed is thrown away, without an ICMP message and without a reset. From the inside, all mistakes look the same: silence.

### Step 2: A network is a range of addresses

The first thing you create is your own private network. AWS and Google call it a **VPC** (virtual private cloud), Azure calls it a virtual network. You choose a range, for example `10.50.0.0/16`, and cut it into subnets, just as you did on [addresses and subnets](/networking/ip/addresses-and-subnets/).

The providers keep some addresses in every subnet for themselves. At AWS it is [five](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html): the first four and the last. So a /28 has room for 11 machines, and not for 14.

Think for a minute before you choose the range. One day you will want to connect this network with another one: with the office, with a second cloud, with the company you have just bought. If both use `10.0.0.0/16`, there is no way to say which of the two `10.0.1.7` is meant. Everybody takes `10.0.0.0/16`, because it stands in all the examples. Don't.

### Step 3: The route table outside

Each subnet has a **route table**. It works like every [routing table](/networking/ip/routing/): the longest prefix wins. But it does not belong to a machine. The program of the provider reads it when a packet *leaves* a machine of this subnet.

| Destination | Goes to |
| --- | --- |
| `10.50.0.0/16` | local |
| `0.0.0.0/0` | internet gateway |

The first line is always there. All subnets of a network reach each other, and you don't have to do anything for it. The second line is your decision, and it has a great effect:

- A subnet whose table leads to the internet gateway is called **public**.
- A subnet without this line is called **private**.

There is no switch with the names "public" and "private". It is this one line. If somebody deletes it, or attaches another table, a public subnet becomes a private one, and nothing on the machines looks different.

If no line fits, the packet is gone. Nobody says "no route to host", because your machine *has* a route: to the program. It has done its part.

### Step 4: Two ways out

The **internet gateway** is a translator, one to one. `front` has the private address `10.50.1.10` and the public address `192.0.2.90`. The gateway writes the public address in the place of the private one when a packet goes out, and the private one in the place of the public one when a packet comes in. The machine does not know anything about it. `ip address` shows only `10.50.1.10`, and a program that wants to listen on `192.0.2.90` gets an error.

Three things are needed so that somebody on the internet can reach a machine: a public address, a route to the internet gateway, and a guard who lets it in. If one is missing, you see a timeout.

The **NAT gateway** is for the machines that want to get out but shall not be reached: to fetch an update, to ask a payment service. It is like the router in your home. Many machines share its one public address, and a conversation can only begin inside. A trap that everybody walks into once: the NAT gateway itself needs a way out, so it must stand in a *public* subnet, and the table of the *private* one leads to it.

It forgets, too. At [AWS](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-troubleshooting.html), a connection that has been silent for 350 seconds is over. What this does to a pool, you have seen on [reused connections](/networking/transport/reusing-connections/).

### Step 5: Two guards

Between the machines stand two kinds of firewall, and they think in different ways.

The **security group** stands directly in front of each machine. It is [stateful](/networking/machines/firewalls/): when it has let a question in, the answer may leave. It only knows what is allowed. There is no order, and nothing can be forbidden. One line that fits is enough.

And it can do something beautiful. In place of an address you can write the name of another group: "port 5432, from everybody who wears `sg-app`". Tomorrow you start three more `app` machines, and they may ask the database at once, because they wear the same badge. No list of addresses has to be kept up to date.

The **network ACL** (access control list) hangs at the border of a subnet, and every packet that comes in or goes out is held up against it. Its lines have numbers, and the smallest one that fits decides, for allow or for deny. It is **stateless**. It does not remember any question, so it does not know what an answer is. If you let port 80 in, you also have to let the *answers* out. They go to the ports from which the visitors ask, and these are different each time. That is why such lists contain a line for the ports [1024 to 65535](https://docs.aws.amazon.com/vpc/latest/userguide/nacl-ephemeral-ports.html).

| | Security group | Network ACL |
| --- | --- | --- |
| Stands | At each machine | At the border of the subnet |
| Memory | Yes: answers pass | No: answers need a line |
| Can forbid | No, only allow | Yes |
| Order | None | By number, the first that fits |
| Between two machines of the same subnet | Works | Sees nothing |

This is the picture at AWS. Azure has one kind, the *network security group*. It has numbers *and* [a memory](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview), and you hang it on a subnet or on the network card of a machine. Google's [firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls) have numbers and a memory too, and belong to the whole network. The names change. The questions stay: *who may ask, does it remember, and who decides first?*

Which should you use? Security groups for everything. Leave the ACL as it is, open, unless you have to forbid something for a whole subnet. Two locks on every door sounds safer, but the second one has no memory, and that costs more nights than it saves.

### Step 6: Three pictures

All mistakes end in the same word, `timed out`. But you can stand at both ends, and there are only three pictures. Start tcpdump on the machine that *is asked*, and let the other one ask.

| On the machine that is asked | What it means | Where to look |
| --- | --- | --- |
| Nothing | The **question** is lost | Route table and ACL (out) of the one who asks. ACL (in), security group and public address of the one who is asked |
| `SYN` in, `SYN-ACK` out, again and again | The **answer** is lost | ACL (out) and route table of the one who is asked. ACL (in) of the one who asks |
| `SYN` in, `RST` out | Everything is fine with the network | The program: not running, another port, or it listens on `127.0.0.1` |

This is worth more than a list of a hundred causes. One recording, and half of the lines are out of the question.

And there is a second witness. Every cloud can write **flow logs**: one line for each conversation, with the addresses, the ports, and `ACCEPT` or `REJECT`. They must be switched on *before* the fault. What a missing route swallows does not have to appear in them as `REJECT`, for no guard has refused it.

### Step 7: Let the console think

The rules are lines in a database. So a program can read them all and calculate whether a packet would arrive, without sending one. Every large provider has such a program: AWS calls it [Reachability Analyzer](https://docs.aws.amazon.com/vpc/latest/reachability/what-is-reachability-analyzer.html), Azure has [IP flow verify and Next hop](https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-overview), Google has [Connectivity Tests](https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/concepts/overview). You ask "from this machine to that one, port 5432?", and it names the line that says no.

You will build one of your own on this page. Afterwards, you will know what it does, and also what it cannot see: whether the program is running.

## What people get wrong

- **"It is in a private subnet, so it is safe."** Private is one line in a table. One other line and a public address, and it is over. The security group is what protects the database, so write it as if the subnet were public.
- **"I have opened the port in the security group, so it has to work."** The port has to be open *and* there has to be a route in both directions, *and* the ACL has to let both through, *and* the program has to listen on the right address.
- **"ip neigh says REACHABLE, so the neighbour is alive."** The provider's program has answered, not the neighbour.
- **"I can't ping it, so it is down."** Ping is ICMP. If no line of the group allows ICMP, a healthy machine is silent.
- **"I allowed the group `sg-front`, and it still doesn't work."** A group as source means the [private addresses](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html) of its machines. Whoever uses the public address takes a different way and arrives with a different sender.

## Try it yourself

{% include viz.html type="net-scene" group="cloud" title="Four walks through a network that does not exist" %}

## See it for real

[The lab](/networking/foundations/the-lab/) can rent you a small cloud. It behaves like the ones that you pay for: the machines hang on a program in the middle, this program answers every ARP question itself, and all the rules are in one file, outside of the machines.

```text
$ sudo ./netlab.sh extra cloud
A small cloud has been rented beside the data centre: front (10.50.1.10, from outside
192.0.2.90) asks app (10.50.2.10), and app asks data (10.50.2.20). The settings of the
network are /run/netlab/cloud/cloud.conf. After a change: reload cloud
Try: run laptop curl http://192.0.2.90/price/tea
```

The file takes the place of the web console. Read it now, it is short:

```text
$ grep -v '^#' /run/netlab/cloud/cloud.conf

subnet   public      10.50.1.0/24   rt-public     acl-open
subnet   private     10.50.2.0/24   rt-private    acl-open

route    rt-public   0.0.0.0/0      internet-gateway
route    rt-private  0.0.0.0/0      nat-gateway

machine  front       10.50.1.10     sg-front         192.0.2.90
machine  natgw       10.50.1.5      sg-nat           192.0.2.95
machine  app         10.50.2.10     sg-app           -
machine  data        10.50.2.20     sg-data          -

allow    sg-front    tcp       80     0.0.0.0/0
allow    sg-nat      all       all    10.50.0.0/16
allow    sg-app      tcp       8000   sg-front
allow    sg-data     tcp       5432   sg-app

acl      acl-open    100     in         allow    all       all    0.0.0.0/0
acl      acl-open    100     out        allow    all       all    0.0.0.0/0
```

A `subnet` names its route table and its ACL. A `machine` names its security group and its public address, if it has one. `allow` is a line of a security group: from whom, to which port. The flow logs are in the kernel's log, and `dmesg` shows what has been refused. (The machine `vpc` plays the provider. You could look inside, but in a real cloud you can't. Do without it.)

Open a shell on `laptop`, `front`, `app` and `data`.

### What does a rented machine know?

```text
laptop$ curl -sS http://192.0.2.90/price/tea
3.00
front$ ip -br -4 address
lo               UNKNOWN        127.0.0.1/8 
eth0@if26        UP             10.50.1.10/24 
front$ nc -l 192.0.2.90 8080
nc: Cannot assign requested address
```

The page works, at an address that `front` has never heard of. Programs have to listen on `0.0.0.0` or on the private address. Now look for a neighbour that does not exist:

```text
app$ ping -c 2 -W 1 10.50.2.99
PING 10.50.2.99 (10.50.2.99) 56(84) bytes of data.

--- 10.50.2.99 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1059ms
app$ ip neigh
10.50.2.99 dev eth0 lladdr 02:00:00:00:50:01 REACHABLE 
```

On an office cable this would say `FAILED`. Here somebody has answered for a machine that nobody has ever started. This is the reason why your good old first step, "does the neighbour answer ARP?", is worth nothing in a cloud.

And who are you, when you go out?

```text
app$ curl -sS http://192.0.2.80/
<h1>Harbor</h1>
front$ curl -sS http://192.0.2.80/
<h1>Harbor</h1>
web$ tail -n 2 /run/netlab/nginx/access.log
192.0.2.95 - - [24/Dec/2026:16:15:43 +0000] "GET / HTTP/1.1" 200 16 "-" "curl/8.5.0"
192.0.2.90 - - [24/Dec/2026:16:15:44 +0000] "GET / HTTP/1.1" 200 16 "-" "curl/8.5.0"
```

`app` went through the NAT gateway and has its address. `front` has its own. If a partner asks "which address shall we allow in our firewall?", for the private machines it is the one of the NAT gateway.

### Refused, or silent?

Break the same connection in two ways. First the program:

```text
$ sudo ./netlab.sh stop data
laptop$ curl -sS -w 'after %{time_total} s\n' http://192.0.2.90/price/tea
no answer from data ([Errno 111] Connection refused)
after 0.111394 s
$ sudo ./netlab.sh start data
```

Now the network. Somebody has mistyped the port in the security group of `data`:

```text
$ sudo sed -i 's/^allow    sg-data     tcp       5432/allow    sg-data     tcp       5433/' /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
data$ tcpdump -i eth0 -n tcp
laptop$ curl -sS -w 'after %{time_total} s\n' http://192.0.2.90/price/tea
no answer from data (timed out)
after 4.110655 s
```

A tenth of a second, or four seconds. That is already the first half of the diagnosis: *refused* comes from a machine that is alive, *timed out* comes from nobody. And tcpdump on `data` shows no packet at all. This is the first picture: the question is lost, and `data` is not to blame. Ask the second witness:

```text
$ sudo dmesg | grep 'cloud REJECT' | tail -n 1
[ 1478.561516] cloud REJECT IN=v-app OUT=v-data … SRC=10.50.2.10 DST=10.50.2.20 … PROTO=TCP SPT=47120 DPT=5432 … SYN
```

(The line is shortened.) It says who, to whom, which port, and that it was a `SYN`, a question. Which line should have let it in? One of the group of `10.50.2.20`, for port 5432:

```text
$ grep sg-data /run/netlab/cloud/cloud.conf
machine  data        10.50.2.20     sg-data          -
allow    sg-data     tcp       5433   sg-app
$ sudo sed -i 's/5433/5432/' /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
laptop$ curl -sS http://192.0.2.90/price/tea
3.00
```

### The answer that nobody let out

A colleague wants to make the public subnet safer. "It only has to let in port 80, and `front` only has to reach `app`." So they give it a list of its own. Do it too:

```text
$ sudo sed -i '/^subnet   public/s/acl-open/acl-strict/' /run/netlab/cloud/cloud.conf
$ sudo tee -a /run/netlab/cloud/cloud.conf > /dev/null << 'END'
acl      acl-strict  100     in         allow    tcp       80           0.0.0.0/0
acl      acl-strict  100     out        allow    tcp       8000         10.50.2.0/24
END
$ sudo ./netlab.sh reload cloud
front$ tcpdump -i eth0 -n 'tcp port 80'
laptop$ curl -sS -m 4 http://192.0.2.90/price/tea
curl: (28) Connection timed out after 4003 milliseconds
```

And this is what `front` has seen (again shortened):

```text
16:18:50.814003 IP 203.0.113.2.36448 > 10.50.1.10.80: Flags [S], seq 3985240260
16:18:50.818195 IP 10.50.1.10.80 > 203.0.113.2.36448: Flags [S.], seq 3111375014, ack 3985240261
16:18:51.427696 IP 203.0.113.2.36448 > 10.50.1.10.80: Flags [S], seq 3985240260
16:18:51.427991 IP 10.50.1.10.80 > 203.0.113.2.36448: Flags [S.], seq 3111375014, ack 3985240261
```

The second picture. The question arrives, `front` answers within milliseconds, and the visitor asks again as if nothing had happened. The answer is lost on its way *out*. The flow log confirms it, and now read the ports: the packet comes *from* port 80.

```text
$ sudo dmesg | grep 'cloud REJECT' | grep SPT=80 | tail -n 1
[ 1475.207512] cloud REJECT IN=v-front OUT=wan … SRC=10.50.1.10 DST=203.0.113.2 … PROTO=TCP SPT=80 DPT=36448 … ACK SYN
```

The list needs a line for the answers. Add it, and look at the page again:

```text
$ echo 'acl      acl-strict  110     out        allow    tcp       1024-65535   0.0.0.0/0' | sudo tee -a /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
laptop$ curl -sS -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
504 after 2.098789 s
```

Progress! The visitor gets an answer now, but from `front`: "I have asked behind me, and nobody has answered." The mistake has moved one station further. Stop reading for a moment. Which packet is missing now, and which line does it need?

`front` asks `app`. That is allowed. `app` answers, from port 8000 to a high port of `front`, and this packet comes *into* the public subnet. There is only a line for port 80.

```text
$ echo 'acl      acl-strict  110     in         allow    tcp       1024-65535   10.50.2.0/24' | sudo tee -a /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
laptop$ curl -sS http://192.0.2.90/price/tea
3.00
```

Two questions, four packets, four lines. With security groups it was one line for each question. (And it is still not complete. If `front` asks another web server now, it gets a timeout. Which two lines are missing? One for the question, *out* to port 80, and one for the answer, *in* from the internet to a high port.)

What an ACL is good for is the opposite: to forbid something for everybody, quickly. In an attack from `203.0.113.0/24`, a line with a *smaller* number closes the door:

```text
$ echo 'acl      acl-strict  90      in         deny     tcp       80           203.0.113.0/24' | sudo tee -a /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
laptop$ curl -sS -m 3 http://192.0.2.90/price/tea
curl: (28) Connection timed out after 3002 milliseconds
```

A security group can't do that. It has no "deny". Now take all of this back: `sudo ./netlab.sh fix`, and then `extra cloud` again gives you a fresh one.

### The way out is missing

Delete the default route of the private subnet:

```text
$ sudo sed -i '/^route    rt-private/d' /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
laptop$ curl -sS http://192.0.2.90/price/tea
3.00
app$ curl -sS -m 3 http://192.0.2.80/
curl: (28) Connection timed out after 3004 milliseconds
app$ ip route get 192.0.2.80
192.0.2.80 via 10.50.2.1 dev eth0 src 10.50.2.10 uid 0 
    cache 
```

The page works, so nobody notices anything. The shop will only fail on the day when it has to ask the payment service, or when the certificate has to be renewed. And `app` itself swears that it has a route. It is right, and it does not help: the decision is made behind `10.50.2.1`. `dmesg` has nothing to say either, because no guard has refused the packet. *A timeout, and no `REJECT` anywhere: suspect the route table.* (Old lines from an earlier exercise stay in `dmesg`, even after `fix`. So say `sudo dmesg -C` first, which empties it, and only then try again.)

Now the tempting repair. "It has to reach the internet, so give it the internet gateway!"

```text
$ echo 'route    rt-private  0.0.0.0/0      internet-gateway' | sudo tee -a /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
app$ curl -sS -m 3 http://192.0.2.80/
curl: (28) Connection timed out after 3003 milliseconds
```

The internet gateway translates one to one, and `app` has no public address into which it could be translated. The right line leads to the NAT gateway:

```text
$ sudo sed -i '/^route    rt-private/s/internet-gateway/nat-gateway/' /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
app$ curl -sS -m 3 http://192.0.2.80/
<h1>Harbor</h1>
```

### The badge does not travel outside

`front` shall only be asked by `app`, so somebody writes the group into the line:

```text
$ sudo sed -i '/^allow    sg-front/s|0.0.0.0/0|sg-app|' /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
app$ curl -sS http://10.50.1.10/price/tea
3.00
app$ curl -sS -m 3 http://192.0.2.90/price/tea
curl: (28) Connection timed out after 3002 milliseconds
$ sudo dmesg | grep 'cloud REJECT' | grep DPT=80 | tail -n 1
[ 1736.482780] cloud REJECT IN=v-natgw OUT=v-front … SRC=192.0.2.95 DST=10.50.1.10 … PROTO=TCP SPT=47830 DPT=80 … SYN
```

The same machine, asked by its private and by its public address. With the public one, the packet leaves through the NAT gateway and comes in again from outside. Its sender is now `192.0.2.95`, and that is nobody who wears the badge `sg-app`. This happens when a program inside uses the public *name* of a neighbour. The cure is a name that leads to the private address on the inside, or simply the private address.

### In a real cloud

The same steps, and other places to look at. Replace what is written in capitals.

| Question | AWS | Azure | Google |
| --- | --- | --- | --- |
| The network | VPC | Virtual network | VPC network, spread over all regions |
| Routes of this machine | `aws ec2 describe-route-tables` | `az network nic show-effective-route-table -g GROUP -n CARD` | `gcloud compute routes list` |
| Guards of this machine | `aws ec2 describe-security-groups`, `aws ec2 describe-network-acls` | `az network nic list-effective-nsg -g GROUP -n CARD` | `gcloud compute firewall-rules list` |
| Way out without a public address | NAT gateway | NAT Gateway | Cloud NAT |
| "Would it arrive?" | Reachability Analyzer | `az network watcher test-ip-flow`, `show-next-hop` | `gcloud network-management connectivity-tests create` |
| What was refused | VPC flow logs | Virtual network flow logs | VPC flow logs, firewall rules logging |

## Build it by hand

You will build your own reachability analyzer. It reads the settings of a cloud, follows a question from one machine to the other and the answer back again, and names the line that stops one of them. Not a single packet is sent. In the end you let it loose on the cloud in the lab.

### Build 1: Read the settings

```python
import ipaddress
import sys

SETTINGS = """
subnet   public      10.50.1.0/24   rt-public     acl-open
subnet   private     10.50.2.0/24   rt-private    acl-open
route    rt-public   0.0.0.0/0      internet-gateway
route    rt-private  0.0.0.0/0      nat-gateway
machine  front       10.50.1.10     sg-front      192.0.2.90
machine  natgw       10.50.1.5      sg-nat        192.0.2.95
machine  app         10.50.2.10     sg-app        -
machine  data        10.50.2.20     sg-data       -
allow    sg-front    tcp       80     0.0.0.0/0
allow    sg-nat      all       all    10.50.0.0/16
allow    sg-app      tcp       8000   sg-front
allow    sg-data     tcp       5432   sg-app
acl      acl-open    100   in    allow   all   all   0.0.0.0/0
acl      acl-open    100   out   allow   all   all   0.0.0.0/0
"""


def read(text):
    """Every line becomes a list of words, sorted by its first word."""
    rows = {"subnet": [], "route": [], "machine": [], "allow": [], "acl": []}
    for line in text.splitlines():
        words = line.split("#")[0].split()
        if words:
            rows[words[0]].append(words[1:])
    return rows
```

The settings are the same as in the lab, in the same form. `read` turns them into lists of words: `rows["machine"][0]` is `["front", "10.50.1.10", "sg-front", "192.0.2.90"]`. What stands after a `#` is a comment.

### Build 2: Which way does it go?

```python
def inside(address, network):
    return ipaddress.ip_address(address) in ipaddress.ip_network(network)


def route(rows, table, target):
    """The longest prefix wins. The cloud's own network is always known."""
    if any(inside(target, subnet[1]) for subnet in rows["subnet"]):
        return "local"
    fits = [r for r in rows["route"] if r[0] == table and inside(target, r[1])]
    if not fits:
        return "no route"
    return max(fits, key=lambda r: ipaddress.ip_network(r[1]).prefixlen)[2]
```

This is [longest prefix match](/networking/ip/routing/), as every router does it. The first `if` is the line "local", which is always there. And note what happens without a fitting line: the function says so, while a real cloud says nothing.

### Build 3: The guard with a memory

```python
def port_fits(protocol, ports, port):
    if protocol not in ("all", "tcp"):
        return False
    first, _, last = ports.partition("-")
    return ports == "all" or int(first) <= port <= int(last or first)


def group_allows(rows, group, other, port):
    """Is there one line that lets the address `other` ask this port?"""
    for name, protocol, ports, source in rows["allow"]:
        if name == group and port_fits(protocol, ports, port):
            if source.startswith("sg-"):
                if any(m[1] == other and m[2] == source for m in rows["machine"]):
                    return True
            elif inside(other, source):
                return True
    return False
```

A port can be `all`, one number, or a range like `1024-65535`. `partition` cuts the text at the hyphen, and without one, `last` is empty and the range ends where it begins.

A security group has only allowing lines, so the order doesn't matter: the first one that fits says yes. If the source is a badge, the question becomes: does a machine with *this private address* wear it? Now you see in the code why the public address doesn't work.

### Build 4: The list without a memory

```python
def acl_allows(rows, acl, way, other, port):
    """The smallest number that fits decides. If none fits: no."""
    for line in sorted((r for r in rows["acl"] if r[0] == acl), key=lambda r: int(r[1])):
        _, _, direction, verdict, protocol, ports, network = line
        if direction == way and inside(other, network) and port_fits(protocol, ports, port):
            return verdict == "allow"
    return False
```

Here the order is everything. The lines are sorted by their number, and the first that fits decides, whether it says allow or deny. The function gets a direction and a port, and nothing that could tell it "this is an answer".

### Build 5: Leaving and entering

```python
def place(rows, name):
    """The rows of a machine and of its subnet, or None for the outside world."""
    for machine in rows["machine"]:
        if machine[0] == name:
            return machine, next(s for s in rows["subnet"] if inside(machine[1], s[1]))
    return None


def leave(rows, name, other, port, what):
    """What stops a packet on its way out of a machine? None means: nothing."""
    (_, _, _, public), (_, network, table, acl) = place(rows, name)
    if inside(other, network):
        return None                                  # the same subnet, no border
    if not acl_allows(rows, acl, "out", other, port):
        return f"network ACL {acl} lets nothing out to port {port} of {other}"
    way = route(rows, table, other)
    if way in ("no route", "nowhere"):
        return f"route table {table} says '{way}' for {other}"
    if way == "internet-gateway" and public == "-":
        return f"{name} has no public address, so the internet gateway drops it"
    if way == "nat-gateway" and what == "answer":
        return "it goes to the NAT gateway, which knows nothing of the question"
    if way == "nat-gateway":
        return leave(rows, "natgw", other, port, what)
    return None


def enter(rows, name, other, port, what):
    """What stops a packet on its way into a machine?"""
    (_, _, group, public), (_, network, _, acl) = place(rows, name)
    if route(rows, "", other) != "local" and public == "-" and what == "question":
        return f"{name} has no public address"
    if not inside(other, network) and not acl_allows(rows, acl, "in", other, port):
        return f"network ACL {acl} lets nothing in from {other} to port {port}"
    if what == "question" and not group_allows(rows, group, other, port):
        return f"security group {group} has no line for {other} and port {port}"
    return None                                      # a group lets answers pass
```

(`nowhere` is a leftover line in a route table: the target that it named is gone. AWS calls such a route a *blackhole*.) Every packet does two things: it leaves a machine, and it enters another one. When it leaves, first the list at the border is asked and then the route table. When it enters, the list comes first and then the group.

Look for the two places where question and answer are treated differently. The security group is only asked about questions. And whoever goes to the NAT gateway with an *answer* fails, because it has never heard of the question. For a question it continues: the packet leaves once more, this time from the machine `natgw`.

### Build 6: There and back

```python
def reach(rows, source, target, port, back=40000):
    """Follow the question there and the answer back. Report the first obstacle."""
    a, b = (place(rows, name)[0][1] if place(rows, name) else name for name in (source, target))
    for what, step, name, other, number in (("question", leave, source, b, port),
                                            ("question", enter, target, a, port),
                                            ("answer", leave, target, a, back),
                                            ("answer", enter, source, b, back)):
        problem = place(rows, name) and step(rows, name, other, number, what)
        if problem:
            return f"no, the {what} is lost: {problem}"
    return "yes"


rows = read(open(sys.argv[1]).read() if len(sys.argv) > 1 else SETTINGS)
for source, target, port in (("203.0.113.2", "front", 80), ("front", "app", 8000),
                             ("app", "data", 5432), ("front", "data", 5432),
                             ("203.0.113.2", "data", 5432), ("app", "192.0.2.80", 80)):
    print(f"{source} -> {target}, port {port}: {reach(rows, source, target, port)}")
```

Four steps, always the same: the question leaves, the question enters, the answer leaves, the answer enters. The answer goes to a high port, here 40000. The machines outside have no line in the settings, so `place` finds nothing, and there is nothing to check for them.

### Check it

```text
203.0.113.2 -> front, port 80: yes
front -> app, port 8000: yes
app -> data, port 5432: yes
front -> data, port 5432: no, the question is lost: security group sg-data has no line for 10.50.1.10 and port 5432
203.0.113.2 -> data, port 5432: no, the question is lost: data has no public address
app -> 192.0.2.80, port 80: yes
```

The page can be reached, the prices can only be reached by `app`, and `app` can get out. This is how it should be. Now give it the real file of the lab. Save the program as `reach.py`:

```bash
python3 reach.py /run/netlab/cloud/cloud.conf
```

It says the same. Change something in the file, ask the program *first*, and then `reload cloud` and try it with curl. If the two don't agree, one of you has understood something wrong. For the untouched cloud, and for all six faults that wait for you further down, the two agree.

One thing it can't see: whether the program on `data` is running. A "yes" means that the packets arrive. If the page still doesn't work, you have to look at the machine.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the program find *all* connections that are possible: from the visitor and from every machine, to every machine, on every port that a group mentions. Leave out `natgw`, which belongs to the provider. (Five. One of them you may not have expected: `data` can ask `front` for the web page. Who allowed that?)
2. Compare two versions of the settings, and report which connections are new and which are gone. Try it with two changes that look harmless: `sg-data` allows `10.50.0.0/16` in place of `sg-app`, and `sg-app` allows `192.0.2.90/32` in place of `sg-front`. (The first opens the database for `front`. The second cuts the shop off from `app`.)
3. Look for traps without asking a question: a public address in a subnet without a way to the internet gateway, a group without a line, an ACL that stops answers. (The original has none. With a route table that only knows `198.51.100.0/24`, and an ACL that lets only port 443 out, there are four.)
4. Plan a network that will never collide. Given the ranges `10.0.0.0/16`, `10.1.0.0/16`, `10.2.0.0/15` and `192.168.10.0/24` that are in use, find the first free /16 in `10.0.0.0/8`, and cut out a public and a private /20 for each of three zones. (`10.4.0.0/16`, and 4,091 machines fit in each subnet.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
rows = read(SETTINGS)


# 1. Everybody who can reach somebody, on every port that a group mentions.
def matrix(rows, outside="203.0.113.2"):
    ports = sorted({int(r[2]) for r in rows["allow"] if r[2].isdigit()})
    names = [m[0] for m in rows["machine"] if m[0] != "natgw"]
    return {(a, b, port) for a in [outside, *names] for b in names
            for port in ports if a != b and reach(rows, a, b, port) == "yes"}


for a, b, port in sorted(matrix(rows)):
    print(f"{a} reaches {b} on port {port}")


# 2. What does a change really change?
def compare(before, after):
    old, new = matrix(read(before)), matrix(read(after))
    return ([f"new:  {a} -> {b}, port {p}" for a, b, p in sorted(new - old)]
            + [f"gone: {a} -> {b}, port {p}" for a, b, p in sorted(old - new)])


change = SETTINGS.replace("tcp       5432   sg-app",
                          "tcp       5432   10.50.0.0/16")
print("a wider line for the database:", compare(SETTINGS, change))
change = SETTINGS.replace("tcp       8000   sg-front",
                          "tcp       8000   192.0.2.90/32")
print("the public address as source: ", compare(SETTINGS, change))


# 3. Traps that can be seen without any question.
def traps(rows):
    found = []
    for name, address, group, public in rows["machine"]:
        table = place(rows, name)[1][2]
        way = route(rows, table, "203.0.113.2")
        if public != "-" and way != "internet-gateway":
            found.append(f"{name} has a public address, but {table} "
                         f"leads to: {way}")
        if group not in {r[0] for r in rows["allow"]}:
            found.append(f"nobody may ask {name}: {group} has no line")
    for name, _, _, acl in rows["subnet"]:
        for way in ("in", "out"):
            if not acl_allows(rows, acl, way, "203.0.113.2", 40000):
                found.append(f"{acl} stops answers ({way}) of {name}")
    return found


bad = SETTINGS.replace("rt-public   0.0.0.0/0      internet-gateway",
                       "rt-public   198.51.100.0/24 internet-gateway")
bad = bad.replace("100   out   allow   all   all ",
                  "100   out   allow   tcp   443 ")
print("traps in the original:", traps(rows))
for trap in traps(read(bad)):
    print("trap:", trap)


# 4. A plan for a new network that collides with nobody.
def plan(taken, zones):
    taken = [ipaddress.ip_network(t) for t in taken]
    everything = ipaddress.ip_network("10.0.0.0/8")
    free = next(n for n in everything.subnets(new_prefix=16)
                if not any(n.overlaps(t) for t in taken))
    cuts = free.subnets(new_prefix=20)
    return free, [(f"{kind}-{zone}", next(cuts))
                  for kind in ("public", "private") for zone in zones]


taken = ["10.0.0.0/16", "10.1.0.0/16", "10.2.0.0/15", "192.168.10.0/24"]
network, subnets = plan(taken, "abc")
print("free:", network)
for name, addresses in subnets:
    print(f"  {name:<10} {str(addresses):<14} room for "
          f"{addresses.num_addresses - 5} machines")
```

**1.** `sg-front` allows port 80 from `0.0.0.0/0`, and "everybody" includes your own machines.

**2.** This is the check that belongs before every change of a real cloud. The large providers and tools like Terraform show you which *lines* change. What you want to know is which *connections* change.

**3.** The two ACL traps come from one line, because both subnets use the same list.

**4.** `10.2.0.0/15` covers `10.2` and `10.3`. This is why the first free one is `10.4`.

</details>

## In code

The whole program, in one piece.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
reach(source, target, port):
  the question leaves source      ACL out, then route table
  the question enters target      public address?, ACL in, then security group
  the answer leaves target        ACL out (to a high port), then route table
  the answer enters source        ACL in (to a high port)
  the first one that says no is the culprit

route table:     the longest prefix that fits
security group:  one line that fits is enough. Asked only about questions
network ACL:     the smallest number that fits decides. Asked about everything
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import ipaddress
import sys

SETTINGS = """
subnet   public      10.50.1.0/24   rt-public     acl-open
subnet   private     10.50.2.0/24   rt-private    acl-open
route    rt-public   0.0.0.0/0      internet-gateway
route    rt-private  0.0.0.0/0      nat-gateway
machine  front       10.50.1.10     sg-front      192.0.2.90
machine  natgw       10.50.1.5      sg-nat        192.0.2.95
machine  app         10.50.2.10     sg-app        -
machine  data        10.50.2.20     sg-data       -
allow    sg-front    tcp       80     0.0.0.0/0
allow    sg-nat      all       all    10.50.0.0/16
allow    sg-app      tcp       8000   sg-front
allow    sg-data     tcp       5432   sg-app
acl      acl-open    100   in    allow   all   all   0.0.0.0/0
acl      acl-open    100   out   allow   all   all   0.0.0.0/0
"""


def read(text):
    """Every line becomes a list of words, sorted by its first word."""
    rows = {"subnet": [], "route": [], "machine": [], "allow": [], "acl": []}
    for line in text.splitlines():
        words = line.split("#")[0].split()
        if words:
            rows[words[0]].append(words[1:])
    return rows


def inside(address, network):
    return ipaddress.ip_address(address) in ipaddress.ip_network(network)


def route(rows, table, target):
    """The longest prefix wins. The cloud's own network is always known."""
    if any(inside(target, subnet[1]) for subnet in rows["subnet"]):
        return "local"
    fits = [r for r in rows["route"] if r[0] == table and inside(target, r[1])]
    if not fits:
        return "no route"
    return max(fits, key=lambda r: ipaddress.ip_network(r[1]).prefixlen)[2]


def port_fits(protocol, ports, port):
    if protocol not in ("all", "tcp"):
        return False
    first, _, last = ports.partition("-")
    return ports == "all" or int(first) <= port <= int(last or first)


def group_allows(rows, group, other, port):
    """Is there one line that lets the address `other` ask this port?"""
    for name, protocol, ports, source in rows["allow"]:
        if name == group and port_fits(protocol, ports, port):
            if source.startswith("sg-"):
                if any(m[1] == other and m[2] == source for m in rows["machine"]):
                    return True
            elif inside(other, source):
                return True
    return False


def acl_allows(rows, acl, way, other, port):
    """The smallest number that fits decides. If none fits: no."""
    for line in sorted((r for r in rows["acl"] if r[0] == acl), key=lambda r: int(r[1])):
        _, _, direction, verdict, protocol, ports, network = line
        if direction == way and inside(other, network) and port_fits(protocol, ports, port):
            return verdict == "allow"
    return False


def place(rows, name):
    """The rows of a machine and of its subnet, or None for the outside world."""
    for machine in rows["machine"]:
        if machine[0] == name:
            return machine, next(s for s in rows["subnet"] if inside(machine[1], s[1]))
    return None


def leave(rows, name, other, port, what):
    """What stops a packet on its way out of a machine? None means: nothing."""
    (_, _, _, public), (_, network, table, acl) = place(rows, name)
    if inside(other, network):
        return None                                  # the same subnet, no border
    if not acl_allows(rows, acl, "out", other, port):
        return f"network ACL {acl} lets nothing out to port {port} of {other}"
    way = route(rows, table, other)
    if way in ("no route", "nowhere"):
        return f"route table {table} says '{way}' for {other}"
    if way == "internet-gateway" and public == "-":
        return f"{name} has no public address, so the internet gateway drops it"
    if way == "nat-gateway" and what == "answer":
        return "it goes to the NAT gateway, which knows nothing of the question"
    if way == "nat-gateway":
        return leave(rows, "natgw", other, port, what)
    return None


def enter(rows, name, other, port, what):
    """What stops a packet on its way into a machine?"""
    (_, _, group, public), (_, network, _, acl) = place(rows, name)
    if route(rows, "", other) != "local" and public == "-" and what == "question":
        return f"{name} has no public address"
    if not inside(other, network) and not acl_allows(rows, acl, "in", other, port):
        return f"network ACL {acl} lets nothing in from {other} to port {port}"
    if what == "question" and not group_allows(rows, group, other, port):
        return f"security group {group} has no line for {other} and port {port}"
    return None                                      # a group lets answers pass


def reach(rows, source, target, port, back=40000):
    """Follow the question there and the answer back. Report the first obstacle."""
    a, b = (place(rows, name)[0][1] if place(rows, name) else name for name in (source, target))
    for what, step, name, other, number in (("question", leave, source, b, port),
                                            ("question", enter, target, a, port),
                                            ("answer", leave, target, a, back),
                                            ("answer", enter, source, b, back)):
        problem = place(rows, name) and step(rows, name, other, number, what)
        if problem:
            return f"no, the {what} is lost: {problem}"
    return "yes"


if __name__ == "__main__":
    rows = read(open(sys.argv[1]).read() if len(sys.argv) > 1 else SETTINGS)
    for source, target, port in (("203.0.113.2", "front", 80), ("front", "app", 8000),
                                 ("app", "data", 5432), ("front", "data", 5432),
                                 ("203.0.113.2", "data", 5432), ("app", "192.0.2.80", 80)):
        print(f"{source} -> {target}, port {port}: {reach(rows, source, target, port)}")
```

</div>
</div>

## When it breaks

| What you see | What is behind it | Look at | Repair |
| --- | --- | --- | --- |
| Timeout, nothing arrives, `REJECT` in the flow log, `SYN` | The security group or the ACL (in) | The group of the target: port and source | A line for the question |
| Timeout, `SYN` and `SYN-ACK` repeat, `REJECT` with the service's port as *source* port | An ACL without a line for answers | ACL out at the target, ACL in at the one who asks | Allow 1024-65535, or use the open list again |
| Timeout, no `REJECT` anywhere | A missing route | The route table of the subnet, not `ip route` | `0.0.0.0/0` to the internet gateway or the NAT gateway |
| Only one foreign network can't be reached | A longer prefix that leads somewhere else, often a leftover of an old connection | All lines of the route table that fit | Delete the line |
| A new machine has a public address and can't be reached | The table of its subnet does not lead to the internet gateway | Route table | Another subnet, or another table |
| Private machines can't get out, the public ones can | No route to the NAT gateway, or it stands in a private subnet itself | Both route tables | NAT gateway into the public subnet |
| Works by private address, fails by public address | A group as source | The sender in the flow log | Use the private address or an internal name |
| Two connected networks, and some machines are not reached | The ranges overlap | Both ranges | A new range for one of them. Until then, a [translation on both sides](/networking/ip/nat/#two-networks-with-the-same-addresses) |
| `Connection refused` | The network is fine | `ss -ltn` on the target | Start the program, let it listen on `0.0.0.0` |
| `Cannot assign requested address` at the start | The program wants to listen on the public address | Its settings | `0.0.0.0`, or the private address |

### Somebody has tidied up the cloud

This script hides one of six faults in the settings. Save it as `hide-cloud.sh` next to `netlab.sh`, and run it with `bash hide-cloud.sh`:

```bash
lab="sudo ./netlab.sh"; conf=/run/netlab/cloud/cloud.conf
change() { sudo sed -i "$1" $conf; }
add() { printf '%s\n' "$@" | sudo tee -a $conf > /dev/null; }
$lab fix > /dev/null 2>&1; $lab extra cloud > /dev/null 2>&1
case $((RANDOM % 6)) in
0) change 's|^allow    sg-app .*|allow    sg-app      tcp       8000   10.50.1.5/32|' ;;
1) change '/^subnet   private/s/acl-open/acl-tight/'
   add 'acl      acl-tight   100     in         allow    tcp       8000         10.50.1.0/24' \
       'acl      acl-tight   110     in         allow    tcp       1024-65535   0.0.0.0/0' \
       'acl      acl-tight   120     in         allow    udp       1024-65535   0.0.0.0/0' \
       'acl      acl-tight   100     out        allow    tcp       80           0.0.0.0/0' \
       'acl      acl-tight   110     out        allow    tcp       443          0.0.0.0/0' \
       'acl      acl-tight   120     out        allow    udp       53           0.0.0.0/0' ;;
2) change '/^route    rt-private/d' ;;
3) change '/^route    rt-public/d' ;;
4) add 'route    rt-private  192.0.2.64/27  nowhere' ;;
5) change '/^machine  front/s/192.0.2.90/-/' ;;
esac
$lab reload cloud > /dev/null 2>&1
echo 'Somebody has tidied up the cloud.'
echo "The visitor gets: $($lab run laptop curl -s -m 4 -o /dev/null -w '%{http_code}' http://192.0.2.90/price/tea)"
echo "app gets outside: $($lab run app curl -s -m 4 -o /dev/null -w '%{http_code}' http://192.0.2.80/)"
```

The two lines at the end are the complaint: what the visitor gets, and whether `app` can get out to `http://192.0.2.80/`. (`200` is good, `000` means that nobody has answered.)

1. Say from these two lines alone which *part* of the path must be broken.
2. Make one recording, on the right machine. Which of the three pictures is it?
3. Only now open the settings, and look at the lines that are left. Repair the one that is wrong, `reload cloud`, and prove it with both tests.

(Don't look at the comparison with the original first. In a real cloud there is none. And if you want to check your own `reach.py`, let it speak last.)

<details class="solution" markdown="1">
<summary>The six faults, and what gives each of them away</summary>

The two lines divide them into three pairs.

**The visitor gets `504`, `app` can get out.** The visitor reaches `front`, so everything up to there is fine. `front` does not get an answer from `app`. Record on `app`, and let the visitor ask once more:

```text
app$ tcpdump -i eth0 -n 'tcp port 8000'
```

*Nothing:* the question is lost. `front` may leave (the list `acl-open` allows everything), so look at the group of `app`. It allows `10.50.1.5/32`, and that is the NAT gateway, not `front`.

```bash
sudo sed -i 's|^allow    sg-app .*|allow    sg-app      tcp       8000   sg-front|' /run/netlab/cloud/cloud.conf
sudo ./netlab.sh reload cloud
```

*`SYN` in, `SYN-ACK` out, again and again:* the answer is lost. Only something without a memory does that. The private subnet has a list of its own, `acl-tight`, and what it lets *out* is port 80, port 443 and DNS. The answers of `app` go to a high port of `front`. (`sudo dmesg | grep 'cloud REJECT' | grep SPT=8000` shows them.)

```bash
echo 'acl      acl-tight   130     out        allow    tcp       1024-65535   10.50.1.0/24' | sudo tee -a /run/netlab/cloud/cloud.conf
sudo ./netlab.sh reload cloud
```

**The visitor gets `200`, `app` can't get out.** The way in is fine, and so is the public subnet. What is left is the way from the private subnet to the outside. Is it *everything* outside, or only this one server? Ask another one, the provider's name server:

```text
app$ dig +short +time=1 +tries=1 @192.0.2.53 web.harbor.example
```

*No answer:* everything. `rt-private` has no line for `0.0.0.0/0` any more.

```bash
echo 'route    rt-private  0.0.0.0/0      nat-gateway' | sudo tee -a /run/netlab/cloud/cloud.conf
sudo ./netlab.sh reload cloud
```

*`192.0.2.80`:* others can be reached, only this one can't. So there is a more special line. `192.0.2.64/27` leads to `nowhere`, and it covers 64 to 95. It is longer than `/0`, so it wins. Delete it.

```bash
sudo sed -i '/nowhere$/d' /run/netlab/cloud/cloud.conf
sudo ./netlab.sh reload cloud
```

**The visitor gets nothing at all.** This time look at `front`:

```text
front$ tcpdump -i eth0 -n 'tcp port 80'
```

*`SYN` in, `SYN-ACK` out:* the answers don't find their way. And `app` can't get out either (`000`), although its own table is fine. What do the two have in common? The NAT gateway stands in the public subnet, and both use `rt-public`. It has lost its line to the internet gateway.

```bash
echo 'route    rt-public   0.0.0.0/0      internet-gateway' | sudo tee -a /run/netlab/cloud/cloud.conf
sudo ./netlab.sh reload cloud
```

*Nothing, and `app` can get out:* the public subnet is healthy, and the question never gets there. The internet gateway doesn't know whom `192.0.2.90` belongs to. `front` has lost its public address.

```bash
sudo sed -i 's|^\(machine  front .*\) -$|\1 192.0.2.90|' /run/netlab/cloud/cloud.conf
sudo ./netlab.sh reload cloud
```

**The proof** is always both tests, because a repair can break the other direction:

```text
laptop$ curl -sS http://192.0.2.90/price/tea
3.00
app$ curl -sS -m 3 http://192.0.2.80/
<h1>Harbor</h1>
```

</details>

## Check yourself

<details class="check">
<summary>Two virtual machines in the same subnet. <code>ip neigh</code> says <code>REACHABLE</code>, and a connection times out. What does the first fact tell you?</summary>
<p>Only that the provider's software has answered the ARP question. It does so for every address. Whether the neighbour lives, you learn from its own packets.</p>
</details>

<details class="check">
<summary>What makes a subnet public?</summary>
<p>One line in its route table: <code>0.0.0.0/0</code> to the internet gateway. To reach a machine in it from outside, you also need a public address and a guard that lets the question in.</p>
</details>

<details class="check">
<summary>On the database server you see <code>SYN</code> in and <code>SYN-ACK</code> out, five times. The security group of the database is open for this port. Is the group of the <em>asking</em> machine to blame, because it has no line that lets anything in?</summary>
<p>No. A security group remembers the question, so the answer may come in without a line. Something without a memory stops the answer (a network ACL), or it has no way back (the route table).</p>
</details>

<details class="check">
<summary>The payment service says: "Tell us your address, and we will open our firewall." Your ten <code>app</code> machines are in a private subnet. What do you answer?</summary>
<p>The public address of the NAT gateway. All ten share it. Check it from one of the machines, with a page that shows you your own address.</p>
</details>

<details class="check">
<summary>A new network ACL allows <em>in</em>: tcp 443 from everybody, and <em>out</em>: tcp 443 to everybody. Can a visitor open the web page? Can the server fetch something from another web server?</summary>
<p>Neither. The visitor's question comes in, but the answer goes out to a high port, and there is no line for it. The server's question goes out, but the answer comes in to a high port. Both directions need 1024-65535.</p>
</details>

<details class="check">
<summary>Your company buys another one. Both use <code>10.0.0.0/16</code>, and the two networks shall be connected. Why can't a route table solve this?</summary>
<p>For <code>10.0.1.7</code> there are two machines, and the line "local" always wins at home, so the other one is never asked. One side has to move to a new range, or a translator (NAT) has to stand between them and give one side other addresses.</p>
</details>

<details class="check">
<summary>The analyzer of your provider says "reachable", and the users see <code>Connection refused</code>. Who is wrong?</summary>
<p>Nobody. The analyzer has read routes and rules, and packets do arrive. <code>refused</code> is the answer of a living machine on which nobody listens at this port.</p>
</details>
