---
title: Pandas
description: Cleaning, reshaping and summarising tables in Python with pandas. DataFrames and columns, boolean filtering, groupby and aggregation, safe joins, pivot tables, and the habits that keep pipelines correct.
permalink: /languages/frameworks/python/pandas/
level: Intermediate
time: 30 min
prereqs:
  - /languages/file-formats/
  - /languages/dictionaries/
next:
  - /languages/frameworks/python/numpy-scipy/
requires:
  python: [pandas]
---

## What it's for

Pandas is the standard Python tool for working with tables: a CSV export, a database query result, a log file you've parsed, a spreadsheet someone emailed you. It loads the table into a **DataFrame** and gives you operations that act on whole columns at once: clean them, compute new ones, filter rows, group and summarise, join with another table, reshape into a report. A few lines of pandas replace a page of loops and dictionaries, and run much faster, because the work happens in compiled code over arrays.

Use it for data that fits in memory (up to a few gigabytes) and for analysis, ETL scripts and reports. For data that doesn't fit, see the alternatives at the end.

## The mental model

**A DataFrame is a set of named columns that share a row index.** Each column is a **Series**: one array with one data type (`int64`, `float64`, `string`, `datetime64`, `bool`). Think "dictionary of equal-length arrays", not "list of row dictionaries". Operations are fast when they work column by column and slow when you loop over rows.

**Operations return new objects.** `df.drop_duplicates()`, `df.assign(...)`, `df.merge(...)` give you a new DataFrame and leave the original alone. You build a pipeline by reassigning (`df = df.dropna(...)`) or by chaining calls.

**Selecting rows uses a mask.** `df["revenue"] >= 40` is a Series of `True`/`False`, one per row. `df[mask]` keeps the rows where it's `True`. Combine masks with `&`, `|` and `~`, each condition in parentheses.

**`groupby` is split, apply, combine.** `df.groupby("product")` splits the rows into one group per product; `.agg(...)` computes something for each group; the result is a new table with one row per group.

**Missing values are `NaN` (or `<NA>`).** They come from empty cells, failed joins and unmatched pivots. Most functions skip them silently, which is convenient and dangerous: decide on purpose whether to drop, fill or flag them.

## A complete example

An orders export with the usual problems: stray spaces, inconsistent capitals, a duplicated row, a missing quantity, and an order from a customer who isn't in the customer file. The program cleans it, summarises revenue by product, joins it to customers safely, and builds a month-by-customer revenue table.

```python
import io

import pandas as pd

ORDERS_CSV = """order_id,customer_id,date,product,qty,unit_price
1001,c1,2026-01-03,Keyboard,1,49.00
1002,c2,2026-01-04, mouse ,2,19.50
1003,c1,2026-01-15,Monitor,1,189.00
1004,c3,2026-02-02,Mouse,1,19.50
1004,c3,2026-02-02,Mouse,1,19.50
1005,c2,2026-02-10,Keyboard,,49.00
1006,c4,2026-02-11,Monitor,2,189.00
1007,c1,2026-02-20,Mouse,3,19.50
"""

CUSTOMERS_CSV = """customer_id,name,country
c1,Ada,UK
c2,Grace,US
c3,Linus,FI
"""


def load_orders(text: str) -> pd.DataFrame:
    df = pd.read_csv(
        io.StringIO(text),
        dtype={"order_id": "int64", "customer_id": "string", "product": "string"},
        parse_dates=["date"],
    )
    # Clean text, drop exact duplicate rows, and decide what a missing
    # quantity means. Each step returns a new DataFrame.
    df = df.assign(product=df["product"].str.strip().str.title())
    df = df.drop_duplicates()
    missing = df["qty"].isna().sum()
    df = df.dropna(subset=["qty"]).astype({"qty": "int64"})
    print(f"dropped {missing} order(s) with no quantity")
    return df.assign(revenue=df["qty"] * df["unit_price"])


if __name__ == "__main__":
    orders = load_orders(ORDERS_CSV)
    print(orders[["order_id", "product", "qty", "revenue"]].to_string(index=False))

    # Boolean masks select rows; combine them with & and |.
    big = orders[(orders["revenue"] >= 40) & (orders["product"] != "Monitor")]
    print("big non-monitor orders:", big["order_id"].tolist())

    # Group, then aggregate each group into named columns.
    by_product = (
        orders.groupby("product")
        .agg(orders=("order_id", "count"), units=("qty", "sum"), revenue=("revenue", "sum"))
        .sort_values("revenue", ascending=False)
    )
    print(by_product.to_string())

    # Join to customers. validate= fails loudly if customer_id were
    # duplicated on the right; indicator= shows rows with no match.
    customers = pd.read_csv(io.StringIO(CUSTOMERS_CSV), dtype="string")
    joined = orders.merge(customers, on="customer_id", how="left",
                          validate="many_to_one", indicator=True)
    orphans = joined.loc[joined["_merge"] == "left_only", "order_id"].tolist()
    print("orders with unknown customer:", orphans)

    # Revenue per customer per month, as a table.
    joined["month"] = joined["date"].dt.strftime("%Y-%m")
    table = joined.pivot_table(index="name", columns="month", values="revenue",
                               aggfunc="sum", fill_value=0)
    print(table.to_string())
# dropped 1 order(s) with no quantity
#  order_id  product  qty  revenue
#      1001 Keyboard    1     49.0
#      1002    Mouse    2     39.0
#      1003  Monitor    1    189.0
#      1004    Mouse    1     19.5
#      1006  Monitor    2    378.0
#      1007    Mouse    3     58.5
# big non-monitor orders: [1001, 1007]
#           orders  units  revenue
# product
# Monitor        2      3    567.0
# Mouse          3      6    117.0
# Keyboard       1      1     49.0
# orders with unknown customer: [1006]
# month  2026-01  2026-02
# name
# Ada      238.0     58.5
# Grace     39.0      0.0
# Linus      0.0     19.5
```

