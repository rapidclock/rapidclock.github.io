---
title: "A chain of machines"
kind: playbook
description: Three machines work for one click, and each of them blames the next. Follow one request through all of them, subtract, and you know which one it is. And learn why a shop can stay dead long after the crowd has gone.
level: Advanced
time: 80 min
prereqs:
  - /networking/diagnosis/slow/
  - /networking/diagnosis/intermittent/
  - /networking/services/http/
  - /networking/transport/reusing-connections/
  - /networking/machines/cloud-networks/
next:
  - /networking/diagnosis/case-files/
  - /networking/diagnosis/unseen-networks/
---

## The situation

The shop is slow, and sometimes it says `504`. Three people sit in the call.

- The one with the web server: "My machine is bored. I am waiting for `app`."
- The one with `app`: "My processor is at 3 percent. I am waiting for `data`."
- The one with the database: "My questions take 20 milliseconds. It is not me."

Each of them shows a graph, and all three graphs are true. Still nobody can buy tea. After an hour, somebody restarts everything, it works again, and nobody knows why.

Until now, you have looked for a fault between *two* machines. In almost every real service there are more of them, one behind the other: a balancer, a web server, a program, a second program, a database. A fault at the end of the chain is seen at its beginning, and on the way it changes its face. This page shows you how to find the right place in it, and what is special about chains: they can break in ways in which no single machine is broken.

## The way through

You can try everything here in [the lab](/networking/foundations/the-lab/). The [small cloud](/networking/machines/cloud-networks/) has such a chain: `front` (nginx) asks `app` (a Python program), and `app` asks `data` (it plays the database).

```bash
sudo ./netlab.sh extra cloud
```

Open a shell on `laptop`, `front`, `app` and `data`. The settings and the logs of all three are in `/run/netlab/cloud/`. To save space, the numbers of the requests are shortened to eight characters on this page.

### Step 1: One request, one number

"It is slow" is a feeling about thousands of requests. You need *one*, and you need it in every log. That only works if somebody has written the same number on it everywhere. In the lab, `front` does this: it invents a number for each request, writes it into its log, hands it to `app` in a header, and `app` hands it on to `data`. The visitor gets it too:

```text
laptop$ curl -sS -i http://192.0.2.90/price/tea
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
X-Request-ID: 6cb00d90…

3.00
$ grep -h 6cb00d90 /run/netlab/cloud/front.log /run/netlab/cloud/app.log /run/netlab/cloud/data.log
2026-12-24T16:38:17+00:00 id=6cb00d90 203.0.113.2 "GET /price/tea HTTP/1.1" 200 total=0.462 app=0.461
16:38:17 id=6cb00d90 /price/tea 200 total=0.274 queue=0.000 data=0.270
16:38:17 id=6cb00d90 tea total=0.024 queue=0.000
```

(Some headers are left out.) Three lines, three machines, one click. Now "it was slow for me at half past four" becomes "it was number 6cb00d90", and the discussion is over before it has begun.

In nginx, it takes two words: `$request_id` in the log format, and `proxy_set_header X-Request-ID $request_id;`. The programs behind it have to write the number down and pass it on. Large companies have made a standard of it, with a header called `traceparent`, and with OpenTelemetry the programs write such lines and pass the number on. Tools such as Jaeger, or Grafana with Tempo, draw them as a picture, called a **trace**. The idea is the one you see here.

*If your chain has no such number, adding it is the first repair.* Until then, use what all the logs have in common: the address of the page, and the time. For this the clocks have to agree, so [check them](/networking/services/monitoring/).

{% include viz.html type="message-ladder" group="chain" title="One click, three machines, and three ways to fail" %}

### Step 2: Subtract

Everybody's time contains the time of everybody behind them. So a large number means nothing, until you take away what belongs to the next one:

> What I needed myself = my total time − the time that I waited for the next one.
>
> What the way between us needed = the time that I waited for you − your total time.

Make `data` slow, and ask:

```text
data$ sed -i 's/^thinks .*/thinks   = 1.5/' /run/netlab/cloud/data.conf
$ sudo ./netlab.sh restart data
laptop$ curl -sS -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
3.00
200 after 1.673143 s
$ tail -q -n 1 /run/netlab/cloud/front.log /run/netlab/cloud/app.log /run/netlab/cloud/data.log
2026-12-24T16:38:22+00:00 id=46f327f8 203.0.113.2 "GET /price/tea HTTP/1.1" 200 total=1.586 app=1.586
16:38:22 id=46f327f8 /price/tea 200 total=1.552 queue=0.000 data=1.551
16:38:22 id=46f327f8 tea total=1.503 queue=0.000
```

