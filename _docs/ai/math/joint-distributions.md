---
title: "Two Variables Together"
description: "Two uncertain quantities are more than two separate curves: how they move together decides the risk of both going wrong at once and the spread of their sum. Learn joint, marginal and conditional distributions, covariance, the variance of a sum, and the covariance matrix."
level: Beginner
time: 25 min
math: true
prereqs:
  - /ai/math/continuous-distributions/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/math/markov-chains/
  - /ai/monte-carlo/sampling-from-distributions/
---

## The problem

A project has two tasks, A and B. From past projects you know each one well: it takes 10 days on average with a spread of 3 days, and it runs past 13.84 days one time in ten.

Your manager asks two things. How likely is it that *both* tasks run late? And how uncertain is the total, A + B?

You know the answers for independent quantities. From [Probability](/ai/math/probability/), "and" multiplies: 0.1 × 0.1 = 0.01, one project in a hundred. From [Averages, Spread and Estimates](/ai/math/spread-and-estimates/), variances add: 9 + 9 = 18, a spread of 4.24 days.

Then you look at the records. Both tasks ran late in nearly 6% of projects, not 1%. The total's spread was 5.7 days, not 4.2.

Nothing was wrong with either task's numbers. The two tasks are done by the same team, against the same unclear requirements. When one runs long, the other usually does too. Each curve was right, and **the two curves together said nothing about that link**.

So the question for this page: **how do you describe two uncertain quantities at once, and what does the link between them do to "both" and to "the total"?**

## Building the idea

### Step 1: A joint distribution is a table, or a cloud

Start with a case small enough to count. A thousand deliveries, sorted two ways at once: weekday or weekend, on time or late.

| | On time | Late | Total |
| --- | --- | --- | --- |
| **Weekday** | 640 | 60 | 700 |
| **Weekend** | 210 | 90 | 300 |
| **Total** | 850 | 150 | 1,000 |

Divide by 1,000 and the four inner cells are the **joint distribution**: the probability of each *pair* of outcomes. P(weekend and late) = 0.09.

For two continuous quantities, such as the durations of task A and task B, there are no cells. Plot each past project as a dot, A across and B up, and you get a cloud. The cloud is the joint distribution. Where the dots are dense, that pair of values is likely. The probability of any region is the share of dots that fall inside it. (Formally there is a joint density, a hill over the plane whose *volume* over a region is the probability. Counting dots in the region is the same idea and all you will need.)

### Step 2: Marginals forget one variable, and lose the link

Add along a row of the table and the lateness disappears: P(weekend) = 0.30. Add down a column and the day disappears: P(late) = 0.15. These totals sit in the margins of the table, which is where the name **marginal distribution** comes from. A marginal is the distribution of one quantity with the other ignored.

For the cloud, squash every dot onto the horizontal axis and you get task A's own curve. Squash onto the vertical axis for task B's.

Here is the fact that caused the trouble in the problem. **Many different clouds have the same two marginals.** The program builds two. In both, each task has mean 10 and spread 3 and is late 10% of the time. (The label rho, written ρ, is the strength of the link between the tasks, from 0 for none to 1 for complete. Step 4 defines it.)

```text
rho 0.0: each task late 10% of the time (0.100, 0.100); both late 0.0101
rho 0.8: each task late 10% of the time (0.100, 0.100); both late 0.0566
```

Same marginals. In the first cloud the tasks are independent and both are late 1% of the time. In the second they are linked, and both are late 5.7% of the time, nearly six times as often. You cannot recover the joint distribution from the marginals. The link is extra information, and it has to be measured or modelled separately.

### Step 3: Conditionals are slices

Go back to the table and look only at the weekend row. Of 300 weekend deliveries, 90 were late: P(late given weekend) = 0.30. On weekdays it is 60 of 700, about 0.086. This is the conditional probability from [Probability](/ai/math/probability/): shrink the world to one row, then count.

The cloud works the same way. To get the distribution of B **given** that A took about 13 days, keep only the dots in a thin vertical band around A = 13, and look at where those dots sit vertically. That is a **conditional distribution**: slice, then look only at the slice. Because you threw the other dots away, the slice's shares must be rescaled to add up to 1 again, which counting within the slice does automatically.

