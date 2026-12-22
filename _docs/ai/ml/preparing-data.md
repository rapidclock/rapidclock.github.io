---
title: "Preparing Data"
description: "A model can only be as good as the table it is given. Take two hundred messy flat listings to clean numbers a model can use, learn which steps every model needs and which only some do, and measure what the preparation was worth."
level: Beginner
time: 20 min
prereqs:
  - /ai/ml/linear-regression/
next:
  - /ai/llms/training-data/
---

## The problem

[Linear Regression](/ai/ml/linear-regression/) fitted a line to a tidy table. Real tables are not tidy. Scrape two hundred flat listings and some sizes are missing, one flat is 7,400 square metres because someone mistyped 74, one rent is −1 because a form used it for "unknown", a few listings appear twice, and one column is the word "north". Hand that to gradient descent as it is and the result is worse than guessing the average. The algorithm is rarely the problem. The table is.

## Building the idea

### Step 1: Look before you touch

Print the range of every column and count the gaps. An impossible minimum or maximum is the quickest way to find placeholder values and typos.

### Step 2: Clean, with a different treatment for each fault

An exact duplicate teaches nothing new and can land in both the training and the test set: keep one copy. A row whose label is impossible cannot be learned from: drop it. A row with one impossible feature still has a good label and other good features: keep it and mark the bad value as missing. Dropping every imperfect row is the lazy option and throws away too much.

### Step 3: Split before you compute anything

Shuffle, then set the test rows aside ([Learning from Data](/ai/ml/learning-from-data/)). From here on, any number computed from data, such as an average to fill gaps with, comes from the training rows only. If test rows influence the preparation, information about them reaches the model. That is **leakage**, and it makes results look better than they will be in use.

### Step 4: Fill the gaps

Replacing a missing value with a typical one is **imputation**. Use the median, which one wild value cannot drag. Add a column that says "this value was filled in", so the model can treat invented sizes differently from measured ones.

### Step 5: Turn names into numbers

A column whose values are names from a fixed set is **categorical**. A model cannot multiply by the word "north", and numbering the districts 1, 2, 3 would claim that south is three times centre. Give each possible value its own column holding 0 or 1: **one-hot encoding**.

### Step 6: Put the columns on the same scale

Size runs from 30 to 120 and rooms from 1 to 5. Gradient descent takes the same size of step for every weight, so the large column dominates: a step small enough for size is far too small for rooms. Subtract each column's mean and divide by its spread, so every column is centred on 0 with a spread of 1. That is **standardisation** ([Averages, Spread and Estimates](/ai/math/spread-and-estimates/)). The program measures the difference on the test flats:

| What the model was given | Typical error |
| --- | --- |
| Nothing: always guess the average rent | 335 euros |
| Prepared features, 500 steps | 81 euros |
| Unscaled features, step size 0.1 | blows up |
| Unscaled features, step size 0.0001 | 308 euros |

### Step 7: The preparation is a recipe, learned once

The fill value, the list of categories, the means and the spreads are learned from the training rows (`fit`) and then applied unchanged to any rows (`transform`): the test set today, a new listing next month. The recipe is part of the model. Ship them together.

### Step 8: What each model needs

Not every model needs every step. This table is the map; each model's page has the detail.

| Model | Scaling | Categories | Gaps | Particular to it |
| --- | --- | --- | --- | --- |
| Linear regression ([Linear Regression](/ai/ml/linear-regression/)) | Needed for gradient descent | One-hot | Fill and flag | Outliers pull the line hard |
| Logistic regression ([Logistic Regression](/ai/ml/logistic-regression/)) | Needed | One-hot | Fill and flag | Uneven class sizes |
| SVM ([Support Vector Machines](/ai/ml/support-vector-machines/)) | Essential: it works on distances | One-hot | Fill | Labels as −1 and +1 |
| Trees and forests ([Decision Trees and Random Forests](/ai/ml/trees-and-forests/)) | Not needed | Integer codes are fine | Often handled natively | Columns that leak the answer |
| k-means and PCA ([Clustering and PCA](/ai/ml/clustering-and-pca/)) | Essential: both work on distances | One-hot, with care | Fill | No labels to check against |
| Neural networks ([Training in Practice](/ai/neural-networks/training-in-practice/)) | Needed | One-hot, or embeddings ([Embeddings](/ai/neural-networks/embeddings/)) when there are many | Fill and flag | Shuffling and batches |
| Language models ([Data for Language Models](/ai/llms/training-data/)) | Not applicable | Tokens ([Tokenization](/ai/transformers/tokenization/)) | Not applicable | Duplicates, quality, contamination |