| Part | Sum | Seconds |
| --- | --- | --- |
| `front` itself | 1.586 − 1.586 | 0.000 |
| Between `front` and `app` | 1.586 − 1.552 | 0.034 |
| `app` itself | 1.552 − 1.551 | 0.001 |
| Between `app` and `data` | 1.551 − 1.503 | 0.048 |
| **`data` itself** | 1.503 | **1.503** |

All three machines have a line that says "about 1.5 seconds", and all three graphs would go up at the same moment. Only one of them has *worked* for so long. You don't need the clocks to agree for this, because you only compare durations.

### Step 3: Which line is missing?

Now the other extreme. Put `data` back to normal, and let a [security group](/networking/machines/cloud-networks/) swallow the question on its way:

```text
data$ sed -i 's/^thinks .*/thinks   = 0.02/' /run/netlab/cloud/data.conf
$ sudo ./netlab.sh restart data
$ sudo sed -i '/^allow    sg-data/s/5432/5433/' /run/netlab/cloud/cloud.conf
$ sudo ./netlab.sh reload cloud
laptop$ curl -sS -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
no answer from data (timed out)
503 after 4.117990 s
```

`app` writes `data=4.0…`, as if the database had needed four seconds. But look for the number in `data.log`: *there is no line*. (Wait a few seconds before you say so. Most programs write their line when they have *finished*, and somebody who is still working has no line either.) The database has never heard of this request. That settles two things at once. It wasn't slow work inside `data` that cost the four seconds, and the fault lies between the last one who has a line and the first one who has none. (The door of `data` is a part of this stretch: a program that isn't running, or that listens only to itself, has no line either.)

> The last machine with a line, and the first one without. Between these two you will find it.

From here on, you are back at a fault between two machines, and you can do that. One rule: **test from the machine that asks.** Not from your laptop, and not from the machine that you happen to be logged in to.

```text
front$ nc -zv -w 2 10.50.2.20 5432
nc: connect to 10.50.2.20 port 5432 (tcp) timed out: Operation now in progress
app$ nc -zv -w 2 10.50.2.20 5432
nc: connect to 10.50.2.20 port 5432 (tcp) timed out: Operation now in progress
data$ nc -zv -w 2 127.0.0.1 5432
Connection to 127.0.0.1 5432 port [tcp/postgresql] succeeded!
```

The first line is worthless. `front` *shall* not reach the database, and it can't on a healthy day either. The third one is worthless too: it proves that the program is running, and nothing about the way. Only the second one counts.

And there is something here that has fooled many teams. While nobody can buy tea, the health check is green:

```text
front$ curl -sS http://10.50.2.10:8000/health
alive
```

It is even right, `app` is alive. It just can't do anything. A health check answers the question that somebody has put into it, and "can you sell tea?" is a different one. So don't believe a green dashboard. Ask for the real thing. (Before the next step, change the 5433 back to 5432 and `reload cloud`.)

### Step 4: Who speaks, and whose patience was it?

The status code tells you who has spoken. The *time* tells you why. In a chain, everybody has a timeout, and when it runs out, the error comes after exactly this time. Write down the patience of every station *before* you search. In the lab:

| Station | Setting | Seconds | What the visitor gets |
| --- | --- | --- | --- |
| `front`, for the connection to `app` | `proxy_connect_timeout` | 2 | 504 after 2.1 s |
| `front`, for the answer of `app` | `proxy_read_timeout` | 6 | 504 after 6.1 s |
| `app`, for `data` | `patience` | 4 | 503 after 4.1 s, with a sentence of `app` |

So "503 after 4.17 seconds" and "504 after 6.13 seconds" are not measured values. They are signatures.

> A round number is nobody's work. It is somebody's patience.

If you see 60.0 seconds, think of nginx: 60 seconds is what `proxy_read_timeout` has if nobody has set it. An error after a few *milliseconds* is no patience at all, but a refusal: 502 from `front` if `app` isn't running, 503 from `app` if `data` isn't running. That is the easiest of all faults, because it names itself:

```text
$ sudo ./netlab.sh stop data
laptop$ curl -sS -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
no answer from data ([Errno 111] Connection refused)
503 after 0.231360 s
$ sudo ./netlab.sh start data
```

One more code belongs here, and you only find it in the log. nginx writes **499** when the *visitor* has gone before the answer was ready. Many 499 mean: your visitors have less patience than your machines.

### Step 5: Is the patience in the right order?

Give `app` more patience than `front` has, and let `data` be really slow:

```text
app$ sed -i 's/^patience.*/patience = 20/' /run/netlab/cloud/app.conf
data$ sed -i 's/^thinks .*/thinks   = 8/' /run/netlab/cloud/data.conf
$ sudo ./netlab.sh restart app
$ sudo ./netlab.sh restart data
laptop$ curl -sS -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
504 after 6.127158 s
$ tail -q -n 2 /run/netlab/cloud/front.log /run/netlab/cloud/app.log
2026-12-24T16:38:32+00:00 id=635c96fb 203.0.113.2 "GET /price/tea HTTP/1.1" 504 total=6.023 app=6.024
16:38:34 id=635c96fb /price/tea 200 total=8.069 queue=0.000 data=8.068
16:38:34 id=635c96fb front has hung up before the answer
```

Look at the two codes. `front` says 504, and `app` says **200**. If you only look at the log of `app`, everything is in order: slow, but successful. It has worked eight seconds for somebody who had gone after six.

This is the first fault that belongs to no machine. Every setting is reasonable by itself, only the order is wrong:

> Whoever stands in front has to wait *longer* than everybody behind.

Then the one nearest to the trouble gives up first, and says what is wrong. With `patience = 4`, the same slow database gives this:

```text
app$ sed -i 's/^patience.*/patience = 4/' /run/netlab/cloud/app.conf
$ sudo ./netlab.sh restart app
laptop$ curl -sS -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
no answer from data (timed out)
503 after 4.169478 s
```

It is still an error. But it comes earlier, it is honest, and it names the guilty one. Mind that attempts count too: three attempts of 4 seconds each are 12 seconds of patience, and 12 is more than 6.

### Step 6: Slow work, or a long queue?

A question can be slow for two reasons: it takes long, or it has to wait until others are finished. The repairs are opposites, so look closely. `data` needs 1.2 seconds for each question, and can work on 2 at the same time. Six visitors come at once:

```text
data$ sed -i 's/^thinks .*/thinks   = 1.2/; s/^places .*/places   = 2/' /run/netlab/cloud/data.conf
$ sudo ./netlab.sh restart data
laptop$ for i in 1 2 3 4 5 6; do curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea & done; wait
200 after 1.838026 s
200 after 2.094757 s
200 after 3.242920 s
200 after 3.462725 s
200 after 4.305821 s
200 after 4.144315 s
$ tail -q -n 1 /run/netlab/cloud/app.log /run/netlab/cloud/data.log
18:21:34 id=7adff1de /price/tea 200 total=3.717 queue=0.000 data=3.717
18:21:34 id=7adff1de tea total=3.608 queue=2.407
```

The staircase is the sign of a queue: always two finish together, then the next two. The last visitor has waited 2.4 seconds for 1.2 seconds of work. `queue` in the log says so. If a program doesn't log this number, all you see is "the database takes 4 seconds", and somebody will spend a week on making a question faster that only takes one.

Now let `app` ask no more than 2 questions at the same time, and send eight visitors:

```text
app$ sed -i 's/^places .*/places   = 2/' /run/netlab/cloud/app.conf
$ sudo ./netlab.sh restart app
laptop$ for i in 1 2 3 4 5 6 7 8; do curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea & done; wait
200 after 1.439421 s
200 after 1.477155 s
200 after 2.435030 s
200 after 2.642548 s
200 after 3.563730 s
200 after 3.360539 s
200 after 4.507167 s
200 after 4.415396 s
```

The visitors see the same kind of staircase, with one step more. But the queue is somewhere else, and with a small program that does the subtraction for us, you see it at a glance. Save it as `chain.py`. Without any files it shows you the examples from above. With the lab's files it shows the last twelve requests, so you will see some older ones above those of the crowd.

