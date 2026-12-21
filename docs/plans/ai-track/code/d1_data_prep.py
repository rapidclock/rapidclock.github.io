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