## What people get wrong

- **"Cleaning means deleting bad rows."** Deleting is one tool. A row with one bad value still carries a good label and other good features. Mark the bad value missing and keep the row.
- **"Preparation is done once, before the split."** Anything computed from data, a median, a mean, a list of categories, must come from the training rows alone. Computed over everything, it leaks the test set.
- **"Filling a gap fixes it."** It lets the model run. The filled value is a guess, and the flag column is how the model knows.
- **"Give categories numbers: 1, 2, 3."** That tells a linear model the third district is three times the first. One column per category makes no such claim.
- **"Scaling is cosmetic."** In the table above, the same model on the same data is off by €81 with scaling and €308 without, or fails to run at all.
- **"The model is the weights."** The model is the weights *and* the recipe that prepared its inputs. Ship one without the other and the predictions are nonsense.

## Try it yourself

{% include viz.html type="data-prep" %}

The visual has two views of the same listings, taken from the program below. "The cleaning pipeline" steps eight sample rows through every stage. "What gradient descent sees" shows the loss for a model that predicts rent from size alone, `rent = w × size + b`, over its two dials, with the path gradient descent takes from `w = 0` and `b` = the average rent.

1. Step through the pipeline and say which faults were dropped, which were repaired, and why they were treated differently.
2. Switch to "What gradient descent sees" with raw features. Find any step size that does not blow up, and note the error after 500 steps.
3. Switch to standardised features and try step sizes again. The contours become circles, and a step a thousand times larger works.

## Build it by hand

**What you will have at the end.** A pipeline that takes two hundred messy listings to a clean table of numbers, and a measurement of what the preparation was worth.

**Before you start.** [Linear Regression](/ai/ml/linear-regression/). [NumPy for this track](/ai/math/numpy/), builds 2, 4 and 5.

### Build 1: Collect, and expect a mess

Real data arrives with holes, typos, placeholder values and repeats. This function fakes a scrape of flat listings and then damages it in the four usual ways.

```python
DISTRICTS = ["centre", "north", "south"]

def collect(n: int, rng: np.random.Generator) -> list[dict]:
    """Stand-in for scraping listings: flats with a size, rooms, district and monthly rent."""
    rows = []
    for _ in range(n):
        size = float(rng.uniform(30, 120))
        rooms = int(max(1, round(size / 28 + rng.normal(0, 0.5))))
        district = DISTRICTS[rng.integers(0, 3)]
        rent = 11 * size + 60 * rooms + {"centre": 350, "north": 0, "south": 120}[district] + rng.normal(0, 60)
        rows.append({"size": size, "rooms": rooms, "district": district, "rent": float(rent)})
    for i in rng.choice(n, 12, replace=False):         # real data has holes...
        rows[i]["size"] = None
    rows[3]["size"] = 7400.0                           # ...typos (74.00 entered as 7400)...
    rows[8]["rent"] = -1.0                             # ...placeholder values...
    rows += [dict(rows[20]), dict(rows[21]), dict(rows[22])]   # ...and repeats.
    return rows
```

A row is a dictionary: a number, a count, a **categorical** value (one of a fixed set of names) and the label, rent. The last lines punch twelve holes in `size`, turn one 74 into 7400, set one rent to -1, and append three copies of existing rows.

### Build 2: Clean: remove what is wrong, keep what is usable

```python
def clean(rows: list[dict]) -> list[dict]:
    seen, out = set(), []
    for r in rows:
        key = tuple(r.values())
        if key in seen:                                # exact duplicate: keep one copy
            continue
        seen.add(key)
        if r["rent"] <= 0:                             # the label itself is wrong: drop the row
            continue
        if r["size"] is not None and not 10 <= r["size"] <= 500:
            r = {**r, "size": None}                    # impossible size: treat as missing, keep the row
        out.append(r)
    return out
```