```python
import re
import sys

FRONT = """
2026-12-24T16:38:22+00:00 id=46f327f8 203.0.113.2 "GET /price/tea HTTP/1.1" 200 total=1.586 app=1.586
2026-12-24T16:38:32+00:00 id=635c96fb 203.0.113.2 "GET /price/tea HTTP/1.1" 504 total=6.023 app=6.024
2026-12-24T16:38:38+00:00 id=88d6db19 203.0.113.2 "GET /price/tea HTTP/1.1" 503 total=0.071 app=0.071
"""
APP = """
16:38:22 id=46f327f8 /price/tea 200 total=1.552 queue=0.000 data=1.551
16:38:34 id=635c96fb /price/tea 200 total=8.069 queue=0.000 data=8.068
16:38:34 id=635c96fb front has hung up before the answer
16:38:38 id=88d6db19 /price/tea 503 total=0.013 queue=0.000 data=0.013 no answer from data
"""
DATA = """
16:38:22 id=46f327f8 tea total=1.503 queue=0.000
16:38:34 id=635c96fb tea total=8.002 queue=0.000
"""
PARTS = ["front", "way 1", "queue", "app", "way 2", "queue", "data"]
NAMES = ["front itself", "between front and app", "the queue in app", "app itself",
         "between app and data", "the queue in data", "data itself"]


def read(text):
    """All numbers of a log, by the number of the request: {id: {"total": 1.5, ...}}."""
    found = {}
    for line in text.splitlines():
        numbers = dict(re.findall(r"(total|app|queue|data|tries)=([\d.]+)", line))
        number = re.search(r"id=(\w{8})", line)        # a health check has none
        if numbers and number:
            found.setdefault(number[1], []).append({k: float(v) for k, v in numbers.items()})
            found[number[1]][-1]["code"] = (re.search(r" ([1-5]\d\d) ", line) or " -")[1]
    return found


def cut(front, app, data):
    """How long was the request in each part? What one waits minus what the next one needs."""
    parts = [front["total"] - front["app"], front["app"]]
    if app:
        parts[1] -= app["total"]
        parts += [app["queue"], app["total"] - app["queue"] - app["data"], app["data"]]
    if app and data:
        parts[4] -= data["total"]
        parts += [data["queue"], data["total"] - data["queue"]]
    return parts


def verdict(parts, front, app):
    """Whoever has no line has never heard of it. Otherwise: the longest part."""
    if app and app["data"] == 0 and not app.get("tries"):    # refused at once: 0.000, but tries=1
        return "app itself. It never asked data"
    if len(parts) < 7:
        return NAMES[len(parts) - 1] + f". {'data' if app else 'app'} has no line about it"
    text = NAMES[parts.index(max(parts))]
    if app["total"] > front["app"] + 0.5:
        text += ". front gave up, and the others went on working"
    return text


if __name__ == "__main__":
    texts = [open(name).read() for name in sys.argv[1:4]] or [FRONT, APP, DATA]
    fronts, apps, datas = map(read, texts)
    print("id       code  total |" + "".join(f"{p:>7}" for p in PARTS))
    for number, [front] in list(fronts.items())[-12:]:
        app = apps.get(number, [None])[-1]
        data = datas.get(number, [None])[-1]
        parts = cut(front, app, data)
        cells = "".join(f"{max(p, 0):7.2f}" for p in parts)
        print(f"{number} {front['code']} {front['total']:7.2f} |{cells:<49}  {verdict(parts, front, app)}")
```

```text
$ python3 chain.py
id       code  total |  front  way 1  queue    app  way 2  queue   data
46f327f8 200    1.59 |   0.00   0.03   0.00   0.00   0.05   0.00   1.50  data itself
635c96fb 504    6.02 |   0.00   0.00   0.00   0.00   0.07   0.00   8.00  data itself. front gave up, and the others went on working
88d6db19 503    0.07 |   0.00   0.06   0.00   0.00   0.01                between app and data. data has no line about it
```

`way 1` and `way 2` are the parts between two machines. Like you, the program can only know what has been written, so let the last requests finish before you run it. You recognise Step 2, Step 5 and the stopped database. And this is the crowd of eight, with 2 places in `app`:

