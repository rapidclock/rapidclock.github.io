#!/usr/bin/env bash
# netguard: the scenes of the security lessons, for the practice network.
#
# Put this file beside netlab.sh. You never start it yourself: netlab.sh reads
# it when you ask for one of its scenes.
#
#   sudo ./netlab.sh extra signed      build a scene (they are listed below)
#   sudo ./netlab.sh break signed      hide one of its faults for you to find
#   sudo ./netlab.sh check signed      test the scene, and say what fails
#   sudo ./netlab.sh reveal            say what is broken
#
#   signed    a name server whose zones are signed, and an office resolver on
#             files that checks the signatures and filters bad names.
#             Needs: apt install faketime (for one of its faults)
#   login     a switch whose sockets stay dead until somebody has logged in,
#             and the server that decides who may.
#             Needs: apt install freeradius freeradius-utils wpasupplicant
#   sensor    a machine that hears a copy of the traffic at two places, and
#             reports what fits its rules. Needs: apt install suricata jq
#   crowd     a shop that can serve 50 pages in a second, and more visitors
#             than that: customers, a sale, a wild program, slow phones.
#   zones     a company with a network for each purpose, and a router that
#             connects them all, until you tell it who needs whom.
#   incident  the same company on the morning after a bad night: its logs of
#             two weeks, two programs that still run, and six more mornings.
#   twin      two access points with the same name, and one of them is not
#             ours. No faults. Needs: apt install iw hostapd wpasupplicant
#   box       a small box in the office that says "I am the router", in IPv6
#   guestrouter  the ring of the extra network ospf, with a router too many
#   manyhosts    40 hardware addresses behind one port of the office's switch
#   sameaddress  two machines of the office with the same hardware address
#   secondrouter the office with a second router that leads to a warehouse
#   oldtls       a web server that still speaks the old versions of TLS
#   logins       a login log of three weeks, and the keys of three servers
#   safelogs     log lines over TLS, with a queue. Needs: rsyslog-gnutls
#   signedtime   a time server that proves who it is (NTS)
#   wayout       a server that does things by itself, to give it a way out
#   oldrules     a server with a list of rules that has grown for years
#   lostkey      a VPN machine with four devices, one of which gets lost
#   badge        a small cloud whose machines can ask for their badge
#   thirdrouter  a third router in the pair's street that says it is in charge
#   suspicion    four mornings on which somebody says "attack", for the case files
#
# Everything in here defends or tests. Where a lesson needs something to go
# wrong, the lab breaks its own settings, or sends harmless nonsense.

# shellcheck disable=SC2034
GUARD_EXTRAS="signed login sensor crowd zones incident twin box guestrouter manyhosts sameaddress secondrouter oldtls logins safelogs signedtime wayout oldrules lostkey badge thirdrouter suspicion"
# shellcheck disable=SC2034
GUARD_SERVICES="resolver radius switchd leases staffwifi suricata badserver store door shield"

# ---------------------------------------------------------------- programs

# Every server program of a scene is started by a function launch_NAME, which
# ends in "become". Its process ID and its log are in $RUN/guard.
# Ubuntu allows some programs only their usual files (AppArmor), and ours are in /run/netlab.
# For small scripts that start such a program: a line that sets $free for them.
free_of_apparmor() { echo 'free=; ! aa-exec -p unconfined -- true 2> /dev/null || free="aa-exec -p unconfined --"'; }
become() { # MACHINE COMMAND...: turn into this program, on this machine
  local ns=$1 free=(); shift
  ! aa-enabled -q 2>/dev/null || free=(aa-exec -p unconfined --)
  # aa-exec comes last: AppArmor looks at the program that is started after it.
  exec setsid ip netns exec "$ns" "${free[@]}" "$@"
}
guard_service() {
  local what=$1 name=$2 pid=$RUN/guard/$2.pid tries=0 sig=HUP
  [ -e "$RUN/guard/$name.here" ] || die "'$name' is not here yet. It comes with one of these: extra ${GUARD_EXTRAS// /, extra }"
  case $what in
    start)
      if [ -s "$pid" ] && kill -0 "$(cat "$pid")" 2>/dev/null; then die "$name is running already"; fi
      ("launch_$name") < /dev/null >> "$RUN/guard/$name.log" 2>&1 &
      echo $! > "$pid"
      while kill -0 "$(cat "$pid")" 2>/dev/null && ! "up_$name" > /dev/null 2>&1 && [ $tries -lt 50 ]; do sleep 0.2; tries=$((tries + 1)); done
      kill -0 "$(cat "$pid")" 2>/dev/null || die "$name did not start: $(tail -n 5 "$RUN/guard/$name.log")" ;;
    stop)
      if [ ! -s "$pid" ] || ! kill "$(cat "$pid")" 2>/dev/null; then say "$name was not running"; return 0; fi
      while kill -0 "$(cat "$pid")" 2>/dev/null && [ $tries -lt 25 ]; do sleep 0.2; tries=$((tries + 1)); done
      kill -KILL "$(cat "$pid")" 2>/dev/null || true
      rm -f "$pid" ;;
    reload)
      "test_$name" || die "$name keeps its old settings"
      # Most programs read their settings again after the signal HUP. For
      # Suricata, HUP means "begin new log files", and USR2 "read the rules".
      [ "$name" != suricata ] || sig=USR2
      kill -$sig "$(cat "$pid")" 2>/dev/null || die "$name is not running" ;;
    restart) guard_service stop "$name" > /dev/null; guard_service start "$name" ;;
  esac
}

# has NAME...: which programs a scene brings along.
has() { local s; mkdir -p "$RUN/guard" "$RUN/bin"; for s in "$@"; do : > "$RUN/guard/$s.here"; done; }

# ------------------------------------------------------------------ signed

G=$RUN/signed

launch_resolver() {
  # A fault of this scene: a resolver whose clock is wrong.
  [ ! -s "$G/clock" ] || export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/faketime/libfaketimeMT.so.1 "FAKETIME=$(cat "$G/clock")"
  become files named -f -c "$G/resolver.conf"
}
up_resolver() { on files dig +short +time=1 +tries=1 @127.0.0.1 . SOA; }
test_resolver() { named-checkconf -z "$G/resolver.conf" > "$G/said" 2>&1 || { cat "$G/said"; return 1; }; }

# sign: what the owner of a zone does.
sign() { # ZONE FILE FOLDER-OF-THE-KEYS [OPTIONS]
  local zone=$1 file=$2 keys=$3; shift 3
  dnssec-signzone -S -z -K "$keys" -d "$keys" -o "$zone" -N date "$@" -f "$file.signed" "$file" > "$G/said" 2>&1 ||
    die "signing failed: $(cat "$G/said")"
}

# The two zones above ours belong to others. They were signed long before us.
sign_parents() {
  (cd $RUN/named && sign example example.zone "$G/keys" -e +31536000)
  sed -i '/^example\..*IN DS/d' $RUN/named/root.zone
  cat "$G/keys/dsset-example." >> $RUN/named/root.zone
  (cd $RUN/named && sign . root.zone "$G/keys" -e +31536000)
}

filter_list() {
  cat > $G/filter.zone <<'Z'
; Names that nobody in the office shall reach. "CNAME ." means: say that the
; name does not exist. The names stand here without their last dot.
$TTL 60
@                      IN SOA localhost. hostmaster.localhost. 1 3600 900 604800 60
@                      IN NS  localhost.
badfonts.example       IN CNAME .
*.badfonts.example     IN CNAME .
Z
}

signed_files() {
  local z key
  mkdir -p $G/keys
  for z in . example; do dnssec-keygen -q -a ECDSAP256SHA256 -f KSK -K $G/keys "$z" > /dev/null; done
  # Four entries that somebody made long ago, for the lesson's last part.
  cat >> $RUN/named/harbor.zone <<'Z'
promo   IN CNAME harbor-summer.shops.example.
status  IN CNAME harbor.status-page.example.
old     IN A   192.0.2.88
Z
  cat >> $RUN/named/example.zone <<'Z'
harbor.status-page.example. IN A 192.0.2.80
*.tidewater.example. 5 IN TXT "ok"
*.badfonts.example. IN A 192.0.2.88
tidewater.example. IN A 192.0.2.88
cdn-tiles.example. IN A 192.0.2.80
*.cdn-tiles.example. IN A 192.0.2.80
*.lookup.filecheck.example. IN A 127.0.0.1
Z
  sign_parents
  sed -i -e 's/"root.zone"/"root.zone.signed"/' -e 's/"example.zone"/"example.zone.signed"/' $RUN/named/named.conf
  # The provider's resolver answers encrypted questions, too.
  (cd $RUN/tls && openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj /CN=resolver.isp2.example \
     -addext subjectAltName=DNS:resolver.isp2.example,IP:192.0.2.53 -keyout dns.key -out dns.csr
   openssl x509 -req -in dns.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 90 -copy_extensions copy -out dns.crt) > /dev/null 2>&1
  sed -i -e "s|^options {|tls lab { cert-file \"$RUN/tls/dns.crt\"; key-file \"$RUN/tls/dns.key\"; };\nhttp lab { endpoints { \"/dns-query\"; }; };\noptions { listen-on port 853 tls lab { any; }; listen-on port 443 tls lab http lab { any; };|" $RUN/named/named.conf

  key=$(dnssec-dsfromkey -2 "$(ls $G/keys/K.+*.key)" | sed 's/^\. IN DS \([0-9]*\) \([0-9]*\) \([0-9]*\) \(.*\)/. static-ds \1 \2 \3 "\4";/')
  printf 'trust-anchors { %s };\n' "$key" > $G/root.key
  cat > $G/resolver.conf <<C
# The office's resolver. On a server of your own: /etc/bind/named.conf
options {
  directory "$G"; pid-file none; session-keyfile "$G/session.key"; managed-keys-directory "$G";
  listen-on { 127.0.0.1; 192.168.20.5; }; listen-on-v6 { none; };
  recursion yes;
  allow-recursion { 127.0.0.0/8; 192.168.0.0/16; };
  dnssec-validation yes;
  validate-except { "harbor.internal"; };
  response-policy { zone "filter"; } min-update-interval 1;
  empty-zones-enable no;
};
# The one key that has to be known beforehand: that of the root.
include "$G/root.key";
zone "."               { type hint; file "$RUN/named/hints"; };
zone "harbor.internal" { type forward; forward only; forwarders { 192.168.20.1; }; };
zone "filter"          { type primary; file "$G/filter.zone"; };
key office { algorithm hmac-sha256; secret "$(openssl rand -base64 32)"; };
controls { inet 127.0.0.1 port 953 allow { 127.0.0.1; } keys { office; }; };
logging {
  channel questions { file "$G/queries.log"; print-time iso8601; };
  channel checks    { file "$G/checks.log"; severity debug 3; print-time iso8601; };
  channel filtered  { file "$G/filtered.log"; print-time iso8601; };
  category queries { questions; };
  category dnssec  { checks; };
  category rpz     { filtered; };
};
C
  filter_list
  { grep '^key office' $G/resolver.conf
    printf 'options { default-key office; default-server 127.0.0.1; };\n'; } > $G/rndc.conf
  printf '#!/bin/sh\nexec /usr/sbin/rndc -c %s/rndc.conf "$@"\n' $G > $RUN/bin/rndc
  sed "s|@RUN@|$RUN|g" > $RUN/bin/registrar <<'S'
#!/bin/bash
# registrar: what you click together on the web page of the company where you
# rent your name. It puts the "DS" of your zone into the zone above.
#   registrar show            what the zone above says about yours
#   registrar set FILE        replace it by the lines of FILE
#   registrar remove          take it out: "this zone is not signed"
cd @RUN@/named || exit 1
case $1 in
  show)   grep '^harbor\.example\..*IN DS' example.zone || echo "No DS for harbor.example: the world takes it for unsigned." ; exit ;;
  set)    [ -s "$2" ] || { echo "registrar: which file?"; exit 1; }
          grep -q '^harbor\.example\..*IN DS' "$2" || { echo "registrar: there is no DS line for harbor.example in $2"; exit 1; }
          sed -i '/^harbor\.example\..*IN DS/d' example.zone; cat "$2" >> example.zone ;;
  remove) sed -i '/^harbor\.example\..*IN DS/d' example.zone ;;
  *)      sed -n '2,6s/^# \{0,1\}//p' "$0"; exit 1 ;;
esac
dnssec-signzone -S -z -K @RUN@/signed/keys -d @RUN@/signed/keys -o example -N date -e +31536000 -f example.zone.signed example.zone > /dev/null 2>&1 &&
  kill -HUP "$(cat pid)" && echo "Done. The zone above is published."
S
  sed "s|@RUN@|$RUN|g" > $RUN/bin/office-day <<'P'
#!/usr/bin/env python3
# office-day: what the desk asks for on an ordinary day, in half a minute.
# Some of it only looks strange, and some of it is strange. It sends nothing
# but nonsense: the long names are random numbers.
import random
import subprocess

random.seed(4)
hexa = lambda n: "".join(random.choice("0123456789abcdef") for _ in range(n))
b32 = lambda n: "".join(random.choice("abcdefghijklmnopqrstuvwxyz234567") for _ in range(n))
ask = []
ask += [("www.harbor.example", "A")] * 6 + [("web.harbor.example", "AAAA")] * 3 + [("files.harbor.internal", "A")] * 9
ask += [(f"t{random.randrange(8)}.cdn-tiles.example", "A") for _ in range(24)]
ask += [(f"{hexa(32)}.lookup.filecheck.example", "A") for _ in range(12)]
ask += [(f"{b32(52)}.{b32(24)}.tidewater.example", "TXT") for _ in range(40)]
random.shuffle(ask)
for name, kind in ask:
    subprocess.run(["dig", "+short", "+time=1", "+tries=1", name, kind], capture_output=True)
print(len(ask), "questions asked")
P
  chmod +x $RUN/bin/*
}

new_key() {
  rm -f $RUN/named/Kharbor.example.+*
  (cd $RUN/named && dnssec-keygen -q -k default harbor.example > /dev/null)
}
# Our own zone, signed, with its DS in the zone above.
signed_all() {
  ls $RUN/named/Kharbor.example.+*.key > /dev/null 2>&1 || new_key
  (cd $RUN/named && sign harbor.example harbor.zone . "$@")
  sed -i 's/"harbor.zone"/"harbor.zone.signed"/' $RUN/named/named.conf
  $RUN/bin/registrar set dsset-harbor.example. > /dev/null
}

extra_signed() {
  local h s
  for s in dnssec-signzone rndc delv; do command -v $s > /dev/null || die "the extra 'signed' needs: apt install bind9 bind9-utils bind9-dnsutils"; done
  has resolver
  signed_files
  service restart named
  : > $G/clock
  guard_service start resolver
  for h in laptop desk files; do
    sed 's/^nameserver.*/nameserver 192.168.20.5/' "/etc/netns/$h/resolv.conf" > $G/said
    cat $G/said > "/etc/netns/$h/resolv.conf"
  done
  say "The root and the zone \"example\" are signed now, as in real life. harbor.example is not: that is"
  say "your part. files (192.168.20.5) is the office's own resolver. It checks signatures, filters bad"
  say "names and writes down every question. Its settings are $G/resolver.conf"
  say "Try: run laptop dig +dnssec example SOA"
}

# shellcheck disable=SC2034
FAULTS_signed="expired-signature wrong-ds unsigned-move edited-by-hand resolver-clock filtered-name"
fault_signed() {
  local n
  # Whatever the reader has tried before, a fault begins from the same state.
  : > $G/clock; filter_list; rm -rf $G/*.nta $RUN/named/old-keys $RUN/named/harbor.zone.{signed,signed.jnl,jbk}
  for n in $(on gw nft -a list chain inet filter forward | awk '/dport { 53, 853 }/ { print $NF }'); do on gw nft delete rule inet filter forward handle "$n"; done
  sed -i 's/zone "harbor\.example" {.*/zone "harbor.example" { type primary; file "harbor.zone"; allow-transfer { none; }; }; };/' $RUN/named/named.conf
  case $1 in
    expired-signature) signed_all -P -s 20261101000000 -e 20261201000000 ;;
    wrong-ds)          signed_all
                       mkdir -p $RUN/named/old-keys; mv $RUN/named/Kharbor.example.+* $RUN/named/old-keys/
                       new_key; (cd $RUN/named && sign harbor.example harbor.zone .) ;;
    unsigned-move)     signed_all; sed -i 's/"harbor.zone.signed"/"harbor.zone"/' $RUN/named/named.conf ;;
    edited-by-hand)    signed_all
                       sed -i '/^www\.harbor\.example\./,/RRSIG/s/CNAME\([[:space:]]*\)web\.harbor/CNAME\1mail.harbor/' $RUN/named/harbor.zone.signed ;;
    resolver-clock)    command -v faketime > /dev/null || die "this fault needs: apt install faketime"
                       signed_all; echo '-400d' > $G/clock ;;
    filtered-name)     signed_all; printf 'harbor.example         IN CNAME .\n*.harbor.example       IN CNAME .\n' >> $G/filter.zone ;;
    *)                 return 1 ;;
  esac
  service restart named
  guard_service restart resolver
}
explain_signed() {
  case $1 in
    expired-signature) say "The signatures of harbor.example ended on 1 December, and nobody has signed the zone again." ;;
    wrong-ds)          say "harbor.example has a new key, and the zone above still names the old one." ;;
    unsigned-move)     say "harbor.example is served without signatures now, and the zone above still says that it is signed." ;;
    edited-by-hand)    say "Somebody has changed www in the signed file with an editor. Its signature does not fit any more." ;;
    resolver-clock)    say "The office resolver's clock is more than a year behind, so every signature seems to come from the future." ;;
    filtered-name)     say "The office's own filter list blocks harbor.example." ;;
  esac
}

answer() { on "$1" dig +short +time=3 +tries=1 "$2" "$3" | grep -v '\.$' | head -n 1; }
gives()  { [ "$(answer "$1" "$2" "$3")" = "$4" ]; }
proved() { on laptop dig +time=3 +tries=1 "$1" A | grep -q '^;; flags:[^;]* ad[ ;]'; }
refused_name() { on laptop dig +time=3 +tries=1 "$1" A | grep -q 'status: NXDOMAIN'; }
fits_ds() {
  local want have
  want=$(on laptop dig +short +time=3 @192.0.2.102 harbor.example DS | cut -d' ' -f1 | sort)
  have=$(on laptop dig +noall +answer +time=3 @192.0.2.103 harbor.example DNSKEY | dnssec-dsfromkey -2 -f - harbor.example 2>/dev/null | cut -d' ' -f4 | sort)
  [ -n "$want" ] && [ "$want" = "$have" ]
}
lasts() {
  local end
  end=$(on laptop dig +short +time=3 @192.0.2.103 harbor.example SOA +dnssec | awk '$1 == "SOA" {print $5}')
  [ -n "$end" ] && [ "$end" -gt "$(date -u -d '+3 days' +%Y%m%d%H%M%S)" ]
}
check_signed() {
  works "the office resolver knows www.harbor.example"          gives laptop www.harbor.example A 192.0.2.80
  works "and web.harbor.example, IPv6"                          gives laptop web.harbor.example AAAA 2001:db8:80::80
  works "it has checked the signature of www.harbor.example"    proved www.harbor.example
  works "it has checked the zone above, too"                    proved a.nic.example
  works "the DS in the zone above belongs to our key"           fits_ds
  works "our signatures last for at least three more days"      lasts
  works "the inside name files.harbor.internal still works"     gives laptop files.harbor.internal A 192.168.20.5
  works "a bad name is still filtered (badfonts.example)"       refused_name www.badfonts.example
}

# ------------------------------------------------------------------- login

J=$RUN/login

launch_radius()  { become radius freeradius -f -l stdout -n radius -d "$J/radius"; }
up_radius()      { [ -n "$(on radius ss -Hlun sport = :1812)" ]; }
test_radius()    { on radius freeradius -C -n radius -d "$J/radius" > "$J/said" 2>&1 || { grep -i 'error\|failed\|:[0-9]*\]' "$J/said" | head -n 5; return 1; }; }
launch_switchd() { become access python3 -u "$J/switchd.py" "$J/switch.conf"; }
up_switchd()     { grep -q ready "$RUN/guard/switchd.log"; }
test_switchd()   { python3 "$J/switchd.py" "$J/switch.conf" test; }
launch_leases()  { become core dnsmasq -k -C "$J/leases.conf"; }
up_leases()      { [ -n "$(on core ss -Hlun sport = :67)" ]; }
test_leases()    { dnsmasq --test -C "$J/leases.conf" > /dev/null 2>&1; }