Three different faults get three different treatments. An exact duplicate teaches nothing new and would let the same flat land in both training and test sets, so one copy goes. A row whose label is impossible cannot be learned from, so it goes. A row with an impossible feature still has a good label and other good features, so it stays and the bad value is marked as missing. Dropping every imperfect row is the lazy option and usually throws away too much.

### Build 3: Split before you compute anything

```python
def split(rows: list[dict], rng: np.random.Generator, test_share: float = 0.25):
    order = rng.permutation(len(rows))                 # shuffle first: files are often sorted
    cut = int(len(rows) * (1 - test_share))
    return [rows[i] for i in order[:cut]], [rows[i] for i in order[cut:]]
```

Shuffle, then cut. From this point the test rows are locked away. Any number you compute from data, such as an average to fill gaps with, must come from the training rows only. If test rows influence the preparation, information about them reaches the model. That is **leakage**, and it makes results look better than they are.

### Build 4: Learn the recipe on the training rows

```python
class Prep:
    """Everything learned from the training rows, so the same recipe can be replayed on new rows."""

    def fit(self, rows: list[dict]) -> "Prep":
        sizes = np.array([r["size"] for r in rows if r["size"] is not None])
        self.size_fill = float(np.median(sizes))       # median: one typo cannot drag it
        self.categories = sorted({r["district"] for r in rows})
        numeric = self._numeric(rows)
        self.mean, self.std = numeric.mean(axis=0), numeric.std(axis=0)
        return self

    def _numeric(self, rows: list[dict]) -> np.ndarray:
        size = [self.size_fill if r["size"] is None else r["size"] for r in rows]
        return np.column_stack([size, [r["rooms"] for r in rows]]).astype(float)

    def transform(self, rows: list[dict]) -> np.ndarray:
        scaled = (self._numeric(rows) - self.mean) / self.std            # each column: mean 0, spread 1
        missing = np.array([[r["size"] is None] for r in rows], dtype=float)   # "size was missing" flag
        one_hot = np.array([[r["district"] == c for c in self.categories] for r in rows], dtype=float)
        return np.hstack([scaled, missing, one_hot])
```

`fit` learns four things from the training rows: a value to put in the holes, the list of categories, and each numeric column's mean and spread. `transform` applies them to any rows. Filling a gap with a typical value is **imputation**; the median is used because one wild value cannot drag it. The extra `missing` column tells the model which sizes were invented. Subtracting the mean and dividing by the spread is **standardisation**: every numeric column ends up centred on 0 with a spread of 1. A category becomes one column per possible value, with a 1 in the column that applies: **one-hot encoding**. A model cannot multiply by the word "north".

### Build 5: A model to measure with

```python
def fit_line(X: np.ndarray, y: np.ndarray, lr: float, steps: int = 500) -> tuple[np.ndarray, float]:
    """Linear regression by gradient descent, as on the linear regression page."""
    w, b = np.zeros(X.shape[1]), float(y.mean())
    for _ in range(steps):
        error = X @ w + b - y
        w -= lr * 2 * X.T @ error / len(y)
        b -= lr * 2 * error.mean()
    return w, b

def typical_error(X: np.ndarray, y: np.ndarray, w: np.ndarray, b: float) -> float:
    return float(np.sqrt(np.mean((X @ w + b - y) ** 2)))
```

The same gradient descent as [Linear Regression](/ai/ml/linear-regression/). `typical_error` is the root of the mean squared error, which is in euros and so easier to read.

### Build 6: Was it worth it?

