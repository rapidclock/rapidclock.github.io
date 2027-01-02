---
title: "Too many guests"
kind: playbook
description: The site is slow because too much is being asked of it. Find out what is full and who fills it, tell a sale from a wild program and an attack, and set limits that spare the good guests.
level: Advanced
time: 110 min
prereqs:
  - /networking/machines/load-balancers/
  - /networking/services/http/
next:
  - /networking/machines/tunnels-and-vpns/
  - /networking/diagnosis/slow/
---

## The situation

Friday, five past eight in the evening. The shop needs nine seconds for a page, and every third page does not come at all. Nothing has been changed. The servers run, the certificates are good, the database is up. There is simply too much of everything.

Somebody in the group chat writes: "We are being attacked!" Somebody else has already found the button with which you can block whole countries. And the marketing department wonders why nobody answers their message. At eight o'clock they were on television.

**A sale, a broken program, a search engine and an attack look the same from the outside.** The site is slow. What helps against one of them does harm with the others. Whoever locks out the visitors of the television programme has done the attacker's work, only without an attacker.

So this page has two questions, in this order: **What is full?** And: **Who fills it?** After that, you build the limits that a shop should have before Friday evening.

## The way through

### The scene

You need [the lab](/networking/foundations/the-lab/) with its second file, `netguard.sh`:

```bash
curl -O https://rapidclock.github.io/assets/labs/netguard.sh
sudo ./netlab.sh extra crowd
```

The shop now has two parts, as most have. `door` is an nginx on `web` (192.0.2.80, port 8080). It gives out the pictures by itself, and passes everything else on to `store`, the program of the shop. `store` has **four workers**. A page keeps a worker busy for 80 milliseconds, a search for 800. A bit of arithmetic, before you start anything: four workers and 80 ms each, that makes **50 pages in a second**. Or five searches.

`crowd` is a network full of visitors. The command `visit` lets some of them come, and then says how they got on. They only ever go to the shop of the lab.

Open a shell on `web` and go to `/run/netlab/crowd`. There are the settings (`door.conf`) and the log (`door.log`).

### Step 1: Know a quiet day

```text
crowd$ visit customers
who         asked   good  refused  failed    middle   slowest
customers      74     74        0       0    0.15 s    0.88 s
web$ curl -s http://10.30.0.10:9000/status
{"workers": 4, "busy": 0, "waiting": 0, "done": 31}
```

(The visitors stay for eight seconds, and only pages are counted, no pictures. `refused` means that the shop has said "not now", with the status 429 or 503. `failed` means that no page came at all: no place at the door, an error, or nothing after twelve seconds, when the visitor gives up.) Half of the pages took less than 0.15 seconds. The slowest one is a search. And while they are there, nobody waits for a worker.

**Write down such numbers on a quiet day**: pages in a second, the middle time, how many workers are busy. On Friday evening you will need something to compare with. Without it, "300 requests in a second" is just a number.

### Step 2: What is full?

Now somebody else comes, whom you don't know yet:

```text
crowd$ visit customers partner
who         asked   good  refused  failed    middle   slowest
customers      58     58        0       0    0.91 s    1.65 s
partner       297    297        0       0    0.85 s    1.23 s
```

Every page takes six times as long, but no page fails. *While* this is going on, ask what is full. There are only four things, and each has its own sign:

| What is full | The sign | How you see it |
| --- | --- | --- |
| **the line** | `ping` to the server is slow and loses packets, in SSH the letters appear late too | the counters of the router, [monitoring](/networking/services/monitoring/) |
| **the places at the door** | new visitors don't get in, while the workers have nothing to do | the number of connections (`ss`), the error log of the web server |
| **the workers** | all get in, and all wait | the time in the log, the status page of the program |
| **the database**, or something else behind it | the workers are busy, but the processor has nothing to do | the log of the slow queries |

Go from the outside to the inside, and stop at the first thing that is full. Here, `ping` is good and nobody is turned away. Then the workers:

```text
web$ curl -s http://10.30.0.10:9000/status
{"workers": 4, "busy": 4, "waiting": 26, "done": 200}
web$ tail -n 3 door.log
198.51.100.140 2026-12-29T01:07:12+00:00 200 1.047 1.047 "/api/stock" "PartnerSync/1.4"
198.51.100.140 2026-12-29T01:07:12+00:00 200 1.047 1.047 "/api/stock" "PartnerSync/1.4"
198.51.100.140 2026-12-29T01:07:12+00:00 200 1.031 1.032 "/api/stock" "PartnerSync/1.4"
```

All four are busy, and over twenty questions wait in the queue. The log of the door says the same. The two numbers after the status are the whole time and the time that the *program* needed. They are equal, so nothing got stuck at the door. **The workers are full.**

And a thought on the size of the queue: 26 are waiting. In these eight seconds the shop has made 355 pages, so 44 in a second. Then each question waits for 26 / 44, about 0.6 seconds, before it is its turn. (The log says one second. The status page shows only one moment, and a queue goes up and down.) You can calculate this for every queue: **length divided by speed is the waiting time.** It is rough, but it tells you whether you are talking about a second or about ten minutes.

### Step 3: Who fills it?

Count the log three times: by address, by page, and by program. That takes one minute, and nearly always answers the question.

