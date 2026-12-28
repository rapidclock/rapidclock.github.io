---
title: "Protect each API object"
kind: playbook
description: "Build and test an order handler that checks ownership, limits writable fields and keeps caches from mixing customers."
level: Intermediate
time: 18 min
prereqs:
  - /cybersecurity/identity/permissions/
  - /cybersecurity/software/inputs/
next:
  - /cybersecurity/software/files/
---

## The situation

The mobile app shows only Mia's receipt. The website shows only Lea's. A new support feature uses the same back end to fetch details and now the two customers sometimes see each other's delivery notes. The team already checks sign-in. Where should the rule live?

## The way through

### Write the access matrix

An **API** is an interface one program offers another. It may have callers you never see in the website. **Object-level authorisation** asks whether this account can use this specific record. **Field-level authorisation** asks which parts of that record it can read or change.

Make a grid before you write the handler. Here customers may edit the note on their own open receipt. Owners and prices are maintained by separate trusted processes. Staff access requires a different policy.

| Verified account | Record | Proposed change | Outcome |
| --- | --- | --- | --- |
| Lea | R4, Lea, open | note | save |
| Mia | R4, Lea, open | note | unavailable |
| Lea | R9, Mia, open | note | unavailable |
| Mia | R9, Mia, open | price | refuse |
| Lea | R4, Lea, closed | note | refuse |

### Implement only that operation

Start with a verified identity from server middleware. Fetch the record under the current account's authority. Return the same public result for a missing and an inaccessible object where existence is sensitive. Allow only the fields in this operation. Changing every submitted field automatically is often called mass assignment.

```python
def edit(rows, account, key, fields):
    row = rows.get(key)
    if not account or not row or row["owner"] != account:
        return "unavailable"
    if not row["open"] or not isinstance(fields, dict) or set(fields) != {"note"}:
        return "refuse"
    note = fields["note"]
    if not isinstance(note, str) or len(note) > 80:
        return "refuse"
    row["note"] = note
    return "save"

if __name__ == "__main__":
    rows = {
        "R4": dict(owner="lea", open=True, note="old"),
        "R9": dict(owner="mia", open=True, note="blue"),
    }
    note = {"note": "side door"}
    result = edit(rows, "lea", "R4", note)
    assert result == "save"
    result = edit(rows, "mia", "R4", {"note": "wrong"})
    assert result == "unavailable"
    result = edit(rows, "lea", "R9", note)
    assert result == "unavailable"
    result = edit(rows, "mia", "R9", {"price": 4})
    assert result == "refuse"
    for invalid in (None, ["note"], {"note": 5}, {"note": "x", "owner": "mia"}):
        result = edit(rows, "lea", "R4", invalid)
        assert result == "refuse"
        assert rows["R4"] == dict(owner="lea", open=True, note="side door")
    rows["R4"]["open"] = False
    result = edit(rows, "lea", "R4", {"note": "late"})
    assert result == "refuse"
    assert rows["R9"] == dict(owner="mia", open=True, note="blue")
    assert rows["R4"]["note"] == "side door"
    print(rows["R4"]["note"], rows["R9"]["note"])
```

Expect `side door blue`. A JSON object becomes a dictionary. A list containing the word `note` has no field to read, so check the shape before looking up keys. Perform the operation before the assertion so disabling tests cannot skip the edit. Check the returned status and the stored value. Mia's attempted note uses a different value so an accidental write to R4 would be visible. In a real database combine the owner, open status and update in a single conditional operation or appropriately isolated transaction. A check performed before a concurrent shipment closes the order may become stale.

### Find the other readers

Draw the phone, web page, bulk export and notification worker. Have each go through a policy check, including jobs that run after the owner changes. A random looking record number is useful for identifiers but says nothing about the caller's authority.

Now draw a shared **cache**, a store of previous responses, before the handler. An earlier response may be served without calling this code. Avoid shared caching of personal responses. For sensitive receipts choose an appropriate policy such as `Cache-Control: no-store`, clear prior exposed copies where possible and verify behaviour at every intermediary. A new header cannot retract yesterday's copies.

Log a stable account label, resource label, policy version, decision, response source and request ID. Alert on successful mismatches as well as unexpected patterns of refusal. Keep support overrides time-limited with a case reference.

### Reproduce a cache hit on paper and in Python

An edit changes a row. A read returns a body, which an intermediary might remember. Try the following separate program in a fresh file. Its private receipt is just a label. The deliberately simplified first policy shares a single stored response across users. The second bypasses shared storage for private replies.

```python
def read(cache, account, share):
    path = "/receipts/R4"
    if share and path in cache:
        return "hit", "unchecked", cache[path]
    if account != "lea":
        return "origin", "denied", None
    body = "R4"
    if share:
        cache[path] = body
    return "origin", "allowed", body

if __name__ == "__main__":
    for share in (True, False):
        cache = {}
        for account in ("lea", "mia", "lea"):
            result = read(cache, account, share)
            print(share, account, *result)
            if not share and account == "mia":
                assert result == ("origin", "denied", None)
            if account == "lea":
                assert result[2] == "R4"
        if not share:
            assert not cache
```

## Practise

Draw a box labelled `/receipts/R4`. For each request write the cached body, whether the owner check ran and what the client received. Start each policy with an empty box. Predict Mia’s result before running the program. Then reverse the first two callers. Why can a single successful refusal be misleading?

<details class="check" markdown="1">
<summary>Compare your work</summary>

| Policy | First Lea read | Mia read | Last Lea read |
| --- | --- | --- | --- |
| Shared by path | Origin allows and stores R4 | Hit skips owner check and returns R4 | Hit returns R4 |
| Bypass | Origin allows R4, stores nothing | Origin denies, no body | Origin allows R4 |

With Mia first, the empty box forces an owner check even under the flawed policy. Test both an empty and a populated cache. Keep a permitted read in the test so that blocking everyone cannot pass. In a real deployment purge exposed entries, verify the bypass at each intermediary and correlate the two request IDs with origin decisions. Revisit this pattern in [The missing invoice, case seven](/cybersecurity/practice/cases/).

</details>

A manager wants support to see order status without customer notes. What changes?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Add an explicitly authorised support action that projects just the status field and requires a valid case. Test its actual returned fields, including errors and exports. Stripping notes only from the staff screen leaves them in the API response.

</details>

## Check yourself

{% include drill.html id="harbor-api" %}
