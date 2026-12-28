---
title: "Keep text separate from instructions"
kind: playbook
description: "Store an apostrophe safely, render a review literally and choose a defence for each place where data changes language."
level: Intermediate
time: 17 min
prereqs:
  - /cybersecurity/foundations/lab/
  - /cybersecurity/foundations/first-program/
next:
  - /cybersecurity/software/api/
---

## The situation

O'Neil buys a lamp engraved with the words `Blue & <Gold>`. Support sees an error when searching for the customer. The receipt page drops part of the engraving. Someone suggests banning punctuation. Which customer should have to change their name?

## The way through

### Identify the interpreter

An **interpreter** gives characters a meaning under a language's rules. A quote can be part of a surname and also mark the end of SQL text. An angle bracket can be part of an engraving and also start an HTML element. **Injection** occurs when data is allowed to change the instructions an interpreter follows.

Draw three columns on paper, *the value*, *the grammar*, *the operation*. Put O'Neil beside SQL and the engraving beside HTML. A filter at checkout cannot guess all the languages that will read these values later. Preserve legitimate text and separate it from instructions at each use.

### Make the database handle values

A **parameterised query** gives the database a fixed instruction with slots. The driver sends values for the slots. Count the slots and match each one with a value before you run this program.

```python
import sqlite3
from html import escape

def engraving(db, name):
    return db.execute(
        "SELECT words FROM orders WHERE buyer = ?", (name,)
    ).fetchall()

if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (buyer TEXT, words TEXT)")
    db.execute("INSERT INTO orders VALUES (?, ?)", ("O'Neil", "Blue & <Gold>"))
    rows = engraving(db, "O'Neil")
    assert len(rows) == 1
    assert engraving(db, "Other") == []
    words = rows[0][0]
    print(words)
    print(escape(words))
```

The comma in `(name,)` makes a one-element tuple. `fetchall` returns a list of rows. The first zero selects a row and the second selects its only field. The database keeps the original letters. The second line prints `Blue &amp; &lt;Gold&gt;`. An HTML parser reading that as ordinary element text displays the engraving literally.

Parameters represent values. A column name used for sorting is part of the instruction. Map a short set of choices such as *date* and *price* to fixed query variants. Refuse unknown choices. Keep database authority limited even when every query is correctly bound.

### Follow the value to the next reader

**Cross-site scripting** (XSS) occurs when a browser executes unintended code in a site's context. A review may be entered safely, stored safely, and only become dangerous when an internal dashboard renders it as markup. Use auto-escaping templates for their intended context or assign plain text through `textContent`. If rich content is necessary, use a maintained sanitiser configured for the permitted markup.

HTML text escaping alone is insufficient for a link destination or embedded script. Validate allowed URL schemes and destinations with a URL parser. Keep user data out of executable contexts. Introduce Content Security Policy in report-only mode first, review legitimate scripts and then enforce a narrow policy. Reports can contain sensitive URLs. Protect them and set retention limits.

### Diagnose a regression

Keep O'Neil, a non-Latin name, an empty search and the engraved phrase as test fixtures. Verify exact database round trips and visible browser text, including the staff preview. A displayed `&amp;` in place of an ampersand suggests double encoding. Store the actual text once and encode at the output boundary.

Record operation name and failure category. Avoid logging raw search text. A spike after a release may indicate poor handling of ordinary names.

## Practise

Add a second O'Neil order for a plain lamp. Predict which assertion fails. Is a database parameter enough to decide whose orders may be shown?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Add `db.execute("INSERT INTO orders VALUES (?, ?)", ("O'Neil", "Plain"))` above the call. The length check now fails because there are two rows. Names are unsuitable account identifiers. Add an owner ID column, obtain the verified account from the session and restrict the query to that ID and the intended order. Correct syntax and correct authority are separate properties.

</details>

The same engraving is printed to a plain text invoice and shown on a web page. Which representation belongs in each?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Use the original for plain text and an appropriately escaped text node for HTML. Test that both visible outputs read the same. If a later export is consumed by spreadsheet software, review that interpreter independently, including whether text cells can be treated as formulas.

</details>

## Check yourself

{% include drill.html id="harbor-inputs" %}
