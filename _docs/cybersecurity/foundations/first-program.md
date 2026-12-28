---
title: "Read and change your first program"
kind: playbook
description: "Follow a small Python investigation, make a prediction and turn it into a test that can tell you when you are wrong."
level: Beginner
time: 18 min
lab: harbor
prereqs:
  - /cybersecurity/foundations/lab/
next:
  - /cybersecurity/foundations/inventory/
---

## The situation

You have found e12 in the shop's log. A colleague asks for the same check every morning. You can show her which rows to cross out. How do you make sure she gets exactly the same answer?

## The way through

### Start with one line you can change

Follow [the lab setup](/cybersecurity/foundations/lab/). Open a plain text editor such as Notepad or an editor in plain text mode. Save the following as `check.py` in your harbor folder. Keep the spaces at the beginning of lines. On Windows select All files when saving so the editor does not add `.txt`.

```python
if __name__ == "__main__":
    device = "new"
    print(device == "laptop")
```

Run `python3 check.py` in the terminal, or `py -3 check.py` on Windows. The first line means "run this part when I start this file directly". A single equals sign gives a name a value. Two equals signs ask whether values agree. The computer prints `False`. Change `new` to `laptop`, save, and run again. You should see `True`.

A **boolean** is one of those two answers. You will use booleans to describe a permission, a refusal or an alert. An `if` line ending in a colon controls the indented lines beneath it. If Python reports an indentation error, look for a missing block of four spaces. Copy each complete example into a fresh file or replace the entire contents of `check.py`.

### Walk a list one row at a time

```python
if __name__ == "__main__":
    events = [("e12", "ok"), ("e14", "denied")]
    for label, result in events:
        print(label, result == "ok")
```

Square brackets hold a list. Each pair in parentheses is a tuple, a small ordered bundle. Put your finger on the first pair. In this trip around the `for` loop, label means e12 and result means ok. Read the indented line aloud. Now repeat for the second pair. Expect `e12 True` and `e14 False`. Change the order of the pairs and predict the output before running.

### Give a rule a name

A **function** groups a calculation under a name. It accepts inputs and returns a result. A dictionary stores values under keys so you can ask for `event["result"]` instead of remembering a position.

```python
def review(event):
    return event["device"] == "new" and event["result"] == "ok"

if __name__ == "__main__":
    event = {"id": "e12", "device": "new", "result": "ok"}
    print(event["id"], review(event))
    assert review(event)
    event["result"] = "denied"
    assert not review(event)
```

The printed result is `e12 True`. The word `and` requires both comparisons to pass. An **assertion** stops the program if a prediction fails. The first asserts that this example belongs in the review queue. The second checks that changing only the result removes it. Replace `and` with `or`. The second assertion now fails because the device still matches. Read the last line of the error first, then the line of code it names. Restore `and`.

Assertions here are tests. They can be switched off in Python and must never be the only thing enforcing real access decisions.

### Replace the toy rows with Harbor's table

```python
import harbor

if __name__ == "__main__":
    db = harbor.database()
    rows = db.execute("SELECT id, device, result FROM events WHERE action='receipt'")
    selected = []
    for label, device, result in rows:
        if device == "new" and result == "ok":
            selected.append(label)
    print(selected)
    assert selected == ["e12"]
```

`import` makes the functions in the neighbouring file available. The dot in `harbor.database()` selects one. The database gives back rows in the order of the columns you requested. `append` puts another label on the end of a list. Compare `['e12']` with your pencil answer. If Python cannot find harbor, check the files sit beside each other. Naming this program `harbor.py` would overwrite the very helper it needs.

## Practise

Find every denied receipt in the lab without filtering by device. Predict the list, then change both the condition and the final assertion.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Use `if result == "denied":` and `assert selected == ["e14"]`. Keep the SQL filter for receipts. e11 was also denied, but it concerned an export. Remove the SQL filter and use `assert sorted(selected) == ["e11", "e14"]`. Sorting here avoids depending on the order a database happens to choose.

</details>

An extra row has no result field. Should a missing value be treated as a successful operation?

<details class="check" markdown="1">
<summary>Compare your work</summary>

No. Keep missing data visible. A dictionary lookup with square brackets raises `KeyError` for an absent key. A robust program validates the fields first, records an incomplete event separately and avoids making a positive access or delivery claim. Test missing and denied as distinct cases.

</details>

## Check yourself

{% include drill.html id="harbor-first-program" %}