```text
$ python3 chain.py /run/netlab/cloud/{front,app,data}.log
id       code  total |  front  way 1  queue    app  way 2  queue   data
266687bf 200    1.35 |   0.00   0.03   0.00   0.00   0.11   0.00   1.20  data itself
5ce04122 200    1.39 |   0.00   0.04   0.00   0.00   0.16   0.00   1.20  data itself
62e1432b 200    2.33 |   0.00   0.06   0.98   0.01   0.06   0.00   1.22  data itself
46191636 200    2.53 |   0.00   0.07   1.15   0.00   0.10   0.00   1.20  data itself
b65c3bc4 200    3.26 |   0.00   0.03   2.00   0.00   0.03   0.00   1.20  the queue in app
872869fc 200    3.47 |   0.00   0.02   2.18   0.00   0.07   0.00   1.20  the queue in app
e0401e83 200    4.42 |   0.00   0.02   3.18   0.00   0.02   0.00   1.20  the queue in app
f2e5ec70 200    4.31 |   0.00   0.02   3.06   0.00   0.02   0.00   1.21  the queue in app
```

"The queue is in `app`, so give `app` more places!" This is the most tempting repair of all. Set `places` back to 8, restart `app`, and send the crowd again:

```text
195955d3 200    1.39 |   0.00   0.09   0.00   0.00   0.09   0.00   1.21  data itself
e7526c07 200    1.27 |   0.00   0.05   0.00   0.00   0.01   0.00   1.20  data itself
b652cd8f 200    2.22 |   0.00   0.03   0.00   0.00   0.02   0.98   1.20  data itself
e346e7c4 200    2.31 |   0.00   0.03   0.00   0.00   0.02   1.06   1.20  data itself
e64579bd 200    3.36 |   0.00   0.03   0.00   0.00   0.03   2.10   1.20  the queue in data
adc94d6e 200    3.22 |   0.00   0.03   0.00   0.00   0.03   1.95   1.21  the queue in data
7df544d9 503    4.06 |   0.00   0.03   0.00   0.00   0.00   3.04   1.20  the queue in data
35b0dac9 503    4.03 |   0.00   0.02   0.00   0.00   0.00   2.99   1.20  the queue in data
```

Nobody is served faster. The queue has only moved one machine further. And the last two visitors, who had got their tea after 4.4 seconds before, now get an error. While they wait in `data`, the patience of `app` is running (4 seconds), and it wasn't running in `app`'s own queue.

> A queue is never the fault. Follow it to its front end, and look at who works there.

