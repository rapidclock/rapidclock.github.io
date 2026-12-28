---
title: "What do we actually own?"
kind: playbook
description: "Compare two incomplete lists of machines, find an unowned service and build a repair queue that stays useful."
level: Beginner
time: 12 min
prereqs:
  - /cybersecurity/foundations/lab/
next:
  - /cybersecurity/identity/messages/
---

## The situation

The shop manager says all four machines have an owner. The hosting bill lists five. Yesterday a temporary shop called preview sent data to the file server. Who gets the call if it goes wrong tonight?

## The way through

### Count from two directions

An **inventory** records what exists, why it exists, who can change it and how recently that was checked. Ask the people paying for systems, then the people who operate them. The first list often includes forgotten experiments. The second may include borrowed equipment absent from the bill.

Open the [lab](/cybersecurity/foundations/lab/) and type these lines.

```bash
python3 harbor.py assets
python3 harbor.py flows
```

`assets` contains five machine names. A *zone* groups systems with similar exposure. Here `edge` means reachable by customers, `private` means intended for staff and `recovery` holds the spare copies. Version is the release of a fictional shared component. `seen` records the last inventory confirmation.

A **flow** summarises traffic from a source to a destination. A port is a number telling the destination which service should receive it. `sent` counts bytes travelling from source to destination. Mark each machine that appears on either side of a flow. `guest` stands for a network in this table, so don't issue a missing laptop ticket for it.

### Find the two kinds of missing

```bash
python3 harbor.py "SELECT host FROM assets WHERE owner IS NULL OR seen != 'today' ORDER BY host"
```

`NULL` means no value was recorded. Use `IS NULL` because comparing an unknown to a name, even with `!=`, gives an unknown answer. The two exceptions need different treatment.

- `kiosk` has an owner and an old observation. Ask sales to check the device serial and management status. A month of silence might mean retirement or a failed reporting agent, the program that checks in with inventory.
- `preview` was seen today without an owner. Its allowed flow to `files` shows 120 bytes sent. Check the hosting account, deployment record and file access logs. A small message can request a large change. The byte count cannot tell you which file was touched.

Now reverse the comparison. `desk` sends data and has no asset row. Ask whether the billing list excludes employee devices before declaring a rogue machine. Use stable hardware or cloud resource IDs with a time interval when names can be reused.

### Make the list actionable

Draft a row for preview. Record *temporary owner = platform on call, purpose unknown, internet facing, connected to files, evidence = billing and flow record, decision due today*. Until ownership is resolved, have the authorised operator restrict unnecessary connections and keep the configuration for review. Check for legitimate preview jobs first and arrange a quick way to restore required service.

For a repeatable check, schedule a comparison after each deployment and a daily review of unknowns. A new service should arrive with an owner, data category, expiry for temporary resources, logging destination and retirement procedure. At retirement verify the name, credentials, backups and monitoring entries separately.

## Practise

List allowed sources talking to files that have no matching inventory row. Then find the case that a missing-row test overlooks.

<details class="check" markdown="1">
<summary>Compare your work</summary>

```bash
python3 harbor.py "SELECT f.src FROM flows f LEFT JOIN assets a ON f.src=a.host WHERE f.dst='files' AND f.verdict='allow' AND a.host IS NULL"
```

A `LEFT JOIN` keeps every flow and puts matching asset columns beside it. When nothing matches those columns are empty. Only `desk` remains. Preview matches a row even though its owner is missing. Change `a.host` in the last test to `a.owner` and both names appear. The letters f and a are short names for the two tables.

</details>

A machine disappears from today's bill. Can you close the retirement ticket?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Find a deletion record for the stable ID and a final owner sign-off. Check that the old name no longer directs customers there and its service account has no activity or permissions. A move to another billing account makes the same hole in the bill.

</details>

## Check yourself

{% include drill.html id="harbor-inventory" %}