launch_staffwifi() { become ap hostapd "$J/ap.conf"; }
up_staffwifi()   { grep -q AP-ENABLED "$RUN/guard/staffwifi.log"; }
test_staffwifi() { :; }

login_files() {
  local who
  mkdir -p $J/radius $J/certs
  (cd $J/certs || exit
   server_certificate +825
   openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=till" -keyout till.key -out till.csr
   openssl x509 -req -in till.csr -CA $RUN/tls/ca.crt -CAkey $RUN/tls/ca.key -CAcreateserial -days 365 \
     -extfile <(echo extendedKeyUsage=clientAuth) -out till.crt) > /dev/null 2>&1
  cat > $J/radius/radius.conf <<C
# The login server. On a server of your own this is spread over many files in
# /etc/freeradius/3.0. Here it stands on one page.
prefix = /usr
logdir = $J
run_dir = $J
libdir = /usr/lib/freeradius
pidfile = $J/radius.pid
log {
  destination = stdout
  auth = yes
}
security {
  reject_delay = 1
  require_message_authenticator = yes
}

# Who may ask? The switch and the access point, each with a secret of its own.
client access {
  ipaddr = 10.1.99.2
  secret = seven-red-boats
}
client ap {
  ipaddr = 10.1.99.3
  secret = two-old-anchors
}

modules {
  files {
    filename = $J/radius/people
  }
  mschap {
  }
  eap {
    default_eap_type = peap
    tls-config common {
      certificate_file = $J/certs/server.crt
      private_key_file = $J/certs/server.key
      ca_file = $RUN/tls/ca.crt
      tls_min_version = "1.2"
      tls_max_version = "1.2"
      ecdh_curve = ""
      # The name in a device's certificate must be the name that it logs in with.
      check_cert_cn = %{User-Name}
    }
    tls {
      tls = common
    }
    # A tunnel first, and the password inside it.
    peap {
      tls = common
      default_eap_type = mschapv2
      virtual_server = inner
      copy_request_to_tunnel = yes
      use_tunneled_reply = yes
    }
    mschapv2 {
    }
  }
}
server outer {
  listen {
    type = auth
    ipaddr = 10.1.99.5
    port = 1812
  }
  authorize {
    files
    eap
  }
  authenticate {
    eap
  }
}
server inner {
  authorize {
    files
    mschap
    eap
  }
  authenticate {
    eap
    mschap
  }
}
C
  cp /etc/freeradius/3.0/dictionary $J/radius/dictionary 2> /dev/null || printf '$INCLUDE /usr/share/freeradius/dictionary\n' > $J/radius/dictionary
  people_file
  cat > $J/switch.conf <<C
# The settings of the access switch, as far as they are about the login.
server      = 10.1.99.5
secret      = seven-red-boats
# Which network gets somebody who can't log in, or whom the server refuses?
guest-vlan  = 20
# And if the server does not answer? A number: this network. none: no network.
server-dead = none
# How long does a silent device have until its hardware address is asked for?
wait        = 6
C
  cat > $J/leases.conf <<C
port=0
no-resolv
bind-interfaces
interface=eth0.10,eth0.20,eth0.30
dhcp-range=set:staff,10.1.10.100,10.1.10.150,1h
dhcp-range=set:guests,10.1.20.100,10.1.20.150,1h
dhcp-range=set:printers,10.1.30.100,10.1.30.150,1h
dhcp-leasefile=$J/leases
no-ping
log-facility=-
C
  for who in ann bert; do
    cat > $J/$who.conf <<C
# On a laptop of your own, the network settings write this file.
ctrl_interface=$J/ctrl-$who
ap_scan=0
network={
  key_mgmt=IEEE8021X
  eapol_flags=0
  eap=PEAP
  phase2="auth=MSCHAPV2"
  identity="$who"
  password="$(awk -v w="$who" '$1 == w { gsub(/"/, ""); print $4 }' $J/radius/people)"
  # Who must be at the other end? Without these two lines: anybody.
  ca_cert="$RUN/tls/ca.crt"
  domain_match="radius.harbor.internal"
}
C
  done
  cat > $J/till.conf <<C
ctrl_interface=$J/ctrl-till
ap_scan=0
network={
  key_mgmt=IEEE8021X
  eapol_flags=0
  eap=TLS
  identity="till"
  client_cert="$J/certs/till.crt"
  private_key="$J/certs/till.key"
  ca_cert="$RUN/tls/ca.crt"
  domain_match="radius.harbor.internal"
}
C
  cat > $J/ap.conf <<C
# The access point. It has no list of passwords: it asks the same server.
interface=wlan0
driver=nl80211
ssid=Harbor-Staff
hw_mode=g
channel=6
wpa=2
wpa_key_mgmt=WPA-EAP
rsn_pairwise=CCMP
ieee80211w=1
ieee8021x=1
own_ip_addr=10.1.99.3
nas_identifier=ap
auth_server_addr=10.1.99.5
auth_server_port=1812
auth_server_shared_secret=two-old-anchors
# The server names the network, as it does for the switch.
dynamic_vlan=2
vlan_tagged_interface=eth0
vlan_file=$J/ap.vlans
C
  echo '* wlan0.#' > $J/ap.vlans
  sed -e 's/key_mgmt=IEEE8021X/ssid="Harbor-Staff"\n  scan_ssid=1\n  key_mgmt=WPA-EAP\n  ieee80211w=1/' -e '/eapol_flags\|ap_scan/d' \
    -e "s/ctrl-bert/ctrl-tablet/" $J/bert.conf > $J/tablet.conf
  switchd_file
  sed "s|@J@|$J|g" > $RUN/bin/plug-in <<'S'
#!/bin/bash
# plug-in: what a computer does when its cable goes in. It logs in, if there
# is a file with its settings, and then it asks for an address.
me=$(ip netns identify $$); card=eth0; driver=wired
# Ubuntu allows dhclient only its usual files (AppArmor), and ours are here.
free=; ! aa-exec -p unconfined -- true 2> /dev/null || free="aa-exec -p unconfined --"
[ ! -e /sys/class/net/wlan0 ] || { card=wlan0; driver=nl80211; }
pkill -F @J@/$me.pid 2> /dev/null; pkill -F @J@/$me-dhcp.pid 2> /dev/null; sleep 0.3
# A second without a cable, so that the switch notices it. And no memory of an old address.
rm -f @J@/$me.leases
ip address flush dev $card; ip link set $card down; sleep 1; ip link set $card up
: > @J@/$me.log
if [ -e @J@/$me.conf ] && [ "$1" != silent ]; then
  wpa_supplicant -B -D $driver -i $card -c @J@/$me.conf -f @J@/$me.log -P @J@/$me.pid > /dev/null
  tries=4
  for i in $(seq 60); do grep -q 'EAP-SUCCESS\|EAP-FAILURE' @J@/$me.log && tries=9 && break; sleep 0.25; done
fi
for i in $(seq ${tries:-9}); do
  # On a slow machine, three seconds may not be enough.
  timeout $((i < 6 ? 3 : 5)) $free dhclient -1 -pf @J@/$me-dhcp.pid -lf @J@/$me.leases $card > /dev/null 2>&1
  ip -4 -br address show dev $card | grep -q / && break
done
address=$(ip -4 -br address show dev $card | awk '{ print $3 }')
[ -n "$address" ] && echo "I have the address $address" || echo "I have no address."
S
  chmod +x $RUN/bin/plug-in
}

server_certificate() { # DAYS, may be negative
  openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=radius.harbor.internal" -addext subjectAltName=DNS:radius.harbor.internal \
    -keyout server.key -out server.csr
  if [ "$1" = -1 ]; then
    [ -f $RUN/tls/ca.cnf ] || old_certificate
    printf 'subjectAltName=DNS:radius.harbor.internal\nextendedKeyUsage=serverAuth\n' > server.ext
    (cd $RUN/tls && openssl ca -batch -config ca.cnf -cert ca.crt -keyfile ca.key -in $J/certs/server.csr -extfile $J/certs/server.ext \
      -startdate 20250601000000Z -enddate 20261201000000Z -notext -out $J/certs/server.crt)
  else
    openssl x509 -req -in server.csr -CA $RUN/tls/ca.crt -CAkey $RUN/tls/ca.key -CAcreateserial -days "${1#+}" \
      -extfile <(printf 'subjectAltName=DNS:radius.harbor.internal\nextendedKeyUsage=serverAuth\n') -out server.crt
  fi
}

people_file() {
  cat > $J/radius/people <<'C'
# Who may come in, and into which network? The line below a name is sent
# to the switch: "a VLAN, on Ethernet, with this number".
ann   Cleartext-Password := "green-harbour-lamp"
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
bert  Cleartext-Password := "slow-morning-ferry"
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
# A machine with a certificate. It has no password.
till  Auth-Type := EAP
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
# A printer can't log in. Its hardware address has to do.
02000000a104  Auth-Type := Accept
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "30"
C
}

switchd_file() {
  cat > $J/switchd.py <<'PY'
"""switchd: the part of a switch that guards its sockets (IEEE 802.1X).

It understands nothing of the login itself. It takes what the computer says
out of an Ethernet frame, puts it into a question to the login server, and
carries the answer back. At the end the server says yes or no, and names a
network. Then the switch opens the socket into this network.
"""
import hashlib
import hmac
import os
import select
import socket
import struct
import subprocess
import sys
import time

NEAREST_BRIDGE = bytes.fromhex("0180c2000003")   # "to whatever is at the end of this cable"
EAPOL = 0x888E
SAYS = {1: "ask", 2: "accept", 3: "reject", 11: "challenge"}


def settings(path):
    found = {"guest-vlan": "none", "server-dead": "none", "wait": "6"}
    for number, line in enumerate(open(path), 1):
        line = line.split("#")[0].strip()
        if line:
            name, equals, value = line.partition("=")
            if not equals or name.strip() not in ("server", "secret", "guest-vlan", "server-dead", "wait"):
                sys.exit(f"{path}, line {number}: I don't understand '{line}'")
            found[name.strip()] = value.strip()
    return found


def log(text):
    print(time.strftime("%H:%M:%S"), text, flush=True)


def bridge(*words):
    subprocess.run(["bridge", *words], capture_output=True)


class Socket:
    def __init__(self, name):
        self.name, self.mac, self.vlan = name, None, None
        self.wire = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(EAPOL))
        self.wire.bind((name, EAPOL))
        self.own = self.wire.getsockname()[4]
        # A switch that starts knows nobody. Out of the bridge and in again: then
        # the networks and addresses that were noted for this socket are gone.
        for where in (["nomaster"], ["master", "br0"]):
            subprocess.run(["ip", "link", "set", name, *where])
        self.close("nobody has logged in")

    def close(self, why):
        bridge("link", "set", "dev", self.name, "locked", "on", "learning", "off")
        if self.vlan:
            bridge("vlan", "del", "dev", self.name, "vid", self.vlan)
            bridge("fdb", "del", self.mac, "dev", self.name, "master", "vlan", self.vlan)
            log(f"{self.name}: closed ({why})")
        self.vlan, self.user, self.state, self.asked = None, None, b"", 0
        self.question = self.answer_to = None
        self.since, self.number = time.time(), 0

    def open(self, vlan, why):
        self.vlan, self.question = vlan, None
        bridge("vlan", "add", "dev", self.name, "vid", vlan, "pvid", "untagged")
        bridge("fdb", "replace", self.mac, "dev", self.name, "master", "static", "vlan", vlan)
        log(f"{self.name}: open for {self.mac} in VLAN {vlan} ({why})")

    def send(self, kind, body=b""):
        self.wire.send(NEAREST_BRIDGE + self.own + struct.pack("!HBBH", EAPOL, 2, kind, len(body)) + body)

    def who_are_you(self):
        self.number = (self.number + 1) % 256
        self.send(0, struct.pack("!BBHB", 1, self.number, 5, 1))


class Switch:
    def __init__(self, conf, names):
        self.conf = conf
        self.sockets = {name: Socket(name) for name in names}
        self.server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.server.connect((conf["server"], 1812))
        self.waiting, self.count = {}, 0

    def ask(self, port, user, eap=None):
        """One question to the login server, in the form that RADIUS wants."""
        self.count = (self.count + 1) % 256
        secret, nonce = self.conf["secret"].encode(), os.urandom(16)
        put = lambda kind, value: bytes([kind, len(value) + 2]) + value
        body = put(1, user.encode()) + put(5, struct.pack("!I", int(port.name[-1]))) + put(61, struct.pack("!I", 15))
        body += put(4, socket.inet_aton(self.server.getsockname()[0])) + put(31, port.mac.replace(":", "-").upper().encode())
        if eap is None:                               # a device that can't log in: only its address
            body += put(6, struct.pack("!I", 10))
        else:
            for i in range(0, len(eap), 253):
                body += put(79, eap[i:i + 253])
            if port.state:
                body += put(24, port.state)
        head = struct.pack("!BBH16s", 1, self.count, 20 + len(body) + 18, nonce)
        proof = hmac.new(secret, head + body + put(80, bytes(16)), hashlib.md5).digest()
        port.question = head + body + put(80, proof)
        self.waiting[self.count] = (port, nonce)
        port.asked, port.tries = time.time(), 1
        self.knock(port)

    def knock(self, port):
        try:
            self.server.send(port.question)
        except OSError:
            pass                                      # "nobody listens at this port": the same as silence

    def answer(self, data):
        kind, number, length, proof = struct.unpack("!BBH16s", data[:20])
        port, nonce = self.waiting.pop(number, (None, None))
        if port is None or port.question is None:
            return
        body = data[20:length]
        if hashlib.md5(data[:4] + nonce + body + self.conf["secret"].encode()).digest() != proof:
            log(f"{port.name}: an answer from {self.conf['server']} that is not signed with our secret. Ignored")
            self.waiting[number] = (port, nonce)
            return
        eap, vlan, port.state, i = b"", None, b"", 0
        while i < len(body):
            t, size = body[i], body[i + 1]
            value = body[i + 2:i + size]
            i += size
            if t == 79:
                eap += value
            elif t == 24:
                port.state = value
            elif t == 81:
                vlan = value.lstrip(b"\x00").decode()
        port.question = None
        if eap:
            port.send(0, eap)
        if SAYS.get(kind) == "accept":
            port.open(vlan or self.conf["guest-vlan"], f"the server accepts '{port.user}'")
        elif SAYS.get(kind) == "reject":
            log(f"{port.name}: the server refuses '{port.user}' ({port.mac})")
            self.other_way(port)

    def other_way(self, port):
        if self.conf["guest-vlan"] != "none":
            port.open(self.conf["guest-vlan"], "the network for strangers")

    def heard(self, port, frame):
        port.mac = frame[6:12].hex(":")
        kind, length = frame[15], struct.unpack("!H", frame[16:18])[0]
        eap = frame[18:18 + length]
        if kind == 1:                                 # "hello, I would like to log in"
            if port.vlan:
                port.close("a new login begins")
            port.state = b""
            port.who_are_you()
        elif kind == 2:
            port.close("it has logged out")
        elif kind == 0 and len(eap) >= 5 and eap[0] == 2:
            if eap[4] == 1:                           # its name
                port.user = eap[5:].decode(errors="replace")
                port.state = b""
                log(f"{port.name}: {port.mac} says it is '{port.user}'. I ask {self.conf['server']}")
            self.ask(port, port.user or "", eap)

    def silent(self, port, frame):
        """A frame of a device that has not logged in. We only look at who it is."""
        port.mac = frame[6:12].hex(":")

    def tick(self):
        for port in self.sockets.values():
            up = open(f"/sys/class/net/{port.name}/carrier").read().strip() == "1" if self.is_up(port) else False
            if not up:
                if port.vlan:
                    port.close("the cable is out")
                port.mac, port.user, port.question, port.since = None, None, None, time.time()
                continue
            if port.question and time.time() - port.asked > 3 * port.tries:
                port.tries += 1
                if port.tries <= 3:
                    self.knock(port)
                else:
                    port.question = None
                    dead = self.conf["server-dead"]
                    log(f"{port.name}: no answer from {self.conf['server']} to three questions. server-dead = {dead}")
                    if dead != "none":
                        port.open(dead, "the login server is dead")
                    port.since = time.time()
            elif not port.vlan and not port.question and not port.user and port.mac:
                if time.time() - port.since > float(self.conf["wait"]):
                    port.user = port.mac.replace(":", "")
                    log(f"{port.name}: {port.mac} does not log in. I ask for its hardware address")
                    self.ask(port, port.user)

    @staticmethod
    def is_up(port):
        try:
            open(f"/sys/class/net/{port.name}/carrier").read()
            return True
        except OSError:
            return False


conf = settings(sys.argv[1])
if len(sys.argv) > 2:
    sys.exit()
ports = sorted(n for n in os.listdir("/sys/class/net") if n.startswith("port"))
switch = Switch(conf, ports)
# Every frame, to learn the address of a device that says nothing about a login.
ears = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(3))
log(f"ready: {', '.join(ports)}, login server {conf['server']}")
last = 0
while True:
    ready, _, _ = select.select([switch.server, ears] + [p.wire for p in switch.sockets.values()], [], [], 0.5)
    for s in ready:
        try:
            frame, where = s.recvfrom(4096)
        except OSError:                     # a cable was pulled, or the server is off
            continue
        if s is switch.server:
            switch.answer(frame)
        elif s is ears:
            port = switch.sockets.get(where[0])
            if port and where[2] != socket.PACKET_OUTGOING and frame[12:14] != b"\x88\x8e" and not port.vlan:
                switch.silent(port, frame)
        elif where[2] != socket.PACKET_OUTGOING:
            switch.heard(next(p for p in switch.sockets.values() if p.wire is s), frame)
    if time.time() - last > 0.5:
        switch.tick()
        last = time.time()
PY
}

extra_login() {
  local n=0 h v
  for h in freeradius wpa_supplicant dhclient; do command -v $h > /dev/null || die "the extra 'login' needs: apt install freeradius freeradius-utils wpasupplicant isc-dhcp-client"; done
  has radius switchd leases
  machine access core radius ann bert till printer visitor intranet
  login_files
  ip -n access link add br0 type bridge vlan_filtering 1 stp_state 0 mcast_snooping 0 vlan_default_pvid 0
  ip -n access link set br0 up
  # Five sockets in the rooms, all of them dead.
  for h in ann bert till printer visitor; do
    n=$((n + 1))
    cable $h eth0 02:00:00:00:a1:0$n access port$n -
    ip -n access link set port$n master br0 up
    : > /etc/netns/$h/resolv.conf
  done
  # Behind the switch: the router, the login server and a page for the staff.
  cable core eth0 02:00:00:00:a0:01 access trunk -
  cable radius eth0 02:00:00:00:a0:05 access server -
  cable intranet eth0 02:00:00:00:a0:80 access inside -
  for h in trunk server inside; do ip -n access link set $h master br0 up; done
  ip -n core link set eth0 up
  for v in 10 20 30 99; do
    on access bridge vlan add dev trunk vid $v
    ip -n core link add link eth0 name eth0.$v type vlan id $v
    ip -n core address add 10.1.$v.1/24 dev eth0.$v
    ip -n core link set eth0.$v up
  done
  on access bridge vlan add dev server vid 99 pvid untagged
  on access bridge vlan add dev inside vid 10 pvid untagged
  on access bridge vlan add dev br0 vid 99 self
  ip -n access link add link br0 name manage type vlan id 99
  ip -n access link set manage up
  ip -n access address add 10.1.99.2/24 dev manage
  ip -n radius link set eth0 up; ip -n radius address add 10.1.99.5/24 dev eth0; ip -n radius route add default via 10.1.99.1
  ip -n intranet link set eth0 up; ip -n intranet address add 10.1.10.80/24 dev eth0; ip -n intranet route add default via 10.1.10.1
  on core sysctl -qw net.ipv4.ip_forward=1
  # Staff may go everywhere, guests and printers nowhere inside.
  on core nft -f - <<'NFT'
table inet filter {
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    iifname "eth0.10" accept
  }
}
NFT
  mkdir -p $J/www; echo '<h1>For staff only</h1>' > $J/www/index.html
  on intranet setsid python3 -m http.server 80 -d $J/www < /dev/null > /dev/null 2>&1 &
  for h in radius leases switchd; do guard_service start $h; done
  # An access point with a tablet, where the kernel can simulate radios.
  if command -v hostapd > /dev/null && command -v iw > /dev/null && [ ! -d /sys/module/mac80211_hwsim ] && modprobe -n mac80211_hwsim 2> /dev/null; then
    machine ap tablet
    cable ap eth0 02:00:00:00:a0:03 access wifi -
    ip -n access link set wifi master br0 up
    on access bridge vlan add dev wifi vid 99 pvid untagged
    for v in 10 20; do on access bridge vlan add dev wifi vid $v; done
    ip -n ap link set eth0 up; ip -n ap address add 10.1.99.3/24 dev eth0
    : > /etc/netns/tablet/resolv.conf
    if (radios ap tablet); then has staffwifi; guard_service start staffwifi
    else say "(So the access point stays off. Everything else works.)"; fi
  else say "(Without the access point. It needs: apt install hostapd iw linux-modules-extra-$(uname -r), and no other radios in use)"; fi
  say "A switch 'access' with five sockets: ann, bert, till, printer and visitor hang on it, and"
  say "every socket is dead until somebody has logged in. radius (10.1.99.5) decides who may, core is"
  say "the router, and intranet (10.1.10.80) has a page for the staff. ap is an access point, and"
  say "tablet a tablet with Bert's name. All files are in $J"
  say "Try: run visitor plug-in, then: run ann plug-in"
}