Here, two questions of 1.2 seconds at a time are 1.7 per second, and not one more, whatever you set in front of it. (This is [Little's law](/networking/transport/reusing-connections/) again.) Only two things help: less work for each question, or more hands *at the narrowest place*.

### Step 7: The shop that stays dead

Now the fault that costs companies whole days. This time `data` needs 1 second, so it can do 2 questions per second. For six seconds, 5 visitors per second come. Common sense says: it can't serve all of them, but it will serve 2 per second. Try it. Give `app` enough places that it doesn't get in the way, and 2 seconds of patience, and save this as `crowd.sh`:

```bash
# crowd.sh: 30 visitors, about five each second. How many of the first, the
# second and the last ten get their tea? And when does the shop work again?
ask() { curl -s -o /dev/null -w '%{http_code}' http://192.0.2.90/price/tea; }
results=$(mktemp)
for i in $(seq 30); do
  echo "$i $(ask)" >> "$results" &
  sleep 0.2
done
last=$SECONDS
wait
awk '{ok[int(($1 - 1) / 10)] += $2 == 200}
     END {print "served: " ok[0] + 0 ", " ok[1] + 0 " and " ok[2] + 0 " of 10"}' "$results"
[ "$1" = stop ] && exit
until [ "$(ask)" = 200 ]; do sleep 1; done
echo "the shop works again, $((SECONDS - last)) s after the last of them came"
```

```text
data$ sed -i 's/^thinks .*/thinks   = 1/' /run/netlab/cloud/data.conf
app$ sed -i 's/^patience.*/patience = 2/; s/^places .*/places   = 90/' /run/netlab/cloud/app.conf
$ sudo ./netlab.sh restart data
$ sudo ./netlab.sh restart app
laptop$ bash crowd.sh
served: 4, 0 and 0 of 10
the shop works again, 10 s after the last of them came
```

Not two per second. After the first few: **nobody at all.** And yet `data` was never idle for a moment. What was it doing?

It worked through its queue, one after the other. When the queue became longer than 2 seconds, `app` had already given up on every question that reached its turn. `data` doesn't notice that. It cooks one meal after the other, perfectly, for guests who have left, and behind them those are waiting who will also have left when it's their turn. The machine is at 100 percent, and what comes out is zero.

Now somebody has had a good idea some time ago: "If there is an error, `app` should simply try again. Three times."

```text
app$ sed -i 's/^tries .*/tries    = 3/' /run/netlab/cloud/app.conf
$ sudo ./netlab.sh restart app
$ sudo ./netlab.sh restart data
data$ : > /run/netlab/cloud/data.log
laptop$ bash crowd.sh
served: 5, 0 and 0 of 10
the shop works again, 41 s after the last of them came
data$ wc -l < /run/netlab/cloud/data.log
95
```

(`: >` empties the log, so that only this crowd is counted.) The crowd is gone, the shop is empty, and it stays dead for another 41 seconds. 30 visitors have become about 80 questions: the first five were served at once, and each of the other 25 was asked about three times. (The other lines are the script's own. It keeps asking whether the shop works again.) If `front` tried three times too, it would be nine questions for each visitor. And real people press "reload". This is a **retry storm**, and it explains the strangest sentence of all emergency calls: "The load is normal again, but it doesn't recover." The cause has gone. The fault now feeds itself.

### First aid

When a chain is down like this, do these things, in this order:

1. **Save the evidence**, it takes ten seconds: the last lines of all the logs, and `ss -tn` on every machine. After a restart it is gone.
2. **Undo the last change**, if there was one in the last hours.
3. **Let less in.** Switch off what is not needed, or turn away a part of the visitors at the front. It feels wrong, but half of them served is better than nobody.
4. **Stop the retries.**
5. **Empty the queue** at the narrowest place. This is why "restart everything" sometimes helps. Try it while the shop is still dead. With the word `stop`, `crowd.sh` ends after the last visitor and doesn't wait until the shop works again:

```text
laptop$ bash crowd.sh stop
served: 5, 0 and 0 of 10
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
504 after 6.086877 s
$ sudo ./netlab.sh restart data
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
200 after 1.250395 s
```

It helps because the queue is thrown away, *not* because the machine was ill. If the crowd is still there, or the retries, you will be back in a minute.

What you should *not* do: raise the timeouts and enlarge the pools. Both make the queue longer.

### The cure: say no early

The visitors of the last experiment would have been happy with a quick "sorry, too full". So let `app` have a door. It lets in as many as can be served in time, and sends everybody else away *at once*, before they have cost anything. In the lab, `line` is the number of those who may wait:

```text
app$ sed -i 's/^places .*/places   = 2/; s/^line .*/line     = 1/; s/^tries .*/tries    = 1/' /run/netlab/cloud/app.conf
$ sudo ./netlab.sh restart app
$ sudo ./netlab.sh restart data
laptop$ bash crowd.sh
served: 7, 6 and 4 of 10
the shop works again, 2 s after the last of them came
app$ tail -n 2 /run/netlab/cloud/app.log
16:51:03 id=78e08ead /price/tea 503 total=0.000 queue=0.000 data=0.000 too many are waiting already, tries=0
16:51:04 id=e03827ab /price/tea 200 total=1.711 queue=0.690 data=1.021
```

The same database, the same crowd. 17 visitors have their tea, not 4, and the others know after a few milliseconds where they stand. This is called **load shedding**. Together with it belong five habits:

- **Timeouts in the right order**, and one for every question that leaves a machine. A question without a timeout is a promise to wait forever.
- **Retry in one place only**, the outermost that can repeat the question without harm. At most once or twice, with a pause that gets longer and is a little random, so that not everybody comes back in the same second. And never what must not happen twice, such as [an order](/networking/transport/reusing-connections/).
- **A door for each neighbour.** Suppose that a program can do 40 things at once, and three visitors per second ask for something that a slow neighbour needs 25 seconds for. That would be 75 places. After a quarter of a minute, *all* 40 are waiting for this one neighbour, and pages that don't need it at all die as well. So let only a part of the places, 15 for example, wait for the same neighbour. The sixteenth gets its "no" at once:

  ```py
  door = threading.Semaphore(15)


  def ask_neighbour(question):
      if not door.acquire(blocking=False):      # don't wait: take a place, or go
          return 503, "too many are asking already"
      try:
          return ask(question, timeout=4)
      finally:
          door.release()
  ```

- **A circuit breaker.** If the last twenty questions to `data` have failed, don't ask the twenty-first. Say no for ten seconds, and then try a single one.
- **Pass on how much time is left.** If the visitor has already waited five of six seconds, nobody has to begin a job of two seconds.

### All of it on one card

| What you see in the logs of one request | Where it is | Next |
| --- | --- | --- |
| The next one has no line at all, even after a while | Between the two | `nc -zv` *from the one who asks*. Refused: the program. Timeout: the [network between them](/networking/diagnosis/cannot-connect/) |
| My time for the next one is much longer than its total time | Between the two | Loss and round trip, or a queue that nobody measures: `Recv-Q` in `ss -ltn` |
| My total time is much longer than my waiting | In me | My queue, then my work |
| `queue` is large | At the front end of the queue | How long does one question take there, and how many hands are there? |
| 504 in front, 200 behind | The order of the patience | Whoever stands in front waits longer |
| The same number several times behind, once in front | Retries | Only in one place, and few |
| The time is always the same round number | A patience | Whose? Look it up in your list |
| The load is normal again, and the errors stay | A queue full of dead questions | First aid, then a door |

Afterwards, put everything back: `sudo ./netlab.sh fix`, and `extra cloud` gives you a fresh shop.

## Practise

This script hides one of six faults in the chain. Save it as `hide-chain.sh` next to `netlab.sh`, and run it with `bash hide-chain.sh`:

```bash
lab="sudo ./netlab.sh"; dir=/run/netlab/cloud
change() { sudo sed -i "s|^$2 .*|$2 = $3|" $dir/$1.conf; }
$lab fix > /dev/null 2>&1; $lab extra cloud > /dev/null 2>&1
case $((RANDOM % 6)) in
0) change data thinks 5 ;;
1) sudo sed -i '/^allow    sg-data/s/5432/5433/' $dir/cloud.conf ;;
2) change data thinks 0.9; change data places 1 ;;
3) change data thinks 0.9; change app places 1 ;;
4) change data thinks 7; change app patience 20 ;;
5) change data listen 127.0.0.1:5432 ;;
esac
{ $lab reload cloud; $lab restart data; $lab restart app; } > /dev/null 2>&1
visit() {
  $lab run laptop curl -s -o /dev/null \
    -w '  %{http_code} after %{time_total} s\n' http://192.0.2.90/price/tea
}
echo 'Alone in the shop:'; visit
echo 'Six at the same time:'
for i in 1 2 3 4 5 6; do visit & done; wait
```

The complaint has two parts: what one visitor gets who is alone in the shop, and what six get who come together. Write down, before you open any log, what the two parts tell you. Then find the station with one request and its number, repair it, and prove it with the same two tests.

You need to know what healthy looks like. In a fresh shop, both tests give only `200`, in less than 0.3 seconds (the very first request may take a second), and these are its settings:

| File | Healthy settings |
| --- | --- |
| `data.conf` | `listen = 0.0.0.0:5432`, `thinks = 0.02`, `places = 4` |
| `app.conf` | `patience = 4`, `tries = 1`, `places = 8`, `line = 1000` |
| `cloud.conf` | `sg-data` allows port 5432 |

<details class="solution" markdown="1">
<summary>The six faults, and what gives each of them away</summary>

Even the single visitor gets an error in four of them, and in two only the crowd suffers.

**`503`, after a tenth of a second.** Nobody's patience, so a refusal. `app` has spoken, and its log names the reason: `Connection refused`. Is `data` running at all?

```text
data$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      128        127.0.0.1:5432      0.0.0.0:*
```

It is, and it only listens to itself.

```bash
sudo sed -i 's|^listen .*|listen   = 0.0.0.0:5432|' /run/netlab/cloud/data.conf
sudo ./netlab.sh restart data
```

**`503` after 4 seconds.** This is the patience of `app`, and it has waited for `data`. There are two possibilities, and one look into `data.log` decides. Take the number from the last line of `app.log`, and wait a few seconds, because `data` only writes its line when it has finished.

*There is a line, with `total=5…`:* `data` got the question, and it really works that long. In real life, the search inside the database begins now. Here it is one setting.

```bash
sudo sed -i 's|^thinks .*|thinks   = 0.02|' /run/netlab/cloud/data.conf
sudo ./netlab.sh restart data
```

*There is no line:* the question never arrived. `nc -zv -w 2 10.50.2.20 5432` on `app` times out, and `tcpdump` on `data` shows nothing. The security group has the wrong port.

```bash
sudo sed -i '/^allow    sg-data/s/5433/5432/' /run/netlab/cloud/cloud.conf
sudo ./netlab.sh reload cloud
```

**`504` after 6 seconds.** The patience of `front`. It should never be the one who gives up first! `app.log` has a `200` for the same number, and `front has hung up before the answer`. So there are two things to repair. First the order, so that the shop says what is wrong, and then the slow `data`.

```bash
sudo sed -i 's|^patience .*|patience = 4|' /run/netlab/cloud/app.conf
sudo sed -i 's|^thinks .*|thinks   = 0.02|' /run/netlab/cloud/data.conf
sudo ./netlab.sh restart app
sudo ./netlab.sh restart data
```

**One visitor gets the tea after a second, and six build a staircase.** Two settings differ from the healthy list, and each of them alone would help. One question takes 0.9 seconds: with `thinks = 0.02`, even one pair of hands serves six visitors in less than a second. If you can make the question cheaper, this is the better repair. Often you can't, or not today. Then look for more hands, because somebody has only one pair. `chain.py` shows who:

*`the queue in app`*, and no errors, the last one after about 5 seconds: `app` has one place, while `data` stands around and would have four.

```bash
sudo sed -i 's|^places .*|places   = 8|' /run/netlab/cloud/app.conf
sudo ./netlab.sh restart app
```

*`the queue in data`*, and the last ones get `503` after 4 seconds: `data` has one place. The visitors in its queue use up the patience of `app`.

```bash
sudo sed -i 's|^places .*|places   = 4|' /run/netlab/cloud/data.conf
sudo ./netlab.sh restart data
```

**The proof** is the same two tests: one visitor, and then six at the same time. A single request would have told you that the last two shops are healthy.

</details>

## Check yourself

<details class="check">
<summary><code>front</code> writes <code>total=3.2 app=3.2</code>, <code>app</code> writes <code>total=3.1 data=0.1</code>, <code>data</code> writes <code>total=0.09</code>. Who is slow?</summary>
<p><code>app</code> itself: 3.1 − 0.1 = 3 seconds that it did not spend waiting for data. Either it works for so long, or its questions wait in a queue inside.</p>
</details>

<details class="check">
<summary>The database team shows you that no question took longer than 30 ms today. <code>app</code> has waited 5 seconds for the database. Can both be true?</summary>
<p>Yes. The question may never have arrived, or it stood in a queue before the database started its clock: in a pool, or in the operating system, where <code>Recv-Q</code> shows it. Look for the number of this one request in the log of the database.</p>
</details>

<details class="check">
<summary>Your balancer waits 30 seconds, your program 10 seconds for the database, with 4 attempts. Is the order right?</summary>
<p>No. Four times ten is 40, and this is more than 30. In a bad hour, the visitors get a 504 from the balancer, and the program works for people who have gone. Two attempts of 10 seconds would fit, or four of 5.</p>
</details>

<details class="check">
<summary>Three stations stand in front of a database, one behind the other, and each of them tries three times. The database is overloaded. How many questions does it get for one visitor?</summary>
<p>If all three retry: 3 × 3 × 3 = 27. That is why only one station should do it.</p>
</details>

<details class="check">
<summary>A colleague wants to enlarge the pool of connections to the database from 20 to 200, because "everybody is waiting for a connection". What do you ask first?</summary>
<p>How long one question takes in the database today, and how long it took last week. If the database is slow, 200 at the same time make it slower still, and the queue moves from the program, where it could be limited, into the database, where it uses up the timeouts.</p>
</details>

<details class="check">
<summary>The crowd left ten minutes ago, the number of visitors is normal, and every page is still a timeout. What do you suspect, and what do you do?</summary>
<p>The queue is full of questions that nobody waits for any more, and retries keep filling it. Save the logs, stop the retries, empty the queue at the narrowest station. Then build a door, so that it doesn't happen again tomorrow.</p>
</details>

<details class="check">
<summary>All health checks are green, and no customer can pay. How is this possible?</summary>
<p>The check asks each program "are you alive?", and each of them is. Nobody asks whether they can reach one another. You need a check that does what a customer does, from outside.</p>
</details>