```python
rng = np.random.default_rng(0)
raw = collect(200, rng)
rows = clean(raw)
print(f"collected {len(raw)} rows, kept {len(rows)} after cleaning; "
      f"{sum(r['size'] is None for r in rows)} have no usable size")

train, test = split(rows, rng)
y_train, y_test = (np.array([r["rent"] for r in part]) for part in (train, test))
prep = Prep().fit(train)                           # learn fill value, categories, mean, std: train only
X_train, X_test = prep.transform(train), prep.transform(test)
print(f"train {X_train.shape}, test {X_test.shape}; columns: size, rooms, size-missing, {', '.join(prep.categories)}")
print(f"scaled training columns: mean {(np.round(X_train[:, :2].mean(0), 2) + 0.0).tolist()}, spread {np.round(X_train[:, :2].std(0), 2).tolist()}")

print(f"always guess the average rent: off by {typical_error(X_test, y_test, np.zeros(6), y_train.mean()):.0f} euros")
w, b = fit_line(X_train, y_train, lr=0.1)
print(f"prepared features, 500 steps:   off by {typical_error(X_test, y_test, w, b):.0f} euros")

# The same model on unscaled numbers: size (30 to 120) swamps rooms (1 to 5).
unscale = lambda X: np.hstack([X[:, :2] * prep.std + prep.mean, X[:, 2:]])
for lr in (0.1, 0.0001):
    with np.errstate(all="ignore"):                # the first run overflows on purpose
        w, b = fit_line(unscale(X_train), y_train, lr=lr)
    error = typical_error(unscale(X_test), y_test, w, b)
    print(f"unscaled features, step size {lr}: " + (f"off by {error:.0f} euros" if np.isfinite(error) else "blows up"))
```