Three decisions in that program are worth copying:

- **Types are stated when loading.** `dtype=` and `parse_dates=` stop pandas guessing. Without them, an ID column like `007` becomes the number 7, and dates stay as plain strings that sort wrongly.
- **Bad rows are counted before they're dropped.** The program says how many orders it threw away. A pipeline that silently loses 3% of its input is a pipeline nobody trusts.
- **The join checks its assumptions.** `validate="many_to_one"` raises an error if a customer ID appears twice in the customer file, which would otherwise duplicate orders and inflate every total. `indicator=True` adds a `_merge` column so unmatched orders (1006 here) are visible instead of quietly turning into `NaN`. Notice that order 1006 also vanished from the pivot table, because its `name` is missing.

## Mistakes that bite

- **Looping over rows.** `for _, row in df.iterrows()` is often 100 times slower than a column operation. Write `df["qty"] * df["unit_price"]`, use `.str` and `.dt` methods for text and dates, and `np.where` or `.map` for conditional values.
- **Chained assignment.** `df[df["qty"] > 1]["flag"] = True` sets a value on a temporary copy, and since pandas 3.0 it never changes `df`. Use one `.loc` call: `df.loc[df["qty"] > 1, "flag"] = True`.
- **`and`/`or` in masks.** `df[a > 1 and b < 2]` raises "truth value of a Series is ambiguous". Use `&` and `|`, with parentheses around each comparison.
- **Joins that multiply rows.** If the key isn't unique on the side you expect, `merge` produces every combination. Pass `validate=` and compare row counts before and after.
- **Integers turning into floats.** A missing value in an `int64` column turns the whole column into `float64` (`3` becomes `3.0`). Use the nullable `Int64` type, or drop or fill the gaps first.
- **Forgetting that `NaN` is skipped.** `sum()` and `mean()` ignore missing values, so a column that's half empty still produces a confident-looking number. Check `df.isna().sum()` early.
- **Reading everything as strings or objects.** Columns loaded as `object` use far more memory and are slow. State types when loading, and convert repeated text (country, status) to `category`.

## When to use it

Reach for pandas when you're exploring a dataset, writing a report, cleaning an export before loading it somewhere else, or doing feature engineering for a model, and the data fits comfortably in memory (as a rough rule, under a fifth of your RAM). It shines in notebooks and in batch scripts that run on a schedule.

It's a poor fit for row-at-a-time application logic (use plain objects or a database), for data larger than memory, and for long-running services where predictable memory use matters.

## Alternatives

| Option | Choose it when |
| --- | --- |
| Polars | Larger data or tighter time budgets; multi-threaded, lazy queries, a stricter API |
| DuckDB | You'd rather write SQL; it queries CSV, Parquet and DataFrames in place, very fast |
| [NumPy](/languages/frameworks/python/numpy-scipy/) | The data is a grid of numbers with no labels or mixed types |
| The `csv` module | A simple one-pass transform of a file, with no dependency |
| PySpark or Dask | The data is spread across many machines or far larger than memory |

## Check yourself

<details class="check">
<summary>Why does the example pass validate="many_to_one" to merge?</summary>
<p>Each order should match at most one customer. If customer_id were duplicated in the customer file, the merge would silently duplicate orders and inflate totals. validate turns that into an immediate error.</p>
</details>

<details class="check">
<summary>df[df["qty"] > 1]["flag"] = True runs without error. Did df change?</summary>
<p>No. The first selection makes a temporary DataFrame and the assignment changes that. Use df.loc[df["qty"] > 1, "flag"] = True to change df itself.</p>
</details>

<details class="check">
<summary>A column of order counts suddenly shows 3.0 instead of 3. What happened?</summary>
<p>Some row has a missing value. NaN is a float, so the whole int64 column became float64. Use the nullable Int64 type, or deal with the missing rows first.</p>
</details>