```text
task A took about  7 days (16228 cases): task B mean  7.63, spread 1.78
task A took about 10 days (26440 cases): task B mean 10.01, spread 1.79
task A took about 13 days (16259 cases): task B mean 12.39, spread 1.79
slope of the conditional mean: 0.80 days of B per day of A; spread left over: 1.80
```

Three things to read from this, all for the linked cloud.

- **The slice moves.** When A took 7 days, B averaged 7.6. When A took 13, B averaged 12.4. Knowing A shifts what you expect of B. For independent quantities every slice would look the same.
- **The slice is narrower.** B's overall spread is 3 days. Inside any slice it is 1.8. Knowing A removes part of the uncertainty about B.
- **The conditional mean moves along a straight line** here, by 0.8 days of B for each extra day of A. Step 4 says where that 0.8 comes from.

For a bell-shaped cloud like this one, all three have a formula. Write μ_A and μ_B for the two means, σ_A and σ_B for the two spreads, and ρ for the strength of the link (0.8 here; Step 4 defines it). Then the slice at A = a is itself a bell curve, with

$$\text{mean} = \mu_B + \rho\,\frac{\sigma_B}{\sigma_A}\,(a - \mu_A), \qquad \text{spread} = \sigma_B\sqrt{1 - \rho^2}$$

Here the mean is 10 + 0.8 × (a − 10), which gives 7.6 at a = 7 and 12.4 at a = 13, as measured. The spread is 3 × √(1 − 0.64) = 1.8, the same for every slice. With ρ = 0 the slice is B's own curve: knowing A tells you nothing. As ρ approaches +1 or −1 the slice narrows to a point: knowing A tells you everything. [Gibbs Sampling](/ai/monte-carlo/gibbs-sampling/) is built on this rule.

Slicing also runs in reverse. The share of projects with A near a *and* B near b is the share with A near a, times the share of those that have B near b:

$$\text{joint} = \text{marginal} \times \text{conditional}$$

This is the chain rule from [Probability](/ai/math/probability/) applied to a cloud. It means a pair can be drawn in two moves: draw A from its own curve, then draw B from the slice at that A.

### Step 4: Covariance measures the link

You met **correlation** in [Averages, Spread and Estimates](/ai/math/spread-and-estimates/): standardise both quantities, multiply pair by pair, average. Do the same without standardising, and you have the **covariance**:

$$\mathrm{Cov}(X, Y) = \text{the average of } (x - \bar{x})(y - \bar{y})$$

When both are above their means together, or below together, the products are positive and so is the covariance. When one tends to be high while the other is low, it is negative. When there is no pattern, the products cancel and it is near zero.

Its unit is awkward (days times days), so people quote the correlation, which is the covariance divided by both spreads and always lies between −1 and +1:

$$\rho = \frac{\mathrm{Cov}(X, Y)}{\sigma_X\,\sigma_Y}$$

For the linked tasks the covariance is 7.2 and the correlation is 7.2 / (3 × 3) = 0.8. Note the special case: the covariance of a quantity with itself is its variance.

The slope in Step 3 comes from the same number: **slope = covariance ÷ variance of the thing you know**, here 7.2 / 9 = 0.8. This is the line that [Linear Regression](/ai/ml/linear-regression/) fits, arrived at from a different direction. Several Monte Carlo methods use exactly this slope.

### Step 5: The spread of a sum depends on the link

Now the manager's second question. For independent quantities, variances add. In general there is one more term:

$$\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y)$$

The reason is visible in the cloud. With a positive link, a high A usually comes with a high B, so the sums are pushed further out in both directions. With a negative link, a high A is usually offset by a low B, and the sum barely moves.

The formula itself takes two lines. Write a for how far x is from its mean and b for how far y is from its mean. The sum is then a + b from *its* mean, and (a + b)² = a² + b² + 2ab. Average each term over all the pairs: the average of a² is Var(X), the average of b² is Var(Y), and the average of ab is the covariance.

For a difference the sign of the last term flips:

$$\mathrm{Var}(X - Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) - 2\,\mathrm{Cov}(X, Y)$$

```text
  rho    cov  spread of A+B   rule  spread of A-B   rule
 -0.8  -7.20           1.90   1.90           5.69   5.69
  0.0   0.01           4.25   4.25           4.24   4.24
  0.8   7.18           5.69   5.69           1.90   1.90
```

Each "rule" column is the formula and the column to its left is measured from 400,000 simulated projects. Read the table as three different worlds with the same two tasks:

- **Negative link (−0.8):** the total has a spread of only 1.9 days. This is why a portfolio of investments that move in opposite directions is safer than either alone. It is called hedging or diversification.
- **No link:** 4.24 days, the familiar "variances add".
- **Positive link (+0.8):** 5.69 days. Shared causes make totals more uncertain, and plans that assume independence are too confident.

The last column tells the opposite story, and it matters just as much. With a strong positive link, the spread of the **difference** drops to 1.9. If you want to know whether design A is better than design B, test both on the *same* cases: what the cases have in common cancels in the subtraction. Paired comparisons in evaluation and "common random numbers" in simulation both rest on this line.

With scale factors a and b the general rule is:

$$\mathrm{Var}(aX + bY) = a^2\,\mathrm{Var}(X) + b^2\,\mathrm{Var}(Y) + 2ab\,\mathrm{Cov}(X, Y)$$

### Step 6: Many variables: the covariance matrix

With three tasks there are three variances and three pairwise covariances. Put them in a table with one row and one column per task. The entry in row i, column j is the covariance of task i with task j, so the diagonal holds the variances. This is the **covariance matrix**, written Σ (a capital sigma, not a sum sign here).

```text
covariance matrix:
[[ 9.   7.2  0. ]
 [ 7.2  9.   0. ]
 [ 0.   0.  25. ]]
```

Tasks A and B are linked (7.2). Task C is longer, with variance 25, and independent of both (0).

The matrix answers the "spread of a total" question for any weighted sum at once. If w is the vector of weights, the variance of the weighted sum is

$$\mathrm{Var}(w \cdot X) = w^\top \Sigma\, w$$

which is the two-variable rule written with the matrix product from [Matrices](/ai/math/vectors-and-matrices/): every pair of variables contributes its covariance times both weights.

```text
spread of the total: measured 7.58, from the matrix 7.58, wrongly assuming no links 6.56
```

The matrix gives 7.58 days and so does the simulation. Ignoring the off-diagonal entries gives 6.56, which is 13% too confident.

The program also shows where a correlated pair can come *from*. Take two independent standard bell-curve draws, z₁ and z₂, and form

$$\rho\,z_1 + \sqrt{1 - \rho^2}\;z_2$$

This new quantity is part z₁ and part fresh noise. It has spread 1, by the last rule of Step 5: its variance is ρ² + (1 − ρ²) = 1, with no covariance term because z₁ and z₂ are independent. And it has correlation ρ with z₁: its covariance with z₁ is ρ times the variance of z₁, which is ρ, because the fresh noise is unrelated to z₁. That one line is how simulations manufacture linked inputs, and [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/) extends it to any number of variables.

### Step 7: Zero correlation is not independence

Correlation measures only the *straight-line* part of a link. Take u uniform between −1 and 1, and let v = u². Then v is completely determined by u, yet:

```text
correlation of u and u squared: +0.002; yet when |u| > 0.9, u squared averages 0.90 against 0.33 overall
```

The correlation is zero, because v goes up on both sides of u = 0 and the two halves cancel. But when |u| is above 0.9, v averages 0.90 against 0.33 overall. They are as dependent as two quantities can be.

**Independent** means every slice looks the same as the whole: knowing one tells you nothing at all about the other. That implies zero correlation. The reverse does not hold.

### Step 8: Split, then recombine

The last tool turns a hard average into easy ones. Split the cases into groups, average within each group, then average the group averages, weighted by how common each group is. From the table in Step 1:

$$P(\text{late}) = 0.7 \times 0.086 + 0.3 \times 0.300 = 0.15$$

In general, **the overall mean is the weighted average of the conditional means**:

$$\mathbb{E}[Y] = \sum_{\text{groups}} P(\text{group}) \times \mathbb{E}[Y \mid \text{group}]$$

The variance splits too, into two parts that add:

$$\mathrm{Var}(Y) = \text{the average of the group variances} + \text{the variance of the group means}$$

```text
mean: weekday 28.3, weekend 42.3, weighted 32.5, all the data 32.5
variance: within the groups 103.3 + between the groups 40.8 = 144.2, all the data 144.2
```

Delivery times vary for two reasons. Within weekdays, and within weekends, times scatter around that group's own mean: the **within-group variance**, 103. And the two group means differ from each other: the **between-group variance**, 41. Together they are the whole variance, 144.

