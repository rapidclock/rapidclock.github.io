---
title: "Your first investigation"
kind: playbook
description: "Set up a disposable evidence lab, read your first event and answer a question with a query you can change."
level: Beginner
time: 18 min
prereqs:
  - /cybersecurity/foundations/boundaries/
next:
  - /cybersecurity/foundations/first-program/
---

## The situation

Lea asks, "Did anyone read my receipt from a new device?" The shop recorded twenty events. Reading all twenty works today. Tomorrow there may be two million. Start by doing the job with a pencil. Then make a computer repeat exactly the same steps.

## The way through

### Start here, even without a terminal

You can do the first investigation right in the browser. Read the [sample record](#read-a-line-out-loud), cross out rows on paper and check your answer in the [interactive filter](#try-the-filter). Come back to the setup when you want to repeat your work with the full dataset.

### Set up once

All Harbor records are invented for practice. A **log** is a sequence of records of things a system observed. Our exercise uses simplified logs and small tables. The lab never needs real accounts, special privileges or a network connection once downloaded. Work only with the supplied data. Never paste customer records, tokens or private logs into an exercise.

1. Create an empty folder called `harbor` in your home folder. Save [harbor.py](/assets/labs/harbor.py) there using Save link as. Check the filename ends in `.py`. It's a plain text program you can open in an editor.
2. Open a terminal in that folder. On Windows use the folder's **Open in Terminal** action. On macOS or Linux you can type `cd ~/harbor` in Terminal if the folder is in your home directory. The command `cd` changes folders and `~` stands for your home folder. A terminal accepts one command at a time. Press Enter after each.
3. Run `python3 --version`. Use Python 3.9 or later with SQLite support. Windows readers can substitute `py -3` for `python3` throughout. If neither exists, use a supported Python 3 release from [Python.org](https://www.python.org/downloads/). There are no packages to add.

```bash
python3 harbor.py
python3 harbor.py events
```

A table is a grid of facts. Each row describes one item and each column one property of that item. The first command lists seven tables and their columns. The second prints the twenty rows of `events`. A `-` in the session column means the event has no session label. If you see "can't open file", use `ls` or `dir` to check the folder and filename. If a prompt looks like `>>>`, you are inside Python. Type `exit()` and run the commands at the terminal prompt instead.

Each run builds a fresh SQLite database in memory. Closing the program discards it. Save your queries and notes in a separate text file. Later, when a page gives a Python program, save it under a different name such as `check.py` beside `harbor.py` and run `python3 check.py`. You can also start below with the printed rows alone.

### Read a line out loud

{% capture out %}

```text
[[e12]] | [[09:06 | 09:06]] | [[app]] | [[lea | new]] | [[receipt | ok]] | [[a2]]
```

{% endcapture %}
{% capture notes %}

1. A unique label for this event. Use it to ask for more detail.
2. When it happened and when the collector received it. All times are on one day in UTC, the shared time standard.
3. The shop application made this observation. Other writers are `id` for sign-in and `mail` for email.
4. The account and a device label. The shop uses `lea` as a short name for Lea’s account. `new` means an unfamiliar device in this exercise. Neither field identifies a human with certainty.
5. The operation and outcome. For a receipt, `ok` means the application served the receipt.
6. A **session** groups requests made under one sign-in. This label is safe to log. The secret that lets a browser make requests is deliberately absent.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

### Cross out rows by hand

Here are all the receipt events, with some columns left out.

| ID | Time | Account | Device | Result | Session |
| --- | --- | --- | --- | --- | --- |
| e02 | 08:52 | lea | laptop | ok | a1 |
| e12 | 09:06 | lea | new | ok | a2 |
| e14 | 09:08 | lea | new | denied | a2 |
| e19 | 09:20 | mia | kiosk | ok | m1 |
| e20 | 09:21 | lea | laptop | ok | a1 |

Remove Mia, both laptop rows and the denied request. Only e12 remains. Tell Lea that the application served a receipt under her account from the unfamiliar device. You still need the receipt number. You also need to ask whether Lea recognises the device.

### Try the filter

{% include viz.html type="security-evidence" mode="receipts" title="Which receipt requests match?" %}

1. Leave **Account** on **Lea**, **Device** on **New** and **Result** on **OK**. Use the next-step button once per condition. Predict how many rows remain after each step. You should see four, then two, then one.
2. Change **Result** to **Any result**. Play to the end. The count doubles. Write down how many successful reads you can still support.
3. Set **Account** to **Mia**, keep **New**, and play again. Does an empty answer mean Mia never looked at a receipt? Change **Device** to **Kiosk** to check.

<details class="check" markdown="1">
<summary>Explain the changing counts</summary>

The first pass keeps e12. The second adds e14, a refusal. Both answers support one successful read from the unfamiliar device. In the last pass Mia has no new-device receipt here, but e19 shows a successful read on the kiosk. A filter answers the question you wrote, including conditions you may have forgotten to remove.

</details>

### Teach the machine the same rule

A **query** is a question written so the database can answer it. SQL is the language. Copy the whole line, including the two kinds of straight quotes.

```bash
python3 harbor.py "SELECT id, at, sid FROM events WHERE actor='lea' AND device='new' AND action='receipt' AND result='ok'"
```

`FROM` picks the pile. `WHERE` throws out rows. `AND` means every test must pass on the same row. `SELECT` chooses which columns to display. Expect `e12 | 09:06 | a2`. Remove the last test and e14 comes back. The computer is answering a slightly different question.

```bash
python3 harbor.py "SELECT object, destination, bytes_sent FROM effects WHERE event='e12'"
```

A byte is a unit of digital information. The second table records selected effects. `R4 | new | 1200` means the application reports sending 1,200 bytes for R4. We have evidence of delivery from the sender's perspective. We cannot tell who read the screen. Missing effects rows mean unknown unless you know that every operation of interest produces one.

### Keep a notebook

Use four columns headed *observation*, *possible explanation*, *next check* and *decision*. Put event IDs beside facts. For e12 one explanation is a replacement phone. Ask Lea via her existing verified contact. If she denies the activity, start the account response process and preserve the session history. Never ask her to send a password.

## Practise

Find every event labelled a2 in time order. Before running anything predict whether this will include the later forwarding of a message by an automatic rule.

<details class="check" markdown="1">
<summary>Compare your work</summary>

```bash
python3 harbor.py "SELECT at, id, action, result FROM events WHERE sid='a2' ORDER BY at, id"
```

Expect e09, e10, e11, e12, e13 and e14. `ORDER BY` sorts first by event time, then by ID for ties. The later forward e15 runs as `rule7` without a session. Following a session alone loses actions performed on its behalf. Inspect `python3 harbor.py effects` and find the object created by e10.

</details>

Count events from each writer. Check your totals against the number you began with.

<details class="check" markdown="1">
<summary>Compare your work</summary>

```bash
python3 harbor.py "SELECT source, count(*) FROM events GROUP BY source ORDER BY source"
```

`GROUP BY` makes one pile per writer. `count(*)` counts rows in each pile. You get app 6, id 11 and mail 3. If the total is smaller than twenty, look for a leftover filter. If the terminal says "no such column", compare your spelling with the table list.

</details>

## Check yourself

{% include drill.html id="harbor-lab" %}