But count only what belongs to *now*. In the lab, from now on empty the log before each visit, with `: > door.log` (and then let the guests come once more, because an empty log has nothing to count). Otherwise you count the guests of the last round too, and blame the wrong one. On a real server you never empty the log. There you take only the last minutes, for example everything since 20:05:

```bash
awk '$2 >= "2026-12-29T20:05"' door.log > now.log
```

(This works because the times have the form year, month, day, hour. In this order, "later" is the same as "larger".) Then:

```text
web$ awk '{ print $1 }' door.log | sort | uniq -c | sort -rn | head -n 3
    297 198.51.100.140
      8 198.51.100.165
      6 198.51.100.179
web$ awk '{ print $6 }' door.log | tr -d '"0-9' | sort | uniq -c | sort -rn | head -n 4
    297 /api/stock
     58 /pictures/boat.jpg
     51 /item/
      3 /search?q=rope
web$ awk -F'"' '{ print $4 }' door.log | sort | uniq -c | sort -rn | head -n 3
    297 PartnerSync/1.4
    116 Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Firefox/140.0
```

One address, one page, one program with a name. This is the software of a partner, which asks for the stock. It should do so once in five minutes. Since the last update it asks again as soon as it has an answer. Nobody means any harm. A phone call helps, and until then a limit.

Now the other guests. Look at each one with the same two questions.

**The television programme:**

```text
crowd$ visit customers sale
who         asked   good  refused  failed    middle   slowest
customers      51     40        0      11    2.33 s    3.40 s
sale          405    366        0      39    2.21 s    3.16 s
web$ curl -s http://10.30.0.10:9000/status
{"workers": 4, "busy": 4, "waiting": 84, "done": 559}
web$ awk '{ print $1 }' door.log | sort | uniq -c | sort -rn | head -n 3
     12 198.51.100.160
     11 198.51.100.178
     11 198.51.100.166
web$ awk '{ print $6 }' door.log | tr -d '"0-9' | sort | uniq -c | sort -rn | head -n 4
    395 /item/
     42 /pictures/boat.jpg
      5 /search?q=lamp
      3 /search?q=boat
```

Many addresses, and each has asked only a few times. They open different pages, and nobody stands out. Those are people. (In real life they also load the pictures and come from the link in the advert. You see that in the *referrer*, which the log should contain.)

**The search engine:**

```text
crowd$ visit customers robot
who         asked   good  refused  failed    middle   slowest
customers      69     69        0       0    0.38 s    1.19 s
robot         263    263        0       0    0.36 s    0.53 s
web$ awk '{ print $1 }' door.log | sort | uniq -c | sort -rn | head -n 3
    263 198.51.100.150
     10 198.51.100.177
      8 198.51.100.178
web$ awk '{ print $6 }' door.log | tr -d '"0-9' | sort | uniq -c | sort -rn | head -n 4
    263 /item/?all=
     69 /pictures/boat.jpg
     63 /item/
      3 /search?q=boat
```

One address, but each page only once, one after the other. It says who it is, in its name: `FriendlyBot/2.0 (+https://bot.example/about)`. Anybody can give themselves this name. So check it: ask DNS for the name of the address, and then for the address of this name. Both have to fit. [Google describes this](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) for its own robot.

**And this:**

```text
crowd$ visit customers searchers
who         asked   good  refused  failed    middle   slowest
customers      42     24        0      18    2.60 s    8.97 s
searchers     136     60        0      76    5.40 s    9.99 s
web$ curl -s http://10.30.0.10:9000/status
{"workers": 4, "busy": 4, "waiting": 58, "done": 21}
web$ awk '{ print $1 }' door.log | sort | uniq -c | sort -rn | head -n 3
      7 198.51.100.172
      7 198.51.100.168
      6 198.51.100.179
web$ awk '{ print $6 }' door.log | tr -d '"0-9' | sort | uniq -c | sort -rn | head -n 4
    130 /search?q=
     36 /pictures/boat.jpg
     33 /item/
      2 /search?q=lamp
```

Many addresses, each asks seldom, and **all want the same thing: the dearest page of the shop**, with a different word each time. 17 searches in a second are enough. That is less than the television programme, and it does much more damage. Nobody opens a page before or after it. People don't behave like this. Here somebody has looked for the place where it hurts most.

Put side by side:

| | Addresses | What do they ask for? | What else do you see? |
| --- | --- | --- | --- |
| **A sale** | many | everything, mixed | pictures too, a common link, it began with an event |
| **A broken program** | one or a few | always the same page | a name, a rhythm without a pause, it began with an update |
| **A search engine** | a few | every page once | a name that can be checked, obeys `robots.txt` |
| **An attack** | often many | the dearest page, or nonsense | no pictures, no path through the site, every request is a little different |

The most important question is not in the table: **What has happened today?** Ask in the house, before you lock anything.

### Step 4: The guests who never finish their sentence

One more, and this time the workers have nothing to do:

