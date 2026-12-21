# Build it by hand: D1. Preparing data

Program: `code/d1_data_prep.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A pipeline that takes two hundred messy listings to a clean table of numbers, and a measurement of what the preparation was worth.

**Before you start.** L2. [NumPy for this track](m0-numpy.md), builds 2, 4 and 5.

## Build 1: Collect, and expect a mess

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

## Build 2: Clean: remove what is wrong, keep what is usable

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

## Build 3: Split before you compute anything

```python
def split(rows: list[dict], rng: np.random.Generator, test_share: float = 0.25):
    order = rng.permutation(len(rows))                 # shuffle first: files are often sorted
    cut = int(len(rows) * (1 - test_share))
    return [rows[i] for i in order[:cut]], [rows[i] for i in order[cut:]]
```

Shuffle, then cut. From this point the test rows are locked away. Any number you compute from data, such as an average to fill gaps with, must come from the training rows only. If test rows influence the preparation, information about them reaches the model. That is **leakage**, and it makes results look better than they are.

## Build 4: Learn the recipe on the training rows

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

## Build 5: A model to measure with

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

The same gradient descent as L2. `typical_error` is the root of the mean squared error, which is in euros and so easier to read.

## Build 6: Was it worth it?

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

## Check it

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

## Take it further

- Fill the holes with the largest size instead of the median. The error barely moves. Why? (Look at what the `missing` column lets the model do.) Then remove that column and try again.
- Fit `Prep` on all rows instead of the training rows and compare the test error. The difference is small here; explain when it would be large.
- Make a test row with a district the training rows never contained. What does `transform` output for it, and is that reasonable?
- Rent rises with size, so sizes are skewed. Try taking `np.log` of size before standardising.
- Replace the median fill with a prediction: fit a small model that predicts size from rooms, and use it to fill the holes.