This split is the engine behind two Monte Carlo methods. If you can fix how many samples come from each group, the between-group part of the noise vanishes (stratified sampling). If you can *calculate* a conditional mean exactly and only simulate the rest, the within-group part vanishes (conditioning).

## What people get wrong

- **"I know both distributions, so I know everything."** You know the marginals. The link between them is separate information, and it decides the risk of both going wrong together.
- **"Variances add."** Only for independent quantities. Otherwise add twice the covariance, which can make the total much more uncertain or much less.
- **"A difference of two noisy things is noisier still."** Not if they have a strong positive link. (With equal spreads, a correlation above 0.5 is enough.) Then the shared part cancels, and a paired comparison can be several times sharper than either measurement.
- **"Zero correlation means unrelated."** It means no straight-line relationship. A curved one, like v = u², can be perfect and still have zero correlation.
- **"Conditioning on something changes only the mean."** It usually narrows the spread as well. That narrowing is the information gained.
- **"P(B given A) is a property of B."** It is a property of the pair. Change the link and the same slice gives a different answer.

## Try it yourself

{% include viz.html type="joint-cloud" %}

Five hundred past projects, each a dot: task A's duration across, task B's up. The bars on the right are task B's distribution. (The bars and all the numbers count 20,000 projects. The 500 dots are a small sample of them, so a count of the dots gives only a rough share.)

1. Step through the four frames with the correlation at 0.8.
2. On the second frame, drag **correlation** from 0.8 to 0 to −0.8. The cloud changes completely. The bars on the right, B's own curve, do not.
3. On the third frame, drag **slice: task A took** from 7 to 13. With correlation 0.8 the amber bars slide upward. Set correlation to 0 and drag again: now they stay put.
4. On the last frame, read **both late** and the two spreads at correlation 0.8, 0 and −0.8, and compare them with the table in Step 5.
5. Find the correlation at which both tasks are almost never late together.

## Build it by hand

**What you will have at the end.** A 90-line program that builds linked and unlinked pairs with the same marginals, slices a cloud, checks the rules for sums and differences against simulation, builds a covariance matrix, and splits a variance into within and between.

**Before you start.** [Distributions as Curves](/ai/math/continuous-distributions/), and matrix-times-vector from [Matrices](/ai/math/vectors-and-matrices/).

### Build 1: A pair with a chosen link

```python
def linked_pair(rho: float, size: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two task durations in days, each with mean 10 and spread 3, with correlation rho."""
    z1 = rng.normal(size=size)
    z2 = rng.normal(size=size)
    shared = rho * z1 + np.sqrt(1 - rho**2) * z2      # part z1, part fresh noise
    return 10 + 3 * z1, 10 + 3 * shared
```

`z1` and `z2` are independent bell-curve draws. `shared` mixes them: a share `rho` of `z1` and enough fresh noise to bring the spread back to exactly 1 (the squares of the two weights add up to 1). Scaling by 3 and shifting by 10 gives both tasks a spread of 3 and a mean of 10, whatever `rho` is.

### Build 2: Covariance and correlation

```python
def covariance(x: np.ndarray, y: np.ndarray) -> float:
    """Average product of the two distances from the mean."""
    return float(np.mean((x - x.mean()) * (y - y.mean())))


def correlation(x: np.ndarray, y: np.ndarray) -> float:
    return covariance(x, y) / (x.std() * y.std())
```

Subtract each mean, multiply pair by pair, average. Dividing by both spreads gives the correlation.

### Build 3: A joint table

```python
# 1. A joint table: 1,000 deliveries by day type and lateness.
counts = np.array([[640, 60],      # weekday: on time, late
                   [210, 90]])     # weekend: on time, late
joint = counts / counts.sum()
day = joint.sum(axis=1)            # marginal: ignore lateness
late = joint.sum(axis=0)           # marginal: ignore the day
late_given_day = joint[:, 1] / day
print(f"P(weekend) = {day[1]:.2f}, P(late) = {late[1]:.2f}, P(weekend and late) = {joint[1, 1]:.2f}")
print(f"P(late | weekday) = {late_given_day[0]:.3f}, P(late | weekend) = {late_given_day[1]:.3f}")
print(f"average of the conditionals, weighted by how common each day is: {day @ late_given_day:.2f}")
```

`joint.sum(axis=1)` adds along rows to get the day marginal, and `axis=0` adds down columns for the lateness marginal. A conditional is a joint cell divided by the marginal of what is given. The last line recombines the two conditionals with a dot product.