```text
crowd$ visit customers phones 14
who         asked   good  refused  failed    middle   slowest
customers     120     39        0      81    0.24 s    1.38 s
phones        597      0        0     597         -         -
web$ ss -Htn state established '( sport = :8080 )' | wc -l
182
web$ curl -s http://10.30.0.10:9000/status
{"workers": 4, "busy": 1, "waiting": 0, "done": 528}
web$ tail -n 2 door-error.log
2026/12/29 01:07:46 [alert] 63051#63051: 200 worker_connections are not enough
2026/12/29 01:07:46 [alert] 63051#63051: 200 worker_connections are not enough
```

More than half of the customers don't get in, and in the shop one worker of four is busy! 250 phones with bad reception are at the door. Their question comes letter by letter. The door listens to each one patiently. In our settings it has 200 places, and it waits up to a minute for a question (this is nginx's default). So all places are taken by people who have not even finished their question.

In the log, all of these have no page, only a `-`. **Many connections, few requests, bored workers**: this is the sign. Sometimes it is a train full of commuters with a poor signal. Sometimes somebody does it on purpose, because it costs them next to nothing. The repair is the same, and it comes in step 8.

### Step 5: A limit for each caller

Now build. A **rate limit** says how many requests somebody may send in a certain time. The first one is for one single address: **ten requests in a second**, and a small reserve, because a browser fetches a page and its pictures all at once. In `door.conf`, inside `http { }`:

```nginx
limit_req_zone $binary_remote_addr zone=caller:10m rate=10r/s;
limit_req_status 429;
```

And inside `server { }`:

```nginx
limit_req zone=caller burst=20 nodelay;
```

`burst=20` is the reserve: 20 requests may come early. `nodelay` means that they are served at once and don't have to queue. What goes beyond is refused, with status [429](/networking/tools/curl/), "too many requests". Without the second line, nginx would say 503, and everybody would look for a broken server.

Then prove both halves, the refusal and the good service:

```text
$ sudo ./netlab.sh reload door
crowd$ visit customers partner
who         asked   good  refused  failed    middle   slowest
customers      63     63        0       0    0.44 s    1.48 s
partner       725     99      626       0    0.45 s    0.85 s
```

The partner gets its ten in a second and no more, all the rest were refused, and the customers have their fast pages back. **A refusal costs the door almost nothing.** That is the whole trick: say no early, and at the cheapest place.

A well-made program that gets a 429 waits. You should tell it how long, with the header `Retry-After`. For this, the refusal gets a small page of its own, also inside `server { }`:

```nginx
error_page 429 = @slower;
location @slower {
  add_header Retry-After 5 always;
  return 429 "Too many requests. Please wait 5 seconds.\n";
}
```

```text
crowd$ curl -s -o /dev/null -D - "http://192.0.2.80:8080/pictures/boat.jpg?[1-60]" | grep -m 1 -A 6 " 429 "
HTTP/1.1 429 Too Many Requests
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 29 Dec 2026 13:34:13 GMT
Content-Type: image/jpeg
Content-Length: 42
Connection: keep-alive
Retry-After: 5
```

(60 requests, one after the other, much faster than ten in a second. The first twenty or so use up the reserve, and then comes the first refusal. `-o /dev/null` throws the pages away, `-D -` shows the head of each answer, and `grep` keeps the first one with 429.) Google's robot, too, [slows down at 429 and 503](https://developers.google.com/crawling/docs/crawlers-fetchers/reduce-crawl-rate). Never answer a search engine with 403 or 404 in such an hour. It takes these seriously, and removes your pages from the search.

### Step 6: The trap: one address is not one person

The customers are happy. And a large customer calls: "Since this afternoon, every fifth page fails for us."

```text
web$ : > door.log
crowd$ visit customers office partner
who         asked   good  refused  failed    middle   slowest
customers      59     59        0       0    0.66 s    1.89 s
office         69     56       13       0    0.67 s    1.91 s
partner       657    100      557       0    0.56 s    1.24 s
web$ awk '$3 == 429 { print $1 }' door.log | sort | uniq -c
    557 198.51.100.140
     39 198.51.100.200
```

25 people sit in this office, and they all come from **one address**, because of the [address translation](/networking/ip/nat/). Together they ask for more than ten things in a second. For the limit, they are one very hungry guest. This does not only happen with offices. Mobile networks, universities and hotels put hundreds or thousands of people behind one address.

This is the most frequent damage done by such limits, and you don't see it in your own statistics. The site is fast, after all. So the first rule: **after each new limit, look at who was refused.** One line does it, the last one above. And let your [monitoring](/networking/services/monitoring/) do it as well. The number to watch is not "how many requests were refused" (one wild program makes thousands), but **how many different addresses**:

```bash
awk '$3 == 429 || $3 == 503 { print $1 }' now.log | sort -u | wc -l
```

If it is usually 2 and today it is 60, your limit is hitting people.

**Why ten? And how much does the office need?** Don't guess, count. For each address, find its busiest second in the log of a normal week:

```text
web$ awk '{ print $1, $2 }' door.log | sort | uniq -c | sort -rn | awk '!seen[$2]++' | head -n 4
     93 198.51.100.140 2026-12-29T13:05:54+00:00
     23 198.51.100.200 2026-12-29T13:05:59+00:00
      2 198.51.100.179 2026-12-29T13:06:01+00:00
      2 198.51.100.178 2026-12-29T13:06:01+00:00
```

