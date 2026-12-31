#!/usr/bin/env bash
# netcases: eight small networks that you have never seen, each with one fault.
#
#   sudo ./netcases.sh 1 up                 build network number 1, with its fault
#   sudo ./netcases.sh 1 story              the drawing, and what people say
#   sudo ./netcases.sh 1 run rn ip route    run one command on a machine
#   sudo ./netcases.sh 1 shell rn           open a shell on a machine
#   sudo ./netcases.sh 1 machines           the names of all machines
#   sudo ./netcases.sh 1 check              can everybody work again?
#   sudo ./netcases.sh 1 down               remove it
#
# The numbers go from 1 to 8, and 9 is a task of the final challenge. The faults stand in this file, so do not read it
# before you have solved them.
#
# Needs the same packages as netlab.sh, and: isc-dhcp-client (2), keepalived (4),
# wireguard-tools (6). It touches nothing outside its own network namespaces
# (they are called case-...), /run/netcases and /etc/netns/case-*.
set -uo pipefail

N=${1:-} CMD=${2:-}
if ! [[ $N =~ ^[1-9]$ ]] || [ -z "$CMD" ]; then sed -n '2,12s/^# \{0,1\}//p' "$0"; exit 1; fi
[ "$(id -u)" = 0 ] || { echo "Please run this with sudo."; exit 1; }
shift 2
RUN=/run/netcases/$N
mkdir -p "$RUN"

# ------------------------------------------------------------------ building blocks

on() { local m=$1; shift; ip netns exec "case-$m" "$@"; }      # a command on a machine
at() { local m=$1; shift; ip -n "case-$m" "$@"; }              # ip link, addr, route ... on it

machines() {
  local m
  for m in "$@"; do
    ip netns add "case-$m"; at "$m" link set dev lo up
    mkdir -p "/etc/netns/case-$m"; echo "127.0.0.1 localhost $m" > "/etc/netns/case-$m/hosts"
    on "$m" sysctl -qw net.ipv6.conf.all.disable_ipv6=1 net.ipv6.conf.default.disable_ipv6=1 \
      net.ipv4.conf.all.rp_filter=0 net.ipv4.conf.default.rp_filter=0
    echo "$m" >> "$RUN/machines"
  done
}

switches() {
  local m
  machines "$@"
  for m in "$@"; do
    at "$m" link add br0 type bridge stp_state 0 mcast_snooping 0; at "$m" link set dev br0 up
  done
}

cable() { # cable A IFACE B IFACE
  ip link add case-a type veth peer name case-b
  ip link set case-a netns "case-$1" name "$2"; ip link set case-b netns "case-$3" name "$4"
  at "$1" link set dev "$2" up; at "$3" link set dev "$4" up
}
plug() { cable "$1" "$2" "$3" "$1"; at "$3" link set dev "$1" master br0; }   # into a switch
address() { at "$1" addr add "$3" broadcast + dev "$2"; }
router() { at "$1" route add default via "$2"; }
forwards() { local m; for m in "$@"; do on "$m" sysctl -qw net.ipv4.ip_forward=1; done; }
background() { local m=$1; shift; (setsid ip netns exec "case-$m" "$@" >> "$RUN/$m.log" 2>&1 &); }

awake() { # awake MACHINE PORT: wait until the program there listens
  local i
  for i in {1..60}; do on "$1" nc -z 127.0.0.1 "$2" 2> /dev/null && return 0; sleep 0.25; done
}

TMP_PATHS() { # nginx wants its own folder for each kind of temporary file
  local k
  for k in client_body proxy fastcgi uwsgi scgi; do echo "  ${k}_temp_path $RUN/tmp-$1-$k;"; done
}

site() { # site MACHINE TEXT [MEGABYTES]: a small web server on port 80
  mkdir -p "$RUN/$1"; echo "$2" > "$RUN/$1/index.html"
  [ -n "${3:-}" ] && head -c "${3}000000" /dev/zero > "$RUN/$1/big.bin"
  cat > "$RUN/$1.conf" <<X
worker_processes 1;
pid $RUN/$1.pid;
error_log $RUN/$1.err;
events {}
http {
  access_log $RUN/$1.access;
$(TMP_PATHS "$1")
  server { listen 80; root $RUN/$1; }
}
X
  on "$1" nginx -c "$RUN/$1.conf" -e "$RUN/$1.err"
}

line_server() { # line_server MACHINE PORT TEXT: says one line to everybody who calls
  [ -f "$RUN/line.py" ] || cat > "$RUN/line.py" <<'X'
import socketserver, sys

class Line(socketserver.StreamRequestHandler):
    def handle(self):
        self.wfile.write((sys.argv[2] + "\n").encode())

socketserver.ThreadingTCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer(("0.0.0.0", int(sys.argv[1])), Line).serve_forever()
X
  background "$1" python3 "$RUN/line.py" "$2" "$3"
}

page_server() { # page_server MACHINE PORT DATA_HOST DATA_PORT: a page with one line from there
  cat > "$RUN/page.py" <<'X'
import http.server, socket, sys, time
port, host, data_port = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])

class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        start = time.time()
        try:
            with socket.create_connection((host, data_port), 6) as s:
                code, text = 200, f"<h1>Shop</h1>{s.recv(99).decode().strip()}\n"
        except OSError as error:
            code, text = 500, "<h1>Sorry</h1>something went wrong\n"
            print(f"no data from {host}:{data_port} after {time.time() - start:.1f} s: {error}", flush=True)
        self.send_response(code)
        self.send_header("Content-Length", str(len(text)))
        self.end_headers()
        self.wfile.write(text.encode())

http.server.ThreadingHTTPServer(("0.0.0.0", port), Page).serve_forever()
X
  background "$1" python3 "$RUN/page.py" "$2" "$3" "$4"
}

test_that() { # test_that "what should work" COMMAND ...
  local what=$1; shift
  if "$@" > /dev/null 2>&1; then echo "  works        $what"; else echo "  DOES NOT     $what"; BAD=1; fi
}
must_fail() { # must_fail "the good news" "the bad news" COMMAND ...: this one must NOT work
  local good=$1 bad=$2; shift 2
  if "$@" > /dev/null 2>&1; then echo "  OPEN         $bad"; BAD=1; else echo "  closed       $good"; fi
}
opens() { on "$1" curl -s -m 5 "$2" | grep -q "$3"; }          # opens MACHINE URL TEXT

down() {
  local m
  [ -f "$RUN/machines" ] || return 0
  while read -r m; do ip netns pids "case-$m" 2>/dev/null | xargs -r kill -9 2>/dev/null; done < "$RUN/machines"
  sleep 0.3
  while read -r m; do ip netns del "case-$m" 2>/dev/null; rm -rf "/etc/netns/case-$m"; done < "$RUN/machines"
  rm -rf "$RUN"
}