### Build 4: Same marginals, different clouds

```python
rng = np.random.default_rng(0)
n = 400_000

# 2. Two clouds with the same two curves and different links.
for rho in (0.0, 0.8):
    x, y = linked_pair(rho, n, rng)
    both_late = np.mean((x > 13.84) & (y > 13.84))
    print(f"rho {rho:.1f}: each task late 10% of the time ({np.mean(x > 13.84):.3f}, {np.mean(y > 13.84):.3f}); both late {both_late:.4f}")
```

`(x > 13.84) & (y > 13.84)` is true where both tasks are late, and the mean of a true/false array is a share. 13.84 is the 90th percentile of one task: 10 + 1.28 × 3. (1.28 is the 90th percentile of the bell curve with mean 0 and spread 1.)

### Build 5: Slice for a conditional

```python
# 3. Conditional: slice the cloud where x is near a value, and look only at those points.
x, y = linked_pair(0.8, n, rng)
for at in (7, 10, 13):
    inside = np.abs(x - at) < 0.25
    print(f"task A took about {at:2d} days ({inside.sum():5d} cases): task B mean {y[inside].mean():5.2f}, spread {y[inside].std():.2f}")
slope = covariance(x, y) / x.var()
print(f"slope of the conditional mean: {slope:.2f} days of B per day of A; spread left over: {3 * np.sqrt(1 - 0.8**2):.2f}")
```

`inside` picks the projects whose task A was within a quarter-day of the chosen value. Indexing `y[inside]` keeps only their B values. With 400,000 projects, each slice still holds over 16,000.

### Build 6: Sums, differences and the matrix

```python
# 4. The spread of a sum and of a difference depends on the link.
print(f"{'rho':>5s} {'cov':>6s} {'spread of A+B':>14s} {'rule':>6s} {'spread of A-B':>14s} {'rule':>6s}")
for rho in (-0.8, 0.0, 0.8):
    x, y = linked_pair(rho, n, rng)
    c = covariance(x, y)
    plus = np.sqrt(x.var() + y.var() + 2 * c)
    minus = np.sqrt(x.var() + y.var() - 2 * c)
    print(f"{rho:5.1f} {c:6.2f} {(x + y).std():14.2f} {plus:6.2f} {(x - y).std():14.2f} {minus:6.2f}")
```

For each link the spread is measured directly from the sums and differences, then computed from the rule.

```python
# 5. Three tasks: the covariance matrix, and the spread of any weighted sum.
z = rng.normal(size=(n, 3))
a = 10 + 3 * z[:, 0]
b = 10 + 3 * (0.8 * z[:, 0] + 0.6 * z[:, 1])
c3 = 20 + 5 * z[:, 2]
tasks = np.column_stack([a, b, c3])
sigma = np.cov(tasks, rowvar=False)
print("covariance matrix:")
print(np.round(sigma, 1) + 0.0)
w = np.array([1.0, 1.0, 1.0])
print(f"spread of the total: measured {tasks.sum(axis=1).std():.2f}, from the matrix {np.sqrt(w @ sigma @ w):.2f}, wrongly assuming no links {np.sqrt(np.trace(sigma)):.2f}")
```

`np.cov(..., rowvar=False)` treats each column as a variable and returns the covariance matrix. (Adding 0.0 turns a rounded −0 into 0.) `w @ sigma @ w` is the variance of the weighted sum. `np.trace` adds only the diagonal, which is what "assume independence" amounts to.

### Build 7: Two warnings and a split

```python
# 6. Zero correlation is not independence.
u = rng.uniform(-1, 1, n)
v = u**2
print(f"correlation of u and u squared: {correlation(u, v):+.3f}; yet when |u| > 0.9, u squared averages {v[np.abs(u) > 0.9].mean():.2f} against {v.mean():.2f} overall")
```

```python
# 7. Split, then recombine: the mean and the variance of a mixture of groups.
weekday = rng.lognormal(3.3, 0.3, 700_000)
weekend = rng.lognormal(3.7, 0.3, 300_000)
everything = np.concatenate([weekday, weekend])
means = np.array([weekday.mean(), weekend.mean()])
variances = np.array([weekday.var(), weekend.var()])
share = np.array([0.7, 0.3])
overall = share @ means
within = share @ variances
between = share @ (means - overall) ** 2
print(f"mean: weekday {means[0]:.1f}, weekend {means[1]:.1f}, weighted {overall:.1f}, all the data {everything.mean():.1f}")
print(f"variance: within the groups {within:.1f} + between the groups {between:.1f} = {within + between:.1f}, all the data {everything.var():.1f}")
```