The baseline is to guess the average rent for every flat. Then the same model is trained on the prepared features and on the raw numbers.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
collected 203 rows, kept 199 after cleaning; 13 have no usable size
train (149, 6), test (50, 6); columns: size, rooms, size-missing, centre, north, south
scaled training columns: mean [0.0, 0.0], spread [1.0, 1.0]
always guess the average rent: off by 335 euros
prepared features, 500 steps:   off by 81 euros
unscaled features, step size 0.1: blows up
unscaled features, step size 0.0001: off by 308 euros
```

Prepared features should beat the baseline by a wide margin. The unscaled runs should either blow up or barely learn.

**Break it on purpose.** Change `not 10 <= r["size"] <= 500` to `not 10 <= r["size"] <= 50000` and run it again. These lines change:

```text
collected 203 rows, kept 199 after cleaning; 12 have no usable size
prepared features, 500 steps:   off by 160 euros
unscaled features, step size 0.0001: blows up
```

Now the flat of 7,400 m² survives cleaning. One row is enough to stretch the size column's spread, so after standardisation every normal flat is squeezed into a sliver near zero and the model can hardly tell them apart. The error doubles. One bad value can damage every row through the statistics computed from it, which is why you look at the range of every column before anything else.

### Take it further

- Fill the holes with the largest size instead of the median. The error barely moves. Why? (Look at what the `missing` column lets the model do.) Then remove that column and try again.
- Fit `Prep` on all rows instead of the training rows and compare the test error. The difference is small here; explain when it would be large.
- Make a test row with a district the training rows never contained. What does `transform` output for it, and is that reasonable?
- Rent rises with size, so sizes are skewed. Try taking `np.log` of size before standardising.
- Replace the median fill with a prediction: fit a small model that predicts size from rooms, and use it to fill the holes.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
prepare(rows):
    rows = remove exact duplicates
    rows = drop rows whose label is impossible
    mark impossible feature values as missing
    train, test = shuffle and split(rows)

    recipe = learn from train only:
        fill value for each numeric column (its median)
        the list of values of each categorical column
        mean and spread of each numeric column

    apply(recipe, any rows):
        fill gaps, add a "was missing" column
        subtract the mean, divide by the spread
        one column of 0/1 per category value
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Getting a messy table ready for a model, by hand: clean, split, fill gaps, encode, scale."""
import numpy as np

DISTRICTS = ["centre", "north", "south"]

def collect(n: int, rng: np.random.Generator) -> list[dict]:
    """Stand-in for scraping listings: flats with a size, rooms, district and monthly rent."""
    rows = []
    for _ in range(n):
        size = float(rng.uniform(30, 120))
        rooms = int(max(1, round(size / 28 + rng.normal(0, 0.5))))
        district = DISTRICTS[rng.integers(0, 3)]
        rent = 11 * size + 60 * rooms + {"centre": 350, "north": 0, "south": 120}[district] + rng.normal(0, 60)
        rows.append({"size": size, "rooms": rooms, "district": district, "rent": float(rent)})
    for i in rng.choice(n, 12, replace=False):         # real data has holes...
        rows[i]["size"] = None
    rows[3]["size"] = 7400.0                           # ...typos (74.00 entered as 7400)...
    rows[8]["rent"] = -1.0                             # ...placeholder values...
    rows += [dict(rows[20]), dict(rows[21]), dict(rows[22])]   # ...and repeats.
    return rows

def clean(rows: list[dict]) -> list[dict]:
    seen, out = set(), []
    for r in rows:
        key = tuple(r.values())
        if key in seen:                                # exact duplicate: keep one copy
            continue
        seen.add(key)
        if r["rent"] <= 0:                             # the label itself is wrong: drop the row
            continue
        if r["size"] is not None and not 10 <= r["size"] <= 500:
            r = {**r, "size": None}                    # impossible size: treat as missing, keep the row
        out.append(r)
    return out

def split(rows: list[dict], rng: np.random.Generator, test_share: float = 0.25):
    order = rng.permutation(len(rows))                 # shuffle first: files are often sorted
    cut = int(len(rows) * (1 - test_share))
    return [rows[i] for i in order[:cut]], [rows[i] for i in order[cut:]]

class Prep:
    """Everything learned from the training rows, so the same recipe can be replayed on new rows."""

    def fit(self, rows: list[dict]) -> "Prep":
        sizes = np.array([r["size"] for r in rows if r["size"] is not None])
        self.size_fill = float(np.median(sizes))       # median: one typo cannot drag it
        self.categories = sorted({r["district"] for r in rows})
        numeric = self._numeric(rows)
        self.mean, self.std = numeric.mean(axis=0), numeric.std(axis=0)
        return self

    def _numeric(self, rows: list[dict]) -> np.ndarray:
        size = [self.size_fill if r["size"] is None else r["size"] for r in rows]
        return np.column_stack([size, [r["rooms"] for r in rows]]).astype(float)

    def transform(self, rows: list[dict]) -> np.ndarray:
        scaled = (self._numeric(rows) - self.mean) / self.std            # each column: mean 0, spread 1
        missing = np.array([[r["size"] is None] for r in rows], dtype=float)   # "size was missing" flag
        one_hot = np.array([[r["district"] == c for c in self.categories] for r in rows], dtype=float)
        return np.hstack([scaled, missing, one_hot])

def fit_line(X: np.ndarray, y: np.ndarray, lr: float, steps: int = 500) -> tuple[np.ndarray, float]:
    """Linear regression by gradient descent, as on the linear regression page."""
    w, b = np.zeros(X.shape[1]), float(y.mean())
    for _ in range(steps):
        error = X @ w + b - y
        w -= lr * 2 * X.T @ error / len(y)
        b -= lr * 2 * error.mean()
    return w, b

def typical_error(X: np.ndarray, y: np.ndarray, w: np.ndarray, b: float) -> float:
    return float(np.sqrt(np.mean((X @ w + b - y) ** 2)))

def main() -> None:
    rng = np.random.default_rng(0)
    raw = collect(200, rng)
    rows = clean(raw)
    print(f"collected {len(raw)} rows, kept {len(rows)} after cleaning; "
          f"{sum(r['size'] is None for r in rows)} have no usable size")

    train, test = split(rows, rng)
    y_train, y_test = (np.array([r["rent"] for r in part]) for part in (train, test))
    prep = Prep().fit(train)                           # learn fill value, categories, mean, std: train only
    X_train, X_test = prep.transform(train), prep.transform(test)
    print(f"train {X_train.shape}, test {X_test.shape}; columns: size, rooms, size-missing, {', '.join(prep.categories)}")
    print(f"scaled training columns: mean {(np.round(X_train[:, :2].mean(0), 2) + 0.0).tolist()}, spread {np.round(X_train[:, :2].std(0), 2).tolist()}")

    print(f"always guess the average rent: off by {typical_error(X_test, y_test, np.zeros(6), y_train.mean()):.0f} euros")
    w, b = fit_line(X_train, y_train, lr=0.1)
    print(f"prepared features, 500 steps:   off by {typical_error(X_test, y_test, w, b):.0f} euros")

    # The same model on unscaled numbers: size (30 to 120) swamps rooms (1 to 5).
    unscale = lambda X: np.hstack([X[:, :2] * prep.std + prep.mean, X[:, 2:]])
    for lr in (0.1, 0.0001):
        with np.errstate(all="ignore"):                # the first run overflows on purpose
            w, b = fit_line(unscale(X_train), y_train, lr=lr)
        error = typical_error(unscale(X_test), y_test, w, b)
        print(f"unscaled features, step size {lr}: " + (f"off by {error:.0f} euros" if np.isfinite(error) else "blows up"))

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
collected 203 rows, kept 199 after cleaning; 13 have no usable size
train (149, 6), test (50, 6); columns: size, rooms, size-missing, centre, north, south
scaled training columns: mean [0.0, 0.0], spread [1.0, 1.0]
always guess the average rent: off by 335 euros
prepared features, 500 steps:   off by 81 euros
unscaled features, step size 0.1: blows up
unscaled features, step size 0.0001: off by 308 euros
```