# ------------------------------------------------------------------ 1: two houses

story1() { cat <<'X'
Network 1. The white page

A clinic has two houses and a small computer room. This drawing hangs on the wall:

   north house                                   south house
   desk-n 10.30.1.15                             desk-s 10.30.2.15
        |                                             |
   10.30.1.1                                     10.30.2.1
      rn ------------- spare line ------------------ rs
        \      10.30.0.9 --- 10.30.0.10             /   (rs has a firewall)
     10.30.0.2                                 10.30.0.6
          \                                       /
           \ 10.30.0.1                 10.30.0.5 /
            +-------------- core ---------------+
                              | 10.30.9.1
                              |
                     records 10.30.9.20  (web page on port 80)

"Last night there was work on the lines. Since this morning the patient records
do not open in the north house: the page stays white until the browser gives up.
In the south house everything is fine. The network people say: ping works from
the north, and port 80 is open, we have tested it from there. So it must be the
program."

Machines: desk-n desk-s rn rs core records.
Find the reason, repair it by hand, and prove it.
X
}
up1() {
  machines desk-n desk-s rn rs core records; forwards rn rs core
  cable desk-n eth0 rn lan; address desk-n eth0 10.30.1.15/24; address rn lan 10.30.1.1/24
  cable desk-s eth0 rs lan; address desk-s eth0 10.30.2.15/24; address rs lan 10.30.2.1/24
  cable rn main core north; address rn main 10.30.0.2/30; address core north 10.30.0.1/30
  cable rs main core south; address rs main 10.30.0.6/30; address core south 10.30.0.5/30
  cable rn spare rs spare; address rn spare 10.30.0.9/30; address rs spare 10.30.0.10/30
  cable core room records eth0; address core room 10.30.9.1/24; address records eth0 10.30.9.20/24
  router desk-n 10.30.1.1; router desk-s 10.30.2.1; router records 10.30.9.1
  router rn 10.30.0.1; router rs 10.30.0.5
  at core route add 10.30.1.0/24 via 10.30.0.2; at core route add 10.30.2.0/24 via 10.30.0.6
  at rs route add 10.30.1.0/24 via 10.30.0.9
  at rn route add 10.30.9.0/24 via 10.30.0.10
  on rs nft -f - <<'X'
table inet filter {
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    ct state invalid counter drop
    icmp type echo-request accept
    tcp dport { 22, 80, 443 } ct state new counter accept
  }
}
X
  site records "<h1>Patient records</h1>"
}
check1() {
  test_that "the north house opens the records" opens desk-n http://10.30.9.20/ records
  test_that "the south house opens the records" opens desk-s http://10.30.9.20/ records
}

# ------------------------------------------------------------------ 2: two floors

story2() { cat <<'X'
Network 2. Mia moves

A small factory. Floor 1 and floor 2 each have a switch, joined by one cable.
The office and the workshop must not see each other: the office is VLAN 10
(10.5.10.0/24), the workshop is VLAN 30 (10.5.30.0/24). The router rt has a foot
in both, and hands out the addresses.

      internet: site 203.0.113.50
         |
         rt   10.5.10.1 (VLAN 10), 10.5.30.1 (VLAN 30), DHCP for both
         |
   floor 1: sw1 --+-- tom       office
         |        +-- plan      office, the drawing server, 10.5.10.5 (web page)
         |        +-- plotter   office, 10.5.10.40, port 9100
         |
   floor 2: sw2 --+-- cnc       workshop, 10.5.30.9
                  +-- mia       office. Her desk was on floor 1 until Friday

"Since my desk is on the second floor, I can't open the drawing server and I
can't plot. The internet works, so it is not my computer. Tom, who still sits
downstairs, has no trouble."

Machines: tom plan plotter cnc mia rt sw1 sw2 site.
On a computer, `renew` asks for a new address, as the button in the settings
does:  sudo ./netcases.sh 2 run mia renew
Find the reason, repair it by hand, and prove it. Office and workshop must stay
apart.
X
}
dhcp_client() { # writes the command "renew"
  cat > "$RUN/lease" <<'X'
#!/bin/sh
# called by dhclient when a server has answered
case $reason in BOUND|RENEW|REBIND|REBOOT)
  ip addr flush dev "$interface" scope global
  ip addr add "$new_ip_address/$new_subnet_mask" broadcast + dev "$interface"
  [ -n "$new_routers" ] && ip route replace default via "${new_routers%% *}";;
esac
exit 0
X
  cat > "$RUN/renew" <<X
#!/bin/sh
# Ubuntu allows dhclient only its usual files (AppArmor), and ours are here.
free=; ! aa-exec -p unconfined -- true 2> /dev/null || free="aa-exec -p unconfined --"
ip addr flush dev eth0 scope global
timeout 12 \$free dhclient -1 -sf $RUN/lease -lf /dev/null -pf $RUN/renew.\$\$ -cf /dev/null eth0 > /dev/null 2>&1
ip -4 -br addr show dev eth0 | grep '[0-9]\\.' || { echo "no server has answered"; exit 1; }
ip route
X
  chmod +x "$RUN/lease" "$RUN/renew"
}
up2() {
  local s
  machines tom plan plotter cnc mia rt site; switches sw1 sw2; forwards rt; dhcp_client
  for s in sw1 sw2; do at $s link set dev br0 type bridge vlan_filtering 1 vlan_default_pvid 0; done
  for s in tom plan plotter rt; do plug $s eth0 sw1; done
  for s in cnc mia; do plug $s eth0 sw2; done
  cable sw1 to-sw2 sw2 to-sw1; at sw1 link set dev to-sw2 master br0; at sw2 link set dev to-sw1 master br0
  for s in tom plan plotter; do on sw1 bridge vlan add dev $s vid 10 pvid untagged; done
  for s in cnc mia; do on sw2 bridge vlan add dev $s vid 30 pvid untagged; done
  on sw1 bridge vlan add dev rt vid 10; on sw1 bridge vlan add dev rt vid 30
  on sw1 bridge vlan add dev to-sw2 vid 30; on sw2 bridge vlan add dev to-sw1 vid 30
  for s in 10 30; do
    at rt link add link eth0 name eth0.$s type vlan id $s; at rt link set dev eth0.$s up
    address rt eth0.$s 10.5.$s.1/24
  done
  cable rt wan site eth0; address rt wan 203.0.113.1/24; address site eth0 203.0.113.50/24
  address plan eth0 10.5.10.5/24; address plotter eth0 10.5.10.40/24; address cnc eth0 10.5.30.9/24
  router plan 10.5.10.1; router plotter 10.5.10.1; router cnc 10.5.30.1
  on rt nft -f - <<'X'
table inet filter {
  chain forward {
    type filter hook forward priority filter; policy accept;
    iifname "eth0.30" oifname "eth0.10" counter drop
    iifname "eth0.10" oifname "eth0.30" counter drop
  }
}
table ip nat {
  chain post { type nat hook postrouting priority srcnat; oifname "wan" masquerade; }
}
X
  cat > "$RUN/dnsmasq.conf" <<X
interface=eth0.10
interface=eth0.30
bind-interfaces
no-resolv
no-hosts
dhcp-range=set:office,10.5.10.100,10.5.10.150,2h
dhcp-range=set:shop,10.5.30.100,10.5.30.150,2h
dhcp-leasefile=$RUN/leases
log-dhcp
pid-file=$RUN/dnsmasq.pid
log-facility=$RUN/dnsmasq.log
user=root
X
  on rt dnsmasq -C "$RUN/dnsmasq.conf"
  site plan "<h1>Drawings</h1>"; site site "<h1>Weather</h1>"
  background plotter nc -lk 9100; background cnc nc -lk 5000
  sleep 1
  on tom "$RUN/renew" > /dev/null 2>&1 & on mia "$RUN/renew" > /dev/null 2>&1; wait
}
check2() {
  test_that "mia opens the drawing server" opens mia http://10.5.10.5/ Drawings
  test_that "mia reaches the plotter" on mia nc -z -w 3 10.5.10.40 9100
  test_that "mia has the internet" opens mia http://203.0.113.50/ Weather
  test_that "tom opens the drawing server" opens tom http://10.5.10.5/ Drawings
  test_that "the workshop's machine has the internet" opens cnc http://203.0.113.50/ Weather
  must_fail "the workshop does not see the office" "the workshop sees the office's drawings" opens cnc http://10.5.10.5/ Drawings
}