Two groups with different means are pooled. `share @ means` is the weighted average of conditional means; `within` and `between` are the two parts of the variance.

### Check it

Run the complete program. It prints:

```text
P(weekend) = 0.30, P(late) = 0.15, P(weekend and late) = 0.09
P(late | weekday) = 0.086, P(late | weekend) = 0.300
average of the conditionals, weighted by how common each day is: 0.15
rho 0.0: each task late 10% of the time (0.100, 0.100); both late 0.0101
rho 0.8: each task late 10% of the time (0.100, 0.100); both late 0.0566
task A took about  7 days (16228 cases): task B mean  7.63, spread 1.78
task A took about 10 days (26440 cases): task B mean 10.01, spread 1.79
task A took about 13 days (16259 cases): task B mean 12.39, spread 1.79
slope of the conditional mean: 0.80 days of B per day of A; spread left over: 1.80
  rho    cov  spread of A+B   rule  spread of A-B   rule
 -0.8  -7.20           1.90   1.90           5.69   5.69
  0.0   0.01           4.25   4.25           4.24   4.24
  0.8   7.18           5.69   5.69           1.90   1.90
covariance matrix:
[[ 9.   7.2  0. ]
 [ 7.2  9.   0. ]
 [ 0.   0.  25. ]]
spread of the total: measured 7.58, from the matrix 7.58, wrongly assuming no links 6.56
correlation of u and u squared: +0.002; yet when |u| > 0.9, u squared averages 0.90 against 0.33 overall
mean: weekday 28.3, weekend 42.3, weighted 32.5, all the data 32.5
variance: within the groups 103.3 + between the groups 40.8 = 144.2, all the data 144.2
```

- Lines 4 and 5: identical marginals, and "both late" differs by a factor of nearly six.
- In the table of sums, every measured spread matches its rule to two decimals.
- The last two lines: 28.3 and 42.3 recombine to 32.5, and 103.3 + 40.8 is the pooled variance.

**Break it on purpose.** In `linked_pair`, change `np.sqrt(1 - rho**2) * z2` to plain `z2`. The rows for correlation 0.8 change:

```text
rho 0.8: each task late 10% of the time (0.100, 0.158); both late 0.0545
```

Task B is now late 16% of the time, not 10%. Without the square-root factor the second task's spread grew from 3 to 3.84, because 0.8² + 1² is more than 1. The marginal changed when only the link was supposed to. Whenever you build linked inputs for a simulation, check the marginals afterwards.

### Take it further