# shellcheck disable=SC2034
FAULTS_login="expired-certificate wrong-secret wrong-vlan server-gone new-printer till-certificate"
fault_login() {
  ip -n printer link set eth0 down; ip -n printer link set eth0 address 02:00:00:00:a1:04
  people_file
  sed -i -e 's/^secret .*/secret      = seven-red-boats/' -e 's/^guest-vlan .*/guest-vlan  = 20/' -e 's/^server-dead .*/server-dead = none/' $J/switch.conf
  (cd $J/certs && server_certificate +825
   openssl x509 -req -in till.csr -CA $RUN/tls/ca.crt -CAkey $RUN/tls/ca.key -CAcreateserial -days 365 \
     -extfile <(echo extendedKeyUsage=clientAuth) -out till.crt) > /dev/null 2>&1
  case $1 in
    expired-certificate) (cd $J/certs && server_certificate -1) > /dev/null 2>&1 ;;
    wrong-secret)        sed -i 's/^secret .*/secret      = seven-red-boat/' $J/switch.conf ;;
    wrong-vlan)          sed -i '/^ann /,/^bert /s/"10"/"20"/' $J/radius/people ;;
    server-gone)         ;;
    new-printer)         ip -n printer link set eth0 address 02:00:00:00:a1:44 ;;
    till-certificate)    (cd $RUN/tls && { [ -f ca.cnf ] || old_certificate; } &&
                          openssl ca -batch -config ca.cnf -cert ca.crt -keyfile ca.key -in $J/certs/till.csr -extfile <(echo extendedKeyUsage=clientAuth) \
                            -startdate 20251201000000Z -enddate 20261201000000Z -notext -out $J/certs/till.crt) > /dev/null 2>&1 ;;
    *)                   return 1 ;;
  esac
  guard_service restart radius; guard_service restart switchd
  [ "$1" != server-gone ] || guard_service stop radius
}
explain_login() {
  case $1 in
    expired-certificate) say "The login server's certificate ended on 1 December. The laptops refuse to give their password to it." ;;
    wrong-secret)        say "The switch and the login server do not have the same shared secret." ;;
    wrong-vlan)          say "The login server sends Ann into VLAN 20, the network of the guests." ;;
    server-gone)         say "The program on the login server is not running." ;;
    new-printer)         say "The printer has a new network card, and nobody has told the login server its hardware address." ;;
    till-certificate)    say "The till's own certificate ended on 1 December, so the login server refuses it." ;;
  esac
}
in_net()   { grep -q " 10\.1\.$2\." "$J/$1.said"; }
sees()     { on "$1" curl -s -m 3 http://10.1.10.80/ | grep -q staff; }
check_login() {
  local h
  say "Everybody pulls the cable out and plugs it in again. This takes half a minute."
  for h in ann bert till printer visitor $(! has_radio || echo tablet); do on $h $RUN/bin/plug-in > $J/$h.said 2>&1 & done
  wait
  works "Ann gets an address of the staff (10.1.10.x)"           in_net ann 10
  works "Bert, too"                                             in_net bert 10
  works "the till, too"                                         in_net till 10
  works "Ann sees the page for the staff"                       sees ann
  works "the till sees it"                                      sees till
  works "the printer gets an address of the printers (10.1.30.x)" in_net printer 30
  works "the visitor gets one of the guests (10.1.20.x)"         in_net visitor 20
  works "and does not see the page for the staff"               refused_page
  works "the certificate of the login server has its name in it" named_right
  ! has_radio || works "the tablet gets an address of the staff over Wi-Fi"  in_net tablet 10
}
refused_page() { ! sees visitor; }
named_right()  { openssl x509 -in $J/certs/server.crt -noout -ext subjectAltName 2> /dev/null | grep -q 'DNS:radius.harbor.internal'; }
has_radio()    { [ -e /run/netns/tablet ] && on tablet ip link show wlan0 > /dev/null 2>&1; }

# ------------------------------------------------------------------ sensor
# A machine that listens: a copy of everything that goes to and from the office
# router, and a copy of everything at the company's server in the data centre.

S=$RUN/sensor

launch_suricata() {
  rm -f "$S/suricata.pid"; : > "$S/log/suricata.log"
  become sensor suricata -c "$S/suricata.yaml" --af-packet -l "$S/log" --pidfile "$S/suricata.pid"
}
up_suricata()   { grep -q 'Engine started' "$S/log/suricata.log"; }
test_suricata() {
  on sensor suricata -T -c "$S/suricata.yaml" -l "$S/test" > "$S/said" 2>&1 || { grep '^E: ' "$S/said" | head -n 6; return 1; }
}
launch_badserver() { become isp1 python3 "$S/outside.py"; }
up_badserver()     { [ -n "$(on isp1 ss -Hltn sport = :8443)" ]; }
test_badserver()   { :; }

# copy MACHINE PORT TO [one-way]: send a copy of what PORT hears and says to TO.
copy() {
  ip netns exec "$1" tc qdisc del dev "$2" clsact 2> /dev/null || true
  ip netns exec "$1" tc qdisc add dev "$2" clsact
  ip netns exec "$1" tc filter add dev "$2" ingress matchall action mirred egress mirror dev "$3"
  [ "${4:-}" = one-way ] || ip netns exec "$1" tc filter add dev "$2" egress matchall action mirred egress mirror dev "$3"
}

sensor_settings() {
  cat > "$S/suricata.yaml" <<C
%YAML 1.1
---
# The sensor. On a server of your own this is /etc/suricata/suricata.yaml, and
# it is much longer. This is the part that you will change.
vars:
  address-groups:
    HOME_NET: "[192.168.0.0/16, 192.0.2.0/24, 203.0.113.0/29, 2001:db8::/32]"
    EXTERNAL_NET: "!\$HOME_NET"

# Two cards. Each hears a copy of what goes by at one place.
af-packet:
  - interface: office
    cluster-id: 98
    threads: 1
    tpacket-v3: yes
    ring-size: 2048
  - interface: shop
    cluster-id: 99
    threads: 1
    tpacket-v3: yes
    ring-size: 2048

default-rule-path: $S
rule-files:
  - harbor.rules
threshold-file: $S/threshold.config
classification-file: /etc/suricata/classification.config
reference-config-file: /etc/suricata/reference.config

# What it writes down. One line for each thing, in log/eve.json.
stats:
  enabled: yes
  interval: 5
outputs:
  - eve-log:
      enabled: yes
      filetype: regular
      filename: eve.json
      types:
        - alert:
            payload-printable: yes
        - http:
            extended: yes
        - dns
        - tls:
            extended: yes
        - ssh
        - files
        - flow
        - stats
logging:
  default-log-level: notice
  outputs:
    - console:
        enabled: yes
    - file:
        enabled: yes
        level: info
        filename: suricata.log

app-layer:
  protocols:
    http: { enabled: yes, libhtp: { default-config: { personality: IDS, request-body-limit: 100kb, response-body-limit: 100kb } } }
    dns: { udp: { enabled: yes, detection-ports: { dp: 53 } }, tcp: { enabled: yes, detection-ports: { dp: 53 } } }
    tls: { enabled: yes, detection-ports: { dp: 443 } }
    ssh: { enabled: yes }
C
  cat > "$S/harbor.rules" <<'C'
# The rules of this company. One rule is one line.
alert http any any -> any any (msg:"TEST the test word goes by"; http.uri; content:"/sensor-test"; sid:1000001; rev:1;)
alert http $EXTERNAL_NET any -> $HOME_NET any (msg:"Somebody asks for a file with secrets"; flow:established,to_server; http.uri; content:"/.env"; endswith; sid:1000002; rev:1;)
alert http any any -> $HOME_NET any (msg:"Words of a database language in an address"; flow:established,to_server; http.uri; content:"union"; nocase; content:"select"; nocase; distance:0; sid:1000003; rev:1;)
alert http $EXTERNAL_NET any -> $HOME_NET any (msg:"A Windows program is being fetched"; flow:established,to_client; file.data; content:"MZ"; startswith; sid:1000004; rev:1;)
alert tcp $HOME_NET any -> $HOME_NET any (msg:"One machine knocks at many ports"; flags:S; threshold:type both, track by_src, count 30, seconds 20; sid:1000005; rev:1;)
C
  cat > "$S/threshold.config" <<'C'
# What shall be quiet? One line for each decision, with a reason and a date.
C
}

sensor_files() {
  mkdir -p "$S/log" "$S/test" "$RUN/www/old"
  sensor_settings
  # Forgotten in the folder of the web server, as it happens. It opens nothing.
  printf '# the old shop\nDB_HOST=db.harbor.internal\nDB_PASSWORD=not-a-real-password\n' > "$RUN/www/old/.env"
  # What stands outside: a server with two "programs" and an open port. The
  # programs are text that begins with the two letters of every Windows program.
  cat > "$S/outside.py" <<'PY'
import http.server, socketserver, threading

PROGRAM = b"MZ" + b" This is a harmless text of the practice lab. It is no program." * 40


class Files(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Content-Length", str(len(PROGRAM)))
        self.end_headers()
        self.wfile.write(PROGRAM)

    def log_message(self, *words):
        pass


class Hello(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.recv(200)
        self.request.sendall(b"nothing to do\n")


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True


for address in "198.51.100.85", "198.51.100.90":
    threading.Thread(target=Server((address, 80), Files).serve_forever, daemon=True).start()
Server(("198.51.100.90", 8443), Hello).serve_forever()
PY
  sed "s|@RUN@|$RUN|g" > "$RUN/bin/sensor-day" <<'P'
#!/bin/bash
# sensor-day: what goes by on one ordinary day, in half a minute. Everything in
# here is harmless. Most of it only looks bad.
on() { ip netns exec "$@"; }
ask() { on "$1" curl -s -m 4 -o /dev/null "${@:2}"; }
export CURL_CA_BUNDLE=@RUN@/tls/ca.crt
ask laptop https://www.harbor.example/
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/.env
ask isp1 --interface 198.51.100.80 "http://192.0.2.80/?q=union+jack+flag,+select+size"; sleep 1
ask desk http://www.harbor.example/
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/shop/.env; sleep 1
ask laptop --resolve software.harbor.example:80:198.51.100.85 -A "HarborUpdater/2.1" http://software.harbor.example/printer-driver-4.2.exe
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/backup/.env; sleep 1
on files python3 - <<'PY'
import socket
for port in range(20, 60):                          # the nightly list: which doors are open?
    s = socket.socket(); s.settimeout(0.3)
    s.connect_ex(("192.168.10.20", port)); s.close()
PY
ask desk -A "Mozilla/5.0 (Windows NT 10.0)" http://198.51.100.90/invoice_2026.exe; sleep 1
ask isp1 --interface 198.51.100.77 -A "Mozilla/5.0 zgrab/0.x" http://192.0.2.80/old/.env
for i in 1 2 3 4 5; do on desk bash -c 'exec 3<> /dev/tcp/198.51.100.90/8443; echo desk >&3; head -n 1 <&3' > /dev/null; sleep 3; done &
ask desk "http://www.harbor.example/edit?text=How+to+join+the+union+and+select+a+delegate"
ask laptop https://www.harbor.example/api/health
wait; sleep 8
P
  chmod +x "$RUN/bin/sensor-day"
}

extra_sensor() {
  local a
  for a in suricata jq; do command -v $a > /dev/null || die "the extra 'sensor' needs: apt install suricata jq"; done
  has suricata badserver
  machine sensor
  # Addresses for the strangers outside, on the provider's router.
  for a in 77 80 85 90; do ip -n isp1 address add 198.51.100.$a/32 dev lo; done
  ip -n isp2 route add 198.51.100.64/27 via 198.51.100.1
  cable sensor office - sw1 copy -
  cable sensor shop - sw3 copy -
  for a in sw1 sw3; do ip -n $a link set copy up; done
  # The two cards have no address. They only listen.
  for a in office shop; do
    on sensor sysctl -qw "net.ipv6.conf.$a.disable_ipv6=1"
    ip -n sensor link set $a up promisc on
  done
  copy sw1 gw copy; copy sw3 web copy
  sensor_files
  guard_service start badserver
  guard_service start suricata
  say "A machine 'sensor' listens at two places. Its card 'office' hears a copy of everything that"
  say "goes to and from the office router (port gw of sw1), its card 'shop' a copy of everything at"
  say "the web server (port web of sw3). Suricata reads both. Settings, rules and log: $S"
  say "Try: run laptop curl -s http://www.harbor.example/sensor-test, then look into log/eve.json"
}

# shellcheck disable=SC2034
FAULTS_sensor="one-way copy-gone wrong-home broken-rule too-quiet blind-filter"
fault_sensor() {
  copy sw1 gw copy; copy sw3 web copy
  sensor_settings
  case $1 in
    one-way)     copy sw3 web copy one-way ;;
    copy-gone)   on sw1 tc qdisc del dev gw clsact ;;
    wrong-home)  sed -i 's|HOME_NET: .*|HOME_NET: "[192.168.0.0/16, 192.0.2.0/24, 203.0.113.0/29]"|' "$S/suricata.yaml" ;;
    broken-rule) sed -i '/1000002/s/content:"\/.env"; endswith;/content:"\/.env" endswith;/' "$S/harbor.rules" ;;
    too-quiet)   printf '# 2026-11-20 the nightly list of the file server is not an attack\nsuppress gen_id 1, sig_id 1000002\nsuppress gen_id 1, sig_id 1000005\n' >> "$S/threshold.config" ;;
    blind-filter) sed -i '/cluster-id: 99/s/$/\n    bpf-filter: "not tcp port 80"/' "$S/suricata.yaml" ;;
    *)           return 1 ;;
  esac
  guard_service restart suricata
}
explain_sensor() {
  case $1 in
    one-way)     say "The switch sw3 copies only what the web server says, and not what it is asked." ;;
    copy-gone)   say "The switch sw1 no longer sends a copy to the sensor. After a restart, nobody had set it again." ;;
    wrong-home)  say "HOME_NET has only the old addresses. Whatever goes over IPv6 is nobody's, and most rules never fit." ;;
    broken-rule) say "A semicolon is missing in rule 1000002, so the sensor runs without this rule." ;;
    too-quiet)   say "Somebody has silenced two rules completely, instead of one machine in one rule." ;;
    blind-filter) say "A filter in the settings of the card 'shop' leaves out port 80, probably to save work." ;;
  esac
}
# since SECONDS-AGO-MARK FILTER: is there such a line in the log since the mark?
seen() { tail -c "+$MARK" "$S/log/eve.json" | jq -e -s "any($1)" > /dev/null; }
check_sensor() {
  # The rule about many doors reports a machine only once in 20 seconds.
  local ago=$(($(date +%s) - $(stat -c %Y "$S/checked" 2> /dev/null || echo 0)))
  [ $ago -gt 25 ] || sleep $((25 - ago))
  MARK=$(($(stat -c %s "$S/log/eve.json" 2> /dev/null || echo 0) + 1))
  on laptop curl -s -m 4 -o /dev/null http://www.harbor.example/sensor-test || true
  on isp1 curl -s -m 4 -o /dev/null --interface 198.51.100.77 http://192.0.2.80/check/.env || true
  on desk curl -s -m 4 -o /dev/null http://198.51.100.85/check.exe || true
  on desk curl -6 -s -m 4 -o /dev/null "http://www.harbor.example/?check=union+select" || true
  on files python3 -c 'import socket
for p in range(20, 60):
    s = socket.socket(); s.settimeout(0.3); s.connect_ex(("192.168.10.30", p)); s.close()' || true
  on laptop python3 -c 'import socket
for p in range(20, 60):
    s = socket.socket(); s.settimeout(0.3); s.connect_ex(("192.168.20.5", p)); s.close()' || true
  touch "$S/checked"
  sleep 7
  works "the office card hears both directions of a conversation"  seen '.[]; .event_type == "http" and .in_iface == "office" and .http.status == 404 and .http.url == "/sensor-test"'
  works "the shop card, too"                                      seen '.[]; .event_type == "http" and .in_iface == "shop" and .http.status == 404 and .http.url == "/check/.env"'
  works "the test word raises an alarm in the office"             seen '.[]; .in_iface == "office" and .alert.signature_id == 1000001'
  works "a stranger who asks for secrets raises one at the shop"  seen '.[]; .in_iface == "shop" and .alert.signature_id == 1000002'
  works "our own IPv6 addresses count as ours"                    seen '.[]; .alert.signature_id == 1000003 and .dest_port == 80 and (.dest_ip | startswith("2001"))'
  works "a program that is fetched raises one"                    seen '.[]; .in_iface == "office" and .alert.signature_id == 1000004'
  works "the laptop at many doors raises one"                     seen '.[]; .alert.signature_id == 1000005 and .src_ip == "192.168.10.20"'
  works "no rule was left out at the start"                       all_rules
}
all_rules() { test_suricata && ! grep -q ', [1-9][0-9]* rules failed' "$S/said" && ! grep -q '^E: ' "$S/log/suricata.log"; }

# ------------------------------------------------------------------- crowd
# A shop that can serve about 50 pages in a second, and a network full of
# visitors. Everything that they ask for is a plain page of this shop.

C=$RUN/crowd

launch_store()  { become store python3 -u "$C/store.py"; }
up_store()      { [ -n "$(on store ss -Hltn sport = :9000)" ]; }
test_store()    { :; }
launch_door()   { become web nginx -c "$C/door.conf" -g 'daemon off;'; }
up_door()       { [ -n "$(on web ss -Hltn sport = :8080)" ]; }
test_door()     { nginx -t -q -c "$C/door.conf"; }
launch_shield() { become shield nginx -c "$C/shield.conf" -g 'daemon off;'; }
up_shield()     { [ -n "$(on shield ss -Hltn sport = :80)" ]; }
test_shield()   { nginx -t -q -c "$C/shield.conf"; }

crowd_paths() { printf '  client_body_temp_path %s/tmp; proxy_temp_path %s/tmp; fastcgi_temp_path %s/tmp; uwsgi_temp_path %s/tmp; scgi_temp_path %s/tmp;\n' "$C" "$C" "$C" "$C" "$C"; }