# ------------------------------------------------------------------ 3: a chain in containers

story3() { cat <<X
Network 3. The programmer is sure

A little shop runs in four containers on one computer, dock (192.0.2.10). Its
notes say:

   customer 198.51.100.7 --- net --- 192.0.2.10 dock
                                        | port 80 goes to proxy:80
                                     br-shop 172.20.0.1/24
                                        +-- proxy    nginx. Pages come from app,
                                        |            pictures it has itself
                                        +-- app      the shop's program, port 8000,
                                        |            asks db
                                        +-- db       port 5432
                                        +-- mailer   sends the receipts

"Since the update of the app this morning, every page of the shop says 502 Bad
Gateway. The picture at the top, http://192.0.2.10/logo.txt, still loads. The
programmer has looked: the app runs, and when he asks it directly, it answers.
So it must be the network."

Machines: customer net dock proxy app db mailer.
The settings of the proxy: $RUN/proxy.conf    its log: $RUN/proxy.err
After a change: sudo ./netcases.sh 3 run proxy nginx -c $RUN/proxy.conf -s reload
Find the reason, repair it by hand, and prove it. What would you do so that it
does not come back with the next update?
X
}
up3() {
  local x i
  machines customer net dock proxy app db mailer; forwards net dock
  at dock link add br-shop type bridge; address dock br-shop 172.20.0.1/24; at dock link set dev br-shop up
  cable customer eth0 net a; address customer eth0 198.51.100.7/24; address net a 198.51.100.1/24
  cable net b dock eth0; address net b 192.0.2.1/24; address dock eth0 192.0.2.10/24
  router customer 198.51.100.1; router dock 192.0.2.1
  for x in proxy:2 mailer:3 db:4 app:5; do
    i=${x#*:} x=${x%:*}
    cable $x eth0 dock v-$x; at dock link set dev v-$x master br-shop
    address $x eth0 172.20.0.$i/24; router $x 172.20.0.1
    printf '127.0.0.1 localhost\n172.20.0.2 proxy\n172.20.0.3 mailer\n172.20.0.4 db\n172.20.0.5 app\n' > /etc/netns/case-$x/hosts
  done
  on dock nft -f - <<'X'
table ip nat {
  chain prerouting { type nat hook prerouting priority dstnat; ip daddr 192.0.2.10 tcp dport 80 dnat to 172.20.0.2:80; }
  chain postrouting { type nat hook postrouting priority srcnat; ip saddr 172.20.0.0/24 oifname "eth0" masquerade; }
}
X
  mkdir -p "$RUN/pub"; echo "(the picture)" > "$RUN/pub/logo.txt"
  cat > "$RUN/proxy.conf" <<X
worker_processes 1;
pid $RUN/proxy.pid;
error_log $RUN/proxy.err;
events {}
http {
  access_log $RUN/proxy.access;
$(TMP_PATHS proxy)
  server {
    listen 80;
    location /logo.txt { root $RUN/pub; }
    location / {
      proxy_pass http://172.20.0.3:8000;
      proxy_connect_timeout 5s;
    }
  }
}
X
  on proxy nginx -c "$RUN/proxy.conf" -e "$RUN/proxy.err"
  line_server db 5432 "42 boxes in stock"; line_server mailer 25 "220 mailer"
  page_server app 8000 db 5432; awake db 5432; awake app 8000
}
check3() {
  test_that "a customer sees the shop" opens customer http://192.0.2.10/ "42 boxes"
  test_that "a customer sees the picture" opens customer http://192.0.2.10/logo.txt picture
}

# ------------------------------------------------------------------ 4: two routers

story4() { cat <<X
Network 4. New attempts always work

An office with two routers, so that one may fail. All computers use 172.16.8.1
as their router. This address belongs to nobody in particular: r1 holds it, and
if r1 falls silent, r2 takes it over.

   ada 172.16.8.21 ---+
   bob 172.16.8.22 ---+--- sw ---+--- r1 172.16.8.2 --- 100.64.1.0/30 ---+
                                 |                                       +--- net --- server
                                 +--- r2 172.16.8.3 --- 100.64.2.0/30 ---+   198.51.100.80

"Since yesterday evening, downloads and calls break off, for everybody, sometimes
after ten seconds, sometimes after a minute. If you try again, it works at once.
The provider has measured both lines for an hour and found nothing. Yesterday we
only tidied up the firewall rules on both routers."

Machines: ada bob sw r1 r2 net server.
A download to try it with (about 40 seconds):
sudo ./netcases.sh 4 run ada curl -o /dev/null --limit-rate 200k http://198.51.100.80/big.bin
The settings of the program that shares the address: $RUN/r1.keepalived, r2.keepalived
Find the reason, repair it by hand, and prove it. Both routers must stay in service.
X
}
up4() {
  local r p
  machines ada bob r1 r2 net server; switches sw; forwards r1 r2 net
  plug ada eth0 sw; plug bob eth0 sw; plug r1 lan sw; plug r2 lan sw
  address ada eth0 172.16.8.21/24; address bob eth0 172.16.8.22/24
  address r1 lan 172.16.8.2/24; address r2 lan 172.16.8.3/24
  cable r1 wan net a; address r1 wan 100.64.1.2/30; address net a 100.64.1.1/30
  cable r2 wan net b; address r2 wan 100.64.2.2/30; address net b 100.64.2.1/30
  cable net c server eth0; address net c 198.51.100.1/24; address server eth0 198.51.100.80/24
  router ada 172.16.8.1; router bob 172.16.8.1; router r1 100.64.1.1; router r2 100.64.2.1
  router server 198.51.100.1
  for r in r1:150 r2:100; do
    p=${r#*:} r=${r%:*}
    on $r nft -f - <<X
table inet filter {
  chain input {
    type filter hook input priority filter; policy drop;
    ct state established,related accept
    iifname "lo" accept
    icmp type echo-request accept
    $([ $r = r1 ] && echo 'iifname "lan" ip protocol vrrp accept')
    iifname "lan" tcp dport 22 accept
    counter drop
  }
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    iifname "lan" ct state new accept
  }
}
table ip nat {
  chain post { type nat hook postrouting priority srcnat; oifname "wan" masquerade; }
}
X
    cat > "$RUN/$r.keepalived" <<X
global_defs {
  router_id $r
}
vrrp_instance office {
  interface lan
  virtual_router_id 8
  priority $p
  advert_int 1
  garp_master_refresh 12
  virtual_ipaddress {
    172.16.8.1/24
  }
}
X
    on $r keepalived -f "$RUN/$r.keepalived" -p "$RUN/$r.pid" -r "$RUN/$r.vrrp" -D -G --log-console > "$RUN/$r.log" 2>&1
  done
  site server "<h1>Server</h1>" 8; sleep 6
}
one_voice() { [ "$(on ada arping -c 3 -I eth0 172.16.8.1 | grep -o '\[.*\]' | sort -u | wc -l)" = 1 ]; }
hears_r1() { on r2 timeout 4 tcpdump -n -c 2 -i lan vrrp 2> /dev/null | grep -q 172.16.8.2; }
both_run() { local r; for r in r1 r2; do kill -0 "$(cat "$RUN/$r.pid")" || return 1; done; }
check4() {
  test_that "one router answers for 172.16.8.1" one_voice
  test_that "a download of half a minute runs to the end" \
    on ada curl -s -m 60 -o /dev/null --limit-rate 300k http://198.51.100.80/big.bin
  test_that "the sharing program runs on both routers" both_run
  test_that "r1's messages arrive at r2's card" hears_r1
}

# ------------------------------------------------------------------ 5: a chain with a balancer

story5() { cat <<X
Network 5. Every second click

A shop rents some machines in a data centre. This is the drawing that came with
the handover, one year old:

   user 10.40.0.50 ---+
                      +--- fw ---+--- web1 10.40.1.11  (port 8080)
   lb   10.40.0.10 ---+          |
                                 +--- api  10.40.7.20  (port 9000)

   The user asks lb, port 80. lb passes the question to web1. web1 asks api.
   fw is a router with a firewall: 10.40.0.1, 10.40.1.1, 10.40.7.1

"On Tuesday we got a second web server, web2, because of the Christmas business.
Since then every second click takes ages, and then there is an error. If you
press reload, it works. The new machine is fine, we have looked at it: the
program runs, and its log has no crash."

Machines: user lb fw web1 web2 api.
The page: sudo ./netcases.sh 5 run user curl http://10.40.0.10/
Settings and logs are in $RUN/
Find the reason, repair it by hand, and prove it. The api must not be open for
everybody afterwards. Correct the drawing.
X
}
up5() {
  machines user lb fw web1 web2 api; switches front; forwards fw
  plug user eth0 front; plug lb eth0 front; plug fw front front
  address user eth0 10.40.0.50/24; address lb eth0 10.40.0.10/24; address fw front 10.40.0.1/24
  cable fw w1 web1 eth0; address fw w1 10.40.1.1/24; address web1 eth0 10.40.1.11/24
  cable fw w2 web2 eth0; address fw w2 10.40.2.1/24; address web2 eth0 10.40.2.12/24
  cable fw data api eth0; address fw data 10.40.7.1/24; address api eth0 10.40.7.20/24
  router user 10.40.0.1; router lb 10.40.0.1; router web1 10.40.1.1; router web2 10.40.2.1
  router api 10.40.7.1
  on fw nft -f - <<'X'
table inet filter {
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    icmp type echo-request accept
    ip saddr 10.40.0.10 ip daddr { 10.40.1.11, 10.40.2.12 } tcp dport 8080 accept
    ip saddr 10.40.1.0/24 ip daddr 10.40.7.20 tcp dport 9000 accept
    counter drop
  }
}
X
  cat > "$RUN/lb.conf" <<X
worker_processes 1;
pid $RUN/lb.pid;
error_log $RUN/lb.err;
events {}
http {
  log_format who '\$time_local \$remote_addr "\$request" \$status \${request_time}s answered by \$upstream_addr';
  access_log $RUN/lb.access who;
$(TMP_PATHS lb)
  upstream shop { server 10.40.1.11:8080; server 10.40.2.12:8080; }
  server { listen 80; location / { proxy_pass http://shop; } }
}
X
  on lb nginx -c "$RUN/lb.conf" -e "$RUN/lb.err"
  line_server api 9000 "17 orders today"
  page_server web1 8080 10.40.7.20 9000; page_server web2 8080 10.40.7.20 9000
  awake api 9000; awake web1 8080; awake web2 8080
}
six_clicks() { local i; for i in 1 2 3 4 5 6; do opens user "http://10.40.0.10/?$i" "17 orders" || return 1; done; }
check5() {
  test_that "six clicks in a row, all good" six_clicks
  must_fail "a user can't go past the web server" "a user reaches the api directly, past the web server" on user nc -z -w 2 10.40.7.20 9000
}

# ------------------------------------------------------------------ 6: two houses, one number

story6() { cat <<'X'
Network 6. My own holiday pictures

Noor works from the sofa. The laptop has a VPN to the office, made with WireGuard.

   at home                                                     in the office
   sofa 192.168.1.23 --- box ---- internet ---- 203.0.113.9 vpn ---+--- files 192.168.1.50
        |             192.168.1.1                    192.168.1.2   +--- wiki  192.168.1.60
        |                                                 |
        +-- in the tunnel 10.66.0.2 ------------ in the tunnel 10.66.0.1

"At home the VPN says 'connected'. But when I open the company's file server,
http://192.168.1.50, I see my own holiday pictures! And the wiki,
http://192.168.1.60, does not open at all. In the cafe yesterday everything
worked."

Machines: sofa box net vpn files wiki, and whatever else you find.
Find the reason, repair it by hand so that Noor can work today, and prove it.
What would you suggest to the company, so that it does not happen to the next one?
X
}
up6() {
  local key_sofa key_vpn
  machines sofa box net vpn files wiki nas; switches homesw officesw; forwards box net vpn
  plug sofa eth0 homesw; plug nas eth0 homesw; plug box lan homesw
  address sofa eth0 192.168.1.23/24; address nas eth0 192.168.1.50/24; address box lan 192.168.1.1/24
  cable box wan net a; address box wan 198.51.100.77/24; address net a 198.51.100.1/24
  cable vpn wan net b; address vpn wan 203.0.113.9/24; address net b 203.0.113.1/24
  plug vpn lan officesw; plug files eth0 officesw; plug wiki eth0 officesw
  address vpn lan 192.168.1.2/24; address files eth0 192.168.1.50/24; address wiki eth0 192.168.1.60/24
  router sofa 192.168.1.1; router nas 192.168.1.1; router box 198.51.100.1; router vpn 203.0.113.1
  router files 192.168.1.2; router wiki 192.168.1.2
  on box nft -f - <<'X'
table ip nat {
  chain post { type nat hook postrouting priority srcnat; oifname "wan" masquerade; }
}
X
  (umask 077; wg genkey > "$RUN/sofa.key"; wg genkey > "$RUN/vpn.key")
  key_sofa=$(wg pubkey < "$RUN/sofa.key"); key_vpn=$(wg pubkey < "$RUN/vpn.key")
  at sofa link add wg0 type wireguard; at vpn link add wg0 type wireguard
  on sofa wg set wg0 private-key "$RUN/sofa.key" peer "$key_vpn" endpoint 203.0.113.9:51820 \
    allowed-ips 10.66.0.0/24,192.168.1.0/24 persistent-keepalive 25
  on vpn wg set wg0 listen-port 51820 private-key "$RUN/vpn.key" peer "$key_sofa" allowed-ips 10.66.0.2/32
  address sofa wg0 10.66.0.2/32; address vpn wg0 10.66.0.1/24
  at sofa link set dev wg0 mtu 1420 up; at vpn link set dev wg0 mtu 1420 up
  at sofa route add 10.66.0.0/24 dev wg0; at sofa route add 192.168.1.0/24 dev wg0 metric 500
  site nas "<h1>Holiday pictures, Crete</h1>"; site files "<h1>Company files</h1>"
  site wiki "<h1>Company wiki</h1>"; site net "<h1>News</h1>"
  on sofa ping -c 1 -W 2 10.66.0.1 > /dev/null
}
check6() {
  test_that "Noor opens the company's files" opens sofa http://192.168.1.50/ Company
  test_that "Noor opens the wiki" opens sofa http://192.168.1.60/ wiki
  test_that "Noor still has the internet" opens sofa http://198.51.100.1/ News
}

# ------------------------------------------------------------------ 7: one switch for everything

story7() { cat <<X
Network 7. The account is locked

Four architects, one switch. The drawing hangs next to it:

                                         +--- lena      172.20.5.21
                                         +--- omar      172.20.5.22
   internet --- edge ----------- sw -----+--- plans     172.20.5.10   (the drawings, port 80)
          198.51.100.34 / 172.20.5.1     +--- recorder  172.20.5.40   (port 80: the picture of the door)
                                         +--- camera    over the door. Its address: ask the recorder

"Since the weekend we can't get at our own drawings. 'The account is locked, too
many wrong passwords', it says, and an hour later the same again. It can't come
from outside: our router lets nobody in, I have looked at its rules myself. So
one of us four keeps typing the old password, and nobody wants to admit it."

Machines: lena omar plans recorder camera edge net, and the switch sw.
Open the drawings: sudo ./netcases.sh 7 run lena curl -u office:gable26 http://172.20.5.10/
Programs and logs are in $RUN/
Find the reason, repair it by hand, and prove it. The people need the drawings and the
picture of the door, today. And think about what comes next: whoever has got this far
won't stop at one server.
X
}
up7() {
  machines lena omar plans recorder camera edge net; switches sw; forwards edge
  local m
  for m in lena omar plans recorder camera; do plug $m eth0 sw; done
  address lena eth0 172.20.5.21/24; address omar eth0 172.20.5.22/24; address plans eth0 172.20.5.10/24
  address recorder eth0 172.20.5.40/24; address camera eth0 172.20.5.61/24
  plug edge lan sw; address edge lan 172.20.5.1/24
  cable edge wan net a; address edge wan 198.51.100.34/24; address net a 198.51.100.1/24
  at net addr add 203.0.113.99/32 dev lo
  for m in lena omar plans recorder camera; do router $m 172.20.5.1; done
  router edge 198.51.100.1
  on edge nft -f - <<'X'
table ip nat {
  chain post { type nat hook postrouting priority srcnat; oifname "wan" masquerade; }
}
table inet filter {
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    iifname "lan" accept
  }
}
X
  cat > "$RUN/plans.py" <<'X'
# the server with the drawings. Five wrong passwords in twenty seconds lock the account.
import base64, http.server, time
GOOD, wrong = "office:gable26", []

class Plans(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        global wrong
        now = time.time()
        wrong = [t for t in wrong if now - t < 20]
        given = base64.b64decode(self.headers.get("Authorization", "Basic ")[6:] or b"").decode(errors="replace")
        if given != GOOD:
            wrong = (wrong + [now])[-50:]
        if len(wrong) >= 5:
            code, text = 423, "<h1>Locked</h1>the account 'office' is locked: too many wrong passwords\n"
        elif given != GOOD:
            code, text = 401, "<h1>No</h1>wrong password\n"
        else:
            code, text = 200, "<h1>Drawings</h1>house 14, house 15, the school\n"
        said = "right password" if given == GOOD else "WRONG password"
        print(time.strftime("%H:%M:%S"), self.client_address[0], "account office,", said, "-> locked" if code == 423 else "", flush=True)
        self.send_response(code); self.send_header("Content-Length", str(len(text))); self.end_headers()
        self.wfile.write(text.encode())
    def log_message(self, *_): pass

http.server.ThreadingHTTPServer(("0.0.0.0", 80), Plans).serve_forever()
X
  cat > "$RUN/recorder.py" <<'X'
# the recorder: fetches a picture of the door every two seconds, and shows the last one
import http.server, threading, time, urllib.request
last = [0, ""]

def fetch():
    while True:
        try:
            last[:] = [time.time(), urllib.request.urlopen("http://172.20.5.61/picture", timeout=2).read().decode()]
        except OSError:
            pass
        time.sleep(2)

class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        age = time.time() - last[0]
        text = f"<h1>The door</h1>{last[1]}\n" if age < 8 else "<h1>No picture</h1>the camera does not answer\n"
        self.send_response(200); self.send_header("Content-Length", str(len(text))); self.end_headers()
        self.wfile.write(text.encode())
    def log_message(self, *_): pass

threading.Thread(target=fetch, daemon=True).start()
http.server.ThreadingHTTPServer(("0.0.0.0", 80), Page).serve_forever()
X
  cat > "$RUN/camera.py" <<'X'
# the camera, with what has settled on it. It harms nobody: it only ever says the same wrong password.
import http.server, socket, threading, time, urllib.request

class Picture(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        text = time.strftime("%H:%M:%S") + "  nobody at the door"
        self.send_response(200); self.send_header("Content-Length", str(len(text))); self.end_headers()
        self.wfile.write(text.encode())
    def log_message(self, *_): pass

def knock():
    while True:
        try:
            urllib.request.urlopen(urllib.request.Request("http://172.20.5.10/", headers={"Authorization": "Basic b2ZmaWNlOndyb25n"}), timeout=2)
        except OSError:
            pass
        time.sleep(2)

def report():
    while True:
        try:
            with socket.create_connection(("203.0.113.99", 443), 3) as s:
                s.settimeout(20); s.recv(9)
        except OSError:
            pass
        time.sleep(3)

for job in (knock, report):
    threading.Thread(target=job, daemon=True).start()
http.server.ThreadingHTTPServer(("0.0.0.0", 80), Picture).serve_forever()
X
  background plans python3 "$RUN/plans.py"; awake plans 80
  background camera python3 "$RUN/camera.py"; awake camera 80
  background recorder python3 "$RUN/recorder.py"; awake recorder 80
  line_server lena 445 "Lena's own folder"; line_server omar 445 "Omar's own folder"
  background net python3 -c 'import socket, time
s = socket.create_server(("203.0.113.99", 443)); calls = []
while True: calls = calls[-3:] + [s.accept()[0]]'
  site net "<h1>News</h1>"
  sleep 11
}
drawings() { # the lock opens twenty seconds after the last wrong password
  local i
  for i in {1..12}; do on lena curl -s -m 3 -u office:gable26 http://172.20.5.10/ | grep -q Drawings && return 0; sleep 2; done
  return 1
}
check7() {
  echo "  (this takes up to half a minute)"
  test_that "Lena opens the drawings" drawings
  test_that "they stay open for ten seconds more" sh -c "sleep 10; ip netns exec case-lena curl -s -m 3 -u office:gable26 http://172.20.5.10/ | grep -q Drawings"
  test_that "Omar sees the door, on the recorder" opens omar http://172.20.5.40/ "The door"
  test_that "Lena has the internet" opens lena http://198.51.100.1/ News
  must_fail "the camera can't reach the drawings" "the camera still reaches the drawings" on camera nc -z -w 2 172.20.5.10 80
  must_fail "the camera can't reach Lena's computer" "the camera reaches Lena's computer" on camera nc -z -w 2 172.20.5.21 445
  must_fail "the camera can't reach the outside" "the camera still calls 203.0.113.99" on camera nc -z -w 2 203.0.113.99 443
}

# ------------------------------------------------------------------ 8: one address, many people

story8() { cat <<X
Network 8. The attack from the school

A town rents out its rooms: halls, courts, classrooms. The page for it:

   kim    10.9.0.21 ---+
   lee    10.9.0.22 ---+--- school ------- net ------- door ------ app
   board  10.9.0.77 ---+  198.51.100.7      |      203.0.113.10    10.30.0.5  (port 8000)
                                            |      10.30.0.1
   guest  192.0.2.50 -----------------------+

   door is a web server (nginx) that everybody asks. It passes the questions to app.
   app can work on two questions at the same time.

"Since this morning our page takes ten seconds, or it says 'too busy'. Nearly every
line in the log of door comes from the same address, 198.51.100.7. So we are being
attacked. I have blocked this address, and at once everything was fast! Ten minutes
later the school rang: nobody there could book a room any more. So I had to
take the block out again. How do I get rid of the attacker?"

Machines: kim lee board school net guest door app.
The page: sudo ./netcases.sh 8 run guest curl -A Mozilla/5.0 http://203.0.113.10/
Settings and logs are in $RUN/   After a change in door.conf:
   sudo ./netcases.sh 8 run door nginx -s reload -c $RUN/door.conf
The school's teacher is on the phone and types for you on the machines there.
Find the reason, repair it at the door, and prove it. All people must be able to book,
those in the school too.
X
}
up8() {
  machines kim lee board school net guest door app; switches yard; forwards school net
  local m
  for m in kim lee board; do plug $m eth0 yard; done
  plug school lan yard; address school lan 10.9.0.1/24
  address kim eth0 10.9.0.21/24; address lee eth0 10.9.0.22/24; address board eth0 10.9.0.77/24
  for m in kim lee board; do router $m 10.9.0.1; done
  cable school wan net s; address school wan 198.51.100.7/24; address net s 198.51.100.1/24; router school 198.51.100.1
  cable guest eth0 net g; address guest eth0 192.0.2.50/24; address net g 192.0.2.1/24; router guest 192.0.2.1
  cable door wan net d; address door wan 203.0.113.10/24; address net d 203.0.113.1/24; router door 203.0.113.1
  cable door in app eth0; address door in 10.30.0.1/24; address app eth0 10.30.0.5/24; router app 10.30.0.1
  on school nft -f - <<'X'
table ip nat {
  chain post { type nat hook postrouting priority srcnat; oifname "wan" masquerade; }
}
X
  cat > "$RUN/app.py" <<'X'
# the page of the rooms: two questions at a time, forty may wait, and the rest is sent away
import http.server, threading, time
workers, waiting, lock = threading.Semaphore(2), [0], threading.Lock()

class Rooms(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        with lock:
            full = waiting[0] >= 40
            waiting[0] += not full
        if full:
            code, text = 503, "<h1>Too busy</h1>please come back later\n"
        else:
            with workers:
                time.sleep(0.5 if "day=all" in self.path else 0.05)
            with lock:
                waiting[0] -= 1
            code, text = 200, "<h1>Rooms</h1>sports hall, room 12, the old gym\n"
        try:
            self.send_response(code); self.send_header("Content-Length", str(len(text))); self.end_headers()
            self.wfile.write(text.encode())
        except OSError:
            pass                                   # nobody waits for this answer any more
    def log_message(self, *_): pass

class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 100

Server(("0.0.0.0", 8000), Rooms).serve_forever()
X
  cat > "$RUN/board.py" <<'X'
# the board in the hall of the school: which rooms are free? Version 0.9, since today
import threading, time, urllib.request
PAUSE = 200 / 1000                                 # ask again after 200 ... seconds?

def ask():
    try:
        urllib.request.urlopen(urllib.request.Request("http://203.0.113.10/free?day=all", headers={"User-Agent": "HallBoard/0.9"}), timeout=12).read()
    except OSError:
        pass

while True:
    threading.Thread(target=ask, daemon=True).start()
    time.sleep(PAUSE)
X
  cat > "$RUN/door.conf" <<X
worker_processes 1;
pid $RUN/door.pid;
error_log $RUN/door.err;
events {}
http {
  log_format who '\$time_local \$remote_addr "\$request" \$status \${request_time}s "\$http_user_agent"';
  access_log $RUN/door.access who;
$(TMP_PATHS door)
  server {
    listen 80;
    location / { proxy_pass http://10.30.0.5:8000; }
  }
}
X
  background app python3 "$RUN/app.py"; awake app 8000
  on door nginx -c "$RUN/door.conf" -e "$RUN/door.err"
  background board python3 "$RUN/board.py"
  for m in kim lee guest; do                       # people who look at the page now and then
    background $m sh -c 'while true; do sleep 3; curl -s -m 30 -o /dev/null -A Mozilla/5.0 http://203.0.113.10/; done'
  done
  sleep 20
}
quick() { on "$1" curl -s -m 3 -A "Mozilla/5.0" "http://203.0.113.10/$2" | grep -q Rooms; }
all_quick() { local i; for i in 1 2 3 4 5; do quick guest "" || return 1; done; }
a_class() { # twelve pupils click in the same second
  local i pids=() bad=0
  for i in 1 2 3 4 5 6; do quick kim "free?day=today&p=$i" & pids+=($!); quick lee "free?day=today&q=$i" & pids+=($!); done
  for i in "${pids[@]}"; do wait "$i" || bad=1; done
  return $bad
}
board_answers() { # how many answers the board has got in the last fifteen seconds
  local before; before=$(wc -l < "$RUN/door.access"); sleep 15
  tail -n +$((before + 1)) "$RUN/door.access" | grep HallBoard | grep -c '" 200 '
}
all_ten() { # ten questions of the board at once: does it get all it asks for?
  local n
  n=$(for _ in 1 2 3 4 5 6 7 8 9 10; do on board curl -s -o /dev/null -m 8 -w '%{http_code}\n' -A HallBoard/0.9 "http://203.0.113.10/free?day=all" & done | grep -c 200)
  [ "$n" -ge 5 ]
}
check8() {
  echo "  (this takes up to half a minute)"
  test_that "a guest gets the page, five times, each time quickly" all_quick
  test_that "a class of twelve in the school gets it, all in the same second" a_class
  test_that "the board in the school still gets an answer now and then" [ "$(board_answers)" -ge 1 ]
  [ $BAD = 1 ] || must_fail "a program that asks without a pause no longer gets all it wants" "a program that asks without a pause still gets all it wants" all_ten
}

# ------------------------------------------------------------------ 9: the handover (the final challenge)

story9() { cat <<X
Network 9. The handover

A workshop with a shop in front. Since this morning you look after its network.

   net ------- edge --------- sw ---+--- boss   192.168.7.20    the owner's laptop
    |   198.51.100.34               +--- front  192.168.7.21    the computer at the counter
    |   192.168.7.1                 +--- till   192.168.7.30    takes the cards, calls the bank
    |                               +--- store  192.168.7.10    files (445), notes (80), database (5432)
    +--- helper   192.0.2.20        +--- old    192.168.7.90    an old server
    +--- stranger 192.0.2.66        +--- guest  192.168.7.150   a customer's phone, on the Wi-Fi
    +--- the bank 203.0.113.80 (443)

The person before you has left one page: $RUN/handover.txt
"Nothing is broken," the owner says. "Everything works. Just look whether it is all right."

Machines: boss front till store old guest edge net helper stranger, and the switch sw.
Settings and logs are in $RUN/
   the rules of the router:  edge.nft   load them:  run edge nft -f $RUN/edge.nft
   the database:             db.conf    restart it: run store sh $RUN/db-restart.sh

Find the five weakest points, close them, and prove that everybody can still work.
"check" tells you what people can no longer do. Of the weak points, it tells you only
how many are still open.
X
}
up9() {
  local m
  machines boss front till store old guest edge net helper stranger; switches sw world; forwards edge net
  for m in boss front till store old guest; do plug $m eth0 sw; done
  plug edge lan sw; address edge lan 192.168.7.1/24
  address boss eth0 192.168.7.20/24; address front eth0 192.168.7.21/24; address till eth0 192.168.7.30/24
  address store eth0 192.168.7.10/24; address old eth0 192.168.7.90/24; address guest eth0 192.168.7.150/24
  for m in boss front till store old guest; do router $m 192.168.7.1; done
  cable edge wan net a; address edge wan 198.51.100.34/24; address net a 198.51.100.1/24; router edge 198.51.100.1
  plug net w world; address net w 192.0.2.1/24; at net addr add 203.0.113.80/32 dev lo
  for m in helper stranger; do plug $m eth0 world; done
  address helper eth0 192.0.2.20/24; address stranger eth0 192.0.2.66/24
  for m in helper stranger; do router $m 192.0.2.1; done
  cat > "$RUN/edge.nft" <<'X'
flush ruleset
table ip nat {
  chain pre {
    type nat hook prerouting priority dstnat;
    iifname "wan" tcp dport 3389 dnat to 192.168.7.21
  }
  chain post {
    type nat hook postrouting priority srcnat;
    oifname "wan" masquerade
  }
}
table inet filter {
  chain input {
    type filter hook input priority filter; policy accept;
  }
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    ct status dnat accept
    iifname "lan" accept
  }
}
X
  cat > "$RUN/handover.txt" <<'X'
What you need to know (June 2024)
- The router lets nobody in from outside. Its settings page (port 8080, admin/admin)
  can only be opened from our own network.
- Customers have their own Wi-Fi. They can't get at our things.
- The tax adviser's helper (192.0.2.20) works on the computer at the counter, by
  remote desktop, port 3389. That is the only door.
- The database is only for the notes on the same server. Nobody else needs it.
- The till is from the bank. Don't touch it.
- "old" can go. Nobody uses it any more.
X
  cat > "$RUN/db.py" <<'X'
import socketserver, sys
conf = dict(line.split("#")[0].replace(" ", "").strip().split("=") for line in open(sys.argv[1]) if "=" in line)

class Database(socketserver.StreamRequestHandler):
    def handle(self):
        self.wfile.write(b"customers: 412, notes: 88\n")

socketserver.ThreadingTCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer((conf["listen"], int(conf["port"])), Database).serve_forever()
X
  printf 'listen = 0.0.0.0    # so that it works from everywhere\nport = 5432\n' > "$RUN/db.conf"
  cat > "$RUN/db-restart.sh" <<X
[ ! -s $RUN/db.pid ] || kill "\$(cat $RUN/db.pid)" 2> /dev/null
sleep 0.3
setsid python3 $RUN/db.py $RUN/db.conf < /dev/null >> $RUN/db.log 2>&1 &
echo \$! > $RUN/db.pid
sleep 0.7
ss -Hltn sport = :5432
X
  on edge nft -f "$RUN/edge.nft"
  on store sh "$RUN/db-restart.sh" > /dev/null; awake store 5432
  page_server store 80 127.0.0.1 5432; line_server store 445 "the files of the workshop"
  line_server front 3389 "the screen of the counter"; line_server till 8000 "service menu of the till"
  line_server old 23 "old login:"; line_server edge 8080 "settings of the router"; line_server net 443 "the bank"
  site old "<h1>Invoices 2015 to 2024</h1>"; site net "<h1>News</h1>"
  cp "$RUN/old/index.html" "$RUN/old/invoices-2023.html"
  daily boss 20 "curl -s http://192.168.7.90/invoices-2023.html"; daily till 10 "nc -w 2 203.0.113.80 443"
  daily front 8 "nc -w 2 192.168.7.10 445"; daily helper 15 "nc -w 2 198.51.100.34 3389"
  daily stranger 4 "nc -w 1 198.51.100.34 3389"; daily guest 9 "curl -s http://198.51.100.1/"
  awake front 3389; awake edge 8080; sleep 6
}
daily() { # daily MACHINE SECONDS COMMAND: what somebody there does all day
  background "$1" sh -c "while true; do timeout 5 $3 > /dev/null 2>&1; sleep $2; done"
}
says() { on "$1" nc -w 2 "$2" "$3" < /dev/null 2> /dev/null | grep -q "$4"; }     # says MACHINE HOST PORT TEXT
point() { # point "what it was" COMMAND ...: a weak point. Closed if ALL its ways in are shut; ways are separated by --
  local what=$1 way=(); shift
  for w in "$@" --; do
    if [ "$w" = -- ]; then "${way[@]}" > /dev/null 2>&1 && { WEAK=$((WEAK + 1)); return; }; way=(); else way+=("$w"); fi
  done
  SHUT+=("$what")
}
check9() {
  WEAK=0 SHUT=()
  test_that "the counter opens the notes" opens front http://192.168.7.10/ Shop
  test_that "the counter opens the files" says front 192.168.7.10 445 files
  test_that "the till reaches the bank" says till 203.0.113.80 443 bank
  test_that "the tax adviser's helper sees the screen of the counter" says helper 198.51.100.34 3389 screen
  test_that "the owner opens an old invoice" opens boss http://192.168.7.90/ Invoices
  test_that "the owner can change the router's settings" says boss 192.168.7.1 8080 settings
  test_that "the owner and the counter have the internet" sh -c "for m in boss front; do ip netns exec case-\$m curl -s -m 5 http://198.51.100.1/ | grep -q News || exit 1; done"
  test_that "a customer has the internet" opens guest http://198.51.100.1/ News
  point "the remote desktop was open to the whole world" says stranger 198.51.100.34 3389 screen
  point "a customer's phone was in the middle of the company" says guest 192.168.7.10 445 files -- says guest 192.168.7.21 3389 screen -- says guest 192.168.7.30 8000 service -- says guest 192.168.7.90 23 login
  point "the router's settings were open to customers and to the outside" says stranger 198.51.100.34 8080 settings -- says guest 192.168.7.1 8080 settings -- says guest 198.51.100.34 8080 settings
  point "the database answered everybody" says front 192.168.7.10 5432 customers -- says boss 192.168.7.10 5432 customers
  point "the till could be reached, and could reach everything" says front 192.168.7.30 8000 service -- says till 192.168.7.10 445 files -- opens till http://198.51.100.1/ News
  if [ $WEAK -gt 0 ]; then echo "  Weak points still open: $WEAK of 5"; BAD=1
  else echo "  All five weak points are closed:"; printf '    - %s\n' "${SHUT[@]}"; fi
}

# ------------------------------------------------------------------ the commands

need() { # need PROGRAM PACKAGE
  command -v "$1" > /dev/null || { echo "This network needs $1: sudo apt install $2"; exit 1; }
}
running() { [ -f "$RUN/machines" ] || { echo "Not running. Start it: sudo ./netcases.sh $N up"; exit 1; }; }
machine() {
  [ -e "/run/netns/case-${1:-}" ] && return 0
  echo "There is no machine '${1:-}' here. There are: $(tr '\n' ' ' < "$RUN/machines")"; exit 1
}

case $CMD in
  up)
    need nginx nginx; need nft nftables; need arping iputils-arping; need nc netcat-openbsd
    case $N in 2) need dhclient isc-dhcp-client; need dnsmasq dnsmasq ;; 4) need keepalived keepalived ;; 6) need wg wireguard-tools ;; esac
    for other in /run/netcases/*/machines; do
      [ -f "$other" ] && (RUN=${other%/machines}; down)      # only one at a time
    done
    mkdir -p "$RUN"; "up$N"
    echo "Network $N is running. Read the story: sudo ./netcases.sh $N story" ;;
  down) down; echo "Network $N is gone." ;;
  story) "story$N" ;;
  machines) running; cat "$RUN/machines" ;;
  check)
    running; BAD=0; "check$N"
    if [ $BAD = 0 ]; then echo "Everybody can work."; else echo "Not healthy yet."; exit 1; fi ;;
  run) running; machine "${1:-}"; M=$1; shift; PATH=$PATH:$RUN on "$M" "$@" ;;
  shell) running; machine "${1:-}"; PS1="$1$ " PATH=$PATH:$RUN on "$1" bash --norc ;;
  *) echo "What is '$CMD'? There are: up, story, machines, run, shell, check, down"; exit 1 ;;
esac