1. **Your turn.** Two servers each handle a load with mean 50 and spread 10 requests per second, with correlation 0.5. What are the mean and spread of the total? And of the difference? *Answers: 100 and 17.3; 0 and 10.*
2. Make three tasks all pairwise correlated at 0.5, by giving each a share of one common factor plus its own noise. Check the covariance matrix, then compare the spread of the total with the independent case. (Two tasks that each take a share s of the factor have correlation s², so the share is √0.5. If each task has a spread of 3, the total has 7.35 and not 5.20.)
3. Estimate the slope of B on A from 20 projects, 200 and 20,000, with a correlation of 0.8. How much data does a stable slope need? (Repeat each estimate 100 times. The slopes scatter by about 0.14, 0.04 and 0.004.)
4. Find another pair with zero correlation and full dependence. (Try the sine and cosine of the same random angle.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
marginal of X:        ignore Y (add over it, or squash the cloud)
conditional Y | X=x:  keep cases with X near x, look at their Y

covariance(X, Y) = mean of (x - mean x) * (y - mean y)
correlation      = covariance / (spread x * spread y)
slope of Y on X  = covariance / variance of X

var(X + Y) = var X + var Y + 2 cov
var(X - Y) = var X + var Y - 2 cov
var(w . X) = w^T  Sigma  w          # Sigma: the covariance matrix

mean of Y     = sum over groups of P(group) * mean of Y in group
variance of Y = within-group variance + between-group variance
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Two variables together: joint, marginal and conditional distributions, covariance, and sums."""
import numpy as np

def linked_pair(rho: float, size: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two task durations in days, each with mean 10 and spread 3, with correlation rho."""
    z1 = rng.normal(size=size)
    z2 = rng.normal(size=size)
    shared = rho * z1 + np.sqrt(1 - rho**2) * z2      # part z1, part fresh noise
    return 10 + 3 * z1, 10 + 3 * shared

def covariance(x: np.ndarray, y: np.ndarray) -> float:
    """Average product of the two distances from the mean."""
    return float(np.mean((x - x.mean()) * (y - y.mean())))


def correlation(x: np.ndarray, y: np.ndarray) -> float:
    return covariance(x, y) / (x.std() * y.std())


def main() -> None:
    rng = np.random.default_rng(0)
    n = 400_000

    # 1. A joint table: 1,000 deliveries by day type and lateness.
    counts = np.array([[640, 60],      # weekday: on time, late
                       [210, 90]])     # weekend: on time, late
    joint = counts / counts.sum()
    day = joint.sum(axis=1)            # marginal: ignore lateness
    late = joint.sum(axis=0)           # marginal: ignore the day
    late_given_day = joint[:, 1] / day
    print(f"P(weekend) = {day[1]:.2f}, P(late) = {late[1]:.2f}, P(weekend and late) = {joint[1, 1]:.2f}")
    print(f"P(late | weekday) = {late_given_day[0]:.3f}, P(late | weekend) = {late_given_day[1]:.3f}")
    print(f"average of the conditionals, weighted by how common each day is: {day @ late_given_day:.2f}")

    # 2. Two clouds with the same two curves and different links.
    for rho in (0.0, 0.8):
        x, y = linked_pair(rho, n, rng)
        both_late = np.mean((x > 13.84) & (y > 13.84))
        print(f"rho {rho:.1f}: each task late 10% of the time ({np.mean(x > 13.84):.3f}, {np.mean(y > 13.84):.3f}); both late {both_late:.4f}")

    # 3. Conditional: slice the cloud where x is near a value, and look only at those points.
    x, y = linked_pair(0.8, n, rng)
    for at in (7, 10, 13):
        inside = np.abs(x - at) < 0.25
        print(f"task A took about {at:2d} days ({inside.sum():5d} cases): task B mean {y[inside].mean():5.2f}, spread {y[inside].std():.2f}")
    slope = covariance(x, y) / x.var()
    print(f"slope of the conditional mean: {slope:.2f} days of B per day of A; spread left over: {3 * np.sqrt(1 - 0.8**2):.2f}")

    # 4. The spread of a sum and of a difference depends on the link.
    print(f"{'rho':>5s} {'cov':>6s} {'spread of A+B':>14s} {'rule':>6s} {'spread of A-B':>14s} {'rule':>6s}")
    for rho in (-0.8, 0.0, 0.8):
        x, y = linked_pair(rho, n, rng)
        c = covariance(x, y)
        plus = np.sqrt(x.var() + y.var() + 2 * c)
        minus = np.sqrt(x.var() + y.var() - 2 * c)
        print(f"{rho:5.1f} {c:6.2f} {(x + y).std():14.2f} {plus:6.2f} {(x - y).std():14.2f} {minus:6.2f}")

    # 5. Three tasks: the covariance matrix, and the spread of any weighted sum.
    z = rng.normal(size=(n, 3))
    a = 10 + 3 * z[:, 0]
    b = 10 + 3 * (0.8 * z[:, 0] + 0.6 * z[:, 1])
    c3 = 20 + 5 * z[:, 2]
    tasks = np.column_stack([a, b, c3])
    sigma = np.cov(tasks, rowvar=False)
    print("covariance matrix:")
    print(np.round(sigma, 1) + 0.0)
    w = np.array([1.0, 1.0, 1.0])
    print(f"spread of the total: measured {tasks.sum(axis=1).std():.2f}, from the matrix {np.sqrt(w @ sigma @ w):.2f}, wrongly assuming no links {np.sqrt(np.trace(sigma)):.2f}")

    # 6. Zero correlation is not independence.
    u = rng.uniform(-1, 1, n)
    v = u**2
    print(f"correlation of u and u squared: {correlation(u, v):+.3f}; yet when |u| > 0.9, u squared averages {v[np.abs(u) > 0.9].mean():.2f} against {v.mean():.2f} overall")

    # 7. Split, then recombine: the mean and the variance of a mixture of groups.
    weekday = rng.lognormal(3.3, 0.3, 700_000)
    weekend = rng.lognormal(3.7, 0.3, 300_000)
    everything = np.concatenate([weekday, weekend])
    means = np.array([weekday.mean(), weekend.mean()])
    variances = np.array([weekday.var(), weekend.var()])
    share = np.array([0.7, 0.3])
    overall = share @ means
    within = share @ variances
    between = share @ (means - overall) ** 2
    print(f"mean: weekday {means[0]:.1f}, weekend {means[1]:.1f}, weighted {overall:.1f}, all the data {everything.mean():.1f}")
    print(f"variance: within the groups {within:.1f} + between the groups {between:.1f} = {within + between:.1f}, all the data {everything.var():.1f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Portfolio risk.** The variance of a portfolio is $$w^\top \Sigma\, w$$, the formula of Step 6, and estimating Σ for hundreds of assets is a large part of a risk team's work ([Project: Early Exercise and Risk](/ai/monte-carlo/project-early-exercise-and-risk/)).
- **Project and cost estimates.** Schedule risk analyses that treat tasks as independent come out too narrow. Adding the shared causes is the main correction ([Simulating a System](/ai/monte-carlo/simulating-systems/)).
- **Comparing two models or two designs.** Run both on the same test questions or the same random inputs, and the difference is far less noisy ([The Bootstrap](/ai/monte-carlo/bootstrap/), [Variance Reduction](/ai/monte-carlo/variance-reduction/)).
- **Principal component analysis** finds the directions in which a covariance matrix has the most spread ([Clustering and PCA](/ai/ml/clustering-and-pca/)).
- **Bayesian inference.** A posterior over several unknowns is a joint distribution, and sampling it one unknown at a time uses its conditionals ([Gibbs Sampling](/ai/monte-carlo/gibbs-sampling/)).

## Limits

- **Covariance sees only straight-line links.** Two quantities can share a tail risk, both crashing together in bad years while looking nearly unrelated in normal ones, and a single correlation number will miss it.
- **A covariance matrix needs a lot of data.** A hundred variables have 4,950 pairwise covariances. Estimated from a few hundred observations they are mostly noise, and optimisers love to exploit that noise.
- **Links change.** Correlations measured in calm periods often rise sharply under stress, which is exactly when they matter.
- **Slicing needs data in the slice.** With two variables a thin band still holds plenty of points. With ten variables, almost no past case is "near" any given combination. Conditioning in high dimensions needs a model, not a slice.

## Check yourself

<details class="check">
<summary>Two tasks each have a spread of 4 days and a correlation of 0.5. What is the spread of their total?</summary>
<p>The covariance is 0.5 × 4 × 4 = 8. The variance of the total is 16 + 16 + 2 × 8 = 48, so the spread is about 6.9 days. Independence would have given √32 = 5.7.</p>
</details>

<details class="check">
<summary>You measure a new prompt and an old prompt on the same 500 questions. Why is that better than using 500 different questions for each?</summary>
<p>Scores on the same question are positively linked: hard questions are hard for both. The variance of the difference subtracts twice that covariance, so what the questions have in common cancels and the comparison is sharper.</p>
</details>

<details class="check">
<summary>In the delivery table, what is P(weekend given late)?</summary>
<p>Shrink the world to the Late column: 150 deliveries, of which 90 were at the weekend. 90 / 150 = 0.6. Weekends are 30% of deliveries and 60% of late ones.</p>
</details>

<details class="check">
<summary>Two quantities have identical marginals in two datasets. In one, both exceed their 90th percentile together 1% of the time; in the other, 8%. What differs?</summary>
<p>The joint distribution. In the first they are roughly independent (0.1 × 0.1). In the second they are positively linked, so extreme values arrive together.</p>
</details>

<details class="check">
<summary>The correlation between hours of sunshine and a shop's sales is zero. Can you conclude the weather does not affect sales?</summary>
<p>No. Zero correlation rules out only a straight-line link. Sales might be best on mild days and poor on both very dull and very hot days, a strong link with no straight-line part.</p>
</details>

<details class="check">
<summary>A covariance matrix has 9 and 16 on its diagonal and 6 off it. What is the correlation, and the variance of X − Y?</summary>
<p>The spreads are 3 and 4, so the correlation is 6 / 12 = 0.5. The variance of the difference is 9 + 16 − 2 × 6 = 13.</p>
</details>