Read the output from the top. Cleaning removed four rows: three duplicates and the row with a rent of −1. Thirteen sizes are missing: the twelve holes plus the 7,400 m² typo, which was turned into a hole rather than dropped. After `Prep`, the two numeric training columns have mean 0 and spread 1, as standardisation promises. Then the four errors: guessing the average is off by 335 euros, the prepared model by 81. The same model on raw numbers either blows up (step size 0.1) or, with a step small enough to be safe, has barely moved after 500 steps and is off by 308. Nothing about the model changed between those lines, only the table it was given.

## Where it shows up

- **Every applied machine-learning project.** Practitioners routinely report that most of their time goes on collecting and preparing data, not on models.
- **Library pipelines.** scikit-learn's `Pipeline`, `SimpleImputer`, `StandardScaler` and `OneHotEncoder` are this page's `Prep` class in production form, with the same `fit` and `transform` split.
- **Feature stores and data validation.** Production systems check the range and gap rate of every column on every new batch, because data drifts: a recipe learned last year meets values it has never seen.

## Limits

- Preparation cannot add information the data does not contain. If size was never recorded, no imputation recovers it.
- Every repair is a guess. A filled-in value is not a measurement, which is why the flag column matters.
- Choices made here can build in unfairness: dropping rows with gaps can remove one group of people far more than another. Check who was dropped.
- Tables only. Text, images and audio need their own preparation ([Data for Language Models](/ai/llms/training-data/), [Data for Image Models](/ai/images/image-training-data/), [Speech and Sound](/ai/multimodal/speech-and-sound/)).

## Check yourself

<details class="check">
<summary>Why compute the fill value and the scaling from the training rows only?</summary>
<p>If the test rows contribute, information about them reaches the model through the preparation, and the test score flatters it. In real use the model will meet rows that played no part in its preparation, so the test must be the same.</p>
</details>

<details class="check">
<summary>Why is numbering districts 1, 2, 3 worse than one-hot encoding for a linear model?</summary>
<p>A linear model multiplies the number by a weight, so it must treat district 3 as three times district 1 and district 2 as halfway between. Districts have no such order. One-hot columns give each district its own independent weight.</p>
</details>

<details class="check">
<summary>A column has one value of 7,400 among values near 70. What does standardising do to the other rows?</summary>
<p>The one huge value inflates the spread, so after dividing by it every normal row lands in a narrow band near zero. The model can barely tell normal flats apart. Find and fix the outlier first.</p>
</details>

<details class="check">
<summary>A listing has a rent of −1 and a sensible size. Another has a sensible rent and a size of 7,400. Which do you drop, and why not both?</summary>
<p>Drop the first: the label is what the model learns from, and it is unusable. Keep the second with its size marked as missing, because its rent and other features are still good information.</p>
</details>

<details class="check">
<summary>Which model in the table needs no scaling, and why?</summary>
<p>Trees and forests. A tree only asks whether a value is above or below a threshold, and that question has the same answer whatever units the column is in.</p>
</details>