(The first part counts each address in each second. The second part keeps only the highest number for each address.) The usual customers need two in their busiest second. (A page and its picture.) So a limit of ten leaves them a lot of room, and it stops a program that wants ninety. The office needs 23. In general: take the busiest second of normal guests, and allow about three times as much. For a small number, such as the 2 here, it may be five times. Then look at the few that are above it, one by one: who is this?

What helps, the best first:

- Count something other than the address, where you can: the user who is logged in, or the key of the partner.
- Limit only what is dear, and leave the rest alone (next step).
- Give known large addresses a limit of their own.

The last one is quickly done. The office needs 23. Three times as much would be 69, and we take 60. `geo` knows the list, and two `map` lines decide which limit counts. An empty key means "not counted":

```nginx
geo $office { default 0; 198.51.100.200 1; }
map $office $single { 0 $binary_remote_addr; 1 ""; }
map $office $many   { 1 $binary_remote_addr; 0 ""; }
limit_req_zone $single zone=single:10m rate=10r/s;
limit_req_zone $many   zone=many:1m    rate=60r/s;
limit_req_status 429;
```

```nginx
limit_req zone=single burst=20 nodelay;
limit_req zone=many   burst=60 nodelay;
```

```text
$ sudo ./netlab.sh reload door
crowd$ visit customers office partner
who         asked   good  refused  failed    middle   slowest
customers      59     59        0       0    0.58 s    1.59 s
office         76     76        0       0    0.58 s    1.44 s
partner       648    100      548       0    0.57 s    1.21 s
web$ cat door.conf
# The web server of the shop. It stands between the visitors and the program.
user root;
worker_processes 1;
pid /run/netlab/crowd/door.pid;
error_log /run/netlab/crowd/door-error.log warn;
events { worker_connections 200; }
http {
  client_body_temp_path /run/netlab/crowd/tmp; proxy_temp_path /run/netlab/crowd/tmp; fastcgi_temp_pat …
  log_format door '$remote_addr $time_iso8601 $status $request_time $upstream_response_time "$request_ …
  access_log /run/netlab/crowd/door.log door;
  geo $office { default 0; 198.51.100.200 1; }
  map $office $single { 0 $binary_remote_addr; 1 ""; }
  map $office $many   { 1 $binary_remote_addr; 0 ""; }
  limit_req_zone $single zone=single:10m rate=10r/s;
  limit_req_zone $many   zone=many:1m    rate=60r/s;
  limit_req_status 429;

  server {
    listen 8080; listen [::]:8080;
    limit_req zone=single burst=20 nodelay;
    limit_req zone=many   burst=60 nodelay;
    error_page 429 = @slower;
    location @slower { add_header Retry-After 5 always; return 429 "Too many requests. Please wait 5 s …
    location /pictures/ { root /run/netlab/crowd/www; }
    location /          { proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
  }
}
```

All three get what they should. (If you are not sure where each line belongs: the whole file stands at the end of step 10.) You will have noticed that the zones have new names. There is a reason for that. If you give an existing zone a new key, this happens:

```text
$ sudo ./netlab.sh reload door
web$ grep emerg door-error.log | tail -n 1
2026/12/29 01:05:38 [emerg] 61813#61813: limit_req "single" uses the "$binary_remote_addr" key while p …
```

`reload` says nothing, the check of the settings says nothing, and the door **goes on with the old settings**. Only the error log tells you. So after every reload: one look at the error log, and a test which shows that the new thing is really there.

**And over IPv6?** There, "one address" means even less. Every computer has several, and [each house gets a whole network](/networking/ip/ipv6-in-practice/), with more addresses than anybody can count. Whoever wants to can take a new one for each question. So with IPv6 you don't count the address, but its first half, the `/64`. One more `map` does it, and the zone gets this key (and a new name, as you have just learned):

```nginx
map $binary_remote_addr $who { default $binary_remote_addr; "~(?s)^(.{8}).{8}\z" $1; }
map $office $single { 0 $who; 1 ""; }
limit_req_zone $single zone=per_house:10m rate=10r/s;
```

And inside `server { }`, the line that uses the zone needs the new name, too. If you forget it, this time `reload` itself says `zero size shared memory zone "single"`, and the old settings stay:

```nginx
limit_req zone=per_house burst=20 nodelay;
```

`$binary_remote_addr` is the address as bare bytes. IPv4 has 4 of them, IPv6 has 16. The pattern fits only when there are exactly 16, and it takes the first 8, which are the network of the house. An IPv4 address stays as it is. The proof: the laptop gives itself five more addresses in its network, and asks twelve times from each. First with the old limit, for each address:

```text
laptop$ for n in 1 2 3 4 5; do ip address add 2001:db8:10::5$n/64 dev eth0 nodad; done
laptop$ for n in 1 2 3 4 5; do curl -s --parallel -o /dev/null -w "%{http_code}\n" --interface 2001:db8:10::5$n "http://web.harbor.example:8080/pictures/boat.jpg?[1-12]" & done | sort | uniq -c
     60 200
```

60 answers. No single address has gone beyond its reserve of 20. And now with the new key:

```text
$ sudo ./netlab.sh reload door
laptop$ for n in 1 2 3 4 5; do curl -s --parallel -o /dev/null -w "%{http_code}\n" --interface 2001:db8:10::5$n "http://web.harbor.example:8080/pictures/boat.jpg?[1-12]" & done | sort | uniq -c
     23 200
     37 429
```