# The door as the lesson finds it: it works, and has no limit of any kind.
door_bare() {
  cat > "$C/door.conf" <<N
# The web server of the shop. It stands between the visitors and the program.
user root;
worker_processes 1;
pid $C/door.pid;
error_log $C/door-error.log warn;
events { worker_connections 200; }
http {
$(crowd_paths)
  log_format door '\$remote_addr \$time_iso8601 \$status \$request_time \$upstream_response_time "\$request_uri" "\$http_user_agent"';
  access_log $C/door.log door;

  server {
    listen 8080; listen [::]:8080;
    location /pictures/ { root $C/www; }
    location /          { proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
  }
}
N
}
# And as it should be at the end.
door_good() {
  cat > "$C/door.conf" <<N
# The web server of the shop. It stands between the visitors and the program.
user root;
worker_processes 1;
pid $C/door.pid;
error_log $C/door-error.log warn;
events { worker_connections 1000; }
http {
$(crowd_paths)
  log_format door '\$remote_addr \$time_iso8601 \$status \$request_time \$upstream_response_time "\$request_uri" "\$http_user_agent"';
  access_log $C/door.log door;

  # Who is asking? The shield tells us, and only the shield is believed.
  set_real_ip_from 192.0.2.60;
  real_ip_header X-Real-IP;

  # Known large offices, with many people behind one address.
  geo \$office { default 0; 198.51.100.200 1; }
  map \$binary_remote_addr \$who { default \$binary_remote_addr; "~(?s)^(.{8}).{8}\z" \$1; }
  map \$office \$single { 0 \$who; 1 ""; }
  map \$office \$many   { 1 \$binary_remote_addr; 0 ""; }
  limit_req_zone \$single zone=per_house:10m rate=10r/s;
  limit_req_zone \$many   zone=many:1m    rate=60r/s;
  limit_req_status 429;

  # The search is dear. Two of the four workers may do it, never more.
  limit_conn_zone \$server_name zone=search:1m;
  limit_conn_status 503;

  # A page that ten people want at the same time is made once.
  proxy_cache_path $C/cache keys_zone=pages:1m;
  proxy_cache_use_stale updating;

  # Who takes this long to say what they want will not be waited for.
  client_header_timeout 5s;
  client_body_timeout 5s;

  server {
    listen 8080; listen [::]:8080;
    server_name shop;
    limit_req zone=per_house burst=20 nodelay;
    limit_req zone=many burst=60 nodelay;
    error_page 429 = @slower;
    location @slower { add_header Retry-After 5 always; return 429 "Too many requests. Please wait 5 seconds.\n"; }

    location /pictures/ { root $C/www; }
    location /search    { limit_conn search 2; proxy_cache pages; proxy_cache_valid 200 60s; proxy_cache_lock on;
                          proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
    location /item/     { proxy_cache pages; proxy_cache_valid 200 5s; proxy_cache_lock on;
                          proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
    location /          { proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
  }
}
N
}
# Only the shield may come to the door.
door_lock() {
  on web nft delete table inet door 2> /dev/null || true
  [ "$1" = open ] || on web nft -f - <<'NFT'
table inet door {
  chain input {
    type filter hook input priority filter; policy accept;
    ip saddr 192.0.2.60 tcp dport 8080 accept
    tcp dport 8080 counter reject with tcp reset
  }
}
NFT
}

crowd_files() {
  mkdir -p "$C/www/pictures" "$C/tmp" "$C/cache"
  head -c 20000 /dev/zero > "$C/www/pictures/boat.jpg"
  door_bare
  cat > "$C/shield.conf" <<N
# The helper in front of us. At work this is a provider with a very wide line
# and computers in many cities. Here it is one small machine.
user root;
pid $C/shield.pid;
error_log $C/shield-error.log;
events { worker_connections 1000; }
http {
$(crowd_paths)
  access_log $C/shield.log;
  client_header_timeout 5s;
  server {
    listen 80;
    location / { proxy_set_header X-Real-IP \$remote_addr; proxy_pass http://192.0.2.80:8080; proxy_read_timeout 15s; }
  }
}
N
  echo 192.0.2.80:8080 > "$C/address"
  cat > "$C/store.py" <<'PY'
"""The program of the shop. It has four workers. A page takes a worker 80
thousandths of a second, a search ten times as long. Who finds no free worker
waits."""
import asyncio, json, time

WORKERS = 4
free = asyncio.Semaphore(WORKERS)
now = {"busy": 0, "waiting": 0, "done": 0}


async def visitor(reader, writer):
    try:
        head = await reader.readuntil(b"\r\n\r\n")
        path = head.split()[1].decode()
        if path == "/status":
            body = json.dumps({"workers": WORKERS, **now}) + "\n"
        else:
            now["waiting"] += 1
            try:
                await free.acquire()
            finally:
                now["waiting"] -= 1
            now["busy"] += 1
            try:
                await asyncio.sleep(0.8 if path.startswith("/search") else 0.08)
            finally:
                now["busy"] -= 1
                now["done"] += 1
                free.release()
            body = f"<h1>{path}</h1>\n"
        writer.write(f"HTTP/1.0 200 OK\r\nContent-Type: text/html\r\nContent-Length: {len(body)}\r\n\r\n{body}".encode())
        await writer.drain()
    except (OSError, asyncio.IncompleteReadError, IndexError):
        pass
    finally:
        writer.close()


async def main():
    async with await asyncio.start_server(visitor, "10.30.0.10", 9000, backlog=4096) as server:
        await server.serve_forever()

asyncio.run(main())
PY
  sed "s|@C@|$C|g" > "$RUN/bin/visit" <<'PY'
#!/usr/bin/env python3
"""visit WHO... [SECONDS]: let visitors come to the shop of the lab, and count
how they get on (pages only, no pictures). Who: customers sale partner robot office phones searchers.
They only ever go to the shop of the lab."""
import asyncio, random, statistics, sys, time

HOST, PORT = open("@C@/address").read().split(":")
if HOST not in ("192.0.2.80", "192.0.2.60"):
    sys.exit("visit: only to the shop of the lab")
FIREFOX = "Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Firefox/140.0"
results = {}
end = 0


async def ask(who, address, path, agent, count=True):
    begin, status = time.time(), 0
    try:
        async with asyncio.timeout(12):
            reader, writer = await asyncio.open_connection(HOST, int(PORT), local_addr=(f"198.51.100.{address}", 0))
            writer.write(f"GET {path} HTTP/1.1\r\nHost: shop\r\nUser-Agent: {agent}\r\nConnection: close\r\n\r\n".encode())
            answer = await reader.read()
            status = int(answer.split()[1])
            writer.close()
    except (OSError, TimeoutError, IndexError, ValueError):
        pass
    if count:
        results[who].append((status, time.time() - begin))
    return status


def page():
    return f"/item/{random.randint(1, 30)}"


async def person(who, address, pause, search=0.1, picture=True):
    """Opens a page with a picture, reads, opens the next one."""
    await asyncio.sleep(random.random() * pause)
    while time.time() < end:
        path = f"/search?q={random.choice(['boat', 'rope', 'lamp', 'anchor'])}" if random.random() < search else page()
        jobs = [ask(who, address, path, FIREFOX)]
        if picture:
            jobs.append(ask(who, address, "/pictures/boat.jpg", FIREFOX, count=False))
        await asyncio.gather(*jobs)
        await asyncio.sleep(pause * (0.5 + random.random()))


async def partner(who):
    """The program of a partner. When an answer comes, it asks again at once."""
    while time.time() < end:
        await ask(who, 140, "/api/stock", "PartnerSync/1.4")


async def robot(who, number):
    """A search engine. It reads every page, and it obeys when it is told to slow down."""
    while time.time() < end:
        number += 1
        if await ask(who, 150, f"/item/{number}?all=1", "FriendlyBot/2.0 (+https://bot.example/about)") in (429, 503):
            await asyncio.sleep(5)


async def searcher(who, address):
    """One of very many. Each one asks seldom, but only for what is dear."""
    while time.time() < end:
        await asyncio.sleep(random.random() * 6)
        await ask(who, address, f"/search?q={random.randint(1000, 9999)}", FIREFOX)


async def phone(who, address):
    """A phone with one bar of reception. Its question comes letter by letter,
    and when it is thrown out, it tries again."""
    while time.time() < end:
        begin = time.time()
        try:
            reader, writer = await asyncio.open_connection(HOST, int(PORT), local_addr=(f"198.51.100.{address}", 0))
            for letter in f"GET /item/1 HTTP/1.1\r\nHost: shop\r\nUser-Agent: {FIREFOX}\r\n":
                if time.time() > end or reader.at_eof():
                    break
                writer.write(letter.encode())
                await writer.drain()
                await asyncio.sleep(1)
            writer.close()
        except OSError:
            pass
        results[who].append((0, time.time() - begin))
        await asyncio.sleep(1)

GROUPS = {
    "customers": lambda w: [person(w, 160 + n, 2.0) for n in range(20)],
    "sale": lambda w: [person(w, 130 + n % 60, 1.5, 0.02, False) for n in range(150)],
    "partner": lambda w: [partner(w) for n in range(30)],
    "robot": lambda w: [robot(w, 1000 * n) for n in range(12)],
    "office": lambda w: [person(w, 200, 2.0) for n in range(25)],
    "searchers": lambda w: [searcher(w, 130 + n) for n in range(100)],
    "phones": lambda w: [phone(w, 130 + n % 100) for n in range(250)],
}


async def main():
    global end
    words = sys.argv[1:] or ["customers"]
    seconds = int(words.pop()) if words[-1].isdigit() else 8
    for who in words:
        if who not in GROUPS:
            sys.exit(f"visit: nobody is called '{who}'. There are: {' '.join(GROUPS)}")
    end = time.time() + seconds
    jobs = []
    for who in words:
        results[who] = []
        jobs += GROUPS[who](who)
    await asyncio.gather(*jobs)
    print(f"{'who':10}{'asked':>7}{'good':>7}{'refused':>9}{'failed':>8}{'middle':>10}{'slowest':>10}")
    for who, all_ in results.items():
        good = [t for s, t in all_ if s == 200]
        refused = sum(s in (429, 503) for s, _ in all_)
        row = f"{who:10}{len(all_):7}{len(good):7}{refused:9}{len(all_) - len(good) - refused:8}"
        print(row + (f"{statistics.median(good):8.2f} s{max(good):8.2f} s" if good else f"{'-':>10}{'-':>10}"))

asyncio.run(main())
PY
  chmod +x "$RUN/bin/visit"
}

extra_crowd() {
  local n
  command -v nginx > /dev/null || die "the extra 'crowd' needs: apt install nginx"
  has store door shield
  machine crowd store
  # The visitors: 120 addresses, behind the office's provider.
  cable crowd eth0 - isp1 crowd -
  ip -n isp1 link set crowd up; ip -n isp1 address add 198.51.100.129/25 dev crowd
  ip -n crowd link set eth0 up
  for n in $(seq 130 254); do ip -n crowd address add 198.51.100.$n/25 dev eth0; done
  ip -n crowd route add default via 198.51.100.129
  ip -n isp2 route add 198.51.100.128/25 via 198.51.100.1
  # The program stands behind the web server, on a cable of its own.
  cable store eth0 - web store -
  ip -n store link set eth0 up; ip -n store address add 10.30.0.10/24 dev eth0
  ip -n web link set store up; ip -n web address add 10.30.0.1/24 dev store
  # The helper with the wide line.
  host shield sw3 192.0.2.60/24 -
  ip -n shield route add default via 192.0.2.1
  crowd_files
  guard_service start store; guard_service start door; guard_service start shield
  say "The shop of the lab has a new program: 'store' (10.30.0.10) with four workers. The web server"
  say "'door' on web (192.0.2.80, port 8080) passes the visitors on to it. 'crowd' is a network full"
  say "of visitors. 'shield' (192.0.2.60) is a helper that you will need later. Files: $C"
  say "Try: run crowd visit customers"
}

# shellcheck disable=SC2034
FAULTS_crowd="wild-partner strict-limit slow-phones dear-search one-address side-door"
fault_crowd() {
  door_good; door_lock closed; echo 192.0.2.60:80 > "$C/address"
  case $1 in
    wild-partner) sed -i 's/rate=10r\/s/rate=500r\/s/' "$C/door.conf" ;;
    strict-limit) sed -i 's/198.51.100.200 1; //' "$C/door.conf" ;;
    slow-phones)  sed -i -e '/client_header_timeout/s/5s/600s/' -e 's/connections 1000/connections 200/' "$C/door.conf"
                  echo 192.0.2.80:8080 > "$C/address"; door_lock open ;;
    dear-search)  sed -i 's/limit_conn search 2; //' "$C/door.conf" ;;
    one-address)  sed -i '/set_real_ip_from/s/192.0.2.60/192.0.2.61/' "$C/door.conf" ;;
    side-door)    door_lock open ;;
    *)            return 1 ;;
  esac
  guard_service restart door
}
explain_crowd() {
  case $1 in
    wild-partner) say "The limit for one caller is 500 a second. The program of a partner uses all of it." ;;
    strict-limit) say "The large office is no longer in the list, so its 25 people have to share the limit of one." ;;
    slow-phones)  say "The door waits ten minutes for a question, and has only 200 places." ;;
    dear-search)  say "The limit for the search is gone, so searches can take all four workers." ;;
    one-address)  say "The door does not believe the shield, so all visitors have the shield's address and share one limit." ;;
    side-door)    say "Everybody can still go straight to the door, around the shield." ;;
  esac
}
# fine WHO PERCENT SECONDS: this many of its requests were good, and half of them took less than SECONDS
fine() { awk -v w="$1" -v p="$2" -v s="$3" '$1 == w { ok = $2 > 0 && 100 * $3 / $2 >= p && $6 != "-" && $6 + 0 < s } END { exit !ok }' "$C/said"; }
held() { awk -v w="$1" '$1 == w { ok = $4 > 20 } END { exit !ok }' "$C/said"; }
# kept WHO PERCENT SECONDS: fine, and nearly nobody was left without any answer (to be refused is an answer)
kept() { fine "$@" && awk -v w="$1" '$1 == w { ok = $5 < 3 } END { exit !ok }' "$C/said"; }
try_crowd() { on crowd "$RUN/bin/visit" "$@" > "$C/said" 2>&1 || true; }
check_crowd() {
  say "Five groups of visitors come, one after the other. This takes a minute."
  try_crowd customers office 5                # the door gets to know the pages
  try_crowd customers office 8
  works "on a quiet day, the customers are served"                  fine customers 97 0.6
  works "and the 25 people in the large office, behind one address" fine office 97 0.6
  try_crowd customers partner 8
  works "a wild program does not disturb the customers"             fine customers 95 0.6
  works "and it is told to slow down"                               held partner
  try_crowd customers searchers 10
  works "very many searches at once don't, either"                  kept customers 80 0.6
  try_crowd customers sale 8
  works "and a sale is a good day"                                  fine sale 90 1
  try_crowd customers phones 15
  works "slow phones take nobody's place"                           fine customers 95 0.6
  works "nobody comes to the door past the shield"                  no_side_door
}
no_side_door() { ! on crowd curl -s -m 3 -o /dev/null http://192.0.2.80:8080/item/1 && ! on laptop curl -s -m 3 -o /dev/null 'http://[2001:db8:80::80]:8080/item/1'; }

# ------------------------------------------------------------------- zones
# A company in one house: a router with a cable for each zone. The zones are
# there from the beginning, and so are the ways between all of them.

Z=$RUN/zones
ZONES="staff:10 guests:20 servers:30 public:40 things:50 backup:60 manage:99"

# member NAME ZONE NUMBER SWITCH: a machine in a zone.
member() {
  local n; n=$(printf '%s\n' $ZONES | sed -n "s/^$2://p")
  machine "$1"
  plug "$1" eth0 - "$4"
  ip -n "$1" link set eth0 up
  ip -n "$1" address add "10.2.$n.$3/24" dev eth0
  ip -n "$1" address add "fd00:2:$n::$3/64" dev eth0 nodad
  ip -n "$1" route add default via "10.2.$n.1"
  ip -n "$1" -6 route add default via "fd00:2:$n::1"
}
# opens NAME PORT...: the machine answers at these ports, with one line.
opens() { local ns=$1; shift; on "$ns" setsid python3 "$Z/answers.py" "$ns" "$@" < /dev/null > /dev/null 2>&1 & }

zone_rules() { # good | none
  on middle nft delete table inet zones 2> /dev/null || true
  on middle nft delete table ip zones 2> /dev/null || true
  [ "$1" = good ] || return 0
  cat > "$Z/zones.nft" <<'NFT'
# Who may talk to whom. One line for each need, with the reason.
table inet zones
delete table inet zones
table inet zones {
  set wanted {
    typeof iifname . oifname . meta l4proto . th dport
    flags timeout
    elements = {
      "staff"  . "servers" . tcp . 445  comment "files",
      "staff"  . "servers" . udp . 53   comment "names",
      "staff"  . "servers" . tcp . 53   comment "names, when the answer is long",
      "staff"  . "things"  . tcp . 9100 comment "printing",
      "staff"  . "public"  . tcp . 443  comment "our own shop",
      "staff"  . "world"   . tcp . 443  comment "web",
      "guests" . "world"   . tcp . 443  comment "web",
      "guests" . "world"   . udp . 53   comment "names",
      "world"  . "public"  . tcp . 443  comment "customers of the shop",
      "public" . "servers" . tcp . 5432 comment "the shop asks its database",
      "backup" . "servers" . tcp . 22   comment "the backup fetches",
      "backup" . "public"  . tcp . 22   comment "the backup fetches",
      "manage" . "servers" . tcp . 22   comment "administration",
      "manage" . "public"  . tcp . 22   comment "administration",
      "manage" . "backup"  . tcp . 22   comment "administration"
    }
  }
  set refused {
    typeof iifname . oifname . meta l4proto . th dport
    flags dynamic
    counter
    size 1000
  }
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    meta l4proto { icmp, ipv6-icmp } limit rate 20/second accept
    iifname . oifname . meta l4proto . th dport @wanted accept
    iifname "things" oifname "servers" ip saddr 10.2.50.9 tcp dport 445 accept comment "the printer files its scans"
    meta l4proto { tcp, udp } add @refused { iifname . oifname . meta l4proto . th dport }
    reject with icmpx admin-prohibited
  }
  chain input {
    type filter hook input priority filter; policy accept;
    ct state established,related accept
    iifname != { "manage", "lo" } tcp dport { 22, 443 } counter reject with tcp reset
  }
}
NFT
}

