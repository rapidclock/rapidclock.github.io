---
title: "Read a process tree"
kind: playbook
description: "Use parentage, file activity and signed software records to distinguish an ordinary backup from a suspicious burst of writes."
level: Intermediate
time: 16 min
prereqs:
  - /cybersecurity/endpoints/hardening/
next:
  - /cybersecurity/endpoints/patches/
---

## The situation

Two programs make hundreds of writes in a minute. One is doing the nightly backup. One appeared when a clerk opened an invoice. The backup makes more writes. Which should wake the on-call operator?

## The way through

### Turn a flat list into a family

A **process** is a running instance of a program. A process ID (PID) is a temporary number the operating system assigns. A parent process started a child. A process tree links those relationships. Start with `python3 harbor.py processes`. Treat this table as one simultaneous snapshot with writes counted over the previous minute.

```bash
python3 harbor.py "SELECT host, pid, parent, image, signer, writes FROM processes ORDER BY host, pid"
```

Draw one box per host. Inside desk put PID 1 at the top. Attach 7 and 11 below it, then 9 below 7. A line means "started", not "used the same file". On web the number 7 means something entirely different.

```text
desk  1 session                     web  7 shop
      +-- 7 viewer
      |   +-- 9 worker   380 writes
      +-- 11 backup      440 writes
```

### Make the computer draw each edge

```bash
python3 harbor.py "SELECT c.image, p.image, c.writes FROM processes c JOIN processes p ON c.host=p.host AND c.parent=p.pid WHERE c.writes > 300 ORDER BY c.pid"
```

Two copies of the same table play different roles. Take worker as child c. Look for parent number 7 on the same host. You should see worker under viewer and backup under session. Omit the host comparison and a spurious worker under shop appears. Over long periods include boot ID and creation time or a reliable unique process identifier because PIDs are recycled.

### Investigate behaviour before naming a cause

**Malware** is software acting with harmful intent. **Ransomware** can deny access to data and may accompany data theft or extortion. A count of writes alone proves neither. A signature helps identify who signed a program. An unknown signer may be an internal tool. A signed tool can still be used in a harmful way.

Ask the device team for start time, parent, verified publisher, affected file paths, user, network destinations and the approved job schedule. Compare the same viewer on a healthy station. If writes fall in a backup destination at the scheduled time and match its manifest, that supports ordinary work. Changes to many unrelated customer documents followed by failed opens raise urgency sharply.

### Collect a second view

On an authorised practice endpoint use a read-only listing. Avoid collecting full command lines by default because they can contain secrets.

```bash
ps -eo pid,ppid,user,comm
```

On Windows use PowerShell.

```powershell
Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name
```

A live listing misses exited programs. Look for central process creation events from endpoint detection and response (EDR) software or configured OS auditing. Windows Security event 4688 can record creation when auditing is enabled. A missing event without that setting says little.

If active damage is credible, involve responders and isolate affected devices using the approved management channel. Preserve evidence, protect shared storage and backups, and avoid running suspicious files. Plan recovery from a trusted build. Merely stopping the visible process cannot undo changed files or account access.

Try the [local socket exercise](/networking/tools/ss/). Match a running process to one end of a request, then watch what survives after it exits.

## Practise

Try the query without the host condition. Identify the exact false link and write a rule that prioritises investigation without labelling the worker malicious.

<details class="check" markdown="1">
<summary>Compare your work</summary>

The desk child with parent 7 matches both desk viewer and web shop. Restore host equality. Prioritise unusual viewer children with high write volume outside normal job directories. Test a legitimate document conversion alongside a harmless simulated burst. Include low-volume file changes in separate monitoring so a quiet incident can still be found.

</details>

The backup is signed and on time, but its writes suddenly include the live customer folder. Does it keep its exemption?

<details class="check" markdown="1">
<summary>Compare your work</summary>

No. Suspend any narrow suppression tied to the known destination, compare current and approved job settings, check changed files and isolate the job if damage continues. A restore run may explain the pattern. Require a matching recovery ticket before treating it as expected.

</details>

## Check yourself

{% include drill.html id="harbor-processes" %}