Five addresses, one counter. (Some providers give one house 256 such networks, a `/56`. If somebody uses many of them, count only the first 7 bytes: `^(.{7}).{9}\z`.)

### Step 7: A limit for what is dear, and a memory for what is wanted

Against the searchers, a limit for each address is no use. Each one asks only once in six seconds. So turn it round: not "how much may one *caller* have", but **"how much of the shop may the *search* have"**. Two of the four workers, never more. (You need this even against one single caller. Ten requests in a second are allowed, and the shop can do only five *searches* in a second. So one person, well inside the limit, could fill all the workers.)

```nginx
limit_conn_zone $server_name zone=search:1m;
limit_conn_status 503;
```

```nginx
location /search { limit_conn search 2; proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
```

(Why 503 here, and 429 before? 429 means "*you* ask too often". 503 means "*we* can't at the moment". The customer who wants to search has done nothing wrong. `$server_name` is the same for everybody, so there is one single counter. For this, the `server` block needs a name: `server_name shop;`.)

```text
$ sudo ./netlab.sh reload door
crowd$ visit customers searchers
who         asked   good  refused  failed    middle   slowest
customers      68     63        5       0    0.15 s    0.87 s
searchers     312     31      281       0    0.87 s    0.91 s
```

Compare it with step 3. The middle time was 2.6 seconds, and now it is 0.15. Five customers were refused. They had searched for something, and the two places were taken. **The search is broken, the shop lives.** People can look at things and buy them. On a ship, this is what the walls between the chambers are for: one fills up, and the ship still floats.

Now the television programme. These are guests that you *want*. So don't refuse them, but do less work for each. 150 people are looking at the same thirty pages. The door can remember a page for five seconds:

```nginx
proxy_cache_path /run/netlab/crowd/cache keys_zone=pages:1m;
proxy_cache_use_stale updating;
```

```nginx
location /item/ { proxy_cache pages; proxy_cache_valid 200 5s; proxy_cache_lock on;
                  proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
```

The search gets a memory too, inside its `location`. People often search for the same words, and a result may be a minute old:

```nginx
proxy_cache pages; proxy_cache_valid 200 60s; proxy_cache_lock on;
```

```text
$ sudo ./netlab.sh reload door
crowd$ visit customers sale
who         asked   good  refused  failed    middle   slowest
customers      67     66        1       0    0.30 s    1.10 s
sale          646    644        2       0    0.30 s    1.13 s
```