zones_files() {
  mkdir -p "$Z"
  cat > "$Z/answers.py" <<'PY'
import socketserver, sys, threading, socket

# answers.py NAME PORT... [names]: a line of text at each port, and with "names" a small name server
name, ports = sys.argv[1], [int(p) for p in sys.argv[2:] if p != "names"]
NAMES = {"share": "10.2.30.5", "db": "10.2.30.6", "shop": "10.2.40.10", "printer": "10.2.50.9", "news": "198.51.100.10"}


def names():
    door = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
    door.bind(("::", 53))
    while True:
        asked, who = door.recvfrom(512)
        end = asked.index(b"\0", 12) + 5
        address = NAMES.get(asked[13:13 + asked[12]].decode(errors="replace"))
        good = address and asked[end - 3] == 1               # a question for an IPv4 address
        head = asked[:2] + (b"\x81\x80" if address else b"\x81\x83") + b"\0\1" + (b"\0\1" if good else b"\0\0") + b"\0\0\0\0"
        record = b"\xc0\x0c\0\1\0\1\0\0\0\x3c\0\4" + socket.inet_aton(address) if good else b""
        door.sendto(head + asked[12:end] + record, who)


class Line(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.sendall(f"{name}, port {self.server.server_address[1]}\n".encode())


class Server(socketserver.ThreadingTCPServer):
    address_family, allow_reuse_address, daemon_threads = socket.AF_INET6, True, True

if "names" in sys.argv:
    threading.Thread(target=names, daemon=True).start()
for port in ports[1:]:
    threading.Thread(target=Server(("::", port), Line).serve_forever, daemon=True).start()
Server(("::", ports[0]), Line).serve_forever()
PY
  cat > "$RUN/bin/ways" <<'PY'
#!/usr/bin/env python3
"""ways [-6] [MACHINE...]: from which machine can you reach what? Every pair is
tried once. Nothing is sent, the connection is only opened."""
import os, subprocess, sys

SIX = "-6" in sys.argv
ROWS = [a for a in sys.argv[1:] if a != "-6"] or "pc guest printer shop vault admin outsider".split()
WHAT = [("share", 30, 5, 445), ("db", 30, 6, 5432), ("db", 30, 6, 22), ("shop", 40, 10, 443), ("printer", 50, 9, 9100),
        ("vault", 60, 8, 22), ("router", 30, 1, 443), ("internet", 0, 0, 443)]
TRY = '''
import socket, sys
from concurrent.futures import ThreadPoolExecutor
def go(t):
    a, p = t.rsplit("|", 1)
    s = socket.socket(socket.AF_INET6 if ":" in a else socket.AF_INET); s.settimeout(1.5)
    try: s.connect((a, int(p))); return "yes"
    except TimeoutError: return "."
    except OSError as e: return "no"
with ThreadPoolExecutor(8) as pool: print(*pool.map(go, sys.argv[1:]))
'''


def address(zone, number):
    if not zone:
        return "2001:db8:99::10" if SIX else "198.51.100.10"
    return f"fd00:2:{zone}::{number}" if SIX else f"10.2.{zone}.{number}"

targets = [f"{address(z, n)}|{p}" for _, z, n, p in WHAT]
running = [(r, subprocess.Popen(["ip", "netns", "exec", r, sys.executable, "-c", TRY, *targets], stdout=subprocess.PIPE, text=True)) for r in ROWS]
names = [f"{n}:{p}" for n, _, _, p in WHAT]
print(f"{'from':9}" + "".join(f"  {n}" for n in names))
for row, job in running:
    print(f"{row:9}" + "".join(f"{x:>{len(n) + 2}}" for n, x in zip(names, job.communicate()[0].split())))
if len(sys.argv) == 1:
    print("yes: open.  no: refused.  .: no answer")
PY
  sed "s|@Z@|$Z|g" > "$RUN/bin/office-week" <<'S'
#!/bin/bash
# office-week: what everybody does in a week, in ten seconds.
go() { ip netns exec "$1" timeout 1 bash -c "exec 3<> /dev/tcp/$2/$3 && head -n 1 <&3" > /dev/null 2>&1; }
name() { ip netns exec "$1" dig +tries=1 +time=1 "$3" "@$2" > /dev/null 2>&1; }
for i in 1 2 3 4 5; do
  name pc 10.2.30.5 shop.harbor.internal & name pc2 10.2.30.5 printer.harbor.internal & name guest 198.51.100.10 news.example &
  go pc 10.2.30.5 445 & go pc2 10.2.30.5 445 & go pc 10.2.50.9 9100 & go pc 198.51.100.10 443 &
  go pc2 10.2.40.10 443 & go guest 198.51.100.10 443 & go outsider 10.2.40.10 443 & go outsider 10.2.40.10 443 &
  go shop 10.2.30.6 5432 & go shop 10.2.30.6 5432 &
  [ $i != 2 ] || { go vault 10.2.30.5 22 & go vault 10.2.30.6 22 & go vault 10.2.40.10 22 & }
  [ $i != 3 ] || { go admin 10.2.30.6 22 & go admin 10.2.40.10 22 & go admin 10.2.60.8 22 & }
  [ $i != 4 ] || { go printer 10.2.30.5 445 & }
  [ $i != 5 ] || { go camera 198.51.100.10 8883 & go guest 10.2.50.9 9100 & }
  sleep 1.5
done
wait
S
  chmod +x "$RUN/bin/ways" "$RUN/bin/office-week"
}

extra_zones() {
  local z n
  mkdir -p "$RUN/bin" "$RUN/guard"
  machine middle outsider
  switch floor hall
  # The router: one cable for each zone, called like the zone.
  for z in $ZONES; do
    n=${z#*:}; z=${z%:*}
    if [ "$z" = staff ]; then plug middle "$z" - hall; else
      ip -n floor link add "b-$z" type bridge stp_state 0 mcast_snooping 0; ip -n floor link set "b-$z" up
      cable middle "$z" - floor "$z" -; ip -n floor link set "$z" master "b-$z" up
    fi
    ip -n middle link set "$z" up
    ip -n middle address add "10.2.$n.1/24" dev "$z"
    ip -n middle address add "fd00:2:$n::1/64" dev "$z" nodad
  done
  on middle sysctl -qw net.ipv4.ip_forward=1 net.ipv6.conf.all.forwarding=1
  # The machines. Those on the switch "floor" are moved to the bridge of their zone.
  member pc staff 21 hall; member pc2 staff 22 hall
  member guest guests 31 floor;  member share servers 5 floor;  member db servers 6 floor
  member shop public 10 floor;   member printer things 9 floor; member camera things 7 floor
  member vault backup 8 floor;   member admin manage 2 floor
  for z in guest:guests share:servers db:servers shop:public printer:things camera:things vault:backup admin:manage; do
    ip -n floor link set "${z%:*}" master "b-${z#*:}"
  done
  # The internet: one server that anybody may ask.
  cable middle world - outsider eth0 -
  ip -n middle link set world up; ip -n middle address add 198.51.100.1/24 dev world
  ip -n middle address add 2001:db8:99::1/64 dev world nodad
  ip -n outsider link set eth0 up; ip -n outsider address add 198.51.100.10/24 dev eth0
  ip -n outsider address add 2001:db8:99::10/64 dev eth0 nodad
  ip -n outsider route add default via 198.51.100.1; ip -n outsider -6 route add default via 2001:db8:99::1
  zones_files
  opens share 445 22 names; opens db 5432 22; opens shop 443 22; opens printer 9100 80; opens camera 80
  opens vault 22; opens middle 443 22; opens outsider 443 8883 names; opens pc 5000; opens pc2 5000
  sleep 1
  say "A company in one house. The router 'middle' has a cable for each zone: staff (pc, pc2), guests"
  say "(guest), servers (share, db), public (shop), things (printer, camera), backup (vault) and"
  say "manage (admin). Behind 'world' is the internet, with 'outsider'. The router passes everything on."
  say "Try: run middle ways"
}

# shellcheck disable=SC2034
FAULTS_zones="old-family second-card no-scans open-settings stale-exception no-way-back"
fault_zones() {
  local n
  zone_rules good
  # Take back what the fault of a second card has left.
  on share sysctl -qw net.ipv4.ip_forward=0
  ip -n share link del eth1 2> /dev/null || true
  ip -n camera route del 10.2.30.0/24 2> /dev/null || true
  ip -n db route del 10.2.50.0/24 2> /dev/null || true
  case $1 in
    old-family)    sed -i -e 's/table inet zones/table ip zones/' -e 's/{ icmp, ipv6-icmp }/icmp/' -e 's/icmpx admin/icmp type admin/' "$Z/zones.nft" ;;
    second-card)   cable share eth1 - floor share2 -
                   ip -n floor link set share2 master b-things up
                   ip -n share link set eth1 up; ip -n share address add 10.2.50.5/24 dev eth1
                   on share sysctl -qw net.ipv4.ip_forward=1
                   ip -n camera route add 10.2.30.0/24 via 10.2.50.5
                   ip -n db route add 10.2.50.0/24 via 10.2.30.5 ;;
    no-scans)      sed -i '/files its scans/d' "$Z/zones.nft" ;;
    open-settings) sed -i '/iifname != { "manage", "lo" }/d' "$Z/zones.nft" ;;
    stale-exception) sed -i '/"public" . "servers" . tcp . 5432/a\      "public" . "servers" . tcp . 22   comment "temporary, for the move, until Friday",' "$Z/zones.nft" ;;
    no-way-back)   sed -i '0,/ct state established,related accept/{/ct state established,related accept/d}' "$Z/zones.nft" ;;
    *)             return 1 ;;
  esac
  on middle nft -f "$Z/zones.nft"
}
explain_zones() {
  case $1 in
    old-family)    say "The rules stand in a table for IPv4 only. Over IPv6, everybody still reaches everything." ;;
    second-card)   say "The file server has a second card in the zone of the things, and passes packets on." ;;
    no-scans)      say "The way from the printer to the file server is missing, so its scans do not arrive." ;;
    open-settings) say "Nothing protects the router itself. Its settings are open to every zone." ;;
    stale-exception) say "An exception 'until Friday' is still there: the shop may log in to the servers." ;;
    no-way-back)   say "The rule for answers is missing, so every conversation dies after the first packet." ;;
  esac
}
# way FROM ADDRESS PORT: can it be opened?
way()    { on "$1" timeout 2 bash -c "exec 3<> /dev/tcp/$2/$3" 2> /dev/null; }
noway()  { ! way "$@"; }
knows()  { [ "$(on "$1" dig +short +tries=1 +time=2 "$3.harbor.internal" "@$2")" = "$4" ]; }
check_zones() {
  works "the staff reaches its files"                              way pc 10.2.30.5 445
  works "and the printer"                                          way pc 10.2.50.9 9100
  works "customers reach the shop"                                 way outsider 10.2.40.10 443
  works "and the shop its database"                                way shop 10.2.30.6 5432
  works "the printer can file its scans"                           way printer 10.2.30.5 445
  works "the backup can fetch"                                     way vault 10.2.30.6 22
  works "the staff can look up a name"                             knows pc 10.2.30.5 shop 10.2.40.10
  works "a guest gets out to the internet"                         way guest 198.51.100.10 443
  works "and nowhere inside"                                       noway guest 10.2.30.5 445
  works "over IPv6, neither"                                       noway guest fd00:2:30::5 445
  works "the shop can't log in to the servers"                     noway shop 10.2.30.6 22
  works "the camera does not reach the database"                   noway camera 10.2.30.6 5432
  works "nor the files"                                            noway camera 10.2.30.5 445
  works "and no server has a second door in the zone of the things" noway camera 10.2.50.5 445
  works "a ping gets out over IPv6"                                on pc ping -6 -q -c 1 -W 2 2001:db8:99::10
  works "nobody can open anything at the backup, except the admin" noway pc 10.2.60.8 22
  works "a guest does not see the settings of the router"          noway guest 10.2.20.1 443
  works "the admin does"                                           way admin 10.2.99.1 443
}

# ---------------------------------------------------------------- incident
# The company of the scene 'zones', on the morning after a bad night. The logs
# of the last two weeks were written for this scene. The programs that run and
# the connections they have are real, and they only ever talk inside the lab.

I=$RUN/incident

incident_files() {
  rm -rf "$I"; mkdir -p "$I/logs" "$I/mine"
  cat > "$I/write_logs.py" <<'PY'
"""Two weeks in a small company, as its machines wrote them down. True time is
the router's. The shop's clock is 432 s slow, the one of the database 41 s fast."""
import datetime as dt
import random
import sys

OUT = sys.argv[1]
R = random.Random(15)
T = dt.datetime
PC, PC2, GUEST = "10.2.10.21", "10.2.10.22", "10.2.20.31"
SHARE, DB, SHOP, PRINTER, CAMERA, VAULT, ADMIN = "10.2.30.5", "10.2.30.6", "10.2.40.10", "10.2.50.9", "10.2.50.7", "10.2.60.8", "10.2.99.2"
STRANGER, UPDATES, SAFE = "198.51.100.66", "198.51.100.20", "198.51.100.40"
SITES = {"news.example": "192.0.2.10", "mail.example": "192.0.2.25", "maps.example": "192.0.2.31", "weather.example": "192.0.2.44",
         "bank.example": "192.0.2.52", "video.example": "192.0.2.67", "wiki.example": "192.0.2.80", "travel.example": "192.0.2.91"}
SLOW, FAST = dt.timedelta(seconds=-432), dt.timedelta(seconds=41)
flows, names, refused, web, shop_ssh, db_log, share_log = [], [], [], [], [], [], []


def sec(n): return dt.timedelta(seconds=n)
def flow(t, took, a, b, port, sent, got): flows.append((t, took, a, b, port, int(sent), int(got)))
def ask(t, who, name): names.append((t, who, name))
def no(t, a, b, port): refused.append((t, a, b, port))
def page(t, who, method, path, status, size): web.append((t + SLOW, who, method, path, status, size))


def customer(t, who=None):
    who = who or f"203.0.113.{R.choice([n for n in range(10, 250) if n not in (77, 91)])}"
    for i in range(R.randint(1, 5)):
        path = R.choice(["/", "/", f"/item/{R.randint(1, 60)}", f"/item/{R.randint(1, 60)}", "/search?q=lamp", "/basket"])
        size = R.randint(4000, 19000)
        page(t + sec(i * 9), who, "GET", path, 200, size)
    flow(t, 9 * i + R.randint(1, 6), who, SHOP, 443, R.randint(900, 4000), size * (i + 2))
    flow(t, 1, SHOP, DB, 5432, R.randint(400, 1500), R.randint(9000, 58000))
    db_log.append((t + FAST, "sql   ok      user=shop      from 10.2.40.10"))


day = T(2026, 12, 1)
while day < T(2026, 12, 15, 9):
    last = day.date() == dt.date(2026, 12, 15)
    until = T(2026, 12, 15, 8, 40) if last else day + sec(86400)
    works = day.weekday() < 5
    # The nights: the backup fetches, and brings a copy to a safe place outside.
    for n, m in enumerate((SHOP, DB, SHARE)):
        t = day + sec(3600 + n * 300)
        flow(t, R.randint(60, 150), VAULT, m, 22, R.randint(2, 4) * 10**5, R.randint(80, 110) * 10**(6 if m == SHARE else 5))
        if m == SHOP: shop_ssh.append((t + SLOW, "Accepted publickey for backup from 10.2.60.8"))
        if m == DB: db_log.append((t + FAST, "ssh   ok      user=backup    from 10.2.60.8"))
    ask(day + sec(12600), VAULT, "safe.example")
    flow(day + sec(12601), R.randint(600, 800), VAULT, SAFE, 443, R.randint(290, 320) * 10**6, R.randint(2, 3) * 10**5)
    # The shop looks for updates every six hours.
    for h in (0, 6, 12, 18):
        t = day + sec(h * 3600 + 1140)
        if t < until: ask(t, SHOP, "updates.shop-software.example"); flow(t, 2, SHOP, UPDATES, 443, 810, R.randint(2100, 2300))
    # The camera calls its maker, and may not.
    t = day + sec(17)
    while t < until:
        ask(t, CAMERA, "p2p.camera-maker.example"); no(t, CAMERA, "192.0.2.150", 8883); t += sec(1800)
    # Customers: many by day, few at night.
    for _ in range(140):
        t = day + sec(min(86000, max(0, R.gauss(15, 4.5) * 3600)))
        if t < until: customer(t)
    # The staff.
    for who in (PC, PC2):
        if not works: continue
        t = day + sec(8 * 3600 + R.randint(0, 900))
        first = t
        while t < min(until, day + sec(17.5 * 3600)):
            what = R.random()
            if what < .45:
                n = R.choice(list(SITES)); ask(t, who, n)
                flow(t, R.randint(2, 90), who, SITES[n], 443, R.randint(2, 30) * 1000, R.randint(40, 4000) * 1000)
            elif what < .85:
                k = R.randint(1, 4); flow(t, R.randint(3, 60), who, SHARE, 445, R.randint(2, 900) * 1000, R.randint(20, 5000) * 1000)
                share_log.append((t, f"open  user={'ben' if who == PC else 'mia'}  from {who}  files={k}"))
            elif what < .93: flow(t, 4, who, PRINTER, 9100, R.randint(100, 900) * 1000, 300)
            else:
                flow(t, 6, who, SHOP, 443, 2100, 61000); page(t, who, "GET", "/", 200, 15000)
            t += sec(R.randint(300, 1500))
        for h in (9, 13, 17):       # the system asks for updates
            t = day + sec(h * 3600 + R.randint(0, 2400))
            if t < until: ask(t, who, "updates.system.example"); flow(t, 3, who, "192.0.2.200", 443, 1900, R.randint(4, 40) * 1000)
    # Monday at ten the administration counts what there is.
    if day.weekday() == 0:
        t = day + sec(36000)
        for m in (SHARE, DB, SHOP, PRINTER, CAMERA, VAULT):
            for p in (22, 80, 443, 445, 5432, 9100):
                t += sec(1)
                if (m in (SHARE, DB, SHOP, VAULT)) and p == 22: flow(t, 1, ADMIN, m, 22, 400, 600)
                else: no(t, ADMIN, m, p)
    # The printer files its scans.
    if works:
        for h in (10, 15):
            t = day + sec(h * 3600 + R.randint(0, 3000))
            if t < until: flow(t, 5, PRINTER, SHARE, 445, R.randint(1, 6) * 10**6, 4000); share_log.append((t, f"open  user=scans  from {PRINTER}  files=1"))
    day += sec(86400)

# Monday 7 December: after the weekend, Mia has forgotten her password.
t = T(2026, 12, 7, 7, 58, 30)
for i in range(6): share_log.append((t + sec(i * 11), f"login failed  user=mia  from {PC2}"))
share_log.append((t + sec(78), f"login ok      user=mia  from {PC2}"))

# Thursday 10 December: the accident. Ben installs what came with the new printer.
t = T(2026, 12, 10, 9, 21, 8)
ask(t, PC, "www.printer-maker.example"); flow(t, 95, PC, "192.0.2.140", 443, 21000, 184300000)
t = T(2026, 12, 10, 9, 28, 40)
for a, b in (("10.2.30.", (5, 6)), ("10.2.40.", (10,)), ("10.2.60.", (8,)), ("10.2.99.", (2,)), ("10.2.50.", (7, 9))):
    for n in b:
        for p in (9100, 631, 515):
            t += sec(0.4)
            if (a + str(n), p) == (PRINTER, 9100): flow(t, 1, PC, PRINTER, 9100, 120, 90)
            else: no(t, PC, a + str(n), p)
t = T(2026, 12, 10, 9, 29, 2)
while t < T(2026, 12, 15, 8, 40):
    if t.weekday() < 5 and 8 <= t.hour < 17:
        code = "".join(R.choice("0123456789abcdef") for _ in range(24))
        ask(t, PC, f"{code}.status.printer-maker.example"); flow(t, 1, PC, "192.0.2.141", 443, R.randint(640, 660), 210)
    t += sec(300)

# Monday 14 December, in the afternoon: somebody tries all the doors of the shop.
t = T(2026, 12, 14, 14, 20, 11)
flow(t, 63, "203.0.113.77", SHOP, 443, 61000, 90000)
for i, p in enumerate("/admin /login.php /wp-login.php /backup.zip /.env /old/ /test/ /plugins/ /plugins/slider/ /plugins/gallery/ /plugins/gallery/readme.txt".split()):
    page(t + sec(i * 5), "203.0.113.77", "GET", p, 200 if "gallery" in p else 404, 1830 if "gallery" in p else 162)
# Tuesday 15 December, in the night: one of them opens.
t = T(2026, 12, 15, 2, 46, 51)
flow(t, 40, "203.0.113.77", SHOP, 443, 48200, 5100)
page(t, "203.0.113.77", "POST", "/plugins/gallery/upload.php", 200, 31)
page(t + sec(14), "203.0.113.77", "GET", "/media/thumb_0412.php", 200, 12)
def calls(who, t, until):
    ask(t, who, "cdn-status.example")
    while t < until:
        flow(t, 1, who, STRANGER, 443, 310, R.randint(170, 190))
        t += sec(60 + R.choice((0, 0, 0, 1)))
        if R.random() < .1: ask(t, who, "cdn-status.example")
calls(SHOP, T(2026, 12, 15, 2, 47, 40), T(2026, 12, 15, 8, 40))
t = T(2026, 12, 15, 3, 2, 5)
for m in (SHARE, DB, VAULT, PRINTER, ADMIN):
    for p in (22, 80, 443, 445, 3389): t += sec(1); no(t, SHOP, m, p)
t = T(2026, 12, 15, 3, 6, 12)
for i in range(31): db_log.append((t + sec(5 * i) + FAST, "sql   failed  user=postgres  from 10.2.40.10")); flow(t + sec(5 * i), 0, SHOP, DB, 5432, 240, 110)
t = T(2026, 12, 15, 3, 11, 20)
db_log.append((t + FAST, "sql   ok      user=shop      from 10.2.40.10")); flow(t, 74, SHOP, DB, 5432, 9100, 26300000)
flow(T(2026, 12, 15, 3, 19, 2), 51, SHOP, STRANGER, 443, 26410000, 41000)
t = T(2026, 12, 15, 3, 31, 40)
flow(t, 1, "203.0.113.77", SHOP, 443, 9100, 900); page(t, "203.0.113.77", "POST", "/media/thumb_0412.php", 200, 9)
# In the morning Mia opens the own shop, as every day.
t = T(2026, 12, 15, 8, 4, 10)
flow(t, 6, PC2, SHOP, 443, 2100, 64000); page(t, PC2, "GET", "/", 200, 15900)
calls(PC2, T(2026, 12, 15, 8, 5, 2), T(2026, 12, 15, 8, 40))
t = T(2026, 12, 15, 8, 20, 30)
flow(t, 660, PC2, SHARE, 445, 910000, 641000000)
share_log += [(t + sec(3 * i), f"open  user=mia  from {PC2}  files={R.randint(6, 11)}") for i in range(220)]

for name, rows, form in (
    ("router-flows", flows, lambda t, *r: "{} {:>4} {:<13} {:<14} {:>5} {:>10} {:>10}".format(t, *r)),
    ("router-dns", names, lambda t, who, n: f"{t} {who:<11} {n}"),
    ("router-refused", refused, lambda t, a, b, p: f"{t} {a:<11} {b:<12} {p}"),
    ("shop-web", web, lambda t, w, m, p, s, n: f'{w} [{t}] "{m} {p}" {s} {n}'),
    ("shop-ssh", shop_ssh, lambda t, x: f"{t} {x}"),
    ("db-logins", db_log, lambda t, x: f"{t} {x}"),
    ("share-files", share_log, lambda t, x: f"{t} {x}")):
    rows.sort(key=lambda r: r[0])
    with open(f"{OUT}/{name}.log", "w") as f:
        for t, *rest in rows: f.write(form(t.strftime("%Y-%m-%dT%H:%M:%S"), *rest) + "\n")
PY
  python3 "$I/write_logs.py" "$I/logs"
  cat > "$I/logs/README" <<'T'
router-flows    start, seconds, from, to, port, bytes sent, bytes received
router-dns      time, who asked, for which name
router-refused  time, from, to, port: what the wall between the zones refused
shop-web        who, time, what they asked for, status, bytes
shop-ssh, db-logins, share-files   who came in, and what they opened
T
  cat > "$I/list-of-ports.txt" <<'T'
admin
camera 80
db 22
db 5432
middle 22
middle 443
pc 5000
pc2 5000
printer 80
printer 9100
share 22
share 445
shop 22
shop 443
vault 22
T
  # The stand-in for a strange program: it says hello at regular times, and with
  # "send" it also sends zeros. It takes no orders from anybody.
  cat > "$I/strange.py" <<'PY'
import socket, sys, threading, time

to, every, door, send = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), "send" in sys.argv


