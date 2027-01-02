---
title: "All Commands"
layout: doc
kind: list
permalink: /networking/tools/reference/
description: "Every command from the twenty-one tool pages in one place. Say what you want to know, find the line, and select it to see what each piece does. Or paste in a command of your own."
---

{% include tool-all.html order="ip arp ping traceroute dig nslookup dscacheutil ss netstat netcat curl openssl tcpdump wireshark nmap iperf3 ethtool nft tc whois nmcli" %}

## The commands that change something

Looking does no harm. These commands do something, at once and without asking. Before you use one of them, read the second column: it takes the change back. And nearly everything in the first column is gone after the next restart, which is good while you are trying things out. If the change shall stay, the third column says where to write it down. (Where it says "it stays", the command has changed a file, and then the restart changes nothing.)

Try them in [the lab](/networking/foundations/the-lab/) first. There, `sudo ./netlab.sh fix` takes everything back.

| Change it now | Take it back | Make it stay | Explained on |
| --- | --- | --- | --- |
| **An address:** `ip addr add 192.168.10.21/24 dev eth0` | `ip addr del 192.168.10.21/24 dev eth0` | `nmcli connection modify …`, or netplan | [ip](/networking/tools/ip/), [nmcli](/networking/tools/nmcli/) |
| **A route:** `ip route add 10.7.0.0/16 via 192.168.10.1` | `ip route del 10.7.0.0/16` | The same | [Routing](/networking/ip/routing/) |
| **The default route:** `ip route replace default via 192.168.10.1` | The same with the old address. Write it down before | The same | [Routing](/networking/ip/routing/) |
| **Let a machine pass on packets:** `sysctl -w net.ipv4.ip_forward=1` | `sysctl -w net.ipv4.ip_forward=0` | A file in `/etc/sysctl.d/` | [Routing](/networking/ip/routing/) |
| **Forget the neighbours:** `ip neigh flush dev eth0` | Not needed. They are asked again | | [ARP](/networking/link/arp/) |
| **The largest packet of a card:** `ip link set eth0 mtu 1400` | `ip link set eth0 mtu 1500` | netplan or NetworkManager | [The IP packet](/networking/ip/the-ip-packet/) |
| **A card in a VLAN:** `ip link add link eth0 name eth0.10 type vlan id 10`, then `ip link set eth0.10 up` | `ip link del eth0.10` | netplan or NetworkManager | [VLANs](/networking/link/vlans-and-bonding/) |
| **A firewall rule:** `nft insert rule inet filter forward tcp dport 8080 accept` | `nft -a list chain inet filter forward` shows its number, then `nft delete rule inet filter forward handle 9`. (`insert` puts a rule at the top. `add` puts it at the end, where it comes too late behind a `drop`) | `/etc/nftables.conf`, and the service `nftables` switched on | [Firewalls](/networking/machines/firewalls/), [nft](/networking/tools/nft/) |
| **Forget the open connections of one machine** (this doesn't lock it out): `conntrack -D -s 192.168.10.20` | Not needed. If the next packet comes from inside, it writes the entry again and the connection goes on. If it comes from outside, the connection breaks, and the program has to open a new one | | [Firewalls](/networking/machines/firewalls/) |
| **A tunnel:** `wg-quick up wg0` | `wg-quick down wg0` | `systemctl enable --now wg-quick@wg0` | [Tunnels and VPNs](/networking/machines/tunnels-and-vpns/) |
| **An artificially bad line:** `tc qdisc replace dev eth0 root netem delay 80ms` | `tc qdisc del dev eth0 root` | Better not | [tc](/networking/tools/tc/) |
| **Forget the names:** `resolvectl flush-caches` | Not needed | | [DNS in practice](/networking/services/dns-in-practice/) |
| **Use a proxy, in this shell:** `export https_proxy=http://192.168.20.5:3128` | `unset https_proxy` | The settings of the program or the system | [Proxies](/networking/services/proxies/) |
| **Forget the key of an SSH server:** `ssh-keygen -R 192.168.20.5` | It asks again the next time. Compare the fingerprint then | | [SSH](/networking/services/ssh/) |
| **Let your SSH key in:** `ssh-copy-id -i mykey.pub ann@server` | Delete the line in `~/.ssh/authorized_keys` on the server | It stays | [SSH](/networking/services/ssh/) |
| **New settings or a new certificate for a service:** `nginx -t`, then `systemctl reload nginx` | The old file, and `reload` again. Make a copy before | It is a file, so it stays | [Changing a running service](/networking/services/changing-a-service/), [Certificates in practice](/networking/services/certificates/) |

On your own computer, almost all of these need `sudo` in front. And if you are connected over SSH to the machine that you are changing, [arrange a way back](/networking/tools/ip/) before you press Enter.