Before, it was more than two seconds, and every fifth page of the customers was lost. Now it is 0.3 seconds, for more guests. With five seconds of memory, each of the thirty pages is made at most six times in half a minute, no matter whether ten people want it or ten thousand. Two lines see to that. `proxy_cache_lock` is for a page that is not in the memory yet: one goes to fetch it, and the others wait for this one. `proxy_cache_use_stale updating` is for the moment in which a page has just grown old. Again only one goes to fetch it, and the others get the old page once more. (Don't leave it out. The lock alone does nothing for a page that has grown old: everybody who wants it at this moment goes to the shop.)

**Never do this with pages that belong to one person**: the basket, the account, everything after a login. Otherwise the next one sees the basket of the one before. Set it only for paths of which you know that they are the same for all.

### Step 8: Don't wait for ever

For the phones, the door needs less patience and more places:

```nginx
client_header_timeout 5s;
client_body_timeout 5s;
```

And at the top, in `events { }`, `worker_connections 1000;`.

```text
crowd$ visit customers phones 14
who         asked   good  refused  failed    middle   slowest
customers     116    116        0       0    0.17 s    0.89 s
phones        628      0        0     628         -         -
web$ awk '$3 == 408' door.log | tail -n 2
198.51.100.178 2026-12-29T01:09:30+00:00 408 4.197 - "-" "-"
198.51.100.179 2026-12-29T01:09:30+00:00 408 4.206 - "-" "-"
```

Whoever has not said after five seconds what they want is sent away with 408, "you took too long". The customers get in again. A place that is waiting costs little memory, so there may be many. It is only bad when they are all taken and never become free.

Somebody with really bad reception will need a second attempt now. That is the price, so don't set it to one second. And give uploads of large files their own, longer limit.

### Step 9: What a filter for requests can do

Many companies buy a *web application firewall*, **WAF** for short. It stands before the server like our door, reads every request, and compares it with a long list of bad patterns, as [the sensor](/networking/services/a-sensor-on-the-wire/) does. But it can also refuse.

**It is good for** buying time. On Tuesday a hole in your shop software becomes known, on Thursday you can install the new version, and in between the filter refuses the requests that use the hole. It also keeps out the robots that ask every server in the world for the same twenty files.

**It is not good for** what looks normal. Each single search in step 3 was a perfectly good search. No pattern fits it. And a filter can't know that this customer may not see that invoice. Only your program knows that.

**It does harm** when somebody switches it on and leaves. It refuses the customer who writes a letter with the word "select" in it. So start it like every limit: first let it only write down what it *would* refuse, read this for two weeks, and only then let it refuse.

### Step 10: When the line itself is full

Everything so far happens on your own machine. If the *line* is full, none of it helps, because the packets have already used up the line when you throw them away. You can recognise it by the first row of the table in step 2: `ping` is slow, and so is everything else that uses the same line.

It does not need a giant for this. According to [Cloudflare's count for the third quarter of 2026](https://blog.cloudflare.com/ddos-threat-report-2026-q3/), 98 % of the attacks on lines that they saw stayed below 1 Gbit/s, and 96 % were over in less than ten minutes. But most servers have a line of just this size. And you will not finish anything in ten minutes that isn't prepared.

There is only one thing that helps: somebody with a much wider line, in front of you. This is either your own provider, who throws away the flood before it gets to you, or a company through which all your visitors go. In the lab this is `shield`. At work you would now change the name of the shop in DNS, so that it leads there. In the lab, the visitors read the address from a file. The shield passes everything on:

```text
crowd$ cd /run/netlab/crowd; echo 192.0.2.60:80 > address; cat address
192.0.2.60:80
crowd$ visit customers office
who         asked   good  refused  failed    middle   slowest
customers      74     24       50       0    0.10 s    0.19 s
office         92     45       47       0    0.12 s    0.21 s
```

Oh. Everybody is refused! Look into the log:

```text
web$ tail -n 2 door.log
192.0.2.60 2026-12-29T01:05:06+00:00 200 0.000 - "/item/15" "Mozilla/5.0 (X11; Linux x86_64; rv:140.0) …
192.0.2.60 2026-12-29T01:05:06+00:00 429 0.000 - "/pictures/boat.jpg" "Mozilla/5.0 (X11; Linux x86_64; …
```

All of them now have the address of the shield. Your limit for "one caller" counts the whole world as one. You know this fault from [load balancers](/networking/machines/load-balancers/), and it comes back every time somebody puts something in front. The shield writes the real address into a header, and the door has to believe it. **But only the shield:**

```nginx
set_real_ip_from 192.0.2.60;
real_ip_header X-Real-IP;
```

```text
$ sudo ./netlab.sh reload door
crowd$ visit customers office
who         asked   good  refused  failed    middle   slowest
customers      77     77        0       0    0.08 s    0.30 s
office         92     92        0       0    0.08 s    0.26 s
web$ tail -n 2 door.log
198.51.100.178 2026-12-29T01:05:20+00:00 200 0.000 - "/pictures/boat.jpg" "Mozilla/5.0 (X11; Linux x86 …
198.51.100.200 2026-12-29T01:05:20+00:00 200 0.093 0.093 "/item/27" "Mozilla/5.0 (X11; Linux x86_64; r …
```

If you believed this header from everybody, any caller could give themselves a new address with each request, and no limit would ever count.

**And now the step that is most often forgotten.** The shield stands in front. But who says that everybody goes through it?

```text
crowd$ curl -s http://192.0.2.80:8080/item/1
<h1>/item/1</h1>
```

This is the server's old address. It is in old DNS records, in the head of every e-mail that the server sends, and in public lists. Whoever knows it goes around the shield, and pays no attention to all your protection. So the door must accept only the shield. It is tempting to write one line, "port 8080, and the sender is not the shield: refuse", with `ip saddr != 192.0.2.60`. Try it from another machine, over both families:

```text
laptop$ curl -4 -sS http://web.harbor.example:8080/item/1; curl -6 -sS http://web.harbor.example:8080/item/1
curl: (7) Failed to connect to web.harbor.example port 8080 after 281 ms: Couldn't connect to server
<h1>/item/1</h1>
```

`ip saddr` speaks only of IPv4. The rule never looks at a packet of IPv6, and lets it through. So turn it round: first allow the one, then refuse *everything* else on this port. This is the file `wall.nft`:

```text
table inet door {
  chain input {
    type filter hook input priority filter; policy accept;
    ip saddr 192.0.2.60 tcp dport 8080 accept
    tcp dport 8080 counter reject with tcp reset
  }
}
```

```text
web$ nft -f wall.nft
crowd$ curl -sS http://192.0.2.80:8080/item/1; curl -s http://192.0.2.60/item/1
curl: (7) Failed to connect to 192.0.2.80 port 8080 after 32 ms: Couldn't connect to server
<h1>/item/1</h1>
laptop$ curl -6 -sS http://web.harbor.example:8080/item/1
curl: (7) Failed to connect to web.harbor.example port 8080 after 68 ms: Couldn't connect to server
```

Straight to the door: refused, over IPv4 and over IPv6. Through the shield: good. Now both halves are proven. At work, the shield has many addresses, and the provider publishes the list. It changes from time to time, so fetch it with a program and not by hand. And if the old address was known, ask for a new one.

Here is the whole door, with everything from steps 5 to 10. (Long lines are cut at the "…". You have seen them all, or they stay as they were.)

```nginx
# The web server of the shop. It stands between the visitors and the program.
user root;
worker_processes 1;
pid /run/netlab/crowd/door.pid;
error_log /run/netlab/crowd/door-error.log warn;
events { worker_connections 1000; }
http {
  client_body_temp_path /run/netlab/crowd/tmp; proxy_temp_path /run/netlab/crowd/tmp; fastcgi_temp_pat …
  log_format door '$remote_addr $time_iso8601 $status $request_time $upstream_response_time "$request_ …
  access_log /run/netlab/crowd/door.log door;
  set_real_ip_from 192.0.2.60;
  real_ip_header X-Real-IP;
  client_header_timeout 5s;
  client_body_timeout 5s;
  limit_conn_zone $server_name zone=search:1m;
  limit_conn_status 503;
  proxy_cache_path /run/netlab/crowd/cache keys_zone=pages:1m;
  proxy_cache_use_stale updating;
  geo $office { default 0; 198.51.100.200 1; }
  map $binary_remote_addr $who { default $binary_remote_addr; "~(?s)^(.{8}).{8}\z" $1; }
  map $office $single { 0 $who; 1 ""; }
  map $office $many   { 1 $binary_remote_addr; 0 ""; }
  limit_req_zone $single zone=per_house:10m rate=10r/s;
  limit_req_zone $many   zone=many:1m    rate=60r/s;
  limit_req_status 429;

  server {
    listen 8080; listen [::]:8080;
    server_name shop;
    limit_req zone=per_house burst=20 nodelay;
    limit_req zone=many   burst=60 nodelay;
    error_page 429 = @slower;
    location @slower { add_header Retry-After 5 always; return 429 "Too many requests. Please wait 5 s …
    location /search { limit_conn search 2; proxy_cache pages; proxy_cache_valid 200 60s; proxy_cache_ …
                       proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
    location /item/ { proxy_cache pages; proxy_cache_valid 200 5s; proxy_cache_lock on;
                      proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
    location /pictures/ { root /run/netlab/crowd/www; }
    location /          { proxy_pass http://10.30.0.10:9000; proxy_read_timeout 10s; }
  }
}
```

### Step 11: First aid on Friday evening

You have none of these limits yet, and it is five past eight. In this order:

1. **What is full?** The table in step 2, from the outside to the inside. Two minutes.
2. **Who fills it?** Count by address, by page, by program. And ask in the house: "Is anything going on today?" Three minutes.
3. **The smallest thing that helps:**
   - one caller: limit or block this one address, and write to its owner
   - one dear page: a limit for this page, or switch it off for an hour ("The search is having a break")
   - people whom you want: remember pages, switch off what is dear, a friendly page for the rest
   - the line: call the provider. The phone number should be on paper
4. **Look who is being refused.** If good guests are among them, make it narrower.
5. **Write down what you have switched on, and when it is to go off again.**

What you leave alone: blocking whole countries (you have customers there, and the attacker has machines everywhere), restarting everything (the queue is back in ten seconds, and you have thrown away the traces), and paying somebody who writes "it will stop for money".

And on the evening after: **A limit belongs in place before it is needed**, and with it an alarm: not when the workers are full, but when they have been 70 % busy for five minutes.

Now see whether your door holds. This test sends all of them, one after the other:

```text
$ sudo ./netlab.sh check crowd
Five groups of visitors come, one after the other. This takes a minute.
  works        on a quiet day, the customers are served
  works        and the 25 people in the large office, behind one address
  works        a wild program does not disturb the customers
  works        and it is told to slow down
  works        very many searches at once don't, either
  works        and a sale is a good day
  works        slow phones take nobody's place
  works        nobody comes to the door past the shield
Everything works.
```

If you want to compare your settings with complete ones: `sudo ./netlab.sh break crowd side-door` writes them all, with only the last wall open.

## Practise

### Six bad evenings

The lab knows six faults for this scene. It picks one and does not say which:

```bash
sudo ./netlab.sh break crowd
```

It sets up the complete door with the shield, and gets one thing wrong.

1. `sudo ./netlab.sh check crowd` tells you which guests are unhappy. Which are not? That already excludes most causes.
2. Let exactly these guests come (`run crowd visit customers partner`, for example), and look: what is full? Who was refused?
3. Say what is wrong *before* you change anything. Then repair `door.conf`, and `sudo ./netlab.sh reload door`.
4. `check crowd` again. When all tests pass, it tells you what it was. Then break it again. (With a name, such as `break crowd slow-phones`, you choose the fault, and the lab says at once what it has done.)

<details class="solution" markdown="1">
<summary>The six faults, how they look, and the repair</summary>

**The limit for one caller is far too high.** One single test fails: nobody tells the partner to slow down. The customers hardly notice, because the door remembers most of their pages. But look at the shop while the partner is there: all four workers are busy with one program, and one more guest of this kind would be too much. In the log there is not a single 429, although one address stands far above the others. In `door.conf`: `rate=500r/s`. Somebody added a zero or two after a complaint, instead of giving the one who complained a limit of their own. Back to `10r/s`.

**The large office has fallen out of the list.** All is well, except for the office:

```text
$ sudo ./netlab.sh check crowd
Five groups of visitors come, one after the other. This takes a minute.
  works        on a quiet day, the customers are served
  NOT WORKING  and the 25 people in the large office, behind one address
  works        a wild program does not disturb the customers
  works        and it is told to slow down
  works        very many searches at once don't, either
  works        and a sale is a good day
  works        slow phones take nobody's place
  works        nobody comes to the door past the shield
1 fail.
```

The count of the 429s shows two addresses: 198.51.100.140, the wild partner, who belongs there, and 198.51.100.200. Who is that? Nobody knows it any more. Put `198.51.100.200 1;` back into the `geo` line, with a comment this time. A list without names gets "tidied up" by somebody, sooner or later.

**The door waits ten minutes, and has 200 places.** Only the test with the phones fails. (There is also no shield in this one, so the last test fails too: the shield has the patience of five seconds, and would have hidden the fault.) `ss` shows about 180 connections, and `store` has nothing to do. `client_header_timeout` back to `5s`, `worker_connections` to `1000`. Then lock the side door again and send the visitors through the shield, with `echo 192.0.2.60:80 > address` in `/run/netlab/crowd`.

**The limit for the search is gone.** The test with the many searchers fails, and sometimes the one after it too, the sale. That one is innocent. It can start while the queue of the searchers is still there. (When several things fail, begin with the first.) The status page shows four busy workers and a long queue, and in the log most of the pages are `/search`. Put `limit_conn search 2;` back.

**The door does not believe the shield.** Nearly everything fails, even on a quiet day:

```text
$ sudo ./netlab.sh check crowd
Five groups of visitors come, one after the other. This takes a minute.
  NOT WORKING  on a quiet day, the customers are served
  NOT WORKING  and the 25 people in the large office, behind one address
  NOT WORKING  a wild program does not disturb the customers
  works        and it is told to slow down
  NOT WORKING  very many searches at once don't, either
  NOT WORKING  and a sale is a good day
  NOT WORKING  slow phones take nobody's place
  works        nobody comes to the door past the shield
6 fail.
```

When even a quiet day fails, it is not the number of guests. In the log, all visitors have the address 192.0.2.60. `set_real_ip_from` names a machine that does not exist. At work this happens when the provider gets new addresses.

**The side door is open.** Everything is fast, and only the last test fails. Nobody would have noticed this one, and that is why it belongs in a test. Put the rule from step 10 back.

</details>

### Three more

<details class="check">
<summary>The shop is slow. The program shows 4 of 4 workers busy, but the machine's processor is only 6 % busy. More workers? A bigger machine?</summary>
<p>Neither, first. A worker that is busy while the processor sleeps is <em>waiting</em>: for the database, for another service, for a payment provider. A bigger machine would wait just as long. More workers would send even more questions to the thing that is already too slow. Look at what they are waiting for, in the log of slow queries or with <code>ss</code>: which connections are open, and to whom?</p>
</details>

<details class="check">
<summary>You have limited logins to 5 attempts a minute for each address. In the log you see 3,000 failed logins in an hour, from 2,900 addresses, for 3,000 different users. Does your limit help? What would?</summary>
<p>It doesn't help at all, because each address tries only once. This is somebody who has a list of names and passwords from another site and tries them out. A limit for each <em>user</em> doesn't help either, since each user is tried only once. What helps: an alarm on the total ("50 times more failed logins than usual"), a second factor for the login, and checking new passwords against the known lists. And look at the logins that <em>worked</em> in this hour. Those people have to be told.</p>
</details>

<details class="check">
<summary>After the overload is over, the site stays slow for another twenty minutes, although the number of visitors is normal again. Where do you look?</summary>
<p>At the queues, and at who is asking again. If 6,000 requests are waiting and the shop can do 50 a second, it needs two minutes just for the old ones, and most of those people have long gone. Besides, every failed page is loaded again, by people and by programs, often at once and several times. So a queue needs an end (a full queue refuses at once), requests need a deadline after which nobody works on them any more, and programs should wait longer after each failure.</p>
</details>

## Check yourself

<details class="check">
<summary>200 connections are open, one worker of four is busy, and new visitors don't get in. What is full, and what do you do?</summary>
<p>The places at the door. Many have sat down and don't say what they want. Shorter patience for the question, and more places. More workers would not change anything.</p>
</details>

<details class="check">
<summary>Why is a limit for each address no use against a hundred addresses that each make one search in six seconds?</summary>
<p>Because no single one does anything that a normal person wouldn't do. You can't recognise the caller, but you know what it costs. So limit the dear thing itself: never more than two searches at a time, whoever asks.</p>
</details>

<details class="check">
<summary>You set up a limit in the evening, and in the morning the site is fast. What do you look at before you go for breakfast?</summary>
<p>At who was refused. Group the 429s by address, and look at the first ten. If a large office, a mobile network or a partner is among them, the limit is hitting good guests. They don't show up in the number "the site is fast".</p>
</details>

<details class="check">
<summary>Your shop is behind a provider that catches floods. A flood comes all the same, straight to your server. How is that possible?</summary>
<p>Somebody knows the real address of the server and goes past the provider. It was in an old DNS record, in the head of an e-mail, or in a list of certificates. Let the server accept only the provider's addresses, and get a new address that has never been public.</p>
</details>

<details class="check">
<summary>At eight in the evening the number of requests goes up fivefold. Name two things that you check before you use the word "attack".</summary>
<p>Whether something is going on (television, a newsletter, a post by somebody with many followers), and what the callers do: do they come from many addresses, open different pages, load the pictures, and sometimes put something in the basket? Then they are guests, and the right answer is a friendly, slimmed-down shop.</p>
</details>