def answer():
    s = socket.create_server(("", door))
    while True: s.accept()[0].close()

def sender():
    while True:
        try:
            with socket.create_connection((to, 443), 3) as s:
                while True: s.sendall(bytes(2000)); time.sleep(0.5)
        except OSError: time.sleep(2)

if door: threading.Thread(target=answer, daemon=True).start()
if send: threading.Thread(target=sender, daemon=True).start()
while True:
    try:
        with socket.create_connection((to, 443), 3) as s: s.sendall(b"hello\n"); s.recv(100)
    except OSError: pass
    time.sleep(every)
PY
  cat > "$I/swallow.py" <<'PY'
import socketserver


class Drain(socketserver.BaseRequestHandler):
    def handle(self):
        if self.request.recv(65536): self.request.sendall(b"ok\n")
        while self.request.recv(65536): pass

socketserver.ThreadingTCPServer.allow_reuse_address = socketserver.ThreadingTCPServer.daemon_threads = True
socketserver.ThreadingTCPServer(("", 8443), Drain).serve_forever()
PY
  cat > "$I/snapshot.sh" <<'S'
#!/bin/bash
# snapshot.sh: what does this machine look like right now? Changes nothing.
for what in "date -u" "ss -tunap" "ip -br address" "ip route" "ip neigh" \
            "nft list ruleset" "ps -eo lstart,user,pid,args" "last -n 20"; do
  echo "=== $what"
  $what 2>&1
done
S
  cat > "$I/pairs.sh" <<'S'
# which of our machines talk to whom? Without the desks and the guests.
awk '$3 ~ /^10/ && $3 !~ /^10.2.[12]0/ { print $3, "->", $4, $5 }' | sort -u
S
  cat > "$I/new-pairs.sh" <<'S'
# new-pairs.sh DAY: is there a pair on this day that has never been there before?
comm -13 <(awk -v day="$1" '$1 < day' logs/router-flows.log | bash pairs.sh) \
         <(grep "^$1" logs/router-flows.log | bash pairs.sh)
S
  cat > "$I/rhythm.sh" <<'S'
# rhythm.sh FROM TO: how many seconds lie between two calls, and how often?
awk -v from="$1" -v to="$2" '$3 == from && $4 == to {
  split($1, a, /[T:]/); t = a[2] * 3600 + a[3] * 60 + a[4]
  if (t > old && old) print t - old
  old = t }' logs/router-flows.log | sort -n | uniq -c | sort -rn | head -n 4
S
  cat > "$I/one-time.sh" <<'S'
# bring all clocks to the time of the router, and sort
while read -r who when what; do
  case $who in shop*) wrong=432 ;; db*) wrong=-41 ;; *) wrong=0 ;; esac
  right=$(($(date -u -d "$when" +%s) + wrong))
  echo "$(date -u -d "@$right" "+%d. %T")  $who  $what"
done | sort
S
  cat > "$RUN/bin/ports" <<'S'
#!/bin/bash
# ports: which machine of the company listens on which port? One line for each.
for m in admin camera db middle pc pc2 printer share shop vault; do
  found=$(ip netns exec $m ss -Hltn | awk '{ sub(".*:", "", $4); print $4 }' | sort -nu)
  [ -n "$found" ] || echo "$m"
  for p in $found; do echo "$m $p"; done
done
S
  chmod +x "$RUN/bin/ports"
}

extra_incident() {
  grep -qsx zones $RUN/extras || { extra zones > /dev/null; }
  zone_rules good
  # In this company, somebody once allowed the shop to fetch updates. From everywhere.
  sed -i '/"public" . "servers" . tcp . 5432/a\      "public" . "world"   . tcp . 443  comment "the shop looks for updates",\n      "backup" . "world"   . tcp . 443  comment "a copy to the safe place",' "$Z/zones.nft"
  on middle nft -f "$Z/zones.nft"
  incident_files
  ip -n outsider address add 198.51.100.66/24 dev eth0 2> /dev/null || true
  ip -n outsider address add 198.51.100.20/24 dev eth0 2> /dev/null || true
  on outsider setsid python3 "$I/swallow.py" < /dev/null > /dev/null 2>&1 &
  on outsider nft 'add table ip stranger; add chain ip stranger in { type nat hook prerouting priority dstnat; }; flush chain ip stranger in; add rule ip stranger in ip daddr 198.51.100.66 tcp dport 443 redirect to :8443'
  cp "$I/strange.py" "$I/thumb_cache"; cp "$I/strange.py" "$I/helper"
  on shop setsid python3 "$I/thumb_cache" 198.51.100.66 10 8022 < /dev/null > /dev/null 2>&1 &
  on pc2 setsid python3 "$I/helper" 198.51.100.66 10 0 send < /dev/null > /dev/null 2>&1 &
  sleep 1
  say "Tuesday, 15 December, 08:40. The company is the one of the scene 'zones', and something is wrong."
  say "The logs of the last two weeks are in $I/logs (read the README there)."
  say "Work on the machine of the administration: sudo ./netlab.sh shell admin, then: cd $I"
}

# Six mornings for practice. Each has an alarm, and what the machines wrote.
# shellcheck disable=SC2034
FAULTS_incident="unknown-counter sunday-files printer-login long-names new-door night-login"
fault_incident() {
  rm -rf "$I/morning"; mkdir -p "$I/morning"
  python3 - "$1" "$I/morning" <<'PY'
import datetime as dt
import random
import sys

which, out = sys.argv[1:]
R, T, S = random.Random(7), dt.datetime, lambda n: dt.timedelta(seconds=n)
def put(name, lines):
    with open(f"{out}/{name}", "w") as f: f.write("\n".join(lines) + "\n")
def at(t): return t.strftime("%Y-%m-%dT%H:%M:%S")
def flow(t, took, a, b, p, sent, got): return f"{at(t)} {took:>4} {a:<13} {b:<14} {p:>5} {sent:>10} {got:>10}"

if which == "unknown-counter":
    put("alarm.txt", ["Monday, 21 December, 10:06. The wall has refused 180 attempts within three minutes, all from",
                      "10.2.99.7. In the list of machines there is no 10.2.99.7."])
    rows, t = [], T(2026, 12, 21, 10, 0, 2)
    for m in ("10.2.30.5", "10.2.30.6", "10.2.40.10", "10.2.50.7", "10.2.50.9", "10.2.60.8"):
        for p in (2222, 23, 53, 80, 135, 139, 161, 443, 445, 515, 554, 631, 1433, 3306, 3389, 5432, 5900, 8000, 8080, 8443, 8883, 9090, 9100, 9200, 25, 21, 110, 143, 389, 636):
            rows.append(f"{at(t)} 10.2.99.7   {m:<12} {p}"); t += S(1)
    put("router-refused.log", rows)
    put("router-dns.log", [f"{at(T(2026, 12, 21, 9, 52, 40))} 10.2.99.7   updates.system.example", f"{at(T(2026, 12, 21, 9, 53, 11))} 10.2.99.7   packages.system.example"])
    put("switch.log", [f"{at(T(2026, 12, 21, 9, 51, 3))} floor: port 23 (server room, shelf 2) up, new address 02:00:0a:02:63:07"])
    put("calendar.txt", ["Mon 21 Dec  09:30-11:00  Ann: put up the new machine that counts our devices, first run at 10",
                         "Mon 21 Dec  14:00        everybody: Christmas coffee", "Tue 22 Dec  08:00        Ben: holiday until 4 January"])
elif which == "sunday-files":
    put("alarm.txt", ["Monday, 28 December, 08:10. The line to the internet was busy early on Sunday. The provider's",
                      "picture shows it between one and three o'clock."])
    rows = [flow(T(2026, 12, d, 3, 30, 1), R.randint(600, 800), "10.2.60.8", "198.51.100.40", 443, R.randint(290, 320) * 10**6, 230000) for d in range(21, 28)]
    rows += [flow(T(2026, 12, 27, 0, 41, 9), 1610, "10.2.10.21", "10.2.30.5", 445, 3100000, 4120000000), flow(T(2026, 12, 27, 1, 10, 22), 6050, "10.2.10.21", "192.0.2.166", 443, 4180000000, 390000)]
    put("router-flows.log", sorted(rows))
    put("router-dns.log", [f"{at(T(2026, 12, 27, 1, 10, 20))} 10.2.10.21  up.sendbox.example", f"{at(T(2026, 12, 27, 3, 30, 0))} 10.2.60.8   safe.example"])
    t = T(2026, 12, 27, 0, 41, 9); rows = [f"{at(T(2026, 12, 27, 0, 40, 51))} login ok      user=ben  from 10.2.10.21"]
    while t < T(2026, 12, 27, 1, 7): rows.append(f"{at(t)} open  user=ben  from 10.2.10.21  files={R.randint(30, 60)}"); t += S(7)
    put("share-files.log", rows)
    put("calendar.txt", ["Tue 22 Dec  08:00        Ben: holiday until 4 January (in the mountains, no telephone)", "Sun 27 Dec                -"])
elif which == "printer-login":
    put("alarm.txt", ["Monday, 14 December, 08:05. Since Friday there have been almost 4,000 failed logins at the file",
                      "server."])
    t, rows = T(2026, 12, 11, 10, 4, 50), []
    rows += [f"{at(t)} login ok      user=scans  from 10.2.50.9", f"{at(t + S(1))} open  user=scans  from 10.2.50.9  files=1"]
    t = T(2026, 12, 11, 16, 5, 12)
    while t < T(2026, 12, 14, 8, 5): rows.append(f"{at(t)} login failed  user=scans  from 10.2.50.9"); t += S(60)
    put("share-files.log", rows)
    put("router-refused.log", [f"{at(T(2026, 12, 11, 0, 0, 17) + S(1800 * i))} 10.2.50.7   192.0.2.150  8883" for i in range(160)])
    put("calendar.txt", ["Fri 11 Dec  16:00        Ann: new passwords for all accounts that belong to machines", "Mon 14 Dec  10:00        count devices"])
elif which == "long-names":
    put("alarm.txt", ["Wednesday, 16 December, 11:20. The name server has twice as much to do as usual. No flow record",
                      "looks unusual, and nothing was refused."])
    rows, t = [], T(2026, 12, 16, 11, 2, 0)
    while t < T(2026, 12, 16, 11, 19):
        rows.append(f"{at(t)} 10.2.10.22  {''.join(R.choice('abcdefghijklmnopqrstuvwxyz234567') for _ in range(52))}.{R.randint(1, 9)}.t.quick-notes.example")
        t += S(1)
        if R.random() < .03: rows.append(f"{at(t)} 10.2.10.{R.choice((21, 22))}  {R.choice(('news', 'mail', 'maps', 'wiki', 'bank'))}.example")
        if t.second == 40 and t.minute % 5 == 0: rows.append(f"{at(t)} 10.2.10.21  {''.join(R.choice('0123456789abcdef') for _ in range(24))}.status.printer-maker.example")
    put("router-dns.log", rows)
    put("router-flows.log", [flow(T(2026, 12, 16, 11, m, 40), 1, "10.2.10.21", "192.0.2.141", 443, 650, 210) for m in (5, 10, 15)] + [flow(T(2026, 12, 16, 11, 7, 12), 40, "10.2.10.22", "192.0.2.10", 443, 12000, 1900000)])
    put("calendar.txt", ["Wed 16 Dec  09:00-12:00  Mia: writes the offer for the harbour office"])
elif which == "new-door":
    put("alarm.txt", ["Thursday, 17 December, 07:30. In the comparison of the ports there is one new line:", "", "  > share 8000"])
    put("share-programs.txt", ["$ ss -ltnp | grep 8000", 'LISTEN 0 5 0.0.0.0:8000 0.0.0.0:* users:(("python3",pid=2214,fd=3))', "$ ps -o lstart,user,args -p 2214",
                               "                 STARTED USER     COMMAND", "Wed Dec 16 17:12:08 2026 ben      python3 -m http.server 8000 --directory /srv/plans"])
    put("share-logins.log", [f"{at(T(2026, 12, 16, 17, 10, 30))} ssh   ok      user=ben       from 10.2.99.2"])
    put("share-port-8000.log", ['10.2.30.6 [2026-12-16T17:14:02] "GET / HTTP/1.1" 200 412', '10.2.30.6 [2026-12-16T17:14:20] "GET /hall-3.pdf HTTP/1.1" 200 8120334'])
    put("router-refused.log", [f"{at(T(2026, 12, 16, 17, 13, 5))} 10.2.10.22  10.2.30.5    8000", f"{at(T(2026, 12, 16, 17, 13, 9))} 10.2.10.22  10.2.30.5    8000"])
    put("calendar.txt", ["Wed 16 Dec  17:00        Ben and Mia: get the plans of hall 3 to the printing house, today!!"])
elif which == "night-login":
    put("alarm.txt", ["Sunday, 20 December, 09:00. The weekly list of logins from outside. There was no alarm. You are",
                      "only reading it because it is your turn."])
    rows = []
    for d in range(14, 21):
        if d < 19: rows.append((T(2026, 12, d, 7, 40 + d % 7, 12), "ok      user=ann  from 192.0.2.77"))
    rows += [(T(2026, 12, 19, 21, 12, 40), "ok      user=ann  from 192.0.2.77"), (T(2026, 12, 20, 2, 58, 3), "failed  user=mia  from 203.0.113.91"), (T(2026, 12, 20, 2, 58, 31), "failed  user=ben  from 203.0.113.91"),
             (T(2026, 12, 20, 2, 59, 2), "ok      user=ann  from 203.0.113.91"), (T(2026, 12, 20, 6, 30, 55), "closed  user=ann  from 192.0.2.77"), (T(2026, 12, 20, 6, 41, 7), "closed  user=ann  from 203.0.113.91")]
    put("tunnel-logins.log", [f"{at(t)} vpn   {x}" for t, x in sorted(rows)])
    put("router-flows.log", [flow(T(2026, 12, 20, 0, 30, 0), 14, "10.2.99.21", "10.2.60.8", 22, 900, 31000), flow(T(2026, 12, 20, 3, 4, 40), 30, "10.2.99.22", "10.2.30.6", 22, 2100, 9000),
                             flow(T(2026, 12, 20, 3, 6, 2), 1980, "10.2.99.22", "10.2.60.8", 22, 88000, 41000)])
    put("calendar.txt", ["Sat 19 Dec  21:00-?      Ann: from home: move the backup to the new disk", "Sun 20 Dec                -"])
PY
  say "A new morning. Everything that you know is in $I/morning. Begin with alarm.txt"
}
explain_incident() {
  case $1 in
    unknown-counter) say "NOTHING BAD. Ann's new machine counts the devices, on time, from the server room. Put it on the list." ;;
    sunday-files)  say "BAD. Ben is in the mountains, and his computer has read 4 GB of files and sent them to a stranger." ;;
    printer-login) say "NOTHING BAD. The printer does not know its new password. Once a minute it tries the old one." ;;
    long-names)    say "BAD. Something on pc2 sends data out inside the names it asks for. No flow record shows that." ;;
    new-door)      say "NO ATTACK, BUT A HOLE. Ben gave out a folder for a moment, and forgot to stop the program." ;;
    night-login)   say "BAD. Ann was connected from home, and at the same time from somewhere else. That one went to the backup." ;;
  esac
}

check_incident() {
  local m p
  if [ -e $RUN/guard-fault ] && grep -q '^incident ' $RUN/guard-fault; then
    say "No test can do this for you. Write down your verdict and the line that decides it, and then: reveal"; exit 0
  fi
  works "the strange program on the shop no longer gets out"   noway shop 198.51.100.66 443
  works "nor the one on pc2"                                    noway pc2 198.51.100.66 443
  works "nor over IPv6"                                         noway shop 2001:db8:99::10 443
  works "the shop does not reach the database any more"         noway shop 10.2.30.6 5432
  works "pc2 does not reach the files"                          noway pc2 10.2.30.5 445
  works "nor its neighbour"                                     noway pc2 10.2.10.21 5000
  works "both programs still run, with all they know"           running_both
  works "the administration can still look at the shop"         way admin 10.2.40.10 22
  works "the others have their files"                           way pc 10.2.30.5 445
  works "and the internet"                                      way pc 198.51.100.10 443
  works "and the backup goes on"                                way vault 10.2.30.6 22
}
running_both() { pgrep -f "$I/thumb_cache" > /dev/null && pgrep -f "$I/helper" > /dev/null; }

# -------------------------------------------------------------------- twin
# Two access points with the same name in the air. One is ours. This scene has
# no faults to hide: it belongs to the page about Wi-Fi.

W=$RUN/twin

extra_twin() {
  local s
  for s in iw hostapd wpa_supplicant; do
    command -v $s > /dev/null || die "the scene 'twin' needs: apt install iw hostapd wpasupplicant"
  done
  machine ap sta van
  radios ap sta van
  mkdir -p "$W"
  printf '%s\n' interface=wlan0 ssid=Harbor hw_mode=g channel=6 wpa=2 wpa_key_mgmt=WPA-PSK rsn_pairwise=CCMP \
    "wpa_passphrase=nine fine ships" ctrl_interface=/run/hostapd-ap > "$W/ours.conf"
  printf '%s\n' interface=wlan0 ssid=Harbor hw_mode=g channel=11 > "$W/stranger.conf"
  on ap hostapd -B -f "$W/ours.log" -P "$W/ours.pid" "$W/ours.conf" > /dev/null || die "the access point did not start: see $W/ours.log"
  on van hostapd -B -f "$W/stranger.log" -P "$W/stranger.pid" "$W/stranger.conf" > /dev/null || die "the second access point did not start"
  ip -n sta link set wlan0 up
  echo "$(on ap cat /sys/class/net/wlan0/address) first floor" > "$W/ours.txt"
  say "Two access points with the name Harbor. One is ours (ap, password: nine fine ships). The other one"
  say "came with a van that is parked in front of the house. The laptop sta has not joined yet."
  say "The settings of ours, and the list of our access points, are in $W"
}

# --------------------------------------------------- manyhosts, sameaddress
extra_manyhosts() {
  on desk bash -c 'for i in $(seq 1 40); do ip link add link eth0 name vm$i type macvlan mode bridge; ip link set vm$i up; done'
  sleep 3
  # Each of them sends a small frame every two seconds, as real ones would.
  on desk setsid python3 -c '
import socket, time
wires = []
for i in range(1, 41):
    s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW); s.bind((f"vm{i}", 0)); wires.append(s)
while True:
    for s in wires:
        s.send(b"\xff" * 6 + s.getsockname()[4] + b"\x88\xb5" + b"hello from a virtual machine".ljust(46))
    time.sleep(2)' < /dev/null > /dev/null 2>&1 &
  say "Under the desk, somebody is trying out 40 virtual machines on their computer. Each of them has a"
  say "hardware address of its own, and all of them speak through one socket of sw1."
}
extra_sameaddress() {
  on desk ip link set eth0 address 02:00:00:00:10:20
  on desk setsid bash -c 'while ping -c 1 -W 0.1 192.168.10.1; sleep 0.2; do :; done' > /dev/null 2>&1 < /dev/null &
  on laptop setsid bash -c 'while ping -c 1 -W 1 192.168.10.1; sleep 4; do :; done' > /dev/null 2>&1 < /dev/null &
  say "The computer desk was set up from a copy of the laptop. The copy holds everything, the hardware"
  say "address too. Both of them are switched on now, and both of them talk."
}

# -------------------------------------------------------------- secondrouter
extra_secondrouter() {
  host r2 sw1 192.168.10.2/24 02:00:00:00:10:02
  on r2 sysctl -qw net.ipv4.ip_forward=1
  ip -n r2 link add store type dummy; ip -n r2 link set store up; ip -n r2 address add 10.77.0.1/24 dev store
  ip -n r2 route replace default via 192.168.10.1
  ip -n gw route add 10.77.0.0/24 via 192.168.10.2
  say "The office has a second router now, r2 (192.168.10.2). Behind it is the warehouse, 10.77.0.0/24."
  say "Only gw knows this. All other machines still send everything to gw."
}

# -------------------------------------------------------------------- oldtls
extra_oldtls() {
  local i old="--tls-max 1.0 --ciphers DEFAULT@SECLEVEL=0"
  sed -i "s|^http {|http {\n  ssl_protocols TLSv1 TLSv1.1 TLSv1.2 TLSv1.3; ssl_ciphers DEFAULT@SECLEVEL=0;\n  log_format visitors '\$remote_addr \$ssl_protocol \$http_user_agent';\n  access_log $RUN/visitors.log visitors;|" $RUN/nginx.conf
  service reload nginx; sleep 1
  for i in 1 2 3 4 5 6 7 8 9; do
    on laptop curl -4 -s -o /dev/null -A Firefox https://www.harbor.example/
    on desk curl -s -o /dev/null -A Chrome https://www.harbor.example/
    # shellcheck disable=SC2086
    [ $((i % 3)) != 0 ] || on files curl -4 -s -o /dev/null -A label-printer/1.4 $old https://www.harbor.example/
  done
  on dns curl -4 -s -o /dev/null -A shop-app/7 --tls-max 1.2 https://www.harbor.example/
  say "The web server was set up nine years ago, and nobody has changed its list of TLS versions since."
  say "It notes the version of every visitor in $RUN/visitors.log"
}

# -------------------------------------------------------------------- logins
extra_logins() {
  local d=$RUN/logins k m
  mkdir -p "$d/keys" "$d/made"
  python3 - "$d" << 'PY' || die "the scene 'logins' could not write its log"
"""Three weeks of the login log of a file server that can be reached from the internet."""
import random
import sys
from datetime import datetime, timedelta

rnd = random.Random(7)
lines = []


def add(t, text):
    lines.append((t, f"{t:%Y-%m-%dT%H:%M:%S} files sshd[{rnd.randint(1000, 60000)}]: {text}"))


start = datetime(2026, 12, 7)
names = ["root", "admin", "test", "ubuntu", "oracle", "postgres", "user", "git", "pi", "ftp"]
crowd = [f"198.51.100.{n}" for n in rnd.sample(range(2, 250), 60)]
for day in range(21):
    d = start + timedelta(days=day)
    # strangers who guess, all day long
    for _ in range(rnd.randint(380, 520)):
        t = d + timedelta(seconds=rnd.randint(0, 86399))
        n = rnd.choice(names)
        who = n if n == "root" else f"invalid user {n}"
        add(t, f"Failed password for {who} from {rnd.choice(crowd)} port {rnd.randint(30000, 60999)} ssh2")
    # people who work here
    if d.weekday() < 5:
        for name, src in (("tim", "192.168.10.20"), ("tim", "192.168.10.20"), ("ann", "192.168.10.30")):
            t = d + timedelta(hours=rnd.randint(7, 16), minutes=rnd.randint(0, 59), seconds=rnd.randint(0, 59))
            add(t, f"Accepted publickey for {name} from {src} port {rnd.randint(30000, 60999)} ssh2: ED25519 SHA256:@{name}@")
    # the nightly backup
    add(d + timedelta(hours=1, minutes=30, seconds=rnd.randint(0, 9)),
        f"Accepted publickey for backup from 192.168.20.7 port {rnd.randint(30000, 60999)} ssh2: ED25519 SHA256:@backup@")
    # a script that nobody remembers, since its key was taken away
    if day >= 5:
        for q in range(96):
            add(d + timedelta(minutes=15 * q, seconds=2),
                f"Connection closed by authenticating user scanner 192.168.10.40 port {rnd.randint(30000, 60999)} [preauth]")
# somebody who guesses slowly, one name, and comes in
t = datetime(2026, 12, 14, 0, 7)
for i in range(58):
    add(t, f"Failed password for ann from 203.0.113.{rnd.choice([71, 72, 77])} port {rnd.randint(30000, 60999)} ssh2")
    t += timedelta(minutes=rnd.randint(90, 160), seconds=rnd.randint(0, 59))
for t in (datetime(2026, 12, 19, 3, 12, 40), datetime(2026, 12, 19, 3, 31, 5), datetime(2026, 12, 23, 2, 48, 51)):
    add(t, f"Accepted password for ann from 203.0.113.77 port {rnd.randint(30000, 60999)} ssh2")
lines.sort()
open(sys.argv[1] + "/auth.log", "w").write("\n".join(x for _, x in lines) + "\n")
PY
  for k in tim ann backup ben build office; do
    case $k in
      build) ssh-keygen -q -t rsa -b 2048 -N '' -C root@build-2017 -f "$d/made/$k" ;;
      *) ssh-keygen -q -t ed25519 -N '' -C $k@laptop -f "$d/made/$k" ;;
    esac
    m=$(ssh-keygen -lf "$d/made/$k.pub" | awk '{ print $2 }')
    sed -i "s|SHA256:@$k@|$m|" "$d/auth.log"
    printf '%s %s\n' "$m" "$k" >> "$d/prints"
  done
  sed -i 's/@laptop$/@nas/' "$d/made/backup.pub"
  cat "$d/made/"{tim,ann,build}.pub > "$d/keys/files.root"
  { printf 'restrict,from="192.168.20.7",command="/usr/local/bin/backup-only" '; cat "$d/made/backup.pub"; } > "$d/keys/files.backup"
  cat "$d/made/"{tim,ben}.pub > "$d/keys/shop.root"
  cat "$d/made/"{office,backup}.pub > "$d/keys/db.root"
  { echo "$(awk '$2 == "tim" { print $1 }' "$d/prints") tim      works here"
    echo "$(awk '$2 == "ann" { print $1 }' "$d/prints") ann      works here"
    echo "$(awk '$2 == "ben" { print $1 }' "$d/prints") ben      left on 30 November"
    echo "$(awk '$2 == "backup" { print $1 }' "$d/prints") backup   the program on the NAS, 192.168.20.7"; } > "$d/owners.txt"
  rm -r "$d/made" "$d/prints"
  say "$d holds three weeks of the login log of 'files' (auth.log), the lists of keys"
  say "of three servers (keys), and what the office knows about their owners (owners.txt)."
}

# ----------------------------------------------------- safelogs, signedtime
# office_papers NAME...: an authority of the office, and a certificate for
# each of these machines, in $RUN/watch/tls.
office_papers() {
  local d=$RUN/watch/tls n
  mkdir -p "$d"; cd "$d" || die "no folder $d"
  [ -f ca.crt ] || openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 3650 -subj "/CN=Office CA" \
    -addext "keyUsage=critical,keyCertSign,cRLSign" -keyout ca.key -out ca.crt 2> /dev/null
  cat > sign.sh << 'S'
# sign.sh NAME DAYS: a key and a certificate for one machine of the office
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=$1" \
  -addext "subjectAltName=DNS:$1" -keyout "$1.key" -out "$1.csr" 2> /dev/null
openssl x509 -req -in "$1.csr" -CA ca.crt -CAkey ca.key -days "$2" -copy_extensions copy -out "$1.crt" 2> /dev/null
S
  for n in "$@"; do sh sign.sh "$n" 90; done
  cd - > /dev/null || true
}
on_watch() { grep -qsx watch $RUN/extras || { extra watch > /dev/null; }; }

extra_safelogs() {
  local w=$RUN/watch t=$RUN/watch/tls
  [ -f /usr/lib/"$(uname -m)"-linux-gnu/rsyslog/lmnsd_gtls.so ] || die "the scene 'safelogs' needs: apt install rsyslog-gnutls"
  on_watch
  office_papers files.harbor.internal laptop.harbor.internal
  mkdir -p "$w/safe" "$w/waiting"
  cat > "$w/collector.conf" << C
# On the collector: /etc/rsyslog.d/10-collector.conf
global(processInternalMessages="on"
       DefaultNetstreamDriver="gtls"
       DefaultNetstreamDriverCAFile="$t/ca.crt"
       DefaultNetstreamDriverCertFile="$t/files.harbor.internal.crt"
       DefaultNetstreamDriverKeyFile="$t/files.harbor.internal.key")
module(load="imtcp" StreamDriver.Mode="1" StreamDriver.AuthMode="x509/name"
       PermittedPeer=["laptop.harbor.internal"])
input(type="imtcp" port="6514")
template(name="PerSender" type="string" string="$w/safe/%fromhost-ip%.log")
template(name="Line" type="string" string="%timegenerated:::date-rfc3339% %syslogseverity-text% %syslogtag%%msg%\n")
if \$inputname == "imtcp" then action(type="omfile" dynaFile="PerSender" template="Line")
else action(type="omfile" file="$w/collector.log" template="Line")
C
  cat > "$w/sender.conf" << C
# On every sender: /etc/rsyslog.d/90-sender.conf
global(workDirectory="$w/waiting" processInternalMessages="on"
       DefaultNetstreamDriver="gtls"
       DefaultNetstreamDriverCAFile="$t/ca.crt"
       DefaultNetstreamDriverCertFile="$t/laptop.harbor.internal.crt"
       DefaultNetstreamDriverKeyFile="$t/laptop.harbor.internal.key")
module(load="imuxsock" SysSock.Use="off")
input(type="imuxsock" Socket="$w/log.socket")
template(name="Line" type="string" string="%timegenerated:::date-rfc3339% %syslogseverity-text% %syslogtag%%msg%\n")
# What this program says about itself stays here, in a file of its own.
if \$programname startswith "rsyslogd" then { action(type="omfile" file="$w/sender.log" template="Line") stop }
*.* action(type="omfile" file="$w/own.log" template="Line")
*.* action(type="omfwd" target="192.168.20.5" port="6514" protocol="tcp"
           StreamDriverMode="1" StreamDriverAuthMode="x509/name"
           StreamDriverPermittedPeers="files.harbor.internal"
           queue.type="LinkedList" queue.filename="unsent"
           queue.saveOnShutdown="on" action.resumeRetryCount="-1" action.resumeInterval="3")
C
  cat > "$w/again.sh" << C
# again.sh collector|sender: start this rsyslogd again, with its present settings
[ ! -s "$w/\$1.pid" ] || kill "\$(cat "$w/\$1.pid")"; sleep 1
$(free_of_apparmor)
\$free rsyslogd -f "$w/\$1.conf" -i "$w/\$1.pid" < /dev/null > /dev/null 2>&1
C
  unconfined files sh "$w/again.sh" collector
  unconfined laptop sh "$w/again.sh" sender
  say "files has a second collector now, on TCP port 6514, that wants to see a certificate. The laptop"
  say "keeps its log lines in $w/own.log and sends a copy to files, where they"
  say "arrive in $w/safe. Write a line with: logger -u $w/log.socket"
}

extra_signedtime() {
  local w=$RUN/watch t=$RUN/watch/tls
  on_watch
  office_papers files.harbor.internal
  mkdir -p "$w/nts" "$w/talk"; chmod 770 "$w/talk"
  cat > "$w/chrony-files.conf" << C
# On the office's own time server: /etc/chrony/chrony.conf
local stratum 3
allow 192.168.0.0/16
ntsservercert $t/files.harbor.internal.crt
ntsserverkey $t/files.harbor.internal.key
ntsdumpdir $w/nts
cmdport 0
bindcmdaddress /
pidfile $w/chronyd.pid
C
  cat > "$w/chrony-laptop.conf" << C
# On a computer of your own: /etc/chrony/chrony.conf
server files.harbor.internal iburst nts minpoll 1 maxpoll 2
server 192.0.2.53 iburst minpoll 1 maxpoll 2
ntstrustedcerts $t/ca.crt
bindcmdaddress 127.0.0.1
bindcmdaddress $w/talk/chronyd.sock
pidfile $w/chrony-laptop.pid
C
  service restart chronyd > /dev/null
  cat > "$w/ask-again.sh" << C
# ask-again.sh: start the laptop's chronyd again, with its present settings
[ ! -s "$w/chrony-laptop.pid" ] || kill "\$(cat "$w/chrony-laptop.pid")"; sleep 1
$(free_of_apparmor)
\$free chronyd -x -u root -L 0 -l "$w/laptop-time.log" -f "$w/chrony-laptop.conf" < /dev/null > /dev/null 2>&1
C
  unconfined laptop sh "$w/ask-again.sh"
  say "files gives out the time with a signature now (NTS), and the laptop asks it for that."
  say "Its settings are in $w/chrony-laptop.conf, its log is laptop-time.log beside it."
}

# --------------------------------------------------------- wayout, oldrules
extra_wayout() {
  local d=$RUN/wayout p
  mkdir -p "$d"
  for p in 25 8443; do on web setsid nc -lk $p < /dev/null > /dev/null 2>&1 & done
  cat > "$d/day.sh" << 'S'
# day.sh [sunday]: what this server does by itself in one day. Prints what failed.
try() { local what=$1; shift; timeout 4 "$@" > /dev/null 2>&1 || echo "failed: $what"; }
try "look up a name"        dig +tries=1 +time=2 web.harbor.example @192.168.20.1
try "fetch the updates"     curl -sS http://web.harbor.example/
try "the shop's statistics" nc -zw 2 192.0.2.80 8443
[ "$1" != sunday ] || try "mail the weekly report" nc -zw 2 192.0.2.80 25
S
  say "files does some things by itself, every day and every Sunday. You can let such a day pass with"
  say "sh $d/day.sh, or sh $d/day.sh sunday"
}
extra_oldrules() {
  local d=$RUN/oldrules i
  mkdir -p "$d"
  cat > "$d/files.nft" << 'N'
table inet door {
  chain in {
    type filter hook input priority 0; policy drop;
    ct state established,related counter accept comment "answers"
    iif "lo" accept comment "this machine itself"
    meta l4proto { icmp, ipv6-icmp } counter accept comment "tim: ping and errors"
    ip saddr 192.168.10.0/24 tcp dport { 22, 80, 445 } counter accept comment "tim: the office, always"
    ip saddr 192.168.10.30 tcp dport 445 counter accept comment "ann: scanner on desk, until 2027-06-30"
    ip saddr 192.0.2.53 tcp dport 873 counter accept comment "tim: move to the new server, until 2025-03-31"
    ip saddr 192.0.2.80 tcp dport 5432 counter accept
    ip saddr 192.0.2.80 tcp dport 8080 counter accept comment "ann: yearly accounts, every January"
    tcp dport 3389 counter accept comment "TEMPORARY!!!"
    counter drop comment "everything else"
  }
}
N
  on files nft -f "$d/files.nft"
  for i in 22 80 5432; do on files setsid nc -lk $i < /dev/null > /dev/null 2>&1 & done
  sleep 0.5
  for i in 1 2 3 4 5; do
    on laptop nc -zw 1 192.168.20.5 22 2> /dev/null; on desk nc -zw 1 192.168.20.5 80 2> /dev/null
    on laptop ping -c 1 -W 1 192.168.20.5 > /dev/null
  done
  say "files has a list of rules that has grown for years. It is in $d/files.nft, and it"
  say "is loaded. The office has worked with it for a while, so its counters have counted."
}

# ------------------------------------------------------------------- lostkey
extra_lostkey() {
  local d=$RUN/lostkey n i key who from
  command -v wg-quick > /dev/null || die "the extra 'lostkey' needs: apt install wireguard-tools"
  mkdir -p "$d"
  (umask 077; for n in vpn ann-laptop ann-phone ben-laptop tim-laptop; do wg genkey > "$d/$n.key"; wg pubkey < "$d/$n.key" > "$d/$n.pub"; done
   { echo "[Interface]"; echo "PrivateKey = $(cat "$d/vpn.key")"; echo "Address = 10.9.0.1/24"; echo "ListenPort = 51820"
     i=2; for n in ann-laptop ann-phone ben-laptop tim-laptop; do
       echo; echo "[Peer]"; echo "# $n"; echo "PublicKey = $(cat "$d/$n.pub")"; echo "AllowedIPs = 10.9.0.$i/32"; i=$((i+1)); done; } > "$d/wg0.conf")
  : > "$d/names.txt"
  for n in ann-laptop ann-phone ben-laptop tim-laptop; do echo "$(cat "$d/$n.pub") $n" >> "$d/names.txt"; done
  on web wg-quick up "$d/wg0.conf" > /dev/null 2>&1
  i=2
  for who in ann-laptop:laptop ann-phone:phone ben-laptop:desk tim-laptop:dns; do
    n=${who%:*}; from=${who#*:}
    ip -n "$from" link add wg0 type wireguard
    on "$from" wg set wg0 private-key "$d/$n.key" peer "$(cat "$d/vpn.pub")" endpoint 192.0.2.80:51820 allowed-ips 10.9.0.0/24 persistent-keepalive 5
    ip -n "$from" addr add "10.9.0.$i/24" dev wg0; i=$((i+1))
    [ "$n" = ann-phone ] || ip -n "$from" link set wg0 up
  done
  cat > "$d/copy.sh" << S
# copy.sh: somebody has copied the key file from Ben's laptop, and uses it on another machine (isp1)
ip link add wg0 type wireguard 2> /dev/null || exit 0
wg set wg0 private-key $d/ben-laptop.key peer $(cat "$d/vpn.pub") endpoint 192.0.2.80:51820 allowed-ips 10.9.0.0/24 persistent-keepalive 5
ip addr add 10.9.0.4/24 dev wg0; ip link set wg0 up
S
  sleep 1
  say "web is the VPN machine of a small company now. Four devices have a key for it: Ann's laptop, Ann's"
  say "phone, Ben's laptop (desk) and Tim's laptop (dns). Its settings are in $d/wg0.conf,"
  say "and names.txt beside it says whose key is whose."
}

# --------------------------------------------------------------------- badge
extra_badge() {
  local d=$RUN/cloud
  grep -qsx cloud $RUN/extras || { extra cloud > /dev/null; }
  printf '# old: a call without a token gets the badge, too. required: it gets 401\ntokens = optional\n' > "$d/badge.conf"
  cat > "$d/badge.py" << 'P'
# badge.py: the address 169.254.169.254, at which a rented machine asks the
# provider about itself. Here it knows one thing: the machine's badge.
import http.server, json, secrets, sys, time

folder = sys.argv[1]
tokens = {}
ROLE = "/latest/meta-data/iam/security-credentials/"


class Badge(http.server.BaseHTTPRequestHandler):
    def reply(self, status, text=""):
        with open(folder + "/badge.log", "a") as log:
            how = "token" if self.headers.get("X-aws-ec2-metadata-token") or self.command == "PUT" else "NO-TOKEN"
            log.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} {self.client_address[0]} {self.command} {self.path} {status} {how}\n")
        self.send_response(status)
        self.send_header("Content-Length", str(len(text)))
        self.end_headers()
        self.wfile.write(text.encode())

    def do_PUT(self):
        life = self.headers.get("X-aws-ec2-metadata-token-ttl-seconds", "")
        if self.path != "/latest/api/token" or not life.isdigit() or "X-Forwarded-For" in self.headers:
            return self.reply(400)
        token = secrets.token_urlsafe(12)
        tokens[token] = (self.client_address[0], time.time() + int(life))
        self.reply(200, token)

    def do_GET(self):
        owner, end = tokens.get(self.headers.get("X-aws-ec2-metadata-token", ""), ("", 0))
        good = owner == self.client_address[0] and end > time.time()
        if not good and "required" in open(folder + "/badge.conf").read().split("tokens")[-1]:
            return self.reply(401, "401 - Unauthorized\n")
        if self.path == ROLE:
            return self.reply(200, "shop-files\n")
        if self.path == ROLE + "shop-files":
            until = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 6 * 3600))
            return self.reply(200, json.dumps({"AccessKeyId": "EXAMPLE-KEY", "SecretAccessKey": "EXAMPLE-SECRET", "Expiration": until}) + "\n")
        self.reply(404, "404 - Not Found\n")

    def log_message(self, *_):
        pass


http.server.ThreadingHTTPServer(("169.254.169.254", 80), Badge).serve_forever()
P
  cat > "$d/preview.py" << 'P'
# preview.py: a partner sends the address of a picture, and the shop fetches it
# to show a small copy. It fetches whatever it is told. That is its mistake.
import http.server, urllib.parse, urllib.request


class Preview(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        url = urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query).get("url", [""])[0]
        try:
            with urllib.request.urlopen(url, timeout=2) as answer:
                status, body = 200, answer.read(100_000)
        except (OSError, ValueError) as error:
            status, body = 502, f"no picture: {error}\n".encode()
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", 8001), Preview).serve_forever()
P
  cat > "$d/nightly.sh" << 'S'
# nightly.sh: send the copy of the night to the store. The store wants to see a badge.
badge=http://169.254.169.254/latest/meta-data/iam/security-credentials/shop-files
answer=$(curl -sS -m 3 "$badge")
case $answer in
  *AccessKeyId*) echo "the copy has been sent" ;;
  *) echo "NO COPY TONIGHT: ${answer:-no answer}" ;;
esac
S
  ip -n vpc address add 169.254.169.254/32 dev gate
  on vpc setsid python3 "$d/badge.py" "$d" < /dev/null >> "$d/badge-errors.log" 2>&1 &
  chmod a+rX "$d" "$d/preview.py"
  on front setsid setpriv --reuid www-data --regid www-data --clear-groups python3 "$d/preview.py" < /dev/null > /dev/null 2>&1 &
  sed -i 's|^    location / {|    location /preview { proxy_pass http://127.0.0.1:8001; }\n&|' "$d/front.conf"
  service reload front > /dev/null
  sleep 1
  on app sh "$d/nightly.sh" > /dev/null
  on laptop curl -s -o /dev/null "http://192.0.2.90/preview?url=http://192.0.2.80/"
  on dns curl -s -o /dev/null "http://192.0.2.90/preview?url=http://10.50.2.20/"
  on dns curl -s -o /dev/null "http://192.0.2.90/preview?url=http://169.254.169.254/latest/meta-data/iam/security-credentials/"
  on dns curl -s -o /dev/null "http://192.0.2.90/preview?url=http://169.254.169.254/latest/meta-data/iam/security-credentials/shop-files"
  say "The machines of the small cloud can ask the provider for their badge now, at 169.254.169.254."
  say "front has a new page, /preview, which fetches pictures for partners. app sends a copy every night"
  say "(run app sh $d/nightly.sh). The provider's log is $d/badge.log,"
  say "its setting is in badge.conf beside it."
}

# --------------------------------------------------------------- thirdrouter
extra_thirdrouter() {
  grep -qsx pair $RUN/extras || { extra pair > /dev/null; sleep 5; }
  local d=$RUN/pair
  host spare swin 172.16.1.9/24 02:00:00:00:21:09
  sed 's/priority .*/priority 250/' $d/router1.conf | sed -n '1,/^}/p' | sed 's/interface lan/interface eth0/' > $d/spare.conf
  on spare setsid keepalived -n -l -f "$d/spare.conf" --pid "$d/spare.pid" --vrrp_pid "$d/spare.vrrp" < /dev/null > "$d/spare.log" 2>&1 &
  sleep 2
  say "The street with the two routers. Somebody has found an old router in the cellar, spare"
  say "(172.16.1.9), and has plugged it in beside pc to have a look at it. The cable to it is the port"
  say "spare of the switch swin."
}

# ---------------------------------------------------------------- suspicion
# Four mornings on which somebody says "attack". For the case files.
P=$RUN/suspicion

extra_suspicion() {
  local h
  command -v conntrack > /dev/null || die "the scene 'suspicion' needs: apt install conntrack"
  mkdir -p "$P/files/cache" "$P/gw"
  grep -qsx signed $RUN/extras || extra signed > /dev/null
  signed_all; service restart named; guard_service restart resolver
  for h in 66 70; do
    host out$h sw3 192.0.2.$h/24 02:00:00:00:02:$h
    ip -n out$h route add default via 192.0.2.1
  done
  suspicion_files
  # The laptop learns its way for IPv6 from the router, as most computers do.
  on laptop sysctl -qw net.ipv6.conf.eth0.accept_ra=1
  ip -n laptop -6 route del default 2> /dev/null || true
  service restart dnsmasq > /dev/null 2>&1 || true
  on gw sysctl -qw net.netfilter.nf_conntrack_acct=1 net.netfilter.nf_conntrack_events=1
  on out66 setsid python3 "$P/listen.py" 443 5 < /dev/null > /dev/null 2>&1 &
  on out70 setsid python3 "$P/listen.py" 873 86400 < /dev/null > /dev/null 2>&1 &
  on gw setsid conntrack -E -e NEW,DESTROY -p tcp -o timestamp < /dev/null > "$P/gw/calls.log" 2> /dev/null &
  on files setsid sh "$P/files/updates.sh" < /dev/null > /dev/null 2>&1 &
  for h in laptop desk; do
    on $h setsid bash "$P/people.sh" < /dev/null > /dev/null 2>&1 &
  done
  say "An ordinary morning in the office. The folder $P holds:"
  say "  notes.txt   what the company knows about its own calls to the outside"
  say "  files/      on the server files: its timetable (cron) and its programs"
  say "  gw/         on the router: talk.sh (who called whom?) and when.sh (at what times did files call?)"
  say "The router has begun to write down every call. Give it a minute, then look at an"
  say "ordinary morning. After that: break suspicion"
}
suspicion_files() {
  cat > "$P/listen.py" << 'Y'
# listen.py PORT SECONDS: takes whatever comes, and hangs up after some seconds
import socketserver, sys, time
class Take(socketserver.BaseRequestHandler):
    def handle(self):
        end = time.time() + float(sys.argv[2])
        self.request.settimeout(float(sys.argv[2]))
        try:
            while time.time() < end and self.request.recv(65536):
                pass
        except OSError:
            pass
class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True
Server(("0.0.0.0", int(sys.argv[1])), Take).serve_forever()
Y
  printf 'while true; do curl -4 -s -o /dev/null http://192.0.2.80/; sleep $((RANDOM %% 13 + 2)); done\n' > "$P/people.sh"
  printf 'while true; do curl -4 -s -o /dev/null http://192.0.2.80/; sleep 20; done\n' > "$P/files/updates.sh"
  cat > "$P/files/backup.py" << 'Y'
# backup.py: the big copy of all files, to our second place
import os, socket, time
line = socket.create_connection(("192.0.2.70", 873))
while True:
    line.sendall(os.urandom(100_000))
    time.sleep(0.05)
Y
  cat > "$P/files/cron.sh" << S
# cron.sh: plays the part of the program cron: starts the last line of the timetable, as its user
cd $P/files && set -f && set -- \$(tail -n 1 cron)
user=\$6; shift 6
setpriv --reuid "\$user" --regid "\$user" --clear-groups "\$@"
exit
S
  suspicion_plan "$(date -d tomorrow +%a)" 2 00
  cat > "$P/gw/talk.sh" << 'S'
# talk.sh: who has called whom outside since the counting began, how often, and how much was sent?
# calls.log holds a line NEW for each call, and a line DESTROY with its size once it is forgotten.
# The calls that the router still remembers come from its list, conntrack -L.
{ cat calls.log; conntrack -L -p tcp 2> /dev/null | sed 's/^/LIST /'; } | grep 'src=192.168' | awk '
  { from = to = port = ""; bytes = 0
    for (i = 1; i <= NF; i++) { split($i, a, "=")
      if (a[1] == "src" && from == "") from = a[2]
      if (a[1] == "dst" && to == "") to = a[2]
      if (a[1] == "dport" && port == "") port = a[2]
      if (a[1] == "bytes" && !bytes) bytes = a[2] }
    if (to ~ /^192.168/) next
    k = from " " to " " port
    if (/NEW/) n[k]++; else sum[k] += bytes }
  END { for (k in n) printf "%s %d %.1f\n", k, n[k], sum[k] / 1000 }' | sort -k5 -rn | (echo "from to port calls kB-sent"; cat) | column -t
S
  cat > "$P/gw/when.sh" << 'S'
# when.sh: the times at which the last calls of files to the outside began
from='src=192.168.20.5 dst='
for to in $(grep NEW calls.log | grep -o "$from[0-9.]*" | cut -d= -f3 | grep -v '^192.168' | sort -u); do
  printf '%s  ' "$to"
  grep NEW calls.log | grep "$from$to " | tail -n 6 | sed 's/^\[\([0-9]*\).*/\1/' | while read -r t; do printf '%s ' "$(date -d "@$t" +%T)"; done
  echo
done
S
  cat > "$P/files/programs.sh" << 'S'
# programs.sh: watches for twelve seconds which programs of this machine hold a call to the outside
for i in $(seq 12); do
  ss -Htnp | grep -v '127.0.0' | while read -r _ _ _ _ peer rest; do
    pid=$(echo "$rest" | grep -o 'pid=[0-9]*' | head -n 1 | cut -d= -f2)
    [ -n "$pid" ] && set -- $(ps -o user=,ppid=,args= -p "$pid") && [ $# -gt 2 ] || continue
    user=$1; parent=$2; shift 2
    echo "to $peer, user $user, program: $*, started by: $(ps -o args= -p "$parent")"
  done
  sleep 1
done | sort -u | grep . || echo "no call seen in these twelve seconds"
S
  chmod -R a+rX "$P"
}
# suspicion_plan DAY HOUR MINUTE: the timetable of files, and what the company knows. The big copy is
# not due today, except in the case in which it runs: there it begins now.
suspicion_plan() {
  cat > "$P/files/cron" << C
# min hour day month weekday  user    command
0     3    *   *     *        root    logrotate /etc/logrotate.conf
$(printf '%-5s %-4s' "$((10#$3))" "$2") *   *     $1      backup  python3 $P/files/backup.py
C
  { say "Calls to the outside. Whoever starts something new writes it here. (Last entry: Tim, November)"
    printf '%-7s  %-10s  %-4s  %-21s  %s\n' \
      who    calls      port when                  "what for" \
      people "the world" any "in the daytime"      "their work" \
      files  192.0.2.80 80   "every 20 seconds"    "asks for updates" \
      files  192.0.2.70 873  "$(date -d "$1" +%A), from $(printf '%02d' "$2"):$3" "the big copy of all files, 9 to 12 hours. Ask Tim, 555-0142"
  } > "$P/notes.txt"
}
FAULTS_suspicion="false-router broken-signature calls-home own-job"
fault_suspicion() {
  local i
  # Whatever the reader has tried before, a morning begins from the same state.
  on files pkill -f "$P/files/[bcf]" || true
  rm -f "$P/files/cache/fontd"
  suspicion_plan "$(date -d tomorrow +%a)" 2 00
  if ip netns list | grep -qw box; then
    ip netns pids box | xargs -r kill; ip netns del box; ip -n sw1 link del box 2> /dev/null || true
    ip -n laptop -6 route flush default; service restart dnsmasq > /dev/null 2>&1 || true
  fi
  signed_all; service restart named; guard_service restart resolver
  case $1 in
    false-router)     extra_box > /dev/null
                      for i in $(seq 40); do ip -n laptop -6 route show default | grep -q 1077 && break; sleep 0.5; done ;;
    broken-signature) fault_signed expired-signature ;;
    calls-home)       printf 'while true; do (echo ready; sleep 5) | nc -q 0 192.0.2.66 443; sleep 5; done\n' > "$P/files/cache/fontd"
                      chown www-data: "$P/files/cache/fontd"; touch -d '03:12' "$P/files/cache/fontd"
                      on files setsid setpriv --reuid www-data --regid www-data --clear-groups sh "$P/files/cache/fontd" < /dev/null > /dev/null 2>&1 & ;;
    own-job)          suspicion_plan "$(date +%a)" "$(date +%-H)" "$(date +%M)"
                      on files setsid sh "$P/files/cron.sh" < /dev/null > /dev/null 2>&1 & ;;
    *)                return 1 ;;
  esac
}
explain_suspicion() {
  case $1 in
    false-router)     say "The small box 'box' on switch sw1 says that it is a router, and laptop believes it for IPv6." ;;
    broken-signature) say "The signatures of harbor.example ended on 1 December. Whoever checks them gets no address." ;;
    calls-home)       say "A program on files, $P/files/cache/fontd, calls the stranger 192.0.2.66 every ten seconds." ;;
    own-job)          say "Nothing is broken. It is the company's own big copy, every $(date +%A), to 192.0.2.70." ;;
  esac
}
check_suspicion() {
  works "laptop reaches the shop over IPv6"               on laptop curl -6 -s -m 4 -o /dev/null http://[2001:db8:80::80]/
  works "the office resolver knows www.harbor.example"    gives laptop www.harbor.example A 192.0.2.80
  works "files doesn't call 192.0.2.66 any more"          quiet_stranger
  works "files still gets its updates"                    on files curl -4 -s -m 4 -o /dev/null http://192.0.2.80/
  if grep -qs 'own-job' $RUN/guard-fault; then
    works "and the big copy to 192.0.2.70 is still running" sh -c "ip netns exec files ss -Htn dst 192.0.2.70 | grep -q ESTAB"
  fi
}
quiet_stranger() {
  local a b
  a=$(on out66 sh -c 'grep "^Tcp:" /proc/net/snmp | tail -n 1 | cut -d" " -f7'); sleep 11
  b=$(on out66 sh -c 'grep "^Tcp:" /proc/net/snmp | tail -n 1 | cut -d" " -f7'); [ "$a" = "$b" ]
}

# --------------------------------------------------------- box, guestrouter
# Two uninvited guests for the pages about IPv6 and OSPF. Neither means any
# harm, and neither has faults to hide.

extra_box() {
  command -v dnsmasq > /dev/null || die "the scene 'box' needs: apt install dnsmasq-base"
  mkdir -p $RUN/box
  host box sw1 192.168.10.77/24 02:00:00:00:10:77
  ip -n box address add 2001:db8:bad::1/64 dev eth0
  on box sysctl -qw net.ipv6.conf.all.forwarding=1
  on box dnsmasq --conf-file=/dev/null --port=0 --interface=eth0 --bind-interfaces --enable-ra \
    --dhcp-range=2001:db8:bad::,ra-only,64,1h --ra-param=eth0,high,10,1800 --pid-file=$RUN/box/pid --log-facility=$RUN/box/log
  sleep 2
  say "Somebody has brought a small box from home and plugged it into a socket of the office. Its lamp"
  say "is green, and they are happy with it. What does the rest of the office say?"
}

extra_guestrouter() {
  grep -qsx ospf $RUN/extras || { extra ospf > /dev/null; }
  # Somebody has switched the silence off on the port to the staff, for a test.
  local d=$RUN/frr/h1
  mkdir -p "$d"; on h1 sysctl -qw net.ipv4.ip_forward=1
  printf 'hostname h1\nlog file %s/zebra.log\n' "$d" > "$d/zebra.conf"
  printf 'hostname h1\nlog file %s/ospfd.log\n' "$d" > "$d/ospfd.conf"
  printf 'service integrated-vtysh-config\n' > "$d/vtysh.conf"
  chown frr:frr "$d"
  ip -n h1 link add test type dummy; ip -n h1 link set test up; ip -n h1 address add 10.10.4.1/25 dev test
  printf 'interface eth0\n ip ospf network point-to-point\n ip ospf hello-interval 1\n ip ospf dead-interval 4\nrouter ospf\n ospf router-id 9.9.9.9\n network 10.10.0.0/16 area 0\n' >> $RUN/frr/h1/ospfd.conf
  on r1 $RUN/bin/vtysh -c "conf t" -c "interface lan" -c "no ip ospf passive" -c "ip ospf network point-to-point" -c "ip ospf hello-interval 1" -c "ip ospf dead-interval 4" > /dev/null
  route_with ospfd h1
  say "The ring of the page about OSPF. In the office behind r1, somebody is trying out a router of their"
  say "own, on h1, for a course. They have copied the settings from a book."
}

# ---------------------------------------------------------------- the doors
# What netlab.sh calls.

guard_extra() { "extra_$1"; }
guard_break() { # SCENE [FAULT]
  local list="FAULTS_$1" f
  [ -n "${!list:-}" ] || die "the scene '$1' has no faults to hide"
  grep -qsx "$1" $RUN/extras || { extra "$1" > /dev/null; }
  # One that has not been there yet, as long as there is one.
  f=${2:-$(printf '%s\n' ${!list} | grep -vxFf <(cat "$RUN/seen-$1" 2> /dev/null || true) | shuf -n 1 || true)}
  [ -n "$f" ] || { rm -f "$RUN/seen-$1"; f=$(printf '%s\n' ${!list} | shuf -n 1); }
  printf '%s\n' ${!list} | grep -qx "$f" || die "the scene '$1' has no fault called '$f'. It has: ${!list}"
  "fault_$1" "$f" || die "the fault could not be made"
  printf '%s %s\n' "$1" "$f" > $RUN/guard-fault; say "$f" >> "$RUN/seen-$1"
  if [ "$1" = incident ]; then say "When you have decided: reveal"
  elif [ -n "${2:-}" ]; then "explain_$1" "$f"
  else say "Something in the scene '$1' is broken. When you think it is repaired: check $1. When you give up: reveal"; fi
}
guard_faults() { local e l; for e in $GUARD_EXTRAS; do l="FAULTS_$e"; [ -z "${!l:-}" ] || say "$e: ${!l}"; done; }
guard_reveal() {
  local s f; read -r s f < $RUN/guard-fault; "explain_$s" "$f"
  # A morning is over when you know its end. There is nothing to repair.
  [ "$s" != incident ] || rm -f $RUN/guard-fault
}
guard_check() {
  BAD=0
  grep -qsx "$1" $RUN/extras || die "build it first: extra $1"
  declare -F "check_$1" > /dev/null || die "the scene '$1' has no test of its own"
  "check_$1"
  [ "$BAD" = 0 ] || { say "$BAD fail."; return 1; }
  if [ -e $RUN/guard-fault ] && [ "$(cut -d' ' -f1 $RUN/guard-fault)" = "$1" ]; then
    say "Everything works, so the fault is repaired. It was:"; guard_reveal; rm -f $RUN/guard-fault
  else say "Everything works."; fi
}
